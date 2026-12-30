---
title: "Universal Servers: RDBMS Technology for the Next Decade"
slug: "study-aberdeen-1995-universal-servers-rdbms-technology-next-decade"
page_type: "study"
tags: ["type/study", "collection/technology-viewpoint"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1995-universal-servers-rdbms-technology-next-decade"
author: "Peter S. Kastner, Wayne Kernochan (Aberdeen Group)"
date: "1995-06-03"
pub_year: 1995
type: "technology-viewpoint"
subject_domain: "relational database management systems and object-relational extensions"
methodology: "analyst-assessment,vendor-briefing,user-interviews"
source_file: "1995 Universal Servers_ RDBMS Technology for the Next Decade tvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.32
prescience_obs_count: 28
---

# Universal Servers: RDBMS Technology for the Next Decade


## Overall prescience

- **Overall verdict:** high, average 4.32 of 5 on 11 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.74 over 27 usable obs (1 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.89 over 27 usable obs (1 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen examines the emergence of Universal Servers — RDBMS extensions supporting complex data types (text, video, spatial, ROLAP, user-defined) — as the next major RDBMS evolution beyond simple numeric data. The study positions Informix (via Illustra DataBlade acquisition) as the leader, assesses Oracle 7.3, IBM DB2, Sybase, Computer Associates, and Microsoft, and predicts Universal Server technology will become widespread within 2-3 years and be the most significant RDBMS advance for the next decade.


_Published 1995, author **Peter S. Kastner, Wayne Kernochan (Aberdeen Group)**, type **technology-viewpoint**._


## Summary

The 1995 study by Peter S. Kastner and Wayne Kernochan examined the emergence of Universal Servers, defined as RDBMS extensions supporting complex data types such as text, video, spatial, ROLAP, and user-defined types [OBS-003]. The research positioned this technology as the next major evolution for relational database management systems, moving beyond simple numeric data [Abstract]. The authors assessed the market landscape, noting that five of the top ten independent software vendors sold RDBMS products, including Microsoft, Computer Associates, Oracle, Sybase, Informix, and IBM DB2 [OBS-001]. The study identified pressure on simple-data RDBMS from sources such as ROLAP multidimensional data, Internet and Intranet demands for text and graphics, and object-oriented programming development toolsets [OBS-021].

Key findings highlighted Informix as the leader in Universal Server technology, driven by its acquisition of Illustra and the expected release of 25 DataBlade modules by the end of 1995 [OBS-004]. The study noted that Informix-OnLine architecture was regarded as a leader in parallel scalability and favored by hardware suppliers for TPC benchmarking [OBS-024]. In contrast, Oracle 7.3 was assessed as having distinct servers for video, text, and spatial options that were not fully integrated, with full extensibility requiring a future release [OBS-005]. IBM DB2 was found to have Relational Extenders for various media types but lacked deep architectural integration or a sophisticated client-server toolset at the time [OBS-006]. Computer Associates pursued a dual strategy with Jasmine OODBMS and CA-Ingres, with no plans to combine them into a Universal Server offering [OBS-007].

The study forecasted that Universal Server technology would become widespread within two to three years as suppliers brought products to market [OBS-009]. It further predicted that this technology would be one of the most significant advances in RDBMS technology over the next decade [OBS-027]. The authors asserted that Universal Servers would provide RDBMS investment protection beyond 2005 [OBS-010] and significantly improve programmer productivity for large-scale data-intensive applications [OBS-022]. The study also concluded that the object-relational approach would prevail, stating that the market had voted OODBMSs as niche and not appropriate for large-scale or mission-critical applications [OBS-002].

Later outcomes described in the material indicate that the prediction regarding OODBMSs was exactly correct, as they remained niche while the market adopted object-relational RDBMS [OBS-026]. Spatial extensions became standard, with implementations such as PostGIS, Oracle Spatial, and SQL Server Spatial becoming foundational to GIS [OBS-015]. User-defined types were standardized in SQL:1999 and implemented in PostgreSQL, DB2, and Oracle, forming the basis for extension ecosystems [OBS-016]. ROLAP became a standard business intelligence architecture, implemented in every major RDBMS by 2000 [OBS-014]. Oracle8, 8i, and 9i delivered full object-relational features, leading to Oracle becoming the dominant RDBMS vendor [OBS-013]. Conversely, Informix’s leadership ended when IBM acquired its database assets for $1 billion in April 2001 [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-004] Illustra+Informix-OnLine combination leads in Universal Server; 25 DataBlade modules expected by end of 1995 `[ps=5]`
- [OBS-017] Internet/Intranet demands text and graphic data types that challenge RDBMS integration `[ps=5]`
- [OBS-018] Extensibility/flexibility + Core RDBMS integration + Performance + Administration + Transparency `[ps=5]`
- [OBS-020] text-search on comments fields can extract repeated information defying today RDBMS query capabilities `[ps=5]`
- [OBS-027] Universal Server technology will be one of the most significant advances in RDBMS technology over the next decade `[ps=5]`
- [OBS-005] video, text (ConText), spatial options added but still distinct servers not fully integrated; extensibility requires future Oracle Universal Database release `[ps=4]`
- [OBS-009] Universal Server technology will become widespread within 2-3 years as RDBMS suppliers bring products to market `[ps=4]`
- [OBS-010] Universal Server will provide RDBMS investment protection beyond 2005 `[ps=4]`
- [OBS-011] Informix still the leader that others must follow in Universal Server technology `[ps=4]`
- [OBS-006] DB2 Relational Extenders for text/imaging/audio/video; not yet deep in architecture or sophisticated client-server toolset `[ps=3.5]`
- [OBS-002] market voted OODBMSs are niche; not appropriate for large-scale or mission-critical applications `[ps=3]`
- [OBS-001] 5 of top-10 ISVs sell RDBMS: Microsoft, CA, Oracle, Sybase, Informix (plus IBM DB2) `[ps=0]`
- [OBS-008] not yet implemented comparable complex-data-type support; Adaptive Server + Object-Connect middleware planned `[ps=0]`
- [OBS-022] Universal Server will significantly improve programmer productivity for large-scale data-intensive applications `[ps=0]`
- [OBS-023] today ROLAP/RDBMS bitmap indexing+star schemas deliver order-of-magnitude complex-query speedups; further improvement requires UDT in core optimizer `[ps=0]`
- [OBS-025] Volume 9/Number 13, June 3, 1995 `[ps=0]`
- [OBS-003] RDBMS offering efficient access to complex data types and open extensible user-defined data types `[ps=-1]`
- [OBS-007] CA has dual strategy (Jasmine OODBMS + CA-Ingres); no plans to combine or offer Universal Server functionality `[ps=-1]`
- [OBS-012] IBM acquired Informix database assets for $1B in April 2001; Informix leadership ended `[ps=-1]`
- [OBS-013] Oracle8/8i/9i delivered full object-relational features; Oracle became dominant RDBMS vendor `[ps=-1]`
- [OBS-014] ROLAP became standard BI architecture; implemented in every major RDBMS by 2000 `[ps=-1]`
- [OBS-015] Spatial extensions became standard: PostGIS (2001), Oracle Spatial, SQL Server Spatial; foundational to GIS `[ps=-1]`
- [OBS-016] UDTs standardized in SQL:1999; implemented in PostgreSQL, DB2, Oracle; foundational to extension ecosystems `[ps=-1]`
- [OBS-019] SAP, PeopleSoft, Baan announced as able to migrate to Informix Universal Server without app-code changes `[ps=-1]`
- [OBS-021] ROLAP multidimensional data, Internet/Intranet text+graphics, OOP development toolsets all pressure simple-data RDBMS `[ps=-1]`
