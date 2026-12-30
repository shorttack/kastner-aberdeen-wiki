---
title: "Mainframe Software Upgrade: Evolution, Not Revolution"
slug: "study-mainframe-software-upgrade-evolution-not-b33b03"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "mainframe-software-upgrade-evolution-not-b33b03"
author: "Wayne Kernochan"
date: "1997-09-01"
pub_year: 1997
type: "product-profile"
subject_domain: "mainframe-software-upgrade"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19971007155719/http://www.aberdeen.com:80/secure/profiles/1997/sirius2/body.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.06
prescience_obs_count: 19
---

# Mainframe Software Upgrade: Evolution, Not Revolution


## Overall prescience

- **Overall verdict:** medium, average 4.06 of 5 on 18 scored claims, scored against searched sources

> Aberdeen argues that enterprises should upgrade business-critical mainframe applications in place rather than routinely migrate, rewrite, or replace them. It compares the risks of client-server and Internet architectures with the capabilities of mainframe upgrade tools and profiles IBM Net.data, DB2 Connect, and Sirius Software’s Janus products.


_Published 1997, author **Wayne Kernochan**, type **product-profile**._


## Summary

The 1997 study by Wayne Kernochan examines the strategic options for handling business-critical mainframe applications, arguing that enterprises should upgrade these systems in place rather than routinely migrating, rewriting, or replacing them [Abstract]. The analysis compares the risks associated with client-server and Internet architectures against the capabilities of mainframe upgrade tools, specifically profiling IBM Net.data, DB2 Connect, and Sirius Software’s Janus products [Abstract]. Aberdeen advises IS departments to reassess plans to rewrite or replace performance-critical applications and instead consider in-place upgrades [OBS-003].

Key findings indicate that upgrading in place involves less change and fewer problems than migrating or rewriting an application [OBS-007]. Aberdeen judges that technology trends favor in-place upgrades, which are more feasible than ever due to better tools, supplier support for newer architectures, and integration solutions [OBS-001][OBS-022]. Conversely, the study asserts that migrating or rewriting performance-critical applications is harder and often results in server applications with weaker performance, scalability, and robustness [OBS-002]. Maintaining legacy applications without upgrading them creates compounding maintenance, opportunity, and inefficiency costs [OBS-005].

The report highlights significant barriers in alternative architectures, judging that client-server and Internet architectures have less robust upgrade tools and barriers to scaling data-intensive applications [OBS-011]. Internet application tools and middleware were deemed not sufficiently experienced, robust, or scalable for data-intensive applications [OBS-014]. Additionally, Microsoft-related middleware was judged not to match mainframe transaction processing monitors in robustness or scalability [OBS-016], and non-Microsoft Internet solutions were found to have unresolved scalability or robustness problems [OBS-018].

Aberdeen issued several forecasts regarding the outcomes of migration strategies. The firm expected that most or all migrations or rewrites of business-critical mainframe applications would fall short of expectations [OBS-019]. It further expected that migrated or rewritten applications would be less robust than their mainframe versions due to potential errors and less robust server middleware [OBS-020]. Performance was also expected to degrade, with migrated applications often performing worse than their mainframe counterparts, potentially to the point of being unusable [OBS-021].

Regarding specific technology timelines, Aberdeen expected that a fully integrated suite of mainframe-class Microsoft products would be unlikely to be available in the next 1½ to 2 years [OBS-017]. The study also noted that Year-2000 windowing fixes could require later pivot-point revisions and add future maintenance burdens [OBS-006], while conversion testing for Year-2000 issues could take over a year [OBS-010]. For specific environments like Model 204, upgrading with Janus Web Server was judged preferable to migrating or rewriting using CGI or other Web-server mechanisms [OBS-027].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-003] Aberdeen advises IS to reassess plans to rewrite or replace performance-critical mainframe applications and consider upgrading them in place. `[ps=5]`
- [OBS-004] Aberdeen identifies better application information, better upgrade or migration tools, and flexible development processes as keys to effective application evolution. `[ps=5]`
- [OBS-005] Aberdeen judges that maintaining legacy applications without upgrading them creates maintenance, opportunity, and inefficiency costs that can compound over time. `[ps=5]`
- [OBS-007] Aberdeen judges that upgrading in place involves less change and fewer problems than migrating or rewriting an application. `[ps=5]`
- [OBS-015] Aberdeen advises against using CGI to build scalable, robust applications. `[ps=5]`
- [OBS-022] Aberdeen judges that in-place mainframe application upgrades are more feasible than ever because of better tools, supplier support for newer architectures, and integration solutions. `[ps=5]`
- [OBS-028] Aberdeen advises using mainframe-software upgrade tools as part of an overall application-evolution strategy to give IS more flexibility in selecting which applications to evolve. `[ps=5]`
- [OBS-029] Aberdeen recommends that senior IS managers pursue a software-evolution strategy that upgrades business-critical mainframe applications in place. `[ps=5]`
- [OBS-001] Aberdeen judges that technology trends are favoring in-place upgrades of mainframe applications. `[ps=4]`
- [OBS-018] Aberdeen judges that non-Microsoft Internet solutions also have unresolved scalability or robustness problems, including unintegrated or untested technologies and unclear application partitioning. `[ps=4]`
- [OBS-027] Aberdeen judges that upgrading Model 204 with Janus Web Server is preferable to migrating or rewriting it using CGI or another Web-server mechanism. `[ps=4]`
- [OBS-002] Aberdeen judges that migrating or rewriting performance-critical applications is harder than upgrading them, and that the resulting server application often has weaker performance, scalability, and robustness. `[ps=3]`
- [OBS-011] Aberdeen judges that client-server and Internet architectures have barriers to scaling data-intensive applications and less robust upgrade tools than mainframes. `[ps=3]`
- [OBS-014] Aberdeen judges that Internet application tools and middleware are not yet sufficiently experienced, robust, or scalable for data-intensive applications. `[ps=3]`
- [OBS-016] Aberdeen judges that Microsoft-related middleware does not match mainframe TP monitors in robustness or scalability. `[ps=3]`
- [OBS-019] Aberdeen expects most or all migrations or rewrites of business-critical mainframe applications to fall short of expectations. `[ps=3]`
- [OBS-020] Aberdeen expects migrated or rewritten applications to be less robust than their mainframe versions because errors may arise and server middleware is not yet as robust. `[ps=3]`
- [OBS-021] Aberdeen expects migrated or rewritten applications often to perform worse than their mainframe versions, potentially to the point of being unusable. `[ps=3]`
- [OBS-017] Aberdeen expects that a fully integrated suite of mainframe-class Microsoft products is unlikely to be available in the next 1½-2 years. `[ps=0]`
- [OBS-006] Aberdeen reports that Year-2000 windowing fixes can require later pivot-point revisions and add future maintenance burdens.
- [OBS-008] Aberdeen reports that moving customized mainframe applications can require substantial code rewriting, take months or years, and introduce errors.
- [OBS-009] Aberdeen reports that migration of some Model 204 and similarly integrated application environments tends to require moving all associated applications if their data is moved.
- [OBS-010] Aberdeen reports that Year-2000 conversion testing can take over a year.
- [OBS-012] Aberdeen reports that client-server applications can become difficult to maintain or upgrade, reducing their robustness and scalability.
- [OBS-013] Aberdeen reports that screen scrapers can provide a remote procedure call mechanism for in-place client-server enablement with relatively little additional code.
