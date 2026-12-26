---
title: "IBM's AS/400 Versus Microsoft's NT Server: The Challenge That Is Not"
slug: "study-aberdeen-1996-ibm-as400-vs-microsoft-nt-server"
page_type: "study"
tags: ["type/study", "collection/product-viewpoint"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-ibm-as400-vs-microsoft-nt-server"
author: "Aberdeen Group"
date: "1996-01-15"
pub_year: 1996
type: "product-viewpoint"
subject_domain: "midrange-computing-platform-competition"
methodology: "industry-analysis, competitive-profiling, benchmarking, field-research"
source_file: "1996 IBM's AS_400 Versus Microsoft's NT Server_ The Challenge That Is Not pvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.11
prescience_obs_count: 31
---

# IBM's AS/400 Versus Microsoft's NT Server: The Challenge That Is Not


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.68 over 31 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.39 over 31 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group analyzes Microsoft's challenge to IBM's AS/400 installed base, arguing that the AS/400 with over 350,000 installations will retain its dominance in midrange commercial computing against Microsoft's NT Server (BackOffice). Aberdeen presents four economic and technical reasons why the challenge will fail: higher total cost for NT due to fat-client PCs, lack of match with AS/400 customer culture, absence of proven migration economics, and AS/400 Advanced Series' superior 64-bit RISC capabilities — predicting the debate will be viewed as 'the challenge that was not' by 1997.


_Published 1996, author **Aberdeen Group**, type **product-viewpoint**._


## Summary

The 1996 Aberdeen Group study examined Microsoft’s NT Server challenge to IBM’s AS/400 installed base, which comprised over 350,000 installations [Abstract]. The analysis focused on whether Microsoft’s BackOffice suite could displace the AS/400 in midrange commercial computing, evaluating the competition through economic and technical lenses [Abstract]. Microsoft’s challenge was based on three premises: a lower-cost hardware and software platform, a more open architecture, and a direct path to client-server computing via PC interfaces [OBS-003].

Key findings highlighted significant total cost of ownership disadvantages for NT Server, driven by higher hardware acquisition costs and staffing requirements [OBS-025]. Specifically, NT Workstation fat-client PCs cost $4,900 compared to $1,940 for IBM 5250 terminals, creating a per-seat hardware premium of $2,960 [OBS-004] [OBS-025]. This resulted in NT Server-based OLTP infrastructure costing $1,700 to $2,700 more per end-user device in hardware alone [OBS-005]. Additionally, requiring two additional full-time IS staff for BackOffice compared to AS/400 systems added hundreds of thousands in costs over a five-year lifecycle [OBS-006]. The study also noted a cultural mismatch, as AS/400 users preferred supplier-integrated value over the component assembly required by BackOffice [OBS-026].

Technically, the study argued that the AS/400 Advanced Series offered superior 64-bit RISC capabilities, yielding over 50% performance improvement from its 48-bit CISC predecessor [OBS-010]. In contrast, NT Server was deemed best suited for enterprises with strong Unix or client-server expert IS organizations, rather than AS/400-dedicated ones [OBS-013]. At the time, fewer than 10,000 BackOffice installations were running business-critical OLTP applications [OBS-009], and SQL Server, released in June 1995, was not considered mature enough for IS executives to risk their jobs on its robustness [OBS-021]. Furthermore, Microsoft had not demonstrated an economic advantage for the 18- to 24-month, multi-million dollar migration from AS/400 to NT [OBS-027].

The study forecast that the debate would be viewed as "the challenge that was not" by 1997 [Abstract]. It predicted that over 95% of AS/400 customers would opt for evolution to the AS/400 Advanced Series rather than migrate to NT Server [OBS-015]. Additionally, the report anticipated that NT Server would eventually be supported on AS/400 FSIOP in the future [OBS-019].

Later outcomes confirmed that the AS/400 installed base remained loyal, with the platform evolving into the iSeries in 2000, System i in 2006, and IBM i in 2008, remaining active in 2026 [OBS-016]. Microsoft’s direct attack program on the AS/400 did wind down by 1997-1998 as the company shifted its focus to Internet and Exchange strategies [OBS-018] [OBS-031]. IBM did add NT Server support options for AS/400 users, but these were used as complementary rather than replacement solutions, and the FSIOP line was eventually discontinued [OBS-020].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-016] AS/400 installed base remained loyal; platform survived and evolved into iSeries (2000), System i (2006), IBM i (2008); still active in 2026 `[ps=5]`
- [OBS-020] IBM did add NT Server support options for AS/400 users; but AS/400 users used NT as complementary not replacement; FSIOP line eventually discontinued `[ps=5]`
- [OBS-002] Integrated operating environment: easy-to-acquire, -operate, and -maintain; minimal dedicated technical staff needed `[ps=4]`
- [OBS-003] Three-fold: 1) lower cost hardware/software platform, 2) more open, 3) direct path to client-server with PC interface `[ps=4]`
- [OBS-009] Fewer than 10,000 BackOffice installations running business-critical OLTP applications `[ps=4]`
- [OBS-010] 64-bit RISC transition from 48-bit CISC yields 50+% performance improvement; DB2/400 upgraded for distributed OLTP `[ps=4]`
- [OBS-012] Integrated client-server solution via AS/400 Advanced Servers + FSIOP + CA/400 + ODBC; evolutionary not revolutionary `[ps=4]`
- [OBS-019] Aberdeen anticipates NT Server will be supported on AS/400 FSIOP in the future `[ps=4]`
- [OBS-021] Production version of SQL Server released June 1995; not yet mature enough for IS executives to stake their job on its robustness `[ps=4]`
- [OBS-023] Microsoft must gain SME loyalty as stepping stone to enterprise data center penetration with NT Server `[ps=4]`
- [OBS-026] AS/400 base prefers supplier-integrated value; BackOffice requires component assembly — fundamental culture mismatch `[ps=4]`
- [OBS-029] Microsoft itself uses AS/400 to run its own business operations; its migration to SAP R/3 on BackOffice will be closely watched `[ps=4]`
- [OBS-031] By 1997-1998, Microsoft's focus shifted to Internet/Exchange; direct AS/400 attack program did wind down as Aberdeen predicted `[ps=4]`
- [OBS-006] If BackOffice requires 2 more full-time IS staff than comparable AS/400 system, hundreds of thousands in additional cost over 5-year lifecycle `[ps=3]`
- [OBS-015] Almost all (95%+) AS/400 customers will opt for evolution to AS/400 Advanced Series rather than migrate to NT Server `[ps=3]`
- [OBS-022] Over 90% of IBM's SME-derived AS/400 revenues come from installed base; IS decision makers do not seriously consider another supplier `[ps=3]`
- [OBS-027] Microsoft has not shown AS/400 users economic advantage for 18-24 month multi-million dollar migration to NT `[ps=3]`
- [OBS-028] 1996 64-bit RISC AS/400 Advanced Series has multiple technology advantages over 32-bit NT Server for shared-logic production applications `[ps=3]`
- [OBS-004] NT Workstation Pentium 133 MHz 24MB: $4,900 (with maintenance) vs IBM 5250 dual-session terminal: $1,940 `[ps=2]`
- [OBS-011] AS/400 showed excellent client-server performance and price/performance vs Unix/RISC and NT/Intel under Client/Server Labs tests `[ps=2]`
- [OBS-013] Best suited for enterprises with strong Unix/client-server expert IS organizations; not for AS/400-dedicated organizations `[ps=2]`
- [OBS-014] Migration from NT Server to Cairo will not be transparent upgrade; will require new hardware and applications `[ps=2]`
- [OBS-018] Microsoft shifted focus to Internet strategy (consistent with Gates' 'Road Ahead' and .NET pivot); BackOffice as AS/400 replacement faded from priority by 1997-1998 `[ps=2]`
- [OBS-025] NT Workstation fat-client PC ($4,900) vs 5250 terminal ($1,940) creates $2,960 per-seat hardware premium for NT `[ps=2]`
- [OBS-005] NT Server-based OLTP infrastructure costs $1,700-$2,700 more per deployed end-user device in hardware alone `[ps=1]`
