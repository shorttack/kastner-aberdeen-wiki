---
title: "MPP (Massively Parallel Processing)"
slug: "mpp"
page_type: "technology"
tags: ["type/technology", "category/hardware", "era/1985-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "mpp"
category: "hardware"
vendor: "Multiple (IBM RS/6000 SP, HP EPS, ICL Goldrush, Tandem, Cray)"
era: "1985-present"
lifecycle_at_study: "emerging"
lifecycle_current: "legacy-supported"
occurrence_count: 7
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 9
---

# MPP (Massively Parallel Processing)

> Key growth technology for high-end RISC/Unix; IBM SP was major 1995 growth driver; one of four 1996 product agenda items for all suppliers
>
> [merged from mpp-massively-parallel-processing] Snowflake; AWS Redshift; Teradata


## Summary

Aberdeen Group defined Massively Parallel Processing (MPP) in 1994 as a shared-nothing system comprising more than 100 nodes ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-007]]). The technology was characterized by linear scalability, where doubling the number of processors resulted in a doubling of transactions per minute throughput ([[study-tandem-himalayan-airport-commercial-tpc-c-0b1c60|OBS-005]]). Early hardware references included the NCR 3600, which was cited as a parallel hardware platform suitable for large relational database management system workloads ([[study-informix-competitive-update-kastner-rdbms-jungle-25604a|OBS-026]]).

The technology emerged in the mid-1990s with significant vendor involvement, including IBM, HP, ICL, Tandem, and Cray [Vendor]. In 1996, Aberdeen advised investing in the maturation of MPP platforms to support very large-scale enterprise deployments ([[study-aberdeen-1996-risc-unix-market|OBS-058]]). This agenda item was reiterated in the same year, emphasizing the strategic importance of these platforms for high-volume operations ([[study-aberdeen-1996-risc-unix-market|OBS-066]]).

Adoption during this period saw mixed results for specific vendors and architectures. Kendall Square Research was described as effectively dead by 1994 ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-025]]). Between 1996 and 1998, MPP platforms matured significantly, with IBM’s RS/6000 SP serving as the platform for Deep Blue’s 1997 chess victory ([[study-aberdeen-1996-risc-unix-market|OBS-074]]). However, proprietary MPP solutions were ultimately displaced by commodity Linux systems ([[study-aberdeen-1996-risc-unix-market|OBS-074]]). Concurrently, software-based alternatives such as Oracle RAC emerged, and other technologies like DEC TruCluster and Sequent NUMA-Q advanced ([[study-aberdeen-1996-risc-unix-market|OBS-074]]).

Aberdeen forecast in 1994 that massively parallel RDBMS systems would eclipse mainframes for large workloads ([[study-informix-competitive-update-kastner-rdbms-jungle-25604a|OBS-021]]). This prediction was later deferred in 2000 ([[study-informix-competitive-update-kastner-rdbms-jungle-25604a|OBS-022]]). Regarding market positioning, Aberdeen stated in 1997 that MPP would remain a side show to the symmetric multiprocessing (SMP) and cluster markets ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-008]]). This assessment was also deferred in a subsequent review ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-009]]).

By 2010, the architectural vision of Tandem was proven correct as in-database analytics became the dominant approach in modern MPP systems ([[study-1997-tandem-object-relational-data-mining-architecture-2d8139|OBS-013]]). This shift was exemplified by platforms such as Teradata, Greenplum, Vertica, Snowflake, and BigQuery ([[study-1997-tandem-object-relational-data-mining-architecture-2d8139|OBS-013]]). The technology is now considered legacy-supported, having evolved from its early hardware-centric origins to software-defined analytics environments [Lifecycle now].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Massively parallel RDBMS systems will eclipse mainframes for large workloads `[ps=4]` — [[study-informix-competitive-update-kastner-rdbms-jungle-25604a]]
- MPP will remain a side show to the SMP and cluster markets. `[ps=3]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- [DEFERRED] `[ps=0]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- Invest in maturing MPP for large-scale enterprise deployments `[ps=0]` — [[study-aberdeen-1996-risc-unix-market]]
- Aberdeen defines MPP as a shared-nothing system with more than 100 nodes. `[ps=-1]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- Kendall Square Research is effectively dead. `[ps=-1]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- In-database analytics became dominant approach in modern MPP systems (Teradata, Greenplum, Vertica, Snowflake, BigQuery); Tandem's architectural vision proven correct `[ps=-1]` — [[study-1997-tandem-object-relational-data-mining-architecture-2d8139]]
- Invest in maturing MPP platforms for very large-scale deployments `[ps=-1]` — [[study-aberdeen-1996-risc-unix-market]]
- MPP platforms matured significantly 1996-1998: IBM RS/6000 SP became IBM's Deep Blue platform (1997 chess victory); DEC TruCluster advanced; Oracle RAC emerged as software-based alternative to MPP hardware; Sequent NUMA-Q advanced. However proprietary MPP was ultimately displaced by commodity Linux clusters in 2000s. Prediction confirmed for 1996-1998 period. `[ps=-1]` — [[study-aberdeen-1996-risc-unix-market]]
- [DEFERRED] — [[study-informix-competitive-update-kastner-rdbms-jungle-25604a]]
- NCR 3600 cited as parallel hardware platform for large RDBMS workloads — [[study-informix-competitive-update-kastner-rdbms-jungle-25604a]]
- Doubling processors doubles TPM throughput — linear MPP scalability — [[study-tandem-himalayan-airport-commercial-tpc-c-0b1c60]]
