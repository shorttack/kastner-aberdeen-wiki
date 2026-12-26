---
title: "Midline Disk Storage (ATA/SATA)"
slug: "midline-storage"
page_type: "technology"
tags: ["type/technology", "category/platform", "era/2003-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "midline-storage"
category: "platform"
vendor: "multiple"
era: "2003-present"
lifecycle_at_study: "emerging"
lifecycle_current: "mature-standard"
occurrence_count: 10
prescience_max: 5.0
prescience_mean: 3.07
prescience_obs_count: 55
---

# Midline Disk Storage (ATA/SATA)

> Storage tier positioned between high-performance SCSI/FC and low-cost desktop ATA. Target for nearline and content workloads.


## Summary

Midline disk storage, also known as ATA/SATA, is defined as high-capacity disk storage that offers a lower price per gigabyte and relatively lower performance compared to high-performance disk storage ([[study-09-maxtor-workshop-prep-guide-a218dc|OBS-004]]). It serves as an enterprise-class tier bridging the gap between high-use, high-performance FC/SCSI disk arrays and magnetic tape storage, specifically suited for low I/O duty applications ([[study-10-maxtor-workshop-02-09-eod-53f22b|OBS-018]]). This tier is distinct from desktop ATA and FC storage, supported by application I/O analysis that validates its viability as a separate market segment ([[study-15-classification-key-applications-55b6be|OBS-010]]).

The concept first appears in the archive in 2003, with formal definitions and strategic considerations emerging in 2004 ([[study-09-maxtor-workshop-prep-guide-a218dc|OBS-004]])([[study-10-maxtor-workshop-02-09-eod-53f22b|OBS-018]]). The creation of this category required a supportable argument for differentiation from existing segments, addressing why SCSI capacity increases or standard ATA drives in RAID configurations would not simply fill the role ([[study-12-steps-to-category-creation-0abd5a|OBS-004]])([[study-12-steps-to-category-creation-0abd5a|OBS-005]]). The material notes that if a segment is measured and reported independently by market influencers such as Wall Street analysts, it is likely to become a distinct category ([[study-10-maxtor-workshop-02-09-eod-53f22b|OBS-033]])([[study-12-steps-to-category-creation-0abd5a|OBS-002]]).

Key vendors involved in the landscape include Western Digital, Seagate, and Maxtor. Western Digital was recommended as a category co-creator, with its Raptor drive positioned as Enterprise Serial ATA ([[study-10-maxtor-workshop-02-09-eod-53f22b|OBS-017]]). Seagate was viewed as a potential threat to the midline category's growth, as the company sought to protect its dominance in the FC disk market and was expected to be reluctant to compete aggressively in the midline space ([[study-09-maxtor-workshop-prep-guide-a218dc|OBS-009]]). Maxtor faced the challenge of influencing the creation of the midline category without appearing self-interested in promoting its own drives ([[study-09-maxtor-workshop-prep-guide-a218dc|OBS-008]]).

Adoption was driven by total cost of ownership savings, calculated through initial cost savings and backup time compression ([[study-13-hh-time-compression-downtime-strategy-4e50c9|OBS-001]]). Midline disk was projected to cost 70% of midrange storage, enabling measurable savings in new architecture models ([[study-13-hh-time-compression-downtime-strategy-4e50c9|OBS-017]]). The storage hierarchy expanded to include midline disk as a seventh tier alongside traditional online, nearline, and offline options ([[study-18-maxtor-strategy-event-template-faeb40|OBS-014]]). By 2006-2008, SATA became the dominant secondary storage medium, confirming earlier predictions regarding the midline tier ([[study-maxtor-midline-evaluation-a8d823|OBS-003]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- High capacity disk storage that has lower price per GB as well as relatively lower performance than higher performance disk storage; suitable for low I/O duty applications `[ps=5]` — [[study-09-maxtor-workshop-prep-guide-a218dc]]
- SCSI drives increasing capacity to near midline; PC ATA drives in RAID offering comparable availability at lower cost `[ps=4]` — [[study-10-maxtor-workshop-02-09-eod-53f22b]]
- Midline storage includes enterprise-class high-capacity ATA disks that bridge the gap between high-use high-performance FC/SCSI disk arrays and magnetic tape storage `[ps=4]` — [[study-10-maxtor-workshop-02-09-eod-53f22b]]
- If it's measured and reported as a separate category it will likely become a separate category `[ps=4]` — [[study-10-maxtor-workshop-02-09-eod-53f22b]]
- A category is a distinct market segment which is watched and measured independently of other segments by market influencers: Wall Street industry analysts press consultants `[ps=4]` — [[study-12-steps-to-category-creation-0abd5a]]
- There must be a supportable argument to justify the 'cost' of creating the category; category must have clear definition and differentiation from other segments `[ps=4]` — [[study-12-steps-to-category-creation-0abd5a]]
- Why won't existing categories evolve to fill the supposed role of the new category? (SCSI capacity increases and good enough ATA filling middle must be addressed) `[ps=4]` — [[study-12-steps-to-category-creation-0abd5a]]
- Savings 1 (initial cost savings) + Savings 2 (backup time compression savings); includes opportunity cost savings at 0.6 multiplier `[ps=4]` — [[study-13-hh-time-compression-downtime-strategy-4e50c9]]
- Old Way: A = M/X hours; New Way: B = M/(2X) hours (parallel backup); backup time saved = A - B = M/(2X) `[ps=4]` — [[study-13-hh-time-compression-downtime-strategy-4e50c9]]
- Midline disk at 70% of midrange ($9.30/GB vs $13.30/GB) will enable measurable TCO savings in New Way architecture `[ps=4]` — [[study-13-hh-time-compression-downtime-strategy-4e50c9]]
- Benefits = (admin cost savings) + (additional revenue from New solution) + (opportunity cost savings) [optionally plus acquisition cost difference] `[ps=4]` — [[study-14-formulas-disaster-scenario-c2f0b4]]
- Cost/GB (online disk) * GB online + cost/GB (nearline tape) * GB nearline + cost/GB (offline tape) * GB offline `[ps=4]` — [[study-14-formulas-disaster-scenario-c2f0b4]]
- Cost/GB online * GB online + cost/GB midline * GB midline + cost/GB nearline disk * GB nearline disk + cost/GB nearline tape * GB nearline tape + cost/GB offline tape * GB offline tape `[ps=4]` — [[study-14-formulas-disaster-scenario-c2f0b4]]
- Additional revenue for New Solution = customers served/hour * $/customer * recovery time saved `[ps=4]` — [[study-14-formulas-disaster-scenario-c2f0b4]]
- Stage 3: disk/disk recovery time (New Way); Stage 4: disk/tape - disk/disk recovery time; Stage 5: Old Way - New Way recovery time (1/2 to 2/3 of Old Way) `[ps=4]` — [[study-14-formulas-disaster-scenario-c2f0b4]]
- Application I/O analysis supports distinct midline storage tier between FC and desktop ATA `[ps=4]` — [[study-15-classification-key-applications-55b6be]]
- WD should be positioned as midline competitor; already refers to Raptor as Enterprise Serial ATA; press doesn't need to understand subtleties `[ps=3]` — [[study-10-maxtor-workshop-02-09-eod-53f22b]]
- CostO = cost(E GB online disk) + cost(G GB nearline tape) + cost(H GB offline tape) `[ps=3]` — [[study-13-hh-time-compression-downtime-strategy-4e50c9]]
- Downtime = Outage Time + Recovery Time; one-minute electrical disruption + 5 minutes boot = 6 minute constant outage time for both scenarios `[ps=3]` — [[study-14-formulas-disaster-scenario-c2f0b4]]
- Midline disk appears as seventh tier alongside traditional online/nearline/offline options `[ps=3]` — [[study-18-maxtor-strategy-event-template-faeb40]]
