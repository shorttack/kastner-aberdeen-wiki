---
title: "Data Warehousing / Business Intelligence"
slug: "data-warehousing"
page_type: "technology"
tags: ["type/technology", "category/Technology/Architecture", "era/1990s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "data-warehousing"
category: "Technology/Architecture"
vendor: "multiple (Teradata, Red Brick, others)"
era: "1990s-present"
lifecycle_at_study: "active-growth"
lifecycle_current: "{'lifecycle_current': 'evolved', 'notes': 'Traditional on-premises data warehousing has evolved into cloud data warehousing (Snowflake, BigQuery, Redshift). The concept is active and growing but has fundamentally evolved in architecture.', 'source': 'General knowledge / industry consensus'}"
occurrence_count: 16
prescience_max: 5.0
prescience_mean: 4.29
prescience_obs_count: 16
---

# Data Warehousing / Business Intelligence

> Aberdeen built a dedicated data warehousing practice in the early 1990s; correctly predicted every significant enterprise would eventually build one. Technologies evolved from Teradata to columnar stores to cloud warehouses.


## Summary

Data warehousing emerged in the early 1990s as a specialized database architecture designed to support decision-making, with Walmart running terabyte-class RDBMS workloads by 1994 ([[study-informix-competitive-update-kastner-rdbms-jungle-25604a|OBS-025]]). By 1995, the industry observed a shift from IS-driven to knowledge-worker-driven decision support ([[study-aberdeen-1995-data-warehouse-olap|OBS-044]]), and terabyte-size warehouses were emerging as a standard scale ([[study-aberdeen-1995-data-warehouse-olap|OBS-002]]). The technology was fundamentally framed as systems integration, where the process of cleansing data for the warehouse forced operational systems to improve their own data quality ([[study-oracle-data-warehousing-launch-multimedia-spatial-d63644|OBS-003]]) ([[study-oracle-data-warehousing-launch-multimedia-spatial-d63644|OBS-004]]).

Adoption accelerated rapidly in the mid-1990s, with database sizes in many cases growing six to seven times over an 18-month period ([[study-aberdeen-1996-moving-effectively-next-gen-client-server|OBS-002]]) ([[study-aberdeen-1996-risc-unix-market|OBS-055]]). This growth required next-generation scalability and was driven by strategic factors such as Y2K preparations, ERP implementations, and acquisitions ([[study-1997-data-integration-management-in-hete-de2429|OBS-010]]). In the retail sector specifically, data warehousing shifted from an optional tool to a necessity by 1998 ([[study-retail~1-d5de79|OBS-009]]). The segment experienced very strong unit sales and revenues in 1998, becoming one of the hottest sub-segments within the DBMS market ([[study-dbmspr~1-7c854e|OBS-021]]).

Key vendors included Teradata and Red Brick, among others, serving a market characterized by query-intensive, primarily sequential read I/O signatures ([[study-volume-1-ch07-founding-aberdeen-1988-1997|OBS-049]]) ([[study-maxtor-ramp-interview-guide-first-draft-c68ebd|OBS-014]]). The architecture expanded beyond traditional data types to include multimedia, spatial, and text data by 1996 ([[study-oracle-data-warehousing-launch-multimedia-spatial-d63644|OBS-002]]). Additionally, data warehousing served as a tool for supply chain demand anticipation during this period ([[study-1996-electronic-commerce-25d31b|OBS-004]]).

A 1991 prediction stated that every significant enterprise would eventually build data warehouses, a forecast that aligned with the technology's widespread adoption ([[study-volume-1-ch07-founding-aberdeen-1988-1997|OBS-049]]). In 1996, analysts predicted that Internet browsers would enhance third-tier information access, adding functionality and ease of use to data warehouse interactions ([[study-aberdeen-1996-object-oriented-three-tier-plus-computing|OBS-018]]). By 2005, the industry view held that workload-specialized database portfolios, including distinct OLTP and data warehouse systems, would remain the correct architectural approach ([[study-sybase-xi-launch-boats-analogy-multiple-databases-79c9ee|OBS-004]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- evaluate_for_project_and_persistent_enterprise_value `[ps=5]` — [[study-1997-data-integration-management-in-hete-de2429]]
- Internet browsers will explode 3-Tier information access with additional functionality, ease of use, and network throughput `[ps=5]` — [[study-aberdeen-1996-object-oriented-three-tier-plus-computing]]
- Kastner: data warehousing is fundamentally systems integration `[ps=5]` — [[study-oracle-data-warehousing-launch-multimedia-spatial-d63644]]
- IS-driven to knowledge-worker-driven shift `[ps=4]` — [[study-aberdeen-1995-data-warehouse-olap]]
- Implicit prediction: workload-specialized DB portfolios (OLTP, DW, edge, replicated) will continue to be the right architecture `[ps=4]` — [[study-sybase-xi-launch-boats-analogy-multiple-databases-79c9ee]]
- Every significant enterprise eventually built data warehouses. Technologies evolved Teradata → columnar stores → cloud warehouses, but architectural pattern persisted. `[ps=4]` — [[study-volume-1-ch07-founding-aberdeen-1988-1997]]
- Cleansing data for the warehouse forces operational systems to clean up their own data `[ps=3]` — [[study-oracle-data-warehousing-launch-multimedia-spatial-d63644]]
- Decision support / data warehousing `[ps=0]` — [[study-1996-electronic-commerce-25d31b]]
- 6-7x in 18 months `[ps=0]` — [[study-aberdeen-1996-risc-unix-market]]
- Very strong unit sales and revenues; one of hottest DBMS sub-segments `[ps=0]` — [[study-dbmspr~1-7c854e]]
- Query-intensive (primarily sequential reads) `[ps=0]` — [[study-maxtor-ramp-interview-guide-first-draft-c68ebd]]
- shifting from optional to necessity `[ps=0]` — [[study-retail~1-d5de79]]
- data_warehousing_y2k_erp_implementation_acquisitions `[ps=-1]` — [[study-1997-data-integration-management-in-hete-de2429]]
- became_mainstream_cloud_dw_dominant `[ps=-1]` — [[study-1997-data-integration-management-in-hete-de2429]]
- terabyte-size warehouses emerging `[ps=-1]` — [[study-aberdeen-1995-data-warehouse-olap]]
- 6-7 times growth in database size over 18 months in many data warehouse cases; requires next-gen CADE scalability `[ps=-1]` — [[study-aberdeen-1996-moving-effectively-next-gen-client-server]]
- Walmart running terabyte-class RDBMS workloads (>100GB common; terabyte at Walmart) — [[study-informix-competitive-update-kastner-rdbms-jungle-25604a]]
- Adds multimedia, spatial, and text data types to the warehouse — [[study-oracle-data-warehousing-launch-multimedia-spatial-d63644]]
- [DEFERRED] — [[study-sybase-xi-launch-boats-analogy-multiple-databases-79c9ee]]
