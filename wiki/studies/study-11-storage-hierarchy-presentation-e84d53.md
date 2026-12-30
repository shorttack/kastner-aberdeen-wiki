---
title: "How Aberdeen Sees the Storage Pyramid Evolving"
slug: "study-11-storage-hierarchy-presentation-e84d53"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "11-storage-hierarchy-presentation-e84d53"
author: "David Hill, Aberdeen Group"
date: "2002-10-01"
pub_year: 2002
type: "market-study"
subject_domain: "enterprise-storage"
methodology: "industry-analysis, content-taxonomy, storage-tiering-framework"
source_file: "11-Storage-Hierarchy-Presentation.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.5
prescience_obs_count: 22
---

# How Aberdeen Sees the Storage Pyramid Evolving


## Overall prescience

- **Overall verdict:** high, average 4.50 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.86 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.36 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> David Hill's Fall 2002 presentation establishing Aberdeen Group's analytical framework for the four-tier storage pyramid evolution. Introduces a content-centric approach to storage architecture based on four principles (ageing, freezing, accumulation, redundancy) and maps content types (structured/semi-structured/unstructured) to appropriate storage tiers. Provides foundational intellectual basis for the Pools of Storage and midline storage category initiative.


_Published 2002, author **David Hill, Aberdeen Group**, type **market-study**._


## Summary

The 2002 study by David Hill establishes an analytical framework for the evolution of the enterprise storage pyramid, introducing a content-centric approach to storage architecture [OBS-001]. This framework is built upon four principles of enterprise content: ageing, freezing, accumulation, and redundancy [OBS-008]. The analysis distinguishes between data, information, and content, defining content as information used for specific purposes such as decision-making, which serves as a long-term competitive differentiator [OBS-004] [OBS-007]. It categorizes content into structured, semi-structured, and unstructured types, each requiring specific capabilities like sorting, searching, or sensing [OBS-005] [OBS-006].

Key findings describe how content access follows Zipf's Law, with frequency distributed according to a power law from most to least frequently accessed [OBS-011]. The study maps the lifecycle of content through stages of conception, youth, middle age, and old age, noting that ageing rates vary by content type, such as medical images aging quickly versus video having a longer youth phase [OBS-009] [OBS-010]. As content freezes from dynamic to fixed, it becomes read-only, making ATA disk an appropriate storage medium for frozen content where response time depends on user expectations [OBS-012]. The framework positions RAM-based storage for youthful content, high-performance disk for youth and middle age, and cost-effective disk for middle to old age content [OBS-016].

The analysis asserts that the drivers for storage hierarchy changes involve not only price but also impacts on IS processes, skill sets, and organizational structure [OBS-003]. It argues that even if all four storage tiers cost the same, FC/SCSI would prevail over ATA, and RAM-based storage would prevail over hard disk if scaling issues were addressed, while hard disk would only replace tape if portability issues were solved [OBS-002]. The study identifies redundancy needs for both protection against failures and normal business uses like versioning and historical analysis [OBS-014] [OBS-015]. Regarding tape, the Aberdeen position counters claims that it is dead, stating there is a place for everything and that tape meets streaming data demand [OBS-018].

The study forecasts that ATA disk roles will expand to serve active archiving and data protection functions as prices decline relative to FC/SCSI [OBS-020]. It also notes that accumulation economics make regular individual cleaning of data ineffective at low costs, suggesting policy-driven cleaning is only effective in limited ways [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-018] Some analysts say tape is dead; Aberdeen position: there is a place for everything and everything in its place; tape meets streaming data demand `[ps=5]`
- [OBS-020] ATA disk growing to serve active archiving and data protection functions as prices decline relative to FC/SCSI `[ps=5]`
- [OBS-003] Key to change is not only price but impact upon IS processes skill sets and organizational structure `[ps=3.5]`
- [OBS-002] Even if all four levels cost the same: FC/SCSI would prevail over ATA; RAM-based would prevail over hard disk if scaling issues addressed; hard disk replaces tape only if portability solved `[ps=0]`
- [OBS-007] Content (along with its distribution) is the long-term competitive differentiator; only one company owns its customer and product history data `[ps=0]`
- [OBS-013] At pennies per megabyte it may not be cost effective to have individuals clean out regularly; policy-driven cleaning effective only in limited ways `[ps=0]`
- [OBS-019] [UNVERIFIED] `[ps=0]`
- [OBS-021] [UNVERIFIED] `[ps=0]`
- [OBS-001] RAM-related (memory/solid state/disk cache); High Performance Disk (FC/SCSI); Cost-Effective Disk (ATA); Tape `[ps=-1]`
- [OBS-004] Data: bits forming bit stream; Information: organized bits a person can recognize; Content: information used for some purpose (decision-making understanding enjoyment) `[ps=-1]`
- [OBS-005] Structured (database); Semi-structured (text documents); Unstructured (bitmaps) `[ps=-1]`
- [OBS-006] Structured: Sort; Semi-structured: Search; Unstructured: Sense `[ps=-1]`
- [OBS-008] Ageing (value/use change as content ages); Freezing (changes from dynamic to fixed); Accumulation (very little old data discarded); Redundancy (more and more copies made) `[ps=-1]`
- [OBS-009] Conception/birth (read/write limited); Youth (high read access); Middle age (infrequent access); Old age (flatlined usage) `[ps=-1]`
- [OBS-010] Not all content even of same type ages the same; medical image quickly goes to middle age; video may have longer youth; much content is in middle age `[ps=-1]`
- [OBS-011] Content access follows Zipf's Law: frequency of access follows power law distribution from most to least frequently accessed `[ps=-1]`
- [OBS-012] Frozen content is read-only; response time depends on expectations; ATA disk appropriate for frozen content `[ps=-1]`
- [OBS-014] Physical disk failure (RAID); Logical disk failure (point-in-time copy/backup); Catastrophic site failure (remote mirroring); Unexpected archive demands (offsite archiving) `[ps=-1]`
- [OBS-015] Versioning (user copies); Test copy (PIT copy/tape); Historical analysis (data warehouse); Online production copy (broadcast/cached) `[ps=-1]`
- [OBS-016] On-site/Off-site by Online/Nearline/Offline; RAM-based: youth; High-perf disk: youth/middle age; ATA disk: middle age to old age `[ps=-1]`
- [OBS-017] High-performance: uncompleted end-user tasks/WIP/currently retrieved files/high response time frequency; Cost-effective: completed tasks/older messages/not currently required files `[ps=-1]`
- [OBS-022] RAM disk: higher cost/higher capacity/faster/inflexible; FC/SCSI disk: medium cost-capacity-speed; ATA disk: lower cost/higher capacity; Tape: lowest cost/highest capacity/slowest/flexible `[ps=-1]`
