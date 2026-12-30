---
title: "Live Object Caching: High-Performance for Object/Relational Applications"
slug: "study-aberdeen-1996-live-object-caching-high-performance"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-live-object-caching-high-performance"
author: "Aberdeen Group"
date: "1996-08-13"
pub_year: 1996
type: "market-study"
subject_domain: "object-relational-database-middleware"
methodology: "industry-analysis, competitive-profiling, field-research, expert-opinion"
source_file: "1996 Live Object Caching_ High-Performance for Object_Relational Applications tvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "high"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.3
prescience_obs_count: 28
---

# Live Object Caching: High-Performance for Object/Relational Applications


## Overall prescience

- **Overall verdict:** high, average 4.30 of 5 on 10 scored claims, scored against searched sources

> Aberdeen Group analyzes the performance challenge of combining object-oriented application code with relational databases, defining 'live object caching' as the solution to object-relational impedance mismatch. The study profiles Persistence Software's Object Builder and Object Server as the leading tools enabling commercial object/relational production systems, and recommends that IS organizations adopting OO development evaluate live object caching before proceeding.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study examined the performance challenges inherent in combining object-oriented application code with relational databases, identifying 'live object caching' as the solution to the object-relational impedance mismatch [Abstract]. The research profiled Persistence Software’s Object Builder and Object Server as leading tools that enabled commercial object/relational production systems [Abstract]. It recommended that information systems organizations adopting object-oriented development evaluate live object caching before proceeding with their implementations [Abstract].

Key findings indicated that live object caching was most effective for applications with a many-read-to-one-write transaction pattern, rather than classic one-read-to-one-write online transaction processing [OBS-028]. The study defined specific criteria for this technology, noting it was suitable for objects involved in the majority of transactions across various operations [OBS-011], reused by multiple applications such as billing and inventory systems [OBS-012], and characterized by infrequent, controlled changes rather than second-by-second updates [OBS-010]. Additionally, the technology was deemed appropriate for highly interdependent data where variables were inherently related to complementary objects [OBS-009].

The study forecasted that the future architecture would combine object-oriented application code running on top of database engines from existing relational suppliers [OBS-020]. It predicted that Object Database Management Systems (ODBMS) would not achieve mainstream adoption, remaining relegated to narrow markets due to strong existing investments in relational technology [OBS-022]. Furthermore, Aberdeen asserted that live object caching was a critical breakthrough that would make object/relational applications viable for commercial systems and become an increasingly important factor in next-generation strategic business applications [OBS-021].

Regarding specific vendors, the study expected additional partnerships for Persistence Software, viewing its planned Java support by the end of 1996 as an important development [OBS-023]. The material notes that the ODBMS market remained niche, with major vendors never achieving commercial mainstream status, while relational databases with object-relational mapping layers dominated the landscape [OBS-024]. This outcome aligned with the prediction that object/relational mapping became the dominant architecture, with subsequent technologies like Hibernate and JPA implementing the pattern described by Aberdeen [OBS-026].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-004] Poor marketing and lack of value proposition relegated ODBMS to few narrow markets; failed to capture significant commercial applications share `[ps=5]`
- [OBS-013] Objects combine functionality and data; business rules embedded directly; consistent enforcement across enterprise `[ps=5]`
- [OBS-020] Architecture of the future will combine object-oriented application code running on top of database engines from the existing relational suppliers `[ps=5]`
- [OBS-022] ODBMS relegated to few narrow markets; relational investment too strong; new solutions will layer OO code on relational engines `[ps=5]`
- [OBS-014] Component-based architecture eliminates spaghetti code; single change to shared object updates multiple applications `[ps=4]`
- [OBS-015] Object modularity enables deployment of data and functionality closer to end-user; major motivation for OO transition per Aberdeen field research `[ps=4]`
- [OBS-016] Next-gen Internet/intranet applications will be OO; Java (de facto standard for internet apps) is an object language; multimedia mandate objects `[ps=4]`
- [OBS-021] Live object caching is critical breakthrough making object/relational applications viable for commercial systems; will be increasingly important factor in next-gen strategic business applications `[ps=4]`
- [OBS-023] Aberdeen expects additional partnerships for Persistence; Java support planned by end 1996 seen as important `[ps=4]`
- [OBS-019] Persistence is 'the preeminent provider of tools that enable live object caching'; has distinct advantages over alternatives `[ps=3]`
- [OBS-001] Introduced 1991; reduces total build time for new C++ applications by average 30% `[ps=0]`
- [OBS-002] Informix, Oracle, Sybase, SQL Server, ODBC; C++ compilers: CenterLine ObjectCenter, HP SoftBench, IBM C++, Sun SparcWorks, Microsoft Visual C++ `[ps=0]`
- [OBS-003] AT&T ASOS initiative uses Persistence; resold by Sybase and SunSoft `[ps=0]`
- [OBS-006] Allows only one client per application/object cache; TransApp Server (late 1996) will resolve multiple-client access `[ps=0]`
- [OBS-007] Plans to add Java support by end of 1996 `[ps=0]`
- [OBS-008] Persistence works with Iona Orbix, SunSoft NEO, Visigenic, and Expersoft ORBs `[ps=0]`
- [OBS-009] Objects where variables are inherently related to other complementary objects (e.g., flight crew schedules, aircraft availability) `[ps=0]`
- [OBS-017] Requires purchase of ODBMS as part of solution; less resource investment in object caching than Persistence `[ps=0]`
- [OBS-018] All-in-one solution; used successfully but lacks openness of Persistence; does not support pure object programming model `[ps=0]`
- [OBS-025] Sun licensed Persistence technology 1998 for Enterprise JavaBeans standard; Persistence IPO on NASDAQ (PRSW) in 1999; acquired by Progress Software for $16M in 2004 `[ps=0]`
- [OBS-027] Average 30% reduction in total time and expenses to build new C++ applications `[ps=0]`
- [OBS-005] Market continued to invest in relational technology; includes database engines, application portfolio, and programmer skillsets worldwide `[ps=-1]`
- [OBS-010] Objects updated weekly/daily rather than second-by-second; frequently accessed/read, rarely updated/written `[ps=-1]`
- [OBS-011] Objects involved in majority of transactions across customers, suppliers, internal operations `[ps=-1]`
- [OBS-012] Objects reused across billing, inventory, and customer support systems (e.g., product/service objects) `[ps=-1]`
