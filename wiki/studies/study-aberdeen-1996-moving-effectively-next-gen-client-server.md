---
title: "Moving Effectively To Next-Generation Client-Server Development"
slug: "study-aberdeen-1996-moving-effectively-next-gen-client-server"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-moving-effectively-next-gen-client-server"
author: "Aberdeen Group"
date: "1996-01-12"
pub_year: 1996
type: "white-paper"
subject_domain: "client-server-development-tools-CADE"
methodology: "industry-analysis, competitive-profiling, field-research, expert-opinion"
source_file: "1996 Moving Effectively To Next-Generation Client-Server Development wp.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "low"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.3
prescience_obs_count: 30
---

# Moving Effectively To Next-Generation Client-Server Development


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.67 over 30 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.40 over 30 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group white paper, sponsored by Gupta Technologies, argues that first-generation client-server application development environments (CADEs) such as Visual Basic and PowerBuilder are 'topping out' and recommends immediate adoption of next-generation CADEs. The study provides an evaluation framework for next-generation CADE selection and positions Gupta's Centura product as the leading choice for organizations migrating from first-generation toolsets.


_Published 1996, author **Aberdeen Group**, type **white-paper**._


## Summary

The 1996 Aberdeen Group study examined the limitations of first-generation client-server application development environments (CADEs), specifically identifying Microsoft Visual Basic and Sybase/Powersoft PowerBuilder as the dominant tools that were reaching their scalability limits [OBS-001]. The analysis highlighted that these first-generation tools suffered from significant constraints in application scalability, offering little support for query optimization, load balancing, or application partitioning, which caused performance to degrade as user counts and database sizes increased [OBS-009]. Additionally, the study noted that these environments lacked the necessary software to scale development processes, leading to communication issues and high deployment costs due to the absence of automated maintenance tools [OBS-008] [OBS-010]. The research further argued that first-gen CADEs were architecturally inflexible, lacking repositories and graphical interfaces needed to adapt to emerging three-tier and Intranet architectures [OBS-011].

To address these deficiencies, the study proposed an evaluation framework for next-generation CADEs, emphasizing criteria such as team programming tools, application partitioning capabilities, and full lifecycle support [OBS-013] [OBS-014] [OBS-017]. Key differentiators for next-generation tools included robust, object-oriented repositories capable of integrating with standard RDBMSs like Oracle and Sybase, which were absent in Visual Basic and PowerBuilder [OBS-018]. The report positioned Gupta’s Centura product as the leading choice for organizations migrating from first-generation toolsets, citing its Team Object Manager, integrated version control, and drag-and-drop partitioning features for both two-tier and three-tier architectures [OBS-013] [OBS-014] [OBS-006]. The study also noted that next-generation CADEs were essential for handling the rapid growth in data warehouse sizes, which were expanding six to seven times over 18 months in many cases [OBS-002].

Aberdeen predicted that users of Visual Basic and PowerBuilder would face serious scalability constraints in the short to medium term, potentially requiring new toolsets to solve first-generation problems [OBS-025]. The study forecasted that three-tier architecture would become the standard enterprise application pattern [OBS-030]. In hindsight, these predictions proved accurate; three-tier architecture did become ubiquitous throughout the late 1990s and 2000s, with web, application server, and database tiers becoming standard [OBS-030]. Visual Basic and PowerBuilder indeed lost significant market share to Java and C# as the study anticipated, with PowerBuilder failing to achieve a full-featured repository and Visual Basic undergoing significant breaking changes with the release of VB.NET in 2002 [OBS-028].

