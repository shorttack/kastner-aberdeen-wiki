---
title: "New LIMD Technology: Speed Plus Real-World Experience"
slug: "study-aberdeen-1995-limd-technology"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1995-limd-technology"
author: "Aberdeen Group"
date: "1995-12-01"
pub_year: 1995
type: "market-study"
subject_domain: "database-performance-technology"
methodology: "industry-analysis,benchmarking,field-research"
source_file: "1995-New-LIMD-Technology_-Speed-Plus-Real-World-Experience-1995-8.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 52
---

# New LIMD Technology: Speed Plus Real-World Experience


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.38 over 52 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.38 over 52 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Technology Viewpoint analyzing Large-Scale In-Memory Database (LIMD) technology, examining how 64-bit architectures and large main memories deliver 10-100x performance improvements for data warehousing, OLTP, and decision support.


_Published 1995, author **Aberdeen Group**, type **market-study**._


## Summary

The 1995 Aberdeen Group study examined Large-Scale In-Memory Database (LIMD) technology, analyzing how 64-bit architectures and large main memories delivered performance improvements for data warehousing, OLTP, and decision support [Abstract]. The research identified that the 32-bit memory ceiling was 2 gigabytes, whereas LIMD required a minimum memory threshold of 5 gigabytes [OBS-008] [OBS-007]. The study projected performance improvements ranging from 10 to 100 times [OBS-005] [OBS-006], with real-world tests showing speedups between 20 and 40 times [OBS-013] [OBS-014]. Specific benchmarks included a 105-times speedup for 5-way joins [OBS-015], support for up to 10,000 concurrent users on a single server [OBS-016], and backup throughput of 100 GB per hour [OBS-017].

The study forecast that a new wave of LIMD performance improvements, reaching up to an order of magnitude, would arrive over the next two years as ISV applications were rewritten for LIMD architectures [OBS-049]. It also implied that as 64-bit platforms became available, LIMD would transition from a specialty solution to a mainstream enterprise database platform for workloads exceeding the 32-bit memory ceiling [OBS-051]. The material noted a 7-fold increase in large databases [OBS-002], with the count of databases over 100GB growing from 0 to 100 [OBS-003] [OBS-004].

Regarding outcomes, Sybase System 11 and Oracle 7.x/8.x updates delivered significant memory-optimized improvements between 1996 and 1998 [OBS-050]. The 64-bit Alpha/Oracle combination held TPC-C records, achieving a score of 11,456 tpmC at a price-performance of 286 USD per tpmC [OBS-018] [OBS-019]. Digital Alpha systems demonstrated TPC-C scores ranging from 10,000 to 12,000 tpmC [OBS-011] [OBS-012], while non-LIMD systems faced a scaling ceiling of 5,000 tpmC [OBS-010]. In contrast, LIMD systems achieved 1,300 tpmC per GB [OBS-009].

By 1998-2000, 64-bit Unix platforms such as DEC Alpha, IBM AIX, and HP-UX became the standard for enterprise RDBMS, with Windows 64-bit servers following later [OBS-052]. By the year 2000, multi-GB main memory databases were standard for OLTP and data warehousing [OBS-052]. Although performance improvements were confirmed, the distinct category of LIMD was absorbed into mainstream RDBMS architecture by the late 1990s [OBS-050]. The material identifies SAP HANA, released in 2011, as the ultimate realization of the LIMD concept with in-memory RDBMS as primary [OBS-052]. Hardware specifications cited included the Alpha 8200 with a maximum of 6 GB memory and 6 CPUs, and the Alpha 8400 with 14 GB maximum memory [OBS-020] [OBS-021] [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-051] Study implied that as 64-bit platforms became available, LIMD would transition from specialty to mainstream for database workloads exceeding 32-bit memory ceiling `[ps=4]`
- [OBS-050] Sybase System 11 and Oracle 7.x/8.x updates delivered significant memory-optimized improvements in 1996-1998. 64-bit Alpha/Oracle combination held TPC-C records. Performance improvements were confirmed but LIMD as distinct category was absorbed into mainstream RDBMS architecture by late 1990s. `[ps=3]`
- [OBS-052] 64-bit Unix (DEC Alpha, IBM AIX, HP-UX) became standard for enterprise RDBMS by 1998-2000. Windows 64-bit server followed later. By 2000, multi-GB main memory databases were standard for OLTP and data warehousing. SAP HANA (2011) is ultimate realization of LIMD concept with in-memory RDBMS as primary paradigm. `[ps=3]`
- [OBS-049] Aberdeen forecast up to order-of-magnitude performance improvements arriving over next 2 years as ISV applications were rewritten for LIMD architectures `[ps=1]`
- [OBS-002] 7 fold-increase `[ps=0]`
- [OBS-003] 0 count `[ps=0]`
- [OBS-004] 100 count `[ps=0]`
- [OBS-005] 10 x-times `[ps=0]`
- [OBS-006] 100 x-times `[ps=0]`
- [OBS-007] 5 gigabytes `[ps=0]`
- [OBS-008] 2 gigabytes `[ps=0]`
- [OBS-009] 1300 tpmC-per-GB `[ps=0]`
- [OBS-010] 5000 tpmC `[ps=0]`
- [OBS-011] 10000 tpmC `[ps=0]`
- [OBS-012] 12000 tpmC `[ps=0]`
- [OBS-013] 20 x-times `[ps=0]`
- [OBS-014] 40 x-times `[ps=0]`
- [OBS-015] 105 x-times `[ps=0]`
- [OBS-016] 10000 users `[ps=0]`
- [OBS-017] 100 GB-per-hour `[ps=0]`
- [OBS-018] 11456 tpmC `[ps=0]`
- [OBS-019] 286 USD-per-tpmC `[ps=0]`
- [OBS-020] 6 gigabytes `[ps=0]`
- [OBS-021] 14 gigabytes `[ps=0]`
- [OBS-022] 6 CPUs `[ps=0]`
