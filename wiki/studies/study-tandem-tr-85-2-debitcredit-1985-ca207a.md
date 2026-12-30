---
title: "A Measure of Transaction Processing Power (Tandem Technical Report 85.2)"
slug: "study-tandem-tr-85-2-debitcredit-1985-ca207a"
page_type: "study"
tags: ["type/study", "collection/benchmark"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "tandem-tr-85-2-debitcredit-1985-ca207a"
author: "Anon et al (Jim Gray and ~24 TP-industry co-authors; Tandem Computers)"
date: "1985-02-01"
pub_year: 1985
type: "benchmark"
subject_domain: "transaction-processing-benchmarks"
methodology: "benchmark-specification, industry-consensus"
source_file: "A-Measure-of-Transaction-Processing-Power-Tandem-85.2-4.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.43
prescience_obs_count: 11
---

# A Measure of Transaction Processing Power (Tandem Technical Report 85.2)


## Overall prescience

- **Overall verdict:** high, average 4.43 of 5 on 7 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.00 over 11 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.27 over 11 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Tandem Technical Report 85.2 (February 1985) by 'Anon et al' — the foundational transaction-processing benchmark paper that defined Sort, Scan, and DebitCredit (ET-1/TP-1) and introduced the Transactions Per Second (TPS) and 5-year capital-cost price/performance metrics. A condensed version appeared in Datamation April 1, 1985. The 'Anon et al' byline concealed a collaboration led by Jim Gray (then at Tandem) with ~24 academics, vendors, and users. This paper is the direct ancestor of the Transaction Processing Performance Council (TPC) benchmarks (TPC-A, TPC-B, TPC-C) and is foundational to Kastner's subsequent career as an OLTP/benchmarks analyst at Stratus and Aberdeen Group.


_Published 1985, author **Anon et al (Jim Gray and ~24 TP-industry co-authors; Tandem Computers)**, type **benchmark**._


## Summary

The 1985 Tandem Technical Report 85.2, authored by a group of approximately 24 academics, vendors, and users under the byline 'Anon et al' [OBS-008], established foundational benchmarks for transaction processing. The study defined three specific tests: Sort, which measured system input/output performance via elapsed batch time [OBS-002]; Scan, a bulk-data-movement utility benchmark for I/O [OBS-003]; and DebitCredit, a simple interactive transaction processing application used to define the Transactions Per Second (TPS) throughput measure [OBS-001]. This TPS metric was introduced to enable cross-vendor comparison [OBS-005].

The authors argued that traditional metrics such as Whetstones, MIPS, MegaFLOPS, and GigaLIPS were inadequate because they focused solely on CPU performance and failed to capture transaction-processing system features [OBS-006]. To address this, the study defined a price metric based on the five-year capital cost of system equipment, explicitly excluding communications lines, terminals, development, and operations [OBS-004]. A condensed version of this report was published in Datamation on April 1, 1985 [OBS-009].

The paper forecast that the standard TPS metric would become a valuable aid for system pricing, sales, and purchase decisions [OBS-007]. This prediction aligned with the subsequent formation of the Transaction Processing Performance Council in 1988, which published the standardized TPC-A benchmark in 1989, based on the DebitCredit-style benchmark defined in the study [OBS-010].

In terms of practical application, Kastner, then at Stratus, utilized the ET-1/TP-1 framework as the standard basis for comparing Stratus and Tandem price and performance, as documented in a 1986 dossier [OBS-011]. This work served as the direct ancestor to the TPC benchmarks, including TPC-A, TPC-B, and TPC-C, and was foundational to Kastner’s subsequent career as an OLTP and benchmarks analyst at Stratus and the Aberdeen Group [OBS-010].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Simple interactive transaction processing application used to define TPS throughput measure `[ps=5]`
- [OBS-005] Transactions Per Second — standard throughput metric defined to enable cross-vendor comparison `[ps=5]`
- [OBS-006] Whetstones, MIPS, MegaFLOPS, GigaLIPS all focus on CPU — they do not capture TP-system features `[ps=5]`
- [OBS-007] Paper predicts standard TPS metric will aid system pricing, sales, and purchase `[ps=5]`
- [OBS-010] Transaction Processing Performance Council formed 1988; TPC-A standardized DebitCredit-style benchmark published 1989 `[ps=5]`
- [OBS-002] Measures system input/output performance via elapsed batch time `[ps=3]`
- [OBS-003] Bulk-data-movement utility benchmark measuring I/O `[ps=3]`
- [OBS-004] Five-year capital cost of system equipment exclusive of communications lines, terminals, development and operations `[ps=0]`
- [OBS-008] 'Anon et al' — two dozen people active in transaction processing including academics, vendors, and users `[ps=0]`
- [OBS-009] Condensed version published in Datamation April 1, 1985 `[ps=0]`
- [OBS-011] Kastner (then at Stratus) used ET-1/TP-1 as the standard Stratus-vs-Tandem price/performance comparison framework — see 1986 ET1-vs-TP1 dossier `[ps=0]`
