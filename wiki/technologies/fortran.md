---
title: "FORTRAN"
slug: "fortran"
page_type: "technology"
tags: ["type/technology", "category/language", "era/1957-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "fortran"
category: "language"
vendor: "IBM / open standard"
era: "1957-present"
lifecycle_at_study: "declining"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'FORTRAN remains actively used in HPC, scientific computing, and climate modeling. Reached TIOBE Top 10 in 2024. Modern Fortran (2008/2018 standards) supports OOP and parallel computing. Active standardization and community.', 'source': 'https://www.paulnorvig.com/guides/modern-fortran-for-high-performance-computing.html'}"
occurrence_count: 8
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 6
---

# FORTRAN

> Kastner taught himself FORTRAN at MIT on overnight shifts. Used for CHASE simulation at Cornell; floating-point arithmetic caused accounting discrepancies that Kastner fixed.


## Summary

FORTRAN is identified as a programming language associated with IBM and open standards, with an era spanning from 1957 to the present [Vendor, Era]. The technology remained active in high-performance computing, scientific computing, and climate modeling, with modern standards from 2008 and 2018 supporting object-oriented programming and parallel computing [Lifecycle now].

The material highlights specific adoption patterns through the experiences of Kastner, who self-taught FORTRAN while working as a computer operator at MIT between 1966 and 1967 ([[study-volume-1-appendix-career-timeline|OBS-005]]). He utilized idle overnight CPU cycles on a $5 million mainframe, which cost $360 per hour to operate, to learn the language during summer 1966 ([[study-volume-1-ch01-waiting-for-automation-1960-1969|OBS-028]]) ([[study-volume-1-ch10-the-long-view-1966-2026|OBS-001]]). This self-education enabled him to perform consulting work at Cornell in 1967, where he wrote FORTRAN jobs for clients and automated Statistics 101 lab exercises that previously required hand-cranked mechanical calculators ([[study-volume-1-ch01-waiting-for-automation-1960-1969|OBS-057]]).

Technical limitations regarding financial applications were noted in 1967, specifically that FORTRAN’s use of floating-point arithmetic made it unsuitable for accounting tasks requiring exact penny-level precision ([[study-volume-1-ch01-waiting-for-automation-1960-1969|OBS-063]]). This issue manifested in the CHASE simulation, where floating-point errors caused books to be off by a few cents, a problem Kastner spent weeks correcting ([[study-volume-1-ch01-waiting-for-automation-1960-1969|OBS-062]]).

In the late 1970s, FORTRAN was applied in specialized scientific and engineering contexts. In 1978, Kastner led a team auditing FORTRAN source code for AS&E’s Computer-Aided Tomography product to prevent radiation overexposure ([[study-adl-commercial-engagements-kastner-1972-1979-b8b001|OBS-033]]). That same year, he participated in a team writing FORTRAN for the US Navy’s CASDOS ship-design study ([[study-adl-commercial-engagements-kastner-1972-1979-b8b001|OBS-034]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- FORTRAN uses floating-point arithmetic (scientific approximation). In accounting, every debit must equal every credit to the penny — making FORTRAN a wrong tool for financial software. `[ps=5]` — [[study-volume-1-ch01-waiting-for-automation-1960-1969]]
- FORTRAN's floating-point arithmetic caused simulation books to come out a few cents off — 'driving accountants batty.' Kastner spent weeks finding and fixing each instance. `[ps=4]` — [[study-volume-1-ch01-waiting-for-automation-1960-1969]]
- Kastner self-taught FORTRAN as MIT computer operator, 1966-1967. `[ps=0]` — [[study-volume-1-appendix-career-timeline]]
- Taught himself FORTRAN on the company's idle overnight CPU cycles — 'on the company dime.' `[ps=0]` — [[study-volume-1-ch01-waiting-for-automation-1960-1969]]
- Wrote FORTRAN jobs for clients and coursework; automated Statistics 101 lab exercise previously requiring hand-cranked mechanical calculators. `[ps=0]` — [[study-volume-1-ch01-waiting-for-automation-1960-1969]]
- Kastner taught himself FORTRAN at MIT's computer room at 2am in summer 1966 on a $5 million mainframe costing $360/hour to run. `[ps=0]` — [[study-volume-1-ch10-the-long-view-1966-2026]]
- Kastner led team auditing FORTRAN source of pioneering AS&E Computer-Aided Tomography (CAT) product to avoid radiation overexposure — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Kastner participated in team writing FORTRAN for US Navy ship-design study (CASDOS) — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
