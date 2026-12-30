---
title: "IBM mainframe (S/370 / S/390 / zSeries)"
slug: "ibm-mainframe"
page_type: "technology"
tags: ["type/technology", "category/enterprise-suite", "era/1990s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "ibm-mainframe"
category: "enterprise-suite"
vendor: "IBM"
era: "1990s-present"
lifecycle_at_study: "shipping"
lifecycle_current: "legacy-supported"
occurrence_count: 12
prescience_max: 5.0
prescience_mean: 3.86
prescience_obs_count: 28
---

# IBM mainframe (S/370 / S/390 / zSeries)

> The proposed centralized architecture; IBM ES/9000 series mainframe family in use circa 1990-1992. Peak CPU hit 95-100% under production load. Reused from cache.


## Summary

The IBM mainframe lineage, encompassing the S/370, S/390, and zSeries, is characterized by high initial costs and scarcity-driven operational techniques in its early years. In 1966 and 1969, compute time on these systems cost $360 per hour ([[study-volume-1-ch10-the-long-view-1966-2026|OBS-003]]) ([[study-volume-1-about-the-author|OBS-010]]), leading to optimization practices such as JCL optimization and microsecond-level efficiency to manage expensive resources ([[study-volume-1-ch10-the-long-view-1966-2026|OBS-004]]) ([[study-volume-1-ch10-the-long-view-1966-2026|OBS-106]]). By the 1980s, IBM conducted secret benchmarks using two mainframes to challenge the enterprise computing industry ([[study-volume-1-introduction-physics-of-the-machine|OBS-019]]).

During the 1990s, the technology faced strategic reassessments regarding its role in enterprise IT. Observations from 1993 suggested that mainframes did not provide a competitive differentiator and were not considered good long-term investments if MIS was the primary advantage ([[study-aberdeen-megatrends-mfa-cs-mis-1993-05-98fc87|OBS-004]]). However, the advent of the Internet created a paradoxical positive effect, making it easier to web-enable existing mainframe applications rather than replace them ([[study-sirius-the-case-for-web-enablement-by-ma-5b692e|OBS-005]]). This led to strategies such as upgrading in place to web-enable applications while keeping them on the mainframe, as opposed to rewriting applications from scratch on Web servers ([[study-sirius-the-case-for-web-enablement-by-ma-5b692e|OBS-004]]) ([[study-sirius-the-case-for-web-enablement-by-ma-5b692e|OBS-002]]).

Adoption and integration challenges were noted in various contexts during this period. In 1990, scalability concerns were raised regarding a centralized mainframe proposal, with expert witnesses identifying that the architecture could not support required terminal counts and response times ([[study-unisys-florida-hrs-expert-witness-tallah-5b4524|OBS-036]]) ([[study-unisys-florida-hrs-expert-witness-tallah-5b4524|OBS-001]]). Initial system response times for interactive processing were measured in minutes, which was deemed unacceptable, though remediation efforts eventually improved these to 3-4 seconds ([[study-unisys-florida-hrs-expert-witness-tallah-5b4524|OBS-018]]) ([[study-unisys-florida-hrs-expert-witness-tallah-5b4524|OBS-013]]). Additionally, HP’s heterogeneous integration capabilities in 2003 were described as adequate but not world-leading, with only modest skills in IBM mainframe integration ([[study-hp-analyst-phone-call-6-204870|OBS-018]]).

The platform also served as a primary focus for Y2K remediation efforts in 1998 due to COBOL date handling requirements ([[study-1998-y2k-report-f512fb|OBS-007]]). Despite earlier doubts about its long-term viability, the IBM mainframe (z/OS) remained in active production at major banks and government agencies nearly 30 years after the initial studies, demonstrating its survival into the post-Internet era ([[study-sirius-the-case-for-web-enablement-by-ma-5b692e|OBS-009]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Aberdeen advises IS to reassess plans to rewrite or replace performance-critical mainframe applications and consider upgrading them in place. `[ps=5]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen judges that maintaining legacy applications without upgrading them creates maintenance, opportunity, and inefficiency costs that can compound over time. `[ps=5]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen judges that upgrading in place involves less change and fewer problems than migrating or rewriting an application. `[ps=5]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen judges that in-place mainframe application upgrades are more feasible than ever because of better tools, supplier support for newer architectures, and integration solutions. `[ps=5]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen advises using mainframe-software upgrade tools as part of an overall application-evolution strategy to give IS more flexibility in selecting which applications to evolve. `[ps=5]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen recommends that senior IS managers pursue a software-evolution strategy that upgrades business-critical mainframe applications in place. `[ps=5]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Upgrade in place — web-enable mainframe application while keeping it on mainframe `[ps=5]` — [[study-sirius-the-case-for-web-enablement-by-ma-5b692e]]
- Aberdeen judges that technology trends are favoring in-place upgrades of mainframe applications. `[ps=4]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Paradoxically positive — made it easier to keep and web-enable mainframe apps rather than replace them `[ps=4]` — [[study-sirius-the-case-for-web-enablement-by-ma-5b692e]]
- Migration or rewriting results in applications that are less scalable and robust than original mainframe apps `[ps=4]` — [[study-sirius-the-case-for-web-enablement-by-ma-5b692e]]
- Senior IS managers should reconsider rewriting or migrating mainframe apps; use new mainframe-software tools to web-enable in place `[ps=4]` — [[study-sirius-the-case-for-web-enablement-by-ma-5b692e]]
- Response times eventually improved to 3-4 seconds after heroic effort and schedule changes — still slow for interactive casework `[ps=4]` — [[study-unisys-florida-hrs-expert-witness-tallah-5b4524]]
- Machine scarce and expensive; human labor abundant and cheap. Every technique — JCL optimization, one-instruction switches, microsecond efficiency — was a response to that economics. `[ps=4]` — [[study-volume-1-ch10-the-long-view-1966-2026]]
- If MIS is the competitive advantage of the 1990s, mainframes do not provide a differentiator. New mainframes are not good long-term investment. `[ps=3]` — [[study-aberdeen-megatrends-mfa-cs-mis-1993-05-98fc87]]
- Aberdeen judges that migrating or rewriting performance-critical applications is harder than upgrading them, and that the resulting server application often has weaker performance, scalability, and robustness. `[ps=3]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen expects most or all migrations or rewrites of business-critical mainframe applications to fall short of expectations. `[ps=3]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen expects migrated or rewritten applications to be less robust than their mainframe versions because errors may arise and server middleware is not yet as robust. `[ps=3]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- Aberdeen expects migrated or rewritten applications often to perform worse than their mainframe versions, potentially to the point of being unusable. `[ps=3]` — [[study-mainframe-software-upgrade-evolution-not-b33b03]]
- System response times initially measured in minutes — completely unacceptable for interactive welfare processing `[ps=3]` — [[study-unisys-florida-hrs-expert-witness-tallah-5b4524]]
- Whether single mainframe in Tallahassee could scale to handle peak load across 1000+ sites simultaneously was a fundamental red flag in the IBM/EDS proposal `[ps=2]` — [[study-unisys-florida-hrs-expert-witness-tallah-5b4524]]
