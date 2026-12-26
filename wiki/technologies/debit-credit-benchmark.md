---
title: "Debit-Credit benchmark (DC/ET1/TP1)"
slug: "debit-credit-benchmark"
page_type: "technology"
tags: ["type/technology", "category/performance-benchmark", "era/1985-1989"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "debit-credit-benchmark"
category: "performance-benchmark"
vendor: "Anon-et-al / Tandem / Datamation"
era: "1985-1989"
lifecycle_at_study: "industry-defacto-standard"
lifecycle_current: "superseded-by-TPC-A-and-TPC-C"
occurrence_count: 18
prescience_max: 5.0
prescience_mean: 4.19
prescience_obs_count: 35
---

# Debit-Credit benchmark (DC/ET1/TP1)

> Standard OLTP benchmark simulating bank account transaction processing; measures TPS with 100 virtual terminals per claimed TPS; called the 'four-minute mile' of enterprise computing.
>
> [merged from debit-credit] DEC's proprietary predecessor to TPC Benchmark A; used to validate analytical model; results published CMG 1989; model validated against multiple VAX configurations running DebitCredit
>
> [merged from t89-04] Aberdeen normalized DebitCredit across vendors; used to compare HP and AS/400 TPS performance.
>
> [merged from debitcredit-et1-tp1] Precursor to TPC-A; simple interactive transaction per second measure
>
> [merged from debitcredit-benchmark] 1985 Anon et al. Tandem TR 85.2 paper; predecessor to TPC-A
>
> [merged from et1-debit-credit] Datamation April 1985 anon-et-al; subject of FTSN-33 cross-vendor reporting
>
> [merged from t88-05] De facto OLTP benchmark; measures TPS at 95th percentile <1 second response time.
>
> [merged from tp1-et1-debit-credit] Industry-agreed transaction-processing benchmark; precursor to TPC-A (1989) and TPC-C (1992)


## Summary

The Debit-Credit benchmark, also known as TP1, ET1, or Gray, was defined as a simple interactive transaction processing application used to establish a transactions-per-second (TPS) throughput measure ([[study-tandem-tr-85-2-debitcredit-1985-ca207a|OBS-001]]). It was developed by a group of approximately two dozen individuals, including academics, vendors, and users, referred to as "Anon et al" ([[study-tandem-tr-85-2-debitcredit-1985-ca207a|OBS-008]]). A condensed version of the specification was published in Datamation on April 1, 1985 ([[study-tandem-tr-85-2-debitcredit-1985-ca207a|OBS-009]]). The benchmark consisted of 11 components and utilized a database scale of 2 million account records, 2,000 teller records, and 200 branch records, which represented one-fifth of the original anonymous specification ([[study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4|OBS-001]]) ([[study-ftsn-serlin-tandem-txp-et1-benchmarks-19-ea6530|OBS-006]]).

The benchmark specification required that 95% of transactions be completed in one second or less, a metric referred to as the 95th-percentile-1-second response time ([[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836|OBS-002]]) ([[study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4|OBS-002]]). Cost per transaction was calculated by dividing the five-year cost of hardware, software, and maintenance, excluding staff, by the number of transactions per second ([[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836|OBS-002]]). The specification also mandated fully qualified all-presentation services in the system under test ([[study-dec-primer-comparing-debit-credit-tests--c30cfa|OBS-001]]). By 1988, the Debit-Credit benchmark had evolved into a de facto industry standard for measuring online transaction processing (OLTP) performance, with TPS at the 95th percentile under one second serving as the key metric ([[study-1988-encore-oltp-market-tps-needs-deee45|OBS-019]]).

Adoption of the benchmark was driven by its status as the "four-minute mile" of enterprise computing, where every serious OLTP vendor became obsessed with achieving high scores ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-021]]). A single test score could define a vendor's competitive position for years ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-021]]). However, the benchmarking landscape suffered from "specsmanship," where vendors designed their own tests, optimized parameters, and published results that were unreproducible in real deployments ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-034]]). This led to a situation where every vendor won its own benchmark, leaving customers without a trustworthy basis for comparison ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-035]]). Consequently, TP1 and ET1 measurements were described as ambiguous and subject to intense controversy ([[study-informationweek-tolerant-debitcredit-198-4f3b26|OBS-004]]).

To address these inconsistencies, Aberdeen Group normalized Debit-Credit results across vendor-specific runs from HP and IBM to enable cross-vendor comparison ([[study-1989-vidmar-as400-hp3000-and-metadata-a32d04|OBS-019]]). The group recommended using "Style 3" for vendor comparisons and noted that IBM systems were benchmarked by Digital or third parties, while Tandem's numbers were based on data reported by them from their own runs ([[study-dec-primer-comparing-debit-credit-tests--c30cfa|OBS-002]]) ([[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836|OBS-003]]). Stratus reported a result of 1.0-1.1 TPS per CPU in 1985 ([[study-ftsn-serlin-tandem-txp-et1-benchmarks-19-ea6530|OBS-003]]). The ET-1 benchmark was considered approximately twice as easy as the TP-1 benchmark ([[study-stratus-et1-tp1-tandem-dossier-1986-26871a|OBS-003]]).

