---
title: "Safeway Damages Report: Expert Opinion on Consonus Data Center Incident"
slug: "study-safeway-damages-report-draft-b502f4"
page_type: "study"
tags: ["type/study", "collection/expert-report"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "safeway-damages-report-draft-b502f4"
author: "Hugh Bishop with Peter Kastner"
date: "2003-12-01"
pub_year: 2003
type: "expert-report"
subject_domain: "it-disaster-recovery"
methodology: "document-review, field-research, benchmarking"
source_file: "Safeway-Damages-Report-01-Draft-2003-12.doc-2.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.88
prescience_obs_count: 40
---

# Safeway Damages Report: Expert Opinion on Consonus Data Center Incident


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.44 over 39 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.44 over 39 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Expert damages opinion by Aberdeen Group (Hugh Bishop with Peter Kastner) analyzing the impact of a February 2002 fire suppression system discharge at the Consonus data center on Safeway Inc.'s 40-node Teradata data warehouse system. Assesses hardware damage valuation, business interruption costs, data recovery efforts, and the strategic importance of Teradata to Safeway's retail operations.


_Published 2003, author **Hugh Bishop with Peter Kastner**, type **expert-report**._


## Summary

The Aberdeen Group study, authored by Hugh Bishop and Peter Kastner in 2003, examined the financial and operational impact of a February 2002 fire suppression system discharge at the Consonus data center on Safeway Inc.'s 40-node Teradata data warehouse [OBS-006]. The report assessed hardware damage valuation, business interruption costs, and data recovery efforts, noting that the incident caused over 144 hours of complete downtime and 111 hours of degraded performance [OBS-007]. It also highlighted the strategic importance of the system, which supported more than 25 applications across three classes, including real-time operational data stores [OBS-005].

Key findings indicated that Safeway had invested $16.7 million in the Teradata hardware, with the system expanding from 28 nodes in 2000 to 40 nodes by early 2002 [OBS-003]. The analysis determined that full replacement was preferable to repair due to concerns over data integrity and latent hardware damage from fire suppression chemicals [OBS-039]. The study identified significant opportunity costs, including delayed application rollouts and the inability to evolve the system during recovery, which froze the platform while competitors advanced [OBS-011]. Additionally, the report noted risks regarding permanent loss of data confidence and undetected data loss that might surface later [OBS-012].

The damages were calculated using a three-tier methodology covering direct recovery costs, direct replacement costs, and business interruption costs [OBS-038]. The study emphasized that the data warehouse was a strategic asset, with its loss or degradation potentially impairing Safeway's competitive position in grocery retail [OBS-035]. Safeway benchmarked its ambitions against competitors like Walmart, which operated the world's largest Teradata system at the time [OBS-027]. The report also contextualized the market environment, noting Teradata's $1.226 billion revenue and an installed base of approximately 700 systems worldwide [OBS-001].

Regarding forecasts, the study stated that the Teradata platform was expected to remain the leading purpose-built data warehouse for large-scale retail analytics [OBS-036]. The material provides subsequent context on this outlook, noting that Teradata spun off from NCR in 2007 and remained an active, independent company in 2025, having shifted to cloud offerings while facing competition from Snowflake and Databricks [OBS-024]. The report also mentions that Informix was acquired by IBM in 2001, a move that validated Safeway's decision to migrate away from that platform [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-024] Teradata spun off from NCR as independent company in 2007; became publicly traded on NYSE `[ps=5]`
- [OBS-037] Teradata remains active as independent company in 2025; shifted to cloud (Teradata Vantage) but faces competition from Snowflake and Databricks `[ps=5]`
- [OBS-011] Planned application rollouts delayed by the incident — opportunity cost beyond direct damages `[ps=4]`
- [OBS-012] Risk of permanent loss of data confidence — users may not trust data warehouse outputs after corruption event `[ps=4]`
- [OBS-014] Business interruption during recovery — grocery retail operations depend on daily/weekly data cycles `[ps=4]`
- [OBS-016] Inability to evolve the system during recovery period — platform frozen while competitors advanced `[ps=4]`
- [OBS-023] Sun Microsystems acquired by Oracle in 2010 for $7.4B — SPARC platform eventually discontinued `[ps=4]`
- [OBS-027] Walmart operated the world's largest Teradata system — Safeway benchmarked its DW ambitions against Walmart and Kroger `[ps=4]`
- [OBS-028] Used Teradata equipment had limited resale market — replacement cost significantly exceeds residual value `[ps=4]`
- [OBS-029] Safeway was building an Operational Data Store (Class 3 applications) for real-time retail data — most advanced tier of DW deployment `[ps=4]`
- [OBS-035] Data warehouse is a strategic asset — loss or degradation would permanently impair Safeway's competitive position in grocery retail `[ps=4]`
- [OBS-038] Damages calculated using three-tier methodology: direct recovery costs; direct replacement costs; business interruption costs — standard approach for IT disaster claims `[ps=4]`
- [OBS-040] Safeway's DW investment trajectory — from $10.2M initial to $16.7M total — demonstrated increasing strategic commitment to analytics-driven retail `[ps=4]`
- [OBS-013] Risk of undetected data loss — some corrupted data may not be identified until much later `[ps=3]`
- [OBS-022] Informix acquired by IBM in 2001 for $1B — validating Safeway's decision to migrate away `[ps=3]`
- [OBS-036] Teradata platform expected to remain the leading purpose-built data warehouse for large-scale retail analytics `[ps=3]`
- [OBS-039] Expert opinion: full replacement preferred over repair due to data integrity concerns and risk of latent hardware damage from fire suppression chemicals `[ps=3]`
- [OBS-001] $1.226 billion Teradata division revenue `[ps=0]`
- [OBS-002] Approximately 700 Teradata systems installed worldwide; ~100 new systems per year `[ps=0]`
- [OBS-003] 40-node Teradata system by February 2002; original 28 nodes bought January 2000, 6 added July 2001, 4 more bought October 2001 `[ps=0]`
- [OBS-004] $16.7 million total Teradata hardware investment ($10.2M original + $6.5M expansions) `[ps=0]`
- [OBS-005] 25+ applications in 3 classes: Class 1 (static/ad-hoc); Class 2 (daily batch); Class 3 (ODS real-time) `[ps=0]`
- [OBS-006] Inergen fire suppression system discharged on February 6 2002 at Consonus Salt Lake City data center `[ps=0]`
- [OBS-007] 144+ hours of complete system downtime following the fire suppression discharge `[ps=0]`
- [OBS-008] 111 hours of degraded performance after initial recovery `[ps=0]`
