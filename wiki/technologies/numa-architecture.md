---
title: "Non-Uniform Memory Access (NUMA) server architecture"
slug: "numa-architecture"
page_type: "technology"
tags: ["type/technology", "category/interconnect", "era/1990s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "numa-architecture"
category: "interconnect"
vendor: "Multiple (Sequent, NCR, DEC)"
era: "1990s-present"
lifecycle_at_study: "emerging"
lifecycle_current: "mainstream"
occurrence_count: 14
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 5
---

# Non-Uniform Memory Access (NUMA) server architecture

> Multi-processor server architecture; memory access latency varies by processor; pioneered by Sequent, Data General
>
> [merged from microsoft-backoffice] WfMC's Workflow API was an industry standard attempt at workflow interoperability. Superseded by BPEL4WS, BPMN 2.0, and modern workflow automation platforms. | Successor: BPMN 2.0, BPEL, Camunda, Airflow
>
> [merged from t2-04] HP planned NUMA extension for 1999 V-Class beyond 32-way SMP. NUMA became standard in modern multi-socket servers.


## Summary

Non-Uniform Memory Access (NUMA) server architecture is identified as an interconnect technology with a lifecycle status of mainstream, spanning from the 1990s to the present [Category: interconnect, Era: 1990s-present, Lifecycle now: mainstream]. The technology involves multiple vendors, including Sequent, NCR, and DEC [Vendor: Multiple (Sequent, NCR, DEC)].

In 1996, the market for NT high-way SMP systems, particularly 8-way and beyond configurations, was characterized as high-margin and low-volume, serving primarily decision support, data warehousing, and consolidation server roles ([[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth|OBS-023]]). During this same period, Sequent demonstrated significant scaling capabilities by supporting up to 28 processors in NT systems and selling multiple 14-processor NT/SMP systems ([[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth|OBS-026]]).

Regarding adoption timelines, it was assessed in 1996 that NT 8-way servers with good scalability were imminent, with an expected arrival by early 1997 ([[study-aberdeen-1996-debunking-ntsmp-scalability-myth|OBS-018]]). Subsequent observations from 1997 indicated a "watch and monitor" status for version 1 readiness ([[study-1997-commercial-risc-unix-1996-mvp-711569|OBS-016]]), while a specific timeline for NUMA extension was projected for 1999 ([[study-1997-hewlett-packard-v-class--providing--897f7a|OBS-010]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- NT 8-way servers that scale well are imminent; probably by early 1997 `[ps=4]` — [[study-aberdeen-1996-debunking-ntsmp-scalability-myth]]
- 8-way and beyond NT systems: high-margin, low-volume; primarily for decision support, data warehousing, and consolidation servers `[ps=3]` — [[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth]]
- version_1_watch_and_monitor `[ps=0]` — [[study-1997-commercial-risc-unix-1996-mvp-711569]]
- 1999 `[ps=0]` — [[study-1997-hewlett-packard-v-class--providing--897f7a]]
- Sequent scaled NT to 28 processors; sold multiple 14-processor NT/SMP systems `[ps=0]` — [[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth]]
- SGI had quietly sold about 25,000 NUMA servers. — [[study-sgi-and-ccnuma-exceptionally-scalable-so-822559]]
- At least half of SGI's NUMA systems were sold into the commercial market. — [[study-sgi-and-ccnuma-exceptionally-scalable-so-822559]]
- NUMA extends an SMP architecture by binding several SMP systems together and speeding access between their main memories through a high-speed interconnect switch. — [[study-sgi-and-ccnuma-exceptionally-scalable-so-822559]]
- Aberdeen calls NUMA's combination of scalability techniques “fusion technology.” — [[study-sgi-and-ccnuma-exceptionally-scalable-so-822559]]
