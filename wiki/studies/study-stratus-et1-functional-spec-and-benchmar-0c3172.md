---
title: "Stratus ET1 Functional Specification (May 1, 1986) and Stratus Transaction Processing Benchmarks (June 26, 1986) — Consolidated Stratus 1986 ET1 Corpus"
slug: "study-stratus-et1-functional-spec-and-benchmar-0c3172"
page_type: "study"
tags: ["type/study", "collection/internal-engineering-corpus"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "stratus-et1-functional-spec-and-benchmar-0c3172"
author: "Stratus Computer (engineering and benchmark documents)"
date: "1986"
pub_year: 1986
type: "internal-engineering-corpus"
subject_domain: "transaction-processing/benchmark-methodology"
methodology: "vendor-engineering-spec-plus-benchmark-results"
source_file: "Stratus-debit-credit-ET1-1986-Tandem-6.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 7
---

# Stratus ET1 Functional Specification (May 1, 1986) and Stratus Transaction Processing Benchmarks (June 26, 1986) — Consolidated Stratus 1986 ET1 Corpus


## Overall prescience

- **Overall verdict:** no rating, only 4 scored claims and at least 5 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.71 over 7 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.57 over 7 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Two-document Stratus 1986 ET1 corpus consolidating: (1) the Stratus ET1 Functional Specification (May 1, 1986) — Stratus's internal definition of the Anon-et-al ET1 'debit-credit' transaction (Read X.25, Read+Rewrite Account/Teller/Branch, Write History sequential, Write X.25 acknowledgement; 1,000 branches, 10K tellers, 10M accounts, 100 tps peak); explicitly clarifies that 'TP1 (Stratus internal) and ET1 are NOT the same benchmark or even a variation' — TP1 was Stratus's earlier internal benchmark, not based on ET1 or debit-credit, with different I/O profile and different database; vendor comparisons based on TP1-vs-ET1 results are 'invalid'. (2) Stratus Transaction Processing Benchmarks (June 26, 1986) — Stratus's official ET1 benchmark results, framed within a broader critique of MIPS and Whetstone benchmarks for OLTP, a quantitative TP1-vs-ET1 comparison (TP1 does ~4x as many physical I/Os as ET1; logical I/O ratio 7:8 but physical I/O ratio dominates due to small relative file caching), and detailed ET1 benchmark methodology (PL1 requester/server with Stratus TPF; 85%/15% local-vs-remote branch traffic model; multimodule dispatch). This corpus is Stratus's direct response to the 1985 Tandem TXP ET1 marketing barrage (Batch 25 study #6 / Serlin FTSN-33).


_Published 1986, author **Stratus Computer (engineering and benchmark documents)**, type **internal-engineering-corpus**._


## Summary

The consolidated 1986 Stratus ET1 corpus examines the functional specification and benchmark results for the Stratus ET1 system, serving as a direct response to Tandem's marketing efforts regarding the ET1 standard [OBS-007]. The study defines the ET1 transaction profile as a 'debit-credit' operation involving reading X.25, reading and rewriting account, teller, and branch records, writing sequential history, and writing an X.25 acknowledgement [OBS-001]. It explicitly clarifies that Stratus's earlier internal benchmark, TP1, is not the same as ET1 nor a variation of it, rendering vendor comparisons based on TP1 versus ET1 results invalid [OBS-004].

Key findings include a critique of MIPS and Whetstone benchmarks as inadequate for online transaction processing (OLTP), noting that MIPS metrics change as I/O processors are added in multiprocessor environments [OBS-007]. The study highlights significant differences in I/O profiles between TP1 and ET1, stating that TP1 performs approximately four times as many physical I/Os as ET1, with TP1 executing 12 physical I/Os per transaction compared to ET1's three [OBS-005]. This disparity is attributed to small relative file caching, which causes the physical I/O ratio to dominate despite a logical I/O ratio of 7:8 [OBS-005].

The ET1 benchmark methodology utilized a PL1 requester and server with Stratus TPF, operating on a database scale of 2 million accounts, 2,000 tellers, and 200 branches per module [OBS-002]. The access patterns for this database involved indexed accounts and relative random access for tellers and branches [OBS-002]. The study also details a multi-module branch model where 85% of transactions hit the current process branch, while the remaining 15% are dispatched to other modules [OBS-003]. In contrast, the TP1 profile involved a 150ms CPU loop, five indexed reads, two rewrites, and one sequential log write, using a PL1 requester and COBOL server [OBS-006].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-007] MIPS and Whetstone are inadequate for OLTP; with multiprocessor, MIPS changes as I/O processors are added; transaction benchmarks needed `[ps=5]`
- [OBS-004] TP1 and ET1 are NOT the same benchmark or even a variation; vendor comparisons based on TP1-vs-ET1 results are invalid `[ps=4]`
- [OBS-001] Read X.25 + Read/Rewrite Account/Teller/Branch + Write History sequential + Write X.25 ack `[ps=3]`
- [OBS-002] 2M accounts (200 MB), 2K tellers, 200 branches (per module); access patterns: Account indexed, Teller relative random, Branch relative random `[ps=3]`
- [OBS-003] 85% transactions hit current process branch; remaining 15% dispatched to other modules `[ps=0]`
- [OBS-005] TP1 does 12 physical I/Os per tx; ET1 does 3 — TP1 does ~4x as many physical I/Os as ET1 `[ps=0]`
- [OBS-006] 150ms CPU loop + 5 indexed reads + 2 rewrites + 1 sequential log write; PL1 requester, COBOL server; Stratus TPF `[ps=0]`
