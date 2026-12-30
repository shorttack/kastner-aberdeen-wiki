---
title: "Software AG and Digital: Spreading High-Performance Solutions Throughout The Enterprise"
slug: "study-aberdeen-1996-software-ag-digital-high-performance-solutions"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-software-ag-digital-high-performance-solutions"
author: "Aberdeen Group"
date: "1996-12-01"
pub_year: 1996
type: "market-study"
subject_domain: "RDBMS-hardware-performance"
methodology: "industry-analysis, benchmarking, competitive-profiling"
source_file: "1996 Software AG and Digital_ Spreading High-Performance Solutions Throughout The Enterprise.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 20
---

# Software AG and Digital: Spreading High-Performance Solutions Throughout The Enterprise


## Overall prescience

- **Overall verdict:** no rating, only 2 scored claims and at least 3 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.11 over 19 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.26 over 19 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates the Software AG ADABAS D RDBMS combined with Digital Equipment Corporation's 64-bit Alpha servers with Very Large Memory (VLM) technology. The study finds that VLM technology delivers 10-100x performance improvement for in-memory database operations, positioning the Software AG/Digital combination as an enterprise solution for OLTP, data marts, and application servers. Aberdeen concludes the combination meets a broad range of user needs for high-performance data management.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The 1996 Aberdeen Group study evaluated the combination of Software AG’s ADABAS D RDBMS and Digital Equipment Corporation’s 64-bit Alpha servers featuring Very Large Memory (VLM) technology [Abstract]. The research focused on how this pairing addressed enterprise needs for high-performance data management, specifically for OLTP, data marts, and application servers [Abstract]. At the time, Software AG reported fiscal 1995 revenues of over $500 million [OBS-003], while Digital had shipped more than 15,000 Alpha servers in the preceding year [OBS-004].

Key findings highlighted significant performance advantages, noting that VLM technology delivered a 10-100x improvement for in-memory database operations compared to non-VLM systems [OBS-001]. This boost was attributed to the ability of 64-bit Alpha architecture to address memory in orders of magnitude greater than the less than 1GB limit of 32-bit systems [OBS-005]. The study identified specific applications for this technology, including ultra-high-performance OLTP by keeping hot data in main memory [OBS-018], effective decision support and data marts for complex queries [OBS-019], and competitive ERP performance for systems like SAP R/3 [OBS-020]. Additionally, ADABAS D V6 supported data caches of 10 gigabytes or more [OBS-002].

The study also examined the broader strategic context, noting that Digital possessed a strong market position driven by a large installed base of VAX customers upgrading to Alpha [OBS-008] [OBS-017]. Software AG pursued a broad cross-platform strategy, making ADABAS D available on HP-UX, IBM AIX, Sun Solaris, SCO Unix, Digital Unix, Windows NT, and OS/2 [OBS-007] [OBS-016]. The combination offered cost advantages, as VLM was cheaper than adding another system or solid-state disk [OBS-006], and featured near-lights-out automated distributed-database administration with a lower cost of ownership than Oracle or DB2 [OBS-014]. Integration with mainframe systems like Oracle, ADABAS C, and DB2 was facilitated via ENTIRE networking [OBS-015].

Regarding future trends, the study forecasted that VLM technology would extend high-performance databases to broader enterprise applications, with orders-of-magnitude improvements achievable [OBS-012]. Aberdeen recommended that IS buyers consider the Software AG/Digital combination for RDBMS and VLM deployments, implying long-term viability [OBS-010]. The material states that this directional prediction proved accurate, as in-memory databases such as SAP HANA, Redis, Memcached, and VoltDB became mainstream [OBS-013].

Later outcomes for the companies involved included Digital’s acquisition by Compaq for $9.6 billion in June 1998, which was the largest computer industry merger at the time [OBS-009]. Software AG survived and grew, eventually being acquired by Silver Lake in 2023 for €2.2 billion, with plans to spin off ADABAS and Natural as an independent business in 2025 [OBS-011].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-010] Aberdeen recommends IS buyers consider Software AG/Digital for RDBMS and VLM deployments; implies long-term viability `[ps=4]`
- [OBS-006] VLM costs less than adding another system or solid-state disk; boosts topped-out SMP systems `[ps=3]`
- [OBS-002] ADABAS D V6 supports 10-gigabytes-and-over data caches `[ps=0]`
- [OBS-003] Upwards of $500 million in revenues in fiscal 1995 `[ps=0]`
- [OBS-004] More than 15,000 Alpha servers shipped in the past year `[ps=0]`
- [OBS-012] VLM technology extends high-performance database to broader enterprise applications; orders-of-magnitude improvements achievable `[ps=0]`
- [OBS-014] Near-lights-out automated distributed-database administration; lower cost of ownership than Oracle/DB2 `[ps=0]`
- [OBS-015] ADABAS D integrates with mainframe Oracle, ADABAS C, and DB2 via ENTIRE networking `[ps=0]`
- [OBS-016] Available on HP-UX, AIX, Sun Solaris, SCO Unix, Digital Unix, Windows NT, OS/2 `[ps=0]`
- [OBS-001] 10-100x performance improvement for in-memory database operations over non-VLM systems `[ps=-1]`
- [OBS-005] 32-bit architectures address less than 1GB main memory; 64-bit Alpha increases addressable memory by several orders of magnitude `[ps=-1]`
- [OBS-007] Available on HP-UX, IBM AIX, Sun Solaris, SCO Unix, Digital Unix, Windows NT, OS/2; broad cross-platform strategy `[ps=-1]`
- [OBS-008] Aberdeen implies DEC has strong market position via Alpha; large VAX install base upgrading to Alpha `[ps=-1]`
- [OBS-009] Acquired by Compaq for $9.6B in June 1998; largest computer industry merger at the time `[ps=-1]`
- [OBS-011] Software AG survived and grew; acquired by Silver Lake in 2023 for €2.2B; ADABAS & Natural being spun off as independent business in 2025 `[ps=-1]`
- [OBS-013] In-memory databases (SAP HANA 2011, Redis, Memcached, VoltDB) became mainstream; Aberdeen's directional prediction proved accurate `[ps=-1]`
- [OBS-017] Digital has large installed VAX customer base currently upgrading to Alpha `[ps=-1]`
- [OBS-018] VLM enables ultra-high-performance OLTP by keeping hot data in main memory `[ps=-1]`
- [OBS-019] VLM enables effective end-user access to larger databases with complex queries `[ps=-1]`
- [OBS-020] VLM delivers competitive advantage for ERP including SAP R/3 at medium enterprise scale `[ps=-1]`
