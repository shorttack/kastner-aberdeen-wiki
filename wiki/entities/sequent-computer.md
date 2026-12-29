---
title: "Sequent Computer Systems, Inc."
slug: "sequent-computer"
page_type: "entity"
tags: ["type/entity", "entity-type/company"]
tier: 1
source_csv: "_master_entities.csv"
entity_id: "sequent-computer"
entity_type: "company"
sector: "enterprise-computing"
status: "dissolved"
successor: "IBM (acquired 1999 for $810M)"
years_active: "1983-1999"
occurrence_count: 27
prescience_max: 5.0
prescience_mean: 4.02
prescience_obs_count: 62
---

# Sequent Computer Systems, Inc.

> |T3plus Networking, Inc.|Robbins, Charlie|Profile|| |Mar-93|Sequent Computer Systems, Inc.|Kernochan, Wayne|Profile|| |Mar-93|Oracle Cooperative
>
> [merged from sequent] Claimed NT scaling to 28 processors; used NUMA architecture for SMP extensions; acquired by IBM 1999
>
> [merged from sequent-computer-systems] Referenced as the provider of the NT base platform. HP's NT HA story depended on improving upon Microsoft's base platform.


## Summary

Sequent Computer Systems, Inc. operated in the enterprise computing sector from 1983 until its dissolution in 1999. The company reported $354 million in revenue for fiscal 1993 ([[study-sequent-592620|OBS-002]]) and saw its Intel/Unix revenue reach $540 million in 1995, representing a 20% growth rate ([[study-aberdeen-1996-risc-unix-market|OBS-048]])([[study-aberdeen-1996-risc-unix-market|OBS-049]]). By 1994, however, the company’s long-term financial viability was assessed as at risk due to financial losses and sub-$500 million revenue, which made independent survival uncertain ([[study-sequent-592620|OBS-014]]). This assessment was later confirmed when Sequent was acquired by IBM in July 1999 for approximately $810 million, an outcome attributed to the company's inability to sustain itself independently ([[study-sequent-592620|OBS-015]])([[study-server-deal-turns-rivals-into-allies-seq-bdc3af|OBS-007]]).

Technologically, Sequent was recognized for its symmetric multiprocessing (SMP) scalability, offering best-in-class parallelism up to 30 processors ([[study-sequent-592620|OBS-009]]). In 1996, the company demonstrated scaling Windows NT to 28 processors and sold 14-processor NT/SMP systems ([[study-aberdeen-1996-debunking-ntsmp-scalability-myth|OBS-008]])([[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth|OBS-026]]). Its NUMA-Q platform was positioned to handle complex commercial computing problems, including online transaction processing, decision support systems, and messaging ([[study-1996-sequent-38f0b1|OBS-008]]). The NUMA technology extended SMP capabilities with clustering and massively parallel processing features, allowing scaling beyond traditional SMP limits without requiring application changes ([[study-aberdeen-1996-computer-telephony-integration|OBS-008]]). Sequent also leveraged Intel’s competitive microprocessors and SMP building blocks as part of its platform strategy ([[study-1996-sequent-38f0b1|OBS-032]]).

In the mid-1990s, Sequent pursued a competitive strategy centered on Fusion technology, which combined SMP, MPP, and commodity servers with experience-driven solutions and best-of-breed RDBMS packaging ([[study-sequent-s-numa-q-2000-solutions-77a77c|OBS-009]]). The company aimed to protect technology investments by offering clear least-cost migration paths for scaling ([[study-sequent-s-numa-q-2000-solutions-77a77c|OBS-022]]). Sequent’s Symmetry SE70 was positioned as a viable enterprise platform for SAP R/3 workloads, competing against vendors such as HP, Sun, and IBM ([[study-sequent-sap-sequen~1-7f70e4|OBS-014]]). Despite having certified SD benchmarks and an SAP NT Competence Center, the company faced challenges in maintaining market dominance, with analysts noting that ecosystem gravity often outweighed point-technical superiority ([[study-2026-kastner-sap-r3-hana-longitudinal|OBS-006]]).

