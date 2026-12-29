---
title: "TPC (Transaction Processing Performance Council) Benchmarks"
slug: "tpc-benchmark"
page_type: "technology"
tags: ["type/technology", "category/benchmark", "era/1988-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "tpc-benchmark"
category: "benchmark"
vendor: "Transaction Processing Performance Council (TPC)"
era: "1988-present"
lifecycle_at_study: "emerging standard"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'TPC (Transaction Processing Performance Council) benchmarks (TPC-C, TPC-H, TPC-DS, TPC-E) are actively maintained and used by database vendors for performance comparison.', 'source': 'https://www.tpc.org/information/benchmarks5.asp'}"
occurrence_count: 22
prescience_max: 5.0
prescience_mean: 4.24
prescience_obs_count: 63
---

# TPC (Transaction Processing Performance Council) Benchmarks

> TPC and other industry benchmarks cited as demonstrating that Itanium 2 absolute performance and scalability has met or surpassed virtually all commercial application workload requirements.
>
> [merged from tech-tpc] TPC-A (1989), TPC-B (1990), TPC-C (1992), TPC-H, TPC-DS, TPC-E. Kastner was co-founder and early auditor.
>
> [merged from tpc] ARG-10 named-numbers-and-dates exemplar


## Summary

The Transaction Processing Performance Council (TPC) was founded in 1988 as an independent, supplier-sponsored body for benchmarking standards, with assistance from an Aberdeen principal ([[study-tpcbench92-139998|OBS-001]]). The initiative gained momentum after a strategic leak to MIS Week in August 1988 revealed Digital Equipment Corporation’s (DEC) commitment to the standard ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-038]]). This disclosure created a binary choice for other serious online transaction processing (OLTP) vendors: join the standard or explain to customers why they refused to compete on a level playing field, leading to a rapid influx of membership ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-071]]). This approach addressed years of industry paralysis caused by hesitation to adopt independent, audited benchmarks advocated by analysts like Omri Serlin ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-036]]).

The TPC published its first standard, TPC-A, in 1989, which included the first audited results ([[study-volume-1-appendix-career-timeline|OBS-060]]). By 1990, the TPC-B standard was published ([[study-volume-1-appendix-career-timeline|OBS-061]]). However, TPC-B faced criticism for lacking terminal connectivity to applications that users wanted measured, and many market-leading computers were absent from its lists ([[study-tpc2-92-c2a45c|OBS-007]]). In 1992, the TPC-C benchmark, described as the definitive online transaction processing (OLTP) benchmark for order-entry, was published ([[study-volume-1-appendix-career-timeline|OBS-062]]). At that time, the suite also included TPC-A and the forthcoming TPC-C (WIC) ([[study-tpcbench92-139998|OBS-002]]).

These benchmarks became the de facto industry standard for measuring commercial performance and price-performance ([[study-1992-tpc-benchmarks-vp-ed0e0d|OBS-001]]). Between 1992 and 2002, TPC results served as the single most persuasive data point in enterprise relational database management system (RDBMS) competitive sales ([[study-2026-kastner-oracle-longitudinal|OBS-020]]). The requirement for audited results acted as a forcing function that improved products, compelling vendors to build databases that were genuinely fast rather than merely demonstrating well ([[study-2026-kastner-database-decade-rdbms|OBS-003]]). This competition benefited buyers by driving better price and performance, with TPC-A price-performance reaching well under $10,000 per TPS-A by 1992 ([[study-tpcbench92-139998|OBS-018]]).

Adoption was characterized by intense, short-term competition, described as "king for a day" weekly jockeying for the best position, which meant information could quickly become out-of-date ([[study-tpcbench92-139998|OBS-005]]). Oracle and DEC achieved the first TPC-C world record in 1992, marking the beginning of multiple records for Oracle ([[study-2026-kastner-oracle-longitudinal|OBS-018]]). IBM was positioned in the top three to five for absolute commercial performance on TPC-C across all platform tiers in 1997 ([[study-2026-kastner-ibm-longitudinal|OBS-091]]). Buyers were advised to mandate TPC-A results in requests for proposals and use independent auditors for large acquisitions ([[study-1992-tpc-benchmarks-vp-ed0e0d|OBS-026]]).

