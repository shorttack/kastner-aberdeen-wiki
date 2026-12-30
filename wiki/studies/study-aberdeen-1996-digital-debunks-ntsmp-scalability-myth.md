---
title: "Digital Debunks the NT/SMP Scalability Myth"
slug: "study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-digital-debunks-ntsmp-scalability-myth"
author: "Aberdeen Group"
date: "1996-11-22"
pub_year: 1996
type: "market-study"
subject_domain: "server-computing-NT-SMP"
methodology: "industry-analysis, benchmarking, competitive-profiling"
source_file: "1996 Digital Debunks the NT_SMP Scalability Myth 1996.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "low"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 2.94
prescience_obs_count: 26
---

# Digital Debunks the NT/SMP Scalability Myth


## Overall prescience

- **Overall verdict:** low, average 2.94 of 5 on 8 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.50 over 26 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.23 over 26 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This Aberdeen Group Market Viewpoint (Volume 9, Number 22, November 22, 1996) argues that IT decision-makers should reconsider the widespread belief that Windows NT Server lacks SMP scalability beyond four processors. Using Transaction Processing Council TPC-C benchmark data, Aberdeen demonstrates that Digital Equipment Corporation's 4-way Pentium Pro server achieves 6,712 tpmC at $65/tpmC, outperforming established midrange Unix and proprietary servers at a fraction of the cost. Aberdeen concludes that Microsoft's real strategy is performance clustering, not 8-way SMP scaling, and that Digital is optimally positioned to lead the NT midrange server market.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

This 1996 Aberdeen Group study examined the scalability of Windows NT Server, specifically challenging the prevailing belief that the operating system lacked symmetric multiprocessing (SMP) scalability beyond four processors [OBS-010]. The analysis utilized Transaction Processing Council TPC-C benchmark data to compare Digital Equipment Corporation’s 4-way Pentium Pro server against established midrange Unix and proprietary systems [OBS-001]. The study found that Digital’s system achieved 6,712 tpmC at a cost of $65/tpmC, outperforming competitors such as Compaq, IBM, and HP in both performance and price efficiency [OBS-001] [OBS-002] [OBS-003] [OBS-004] [OBS-005] [OBS-006]. Aberdeen attributed this pricing advantage to manufacturing economies of scale and the use of Internet-technology transaction handling, which eliminated the need for expensive Tuxedo front-ends [OBS-016].

The report concluded that Microsoft’s strategy focused on performance clustering rather than scaling SMP to eight or more processors, viewing limits beyond four-way SMP as a deliberate market economics decision rather than an engineering constraint [OBS-011] [OBS-014]. Consequently, Aberdeen identified Digital as optimally positioned to lead the NT midrange server market due to its heritage in clustering since the 1980s and its tight alliance with Microsoft [OBS-012] [OBS-015] [OBS-013]. The study noted that while 8-way and higher NT systems existed, they were high-margin, low-volume solutions primarily used for decision support and data warehousing, constrained by the 32-bit architecture of NT at the time [OBS-023] [OBS-024].

Aberdeen forecasted that 4-way NT server speeds would double or triple by the end of 1998, reaching a range of 11,000 to 16,000 tpmC [OBS-017]. The material states that this prediction was substantially correct, as 4-way Pentium II/Xeon NT servers exceeded 15,000 tpmC by 1998, although Digital was acquired by Compaq in January 1998 before fully realizing this leadership [OBS-018]. Additionally, the study projected that more than 100,000 NT high-availability and performance clusters would be deployed by the end of 1999, with performance clusters exceeding 20,000 tpmC by early 1999 [OBS-019].

