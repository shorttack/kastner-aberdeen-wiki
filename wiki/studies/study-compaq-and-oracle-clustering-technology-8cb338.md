---
title: "Compaq and Oracle Clustering Technology: A Dramatic Jump In Real-World Clustering Scalability"
slug: "study-compaq-and-oracle-clustering-technology-8cb338"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "compaq-and-oracle-clustering-technology-8cb338"
author: "James Gruener"
date: "1998-07-01"
pub_year: 1998
type: "product-profile"
subject_domain: "enterprise-clustering"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19990224131801/http://www.alliance.digital.com:80/alliances/oracle/aberdeen/"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.25
prescience_obs_count: 4
---

# Compaq and Oracle Clustering Technology: A Dramatic Jump In Real-World Clustering Scalability


## Overall prescience

- **Overall verdict:** high, average 4.25 of 5 on 4 scored claims, scored against searched sources

> This profile describes Compaq and Oracle clustering technology built around DIGITAL Alpha systems, DIGITAL UNIX, TruCluster software, and Oracle Parallel Server. It discusses benchmark results, technical features such as data partitioning and Fibre Channel support, and use cases including data warehouses, Web sites, and packaged applications.


_Published 1998, author **James Gruener**, type **product-profile**._


## Summary

This 1998 study by James Gruener examines Compaq and Oracle clustering technology built around DIGITAL Alpha systems, DIGITAL UNIX, TruCluster software, and Oracle Parallel Server [Abstract]. The research highlights that while clustering had previously improved system availability, it had failed to provide high-end cost-effective scalability [OBS-035]. However, Aberdeen Group findings indicate that recent improvements are translating into high-end scalability comparable to SMP/NUMA scalability [OBS-036]. The study notes that scalability is critical because key enterprise solutions demand operating environments that scale beyond SMP and NUMA capabilities to support thousands of end users [OBS-030] [OBS-034].

The analysis details specific performance metrics and technical features of the solution. A Compaq test demonstrated that the solution could scale performance five times on an eight-processor system compared to a uni-processor system, with an 85-90% improvement for each added processor [OBS-001]. Additionally, a new TPC-C benchmark for the configuration reached 102,541.85 tpmC at a cost of $139.53/tpmC [OBS-002]. Technical capabilities include data partitioning that directs access requests to relevant partitions to reduce I/O traffic [OBS-008], function shipping that moves queries to nodes holding specific data rather than moving the data itself [OBS-010], and the ability to bypass failed nodes during queries [OBS-011]. TruCluster software supports application clustering of up to four nodes and database clustering of up to eight nodes [OBS-006].

Aberdeen Group forecasts that the clustering performance demonstrated in the lab will translate into cost-effective scalability in real-world situations [OBS-003]. The study also projects that clustering added to SMP or NUMA architectures can extend cost-effective scalability into the range of 50 to more than 100 processors [OBS-019]. Regarding infrastructure, TruCluster software was expected to add Fibre Channel storage-communications support later in 1998 [OBS-012]. This technology was described as allowing clustered nodes to be deployed up to 10 kilometers apart and offering interconnect speeds of up to 200 Megabytes per second, compared to roughly 100 Megabytes per second for Memory Channel [OBS-014] [OBS-015].

The report includes case studies and industry developments to contextualize the technology. Acxiom achieved scalability in excess of 80 percent by moving to a second TruCluster node running Oracle8/OPS, with systems ranging from single-node 500 gigabyte setups to two-node 8400 clusters in the 4-terabyte range [OBS-020] [OBS-021]. In the broader market, Tandem announced plans to converge its NonStop UNIX Clusters into TruCluster technology [OBS-004]. Furthermore, Oracle announced an Enterprise Technology Center in Atlanta focused on high-end enterprise solutions, offering training in high-end clusters and one-terabyte implementations [OBS-017] [OBS-018]. Aberdeen advises IS buyers to consider clustering technology as part of the answer to scalability problems rather than viewing it solely as an availability tool [OBS-005].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-036] Aberdeen finds that recent clustering improvements are translating into high-end scalability comparable to SMP/NUMA scalability. `[ps=5]`
- [OBS-030] Scalability is more important than ever because key enterprise solutions demand it. `[ps=4]`
- [OBS-034] Operating environments must scale beyond what SMP and NUMA can deliver and be coupled with the database to support 10,000s of end users. `[ps=4]`
- [OBS-035] Clustering had improved system availability but had failed to provide high-end cost-effective scalability. `[ps=4]`
- [OBS-001] A Compaq test indicates that the Compaq and Oracle solution can scale performance five times on an eight-processor system compared with a uni-processor system, with an 85-90% improvement each time a processor is added.
- [OBS-002] A new TPC-C benchmark for the Compaq and Oracle configuration reached 102,541.85 tpmC at $139.53/tpmC.
- [OBS-003] Aberdeen expects the clustering performance demonstrated in the lab to translate into cost-effective scalability in real-world situations.
- [OBS-004] Tandem announced plans to converge its NonStop UNIX Clusters into TruCluster technology.
- [OBS-005] Aberdeen advises IS buyers to consider clustering technology as part of the answer to scalability problems, rather than viewing it only as an availability tool.
- [OBS-006] TruCluster Available Server supports application clustering of up to four nodes, while TruCluster Production Server supports database clustering of up to eight nodes.
- [OBS-007] TruCluster products support failover of applications from a failed AlphaServer system to other nodes in the cluster.
- [OBS-008] OPS data partitioning directs access requests only to the relevant partitions, reducing I/O traffic and increasing transaction throughput.
- [OBS-009] OPS partitioning can confine the effects of a failure to a partition, leaving queries that do not access the damaged partition unaffected.
- [OBS-010] When a query needs data attached to another node, OPS and Compaq clustering technology can move the query to the node holding that data instead of moving the data.
- [OBS-011] OPS can bypass a failed node during a query instead of bringing the query or the entire system to a halt.
- [OBS-012] TruCluster software was expected to add Fibre Channel storage-communications support later that year.
- [OBS-013] A Fibre-Channel Storage Area Network allows each node's I/O to go directly to disk, bypassing other nodes' processors.
- [OBS-014] Fibre Channel was described as allowing clustered nodes to be deployed up to 10 KM apart.
- [OBS-015] Memory Channel offers interconnect speeds of roughly 100 Megabytes per second, while Fibre Channel has the potential to provide up to 200 Megabytes per second.
- [OBS-016] Compaq's NonStop VLDB presently delivers a backup and restore rate of 1.1 terabyte per hour.
- [OBS-017] Oracle announced an Enterprise Technology Center in Atlanta focused on high-end enterprise solutions.
- [OBS-018] The Oracle Enterprise Technology Center offered hands-on training in high-end clusters, data warehousing, and one-terabyte implementations.
- [OBS-019] Clustering added to SMP or NUMA architectures can extend cost-effective scalability into the 50 to more-than-100 processors range.
- [OBS-020] Acxiom was creating marketing database systems ranging from single-node 500 gigabyte systems to two-node 8400 clusters in the 4-terabyte range.
- [OBS-021] Acxiom achieved scalability in excess of 80 percent by moving to a second TruCluster node running Oracle8/OPS.
