---
title: "Marathon's Endurance 4000: Bringing Fault Tolerance to NT Servers & Clusters"
slug: "study-1997-marathon-s-endurance-4000-imp-psk-f83368"
page_type: "study"
tags: ["type/study", "collection/impact-brief"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-marathon's-endurance-4000--imp-psk-f83368"
author: "Peter S. Kastner"
date: "1997-02-07"
pub_year: 1997
type: "impact-brief"
subject_domain: "server-high-availability"
methodology: "competitive-profiling, industry-analysis"
source_file: "1997 Marathon's Endurance™ 4000_ imp PSK.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 3.5
prescience_obs_count: 21
---

# Marathon's Endurance 4000: Bringing Fault Tolerance to NT Servers & Clusters


## Overall prescience

- **Overall verdict:** medium, average 3.50 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.43 over 21 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.29 over 21 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Peter S. Kastner of Aberdeen Group evaluates Marathon Technologies' Endurance 4000, a hardware-based fault-tolerant solution for Windows NT servers. With NT increasingly hosting mission-critical applications, the study examines why Microsoft's forthcoming Wolfpack clustering software provides only minutes-level failover—inadequate for true mission-critical needs—while Marathon's Endurance 4000 provides continuous, transparent fault tolerance at 99.99% uptime for ~$24,995. The study concludes the Endurance 4000 is a well-architected breakthrough that creates a new 'fault-tolerant NT servers' category.


_Published 1997, author **Peter S. Kastner**, type **impact-brief**._


## Summary

The study examines Marathon Technologies' Endurance 4000, a hardware-based fault-tolerant solution designed for Windows NT servers [OBS-001]. It addresses the growing trend of enterprises hosting mission-critical applications, such as OLTP, email, and groupware, on NT Server platforms [OBS-009]. The analysis highlights that NT Server was never designed to run these applications without failing, creating a significant risk of business disruption as deployments increased [OBS-010]. At the time, no true fault-tolerant solution existed in the NT cluster market, with Microsoft's forthcoming Wolfpack software being the only alternative [OBS-019].

Key findings indicate that Microsoft's Wolfpack clustering software provided only minutes-level failover requiring a reboot, which was deemed inadequate for true mission-critical needs [OBS-006]. In contrast, the Endurance 4000 offered continuous, transparent fault tolerance with 99.99% application uptime, representing approximately two orders of magnitude improvement over standard NT servers [OBS-001]. The system utilized a configuration of four Pentium Pro class servers, including two lock-stepped Computing Elements and two I/O Processors, synchronized via memory and disk copies to ensure true continuous processing [OBS-003]. The solution was priced at $24,995 and required no special application versions, as the NT OS and shrink-wrapped applications remained unaware of the hardware [OBS-002].

The study forecasted that if the Endurance 4000 passed hardware compatibility tests, it would become the "breakaway leader" in the new category of fault-tolerant NT servers and clusters [OBS-014]. The material states that this prediction turned out to be accurate, as Marathon Technologies succeeded in the market [OBS-015]. HP announced a reseller agreement for the successor Endurance 6200 in 2000, and First Options of Chicago utilized the technology for trading applications [OBS-015]. An Aberdeen analyst later confirmed that the product achieved five nines of availability in the NT industry [OBS-015].

Regarding the competitive landscape, the study noted that Wolfpack was expected to ship later in 1997 [OBS-007]. It subsequently shipped in September 1997 with Windows NT Server 4.0 Enterprise Edition but suffered from significant reliability problems in its first version and was limited to two-node clusters [OBS-008]. The material notes that Wolfpack improved substantially in Windows 2000 [OBS-008]. The Endurance 4000 was also capable of running Wolfpack or other cluster software on its hardened servers [OBS-012].

The long-term fate of the vendor is also documented in the material. Marathon Technologies pivoted to a software-only product called everRun in 2004 [OBS-016]. The company was acquired by Stratus Technologies on September 24, 2012, and its technology continued as the Stratus everRun MX product line [OBS-016]. The study concludes by describing the Endurance 4000 as a well-architected, affordable, hardware-based solution that added value to standard Intel hardware [OBS-021].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-006] Recovery measured in minutes; requires reboot `[ps=4]`
- [OBS-009] Ever-increasing trend toward NT Server for enterprise applications including transaction processing, email, groupware, internet/intranet, network management `[ps=4]`
- [OBS-010] NT Server was never designed to run mission-critical applications without failing; no general purpose OS makes that claim `[ps=4]`
- [OBS-011] As more enterprise application 'jewels' hosted on NT servers, risk of significant business disruption rises exponentially as servers 'deployed like popcorn' `[ps=4]`
- [OBS-021] 'Well-architected, affordable, hardware-based solution' that adds value 'as if by magic' to shrink-wrapped applications on standard Intel hardware `[ps=3]`
- [OBS-014] If Endurance 4000 passes hardware compatibility tests, it will be 'breakaway leader' in the new 'fault-tolerant NT servers and clusters' category `[ps=2]`
- [OBS-002] $24,995 `[ps=0]`
- [OBS-003] 4 servers: 2 lock-stepped Computing Elements (CE) + 2 I/O Processors (IOP); all Pentium Pro class `[ps=0]`
- [OBS-005] NT OS and all shrink-wrapped applications unaware of Endurance 4000; no special application versions required `[ps=0]`
- [OBS-012] Wolfpack or other cluster software can run on Endurance-hardened servers `[ps=0]`
- [OBS-018] Compaq, Dell, HP, IBM, Micron — major Pentium Pro server platforms tested `[ps=0]`
- [OBS-019] No true fault-tolerant solution existed in NT cluster market at time of study; only Wolfpack (not yet shipped) or cluster middleware requiring special app versions `[ps=0]`
- [OBS-020] Endurance 4000 includes port to alert external alarm system upon failure `[ps=0]`
- [OBS-001] 99.99% application uptime — approximately two orders of magnitude improvement over standard NT server `[ps=-1]`
- [OBS-004] Each half connected by optical fiber up to 1.5 kilometers (1 mile) apart — building/campus-scale disaster recovery `[ps=-1]`
- [OBS-007] Expected to ship later in 1997 `[ps=-1]`
- [OBS-008] Shipped September 1997 with Windows NT Server 4.0 Enterprise Edition; had significant reliability problems in v1; only 2-node clusters; improved substantially in Windows 2000 `[ps=-1]`
- [OBS-013] CEs synchronized by memory copy; IOPs synchronized by automatic disk copy when failed component replaced; true continuous processing `[ps=-1]`
- [OBS-015] Marathon Technologies succeeded; HP announced reseller agreement for Endurance 6200 (successor) in 2000; First Options of Chicago used Marathon for trading apps; Aberdeen analyst Joe Clabby confirmed '5 nines of availability in NT industry' `[ps=-1]`
- [OBS-016] Pivoted to software-only product (everRun) in 2004; acquired by Stratus Technologies September 24, 2012; technology continued as Stratus everRun MX product line `[ps=-1]`
- [OBS-017] OLTP, system management, firewall applications in critical category; also many e-mail, file serving, groupware applications `[ps=-1]`
