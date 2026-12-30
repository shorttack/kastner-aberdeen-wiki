---
title: "TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing"
slug: "study-1997-tme-10-security-management-8178c6"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-tme-10-security-management-8178c6"
author: "Aberdeen Group"
date: "1997-02-01"
pub_year: 1997
type: "white-paper"
subject_domain: "enterprise-security-management"
methodology: "industry-analysis, competitive-profiling, expert-opinion"
source_file: "1997 TME 10 Security Management pr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 3.5
prescience_obs_count: 20
---

# TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing


## Overall prescience

- **Overall verdict:** medium, average 3.50 of 5 on 6 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.70 over 20 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.65 over 20 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group profiles Tivoli's TME 10 Security Management product, positioning it as the first solution to bring mainframe-class security (RACF/ACF2-style) to distributed enterprise networks spanning Unix, Windows NT, Novell NetWare, and OS/390. The study documents IS executive frustrations with fragmented, platform-specific security tools and concludes that TME 10 SM fills a critical gap in Tivoli's product portfolio. Aberdeen recommends IS executives evaluate the product immediately as it resolves the longstanding challenge of consistent enterprise security policy enforcement across heterogeneous platforms.


_Published 1997, author **Aberdeen Group**, type **white-paper**._


## Summary

The Aberdeen Group study examines Tivoli’s TME 10 Security Management, positioning it as the first solution to deliver mainframe-class security, similar to RACF or ACF2, to distributed enterprise networks [OBS-002]. The product supports a heterogeneous environment including Unix, Windows NT, Novell NetWare, and OS/390 [OBS-003]. The research highlights that IS executives faced significant frustrations with existing security tools, which were often fragmented, platform-specific, and difficult to integrate [OBS-005]. These legacy solutions were described as complicated and brittle, requiring expensive integration efforts, while also failing to address organizational and business-process needs [OBS-007]. Furthermore, most available solutions were limited to protecting a single operating environment, forcing administrators to manage separate systems for each platform [OBS-008].

Key findings indicate that TME 10 Security Management addresses these gaps by employing a role-based access control (RBAC) architecture [OBS-010]. This approach utilizes system-independent security profile-records that are distributed across the network, allowing for non-intrusive installation without taking servers offline [OBS-004]. The architecture enables central management of system-wide policies, group and role authorizations, and IT resources, with profile-records pushed to subscribing nodes for local operation [OBS-011]. The study notes that this capability resolves the longstanding challenge of enforcing consistent security policies across diverse platforms, filling a critical void in Tivoli’s portfolio [OBS-002]. Additionally, the product supports various authentication methods, including passwords, DCE, and Kerberos, along with login restrictions based on time, location, and password quality [OBS-009].

The material contains forecasts regarding the product's strategic role and future development. The study predicts that TME 10 Security Management will serve as a cornerstone for integrating security components, allowing IS decision-makers to rely on it for managing security through IT transitions [OBS-014]. It also outlines a roadmap for future platform expansion, including plans to add support for ACF2/TOP SECRET on mainframes, various databases, OS/2, web servers, and smart card authentication [OBS-013]. Regarding outcomes, the material states that IBM evolved TME 10 into IBM Tivoli Identity Manager in 2001 and later into IBM Security Identity Manager, with the Tivoli brand eventually being phased out in 2013 [OBS-015]. The underlying technology survived as IBM Security Verify [OBS-015].

Aberdeen recommends that IS executives evaluate the TME 10 Security Management solution immediately, urging them to "run — not walk" to assess the product [OBS-019]. This recommendation is grounded in the view that Tivoli previously held a competitive disadvantage because it could not deliver production-grade security services that competitors already provided [OBS-001]. The study was published after IBM acquired Tivoli Systems for $743 million in 1996 [OBS-016]. Tivoli also pursued a partnership strategy through its Partner Exchange program, collaborating with over 12 security ISVs to integrate point solutions [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Tivoli had competitive disadvantage because it could not deliver production-grade security services that competitors already provided `[ps=4]`
- [OBS-002] TME 10 SM fills a glaring void in Tivoli's product portfolio by adding enterprise-class security management `[ps=4]`
- [OBS-017] RACF described as proven mainframe security; enterprise desire is RACF-equivalent for distributed computing `[ps=4]`
- [OBS-014] TME 10 SM will serve as cornerstone for integrating security components; IS decision makers can depend on it for managing security through IT transitions `[ps=3]`
- [OBS-019] Aberdeen recommends IS executives 'run — not walk — to evaluate the TME 10 Security Management solution' `[ps=3]`
- [OBS-020] DCE and Kerberos described as complicated and brittle security protocols requiring expensive lengthy in-house integration `[ps=3]`
- [OBS-003] Supports HP-UX/RISC; IBM OS/390-RACF and AIX/RISC; Windows NT Server/Intel; Novell NetWare; SunOS and Solaris/RISC — via TME v3.1+ `[ps=0]`
- [OBS-008] Most solutions limited to protecting one operating environment (NetWare-only / Unix-only / NT-only / OS/390-only) requiring separate admin per platform `[ps=0]`
- [OBS-012] Partner Exchange (TPE) program with 12+ security ISV partners to integrate point solutions: Axent; Cybersafe; Checkpoint Software; Cygnus; Dynasoft; Haystack Labs; IBM; ICL; ISS; Mergent; Memco; Trusted Information Systems `[ps=0]`
- [OBS-016] Tivoli Systems acquired by IBM for $743M in 1996 before this study was published; study written under IBM ownership `[ps=0]`
- [OBS-018] NetWare security limited to NetWare-only platforms; incompatible with other enterprise systems `[ps=0]`
- [OBS-004] Role-based access control (RBAC) using system-independent security profile-records distributed over network; non-intrusive installation without taking servers down `[ps=-1]`
- [OBS-005] Solutions too complicated and brittle (DCE/Kerberos/Sesame) requiring expensive integration `[ps=-1]`
- [OBS-006] Solutions non-interoperable placing additional burden on IS budget and deployment schedules `[ps=-1]`
- [OBS-007] Solutions technology-focused instead of organizational and business-process focused `[ps=-1]`
- [OBS-009] Passwords (default); DCE and Kerberos for admin roles; time-of-day/day-of-week login restrictions; location-based login restrictions; password quality enforcement `[ps=-1]`
- [OBS-010] Four-element RBAC: system-wide policies; group authorizations; role authorizations; IT resources — all managed centrally via security profile-records `[ps=-1]`
- [OBS-011] Security profile-records pushed to subscribing nodes enabling local operation with central management; TACF for Unix partitions root account privileges to prevent compromise `[ps=-1]`
- [OBS-013] Plans to add ACF2/TOP SECRET on mainframe; Oracle/Informix/Sybase databases; OS/2; DCE; web servers; smart card/public-key authentication; SSO; secure commerce `[ps=-1]`
- [OBS-015] IBM evolved TME 10 into IBM Tivoli Identity Manager (2001) and later IBM Security Identity Manager; Tivoli brand phased out 2013; technology survived as IBM Security Verify `[ps=-1]`
