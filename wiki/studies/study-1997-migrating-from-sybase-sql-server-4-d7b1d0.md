---
title: "Migrating From Sybase SQL Server 4.9 To Informix: An Attractive Alternative"
slug: "study-1997-migrating-from-sybase-sql-server-4-d7b1d0"
page_type: "study"
tags: ["type/study", "collection/Vendor Profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-migrating-from-sybase-sql-server-4.-d7b1d0"
author: "Aberdeen Group"
date: "1997"
pub_year: 1997
type: "Vendor Profile"
subject_domain: "Database Management Systems"
methodology: "Vendor-sponsored comparative analysis; product feature review; upgrade path assessment"
source_file: "1997 Migrating From Sybase SQL Server 4.9 To Informix pr.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.83
prescience_obs_count: 23
---

# Migrating From Sybase SQL Server 4.9 To Informix: An Attractive Alternative


## Overall prescience

- **Overall verdict:** medium, average 3.83 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.64 over 22 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.50 over 22 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen Group recommends that Sybase SQL Server 4.9 users consider migrating to Informix as a viable alternative to upgrading to Sybase System 11. The study examines challenges of the Sybase upgrade path — hardware requirements, stored-procedure rewrites, administrator retraining — versus Informix compatibility tooling. Informix-OnLine strengths in SMP scalability, object-relational Universal Server, DataBlades, row-level locking, and VAR relationships are highlighted. Study was sponsored by Informix Software, Inc.


_Published 1997, author **Aberdeen Group**, type **Vendor Profile**._


## Summary

The 1997 Aberdeen Group study, sponsored by Informix Software, Inc., recommended that users of Sybase SQL Server 4.9 consider migrating to Informix rather than upgrading to Sybase System 11 [Abstract]. The research examined the challenges associated with the Sybase upgrade path, which included hardware requirements, stored-procedure rewrites, and administrator retraining, and contrasted these with Informix’s compatibility tooling [Abstract]. The study highlighted specific technical strengths of Informix-OnLine, such as SMP scalability, the object-relational Universal Server, DataBlades, row-level locking, and relationships with VARs [Abstract].

Key findings indicated that migration to Sybase System 11 was complex, requiring hardware expansion, stored procedure rewrites, and administrator retraining [OBS-010]. In contrast, the study found that migrating to Informix required few changes due to available compatibility tooling [OBS-011]. Technical comparisons showed that Informix-OnLine provided superior SMP scalability compared to Sybase System 11 [OBS-008] and supported row-level locking, a feature absent in Sybase System 11 [OBS-009]. Additionally, Informix-OnLine 8.0 merged administration with Tivoli network management via SNMP [OBS-021], and the Universal Server combined RDBMS capabilities with object-relational DataBlade extensions, with 25 DataBlade modules available [OBS-018] [OBS-007].

The study forecasted that the RDBMS market would support only two to three major players in the long term [OBS-015]. It also predicted that 85% of Sybase users would be on System 11 within one year [OBS-013]. Regarding market viability, the material stated that financial difficulties might threaten Sybase’s long-term viability, while Informix was considered a strong candidate to remain a long-term player in the RDBMS market [OBS-003] [OBS-005].

Later outcomes described in the material show that Sybase was acquired by SAP for $5.8 billion in July 2010 [OBS-004]. Informix was sold to IBM for $1 billion in 2001 following an accounting fraud scandal in 1997, for which CEO Phillip White was later convicted [OBS-006] [OBS-023]. The material notes that the RDBMS market eventually consolidated, with Oracle, Microsoft SQL Server, and IBM DB2/PostgreSQL dominating, while Informix and Sybase were acquired [OBS-016]. By 2002, Sybase held less than 4% of the $13 billion RDBMS market [OBS-002].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-015] RDBMS market will support only 2-3 major players long-term `[ps=5]`
- [OBS-022] Informix has strong VAR channel for mid-market customers `[ps=5]`
- [OBS-014] Web servers and data marts must scale beyond 8-processor SMP limits `[ps=4]`
- [OBS-019] Informix attractive to Internet providers as web database server `[ps=4]`
- [OBS-005] Strong candidate to be a long-term RDBMS market player `[ps=3]`
- [OBS-003] Financial difficulties may threaten long-term viability `[ps=2]`
- [OBS-001] End of support within 18 months `[ps=0]`
- [OBS-002] Less than 4% of $13B RDBMS market `[ps=0]`
- [OBS-007] 25 DataBlade modules available `[ps=0]`
- [OBS-012] DB-Lib converter planned for 2Q97 release `[ps=0]`
- [OBS-013] 85% of Sybase users expected on System 11 within one year `[ps=0]`
- [OBS-017] Informix-OnLine XPS supports parallel scans, sorts, aggregates, joins, index builds, backup/restore `[ps=0]`
- [OBS-018] Informix Universal Server combines RDBMS with object-relational DataBlade extensions `[ps=0]`
- [OBS-020] Informix-OnLine supports three asynchronous replication types: high-availability, discrete, continuous `[ps=0]`
- [OBS-004] Acquired by SAP for $5.8 billion in July 2010 `[ps=-1]`
- [OBS-006] Informix database sold to IBM for $1 billion in 2001 after accounting fraud scandal `[ps=-1]`
- [OBS-008] Informix-OnLine provides superior SMP scalability vs. Sybase System 11 `[ps=-1]`
- [OBS-009] Informix-OnLine supports row-level locking; Sybase System 11 does not `[ps=-1]`
- [OBS-010] Migration to System 11 requires hardware expansion, stored procedure rewrites, administrator retraining `[ps=-1]`
- [OBS-011] Informix migration requires few changes due to compatibility tooling `[ps=-1]`
- [OBS-016] Oracle, Microsoft SQL Server, IBM DB2/PostgreSQL dominate; Informix and Sybase acquired `[ps=-1]`
- [OBS-021] Informix-OnLine 8.0 merges admin with Tivoli network management via SNMP `[ps=-1]`
- [OBS-023] Informix accounting fraud scandal in 1997; CEO Phillip White later convicted `[ps=-1]`
