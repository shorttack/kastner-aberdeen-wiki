---
title: "RAMP Interview: Inovant / Visa (Maxtor Midline Storage Study)"
slug: "study-inovant-ramp-interview-for-maxtor-projec-e7f75d"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "inovant-ramp-interview-for-maxtor-projec-e7f75d"
author: "Peter S. Kastner, David Hill"
date: "2003-04-01"
pub_year: 2003
type: "market-study"
subject_domain: "enterprise-storage / financial-sector-storage / midline-disk-evaluation"
methodology: "ramp-interview, face-to-face, industry-analysis"
source_file: "Inovant RAMP Interview for Maxtor Project.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 4.67
prescience_obs_count: 34
---

# RAMP Interview: Inovant / Visa (Maxtor Midline Storage Study)


## Overall prescience

- **Overall verdict:** high, average 4.67 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.56 over 34 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.47 over 34 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Face-to-face RAMP interview with the Department Head for Direct Exchange Infrastructure at Inovant (Visa's technology subsidiary), capturing the financial-sector perspective on ATA midline storage adoption. Inovant operated 20TB with 30% utilization, 95% Fibre Channel, and rated willingness to adopt low-cost disk at only 2/7 due to extreme SLA requirements for member bank transactions. The credit card dispute image application (10TB, 50% read-only, DB2) represented a major static-data use case that theoretically suited lower-cost storage but was protected by availability requirements too stringent to permit migration.


_Published 2003, author **Peter S. Kastner, David Hill**, type **market-study**._


## Summary

The 2003 Aberdeen Group study examined Inovant, Visa’s technology subsidiary, through a face-to-face RAMP interview with the Department Head for Direct Exchange Infrastructure [Abstract]. The research focused on the financial sector’s perspective regarding the adoption of ATA midline storage, specifically evaluating how extreme service level agreement (SLA) requirements influenced storage decisions for member bank transactions [Abstract]. At the time, Inovant operated a 20TB storage environment with only 30% utilization [OBS-001] [OBS-002], supported by a $70M IT budget [OBS-003].

The study found that Inovant’s storage architecture was heavily reliant on Fibre Channel, with 95% of interfaces being FC and only 5% SCSI [OBS-006]. The operating system split was 90% Unix-Linux and 10% Windows, with Windows environments using 100% Direct-Attached Storage (DAS) and Unix-Linux environments using 100% Network-Attached Storage (NAS) [OBS-004] [OBS-005]. Growth rates over the preceding 12 months were 75% for Unix-Linux storage and 50% for Windows storage [OBS-007] [OBS-008]. The organization identified CPU bottlenecks rather than disk bottlenecks as the primary performance constraint [OBS-026].

A key finding was the low willingness to adopt low-cost disk alternatives, rated at only 2 out of 7, due to supercritical availability requirements [OBS-009] [OBS-012]. The study noted that organizations running customer-facing applications with strong SLAs would not consider low-cost disk for those applications [OBS-021]. Consequently, the prognosis for ATA adoption in primary and SLA-bound storage within the financial sector was deemed very unlikely [OBS-028]. The main challenge identified was changing the mindset regarding which applications could utilize low-cost disk alternatives [OBS-023].

The credit card dispute image application, which comprised 10TB of data, was identified as an ideal candidate for lower-cost storage tiers if availability barriers could be overcome [OBS-014] [OBS-030]. This application consisted of 50% read-only data and ran on a centralized DB2 topology with planned replication [OBS-013] [OBS-016]. Despite being a major static-data use case, it remained protected by availability requirements too stringent to permit migration to cheaper storage [Abstract]. Applications development organizations with cradle-to-grave responsibility were identified as the actual storage decision-makers, rather than operations teams [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-023] Challenge is to change thinking about which applications could use low-cost disk alternatives `[ps=5]`
- [OBS-015] growth as more banks sign up `[ps=4.5]`
- [OBS-030] 10TB dispute image app is ideal candidate for lower-cost storage tier if availability barriers overcome `[ps=4.5]`
- [OBS-001] 20 TB `[ps=0]`
- [OBS-002] 30% `[ps=0]`
- [OBS-003] $70M `[ps=0]`
- [OBS-004] 10% Windows / 90% Unix-Linux `[ps=0]`
- [OBS-007] 50% `[ps=0]`
- [OBS-008] 75% `[ps=0]`
- [OBS-009] 2 of 7 `[ps=0]`
- [OBS-010] 2 of 7 `[ps=0]`
- [OBS-011] 3 of 7 `[ps=0]`
- [OBS-012] supercritical `[ps=0]`
- [OBS-013] 50% `[ps=0]`
- [OBS-014] 10 TB `[ps=0]`
- [OBS-016] DB2 centralized; replication planned `[ps=0]`
- [OBS-017] San Mateo CA (15TB); McLean VA (5TB); Denver CO `[ps=0]`
- [OBS-018] 8-10 `[ps=0]`
- [OBS-019] no problem with window but jobs fail at unacceptable rate `[ps=0]`
- [OBS-020] less than once per year `[ps=0]`
- [OBS-021] Organizations running customer-facing applications with strong SLAs will not consider low-cost disk for those applications `[ps=0]`
- [OBS-022] Applications development organizations with cradle-to-grave responsibility may be actual storage decision makers over ops `[ps=0]`
- [OBS-024] EMC `[ps=0]`
- [OBS-025] dedicated full-time storage team `[ps=0]`
- [OBS-027] optical or virtual tape `[ps=0]`
