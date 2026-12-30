---
title: "IBM Information Integration Family"
slug: "study-1997-ibm-information-integration-family-29351c"
page_type: "study"
tags: ["type/study", "collection/Profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-ibm-information-integration-family--29351c"
author: "Aberdeen Group"
date: "1997-06-04"
pub_year: 1997
type: "Profile"
subject_domain: "Data Integration / Network Computing"
methodology: "Vendor product analysis with technology assessment"
source_file: "1997 IBM Information Integration Family pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.31
prescience_obs_count: 25
---

# IBM Information Integration Family


## Overall prescience

- **Overall verdict:** high, average 4.31 of 5 on 8 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.80 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.12 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates IBM's Information Integration product family — DataJoiner (heterogeneous federated query), DataPropagator (log-based replication), Net.data (web-to-database middleware), and MQSeries — assessing their ability to coordinate data across distributed network-computing databases. Aberdeen concludes the family excels in heterogeneity and scalability, and recommends it for enterprises with multiple-supplier database environments.


_Published 1997, author **Aberdeen Group**, type **Profile**._


## Summary

The 1997 Aberdeen Group study evaluated IBM’s Information Integration product family, which included DataJoiner, DataPropagator, Net.data, and MQSeries, to assess their capability to coordinate data across distributed network-computing environments [OBS-007]. The analysis focused on how these tools addressed the challenge of proliferating data archipelagoes and the imperative to reuse middleware across recurring projects rather than building one-off solutions [OBS-008]. Aberdeen concluded that the family excelled in handling heterogeneity and scalability, recommending it specifically for enterprises operating with multiple-supplier database environments [OBS-022].

Key findings highlighted specific technical strengths within the suite. DataJoiner provided location transparency through open-server APIs, allowing applications to remain unchanged when underlying architectures shifted, and supported a wide range of databases including DB2, Oracle, Informix, and Sybase [OBS-010]. DataPropagator utilized a log-based replication architecture that captured changes to a staging area before applying them to destinations, thereby minimizing impact on production databases [OBS-002]. Net.data facilitated web-to-database interactions via dynamic HTML/SQL macros and state management through variable substitution, while MQSeries enabled data movement and application location independence [OBS-004]. The study noted that DB2 served as a hub for heterogeneous replication when combined with DataJoiner and DataPropagator [OBS-019].

The material outlines several forecasts regarding the future direction of these products. It was planned that DataJoiner would add SQL-3 standard support in 1997 and enable "write-once" applications to access multiple legacy backend databases over the Intranet [OBS-009]. DataPropagator was expected to add support for traditional RDBMS scalability technologies such as cursors and governors [OBS-013]. Additionally, the study forecasted that DataPropagator’s log-based architecture would deliver performance and isolation advantages in network computing [OBS-017]. For Net.data, a Visual Programming Environment with further Java capabilities was scheduled for release in 1998 [OBS-015].

Later outcomes described in the material indicate how these forecasts and products evolved. DataJoiner was absorbed into IBM DB2 Information Integrator around 2002 and later became the InfoSphere Federation Server [OBS-012]. DataPropagator was absorbed into IBM DB2 Replication, and its log-based change data capture pattern was validated by the entire industry, eventually becoming the dominant pattern for enterprise data replication across major cloud and on-premises tools [OBS-014]. Net.data was superseded by WebSphere Application Server and the JSP/servlet model between 2000 and 2002 [OBS-016]. The study also noted that full enterprise data integration was difficult if not impossible, suggesting that focused data marts were more likely to achieve competitive advantage [OBS-006].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-008] Key value: reuse information integration middleware across recurring projects vs. one-off builds `[ps=5]`
- [OBS-011] Will enable 'write-once' apps accessing multiple legacy backend databases over Intranet `[ps=5]`
- [OBS-019] DB2 serves as hub for heterogeneous replication when combined with DataJoiner and DataPropagator `[ps=5]`
- [OBS-022] Targets enterprises with multiple-supplier databases; positions reuse as competitive differentiator `[ps=5]`
- [OBS-006] Full enterprise data integration is 'difficult if not impossible'; focused data marts achieve competitive advantage `[ps=4]`
- [OBS-023] Outstanding example of IBM winning by the details; majority of enterprises should evaluate `[ps=4]`
- [OBS-007] Enterprises facing proliferating data archipelagoes requiring ever-faster merging of larger data streams `[ps=3.5]`
- [OBS-013] Will add further support for traditional RDBMS scalability technologies such as cursors and governors `[ps=3]`
- [OBS-001] DB2, Oracle, Informix, Sybase, Microsoft SQL Server, IMS, VSAM `[ps=0]`
- [OBS-003] DB2-to-Sybase, DB2-to-Oracle, Oracle-to-DB2, Oracle-to-Oracle confirmed customer deployments `[ps=0]`
- [OBS-012] DataJoiner absorbed into IBM DB2 Information Integrator (~2002); later InfoSphere Federation Server `[ps=0]`
- [OBS-020] Informix named as supported DataJoiner join target via open-server operations `[ps=0]`
- [OBS-021] Supports push from laptop or pull from central server for mobile/laptop replication `[ps=0]`
- [OBS-024] Sybase SQL Server supported as DataJoiner target; PowerBuilder can invoke DataJoiner `[ps=0]`
- [OBS-002] Log-based capture to staging area then apply to destination; minimizes production database impact `[ps=-1]`
- [OBS-004] Dynamic HTML/SQL macros for browser-to-backend-database interaction without bypassing web server `[ps=-1]`
- [OBS-005] State management via variable substitution for OLTP transactions across web connections `[ps=-1]`
- [OBS-009] 1997 plans to add SQL-3 standard support and mimic advanced operations on DBMSs lacking them `[ps=-1]`
- [OBS-010] Applications do not change when underlying architecture changes — open-server API features `[ps=-1]`
- [OBS-014] Absorbed into IBM DB2 Replication; log-based CDC pattern validated by entire industry `[ps=-1]`
- [OBS-015] Visual Programming Environment due next year (1998) for rapid development; further Java capabilities `[ps=-1]`
- [OBS-016] Net.data superseded by WebSphere Application Server and JSP/servlet model circa 2000-2002 `[ps=-1]`
- [OBS-017] DataPropagator's log-based architecture will deliver performance and isolation advantages in network computing `[ps=-1]`
- [OBS-018] Log-based CDC became dominant pattern for enterprise data replication across all major cloud and on-premises tools `[ps=-1]`
- [OBS-025] Enables data movement and application location independence as part of information integration `[ps=-1]`
