---
title: "Oracle8: The Database For Network Computing"
slug: "study-1997-oracle8-the-database-for-network-computing-674c9d"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-oracle8-the-database-for-network-computing-674c9d"
author: "Peter S. Kastner"
date: "1997-12-10"
pub_year: 1997
type: "market-study"
subject_domain: "database-technology"
methodology: "industry-analysis, competitive-profiling, expert-opinion, benchmarking"
source_file: "1997 Oracle8_ The Database For Network Computing PSK pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.0
prescience_obs_count: 22
---

# Oracle8: The Database For Network Computing


## Overall prescience

- **Overall verdict:** medium, average 4.00 of 5 on 7 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.91 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.00 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> This 1997 Aberdeen Group profile authored by Peter S. Kastner evaluates Oracle8, the then-upcoming next generation of the Oracle database. Kastner argues that Oracle8 defines a new standard for network computing databases with its three-dimensional design framework: scalability (10,000+ users, hundreds of terabytes), flexibility (object-relational technology and extensible data cartridges), and manageability (partition-based backup/recovery, automated failover). The study positions Oracle8 as a foundational component of Oracle's Network Computing Architecture and predicts continued evolution of object-relational capabilities over 1-2 years.


_Published 1997, author **Peter S. Kastner**, type **market-study**._


## Summary

This 1997 Aberdeen Group study, authored by Peter S. Kastner, evaluates Oracle8 as a foundational component of Oracle's Network Computing Architecture [Abstract]. The research identifies three key criteria for network computing databases: scalability, flexibility, and manageability [Abstract]. Oracle8 is assessed against these metrics, with the study concluding that the product sets a new standard for handling a broad range of customer needs [OBS-019]. The analysis positions Oracle8 as defining a new standard through its three-dimensional design framework [Abstract].

The study highlights specific technical capabilities that address the identified criteria. Regarding scalability, Oracle8 supports more than 10,000 end users per node and hundreds of terabytes of data, while reducing per-user memory requirements by approximately 50% compared to Oracle7 [OBS-005] [OBS-022] [OBS-004]. Performance improvements are noted in star query processing and parallelized replication, which delivered speeds an order of magnitude faster in tests [OBS-006] [OBS-007]. Flexibility is addressed through object-relational technology and extensible data cartridges, which allow ISVs to access core RDBMS functions [OBS-002] [OBS-011]. Manageability features include table partitioning for reduced downtime and automated backup mechanisms [OBS-003] [OBS-013].

The report also examines the practical aspects of adoption and existing ecosystem support. The upgrade path from Oracle7 to Oracle8 is described as relatively fast and simple, ensuring existing applications work without change [OBS-009]. The product underwent a 10-month beta test involving nearly 100 partners and over 1,000 customers [OBS-008]. Existing multimedia and spatial capabilities from Oracle7 are cited with real-world customers such as Bristol Myers and Pacific Bell, while Oracle8 adds support for images and time-series data [OBS-014] [OBS-015] [OBS-016]. Additionally, Oracle8 Advanced Queuing places messaging within the database engine to reduce middleware complexity [OBS-012].

The study includes specific forecasts regarding the evolution of Oracle's technology. It predicts that Oracle will add further object-relational features, integrate relational and object data more closely, and improve object-access performance over the next 1-2 years [OBS-017]. The material also states that Java access to Oracle8 object data would be supported in Oracle 8.1 [OBS-021].

The provided material states how these forecasts turned out. It notes that Oracle8i, released in 1998, delivered Java VM integration, XML support, and further object-relational enhancements, while Oracle9i, released in 2001, added RAC and XML DB [OBS-018]. The study concludes that these developments proved the earlier predictions substantially correct [OBS-018].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Database must scale in users, database size, and performance; Oracle8 targets all three `[ps=5]`
- [OBS-017] Oracle will add further object-relational features, further integrate relational and object data, and improve object-access performance over next 1-2 years `[ps=5]`
- [OBS-002] Database must deliver support for rapid change via relational and object-relational data models `[ps=4]`
- [OBS-003] Database must cut deployment/administration/maintenance costs; Oracle8 targets with partitioning and automated backup `[ps=4]`
- [OBS-019] Aberdeen/Kastner concludes Oracle8 is 'powerful and profound' — sets new standard for handling exceptionally broad range of customer needs `[ps=4]`
- [OBS-009] Upgrade from Oracle7 to Oracle8 is relatively fast and simple; existing applications work without change `[ps=3]`
- [OBS-010] Object-relational value lies in increased developer productivity via richer data model, not primarily in multimedia `[ps=3]`
- [OBS-004] Oracle8 reduces per-user memory requirements by approximately 50% vs Oracle7 via pooled and multiplexed connections `[ps=0]`
- [OBS-005] Oracle8 supports more than 10,000 end users per node; dramatic increase over Oracle7 `[ps=0]`
- [OBS-006] Oracle8 improves performance on 2.7-million row star query by order of magnitude over Oracle 7.3, two orders of magnitude over Oracle 7.0 `[ps=0]`
- [OBS-007] Oracle8 parallelized replication delivers speeds an order of magnitude faster in tests `[ps=0]`
- [OBS-008] Oracle8 underwent 10-month beta test with nearly 100 partners and over 1,000 customers `[ps=0]`
- [OBS-014] Oracle8 adds support for images and time-series data beyond Oracle7's text/spatial/video; plus extensibility for custom types `[ps=0]`
- [OBS-015] Bristol Myers cited as large-scale real-world customer using Oracle7 multimedia capabilities `[ps=0]`
- [OBS-016] Pacific Bell cited as large-scale real-world customer using Oracle7 spatial data capabilities `[ps=0]`
- [OBS-011] Oracle8 extensibility mechanism allows ISV/IS-created data cartridges to access core RDBMS functions including query optimizer and indexing `[ps=-1]`
- [OBS-012] Oracle8 Advanced Queuing places messaging in the database engine, reducing middleware complexity and improving performance `[ps=-1]`
- [OBS-013] Oracle8 table partitioning allows dividing tables into smaller chunks for manageability, performance, and reduced downtime `[ps=-1]`
- [OBS-018] Oracle8i (1998) delivered Java VM integration, XML support, and further OR enhancements; Oracle9i (2001) added RAC and XML DB; predictions proved substantially correct `[ps=-1]`
- [OBS-020] Oracle NCA incorporates major standards including Java and CORBA with open interfaces `[ps=-1]`
- [OBS-021] Java access to Oracle8 object data to be supported in Oracle 8.1 `[ps=-1]`
- [OBS-022] Oracle8 can support hundreds of terabytes of data `[ps=-1]`
