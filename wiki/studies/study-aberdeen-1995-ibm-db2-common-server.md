---
title: "DB2 Common Server Relational Database Management System"
slug: "study-aberdeen-1995-ibm-db2-common-server"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1995-ibm-db2-common-server"
author: "Aberdeen Group"
date: "1995-01-01"
pub_year: 1995
type: "product-profile"
subject_domain: "relational-database-management"
methodology: "industry-analysis, competitive-profiling, benchmarking"
source_file: "https://web.archive.org/web/19970112012303/http://www.aberdeen.com:80/secure/profiles/ibm_db2/ibm_db2.htm"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.56
prescience_obs_count: 58
---

# DB2 Common Server Relational Database Management System


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.86 over 58 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.97 over 58 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group profile evaluating IBM's DB2 Common Server, a distributed relational database management system designed to provide a common SQL interface across multiple platforms. Examines competitive positioning against Oracle, Sybase, and Informix.


_Published 1995, author **Aberdeen Group**, type **product-profile**._


## Summary

The Aberdeen Group study evaluated IBM’s DB2 Common Server, a distributed relational database management system designed to offer a common SQL interface across multiple platforms [OBS-002]. The report examined the product’s competitive positioning against rivals such as Oracle, Sybase, and Informix, characterizing DB2 as a major player and strong competitor in the distributed open relational server (DORS) market, particularly within the IBM workstation and server segment [OBS-003]. The analysis covered technical capabilities, including porting efforts to HP-UX, Sun Solaris, and emerging platforms like Windows NT and PowerPC, as well as strategic goals to establish IBM as an open client-server vendor [OBS-002] [OBS-040].

Key findings highlighted DB2’s enhanced functionality in version 2, which included query rewrite capabilities, parallel I/O, asynchronous writes, and multithreading support for symmetric multiprocessing (SMP) scalability [OBS-016] [OBS-015] [OBS-050]. The study noted advanced features such as log-based replication architecture with minimal overhead, high availability support through IBM RS/6000 HACMP clustering, and support for large databases via parallel backup and restore operations [OBS-019] [OBS-029] [OBS-018]. Additionally, the report identified primary competitive strengths in replication technology for data warehousing and the ability to integrate mainframe and AS/400 systems into enterprise-scale RDBMS environments [OBS-048].

The study recommended that information systems buyers closely examine DB2 for distributed, open production systems, particularly for applications requiring connectivity to other IBM platforms, middle-tier three-tier solutions, and mission-critical online transaction processing (OLTP) [OBS-005] [OBS-007] [OBS-047]. Aberdeen advised that for long-term success, IBM needed to fold ancillary products into the DB2 bundle, upgrade its client-server development toolset, and improve value-added reseller marketing while selling aggressively on non-IBM platforms [OBS-046]. The overall verdict described DB2 as a strong competitor with high scalability and attractive features for departmental or divisional IBM-hardware systems [OBS-045].

