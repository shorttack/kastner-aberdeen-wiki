---
title: "NCR Corporation"
slug: "ncr-corporation"
page_type: "entity"
tags: ["type/entity", "entity-type/software-vendor"]
tier: 1
source_csv: "_master_entities.csv"
entity_id: "ncr-corporation"
entity_type: "software-vendor"
sector: "Enterprise IT Hardware/Data Warehousing"
status: "active (split)"
successor: "Spun out of AT&T 1996; later split NCR/NCR Voyix 2023"
years_active: "1884-present"
occurrence_count: 59
prescience_max: 5.0
prescience_mean: 3.1
prescience_obs_count: 64
---

# NCR Corporation

> Subject company; acquired by AT&T 1991; spun off 1996 as independent NCR; at time of study selling NT-based HATP servers; exited commodity server market post-2000; split into NCR Voyix (digital commerce) and NCR Atleos (ATM/banking) in 2023
>
> [merged from ncr] Added NT value in systems management and transaction processing but AT&T split raised long-term viability questions
>
> [merged from ncr-corp] Dayton OH; spun off from AT&T 1996; banking/retail systems


## Summary

NCR Corporation operated as a significant vendor in enterprise IT hardware and data warehousing, offering a broad range of server configurations including SMP, clusters, and MPP systems ([[study-aberdeen-1996-web-warehouses-dss-for-masses|OBS-022]]). The company positioned its hardware as a cost-effective alternative to mainframes, claiming several times the performance for less cost ([[study-ncr-system-3000-model-3550-brochure-1992-b15aed|OBS-006]]). Specific models, such as the NCR 3550, featured UNIX V.4 multiprocessor capabilities with up to eight i486-50MHz processors and approximately 320 MIPS, supporting over 1,000 workstations ([[study-ncr-norge-open-oltp-rdbms-seminar-1992-0-7f5414|OBS-010]]). The company emphasized reliability through RAS features like hot-pluggable disks, RAID, dual-port memory, and fault-resilient design ([[study-ncr-system-3000-model-3550-brochure-1992-b15aed|OBS-003]]). By 1998, NCR’s Teradata platform was described as the reigning monarch in decision support, with the WorldMark 4700 handling up to 600GB and the 5150 model offering 128-node scalability at prices favorable to Unix competitors ([[study-dssune~1-cbf6e3|OBS-021]]).

The vendor pursued a strategic focus on Microsoft Windows NT to capture the high-availability transaction processing market ([[study-oracle-att-ncr-pittsburgh-seminar-letter-98b0a4|OBS-006]]). NCR achieved significant scaling milestones, demonstrating approximately 90% utilization across four processors on NT 4.0 ([[study-aberdeen-1996-debunking-ntsmp-scalability-myth|OBS-006]]) and later scaling NT on sixteen processors ([[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth|OBS-025]]). This strategy included augmenting NT with enterprise-grade high availability, clustering, and transaction monitoring capabilities ([[study-aberdeen-1996-ncr-fail-safe-enterprise-nt|OBS-001]]). The company argued that NT enabled faster time-to-market compared to legacy mainframes, which was a primary motivation for IT decision makers ([[study-aberdeen-1996-ncr-fail-safe-enterprise-nt|OBS-014]]). NCR also highlighted its position as the largest installed NT site running Exchange in 1998 ([[study-oracle-att-ncr-pittsburgh-seminar-letter-98b0a4|OBS-006]]).

In the data warehousing sector, NCR leveraged approximately 12 years of experience designing and implementing warehouses across various industries ([[study-aberdeen-1996-web-warehouses-dss-for-masses|OBS-002]]). The company partnered with MicroStrategy to create a 'warehouse-supplier synergy' model, combining NCR’s infrastructure and industry templates with MicroStrategy’s ROLAP toolset for enterprise Web DSS ([[study-aberdeen-1996-web-warehouses-dss-for-masses|OBS-023]]). NCR, along with Tandem and Prism Solutions, positioned itself as a provider of industry-specific data warehouse templates and short-term consulting engagements ([[study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts|OBS-009]]). By the late 1990s, NCR/Teradata became the leading enterprise data warehouse platform, and NT-based data marts proliferated broadly as predicted ([[study-aberdeen-1996-ncr-fail-safe-enterprise-nt|OBS-011]]).

Despite these strengths, NCR faced challenges in the mid-1990s, including losing ground to RISC vendors and Compaq ([[study-1995-midrange-oltp-platform-overview-pyr-44c8e4|OBS-039]]). The company lacked high-end OLTP performance leadership and faced potential erosion from financial uncertainty and market pullback, alongside reports of mishandled Teradata accounts ([[study-1995-midrange-oltp-platform-overview-pyr-44c8e4|OBS-039]]). However, NCR maintained strong TPC price/performance ratings, achieving the highest absolute TPC-D performance rating on record as of July 1996 with its 5100M system ([[study-aberdeen-1996-hp-enterprise-parallel-server-scalable-performance|OBS-007]]). The vendor also held a strong vertical-market presence in retail and banking, supported by a stable UNIX implementation ([[study-1995-midrange-oltp-platform-overview-pyr-44c8e4|OBS-038]]).

