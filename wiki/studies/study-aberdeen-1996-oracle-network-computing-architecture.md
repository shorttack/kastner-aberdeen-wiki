---
title: "Oracle's Network Computing Architecture"
slug: "study-aberdeen-1996-oracle-network-computing-architecture"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-oracle-network-computing-architecture"
author: "Aberdeen Group"
date: "1996-10-01"
pub_year: 1996
type: "market-study"
subject_domain: "enterprise-software, distributed-computing, internet-architecture, RDBMS"
methodology: "industry-analysis, competitive-profiling, expert-opinion, document-review"
source_file: "1996 Oracle's Network Computing Architecture pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.15
prescience_obs_count: 30
---

# Oracle's Network Computing Architecture


## Overall prescience

- **Overall verdict:** medium, average 3.15 of 5 on 10 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.34 over 29 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.38 over 29 usable obs (0 prefiltered, 1 pending) -> medium; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates Oracle's Network Computing Architecture (NCA), a comprehensive framework integrating multi-tier client-server, Internet, and distributed-object technologies through a 'cartridge' component model and Inter-Cartridge Exchange (ICX) middleware based on CORBA. The study concludes that NCA is not a 'marketecture' but a substantive extension of proven Oracle products providing a least-cost migration path to mission-critical 21st-century transaction processing, and recommends ISVs and enterprise IS factor it into their 1-2 year technology strategies.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study evaluated Oracle's Network Computing Architecture (NCA), a framework designed to integrate multi-tier client-server, Internet, and distributed-object technologies through a 'cartridge' component model and Inter-Cartridge Exchange (ICX) middleware based on CORBA [OBS-001]. The analysis concluded that NCA was not a 'marketecture' but rather a substantive extension of proven Oracle products, offering a least-cost migration path for mission-critical transaction processing [OBS-002]. The architecture supported HTTP and Netscape IIOP for cross-platform communication [OBS-023] and included components such as Application Server Cartridges to bypass CGI bottlenecks [OBS-005], Client Cartridges for Windows and Internet environments [OBS-004], and Database Server Cartridges with direct access to stored procedures [OBS-006].

Key technical findings highlighted the integration of Java into CORBA, allowing developers to use Java and JavaScript alongside C/C++, VB, and PL/SQL [OBS-009]. The study noted that ICX provided location-independent component invocation and bridges to Microsoft COM, supporting both major ORB approaches in a market where COM competed with CORBA as a distributed object standard [OBS-007] [OBS-008] [OBS-026]. Additionally, the architecture allowed for the translation of legacy client-server applications written in Developer/2000 to the Internet with little effort, facilitating automatic software deployment [OBS-010] [OBS-029]. The system also featured communications multiplexing and load balancing to enhance scalability for Intranet applications [OBS-028] and integrated with HP OpenView for global systems administration via SNMP [OBS-011].

The study forecasted that Oracle would integrate Microsoft COM more tightly over the next 1-2 years [OBS-014] and expected the release of vertical cartridges customized for business functions and industries, as well as more advanced tools within Developer/2000 [OBS-015] [OBS-016]. Aberdeen recommended that ISVs and enterprise IS factor NCA into their 1-2 year technology strategies, moving beyond prototyping [OBS-012]. The architecture was described as open to third-party cartridge development, enabling ISVs to sell components in a cartridge market [OBS-030].

Regarding later outcomes, the material states that NCA succeeded in establishing Oracle as an enterprise internet platform, leading to a dominant position [OBS-017]. Oracle Database remained the leading enterprise RDBMS thirty years later, maintaining unbeaten breadth in parallel scalability, replication, and multimedia data types [OBS-021] [OBS-003]. In the broader technology landscape, CORBA declined rapidly by the 2000s, superseded by XML web services and REST, prompting Oracle to shift accordingly [OBS-018]. Conversely, Java became the dominant enterprise language, and Oracle acquired Sun Microsystems in 2010 [OBS-020]. ActiveX declined in the web context due to security issues, while COM persisted in the Windows desktop environment [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-010] Legacy client-server apps written in Developer/2000 can be translated to Internet with little effort `[ps=5]`
- [OBS-001] Integrate multi-tier client-server + Internet + distributed-object via unified cartridge model `[ps=4]`
- [OBS-002] Not a marketecture; straightforward extension of proven Oracle products `[ps=4]`
- [OBS-003] Unbeaten RDBMS breadth: parallel scalability, replication, multimedia data types `[ps=4]`
- [OBS-014] Aberdeen anticipates Oracle will integrate Microsoft COM more tightly over 1-2 years `[ps=3]`
- [OBS-022] Relatively low risk: builds on proven Oracle products; wrapping legacy apps as cartridges `[ps=3]`
- [OBS-016] Release of cartridges customized for business functions (finance) and vertical industries expected `[ps=2.5]`
- [OBS-012] Aberdeen recommends ISVs and IS not only prototype but factor NCA into strategies for next 1-2 years `[ps=2]`
- [OBS-013] Thriving market in vertical/functional cartridges expected within next year `[ps=2]`
- [OBS-027] Leadership technology suite for ISVs and IS buyers moving into Internet and distributed-object `[ps=2]`
- [OBS-015] More advanced tools within Developer/2000 for creating and distributing cartridges expected `[ps=0]`
- [OBS-024] Job scheduling, event management, monitoring, diagnostics, replication management, network management `[ps=0]`
- [OBS-025] Includes web-enabled Developer/2000, Designer/2000, Cartridge Development Kit, Oracle Web Server `[ps=0]`
- [OBS-004] Deploy on client platforms supporting Windows and Internet environments `[ps=-1]`
- [OBS-005] Enterprise-scale web-enabled application components; bypass CGI bottlenecks `[ps=-1]`
- [OBS-006] Database-level cartridges with direct access to Universal Server stored procedures and query optimizer `[ps=-1]`
- [OBS-007] Location-independent component invocation across platforms; bridges Oracle NCA to Microsoft COM `[ps=-1]`
- [OBS-008] ICX provides bridges to Microsoft COM; supports both major ORB approaches `[ps=-1]`
- [OBS-009] Java integrated into CORBA; developers can use Java/JavaScript alongside C/C++, VB, PL/SQL `[ps=-1]`
- [OBS-011] Integrates with HP OpenView for global systems administration `[ps=-1]`
- [OBS-017] NCA succeeded in establishing Oracle as enterprise internet platform; Oracle grew to dominant position `[ps=-1]`
- [OBS-018] CORBA declined rapidly by 2000s; superseded by XML web services and REST; Oracle shifted accordingly `[ps=-1]`
- [OBS-019] ActiveX declined in web context due to security issues; COM persisted in Windows desktop `[ps=-1]`
- [OBS-020] Java became dominant enterprise language; Oracle acquired Sun Microsystems (Java) in 2010 `[ps=-1]`
- [OBS-021] Oracle Database remains leading enterprise RDBMS 30 years later; active and widely deployed `[ps=-1]`
