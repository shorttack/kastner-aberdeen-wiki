---
title: "Sirius: The Case For Web Enablement By Mainframe Upgrade"
slug: "study-sirius-the-case-for-web-enablement-by-ma-5b692e"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "sirius-the-case-for-web-enablement-by-ma-5b692e"
author: "Wayne Kernochan"
date: "1997-09-01"
pub_year: 1997
type: "product-profile"
subject_domain: "mainframe-web-enablement"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19971007155645/http://www.aberdeen.com:80/secure/profiles/1997/sirius1/body.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.33
prescience_obs_count: 6
---

# Sirius: The Case For Web Enablement By Mainframe Upgrade


## Overall prescience

- **Overall verdict:** high, average 4.33 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.73 over 11 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.82 over 11 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen argues that enterprises should generally Web-enable business-critical mainframe applications in place rather than migrate or rewrite them for Web servers. It assesses CGI and Internet middleware, then describes IBM Net.data and Sirius Software’s Janus Web Server as options for connecting Web applications to existing mainframe systems.


_Published 1997, author **Wayne Kernochan**, type **product-profile**._


## Summary

The study examines strategies for connecting mainframe applications to the Web, arguing that enterprises should generally Web-enable existing business-critical mainframe applications in place rather than migrating or rewriting them for Web servers [OBS-021]. It assesses Common Gateway Interface (CGI) and Internet middleware options, specifically describing IBM Net.data and Sirius Software’s Janus Web Server as methods for connecting Web applications to legacy mainframe systems [OBS-021].

Key findings indicate that the rise of the Internet paradoxically made it easier to retain and Web-enable mainframe applications rather than replace them [OBS-022]. The analysis concludes that migrating or rewriting applications results in systems that are less scalable and robust than the original mainframe versions [OBS-023]. Furthermore, Aberdeen judges that migrating performance-critical applications demands more effort and yields worse performance, scalability, and robustness compared to in-place upgrades [OBS-001]. In-place Web-enablement is presented as a cost-effective solution that minimizes impact on the production environment [OBS-026].

The report identifies significant limitations in alternative technologies, noting that CGI adds unnecessary CPU overhead by handling transactions as separate request-reply interactions without state [OBS-003]. CGI is also described as lacking data-aware interfaces and established transaction-processing monitor scaling features, creating substantial implementation work for developers [OBS-004]. Industry solutions based on CGI are reported to be server scalability bottlenecks, particularly for data access [OBS-005]. Additionally, Web middleware alternatives to CGI are judged to be immature, not robust, and difficult to scale [OBS-006].

Regarding Microsoft-specific technologies, the study notes that Internet Information Services (IIS) lacks the developer support and load-balancing scalability of a transaction-processing monitor [OBS-007]. Wolfpack is described as not widely available and targeted at less complex applications than typical business-critical mainframe systems [OBS-008]. Microsoft Application Server is said to offer limited load balancing that requires developer programming and is not yet widely deployed [OBS-009].

The material contains forecasts regarding the availability of integrated software suites and the difficulty of migration projects. Aberdeen forecasts that a fully integrated suite of mainframe-class Microsoft-related products is unlikely to be available within the next 1½ to 2 years [OBS-010]. The study also expects that developing migrated or rewritten mainframe applications will take longer and be harder than anticipated [OBS-014]. Furthermore, it expects that migrated performance-critical applications will often perform worse than on mainframes, potentially to the point of being unusable [OBS-015].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-021] Upgrade in place — web-enable mainframe application while keeping it on mainframe `[ps=5]`
- [OBS-024] Product expected to improve and gain adoption for mainframe web-enablement `[ps=5]`
- [OBS-022] Paradoxically positive — made it easier to keep and web-enable mainframe apps rather than replace them `[ps=4]`
- [OBS-023] Migration or rewriting results in applications that are less scalable and robust than original mainframe apps `[ps=4]`
- [OBS-025] Senior IS managers should reconsider rewriting or migrating mainframe apps; use new mainframe-software tools to web-enable in place `[ps=4]`
- [OBS-026] In-place web-enablement offers cost-effective Internet connectivity with minimal impact on production environment `[ps=4]`
- [OBS-001] Aberdeen judges that migrating performance-critical mainframe applications can demand more effort and produce worse performance, scalability, and robustness than upgrading them in place.
- [OBS-002] Aberdeen reports that testing a Year-2000 conversion can take over a year.
- [OBS-003] Aberdeen judges that CGI uses more CPU time than necessary and adds overhead because it handles transactions as separate request-reply interactions without state between them.
- [OBS-004] Aberdeen judges that CGI lacks data-aware interfaces and established TP-monitor scaling features, leaving developers with substantial implementation work.
- [OBS-005] Aberdeen reports that ISVs developing Web solutions describe CGI-based applications as server scalability bottlenecks, especially for data access.
- [OBS-006] Aberdeen judges that Web middleware alternatives to CGI are immature, not robust, and difficult to scale.
- [OBS-007] Aberdeen says IIS has shown cost-effective scalability in some cases but lacks the developer support and load-balancing scalability of a TP monitor.
- [OBS-008] Aberdeen says Wolfpack is not widely available and targets less complex applications than typical business-critical mainframe applications.
- [OBS-009] Aberdeen says Microsoft Application Server offers limited load balancing that developers must program, and is not yet widely deployed.
- [OBS-010] Aberdeen forecasts that a fully integrated suite of mainframe-class Microsoft-related products is unlikely to be available in the next 1½-2 years.
- [OBS-011] Aberdeen warns that supplier-specific middleware may have difficulty handling enterprise software from other suppliers, including access to mainframe applications.
- [OBS-012] Aberdeen judges that non-Microsoft middleware components and functions have not been fully integrated or field-tested together for large-scale enterprise use.
- [OBS-013] Aberdeen says the best way to partition applications across servers or between client and server in new Internet architectures remains unclear.
- [OBS-014] Aberdeen expects development of migrated or rewritten mainframe applications to take longer and be harder than expected.
- [OBS-015] Aberdeen expects migrated performance-critical applications often to perform worse than on mainframes, potentially to the point of being unusable.
- [OBS-016] Aberdeen says Year-2000 efforts have produced a market in field-proven tools for upgrading mainframe applications.
- [OBS-017] Aberdeen says IBM Net.data supports dynamic Web access to or updates of backend database information through HTML/SQL-based macros.
- [OBS-018] Aberdeen says Net.data provides native database access and APIs and development tools for several server-side languages.
- [OBS-019] Aberdeen says Janus Web Server extends Model 204 to provide browser access to its databases and an API for Model 204 User Language developers.
