---
title: "Evaluating System/36 Migration Strategies"
slug: "study-aberdeen-1996-evaluating-system36-migration-strategies"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-evaluating-system36-migration-strategies"
author: "Aberdeen Group"
date: "1996-09-01"
pub_year: 1996
type: "white-paper"
subject_domain: "midrange-computer-migration-IBM"
methodology: "field-research, industry-analysis, competitive-profiling, document-review"
source_file: "1996 Evaluating Stemem:36 migration stratagies wp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.15
prescience_obs_count: 30
---

# Evaluating System/36 Migration Strategies


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.76 over 29 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.55 over 29 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> This Aberdeen Group White Paper (September 1996) evaluates four migration strategies for IBM System/36 owners: stay put, migrate to Advanced 36, migrate to AS/400, or migrate to Windows NT PC-LAN. Based on interviews with System/36 owners and a five-criteria decision framework (capital cost, operating cost, MIS transition cost, business disruption, supplier support), Aberdeen recommends migrating to the Advanced 36 as clearly the best choice for the vast majority of owners. The study documents the Year 2000 compliance imperative and provides detailed cost tables for 10-user and 20-user configurations across all options.


_Published 1996, author **Aberdeen Group**, type **white-paper**._


## Summary

The 1996 Aberdeen Group white paper evaluated four migration strategies for IBM System/36 owners: staying with the existing system, migrating to Advanced 36, moving to AS/400, or shifting to Windows NT PC-LAN [Abstract]. The study utilized a five-criteria decision framework encompassing capital cost, operating cost, MIS transition cost, business disruption, and supplier support to assess these options [Abstract]. Based on interviews with System/36 owners, the analysis aimed to determine the most viable path for organizations facing an aging infrastructure [Abstract].

Aberdeen recommended migrating to the Advanced 36 as the best choice for the vast majority of owners, citing it as superior across key metrics such as lowest capital cost, lowest operating cost, and least disruptive business operations [OBS-020]. The Advanced 36 was rated best for MIS transition costs, allowing for a one-day migration via TDL, whereas PC-LAN options were deemed unacceptable due to the inability to reuse existing skills or data [OBS-017]. While AS/400 received the highest rating for responsive supplier support, the Advanced 36 was viewed as a transitional bridge platform, with Aberdeen advising owners to migrate within 12 months and subsequently plan for a move to OS/400 to ensure Year 2000 compliance [OBS-023].

The study forecasted that the AS/400 division would remain IBM’s most profitable hardware unit with significant long-term support, a prediction that proved highly accurate as the platform evolved into iSeries, System i, and IBM Power Systems, remaining actively used through 2026 [OBS-025]. Regarding the Advanced 36, Aberdeen predicted its role as a temporary bridge to OS/400; this outcome materialized as IBM withdrew the Advanced 36 from marketing by 2000, and owners who had migrated to it subsequently moved to AS/400 solutions [OBS-024]. The report also predicted that most System/36 applications would become dysfunctional well before January 1, 2000, due to two-digit year fields and forecasting limitations [OBS-027].

