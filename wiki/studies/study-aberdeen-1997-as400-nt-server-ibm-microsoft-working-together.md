---
title: "AS/400 And NT Server — IBM and Microsoft Working Together To Comprehensively Meet Real User Requirements"
slug: "study-aberdeen-1997-as400-nt-server-ibm-microsoft-working-together"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1997-as400-nt-server-ibm-microsoft-working-together"
author: "Aberdeen Group"
date: "1997-02-01"
pub_year: 1997
type: "white-paper"
subject_domain: "AS400, NT-Server, IBM, Microsoft, enterprise-computing"
methodology: "industry-analysis, competitive-profiling, expert-opinion"
source_file: "1997 AS_400 And NT Server -- IBM and Microsoft Working Together pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 4.29
prescience_obs_count: 20
---

# AS/400 And NT Server — IBM and Microsoft Working Together To Comprehensively Meet Real User Requirements


## Overall prescience

- **Overall verdict:** high, average 4.29 of 5 on 7 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.68 over 19 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.47 over 19 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen Group documents the IBM-Microsoft agreement of late 1996 to integrate NT Server 4.0 into the IBM AS/400 Integrated PC Server, scheduled for general availability in Q1 1998. The study explains the technical architecture (Intel Pentium Pro 200MHz board in AS/400 slot, sharing disk/tape with OS/400), identifies the integration points (ODBC, common user profiles, file system integration), and concludes that both IBM and its AS/400 customers benefit substantially from the arrangement, enabling enterprise users to run AS/400 production applications alongside NT-based desktop applications in a unified, cost-efficient infrastructure.


_Published 1997, author **Aberdeen Group**, type **white-paper**._


## Summary

The Aberdeen Group study examines the late 1996 agreement between IBM and Microsoft to integrate NT Server 4.0 into the IBM AS/400 Integrated PC Server, which was scheduled for general availability in the first quarter of 1998 [OBS-002]. The report details the technical architecture, noting that the system utilizes an Intel Pentium Pro 200MHz processor board with 512MB of memory that fits into an AS/400 slot, originally named FSIOP, while sharing disk, tape, and I/O resources with OS/400 [OBS-004]. The study identifies three primary integration points: ODBC, common user profiles, and file system integration, with print integration slated for a subsequent OS/400 release [OBS-008].

Key findings indicate that the AS/400 platform maintained significant advantages over NT Server with BackOffice in 1996 regarding reliability, scalability, supportability, total cost of acquisition, and return on investment [OBS-001]. The AS/400 was deemed superior for transaction processing due to its robust production qualities, whereas NT BackOffice was not recommended for such workloads [OBS-011]. However, the integration allowed for a unified infrastructure where MIS could manage complex environments at significantly lower costs than separate PC LAN and AS/400 operations [OBS-019]. Users reported insignificant degradation in AS/400 production application performance when the Network Operating System ran on the Integrated PC Server, surpassing expected negative results [OBS-005].

The study forecasts that the AS/400 will continue to serve as the production application platform of choice and that NT will not replace it for business-critical workloads [OBS-013]. It further predicts that the combination of AS/400, NT, Office for NT/SmartSuite, and Network Stations will deliver the real Network Computing benefits described by IBM senior executives [OBS-015]. Regarding the delivery timeline, the material states that NT Server 4.0 was delivered on the AS/400 Integrated PC Server as planned in early 1998, fulfilling IBM's commitment [OBS-003].

The material provides hindsight on the long-term viability of the platforms involved. It notes that the AS/400 survived and evolved, eventually being renamed iSeries, System i, and then IBM i, remaining active as IBM Power Systems in 2025, thereby confirming Aberdeen's prediction [OBS-014]. Conversely, the IBM Network Station was discontinued by 2001 as the thin-client market failed to materialize at the predicted scale, marking the Network Stations themselves as market failures despite the partial delivery of the Network Computing vision [OBS-016].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-006] NT Server not as tightly integrated with OS/400 as LAN Server/400 and NetWare; requires own operator console; cannot use AS/400 console `[ps=5]`
- [OBS-010] Primary target: satellite offices with small number of users; AS/400 for production applications, NT for file/print NOS; eliminates need for separate PC server `[ps=5]`
- [OBS-013] AS/400 will continue to be the production application platform of choice; NT will not replace it for business-critical workloads `[ps=5]`
- [OBS-001] AS/400 won hands down vs. NT Server with BackOffice in reliability, scalability, supportability, total cost of acquisition and maintenance, MIS staff costs, ROI, and probable business disruption `[ps=4]`
- [OBS-011] AS/400 has more robust production qualities (reliability, serviceability, availability, security) required for transaction processing; BackOffice on NT not recommended for transaction workloads `[ps=4]`
- [OBS-019] MIS can manage relatively complex user environment (AS/400 + NT + intranet) at significantly lower cost than today's separate PC LAN and AS/400 operations `[ps=4]`
- [OBS-015] Combination of AS/400, NT, Office for NT/SmartSuite, and Network Stations will deliver real Network Computing benefits described by IBM senior executives `[ps=3]`
- [OBS-002] NT Server 4.0 scheduled for general availability on AS/400 Integrated PC Server during Q1 1998 `[ps=0]`
- [OBS-003] NT Server 4.0 was delivered on the AS/400 Integrated PC Server as planned in early 1998; IBM fulfilled commitment `[ps=0]`
- [OBS-004] Intel Pentium Pro 200MHz processor board with 512MB memory; fits AS/400 slot; disk/tape/I/O provided by AS/400; originally named FSIOP `[ps=0]`
- [OBS-005] Users report insignificant degradation in AS/400 production application performance when NOS runs on Integrated PC Server — surpasses expected negative result `[ps=0]`
- [OBS-009] Domino 4.5 available on Integrated PC Server May 1997; native mode on AS/400 expected year-end 1997 `[ps=0]`
- [OBS-007] Microsoft corporate policy: will not modify NT Server for any hardware manufacturer — NT must be NT regardless of platform `[ps=-1]`
- [OBS-008] Three integration points: ODBC, common user profiles, OS/400 and NT file system integration; print integration in next OS/400 release `[ps=-1]`
- [OBS-012] Unique in server mid-range: no other major supplier designed a system where separate processors handle enterprise production apps vs. file/print services in the same cabinet `[ps=-1]`
- [OBS-014] AS/400 survived and evolved: renamed iSeries (2000), System i, then IBM i; still active as IBM Power Systems in 2025 with active installed base globally; Aberdeen's prediction confirmed `[ps=-1]`
- [OBS-016] IBM Network Station was discontinued by 2001 as thin-client market failed to materialize at predicted scale; Network Computing vision partially delivered but Network Stations themselves were market failures `[ps=-1]`
- [OBS-017] AS/400 has 20+ year history; started as System/3; major architectural changes resulted in product name changes through progressively newer models `[ps=-1]`
- [OBS-018] Three NOS options: Novell NetWare, IBM LAN Server/400, and Microsoft NT Server; IBM proves ability to open AS/400 to customer requirements `[ps=-1]`
- [OBS-020] Users can transfer data from DB2/400 to NT applications via ODBC; useful for mass mailings, customized presentations from customer databases `[ps=-1]`
