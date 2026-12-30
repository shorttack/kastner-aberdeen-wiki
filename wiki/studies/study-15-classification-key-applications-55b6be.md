---
title: "Classification of Key Applications by Storage Category"
slug: "study-15-classification-key-applications-55b6be"
page_type: "study"
tags: ["type/study", "collection/case-analysis"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "15-classification-key-applications-55b6be"
author: "Aberdeen Group (David Hill)"
date: "2003-01-01"
pub_year: 2003
type: "case-analysis"
subject_domain: "enterprise-storage"
methodology: "industry-analysis"
source_file: "15-Classification-Key-Applications.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.67
prescience_obs_count: 15
---

# Classification of Key Applications by Storage Category


## Overall prescience

- **Overall verdict:** high, average 4.67 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.14 over 14 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.14 over 14 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> A concise classification matrix mapping eight major enterprise application types to their data access characteristics (read/write patterns and data structures). The framework distinguishes Traditional OLTP, Contemporary OLTP, Business Intelligence, Web Applications, Personal Productivity, Interactive Design, Unique Large Files, and Large File Distribution. This taxonomy serves as the foundational analytical framework supporting Maxtor's midline storage category creation project.


_Published 2003, author **Aberdeen Group (David Hill)**, type **case-analysis**._


## Summary

The 2003 Aberdeen Group study examined a classification matrix that mapped eight major enterprise application types to their specific data access characteristics, including read/write patterns and data structures [OBS-001]. This framework served as the foundational analytical basis for Maxtor's midline storage category creation project [OBS-001]. The taxonomy distinguished between Traditional OLTP, Contemporary OLTP, Business Intelligence, Web Applications, Personal Productivity, Interactive Design, Unique Large Files, and Large File Distribution [OBS-001].

Key findings detailed the distinct access patterns for each category. Traditional OLTP was characterized as update-intensive with a focus on writes, while Contemporary OLTP involved a mix of writes and random reads for transactions [OBS-002][OBS-003]. Business Intelligence workloads were identified as query-intensive, primarily consisting of sequential reads, which created a risk of over-provisioning on high-performance random-I/O SCSI storage [OBS-004][OBS-013]. Web applications were found to be primarily read-biased, involving mostly random reads with some transaction processing, thereby reducing the need for high-write-performance premium storage [OBS-005][OBS-015].

Other application types exhibited unique behaviors. Personal productivity and email followed a write-once, read-many pattern, leading to accumulating storage demand suited for lower-cost nearline solutions [OBS-006][OBS-014]. Interactive design required a mix of reads and writes on large data pieces [OBS-007]. Unique large files and large file distribution were characterized by read-only access to previously created content, with unique large files ideally being fixed and inalterable after creation [OBS-008][OBS-009].

The study concluded that these differing application access patterns justified the use of different storage tiers with distinct cost-performance profiles [OBS-012]. Specifically, the analysis of application I/O supported the viability of a distinct midline storage tier positioned between Fibre Channel and desktop ATA [OBS-010]. The material notes that the adoption of this midline or nearline storage tier was unverified at the time of the study [OBS-011].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-008] After creation content is fixed — ideally inalterable; read-only `[ps=5]`
- [OBS-010] Application I/O analysis supports distinct midline storage tier between FC and desktop ATA `[ps=5]`
- [OBS-012] Different application access patterns justify different storage tiers with distinct cost-performance profiles `[ps=5]`
- [OBS-013] Sequential-read BI queries are over-provisioned on high-performance random-I/O SCSI storage `[ps=5]`
- [OBS-014] Write-once read-few email pattern creates accumulating storage demand suited to lower-cost nearline `[ps=4]`
- [OBS-015] Web apps primarily read-biased which reduces need for high-write-performance premium storage `[ps=4]`
- [OBS-003] Mix of writes and reads — updating for transactions plus random reads `[ps=0]`
- [OBS-004] Query intensive — primarily sequential reads `[ps=0]`
- [OBS-005] Primarily random reads with a little transaction processing `[ps=0]`
- [OBS-007] Mix of reads and writes on large pieces of data `[ps=0]`
- [OBS-011] [UNVERIFIED] `[ps=0]`
- [OBS-001] Eight enterprise application categories mapped to storage access characteristics `[ps=-1]`
- [OBS-002] Update intensive — both reads and writes with focus on writes `[ps=-1]`
- [OBS-006] Write once; read once to many times `[ps=-1]`
- [OBS-009] Read-only access of previously-created large bit-mapped files `[ps=-1]`
