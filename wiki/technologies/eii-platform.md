---
title: "Enterprise Information Integration (EII)"
slug: "eii-platform"
page_type: "technology"
tags: ["type/technology", "category/data-integration", "era/2000s"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "eii-platform"
category: "data-integration"
vendor: ""
era: "2000s"
lifecycle_at_study: "emerging"
lifecycle_current: "evolved"
occurrence_count: 10
prescience_max: 4.0
prescience_mean: 3.18
prescience_obs_count: 29
---

# Enterprise Information Integration (EII)

> Leaves data sources in place; real-time ETL; cross-data-source querying without copying; creates global metadata repository; distinct from EAI and ETL; market <$200M in 2003
>
> [merged from eii-general] Listed as enterprise integration technology; Aberdeen IT practice coverage area alongside SOA, EAI, ETL.
>
> [merged from enterprise-information-integration] Named as technology promising to augment traditional data warehouse technology; part of RTBI megatrend. Aberdeen's Enterprise IT Integration practice covers EII.
>
> [merged from sun-ultrasparc] Referenced as data center consolidation technology option alongside utility computing; emerging in 2004; largely superseded by cloud computing and containerization


## Summary

Enterprise Information Integration (EII) is described as a technology that augments traditional data warehouse capabilities, addressing the limitation that data warehouses primarily analyze older information rather than current or future business states ([[study-enterprise-integration-perspective-2-cb6165|OBS-012]]). The approach typically lacks inherent persistence technology, leading to a common architectural pattern where EII is combined with an Operational Data Store (ODS) to improve performance and data-store size management ([[study-aberdeen-eii-2003-ea3f1a|OBS-035]]). This combination enables a flexible architecture often referred to as "have it your way" ([[study-aberdeen-eii-2003-ea3f1a|OBS-035]]).

The technology gained significant visibility in the early 2000s, with dramatic growth noted in 2003, particularly driven by IBM's announcement of its Information Integrator products ([[study-aberdeen-eii-2003-ea3f1a|OBS-032]]). During this period, implementation costs were substantial, with organizations spending $1.25 to $1.50 on professional services for every $1 spent on EII software licenses ([[study-aberdeen-eii-2003-ea3f1a|OBS-015]]). This high service ratio underscores the complexity of deploying the technology during its early adoption phase.

The strategic importance of EII was linked to the competitive pressures of the early e-commerce era, where even a slight disadvantage in web site performance could cause 10-20% of the installed base to discontinue use ([[study-aberdeen-eii-2003-ea3f1a|OBS-014]]). This context highlights the urgency for organizations to integrate information effectively to maintain customer retention and operational efficiency.

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Slight web site disadvantage can cause 10-20% of installed base to walk away even in early e-commerce era `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- For every $1 spent on EII software licenses, $1.25 to $1.50 spent on professional services for implementation `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII visibility grown dramatically over last year, especially due to IBM's announcement of Information Integrator products `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII typically lacks persistence technology; combination of EII and ODS is better than either separately for data-store size and performance; EII/mid-tier ODS enables 'have it your way' architecture `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- IT buyers should assess existing information aggregation tools, supplement where necessary, create long-range plan to use EII as ongoing effort to amass metadata about all enterprise data sources `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- Suppliers should implement full-fledged information aggregation tool set combining data migration, replication/ETL, data warehouse, ODS, and EII tools with guidance on when to use each `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII today is project-specific, seeking to simplify developer interfaces; portals, web services making cross-database queries as initial EII implementations `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII will form part of larger information aggregation market delivering tools for strategic information management over next 2 years `[ps=4]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII projected to grow to $250M+ market within 2 years if major hardware/database suppliers successfully enter market `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII to become key technology in $7.5 billion market as incorporated in portal, EAI, BI, and BPI solutions `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- Database administration costs now dominate TCO of applications below 500-user level and continue to increase in importance for all sizes `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- Business benefit of EII increases exponentially with successive integration of each related application and database `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- Distinct EII market exists, beginning 'high-end user per-project' stage; driven by need to rationalize multiple database access to cut admin costs and leverage cross-database proprietary information `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- Six enabling technologies for EII in 2003: application servers, Java, XML, database administration technologies, enterprise portals, and Web services `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- Partial deployment of intranet/extranet/internet applications without EII increases difficulties of implementing EII and increases costs of failing to implement EII `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII enables three high-priority e-business initiatives: CRM, e-business integration across supply chain, and web-based employee productivity applications `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII can serve as focal point for gathering unprecedented amount of metadata about enterprise proprietary information; potential for cross-data-source administration `[ps=3]` — [[study-aberdeen-eii-2003-ea3f1a]]
- EII is technology that promises to augment traditional data warehouse technology; data warehouses look at older information not where business is or will be `[ps=3]` — [[study-enterprise-integration-perspective-2-cb6165]]
- Most M&A activity over next 2 years will center on larger infrastructure solution providers acquiring newcomer EII suppliers `[ps=2]` — [[study-aberdeen-eii-2003-ea3f1a]]
- IBM and BEA quickest to respond to EII opportunity; Oracle and Microsoft have not shown full appreciation of EII potential `[ps=2]` — [[study-aberdeen-eii-2003-ea3f1a]]
