---
title: "NT Case 41: Migration Migraines"
slug: "study-1997-nt-case-41-56aa2e"
page_type: "study"
tags: ["type/study", "collection/Case Study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-nt-case-41-56aa2e"
author: "Aberdeen Group"
date: "1997"
pub_year: 1997
type: "Case Study"
subject_domain: "Enterprise Operating Systems / IT Migration"
methodology: "Longitudinal on-site interviews with IS staff over several months; qualitative documentation of migration problems"
source_file: "1997 NT Case 41.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 4.0
prescience_mean: 3.5
prescience_obs_count: 24
---

# NT Case 41: Migration Migraines


## Overall prescience

- **Overall verdict:** medium, average 3.50 of 5 on 4 scored claims, scored against searched sources

> Aberdeen Group OnSite case study of a Fortune 100 company's troubled migration from IBM OS/2 to Windows NT across call center operations (~12,000 clients). A 1995 business executive mandate drove total Microsoft adoption despite IS concerns. Migration began Spring 1996, missed mid-1997 deadline at 70% completion. Results: 33% performance decrease, 50% management cost increase, daily workstation reboots, SQL Server instability, IS staff exodus, and suppressed help desk reporting. Aberdeen frames this as a governance failure: business executives dictated both the what and the how of IT implementation.


_Published 1997, author **Aberdeen Group**, type **Case Study**._


## Summary

The Aberdeen Group case study examines a troubled migration from IBM OS/2 to Windows NT within the call center operations of a Fortune 100 company [Abstract]. The initiative involved approximately 12,000 OS/2 clients and 5,000 developer desktops, alongside 35,000 total administrative desktops [OBS-005] [OBS-006] [OBS-007]. Although the operating system OS/2 was operationally stable, it was being abandoned as part of a broader industry shift [OBS-020]. The migration was driven by a 1995 mandate from business executives to adopt Microsoft products entirely, despite concerns raised by Information Systems (IS) leadership [Abstract].

The study identifies the root cause of the failure as a governance issue where business executives dictated both the strategic requirements and the technical implementation methods [OBS-016]. This approach contrasted with the recommended model, where business leaders define requirements and IS executives determine the implementation strategy [OBS-017]. The migration began in Spring 1996 but missed its mid-1997 deadline, reaching only 70% completion with the remaining 30% deemed extremely difficult [OBS-004]. The company viewed Microsoft’s strategy as selling NT as a loss-leader to capture enterprise market share [OBS-023].

Key findings revealed severe operational degradation, including a 33% decrease in performance and a 50% increase in management costs [OBS-001] [OBS-002]. Workstations required two to three reboots daily, even on the most stable systems [OBS-003]. Technical issues included random network packet drops, router timeouts, and unidentifiable congestion [OBS-013]. SQL Server instability was prominent, with frequent database crashes requiring hours or days to rebuild and corruption occurring more often than expected [OBS-008] [OBS-009]. Specific features such as cache management, referential integrity, replication, messaging, log management, and SQL debugging tools were viewed as inadequate [OBS-011]. Additionally, the server struggled to service more than modest numbers of end-users, necessitating an increase in domain engine counts [OBS-012].

The human and reporting impacts were significant, characterized by an exodus of skilled engineers who were replaced by junior staff [OBS-015]. Due to embarrassment over the situation, monthly customer service level reports from the help desk were suspended [OBS-014]. Responsiveness to known bugs was poor, with issues remaining unfixed across three micro-revisions [OBS-010]. There were also concerns regarding the Year 2000 (Y2K) compliance of SQL Server [OBS-022].

The material states that the 1995 business decision was likely to have a material impact on operations and the bottom line in 1998 [OBS-018]. In hindsight, Windows NT and its successors eventually dominated the enterprise market, with Microsoft addressing stability issues through service packs and the release of Windows 2000 [OBS-019] [OBS-024]. IBM ultimately ended support for OS/2 in 2006 [OBS-021].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-009] More frequent than desired or expected; time-consuming recovery `[ps=4]`
- [OBS-018] 1995 business decision likely to have material impact on operations and bottom line in 1998 `[ps=4]`
- [OBS-010] Poor; known bugs unfixed across three micro-revisions `[ps=3]`
- [OBS-011] Cache management, referential integrity, replication, messaging, log management, SQL debugging tools all viewed as inadequate `[ps=3]`
- [OBS-001] -33% (one-third decrease in performance) `[ps=0]`
- [OBS-002] +50% (fifty-percent increase in management costs) `[ps=0]`
- [OBS-004] 70% complete; remaining 30% considered extremely difficult `[ps=0]`
- [OBS-005] 35,000 `[ps=0]`
- [OBS-006] 12,000 `[ps=0]`
- [OBS-007] 5,000 `[ps=0]`
- [OBS-013] Random packet drops, router timeouts, garbage packet congestion; cause unidentifiable `[ps=0]`
- [OBS-014] Monthly customer service level reports suspended due to embarrassment `[ps=0]`
- [OBS-015] Exodus of skilled engineers; replaced by junior staff `[ps=0]`
- [OBS-017] Business executives should define requirements; IS executives should determine implementation `[ps=0]`
- [OBS-003] 2-3 reboots per day minimum (most stable workstations) `[ps=-1]`
- [OBS-008] Frequent database crashes requiring hours or days to rebuild `[ps=-1]`
- [OBS-012] Unable to service more than modest numbers of end-users; increasing domain engine count required `[ps=-1]`
- [OBS-016] Business executives dictated both WHAT and HOW of IT implementation `[ps=-1]`
- [OBS-019] Windows NT/2000 eventually dominated enterprise; Microsoft addressed stability issues via service packs and Windows 2000 `[ps=-1]`
- [OBS-020] OS/2 is being abandoned despite operational stability `[ps=-1]`
- [OBS-021] IBM ended OS/2 support in 2006 `[ps=-1]`
- [OBS-022] Concern over Year 2000 (Y2K) compliance of SQL Server `[ps=-1]`
- [OBS-023] Microsoft selling NT as a loss-leader to gain enterprise market share `[ps=-1]`
- [OBS-024] Windows Server dominated enterprise by early 2000s; NT 4.0 succeeded by Windows 2000/2003 `[ps=-1]`
