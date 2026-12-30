---
title: "U.S. Insurance Industry Overview"
slug: "study-199x-us-insurance-industry-overview-saga-6ce857"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "199x-us-insurance-industry-overview-saga-6ce857"
author: "Peter S. Kastner (Chief Research Officer, Aberdeen Group)"
date: "1998"
pub_year: 1998
type: "market-study"
subject_domain: "insurance-IT"
methodology: "industry-analysis, market-segmentation, expert-opinion"
source_file: "SAGNAI-1.pptx"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 3.41
prescience_obs_count: 40
---

# U.S. Insurance Industry Overview


## Overall prescience

- **Overall verdict:** medium, average 3.41 of 5 on 16 scored claims, scored against searched sources

> This presentation profiles the late-1990s U.S. insurance industry for Software AG's North American middleware business, combining market sizing, business drivers, industry trends, and an insurance claims architecture example. It argues that insurance offers a large but demanding opportunity for SAGA SOM because insurers face disintermediation, e-commerce, Y2K, and data-management pressures while remaining skeptical of immature middleware and new suppliers. Prepared circa 1998, the deck also proposes partner categories spanning insurance ISVs and integrators.


_Published 1998, author **Peter S. Kastner (Chief Research Officer, Aberdeen Group)**, type **market-study**._


## Summary

The 1998 study by Peter S. Kastner profiles the U.S. insurance industry to identify opportunities for Software AG’s middleware business, highlighting pressures from disintermediation, e-commerce, Y2K, and data management [Abstract]. The analysis characterizes the sector as a major software market with significant vendor attention from companies like IBM, HP, Sun, SAP, and Microsoft, alongside a large identifiable prospect base [OBS-026]. However, insurers are described as skeptical of immature middleware and new suppliers, often restricting themselves to a small set of strategic vendors and questioning whether new entrants can compete with established players like IBM and Microsoft [OBS-037] [OBS-038].

Key findings indicate that traditional multi-tier selling and service schemes remain standard, while state and federal regulations create costly barriers to entry [OBS-006] [OBS-005]. Technologically, mainframes remain the tradition for OLTP and batch workloads, though agency systems are shifting toward Windows NT and local offices require client-server systems for speed [OBS-012] [OBS-013] [OBS-017]. The industry norm involves multi-tier, geographically distributed systems that demand large data stores for underwriting, actuarial, claims, and regulatory purposes, making data warehousing a fast-growing capability [OBS-014] [OBS-015]. Despite this, adoption of complex platforms like ORDBMS is slow, and imaging adoption has been hindered by cost, although cheaper digital equipment is improving economics [OBS-018] [OBS-019].

The study forecasts that electronic commerce will proliferate across supplier-to-consumer, business-to-business, and supplier-to-intermediary channels [OBS-011]. It further predicts that an electronic insurance supply chain is inevitable, albeit gradual, and that software linking insurers, agencies, and reinsurers will hold high value [OBS-027]. Additionally, the material states that insurers will reject the notion that middleware can be plug-and-play with legacy applications [OBS-035].

Regarding specific operational models, the study outlines a claims architecture where casualty claims are resolved in a walk-up fashion across 500 local offices, with any office capable of supporting and updating a claim [OBS-021]. This system requires each office to maintain a complete active claims copy, with transactions pulled to an enterprise superserver database of record and pushed back to offices, while also being transformed into a data warehouse [OBS-024]. The platform must be capable of absorbing 15%-20% annual business-volume growth, exceeding the capacity of traditional SMP and many clusters [OBS-025].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-010] Managed care will face more regulation, nationalization is unlikely, and insurers should expect rapid systems change `[ps=5]`
- [OBS-028] Insurers understand RAS, scalability, interoperability, and security, and they face difficult data-management and process-complexity problems `[ps=5]`
- [OBS-004] Customer service is both a major cost-savings target and a differentiation tool `[ps=4]`
- [OBS-011] Electronic commerce will proliferate across supplier-to-consumer, business-to-business, and supplier-to-intermediary channels `[ps=4]`
- [OBS-015] Insurance demands large underwriting, actuarial, claims, and regulatory data stores, making data warehousing a natural fast-growing capability `[ps=4]`
- [OBS-016] Large transaction volumes favor mature software `[ps=4]`
- [OBS-027] An electronic insurance supply chain is inevitable but gradual, and software linking insurers, agencies, and reinsurers should be high value `[ps=4]`
- [OBS-025] The target workload exceeds traditional SMP and many clusters, and the platform must absorb 15%-20% annual business-volume growth `[ps=3.5]`
- [OBS-035] Insurers will reject the idea that SOM can be plug-and-play with legacy applications `[ps=3.5]`
- [OBS-003] Competition, weak actuarial bets, and product commoditization are eroding profitability `[ps=3]`
- [OBS-009] Year 2000 remediation creates supply-chain opportunities because agencies may fail even if headquarters is safe `[ps=3]`
- [OBS-019] Imaging adoption has been slow because of cost, but cheaper digital cameras and printers are improving the economics `[ps=3]`
- [OBS-026] Insurance is a major software market with strong vendor attention from IBM, HP, Sun, SAP, and Microsoft plus a large identifiable U.S. prospect base `[ps=3]`
- [OBS-031] SOM would have to fight SQL Server and DCOM head-on `[ps=3]`
- [OBS-007] Insurance distribution is moving toward banks and internet-based low-cost channels `[ps=1.5]`
- [OBS-008] Citibank/Travelers merger is evidence that convergence is structural, not an aberration `[ps=1]`
- [OBS-001] $260B `[ps=0]`
- [OBS-002] $330B `[ps=0]`
- [OBS-017] Local offices need client-server systems for speed and may keep a local database `[ps=0]`
- [OBS-018] Complex-data platforms such as ORDBMS are slow to take off in insurance `[ps=0]`
- [OBS-021] Casualty claims should be resolved in walk-up fashion across 500 local offices, with any office able to support and update a claim `[ps=0]`
- [OBS-022] 3-tier claims architecture targets 8,000 users across 500 offices and headquarters `[ps=0]`
- [OBS-023] Headquarters server is expected to support 3,500 HQ users plus systems management and batch `[ps=0]`
- [OBS-030] SAG lacks new mainframe database managers, weakening its fit against incumbent data-management choices `[ps=0]`
- [OBS-033] Standards-based middleware remains immature and requires ISV support to succeed in insurance `[ps=0]`