The archive highlights a distinction between measurement integrity and forecasting accuracy, noting that a 1988 forecast regarding Digital's transaction-processing future was wrong because the platform died within a decade, not because the measurements were dishonest ([[study-2026-kastner-database-decade-rdbms|OBS-008]]). The author of the archive scored this call low, agreeing it deserved to be ([[study-2026-kastner-database-decade-rdbms|OBS-012]]). The material emphasizes that it is better to be wrong about the future with an honest number than right by accident with a slogan ([[study-2026-kastner-database-decade-rdbms|OBS-008]]). Stating TPS without specifying percentile and time was likened to describing stereo equipment without frequency response ([[study-dec-notes-tp1-debit-credit-thread-1987-1-5815dc|OBS-008]]). The material also notes that MIPS and Whetstone metrics were inadequate for OLTP, particularly with multiprocessor systems, necessitating transaction benchmarks ([[study-stratus-et1-functional-spec-and-benchmar-0c3172|OBS-007]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Over-believed in Digital's transaction-processing future at the 1988 Blue Monday event; the archive scored that call low (mean 1.95 across 42 observations), and the author agrees it deserved to. `[ps=5]` — [[study-2026-kastner-database-decade-rdbms]]
- "95% of these transactions must be completed in one second or less. Cost per transaction is calculated by a formula which divides the five-year cost of hardware, software, and maintenance exclusive of staff by the number of transactions per second." `[ps=5]` — [[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836]]
- MIPS and Whetstone are inadequate for OLTP; with multiprocessor, MIPS changes as I/O processors are added; transaction benchmarks needed `[ps=5]` — [[study-stratus-et1-functional-spec-and-benchmar-0c3172]]
- Simple interactive transaction processing application used to define TPS throughput measure `[ps=5]` — [[study-tandem-tr-85-2-debitcredit-1985-ca207a]]
- By 1988 OLTP benchmark world had degenerated into 'specsmanship' — vendors designed their own tests, optimized every parameter, published results unreproducible in real deployments. `[ps=5]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- The Blue Monday forecast was wrong because the platform died within a decade, not because the measurements lied — a distinction treated as the spine of the whole career: better to be wrong about the future with an honest number than right by accident with a slogan. `[ps=4]` — [[study-2026-kastner-database-decade-rdbms]]
- 95th-percentile-1-second `[ps=4]` — [[study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4]]
- TP1=Debit-Credit=Gray `[ps=4]` — [[study-dec-notes-tp1-debit-credit-thread-1987-1-5815dc]]
- scope-for-artistic-interpretation `[ps=4]` — [[study-dec-notes-tp1-debit-credit-thread-1987-1-5815dc]]
- stating-TPS-without-percentile-and-time-is-like-stereo-without-frequency-response `[ps=4]` — [[study-dec-notes-tp1-debit-credit-thread-1987-1-5815dc]]
- "The best way to get valid performance measures is to use a widely recognized, easily understood, and easily duplicated benchmark in which time, cost, throughput, and recovery are clearly specified." `[ps=4]` — [[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836]]
- Serlin recommends users run their own benchmarks with transactions of the type they expect to use `[ps=4]` — [[study-informationweek-tolerant-debitcredit-198-4f3b26]]
- Called the 'four-minute mile' of enterprise computing; every serious OLTP vendor obsessed with it; single test score could define competitive position for years. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- A vendor could claim 500 TPS by selecting workloads that favored their architecture, excluding real-deployment overhead; every vendor won its own benchmark; customers had no trustworthy comparison basis. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- DebitCredit evolving as de facto standard for measuring OLTP performance; TPS at 95th percentile <1 second response `[ps=3]` — [[study-1988-encore-oltp-market-tps-needs-deee45]]
- TP1/ET1 measurements are 'at best ambiguous and always the subject of intense controversy' `[ps=3]` — [[study-informationweek-tolerant-debitcredit-198-4f3b26]]
- Aberdeen normalized DebitCredit results across HP's and IBM's vendor-specific benchmark runs to enable cross-vendor comparison `[ps=0]` — [[study-1989-vidmar-as400-hp3000-and-metadata-a32d04]]
- 11 `[ps=0]` — [[study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4]]
- DATAMATION-April-1985-Anon-et-al `[ps=0]` — [[study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4]]
- fully-qualified-all-presentation-services-in-SUT `[ps=0]` — [[study-dec-primer-comparing-debit-credit-tests--c30cfa]]