Sequent’s market position evolved from being an early price-performance leader in TPC-A benchmarks in 1991 to being overtaken by DEC, HP, and IBM by 1992 ([[study-1992-tpc-benchmarks-vp-ed0e0d|OBS-027]]). The company’s primary sales range was identified as $100,000 to $150,000 in 1991 ([[study-1991-encore-and-metadata-47f414|OBS-021]]). By 1997, analysts flagged that Sequent needed to broaden its product line to avoid being consumed by the commodity market, a warning that was validated by its subsequent acquisition ([[study-server-deal-turns-rivals-into-allies-seq-bdc3af|OBS-007]]). Although Sequent’s SMP technology was technically sound, the company was acquired before achieving enterprise dominance, leading to the discontinuation of the NUMA-Q product line and the collapse of its product roadmap ([[study-sequent-s-numa-q-2000-solutions-77a77c|OBS-018]])([[study-sequent-sap-sequen~1-7f70e4|OBS-015]]). The acquisition integrated Sequent’s NUMA technology into IBM’s x-series servers ([[study-1996-sequent-38f0b1|OBS-026]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Engineering elegance delivering scalability with minimal overhead and no application software changes `[ps=5]` — [[study-1996-sequent-38f0b1]]
- Builds on Intel's highly competitive, highly economical microprocessors and SMP building-blocks `[ps=5]` — [[study-1996-sequent-38f0b1]]
- Certifiable top-of-tier engineering is necessary but not sufficient for market survival: Sequent had the certified SD benchmark and the SAP NT Competence Center and still got absorbed by IBM — ecosystem gravity beat point-technical superiority. `[ps=5]` — [[study-2026-kastner-sap-r3-hana-longitudinal]]
- Sequent solutions worth a close look for enterprise IS buyers; data-center-ready; technology investment protection validated `[ps=5]` — [[study-sequent-s-numa-q-2000-solutions-77a77c]]
- Server architecture must offer clear least-cost migration path for scaling `[ps=5]` — [[study-sequent-s-numa-q-2000-solutions-77a77c]]
- Sequent must continue delivering TPC benchmark proof points against competitors `[ps=5]` — [[study-sequent-s-numa-q-2000-solutions-77a77c]]
- The deal makes sense for both vendors and customers. It lets Sequent leverage R&D, while NCR gains channel opportunities for its products. `[ps=5]` — [[study-server-deal-turns-rivals-into-allies-seq-bdc3af]]
- As people move to Baan, Oracle, and SAP applications, there is a clear separation of tasks between the database and the application, causing increasing demand for NT servers around our own high-end servers. `[ps=5]` — [[study-server-deal-turns-rivals-into-allies-seq-bdc3af]]
- Good to 4 processors; fair to 8; few do more than 10 well; Sequent does very well `[ps=4]` — [[study-1996-sequent-38f0b1]]
- Aimed at world's toughest commercial computing problems: OLTP, complex DSS, and messaging `[ps=4]` — [[study-1996-sequent-38f0b1]]
- NUMA-Q will extend Intel-standard to well beyond even traditional mainframes while preserving software investments `[ps=4]` — [[study-1996-sequent-38f0b1]]
- Positioning NT on Intel for early adopters while maintaining UNIX leadership `[ps=4]` — [[study-sequent-592620]]
- At risk — financial losses and sub-$500M revenue make survival uncertain `[ps=4]` — [[study-sequent-592620]]
- Sequent will continue to differentiate and deliver large-scale user value over next few years `[ps=4]` — [[study-sequent-s-numa-q-2000-solutions-77a77c]]
- Supplier must have clear roadmap to leverage technology advantages in future `[ps=4]` — [[study-sequent-s-numa-q-2000-solutions-77a77c]]
- Not confirmed — Sequent SMP was technically sound but company acquired by IBM 1999 for $810M before achieving enterprise dominance `[ps=4]` — [[study-sequent-sap-sequen~1-7f70e4]]
- There is no downside for Sequent customers because the NCR boxes do tough work in tough places. It is also an indication that Sequent is serious about a broad line of products and is not cutting corners for an increasingly commodity marketplace. `[ps=3.5]` — [[study-server-deal-turns-rivals-into-allies-seq-bdc3af]]
- Will be a benchmark for high-end commercial computing leadership into the 21st century `[ps=3]` — [[study-1996-sequent-38f0b1]]
- Right about the arc even when recommending a box history would obsolete: Aberdeen called R/3's dominance in 1993 and never walked it back, and correctly named HP as the platform that would win the 1990s Unix tier. `[ps=3]` — [[study-2026-kastner-sap-r3-hana-longitudinal]]
- The archive correctly certified Sequent as the top of tier 3 but didn't reckon with how quickly SMP engineering credibility could evaporate into an $810M IBM acquisition before achieving enterprise dominance. `[ps=3]` — [[study-2026-kastner-sap-r3-hana-longitudinal]]
