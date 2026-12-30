---
title: "True Enterprise Data Knowledge Through Integrated Data Marts"
slug: "study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-enterprise-data-knowledge-integrated-data-marts"
author: "Aberdeen Group"
date: "1996-09-23"
pub_year: 1996
type: "market-study"
subject_domain: "data-warehousing"
methodology: "industry-analysis, field-research, expert-opinion, document-review"
source_file: "1996 True Enterprise Data Knowledge Through Integrated Data Marts mvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.55
prescience_obs_count: 25
---

# True Enterprise Data Knowledge Through Integrated Data Marts


## Overall prescience

- **Overall verdict:** high, average 4.55 of 5 on 11 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.88 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.20 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group argues that the proliferation of standalone departmental data marts—while individually successful—creates enterprise fragmentation, contradictory business rules, and ROI erosion. The study presents an iterative 'integrated data marts' architecture: building subject-specific data marts that feed a common RDBMS-based enterprise warehouse, using high-level industry templates and synchronization methodologies to deliver both business-unit autonomy and enterprise data integrity.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The 1996 Aberdeen Group study examined the challenges posed by the proliferation of standalone departmental data marts, which, while individually successful, led to enterprise fragmentation, contradictory business rules, and eroded ROI [OBS-001]. The research highlighted that most enterprises suffered from inconsistent definitions for basic metrics such as revenue across their systems [OBS-002]. To address these issues, the study proposed an iterative 'integrated data marts' architecture, where subject-specific data marts feed into a common RDBMS-based enterprise warehouse, utilizing high-level industry templates and synchronization methodologies to balance business-unit autonomy with enterprise data integrity [OBS-001].

Key findings emphasized the strategic preference for RDBMS-based architectures over proprietary multidimensional databases, citing the former’s flexibility and integration capabilities while warning that the latter risked proprietary lock-in [OBS-010]. The study identified that standalone data marts were often commandeered by business units to meet short-term objectives, but this approach proved shortsighted and risky due to the potential for contradictory business rules [OBS-011]. Conversely, early attempts at monolithic, top-down enterprise warehouses failed because rapidly changing business dynamics undermined the static models [OBS-012]. The proposed framework required starting with a single-subject data mart, establishing common metrics, and using an iterative roadmap where each successful data mart funded the next [OBS-003].

The study forecasted that the integrated data mart approach, which builds subject-by-subject toward an enterprise warehouse, would prove superior to both standalone and top-down methods [OBS-017]. It also predicted that enterprises abandoning this integrated spirit would squander ROI and become ill-prepared for competitive battles [OBS-019]. Later outcomes confirmed that the hub-and-spoke architecture aligned with Aberdeen’s model became the dominant enterprise BI pattern through the 2000s, while standalone data marts indeed caused the fragmentation warned against [OBS-018]. Additionally, the "data swamp" problem became widespread by 2013-2015 as unmanaged data lakes replicated the fragmentation issues, leading to the emergence of data governance and catalog tools to address these challenges [OBS-020].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-003] Begin with one data mart addressing a single subject area that links into an RDBMS-driven enterprise whole `[ps=5]`
- [OBS-004] Enterprise must work from high-level model and common business metrics before building individual data marts `[ps=5]`
- [OBS-006] Involve end users throughout design; data marts must reflect business drivers embedded in end-user behavior `[ps=5]`
- [OBS-011] Standalone data marts: frequently commandeered by business units; adequately answer short-term objectives but prove shortsighted; risk of contradictory business rules `[ps=5]`
- [OBS-014] Enterprise policy of encouraged fragmentation could be disastrous for the business; competitive disadvantage from incompatible data marts `[ps=5]`
- [OBS-025] Proprietary multidimensional database technologies optimize for domain-specific queries but create proprietary lock-in; RDBMS preferred for enterprise integration `[ps=5]`
- [OBS-005] Use iterative method of building a road map for the enterprise to follow; each data mart funds the next `[ps=4]`
- [OBS-007] Managing synchronization across data marts is critical; requires disciplined ETL and common data stewardship `[ps=4]`
- [OBS-008] Use Rapid Application Deployment to maintain business momentum; demonstrate ROI early to secure continued funding `[ps=4]`
- [OBS-010] Aberdeen advocates RDBMS-based architecture over proprietary multidimensional databases for enterprise data marts; RDBMS provides flexibility and integration path `[ps=4]`
- [OBS-019] Aberdeen: enterprises moving away from integrated spirit will squander ROI and be ill-prepared for competitive battles `[ps=4]`
- [OBS-001] Aberdeen field experience: enterprises that build uncontrolled standalone data marts end up with contradictory business rules and enterprise-crippling data requests `[ps=-1]`
- [OBS-002] Most enterprises have one or more inconsistent definitions for basic enterprise expression 'revenue' across systems `[ps=-1]`
- [OBS-009] NCR, Tandem, and Prism Solutions positioned as providers of industry-specific data warehouse templates and short-term consulting engagements `[ps=-1]`
- [OBS-012] Early attempts at monolithic enterprise-wide warehouses failed due to rapidly changing business dynamics toppling top-down models `[ps=-1]`
- [OBS-013] RDBMS-driven technology is the preferred foundation; parallel-scalable hardware and RDBMS combine to create enterprise-capable warehouse platform `[ps=-1]`
- [OBS-015] Enterprises that followed integrated model begin generating ROI that underwrites subsequent data mart efforts; project-by-project experience creates compounding value `[ps=-1]`
- [OBS-016] IS executives must build data access systems that reflect business drivers embedded in end-user behavior; IT-driven warehouses miss this requirement `[ps=-1]`
- [OBS-017] Aberdeen predicts integrated data mart approach (subject-by-subject building toward enterprise warehouse) will prove superior to standalone or top-down approaches `[ps=-1]`
- [OBS-018] Hub-and-spoke data warehouse architecture (matching Aberdeen's integrated model) became the dominant enterprise BI pattern through 2000s; standalone data marts caused exactly the fragmentation Aberdeen warned about `[ps=-1]`
- [OBS-020] 'Data swamp' problem became widespread by 2013-2015 as unmanaged data lakes replicated exactly the fragmentation Aberdeen warned about; data governance and data catalog tools emerged to address this `[ps=-1]`
- [OBS-021] Aberdeen identifies distinct data mart themes: sales/marketing, financial, manufacturing, supply chain — each requiring subject-specific modeling with common enterprise metrics `[ps=-1]`
- [OBS-022] 'Factory ready' data infrastructure requires: parallel-scalable hardware, RDBMS, ETL tools, and data quality/transformation capabilities before data mart build `[ps=-1]`
- [OBS-023] Data transformation specialists (Prism Solutions et al.) provide critical ETL capabilities; short-term consulting engagements with suppliers a viable jump-start strategy `[ps=-1]`
- [OBS-024] Global trading, global risk assessment, and competitive intelligence needs cited as primary business drivers accelerating data mart adoption in 1996 `[ps=-1]`
