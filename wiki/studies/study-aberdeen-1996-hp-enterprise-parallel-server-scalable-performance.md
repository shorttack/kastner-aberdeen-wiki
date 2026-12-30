---
title: "Hewlett-Packard's Enterprise Parallel Servers: A Graceful Transition to Scalable, High-End Performance"
slug: "study-aberdeen-1996-hp-enterprise-parallel-server-scalable-performance"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-hp-enterprise-parallel-server-scalable-performance"
author: "Aberdeen Group"
date: "1996-07-01"
pub_year: 1996
type: "market-study"
subject_domain: "high-end-Unix-servers-HPC"
methodology: "industry-analysis, competitive-profiling, benchmarking, field-research"
source_file: "1996 Hewlett-Packard_s Enterprise Parallel S...tion to Scalable, High-End Performance pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "low"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 3.38
prescience_obs_count: 20
---

# Hewlett-Packard's Enterprise Parallel Servers: A Graceful Transition to Scalable, High-End Performance


## Overall prescience

- **Overall verdict:** medium, average 3.38 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.45 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.05 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This Aberdeen Group profile evaluates Hewlett-Packard's Enterprise Parallel Server (EPS) architecture, specifically the EPS21 and EPS30 introduced May 15, 1996. The study examines EPS's combination of SMP nodes connected via a fibre channel switch for high-end OLTP and data warehousing, compares it against IBM RS/6000 SP and other competitors, documents a TPC-C benchmark of 17,826 tpmC at $396/tpmC for the EPS30, and reports positive feedback from early adopters.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The 1996 Aberdeen Group study evaluated Hewlett-Packard’s Enterprise Parallel Server (EPS) architecture, specifically the EPS21 and EPS30 models introduced in May 1996 [OBS-001]. The research examined how the system combined Symmetric Multi-Processing (SMP) nodes via a fibre channel switch to serve high-end Online Transaction Processing (OLTP) and data warehousing needs [OBS-001]. The analysis compared this Highly Parallel Processing (HPP) approach against competitors such as the IBM RS/6000 SP, noting that IBM’s solution suffered from single-processor nodes and a split management environment [OBS-014]. In contrast, the EPS offered inherent hardware redundancy and bundled management tools that provided a single-system view for administration and performance monitoring [OBS-020].

Key findings highlighted the EPS30’s TPC-C benchmark result of 17,826 tpmC at a cost of $396/tpmC, which was the second-highest published result as of July 1996 [OBS-002]. The study noted that early adopters reported satisfaction, citing smooth migration from previous HP systems and effective workload balancing [OBS-016]. Despite these technical strengths, Aberdeen identified a significant awareness gap, stating that most interviewed IS decision-makers were unaware of the EPS’s existence [OBS-015]. The report emphasized that HP required a more aggressive sales and marketing campaign to address this visibility issue [OBS-015].

Aberdeen forecasted that the EPS would become the datacenter system of choice for very large application requirements, contingent on HP building an aggressive sales and marketing campaign [OBS-008]. The material states that this prediction did not materialize as expected; the HP EPS/PA-RISC platform did not become the dominant datacenter standard [OBS-009]. Instead, HP shifted its focus to Itanium Integrity servers around 2001-2002, and the HP-UX market share declined steadily as x86/Linux ultimately dominated high-end commercial computing [OBS-009].

The study also predicted that the HP Tachyon fibre channel adapter had a very high probability of becoming an open-systems industry standard, with over 50 storage suppliers expected to adopt it [OBS-010]. This forecast proved accurate, as Fibre Channel became an industry standard for storage connectivity through ANSI/IEEE standardization, with HP Tachyon serving as a key enabler for Fibre Channel Storage Area Network adoption in the late 1990s [OBS-011]. Additionally, Aberdeen anticipated significant performance increases in the third quarter of 1996 with the introduction of next-generation 64-bit PA-8000 SMP nodes [OBS-012]. This prediction also proved accurate, as the PA-8000 processor was introduced as planned and significantly improved TPC-C results in 1997 [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-017] EPS inherent hardware redundancy + HP MC/ServiceGuard: users can achieve same or higher availability than state-of-art clustering while maintaining high performance `[ps=4]`
- [OBS-012] Aberdeen anticipates significant performance increase in 3Q96 as next-gen HP 9000 64-bit PA-8000 SMP nodes become available `[ps=3.5]`
- [OBS-010] Aberdeen predicts HP Tachyon fibre channel adapter has very high probability of becoming an open-systems industry standard; 50+ storage suppliers adopting it `[ps=3]`
- [OBS-014] Single-processor nodes; PSSP/HACMP split management environment; geographically constrained to one site; IBM execs described SP as 'not-yet-ready-for-production' at conferences `[ps=3]`
- [OBS-002] 17,826 tpmC at $396/tpmC (48 processors, T-Class SMP nodes, Oracle 7.3); second highest published result as of July 1996 `[ps=0]`
- [OBS-003] 16 ports; 266 Mbit/s per port; 532 Mbit/s full duplex; hub architecture; nodes up to 2 km from switch; target: 32 ports at 1 Gbit/s by 3Q97 `[ps=0]`
- [OBS-004] H2 1998: support for 768 processors (64 SMP nodes x 12 processors); interconnect target 10 km by 3Q97 `[ps=0]`
- [OBS-005] Highest TPC-C performance ratings on record as of July 1996 `[ps=0]`
- [OBS-006] Best TPC-D price/performance on record as of July 1996 `[ps=0]`
- [OBS-007] Highest absolute TPC-D performance rating on record as of July 1996 `[ps=0]`
- [OBS-008] Aberdeen predicts EPS will become datacenter system-of-choice for very large application requirements as HP builds aggressive EPS sales/marketing campaign `[ps=0]`
- [OBS-015] Aberdeen: most IS decision makers interviewed do not know EPS exists; HP needs more aggressive sales/marketing campaign urgently `[ps=0]`
- [OBS-018] Each K-Class or T-Class SMP node: multi-processor, high-performance compute unit; T-Class supports up to 14-way SMP `[ps=0]`
- [OBS-001] HPP (Highly Parallel Processing): SMP nodes connected via fibre channel switch; evolutionary extension of SMP/clustering; gradual upgrade path for existing K/T-Class systems `[ps=-1]`
- [OBS-009] HP EPS/PA-RISC platform did not become dominant datacenter standard; HP shifted to Itanium (Integrity servers) around 2001-2002; x86/Linux ultimately dominated high-end commercial computing; HP-UX market share declined steadily `[ps=-1]`
- [OBS-011] Fibre Channel became an industry standard for storage connectivity (FC-AL, FCAL SAN), though standardization occurred through ANSI/IEEE rather than Tachyon-specifically; HP Tachyon was a key enabler of FC storage area network adoption in late 1990s `[ps=-1]`
- [OBS-013] HP PA-8000 processor introduced as planned; HP EPS with PA-8000 nodes improved TPC-C results significantly in 1997; prediction proved accurate `[ps=-1]`
- [OBS-016] EPS customers exceeded expectations for 'headroom' problems; smooth migration from HP SMP/cluster; workload balancing described as 'a real joy'; investment protection major business benefit `[ps=-1]`
- [OBS-019] Hub architecture allows direct node-to-node messaging without intermediate hops; key differentiator from pure MPP interconnects `[ps=-1]`
- [OBS-020] MC/System Environment tools: single-system view, single-point management, systems admin, config, performance monitoring, load balancing bundled with EPS clusters `[ps=-1]`
