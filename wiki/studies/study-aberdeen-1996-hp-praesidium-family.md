---
title: "Hewlett-Packard's Praesidium: A Family of Products To make Business on the Net A Reality"
slug: "study-aberdeen-1996-hp-praesidium-family"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-hp-praesidium-family"
author: "Aberdeen Group"
date: "1996-09-09"
pub_year: 1996
type: "market-study"
subject_domain: "Internet-security-electronic-commerce"
methodology: "industry-analysis, competitive-profiling, document-review"
source_file: "1996 Hewlett-Packard_s Praesidium Family apr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: 3.17
prescience_obs_count: 20
---

# Hewlett-Packard's Praesidium: A Family of Products To make Business on the Net A Reality


## Overall prescience

- **Overall verdict:** medium, average 3.17 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.10 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.40 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This Aberdeen Group profile, dated September 9, 1996, evaluates Hewlett-Packard's Praesidium security framework for enterprise Internet and Intranet transaction security. The study examines HP's VirtualVault trusted gateway, Praesidium Authorization Server, ImagineCard smart card authentication, and the International Cryptography Framework (ICF), positioning them as a comprehensive solution for moving enterprises from pilot electronic commerce projects to production-grade deployments.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The 1996 Aberdeen Group study evaluated Hewlett-Packard’s Praesidium security framework, designed to help enterprises transition from pilot electronic commerce projects to production-grade deployments [OBS-001]. The framework comprised four main components: VirtualVault, a B1-class trusted gateway that isolates web servers from Intranet resources; the Praesidium Authorization Server, which utilized role-and-rules-based authorization to separate identity from back-end systems; the International Cryptography Framework (ICF), an open standard intended to resolve national encryption export control issues; and ImagineCard, a smart card for multi-credential authentication [OBS-001] [OBS-002] [OBS-004] [OBS-017]. At the time, IS executives were testing small-scale pilot projects but found point solutions inadequate, often keeping internal commerce networks physically disconnected from corporate networks for security [OBS-005].

Aberdeen predicted that integrated security frameworks would prevail over point solutions for production-grade enterprise e-commerce, concluding that the Praesidium approach would succeed [OBS-006]. The study also forecasted that role-and-rules-based authorization would replace mechanical access control lists (ACLs) by transforming security controls into flexible business logic [OBS-008]. Additionally, the report suggested that ImagineCard might achieve universal adoption as a multi-credential smart card for both enterprise and consumer authentication [OBS-012]. The framework was modeled on HP’s successful OpenView network management strategy, aiming to recruit ISV partners to build an ecosystem [OBS-016].

Regarding specific technologies, the study noted that Praesidium planned to integrate with the SET protocol for credit card transactions, citing SET and X.509 as key authentication standards [OBS-010]. The ICF was designed to allow enterprises to use politically approved cryptography per political boundary, thereby resolving the impasse of national encryption export controls [OBS-004] [OBS-018]. Furthermore, the framework offered potential cost savings, potentially reducing or eliminating the $300,000 up-front cost associated with establishing an account with a third-party Certificate Authority for enterprises with large transaction volumes [OBS-014].

