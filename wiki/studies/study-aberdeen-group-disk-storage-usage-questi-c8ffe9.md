---
title: "Aberdeen Group Disk Storage Usage Questionnaire (v1)"
slug: "study-aberdeen-group-disk-storage-usage-questi-c8ffe9"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-group-disk-storage-usage-questi-c8ffe9"
author: "Peter S. Kastner; David Hill (Aberdeen Group)"
date: "2003-02-01"
pub_year: 2003
type: "market-study"
subject_domain: "enterprise-storage / disk-tiering / ILM"
methodology: "ramp-survey-design, telephone-survey, quantitative-research"
source_file: "Aberdeen Group Disk Storage Usage Questionnaire.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 3.5
prescience_obs_count: 27
---

# Aberdeen Group Disk Storage Usage Questionnaire (v1)


## Overall prescience

- **Overall verdict:** medium, average 3.50 of 5 on 8 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.89 over 27 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.33 over 27 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> First version of the Aberdeen Group telephone survey questionnaire developed for the Maxtor RAMP project measuring enterprise disk storage usage patterns and receptivity to a midline ATA storage tier. The 28-question instrument covers total disk capacity, utilization, architecture breakdown (internal DAS / external DAS / SAN / NAS), OS platform distribution, redundancy schemes (RAID / mirroring / snapshot / remote copy / tape), cold data identification, technology willingness assessment, backup window issues, and terminology awareness. A demographic section captures company scope, job titles, revenues, IT budget, CIO reporting structure, and industry vertical. This v1 instrument was subsequently refined into Maxtor Survey v2.


_Published 2003, author **Peter S. Kastner; David Hill (Aberdeen Group)**, type **market-study**._


## Summary

The Aberdeen Group Disk Storage Usage Questionnaire (v1), authored by Peter S. Kastner and David Hill in 2003, was a telephone survey instrument developed for the Maxtor RAMP project [OBS-001]. The study examined enterprise disk storage usage patterns and receptivity to a midline ATA storage tier [Abstract]. The 28-question instrument covered total disk capacity, utilization, and architecture breakdowns including internal DAS, external DAS, SAN, and NAS [Abstract]. It also assessed OS platform distribution, redundancy schemes, cold data identification, technology willingness, backup window issues, and terminology awareness [Abstract].

Key findings and measurement approaches included the use of snapshot counts as a proxy for data value by measuring on-disk and tape copies [OBS-008]. The study identified the backup window as a structural pain point, noting issues such as running out of window time and job failure rates [OBS-016]. It distinguished remote copy from remote mirroring as separate protection methods [OBS-026]. The instrument measured total server-only disk capacity and actual used storage, excluding PCs and workstations [OBS-002] [OBS-003]. It also explored the hypothesis regarding the percentage of online data, such as closed transactions or old e-mail, that does not require highest-availability storage [OBS-009].

The survey investigated the context of disk capacity growing faster than speed, asking respondents if they would still move to larger capacity disks [OBS-011]. It assessed midline acceptability through a binary choice between higher-capacity/slightly-less-performance and same-size/similar-performance options for cold data migration [OBS-010]. SAN was listed before NAS in the architecture breakout, implying an ordering by enterprise primacy [OBS-024]. The study also measured formal SLA existence, informal criteria, and the consequences of unavailability and performance degradation [OBS-015].

Demographic data captured company scope, job titles, revenues, IT budget, CIO reporting structure, and industry vertical [Abstract]. Respondents were classified by geographic reach, job title across nine categories, revenue size in nine bands, and IT budget in nine bands [OBS-018] [OBS-019] [OBS-020] [OBS-021]. The CIO reporting line was recorded as reporting to the CFO, President-CEO, or other [OBS-022]. The instrument covered 25 industry verticals, ranging from Aerospace to Wholesale Trade [OBS-023]. This v1 instrument was subsequently refined into Maxtor Survey v2 [Abstract].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-008] Q8: Number of on-disk copies (excluding parity RAID) plus tape copies — directly measures copy proliferation `[ps=4]`
- [OBS-011] Q11: Despite capacity growing faster than speed, will you still move to larger capacity disks? `[ps=4]`
- [OBS-016] Q19-Q20: Backup window length (or online backup); specific issues — running out of window, job failure rate `[ps=4]`
- [OBS-026] Q7(e) remote mirroring vs. Q7(f) remote copying — treated as distinct protection methods `[ps=4]`
- [OBS-002] Q1: Total disk available (GB or TB) — server-only; PC/workstations excluded `[ps=3]`
- [OBS-004] Q4: Four-way split — internal DAS / external DAS / SAN / NAS — measured in GB/TB `[ps=3]`
- [OBS-010] Q10: Would you accept (a) higher-capacity/slightly-less-performance or (b) same-size/similar-performance for cold data migration? `[ps=3]`
- [OBS-024] SAN listed before NAS in architecture breakout — implicit ordering by enterprise primacy `[ps=3]`
- [OBS-001] Telephone survey questionnaire — version 1 of RAMP quantitative instrument `[ps=0]`
- [OBS-003] Q2: Actual used storage (GB/TB); Q3: Maximum desired utilization (%) `[ps=0]`
- [OBS-005] Q5: Expected storage growth in next 12 months (%) `[ps=0]`
- [OBS-006] Q6: Storage mapped to OS — mainframe / Unix / Windows / Other (GB/TB per OS) `[ps=0]`
- [OBS-007] Q7: Seven redundancy methods probed — RAID 5 / RAID 1 / indexed snapshot / full-volume snapshot / remote mirroring / remote copy / tape generations `[ps=0]`
- [OBS-009] Q9: What percentage of online data does not need highest-availability storage? (closed transactions / old e-mail) `[ps=0]`
- [OBS-012] Q12: Do you allow multiple applications to share an array? `[ps=0]`
- [OBS-013] Q13: SCSI / FC / ATA percentage breakout with drive sizes and rotational speeds `[ps=0]`
- [OBS-014] Q14: Do you have performance bottlenecks? If yes: CPU / storage / network. If no: expect future bottleneck? `[ps=0]`
- [OBS-015] Q15-Q18: Formal SLA existence / informal criteria / consequences of unavailability and performance degradation `[ps=0]`
- [OBS-017] Q21: nearline storage / active archiving / mezzanine storage — tested for awareness `[ps=0]`
- [OBS-018] Q22: Local / Regional / National / International / Global — five-level geographic scope `[ps=0]`
- [OBS-019] Q23: CIO / CTO / IS Director-Manager / Technical Specialist / Hardware Engineer / Software Engineer / Programmer / Systems Analyst / DBA / Other `[ps=0]`
- [OBS-020] Q25: Revenue from <$10M to >$5B in 9 bands `[ps=0]`
- [OBS-021] Q26: IT budget from <$1M to >$500M in 9 bands `[ps=0]`
- [OBS-022] Q27: CIO reports to CFO / President-CEO / Other `[ps=0]`
- [OBS-023] Q28: 25 industry verticals from Aerospace to Wholesale Trade `[ps=0]`
