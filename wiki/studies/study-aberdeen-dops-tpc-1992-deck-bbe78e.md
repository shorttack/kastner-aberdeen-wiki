---
title: "Aberdeen Group — DOPS and TPC-A/TPC-B benchmark results (1992 deck)"
slug: "study-aberdeen-dops-tpc-1992-deck-bbe78e"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-dops-tpc-1992-deck-bbe78e"
author: "Peter S. Kastner (Aberdeen Group)"
date: "1992-02-01"
pub_year: 1992
type: "market-study"
subject_domain: "transaction-processing-benchmarks-distributed-computing"
methodology: "benchmark-analysis, market-tracking, competitive-profiling"
source_file: "1992-DOPS-TPC-3.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 3.8
prescience_obs_count: 17
---

# Aberdeen Group — DOPS and TPC-A/TPC-B benchmark results (1992 deck)


## Overall prescience

- **Overall verdict:** medium, average 3.80 of 5 on 5 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.71 over 17 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.65 over 17 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group slide deck from February 1992 (dated '2/92' in footer) presenting TPC-A and TPC-B benchmark results and introducing Aberdeen's DOPS (Distributed Online Processing Systems) framework. Highlights an 85% price decline for equivalent transaction-processing capacity from the DEC VAX 8830 (1988 best-performance, $1,800K 5-year cost for 27 tps) to the VAX 3100-80 (1992 entry-level, $280K). Compares TPC-A at 40 tps-A across Bull DPX/2, DEC VAX 4000-300, HP 9000 957LX, IBM AS/400 D70, and IBM RS/6000 530H (costs $450K-$920K). TPC-B results at 39.7-46 tps-B across Compaq 486/50L, DECsystem 5500, HP 9000 807S, Data General AViiON 4600, MIPS 3330, RS/6000 320H, and Sun SPARC Server 2 (cluster ~$100K). Introduces the DOPS environment (multiple databases, networks, hetero-geneous hardware, mixed OLTP/OLDS) with performance issues including 'Production/Snapshot/Test/Runamuck' database categories.


_Published 1992, author **Peter S. Kastner (Aberdeen Group)**, type **market-study**._


## Summary

The 1992 Aberdeen Group study, authored by Peter S. Kastner, examined transaction-processing benchmarks and introduced the Distributed Online Processing Systems (DOPS) framework [OBS-001]. The research focused on comparing TPC-A and TPC-B benchmark results across various hardware platforms to illustrate the evolving landscape of distributed computing [OBS-016]. A central theme was the definition of DOPS environments, characterized by five specific properties: end-to-end response time, multiple databases, multiple networks, heterogeneous hardware, and mixed OLTP and OLDS workloads [OBS-001].

Key findings highlighted a dramatic 85% price decline for equivalent transaction-processing capacity over a 3.5-year period, comparing the 1988 DEC VAX 8830 at $1,800K to the 1992 VAX 3100-80 at $280K for 27 tps [OBS-002]. In the TPC-A comparisons at 40 tps-A, the Bull DPX/2 offered the lowest five-year lifecycle cost at approximately $450K, while the IBM AS/400 D70 was the most expensive at roughly $920K [OBS-003][OBS-004]. Other systems in this category included the IBM RS/6000 530H and DEC VAX 4000-300, both at approximately $620K, and the HP 9000 957LX at approximately $680K for 49 tps [OBS-005][OBS-006][OBS-007].

For TPC-B results, which ranged from 39.7 to 46 tps-B, costs were significantly lower, with most systems clustering around $100K to $110K [OBS-008]. The Compaq 486/50L and MIPS 3330 were priced at approximately $110K, while the HP 9000 807S, IBM RS/6000 320H, Data General AViiON 4600, and Sun SPARC Server 2 ranged between $102K and $107K [OBS-008][OBS-010][OBS-011][OBS-012][OBS-013][OBS-014]. The DECsystem 5500 was noted as an outlier with a higher cost of approximately $160K [OBS-009].

The study identified specific performance issues inherent to the DOPS environment, such as managing mixed OLTP and Online Decision Support workloads and handling different database categories including production, snapshot, test, and runamuck [OBS-015][OBS-017]. It concluded that distributed heterogeneous environments required new multi-dimensional metrics that went beyond the capabilities of single-system TPC benchmarks [OBS-016].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] End-to-End Response Time; Multiple Databases; Multiple Networks; Heterogeneous Hardware; Mixed OLTP & OLDS `[ps=4]`
- [OBS-002] VAX 8830 (1988 best) $1,800K vs VAX 3100-80 (1992 entry) $280K — 85% decline in 3.5 years for 27 tps with relational database (TPC-A-like) `[ps=4]`
- [OBS-016] Distributed heterogeneous environments require new multi-dimensional metrics beyond single-system TPC benchmarks `[ps=4]`
- [OBS-017] DOPS must handle mixed OLTP and Online Decision Support workloads — precursor to HTAP (Hybrid Transactional/Analytical Processing) `[ps=4]`
- [OBS-015] Transactions vs Queries; Production/Snapshot/Test/Runamuck DBs; What does the client do? What does the front end do? No textbook answers `[ps=3]`
- [OBS-003] Bull DPX/2 at ~$450K 5-year lifecycle cost — lowest in comparison `[ps=0]`
- [OBS-004] IBM AS/400 D70 ~$920K 5-year cost for 40 tps-A — highest in the set `[ps=0]`
- [OBS-005] IBM RS/6000 530H ~$620K 5-year cost for 40 tps-A `[ps=0]`
- [OBS-006] HP 9000 957LX ~$680K 5-year cost (49 tps, starred) `[ps=0]`
- [OBS-007] DEC VAX 4000-300 ~$620K 5-year cost for 40 tps-A `[ps=0]`
- [OBS-008] Compaq 486/50L: ~$110K 5-year cost at 39.7-46 tps-B `[ps=0]`
- [OBS-009] DECsystem 5500: ~$160K — outlier high-cost `[ps=0]`
- [OBS-010] HP 9000 807S: ~$105K at 39.7-46 tps-B `[ps=0]`
- [OBS-011] Data General AViiON 4600: ~$102K at 39.7-46 tps-B `[ps=0]`
- [OBS-012] MIPS 3330: ~$110K at 39.7-46 tps-B `[ps=0]`
- [OBS-013] IBM RS/6000 320H: ~$107K at 39.7-46 tps-B `[ps=0]`
- [OBS-014] Sun SPARC Server 2: ~$102K at 39.7-46 tps-B `[ps=0]`
