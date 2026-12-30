---
title: "Can Parallel-Scalable RDBMSs Break the Downsizing Logjam?"
slug: "study-informdsa-9f8bcf"
page_type: "study"
tags: ["type/study", "collection/consulting-report"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "informdsa-9f8bcf"
author: "Peter S. Kastner / Aberdeen Group"
date: "1995"
pub_year: 1995
type: "consulting-report"
subject_domain: "database technology; parallel computing; RDBMS architecture"
methodology: "expert-analysis; vendor briefing"
source_file: "InformDSA.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.0
prescience_obs_count: 20
---

# Can Parallel-Scalable RDBMSs Break the Downsizing Logjam?


## Overall prescience

- **Overall verdict:** medium, average 4.00 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.75 over 20 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.15 over 20 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group analysis arguing that parallel-scalable RDBMS technology can resolve the 'downsizing logjam' caused by exploding information demand. Covers SMP, cluster and MPP architectures; fine-grain multiprocessor support; parallel administration; dynamic resource scalability; and selection criteria for parallel-scalable RDBMSs. 23-slide deck used in Informix sales training.


_Published 1995, author **Peter S. Kastner / Aberdeen Group**, type **consulting-report**._


## Summary

The 1995 Aberdeen Group study examined whether parallel-scalable relational database management systems (RDBMS) could resolve the "downsizing logjam" created by exploding information demand [OBS-001]. The analysis covered various hardware architectures, including symmetric multiprocessing (SMP), clusters, and massively parallel processing (MPP), as well as software capabilities such as fine-grain multiprocessor support and parallel administration [OBS-004]. The report identified key drivers of information demand, including online transaction processing, production queries, new client-server applications, desktop automation, and ad hoc queries [OBS-009].

Key findings indicated that while SMP was the most prevalent hardware architecture at the time, it faced limitations such as coarse-grain multiprocessor support, administration bottlenecks, and poor scaleup [OBS-002]. In contrast, parallel-scalable RDBMS technology offered benefits such as improved performance, increased robustness and availability, lower-cost configurations, and improved scalability [OBS-019]. The study characterized this technology as equivalent to a free hardware upgrade and noted that RDBMS leaders were beginning to roll out these solutions [OBS-007]. The technology aimed to provide excellent cost-performance, scalability, availability, fast response, open infrastructure, development tools, and easy administration [OBS-013].

The study forecasted that SMP would remain the dominant architecture in the immediate future, with clusters and MPP expected to follow soon after 1995 [OBS-005]. It further predicted that SMP would still be maturing five years later, around the year 2000 [OBS-016]. The report advised information systems professionals to take a hard look at parallel-scalable solutions immediately to address these evolving needs [OBS-003].

 The study also outlined selection criteria for these systems, including hardware adaptation, parallelization breadth, benchmarks, and administration capabilities [OBS-008]. It detailed specific parallel administration capabilities such as bulk loading and unloading, backup and recovery, index building, mass updates, and alter/reorg operations [OBS-012]. Additionally, the report described a four-tier distributed computing model consisting of PC/workstation, PC LAN server, division/department, and massively parallel tiers [OBS-020].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-003] IS should take hard look at parallel-scalable solutions now `[ps=5]`
- [OBS-005] SMP now; clusters and MPP soon (post-1995) `[ps=5]`
- [OBS-016] SMP will still be maturing in 5 years (i.e., ~2000) `[ps=5]`
- [OBS-002] Coarse-grain multiprocessor support; administration bottlenecks; poor scaleup `[ps=3]`
- [OBS-007] Parallel-scalable RDBMS equivalent to free hardware upgrade `[ps=3]`
- [OBS-015] Personnel downsizing; improved computer literacy; increased job productivity; users as decision makers `[ps=3]`
- [OBS-001] 3x-5x by late 1990s `[ps=0]`
- [OBS-006] unknown `[ps=0]`
- [OBS-009] OLTP; production queries; new C-S apps; desktop automation; ad hoc queries `[ps=0]`
- [OBS-012] Bulk loading/unloading; backup/recovery; index building; mass updates; alter/reorg `[ps=0]`
- [OBS-017] unknown `[ps=0]`
- [OBS-018] Correct decision on 1000 red summer dresses drops directly to bottom line `[ps=0]`
- [OBS-004] SMP is today's most prevalent hardware architecture `[ps=-1]`
- [OBS-008] Hardware adaptation (SMP/cluster/MPP); parallelization breadth; benchmarks; administration `[ps=-1]`
- [OBS-010] Fine-grain multiprocessor; parallel admin; dynamic resource scalability; batch speedup `[ps=-1]`
- [OBS-011] Many microprocessors; lots of memory; fast I/O buses; intelligent controllers; Unix `[ps=-1]`
- [OBS-013] Excellent cost-performance; scalability; availability; fast response; open infra; dev tools; easy admin `[ps=-1]`
- [OBS-014] Parallel-scalable RDBMS technology now being rolled out by RDBMS leaders `[ps=-1]`
- [OBS-019] Improved performance; increased robustness/availability; lower-cost configuration; improved scalability `[ps=-1]`
- [OBS-020] Four tiers: PC/workstation; PC LAN server; division/department; massively parallel `[ps=-1]`
