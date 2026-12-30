---
title: "Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc."
slug: "study-1993-hercules-sap-28344a"
page_type: "study"
tags: ["type/study", "collection/consulting-report"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1993-hercules-sap-28344a"
author: "Peter S. Kastner / Aberdeen Group (signed by John R. Logan, VP)"
date: "1993-06-16"
pub_year: 1993
type: "consulting-report"
subject_domain: "ERP-implementation, RISC-Unix-platform-selection"
methodology: "field-research, competitive-profiling, industry-analysis, benchmarking"
source_file: "1993 Hercules SAP.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.5
prescience_mean: 3.21
prescience_obs_count: 28
---

# Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc.


## Overall prescience

- **Overall verdict:** medium, average 3.21 of 5 on 7 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.75 over 28 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.68 over 28 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates three RISC/Unix platform suppliers — Digital Equipment Corporation (DEC), IBM, and Hewlett-Packard — for Hercules Inc.'s planned SAP R3 implementation and recommends HP 9000 Series 800 as the sole supplier based on five criteria: breadth of product line, supplier experience, Unix stability, upgradeable RISC processor, and ISV support. The report advises against Hercules' planned two-tier architecture and recommends a three-tier-plus topology for distributed enterprise computing. Aberdeen also warns that the platform decision will be 'winner-take-all' for 3-5 years, making the selection consequential.


_Published 1993, author **Peter S. Kastner / Aberdeen Group (signed by John R. Logan, VP)**, type **consulting-report**._


## Summary

The Aberdeen Group study evaluated three RISC/Unix platform suppliers—Digital Equipment Corporation (DEC), IBM, and Hewlett-Packard—for Hercules Inc.'s planned SAP R3 implementation [OBS-001]. The analysis focused on five specific criteria: breadth of product line, supplier experience, Unix stability, upgradeable RISC processor, and ISV support [OBS-001]. Based on this evaluation, the report recommended the HP 9000 Series 800 as the sole supplier for the project [OBS-001].

Key findings highlighted significant deficiencies in the alternatives, noting that DEC’s Alpha/OSF1 platform was still in beta and not ready for production, with limited multiuser support priority [OBS-009]. IBM’s RS/6000 was deemed a viable but relatively poor choice compared to HP, as its multiple deficiencies outweighed its advantages, and its RIOS processor trajectory showed an end of life with a migration to PowerPC 600 [OBS-014]. In contrast, HP was identified as the reference port for both SAP and Oracle, possessing the broadest product line with both high-end and midrange SMP options, and boasting the longest history of Unix commitment [OBS-018]. The study also advised against Hercules' planned two-tier architecture, citing fatal flaws for distributed enterprises, and instead recommended a three-tier-plus topology [OBS-002].

The material states that the platform decision would be "winner-take-all," committing Hercules to one hardware supplier for the next 3-5 years if the selection was made in June 1993 [OBS-003]. Regarding performance, the HP 890-400 was found to have more throughput capability than Hercules' current IBM 3090-200 mainframe [OBS-017]. The study projected that applications would grow at 30-40% per year for the first three years after the initial SAP R3 installation [OBS-008].

Later outcomes described in the material confirm several aspects of the landscape. SAP R3 became the dominant ERP platform worldwide, and SAP became the largest enterprise software company globally [OBS-028]. DEC was acquired by Compaq for $9.6B in January 1998, and its Alpha platform was discontinued, which the material notes confirms Aberdeen's 1993 concerns [OBS-026]. HP dominated the commercial RISC/Unix market through the late 1990s and later acquired Compaq, including DEC and Tandem, in 2002 for $25B [OBS-025]. Hercules Inc. was eventually acquired by Ashland Inc. for $2.6B in 2008 [OBS-027].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Hercules should implement SAP R3 on HP 9000 Series 800 as sole supplier `[ps=4.5]`
- [OBS-014] End of RIOS processor visible; entire IBM product line (PC + RS/6000 + AS/400 + mainframes) migrating to PowerPC 600 `[ps=4]`
- [OBS-002] Implement three-tier-plus topology instead of planned two-tier; two-tier has 'fatal flaws' for distributed enterprises `[ps=3]`
- [OBS-009] Still beta — not ready for production; ISVs and early adopters confirmed; no TPC-A results available `[ps=3]`
- [OBS-013] Not highly stable according to user reports; major reason few large enterprises deployed large RS/6000 counts; new Toronto AIX development center expected to produce more stable AIX/6000 before end 1993 `[ps=3]`
- [OBS-019] Only supplier with both high-end and midrange SMP; broadest product line; granular midrange by processor speed `[ps=3]`
- [OBS-012] Strongly recommends Hercules NOT select DEC as supplier of choice for SAP R3 `[ps=2]`
- [OBS-003] Decision will be winner-take-all; Hercules committed to one hardware supplier for next 3-5 years if selection made June 1993 `[ps=0]`
- [OBS-004] 45%+ market share in commercial RISC/Unix systems `[ps=0]`
- [OBS-005] 15% market share in commercial RISC/Unix systems `[ps=0]`
- [OBS-008] Applications grow at 30-40% per year for first three years after initial SAP R3 installation `[ps=0]`
- [OBS-011] 550 applications stated by ISVs as planned ports as of March 1993; multiuser support not a priority without demand `[ps=0]`
- [OBS-015] RS/6000 is viable but relatively poor choice vs HP 9000 Series 800; multiple deficiencies outweigh advantages `[ps=0]`
- [OBS-017] HP 890-400 has more throughput capability than Hercules' current IBM 3090-200 mainframe `[ps=0]`
- [OBS-021] HP-UX in top tier for Unix stability; OpenView extensions shared with industry accelerated stable Unix acceptance `[ps=0]`
- [OBS-024] Hercules goal to remove mainframe by Q1 1996; achievable with HP 9000 Series 800 and SAP R3 `[ps=0]`
- [OBS-027] Acquired by Ashland Inc. for $2.6B (total transaction $3.3B including debt) in 2008; creating major global specialty chemicals company `[ps=0]`
- [OBS-006] HP 9000 Series 800 was original targeted hardware platform for SAP R3 redevelopment `[ps=-1]`
- [OBS-007] Original target: all R3 modules by mid-1994; rewriting proprietary mainframe database to Unix required Oracle adoption `[ps=-1]`
- [OBS-010] Production yields mostly 133-150 MHz; unable to produce 200 MHz in quantities; first-generation chip with no proven next-gen `[ps=-1]`
- [OBS-016] 7 generations of PA-RISC implementations; Hitachi developing high-end next-gen; Samsung developing low-end `[ps=-1]`
- [OBS-018] HP is RISC/Unix reference port for both SAP and Oracle; Oracle's most important multiuser platform in revenue `[ps=-1]`
- [OBS-020] Longest history of Unix commitment; HP PSO claimed world's largest Unix services organization `[ps=-1]`
- [OBS-022] 7 generations of PA-RISC; proven track record; Hitachi and Samsung developing next-gen implementations `[ps=-1]`
- [OBS-023] SAP and Oracle reference port; majority of ISVs for multiuser Unix marketplace `[ps=-1]`
