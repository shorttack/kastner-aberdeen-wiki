---
title: "Time Compression - Downtime Strategy: Formulas and Business Case"
slug: "study-13-hh-time-compression-downtime-strategy-4e50c9"
page_type: "study"
tags: ["type/study", "collection/case-analysis"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "13-hh-time-compression-downtime-strategy-4e50c9"
author: "David Hill (HH), Aberdeen Group"
date: "2003-01-01"
pub_year: 2003
type: "case-analysis"
subject_domain: "enterprise-storage"
methodology: "financial-modeling, tco-analysis, benchmark"
source_file: "13-HH-Time-Compression-Downtime-Strategy.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 3.4
prescience_obs_count: 18
---

# Time Compression - Downtime Strategy: Formulas and Business Case


## Overall prescience

- **Overall verdict:** medium, average 3.40 of 5 on 5 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.50 over 18 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.39 over 18 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Working document containing financial formulas and a detailed business case for demonstrating TCO savings from migrating from traditional tape-based nearline storage to a midline disk plus tape combination. Models downtime reduction for a large financial services company with 1 million customers by quantifying backup time savings and customer revenue impact. Provides specific dollar-per-GB pricing for online (HDS 9980V at $31.60/GB) midline ($9.30/GB) and nearline disk/tape systems.


_Published 2003, author **David Hill (HH), Aberdeen Group**, type **case-analysis**._


## Summary

The study examines the total cost of ownership (TCO) implications of migrating from traditional tape-based nearline storage to a hybrid architecture combining midline disk and tape [OBS-001]. It focuses on a case analysis for a large financial services company with 1 million customers, aiming to quantify savings through reduced downtime and backup time compression [OBS-008]. The analysis provides specific pricing models for online, midline, and nearline storage systems to demonstrate the financial benefits of this transition [OBS-001].

Key findings detail the structural formulas for calculating savings, which include initial cost reductions and backup time compression benefits [OBS-001]. The study contrasts the "Old Way" storage costs, comprising online disk and nearline/offline tape, with the "New Way," which splits online and nearline data between disk and tape solutions [OBS-002], [OBS-003]. It establishes that backup time is halved by using parallel disk-to-disk backups at 1600 GB/hr compared to disk-to-tape at 800 GB/hr [OBS-005], [OBS-006], [OBS-007]. Additionally, the study calculates opportunity cost savings as 0.6 times the direct cost savings from the new solution [OBS-004].

The financial model relies on specific hardware pricing and operational assumptions, such as $31.60/GB for high-end online disk and $9.30/GB for midline disk [OBS-012], [OBS-014]. It posits that midline disk costs, being 70% of midrange prices, enable measurable TCO savings in the new architecture [OBS-017]. The analysis further quantifies customer revenue impact by multiplying the number of customers served per hour by the revenue per customer and the backup time saved, alongside administrative cost savings [OBS-016].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Savings 1 (initial cost savings) + Savings 2 (backup time compression savings); includes opportunity cost savings at 0.6 multiplier `[ps=4]`
- [OBS-005] Old Way: A = M/X hours; New Way: B = M/(2X) hours (parallel backup); backup time saved = A - B = M/(2X) `[ps=4]`
- [OBS-017] Midline disk at 70% of midrange ($9.30/GB vs $13.30/GB) will enable measurable TCO savings in New Way architecture `[ps=4]`
- [OBS-002] CostO = cost(E GB online disk) + cost(G GB nearline tape) + cost(H GB offline tape) `[ps=3]`
- [OBS-004] Opportunity cost savings = 0.6 * direct cost savings from New solution `[ps=2]`
- [OBS-003] CostN = cost(E/2 online disk) + cost(E/2 midline disk) + cost(G/2 nearline disk) + cost(G/2 nearline tape) + cost(H offline tape); assumes online disk split in half and nearline tape split in half `[ps=0]`
- [OBS-006] X = 800 GB/hr `[ps=0]`
- [OBS-007] Y = 1600 GB/hr `[ps=0]`
- [OBS-008] Medium/large financial services company; 1 million customers; 100K overseas business customers; 120 customers served/hour; $100/customer `[ps=0]`
- [OBS-009] E = 3 TB critical data requiring backup `[ps=0]`
- [OBS-010] $130K for 8-drive 200-slot system; LTO-2 (400MB/cartridge at 40MB/sec 2:1 compression); $20K media (100/cartridge); total $150K; 80TB capacity; $1.90/GB `[ps=0]`
- [OBS-011] 20TB nearline disk: $100K at $5/GB; 4-drive 100-slot tape library: $85K + $10K media = $95K; 40TB tape capacity at $2.50/GB; total combo: $195K `[ps=0]`
- [OBS-012] $31.60/GB (HDS 9980V with 146GB disks) `[ps=0]`
- [OBS-013] $13.30/GB (EMC CX600 with 146GB disks) `[ps=0]`
- [OBS-014] $9.30/GB (70% of EMC midrange price) `[ps=0]`
- [OBS-015] $10/hour ($100K salary * 1/10000 hours per year) `[ps=0]`
- [OBS-016] Savings 2 = (customers served/hour * $/customer * backup time saved) + ($10 * backup time saved in hours) `[ps=0]`
- [OBS-018] [UNVERIFIED] `[ps=0]`
