---
title: "Powerful Network Management Made Easy"
slug: "study-powerful-network-management-4cb125"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "powerful-network-management-4cb125"
author: "Aberdeen Group"
date: "1997-10-10"
pub_year: 1997
type: "market-study"
subject_domain: "network-systems-management"
methodology: "competitive-profiling,benchmarking,expert-opinion"
source_file: "1997 Powerful Network Management Made Easy pvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "low"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.22
prescience_obs_count: 27
---

# Powerful Network Management Made Easy


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.63 over 27 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.41 over 27 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group compares Tivoli's TME 10 NetView 5.0 (on NT) against Hewlett-Packard's OpenView Network Node Manager (NNM) 5.0 for managing networks from NT servers. The study evaluates both products across four criteria: ease of use, ability to drill down to problems quickly, cost-effective management, and IP address management. Aberdeen strongly recommends Tivoli's TME 10 NetView for branch-office and distributed NT environments, citing its superior Windows-native GUI, Mid-Level Manager (agent) architecture, DHCP support, and SmartSets capability.


_Published 1997, author **Aberdeen Group**, type **market-study**._


## Summary

The 1997 Aberdeen Group study compared Tivoli’s TME 10 NetView 5.0 against Hewlett-Packard’s OpenView Network Node Manager (NNM) 5.0 for managing networks from NT servers [Abstract]. The evaluation focused on four specific criteria: ease of use, the ability to drill down to problems quickly, cost-effective management, and IP address management [Abstract]. At the time, HP held a leading position in the network management market in terms of both market share and mindshare, supported by a large installed base and strong marketing [OBS-001]. The broader market for integrated network and systems management was described as a two-horse race between IBM Tivoli and Computer Associates at the enterprise level, with HP and Sun leading below that tier [OBS-017].

Tivoli’s TME 10 NetView 5.0, released in September 1997, was designed specifically for branch-office NT environments using a Mid-Level Manager agent architecture [OBS-002]. This architecture allowed agents to collect data on branch devices and filter only relevant information to a centralized server, reducing hardware and administrative overhead [OBS-003]. In contrast, HP NNM required the full package to be licensed and deployed at every monitored location, processing all event data unfiltered, which led to wasted bandwidth and system delays [OBS-004]. Tivoli’s product also featured a Windows-native GUI with drop-down menus parallel to the Microsoft Office suite, which reduced training time compared to NNM’s time-consuming navigation [OBS-009].

The study highlighted Tivoli’s advantages in drill-down speed and IP address management. TME 10 NetView offered prebuilt report formats launchable with a single click and dynamic event updates without user intervention [OBS-014]. It was also the first network management product to adopt the Dynamic Host Configuration Protocol (DHCP), which helped reduce false alarms from users turning off terminals by distinguishing between powered-off and broken devices [OBS-005]. Additionally, Tivoli’s SmartSets capability allowed for dynamically updated groups of nodes, improving exception reporting and proactive management [OBS-006].

Aberdeen strongly recommended Tivoli’s TME 10 NetView for branch-office and distributed NT environments, citing its superior GUI, agent architecture, DHCP support, and SmartSets capability [Abstract]. The firm predicted that HP’s NNM was destined to fall further behind as Tivoli moved forward, unless HP redirected its commitment to customer needs [OBS-019]. Aberdeen attributed HP’s potential loss of momentum to complacency and a lack of investment in product R&D, which caused NNM to lag in user-friendliness, efficiency, and breadth [OBS-011].

