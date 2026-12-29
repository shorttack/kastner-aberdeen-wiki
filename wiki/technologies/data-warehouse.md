---
title: "Data Warehouse / Business Intelligence"
slug: "data-warehouse"
page_type: "technology"
tags: ["type/technology", "category/analytical-architecture", "era/1990s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "data-warehouse"
category: "analytical-architecture"
vendor: "multiple (Teradata, Red Brick, others)"
era: "1990s-present"
lifecycle_at_study: "active-strategy-trend"
lifecycle_current: "evolved-to-data-lakehouse"
occurrence_count: 20
prescience_max: 5.0
prescience_mean: 3.79
prescience_obs_count: 40
---

# Data Warehouse / Business Intelligence

> Largest aggregation of data and metadata in enterprise; limitations: performance at large size; query-only; data fiefdom resistance; daily refresh constraint; all major DB suppliers support


## Summary

Data warehousing emerged in the early 1990s as a strategic infrastructure component designed to integrate legacy and client-server data for decision support ([[study-ca-infrastructure-speech-chaos-or-cosmos-9cdfb1|OBS-011]]). By 1991, data was viewed as a competitive asset rather than merely an operational record, with faster analysis of customer behavior and market trends providing sustainable advantages ([[study-volume-1-ch07-founding-aberdeen-1988-1997|OBS-043]]). The technology was identified as a specific infrastructure layer warranting architectural attention by 1998 ([[study-ca-infrastructure-speech-chaos-or-cosmos-9cdfb1|OBS-011]]). Early adoption faced challenges, including inconsistent revenue definitions across systems ([[study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts|OBS-002]]) and the failure of monolithic, top-down enterprise-wide models due to rapidly changing business dynamics ([[study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts|OBS-012]]). Consequently, the focus shifted from whether to build a warehouse to when, with a recommendation to establish common business metrics before constructing individual data marts ([[study-data-warehouse-2-years-later-cause-1994-721bb1|OBS-002]]) ([[study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts|OBS-004]]).

Adoption accelerated through the mid-1990s, reaching mainstream status by 1995 ([[study-software-market-safegu~1-ea7453|OBS-014]]). Large retailers, such as Safeway, utilized data warehouses as strategic infrastructure to consolidate point-of-sale, supplier, and inventory data, which improved purchasing negotiations, promotions, and inventory costs ([[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015|OBS-012]]) ([[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015|OBS-013]]). The insurance industry also adopted the technology to manage large underwriting, actuarial, claims, and regulatory data stores, moving away from slow, batch-oriented mainframe systems ([[study-199x-us-insurance-industry-overview-saga-6ce857|OBS-015]]) ([[study-199x-us-insurance-industry-overview-saga-6ce857|OBS-020]]). By 2000, enterprise data warehouses were standard across the Fortune 1000, with the industry generating over $5 billion in annual revenue by 1999 ([[study-data-warehouse-2-years-later-cause-1994-721bb1|OBS-006]]).

Key vendors included Teradata, Red Brick, IBM, Microsoft, Oracle, and Sybase, all of which offered extensive data warehousing support by 2003 ([[study-aberdeen-eii-2003-ea3f1a|OBS-029]]) ([[study-data-warehouse-2-years-later-cause-1994-721bb1|OBS-006]]). The market for Computer-Integrated Systems (CIS) and Data Knowledge grew rapidly within the Enterprise Business Applications sector ([[study-1999pr~1-c5516b|OBS-007]]). In 1999, the data warehouse market size was estimated at $984 million, with a projected compound annual growth rate of 27% to reach $2.016 billion by 2002 ([[study-data-know-69ab04|OBS-011]]). Aberdeen expected information demand to rise threefold to fivefold by the late 1990s, positioning complex decision support systems as a major commercial hurdle ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-027]]).

