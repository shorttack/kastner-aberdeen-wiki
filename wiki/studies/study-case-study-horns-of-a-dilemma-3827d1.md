---
title: "Case Study: Horns of a Dilemma"
slug: "study-case-study-horns-of-a-dilemma-3827d1"
page_type: "study"
tags: ["type/study", "collection/case-analysis"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "case-study-horns-of-a-dilemma-3827d1"
author: "Bob Sakakeeny"
date: "1997-12-01"
pub_year: 1997
type: "case-analysis"
subject_domain: "enterprise-email"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/19980131054018/http://www.aberdeen.com:80/research/comp/onsite/case2/body.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 3.43
prescience_obs_count: 11
---

# Case Study: Horns of a Dilemma


## Overall prescience

- **Overall verdict:** medium, average 3.43 of 5 on 7 scored claims, scored against searched sources

> This case study examines a European organization’s migration from Novell Global MHS to Microsoft Exchange, including vendor support, implementation difficulties, and recurring problems with NT Server and WINS. It outlines possible responses, including replacing the network backbone, using third-party applications, waiting for a future NT Server release, or adding Novell directory services.


_Published 1997, author **Bob Sakakeeny**, type **case-analysis**._


## Summary

The study examines a European organization’s migration from Novell Global MHS to Microsoft Exchange, analyzing vendor support, implementation difficulties, and recurring issues with NT Server and WINS [Abstract]. The organization, which supported over 20,000 IT users across seven formerly independent divisions, had increased IT budgets to build a global network and messaging system [OBS-001] [OBS-002] [OBS-003]. It initially selected Da Vinci on Global MHS for its universal e-mail implementation, which served over 20,000 users and was viewed by some staff as the only scalable solution [OBS-004] [OBS-005]. However, Microsoft’s Windows 95 became the corporate standard with 12,000 installations, and Microsoft persuaded managers to adopt Exchange for new desktop users [OBS-009] [OBS-010].

The migration encountered significant hurdles, leading the organization to spend $3 million and complete more than half of the transition before senior managers halted it for reassessment [OBS-012]. This pause was triggered by frequent NT Server-related problems, including increased network traffic from Windows 95 behavior and NT Servers that did not scale as advertised [OBS-013] [OBS-014]. Aberdeen judged that the recurring collapse of WINS servers was the primary issue consuming the organization’s time and resources, rather than the e-mail system itself [OBS-015] [OBS-025]. Without intervention, Aberdeen projected that the WINS problem would become a nightmare if the user and server counts doubled from 12,000 users and hundreds of servers [OBS-016].

Aberdeen assessed several potential responses, noting that replacing the NetWare 3.x backbone with NT Server might only slightly reduce the problem because WINS would still be required [OBS-026]. The firm also noted that Novell’s local staff had a reputation for mediocrity and had dropped local support for Global MHS, while Novell announced a move to GroupWise [OBS-006] [OBS-007] [OBS-008]. For the organization to rely on Novell’s directory-services option, Aberdeen judged that Novell needed to prove it could deliver a solid product, remain viable, and provide competent local sales and support [OBS-031]. Meanwhile, the Exchange requirement was helping the organization develop NT Server management expertise for other uses [OBS-011].

Regarding future releases, Aberdeen identified Novell’s next NetWare release as NetWare 5.0, due in mid-1998, and Microsoft’s next NT Server release as NT Server 5.0, due in early 1999 [OBS-019] [OBS-020]. Aberdeen forecasted that the official NT Server 5.0 release with appropriate service packs would not arrive until early 1999 [OBS-029]. Given the organization’s policy of waiting a year after release before installation, Aberdeen judged that waiting for NT Server 5.0 was at least two years away as a viable solution [OBS-030]. Additionally, Aberdeen described Novell and Microsoft IP implementations as not yet pure because they still required older protocols alongside IP [OBS-018], noting that TCP/IP had become the predominant networking protocol [OBS-017].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-018] Aberdeen described Novell and Microsoft IP implementations as not yet pure because they still needed older protocols alongside IP. `[ps=5]`
- [OBS-030] Given the Organization’s policy of waiting a year after release before installation, Aberdeen judged that waiting for NT Server 5.0 was at least two years away as a solution. `[ps=5]`
- [OBS-019] Novell’s next NetWare release was identified as NetWare 5.0, due in mid-1998. `[ps=4]`
- [OBS-020] Microsoft’s next NT Server release was identified as NT Server 5.0, due in early 1999. `[ps=3]`
- [OBS-026] Aberdeen judged that replacing the NetWare 3.x backbone with NT Server might reduce the problem only slightly because WINS would still be required. `[ps=3]`
- [OBS-031] Aberdeen judged that Novell needed to prove it could deliver a solid product, remain viable, and provide competent local sales, support, and service before the Organization could rely on its directory-services option. `[ps=3]`
- [OBS-029] Aberdeen did not expect the official NT Server 5.0 release with the appropriate service packs until early 1999. `[ps=1]`
- [OBS-011] Aberdeen judged that Exchange’s NT Server requirement was helping the Organization develop NT Server management expertise for other uses. `[ps=0]`
- [OBS-015] Aberdeen judged the recurring collapse of WINS servers to be the primary issue consuming the Organization’s time and resources. `[ps=0]`
- [OBS-016] Without action, the Organization’s WINS problem with 12,000 users and hundreds of servers would become a nightmare when both counts doubled. `[ps=0]`
- [OBS-025] Aberdeen judged that the e-mail system itself did not seem to be the cause of the Organization’s current problems. `[ps=0]`
- [OBS-001] The Organization had global IT operations supporting well over 20,000 IT users.
- [OBS-002] The Organization entered the 1990s with seven independent divisions, each with its own IT group and infrastructure.
- [OBS-003] The Organization increased IT budgets to build one global network and global messaging system.
- [OBS-004] The Organization selected Da Vinci on Global MHS for its universal e-mail implementation, which began serving over 20,000 users.
- [OBS-005] Some of the Organization’s IS staff considered Da Vinci on Global MHS the only product set that could scale to meet its growing needs.
- [OBS-006] Aberdeen reports that Novell’s local staff in the Organization’s home country had a reputation for mediocrity.
- [OBS-007] Novell’s local support for Global MHS was dropped, leaving the Organization effectively without local support.
- [OBS-008] Novell announced a move from Global MHS to a WordPerfect product then called GroupWise.
- [OBS-009] Microsoft’s Windows 95 installation on Compaq computers, bundled with Office, became the Organization’s corporate standard, with 12,000 installed.
- [OBS-010] Microsoft persuaded key LOB and IS managers to choose Exchange for new desktop users.
- [OBS-012] The Organization had spent $3 million and completed more than half of its migration to Exchange before senior managers halted it for reassessment.
- [OBS-013] The Organization halted the Exchange migration and agreed to reassess it because NT Server-related problems were occurring frequently.
- [OBS-014] The Organization experienced increased network traffic associated with Windows 95 behavior and NT Servers that did not scale as advertised.
- [OBS-017] TCP/IP had become the predominant networking protocol for communications across networks.
