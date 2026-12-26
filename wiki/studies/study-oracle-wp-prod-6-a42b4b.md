---
title: "Leaving Well Enough Alone: Enterprise Application Integration's Impact on ROI"
slug: "study-oracle-wp-prod-6-a42b4b"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "oracle-wp-prod-6-a42b4b"
author: "Aberdeen Group (Katherine Jones, Tom Dwyer, Peter S. Kastner)"
date: "2001-07-01"
pub_year: 2001
type: "white-paper"
subject_domain: "enterprise-software/integration-roi"
methodology: "industry-analysis, customer-interview, document-review"
source_file: "Oracle-wp-prod-6.doc"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.8
prescience_obs_count: 30
---

# Leaving Well Enough Alone: Enterprise Application Integration's Impact on ROI


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.68 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.86 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Executive White Paper arguing that integrated enterprise application suites deliver superior ROI vs. best-of-breed point solutions. Built on interviews with a dozen IT professionals (Credit Suisse First Boston, Beneficial Life, Carreckers, Indian Motorcycle, State of Michigan, etc.). Documents 40-70% of IT budget on integration, Nike's $400M SAP+Siebel+i2 failed integration, 18-24 mo integrated-suite vs 3-6 mo single point vs 16-20 mo four-point integration timelines, and 3-10x license fees for full integration. This is the VENDOR-NEUTRAL version; study 7 is the Oracle-sponsored rewrite of the same research.


_Published 2001, author **Aberdeen Group (Katherine Jones, Tom Dwyer, Peter S. Kastner)**, type **white-paper**._


## Summary

The 2001 Aberdeen Group study examined the return on investment (ROI) of enterprise application integration, specifically comparing integrated enterprise application suites against best-of-breed point solutions [Abstract]. The research was built on interviews with IT professionals from organizations such as Credit Suisse First Boston, Beneficial Life, and the State of Michigan [Abstract]. It highlighted that integration costs are substantial, with 40% to 70% of the enterprise IT budget often committed to application integration [OBS-001]. The study noted that integration issues arise from variations in data models, incompatible workflows, and a lack of standard open persistent interfaces [OBS-015]. For example, customer IDs may vary across different systems, creating significant reconciliation work [OBS-016].

Key findings indicated that while point solutions might offer short-term tactical benefits, their competitive advantage dissipates as others adopt similar applications [OBS-018]. The study argued that total business process reengineering is challenging, and while point solutions are perceived to decrease risk, they may lead to protracted ROI [OBS-003]. In contrast, integrated suites, though lagging 2-3 years behind stand-alone vendors in new functionality, eventually provide higher business-process integration [OBS-005]. Implementation timelines for full integrated suites ranged from 18-24 months, whereas integrating four point applications could take 16-20 months, often exceeding the timeline for a full ERP implementation [OBS-006]. Costs for point solutions were significantly higher, with initial integration investments equaling 3-4 times license fees, potentially rising to 10 times for full ERP implementations, compared to a factor of 1 for new modules in an integrated suite [OBS-010].

