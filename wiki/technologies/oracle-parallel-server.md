---
title: "Oracle Parallel Server"
slug: "oracle-parallel-server"
page_type: "technology"
tags: ["type/technology", "category/application", "era/1993-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "oracle-parallel-server"
category: "application"
vendor: "Oracle"
era: "1993-present"
lifecycle_at_study: "emerging"
lifecycle_current: "legacy-superseded"
occurrence_count: 7
prescience_max: 0.0
prescience_mean: null
prescience_obs_count: 2
---

# Oracle Parallel Server

> Working with HP MC/LockManager for high OLTP performance on EPS; replaced by Oracle RAC


## Top observations

- Oracle Parallel Server inherits VAXcluster-style limits, lacks data partitioning, and performs poorly for OLTP; a 160-processor nCube was cited as slower than a 20-processor Sequent SMP. `[ps=0]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- 2-4 system clustering supported `[ps=0]` — [[study-sequent-592620]]
- A Compaq test indicates that the Compaq and Oracle solution can scale performance five times on an eight-processor system compared with a uni-processor system, with an 85-90% improvement each time a processor is added. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
- A new TPC-C benchmark for the Compaq and Oracle configuration reached 102,541.85 tpmC at $139.53/tpmC. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
- OPS data partitioning directs access requests only to the relevant partitions, reducing I/O traffic and increasing transaction throughput. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
- OPS partitioning can confine the effects of a failure to a partition, leaving queries that do not access the damaged partition unaffected. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
- When a query needs data attached to another node, OPS and Compaq clustering technology can move the query to the node holding that data instead of moving the data. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
- OPS can bypass a failed node during a query instead of bringing the query or the entire system to a halt. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
- Acxiom achieved scalability in excess of 80 percent by moving to a second TruCluster node running Oracle8/OPS. — [[study-compaq-and-oracle-clustering-technology-8cb338]]
