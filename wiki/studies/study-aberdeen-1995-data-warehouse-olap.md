---
title: "Data Warehouse Query Tools: Evolving to Relational OLAP"
slug: "study-aberdeen-1995-data-warehouse-olap"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1995-data-warehouse-olap"
author: "Aberdeen Group"
date: "1995-07-01"
pub_year: 1995
type: "market-study"
subject_domain: "data-warehousing-OLAP"
methodology: "industry-analysis,competitive-profiling,benchmarking"
source_file: "https://web.archive.org/web/19970112010847/http://www.aberdeen.com:80/secure/viewpnts/v8n8/v8n8.htm"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.87
prescience_obs_count: 54
---

# Data Warehouse Query Tools: Evolving to Relational OLAP


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.96 over 54 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.96 over 54 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group market viewpoint analyzing the evolution of data warehouse query tools toward relational OLAP (ROLAP), examining multidimensional analysis, vendor strategies, and convergence of OLAP and relational database technologies.


_Published 1995, author **Aberdeen Group**, type **market-study**._


## Summary

The 1995 Aberdeen Group study examined the evolution of data warehouse query tools toward relational OLAP (ROLAP), analyzing multidimensional analysis, vendor strategies, and the convergence of OLAP and relational database technologies [Abstract]. The research identified three categories of query tools: report writers/predefined tools, multidimensional OLAP, and Relational OLAP [OBS-001]. It noted a shift in decision support from IS-driven to knowledge-worker-driven models [OBS-044] and highlighted the emergence of terabyte-size warehouses [OBS-002], with hundreds of sites exceeding 100GB [OBS-004].

Key findings detailed the technical advantages and limitations of existing technologies. Multidimensional databases (MDBs) faced a practical size limit of 20-50 GB, with a ceiling around 50 GB [OBS-003] [OBS-005]. MDBs also lacked usage-based privileges and security [OBS-035] and could not drill down to detailed data without an RDBMS adjunct [OBS-037]. In contrast, ROLAP offered a multi-tier scalable architecture [OBS-046] comprising seven layers [OBS-029], supporting VLDBs through parallel loading and indexing [OBS-028]. The study cited the partnership between MicroStrategy and Informix as a model for ROLAP-RDBMS integration [OBS-042] and recommended that IS executives adopt ROLAP as the next logical step [OBS-045].

The study forecasted that RDBMS vendors would incorporate OLAP capabilities, leading to a convergence of relational and multidimensional analysis [OBS-053]. This prediction was confirmed, as all major RDBMS vendors, including Oracle, SQL Server, and DB2, added OLAP and CUBE extensions by 2000 [OBS-054]. Specific implementations included Microsoft SQL Server Analysis Services in 1998, the Oracle OLAP option, and SAP BW in 1997 [OBS-054].

Aberdeen also predicted that multidimensional databases would face stiffening competition from ROLAP after approximately three years, limiting MDBs to a datamart role [OBS-051]. This outcome was confirmed when Arbor Software, a provider of Essbase MDB, merged with Hyperion in 1998, and while MOLAP persisted, ROLAP and hybrid models dominated the enterprise data warehouse market [OBS-052]. Oracle subsequently acquired Hyperion in 2007 [OBS-052].

Finally, the study forecasted that ROLAP would generate a new wave of data-mining applications within two years, by 1997 [OBS-049]. This prediction was confirmed, as a ROLAP-enabled data mining wave materialized, MicroStrategy went public in 1998 at a multi-billion valuation, and the data warehouse market grew dramatically between 1996 and 2000 [OBS-050]. The market experienced rapid expansion as ROLAP was absorbed by data-mining enterprises [OBS-039].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-030] fact tables + dimension (satellite) tables `[ps=5]`
- [OBS-044] IS-driven to knowledge-worker-driven shift `[ps=5]`
- [OBS-052] Confirmed: Arbor Software (Essbase MDB) merged with Hyperion 1998; MOLAP persisted but ROLAP/hybrid models dominated enterprise DW. Oracle acquired Hyperion 2007. `[ps=5]`
- [OBS-054] Confirmed: All major RDBMS vendors (Oracle, SQL Server, DB2) added OLAP/CUBE extensions by 2000; Microsoft SQL Server Analysis Services (1998); Oracle OLAP option; SAP BW (1997) `[ps=5]`
- [OBS-001] 3 categories: report writer/predefined; multidimensional OLAP; Relational OLAP `[ps=4]`
- [OBS-002] terabyte-size warehouses emerging `[ps=4]`
- [OBS-025] ROLAP partnership with MicroStrategy `[ps=4]`
- [OBS-026] multi-pass SQL generation `[ps=4]`
- [OBS-028] VLDB support and parallel loading/indexing `[ps=4]`
- [OBS-035] usage-based privileges and security missing `[ps=4]`
- [OBS-037] cannot drill to detailed data without RDBMS adjunct `[ps=4]`
- [OBS-038] new breed of data-mining applications within 2 years `[ps=4]`
- [OBS-041] metadata dictionaries translate SQL to business terms `[ps=4]`
- [OBS-045] adopt ROLAP as next logical step `[ps=4]`
- [OBS-046] multi-tier scalable architecture `[ps=4]`
- [OBS-050] Confirmed: ROLAP-enabled data mining wave materialized; MicroStrategy went public 1998 at multi-billion valuation; data warehouse market grew dramatically 1996-2000 `[ps=4]`
- [OBS-051] Aberdeen predicts multidimensional databases (MDBs) will face stiffening ROLAP competition after ~3 years and be limited to datamart role `[ps=4]`
- [OBS-053] Aberdeen predicts RDBMS vendors will incorporate OLAP capabilities, leading to convergence of relational and multidimensional analysis `[ps=4]`
- [OBS-005] ~50 GB ceiling for MDB technology `[ps=3]`
- [OBS-029] 7 layers in ROLAP architecture `[ps=3]`
- [OBS-049] Aberdeen predicts ROLAP will generate a new wave of data-mining applications within 2 years (by 1997) `[ps=3]`
- [OBS-039] rapid expansion as ROLAP absorbed by data-mining enterprises `[ps=2]`
- [OBS-042] MicroStrategy+Informix cited as model partnership `[ps=2]`
- [OBS-003] 20-50 GB `[ps=0]`
- [OBS-004] hundreds of sites exceeding 100GB `[ps=0]`
