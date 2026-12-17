---
title: "The Future of ATM (1991, missing source)"
slug: "study-aberdeen-1991-robbins-atm-future"
page_type: "study"
aliases: ["1991 Robbins ATM report", "Willmott ATM 1991", "Aberdeen ATM 1991"]
tags: ["type/study", "status/missing-source", "collection/networking", "era/early-1990s"]
tier: 2
source_csv: null
study_id: "aberdeen-1991-robbins-atm-future"
author: "Charles Robbins (under Tom Willmott)"
date: "1991-01-01"
pub_year: 1991
type: "market-thesis"
subject_domain: "networking"
methodology: "industry-analysis, vendor-research"
source_file: null
license: null
importance: "high"
relevance: "high"
study_prescience_enum: null
prescience_max: null
prescience_mean: null
prescience_obs_count: 0
status: "missing-source"
length_pages: 100
---

# The Future of ATM (1991, missing source)

> **This is a placeholder page for a missing source document.** Aberdeen Group published a ~100-page report in 1991 authored by Charles Robbins (working under Tom Willmott) arguing that ATM (Asynchronous Transfer Mode) would become the universal networking backbone and desktop standard. The report set the pin for Aberdeen's networking thesis for several years and is referenced indirectly throughout the 1995-1998 networking studies in this archive. The original PDF has not been recovered and is tracked in [`reports/_missing_sources.csv`](https://github.com/shorttack/aberdeen-group-archive/blob/main/reports/_missing_sources.csv) in the source archive.

## What we know

- **Author**: Charles "Charlie" T. Robbins (the report's primary author), working under Tom Willmott (Aberdeen's networking practice lead at the time). Willmott often gets cited externally; per Peter Kastner, Robbins is the correct author of record.
- **Length**: approximately 100 pages
- **Year**: 1991 (exact month unknown)
- **Publisher**: Aberdeen Group
- **Thesis**: ATM would displace Ethernet, FDDI, and Token Ring as the universal backbone and would extend to the desktop, becoming the single converged transport for voice, video, and data.
- **Influence**: This report shaped Aberdeen's ATM coverage from 1991 through approximately 1997, when [[study-1997-bay-networks--switch-node-routing-s-4d9885]] and [[study-networ-1-96462b]] began documenting ATM's failure at the desktop and the rise of Gigabit Ethernet as the campus backbone.

## Why the gap matters

The 1991 Robbins report is the **founding artifact** of Aberdeen's networking thesis. Without it, the archive's networking timeline starts in 1995 mid-thesis-evolution, missing the four years where the original pin was set. Any longitudinal analysis of Aberdeen's ATM-versus-Ethernet position should treat 1991-1994 as a known provenance gap, anchored by this report.

The recovered 1995-2000 studies (see related links below) document the **shift** away from this thesis, not its origin.

## How to recover

If a copy is located (Wayback Machine, ex-Aberdeen colleagues, library archives), ingest it via the standard `archival-ingest` skill and update both `reports/_missing_sources.csv` (mark status `recovered`) and this stub page (replace with the full study page).

## Related (recovered) studies

- [[study-aberdeen-1995-3com-lanplex-2500]] — 1995 product profile, first archive evidence of the Robbins thesis in action (ATM uplinks predicted to ship Q1 1996)
- [[study-aberdeen-1996-mitels-nevadanetworked-voice-data-speeding-toward]] — 1996 voice-data convergence on broadband ATM/SONET
- [[study-aberdeen-1996-frame-relay-access-devices]] — 1996 Frame Relay positioned as edge access, ATM as backbone
- [[study-1997-bay-networks--switch-node-routing-s-4d9885]] — 1997 documentation of ATM's failure at campus/desktop
- [[study-networ-1-96462b]] — 1997 acknowledgment that ATM "failed as end-to-end desktop technology"
- [[study-1998-network-integration-services-report-f75108]] — 1998, the thesis fully retired

## Related technologies

- [[atm]] — Asynchronous Transfer Mode, the subject of this study
- [[atm-networking]] — ATM as a networking architecture (broader technology page)
- [[frame-relay]] — the WAN access technology often positioned alongside ATM in this era
- [[ethernet]] — the technology that ultimately displaced ATM at the desktop and campus

---

_Status: **missing source** — placeholder page generated 2026-05-26 to make the provenance gap visible to RAG and graph queries. See `reports/_missing_sources.csv` for the canonical missing-sources registry._
