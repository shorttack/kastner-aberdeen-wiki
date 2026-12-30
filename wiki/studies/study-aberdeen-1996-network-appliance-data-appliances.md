---
title: "Network Appliance: Data Appliances for Commercial Network Computing"
slug: "study-aberdeen-1996-network-appliance-data-appliances"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-network-appliance-data-appliances"
author: "Aberdeen Group"
date: "1996-11-01"
pub_year: 1996
type: "market-study"
subject_domain: "network-attached-storage"
methodology: "industry-analysis, competitive-profiling, field-research"
source_file: "1996 Network Appliance_ Data Appliances for Commercial Network Computing pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.33
prescience_obs_count: 22
---

# Network Appliance: Data Appliances for Commercial Network Computing


## Overall prescience

- **Overall verdict:** high, average 4.33 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.48 over 21 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.62 over 21 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen Group profiles Network Appliance (NetApp) as a pioneer in network-attached storage (NAS) for commercial computing environments. The study examines NetApp's filer hardware (F220, F330, F540), Data ONTAP software with WAFL file system, and multiprotocol support (NFS, CIFS, HTTP). Aberdeen concludes NetApp is well-positioned to capitalize on the shift from application-server-based storage to dedicated network-attached data servers, citing revenue growth from $2M (1994) to $47M (FY1996) approaching $100M.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study profiles Network Appliance (NetApp) as a pioneer in network-attached storage (NAS) for commercial computing environments [Abstract]. The research examines NetApp’s filer hardware models, including the F220, F330, and F540, alongside its Data ONTAP software and WAFL file system [Abstract]. The study highlights NetApp’s product strategy of using dedicated single-purpose NAS appliances that do not host user applications, supporting multiprotocol access via NFS, CIFS, and HTTP [OBS-001]. By 1996, NetApp was the only vendor providing seamless simultaneous access to these protocols on a single filer [OBS-010].

Key findings indicate that NetApp’s WAFL file system provided faster network reads and writes compared to local storage on general-purpose servers [OBS-007]. The system offered data availability exceeding 99.99% through integrated RAID 4 and hot-spare drive reconstruction [OBS-008]. Additionally, the Snapshot capability allowed for up to 20 simultaneous online read-only snapshots, enabling backups while applications remained active [OBS-009]. The study notes that NetApp’s revenue grew from $2 million in 1994 [OBS-002] to $14.5 million in 1995 [OBS-003] and $47 million in fiscal year 1996 [OBS-004]. By 1996, revenue was approximately evenly split between commercial and technical application environments [OBS-013].

The study forecasted that NetApp’s FY1997 run-rate indicated a fast approach to the $100 million revenue mark [OBS-005]. It also predicted that NetApp’s leadership in NDMP standardization would result in greater centralized control and an interoperable NAS backup ecosystem [OBS-011]. Regarding management interfaces, NetApp planned to deliver an HTML/Java-based administrative front-end to lower operational costs [OBS-021]. The material states that NetApp’s focus on advanced OS software features rather than hardware would keep it in the lead against competitors [OBS-016].

Later outcomes described in the material show that NetApp’s actual FY1997 revenue was approximately $166 million, exceeding the $100 million target [OBS-006]. The NDMP standard became an established industry standard for NAS backup, widely supported by vendors such as Veritas, Legato, and IBM [OBS-012]. NetApp delivered web-based management interfaces for ONTAP by the late 1990s, which became a standard feature of NAS management [OBS-022]. In contrast, competitor Auspex Systems, which lacked CIFS/HTTP multiprotocol support, ceased operations around 2000-2001 after failing to compete with NetApp’s approach [OBS-014] [OBS-015]. NetApp eventually became a leading NAS and hybrid cloud storage vendor, reporting $6.27 billion in revenue for fiscal year 2024 and maintaining industry leadership for 30 years [OBS-017].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Dedicated single-purpose NAS appliance: no user applications on data server; multiprotocol NFS/CIFS/HTTP `[ps=5]`
- [OBS-005] FY1997 run-rate indicates fast approach to $100 million revenue mark `[ps=5]`
- [OBS-011] NetApp leading NDMP standardization effort will result in greater centralized control and interoperable NAS backup ecosystem `[ps=5]`
- [OBS-020] IS decision makers responsible for networked computing 'ought to look at and closely evaluate NetApp — for an already proven solution' `[ps=5]`
- [OBS-007] WAFL provides faster reads and writes over network than local storage attached to general-purpose servers `[ps=3]`
- [OBS-016] NetApp's focus on advanced OS software features (vs. hardware) will keep it in the lead against competitors `[ps=3]`
- [OBS-002] $2 million `[ps=0]`
- [OBS-003] $14.5 million `[ps=0]`
- [OBS-004] $47 million `[ps=0]`
- [OBS-006] NetApp actual FY1997 revenue approximately $166 million; exceeded $100M target `[ps=0]`
- [OBS-013] Revenue approximately evenly split between commercial and technical (CAD/CASE) application environments by 1996 `[ps=0]`
- [OBS-008] Data availability in excess of 99.99% via integrated RAID 4 and hot-spare drive reconstruction `[ps=-1]`
- [OBS-009] Up to 20 simultaneous on-line read-only snapshots; enables online backup while applications are active `[ps=-1]`
- [OBS-010] Only vendor providing seamless access to NFS, CIFS, and HTTP simultaneously on one filer `[ps=-1]`
- [OBS-012] NDMP became established industry standard for NAS backup; widely supported by backup vendors including Veritas, Legato, IBM `[ps=-1]`
- [OBS-014] Single-function NAS competitor lacking CIFS/HTTP multiprotocol support `[ps=-1]`
- [OBS-015] Auspex Systems ceased operations ~2000-2001; failed to compete with NetApp's multiprotocol approach `[ps=-1]`
- [OBS-017] NetApp became leading NAS/hybrid cloud storage vendor; NASDAQ: NTAP; $6.27B FY2024 revenue; industry leader for 30 years `[ps=-1]`
- [OBS-018] Application response time degrades as more users share networked data; IS forced to upgrade application servers repeatedly `[ps=-1]`
- [OBS-019] Data scattered across workstations and servers; expensive to maintain availability and backup `[ps=-1]`
- [OBS-021] NetApp plans HTML/Java-based administrative front-end across multiple workstations for lower operational costs `[ps=-1]`
- [OBS-022] NetApp delivered web-based management interfaces for ONTAP by late 1990s; became standard feature of NAS management `[ps=-1]`
