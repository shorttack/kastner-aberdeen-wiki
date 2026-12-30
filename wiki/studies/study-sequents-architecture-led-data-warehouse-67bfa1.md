---
title: "Sequent's Architecture-Led Data-Warehouse Solutions: Experience Counts"
slug: "study-sequents-architecture-led-data-warehouse-67bfa1"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "sequents-architecture-led-data-warehouse-67bfa1"
author: "Wayne Kernochan"
date: "1995-09-01"
pub_year: 1995
type: "product-profile"
subject_domain: "data-warehousing"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19970112010838/http://www.aberdeen.com:80/secure/viewpnts/v8n10/v8n10.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.5
prescience_obs_count: 8
---

# Sequent's Architecture-Led Data-Warehouse Solutions: Experience Counts


## Overall prescience

- **Overall verdict:** high, average 4.50 of 5 on 6 scored claims, scored against searched sources

> Aberdeen assesses Sequent’s data-warehousing products and services, emphasizing its architecture-led approach, parallel-scalable systems, and implementation experience. The publication describes data-warehouse market conditions and challenges, compares competing platforms and suppliers, and recommends that buyers consider Sequent as a partner.


_Published 1995, author **Wayne Kernochan**, type **product-profile**._


## Summary

The 1995 Aberdeen Group study examines Sequent’s data-warehousing products and services, focusing on its architecture-led approach, parallel-scalable systems, and implementation experience [Abstract]. The publication assesses market conditions and challenges, compares competing platforms, and recommends that buyers consider Sequent as a partner for data-warehouse design and implementation [Abstract]. Aberdeen judges that Sequent is strengthening its competitive position through its fit for parallel-scalable RDBMS, open best-of-breed packaging, and architecture-led implementation services [OBS-025].

The study highlights specific technical and strategic advantages of Sequent’s offerings. Sequent distinguishes its clustering by supporting Unix on Intel chips, high-end performance, open systems, and high availability [OBS-023]. Its DecisionPoint solution combines Sequent systems with parallel-scalable RDBMSs and third-party tools to provide turnkey decision-support solutions [OBS-011]. Aberdeen notes that DecisionPoint holds a leadership role in experience with key parallel-scalable solution components [OBS-015]. The study reports that DecisionPoint-supported parallel RDBMSs can execute subqueries simultaneously and prevent other queries from being crowded out [OBS-012]. Additionally, parallel online backup and recovery software allows multiple tape data streams with minimal effect on end-user response time [OBS-013].

Aberdeen identifies several risks and constraints in data-warehouse implementation. The firm judges that while parallel scalability is necessary, it is insufficient because new implementation problems can diminish or threaten system payback [OBS-005]. Attempting to feed all available data into one central warehouse is judged to risk delaying implementation indefinitely [OBS-006]. Instead, Aberdeen suggests that choosing the right warehouse architecture and scope can support rapid deployment without compromising scalability [OBS-008]. Sequent’s experience indicates that an architecture including key corporate data, but not every enterprise database, can benefit many users [OBS-009].

The material contains forecasts regarding future query patterns and performance expectations. Aberdeen believes that simple-query situations will become relatively infrequent as database sizes increase [OBS-017]. Consequently, Sequent cautions users not to expect major performance improvements from data warehousing in simple-query situations [OBS-016].

