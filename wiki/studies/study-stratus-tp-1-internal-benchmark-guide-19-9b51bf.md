---
title: "Stratus 'TP-1 Performance Model' internal benchmark guide (1983, Stratus internal)"
slug: "study-stratus-tp-1-internal-benchmark-guide-19-9b51bf"
page_type: "study"
tags: ["type/study", "collection/internal-engineering-document"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "stratus-tp-1-internal-benchmark-guide-19-9b51bf"
author: "Stratus Computer engineering (uncredited)"
date: "1983"
pub_year: 1983
type: "internal-engineering-document"
subject_domain: "fault-tolerant-OLTP-benchmarks"
methodology: "Stratus internal performance-measurement document defining the TP-1 model (Requester/Server with COBOL/TPF requester and PL/1 server, transactions initiated by delay interval, no screen I/O, duplicated servers, varied file sizes/types). Reports 1.5-2.9 tps results across small/large relative and indexed file configurations on non-duplexed Stratus systems, then closes with Stratus-vs-Tandem observations."
source_file: "TP-1-benchmark-guide-Stratus-1983-2.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 5
---

# Stratus 'TP-1 Performance Model' internal benchmark guide (1983, Stratus internal)


## Overall prescience

- **Overall verdict:** no rating, only 2 scored claims and at least 5 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.20 over 5 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.20 over 5 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Earliest Stratus internal performance document recovered in the corpus. Defines the TP-1 model and walks through small relative file (2.9 tps; 69% CPU; 18.0 disk I/O/sec), large relative file (2.3 tps; 94.7% CPU), and large indexed file configurations (1.5-1.8 tps depending on memory and server-queue topology). Key observations: cache utilization significantly impacts performance; performance is most affected by disk type/number/file size; multiple server copies greatly improve performance; server priority should exceed requester priority. The Stratus-vs-Tandem comparison section sits behind the TP-1 model definition. Predates the FTSN-32/FTSN-33 1985 Stratus 1.0-1.1 tps/CPU figures cited in Batch 25 — TP-1 is essentially Stratus's pre-ET1 internal predecessor benchmark.


_Published 1983, author **Stratus Computer engineering (uncredited)**, type **internal-engineering-document**._


## Summary

The 1983 internal benchmark guide from Stratus Computer, titled 'TP-1 Performance Model,' serves as the earliest recovered internal performance document in the corpus [Abstract]. It defines the TP-1 model, which acts as a predecessor to the later ET1 benchmark, and outlines a specific transaction processing pattern involving a COBOL/TPF requester and a PL/1 server [OBS-004]. The model operates on a delay interval for transactions, excludes screen and communication I/O, and utilizes duplicated servers with varied file types and sizes [OBS-004].

Key findings from the study indicate that cache utilization significantly impacts performance, while disk type, count, and file size are the dominant factors affecting results [OBS-005]. The document observes that employing multiple server copies greatly improves performance and recommends that server priority should exceed requester priority [OBS-005]. These tuning observations are presented alongside the structural definition of the TP-1 model, with a comparison section against Tandem systems located behind the model definition [Abstract].

The study reports specific transaction per second (tps) figures for different file configurations. A small relative file configuration yielded 2.9 tps with 69% CPU usage and 18.0 disk I/O per second [OBS-001]. A large relative file configuration resulted in 2.3 tps with 94.7% CPU usage [OBS-002]. For large indexed files, performance ranged from 1.5 to 1.8 tps, depending on memory and server-queue topology, with the best result being 1.8 tps [OBS-003].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-005] Cache utilization significant; disk type/count/file-size dominant; multiple server copies help; server priority > requester priority `[ps=5]`
- [OBS-004] Requester (COBOL/TPF) + Server (PL/1) pattern; transactions on delay interval; no screen/comm I/O; duplicated servers; varied file types/sizes `[ps=4]`
- [OBS-001] 2.9 `[ps=0]`
- [OBS-002] 2.3 `[ps=0]`
- [OBS-003] 1.8 `[ps=0]`
