---
title: "Object-Oriented Three-Tier-Plus Computing: Client-Server for Adults"
slug: "study-aberdeen-1996-object-oriented-three-tier-plus-computing"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-object-oriented-three-tier-plus-computing"
author: "Aberdeen Group"
date: "1996-02-01"
pub_year: 1996
type: "white-paper"
subject_domain: "client-server-architecture"
methodology: "field-research, industry-analysis, competitive-profiling"
source_file: "1996 Object-Oriented Three-Tier-Plus Computing wp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.21
prescience_obs_count: 24
---

# Object-Oriented Three-Tier-Plus Computing: Client-Server for Adults


## Overall prescience

- **Overall verdict:** high, average 4.21 of 5 on 12 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.92 over 24 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.50 over 24 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group's whitepaper examines the maturation of three-tier client-server computing in 1996, presenting the 'Three-Tier Plus' model that adds MPP/clustered SMP as a fourth tier for data warehousing. The study synthesizes field research from Aberdeen consulting assignments showing that organizations implementing 3-Tier architectures achieve four key business outcomes: improved enterprise efficiency, multi-source information access, scalability for emerging technologies, and superior ROI. Aberdeen argues object-oriented programming is critical for partitioning applications across tiers and predicts NT Server will close the gap with Unix on mid-tier within 24 months.


_Published 1996, author **Aberdeen Group**, type **white-paper**._


## Summary

The Aberdeen Group study examines the maturation of three-tier client-server computing in 1996, introducing a 'Three-Tier Plus' model that incorporates MPP/clustered SMP as a fourth tier for data warehousing [OBS-006]. The research synthesizes field data from consulting assignments to identify four primary business outcomes for organizations adopting this architecture: improved enterprise efficiency, multi-source information access, scalability for emerging technologies, and superior return on investment [OBS-001] [OBS-002] [OBS-003] [OBS-004] [OBS-005]. The study argues that object-oriented programming is essential for partitioning applications across these tiers, enabling modular development that reduces maintenance resources and time [OBS-012] [OBS-017].

Key findings indicate that hardware and RDBMS platforms had become stable and reliable, with previously missing components like OOP tools and network management now in production [OBS-016]. While Unix remained superior for high-volume transaction processing in 4-to-8-way SMP configurations, NT Server was closing the performance gap [OBS-019]. The study also noted that NT Server was beginning to dominate new LAN server shipments over Novell NetWare [OBS-009]. Additionally, the installed base of mainframes shrank, though they remained significant in banking and insurance, as client-server architectures replaced most new development [OBS-015].

The study forecasted that NT-based systems would close the sales gap with Unix for mid-tier application servers within 24 months and at least equal unit sales in workgroups [OBS-007]. This prediction was confirmed when Windows NT Server 4.0 and its enterprise edition closed the gap, making NT the dominant mid-tier OS for enterprise application servers by 1998-2000 [OBS-008]. Regarding the LAN market, the study predicted NT Server would dominate new shipments over Novell NetWare [OBS-020]; this outcome materialized by 2000 when Microsoft Windows 2000 Server completely displaced Novell, causing its market share to collapse from over 70% to under 10% [OBS-021].

Further forecasts included the assertion that object technology and application partitioning would become the standard method for maintaining modular development environments with minimal resources [OBS-023]. This prediction was fully confirmed, as OOP became the dominant paradigm for enterprise application development by 2000, with Java,.NET, and C++ becoming standard [OBS-024]. The study also predicted that MPP machines would achieve broader market acceptance as enterprise-class servers as prices declined and vendors like Oracle and Informix ported to the platform [OBS-010]. This turned out to be accurate, as MPP data warehouse systems became mainstream for enterprise analytics between 2000 and 2005 [OBS-011].

