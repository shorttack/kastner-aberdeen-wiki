---
title: "Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality"
slug: "study-1997-tandem-object-relational-data-mining-architecture-2d8139"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-tandem-object-relational-data-mining-architecture-2d8139"
author: "Aberdeen Group"
date: "1997-02-11"
pub_year: 1997
type: "white-paper"
subject_domain: "data-mining-architecture"
methodology: "industry-analysis, competitive-profiling, expert-opinion, field-research"
source_file: "1997 Tandem Object Relational Data Mining Architecture pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.38
prescience_obs_count: 21
---

# Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality


## Overall prescience

- **Overall verdict:** high, average 4.38 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.67 over 21 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.81 over 21 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group profiles Tandem Computers' Object Relational Data Mining architecture, which integrates data mining algorithms directly into the RDBMS to eliminate the need for separate flat-file extracts. The study evaluates Tandem's partnerships with five data mining vendors (Angoss, Data Distilleries, Magnify, NeoVista, Syllogic) and its Directional Consulting services, concluding that the architecture offers an enterprise-grade end-to-end solution particularly suited to large datasets in finance, retail, insurance, and telecommunications. Aberdeen assesses the initiative as potentially establishing a de facto standard SQL interface between data mining tools and relational databases.


_Published 1997, author **Aberdeen Group**, type **white-paper**._


## Summary

The 1997 Aberdeen Group study examined Tandem Computers' Object Relational Data Mining (ORDM) architecture, which integrated data mining algorithms directly into the relational database management system to eliminate the need for separate flat-file extracts [OBS-003]. This core innovation allowed enterprises to execute data manipulation functions directly against data in the warehouse [OBS-003]. The architecture was designed to scale from symmetric multiprocessing to massively parallel processing as demands grew, running on ServerWare/NT or Himalaya servers [OBS-004].

Aberdeen evaluated Tandem's partnerships with five data mining vendors—Angoss, Data Distilleries, Magnify, NeoVista, and Syllogic—and its Directional Consulting services [OBS-002]. The consulting model focused on knowledge transfer rather than prolonged engagement, aiming to design and build the data mining environment within 90 days [OBS-014]. The study identified three initial solution packages for vertical markets: credit card marketing, micromerchandising, and claims analysis [OBS-009]. Aberdeen assessed that the ORDM architecture increased the reliability of supplier code and encouraged value-added development by preventing redundant coding [OBS-018].

The study forecasted that the ORDM architecture would become an end-to-end enterprise weapon for competitive advantage and serve as the standard solution for enterprises [OBS-011]. Specifically, Aberdeen believed the initiative would establish a de facto standard SQL interface between data mining tools and relational databases [OBS-001]. The architecture was scheduled for availability in the third quarter of 1997, with certain packages available immediately without SQL extensions [OBS-010].

Later outcomes indicated that the strategic goal of establishing a de facto standard SQL interface was not achieved, as Oracle, Microsoft, and Informix did not adopt the standard [OBS-012]. Following Compaq's acquisition of Tandem in 1997 for approximately $3 billion, the ORDM architecture was deprioritized [OBS-021]. The ServerWare platform, which hosted the architecture, was discontinued after the acquisition, and the NT-based product line did not survive the consolidation [OBS-020]. However, the material notes that the architectural vision of in-database analytics was later vindicated as the dominant approach in modern MPP systems such as Teradata, Greenplum, Vertica, Snowflake, and BigQuery [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-016] Parallel-scalable architecture; 5 integrated data mining partner algorithms; solutions packages with vertical templates; consulting services — end-to-end capability `[ps=5]`
- [OBS-019] ORDM on ServerWare/NT will enable cost-sensitive scale from Windows NT to Himalaya in cost-sensitive increments `[ps=5]`
- [OBS-011] Tandem's ORDM architecture will become an end-to-end enterprise weapon for competitive advantage; Aberdeen believes enterprises can look to it as the standard solution `[ps=4]`
- [OBS-001] Create de facto standard SQL interface between data mining tools and RDBMS using SQL extensions `[ps=3.5]`
- [OBS-002] Five data mining partners integrated into ORDM: Angoss (KnowledgeSEEKER); Data Distilleries (Data Surveyor); Magnify (PATTERN:Detect/Profit); NeoVista (Decision Series); Syllogic (DM Tool/MP) `[ps=0]`
- [OBS-010] Object Relational Data Mining architecture available Q3 1997 on ServerWare/NT and Himalaya; credit card/micromerchandising/claims packages available without SQL extensions immediately `[ps=0]`
- [OBS-015] 98.8% scalability across 112 CPUs in TPC-C benchmark — cited from Aberdeen 1994 Product Viewpoint on Himalaya K10000 `[ps=0]`
- [OBS-017] $360M+ annual software sales cited; key accounts in finance/insurance/retail/telecoms `[ps=0]`
- [OBS-018] ORDM increases overall reliability of supplier code; saves data mining suppliers from writing redundant code; encourages more value-added development `[ps=0]`
- [OBS-003] Data-manipulation functions integrated into RDBMS; enterprise executes against data directly in warehouse; no flat-file extract required `[ps=-1]`
- [OBS-004] Scales from SMP to MPP as data mining demands grow; runs on ServerWare/NT or Himalaya servers `[ps=-1]`
- [OBS-005] Determine what data will likely return best results — precedes algorithm execution `[ps=-1]`
- [OBS-006] Data scrubbing — removing data and field inconsistencies `[ps=-1]`
- [OBS-007] Coding the data — formatting data to work best with selected algorithm `[ps=-1]`
- [OBS-008] Algorithm execution and results review; re-tuning model and re-running algorithm iteratively `[ps=-1]`
- [OBS-009] Three initial solutions packages: credit card marketing; micromerchandising (market basket analysis); claims analysis `[ps=-1]`
- [OBS-012] Compaq acquired Tandem in 1997; ORDM architecture was deprioritized; de facto standard SQL data mining interface goal not achieved; Oracle/Microsoft/Informix did not adopt the standard `[ps=-1]`
- [OBS-013] In-database analytics became dominant approach in modern MPP systems (Teradata, Greenplum, Vertica, Snowflake, BigQuery); Tandem's architectural vision proven correct `[ps=-1]`
- [OBS-014] Directional Consulting designs and builds data mining environment within 90 days; charter is knowledge transfer not prolonged engagement; leaves software toolbox `[ps=-1]`
- [OBS-020] ServerWare discontinued after Compaq acquisition; NT-based product line did not survive consolidation `[ps=-1]`
- [OBS-021] Tandem Computers acquired by Compaq for approximately $3B in 1997; became NonStop server division `[ps=-1]`
