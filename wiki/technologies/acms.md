---
title: "VAX ACMS (Application Control and Management System)"
slug: "acms"
page_type: "technology"
tags: ["type/technology", "category/application-platform", "era/1980s-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "acms"
category: "application-platform"
vendor: "Digital Equipment Corporation"
era: "1980s-present"
lifecycle_at_study: "transaction monitor"
lifecycle_current: "legacy-discontinued"
occurrence_count: 7
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 6
---

# VAX ACMS (Application Control and Management System)

> First introduced 1984; TP monitor for large complex TP applications; 4GL task definition language; deferred task model of queuing; layered on VMS; implements DECdta resource manager and request manager functions
>
> [merged from vax-acms] Version 3.0 at DECtp launch; 4GL approach; 5-20 TPS range; £3,800-£56,612 pricing.


## Top observations

- Rod Sutherland (DEC): ACMS provides modern transaction-control alternative to IBM CICS for VAX customers `[ps=4]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- legacy-supported `[ps=0]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- ACMS captures meaningful TP monitor share in the 1990s as VAX TP workloads scale `[ps=0]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- [DEFERRED] `[ps=0]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- 1984 `[ps=0]` — [[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c]]
- ACMS concentrates security on back-end using VMS ACLs on tasks; SYSUAF-based login; execution controller with access-control-list checking per task; dynamic application changes without stopping work `[ps=-1]` — [[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c]]
- 5 TPS (VAX 3600) to 20 TPS (VAX 8820) — [[study-dectp-genspark-research2-4-a09a82]]
- DECdta (Distributed Transaction Processing Architecture) — [[study-dectp-genspark-research2-4-a09a82]]
