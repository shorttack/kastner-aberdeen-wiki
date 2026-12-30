---
title: "Microsoft SQL Server (Sybase SQLServer)"
slug: "microsoft-sql-server"
page_type: "technology"
tags: ["type/technology", "category/relational-database", "era/1988-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "microsoft-sql-server"
category: "relational-database"
vendor: "Microsoft Corporation"
era: "1988-present"
lifecycle_at_study: "emerging"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'Microsoft SQL Server is actively developed and supported. SQL Server 2022 is the current major release. Mainstream support continues through 2028.', 'source': 'https://learn.microsoft.com/en-us/sql/sql-server/end-of-support/sql-server-end-of-life-overview'}"
occurrence_count: 22
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 16
---

# Microsoft SQL Server (Sybase SQLServer)

> Growing >50% annually; majority share of Windows NT DBMS market; bundled with Microsoft Back Office; lacks row-level locking and object support in 6.5


## Summary

Microsoft SQL Server originated as Sybase SQLServer, a product that Microsoft remarketed after Sybase positioned itself as a client-server advocate ([[study-nti-5-development-toolsets-0e71c5|OBS-008]]). By the mid-1990s, Microsoft had established itself as the largest DBMS supplier in unit sales, driven by an overall growth rate of 25% ([[study-jungle-1-5-675c58|OBS-031]]). During this same period, the company was recognized as an emerging enterprise RDBMS supplier and was included in buying guides ([[study-aberdeen-1996-distributed-open-rdbms-buying-guide|OBS-009]]).

The technology saw significant adoption at the workgroup and department levels, steadily picking up steam between 1995 and 1996 ([[study-informix-dsa-presentation-2-8d5fa3|OBS-002]]). In terms of market share, 1995 deployments consisted of 50% MS SQL Server, compared to 30% Sybase, 10% IBM DB2, 5% Oracle, and 5% other platforms ([[study-aberdeen-1996-flexiinternational-software-financial-acumen-technology|OBS-004]]). This momentum continued into 1997, with annual revenue growth exceeding 50% ([[study-dbmspr~1-7c854e|OBS-007]]).

Performance benchmarks highlighted the product's capabilities on specific hardware. In 1995, Microsoft SQL Server demonstrated excellent performance on DEC Alpha systems, achieving 2,800 tpm_C with only three CPUs, which was noted as leading in price/performance ([[study-inforx95-3-9a45fe|OBS-030]]). This result was reiterated as 2,800 tpm_C on DEC Alpha with good scalability, though the product lacked MPP capabilities and had modest scalability overall ([[study-jungle-1-5-675c58|OBS-033]]). A separate 1996 benchmark on a Compaq ProLiant 5000 running NT with a 4-way Microsoft SQL Server configuration achieved 6,671 tpmC at a cost of $90/tpmC ([[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth|OBS-002]]).

Regarding high-availability features, NT Server clustering was expected to emerge in 1996 and thrive in 1997, with vendors such as Compaq, Tandem, and DEC involved ([[study-informix-dsa-presentation-2-8d5fa3|OBS-004]]). However, the specific status of NT clustering in 1997 remained unknown in the available records ([[study-informix-dsa-presentation-2-8d5fa3|OBS-005]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- NT Server clustering will emerge in 1996, thrive in 1997 (Compaq+Tandem; DEC) `[ps=4]` — [[study-informix-dsa-presentation-2-8d5fa3]]
- Modest scalability; no MPP; good on Alpha `[ps=3]` — [[study-jungle-6-7af8b7]]
- Well-positioned as client-server advocate; SQLServer remarketed by Microsoft `[ps=3]` — [[study-nti-5-development-toolsets-0e71c5]]
- 6,671 tpmC at $90/tpmC (NT, 4-way, Microsoft SQL Server) `[ps=0]` — [[study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth]]
- Emerging enterprise RDBMS supplier; included in buying guide `[ps=0]` — [[study-aberdeen-1996-distributed-open-rdbms-buying-guide]]
- 50% MS SQL Server, 30% Sybase, 10% IBM DB2, 5% Oracle (+ 5% other) `[ps=0]` — [[study-aberdeen-1996-flexiinternational-software-financial-acumen-technology]]
- Aberdeen judges that the Microsoft solution provided major cost advantages in product licensing and ongoing support. `[ps=0]` — [[study-adps-customer-service-solution-timing-an-b809b4]]
- Aberdeen identifies administration cost as a major factor in ADP's decision. `[ps=0]` — [[study-adps-customer-service-solution-timing-an-b809b4]]
- Aberdeen judges that SQL Server, as part of Microsoft BackOffice, had advantages over Oracle given ADP's existing staff and estimates of the effort needed to manage each solution. `[ps=0]` — [[study-adps-customer-service-solution-timing-an-b809b4]]
- >50% annual revenue growth `[ps=0]` — [[study-dbmspr~1-7c854e]]
- unknown `[ps=0]` — [[study-informix-dsa-presentation-2-8d5fa3]]
- Excellent performance on DEC Alpha @ 2,800 tpm_C `[ps=0]` — [[study-inforx95-3-9a45fe]]
- Largest DBMS supplier in unit sales `[ps=0]` — [[study-jungle-1-5-675c58]]
- Overall growth 25% `[ps=0]` — [[study-jungle-1-5-675c58]]
- 2,800 tpm_C on DEC Alpha with only 3 CPUs; leading price/performance `[ps=0]` — [[study-jungle-1-5-675c58]]
- Steadily picking up steam at workgroup/department level `[ps=-1]` — [[study-informix-dsa-presentation-2-8d5fa3]]
- Microsoft entered the database market by inheriting Sybase's product through a 1988 partnership, not by building its own. — [[study-2026-kastner-microsoft-accidental-empire]]
- By 1994-1995 Microsoft led database suppliers in unit sales, not revenue. Units predicted the later outcome better than revenue did. — [[study-2026-kastner-microsoft-accidental-empire]]
- ADP chose Microsoft SQL Server rather than Oracle as the database engine for ACCESS. — [[study-adps-customer-service-solution-timing-an-b809b4]]
- Implementation timing, distributed architecture, platform choices, and application choices influenced ADP's database decision. — [[study-adps-customer-service-solution-timing-an-b809b4]]
