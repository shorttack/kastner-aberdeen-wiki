---
title: "A six-step recipe for adopting ILM over time (file copy headed Waiting for ILM?)"
slug: "study-computerworld-ilm-waiting-2004"
page_type: "study"
tags: ["type/study", "collection/expert-report"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "computerworld-ilm-waiting-2004"
author: "Peter S. Kastner"
date: "2004-08-18"
pub_year: 2004
type: "expert-report"
subject_domain: "enterprise-storage"
methodology: "industry-analysis, expert-opinion, storage-architecture"
source_file: "computerworld-ilm-article-15f604/_raw_text.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.53
prescience_obs_count: 32
---

# A six-step recipe for adopting ILM over time (file copy headed Waiting for ILM?)


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.75 over 32 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.16 over 32 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Published by Computerworld on August 18, 2004 as A six-step recipe for adopting ILM over time (record a-six-step-recipe-for-adopting-ilm-over-8cb71a). This is the author's file copy, headed Waiting for ILM? and dated July 29, 2004. The column by Aberdeen's Peter Kastner defines Information Life Cycle Management (ILM) as policy-driven data migration across a storage hierarchy and argues that cross-application ILM software is 4-5 years from maturity. Kastner provides a practical six-step recipe for enterprises to begin ILM adoption immediately using a four-pool storage model (Online/Midline/Nearline/Offline). The article predicts that mature ILM software arriving circa 2008-2010 will reduce storage-related production hours by 80%.


_Published 2004, author **Peter S. Kastner**, type **expert-report**._


## Summary

The study defines Information Life Cycle Management (ILM) as the policy-driven management of information as its value changes, causing data to migrate across a storage hierarchy [OBS-001]. It argues that while cross-application ILM software was four to five years away from maturity, estimated at circa 2008-2009, enterprises should not wait for this software to begin adoption [OBS-002]. Instead, the author recommends an immediate six-step recipe for implementation [OBS-004]. This approach utilizes a four-pool storage model consisting of Online, Midline, Nearline, and Offline tiers, which was increasingly adopted by IT professionals [OBS-006].

The proposed model categorizes data to optimize cost and performance. The Online pool handles high-activity dynamic data like OLTP on expensive FC/SCSI disks [OBS-028]. The Midline pool, defined as capacity-oriented disks for active fixed content and compliance data, costs approximately 25% of FC/SCSI and is suited for the more than half of enterprise data that is semi-structured or unstructured [OBS-029]. The Nearline pool adds disk-to-disk backup to existing tape pools, compressing backup times by up to 50% [OBS-030]. The Offline pool remains offsite sequential tape for disaster recovery, though it carries significant litigation liability regarding data retention policies [OBS-031].

Policy creation for ILM is described as non-trivial, involving many stakeholders starting with legal departments [OBS-017]. Data classification relies on three axes: type of data, frequency of access, and storage pool assignment [OBS-013]. Compliance data is cited as a primary driver for the midline tier alongside fixed content [OBS-032]. The study notes that storage virtualization was becoming embedded and automation was reducing intervention demands on storage personnel [OBS-019]. It further states that full legal and audit compliance sign-off on automated ILM policy management would not occur before 2008-2010 [OBS-025].

The material forecasts that mature ILM software arriving circa 2008-2010 would reduce storage-related production hours by 80% [OBS-002]. It also predicts that disk-to-disk backup libraries would become the primary nearline tier by 2008-2010, relegating tape to offline disaster recovery only [OBS-011]. Additionally, the study projects that growth in FC/SCSI would be modest as the midline pool absorbed much of the data previously on expensive disks [OBS-021]. Despite an 80% efficiency gain, the study forecasts that total storage volume in 2010 would exceed 2004 levels because growth would override efficiency savings [OBS-026].

Later outcomes confirmed several of these predictions. By 2008-2010, disk backup libraries had indeed become the primary nearline tier, with tape relegated to offline disaster recovery [OBS-011]. Storage virtualization and automated tiering became standard features in enterprise storage arrays by 2010 [OBS-020]. The predicted 80% reduction in storage-related production hours was broadly achieved through automated tiering, which significantly reduced manual intervention [OBS-024]. Furthermore, FC growth moderated as predicted, with 85% of enterprise data residing on SATA/midline drives by 2011, representing only 40% of storage spend [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-012] Offline tapes represent enormous liability in litigation; data retention policy adherence is critical `[ps=5]`
- [OBS-017] Policy creation involves many enterprise interested parties — starting with legal — and will not be trivial `[ps=5]`
- [OBS-019] Virtualization becoming embedded; automation reduces problem intervention demands on storage personnel `[ps=5]`
- [OBS-026] More storage will exist in 2010 than in 2004 even with 80% efficiency gain — growth overrides efficiency savings `[ps=5]`
- [OBS-029] Midline: capacity-oriented disks for active fixed content and compliance data; ~25% cost of FC/SCSI; moderate random access `[ps=5]`
- [OBS-001] Policy-driven management of information as it changes value throughout its life cycle; data and data sets migrate around a storage hierarchy based on enterprise storage policy. `[ps=4]`
- [OBS-008] More than half of enterprise data is semi-structured or unstructured and seldom changing — suited for midline tier `[ps=4]`
- [OBS-009] Industry projections of storage growth at 45% per year driving huge swing toward reference data on midline disks `[ps=4]`
- [OBS-011] Disk backup libraries became primary nearline tier by 2008-2010; tape relegated to offline DR only as predicted. `[ps=4]`
- [OBS-013] Three axes: (1) type of data (structured/semi-structured/unstructured), (2) use/frequency of access, (3) storage pool assignment `[ps=4]`
- [OBS-021] Growth in FC/SCSI will be modest as midline pool absorbs much of what was on expensive disks `[ps=4]`
- [OBS-022] Wikibon 2011: 85% of enterprise data on SATA/midline drives representing only 40% of storage spend. FC growth moderated exactly as predicted. `[ps=4]`
- [OBS-025] Full legal and audit compliance sign-off on automated ILM policy management will not occur before 2008-2010 `[ps=4]`
- [OBS-028] Online dynamic data: OLTP and high-activity DSS on FC/SCSI disks including structured database data; highest performance tier `[ps=4]`
- [OBS-030] Nearline buffered data: adds midline disk-to-disk backup and restore to existing tape pool; compresses backup times by up to 50% `[ps=4]`
- [OBS-031] Offline data: offsite sequential tape for disaster recovery; no change from current practice; data retention liability risk `[ps=4]`
- [OBS-032] Compliance data cited as a primary use case for the midline disk storage tier alongside fixed content `[ps=4]`
- [OBS-002] Cross-application management software for integrated enterprise-wide ILM is 4-5 years away (circa 2008-2009) `[ps=3]`
- [OBS-004] Begin ILM adoption immediately using six-step recipe; waiting for software maturity is a poor approach `[ps=3]`
- [OBS-005] SANs supplemented with NAS are affordable now for even small enterprises `[ps=3]`
- [OBS-007] Midline (ATA/SATA) disks cost approximately 25% of FC/SCSI cost for moderate random access `[ps=3]`
- [OBS-010] Disk-to-disk backup and restore compresses backup times by up to 50%; disk library is successor to tape library `[ps=3]`
- [OBS-020] Storage virtualization and automated tiering became standard features in enterprise storage arrays by 2010. `[ps=3]`
- [OBS-024] Automated tiering reduced manual storage intervention significantly; 80% reduction in storage-related production hours broadly achieved per prescience context. `[ps=3]`
- [OBS-006] Online / Midline / Nearline / Offline — four standard pools increasingly adopted by IT professionals `[ps=2]`