However, the specific recommendation for Gupta’s Centura did not result in market dominance as implied by the study’s positioning. While the CADE evaluation framework was considered correct, the category itself was largely rendered obsolete by the emergence of Java EE in 1999 and Microsoft.NET in 2002, which provided enterprise-scale development frameworks [OBS-029]. Gupta Technologies underwent several ownership changes, including renaming to Centura Software and eventual acquisition by OpenText in 2015, but Centura did not become the dominant next-generation CADE [OBS-027]. The study’s broader taxonomy correctly identified that next-generation tools were needed to scale first-generation applications, but the ultimate winners were broader platform frameworks rather than the specific CADE products evaluated [OBS-022] [OBS-029].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-021] Visual Basic, PowerBuilder, Delphi, SQLWindows; best for departmental/simple/client-centric apps not needing scale `[ps=5]`
- [OBS-028] PowerBuilder adopted by Sybase but never achieved full-featured repository; Visual Basic evolved to VB.NET (2002) with significant breaking changes; both tools lost significant market share to Java and C# as Aberdeen predicted `[ps=5]`
- [OBS-030] 3-tier architecture became the standard enterprise application pattern throughout the late 1990s and 2000s, exactly as Aberdeen predicted; web tier, application server, database tier became ubiquitous `[ps=5]`
- [OBS-001] Most popular first-gen CADEs are Microsoft Visual Basic and Sybase/Powersoft PowerBuilder; major users in many cases contemplating new toolsets `[ps=4]`
- [OBS-004] Sybase/Powersoft committed to using repository from recently acquired company; delivery date not yet clear; use for next-gen technology even further off `[ps=4]`
- [OBS-009] First-gen CADEs provide little application partitioning, query optimization, or load balancing; applications slow drastically as users/database size increase `[ps=4]`
- [OBS-025] In short to medium term, users may have serious concerns about VB/PowerBuilder shops' ability to solve first-gen problems without bringing in new toolset `[ps=4]`
- [OBS-027] Gupta renamed to Centura Software (1995); passed through investors (Warp Technology Holdings 2005, Unify Corporation 2006, renamed back to Gupta Technologies 2012); acquired by OpenText 2015; Centura did not become dominant next-gen CADE `[ps=4]`
- [OBS-029] Java EE (1999) and Microsoft .NET (2002) provided enterprise-scale application development frameworks that made the CADE category largely obsolete; Aberdeen's CADE evaluation framework was correct but the winner was not Centura `[ps=4]`
- [OBS-002] 6-7 times growth in database size over 18 months in many data warehouse cases; requires next-gen CADE scalability `[ps=3]`
- [OBS-003] TI-Microsoft initiative shows no signs of finishing; only fruit is TI's administrator-intensive departmental Arranger; Microsoft shows no intention of targeting fully-featured high-end development `[ps=3]`
- [OBS-007] Internet QuickObjects for Web-enabled SQL data access; Centura Web Data Server replicates data from multiple databases with firewall security; Java compilation planned for subsequent release `[ps=3]`
- [OBS-008] First-gen CADEs provide little software for scaling development process or automating unfamiliar tasks for training; communication problems increase as square of programmer count `[ps=3]`
- [OBS-010] Absence of automated deployment/maintenance software requires physical installation at each site, local admin burden, repeated redeployment on upgrades `[ps=3]`
- [OBS-011] First-gen CADEs lack repositories and application-repartitioning GUIs for adapting to 3-tier and Intranet architectures `[ps=3]`
- [OBS-012] Complex/data-intensive applications require reversion to 4GL or 3GL scripting; most productivity gains lost for large applications `[ps=3]`
- [OBS-013] Version control, project management, regression testing; Centura: Team Object Manager + Team Object Repository + integrated PVCS version control `[ps=3]`
- [OBS-014] Client-server partition via drag-and-drop VPE; Centura Application Server targeted at 2-tier and 3-tier partitioning `[ps=3]`
- [OBS-017] Design (Rational Rose/LogicWorks ERWin links), programming/testing (debugger, incremental compiler), deployment (repository-based), maintenance (SQLConsole integration) `[ps=3]`
- [OBS-019] Centura Data Model Viewer for business modeling; reverse engineering of schemas from modeler, CASE tools, or RDBMS metadata `[ps=3]`
- [OBS-020] Average start-to-ship development speed improvement ~35% after 1+ year learning curve, per fragmentary studies cited by Aberdeen `[ps=3]`
- [OBS-022] Gupta Centura, Symantec, Unify, Compuware Uniface; appropriate for scaling up existing first-gen applications and new moderate-scale development `[ps=3]`
- [OBS-023] Oracle, Sybase, Informix, CA-Ingres, Progress CADEs; useful for installed RDBMS base for upgrading from 4GL and data-intensive applications `[ps=3]`
- [OBS-006] Beta testing in 2Q96; provides drag-and-drop application partitioning across 2-tier and 3-tier architectures; supports DCE, TCP/IP, Network OLE communications `[ps=2]`
- [OBS-018] Full-featured object-oriented repository; Team Object Repository on standard RDBMSs; open to Oracle and Sybase metadata; key differentiator vs. Visual Basic and PowerBuilder `[ps=2]`
