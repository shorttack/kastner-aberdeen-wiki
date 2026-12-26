---
title: "Exploring Intersolv's Virtual Data Warehouse"
slug: "study-aberdeen-1995-intersolv-virtual-data-warehouse"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1995-intersolv-virtual-data-warehouse"
author: "Aberdeen Group"
date: "1995-10-01"
pub_year: 1995
type: "product-profile"
subject_domain: "data-warehousing"
methodology: "industry-analysis,competitive-profiling,field-research"
source_file: "1995-Exploring-Intersolv_s-Virtual-Data-Warehouse-pr-4.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.28
prescience_obs_count: 51
---

# Exploring Intersolv's Virtual Data Warehouse


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.12 over 51 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.29 over 51 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group profile examining Intersolv's Virtual Data Warehouse approach, which provides unified access to distributed data sources without requiring physical data consolidation.


_Published 1995, author **Aberdeen Group**, type **product-profile**._


## Summary

The Aberdeen Group study from 1995 examines Intersolv's Virtual Data Warehouse, a product designed to provide unified access to distributed data sources without requiring physical data consolidation [Abstract]. The system utilizes SmartData, implemented as an ODBC driver, which employs intelligent metadata to create a common interface for each data source [OBS-004]. This approach allows for the creation of SmartSets, which are dynamic virtual databases that generate necessary SQL for specific requests and present tables and joins from multiple sources in business-user language [OBS-011].

Key findings highlight the product's utility as an interim solution and its potential to reduce infrastructure costs. Aberdeen concluded that the Virtual Data Warehouse could serve as a strong interim tool for enterprises undergoing the multi-month process of building a physical data warehouse [OBS-032]. The study noted that the system was sufficiently robust for departmental warehouse chores and applications considered vital but not necessarily mission-critical [OBS-031]. Early users reported that the solution was extremely beneficial for quickly supplying business users with immediate access to information and for building departmental-level decision-support environments [OBS-026]. Additionally, the system allowed for automatic computation of different aggregates based on selected columns and supported drill-down capabilities within queries [OBS-039].

Aberdeen made several forecasts regarding the adoption of decision support technologies and the market position of Intersolv. The group predicted that by the end of the decade, most enterprises would use some form of complex decision support to better understand customers [OBS-001]. This prediction was validated by late 1990s trends, where data warehousing and business intelligence became mainstream, with most large enterprises adopting BI/DSS systems by 2000 [OBS-047]. Aberdeen also believed that the metadata-driven approach could help some organizations eliminate the need for physical departmental data warehouses [OBS-002]. In the 2000s, virtual and federated data access gained traction alongside physical warehouses, resulting in a coexistence of both approaches [OBS-049].

