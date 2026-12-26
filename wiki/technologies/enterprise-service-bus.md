---
title: "Enterprise Service Bus (ESB)"
slug: "enterprise-service-bus"
page_type: "technology"
tags: ["type/technology", "category/integration-middleware", "era/2002-2015"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "enterprise-service-bus"
category: "integration-middleware"
vendor: "vendor-neutral"
era: "2002-2015"
lifecycle_at_study: "emerging"
lifecycle_current: "{'lifecycle_current': 'evolved', 'notes': 'ESB replaced by API gateways and microservices architectures. Products like MuleSoft, IBM App Connect, and cloud-native integration platforms now dominate. Known answer applied.', 'source': 'known'}"
occurrence_count: 16
prescience_max: 5.0
prescience_mean: 3.43
prescience_obs_count: 47
---

# Enterprise Service Bus (ESB)

> Emerging as de-facto technology standard for integrating SOA infrastructure; 60% of large company respondents using/planning shared messaging; three-phase evolution: message bus → service bus → process bus.
>
> [merged from esb] Messaging + integration middleware pattern; displaced by API gateway + service mesh 2015+
>
> [merged from esb-architecture] ESB pattern not yet named in 2000; emerged as dominant EAI architecture by 2004; now superseded by iPaaS
>
> [merged from esb-general] Kastner identified ESB as foundational SOA middleware; evolving to include governance and management capabilities.


## Summary

The Enterprise Service Bus (ESB) emerged in the mid-2000s as the foundational middleware for Service-Oriented Architecture (SOA), serving as the enterprise integration backbone for service reuse, governance, and operational management ([[study-aberdeen-ra-soa-middleware-2007-68f39b|OBS-002]]). It was characterized as evolving beyond traditional finite-task products to include governance, management, and interactions with service registries and specialized data buses ([[study-esb-in-soa-e002b7|OBS-010]]). This evolution reflected a broader industry view that adopting SOA was a methodological choice rather than simply purchasing a product, distinguishing the ESB from earlier integration approaches ([[study-esb-in-soa-e002b7|OBS-011]]).

Adoption of ESB technology was widespread among enterprises by 2006, with 56% of companies either having implemented or planning to implement ESB middleware ([[study-ra-composite-apps-289c2f|OBS-044]]). Larger organizations showed higher engagement, with 71% of large companies having or planning ESB middleware, compared to 60% of mid-size companies ([[study-ra-composite-apps-289c2f|OBS-076]]). In contrast, 22% of respondents indicated they had no plans for any SOA middleware ([[study-ra-composite-apps-289c2f|OBS-050]]). Earlier data from 2005 showed that 60% of organizations were implementing or planning shared messaging services, such as buses or registries, within a 12-month period ([[study-esb-in-soa-e002b7|OBS-006]]).

The drive to adopt ESBs was partly motivated by the need to address poor integration between siloed applications, which were described as being connected with the software equivalent of chewing gum and baling wire ([[study-q-a-achieving-more-value-from-enterprise-d1d7dd|OBS-001]]). Organizations were advised to preserve existing Enterprise Application Integration (EAI) investments while moving forward with SOA, rather than engaging in rip-and-replace strategies ([[study-esb-0617-5cc5fa|OBS-030]]). Guidance for selecting ESBs included evaluating extensibility, ensuring capabilities extended beyond messaging to orchestration and mediation, and incorporating registry and governance features ([[study-esb-in-soa-e002b7|OBS-014]]).

By 2015, ESB-centric integration architectures had been largely displaced by microservices architectures utilizing API gateways and later service meshes ([[study-esb-soa-fabric-webmethods-techtarget-see-83b233|OBS-009]]). This shift marked the end of the ESB's dominance as the primary integration pattern, with the technology evolving into other forms of integration platforms ([[study-esb-soa-fabric-webmethods-techtarget-see-83b233|OBS-009]]). The earlier distinction between EAI and SOA, where ESBs were seen as the core middleware for SOA, gave way to these newer architectural paradigms ([[study-soa-overview-docx-12612f|OBS-003]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Concur with decision by respondents to preserve existing EAI middleware investments while moving forward with SOA, rather than rip-and-replace `[ps=5]` — [[study-esb-0617-5cc5fa]]
- ESB cited as the mid-2000s enterprise integration backbone for reuse, governance, and operational management of services `[ps=4]` — [[study-aberdeen-ra-soa-middleware-2007-68f39b]]
- $1.3 trillion in global enterprise IT spending in 2006 `[ps=4]` — [[study-esb-0617-5cc5fa]]
- 1/5 of enterprise-size organizations (>$1B) have more than 1 year SOA programming experience vs 1/16 of mid-size `[ps=4]` — [[study-esb-0617-5cc5fa]]
- Almost 80% of small companies have no immediate plans to start SOA programming `[ps=4]` — [[study-esb-0617-5cc5fa]]
- Creating metadata repository/registry stymied 50% overall and 73% of BIC `[ps=4]` — [[study-esb-0617-5cc5fa]]
- ESB deployments to drive 3700-5500 edge application servers and 2700-4500 datacenter servers; approximately 0.15-0.25% of projected 4 million servers in 2006 `[ps=4]` — [[study-esb-0617-5cc5fa]]
- Majority of mid-size and almost 4/5 of small companies have no plans to use ESB in SOA rollout `[ps=4]` — [[study-esb-0617-5cc5fa]]
- 2/3 of BIC and 1/2 of overall survey chose ESB over EAI products `[ps=4]` — [[study-esb-0617-5cc5fa]]
- Over 80% of BIC will buy ESB based on ROI across multiple projects (cross-company deployment goal) `[ps=4]` — [[study-esb-0617-5cc5fa]]
- 60% implementing or planning shared messaging services (registry or bus) within 12 months `[ps=4]` — [[study-esb-in-soa-e002b7]]
- ESB of the future will interact with/inherit Services Registry, exhibit policy/governance management, and interact with specialized data bus `[ps=4]` — [[study-esb-in-soa-e002b7]]
- Adopting SOA is about choosing methodology rather than buying a product; traditional ESB was a finite-task product `[ps=4]` — [[study-esb-in-soa-e002b7]]
- Evaluate ESB extensibility; go beyond messaging to orchestration/mediation; include registry/governance; investigate at least one vendor per segment `[ps=4]` — [[study-esb-in-soa-e002b7]]
- One reason IT isn't as agile as it should be is due to the poor integration between applications. There are siloed applications connected with the software equivalent of chewing gum and baling wire. `[ps=4]` — [[study-q-a-achieving-more-value-from-enterprise-d1d7dd]]
- ESB is foundational middleware for SOA; evolving to include governance and management `[ps=4]` — [[study-soa-overview-docx-12612f]]
- $143 billion/year business value from application maintenance gap between BIC and average organizations (11% of IT budget) `[ps=3]` — [[study-esb-0617-5cc5fa]]
- Testing and deployment stages problematic: 43% overall, 27% BIC `[ps=3]` — [[study-esb-0617-5cc5fa]]
- Ease of integration flexibility with current/planned applications: 43% Very Important (top factor) `[ps=3]` — [[study-esb-0617-5cc5fa]]
- 3/5 (61% all, 36% BIC) creating composite applications supporting web services `[ps=3]` — [[study-esb-0617-5cc5fa]]
