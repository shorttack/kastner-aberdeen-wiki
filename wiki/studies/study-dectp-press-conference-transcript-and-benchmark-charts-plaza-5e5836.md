---
title: "DECtp Press Conference Transcript and Benchmark Charts, Plaza Hotel NYC, July 1988"
slug: "study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836"
page_type: "study"
tags: ["type/study", "collection/primary-source"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836"
author: "Digital Equipment Corporation (Kirk, Dallas; Olsen, Kenneth H.; Glorioso, Robert; Hughes, Bob)"
date: "1988-07-19"
pub_year: 1988
type: "primary-source"
subject_domain: "transaction-processing-benchmarks"
methodology: "press-conference-transcript; debit-credit-benchmark; comparative-performance"
source_file: "DECtp-NYC-1988-07-cleaned.md"
license: "CC-BY-NC-SA-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 26
---

# DECtp Press Conference Transcript and Benchmark Charts, Plaza Hotel NYC, July 1988


## Overall prescience

- **Overall verdict:** high, set by hand

> Cleaned transcript of DEC's DECtp product launch press conference, Plaza Hotel, New York City, July 19, 1988. Presenters include Ken Olsen (President, DEC), Bob Glorioso (VP Engineering), and Bob Hughes (VP Marketing). Glorioso presents Debit-Credit benchmark results for VAX systems vs. IBM and Tandem in two configurations (RDBMS and flat-file). Hughes presents price/performance charts showing DEC at half IBM's cost per TPS. Includes four high-resolution benchmark chart images. Source: Computer History Museum catalogue #102717571, accession X2675.2004, Gift of Hewlett-Packard. Kastner was present as a Debit-Credit subject matter expert; traveled by helicopter with Olsen and Glorioso to the DEC private jet.


_Published 1988, author **Digital Equipment Corporation (Kirk, Dallas; Olsen, Kenneth H.; Glorioso, Robert; Hughes, Bob)**, type **primary-source**._


## Summary

The study documents a July 1988 press conference by Digital Equipment Corporation (DEC) regarding the launch of its DECtp product line, featuring presentations by executives Ken Olsen, Bob Glorioso, and Bob Hughes [OBS-001]. The event focused on Debit-Credit transaction-processing benchmarks to compare DEC VAX systems against competitors IBM and Tandem [OBS-001]. Glorioso defined the standard benchmark specification as requiring 95% of transactions to complete within one second, with cost per transaction calculated by dividing the five-year hardware, software, and maintenance costs by the transactions per second [OBS-002]. The rationale for using this benchmark was to provide valid, widely recognized, and easily duplicated performance measures that clearly specified time, cost, throughput, and recovery [OBS-001].

The presentation detailed specific performance results for various system configurations under both RDBMS and flat-file conditions. For RDBMS transactions, the DEC VAX 8830 achieved up to 27 transactions per second (TPS), while the IBM 3090/200E achieved 38 TPS [OBS-005] [OBS-006]. Other DEC systems, including the VAX 8700, VAX 8650, and VAX 3600, recorded approximately 26, 22, and 5 TPS respectively [OBS-007] [OBS-008] [OBS-010]. In comparison, IBM mid-range systems like the AS/400 and 9370 Model 90 were reported to have a limited performance range of four to seven TPS [OBS-011]. The data for IBM systems was sourced from benchmarks conducted by Digital or third parties, whereas Tandem figures were based on data reported by Tandem itself [OBS-003].

In flat-file configurations, a clustered pair of DEC VAX 8810 systems delivered 53 TPS, slightly outperforming a 16-processor Tandem system rated at 52 TPS [OBS-012] [OBS-013]. A single VAX 8810 node performed at 28 TPS, and the VAX 3600 exceeded 6 TPS [OBS-014] [OBS-015]. The presenters also cited a non-compliant stress-test variation where response requirements were relaxed to 90% completion within 1.3 seconds, in which a four-processor VAX 8974 delivered 104 TPS [OBS-004] [OBS-016]. These results were used to illustrate DEC's competitive positioning in transaction processing capabilities.

The analysis extended to price-performance metrics, highlighting significant cost differences between vendors. Hughes stated that DEC offered price performance at half the cost of a comparable IBM system, with the VAX 8830 priced at 1.8 million dollars [OBS-018]. Specific cost-per-TPS figures showed the DEC VAX 6220 at $700,000, the VAX 6240 at $1,000,000, and the VAX 8820 at $1,500,000 [OBS-019] [OBS-020] [OBS-022]. The Tandem VLX 4-CPU system was listed at $1,800,000 per TPS [OBS-021]. In contrast, the IBM 3090/200E, costing $8.7 million for 38 TPS, represented a significantly higher cost structure [OBS-017].

The study concluded with average system cost comparisons, stating that the average cost of a Tandem system for the same transaction-processing job was double that of a Digital system, while an IBM system was triple the cost [OBS-023] [OBS-024] [OBS-025]. The average cost for a Digital TP system was cited as $50,000 [OBS-023].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] "95% of these transactions must be completed in one second or less. Cost per transaction is calculated by a formula which divides the five-year cost of hardware, software, and maintenance exclusive of staff by the number of transactions per second." `[ps=5]`
- [OBS-001] "The best way to get valid performance measures is to use a widely recognized, easily understood, and easily duplicated benchmark in which time, cost, throughput, and recovery are clearly specified." `[ps=4]`
- [OBS-018] "VAX 8830 for 1.8 million." Hughes: "price performance at half the cost of a comparable IBM system." `[ps=2]`
- [OBS-011] "IBM mid-range relational systems such as the IBM AS400 and 9370 Model 90 ... have a limited performance range of four to seven transactions per second." `[ps=1]`
- [OBS-003] "IBM systems were benchmarked by Digital or by third parties, and Tandem's numbers are based on data reported by them from their own debit credit runs." `[ps=0]`
- [OBS-004] "We dropped the response percentage from 95 to 90% and the response time from 1 to 1.3 seconds and relaxed some of the recovery requirements." `[ps=0]`
- [OBS-005] "up to 27 transactions per second on our large VAX 8830 systems — that's the second from the left on this chart." `[ps=0]`
- [OBS-006] "IBM model 3090/200E, which is the leftmost bar on this chart, performance of only 38 transactions per second is achieved." `[ps=0]`
- [OBS-007] ~26 TPS. Image: Chart 1 bar read. `[ps=0]`
- [OBS-008] ~22 TPS. Image: Chart 1 bar read. `[ps=0]`
- [OBS-009] ~18 TPS. Image: Chart 1 bar read. `[ps=0]`
- [OBS-010] "From five transactions per second on the VAX 3600, that's the fourth bar from the right." `[ps=0]`
- [OBS-012] "A configuration of two clustered VAX8810 — 53 transactions per second. That's the far left on this chart." `[ps=0]`
- [OBS-013] "This compares with a 16-processor Tandem system rated at 52 transactions per second." `[ps=0]`
- [OBS-014] "A single 8810 performs at 28 transactions per second." `[ps=0]`
- [OBS-015] "VAX 3600 ... performs over 6 transactions per second in the debit credit benchmark. A typical configuration of the Vax 3600 costs about $235,000, which translates to price performance of $38,000 per transaction per second." `[ps=0]`
- [OBS-016] "a four-processor VAX8974 delivers 104 transactions per second in a flat file application." `[ps=0]`
- [OBS-017] "There's an $8.7 million IBM 3090 doing 38 transactions per second in a debit credit environment." `[ps=0]`
- [OBS-019] $1,500 K$/TPS. Image: Chart 3 bar read. `[ps=0]`
- [OBS-020] $1,000 K$/TPS. Image: Chart 3 bar read. `[ps=0]`
- [OBS-021] $1,800 K$/TPS. Image: Chart 3 blue bar (Tandem); same K$/TPS as DEC VAX 8830 but at lower absolute TPS. `[ps=0]`
- [OBS-022] $700 K$/TPS. Lowest K$/TPS on the chart — best price/performance result shown. Image: rightmost green bar, Chart 3. `[ps=0]`
- [OBS-023] $50K. Image: Chart 4 green bar. `[ps=0]`
- [OBS-024] "On average, the cost of a Tandem system doing the same TP job is double the cost of a Digital system." `[ps=0]`
- [OBS-025] "The cost of an IBM system doing the same job is triple the cost of a Digital system." `[ps=0]`