Regarding market dynamics, Aberdeen anticipated a rapid re-stratification of the query and reporting marketplace, creating an opportunity for Intersolv to occupy a slot as a high-end query and reporting tool [OBS-025]. However, Intersolv was acquired by Micro Focus for $534 million in June 1998 before achieving high-end market leadership [OBS-051]. The combined entity was renamed Merant, and while the DataDirect ODBC technology survived as Progress DataDirect, the broader business intelligence market consolidated around competitors such as Cognos, Business Objects, and Microsoft [OBS-051].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-034] Aberdeen observes that information-access seekers will be able to select from a variety of approaches: large data warehouses with detailed data, data marts with summarized data, canned queries, and metadata-driven systems. `[ps=5]`
- [OBS-047] Data warehousing and business intelligence became mainstream by late 1990s. Gartner data warehouse market grew substantially; Oracle, Teradata, IBM competed heavily. Most large enterprises had BI/DSS by 2000 validating Aberdeen prediction. `[ps=5]`
- [OBS-049] Virtual/federated data access gained traction in 2000s as data virtualization (Composite Software, Denodo); physical data warehouses also proliferated. Both approaches coexist. Intersolv was acquired by Micro Focus for $534M in 1998; DataDirect ODBC technology survived as Progress DataDirect. Virtual warehouse concept evolved into data virtualization and later data fabric. `[ps=5]`
- [OBS-001] Aberdeen believes that by the end of the decade most enterprises will be using some form of complex decision support to help develop a better understanding of customers. `[ps=4]`
- [OBS-011] SmartSets are dynamic virtual databases that generate the SQL necessary for a specific request; they can contain tables and joins from multiple different sources and are presented in business-user language. `[ps=4]`
- [OBS-028] Other users believe the enterprise can use the Virtual Data Warehouse while building a physical warehouse, with the Virtual Data Warehouse design subsequently enfoldable within a physical warehouse. `[ps=4]`
- [OBS-038] Intersolv plans to use the TechGnosis engine to provide a layer that will enable administrators to add or remove sources and automatically propagate changes to clients. `[ps=4]`
- [OBS-039] The Virtual Data Warehouse will automatically compute different aggregates depending on what other columns have been selected for a query, and allows users to continue to drill down within a query. `[ps=4]`
- [OBS-045] The fervor for data warehouses has been driven by the need among enterprises of all sizes to access information dormant within legacy and OLTP systems. `[ps=4]`
- [OBS-046] Aberdeen predicted by end of the decade (by 2000) most enterprises would use some form of complex decision support to develop better understanding of customers `[ps=4]`
- [OBS-048] Aberdeen believed metadata-driven Virtual Data Warehouse approach can help some organizations eliminate need for physical departmental data warehouse `[ps=4]`
- [OBS-051] Intersolv was acquired by Micro Focus for $534M in June 1998 before achieving high-end market leadership. The combined entity was renamed Merant. DataDirect ODBC technology continued; business intelligence market consolidated around Cognos (IBM), Business Objects (SAP), and Microsoft. Intersolv's prediction did not materialize as independent entity. `[ps=4]`
- [OBS-002] Aberdeen believes the metadata-driven Virtual Data Warehouse approach can help some organizations eliminate the need for a physical departmental data warehouse. `[ps=3]`
- [OBS-004] SmartData is implemented as an ODBC driver and uses intelligent metadata to create and serve as a common interface for each data source in the Virtual Data Warehouse. `[ps=3]`
- [OBS-012] Aberdeen believes enterprises will be able to transform many virtually dormant data sources into vital information-delivery vehicles using SmartData technology. `[ps=3]`
- [OBS-013] Explorer's Chart Builder dynamically links data to a chart and provides users with wizards to help them build charts from 37 available styles. `[ps=3]`
- [OBS-022] Aberdeen maintains that Cognos Impromptu, in its present mature release, has stronger features for allowing administrators to disseminate metadata changes throughout the enterprise compared to the Virtual Data Warehouse. `[ps=3]`
- [OBS-026] Several early users indicate that the Virtual Data Warehouse is extremely beneficial for building departmental-level decision-support environments and for quickly supplying business users with immediate access to information. `[ps=3]`
- [OBS-027] Several users say the Virtual Data Warehouse will likely eliminate the need to build some departmental warehouses in the enterprise. `[ps=3]`
- [OBS-031] Aberdeen believes the Virtual Data Warehouse will be sufficiently robust as a solution for departmental warehouse chores and for applications the enterprise considers vital but not necessarily mission critical. `[ps=3]`
- [OBS-032] Aberdeen believes the Virtual Data Warehouse can serve as a strong interim tool for enterprises embarking on the multi-month process of building a physical data warehouse. `[ps=3]`
- [OBS-036] Given the ability to use the metadata-driven Virtual Data Warehouse with or without a physical warehouse and with any ODBC-compliant desktop tool, Aberdeen believes it deserves close scrutiny by IS and line-of-business executives. `[ps=3]`
- [OBS-042] Aberdeen concludes the Virtual Data Warehouse can help some organizations eliminate the need for a physical departmental data warehouse, transform third-party applications into a data warehouse, and prepare enterprises for a step-by-step progression into decision support. `[ps=3]`
- [OBS-021] Aberdeen believes that the Virtual Data Warehouse's principle differentiation is its ability to share its metadata layer with other ODBC-compliant tools, unlike competitors whose metadata layers are tool-specific. `[ps=2]`
- [OBS-025] Aberdeen believes a rapid re-stratification of the query and reporting marketplace is now under way, making room for Intersolv to occupy a slot as a high-end query and reporting tool. `[ps=2]`
