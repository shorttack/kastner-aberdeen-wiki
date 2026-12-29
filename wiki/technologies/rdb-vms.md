---
title: "VAX Rdb/VMS"
slug: "rdb-vms"
page_type: "technology"
tags: ["type/technology", "category/application", "era/1984-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "rdb-vms"
category: "application"
vendor: "DEC"
era: "1984-present"
lifecycle_at_study: "mature"
lifecycle_current: "active"
occurrence_count: 4
prescience_max: 0.0
prescience_mean: null
prescience_obs_count: 2
---

# VAX Rdb/VMS

> Relational database for VMS; implements SQL standard; uses KODA kernel; supports snapshot transactions for online backup; group commit optimization; survives as Oracle Rdb
>
> [merged from vax-rdb] Subject of NOTES file thread; performance benchmark discussion


## Top observations

- formal-database-debit-credit `[ps=0]` — [[study-dec-debit-credit-guidelines-kohler-hsu-1-e228b4]]
- Uses snapshot transactions for online backup; parallel transaction recovery; on-line backup, verification and repair utilities; AIJ (after-image journal) files for roll-forward `[ps=-1]` — [[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c]]
