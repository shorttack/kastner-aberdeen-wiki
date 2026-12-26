---
title: "State Street RAMP Interview for Maxtor Project"
slug: "study-state-street-ramp-interview-for-maxtor-p-fa94f8"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "state-street-ramp-interview-for-maxtor-p-fa94f8"
author: "Peter S. Kastner; David Hill"
date: "2003-04-01"
pub_year: 2003
type: "market-study"
subject_domain: "enterprise-storage / financial-services"
methodology: "face-to-face-interview, market-research, vendor-evaluation"
source_file: "State Street RAMP Interview for Maxtor Project.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 35
---

# State Street RAMP Interview for Maxtor Project


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.54 over 35 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.63 over 35 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Face-to-face RAMP (Rapid Analysis Market Profiling) interview with the VP Information Technology Data Management Services at State Street (Westwood MA), covering Unix SAN storage architecture, willingness to adopt low-cost ATA disk, EMC Symmetrix/DMX infrastructure, and backup/restore practices. State Street had ~1TB Unix storage, all on SAN, 70-80% FC, with EMC Symmetrix RAID-1 and planned DMX upgrade. The interviewee rated 7/7 likelihood to purchase low-cost disk despite SLA obligations to investment management clients, citing TCO savings. The interview captures the financial sector's early-mover posture toward midline storage and the multi-silo purchasing decision structure of large banks.


_Published 2003, author **Peter S. Kastner; David Hill**, type **market-study**._


## Summary

This 2003 Aberdeen Group study documents a Rapid Analysis Market Profiling interview with the Vice President of Information Technology Data Management Services at State Street, focusing on Unix SAN storage architecture and procurement strategies [OBS-001]. The financial institution reported annual revenues exceeding $5 billion and an IT budget of $129 million, with the CIO reporting directly to the President or CEO [OBS-001] [OBS-002] [OBS-003]. The organization maintained approximately 1 TB of available Unix storage, of which about 600 GB was allocated, with all Unix storage connected via a Storage Area Network [OBS-004] [OBS-005] [OBS-008].

The study details the specific technical composition of State Street’s infrastructure, noting that 70-80% of Unix storage utilized Fibre Channel while 20-30% used SCSI [OBS-009] [OBS-010]. The primary storage platform was identified as EMC Symmetrix configured in RAID-1, with plans in place to upgrade to the EMC DMX platform [OBS-011] [OBS-012]. Data profiles varied by function, with Online Transaction Processing data characterized as read-write, data warehouse data as read-only, and email data viewed as read-only or seldom-written [OBS-015] [OBS-016] [OBS-017]. In contrast, Corporate Actions data was classified as part of an active workflow rather than read-only [OBS-018].

Key findings highlight the interviewee’s strong preference for low-cost disk solutions, driven by total cost of ownership savings rather than simple device cost reductions [OBS-030]. The respondent rated the likelihood of purchasing low-cost disk within the next 12 months as 7 out of 7, the maximum possible score, despite Service Level Agreement obligations to investment management clients [OBS-021]. This willingness persisted even when considering a scenario with higher capacity and a 50% cost reduction accompanied by a slight availability reduction, which received a 6 out of 7 rating [OBS-019]. However, a scenario offering the same capacity with only a 30% cost reduction and slight availability drop received a much lower rating of 2 out of 7 [OBS-020].

The research also examined the organizational dynamics of storage procurement, identifying a multi-silo purchasing decision structure typical of large banks [OBS-031]. The study observed that SAN consolidation could complicate purchasing decisions across multiple operating systems if the IT department did not operate as a utility [OBS-032]. Regarding terminology, the interviewee associated low-cost storage with good overall TCO and active archiving with following business rules to move data, but was unfamiliar with the terms mezzanine or nearline storage [OBS-035].

The material notes an expected Unix storage growth of 15% over the following 12 months and a maximum desired storage utilization of 80% [OBS-006] [OBS-007]. While the study records the planned upgrade to EMC DMX, it marks the actual outcome of EMC DMX adoption in financial services as unverified [OBS-012] [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-030] TCO savings overall, not just device cost reduction `[ps=4]`
- [OBS-031] Multiple decision makers in large organizations; silo-based `[ps=4]`
- [OBS-032] SAN consolidation may complicate multi-OS purchasing decisions if IT not operating as utility `[ps=4]`
- [OBS-035] Low-cost storage = 'overall good TCO'; active archiving = 'follow business rules to move data'; mezzanine/nearline = unknown `[ps=3]`
- [OBS-001] Greater than $5 billion `[ps=0]`
- [OBS-002] $129 million `[ps=0]`
- [OBS-003] Reports to President/CEO `[ps=0]`
- [OBS-004] Approximately 1 TB `[ps=0]`
- [OBS-005] Approximately 600 GB `[ps=0]`
- [OBS-006] 15% `[ps=0]`
- [OBS-007] 80% `[ps=0]`
- [OBS-008] 100% SAN (Unix) `[ps=0]`
- [OBS-009] 70-80% `[ps=0]`
- [OBS-010] 20-30% `[ps=0]`
- [OBS-011] EMC Symmetrix (RAID-1) `[ps=0]`
- [OBS-012] EMC Symmetrix → DMX `[ps=0]`
- [OBS-013] [UNVERIFIED] `[ps=0]`
- [OBS-014] All production systems replicated to second data center `[ps=0]`
- [OBS-015] Read-write (not seldom-written) `[ps=0]`
- [OBS-016] Read-only `[ps=0]`
- [OBS-017] Read-only or seldom-written `[ps=0]`
- [OBS-018] Not read-only (part of workflow) `[ps=0]`
- [OBS-019] 6 out of 7 `[ps=0]`
- [OBS-020] 2 out of 7 `[ps=0]`
- [OBS-021] 7 out of 7 — maximum likelihood `[ps=0]`