The material states that Aberdeen’s prediction regarding the dominance of integrated frameworks was verified, as the enterprise security market consolidated around such platforms, with IAM solutions from vendors like RSA, IBM, and Microsoft becoming the industry standard by 2005 [OBS-007]. Similarly, the forecast that role-based access control (RBAC) would supplant traditional ACLs proved correct, with RBAC becoming the dominant enterprise authorization model and the NIST RBAC standard published in 2004 [OBS-009]. However, the specific technologies evaluated did not all succeed as anticipated; the SET protocol was abandoned by 2001 in favor of SSL/TLS and 3D Secure [OBS-011], and ImagineCard did not achieve universal adoption, with smart card usage remaining limited in enterprises until the PKI/FIDO era and mainstream consumer adoption occurring through Visa and Mastercard rather than HP’s framework [OBS-013].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-008] Aberdeen predicts role-and-rules-based authorization will replace mechanical ACL-based security controls; transforming mechanical controls into business-logic `[ps=4]`
- [OBS-015] HP Praesidium could do for commercial cyber-transactions what vaults did for banks; provides tools for IS executives to secure Intranet and conduct Internet commerce `[ps=4]`
- [OBS-006] Aberdeen concludes point-solutions will not work for production-grade enterprise e-commerce; integrated framework required; Praesidium approach will prevail `[ps=3]`
- [OBS-014] Praesidium could reduce or eliminate $300,000 up-front cost to establish account with third-party CA; enterprises with large transaction volumes can run own secured back-end operations `[ps=3]`
- [OBS-018] ICF resolves national encryption export control impasse; enables per-country crypto policy; protects credentials and message traffic in transit over wire and wireless networks `[ps=3]`
- [OBS-012] ImagineCard may provide features needed for universal adoption as a multi-credential smart card for enterprise and consumer authentication `[ps=2]`
- [OBS-001] Modular yet integrated security framework: VirtualVault (trusted gateway) + Authorization Server (business-logic) + ICF (crypto framework) + ImagineCard (authentication); business-logic-driven vs mechanical ACL approach `[ps=-1]`
- [OBS-002] B1 class SecureWare; protected reference monitor isolates web-server from Intranet resources; roles-based admin eliminating superuser; real-time audit log monitoring; already deployed by Federal banks for Internet banking `[ps=-1]`
- [OBS-003] Role-and-rules-based authorization separating identity/authorization from back-end; authorized access by app/app-server/location/time-of-day/day-of-week/roles; secured replication for HA `[ps=-1]`
- [OBS-004] Designed to resolve national encryption export control impasse; enables enterprises to use politically-approved crypto per political boundary; HP-proposed open standard `[ps=-1]`
- [OBS-005] IS executives testing small-scale pilot projects between trading partners; point-solutions found inadequate; internal-commerce-networks physically disconnected from corporate network for security `[ps=-1]`
- [OBS-007] Prediction verified: enterprise security market consolidated around integrated frameworks; HP Praesidium products were discontinued but the framework concept prevailed — IAM platforms (RSA, IBM Tivoli, Microsoft IAM) and unified security suites became the industry standard by 2005 `[ps=-1]`
- [OBS-009] RBAC became the dominant enterprise authorization model; NIST RBAC standard published 2004; RBAC is now the industry standard for enterprise IAM, supplanting traditional ACLs as Aberdeen predicted `[ps=-1]`
- [OBS-010] Praesidium plans to integrate with SET for credit card transactions; SET and X.509 cited as key authentication standards to support `[ps=-1]`
- [OBS-011] SET protocol was abandoned by 2001; SSL/TLS became the universal payment security standard instead; 3D Secure replaced SET. Aberdeen's implicit preference for flexible crypto frameworks was correct but SET itself failed. `[ps=-1]`
- [OBS-013] ImagineCard did not achieve universal adoption; smart card adoption in enterprise remained limited until PKI/FIDO standards era; consumer smart card payments (EMV chip) achieved mainstream adoption but through Visa/Mastercard not HP framework `[ps=-1]`
- [OBS-016] Praesidium framework intentionally modeled on HP OpenView's successful network management framework approach; ISV partner recruitment strategy parallels OpenView ecosystem development `[ps=-1]`
- [OBS-017] Credentials: passwords, smart cards, X.509 certificates, biometrics; ImagineCard for multi-credential; HP integrating diverse credential types including SET and public-key systems `[ps=-1]`
- [OBS-019] B1-class trusted gateway isolating web apps from Intranet; roles-based admin; real-time audit; goes beyond firewall protection; shields against internal threats and external `[ps=-1]`
- [OBS-020] Role-and-rules authorization separating identity from back-end; access by app/server/location/time/roles; HA replication; transforms mechanical ACLs into flexible business-logic `[ps=-1]`
