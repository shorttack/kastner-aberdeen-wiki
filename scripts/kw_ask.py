#!/usr/bin/env python3
"""kw ask — RAG over the Kastner Aberdeen Wiki.

v8 changes (2027-01-01):
  * --cloud now calls the Claude API (Opus), not Perplexity. The key is read
    from the Mac Keychain (item "claude-api"). Each --cloud question is paid.
  * The last line names the model that answered, --cloud included.

v7 changes (2026-05-28, post-think-budget bug):
  * Pass "think": false to Ollama by default. Newer qwen3.5-mlx Ollama
    builds split output into `thinking` (chain-of-thought) and `response`
    (final answer). v6 only read `response` and never saw any text
    because the model was burning its num_predict budget inside the
    thinking phase before reaching the answer.
  * Read both `response` and `thinking` from each stream event. With
    --show-think we surface thinking too. Without, we drop it.
  * If after the full stream `response` is still empty and only `thinking`
    arrived, emit a clear stderr diagnostic.
  * --think flag re-enables thinking (debug only).

v6 changes carried forward:
  * Parquet schema matches reembed.py output (page_path, page_type, slug,
    title, tier, vector). No frontmatter reparse at retrieval time.
  * --no-notes / --only-notes / --type filters.
"""
from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import duckdb
import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
EMB_PARQUET = ROOT / "data" / "embeddings.parquet"
WIKI_ROOT = ROOT / "wiki"

DEFAULT_EMBED_MODEL = "bge-m3"
# Picked in the 2026-12-24 bakeoff; keep in step with local_models_v1.py ("ask") in the archive repo.
DEFAULT_LLM = "qwen3.6:27b-mlx"
OLLAMA_HOST = "http://localhost:11434"
PAGE_CHARS = 4000

# --cloud path: the Claude API, model Opus (Pete's decision, 2027-01-01).
# A paid call each time. Plain HTTPS through `requests`, so nothing extra to install.
CLOUD_API_URL = "https://api.anthropic.com/v1/messages"
CLOUD_MODEL = "claude-opus-5-6"
CLOUD_EFFORT = "medium"
CLOUD_MIN_TOKENS = 16000  # the cap covers the model's thinking as well as the answer
CLOUD_KEYCHAIN_ITEM = "claude-api"


def embed_query(q: str) -> np.ndarray:
    r = requests.post(
        f"{OLLAMA_HOST}/api/embeddings",
        json={"model": DEFAULT_EMBED_MODEL, "prompt": q},
        timeout=60,
    )
    r.raise_for_status()
    v = np.array(r.json()["embedding"], dtype=np.float32)
    n = np.linalg.norm(v) + 1e-9
    return v / n


def retrieve(
    query: str,
    k: int = 6,
    page_type: str | None = None,
    exclude_types: set[str] | None = None,
    include_types: set[str] | None = None,
):
    if not EMB_PARQUET.exists():
        sys.exit(f"kw ask: {EMB_PARQUET} is missing. Run phase 5 of the pipeline.")
    have = {c[0] for c in duckdb.sql(f"DESCRIBE SELECT * FROM '{EMB_PARQUET}'").fetchall()}
    need = {"page_path", "page_type", "slug", "title", "vector"} - have
    if need:
        sys.exit(f"kw ask: embeddings.parquet lacks columns {sorted(need)}. Rebuild it with phase 5 of the pipeline.")
    qv = embed_query(query)
    df = duckdb.sql(
        f"SELECT page_path, page_type, slug, title, vector "
        f"FROM '{EMB_PARQUET}' "
        f"WHERE vector IS NOT NULL"
    ).df()
    if len(df) == 0:
        return df

    if include_types:
        df = df[df["page_type"].isin(include_types)].reset_index(drop=True)
    elif exclude_types:
        df = df[~df["page_type"].isin(exclude_types)].reset_index(drop=True)
    elif page_type:
        df = df[df["page_type"] == page_type].reset_index(drop=True)

    if len(df) == 0:
        return df

    vecs = np.stack(df["vector"].apply(np.array).values).astype(np.float32)
    norms = np.linalg.norm(vecs, axis=1, keepdims=True) + 1e-9
    vecs = vecs / norms
    sims = vecs @ qv
    top = np.argsort(-sims)[:k]
    out = df.iloc[top][["slug", "title", "page_type", "page_path"]].copy()
    out["score"] = sims[top]
    return out


def load_page_content(page_path: str, char_budget: int = PAGE_CHARS) -> str:
    full = ROOT / page_path
    if not full.exists():
        return ""
    txt = full.read_text(encoding="utf-8", errors="replace")
    if txt.startswith("---\n"):
        end = txt.find("\n---\n", 4)
        if end > 0:
            txt = txt[end + 5:]
    return txt[:char_budget].strip()