The material notes that TPC benchmarks declined as the primary competitive currency after 2003, as cloud computing and total cost of ownership (TCO) metrics replaced raw throughput ([[study-2026-kastner-oracle-longitudinal|OBS-021]]). Despite this shift in competitive focus, the TPC continued to publish benchmarks, including TPC-H, TPC-DS, and TPC-E, across the industry as of 2026 ([[study-volume-1-appendix-career-timeline|OBS-067]]). The organization remains active, maintaining these standards for performance comparison by database vendors [lifecycle_current].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Under public review; expected approval summer 1992 `[ps=5]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Mandate TPC-A results in RFPs; use independent auditor for large acquisitions `[ps=5]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Oracle/DEC VAX achieved TPC-C world record 1992 — first of multiple Oracle TPC-C records `[ps=5]` — [[study-2026-kastner-oracle-longitudinal]]
- Primary vehicle for commercial system price and performance competition `[ps=5]` — [[study-tpcbench92-139998]]
- Buyers will benefit from supplier competition; competition breeds better price and performance `[ps=5]` — [[study-tpcbench92-139998]]
- 1990: TPC-B benchmark standard published. `[ps=5]` — [[study-volume-1-appendix-career-timeline]]
- 1992: TPC-C (order-entry) published; described as 'the definitive OLTP benchmark'. `[ps=5]` — [[study-volume-1-appendix-career-timeline]]
- TPC continues publishing benchmarks including TPC-H, TPC-DS, and TPC-E across the industry. `[ps=5]` — [[study-volume-1-appendix-career-timeline]]
- ~2.5K terminals-only at $250/terminal minimum cost `[ps=4]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Approaching $7.5K/TPS-A; expected slow near 6.5K by 1994 `[ps=4]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- The audited benchmark was a forcing function that improved the product itself: vendors who had to publish TPC numbers an auditor would sign had to build databases that were actually fast, not just ones that demoed well. `[ps=4]` — [[study-2026-kastner-database-decade-rdbms]]
- IBM positioned in top 3-5 absolute commercial performance on TPC-C across all platform tiers `[ps=4]` — [[study-2026-kastner-ibm-longitudinal]]
- TPC benchmarks declined as primary competitive currency after 2003 as cloud and TCO metrics replaced raw throughput `[ps=4]` — [[study-2026-kastner-oracle-longitudinal]]
- TPC-B lacks terminal connectivity to applications that users want measured; many market-leading computers missing from TPC-B list `[ps=4]` — [[study-tpc2-92-c2a45c]]
- King for a day: weekly jockeying for best position; beware of out-of-date information `[ps=4]` — [[study-tpcbench92-139998]]
- Kastner leaked Digital's TPC leadership position to MIS Week on August 8, 1988; once DEC's commitment was public, other vendors faced a binary choice: join or explain refusal to compete on a level field. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- Once DEC's TPC commitment was public (August 8, 1988 MIS Week), every other serious OLTP vendor faced binary choice — join the standard or explain to customers why they refused. 'The fence cleared quickly.' `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- Leak to MIS Week served a 'precise purpose': once DEC's commitment was public, every other serious OLTP vendor faced a binary choice — join the standard or explain refusal to customers. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- TPC results were the single most persuasive data point in enterprise RDBMS competitive sales 1992–2002 `[ps=3]` — [[study-2026-kastner-oracle-longitudinal]]
- TPC-A is valid p and p/p compare; enough results for valid sample; ask for results; write into RFPs; hire auditor; use latest results `[ps=3]` — [[study-tpcbench92-139998]]
