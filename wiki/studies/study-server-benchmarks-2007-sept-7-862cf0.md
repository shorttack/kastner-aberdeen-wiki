---
title: "Intel and AMD Server Benchmarks (September 2007)"
slug: "study-server-benchmarks-2007-sept-7-862cf0"
page_type: "study"
tags: ["type/study", "collection/benchmark"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "server-benchmarks-2007-sept-7-862cf0"
author: "Peter S. Kastner"
date: "2007-09-01"
pub_year: 2007
type: "benchmark"
subject_domain: "server-cpu-benchmarks/intel-vs-amd"
methodology: "benchmarking, competitive-profiling"
source_file: "server-benchmarks-2007-sept-7.xls"
license: "CC-BY-4.0"
importance: "medium"
relevance: "low"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 19
---

# Intel and AMD Server Benchmarks (September 2007)


## Overall prescience

- **Overall verdict:** no rating, only 2 scored claims and at least 5 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.00 over 19 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.84 over 19 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Kastner-authored Excel spreadsheet comparing Intel Xeon 7140M dual-core, Xeon 7350 quad-core, and AMD Opteron 8220se dual-core and Barcelona 8222 across SQL Server database, ERP SAP-SD, Java SPECjbb, Integer SPECint_rate_2006, and SPEC webserver 2005 benchmarks. Includes DP chipset RAS feature comparison for Intel 5000X, 5000P, and 5000V. Primary document of Intel's quad-core lead over AMD's first-generation Barcelona in 2007.


_Published 2007, author **Peter S. Kastner**, type **benchmark**._


## Summary

The study examined server CPU performance by comparing Intel Xeon 7140M dual-core, Xeon 7350 quad-core, and AMD Opteron 8220se dual-core processors, alongside the AMD Barcelona 8222, across five specific benchmarks: SQL Server database, ERP SAP-SD, Java SPECjbb, Integer SPECint_rate_2006, and SPEC webserver 2005 [OBS-019]. In addition to processing benchmarks, the analysis included a comparison of Data Protection (DP) chipset Reliability, Availability, and Serviceability (RAS) features for Intel’s 5000X, 5000P, and 5000V chipsets [OBS-019].

Key findings indicated that the Intel Xeon 7350 quad-core processor led the AMD Opteron 8220se dual-core on every benchmark, frequently by a margin of 1.8x to 2x, signaling Intel's quad-core lead at the launch of Barcelona [OBS-019]. Specifically, in the SQL Server database test, the Intel Xeon 7350 achieved 407,079 units, the highest score in the comparison, outperforming the AMD Opteron 8220se’s 262,989 units and the Intel Xeon 7140M’s 318,407 units [OBS-001][OBS-002][OBS-003]. In the ERP SAP-SD benchmark, the Intel Xeon 7350 supported 3,705 SD users, leading the AMD 8220se by 78%, while the Intel Xeon 7140M supported 2,127 users compared to the AMD 8220se’s 2,078 users [OBS-004][OBS-005][OBS-006].

Performance advantages for the Intel quad-core were also evident in Java and integer processing tests. The Intel Xeon 7350 scored 437,412 in Java SPECjbb, approximately double the AMD 8220se’s score of 176,909, while the Intel Xeon 7140M scored 217,334 [OBS-007][OBS-008][OBS-009]. Similarly, in Integer SPECint_rate_2006, the Intel Xeon 7350 achieved a score of 214, roughly twice the AMD 8220se’s score of 108, with the Intel Xeon 7140M scoring 80.6 [OBS-010][OBS-011][OBS-012]. In the SPEC webserver 2005 benchmark, the Intel Xeon 7350 scored 30,261, outperforming the AMD 8220se’s 22,254 and the Intel Xeon 7140M’s 18,981 [OBS-013][OBS-014][OBS-015].

The study also detailed the RAS features of Intel’s chipsets. Both the Intel 5000X and 5000P chipsets offered DIMM sparing, Memory RAID, Memory mirroring, x4 SDDC, Memory ECC, HUB interface ECC, and DMA [OBS-016][OBS-017]. The value-tier Intel 5000V chipset provided DIMM sparing, Memory RAID, x4 SDDC, Memory ECC, HUB interface ECC, and DMA, but excluded memory mirroring [OBS-018].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-019] Across SQL, SAP-SD, SPECjbb, SPECint_rate_2006, and SPEC webserver 2005, Intel Xeon 7350 quad-core leads AMD Opteron 8220se dual-core on every benchmark — frequently by 1.8x to 2x — signalling Intel's quad-core lead as Barcelona launched. `[ps=5]`
- [OBS-005] ERP SAP-SD: Intel Xeon 7350 quad-core = 3,705 SD users — leads AMD 8220se by 78%. `[ps=3]`
- [OBS-001] SQL Server database: Intel Xeon 7140M dual = 318,407 (benchmark units). `[ps=0]`
- [OBS-002] SQL Server database: Intel Xeon 7350 quad-core = 407,079 — highest in the comparison. `[ps=0]`
- [OBS-003] SQL Server database: AMD Opteron 8220se dual = 262,989. `[ps=0]`
- [OBS-004] ERP SAP-SD: Intel Xeon 7140M dual = 2,127 SD users. `[ps=0]`
- [OBS-006] ERP SAP-SD: AMD Opteron 8220se dual = 2,078 SD users. `[ps=0]`
- [OBS-007] Java SPECjbb: Intel Xeon 7140M dual = 217,334. `[ps=0]`
- [OBS-008] Java SPECjbb: Intel Xeon 7350 quad-core = 437,412 — ~2x AMD 8220se. `[ps=0]`
- [OBS-009] Java SPECjbb: AMD Opteron 8220se dual = 176,909. `[ps=0]`
- [OBS-010] Integer SPECint_rate_2006: Intel Xeon 7140M dual = 80.6. `[ps=0]`
- [OBS-011] Integer SPECint_rate_2006: Intel Xeon 7350 quad-core = 214 — ~2x AMD 8220se. `[ps=0]`
- [OBS-012] Integer SPECint_rate_2006: AMD Opteron 8220se dual = 108. `[ps=0]`
- [OBS-013] SPEC webserver 2005: Intel Xeon 7140M dual = 18,981. `[ps=0]`
- [OBS-014] SPEC webserver 2005: Intel Xeon 7350 quad-core = 30,261. `[ps=0]`
- [OBS-015] SPEC webserver 2005: AMD Opteron 8220se dual = 22,254. `[ps=0]`
- [OBS-016] Intel 5000X Chipset RAS features: DIMM sparing, Memory RAID, Memory mirroring, x4 SDDC, Memory ECC, HUB interface ECC, DMA. `[ps=0]`
- [OBS-017] Intel 5000P Chipset RAS features: DIMM sparing, Memory RAID, Memory mirroring, x4 SDDC, Memory ECC, HUB interface ECC, DMA (same as 5000X). `[ps=0]`
- [OBS-018] Intel 5000V Chipset RAS features: DIMM sparing, Memory RAID, x4 SDDC, Memory ECC, HUB interface ECC, DMA — no memory mirroring (value-tier). `[ps=0]`