def build_prompt(question: str, hits) -> str:
    chunks = []
    for i, (_, h) in enumerate(hits.iterrows(), 1):
        body = load_page_content(h["page_path"])
        if not body:
            continue
        chunks.append(
            f"[{i}] {h['title']} ({h['page_type']}, slug={h['slug']}, "
            f"sim={h['score']:.3f})\n{body}"
        )
    context = "\n\n---\n\n".join(chunks)
    return f"""You are a research assistant for the Kastner Aberdeen Wiki — a 1990–2026
archive of Aberdeen Group technology research. Answer the user's question
using ONLY the sources below. Cite each source by its slug in square
brackets, e.g. [as400]. If the sources don't answer the question, say so.

QUESTION: {question}

SOURCES:
{context}

ANSWER:"""


def stream_ollama(prompt: str, model: str, temperature: float, max_tokens: int,
                  enable_think: bool = False, show_think: bool = False):
    """Stream from Ollama. v7 reads both `response` and `thinking` fields.

    enable_think=False asks Ollama to skip thinking entirely (recommended
    for production — saves budget, avoids empty-response trap).
    enable_think=True + show_think=True is for debugging.
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True,
        "think": enable_think,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }
    r = requests.post(
        f"{OLLAMA_HOST}/api/generate",
        json=payload,
        stream=True,
        timeout=600,
    )
    r.raise_for_status()

    saw_response = False
    saw_thinking = False
    done_reason = ""
    for line in r.iter_lines():
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        resp_tok = obj.get("response", "")
        think_tok = obj.get("thinking", "")
        if resp_tok:
            saw_response = True
            sys.stdout.write(resp_tok)
            sys.stdout.flush()
        if think_tok:
            saw_thinking = True
            if show_think:
                sys.stderr.write(think_tok)
                sys.stderr.flush()
        if obj.get("done"):
            done_reason = obj.get("done_reason", "")
            break

    sys.stdout.write("\n")

    if not saw_response:
        if saw_thinking:
            sys.stderr.write(
                "\n[kw ask] WARNING: model returned only `thinking`, no `response`.\n"
                "[kw ask] The thinking phase exhausted the token budget before the\n"
                "[kw ask] answer started. v7 already passes think=false; if you see\n"
                "[kw ask] this, your Ollama build may be ignoring the flag.\n"
                "[kw ask] Try: --max-tokens 4000, or update Ollama, or use --cloud.\n"
            )
        else:
            sys.stderr.write(
                f"\n[kw ask] WARNING: empty response (done_reason={done_reason!r}).\n"
            )


def _cloud_fail(msg: str) -> None:
    sys.stdout.flush()
    sys.stderr.write(f"\n[kw ask --cloud] {msg}\n")
    sys.exit(2)


def _load_cloud_key() -> str:
    """Key from the Mac Keychain, else ANTHROPIC_API_KEY. Never printed."""
    try:
        r = subprocess.run(
            ["security", "find-generic-password", "-s", CLOUD_KEYCHAIN_ITEM, "-w"],
            capture_output=True, text=True, timeout=60,
        )
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not key:
        _cloud_fail(
            f"no Claude API key: nothing in the Keychain under '{CLOUD_KEYCHAIN_ITEM}', "
            "and ANTHROPIC_API_KEY is not set."
        )
    return key


def call_cloud(prompt: str, max_tokens: int) -> str:
    """Stream an answer from the Claude API. Returns the model that answered."""
    headers = {
        "x-api-key": _load_cloud_key(),
        "anthropic-version": "2026-10-21",
        # If a safety check declines the question, the API retries on another Claude model.
        "anthropic-beta": "server-side-fallback-2026-07-01",
        "content-type": "application/json",
    }
    body = {
        "model": CLOUD_MODEL,
        "max_tokens": max(max_tokens, CLOUD_MIN_TOKENS),
        "stream": True,
        "output_config": {"effort": CLOUD_EFFORT},
        "fallbacks": "default",
        "messages": [{"role": "user", "content": prompt}],
    }
    served, stop, finished, wrote = CLOUD_MODEL, None, False, False
    tok_in = tok_out = 0
    try:
        with requests.post(CLOUD_API_URL, headers=headers, json=body,
                           stream=True, timeout=(30, 600)) as r:
            if r.status_code != 200:
                try:
                    detail = r.json()["error"]["message"]
                except (ValueError, KeyError, TypeError):
                    detail = r.text[:400]
                _cloud_fail(f"API {r.status_code}: {detail}")
            for line in r.iter_lines():
                if not line.startswith(b"data:"):
                    continue
                ev = json.loads(line[5:])
                kind = ev.get("type")
                if kind == "message_start":
                    m = ev.get("message", {})
                    served = m.get("model", served)
                    tok_in = m.get("usage", {}).get("input_tokens", 0)
                elif kind == "content_block_start":
                    b = ev.get("content_block", {})
                    if b.get("type") == "fallback":
                        served = b.get("to", {}).get("model", served)
                elif kind == "content_block_delta":
                    d = ev.get("delta", {})
                    if d.get("type") == "text_delta":
                        wrote = True
                        sys.stdout.write(d.get("text", ""))
                        sys.stdout.flush()
                elif kind == "message_delta":
                    stop = ev.get("delta", {}).get("stop_reason") or stop
                    u = ev.get("usage") or {}
                    tok_in = u.get("input_tokens") or tok_in
                    tok_out = u.get("output_tokens") or tok_out
                elif kind == "message_stop":
                    finished = True
                elif kind == "error":
                    _cloud_fail(f"API error: {ev.get('error', {}).get('message', 'unknown')}")
    except (requests.RequestException, ValueError) as e:
        _cloud_fail(f"request failed: {e}")
    sys.stdout.write("\n")
    if not finished:
        _cloud_fail("the connection closed early; the answer above is incomplete.")
    if stop == "refusal":
        _cloud_fail("Claude declined this question; ignore any text above.")
    if stop == "max_tokens":
        sys.stderr.write("[kw ask --cloud] WARNING: answer cut off at the token limit; "
                         "raise it with --max-tokens.\n")
    elif not wrote:
        _cloud_fail(f"empty answer (stop_reason={stop!r}).")
    sys.stderr.write(f"[kw ask --cloud] model={served}, tokens in={tok_in} out={tok_out}\n")
    return served


def main():
    p = argparse.ArgumentParser(
        prog="kw ask",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("question", nargs="+")
    p.add_argument("--k", type=int, default=6)
    p.add_argument("--model", default=DEFAULT_LLM)
    p.add_argument("--cloud", action="store_true",
                   help="Answer with Claude Opus through the Claude API (paid)")
    p.add_argument("--no-stream", action="store_true")
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--temperature", type=float, default=0.3)
    p.add_argument("--max-tokens", type=int, default=2000)
    p.add_argument("--think", action="store_true",
                   help="Enable model's thinking phase (debug). Default OFF in v7.")
    p.add_argument("--show-think", action="store_true",
                   help="Print thinking phase to stderr (implies --think)")

    filt = p.add_mutually_exclusive_group()
    filt.add_argument("--type",
                      help="Restrict retrieval to one page type "
                           "(study|entity|technology|theme|chapter|note|...)")
    filt.add_argument("--no-notes", action="store_true",
                      help="Exclude notes — pure archive research mode")
    filt.add_argument("--only-notes", action="store_true",
                      help="Restrict to notes — interpretive layer only")

    args = p.parse_args()
    question = " ".join(args.question)

    t0 = time.time()
    page_type = args.type
    exclude_types = {"note"} if args.no_notes else None
    include_types = {"note"} if args.only_notes else None

    hits = retrieve(
        question,
        k=args.k,
        page_type=page_type,
        exclude_types=exclude_types,
        include_types=include_types,
    )
    t_ret = time.time() - t0

    if len(hits) == 0:
        sys.stderr.write("[kw ask] no hits (check filters)\n")
        sys.exit(1)

    if args.no_llm:
        for _, h in hits.iterrows():
            print(f"  {h['score']:.3f}  {h['page_type']:12s}  {h['slug']}")
        sys.stderr.write(f"[kw ask] retrieve: {t_ret*1000:.0f} ms\n")
        return

    prompt = build_prompt(question, hits)
    sys.stderr.write(f"[kw ask] retrieve: {t_ret*1000:.0f} ms — synthesizing…\n")

    answered_by = args.model
    if args.cloud:
        answered_by = call_cloud(prompt, args.max_tokens)
    else:
        # --show-think implies --think
        enable_think = args.think or args.show_think
        stream_ollama(
            prompt,
            model=args.model,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            enable_think=enable_think,
            show_think=args.show_think,
        )

    sys.stderr.write("\n--- Sources ---\n")
    for _, h in hits.iterrows():
        sys.stderr.write(
            f"{h['score']:.3f}  {h['slug']:48s}  {h['page_type']}\n"
        )

    mode = "all"
    if args.no_notes:
        mode = "no-notes (pure archive)"
    elif args.only_notes:
        mode = "only-notes (interpretive)"
    elif args.type:
        mode = f"type={args.type}"
    think_mode = "on" if (args.cloud or args.think or args.show_think) else "off"
    sys.stderr.write(
        f"[kw ask] filter: {mode}, k={args.k}, model={answered_by}, think={think_mode}\n"
    )


if __name__ == "__main__":
    main()
