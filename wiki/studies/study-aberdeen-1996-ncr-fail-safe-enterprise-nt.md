---
title: "NCR: Finally a Fail-Safe Choice For Enterprise NT"
slug: "study-aberdeen-1996-ncr-fail-safe-enterprise-nt"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-ncr-fail-safe-enterprise-nt"
author: "Aberdeen Group"
date: "1996-05-25"
pub_year: 1996
type: "market-study"
subject_domain: "enterprise-NT-OLTP"
methodology: "field-research, industry-analysis, competitive-profiling"
source_file: "1996 NCR_ Finally a Fail-Safe Choice For Enterprise NT.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 4.0
prescience_obs_count: 20
---

# NCR: Finally a Fail-Safe Choice For Enterprise NT


## Overall prescience

- **Overall verdict:** medium, average 4.00 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.35 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.20 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates NCR's Windows NT Server products for mission-critical OLTP applications based on user interviews with early adopters. The study finds that NCR's LifeKeeper, TOP END, and WorldMark servers address NT's enterprise weaknesses in reliability, scalability, and manageability. Aberdeen concludes that NCR has delivered on its 1994 promise and is a 'fail-safe choice' for NT-based OLTP deployment in retail, finance, telecom, and transportation industries.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study evaluated NCR’s Windows NT Server products for mission-critical online transaction processing (OLTP) applications, focusing on how NCR addressed enterprise weaknesses in reliability, scalability, and manageability [OBS-001]. The research was based on interviews with early adopters in retail, finance, telecommunications, and transportation industries [OBS-020]. Aberdeen concluded that NCR had delivered on its 1994 promise, establishing itself as an experienced, fail-safe choice for NT-based OLTP deployments [OBS-012].

Key findings highlighted specific technical and operational benefits of the NCR solution. The study noted that NCR’s LifeKeeper provided automatic failover capabilities ranging from two seconds to five minutes for up to three-node NT clusters [OBS-002], while TOP END transaction routing redirected client transactions around failed servers, applications, or network nodes [OBS-003]. These features enabled IT service providers to commit to enterprise-grade service level agreements, including external customer-facing guarantees [OBS-015]. Additionally, Microsoft SQL Server 6.5 on NT offered a cost advantage of up to 90% compared to Unix, OpenVMS, or MVS RDBMS alternatives [OBS-005].

The study identified several factors driving the adoption of NT for OLTP, including faster time to market compared to legacy mainframes [OBS-014], the ability to create a homogeneous environment that reduced management complexity [OBS-016], and desktop synergy that aligned with Windows training and OLE object reuse [OBS-017]. Implementation efficiency was also a significant benefit, with a reported 20-25% reduction in OLTP application deployment time, and some sites achieving a 50% reduction [OBS-004].

Aberdeen provided several forecasts regarding scalability and market positioning. The study predicted that NT and SQL Server would scale to 8 CPUs with NT Server 4.0 in fall 1996 and to 12-16 CPUs by mid-1997 [OBS-006]. It also forecasted that NCR would become one of the select Microsoft Authorized Consulting Partners for NT [OBS-018] and that NCR would provide NT-based data mart solutions starting with NT Server 4.0, featuring data-mart-up/down routing to Teradata [OBS-010]. Furthermore, NCR was expected to introduce an SMP Utilization Manager for NT in 1996 for 16-way WorldMark systems [OBS-008].

The material states how these forecasts turned out. Windows NT Server 4.0 Enterprise Edition, released in September 1997, supported 8-way SMP clustering, and SQL Server 7.0, released in 1998, supported 8+ CPUs [OBS-007]. NCR did become a major Microsoft partner for enterprise solutions, with Teradata/NT integration proving commercially successful through the late 1990s [OBS-019]. Regarding data marts, NCR and Teradata became the leading enterprise data warehouse platform in the late 1990s, and NT-based data marts proliferated broadly as predicted [OBS-011]. Finally, NCR delivered SMP management tools that were absorbed into later Teradata and NT product lines, although the specific 'Utilization Manager' branding was not widely documented after 1997 [OBS-009].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-012] NCR is an 'experienced, fail-safe choice for NT-based OLTP application deployments' `[ps=5]`
- [OBS-016] IS decision makers sought single standard OS platform across hardware; reduced management complexity `[ps=3.5]`
- [OBS-017] Business-line managers wanted OLTP on NT to align with desktop Windows; reduced training, OLE object reuse `[ps=3.5]`
- [OBS-002] Automatic failover in 2 seconds to 5 minutes; up to 3-node NT cluster `[ps=0]`
- [OBS-004] 20-25% reduction in OLTP application deployment time; some sites reported 50% `[ps=0]`
- [OBS-008] NCR to introduce SMP Utilization Manager for NT in 1996 for 16-way WorldMark systems `[ps=0]`
- [OBS-009] NCR delivered SMP management tools; absorbed into later Teradata and NT product lines; specific 'Utilization Manager' branding not widely documented post-1997 `[ps=0]`
- [OBS-013] August 1994: AT&T GIS announced plan to bring NT into enterprise with scalability, manageability, reliability, serviceability features `[ps=0]`
- [OBS-014] IT decision makers primary motivation: NT enables faster competitive response than legacy mainframe `[ps=0]`
- [OBS-018] Aberdeen predicts NCR will become one of select Microsoft Authorized Consulting Partners for NT `[ps=0]`
- [OBS-020] Primary: retail, finance, telecommunications, transportation `[ps=0]`
- [OBS-001] RAS-augmentation: add enterprise-grade HA/clustering/TP-monitor on top of NT `[ps=-1]`
- [OBS-003] Redirects client transactions around failed servers, apps, or network nodes `[ps=-1]`
- [OBS-005] Microsoft SQL Server 6.5 on NT up to 90% less costly than Unix/OpenVMS/MVS RDBMS alternatives `[ps=-1]`
- [OBS-006] NT/SQL Server to scale to 8 CPUs with NT Server 4.0 (fall 1996); 12-16 CPUs by mid-1997 `[ps=-1]`
- [OBS-007] Windows NT Server 4.0 Enterprise Edition (Sept 1997) supported 8-way SMP clustering; SQL Server 7.0 (1998) supported 8+ CPUs `[ps=-1]`
- [OBS-010] NCR to provide NT-based data mart solutions starting with NT Server 4.0; data-mart-up/down routing to Teradata `[ps=-1]`
- [OBS-011] NCR/Teradata became leading enterprise data warehouse platform in late 1990s; NT-based data marts proliferated broadly as predicted `[ps=-1]`
- [OBS-015] NCR LifeKeeper/TOP END enabled IS to commit to enterprise-grade SLAs, including external customer-facing guarantees `[ps=-1]`
- [OBS-019] NCR became major Microsoft partner for enterprise solutions; Teradata/NT integration was commercially successful through late 1990s `[ps=-1]`
