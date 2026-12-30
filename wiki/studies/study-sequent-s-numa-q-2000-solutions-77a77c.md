---
title: "Sequent's NUMA-Q 2000 Solutions: Reliability Availability Scalability Plus Technology Investment Protection"
slug: "study-sequent-s-numa-q-2000-solutions-77a77c"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "sequent-s-numa-q-2000-solutions-77a77c"
author: "Aberdeen Group"
date: "1997-04-30"
pub_year: 1997
type: "market-study"
subject_domain: "enterprise-server-architectures"
methodology: "industry-analysis, competitive-profiling, benchmarking"
source_file: "1997 Sequent_s NUMA-Q 2000 Solutions pvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "low"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 4.29
prescience_obs_count: 23
---

# Sequent's NUMA-Q 2000 Solutions: Reliability Availability Scalability Plus Technology Investment Protection


## Overall prescience

- **Overall verdict:** high, average 4.29 of 5 on 7 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.70 over 23 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.35 over 23 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates Sequent Computer Systems' NUMA-Q 2000 server architecture, a fusion of SMP/MPP technologies using Intel Pentium Pro quads and the IQ-Link interconnect scalable to 252 processors. The study positions NUMA-Q 2000 as the technology leader for mission-critical OLTP and data warehousing requiring data-center-class scalability, reporting order-of-magnitude performance improvements over prior Symmetry systems and capacity for 10,000 concurrent user sessions. Aberdeen recommends Sequent for enterprise IS buyers seeking technology investment protection through proven scalability, predicts all hardware suppliers will adopt fusion technology within 2-5 years, and notes Sequent must continue delivering TPC benchmark proof points against competitors including Digital, HP, IBM, NCR, Tandem, Sun, and Data General.


_Published 1997, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study evaluated Sequent Computer Systems' NUMA-Q 2000 server architecture, which combined SMP and MPP technologies using Intel Pentium Pro quads and the IQ-Link interconnect [Abstract]. The analysis positioned the system as a leader for mission-critical OLTP and data warehousing, highlighting its scalability up to 252 processors and capacity for 10,000 concurrent user sessions [Abstract]. Key performance metrics included an order-of-magnitude improvement over prior Symmetry systems, 100 terabytes of storage capacity, and backup throughput of up to 500 GB per hour [OBS-001] [OBS-002] [OBS-003] [OBS-004].

The study identified specific market drivers, noting that mission-critical systems required 99.99% availability and that large-scale data warehouse applications were growing at rates exceeding three times per year [OBS-007] [OBS-008]. It also observed that hundreds of Fortune-1000 databases had exceeded 100GB, with growth rates of 6-7x every 18 months, and cited Mervyn's production data warehouse as approaching 10 terabytes [OBS-005] [OBS-006]. Sequent’s competitive strategy relied on fusion technology, experience-driven solutions, and best-of-breed RDBMS packaging, distinguishing it from competitors like IBM, Sun, Digital, HP, and Data General who employed various MPP or SMP approaches [OBS-009] [OBS-010] [OBS-011] [OBS-013] [OBS-014].

Aberdeen forecasted that all hardware suppliers would adopt fusion technology within two to five years and predicted that Sequent would continue to differentiate itself and deliver large-scale user value over the next few years [OBS-015] [OBS-017]. The material states that these forecasts regarding industry adoption turned out to be accurate, as IBM, HP, and Sun adopted NUMA-like architectures within the predicted timeframe, with IBM’s x440 in 2002 utilizing ccNUMA technology derived from the Sequent acquisition [OBS-016].

Regarding Sequent’s specific trajectory, the study recommended the company for enterprise buyers seeking technology investment protection through proven scalability and clear migration paths [Abstract, OBS-019, OBS-022]. However, the material notes that Sequent was acquired by IBM for $810 million in July 1999, after which the product roadmap collapsed and the NUMA-Q line was discontinued [OBS-018]. The study emphasized that Sequent needed to continue delivering TPC benchmark proof points to maintain its competitive position against rivals [OBS-023].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-019] Sequent solutions worth a close look for enterprise IS buyers; data-center-ready; technology investment protection validated `[ps=5]`
- [OBS-022] Server architecture must offer clear least-cost migration path for scaling `[ps=5]`
- [OBS-023] Sequent must continue delivering TPC benchmark proof points against competitors `[ps=5]`
- [OBS-005] >1 terabyte in production; approaching 10 terabytes next year `[ps=4]`
- [OBS-017] Sequent will continue to differentiate and deliver large-scale user value over next few years `[ps=4]`
- [OBS-021] Supplier must have clear roadmap to leverage technology advantages in future `[ps=4]`
- [OBS-008] Large-scale DSS applications growing at rates exceeding 3x per year; expanding into terabyte range `[ps=3]`
- [OBS-001] 252 processors (63 quads) demonstrated in-lab; 32 GB/s bus bandwidth; 16 GB/s I/O bandwidth; 64 GB RAM; 100 terabytes storage `[ps=0]`
- [OBS-002] Up to order-of-magnitude (10x) performance increase over previous high-end Symmetry systems `[ps=0]`
- [OBS-003] Simulation of up to 10,000 user login sessions at 35% CPU utilization `[ps=0]`
- [OBS-004] Up to 500 GB per hour backup performance `[ps=0]`
- [OBS-007] 99.99% availability required for mission-critical systems (less than 1 hour downtime/year) `[ps=0]`
- [OBS-011] EPS31 connects up to 16 T600 servers via fiber channel switch; not quad-based `[ps=0]`
- [OBS-014] cc-NUMA approach with Intel quads; focus on workstation-to-midrange buyers `[ps=0]`
- [OBS-015] All hardware suppliers will move towards fusion technology within the next 2 to 5 years `[ps=0]`
- [OBS-020] Supplier must have proven record in high-performance open-systems technology `[ps=0]`
- [OBS-006] Hundreds of databases 100GB+ implemented; growing 6-7x every 18 months `[ps=-1]`
- [OBS-009] Fusion technology: SMP + MPP + commodity servers; experience-driven solutions; best-of-breed RDBMS packaging `[ps=-1]`
- [OBS-010] TruClusters: new clustering + MPP technology on AlphaServer; not quad-based `[ps=-1]`
- [OBS-012] RS/6000 SP emphasizes MPP; recently ported major RDBMSs; then later acquired Sequent itself `[ps=-1]`
- [OBS-013] Ultra Enterprise x000: big-bus SMP scaling; scale-up via larger shared bus `[ps=-1]`
- [OBS-016] IBM/HP/Sun adopted NUMA-like architectures within 2-5 years as predicted; IBM x440 (2002) used ccNUMA derived from Sequent acquisition `[ps=-1]`
- [OBS-018] Sequent acquired by IBM for $810M in July 1999; product roadmap collapsed before acquisition; NUMA-Q discontinued `[ps=-1]`
