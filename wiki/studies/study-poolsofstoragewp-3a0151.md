---
title: "The Best Path to ILM Is Through Pools of Storage"
slug: "study-poolsofstoragewp-3a0151"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "poolsofstoragewp-3a0151"
author: "Aberdeen Group"
date: "2004-05-01"
pub_year: 2004
type: "white-paper"
subject_domain: "hosting-services"
methodology: "industry-analysis, prepared-candidate-finalization"
source_file: "poolsofstoragewp.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "not-applicable"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 12
---

# The Best Path to ILM Is Through Pools of Storage


## Overall prescience

- **Overall verdict:** no rating, only 3 scored claims and at least 5 are needed

> Aberdeen Group executive white paper (May 2004), underwritten by Maxtor Corporation, arguing that the best near-term path to information life cycle management (ILM) is a logical four-pool storage model: online (OLTP/high-activity DSS on FC/SCSI), midline (capacity-oriented enterprise-class ATA disk for active fixed/reference and compliance data at ~25% of FC/SCSI cost), nearline (disk-to-disk-to-tape backup), and offline (offsite tape for disaster recovery). Aberdeen projects ~45% annual compounded storage growth, notes midline storage at roughly $9/GB versus ~$30/GB for FC/SCSI arrays, and prescribes a six-step, five-year migration toward ILM, concluding that cross-application enterprise-wide ILM software is three to five years away (major deployments expected by ~2008).


_Published 2004, author **Aberdeen Group**, type **white-paper**._


## Summary

The study examined the optimal near-term path to information life cycle management (ILM), proposing a logical four-pool storage model consisting of online, midline, nearline, and offline tiers [OBS-002]. This framework categorizes storage based on activity levels and cost, with online storage handling high-activity tasks on FC/SCSI, midline storage utilizing capacity-oriented ATA disk for active fixed or reference data, nearline storage managing disk-to-disk-to-tape backups, and offline storage serving offsite disaster recovery needs [OBS-002]. The analysis was grounded in a survey where respondents rated various factors on a 10-point scale regarding their importance in acquiring storage in 2004 [OBS-004].

Key findings highlighted significant cost disparities and adoption gaps in enterprise storage. Most enterprise storage relied on FC/SCSI disk arrays costing roughly $30 per gigabyte [OBS-008]. In contrast, midline storage offered moderate random access for data that seldom or never changes at approximately 25% of the cost of FC/SCSI solutions [OBS-001]. Research examples placed midline storage prices in the $9.00 per gigabyte range, presenting an opportunity for savings by migrating fixed content data to this tier while freeing existing FC/SCSI storage for active content growth [OBS-009]. Despite these benefits, more than 70% of respondents had less than 25% of their data located in midline or nearline disk storage pools [OBS-007].

The material includes specific forecasts regarding market growth and technological maturity. Aberdeen projected an annual compounded storage growth rate of approximately 45% [OBS-001]. The study also forecasted that cross-application enterprise-wide ILM software would be three to five years away, with major deployments expected by approximately 2008 [OBS-001].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] About 25% of the cost of FC/SCSI for moderate random access on data that seldom or never changes. `[ps=4]`
- [OBS-009] Aberdeen research shows examples of midline storage in the $9.00 per gigabyte range. _The opportunity for significant savings by migrating fixed content data to new midline storage while freeing existing FC/SCSI storage for active content growth is obvious._ `[ps=4]`
- [OBS-002] Aberdeen defines four basic pools of storage (Figure 1): online, midline, nearline, and offline. `[ps=3]`
- [OBS-004] As shown in Figure 2, each factor was rated independently on a 10-point scale ranging from not important (1) to extremely important (10). `[ps=0]`
- [OBS-005] Respondents were asked the importance of a set of factors that they expect from midline and nearline disk, assuming a 50% lower cost per gigabyte (Figure 3). `[ps=0]`
- [OBS-007] Much more than 70% of the respondents have less than 25% of their data in a midline or nearline disk storage pool. `[ps=0]`
- [OBS-008] Thus, most enterprise storage, as every IT executive knows, is FC/SCSI disk arrays at roughly $30 a gigabyte. `[ps=0]`
- [OBS-011] Today, the focus should be on targeted solutions (Figure 4). `[ps=0]`
- [OBS-012] ## **Figure 4: Evolution of ILM Solutions over Time** `[ps=0]`
- [OBS-003] **Figure 1: Application-Based Pools of Storage** `[ps=-1]`
- [OBS-006] **Figure 2: Importance of Factors in Acquiring Storage in 2004** `[ps=-1]`
- [OBS-010] **Figure 3: Features Important for Selecting Midline and Nearline Disk** `[ps=-1]`
