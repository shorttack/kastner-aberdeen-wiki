---
title: "Endpoint Security Strategies Part I: The Network Access Control Benchmark"
slug: "study-ra-final-endpointnac-bg-3723-84f1e0"
page_type: "study"
tags: ["type/study", "collection/benchmark"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "ra-final-endpointnac-bg-3723-84f1e0"
author: "Aberdeen Group"
date: "2006-01-01"
pub_year: 2006
type: "benchmark"
subject_domain: "supply-chain"
methodology: "industry-analysis, prepared-candidate-finalization"
source_file: "ra_final_endpointnac_bg_3723.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 4.0
prescience_mean: 3.39
prescience_obs_count: 82
---

# Endpoint Security Strategies Part I: The Network Access Control Benchmark

> This November 2006 benchmark report finds most IT organizations have limited or no visibility into the compliance or malware infection state of non-managed PCs connecting to their networks, while Best-in-Class companies maintain high or complete visibility both pre- and post-admission. It outlines a three-stage maturity model for managing endpoint access (visibility, policy definition, and guest access) illustrated by a case example (Canaras Capital Management).


_Published 2006, author **Aberdeen Group**, type **benchmark**._


## Summary

The 2006 Aberdeen Group benchmark examined endpoint security strategies, specifically focusing on Network Access Control (NAC) and the management of non-managed PCs connecting to corporate networks [OBS-001]. The study identified that while over 75% of surveyed companies allow connections from non-managed devices such as those used by employees, contractors, and guests [OBS-003], most organizations possess limited visibility into the compliance or malware infection states of these endpoints [OBS-015]. In contrast, Best-in-Class companies maintain high or complete visibility into endpoint compliance and malware status both before and after network admission [OBS-002].

Key findings highlight that IT security and operations departments primarily drive NAC requirements [OBS-012]. The leading driver for adopting NAC solutions was the desire to reduce malware propagation incidents, cited by 59% of respondents [OBS-018], with 67% indicating that protecting against zero-day infections is very important [OBS-020]. Despite these risks, only 25% of respondents were using NAC technologies to segment dangerous machines [OBS-010]. Best-in-Class organizations were almost twice as likely to address security and compliance issues through automated systems for monitoring and enforcing endpoint security policies [OBS-033]. These organizations prioritized remediation actions such as redirecting endpoints to remediation resources, quarantining them in VLANs, or completely preventing network connection [OBS-045], [OBS-046].

The study noted that Best-in-Class companies actively addressed malware propagation and security policy compliance through NAC implementation, which resulted in reduced staffing needs, increased operational efficiency, and decreased malware occurrences [OBS-071], [OBS-073]. While these organizations were twice as likely to increase headcount, the deployment of NAC solutions ultimately led to headcount staying the same or decreasing [OBS-034]. Data indicated that NAC had a positive influence on reducing malware within the enterprise [OBS-062]. However, challenges for Best-in-Class companies included allocating budget for implementation and maintenance, as well as securing end-user acceptance of controls [OBS-072]. Companies that rejected NAC solutions cited cost and impact on current network infrastructure as the top reasons, each accounting for 64% of responses [OBS-037].

Regarding future planning, the material states that among Best-in-Class respondents, the leading security solution area under consideration or adoption within the next 12-24 months was information leak prevention at 60% [OBS-075]. This was followed by log management, intrusion prevention systems, and security information/event management systems, each at 45% [OBS-075].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Best in Class companies, on the other hand, understand the risk of non-managed PCs and they are doing something about it – now. `[ps=4]`
- [OBS-012] etwork access control requirements for most companies are driven primarily within IT security and operations departments (Figure 3) which makes sense beNcause these departments are directly responsible for the infrastructure and resources in question. `[ps=4]`
- [OBS-015] While greater than three-quarters of those responding indicated they have non-managed PCs connecting to their corporate LANs more frequently than once a week, by and large, those same companies have limited visibility into their endpoint security compliance states (Figure 4). `[ps=4]`
- [OBS-033] What is particularly interesting about the top responses to NAC challenges is that Best in Class companies are almost twice as likely to address security and compliance issues through implementation of automated systems to monitor and enforce endpoint security policies. `[ps=4]`
- [OBS-052] An important performance gauge of any network security product is overall satisfaction (Figure 17). `[ps=4]`
- [OBS-057] Assessing endpoint compliance (Figure 18) is very important to understanding the big picture of risks in the enterprise. `[ps=4]`
- [OBS-070] Best in Class companies have good visibility into the compliance of endpoints in their network `[ps=4]`
- [OBS-072] • When implementing NAC Best in Class companies are most challenged with allocating budget for implementation and maintenance, as well as end user acceptance of controls `[ps=4]`
- [OBS-075] Across Best in Class respondents, the leading security solution area (Table 3) under consideration or adoption within the next 12-24 months is information leak prevention (60%), followed by both log management and intrusion prevention systems (45%) and security information / event management systems (44%) rounding out the top four. `[ps=4]`
- [OBS-002] Best in Class companies currently have either high or complete visibility of their endpoint compliance to security configuration and are also able to detect the endpoints malware infection state pre-admission, post-admission, or both. `[ps=3]`
- [OBS-020] Further supporting the reduction of incidents of malware propagation as a leading driver in support of NAC, 67% of companies studied responded that it is very important for them to protect their internal network against zero-day infections (such infections that might circumvent traditional signature based antivirus technology), followed by 28% that indicated it is only somewhat important, and 5% f `[ps=3]`
- [OBS-037] Of the companies that rejected a NAC solution (Figure 12), respondents indicated the top reasons, both at 64%, were cost and impact to current network infrastructure. `[ps=3]`
- [OBS-045] When asked to rate the importance of the following types of remediation actions, Best in Class respondents indicated that providing redirection to remediation resources was the most important, followed by quarantining the endpoint from other network resources and endpoints, quarantining the endpoint in a VLAN, completely preventing the connection to the network, and varying response based on polic `[ps=3]`
- [OBS-046] Best in Class respondents bumped “vary response based on policy violation” further down the list, in favor of “quarantining the endpoint in a VLAN,” and “completely preventing connection to the network.” `[ps=3]`
- [OBS-062] When looking at the big picture to see if NAC has had a positive influence on the reduction of malware in the enterprise, the data shows an affirmative answer (Figure 19). `[ps=3]`
- [OBS-071] • Best in Class companies are actively addressing malware propagation and security policy compliance through implementation of NAC solutions `[ps=3]`
- [OBS-034] Best in Class organizations are also twice as likely to increase headcount, yet results show that by deploying NAC solutions, headcount either stayed the same or decreased. `[ps=2]`
- [OBS-073] • Best in Class companies are reducing staffing, increasing operational efficiency, and decreasing occurrence of malware infection through implementation of automated NAC solutions `[ps=2]`
- [OBS-003] Our research unsurprisingly shows that over 75% of surveyed companies allow employee, contractor, partner, auditor, and guest connections to the network from nonmanaged PCs. `[ps=0]`
- [OBS-004] Figure 1 shows the level of visibility organizations have into their security configuration policies. `[ps=0]`
- [OBS-006] On the flip side, the majority (57% on average) don’t know the actual annual financial risk represented by a compliance failure, as shown in Figure 2. `[ps=0]`
- [OBS-007] Figure 2 shows the representative costs reported for compliance violations in various areas. `[ps=0]`
- [OBS-010] Yet only 25% of respondents are currently using NAC technologies to intelligently segment dangerous machines, and address the risk of zero-day infections. `[ps=0]`
- [OBS-011] When asked to qualify the actual cost of a non-compliance event (Figure 2), a surprising number of respondents indicated that a compliance failure would cost millions. `[ps=0]`
- [OBS-018] When asked about the top drivers that influenced their decision to purchase or implement NAC solutions (Figure 5) respondents indicated that their top driver is to reduce the incidents of malware propagation (with 59%), followed by controlling network access for staff, partners, and contractors (with 53%). `[ps=0]`