A forecast made in 1994 stated that all companies would build a data warehouse within five years ([[study-data-warehouse-2-years-later-cause-1994-721bb1|OBS-001]]). By the 2020s, cloud data warehouses dominated the landscape, with platforms such as Snowflake, Google BigQuery, Amazon Redshift, and Databricks becoming multi-billion-dollar solutions ([[study-data-warehouse-2-years-later-cause-1994-721bb1|OBS-007]]). The technology's lifecycle has since evolved into the data lakehouse model [Lifecycle]. Historical analysis notes that a circa-1991 slide by Kastner depicted an AI-driven analysis model, predating modern big data and AI/ML terminology by two decades ([[study-volume-1-ch07-founding-aberdeen-1988-1997|OBS-081]]). Additionally, expert testimony in litigation, such as the Safeway v. Consonus case, helped establish the value of enterprise data warehouses in legal contexts ([[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015|OBS-019]]) ([[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015|OBS-009]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Enterprise must work from high-level model and common business metrics before building individual data marts `[ps=5]` — [[study-aberdeen-1996-enterprise-data-knowledge-integrated-data-marts]]
- A data warehouse is often the first client/server application that institutions attempt. `[ps=5]` — [[study-data-warehouse-2-years-later-cause-1994-721bb1]]
- Data becoming a strategic asset, not merely an operational record. Enterprises analyzing customer behavior/market trends faster than competitors had sustainable advantages. Kastner has a circa-1991 slide of today’s AI-driven analysis model. `[ps=5]` — [[study-volume-1-ch07-founding-aberdeen-1988-1997]]
- By mid-1990s, data warehouses had become strategic infrastructure for large retailers, consolidating POS, supplier, and inventory data for analytical decision-making. `[ps=5]` — [[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015]]
- Better analytical capability translated directly into better purchasing negotiations, more effective promotions, and reduced inventory costs — all affecting margins in a thin-margin business. `[ps=5]` — [[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015]]
- Aberdeen expects information demand to rise threefold to fivefold by the late 1990s, making complex DSS the next major commercial hurdle. `[ps=4]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- Insurance demands large underwriting, actuarial, claims, and regulatory data stores, making data warehousing a natural fast-growing capability `[ps=4]` — [[study-199x-us-insurance-industry-overview-saga-6ce857]]
- Aberdeen built a data warehousing practice before most enterprises knew what a data warehouse was. `[ps=4]` — [[study-volume-1-ch07-founding-aberdeen-1988-1997]]
- The question for corporations and higher education is not simply whether to build a warehouse, but when. `[ps=3]` — [[study-data-warehouse-2-years-later-cause-1994-721bb1]]
- High — query intensive, primarily sequential reads; cost-per-GB compelling `[ps=3]` — [[study-mid-line-storage-white-paper-06-13-03-3-7a2c62]]
- Kastner has a circa-1991 slide depicting today’s AI-driven analysis model, predating the big data and AI/ML terminology by two decades. `[ps=3]` — [[study-volume-1-ch07-founding-aberdeen-1988-1997]]
- Case put a value on an enterprise data warehouse in terms a court could understand and apply — described as the fundamental contribution of expert testimony. `[ps=3]` — [[study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015]]
- All companies will build [a data warehouse] in the next five years. `[ps=2]` — [[study-data-warehouse-2-years-later-cause-1994-721bb1]]
- Data warehousing is reaching mainstream `[ps=2]` — [[study-software-market-safegu~1-ea7453]]
- [DEFERRED] `[ps=0]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- $984 million; CAGR 27% to $2.016B by 2002 `[ps=0]` — [[study-data-know-69ab04]]
- Two years ago, ASU initiated a project that brought together student, financial and human resources data in an integrated data warehouse. `[ps=0]` — [[study-data-warehouse-2-years-later-cause-1994-721bb1]]
- CAUSE merged with Educom on 1998-07-01 to form EDUCAUSE; represents consolidation of higher-ed IT professional associations `[ps=0]` — [[study-data-warehouse-2-years-later-cause-1994-721bb1]]
- 60% `[ps=0]` — [[study-mid-line-storage-white-paper-06-13-03-3-7a2c62]]
- Representative Aberdeen report: ‘Which data warehouse architecture fits your requirements?’ `[ps=0]` — [[study-volume-1-ch07-founding-aberdeen-1988-1997]]
