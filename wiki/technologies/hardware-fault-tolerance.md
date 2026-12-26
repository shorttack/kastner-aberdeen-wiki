---
title: "Hardware-based fault tolerance"
slug: "hardware-fault-tolerance"
page_type: "technology"
tags: ["type/technology", "category/architectural-pattern", "era/1980s-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "hardware-fault-tolerance"
category: "architectural-pattern"
vendor: "Stratus Computer"
era: "1980s-present"
lifecycle_at_study: "production"
lifecycle_current: "active"
occurrence_count: 4
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 4
---

# Hardware-based fault tolerance

> Approach contrasted with software fault tolerance (Tandem); hides failures from application software entirely.


## Top observations

- Stratus hardware fault tolerance hides failures from software entirely; application runs without awareness of failure event. `[ps=5]` — [[study-volume-1-ch05-stratus-fault-tolerant-wars-1981-1987]]
- Founders averaged ~20 years experience; depth from HP, Honeywell, Data General gave team capacity for 'planned rapid growth' `[ps=4]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- 3 benefits: (1) prevent fault contamination, (2) eliminate complex recovery software, (3) reduce repair time via failed-component pinpointing `[ps=3]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
- Software FT 'robs' system resources via checkpointing at 4 levels (OS, user, file, terminal); hardware FT eliminates this burden `[ps=2]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
