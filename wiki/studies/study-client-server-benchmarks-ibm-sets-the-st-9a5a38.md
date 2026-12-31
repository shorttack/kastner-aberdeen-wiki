---
title: "Client/Server Benchmarks: IBM Sets the Standard"
slug: "study-client-server-benchmarks-ibm-sets-the-st-9a5a38"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "client-server-benchmarks-ibm-sets-the-st-9a5a38"
author: "Peter S. Kastner"
date: "1994-12-01"
pub_year: 1994
type: "white-paper"
subject_domain: "client-server-benchmarking"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19970112145443/http://www.as400.ibm.com:80/aberdeen/ibmvupnt.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.07
prescience_obs_count: 9
---

# Client/Server Benchmarks: IBM Sets the Standard


## Overall prescience

- **Overall verdict:** medium, average 4.07 of 5 on 7 scored claims, scored against searched sources

> This Technology Viewpoint describes IBM’s Client/Server Benchmark, which combines transaction processing, decision support, and file-serving workloads in a fat-client/server environment. It reports initial IBM-sponsored tests comparing IBM’s AS/400 30S with Compaq and Hewlett-Packard systems, assesses the benchmark’s design and results, and argues for industry adoption.


_Published 1994, author **Peter S. Kastner**, type **white-paper**._


## Summary

This 1994 white paper examines IBM’s Client/Server Benchmark, a tool designed to measure transaction processing, decision support, and file-serving performance in a fat-client/integrated-server environment [OBS-001]. The study notes that existing commercial benchmarks, such as TPC-C, were designed for dumb-terminal-based transaction processing and did not adequately measure mixed fat-client/integrated-server workloads [OBS-003]. Consequently, server buyers lacked a relevant standardized comparison for these specific environments [OBS-002]. IBM constructed the benchmark by selecting subsets of recognized commercial benchmarks and donated it to Client/Server Labs, a neutral third-party testing organization [OBS-004].

The benchmark requires servers to complete 900 OLTP transactions, 14 decision support queries, and 72 PC-application file-server requests concurrently, using 10 PCs plus a control PC to simulate 80-140 users [OBS-006]. Performance is weighted equally across the three workload types and normalized against a hypothetical 30-minute completion time [OBS-008]. In initial IBM-sponsored tests, the AS/400 30S demonstrated superior overall throughput, delivering 73% greater performance than the Compaq ProLiant and 81% greater than the HP 9000 [OBS-009]. While the HP 9000 led in the OLTP component by a 5% margin, it ranked third in decision support and file-serving throughput [OBS-010].

Aberdeen attributed the AS/400 30S’s strong results in part to its FSIOP capability, which offloaded more than 90% of CPU cycles for file serving [OBS-012]. The study judged the AS/400 30S to be the best system in file serving, the leader in decision support, and second in OLTP performance [OBS-011]. In terms of cost efficiency, the AS/400 30S had a price/performance rating of $343/RPMark, compared to $447/RPMark for Compaq and $703/RPMark for HP [OBS-013]. The benchmark also demonstrated OS/400's portability and interoperability alongside Windows NT Advanced Server and Unix in a fat-client/server environment [OBS-020].

Aberdeen identified limitations in the benchmark, noting that it did not yet scale to larger or smaller environments and lacked response-time measurements [OBS-014]. Client/Server Labs planned to publish results from untuned out-of-the-box configurations while allowing suppliers to tune systems at their own expense [OBS-016]. The study urged other suppliers to support Client/Server Labs' work and accept IBM's offer to make the benchmark an industry standard [OBS-019].

Regarding future developments, Aberdeen expected the benchmark effort to take off in 1995 and become a widely used commercial performance indicator that year [OBS-017]. The firm also foresaw a new suite of commercial benchmarks emerging from market competition, which it expected would benefit workgroup and departmental server buyers [OBS-018]. Additionally, Aberdeen expected RPMark95 to be improved in 1996 [OBS-015].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-019] Aberdeen urged other suppliers to support Client/Server Labs' work and accept IBM's offer to make the benchmark an industry standard. `[ps=5]`
- [OBS-015] Aberdeen expected RPMark95 to be improved in 1996. `[ps=4.5]`
- [OBS-012] Aberdeen attributed the AS/400 30S's result in part to its FSIOP offloading more than 90% of CPU cycles for file serving. `[ps=4]`
- [OBS-017] Aberdeen expected IBM's benchmark effort, then in Client/Server Labs' hands, to take off in 1995. `[ps=4]`
- [OBS-018] Aberdeen foresaw a new suite of commercial benchmarks emerging from market competition and expected that development to benefit workgroup and departmental server buyers. `[ps=4]`
- [OBS-021] Aberdeen expected the Client/Server Benchmark to become a widely used commercial performance indicator in 1995. `[ps=4]`
- [OBS-002] Aberdeen judged that available commercial benchmarks did not measure mixed fat-client/integrated-server workloads, leaving server buyers without a relevant standardized comparison. `[ps=3]`
- [OBS-011] Aberdeen judged that the AS/400 30S was second in OLTP, the DSS leader, and the best system in file serving. `[ps=0]`
- [OBS-020] Aberdeen judged that the benchmark demonstrated OS/400's portability and interoperability in a fat-client/server environment alongside Windows NT Advanced Server and Unix. `[ps=0]`
- [OBS-001] IBM announced a benchmark for measuring transaction processing, decision support, and file-serving performance in a fat-client/integrated-server environment on November 9, 1994.
- [OBS-003] Aberdeen notes that TPC-C was designed to measure dumb-terminal-based transaction processing rather than fat-client/server workloads.
- [OBS-004] IBM built the Client/Server Benchmark by selecting subsets of recognized commercial benchmarks.
- [OBS-005] IBM donated the benchmark to Client/Server Labs, a neutral third-party testing organization.
- [OBS-006] The benchmark's client workload uses 10 PCs plus a control PC to simulate 80-140 users.
- [OBS-007] The benchmark requires servers to complete 900 OLTP transactions, 14 decision support queries, and 72 PC-application file-server requests concurrently.
- [OBS-008] The benchmark weights OLTP, decision support, and file-serving performance equally and normalizes results against a hypothetical 30-minute completion time.
- [OBS-009] In IBM-sponsored tests, the AS/400 30S delivered 73% greater overall throughput than the Compaq ProLiant and 81% greater throughput than the HP 9000.
- [OBS-010] The HP 9000 led the OLTP component by a 5% margin over the AS/400 but ranked third in decision support and file-serving throughput.
- [OBS-013] The AS/400 30S had a reported price/performance rating of $343/RPMark, compared with $447/RPMark for Compaq and $703/RPMark for HP.
- [OBS-014] Aberdeen reports that the benchmark did not yet scale to larger or smaller environments and lacked response-time measurements.
- [OBS-016] Client/Server Labs planned to publish results from untuned out-of-the-box configurations and also allow suppliers to tune systems at their own expense.
