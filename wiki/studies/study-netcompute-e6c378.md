---
title: "NC Server White Paper -- DRAFT"
slug: "study-netcompute-e6c378"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "netcompute-e6c378"
author: "Network Computer, Inc. (NCI) / Aberdeen Group"
date: "1997-01-01"
pub_year: 1997
type: "white-paper"
subject_domain: "network-computing"
methodology: "product-specification, industry-analysis"
source_file: "NetCompute.docx"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 4.0
prescience_obs_count: 20
---

# NC Server White Paper -- DRAFT


## Overall prescience

- **Overall verdict:** medium, average 4.00 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.00 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.15 over 20 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This draft white paper describes the NC Server from Network Computer, Inc. (NCI), a platform enabling network computing via a three-tier architecture of OS substrate, required system services, and NC applications. The document details NC components including initialization (BOOTP/DHCP), authentication (smart card), file system (NFS), print services, and applications (Oracle-based productivity tools, web server, mail, billing). The NC Server is positioned as a low-cost, centrally managed alternative to desktop PCs.


_Published 1997, author **Network Computer, Inc. (NCI) / Aberdeen Group**, type **white-paper**._


## Summary

The study examines the NC Server platform developed by Network Computer, Inc. (NCI), describing it as a low-cost, centrally managed alternative to traditional desktop PCs [OBS-015]. The architecture is defined by a three-tier structure consisting of an OS substrate, required system services, and NC applications [OBS-001]. The OS substrate supports various operating systems, including DEC Unix, HP/UX 10, IBM AIX, Sun SPARC Solaris, and Windows NT, alongside a low-cost NCI-branded option [OBS-002].

Key technical findings detail the mechanisms for initialization, authentication, and service delivery. Initial client initialization relies on a BOOTP-based protocol to provide IP addresses and software images [OBS-003], while authentication utilizes a smart card combined with a password or PIN to offer higher security than magnetic stripes and enable VPN capabilities [OBS-005]. The system employs a centralized file storage model based on Sun NFS, meaning NC clients possess no local storage [OBS-007]. Management and authorization are handled through web-based tools derived from Oracle Enterprise Manager, with authorization standards based on LDAP to model user-resource mappings and support charging for access [OBS-006], [OBS-014].

The platform supports a suite of applications and services, including Oracle-based productivity tools known as 'Hatrick', a web server, and a mail system based on Oracle InterOffice [OBS-008], [OBS-009], [OBS-010]. Licensing is managed via the NC Application Manager, which allows for pay-per-use models and integrates with Oracle Enterprise Manager [OBS-017]. The study positions network computing as the next step in the evolution of computing, where all data is stored on the network [OBS-019]. The NC Server claims scalability to accommodate several thousands of users, emphasizing low cost of operation and security [OBS-011].

Regarding future developments, the material states that DHCP will serve as the future NC initialization protocol, offering more flexible IP allocation and improved scalability for large deployments [OBS-004]. It also forecasts that NC Childsafe will evolve from its initial integration with Surfwatch to use Oracle Context language processing for dynamic filtering [OBS-016]. The study asserts that the NC Server will maintain backward compatibility with NC Clients for a maximum period of four years [OBS-012].

 It explicitly states that the survival of the NC Server and NCI is unknown [OBS-013]. Similarly, the actual adoption of network computing thin clients is listed as unknown [OBS-020].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-015] Low-cost centrally administered alternative to traditional PC infrastructure; targets SOHO, Education, Community, Enterprise `[ps=5]`
- [OBS-019] Network computing is next step in evolution of computing; everything stored on network `[ps=4]`
- [OBS-011] Key values: low cost of operation, security, scalability to accommodate several thousands of users `[ps=3]`
- [OBS-008] Oracle Java-based suite 'Hatrick': word processor, spreadsheet, slide-show; integrates with Oracle InterOffice `[ps=0]`
- [OBS-009] Value-added implementation of Oracle Web Server; supports NC Required Services and NC Childsafe `[ps=0]`
- [OBS-010] Based on Oracle InterOffice; includes gateways to popular mail environments, POP3 support `[ps=0]`
- [OBS-012] NC Server will be backward compatible with NC Clients for maximum period of four years `[ps=0]`
- [OBS-013] unknown `[ps=0]`
- [OBS-020] unknown `[ps=0]`
- [OBS-001] Three-tier: NC OS Substrate + NC Required System Services + NC Applications `[ps=-1]`
- [OBS-002] DEC Unix, HP/UX 10, IBM AIX, Sun SPARC Solaris, Windows NT; plus low-cost NCI-branded substrate `[ps=-1]`
- [OBS-003] BOOTP-based; provides IP address and software images to NC Clients `[ps=-1]`
- [OBS-004] DHCP -- more flexible IP allocation; important scalability for large deployments `[ps=-1]`
- [OBS-005] Smart card (NC Card) + password/PIN; higher security than magnetic stripe; enables VPN `[ps=-1]`
- [OBS-006] Based on LDAP; models user/resource mappings; supports charging for resource access `[ps=-1]`
- [OBS-007] Based on Sun NFS; centralized file storage (NC clients have no local storage) `[ps=-1]`
- [OBS-014] Web-based management tools based on Oracle Enterprise Manager; single-transaction user provisioning `[ps=-1]`
- [OBS-016] Integrates with Surfwatch web content filter; future: Oracle Context language processing for dynamic filtering `[ps=-1]`
- [OBS-017] Pay-per-use or license software via NC Application Manager; integrates with Oracle Enterprise Manager and NC Authorization `[ps=-1]`
- [OBS-018] Integrates with Oracle Financial Application Suite for complete business support solution `[ps=-1]`
