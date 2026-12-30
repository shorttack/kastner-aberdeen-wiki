---
title: "The ESB in the Land of SOA"
slug: "study-esb-in-soa-e002b7"
page_type: "study"
tags: ["type/study", "collection/employer-record"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "esb-in-soa-e002b7"
author: "William Mougayar"
date: "2005-12-07"
pub_year: 2005
type: "employer-record"
subject_domain: "ESB; SOA integration; enterprise middleware; vendor landscape"
methodology: "Aberdeen survey-based research note; survey of 286 companies 'How SOA is Changing IT'; vendor landscape analysis"
source_file: "source/_raw_text.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.17
prescience_obs_count: 16
---

# The ESB in the Land of SOA


## Overall prescience

- **Overall verdict:** medium, average 4.17 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.38 over 16 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.62 over 16 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen research note (5 pages) on the emergence of ESB as de-facto technology standard for integrating SOA infrastructure. Based on survey of 286 companies ('How SOA is Changing IT'): 60% of large company respondents are using or planning shared messaging services within 12 months; 76% implementing Web Services calls to existing applications; 73% implementing applications-related services. Kastner's three-phase ESB evolution framework: Message Bus (messaging) → Service Bus (orchestration) → Process Bus (mediation). Four-segment vendor landscape: ESB pioneers/SOA-specific, traditional EAI/EII players, platform vendors, process-centric integrators. Aberdeen conclusions: evaluate ESB extensibility; existing ESBs need to go beyond messaging to orchestration and mediation; don't neglect services registry and governance.


_Published 2005, author **William Mougayar**, type **employer-record**._


## Summary

The 2005 Aberdeen Group study, authored by William Mougayar, examines the emergence of the Enterprise Service Bus (ESB) as the de facto technology standard for integrating Service-Oriented Architecture (SOA) infrastructure. The research is based on a survey of 286 companies titled "How SOA is Changing IT" and analyzes the vendor landscape across four segments: ESB pioneers/SOA-specific, traditional EAI/EII players, platform vendors, and process-centric integrators [OBS-013]. The study also outlines Kastner's three-phase ESB evolution framework, which progresses from a Message Bus focused on messaging to a Service Bus for orchestration, and finally to a Process Bus for mediation.

Key findings from the survey indicate high adoption rates for various SOA components among large companies. Specifically, 76% of respondents had implemented or planned to implement Web Services calls to existing applications within 12 months [OBS-002]. Additionally, 73% were implementing or planning applications-related services [OBS-003], 69% were using or planning business process/workflow services [OBS-004], and 65% were using or planning XML gateways/adapters [OBS-005]. Regarding shared messaging services, 60% of large company respondents were using or planning to use them within 12 months [OBS-001], [OBS-006]. Furthermore, 58% were implementing or planning governance and management of services [OBS-007], while 49% were using or planning composite applications [OBS-008].

The study presents specific forecasts regarding the future evolution of ESB technology. It states that the ESB of the future will interact with and inherit from a Services Registry, exhibit policy and governance management, and interact with a specialized data bus [OBS-010].

Aberdeen’s conclusions emphasize that adopting SOA is a methodological choice rather than simply buying a product, noting that traditional ESBs were often finite-task products [OBS-011]. The study advises organizations to evaluate ESB extensibility, ensuring capabilities extend beyond messaging to include orchestration and mediation, while also incorporating registry and governance features [OBS-014]. It further notes that as companies increase the quantity of services, the demand for more comprehensive ESBs increases commensurably [OBS-015]. The analysis identifies that most of the market was in the second wave, characterized by services orchestration [OBS-009], and highlights that process-centric vendors, while strong on BPM, lacked service granularity and architectural scalability [OBS-016]. Finally, the study defines a true ESB as one that strictly adheres to the WS-* stack, excluding proprietary middleware wrappers [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-012] True ESB must religiously adhere to WS-* stack; proprietary middleware wrappers do not qualify `[ps=5]`
- [OBS-009] most of the market is in second wave (services orchestration phase) `[ps=4]`
- [OBS-010] ESB of the future will interact with/inherit Services Registry, exhibit policy/governance management, and interact with specialized data bus `[ps=4]`
- [OBS-011] Adopting SOA is about choosing methodology rather than buying a product; traditional ESB was a finite-task product `[ps=4]`
- [OBS-014] Evaluate ESB extensibility; go beyond messaging to orchestration/mediation; include registry/governance; investigate at least one vendor per segment `[ps=4]`
- [OBS-015] As companies increase quantity of services, demand for more comprehensive ESBs increases commensurably `[ps=4]`
- [OBS-001] 60% using or planning shared messaging services within 12 months `[ps=0]`
- [OBS-003] 73% implementing or planning applications-related services within 12 months `[ps=0]`
- [OBS-008] 49% currently use or plan composite applications within 12 months `[ps=0]`
- [OBS-016] Strong on BPM but does not offer granularity of services; weak on architectural scalability; marriage with SOA pioneers could be powerful `[ps=0]`
- [OBS-002] 76% have implemented or plan web services calls to existing applications within 12 months `[ps=-1]`
- [OBS-004] 69% currently use or plan business process/workflow services within 12 months `[ps=-1]`
- [OBS-005] 65% currently use or plan XML gateways/adapters within 12 months `[ps=-1]`
- [OBS-006] 60% implementing or planning shared messaging services (registry or bus) within 12 months `[ps=-1]`
- [OBS-007] 58% implementing or planning governance/management of services within 12 months `[ps=-1]`
- [OBS-013] 4 segments: ESB pioneers/SOA-specific; traditional EAI/EII; application/integration platforms; process-centric `[ps=-1]`
