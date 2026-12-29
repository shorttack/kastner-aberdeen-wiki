---
title: "Parallel-Scalable Server Hardware (SMP/MPP)"
slug: "parallel-scalable-hardware"
page_type: "technology"
tags: ["type/technology", "category/platform", "era/1990-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "parallel-scalable-hardware"
category: "platform"
vendor: "multiple"
era: "1990-present"
lifecycle_at_study: "emerging"
lifecycle_current: "active"
occurrence_count: 1
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 4
---

# Parallel-Scalable Server Hardware (SMP/MPP)

> NCR Worldmark, Tandem, etc; required for enterprise warehouse; direct precursor to cloud data warehouse compute clusters


## Top observations

- Enterprise Web warehouse strategy: start small SMP, scale within SMP range if appropriate, or grow to MPP — same architecture at different scale without recompilation `[ps=5]` — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
- Web reapportions warehouse costs: savings on desktop software/deployment redirected to server hardware, RDBMS, and data preparation — exactly where investment belongs `[ps=0]` — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
- Traditional warehouse cost barriers: warehouse design + desktop software + hardware + connectivity + dedicated lines to suppliers/offices + replication costs as system grows `[ps=-1]` — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
- Web DSS demands: scalability (incremental CPUs/RAID), high availability (online backup/redundancy), RDBMS parallelization, systems/network management; same as traditional warehouse but at higher scale `[ps=-1]` — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