Regarding the cluster deployment forecast, the material indicates that while Microsoft Cluster Service shipped in 1997 and high-availability clustering was widely adopted by 1999, the adoption of performance clustering was slower than the 100,000-unit projection [OBS-020]. The study also noted that Digital did not achieve independent NT market leadership, as it was acquired by Compaq for $9.6 billion in January 1998, with its NT product line and expertise absorbed into the larger company [OBS-022]. Finally, the report acknowledged that NCR had successfully scaled NT on sixteen processors, contrasting with the general market focus on 4-way systems [OBS-025].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-017] 4-way NT servers will at least double and perhaps triple in speed by year-end 1998, reaching 11,000-16,000 tpmC range `[ps=4]`
- [OBS-009] 2,000 to 15,000 tpmC (midrange); below 2,500 tpmC (workgroup); above 15,000 tpmC (high-end/enterprise) `[ps=3]`
- [OBS-011] Three-pronged: (1) maximize 4-way performance via CPU tuning; (2) continue limited SMP beyond 4-way; (3) pursue high-end via performance clustering (Wolfpack) `[ps=3]`
- [OBS-012] Build highly-tuned 4-way NT servers and performance clusters to capture large midrange market segments; Microsoft-aligned `[ps=3]`
- [OBS-019] More than 100,000 NT high-availability/performance clusters deployed by year-end 1999; NT performance clusters exceed 20,000 tpmC by early 1999 `[ps=3]`
- [OBS-023] 8-way and beyond NT systems: high-margin, low-volume; primarily for decision support, data warehousing, and consolidation servers `[ps=3]`
- [OBS-014] NT scalability limits beyond 4-way are not engineering-based but are a deliberate market economics decision by Microsoft `[ps=2.5]`
- [OBS-016] Digital's $65/tpmC pricing driven by manufacturing economies of scale plus Internet-technology transaction handling that eliminates expensive Tuxedo front-end `[ps=2]`
- [OBS-001] 6,712 tpmC at $65/tpmC (NT, 4-way Pentium Pro, Microsoft SQL Server) `[ps=0]`
- [OBS-002] 6,671 tpmC at $90/tpmC (NT, 4-way, Microsoft SQL Server) `[ps=0]`
- [OBS-003] 8,311 tpmC at $95/tpmC (UnixWare, 4-way, Sybase SQL Server with Tuxedo) `[ps=0]`
- [OBS-004] 5,774 tpmC at $198/tpmC (AIX, 8-way, Sybase SQL Server) `[ps=0]`
- [OBS-005] 4,939 tpmC at $232/tpmC (HP/UX, 4-way, Oracle 7) `[ps=0]`
- [OBS-006] 1,496 tpmC at $320/tpmC (OS/400, 1-CPU, DB2/400) `[ps=0]`
- [OBS-007] Exceeds 30,000 tpmC (Unix-based AlphaServer clusters) `[ps=0]`
- [OBS-008] 2,400 tpmC at $242/tpmC (Compaq ProLiant Intel-based) `[ps=0]`
- [OBS-021] Making a Digital NT server decision should prove irresistible to many IT decision makers; Aberdeen expects Digital to lead NT midrange charge `[ps=0]`
- [OBS-024] NT 8-way+ systems will remain low-volume as long as NT is 32-bit; 64-bit NT needed for full high-end capability `[ps=0]`
- [OBS-025] NCR scaled NT on sixteen processors `[ps=0]`
- [OBS-026] Sequent scaled NT to 28 processors; sold multiple 14-processor NT/SMP systems `[ps=0]`
- [OBS-010] Over 90% of all server systems sold are 4-way-or-less `[ps=-1]`
- [OBS-013] Broadest NT product line; largest MS training org in world; 2,000+ Microsoft-certified specialists; tight Microsoft alliance `[ps=-1]`
- [OBS-015] Digital has clustering core expertise since VAX clusters (1980s); early NT cluster leader; high-availability clusters already at market debut `[ps=-1]`
- [OBS-018] By 1998, 4-way Pentium II/Xeon NT servers exceeded 15,000 tpmC; prediction substantially correct; however DEC was acquired by Compaq January 1998 before full realization `[ps=-1]`
- [OBS-020] Microsoft Cluster Service (MSCS) shipped in Windows NT 4.0 Enterprise Edition 1997; Windows 2000 Advanced Server extended to 4-node clusters; HA clustering widely adopted by 1999 though performance clustering adoption was slower than 100,000 unit projection `[ps=-1]`
