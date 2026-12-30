---
title: "Informix and Silicon Graphics Reach New TPC-C SMP High-Water Mark"
slug: "study-1997-informix-and-silicon-graphics-reach-98e6ea"
page_type: "study"
tags: ["type/study", "collection/Benchmark Analysis / Product Profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-informix-and-silicon-graphics-reach-98e6ea"
author: "Aberdeen Group"
date: "1997-07-01"
pub_year: 1997
type: "Benchmark Analysis / Product Profile"
subject_domain: "Database Performance / OLTP"
methodology: "Benchmark analysis; vendor data; TPC-C results interpretation"
source_file: "1997 Informix and Silicon Graphics Reach New TPC-C SMP High-Water Mark ppr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 3.2
prescience_obs_count: 25
---

# Informix and Silicon Graphics Reach New TPC-C SMP High-Water Mark


## Overall prescience

- **Overall verdict:** medium, average 3.20 of 5 on 5 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.68 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.32 over 25 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group analyzes the Informix-OnLine 7.3 / SGI Origin2000 TPC-C result of 25,309.20 tpmC at $139.04/tpmC — the highest non-clustered SMP result and second overall at the time. The profile documents benchmark configuration details including 28-way 195-MHz MIPS R10000 SMP, 13 GB RAM, 576 SCSI disks, and 21,500 SGI client workstations. Aberdeen argues the result signals SGI as a serious OLTP contender, validates Informix's return to benchmark leadership, and proves 64-bit VLM architectures deliver superior OLTP performance.


_Published 1997, author **Aberdeen Group**, type **Benchmark Analysis / Product Profile**._


## Summary

The Aberdeen Group study analyzed the TPC-C benchmark performance of Informix-OnLine 7.3 running on Silicon Graphics (SGI) Origin2000 hardware [Abstract]. The configuration achieved a score of 25,309.20 tpmC at a price-performance ratio of $139.04 per tpmC, with a total system price of $3,519,012 [OBS-001][OBS-002][OBS-003]. This setup utilized 28 64-bit 195-MHz MIPS R10000 CPUs, 13 gigabytes of main memory, 2.4237 terabytes of disk storage across 576 SCSI adapters, and 21,500 SGI client workstations [OBS-006][OBS-007][OBS-008][OBS-009]. The result was ranked as the second highest overall among all TPC-C results at the time and the highest for non-clustered SMP systems [OBS-024].

The analysis positioned SGI as a serious contender in high-end commercial OLTP markets, achieved through partnerships with RDBMS vendors [OBS-010][OBS-023]. It validated Informix’s return to benchmark leadership, establishing its claim for high-end performance in 1997 [OBS-012][OBS-013]. The study argued that 64-bit hardware with Virtual Lookaside Memory (VLM) provided superior and usable OLTP results compared to 32-bit architectures, noting that the 28-way SMP configuration demonstrated effective non-clustered scaling [OBS-014][OBS-016][OBS-025]. Additionally, BEA Tuxedo 6.1 CFS was validated as a performance enhancer for this large SMP benchmark [OBS-019].

The material states that systems handling over 10,000 simultaneous users could meet the data-access needs of most enterprises [OBS-017]. It also forecasted that more performance-increasing benchmarks would be expected from Informix and SGI [OBS-021]. However, this wave of future benchmarks saw limited follow-through, as Informix’s accounting scandal and SGI’s commercial difficulties curtailed further benchmark activity [OBS-022].

Regarding later outcomes, the study notes that 64-bit architecture became a universal standard by 2003-2005, and VLM proved critical for in-memory databases such as SAP HANA and Exadata [OBS-015]. The prediction regarding end-user scalability was confirmed as conservative, with modern OLTP systems routinely handling over 100,000 concurrent users [OBS-018]. SGI gained some commercial traction between 1997 and 2001 but subsequently declined, filing for Chapter 11 bankruptcy in 2006 and 2009 before its assets were sold to Rackable for $42.5 million [OBS-011]. Informix’s benchmark leadership was undermined by an accounting fraud scandal in 1997 [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-021] More performance-increasing benchmarks expected from Informix and SGI `[ps=4]`
- [OBS-010] SGI is now a serious player in high-end commercial OLTP markets `[ps=3]`
- [OBS-014] 64-bit hardware with VLM yields superior and usable OLTP results vs 32-bit architectures `[ps=3]`
- [OBS-016] SMP technology has plenty of room for improvement; 28-way shows effective non-clustered scaling `[ps=3]`
- [OBS-025] Continues to deliver outstanding benchmark results; 28-way SMP efficiency demonstrated `[ps=3]`
- [OBS-001] 25309.20 `[ps=0]`
- [OBS-002] $139.04 per tpmC `[ps=0]`
- [OBS-003] $3519012 `[ps=0]`
- [OBS-004] 6842.70 tpmC at $100/tpmC `[ps=0]`
- [OBS-005] 13646.17 tpmC at $277/tpmC `[ps=0]`
- [OBS-006] 28 64-bit 195-MHz MIPS R10000 CPUs `[ps=0]`
- [OBS-007] 13 gigabytes main memory `[ps=0]`
- [OBS-008] 2.4237 terabytes (576 4.2-GB SCSI disk adapters) `[ps=0]`
- [OBS-009] 21500 Silicon Graphics workstations `[ps=0]`
- [OBS-017] Systems handling >10000 simultaneous users can meet data-access needs of most enterprises `[ps=0]`
- [OBS-019] Tuxedo 6.1 CFS validated as performance enhancer for large SMP benchmark `[ps=0]`
- [OBS-024] Second overall among all TPC-C results; highest non-clustered SMP result `[ps=0]`
- [OBS-011] SGI gained some commercial traction 1997-2001 but subsequently declined; filed Chapter 11 bankruptcy 2006 and 2009; assets sold to Rackable for $42.5M `[ps=-1]`
- [OBS-012] New result establishes Informix leadership claim for 1997 high-end performance `[ps=-1]`
- [OBS-013] Informix benchmark leadership proven by TPC-C result but accounting fraud scandal (1997) undermined company `[ps=-1]`
- [OBS-015] Confirmed: 64-bit became universal standard by 2003-2005; VLM critical for in-memory databases (SAP HANA, Exadata) `[ps=-1]`
- [OBS-018] Confirmed: modern OLTP systems routinely handle 100K+ concurrent users; prediction was conservative `[ps=-1]`
- [OBS-020] 64-bit field previously dominated by DEC with Sun as newer entrant `[ps=-1]`
- [OBS-022] Limited follow-through; Informix accounting scandal and SGI commercial difficulties curtailed benchmark activity `[ps=-1]`
- [OBS-023] SGI entering high-end commercial OLTP via partnership with RDBMS vendors `[ps=-1]`
