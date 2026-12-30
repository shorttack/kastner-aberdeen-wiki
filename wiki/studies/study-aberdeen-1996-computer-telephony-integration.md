---
title: "Internet Architecture: Prescription For Success"
slug: "study-aberdeen-1996-computer-telephony-integration"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-computer-telephony-integration"
author: "Aberdeen Group"
date: "1996-04-17"
pub_year: 1996
type: "white-paper"
subject_domain: "internet-intranet-architecture"
methodology: "industry-analysis, competitive-profiling, document-review"
source_file: "1996 New Computer Telephony Integration_ Doe...nization Have the Backbone to Succeed tvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.42
prescience_obs_count: 23
---

# Internet Architecture: Prescription For Success


## Overall prescience

- **Overall verdict:** high, average 4.42 of 5 on 12 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.65 over 23 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.78 over 23 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group prescribes an enterprise Internet/Intranet architecture for 1996, arguing that long-term value lies in the Intranet rather than public Internet. The study recommends a scalable architecture combining TP-monitor-like middleware, 64-bit VLM server hardware, parallel-scalable RDBMSs, and second-generation CADEs. Aberdeen dismisses Java as immature and warns that enterprises without proper architectural foundations will find that short-term Internet success blocks long-term success.


_Published 1996, author **Aberdeen Group**, type **white-paper**._


## Summary

The 1996 Aberdeen Group study prescribes an enterprise Internet/Intranet architecture, arguing that long-term value resides in the Intranet rather than the public Internet [OBS-001]. The recommended scalable architecture combines TP-monitor-like middleware, 64-bit VLM server hardware, parallel-scalable RDBMSs, and second-generation CADEs [OBS-001]. The study identifies several challenges, including the need to define web-presentable data elements from plain-vanilla formats [OBS-002], bypassing browser/server bottlenecks through middleware [OBS-003], and addressing the lack of shrink-wrapped solutions by using Internet-enabled CADEs for customization [OBS-004]. Additionally, it notes that Internet web servers lagged behind enterprise systems in security, availability, and administration tools [OBS-005].

Key findings highlight the critical role of specific technologies in addressing these challenges. Middleware is identified as the most critical component for scalability [OBS-021], with Oracle WebSystem cited as a replacement for web browsers/servers that integrates load balancing and RDBMS capabilities [OBS-012]. For hardware, 64-bit VLM servers with over 4GB of RAM are recommended to support data warehousing and mixed OLTP/DSS applications [OBS-007], while NUMA technology is suggested to extend SMP scaling limits without requiring application changes [OBS-008]. The study also emphasizes the emerging array of e-commerce solutions, urging IS departments to integrate them aggressively into the architecture [OBS-006].

The study offers several forecasts regarding technology adoption and market conditions. It predicts that most RDBMS vendors would support heterogeneous replication by the end of 1996 [OBS-011] and that many second-generation CADEs would enable highly scalable Internet application development by mid-1996 [OBS-022]. Regarding Java, the study dismisses it as immature and overhyped in 1996, citing a lack of 44GL/VPE extensions and applet sizes too large for 28.8K baud modems [OBS-013]. However, it forecasts that most toolset suppliers would provide Java support by the end of 1996, creating a "best-of-all-worlds" scenario once CADEs added Java capabilities [OBS-014]. The study also anticipates that Informix and Illustra DataBlades would merge into an object-relational solution by 1997 [OBS-009].

Later outcomes described in the material indicate mixed accuracy for these predictions. The Informix and Illustra merger occurred as predicted with the release of Informix Universal Server in 1996, and Informix was later acquired by IBM in 2001 [OBS-010]. CADEs such as PowerBuilder and Delphi did add Java support by 1997-1998, but they were largely displaced by Java IDE tools like Eclipse and NetBeans by 2000 [OBS-023]. Java ultimately became the dominant enterprise application language by 1999-2001, meaning the prediction that CADEs plus Java would offer the best solution was only partially correct, although the decline of applets aligned with Aberdeen's assessment [OBS-015].

