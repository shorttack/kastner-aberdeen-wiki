---
title: "Novell NetWare / IntranetWare"
slug: "novell-netware"
page_type: "technology"
tags: ["type/technology", "category/operating-system", "era/1983-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "novell-netware"
category: "operating-system"
vendor: "Novell"
era: "1983-present"
lifecycle_at_study: "dominant-lan"
lifecycle_current: "legacy-unsupported"
occurrence_count: 24
prescience_max: 5.0
prescience_mean: 4.0
prescience_obs_count: 14
---

# Novell NetWare / IntranetWare

> Dominant workgroup network OS; RISC/Unix suppliers required to provide NetWare interoperability support
>
> [merged from netware] Long-dominant NOS; IntranetWare version incorporating Internet/extranet connectivity; threatened by NT 5.0.


## Summary

Novell NetWare was a dominant local area network operating system that held the leading market share in its category ([[study-nti-12-client-server-goals-1993-15a519|OBS-008]]). The technology evolved from earlier versions to NetWare 4.0, which introduced enterprise-wide directory services ([[study-nti-12-client-server-goals-1993-15a519|OBS-008]]). By 1998, the product line had expanded into IntranetWare, which maintained a dominant position in the network operating system market ([[study-intern~1-45df51|OBS-020]]). During this period, Novell also acquired USL, the holder of Unix System 5.4, and Digital Research, the author of DR-DOS ([[study-nti-3-pc-and-ws-1993-17d49b|OBS-022]]).

Microsoft Windows NT Server emerged as a main competitor to NetWare in 1996, encroaching on its territory through wizard tools and a departmental deployment model ([[study-aberdeen-1996-microsoft-windows-nt-server-40|OBS-009]]). At that time, NT Server provided NT Directory Services that managed NetWare 2.x and 3.x servers, but not version 4.x ([[study-aberdeen-1996-microsoft-windows-nt-server-40|OBS-009]]). Analysts predicted that NT would displace NetWare in enterprise deployments, with most new NT sales coming at the expense of NetWare, OS/2, and SCO ([[study-aberdeen-1996-microsoft-windows-nt-server-40|OBS-013]]). A dual workgroup operating system strategy utilizing both Windows NT and Novell NetWare was considered pragmatic in 1995 ([[study-itthar-1-4-32f824|OBS-002]]).

Interoperability between NetWare and NT Server became a key agenda item in 1996 ([[study-aberdeen-1996-risc-unix-market|OBS-065]]). Between 1996 and 1998, workgroup interoperability improved significantly, with NT integration becoming a standard feature for RISC and Unix systems by 1997 ([[study-aberdeen-1996-risc-unix-market|OBS-073]]). Despite these advances, NetWare faced security limitations because its security mechanisms were restricted to NetWare-only platforms and were incompatible with other enterprise systems ([[study-1997-tme-10-security-management-8178c6|OBS-018]]). In 1998, questions were raised regarding the viability of both Novell as a company and NetWare as a product ([[study-mockup~1-ca8fde|OBS-001]]).

By 1999, NetWare had lost its dominant network operating system position to Windows NT ([[study-aberdeen-1996-microsoft-windows-nt-server-40|OBS-016]]). However, in 1998 and 1999, Novell was assessed as not being a dead company, with NetWare and IBM OS/2 Warp Server expected to play key roles in Internet infrastructure through directory services and intranet support ([[study-1999pr~2-cd0049|OBS-008]]). NetWare remained one of the dominant network operating systems that enterprises needed to integrate with the Internet in 1999 ([[study-1999-aberdeengroup-newsletter-april-1999-d157ec|OBS-018]]). The eventual outcome saw Novell acquired by Attachmate in 2011 for $2.2 billion, leading to the discontinuation of the NetWare product ([[study-1999-aberdeengroup-newsletter-april-1999-d157ec|OBS-019]]). The technology was effectively obsolete by that time, and Novell technologies were eventually absorbed into OpenText in 2023 ([[study-aberdeen-1996-microsoft-windows-nt-server-40|OBS-016]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Main competitor; NT Server now provides NTDS that manages NetWare 2.x and 3.x servers (not 4.x); NT encroaching on NetWare territory via wizard tools and departmental deployment model `[ps=5]` — [[study-aberdeen-1996-microsoft-windows-nt-server-40]]
- Dual workgroup-OS strategy built around Windows NT/AS and Novell NetWare is pragmatic `[ps=5]` — [[study-itthar-1-4-32f824]]
- Most new NT Server sales will be into new environments or at expense of OS/2, NetWare, and SCO competitors; NT staying in the race for long-haul keeping pressure on all competitors `[ps=4]` — [[study-aberdeen-1996-microsoft-windows-nt-server-40]]
- IntranetWare maintaining NOS dominance; EJB as infrastructure strategy; must prevent NT 5.0 erosion; Eric Schmidt-led Java/Internet plan; execution remains to be seen `[ps=4]` — [[study-intern~1-45df51]]
- Novell is not a dead company; NetWare and IBM OS/2 Warp Server can play key roles in Internet Infrastructure via directory services and intranet workgroup support `[ps=3]` — [[study-1999pr~2-cd0049]]
- Aberdeen expects Novell’s announced strategy and products to bridge current enterprise networking and its next form for most businesses with NetWare installed. `[ps=3]` — [[study-novells-intranetware-look-what-youve-got-90e657]]
- NetWare security limited to NetWare-only platforms; incompatible with other enterprise systems `[ps=0]` — [[study-1997-tme-10-security-management-8178c6]]
- One of dominant NOSs that enterprises must integrate with Internet `[ps=0]` — [[study-1999-aberdeengroup-newsletter-april-1999-d157ec]]
- Acquired USL (Unix System 5.4) and DR-DOS author Digital Research `[ps=0]` — [[study-nti-3-pc-and-ws-1993-17d49b]]
- Novell acquired by Attachmate in 2011 for $2.2B; NetWare product discontinued `[ps=-1]` — [[study-1999-aberdeengroup-newsletter-april-1999-d157ec]]
- NetWare lost dominant NOS position to Windows NT by 1999; Novell acquired by Attachmate 2011 for $2.2B; NetWare effectively obsolete; Novell technologies eventually absorbed into OpenText (2023) `[ps=-1]` — [[study-aberdeen-1996-microsoft-windows-nt-server-40]]
- Increase workgroup interoperability (NetWare and NT Server) `[ps=-1]` — [[study-aberdeen-1996-risc-unix-market]]
- Workgroup interoperability improved significantly 1996-1998: HP-UX Advanced Server for NT integration; IBM AIX and NT integration tools; Samba protocol (Unix-NT file sharing) matured rapidly; Novell NetWare for Unix expanded. NT integration became standard RISC/Unix feature by 1997. Prediction confirmed. `[ps=-1]` — [[study-aberdeen-1996-risc-unix-market]]
- Dominant LAN OS market share; NetWare 4.0 moving to enterprise-wide directory services `[ps=-1]` — [[study-nti-12-client-server-goals-1993-15a519]]
- Interviews with senior network managers in North America and Europe found NetWare firmly entrenched as their enterprise network operating system of choice. — [[study-december-1996-january-1997-abstracts-a52163]]
- Windows NT Server was gaining quickly as a network operating system while Novell's NetWare still held the major NOS market share. — [[study-desktop-os-plans-rubenesque-ae1bf5]]
- Many companies viewed Windows NT Server as a possible enterprise NOS replacement for NetWare, while IS saw the change as a major drain on budget and staff resources. — [[study-desktop-os-plans-rubenesque-ae1bf5]]
- Aberdeen reports that Novell NetWare was the most commonly installed NOS at AS/400 sites at the time. — [[study-ibm-as-400-integrated-pc-server-intellig-d94fc6]]
- Interviews with senior network managers in North America and Europe found that Novell’s NetWare was firmly entrenched as their enterprise network operating system of choice. — [[study-novells-intranetware-look-what-youve-got-90e657]]
- A Fortune 500 firm switching from Novell NetWare reported a ping test message returned approximately 100 times slower than under NetWare. — [[study-windows-nt-server-4-0-first-anniversary-b3d292]]
