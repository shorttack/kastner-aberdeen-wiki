---
title: "Welcome to the RDBMS Jungle — Chapter 6"
slug: "study-jungle-6-7af8b7"
page_type: "study"
tags: ["type/study", "collection/consulting-report"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "jungle-6-7af8b7"
author: "Peter S. Kastner / Aberdeen Group"
date: "1995"
pub_year: 1995
type: "consulting-report"
subject_domain: "RDBMS vendor competitive analysis; technology ratings; IBM DB2 positioning"
methodology: "expert-analysis; competitive-intelligence; market-research"
source_file: "JUNGLE-6.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.28
prescience_obs_count: 42
---

# Welcome to the RDBMS Jungle — Chapter 6


## Overall prescience

- **Overall verdict:** medium, average 3.28 of 5 on 16 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.67 over 42 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.38 over 42 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Chapter 6 continuation of the RDBMS Jungle training deck. Reprises market size and supplier data from Chapters 1-5, then provides expanded competitive detail: vendor-by-vendor weakness analyses, RDBMS technology rating breakdowns (scalability, distributed data, open technology, development tools, other technologies, supplier solutions), ISV platform support data (IBM gaining Unix share at HP's expense in 1994), IBM RS/6000 + DB2 best-fit scenarios, and wrap-up on RDBMS market dynamics. 58-slide deck.


_Published 1995, author **Peter S. Kastner / Aberdeen Group**, type **consulting-report**._


## Summary

This 1995 Aberdeen Group study, titled "Welcome to the RDBMS Jungle — Chapter 6," examines the competitive landscape of relational database management systems (RDBMS), focusing on vendor weaknesses, technology ratings, and market dynamics [OBS-001]. The report analyzes a worldwide database market valued at approximately $20 billion, with the RDBMS segment representing the largest portion at $5.5 billion [OBS-001] [OBS-002]. It notes that RDBMS submarkets were growing at rates exceeding 50% per year, with Unix-server DBMS revenue surpassing mainframe revenues [OBS-003] [OBS-004].

The analysis provides detailed financial and competitive positioning for major vendors. Oracle was identified as the largest RDBMS supplier, with 1994 revenue of $2.4 billion and a market capitalization of $18.7 billion [OBS-008] [OBS-009]. Sybase held the second-largest position, reporting $826 million in 1994 revenue, a 71% increase from the previous year [OBS-005] [OBS-006]. Informix reported $469 million in revenue, up 33% from 1993 [OBS-011]. The study highlights that IBM gained Unix ISV market share in 1994, primarily at the expense of HP [OBS-031].

Key findings regarding technology capabilities reveal distinct strengths and weaknesses among vendors. Sybase was noted for its flexible Open Client and Open Server gateway breadth, though its scalability was rated poor beyond four processors [OBS-019] [OBS-024]. Oracle faced criticism for clunky development tools that were incompatible with other systems, despite aggressive multimedia marketing [OBS-027] [OBS-028]. IBM’s DB2 for AIX was rated as functionally improved, with strengths in asynchronous replication and scalability via HACMP and SP2, though it lacked peer-to-peer replication [OBS-021] [OBS-033]. CA-Ingres was described as having significant weaknesses, including a lack of Unix expertise and an architecture lacking parallel processing capabilities [OBS-036].

The study includes specific forecasts regarding future market developments. Oracle was projected to reach over $3.6 billion in revenue for fiscal year 1996 [OBS-010]. Additionally, Oracle anticipated releasing object technology by 1997 [OBS-028]. A partnership between CA-Ingres and Fujitsu was expected to deliver the first object-relational database management system (ORDBMS) in 1996 [OBS-030]. The report also suggested that field experience with IBM’s data warehouse solutions would accumulate over the year following the study's publication [OBS-034].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-023] Good replication including peer-peer `[ps=5]`
- [OBS-010] Largest RDBMS supplier; on track for $3.6+ billion FY1996 `[ps=4]`
- [OBS-016] Good scalability to 8 processors SMP; many TPC-Cs; soon on SP2 with version 8 `[ps=4]`
- [OBS-020] Best functionality in distributed/replication category `[ps=4]`
- [OBS-030] CA-Ingres partnership with Fujitsu for first ORDBMS in 1996 `[ps=4]`
- [OBS-014] Competitive but not leading on SMP; only compatible SMP and MPP story except AT&T `[ps=3]`
- [OBS-017] Modest scalability; no MPP; good on Alpha `[ps=3]`
- [OBS-022] Behind; better next year `[ps=3]`
- [OBS-028] Most aggressive in multimedia marketing; objects by 1997; serious about video on demand `[ps=3]`
- [OBS-033] DB2 for AIX 2 functionally much improved; Data Propagator for mainframe-RS6000; CICS/Ensina/Tuxedo OLTP; HACMP and SP2 scalability `[ps=3]`
- [OBS-037] New player in SMP RS/6000; limited cross-platform/cross-OS; still caution by open zealots `[ps=3]`
- [OBS-039] Dated RDBMS engine; deal-driven not partnership-driven; unfocused (multimedia/Hollywood/set-tops); ISV partnering tough due to services push `[ps=3]`
- [OBS-040] 1980s architecture; poor SMP scalability; few ISV partners; North American phenomenon; over-reaching sales tactics `[ps=3]`
- [OBS-042] So-so performance with most TPC-C tests; Good price/performance `[ps=3]`
- [OBS-024] Open Client & Open Server best gateway breadth; most flexible `[ps=2.5]`
- [OBS-019] Poor beyond 4 processors; Navigation Server poor high-end MPP on AT&T 3600 `[ps=2]`
- [OBS-002] $5.5 billion (largest segment) `[ps=0]`
- [OBS-003] 50%+ per year `[ps=0]`
- [OBS-005] $826 million total 1994 revenue; up 71% from 1993 `[ps=0]`
- [OBS-006] Second-largest RDBMS supplier `[ps=0]`
- [OBS-007] Past 60-80% growth rate `[ps=0]`
- [OBS-008] $2.4 billion; up 40% from 1993 `[ps=0]`
- [OBS-009] $18.7 billion; up 100% from 1994 `[ps=0]`
- [OBS-011] $469 million; up 33% from 1993; trailing 12mo $568M `[ps=0]`
- [OBS-012] $4.3 billion (up from $1.5B in 1994) `[ps=0]`
