---
title: "Symmetric Multiprocessing (SMP)"
slug: "symmetric-multiprocessing"
page_type: "technology"
tags: ["type/technology", "category/system-architecture", "era/1990-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "symmetric-multiprocessing"
category: "system-architecture"
vendor: "DEC/HP/Sun/Sequent/IBM"
era: "1990-present"
lifecycle_at_study: "mainstream-rising"
lifecycle_current: "ubiquitous"
occurrence_count: 10
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 8
---

# Symmetric Multiprocessing (SMP)

> Standard technique for multi-CPU systems; now ubiquitous in all server and desktop processors
>
> [merged from TECH-SGI-005] Multiple processors sharing single memory under single OS; workhorses of open-systems computing
>
> [merged from TECH-SMP] SMP became standard in server computing; foundational to modern multi-core architectures.


## Summary

Symmetric Multiprocessing (SMP) is a system architecture technology that first appears in the provided records in 1988, when DEC’s SMP architecture for the VAX 8800 series was cited as the key technical enabler for achieving VAX-class transaction processing at IBM 3090 throughput ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-020]]). By 1991, the technology was further contextualized by a paper titled "Evaluating Options in Microprocessor Multiprocessing" by Willmott ([[study-aberdeen-open-online-transaction-process-ea272f|OBS-005]]).

Key vendors associated with this technology include DEC, HP, Sun, Sequent, and IBM [Vendor]. In 1995, Sun Microsystems illustrated its commercial server product range for SMP systems, categorizing them into workgroup servers such as the SPARCserver 4/5/20, departmental servers like the 1000E, and enterprise servers such as the SPARCcenter 2000E ([[study-aberdeen-1995-sun-microsystems-computer-company|OBS-004]]).

Adoption of SMP was driven by its role as a differentiator for mission-critical deployments, a status identified in 1995 ([[study-aberdeen-1995-sun-microsystems-computer-company|OBS-025]]). Performance roadmaps from 1992 projected greater than 10x growth and the development of 16-way multiprocessing systems ([[study-hp-mainframe-alternative-fernandez-mfasc-a2179f|OBS-002]]). By 1997, the technology was assessed as having significant room for improvement, with 28-way configurations demonstrating effective non-clustered scaling ([[study-1997-informix-and-silicon-graphics-reach-98e6ea|OBS-016]]).

Regarding end-user scalability, 1997 observations indicated that systems handling over 10,000 simultaneous users could meet the data-access needs of most enterprises ([[study-1997-informix-and-silicon-graphics-reach-98e6ea|OBS-017]]). A later assessment in 2010 confirmed that modern OLTP systems routinely handle over 100,000 concurrent users, noting that earlier predictions regarding this capacity had been conservative ([[study-1997-informix-and-silicon-graphics-reach-98e6ea|OBS-018]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- SMP support will be key to growing mission-critical deployments `[ps=5]` — [[study-aberdeen-1995-sun-microsystems-computer-company]]
- >10x growth, 16-way MP `[ps=4]` — [[study-hp-mainframe-alternative-fernandez-mfasc-a2179f]]
- SMP technology has plenty of room for improvement; 28-way shows effective non-clustered scaling `[ps=3]` — [[study-1997-informix-and-silicon-graphics-reach-98e6ea]]
- DEC SMP architecture (VAX 8800 series) cited as the key technical enabler for VAX-class TP at IBM 3090 throughput `[ps=3]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Systems handling >10000 simultaneous users can meet data-access needs of most enterprises `[ps=0]` — [[study-1997-informix-and-silicon-graphics-reach-98e6ea]]
- Evaluating Options in Microprocessor Multiprocessing `[ps=0]` — [[study-aberdeen-open-online-transaction-process-ea272f]]
- Confirmed: modern OLTP systems routinely handle 100K+ concurrent users; prediction was conservative `[ps=-1]` — [[study-1997-informix-and-silicon-graphics-reach-98e6ea]]
- workgroup (SPARCserver 4/5/20), departmental (1000E), enterprise (SPARCcenter 2000E) `[ps=-1]` — [[study-aberdeen-1995-sun-microsystems-computer-company]]
- Aberdeen reports that NCR was the first major supplier to offer an 8-way NT SMP server. — [[study-ncr-bringing-highly-available-nt-to-tran-4886ed]]
- Aberdeen reports that IBM lacked greater-than-four-way NT SMP capability and direct NT clustering capabilities at the time of the profile. — [[study-ncr-bringing-highly-available-nt-to-tran-4886ed]]
- Aberdeen reports that real-world SMP hardware tends to scale less effectively beyond 30 processors. — [[study-sequents-architecture-led-data-warehouse-67bfa1]]
