---
title: "Sun Microsystems Decision Warehouse"
slug: "study-aberdeen-1996-sun-microsystems-decision-warehouse"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-sun-microsystems-decision-warehouse"
author: "Aberdeen Group"
date: "1996-03-01"
pub_year: 1996
type: "market-study"
subject_domain: "data-warehousing-Unix-servers"
methodology: "industry-analysis, competitive-profiling, benchmarking, field-research"
source_file: "1996 dw Sun Microsystems Decision Warehouse pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.67
prescience_obs_count: 21
---

# Sun Microsystems Decision Warehouse


## Overall prescience

- **Overall verdict:** medium, average 3.67 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.81 over 21 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.67 over 21 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> This Aberdeen Group profile evaluates Sun Microsystems Computer Corporation's (SMCC) Decision Warehouse program, examining its UltraSPARC server architecture, SPARCstorage arrays, Solaris 2.5 SMP optimization, Database Engineering group, and partnerships with Oracle, Sybase, Informix, and other RDBMS vendors. Aberdeen concludes that SMCC has the requisite components to differentiate itself in the data warehousing market, projecting strong scalability for terabyte-class warehouses through the Enterprise Server Test Center and Competency Centers.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study evaluated Sun Microsystems Computer Corporation’s (SMCC) Decision Warehouse program, focusing on its UltraSPARC server architecture, SPARCstorage arrays, Solaris 2.5 SMP optimization, and partnerships with RDBMS vendors such as Oracle, Sybase, and Informix [OBS-001]. The analysis examined specific technical components, including the Gigaplane bus architecture, which provided 2.6 GBps bandwidth to eliminate memory and disk bottlenecks [OBS-007]. It also assessed the role of the Database Engineering group, described as a "secret weapon" due to its dedicated efforts to optimize major database products and its investment in an Enterprise Server Test Center [OBS-021].

Key findings highlighted the scalability advantages of SMCC’s infrastructure, noting that Solaris 2.5 achieved 92-97% SMP scalability with only 3-8% CPU overhead, significantly outperforming NT Server, which suffered up to 30% overhead [OBS-006]. The study emphasized the importance of storage subsystems, specifically SPARCstorage arrays with fiber channels and hot-swap features, which offered superior mean time between failures for mission-critical workloads [OBS-019]. Additionally, the report noted that SMCC’s bilateral engineering agreements with RDBMS suppliers facilitated joint optimizations, such as support for Oracle 7.3 distributed parallel query, which vendors admitted could not have been marketed without SMCC’s involvement [OBS-020].

Aberdeen forecasted that enterprise-level production data warehouses would grow 3-5x in 18 months, with sizes approaching the terabyte scale and hundreds of attached users [OBS-008]. The study predicted that production warehouses would outpace supplier capabilities unless vendors like SMCC solved scalability issues, thereby differentiating themselves in the market [OBS-009]. Aberdeen concluded that SMCC possessed the requisite components to lead in data warehousing, expecting its customers to be spared the pain of inadequate scalability through the use of Competency Centers and the Enterprise Server Test Center [OBS-011].

