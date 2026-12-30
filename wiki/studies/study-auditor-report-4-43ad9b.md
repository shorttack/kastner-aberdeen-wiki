---
title: "Eclipsys SunriseXA 3.3 Meets Subsecond Response Time Objective"
slug: "study-auditor-report-4-43ad9b"
page_type: "study"
tags: ["type/study", "collection/benchmark"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "auditor-report-4-43ad9b"
author: "Peter S. Kastner"
date: "2004-04"
pub_year: 2004
type: "benchmark"
subject_domain: "Healthcare information systems / clinical software performance benchmarking"
methodology: "Independent audit of vendor-conducted benchmark; Mercury LoadRunner load simulation; 1-hour and 12-hour sustained load tests; isolation and slow-client tests"
source_file: "Archive-1/auditor_report_4.doc"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "low"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 2.0
prescience_mean: 1.62
prescience_obs_count: 23
---

# Eclipsys SunriseXA 3.3 Meets Subsecond Response Time Objective


## Overall prescience

- **Overall verdict:** low, average 1.62 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.43 over 21 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.33 over 21 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group audit report commissioned by Eclipsys Corp. to independently verify performance benchmarks for SunriseXA Release 3.3, a healthcare clinical information system. Benchmark simulated a 6,000-bed hospital at peak load (5,000 orders/hour, 2.27x the busiest known real hospital rate), executing 65,637 transactions in one steady-state hour via Mercury LoadRunner. Results confirmed subsecond response times for 4 of 5 transaction categories; only administrative log-on (multi-patient download) and batch group-order transactions exceeded 1 second. Database server CPU utilization was only 40% at peak. Aberdeen concludes Eclipsys successfully resolved response time issues identified in October 2003.


_Published 2004, author **Peter S. Kastner**, type **benchmark**._


## Summary

The Aberdeen Group conducted an independent audit for Eclipsys Corp. to verify performance benchmarks for the SunriseXA Release 3.3 healthcare clinical information system [Abstract]. The benchmark simulated a 6,000-bed hospital operating at peak load, processing 5,000 orders per hour, which was 2.27 times the rate of the busiest known real hospital [OBS-012]. The test executed 65,637 transactions in one steady-state hour using Mercury LoadRunner, with a goal of achieving sub-2-second response times for all transaction types [OBS-001][OBS-016].

Key findings indicated that the system successfully met subsecond response time objectives for four of the five transaction categories [Abstract]. Specifically, average geometric mean response times were 0.12 seconds for entering orders, 0.09 seconds for patient administration, 0.11 seconds for patient display, and 0.18 seconds for worklists for rounds [OBS-005][OBS-006][OBS-007][OBS-008]. Only administrative log-on and batch group-order transactions exceeded one second, with only eight of the 82 transaction types averaging over one second [OBS-009]. The database server CPU utilization remained at 40% during peak load, and the system demonstrated comparable scalability on Microsoft Windows/SQL Server platforms versus Unix for enterprise workloads [OBS-003][OBS-015].

The study concluded that Eclipsys had successfully resolved response time issues identified in October 2003 [Abstract]. The benchmark confirmed the viability of SunriseXA 3.3 for the largest hospital environments, demonstrating sufficient throughput and headroom [OBS-018]. An extended 12-hour test processed 721,158 transactions, and isolation tests showed no perceptible change in performance when the system was disconnected from the wider network [OBS-011][OBS-020].

Regarding future developments, the material notes that SunriseXA 3.5 was scheduled for availability in early summer 2004 [OBS-017].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-003] 40% `[ps=2]`
- [OBS-015] Comparable scalability; capable of handling high-end volume workloads `[ps=2]`
- [OBS-014] Acceptable; response times similar to LoadRunner results on Pentium III 750-MHz 256MB via 11-Mbps wireless `[ps=1.5]`
- [OBS-018] Viable; sufficient throughput and headroom demonstrated `[ps=1]`
- [OBS-001] 65,637 transactions `[ps=0]`
- [OBS-002] >1,000 transactions per minute `[ps=0]`
- [OBS-004] 0.54s avg (geom); 1.62s 99th pct; 6,525 transactions `[ps=0]`
- [OBS-005] 0.12s avg (geom); 0.36s 99th pct; 17,986 transactions `[ps=0]`
- [OBS-006] 0.09s avg (geom); 0.25s 99th pct; 21,549 transactions `[ps=0]`
- [OBS-007] 0.11s avg (geom); 0.51s 99th pct; 13,073 transactions `[ps=0]`
- [OBS-008] 0.18s avg (geom); 0.62s 99th pct; 6,504 transactions `[ps=0]`
- [OBS-009] 8 of 82 transaction types `[ps=0]`
- [OBS-010] 11.85 seconds `[ps=0]`
- [OBS-011] 721,158 transactions over 715 minutes `[ps=0]`
- [OBS-013] 82 different transaction types `[ps=0]`
- [OBS-016] Sub-2-second for all transaction types `[ps=0]`
- [OBS-017] Early summer 2004 `[ps=0]`
- [OBS-019] [UNVERIFIED] `[ps=0]`
- [OBS-020] No perceptible change in response time or throughput when SUT disconnected from wider network `[ps=0]`
- [OBS-021] 2.50 seconds avg; 99th percentile 6.74 seconds `[ps=0]`
- [OBS-022] The benchmark configuration (called the System Under Test, or SUT) is described in Figure 1. `[ps=0]`
- [OBS-023] Only 1% of users would see a greater response time. `[ps=0]`
- [OBS-012] 6,000-bed hospital at 5,000 orders/hour = 2.27x busiest known real hospital (2,200 orders/hour) `[ps=-1]`