These Year 2000 compliance forecasts proved accurate, as the deadline forced a near-total drop in the System/36 installed base by 2000 [OBS-028]. The urgency of the Y2K issue validated Aberdeen’s migration recommendations, with IBM achieving a migration rate of over 90% to AS/400 solutions [OBS-028]. The study noted that while many owners were satisfied with their stable platforms, they universally recognized the need to migrate due to the collapsing external support ecosystem and the rapid decline of the System/36 installed base, which fell by more than 50% between 1992 and 1996 [OBS-022].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-025] AS/400 division is IBM's most profitable hardware division; IBM will be supporting AS/400 for a significant time to come; resellers and software developers still working on new products `[ps=5]`
- [OBS-026] AS/400 evolved to iSeries (2000), System i (2006), IBM Power Systems running IBM i (2008-present); still actively used and developed in 2026 — 30+ years after this prediction; prediction proved highly accurate `[ps=5]`
- [OBS-003] Installed base declining at a rate in excess of 20% per year; even third-parties finding support less profitable `[ps=4]`
- [OBS-011] Entry level AS/400 around $8,000; initially comparable to Advanced 36 but may need larger configuration due to SSP Environment performance degradation `[ps=4]`
- [OBS-013] OS/400 Version 3 Release 6 and Version 3 Release 7 are Year 2000 compliant; growing number of AS/400 applications also Year 2000 compliant `[ps=4]`
- [OBS-021] PC-LAN migration may be appropriate for those automating for the first time; it is not practical for System/36 owners who cannot afford to build new IT infrastructure from scratch `[ps=4]`
- [OBS-022] Majority of System/36 owners prefer NOT to migrate due to high satisfaction with stable platform; yet universally say 'it is time to move' due to external support ecosystem collapse `[ps=4]`
- [OBS-024] IBM withdrew Advanced 36 from marketing by 2000; Advanced/36 Machine support removed in OS/400 V4R5; System/36 owners who migrated to Advanced 36 then migrated to AS/400 as predicted; prediction proved accurate `[ps=4]`
- [OBS-030] System/36 hardware design and operating system underlying architecture is over 20 years old; has natural limitations compared to more modern systems `[ps=4]`
- [OBS-012] AS/400 can function as application server, PC server (with data auto-inserted into PC spreadsheets), printer server, fax server, Internet gateway, and data warehouse `[ps=3]`
- [OBS-014] Most System/36 applications will become dysfunctional well before January 1, 2000 — forecasting and planning use future dates starting years ahead; SSP Year 2000 compliant apps very hard to find `[ps=3]`
- [OBS-023] Aberdeen recommends migrating to Advanced 36 within 12 months then planning for eventual move to OS/400 for Year 2000 compliant applications `[ps=3]`
- [OBS-028] Y2K compliance deadline proved real; System/36 installed base dropped to near zero by 2000; IBM's 90%+ migration rate to AS/400 solutions validated both the urgency and Aberdeen's migration recommendation `[ps=3]`
- [OBS-015] Priority #1 for System/36 owners; Advanced 36 rated Best, AS/400 Acceptable, PC-LAN Unacceptable `[ps=2]`
- [OBS-017] Priority #3; Advanced 36 rated Best (1-day migration via TDL), AS/400 Acceptable, PC-LAN Unacceptable (cannot reuse any S/36 skills or data) `[ps=2]`
- [OBS-018] Priority #4; Advanced 36 rated Best (same apps, same users, max 3-day cutover), AS/400 Acceptable, PC-LAN Unacceptable (all new processes) `[ps=2]`
- [OBS-019] Priority #5; AS/400 rated Best (multi-billion dollar IBM division), Advanced 36 Acceptable (IBM direct support), PC-LAN Unacceptable (local dealers, hourly billing, no accountability) `[ps=2]`
- [OBS-020] Advanced 36 is clearly the best choice for the vast majority of current System/36 owners; all former System/36 owners interviewed who chose Advanced 36 were extremely happy `[ps=2]`
- [OBS-027] Most System/36 applications will become dysfunctional well before January 1, 2000 due to two-digit year fields and forecasting date ranges `[ps=2]`
- [OBS-016] Priority #2; Advanced 36 rated Best, AS/400 Acceptable, PC-LAN Unacceptable `[ps=1]`
- [OBS-001] Declined from approximately 87,000 sites (1992) to projected 42,000 sites (1996) — decline of more than 50% in four years `[ps=0]`
- [OBS-002] Over 90% of System/36 sites that migrated in 1995 moved to AS/400 solutions — mainly the Advanced 36 `[ps=0]`
- [OBS-004] Hardware: $24,125; Systems software: $9,690; Basic accounting package: ~$12,500 (additional) `[ps=0]`
- [OBS-005] Hardware: $40,875; Systems software: $15,040; Basic accounting package: $22,500 `[ps=0]`
- [OBS-006] $10,000 per year to manage, maintain, and upgrade a Windows NT Server + $1,000 per year for each attached PC `[ps=0]`
