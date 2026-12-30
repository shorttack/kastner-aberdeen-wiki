---
title: "Web Warehouses: DSS For The Masses"
slug: "study-aberdeen-1996-web-warehouses-dss-for-masses"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-web-warehouses-dss-for-masses"
author: "Aberdeen Group"
date: "1996-03-25"
pub_year: 1996
type: "market-study"
subject_domain: "data-warehousing"
methodology: "industry-analysis, field-research, expert-opinion, competitive-profiling"
source_file: "1996 Web Warehouses_ DSS For The Masses tvp.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.16
prescience_obs_count: 25
---

# Web Warehouses: DSS For The Masses


## Overall prescience

- **Overall verdict:** medium, average 4.16 of 5 on 16 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.00 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.44 over 25 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group argues that the combination of the World Wide Web, Relational OLAP, and parallel-scalable hardware will 'democratize' enterprise data warehousing by dramatically reducing per-seat decision support costs (Web browser at ~$50/seat vs. $1,000/seat for traditional DSS software). The study analyzes Web-based decision support architecture, identifies hurdles to enterprise adoption (security, CGI bottlenecks, browser immaturity), and concludes that Web-enabled warehouses will transform enterprise competitive behavior.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The 1996 Aberdeen Group study examined the potential for Web-based decision support systems (DSS) to democratize enterprise data warehousing by leveraging the World Wide Web, Relational OLAP, and parallel-scalable hardware [OBS-001]. The analysis focused on how this combination could dramatically reduce per-seat costs, contrasting the approximately $50 per seat for Web browsers against the average $1,000 per seat for traditional DSS software [OBS-001]. The study identified that traditional warehouse cost barriers included design, desktop software, hardware, connectivity, and replication costs [OBS-003], whereas Web-enabled architectures would reallocate savings from desktop deployment to server hardware, RDBMS, and data preparation [OBS-016].

Key findings highlighted several technical and adoption hurdles, including browser immaturity, security concerns, and CGI bottlenecks [OBS-011]. The study noted that browsers lacked features such as OLE and cut-and-paste ease, requiring power users to initially coexist with client-server and Web ROLAP solutions [OBS-004]. Security was identified as a critical obstacle requiring measures beyond simple data encryption and browser authentication [OBS-009]. Additionally, the single-threaded nature of CGI was flagged as a bottleneck for enterprise-scale BI that needed replacement by multi-threaded alternatives [OBS-005]. The architecture relied on RDBMS as a foundation, with proprietary multidimensional databases deemed incompatible with Web architecture [OBS-008].

Aberdeen forecasted that most obstacles, including security, CGI limitations, and browser maturity, would be resolved within one to two years [OBS-020]. The study predicted that the Web browser would become the universal BI client and the primary delivery mechanism for enterprise decision support, removing traditional per-seat cost barriers [OBS-018]. It also anticipated that CEOs and high-level decision makers would mandate IS departments to build Web-enabled decision support as browsers matured [OBS-015]. Furthermore, the Internet was expected to evolve into a secure electronic backbone for both intranet and business-to-business applications, with decision support serving as the first high-impact candidate [OBS-025].

