---
title: "Debunking the NT/SMP Scalability Myth"
slug: "study-aberdeen-1996-debunking-ntsmp-scalability-myth"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-debunking-ntsmp-scalability-myth"
author: "Aberdeen Group"
date: "1996-11-26"
pub_year: 1996
type: "white-paper"
subject_domain: "server-computing"
methodology: "industry-analysis, benchmarking, competitive-profiling"
source_file: "1996 debunking NTSMP scalability myth.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.12
prescience_obs_count: 24
---

# Debunking the NT/SMP Scalability Myth


## Overall prescience

- **Overall verdict:** medium, average 4.12 of 5 on 8 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.00 over 24 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.12 over 24 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group's November 1996 Viewpoint argues that IS decision-makers should reconsider Windows NT's SMP scalability limitations, framing them as a deliberate Microsoft market strategy rather than an engineering constraint. Using TPC-C benchmark data, Aberdeen demonstrates that 4-way NT servers had already reached mid-range performance levels (6,712 tpmC at $65/tpmC), and projects NT will achieve 16,000 tpmC on 4-way platforms by 1998 while NT performance clusters will exceed 20,000 tpmC by early 1999. The study positions NT as an irresistible force in the mid-range server market based on price/performance momentum.


_Published 1996, author **Aberdeen Group**, type **white-paper**._


## Summary

The 1996 Aberdeen Group study examined the scalability of Windows NT in symmetric multiprocessing (SMP) environments, arguing that perceived limitations were deliberate market strategies by Microsoft rather than engineering constraints [OBS-017]. The analysis focused on the mid-range server market, noting that 90% of servers sold were four-processor-or-less systems [OBS-001]. It categorized server tiers by performance, defining workgroup servers as under 2,500 tpmC, mid-range servers between 2,500 and 15,000 tpmC, and enterprise servers above 15,000 tpmC [OBS-011][OBS-012][OBS-013].

Key findings highlighted significant improvements in NT performance and efficiency. By November 1996, 4-way NT servers achieved 6,712 tpmC at $65 per tpmC, a substantial increase from 2,454 tpmC at $242 per tpmC in November 1995 [OBS-002][OBS-003]. Scaling efficiency varied by vendor experience, ranging from 50% for PC vendors to approximately 90% for enterprise-experienced vendors like NCR [OBS-006][OBS-007]. The study identified Microsoft’s strategy as a three-phase approach: maximizing 4-way performance, continuing SMP non-aggressively, and targeting the high-end via performance clustering [OBS-009]. It also noted that while hardware tuning was progressing, application tuning would become the next bottleneck [OBS-022], and that IS managers prioritized reliability over performance in mission-critical environments [OBS-023].

The study projected that 4-way NT servers would reach 11,000 to 16,000 tpmC by the end of 1998 [OBS-014]. It forecasted that NT performance clusters, consisting of two 4-way servers, would exceed 20,000 tpmC by early 1999 [OBS-016]. Additionally, it predicted that well-scaling 8-way NT servers would arrive by early 1997 [OBS-018] and that more than 100,000 NT high-availability servers would be sold by the end of 1998 [OBS-015]. The release of MSCS (Wolfpack) in Q4 1997 was cited as occurring as predicted [OBS-020].

Regarding outcomes, the material states that Compaq and Microsoft exceeded 16,000 tpmC on 4-way NT by 1998, verifying the earlier performance prediction [OBS-019]. Furthermore, Windows 2000 and 2003 Server became the market leaders in the mid-range segment by 2002, while Unix share declined by 3 percentage points according to IDC [OBS-021].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-010] HA clusters first (1997 Wolfpack), then performance clusters (late 1997 to 1999) `[ps=5]`
- [OBS-023] Performance is secondary to reliability in mission-critical environments `[ps=5]`
- [OBS-014] 4-way NT servers will reach 11,000-16,000 tpmC range by end of 1998 `[ps=4]`
- [OBS-016] NT performance clusters (two 4-way servers) will exceed 20,000 tpmC by early 1999 `[ps=4]`
- [OBS-017] NT/SMP scalability should no longer prevent adoption of NT in enterprise; NT will dominate mid-range `[ps=4]`
- [OBS-018] NT 8-way servers that scale well are imminent; probably by early 1997 `[ps=4]`
- [OBS-022] Applications tuning to take advantage of NT SMP will be the next bottleneck after hardware is tuned `[ps=4]`
- [OBS-009] 3-phase: (1) Maximize 4-way performance, (2) Continue SMP non-aggressively, (3) High-end via performance clustering `[ps=3]`
- [OBS-002] 2,454 tpmC at $242/tpmC (Compaq 4-way Intel) `[ps=0]`
- [OBS-003] 6,712 tpmC at $65/tpmC (4-way NT Server 4.0 / SQL Server 6.5) `[ps=0]`
- [OBS-004] >20,000 tpmC at $305/tpmC (AlphaServer 5/35) `[ps=0]`
- [OBS-005] >20,000 tpmC at $396/tpmC `[ps=0]`
- [OBS-008] Sequent: 28 processors; sold 14-processor NT systems; NCR: 16 processors `[ps=0]`
- [OBS-012] 2,500-15,000 tpmC; HP 9000, DEC AlphaServer, IBM RS/6000, AS/400, Sun Ultra `[ps=0]`
- [OBS-015] More than 100,000 NT/HA servers will have been sold by end 1998 `[ps=0]`
- [OBS-019] Compaq/Microsoft exceeded 16,000 tpmC on 4-way NT by 1998; prediction verified `[ps=0]`
- [OBS-001] 90% of all servers sold are 4-processor-or-less `[ps=-1]`
- [OBS-006] ~90% utilization across 4 processors on NT 4.0 `[ps=-1]`
- [OBS-007] 50% (PC vendors learning) to 90% (enterprise-experienced SMP vendors) `[ps=-1]`
- [OBS-011] <2,500 tpmC; file read/write/print activities `[ps=-1]`
- [OBS-013] >15,000 tpmC; DEC 32-way AlphaServer, HP 48-way EPS30; up to 50,000 tpmC for heaviest OLTP `[ps=-1]`
- [OBS-020] Microsoft released MSCS (Wolfpack) in Windows NT 4.0 Enterprise Edition in Q4 1997 as predicted `[ps=-1]`
- [OBS-021] Windows 2000/2003 Server became market leader in mid-range by 2002; Unix declined by 3 percentage points per IDC `[ps=-1]`
- [OBS-024] Many IS managers claim today's NT tpmC >6,750 rivals computing power of their existing mainframe systems `[ps=-1]`
