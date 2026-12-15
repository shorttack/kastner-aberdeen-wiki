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
study_prescience_enum: "low"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 0.42
prescience_obs_count: 19
---

# Intel and AMD Server Benchmarks (September 2007)


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.00 over 19 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.84 over 19 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Kastner-authored Excel spreadsheet comparing Intel Xeon 7140M dual-core, Xeon 7350 quad-core, and AMD Opteron 8220se dual-core and Barcelona 8222 across SQL Server database, ERP SAP-SD, Java SPECjbb, Integer SPECint_rate_2006, and SPEC webserver 2005 benchmarks. Includes DP chipset RAS feature comparison for Intel 5000X, 5000P, and 5000V. Primary document of Intel's quad-core lead over AMD's first-generation Barcelona in 2007.


_Published 2007, author **Peter S. Kastner**, type **benchmark**._


## Top observations

- Across SQL, SAP-SD, SPECjbb, SPECint_rate_2006, and SPEC webserver 2005, Intel Xeon 7350 quad-core leads AMD Opteron 8220se dual-core on every benchmark — frequently by 1.8x to 2x — signalling Intel's quad-core lead as Barcelona launched. `[ps=5]`
- ERP SAP-SD: Intel Xeon 7350 quad-core = 3,705 SD users — leads AMD 8220se by 78%. `[ps=3]`
- SQL Server database: Intel Xeon 7140M dual = 318,407 (benchmark units). `[ps=0]`
- SQL Server database: Intel Xeon 7350 quad-core = 407,079 — highest in the comparison. `[ps=0]`
- SQL Server database: AMD Opteron 8220se dual = 262,989. `[ps=0]`
- ERP SAP-SD: Intel Xeon 7140M dual = 2,127 SD users. `[ps=0]`
- ERP SAP-SD: AMD Opteron 8220se dual = 2,078 SD users. `[ps=0]`
- Java SPECjbb: Intel Xeon 7140M dual = 217,334. `[ps=0]`
- Java SPECjbb: Intel Xeon 7350 quad-core = 437,412 — ~2x AMD 8220se. `[ps=0]`
- Java SPECjbb: AMD Opteron 8220se dual = 176,909. `[ps=0]`
- Integer SPECint_rate_2006: Intel Xeon 7140M dual = 80.6. `[ps=0]`
- Integer SPECint_rate_2006: Intel Xeon 7350 quad-core = 214 — ~2x AMD 8220se. `[ps=0]`
- Integer SPECint_rate_2006: AMD Opteron 8220se dual = 108. `[ps=0]`
- SPEC webserver 2005: Intel Xeon 7140M dual = 18,981. `[ps=0]`
- SPEC webserver 2005: Intel Xeon 7350 quad-core = 30,261. `[ps=0]`
- SPEC webserver 2005: AMD Opteron 8220se dual = 22,254. `[ps=0]`
- Intel 5000X Chipset RAS features: DIMM sparing, Memory RAID, Memory mirroring, x4 SDDC, Memory ECC, HUB interface ECC, DMA. `[ps=0]`
- Intel 5000P Chipset RAS features: DIMM sparing, Memory RAID, Memory mirroring, x4 SDDC, Memory ECC, HUB interface ECC, DMA (same as 5000X). `[ps=0]`
- Intel 5000V Chipset RAS features: DIMM sparing, Memory RAID, x4 SDDC, Memory ECC, HUB interface ECC, DMA — no memory mirroring (value-tier). `[ps=0]`
