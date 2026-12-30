---
title: "High-Availability / Performance Clustering"
slug: "clustering"
page_type: "technology"
tags: ["type/technology", "category/server-architecture", "era/1980s-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "clustering"
category: "server-architecture"
vendor: "multiple"
era: "1980s-present"
lifecycle_at_study: "emerging"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'High-availability and performance clustering remains fundamental to enterprise computing. Technologies like Kubernetes, Pacemaker, and proprietary HA clustering are actively used and developed.', 'source': 'General IT infrastructure'}"
occurrence_count: 6
prescience_max: 5.0
prescience_mean: 4.17
prescience_obs_count: 13
---

# High-Availability / Performance Clustering

> Multiple independent nodes cooperating via message-passing; used for HA and resource sharing but had software bottleneck issues in 1996.


## Top observations

- Message-passing burns CPU and memory cycles; messaging between nodes is very complex technology requiring time to mature `[ps=5]` — [[study-1996-sequent-38f0b1]]
- Traditional SMP and cluster implementations are ill-suited to efficient scalability `[ps=5]` — [[study-1996-sequent-38f0b1]]
- Distributed operating systems will evolve from a cluster technology base. `[ps=4.5]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- HP should show better clusters and stronger market messaging by mid-1995. `[ps=4]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- The target workload exceeds traditional SMP and many clusters, and the platform must absorb 15%-20% annual business-volume growth `[ps=3.5]` — [[study-199x-us-insurance-industry-overview-saga-6ce857]]
- Tandem should lead in distributed, object-based computing because it understands parallel messaging and loose coupling better than rivals. `[ps=3]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- [DEFERRED] `[ps=0]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- [DEFERRED] `[ps=0]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- 3-tier claims architecture targets 8,000 users across 500 offices and headquarters `[ps=0]` — [[study-199x-us-insurance-industry-overview-saga-6ce857]]
- Clusters are used primarily for high availability and secondarily for resource sharing. `[ps=-1]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- Today's system software and customer applications are not cluster-enabled; require re-engineering `[ps=-1]` — [[study-1996-sequent-38f0b1]]
- Oracle Parallel Server cited as example of cluster software complexity; requires special versions and careful architecture `[ps=-1]` — [[study-1996-sequent-38f0b1]]
- near-linear scaling of transaction processing `[ps=-1]` — [[study-infiniband-data-center-wp-2002]]
- Clustering has long demonstrated value for high system availability. — [[study-tandems-nonstop-clusters-for-sco-unixwar-da7148]]
