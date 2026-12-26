---
title: "Surfing the Parallel Architectures"
slug: "study-1994-surfing-the-parallel-architectures-c52d66"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1994-surfing-the-parallel-architectures--c52d66"
author: "Peter S. Kastner"
date: "1994-09-27"
pub_year: 1994
type: "market-study"
subject_domain: "parallel-computing"
methodology: "industry-analysis, competitive-profiling, expert-opinion"
source_file: "TDMCOLOR.pptx"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 3.34
prescience_obs_count: 49
---

# Surfing the Parallel Architectures

> This board-level presentation surveys the 1994 commercial parallel-computing market across uniprocessors, SMP systems, clusters, and massively parallel machines, then compares the leading hardware and database suppliers against Tandem's position. Kastner argues that software-enabled clustering and parallel databases will matter more than pure MPP experimentation, and he frames data warehousing plus distributed object computing as Tandem's best near-term strategic opening. The deck combines architecture taxonomy, vendor-by-vendor competitive critique, and explicit forward-looking judgments about how the market would evolve.


_Published 1994, author **Peter S. Kastner**, type **market-study**._


## Summary

The 1994 study by Peter S. Kastner surveyed the commercial parallel-computing market, examining uniprocessors, symmetric multiprocessing (SMP) systems, clusters, and massively parallel processors (MPP) [OBS-002] [OBS-003] [OBS-007]. The analysis compared leading hardware and database suppliers against Tandem’s position, arguing that software-enabled clustering and parallel databases would hold greater significance than pure MPP experimentation [OBS-008]. Kastner identified data warehousing and distributed object computing as Tandem’s most promising near-term strategic opportunities [OBS-035].

Key findings highlighted structural differences in market segments, noting that while uniprocessors held the largest market share, they generated the lowest profits [OBS-002]. SMP systems were found to scale effectively to four processors, fairly to eight, and rarely beyond ten in commercial environments [OBS-003]. Clusters were primarily utilized for high availability and secondarily for resource sharing, whereas MPP systems, defined as shared-nothing architectures with over 100 nodes, remained a niche side show relative to SMP and cluster markets [OBS-004] [OBS-007] [OBS-008]. The study also observed that Kendall Square Research was effectively dead and that Unisys’s MPP plans lacked credibility [OBS-018] [OBS-025].

The report included several forward-looking judgments regarding vendor strategies and market evolution. It forecast that information demand would rise threefold to fivefold by the late 1990s, positioning complex decision support systems as the next major commercial hurdle [OBS-027]. Kastner predicted that the late 1990s would be dominated by object-oriented software issues and that an explosion of messaging-aware systems software, including CORBA and DCE, would occur by 1997 [OBS-033] [OBS-038]. Additionally, the study anticipated that HP would demonstrate improved clusters and stronger market messaging by mid-1995, while Digital’s shift toward box-volume economics would likely damage its long-term prospects [OBS-014] [OBS-016].

Regarding specific product timelines and competitiveness, the study projected that the cluster version of DB2/6000 would realistically become a mainstream product in 1996 rather than being ready in 1994 [OBS-043]. It noted that DB2/6000 was not yet competitive with independent RDBMS products and that IBM’s bidding against partners was straining relationships [OBS-045]. The analysis also suggested that distributed operating systems would evolve from a cluster technology base [OBS-005].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-018] Unisys offers adequate clustered OLTP today, but its recent MPP plans lack credibility and investment. `[ps=5]`
- [OBS-025] Kendall Square Research is effectively dead. `[ps=5]`
- [OBS-002] Uniprocessors hold the largest market share but generate the lowest profits. `[ps=4]`
- [OBS-003] SMP scales well to 4 processors, fairly to 8, and rarely beyond 10 in commercial systems. `[ps=4]`
- [OBS-005] Distributed operating systems will evolve from a cluster technology base. `[ps=4]`
- [OBS-008] MPP will remain a side show to the SMP and cluster markets. `[ps=4]`
- [OBS-010] IBM Sysplex clusters mainly appeal to IBM's largest existing mainframe customers and lack compelling overall price-performance. `[ps=4]`
- [OBS-014] HP should show better clusters and stronger market messaging by mid-1995. `[ps=4]`
- [OBS-016] Digital's shift toward alternate distribution and box-volume economics will likely damage high-end R&D and hurt long-term prospects. `[ps=4]`
- [OBS-027] Aberdeen expects information demand to rise threefold to fivefold by the late 1990s, making complex DSS the next major commercial hurdle. `[ps=4]`
- [OBS-031] Informix is betting the company on parallel RDBMS; the technology is good, but the company lacks board-room visibility. `[ps=4]`
- [OBS-041] Oracle Parallel Server inherits VAXcluster-style limits, lacks data partitioning, and performs poorly for OLTP; a 160-processor nCube was cited as slower than a 20-processor Sequent SMP. `[ps=4]`
- [OBS-043] The cluster version of DB2/6000 is realistically a mainstream 1996 product, not a 1994-ready one. `[ps=4]`
- [OBS-046] Red Brick is adding SMP parallelism for DSS, while IRI Express and Prism-style utilities address multidimensional analysis and warehouse loading. `[ps=4]`
- [OBS-047] High availability requires clusters, and OLTP benefits from spreading many short tasks across many CPUs. `[ps=4]`
- [OBS-049] Commercial programmers should not have to parallelize code manually; the scientific parallel market suffered when automatic parallelization was weak. `[ps=4]`
- [OBS-004] Clusters are used primarily for high availability and secondarily for resource sharing. `[ps=3]`
- [OBS-007] Aberdeen defines MPP as a shared-nothing system with more than 100 nodes. `[ps=3]`
- [OBS-013] HP is mediocre in SMP because it focuses on very fast RISC processors and a fewer-is-better design philosophy. `[ps=3]`
- [OBS-024] AT&T GIS is the strongest company-wide on DSS issues and has especially deep retail and banking experience, but it is weak elsewhere. `[ps=3]`
- [OBS-029] Oracle wants to beat IBM mainframes and protect Ellison's nCube investment, but its technology is behind the market. `[ps=3]`
- [OBS-033] The late 1990s will be dominated by object-oriented software issues. `[ps=3]`
- [OBS-035] Himalaya sits in the enterprise-server sweet spot, while Integrity NR/FT covers the commercial server mass market with a strong high-availability story. `[ps=3]`
- [OBS-038] The next three years will bring an explosion of messaging-aware systems software, including Informix DSA, Sybase Navigation Server, CORBA, and DCE. `[ps=3]`
- [OBS-045] DB2/6000 is not yet competitive with independent RDBMS products, and IBM is straining partner relationships by bidding against them. `[ps=3]`
