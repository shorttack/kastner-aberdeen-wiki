---
title: "Building Distributed Systems with Midrange Servers"
slug: "study-nti-11-distributed-midrange-servers-1993-dedd19"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "nti-11-distributed-midrange-servers-1993-dedd19"
author: "Peter S. Kastner, John Logan, Thomas Willmott"
date: "1993-08-01"
pub_year: 1993
type: "market-study"
subject_domain: "distributed-computing-midrange"
methodology: "industry-analysis, technology-assessment, vendor-profiling"
source_file: "NTI 11 Distributed Midrange Servers 1993.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.64
prescience_obs_count: 30
---

# Building Distributed Systems with Midrange Servers


## Overall prescience

- **Overall verdict:** medium, average 3.64 of 5 on 14 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.52 over 29 usable obs (1 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.86 over 29 usable obs (1 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group presents a comprehensive guide for IS executives on building enterprise distributed systems using midrange servers, covering enterprise requirements, server characteristics, operating systems, and distributed architectures. The study advocates the three-tier-plus topology and demonstrates how midrange servers surpass mainframes in I/O bandwidth, processor performance, and cost, delivering 50% IS cost reductions on average. Aberdeen profiles leading hardware suppliers (HP, NCR, Unisys, Compaq, DEC) and RDBMS vendors (Oracle, Sybase, Informix, Ingres, Software AG) as the foundation for distributed production systems.


_Published 1993, author **Peter S. Kastner, John Logan, Thomas Willmott**, type **market-study**._


## Summary

The 1993 Aberdeen Group study examined the construction of enterprise distributed systems using midrange servers, offering guidance to IS executives on enterprise requirements, server characteristics, operating systems, and distributed architectures [Abstract]. The research advocated for a three-tier-plus topology, identifying it as the most successful distributed architecture, which consists of clients, distributed midrange servers, central production systems, and analytical components [OBS-016]. The study positioned this strategy as the best match between technology and enterprise production computing requirements [OBS-029].

Key findings indicated that midrange servers surpassed mainframes in I/O bandwidth, processor performance, and cost, delivering an average 50% reduction in IS costs for acquisition, maintenance, and support [Abstract]. Application development costs were found to be up to 80% less costly on these platforms [OBS-004]. Technologically, midrange servers exceeded the IBM ES/9000 in capability and reliability, offering 20-32 MB/sec channel I/O compared to the mainframe’s 9.5 MB/sec [OBS-001] [OBS-003]. Additionally, midrange servers provided greater functionality in security, data integrity, and availability than either mainframes or PC LANs [OBS-006].

The study forecasted that enterprises would implement client-server applications based on their RDBMS-of-choice rather than relying on any single manufacturer's midrange platform [OBS-017]. It predicted that advanced servers based on multiple microprocessor architectures would become the standard server platforms of the mid-to-late 1990s [OBS-025]. Furthermore, the authors anticipated that midrange servers would move from TCP/IP to OSF DCE within the next several years [OBS-008].

Regarding specific vendor and product trajectories, the study suggested that if IBM emulated the Unisys A-Series strategy, it could extend the useful life of its ES/9000 mainframes [OBS-019]. It also noted that Windows NT Server fell short of enterprise production requirements in 1993 but might change within two to three years [OBS-007]. The material lists the outcome of the OSF DCE adoption forecast as unverified [OBS-009].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-005] RDBMS is an integrable part of midrange server; provides speed of app dev, portability, customization, departmental customization `[ps=5]`
- [OBS-025] Advanced servers based upon multiple microprocessor architectures will become standard server platforms of mid-to-late 1990s `[ps=5]`
- [OBS-030] IS decision makers who evaluated midrange servers even 2 years ago need to reassess functionality advances of 1993 servers `[ps=5]`
- [OBS-010] Dominant revenue supplier of midrange servers for new enterprise applications `[ps=4]`
- [OBS-013] Pioneer; standards to which others aspire; but unable to win major new accounts until Alpha/OpenVMS stabilizes `[ps=4]`
- [OBS-016] Three-tier-plus (client + distributed midrange + central production + analytical) is most successful distributed architecture `[ps=4]`
- [OBS-017] Enterprises will implement client-server applications based on RDBMS-of-choice rather than any one manufacturer's midrange platform `[ps=4]`
- [OBS-024] Surround strategy: mainframe as data repository while new OLTP and decision support apps developed on midrange; preserves investment and retrains staff `[ps=4]`
- [OBS-006] Midrange servers provide greater functionality in security, data integrity, availability than either mainframes or PC LANs `[ps=3]`
- [OBS-007] Falls short of enterprise production requirements in 1993; may change within 2-3 years `[ps=3]`
- [OBS-008] Midrange servers will move from TCP/IP to OSF DCE within next several years `[ps=3]`
- [OBS-022] Three classes of midrange servers will be chief building blocks: datacenter application servers, gateway servers, distributed production servers `[ps=3]`
- [OBS-029] Distributed midrange server strategy is best match between technology and enterprise production computing requirements `[ps=3]`
- [OBS-001] Midrange servers exceed IBM ES/9000 in technological capability and systems reliability `[ps=1]`
- [OBS-003] Midrange: 20-32 MB/sec channel I/O; mainframe ESCOM: 9.5 MB/sec `[ps=0]`
- [OBS-009] [UNVERIFIED] `[ps=0]`
- [OBS-011] Market leader for multiuser Intel/Unix midrange servers `[ps=0]`
- [OBS-012] $280 million per year in midrange servers based on SCO Unix `[ps=0]`
- [OBS-018] [UNVERIFIED] `[ps=0]`
- [OBS-019] If IBM emulated Unisys A-Series strategy it could extend useful life of ES/9000 mainframes `[ps=0]`
- [OBS-023] [UNVERIFIED] `[ps=0]`
- [OBS-026] [UNVERIFIED] `[ps=0]`
- [OBS-002] 1 to 1,000 active concurrent users; economical from single-employee brokerage to large datacenter `[ps=-1]`
- [OBS-004] 50% average cost reduction in acquisition, maintenance, and support; application development up to 80% less costly `[ps=-1]`
- [OBS-014] New generation of transaction monitors for efficiently integrating OLTP apps, heterogeneous databases, and users `[ps=-1]`
