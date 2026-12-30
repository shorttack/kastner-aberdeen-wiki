---
title: "ManageWORKS 2.2 Market Profile"
slug: "study-aberdeen-1996-dec-manageworks-22"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-dec-manageworks-22"
author: "Aberdeen Group"
date: "1996-03-01"
pub_year: 1996
type: "market-study"
subject_domain: "LAN-management-software"
methodology: "industry-analysis, competitive-profiling, document-review"
source_file: "1996 DEC - ManageWORKS 2.2 pr.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "low"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 3.0
prescience_mean: 3.0
prescience_obs_count: 20
---

# ManageWORKS 2.2 Market Profile


## Overall prescience

- **Overall verdict:** medium, average 3.00 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.45 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.30 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This Aberdeen Group product profile evaluates Digital Equipment Corporation's ManageWORKS 2.2, a multi-NOS LAN management platform designed for site and workgroup environments of 10 to 800 nodes. The study assesses ManageWORKS' architecture, partner ecosystem, and competitive positioning against McAfee and Symantec's Norton Administrator for Networks, concluding that its open, partner-extensible approach is unique in the market. Aberdeen highlights the product's advantage in enabling best-of-breed integrations across disparate network operating systems.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

This 1996 Aberdeen Group study evaluated Digital Equipment Corporation’s ManageWORKS 2.2, a multi-NOS LAN management platform designed for site and workgroup environments ranging from 10 to 800 nodes [OBS-001]. The assessment focused on the product’s architecture, its partner ecosystem, and its competitive positioning against rivals such as McAfee and Symantec’s Norton Administrator for Networks [Abstract]. The study concluded that ManageWORKS’ open, partner-extensible approach was unique in the market, offering a distinct advantage for integrating best-of-breed solutions across disparate network operating systems [Abstract].

The study detailed the technical architecture, identifying the Event Manager as the central processor and repository that logs alerts and forwards SNMP traps to enterprise managers [OBS-017]. Distributed Local Pollers collected status from specified nodes via TCP/IP sockets, while the ManageWORKS Console provided the user interface for monitoring and configuration [OBS-018]. The system supported multiple consoles accessing the same data simultaneously, with updates restricted to a single console, and allowed for the integration of any DOS or Windows application through the Object Creator Facility without requiring new code [OBS-020].

Aberdeen highlighted the strategic differentiation of ManageWORKS, noting that its open platform strategy allowed partners to provide domain-specific applications on top of DEC’s base functionality [OBS-002]. This approach contrasted sharply with the tightly integrated, proprietary suites offered by competitors like McAfee and Symantec, which were not designed for third-party integration [OBS-010]. The study asserted that this open integration model was unique in the LAN management market and appealed specifically to organizations building best-of-breed solutions [OBS-011].

The platform provided a consistent view of disparate networks, a capability Aberdeen stated no other product offered at the time [OBS-019]. It supported various NOS platforms, including NetWare, LAN Manager, and partial Windows NT, running on Windows 3.1, Windows 95, and Windows NT on Intel and Alpha systems [OBS-003]. Functional coverage extended to performance, security, and automation management through partners, with specific capabilities from LANDesk integrated for tasks such as software distribution and virus protection [OBS-015].

The study forecasted that the open platform strategy would position ManageWORKS to maintain a competitive edge in the LAN management market [OBS-012]. However, the material states that this strategic advantage did not materialize as predicted; Digital Equipment Corporation was acquired by Compaq in June 1998, and the ManageWORKS product line was subsequently discontinued [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-010] Tightly integrated proprietary product suite; not designed for third-party integration `[ps=3]`
- [OBS-011] ManageWORKS open integration approach is unique in the LAN management market; appeals to best-of-breed builders `[ps=3]`
- [OBS-019] ManageWORKS gives users a consistent view of disparate networks; no other product offers this `[ps=3]`
- [OBS-001] 10 to 800 managed nodes (site and workgroup level) `[ps=0]`
- [OBS-003] NetWare 3.x/4.x, LAN Manager 2.x, LAN Server, PATHWORKS, partial Windows NT `[ps=0]`
- [OBS-004] Windows 3.1, Windows for Workgroups, Windows 95, Windows NT on Intel and Alpha `[ps=0]`
- [OBS-005] ManageWORKS forwards SNMP traps to POLYCENTER, NetView for AIX, HP OpenView, or any SNMP-capable enterprise manager `[ps=0]`
- [OBS-006] Event Manager acts as processor/repository; pollers distribute across network; console provides UI `[ps=0]`
- [OBS-008] OEM licensing allows PC server and comms device vendors to use ManageWORKS as vendor-specific management base `[ps=0]`
- [OBS-009] Configuration management, hardware/software inventory, software distribution, metering, remote control, virus protection `[ps=0]`
- [OBS-012] Open platform strategy positions ManageWORKS to maintain competitive edge in LAN management market `[ps=0]`
- [OBS-015] Performance, accounting, software asset/configuration, network, security, storage, problem, automation management (via partners) `[ps=0]`
- [OBS-002] Open partner platform: DEC provides base functionality; partners provide domain-specific applications `[ps=-1]`
- [OBS-007] Allows plugging any DOS/Windows application into ManageWORKS without writing code `[ps=-1]`
- [OBS-013] Digital Equipment Corporation acquired by Compaq in June 1998; ManageWORKS product line discontinued `[ps=-1]`
- [OBS-014] POLYCENTER Manager on NetView positioned as higher-end SNMP platform for large installations beyond ManageWORKS scope `[ps=-1]`
- [OBS-016] User interface for event/network status viewing and monitoring parameter configuration `[ps=-1]`
- [OBS-017] Central processor and repository; logs all alerts; forwards SNMP traps to enterprise managers `[ps=-1]`
- [OBS-018] Distributed SNMP pollers tasked with collecting status from specified nodes/subnetworks; communicate with Event Manager via TCP/IP socket `[ps=-1]`
- [OBS-020] Multiple consoles can access same Event Manager data simultaneously (read-only); single console can update; data stored on separate file server `[ps=-1]`
