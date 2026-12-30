---
title: "Data General's Cybershield: Security Solutions for Advancing Business on the Net"
slug: "study-aberdeen-1996-data-generals-cybershield-security-solutions-advancing"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-data-generals-cybershield-security-solutions-advancing"
author: "Aberdeen Group"
date: "1996-12-01"
pub_year: 1996
type: "market-study"
subject_domain: "internet-security"
methodology: "industry-analysis, competitive-profiling, field-research"
source_file: "1996 Data Generals CyberShield security solutions advancing.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 3.25
prescience_obs_count: 22
---

# Data General's Cybershield: Security Solutions for Advancing Business on the Net


## Overall prescience

- **Overall verdict:** medium, average 3.25 of 5 on 8 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.82 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.23 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group profiles Data General's Cybershield security platform, an integrated suite built on the B2-level secure DG/UX operating system (B2SO), designed to protect enterprise Intranets and electronic commerce applications. The study documents IS executives' concerns about network security and the inadequacy of standalone firewalls, then validates Cybershield's ability to segregate users, applications, and data with minimal performance impact. Aberdeen recommends Cybershield as a superior alternative to component-based point solutions for IS executives deploying Internet-facing business applications.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The Aberdeen Group study examined Data General’s Cybershield, an integrated security platform built on the B2-level secure DG/UX operating system, designed to protect enterprise Intranets and electronic commerce applications [Abstract]. The research focused on the concerns of IS executives regarding the lack of control over networked information assets [OBS-001] and the inadequacy of standalone firewalls for complex, web-enabled applications [OBS-002]. At the time of the study, integrated off-the-shelf security solutions were described as nowhere to be found [OBS-003], prompting Data General to pursue a strategy of offering a one-stop-shopping platform rather than component assembly [OBS-008].

Key findings highlighted the B2SO security architecture, which utilized three-region compartmentalization to segregate network traffic, administrative access, and application data [OBS-005]. The network region isolated external traffic, the admin region prevented administrators from accessing production applications, and the application/data region protected systems from viruses [OBS-012][OBS-013][OBS-014]. IS managers reported negligible performance degradation from these controls, with users often unaware that security measures were operating [OBS-006]. The platform consolidated various functions, including app-level firewalls, authentication servers, anti-virus, and encryption, into a single system [OBS-004], allowing existing applications to be reused without modification due to identical ISV libraries [OBS-007][OBS-022].

The study forecasted that integrated security platforms would outperform component point-solutions for enterprise internet security [OBS-016]. It also predicted that electronic commerce would require OS-level security controls and role-based compartmentalization to be viable [OBS-017]. Additionally, the report suggested that IS executives would be well-served to evaluate Cybershield for protecting enterprise Intranets [OBS-015].

Later outcomes indicated that the industry validated the thesis of integrated platforms, with unified security solutions dominating the market while point-solution assembly declined [OBS-019]. The prediction regarding OS-level and role-based security becoming an industry standard was also confirmed, with subsequent models like RBAC, OAuth2/OIDC, and zero-trust validating the 1996 thesis [OBS-020]. However, the Cybershield product itself was discontinued after EMC acquired Data General in October 1999, and neither DG/UX nor Cybershield were carried forward [OBS-018].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] More worried than ever about lack of control over networked information assets `[ps=4]`
- [OBS-003] Integrated off-the-shelf security solutions are nowhere to be found `[ps=4]`
- [OBS-015] IS executives would be well-served to evaluate DG Cybershield for protecting enterprise Intranets `[ps=4]`
- [OBS-002] Firewalls not designed for: complex web-enabled apps, limiting intranet access, segregating parties, or blocking admin access `[ps=3]`
- [OBS-008] Integrated platform strategy: one-stop-shopping for intranet/e-commerce security vs. component assembly `[ps=3]`
- [OBS-011] IS managers cannot cost-effectively improve security of Wintel clients; focusing on auth alternatives `[ps=3]`
- [OBS-017] E-commerce will require OS-level security controls and role-based compartmentalization to be viable `[ps=3]`
- [OBS-016] Integrated platforms will outperform component point-solutions for enterprise internet security `[ps=2]`
- [OBS-007] Existing applications can be reused on Cybershield without modification; ISV libraries identical to standard Unix `[ps=0]`
- [OBS-021] IS managers confirm consolidated firewall and secure application servers with WAN connections onto single Cybershield `[ps=0]`
- [OBS-004] Single platform consolidating: app-level firewall, auth server, anti-virus, encryption, web server, mail, news `[ps=-1]`
- [OBS-005] Three-region compartmentalization: network, admin, application/data; mandatory access controls; role-based access `[ps=-1]`
- [OBS-006] Negligible performance degradation reported by IS managers; users unaware security controls operating `[ps=-1]`
- [OBS-009] IS executives deploying Intranet and electronic commerce applications requiring OS-level security `[ps=-1]`
- [OBS-010] Encryption and strong authentication in-plan for all new net-based projects `[ps=-1]`
- [OBS-012] Isolates network traffic; prevents unauthorized access from external networks `[ps=-1]`
- [OBS-013] Prevents administrators from acquiring access to production applications and data `[ps=-1]`
- [OBS-014] Protects applications and data; isolates viruses from production systems `[ps=-1]`
- [OBS-018] Discontinued after EMC acquisition of DG in Oct 1999; DG/UX and Cybershield not carried forward `[ps=-1]`
- [OBS-019] Industry validated: unified security platforms (Checkpoint, Cisco PIX, Palo Alto NGFW) dominated; point-solution assembly declined `[ps=-1]`
- [OBS-020] OS-level and role-based security became industry standard; RBAC, OAuth2/OIDC, and zero-trust all validate 1996 thesis `[ps=-1]`
- [OBS-022] ISV libraries identical on B2SO and standard Unix; no application changes required `[ps=-1]`