The material states that XML standardization, supported by vendors like Microsoft, Oracle, and SAP, was predicted to prove invaluable for future product integration ease [OBS-013]. This forecast turned out to be accurate, as XML, SOAP, REST, and JSON emerged as dominant integration standards, with SOAP-based web services peaking between 2005 and 2008 before REST and JSON became dominant for new integrations from 2009 onwards [OBS-014]. Additionally, the study forecasted that traditional ERP vendors would likely be the long-run winners with packaged integrated cross-enterprise solutions [OBS-019]. This prediction was substantiated by subsequent market consolidation, including Oracle’s acquisitions of PeopleSoft, Siebel, Hyperion, and BEA, as well as SAP’s organic dominance and acquisition of Ariba [OBS-020].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-014] XML/SOAP/REST/JSON emerged as dominant integration standards as predicted. SOAP-based web services peaked around 2005-2008, then REST/JSON became dominant from 2009 onwards for new integrations. `[ps=5]`
- [OBS-016] Customer ID may vary across order entry, purchasing, web store, call center — e.g. '3M' vs 'Minnesota Mining and Manufacturing' — creating real data reconciliation work. `[ps=5]`
- [OBS-017] Enterprises avoid 'big bang' implementations in favor of phased, application-by-application and site-by-site rollouts. `[ps=5]`
- [OBS-018] Point-solution competitive advantage dissipates as others adopt the application; bandwagon effect flattens perceived competitive value over time. `[ps=5]`
- [OBS-003] Total Business Process Reengineering (BPR) is a tremendous challenge; point solution tactical option is perceived to increase short-term benefits and decrease risk but may lead to protracted ROI. `[ps=4]`
- [OBS-004] Porter: 'nearly every company is developing similar types of Internet applications... improvements in operational effectiveness will be broadly shared... very rarely will individual companies be able to gain durable advantages from deployment of best-of-breed applications.' `[ps=4]`
- [OBS-005] Integrated enterprise application suites lag 2-3 years behind stand-alone point vendors in delivering new functionality; takes up to 3 years to reach functional parity; but when they arrive they have higher business-process integration. `[ps=4]`
- [OBS-011] Beneficial Life reports more than 50% of IT staff involved in new product customization/integration; cost close to software cost for close architectural fit; 2-3x software cost for distinct architectures. `[ps=4]`
- [OBS-012] OOT has had slow take-off but applied to enterprise apps shows significant benefits; basis for componentization of monolithic applications. `[ps=4]`
- [OBS-013] XML standardization (RosettaNet, OAGI) ascribed to by Microsoft, Oracle, SAP will prove invaluable to future ease of product integration. `[ps=4]`
- [OBS-015] Primary integration issues: variation in data models, incompatible workflow/messaging, discrete development cycles, cross-product BPI, lack of standard open persistent interfaces. `[ps=4]`
- [OBS-020] Integrated suite consolidation occurred as predicted. Oracle acquired PeopleSoft (2004), Siebel (2006), Hyperion (2007), BEA (2008). SAP dominated organically. Best-of-breed vendors rolled up: Ariba (SAP 2012), Taleo (Oracle 2012), Kana (Verint 2014). The integrated suite prediction was substantially validated. `[ps=4]`
- [OBS-024] Given one dollar spent on the initial software purchase (Figure 2), with fairly consistent implementation costs on a one-to-one ratio, the cost of integration rises with the number of points of integration — i.e., the number of connection points between the various single applications. `[ps=4]`
- [OBS-001] On average 40% of enterprise IT budget is committed to application integration — and may rise to as much as 70% in certain situations. `[ps=3]`
- [OBS-002] Nike's four-year, $400 million SAP+Siebel+i2 integration effort caused missed quarterly earnings; problems were integration, not the underlying applications. `[ps=3]`
- [OBS-006] Timelines: 18-24 months for full integrated enterprise suite; 3-6 months for one point solution; up to 16-20 months to integrate four point applications (often exceeding full ERP timeline). `[ps=3]`
- [OBS-010] Point solution requires initial integration investment equal to 3-4x license fees to reach equivalent integration; ERP implementation total can rise to 10x license fee; drops to factor of 1 for new module in integrated suite. `[ps=3]`
- [OBS-019] Traditional ERP vendors of the 1990s (who lost marketing cachet to upstart best-of-breed) are likely the winners in the long run with packaged integrated cross-enterprise solutions. `[ps=3]`
- [OBS-030] The bottom line, as it were, is in the perceived competitive advantage derived from the functions of the single point applications — again, possibly available on the market earlier — when compared to the integrated suite of applications over time (Figure 6). `[ps=3]`
- [OBS-022] Carreckers (mid-market) abandoned all old disparate systems for a web-based PeopleSoft suite hosted via ASP; retained only 2 integrated applications; customized only HR essentials. `[ps=2]`
- [OBS-007] Ariba/i2/IBM partnership launched with $1M ad campaign; dissolved in less than 6 months. `[ps=0]`
- [OBS-008] Indian Motorcycle implemented Oracle suite in 1999 to run entire business; realized ROI within 1 year of going into production. `[ps=0]`
- [OBS-009] State of Michigan implemented Lawson HR Management Network: 68 separate entries per person consolidated to 1; 7 legacy systems reduced to 2; payroll for 64,000 personnel; 74% reduction in management reports (457 to 163); 75% reduction in payroll transactions; 39% decrease in payroll cycle run time. `[ps=0]`
- [OBS-021] Credit Suisse First Boston uses the PeopleSoft suite with legacy homegrown solutions in place for years. `[ps=0]`
- [OBS-023] Figure 1 demonstrates the gap between expectations and actual return — the cumulative benefit stream — on the average application investment over time when impacted by integration. `[ps=0]`
