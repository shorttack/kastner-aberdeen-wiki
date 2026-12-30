---
title: "Formulas for Disaster Recovery Scenario"
slug: "study-14-formulas-disaster-scenario-c2f0b4"
page_type: "study"
tags: ["type/study", "collection/case-analysis"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "14-formulas-disaster-scenario-c2f0b4"
author: "Aberdeen Group"
date: "2003-01-01"
pub_year: 2003
type: "case-analysis"
subject_domain: "enterprise-storage"
methodology: "financial-modeling, disaster-recovery, tco-analysis"
source_file: "14-Formulas-Disaster-Scenario.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 3.09
prescience_obs_count: 20
---

# Formulas for Disaster Recovery Scenario


## Overall prescience

- **Overall verdict:** medium, average 3.09 of 5 on 11 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.05 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.00 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Companion document to the downtime strategy formulas, applying similar financial modeling to disaster recovery scenarios. Defines a multi-stage recovery time model comparing old tape-based architecture to a new midline disk hybrid. Uses an online book/CD seller scenario (modeled on Amazon.com) with 50,000 customers/hour at $20-30/order to quantify revenue impact of improved recovery time. Models parallel disk/disk and disk/tape recovery paths to show New Way always recovers faster than Old Way, with minimum recovery time at 1/3 of Old Way.


_Published 2003, author **Aberdeen Group**, type **case-analysis**._


## Summary

The 2003 Aberdeen Group study examined disaster recovery scenarios by applying financial modeling to compare an older tape-based architecture against a new midline disk hybrid system [Abstract]. The analysis utilized a case study of an online book and CD seller modeled on Amazon.com, which served 50,000 customers per hour with orders valued at $20–$30, placing $1.5 million in hourly revenue at risk during a crash [OBS-013]. The study defined a multi-stage recovery time model to quantify the revenue impact of improved recovery times, assuming a constant six-minute outage time for both scenarios due to electrical disruption and boot processes [OBS-006].

Key findings indicated that the "New Way" hybrid architecture always recovered faster than the "Old Way" tape-based system, regardless of how storage was allocated [OBS-009]. The study established that the absolute minimum recovery time for the new solution was one-third of the old way’s time, achieved when the amount of data on online disk was twice that on midline disk [OBS-010]. The benefits formula calculated total savings as the sum of administrative cost savings, additional revenue from the new solution, and opportunity cost savings [OBS-001]. Administrative savings were derived from reduced recovery hours, with a rate of $10 per hour based on a $100,000 salary [OBS-005].

The financial model accounted for acquisition costs, detailing prices for various storage tiers such as high-end online disk at $31.60/GB, midrange online disk at $13.30/GB, and midline disk at $9.30/GB [OBS-016][OBS-017][OBS-018]. Nearline disk appliances and LTO-2 tape libraries were also priced, with the latter costing $150,000 for 80TB at $1.90/GB [OBS-014]. The study modeled parallel recovery paths, calculating new way recovery time as the maximum of disk-to-disk and disk-to-tape recovery times, with rates of 1,600 GB/hr and 800 GB/hr respectively [OBS-008][OBS-011][OBS-012]. Additional revenue was quantified by multiplying customers served per hour by the revenue per customer and the recovery time saved [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Benefits = (admin cost savings) + (additional revenue from New solution) + (opportunity cost savings) [optionally plus acquisition cost difference] `[ps=4]`
- [OBS-002] Cost/GB (online disk) * GB online + cost/GB (nearline tape) * GB nearline + cost/GB (offline tape) * GB offline `[ps=4]`
- [OBS-003] Cost/GB online * GB online + cost/GB midline * GB midline + cost/GB nearline disk * GB nearline disk + cost/GB nearline tape * GB nearline tape + cost/GB offline tape * GB offline tape `[ps=4]`
- [OBS-013] Online book/CD seller modeled on Amazon.com; 50000 customers/hour; $20-30/order; $1.5M revenue/hour at risk; crash during peak business hours `[ps=4]`
- [OBS-019] Additional revenue for New Solution = customers served/hour * $/customer * recovery time saved `[ps=4]`
- [OBS-020] Stage 3: disk/disk recovery time (New Way); Stage 4: disk/tape - disk/disk recovery time; Stage 5: Old Way - New Way recovery time (1/2 to 2/3 of Old Way) `[ps=4]`
- [OBS-006] Downtime = Outage Time + Recovery Time; one-minute electrical disruption + 5 minutes boot = 6 minute constant outage time for both scenarios `[ps=3]`
- [OBS-004] GB online (New) + GB midline (New) = GB online (Old); GB nearline disk (New) + GB nearline tape (New) = GB nearline tape (Old) `[ps=2]`
- [OBS-008] Recovery time (New Way) = max(disk/disk recovery time, disk/tape recovery time); disk/disk: GB online / 1600 GB/hr; disk/tape: GB midline / 800 GB/hr; parallel execution `[ps=2]`
- [OBS-015] 20TB nearline disk: $100K at $5/GB; 4-drive 100-slot tape library: $85K + $10K media = $95K; combo $195K `[ps=2]`
- [OBS-009] New Way is always faster than Old Way regardless of storage allocation `[ps=1]`
- [OBS-005] $100K salary * 1/10000 hours/year = $10/hour; if New Solution saves 5 hours recovery time then $50 admin savings `[ps=0]`
- [OBS-007] Recovery time (Old Way) = GB on online disk / 800 GB/hr (disk-to-tape rate) `[ps=0]`
- [OBS-010] Absolute minimum recovery time of New Way is 1/3 of Old Way when amount on online disk (Stage 1) = 2 x amount on midline disk (Stage 1) `[ps=0]`
- [OBS-011] 800 GB/hr `[ps=0]`
- [OBS-012] 1600 GB/hr `[ps=0]`
- [OBS-014] $130K for 8-drive 200-slot system; $20K media; total $150K; 80TB; $1.90/GB `[ps=0]`
- [OBS-016] $31.60/GB (HDS 9980V with 146GB disks) `[ps=0]`
- [OBS-017] $13.30/GB (EMC CX600 with 146GB disks) `[ps=0]`
- [OBS-018] $9.30/GB `[ps=0]`
