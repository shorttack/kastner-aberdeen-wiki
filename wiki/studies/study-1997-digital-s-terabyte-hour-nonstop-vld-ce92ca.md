---
title: "Digital's Terabyte/Hour NonStop VLDB: Consider The Possibilities"
slug: "study-1997-digital-s-terabyte-hour-nonstop-vld-ce92ca"
page_type: "study"
tags: ["type/study", "collection/Viewpoint"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-digital-s-terabyte-hour-nonstop-vld-ce92ca"
author: "Aberdeen Group"
date: "1997-05-20"
pub_year: 1997
type: "Viewpoint"
subject_domain: "Database Storage / Very Large Database Management"
methodology: "Aberdeen benchmark analysis; vendor briefing; technical architecture assessment; market research"
source_file: "1997 Digital_s Terabyte_Hour NonStop VLDB pvp.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.85
prescience_obs_count: 30
---

# Digital's Terabyte/Hour NonStop VLDB: Consider The Possibilities


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.47 over 30 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.67 over 30 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group assessed Digital Equipment Corporation's NonStop VLDB backup/restore solution in May 1997, which delivered 400-750+ GB/hour rates — an order-of-magnitude improvement. Aberdeen predicted this technology would 'go strategic,' removing backup/restore as a database scaling barrier and enabling new architectures for data migration, disaster tolerance, and rolling VLDB operations.


_Published 1997, author **Aberdeen Group**, type **Viewpoint**._


## Summary

The Aberdeen Group assessed Digital Equipment Corporation's NonStop VLDB backup and restore solution in May 1997, noting that it delivered rates of 400–750 GB/hour [OBS-001]. This performance represented an order-of-magnitude improvement over the typical contemporary backup rate of approximately 10 GB/hour [OBS-004]. At the time, such speeds were critical because the practical database size limit at 10 GB/hour was only 40–200 GB, depending on update frequency [OBS-005]. The study highlighted that prior parallelized online backup methods had reduced but not eliminated the bottleneck [OBS-009], which caused administrative costs, availability reductions, downtime after crashes, and database sclerosis [OBS-011].

Aberdeen predicted that this technology would become strategic, removing backup and restore as a barrier to database scaling [OBS-018]. The study identified five new applications for super-fast backup and restore, including reconfiguration, rolling backup, data migration, disaster tolerance, and security recovery [OBS-012]. It also forecasted that this capability would enable dedicated migration servers [OBS-022] and allow for cost-effective disaster tolerance through periodic remote tape backups, serving as a viable alternative to expensive mirroring [OBS-023]. The analysis suggested that upper limits on database sizes would be removed, allowing even 10TB databases to be backed up in a single night [OBS-021].

The material states that Aberdeen’s prediction that backup and restore would become a strategic capability was validated by the emergence of continuous data protection, cloud backup, and cloud disaster recovery as multi-billion dollar markets by 2015–2020 [OBS-028]. Additionally, the forecast regarding improved data warehouse refresh frequencies was validated, with modern data warehouses and data lakes supporting near-real-time or continuous loading by 2010–2020 [OBS-030]. The study’s assertion that SAN snapshots, disk-based backup, and deduplication would deliver order-of-magnitude improvements in speed by 2005–2010 was also confirmed [OBS-025].

Regarding the competitive landscape, the study noted that Digital was a first-mover with a technology lead of half to one year [OBS-016]. However, Compaq’s acquisition of DEC in June 1998 effectively ended NonStop VLDB product development and marketing, as predicted [OBS-024]. The material also records that SGI, identified as a first competitor, failed to enter the fast backup/restore market and went bankrupt in 2006/2009 [OBS-029]. Conversely, the market was led by disk-based backup vendors, evidenced by Symantec acquiring Open Vision Technologies in 1999 to create NetBackup [OBS-026] and EMC acquiring Legato Systems for $1.3 billion in 2003 [OBS-027].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-019] Backup/restore will go from commodity to strategic capability `[ps=5]`
- [OBS-025] SAN snapshots, disk-based backup, and deduplication (EMC Data Domain, NetApp SnapVault) delivered order-of-magnitude improvements in backup/restore speed by 2005-2010, validating Aberdeen's prediction. `[ps=5]`
- [OBS-028] Aberdeen's prediction that backup/restore would 'go strategic' was validated: continuous data protection (CDP), cloud backup (AWS Backup, Azure Backup), and cloud DR became multi-billion dollar markets by 2015-2020. `[ps=5]`
- [OBS-030] Data warehouse refresh frequency improved dramatically. Modern data warehouses and data lakes support near-real-time or continuous loading by 2010-2020, validating Aberdeen's prediction. `[ps=5]`
- [OBS-009] Parallelized online backup reduced but did not eliminate bottleneck `[ps=4]`
- [OBS-011] 4 categories: administrative costs, availability reduction, downtime after crashes, database sclerosis `[ps=4]`
- [OBS-012] 5 new applications: reconfiguration, rolling backup, data migration, disaster tolerance, security recovery `[ps=4]`
- [OBS-013] Enterprise backup centers, data warehouses, rapidly-scaling new solutions (ERP, web servers) `[ps=4]`
- [OBS-014] Night-long backup → 30 minutes; 2-day weekend backup → 3 hours `[ps=4]`
- [OBS-016] First-mover; ½ to 1-year technology lead `[ps=4]`
- [OBS-018] Technology is real; has arrived; delivers significant benefits; demands strategic rethinking `[ps=4]`
- [OBS-022] Fast backup/restore enables dedicated migration server `[ps=4]`
- [OBS-024] Compaq's acquisition of DEC in June 1998 effectively ended NonStop VLDB product development and marketing as predicted. `[ps=4]`
- [OBS-027] EMC acquired Legato Systems for $1.3 billion in 2003. Legato NetWorker became part of EMC and later Dell Technologies portfolio. `[ps=4]`
- [OBS-029] SGI went bankrupt 2006/2009 and never became a backup/restore technology leader. The fast backup market was led by disk-based backup vendors (EMC, NetApp, Symantec), not traditional HPTC vendors. `[ps=4]`
- [OBS-008] High-end Unix or cost-effective Windows NT `[ps=3]`
- [OBS-021] Upper limits to all databases removed; even 10TB can be backed up in one night `[ps=3]`
- [OBS-026] Symantec acquired Open Vision Technologies' backup software in 1999; it became Symantec NetBackup, one of the dominant enterprise backup products for decades. `[ps=3]`
- [OBS-020] SGI among first competitors in fast backup/restore market `[ps=2]`
- [OBS-023] Periodic backup to remote tape bank viable alternative to expensive mirroring `[ps=2]`
- [OBS-001] 400–750 GB/hour `[ps=0]`
- [OBS-002] 3-16% in tests `[ps=0]`
- [OBS-003] 1.5 TB/hour (with 1-2 additional TLIOP channels) `[ps=0]`
- [OBS-004] ~10 GB/hour `[ps=0]`
- [OBS-005] 40-200 GB (depending on update frequency) `[ps=0]`