The study’s forecasts regarding e-commerce and bandwidth also saw specific outcomes. It predicted dramatic decreases in selling costs and new customer interaction opportunities through Internet electronic commerce [OBS-016]. These selling cost reductions materialized as predicted, transforming retail, financial services, and B2B transactions globally [OBS-017]. Conversely, the study predicted that major telecom companies would not deliver significant end-user bandwidth increases in the near future and that two-way cable was not ready [OBS-018]. This near-term constraint prediction proved partially correct, but the study underestimated the speed of the broadband (DSL and cable) rollout that accelerated between 1998 and 2002 [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Intranet-first: real Internet value lies in internal use of Internet protocols; build architectural foundation before external deployment `[ps=5]`
- [OBS-004] No vendor has shrink-wrapped solution for all enterprise Internet needs; require Internet-enabled CADEs for customization `[ps=5]`
- [OBS-005] Internet web servers lag enterprise systems in security, availability, and administration tools `[ps=5]`
- [OBS-006] Wide array of e-commerce solutions emerging; IS must move aggressively to integrate into architecture `[ps=5]`
- [OBS-020] CA-Unicenter Internet Commerce Enabled (ICE) exemplifies trend toward enterprise-class systems management of internet computing `[ps=5]`
- [OBS-003] Web browser/server become bottlenecks as demand grows; must use TP-monitor-like middleware to bypass `[ps=4]`
- [OBS-009] Informix + Illustra DataBlades object-relational solution to be merged by 1997 `[ps=4]`
- [OBS-011] Aberdeen anticipates most RDBMS vendors will support heterogeneous replication by end of 1996 `[ps=4]`
- [OBS-013] Java is overhyped; lacks 4GL/VPE extensions; applets too large for 28.8K baud; 'C++ for the Internet' near-term `[ps=4]`
- [OBS-016] Internet electronic commerce promises dramatic decreases in selling costs and new opportunities for customer interaction `[ps=4]`
- [OBS-018] Big telecom companies will not deliver major end-user bandwidth increases in near future; 2-way cable not ready `[ps=4]`
- [OBS-021] Of all Internet architectural components, middleware is the most critical to scalability `[ps=4]`
- [OBS-002] Most enterprise data in plain-vanilla format; must define web-presentable data elements and user-friendly interface `[ps=0]`
- [OBS-012] Oracle WebSystem: replacement web browser/server with load balancing and RDBMS integration; best when Oracle already in architecture `[ps=0]`
- [OBS-014] Most toolset suppliers will provide Java support by end of 1996; once CADEs add Java, they offer best-of-all-worlds `[ps=0]`
- [OBS-022] Many second-generation CADEs will allow highly scalable Internet application development by mid-1996 `[ps=0]`
- [OBS-007] 64-bit VLM (>4GB RAM) enables higher performance for data warehousing and mixed OLTP/DSS Internet applications `[ps=-1]`
- [OBS-008] NUMA extends SMP with clustering and MPP features; allows scaling beyond SMP limits without application changes `[ps=-1]`
- [OBS-010] Informix Universal Server (1996) integrated Illustra DataBlades; prediction accurate; Informix acquired by IBM 2001 `[ps=-1]`
- [OBS-015] Java became dominant enterprise application language by 1999-2001 (J2EE); CADE+Java prediction partially correct but applets also declined as Aberdeen predicted `[ps=-1]`
- [OBS-017] E-commerce transformed retail, financial services, and B2B transactions globally; selling cost reductions materialized as predicted `[ps=-1]`
- [OBS-019] Broadband (DSL, cable) rollout accelerated 1998-2002; Aberdeen's near-term constraint proved partially correct but underestimated speed of cable/DSL `[ps=-1]`
- [OBS-023] CADEs (PowerBuilder, Delphi, Forte etc.) added Java support by 1997-1998; CADEs largely displaced by Java IDE tools (Eclipse, NetBeans) by 2000 `[ps=-1]`
