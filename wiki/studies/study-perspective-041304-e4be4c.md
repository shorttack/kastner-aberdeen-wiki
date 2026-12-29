---
title: "Intel's Itanium: Ready and Desirable for Mainframe-Class Workloads"
slug: "study-perspective-041304-e4be4c"
page_type: "study"
tags: ["type/study", "collection/topic-analysis"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "perspective-041304-e4be4c"
author: "Peter S. Kastner"
date: "2004-01-01"
pub_year: 2004
type: "topic-analysis"
subject_domain: "Enterprise Computing / Server Platforms / Mainframe Migration"
methodology: "Q1-2004 in-depth qualitative interviews with U.S., European, and Asian users; quantitative survey of 98 qualified mainframe users"
source_file: "Perspective 041304.doc"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.12
prescience_obs_count: 20
---

# Intel's Itanium: Ready and Desirable for Mainframe-Class Workloads


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=2.95 over 19 usable obs (1 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=2.74 over 19 usable obs (1 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This Aberdeen Perspective piece evaluates whether Intel Itanium 2-based platforms can handle mainframe-class workloads and compares them to IBM zSeries mainframes. Drawing on Q1-2004 interviews and a survey of 98 mainframe users, the paper concludes that Itanium platforms are not only capable but in many cases desirable: users report superior performance/scalability, lower TCO, greater flexibility, and comparable robustness. Key findings include that ~40% of mainframe users are open to shifting to Itanium-based platforms; Xeon handles migrated mainframe workloads already in production; COBOL/FORTRAN/DB2 migration is surprisingly straightforward; and CICS/DL1/assembler migration requires significant effort. Aberdeen recommends 'surround, offload, or migrate' strategies over full 'replace' initiatives.


_Published 2004, author **Peter S. Kastner**, type **topic-analysis**._


## Summary

This 2004 Aberdeen Group study, authored by Peter S. Kastner, evaluates the capability of Intel Itanium 2-based platforms to handle mainframe-class workloads in comparison to IBM zSeries mainframes [Abstract]. The analysis draws on interviews conducted in the first quarter of 2004 and a survey of 98 qualified mainframe users [Abstract, OBS-017]. The research concludes that Itanium platforms are not only capable but often desirable, offering superior performance and scalability, lower total cost of ownership, greater flexibility, and robustness comparable to traditional mainframes [Abstract].

Key findings indicate that approximately 40% of mainframe users are open to shifting to Itanium-based platforms, with many looking to offload or surround their existing mainframes [OBS-001] [OBS-002]. The study notes that Xeon-based solutions for migrated mainframe workloads were already in production for over a year, while Itanium 2 demonstrated performance superior to Xeon and comparable to or better than mainframes [OBS-004] [OBS-003]. Migration efforts for COBOL, FORTRAN, and DB2 were found to be straightforward and requiring no code changes, whereas migrating CICS, DL1, and assembler required significant but doable effort [OBS-005] [OBS-006]. Additionally, DB2 on Intel multiprocessor systems was identified as more cost-effective than mainframe VM-based allocation, particularly for CPU-intensive workloads such as batch processing, data warehousing, and analytics [OBS-020] [OBS-009].

The study highlights that the Itanium ecosystem had matured by early 2004, with nearly all major enterprise business applications supporting the platform and customers already in production [OBS-018]. In contrast, AMD Opteron was viewed as less real-world-tested, and Linux on mainframe was assessed as less manageable and performant [OBS-011] [OBS-012]. While mainframe hardware and software licensing were perceived as more expensive than open systems, IBM was increasingly discounting mainframe prices [OBS-008] [OBS-007]. Aberdeen recommended strategies of surrounding, offloading, or migrating workloads rather than full replacement, citing cultural resistance and long implementation times associated with the replace strategy [OBS-013] [OBS-016].

The material contains a forecast that Itanium will increasingly host former mainframe workloads [OBS-014]. The study notes that most success stories for these migrations were just reaching production in the first quarter of 2004 [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-016] Replace strategy has cultural resistance and long implementation time `[ps=5]`
- [OBS-006] Significant but doable `[ps=4]`
- [OBS-009] Largest payback: CPU-intensive workloads (batch, data warehousing, analytics) `[ps=3.5]`
- [OBS-010] More scalable, more cost-effective, more flexible, smaller footprint, more programmer-productive `[ps=3]`
- [OBS-020] DB2 on Intel multiprocessor more cost-effective than mainframe VM-based allocation `[ps=3]`
- [OBS-003] Itanium 2 superior to Xeon; comparable or superior to mainframe `[ps=2.5]`
- [OBS-005] Straightforward; no code changes required `[ps=2]`
- [OBS-014] Itanium will increasingly host former mainframe workloads `[ps=2]`
- [OBS-001] ~40% of mainframe users `[ps=0]`
- [OBS-011] AMD Opteron seen as less real-world-tested `[ps=0]`
- [OBS-012] Linux on mainframe less manageable and less performant `[ps=0]`
- [OBS-015] [UNVERIFIED] `[ps=0]`
- [OBS-017] 98 qualified mainframe users surveyed `[ps=0]`
- [OBS-002] 40% looking to offload or surround mainframes `[ps=-1]`
- [OBS-004] Xeon-based mainframe solutions already in production 1+ years `[ps=-1]`
- [OBS-007] IBM increasingly discounting mainframe prices `[ps=-1]`
- [OBS-008] Mainframe hardware + software licensing perceived as more expensive than open systems `[ps=-1]`
- [OBS-013] Surround / Offload / Replace / Migrate `[ps=-1]`
- [OBS-018] Itanium ecosystem matured; nearly all major EBAs support Itanium with customers in production `[ps=-1]`
- [OBS-019] Most success stories just reaching production in Q1-2004 `[ps=-1]`
