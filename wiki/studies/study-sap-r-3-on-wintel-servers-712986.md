---
title: "SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question"
slug: "study-sap-r-3-on-wintel-servers-712986"
page_type: "study"
tags: ["type/study", "collection/benchmark"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "sap-r-3-on-wintel-servers-712986"
author: "Aberdeen Group"
date: "1997-03-01"
pub_year: 1997
type: "benchmark"
subject_domain: "enterprise-resource-planning-ERP"
methodology: "benchmarking, industry-analysis"
source_file: "1997 SAP R_3 on Wintel Servers perf-pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 2.65
prescience_obs_count: 23
---

# SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.74 over 23 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.78 over 23 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group analyzes SAP R/3 Standard Application Benchmark results on Windows NT / Intel (Wintel) servers, comparing performance and price-performance against Unix alternatives. The study reviews three SAP-certified SD benchmarks from Data General and Hewlett Packard (900+ concurrent users; 4,717 SAPS peak), assesses NT's readiness for mid-range enterprise deployments of 250-500 concurrent users, and predicts that NT will challenge Unix at all performance levels within 12-18 months. Aberdeen recommends organizations with up to 500 concurrent users consider Wintel deployments while cautioning that SQL Server lags Oracle by less than 20% for mid-range use cases.


_Published 1997, author **Aberdeen Group**, type **benchmark**._


## Top observations

- 100 SAPS = 2000 order line items fully processed per hour = 6000 dialogue steps + 2400 SAP transactions `[ps=5]`
- Wintel confirmed as viable enterprise platform for mid-range SAP; organizations should evaluate for deployments under 500 users `[ps=5]`
- <2 second average response time standard for all published SAP benchmarks `[ps=5]`
- Microsoft SQL Server has gained sufficient scalability into mid-range; viable alternative for many medium-sized R/3 NT implementations `[ps=5]`
- SQL Server became leading database for SAP NT deployments by 2000; closed performance gap as predicted `[ps=5]`
- Wintel with SQL Server: 35-50% of Unix absolute throughput at 1/4 to 1/10 the cost `[ps=4]`
- Windows 2000 Server became dominant SAP mid-range platform by 2000; NT/Wintel dominated mid-range ERP market as predicted `[ps=4]`
- NT suitable for organizations with up to 250-500 concurrent users per data server as of Q1 1997 `[ps=4]`
- Oracle7 current performance leader for R/3-for-NT; SQL Server rapidly narrowing gap `[ps=4]`
- SAP SD benchmarks reflect only OLTP; real world mixes OLTP/reporting/DSS `[ps=4]`
- Benchmarks test single R/3 module (SD); real world runs multiple concurrent modules `[ps=4]`
- Application customization and user behavior create significant real-world variance `[ps=4]`
- Goliath moving down the food chain; premium product — both functionally and price-wise — entering mid-range market `[ps=4]`
- SQL Server v6.5 achieves within 20% of Oracle7 performance in SAP SD benchmark `[ps=3]`
- NT will challenge Unix at all performance levels within next 12-18 months (i.e., by late 1998 / early 1999) `[ps=2]`
- 900 users; 4,544 SAPS; 272,667 dialogue steps/hour; WinNT 3.51; 2,048 MB RAM `[ps=0]`
- 774 users; 3,900 SAPS; 234,000 dialogue steps/hour; WinNT 4.0; 2,048 MB RAM `[ps=0]`
- 936 users; 4,717 SAPS; 283,000 dialogue steps/hour; WinNT 3.51; 512 MB RAM `[ps=0]`
- 1,800 users; 20-way UltraSPARC 167MHz SMP; 5,632 MB RAM; Oracle7; 9x8-way application servers `[ps=0]`
- >2,000 SAP systems installed in NT environments as of Q1 1997 `[ps=0]`
- 40% of all new R/3 licenses shipped in Q4 1996 were NT `[ps=0]`
- 27+ Standard Application Benchmarks certified; 6 Wintel; 30+ total by publication `[ps=0]`
- Slow to make no-holds-barred commitment to NT; AS/400 roots create competitive risk `[ps=-1]`
