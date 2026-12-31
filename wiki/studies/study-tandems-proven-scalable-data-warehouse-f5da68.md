---
title: "Tandem’s Proven Scalable Data Warehouse"
slug: "study-tandems-proven-scalable-data-warehouse-f5da68"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "tandems-proven-scalable-data-warehouse-f5da68"
author: "Robert Moran"
date: "1995-01-01"
pub_year: 1995
type: "product-profile"
subject_domain: "data-warehousing"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19970126175209/http://www.tandem.com:80/INFOCTR/PDF/ARTICLES/ABERPRF.pdf"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.0
prescience_obs_count: 12
---

# Tandem’s Proven Scalable Data Warehouse


## Overall prescience

- **Overall verdict:** medium, average 4.00 of 5 on 10 scored claims, scored against searched sources

> This profile examines Tandem’s Himalaya parallel systems and integrated software as platforms for large-scale data warehouses, describing their scalability, query processing, availability, and pricing. It compares Tandem with AT&T GIS, IBM, and other suppliers, and reviews Tandem’s partnerships, financial results, and prospects in the data warehouse market.


_Published 1995, author **Robert Moran**, type **product-profile**._


## Summary

This 1995 product profile by Robert Moran examines Tandem’s Himalaya parallel systems and integrated software as platforms for large-scale data warehouses [OBS-013]. The study evaluates the platform's scalability, query processing capabilities, availability, and pricing structure [OBS-013]. It also compares Tandem against competitors such as AT&T GIS and IBM, while reviewing the company’s partnerships, financial results, and market prospects [OBS-013].

The analysis highlights Tandem’s technical specifications, noting that the Himalaya processors scale from two to more than 4,000 units, with an expansion factor of 20,000 from the smallest to the largest server configuration [OBS-004]. The K20000 processor, identified as a key component, is 50% faster than the K10000 and shares the same scalability range [OBS-014]. Performance metrics indicate that parallel query execution reduces response time proportionally to the number of processors used, while parallel hash joins deliver more than a five-fold improvement by eliminating sorting and multiple data scans [OBS-009]. Additionally, total disk encapsulation increases SQL performance by tenfold, and parallel loading speeds were increased by up to four-fold [OBS-010]. The system supports multi-terabyte databases, with the 112-processor K10000 achieving 20,918 transactions per minute in TPC-C benchmarks at a price of $1,532 per tpm-C, sacrificing only 1.8% of processing power to overhead [OBS-008].

Aberdeen Group forecasts that most enterprises will build and use data warehouses over the coming years [OBS-001]. The study advises planners to anticipate growth, noting that these applications typically start small and expand quickly in multi-gigabyte increments [OBS-028]. Consequently, Aberdeen recommends seeking parallel scalable systems tuned across processors, disks, RDBMSs, and systems software [OBS-002]. The report expects falling component prices to allow enterprises to add processors and storage for less than their initial investment [OBS-018].

Regarding market positioning, the study identifies AT&T GIS as the market leader with its Teradata-based data warehouse [OBS-020]. However, Aberdeen judges Tandem’s shared-nothing architecture to be suitable for warehouses of 100 gigabytes or larger, positioning the Himalaya as a scalability leader capable of dominating the high end of complex decision support [OBS-029]. Tandem was preparing an initiative aimed at warehouses exceeding 100 gigabytes and scaling into the terabyte range [OBS-003]. The report suggests that Tandem’s scalability makes its solutions a leading contender for many World-100 organizations [OBS-033].

The material notes that IBM’s POWERquery for the SP2 had not yet reached the marketplace, with a second-quarter 1995 ship date that provided Tandem with a year of relative competitive freedom [OBS-023]. Aberdeen observes that MPP suppliers lacking commercial experience struggle to move from scientific niches into commercial computing [OBS-025]. The study also mentions Tandem’s plans to continue fine-tuning its system to reduce large, time-consuming disk-based sorts [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-013] Aberdeen judges the K20000 to deserve particular scrutiny among the Himalaya processors. `[ps=5]`
- [OBS-028] Aberdeen advises enterprise planners to anticipate data warehouse growth. `[ps=5]`
- [OBS-029] Aberdeen judges that Tandem’s shared-nothing architecture prepares it for data warehouse applications of 100 gigabytes or larger. `[ps=5]`
- [OBS-001] Aberdeen expects most enterprises to build and use data warehouses over the next few years. `[ps=4]`
- [OBS-002] Aberdeen recommends that enterprise planners seek parallel scalable systems tuned across processors, disks, RDBMSs, and systems software for data warehouse processing. `[ps=4]`
- [OBS-006] Aberdeen describes data warehouses as applications that start small and quickly grow in multi-gigabyte increments. `[ps=4]`
- [OBS-018] Aberdeen expects falling component prices to let enterprises add processors and storage for less than they paid initially. `[ps=4]`
- [OBS-020] AT&T GIS was the market leader with the Teradata-based data warehouse. `[ps=3.5]`
- [OBS-019] Aberdeen judges the Himalaya a scalability leader that should enable Tandem to dominate the high end of complex decision support and data warehouses. `[ps=3]`
- [OBS-033] Aberdeen judged Tandem’s scalability to be making its warehousing solutions the leading contender at many World-100 organizations. `[ps=2.5]`
- [OBS-023] IBM’s POWERquery for the SP2 had not yet reached the marketplace, and its second-quarter 1995 ship date gave Tandem a year of relative competitive freedom. `[ps=0]`
- [OBS-025] Aberdeen judges that MPP suppliers without commercial experience have difficulty moving from scientific niches into commercial computing. `[ps=0]`
- [OBS-003] Tandem was preparing a data warehouse initiative aimed at warehouses exceeding 100 gigabytes and scaling into the terabyte range.
- [OBS-004] Tandem’s Himalaya processors scale from two processors to more than 4,000 processors.
- [OBS-005] Tandem’s Himalaya series is expandable by a factor of 20,000 from its smallest configuration to its largest server.
- [OBS-007] Tandem increased the speed of its parallel loading process by as much as four-fold.
- [OBS-008] NonStop SQL/MP is capable of supporting a multi-terabyte database.
- [OBS-009] Tandem’s parallel query execution reduces response time by the number of processors used.
- [OBS-010] Tandem’s total disk encapsulation increases SQL performance by tenfold.
- [OBS-011] Tandem’s parallel hash joins deliver more than a five-fold performance improvement by eliminating sorting and multiple data scans.
- [OBS-012] Tandem planned to continue fine-tuning its system to reduce large, time-consuming disk-based sorts.
- [OBS-014] The K20000 is 50% faster than the K10000.
- [OBS-015] The K20000 can scale from 2 to more than 4,000 processors.
- [OBS-016] Tandem reported 20,918 transactions per minute for the 112-processor Himalaya K10000 and a price of $1,532 per tpm-C.
- [OBS-017] Tandem’s 112-processor K10000 sacrifices 1.8% of its total processing power to overhead.
