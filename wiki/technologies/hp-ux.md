---
title: "HP-UX 10.2 / 11.0"
slug: "hp-ux"
page_type: "technology"
tags: ["type/technology", "category/operating-system", "era/1984-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "hp-ux"
category: "operating-system"
vendor: "Hewlett-Packard Company"
era: "1984-present"
lifecycle_at_study: "established"
lifecycle_current: "HP-UX still supported as of 2026 for Integrity servers; Hewlett Packard Enterprise announced end of hardware support for Itanium in 2025."
occurrence_count: 12
prescience_max: 3.0
prescience_mean: null
prescience_obs_count: 6
---

# HP-UX 10.2 / 11.0

> version_at_study=HP-UX 9.x; lifecycle_note=HP-UX still supported as of 2026 for Integrity servers; Hewlett Packard Enterprise announced end of hardware support for Itanium in 2025.


## Summary

HP-UX is an operating system developed by the Hewlett-Packard Company [Vendor]. It was positioned as a stable Unix OS, ranking in the top tier for Unix stability, with OpenView extensions shared with the industry to accelerate acceptance ([[study-1993-hercules-sap-28344a|OBS-021]]). By 1993, the OS was described as robust and multi-threaded, distinguishing it from competitors like IBM AIX, which was uniprocessor only, and Sun Solaris, which was transitioning ([[study-nti-4-nextgen-os-timing-1993-a45049|OBS-026]]).

The technology's evolution is documented through a version roadmap that began with HP-UX 10.2, which added support for the PA-8000 processor ([[study-aberdeen-1996-hp-9000-enterprise-server-64bit-pa8000|OBS-012]]). This was followed by HP-UX 11.0, featuring Virtual Memory Management (VLM) and scheduled for mid-1997, and subsequently version 11.X for the Merced processor ([[study-aberdeen-1996-hp-9000-enterprise-server-64bit-pa8000|OBS-012]]). Earlier, in 1992, the system was maturing alongside ALLBASE/SQL, shifting from timesharing to become a contender in Online Transaction Processing (OLTP) ([[study-tpcbench92-139998|OBS-011]]).

Adoption and market positioning were characterized by a strategy to rationalize pricing between HP/UX and MPE ([[study-tpcbench92-139998|OBS-011]]). In 1993, the OS market position was described as currently unaligned, with an expectation that it would shape base technology over the next two years ([[study-nti-4-nextgen-os-timing-1993-a45049|OBS-018]]). The system was also classified as a "living" technology regarding Y2K survival in the year 2000 ([[study-199x-y2k-live-dead-wounded-platforms-835ea1|OBS-004]]).

Later outcomes indicate that HP-UX remained supported for Integrity servers as of 2026 [Lifecycle now]. However, Hewlett Packard Enterprise announced the end of hardware support for Itanium in 2025 [Lifecycle now].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Growing from timesharing to OLTP contender; maturing Unix and ALLBASE/SQL; rationalizing HP/UX vs. MPE pricing `[ps=3]` — [[study-tpcbench92-139998]]
- HP-UX in top tier for Unix stability; OpenView extensions shared with industry accelerated stable Unix acceptance `[ps=0]` — [[study-1993-hercules-sap-28344a]]
- living `[ps=0]` — [[study-199x-y2k-live-dead-wounded-platforms-835ea1]]
- Currently unaligned; will shape base technology over next two years `[ps=0]` — [[study-nti-4-nextgen-os-timing-1993-a45049]]
- 10.2 (PA-8000 support) → 11.0 (VLM, mid-1997) → 11.X (Merced) `[ps=-1]` — [[study-aberdeen-1996-hp-9000-enterprise-server-64bit-pa8000]]
- HP/UX 9.0 robust multi-threaded; IBM AIX uniprocessor only; Sun Solaris transitioning `[ps=-1]` — [[study-nti-4-nextgen-os-timing-1993-a45049]]
