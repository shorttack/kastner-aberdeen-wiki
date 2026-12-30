---
title: "Storage Area Network (SAN)"
slug: "san"
page_type: "technology"
tags: ["type/technology", "category/platform", "era/1990s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "san"
category: "platform"
vendor: "Industry Standard"
era: "1990s-present"
lifecycle_at_study: "emerging"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'Storage Area Networks remain active in enterprise data centers. Fibre Channel SANs (Gen 7, 64GFC) and iSCSI SANs widely deployed. Market still active though Ethernet-based storage gaining share.', 'source': 'General knowledge'}"
occurrence_count: 24
prescience_max: 5.0
prescience_mean: 4.8
prescience_obs_count: 18
---

# Storage Area Network (SAN)

> Primary enterprise storage network for the survey respondents; mid-line storage must integrate into existing SAN/NAS environments
>
> [merged from TECH-SAN-001] High-performance block-level storage network using Fibre Channel. Enterprise SAN market exploded in the late 1990s/2000s.
>
> [merged from storage-area-network] Cited as part of datacenter deconstruction: 'traditional computers are already splitting into compute servers and Storage Area Networks.'
>
> [merged from storage-san] Underlying infrastructure for Pools of Storage.


## Summary

Storage Area Networks (SANs) are a platform technology that became mainstream between 1999 and 2001, following earlier assessments that 1998 was not the year for widespread adoption ([[study-storag~1-262bc7|OBS-004]]). By 1999, Fibre Channel SANs began their transition into the mainstream market, a prediction that proved accurate as adoption accelerated in the subsequent years ([[study-storag~1-262bc7|OBS-004]]). The technology was identified as a storage staple with strong short-term demand in 2003, although progress against Direct Attached Storage (DAS) remained slower than vendors desired, with much storage capacity still residing in DAS configurations ([[study-2003-storage-trends-what-will-be-hot-in-2003-and-beyond-cd0aeb|OBS-002]]).

The preferred architecture for storage networking was identified as fabric topology in 2002, with specific implementations showing 100% SAN usage for Unix environments in 2003 ([[study-infiniband-data-center-wp-2002|OBS-028]]). In contrast, Compaq utilized Fibre Channel SANs for Windows workloads while retaining DAS for Unix and Oracle applications during the same period ([[study-timex-ramp-interview-for-maxtor-project-8c1b71|OBS-033]]). SANs were also deemed critical to the success of blade server architectures in 2001, serving as the essential back-end infrastructure ([[study-2001-aberdeen-group-blades-an-evolution-in-server-densi-b56557|OBS-006]]).

Adoption was particularly high in the banking, finance, and insurance sectors, where surveyed companies possessed the largest data centers and the greatest uptake of SAN networks ([[study-01-difranco-report-on-aberdeen-group-res-444a19|OBS-017]]). By 2003, mid-line systems were compatible with existing SAN and NAS infrastructure, facilitating integration ([[study-mid-line-storage-white-paper-06-13-03-3-7a2c62|OBS-035]]). The market expanded to include smaller enterprises by 2004, as SANs supplemented with NAS became affordable for this segment ([[study-computerworld-ilm-waiting-2004|OBS-005]]).

The open SAN market experienced 15.7% year-over-year growth in the third quarter of 2003, with Hewlett-Packard holding a 31.2% revenue share in that specific market segment ([[study-2003-storage-trends-what-will-be-hot-in-2003-and-beyond-cd0aeb|OBS-010]]). Storage virtualization was highlighted in 2001 for its ability to exploit existing capacity and leverage IT skills to improve return on investment ([[study-2001-aberdeen-group-recent-publications-psk-2be54d|OBS-033]]). However, SAN consolidation was noted to potentially comp multi-OS purchasing decisions if IT departments were not operating as utilities ([[study-state-street-ramp-interview-for-maxtor-p-fa94f8|OBS-032]]). The market positioning in 2004 favored storage integrators over OEMs, with direct models enabling value pass-through ([[study-dell-storage-profile-2004|OBS-038]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Back-end SAN architecture critical to blade server success `[ps=5]` — [[study-2001-aberdeen-group-blades-an-evolution-in-server-densi-b56557]]
- Storage virtualization exploits existing storage capacity and leverages IS skills to raise storage ROI `[ps=5]` — [[study-2001-aberdeen-group-recent-publications-psk-2be54d]]
- Strong — buyers will focus on storage staples including SAN `[ps=5]` — [[study-2003-storage-trends-what-will-be-hot-in-2003-and-beyond-cd0aeb]]
- SANs supplemented with NAS are affordable now for even small enterprises `[ps=5]` — [[study-computerworld-ilm-waiting-2004]]
- Aberdeen research identifies fabric topology as preferred architecture for storage networking `[ps=5]` — [[study-infiniband-data-center-wp-2002]]
- Progress continues but much storage remains DAS; IT moves slower than vendors want `[ps=5]` — [[study-maxtor-survey-report-5-20c-0f458e]]
- SAN consolidation may complicate multi-OS purchasing decisions if IT not operating as utility `[ps=5]` — [[study-state-street-ramp-interview-for-maxtor-p-fa94f8]]
- Aberdeen expects business users to move toward accessing most storage over a network. `[ps=5]` — [[study-storagetek-putting-intelligence-and-mana-ba7f76]]
- Storage integrator not OEM; direct model enables value pass-through `[ps=4]` — [[study-dell-storage-profile-2004]]
- 1998 is not the year of Fibre Channel or SANs; adoption common by 1999 `[ps=4]` — [[study-storag~1-262bc7]]
- 31.2% revenue share in open SAN market `[ps=0]` — [[study-2003-storage-trends-what-will-be-hot-in-2003-and-beyond-cd0aeb]]
- 15.7% year-over-year growth `[ps=0]` — [[study-2003-storage-trends-what-will-be-hot-in-2003-and-beyond-cd0aeb]]
- StorageTek is putting intelligence and manageability in the storage area network. `[ps=0]` — [[study-aberdeen-group-impacts-eb984a]]
- 100% SAN (Unix) `[ps=0]` — [[study-state-street-ramp-interview-for-maxtor-p-fa94f8]]
- Compaq FC SAN for Windows workloads; DAS for Unix/Oracle `[ps=0]` — [[study-timex-ramp-interview-for-maxtor-project-8c1b71]]
- Surveyed companies (banking finance insurance) have greatest adoption of SAN networks and largest data centers `[ps=-1]` — [[study-01-difranco-report-on-aberdeen-group-res-444a19]]
- Mid-line compatible with existing SAN and NAS infrastructure `[ps=-1]` — [[study-mid-line-storage-white-paper-06-13-03-3-7a2c62]]
- Prediction proved accurate; Fibre Channel SAN began mainstream adoption 1999-2001. `[ps=-1]` — [[study-storag~1-262bc7]]
