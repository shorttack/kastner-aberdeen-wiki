---
title: "Stratus Continuous Processing"
slug: "stratus-continuous-processing"
page_type: "technology"
tags: ["type/technology", "category/architecture", "era/1980s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "stratus-continuous-processing"
category: "architecture"
vendor: "Stratus Computer"
era: "1980s-present"
lifecycle_at_study: "production"
lifecycle_current: "mature"
occurrence_count: 7
prescience_max: 5.0
prescience_mean: 3.8
prescience_obs_count: 9
---

# Stratus Continuous Processing

> Hardware pair-and-spare fault-tolerant architecture; differentiator vs Tandem's NonStop software approach


## Summary

Stratus Continuous Processing is a hardware fault-tolerant architecture designed to make failures invisible to software, distinguishing it from Tandem’s approach of making failure survivable through software discipline ([[study-2026-kastner-fault-tolerant-wars|OBS-005]]). The company was founded in May 1980 with the specific purpose of designing, manufacturing, and marketing supermini-class fault-tolerant computers for online transaction processing (OLTP) ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-001]]). This architectural split defined the competitive landscape of the fault-tolerance wars during the 1980s ([[study-2026-kastner-fault-tolerant-wars|OBS-005]]).

In terms of market position, Stratus was identified as a distant second-place competitor to Tandem in the OLTP fault tolerance sector in 1986 ([[study-informationweek-tolerant-debitcredit-198-4f3b26|OBS-009]]). The company challenged prevailing industry reliability standards, arguing that a 98.5% reliability figure, which statistically implied a downtime of once every two weeks, was unthinkable for modern manufacturing ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-006]]). Instead, Stratus claimed its systems were designed not to fail at all, rejecting metrics that allowed for failures every two, 200, or 2,000 weeks ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-007]]).

The vendor’s cost strategy relied on hardware-based fault tolerance derived from chip-level redundancy, which Stratus claimed added only a fraction to its own costs and nothing to the customer’s purchase price ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-009]]). This positioning was articulated during the tenure of Kastner, who served in marketing and sales support roles from 1981 to 1985 ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-009]]). The architecture has demonstrated significant longevity, shipping continuously from the early 1980s through to the modern ftServer line and ztC Edge products ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-010]]).

Stratus Computer survived as an independent vendor through 2014, remaining one of the very few companies from the 1980s minicomputer era still in existence ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-012]]). The company later operated as Stratus Technologies under Penguin Solutions ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-012]]). This continuous presence marks the technology as one of the longest-lived commercial fault-tolerant designs in the industry ([[study-stratus-computer-is-down-ad-reprints-c19-903ebf|OBS-010]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Stratus survived as independent vendor through 2014; later as Stratus Technologies under Penguin Solutions — among very few 1980s minicomputer-era companies still extant `[ps=5]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- Stratus made failure invisible to software; Tandem made failure survivable through software discipline -- the defining architectural split of the FT wars. `[ps=4]` — [[study-2026-kastner-fault-tolerant-wars]]
- Stratus is 'distant second-place competitor' to Tandem in OLTP fault tolerance `[ps=4]` — [[study-informationweek-tolerant-debitcredit-198-4f3b26]]
- Founded May 1980 to design/manufacture/market supermini-class fault-tolerant computers for OLTP `[ps=4]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- Stratus claim: hardware-based fault tolerance from chip-level redundancy adds 'a mere fraction to our cost, and absolutely nothing to your purchase price' `[ps=2]` — [[study-stratus-computer-is-down-ad-reprints-c19-903ebf]]
- 98.5% reliability standard means computer goes down once every two weeks on statistical average — 'unthinkable for modern manufacturing' `[ps=0]` — [[study-stratus-computer-is-down-ad-reprints-c19-903ebf]]
- Document dates to Kastner's Stratus employer era (1981-1985); reflects positioning that Kastner helped articulate as marketing/sales support staff `[ps=0]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- 'Designed not to fail; not once every two weeks, or once every 200 weeks, or once every 2,000 weeks' `[ps=-1]` — [[study-stratus-computer-is-down-ad-reprints-c19-903ebf]]
- Stratus's hardware fault-tolerant architecture shipped continuously from early 1980s into modern ftServer line and ztC Edge — among the longest-lived commercial fault-tolerant designs `[ps=-1]` — [[study-stratus-computer-is-down-ad-reprints-c19-903ebf]]