Later outcomes described in the material indicate that Tivoli’s brand became the dominant IBM systems management platform through the 2000s, with NetView for z/OS remaining active as of 2026 [OBS-022]. Conversely, HP discontinued NNM version 6.4/6.41 in December 2007 and its final version, 7.5x, in May 2010 [OBS-021]. The HP Software division, which included OpenView heritage products, was sold to MicroFocus in 2017 and subsequently to OpenText in 2022 [OBS-023].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-006] Dynamically updated groups of nodes (e.g. 'down routers' 'all printers'); automatic addition when router goes down; improves exception reporting and proactive management `[ps=5]`
- [OBS-022] TME 10 NetView evolved into IBM Tivoli NetView; Tivoli brand became dominant IBM systems management platform through 2000s; NetView for z/OS still active as of 2026 for mainframe management `[ps=5]`
- [OBS-003] Mid-Level Manager agents collect data on branch office devices and filter only relevant data up to centralized server; Central NetView + Regional NetView + MLM agents `[ps=4]`
- [OBS-011] HP reached success then lost momentum; competitors filled vacuum; complacency and lack of investment in product R&D caused NNM to fall behind in user-friendliness / efficiency / breadth `[ps=4]`
- [OBS-014] TME 10 NetView advantage: prebuilt report formats launchable with single click; dynamic event updates without user intervention; SmartSets for proactive exception reporting `[ps=4]`
- [OBS-027] IBM acquisition prior to v5.0 brought additional technical resources and expertise providing catalyst for significant enhancements from TME 10 NetView version 4.1 `[ps=4]`
- [OBS-001] HP leads network management market in both market share and mindshare; large installed base of hardware and software; worldwide presence; strong marketing `[ps=3]`
- [OBS-004] HP NNM requires full package licensed and deployed at each location to be monitored; processes all event data unfiltered; leads to wasted bandwidth and system delays `[ps=3]`
- [OBS-005] TME 10 NetView was first network management product to adopt Dynamic Host Configuration Protocol (DHCP); reduces false alarms from users turning off terminals `[ps=3]`
- [OBS-007] HP NNM web browser is static text-only HTML format; requires third-party supplier separately; text-based table reports time-consuming to decipher `[ps=3]`
- [OBS-008] NetView uses Netscape browser with combination of Java / JavaScript / HTML formats; view-only at publication time; full security/remote management planned by end 1998 `[ps=3]`
- [OBS-009] TME 10 NetView fully exploits Windows APIs; drop-down menus parallel Microsoft Office suite; reduces training time; NNM navigation time-consuming with excessive windows `[ps=3]`
- [OBS-012] HP recently announced addition of 200-300 new sales staff for OpenView — described as a small step but not addressing root problem `[ps=3]`
- [OBS-013] TME 10 NetView advantage: Windows-native GUI; Office-parallel drop-down menus; drag-and-drop; sidebar navigation history; reduces training time and cost `[ps=3]`
- [OBS-021] HP discontinued NNM version 6.4/6.41 effective December 31 2007; final version was 7.5x discontinued May 2010; product line sold to MicroFocus then OpenText `[ps=3]`
- [OBS-019] Aberdeen predicts NNM destined to fall further behind as Tivoli moves forward unless HP redirects commitment to customer needs `[ps=2]`
- [OBS-020] Aberdeen highly recommends TME 10 NetView for managers evaluating cost-effective robust scalable NT management options; leadership role in market `[ps=2]`
- [OBS-017] Integrated network and systems management is a 'two-horse race' between IBM Tivoli TME and Computer Associates CA-Unicenter at enterprise level; HP and Sun lead below enterprise level `[ps=1]`
- [OBS-002] Tivoli completely rewrote TME 10 NetView 5.0 to fully exploit Windows APIs; designed for branch office NT environments with Mid-Level Manager agent architecture `[ps=0]`
- [OBS-010] SAM revises multiple locations simultaneously with single button press; NNM requires manual updates at each location; SAM ships on Unix; usable from Unix to execute on NT `[ps=0]`
- [OBS-015] TME 10 NetView advantage: Regional NetView small footprint for branch offices; fraction of cost of full implementation; Mid-Level Managers reduce hardware/admin overhead `[ps=0]`
- [OBS-016] TME 10 NetView advantage: first to adopt DHCP; reduces false alarms from powered-off devices; distinguishes blue (off) from red (broken) `[ps=0]`
- [OBS-018] Released September 1997 `[ps=0]`
- [OBS-023] Hewlett-Packard split into HP Inc. and Hewlett Packard Enterprise in 2015; HP Software division (including OpenView heritage products) sold to MicroFocus in 2017 and then to OpenText in 2022 `[ps=0]`
- [OBS-024] TME 10 NetView supports: Unix AIX / Digital UX / Solaris / NT on Alpha and Intel `[ps=0]`