The report also details market statistics and performance metrics observed at the time. Aberdeen estimates that Fortune-1000 enterprises implemented more than 100 data warehouses of at least 100 gigabytes over the preceding 1 1/2 years [OBS-001]. Many large data warehouses were growing at a rate of 6-7 times every 18 months, with several approaching or exceeding terabyte size [OBS-002], [OBS-003]. Decision-support data structures may double or triple database size compared with a comparable OLTP database [OBS-007]. Some data warehouses delivered payback in months or weeks through marketing insights [OBS-004]. Sequent demonstrated deployment of hundreds-of-gigabytes architecture-led solutions within a few months of project inception [OBS-010]. Parallel-scalable technology was reported to increase data-warehouse data timeliness by an order of magnitude in some cases [OBS-014]. Oracle and Informix reported order-of-magnitude performance increases over non-parallel versions on Sequent systems in various decision-support operations [OBS-019]. Sequent Symmetry was identified as a key development and performance platform for Oracle 7.x and Informix INFORMIX-OnLine 7.0 and 8.0 [OBS-018]. Regarding hardware scaling, Aberdeen reports that real-world SMP hardware tends to scale less effectively beyond 30 processors [OBS-020], while midrange servers typically use SMP for 4-8 processors, clustering for 32-128 processors, and MPP for up to thousands of processors [OBS-021]. Sequent ptx/Clusters can pair OLTP and DSS systems and provide hot backup for high availability of production systems [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-023] Sequent distinguishes its clustering offerings by supporting Unix on Intel chips, high-end performance, open systems, and high availability. `[ps=5]`
- [OBS-025] Aberdeen judges that Sequent is strengthening its position through parallel-scalable RDBMS fit, open best-of-breed packaging, and architecture-led implementation services. `[ps=5]`
- [OBS-026] Aberdeen recommends that users consider Sequent as an experienced supplier and partner for data-warehouse design and implementation. `[ps=5]`
- [OBS-005] Aberdeen judges parallel scalability necessary but insufficient because new implementation problems can diminish or threaten system payback. `[ps=4]`
- [OBS-006] Aberdeen judges that trying to feed all available data into one central warehouse can delay implementation indefinitely. `[ps=4]`
- [OBS-008] Aberdeen judges that choosing the right warehouse architecture and scope can support rapid deployment without compromising scalability. `[ps=4]`
- [OBS-015] Aberdeen judges that DecisionPoint, with key third-party open software, takes a leadership role in experience with key parallel-scalable solution components. `[ps=0]`
- [OBS-017] Aberdeen believes simple-query situations will become relatively infrequent as database sizes increase. `[ps=0]`
- [OBS-001] Aberdeen estimates that Fortune-1000 enterprises implemented more than 100 data warehouses of at least 100 gigabytes over the preceding 1 1/2 years.
- [OBS-002] Aberdeen reports that many large data warehouses are growing at a rate of 6-7 times every 18 months.
- [OBS-003] Aberdeen reports that several large data warehouses are approaching or exceeding terabyte size.
- [OBS-004] Aberdeen reports that some data warehouses have delivered payback in months or weeks through marketing insights.
- [OBS-007] Aberdeen reports that decision-support data structures may double or triple database size compared with a comparable OLTP database.
- [OBS-009] Sequent’s experience suggests that an architecture including key corporate data but not every enterprise database can benefit many users.
- [OBS-010] Sequent has demonstrated deployment of hundreds-of-gigabytes architecture-led solutions within a few months of project inception.
- [OBS-011] Sequent’s DecisionPoint combines Sequent systems with parallel-scalable RDBMSs and third-party tools to offer turnkey decision-support solutions.
- [OBS-012] Aberdeen reports that DecisionPoint-supported parallel RDBMSs can execute subqueries simultaneously and prevent other queries from being crowded out.
- [OBS-013] Aberdeen reports that parallel online backup and recovery software and parallel data paths allow multiple tape data streams with minimal effect on end-user response time.
- [OBS-014] Aberdeen says parallel-scalable technology can increase data-warehouse data timeliness by an order of magnitude in some cases.
- [OBS-016] Sequent cautions users not to expect major performance improvements from data warehousing in simple-query situations.
- [OBS-018] Aberdeen reports that Sequent Symmetry is a key development and performance platform for Oracle 7.x and Informix INFORMIX-OnLine 7.0 and 8.0.
- [OBS-019] Oracle and Informix report order-of-magnitude performance increases over non-parallel versions on Sequent systems in a variety of decision-support operations.
- [OBS-020] Aberdeen reports that real-world SMP hardware tends to scale less effectively beyond 30 processors.
- [OBS-021] Aberdeen reports that midrange servers typically use SMP for 4-8 processors, clustering for 32-128 processors, and MPP for up to thousands of processors.
- [OBS-022] Sequent ptx/Clusters can pair OLTP and DSS systems and provide hot backup for high availability of production systems.