The material states that these predictions proved accurate, with enterprise data warehouses growing to multi-terabyte scale by 2000-2005 and petabyte-scale warehouses emerging by 2010 [OBS-010]. Regarding market position, the study notes that Sun became a leading Unix data warehouse platform through the late 1990s and early 2000s, with UltraSPARC and Solaris widely used for Oracle data warehouses [OBS-012]. However, Sun’s position weakened after 2003 as x86/Linux and commodity hardware eroded the Unix server market, leading to its acquisition by Oracle in 2010 [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-011] Aberdeen believes SMCC has requisite pieces to differentiate in data warehousing; expects Decision Warehouse customers to be 'spared the pain' of inadequate scalability `[ps=5]`
- [OBS-009] Aberdeen predicts warehouse sizes approaching terabyte with hundreds of attached users; production warehouses outpacing supplier capabilities except those (like SMCC) who solved scalability issues `[ps=3]`
- [OBS-013] NT Server scalability 'pales' vs Solaris; NT SMP overhead up to 30% vs Solaris 3-8%; Sun competes well against NT even for small warehouse/proof-of-concept `[ps=3]`
- [OBS-002] ~$7 billion FY1996 (ending June 30); commercial sales >$1.5B (at least one-third of revenue) `[ps=0]`
- [OBS-003] Storage Products Group revenues estimated >$1 billion; independent P&L unit within SMCC `[ps=0]`
- [OBS-005] SMCC invested >$10 million in Enterprise Server Test Center; tested data warehouses from 20GB pilots to 5.5TB Oracle demonstration `[ps=0]`
- [OBS-006] 92-97% SMP scalability (depending on RDBMS) as CPUs added; only 3-8% overhead per added CPU vs 15-20% for typical Unix SMP and up to 30% for NT Server `[ps=0]`
- [OBS-015] SMCC clusters support Oracle 7.3 distributed parallel query; pair of servers clustered using high-speed fiber channels; RDBMS contacts admitted product could not have been marketed without SMCC engineering involvement `[ps=0]`
- [OBS-016] UltraSPARC 64-bit delivers 2x power of prior SPARC; new high-speed servers shipping May 1996 `[ps=0]`
- [OBS-021] Aberdeen: SMCC's Database Engineering group is its 'secret weapon' — dedicated to making major database products run as fast as possible; >$10M test center investment; Solaris 2.5 SMP improvements enabled by group testing `[ps=0]`
- [OBS-001] Comprehensive data warehouse infrastructure: UltraSPARC servers + Gigaplane bus + Solaris 2.5 + SPARCstorage + Database Engineering group + RDBMS partnerships + competency centers `[ps=-1]`
- [OBS-004] 40-45% annual staff growth rate for past 3 years; expects to continue; Sun ranked top 3 in customer satisfaction North America, Europe, Asia `[ps=-1]`
- [OBS-007] 2.6 GBps system bus; thin boards with dual CPUs + memory (up to 2GB/board) + high-speed I/O channels; parallel CPU/I/O/network interconnections approaching mainframe speeds `[ps=-1]`
- [OBS-008] Enterprise-level production data warehouses grow 3-5x in 18 months; majority >100GB now moving from pilot to full implementation; handful already over terabyte `[ps=-1]`
- [OBS-010] Prediction proved accurate: enterprise data warehouses grew to multi-terabyte scale by 2000-2005; petabyte-scale warehouses emerged by 2010 (Teradata, Netezza, then Hadoop). Scalability became the defining vendor differentiator as Aberdeen predicted. `[ps=-1]`
- [OBS-012] Sun became a leading Unix data warehouse platform through the late 1990s-early 2000s; UltraSPARC/Solaris widely used for Oracle data warehouses. Sun's position weakened after 2003 as x86/Linux and commodity hardware eroded Unix server market; acquired by Oracle 2010. `[ps=-1]`
- [OBS-014] Hot-swap disk modules, fans, power supplies; 4.2GB drives (3.5 inch backplane); industry-standard fiber channels; RAS Customer Action Team for storage issues; superior MTBF vs competitors `[ps=-1]`
- [OBS-017] 2.6 GBps Gigaplane bus eliminates memory/disk bottleneck; multiple parallel CPU/I/O/network interconnections; exceeds anything available in comparable Unix systems `[ps=-1]`
- [OBS-018] Solaris 2.5 fine-tuned for multiprocessor; threaded I/O and networking; constant query response time as dataset and user count grow; 3-8% CPU overhead (vs up to 30% for NT) `[ps=-1]`
- [OBS-019] SPARCstorage arrays with fiber channels; hot-swap HA features; superior MTBF; mission-critical grade I/O; sequential access optimized for data warehouse workloads `[ps=-1]`
- [OBS-020] Bilateral engineering agreements with Oracle/Sybase/Informix; joint competency centers; bilateral optimization giving both SMCC and RDBMS supplier code improvements; classified as 'secret weapon' `[ps=-1]`