Finally, the study predicted that the residual value of the mainframe software portfolio would continue to decline during the second half of the 1990s as PCs handled more processing [OBS-014]. The actual outcome showed that while the mainframe installed base shrank, it did not disappear, with IBM z-series remaining significant in specific sectors while client-server architectures took over new development [OBS-015]. The study concluded that there was sufficient evidence for IS executives to proceed with confidence in 3-Tier technology, citing clearer technology directions and more powerful, less expensive products [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-005] Lower cost hardware (PC/LAN/mid-tier); reuse of existing mainframe applications; API bridges to legacy data; rapid application prototyping `[ps=5]`
- [OBS-018] Internet browsers will explode 3-Tier information access with additional functionality, ease of use, and network throughput `[ps=5]`
- [OBS-020] NT Server with NetWare interconnect services beginning to dominate new LAN server shipments over Novell NetWare `[ps=5]`
- [OBS-023] Object technology and application partitioning will be the method for maintaining/modifying modular development environments with fewest resources `[ps=5]`
- [OBS-003] Flexible data access from multiple databases; data warehousing; real-time information access across enterprise `[ps=4]`
- [OBS-007] NT-based systems will begin to close sales gap vs Unix for mid-tier application servers within 24 months; will at least equal unit sales in workgroup `[ps=4]`
- [OBS-012] Object-oriented programming techniques are critical to 3-Tier: enable application partitioning and deployment across tiers `[ps=4]`
- [OBS-017] OOP enables modular application development; partitioned components can be maintained/modified with fewest staff resources and shortest time `[ps=4]`
- [OBS-019] Unix 4-to-8-way SMP configurations superior to NT Server for higher-volume transaction processing; NT closing gap `[ps=4]`
- [OBS-022] We have sufficient evidence for IS executives to proceed with confidence. Technology direction is clearer now. Products are more powerful and less expensive than ever. `[ps=4]`
- [OBS-016] Hardware, RDBMS platforms now stable, reliable, well-understood; missing pieces from 1992 (OOP tools, TP performance, data replication, network management) now in production `[ps=3.5]`
- [OBS-010] As Oracle/Informix port to MPP and prices decline, MPP machines will achieve broader market acceptance as enterprise-class servers `[ps=3]`
- [OBS-002] Automate business information flows, improve productivity, add revenue opportunities, cut costs; replace batch mainframe with real-time processes `[ps=0]`
- [OBS-013] Approximately 25 million business client workstations shipped worldwide in 1995 `[ps=0]`
- [OBS-014] Residual value of mainframe software portfolio will continue to decline during second half of 1990s as PCs handle more processing `[ps=0]`
- [OBS-001] Senior management consensus: productivity, customer satisfaction, revenue enhancement from effective IS strategy; 3-Tier architecture enables this `[ps=-1]`
- [OBS-004] Graceful evolution to new technologies; investment protection; SMP clustering and board-level upgrades increasingly popular `[ps=-1]`
- [OBS-006] Traditional 3-Tier + MPP/clustered SMP as fourth-tier for data warehousing and complex query; the 'Plus' in Three-Tier-Plus `[ps=-1]`
- [OBS-008] Windows NT Server 4.0 (1996) and NT Server 4.0 EE (1997) closed gap with Unix; NT became dominant mid-tier OS for enterprise application servers by 1998-2000 `[ps=-1]`
- [OBS-009] NT Server beginning to dominate new LAN server shipments over Novell NetWare `[ps=-1]`
- [OBS-011] MPP data warehouse systems (Teradata, Netezza, later Amazon Redshift) became mainstream for enterprise analytics by 2000-2005 `[ps=-1]`
- [OBS-015] Mainframe installed base shrank but did not disappear; IBM z-series still significant for banking/insurance; client-server/3-tier replaced most new development `[ps=-1]`
- [OBS-021] Microsoft Windows 2000 Server completely displaced Novell NetWare as dominant LAN OS by 2000; Novell market share collapsed from >70% to <10% `[ps=-1]`
- [OBS-024] OOP became dominant paradigm for enterprise application development by 2000; Java/.NET/C++ standard; prediction fully confirmed `[ps=-1]`
