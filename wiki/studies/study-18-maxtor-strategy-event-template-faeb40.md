---
title: "Maxtor ILM Pools of Storage Strategy Event Data Collection Template"
slug: "study-18-maxtor-strategy-event-template-faeb40"
page_type: "study"
tags: ["type/study", "collection/employer-record"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "18-maxtor-strategy-event-template-faeb40"
author: "Aberdeen Group"
date: "2003-01-01"
pub_year: 2003
type: "employer-record"
subject_domain: "storage-strategy / interactive-tool"
methodology: "document-review"
source_file: "18-Maxtor-Strategy-Event-Template.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.29
prescience_obs_count: 16
---

# Maxtor ILM Pools of Storage Strategy Event Data Collection Template


## Overall prescience

- **Overall verdict:** medium, average 3.29 of 5 on 7 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.60 over 15 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.93 over 15 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> A template specification extracted from the Hardware Hawker (HH) ILM/Pools of Storage interactive sales tool, defining the data input fields and scenario structure for Strategy Events. Each Strategy Event models a customer's data environment across structured, semi-structured, and unstructured data; storage tiers (online disk, nearline tape, offline tape, midline disk, nearline disk); cost-per-GB parameters; and workflow flow directions. The template supports iterative scenario modeling with duplicate slides for sequential steps, quantifying bottom-line benefits from storage tier migration including downtime savings, admin management savings, opportunity cost savings, and revenue operations improvements.


_Published 2003, author **Aberdeen Group**, type **employer-record**._


## Summary

The Aberdeen Group study examined a data collection template derived from the Hardware Hawker interactive sales tool, designed to model customer data environments through Strategy Events [OBS-001]. Each Strategy Event represented a single scenario composed of sequential steps, utilizing duplicate slides to support iterative modeling [OBS-001]. The tool allowed for extensive reuse, instructing users to repeat the process with as many slides as necessary [OBS-016].

The template structured data classification across three types: structured, semi-structured, and unstructured, each assigned a percentage allocation [OBS-002]. It modeled seven distinct storage tiers, including online disk, nearline tape, offline tape, midline disk, and nearline disk [OBS-003]. The inclusion of midline disk and nearline disk as distinct tiers expanded the model beyond traditional online, nearline, and offline options [OBS-014].

Key parameters included master volume in GB per hour, total size in GB, and specific GB stored for each tier [OBS-005]. The model required cost-per-GB specifications for each of the seven storage tiers [OBS-004]. Workflow dynamics were captured through flow direction parameters, indicating left or right data movement during tier transitions, alongside step duration in real-world minutes and free-text descriptions [OBS-008].

The study identified four bottom-line benefit categories: downtime, admin management, opportunity cost savings, and revenue operations [OBS-006]. For each category, the model captured both old and new values to quantify benefits [OBS-007]. The analysis posited that this quantified cost-per-GB and bottom-line benefit model would serve as the primary mechanism driving customer adoption of Information Lifecycle Management [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] Three data types: Structured; Semi-Structured; Unstructured — each with percentage allocation `[ps=5]`
- [OBS-015] Nearline disk modeled alongside nearline tape as a distinct tier `[ps=4]`
- [OBS-003] Seven tiers modeled: Online disk; Nearline tape; Offline tape; Online disk; Nearline tape; Offline tape; Midline disk; Nearline disk `[ps=3]`
- [OBS-005] Master Volume (GB/hr) and Size (GB) plus GB stored for each tier `[ps=3]`
- [OBS-006] Four categories: Downtime; Admin Management; Opportunity Cost Savings; Revenue Operations `[ps=3]`
- [OBS-014] Midline disk appears as seventh tier alongside traditional online/nearline/offline options `[ps=3]`
- [OBS-012] Quantified cost-per-GB and bottom-line benefit model will be primary mechanism for customer ILM adoption `[ps=2]`
- [OBS-001] One Strategy Event = one scenario; each with sequential Steps duplicated from slide master `[ps=0]`
- [OBS-004] Cost/GB specified for each of seven storage tiers `[ps=0]`
- [OBS-007] Old value and New value captured for each of the four bottom-line categories `[ps=0]`
- [OBS-008] Data flow direction (L or R) specified for each tier transition in each step `[ps=0]`
- [OBS-009] Real-world minutes per step modeled `[ps=0]`
- [OBS-010] Free-text dialog box content per step `[ps=0]`
- [OBS-011] Slides cannot be copied into another deck because diagram is in slide master `[ps=0]`
- [OBS-013] [UNVERIFIED] `[ps=0]`
- [OBS-016] Rinse and repeat — use as many slides as it takes `[ps=0]`
