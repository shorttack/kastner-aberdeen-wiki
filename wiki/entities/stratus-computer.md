---
title: "Stratus Computer, Inc."
slug: "stratus-computer"
page_type: "entity"
tags: ["type/entity", "entity-type/company"]
tier: 1
source_csv: "_master_entities.csv"
entity_id: "stratus-computer"
entity_type: "company"
sector: "fault-tolerant computing / hardware"
status: "acquired"
successor: "Stratus Technologies (now Penguin Solutions)"
years_active: "1980-present"
occurrence_count: 69
prescience_max: 5.0
prescience_mean: 3.89
prescience_obs_count: 120
---

# Stratus Computer, Inc.

> Kastner uses Stratus as the example of a niche defended not by patents but by the difficulty of making 'uptime' viscerally real to a buying committee.
>
> [merged from e90-09] Sybase customer and Oracle/Sybase reseller; needed Stratus OS and multiprocessor support from Sybase.


## Summary

Stratus Computer, Inc. was founded in May 1980 to design, manufacture, and market supermini-class fault-tolerant computers specifically for online transaction processing (OLTP) applications ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-001]]). The company targeted vertical markets such as banking, securities, finance, manufacturing, services, government, and distribution, focusing on distributed or networked environments where high availability was critical ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-002]]). Its primary technical differentiator during the early 1980s was the Pair-and-Spare architecture, which relied on redundant hardware components including dual CPUs, dual memory, and dual disks ([[study-boston-globe-stratus-xa2000-launch-1987--218ffd|OBS-008]]). This hardware-centric approach made failures invisible to the software, allowing applications to run without awareness of failure events, in contrast to competitors like Tandem that achieved fault tolerance largely through software discipline ([[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987|OBS-009]]).

The competitive landscape was defined by the "fault-tolerant wars" between Stratus and Tandem, with Stratus positioned as a distant second-place competitor in the OLTP fault tolerance market by the mid-1980s ([[study-informationweek-tolerant-debitcredit-198-4f3b26|OBS-009]]). While IBM remained on the periphery of this two-man fight, Stratus maintained its position as a specialized platform for environments where hardware failure could not wait for technician intervention, such as remote oil rigs, manufacturing floors, and telecom nodes ([[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987|OBS-066]]). By 1987, the company had matured from a regional curiosity to a recognized platform in financial services, telecommunications, and mission-critical retail ([[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987|OBS-068]]). Stratus also argued that standard industry reliability metrics, such as 98.5% uptime, were inadequate for modern manufacturing, claiming their systems were designed not to fail at all rather than failing on statistical averages ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-006]]).

Stratus emphasized specific performance tuning and benchmarking distinctions during this period. The company asserted that MIPS and Whetstone benchmarks were inadequate for OLTP and that comparisons between TP1 and ET1 benchmarks were invalid because they were not the same tests ([[study-stratus-et1-functional-spec-and-benchmar-0c3172|OBS-007]]). Internal tuning observations indicated that cache utilization and disk configuration were dominant factors in performance, while task metering had no measurable effect ([[study-stratus-internal-benchmark-tuning-guide--c53e3f|OBS-005]]). The Stratus/32 system offered scalability from one to 32 processing modules per local system, allowing for hot-adds while processing continued ([[study-stratus-fault-tolerant-revolution-ad-198-797e0e|OBS-004]]). Additionally, the hardware design allowed for field replacement of failed boards by non-technical personnel without special tools, supporting the company's vision of invisible, self-healing computing infrastructure ([[study-mini-micro-stratus-32-arch-freiburghouse-6dc03e|OBS-007]]).

The company's longevity is noted as exceptional, with its hardware fault-tolerant architecture shipping continuously from the early 1980s into the modern ftServer line and ztC Edge ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-010]]). Stratus survived as an independent vendor through 2014 and later operated as Stratus Technologies under Penguin Solutions, remaining one of the few extant companies from the 1980s minicomputer era ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-012]]). By the time executive Kastner left the company in 1987, the x86 architecture was preparing to displace previous proprietary platforms, marking a significant shift in the broader computing market ([[study-volume-1-ch10-the-long-view-1966-2026|OBS-007]]). Despite these industry changes, Stratus's early vision of reliable, self-healing infrastructure became a baseline expectation for digital commerce ([[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987|OBS-067]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Stratus relies on redundant hardware (dual CPU, dual memory, dual disks); Tandem achieves similar largely through software `[ps=5]` — [[study-boston-globe-stratus-xa2000-launch-1987--218ffd]]
- Stratus exemplifies hardware self-checking failover architecture `[ps=5]` — [[study-ft-mitfor~1-a56a9d]]
- Stratus's hardware fault-tolerant architecture shipped continuously from early 1980s into modern ftServer line and ztC Edge — among the longest-lived commercial fault-tolerant designs `[ps=5]` — [[study-stratus-computer-is-down-ad-reprints-c19-903ebf]]
- OLTP applications in distributed/networked environments where high availability is paramount `[ps=5]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- Banking/securities/finance, manufacturing, services, government, distribution — all needing OLTP `[ps=5]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- Stratus survived as independent vendor through 2014; later as Stratus Technologies under Penguin Solutions — among very few 1980s minicomputer-era companies still extant `[ps=5]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- MIPS and Whetstone are inadequate for OLTP; with multiprocessor, MIPS changes as I/O processors are added; transaction benchmarks needed `[ps=5]` — [[study-stratus-et1-functional-spec-and-benchmar-0c3172]]
- Ad asserts hardware-component cost trajectory continues downward while software/people costs rise `[ps=5]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
- Cache utilization significant; disk type/count/file-size dominant; multiple server copies help; server priority > requester priority `[ps=5]` — [[study-stratus-tp-1-internal-benchmark-guide-19-9b51bf]]
- Stratus's Pair-and-Spare architecture was the core technical differentiator during Kastner's 1981-1987 tenure. `[ps=5]` — [[study-volume-1-appendix-career-timeline]]
- Kastner experienced competitive 'fault-tolerant wars' between Stratus and Tandem during 1981-1987. `[ps=5]` — [[study-volume-1-appendix-career-timeline]]
- Stratus hardware fault tolerance hides failures from software entirely; application runs without awareness of failure event. `[ps=5]` — [[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987]]
- Survived as specialized platform for environments where hardware failure cannot wait for a technician: remote oil rigs, manufacturing floors, telecom nodes. `[ps=5]` — [[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987]]
- Vision articulated in the 1980s — computing infrastructure should be invisible, reliable, and self-healing — became baseline expectation for digital commerce. `[ps=5]` — [[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987]]
- By 1987, technology had matured from regional curiosity to recognized platform in financial services, telecommunications, and mission-critical retail. `[ps=5]` — [[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987]]
- Stratus made failure invisible to software; Tandem made failure survivable through software discipline -- the defining architectural split of the FT wars. `[ps=4]` — [[study-2026-kastner-fault-tolerant-wars]]
- Stratus cited as the other fault-tolerant TP option behind Tandem; smaller market `[ps=4]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Stratus is 'distant second-place competitor' to Tandem in OLTP fault tolerance `[ps=4]` — [[study-informationweek-tolerant-debitcredit-198-4f3b26]]
- 98.5% reliability standard means computer goes down once every two weeks on statistical average — 'unthinkable for modern manufacturing' `[ps=4]` — [[study-stratus-computer-is-down-ad-reprints-c19-903ebf]]
- Founded May 1980 to design/manufacture/market supermini-class fault-tolerant computers for OLTP `[ps=4]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