The material states that these forecasts proved accurate, with the Web browser becoming the universal BI client between 2000 and 2005 [OBS-019]. Per-seat BI costs dropped dramatically, and tools such as Tableau, Power BI, and Looker emerged as browser-based solutions [OBS-019]. The specific technical obstacles identified were resolved within the predicted timeline: SSL security became standard by 1997, CGI was replaced by ISAPI, NSAPI, and FastCGI by 1997-1998, and DHTML and JavaScript addressed browser limitations [OBS-021].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-004] Browsers lack OLE, cut-and-paste ease, formatting inheritance compared to Windows front ends; power users will initially need coexistence of client-server and web ROLAP `[ps=5]`
- [OBS-008] RDBMS is foundation for Relational OLAP and Web warehousing; parallel-scalable RDBMS required; proprietary multidimensional DBs incompatible with Web architecture `[ps=5]`
- [OBS-009] Security beyond data encryption/browser authentication required before enterprise Web DSS deployment `[ps=5]`
- [OBS-018] Aberdeen predicts Web browser will become the primary delivery mechanism for enterprise decision support, removing traditional DSS per-seat cost barrier `[ps=5]`
- [OBS-023] NCR (infrastructure + consulting + industry templates) + MicroStrategy (ROLAP toolset) = 'warehouse-supplier synergy' model for enterprise Web DSS `[ps=5]`
- [OBS-024] Enterprise Web warehouse strategy: start small SMP, scale within SMP range if appropriate, or grow to MPP — same architecture at different scale without recompilation `[ps=5]`
- [OBS-011] Browsers must mature to accommodate dynamic portfolio analysis, not just static financial data `[ps=4]`
- [OBS-012] HTML-based development tools need to add pop-up windows and radio bars to match GUI desktop capabilities `[ps=4]`
- [OBS-014] Natural information-gathering, no-update affinity between decision support and Web makes DSS the first high-impact Web candidate `[ps=4]`
- [OBS-015] Aberdeen: as browsers mature, CEOs and high-level decision makers will mandate IS to build Web-enabled decision support `[ps=4]`
- [OBS-020] Aberdeen: most obstacles (security, CGI, browser maturity) will be swept away over next 1-2 years, driving new DSS/warehouse applications `[ps=4]`
- [OBS-025] Aberdeen: Internet will evolve into secure electronic backbone serving both intranet and business-to-business applications; decision support is the first high-impact candidate `[ps=4]`
- [OBS-005] CGI is a single-threaded bottleneck for communicating from web server to applications; must be replaced by multi-threaded alternatives for enterprise BI `[ps=3.5]`
- [OBS-010] CGI single-threaded bottleneck must be replaced by multi-threaded alternative for enterprise-scale web BI `[ps=3]`
- [OBS-013] Better integration with desktop applications (spreadsheets) required for power user adoption `[ps=3]`
- [OBS-017] Decision support is becoming so enterprise critical it is being placed in a reciprocal relationship with OLTP; IS must pay attention to OLTP-data download speed `[ps=3]`
- [OBS-002] NCR has approximately 12 years experience designing, managing and implementing data warehouses in virtually every industry `[ps=0]`
- [OBS-016] Web reapportions warehouse costs: savings on desktop software/deployment redirected to server hardware, RDBMS, and data preparation — exactly where investment belongs `[ps=0]`
- [OBS-001] Web browser: approximately $50/seat (quantity 1) vs. average $1,000/seat for traditional decision-support software `[ps=-1]`
- [OBS-003] Traditional warehouse cost barriers: warehouse design + desktop software + hardware + connectivity + dedicated lines to suppliers/offices + replication costs as system grows `[ps=-1]`
- [OBS-006] Relational OLAP + HTML + Web server + cache-enhanced SQL = multidimensional analysis on the Web; MicroStrategy and Information Advantage leading implementations `[ps=-1]`
- [OBS-007] Web DSS demands: scalability (incremental CPUs/RAID), high availability (online backup/redundancy), RDBMS parallelization, systems/network management; same as traditional warehouse but at higher scale `[ps=-1]`
- [OBS-019] Web browser became universal BI client by 2000-2005; Tableau (2003), Power BI, Looker all browser-based; Salesforce CRM entirely browser-based; per-seat BI costs dropped dramatically `[ps=-1]`
- [OBS-021] SSL security became standard by 1997; CGI replaced by ISAPI/NSAPI and FastCGI by 1997-1998; DHTML/JavaScript addressed browser limitations; all major obstacles resolved within Aberdeen's 1-2 year timeline `[ps=-1]`
- [OBS-022] NCR Worldmark servers cover SMP, Clusters, and MPP configurations; Teradata scales from data marts to multi-terabyte detailed warehouses `[ps=-1]`