The material contains a forecast that DB2 version 2 had achieved functional parity with Oracle, Sybase, and Informix for open systems, leading Aberdeen to predict that IS buyers should view DB2 as a serious alternative to these competitors [OBS-057]. Regarding outcomes, the study notes that IBM’s investment in replication technology was validated by a 73% growth in DB2 revenue on UNIX and NT in 2000, with the technology evolving into InfoSphere Data Replication [OBS-052]. Furthermore, the planned Relational Database Extenders for text, imaging, audio, and video were shipped through the late 1990s and 2000s, eventually evolving into DB2 Content Manager and IBM Information Integrator, confirming the validity of the multimedia extension concept [OBS-053] [OBS-054].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-056] IBM acquired Lotus in June 1995 for $3.5B; Notes and DB2 integration deepened through late 1990s. Lotus Domino 5.0 (1999) provided tighter database integration. However Notes market share was eventually eroded by Microsoft Exchange. Product continues as HCL Notes after IBM sold to HCLSoftware in 2019. `[ps=5]`
- [OBS-002] HP-UX and Sun Solaris; porting in progress to Siemens Nixdorf, Windows NT, and PowerPC `[ps=4]`
- [OBS-003] major player and strong competitor in the DORS market, especially in the IBM-workstation-server market `[ps=4]`
- [OBS-005] databases requiring connectivity to other IBM platforms; middle tier of three-tier solutions; medium-to-large-scale data-warehousing; mission-critical OLTP `[ps=4]`
- [OBS-006] has added functionality to compete on equal technological basis with, and in some cases surpass, other major DORS suppliers `[ps=4]`
- [OBS-007] IS buyers should take a new and closer look at DB2 for distributed, open production systems `[ps=4]`
- [OBS-015] multithreading support for SMP scalability matching other major DORS suppliers `[ps=4]`
- [OBS-016] query rewrite, more alternatives, better non-uniform data distribution detection, pre-fetching, parallel I/O, asynchronous writes `[ps=4]`
- [OBS-018] parallel backup/restore on tablespace basis; integration with ADSM for mainframe and AS/400 backup `[ps=4]`
- [OBS-019] capture-stage to staging area then apply-stage to destination; log-based; minimal overhead; operates in virtual isolation `[ps=4]`
- [OBS-021] hotspot reduction, load balancing, fan-out, update batching, push-pull for mobile, data compression before transfer `[ps=4]`
- [OBS-029] IBM RS/6000 HACMP clustering with failover; backup/recovery field-proven over a decade `[ps=4]`
- [OBS-031] stored procedures, triggers (before/after insert/delete/update), column/table constraints, user-defined functions and data types `[ps=4]`
- [OBS-034] text Extender includes information-retrieval technology; ability to detect user query patterns can improve data mining efficiency significantly `[ps=4]`
- [OBS-038] mainframe/AS/400 connectivity to open servers; large-scale decision-support/data-mart; OLTP on open systems as application servers `[ps=4]`
- [OBS-040] dedicated to being open client-server vendor; aims to incorporate best optimization technology and industrial-strength RDBMS functions plus object extensions `[ps=4]`
- [OBS-045] DB2 is strong competitor in DORS market with high scalability, distributed-database, data-warehouse, open replication, admin tools; especially attractive on departmental/divisional IBM-hardware systems `[ps=4]`
- [OBS-046] must fold ancillary products into DB2 bundle; upgrade client-server dev toolset; continue scalability advances; sell aggressively on non-IBM platforms; improve VAR marketing `[ps=4]`
- [OBS-047] IS buyers seeking RDBMS-technology with legacy integration should closely examine new DB2 `[ps=4]`
- [OBS-048] replication technology for data-warehousing; ability to incorporate mainframe and AS/400 in enterprise-scale RDBMS `[ps=4]`
- [OBS-050] multithreading for SMP scalability, two-phase commit, large/complex data types (video, audio, text, imaging) `[ps=4]`
- [OBS-052] IBM delivered advanced DataPropagator functionality through DB2 Replication; technology evolved into InfoSphere Data Replication. IBM DB2 revenue on UNIX/NT grew 73% in 2000 per IBM Annual Report, validating the replication investment. `[ps=4]`
- [OBS-053] IBM planned Relational Database Extenders for text, imaging, audio, video; SQL querying of image content by color/shape/pattern; fingerprint analysis `[ps=4]`
- [OBS-054] IBM shipped DB2 Extenders (text, image, audio, video, XML) through late 1990s-2000s, evolving into DB2 Content Manager and IBM Information Integrator. The multimedia extension concept validated; specific extender products eventually superseded by broader content management. `[ps=4]`
- [OBS-057] Aberdeen predicted DB2 v2 had achieved functional parity and IS buyers should look at DB2 for distributed open production systems as serious Oracle/Sybase/Informix alternative `[ps=4]`