Strategically, NCR aligned closely with Intel, with Intel depending on NCR to be the premier supplier of P6-based servers for enterprise computing in 1995 ([[study-1995-midrange-oltp-platform-overview-pyr-44c8e4|OBS-040]]). Both companies stated they were out to beat RISC vendors in the market ([[study-server-deal-turns-rivals-into-allies-seq-bdc3af|OBS-003]]). NCR also adopted Solaris on Intel as a reference platform for 64-bit Unix following a 1997 partnership announcement ([[study-1997-sun-workgroup-servers-balancing-competition-and-co-cc57b7|OBS-009]]). By the mid-2000s, NCR largely exited the general-purpose server-systems business, refocusing on financial services, retail ATMs, and point-of-sale systems, while spinning off Teradata as an independent company in 2007 ([[study-server-deal-turns-rivals-into-allies-seq-bdc3af|OBS-008]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- NCR Worldmark servers cover SMP, Clusters, and MPP configurations; Teradata scales from data marts to multi-terabyte detailed warehouses `[ps=5]` — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
- NCR largely exited the general-purpose server-systems business by mid-2000s, refocusing on financial-services/retail ATMs and point-of-sale systems plus Teradata (spun off as independent company 2007). `[ps=5]` — [[study-server-deal-turns-rivals-into-allies-seq-bdc3af]]
- NCR is losing ground to RISC vendors and Compaq, lacks high-end OLTP performance leadership, may see erosion from financial uncertainty and market pullback, and has mishandled some Teradata accounts. `[ps=4]` — [[study-1995-midrange-oltp-platform-overview-pyr-44c8e4]]
- ~90% utilization across 4 processors on NT 4.0 `[ps=4]` — [[study-aberdeen-1996-debunking-ntsmp-scalability-myth]]
- RAS-augmentation: add enterprise-grade HA/clustering/TP-monitor on top of NT `[ps=4]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- Redirects client transactions around failed servers, apps, or network nodes `[ps=4]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- NCR/Teradata became leading enterprise data warehouse platform in late 1990s; NT-based data marts proliferated broadly as predicted `[ps=4]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- IT decision makers primary motivation: NT enables faster competitive response than legacy mainframe `[ps=4]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- IS decision makers sought single standard OS platform across hardware; reduced management complexity `[ps=4]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- Hot-pluggable disks; RAID; dual-port memory; fault-resilient design `[ps=4]` — [[study-ncr-system-3000-model-3550-brochure-1992-b15aed]]
- Several times mainframe performance for less cost `[ps=4]` — [[study-ncr-system-3000-model-3550-brochure-1992-b15aed]]
- We are both trying to advance the Intel architecture, and both of us are out to beat the RISC vendors in the market. `[ps=4]` — [[study-server-deal-turns-rivals-into-allies-seq-bdc3af]]
- NCR offers broad compatible server coverage, strong TPC price/performance, a stable UNIX implementation, and strong vertical-market presence in retail and banking. `[ps=3]` — [[study-1995-midrange-oltp-platform-overview-pyr-44c8e4]]
- NCR, Tandem, and Prism Solutions positioned as providers of industry-specific data warehouse templates and short-term consulting engagements `[ps=3]` — [[study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts]]
- Windows NT Server 4.0 Enterprise Edition (Sept 1997) supported 8-way SMP clustering; SQL Server 7.0 (1998) supported 8+ CPUs `[ps=3]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- NCR became major Microsoft partner for enterprise solutions; Teradata/NT integration was commercially successful through late 1990s `[ps=3]` — [[study-aberdeen-1996-ncr-fail-safe-enterprise-nt]]
- NCR (infrastructure + consulting + industry templates) + MicroStrategy (ROLAP toolset) = 'warehouse-supplier synergy' model for enterprise Web DSS `[ps=3]` — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
- $25,000-$45,000 low-cost fault-tolerant POS systems `[ps=3]` — [[study-computerworld-fault-tolerant-market-1987-fc3dca]]
- Reigning monarch in decision support; WorldMark 4700 handles up to 600GB; 5150 for larger; 128-node scalability; prices now compare favorably to Unix competitors `[ps=3]` — [[study-dssune~1-cbf6e3]]
- UNIX V.4 multiprocessor; up to 8 i486-50MHz; ~320 MIPS; 1000+ workstations `[ps=3]` — [[study-ncr-norge-open-oltp-rdbms-seminar-1992-0-7f5414]]
