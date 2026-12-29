---
title: "Fibre Channel storage"
slug: "fibre-channel"
page_type: "technology"
tags: ["type/technology", "category/protocol", "era/1990s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "fibre-channel"
category: "protocol"
vendor: "ANSI (multi-vendor)"
era: "1990s-present"
lifecycle_at_study: "dominant"
lifecycle_current: "{'lifecycle_current': 'mature', 'notes': 'Fibre Channel remains active in mission-critical SANs. Gen 7 (64GFC) is mainstream as of 2024; Gen 8 (128GFC) standard completed. Still dominant for Tier-1 enterprise storage but facing Ethernet-based competition.', 'source': 'https://www.ampcom.com/blogs/industry-insights/fibre-channel-networking-market'}"
occurrence_count: 27
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 9
---

# Fibre Channel storage

> High-performance existing storage tier; high duty-cycle OLTP; used by >50% of enterprises as primary storage; high cost per GB


## Summary

Fibre Channel is identified as a standards-based network storage I/O protocol that provides superior performance ([[study-infiniband-data-center-wp-2002|OBS-019]]). The technology operates with a transmission speed of 100 MB per second, as noted in 1998 ([[study-storag~1-262bc7|OBS-005]]). It functions within a lifecycle characterized by a virtual feedback loop where standardization leads to a larger market, technology refinements, and declining costs, which in turn drive the next standard ([[study-dell-storage-profile-2004|OBS-040]]).

Adoption patterns in the early 2000s show significant penetration in specific operating environments. In 2003, Fibre Channel accounted for 70-80% of Unix storage ([[study-state-street-ramp-interview-for-maxtor-p-fa94f8|OBS-009]]). More broadly, 80% of storage utilized Fibre Channel during that same year ([[study-timex-ramp-interview-for-maxtor-project-8c1b71|OBS-009]]). However, adoption was not universal; 32.7% of environments used no Fibre Channel at all, while 23.6% of Windows and Unix storage environments had at least 60% Fibre Channel usage ([[study-maxtor-survey-report-5-20c-0f458e|OBS-038]]).

The technology was primarily limited to large enterprise data centers due to high costs and complexity ([[study-infiniband-data-center-wp-2002|OBS-039]]). Despite these barriers, significant cost savings were observed in large deployments. In environments with over 30 TB of Fibre Channel storage, organizations realized savings of more than $100,000 on deals that formerly cost over $300,000 ([[study-mid-line-storage-white-paper-06-13-03-3-7a2c62|OBS-044]]). These savings remained significant even in larger arrays exceeding 30 TB, where reductions of over $100,000 were achieved on deals valued at $500,000 ([[study-04-mid-line-storage-v2-whitepaper-7db9bc|OBS-016]]).

Regarding competitive positioning, Fibre Channel was viewed as an early protocol that would coexist with InfiniBand Architecture (IBA) ([[study-infiniband-data-center-wp-2002|OBS-019]]). The material indicates that IBA would initially route Fibre Channel traffic rather than immediately replacing it ([[study-infiniband-data-center-wp-2002|OBS-019]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- FC is an early network storage I/O protocol providing superior performance; IBA will route FC traffic and coexist initially `[ps=5]` — [[study-infiniband-data-center-wp-2002]]
- high cost and complexity limits to large enterprise data centers `[ps=3]` — [[study-infiniband-data-center-wp-2002]]
- 23.6% had ≥60% FC; 32.7% used no FC at all `[ps=0]` — [[study-maxtor-survey-report-5-20c-0f458e]]
- 70-80% `[ps=0]` — [[study-state-street-ramp-interview-for-maxtor-p-fa94f8]]
- 100 MB per second `[ps=0]` — [[study-storag~1-262bc7]]
- 80% FC `[ps=0]` — [[study-timex-ramp-interview-for-maxtor-project-8c1b71]]
- In large FC-based disk array environments (>30 TB) saving more than $100000 off a $500000 deal still very significant even if percentage savings less dramatic `[ps=-1]` — [[study-04-mid-line-storage-v2-whitepaper-7db9bc]]
- Standardization → larger market → technology refinements → declining costs → next standard `[ps=-1]` — [[study-dell-storage-profile-2004]]
- In 30TB+ FC environments: savings greater than $100K off deals formerly $300K+ `[ps=-1]` — [[study-mid-line-storage-white-paper-06-13-03-3-7a2c62]]
