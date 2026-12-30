---
title: "Mid-Line Disk Storage: Emerging as Significant Cost-Saving Opportunity"
slug: "study-mid-line-storage-white-paper-06-13-03-3-7a2c62"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "mid-line-storage-white-paper-06-13-03-3-7a2c62"
author: "Peter S. Kastner / Aberdeen Group"
date: "2003-06-13"
pub_year: 2003
type: "white-paper"
subject_domain: "Enterprise Storage / Information Lifecycle Management"
methodology: "Primary market research; 75 face-to-face and telephone interviews with storage managers at companies $1B+ revenue; survey research; analyst field research"
source_file: "Mid-Line-Storage-White-Paper-06-13-03-3.doc"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.47
prescience_obs_count: 55
---

# Mid-Line Disk Storage: Emerging as Significant Cost-Saving Opportunity


## Overall prescience

- **Overall verdict:** high, average 4.47 of 5 on 15 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.67 over 55 usable obs -> high [high>=3.5, medium>=2.0]. Recomputed 2026-12-24 after merging copies of this study.
- **5-year verdict:** high — 5y Rule A: mean=4.00 over 55 usable obs -> high [high>=3.5, medium>=2.0]. Recomputed 2026-12-24 after merging copies of this study.

> Seminal Aberdeen Group white paper defining "mid-line storage" as a new enterprise storage tier between high-performance Fibre Channel/SCSI disks and tape. Based on primary research with 75 storage managers at $1B+ enterprises. Defines four-level storage pyramid with mid-line ATA disks as a distinct tier. Key findings: ATA disks offer 2-8x capacity of FC/SCSI at ~half the cost per GB; 75% of storage buyers moderately or highly likely to purchase mid-line storage; over 60% report data restorations more than once a year; over 80% face backup window problems. Introduces Information Lifecycle Management (ILM) framework. Authored by Peter Kastner and David Hill of Aberdeen Group; sponsored by Maxtor Corporation.


_Published 2003, author **Peter S. Kastner / Aberdeen Group**, type **white-paper**._


## Summary

The 2003 Aberdeen Group white paper, authored by Peter Kastner and David Hill, examined the emergence of "mid-line storage" as a distinct enterprise storage tier positioned between high-performance Fibre Channel/SCSI disks and tape [OBS-037]. Based on primary research with 75 storage managers at enterprises with revenues exceeding $1 billion, the study defined a four-level storage pyramid that included solid-state disks for ultra-performance, high-performance FC/SCSI for mission-critical OLTP, mid-line ATA for fixed content and aged data, and tape for backup and off-site restoration [OBS-046]. The research aimed to establish Information Lifecycle Management (ILM) as a framework for managing these tiers, noting that most data resides in a "middle age" where its value is lower and mid-line disk is most appropriate [OBS-053].

Key findings indicated that ATA disks offered two to eight times the capacity of FC/SCSI drives, with individual ATA drives reaching up to 300 GB compared to 142, 72, or 36 GB for FC/SCSI counterparts [OBS-010]. These mid-line solutions cost approximately half per gigabyte compared to high-performance options, allowing large FC environments of 30TB or more to save over $100,000 on deals that previously exceeded $300,000 [OBS-011] [OBS-044]. The study found that 75% of storage buyers were moderately or highly likely to purchase mid-line storage, driven by operational challenges such as backup window problems faced by over 80% of respondents and data restoration needs reported by over 60% [OBS-027] [OBS-028]. The authors argued that mid-line storage was compatible with existing SAN and NAS infrastructure and could achieve enterprise-class reliability when combined with RAID [OBS-035] [OBS-027].

The material includes specific forecasts regarding the adoption and naming conventions of storage tiers. The study predicted that by 2006, tiered storage would become a standard feature of every enterprise storage product, citing Warner Bros. as an early adopter of a multi-tiered FC/SATA/tape environment [OBS-052]. It also forecasted that the lexicon for storage hierarchies would include "Nearline" for disk-based backup and staging and "Offline" for tape archives [OBS-054]. Regarding outcomes, the material notes that a 2011 estimate by Wikibon projected SATA high-capacity disks would hold 85% of enterprise data and account for 40% of storage spend by 2015, verifying the long-term shift toward this tier [OBS-047]. The study concluded that effective ILM management would allow enterprises to cut disk storage costs, balance performance to need, and achieve greater scalability [OBS-050].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-028] Required for automated tiering; greatest savings with auto-migration online->midline->tape `[ps=5]`
- [OBS-031] Lower capacity and much higher cost vs ATA; misused for inactive fixed content `[ps=5]`
- [OBS-034] Partial — if read/write data can be clearly segregated; best for new implementations `[ps=5]`
- [OBS-036] "Quiet storage revolution" — trend recognized but enterprises still learning best use `[ps=5]`
- [OBS-039] IT must adopt QoS perspective and formal/informal SLAs to differentiate storage tiers `[ps=5]`
- [OBS-040] Eliminates tape drive/media errors; higher backup completion rate via RAID; simplifies admin `[ps=5]`
- [OBS-048] Traditional OLTP (order entry): update-intensive; keep on high-performance disk; closed transactions (shipped orders) may move to midline `[ps=5]`
- [OBS-049] X-rays MRIs: fixed after creation; low access frequency; midline sufficient. Large distribution files (MP3 video): read-only copies; midline or high-perf depending on performance requirements `[ps=5]`
- [OBS-050] Enterprises that manage ILM effectively will: cut disk storage costs; balance performance to need; focus IT administrator resources; achieve greater scalability and flexibility `[ps=5]`
- [OBS-002] >20% immediately; >50% eventually `[ps=4]`
- [OBS-003] 75% `[ps=4]`
- [OBS-051] Time and technology have arrived for mid-line storage to become a critical and cost-effective component of every enterprise storage strategy `[ps=4]`
- [OBS-053] Most data is in middle age where value is less and where mid-line disk is most appropriate `[ps=4]`
- [OBS-025] High — query intensive, primarily sequential reads; cost-per-GB compelling `[ps=3]`
- [OBS-027] Enterprise-class acceptable; negligible availability gap vs high-perf when RAID applied `[ps=3]`
- [OBS-001] >50% `[ps=0]`
- [OBS-004] >60% `[ps=0]`
- [OBS-005] 20% `[ps=0]`
- [OBS-006] ~67% `[ps=0]`
- [OBS-007] ~50% `[ps=0]`
- [OBS-008] ~50% `[ps=0]`
- [OBS-009] >80% `[ps=0]`
- [OBS-012] up to 5x higher `[ps=0]`
- [OBS-013] $7,000-$10,000 `[ps=0]`
- [OBS-014] $15,000-$20,000 `[ps=0]`
