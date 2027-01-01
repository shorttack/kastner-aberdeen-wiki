---
title: "Sun’s Grid Computing Solutions Outdistance the Competition"
slug: "study-suns-grid-computing-solutions-outdistanc-6f6830"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "suns-grid-computing-solutions-outdistanc-6f6830"
author: "Aberdeen Group"
date: "2002-05-01"
pub_year: 2002
type: "white-paper"
subject_domain: "grid-computing"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/20050512080422/http://www.sun.com:80/software/gridware/sge_aberdeen.pdf"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 3.83
prescience_obs_count: 7
---

# Sun’s Grid Computing Solutions Outdistance the Competition


## Overall prescience

- **Overall verdict:** medium, average 3.83 of 5 on 6 scored claims, scored against searched sources

> The white paper compares Sun’s SGE and SGEEE with Platform Computing’s LSF, emphasizing product functionality, pricing, and suitability for cluster, enterprise, and global grids. It explains grid computing concepts and requirements, describes the products in detail, and concludes that SGEEE offers capabilities and cost advantages over LSF for more sophisticated grids.


_Published 2002, author **Aberdeen Group**, type **white-paper**._


## Summary

The Aberdeen Group study examined Sun’s Grid Engine (SGE) and Sun Grid Engine Enterprise Edition (SGEEE) in comparison to Platform Computing’s Load Sharing Facility (LSF), focusing on functionality, pricing, and suitability for cluster, enterprise, and global grids [OBS-001]. The analysis covered grid computing concepts, detailed product descriptions, and the competitive landscape, concluding that SGEEE offered superior capabilities and cost advantages for sophisticated grid environments [OBS-002].

Key findings indicated that while SGE and LSF provided comparable functionality for basic cluster grids, Sun leveraged the Grid Engine open source project to deliver superior functionality at a lower cost [OBS-001] [OBS-006]. SGEEE was judged to be the most comprehensive and cost-effective solution available at the time, capable of managing enterprise and global grid resources [OBS-002]. Specific advantages included SGEEE’s ability to allocate resources among projects and people rather than just jobs, support for negotiated weekly resource assignments, and a scheduling approach that improved utilization and throughput compared to LSF’s queue-based method [OBS-003] [OBS-004] [OBS-018]. Additionally, Sun integrated its grid solution into a single product, whereas Platform Computing relied on a base offering with complementary products [OBS-005].

Pricing analysis revealed that SGE was free, while SGEEE cost approximately $300 per CPU for large deployments, significantly less than LSF’s $995 per CPU for Unix systems [OBS-013] [OBS-015]. The study noted that grid computing was in the early adopter stage, primarily used in research, engineering, and science, with desktop utilization in many companies remaining at 20% or less [OBS-008] [OBS-009]. Sun had acquired Gridware in July 2000 and launched the open source Grid Engine project in June 2001, following the initial announcement of SGE in September 2000 [OBS-010] [OBS-011] [OBS-012].

The study forecasted that grid computing would become an important method for deploying commercial applications, including e-Business applications [OBS-007]. It also noted that manufacturers were working to complete the DRMAA API in 2002, which promised a write-once interface for application vendors to use any compliant resource management system [OBS-022] [OBS-023].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Aberdeen judges that SGE and LSF provide comparable functionality and basic resource management for cluster grids. `[ps=5]`
- [OBS-022] The DRMAA effort promises application vendors a write-once interface for using any DRMAA-compliant resource management system. `[ps=5]`
- [OBS-007] Aberdeen expects grid computing to become an important way to deploy commercial applications, including e-Business applications. `[ps=4]`
- [OBS-002] Aberdeen judges SGEEE to be the most comprehensive, cost-effective grid computing solution then on the market, able to manage resources for enterprise grids and aspects of global grids. `[ps=3]`
- [OBS-006] Aberdeen judges that Sun, by using the contributions of the Grid Engine open source project, can provide superior functionality at a lower cost. `[ps=3]`
- [OBS-016] Aberdeen judges that SGEEE costs less than LSF and contains functionality LSF does not provide. `[ps=3]`
- [OBS-018] Aberdeen judges that SGE’s scheduling approach improves resource utilization and throughput compared with LSF’s queue approach. `[ps=0]`
- [OBS-003] SGEEE’s policies allocate resources among projects and people, rather than only among jobs.
- [OBS-004] SGEEE’s policy module enables project teams to negotiate resource assignments that change from week to week.
- [OBS-005] Sun integrates the functionality for its grid solution in one product, while Platform Computing builds from a base offering and complementary products.
- [OBS-008] The document characterizes grids as being in the very early adopter stage, with primary use in research, engineering, science, EDA, and life sciences.
- [OBS-009] The document reports that desktop utilization in many companies is on the order of 20% or less.
- [OBS-010] Sun announced SGE in September 2000, after the product had a five-year history.
- [OBS-011] Sun acquired Gridware, the developer of the initial SGE product, in July 2000.
- [OBS-012] The Grid Engine open source project was launched in June 2001.
- [OBS-013] SGE is free, while SGEEE is sold on CD at a price dependent on grid size.
- [OBS-014] The document lists LSF Base and LSF Batch at $995 per CPU for Unix and $399 per CPU for Linux, while SGE is free.
- [OBS-015] For more than 100 licenses, the document prices SGEEE at approximately $300 per CPU and LSF at $995 per CPU for Unix.
- [OBS-017] SGEEE’s master daemon must run on a Solaris/SPARC master host, whereas SGE supports additional master-host configurations.
- [OBS-019] The comparison table reports dynamic scheduling for SGE and no dynamic scheduling for LSF.
- [OBS-020] AMD created a 1500-node grid using LSF Base and LSF Batch.
- [OBS-021] Sun was the first sponsor of the Global Grid Forum in 1999.
- [OBS-023] A number of resource-management-system manufacturers were working to complete the DRMAA API in 2002.
