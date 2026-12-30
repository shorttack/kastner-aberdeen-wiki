---
title: "DEC Proposed Debit-Credit Benchmark Guidelines (Kohler/Hsu, Dec 1987)"
slug: "study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4"
page_type: "study"
tags: ["type/study", "collection/internal-engineering-memo"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "dec-debit-credit-guidelines-kohler-hsu-1-e228b4"
author: "Walt Kohler & Yun-Ping Hsu, DEC HPS/OLTP Systems Performance Analysis Group"
date: "1987-12-21"
pub_year: 1987
type: "internal-engineering-memo"
subject_domain: "OLTP-benchmark-methodology"
methodology: "engineering-guidelines-document"
source_file: "DECtp-debit-credit-guidelines-1987-12-3.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 11
---

# DEC Proposed Debit-Credit Benchmark Guidelines (Kohler/Hsu, Dec 1987)


## Overall prescience

- **Overall verdict:** no rating, only 2 scored claims and at least 5 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.82 over 11 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.82 over 11 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Internal Digital Equipment Corporation HPS/OLTP Systems Performance Analysis Group memorandum dated 21-Dec-1987 by Walt Kohler and Yun-Ping Hsu, addressed to a distribution list including Dileep Bhandarkar, Bhagyam Moses, Rudy Downs, Joe Marconis, Christopher Marshall, Jim Sasena, Fred Howell, Mike Dempsey, Peter Kastner (HPS::KASTNER), Bill Zahavi, and Linda Wright. Document marked COMPANY CONFIDENTIAL. Provides DEC-internal proposed guidelines for implementing and reporting the Debit-Credit benchmark. Summarizes the 1985 DATAMATION Anon Et Al specification, divides Debit-Credit into eleven components, and for each component lists Specification, Interpretations, Implementation Guidelines, and Compliance requirements. Components include: Application Implementation Language, Terminal Communications (X.25 block-mode vs. character-mode terminals with FEPs), database operations, response-time measurement (95th percentile/1 second), database size, transaction-mix and verification reporting. Includes ASCII diagrams of three implementation configurations: character-mode terminals without FEPs, character-mode with FEPs in machine room, and remote FEPs (e.g. MicroVAX per branch). Cites Trehan (1986), Serlin (1986), and Tandem (1987) prior memos. Establishes baseline DEC reporting standard before the public Transaction Processing Performance Council (TPC) was founded in August 1988.


_Published 1987, author **Walt Kohler & Yun-Ping Hsu, DEC HPS/OLTP Systems Performance Analysis Group**, type **internal-engineering-memo**._


## Summary

The study examined internal guidelines for implementing and reporting the Debit-Credit benchmark within Digital Equipment Corporation [OBS-001]. Authored by Walt Kohler and Yun-Ping Hsu, the memorandum was marked COMPANY CONFIDENTIAL and addressed to a distribution list that included Peter Kastner [OBS-004]. The document summarized the 1985 DATAMATION specification by Anon Et Al and divided the benchmark into eleven components [OBS-007]. For each component, the authors listed specifications, interpretations, implementation guidelines, and compliance requirements [OBS-001].

Key findings included specific technical constraints and measurement standards for the benchmark. The study defined response-time measurement as the 95th percentile with a one-second threshold [OBS-002]. It also identified constraints related to distributed lock manager cross-branch traffic [OBS-010]. The guidelines covered various implementation configurations, such as character-mode terminals with Front End Processors (FEPs) located in the machine room or remotely at branch offices [OBS-009].

The material notes that this internal standard was established eight months before the public Transaction Processing Performance Council (TPC) was founded in August 1988 [OBS-008]. The memo cited prior work by Trehan, Serlin, and Tandem to support its methodology [OBS-007]. The document served as a baseline for DEC reporting standards prior to the formation of the TPC [OBS-008].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] 95th-percentile-1-second `[ps=4]`
- [OBS-010] distributed-lock-manager-cross-branch-traffic `[ps=4]`
- [OBS-001] 11 `[ps=0]`
- [OBS-003] HPS::KASTNER `[ps=0]`
- [OBS-004] COMPANY CONFIDENTIAL `[ps=0]`
- [OBS-005] co-author `[ps=0]`
- [OBS-006] co-author `[ps=0]`
- [OBS-007] DATAMATION-April-1985-Anon-et-al `[ps=0]`
- [OBS-008] 8 `[ps=0]`
- [OBS-009] branch-office-FEP `[ps=0]`
- [OBS-011] formal-database-debit-credit `[ps=0]`
