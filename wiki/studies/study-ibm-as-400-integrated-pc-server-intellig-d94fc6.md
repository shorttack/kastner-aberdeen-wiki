---
title: "IBM AS/400 Integrated PC Server: Intelligently Engineering NT Integration To Meet Real IS Requirements"
slug: "study-ibm-as-400-integrated-pc-server-intellig-d94fc6"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "ibm-as-400-integrated-pc-server-intellig-d94fc6"
author: "John Logan"
date: "1998-02-01"
pub_year: 1998
type: "product-profile"
subject_domain: "server-integration"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/20000303151815/http://www.as400.ibm.com:80/conslt/ntaberd.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "low"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 4.0
prescience_mean: 2.7
prescience_obs_count: 6
---

# IBM AS/400 Integrated PC Server: Intelligently Engineering NT Integration To Meet Real IS Requirements


## Overall prescience

- **Overall verdict:** low, average 2.70 of 5 on 5 scored claims, scored against searched sources

> This publication examines IBM’s Windows NT Server Integrated PC Server for the AS/400, including its hardware configuration, operating-system support, administration, backup, and data-integration capabilities. It compares the integrated server with standalone PC servers and discusses uses in smaller enterprises and geographically distributed sites, including Aberdeen’s expectations for future deployments.


_Published 1998, author **John Logan**, type **product-profile**._


## Summary

This 1998 study by John Logan examines IBM’s Windows NT Server Integrated PC Server (IPCS) for the AS/400, analyzing its hardware configuration, operating-system support, administration, backup, and data-integration capabilities [Abstract]. The report compares this integrated solution with standalone PC servers and discusses its application in smaller enterprises and geographically distributed sites [Abstract]. The IPCS is designed as an add-on board featuring an Intel Pentium Pro processor for RISC-based AS/400 systems, supporting up to 16 installations per system with hot spare failover capabilities [OBS-001][OBS-006]. It runs on OS/400 V4R2 and later versions, and Microsoft certified it as an approved hardware platform for NT 4.0 [OBS-003][OBS-004].

The study highlights several operational advantages of the integrated server, including lower support costs, reduced remote PC LAN staffing needs, and faster data transfer [OBS-013]. Administration is streamlined through IBM’s integrated tools, which synchronize user accounts and passwords between AS/400 and NT, while backup utilities allow NT files to be stored on AS/400 tape [OBS-007][OBS-008]. For data integration, the report notes that AS/400 Client Access is more efficient than generic ODBC for moving data between DB2/400 and NT Server databases, though MQSeries can also handle cross-platform transactions with additional programming [OBS-009][OBS-011]. Remote management is facilitated by NetFinity, which handles software distribution, hardware inventory, and event monitoring [OBS-012].

Aberdeen Group projected that enterprises replacing end-user PCs with network computers or Windows Terminals could utilize Microsoft's Hydra terminal server with the IPCS to deliver productivity applications [OBS-018]. The firm anticipated excellent customer acceptance of the IPCS, expecting it to consolidate existing standalone NT Server functions and drive new accounts to select the AS/400e for next-generation business-critical applications [OBS-021]. Regarding software timelines, the study advised users to expect NT 5.0 support on OS/400 V4R3 once both were generally available, noting that OS/400 V4R3 was expected later in 1998 while NT 5.0 was not expected until 1999 [OBS-005]. This expectation aligned with reports that Microsoft had postponed NT Server 5.0 general availability well into 1999 [OBS-020].

The report contrasts the IPCS with standalone PC servers, noting that standalone units could adopt newer Intel processors sooner and scale with multiple processors, although many larger NT applications were often I/O-bound and rarely utilized more than two CPUs effectively [OBS-014]. Aberdeen believed that acquisition price would be a neutral factor in evaluations between the two options [OBS-015]. At the time of the study, Novell NetWare was the most commonly installed network operating system at AS/400 sites, and over 20,000 AS/400 customers had already implemented various IPCS solutions, such as NetWare and Lotus Domino, with highly positive results [OBS-016][OBS-017]. The IPCS also allowed hosting of complementary applications available on NT but not yet on OS/400, integrated with appropriate security controls [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-013] Aberdeen judges that integrating NT Server with the AS/400 can lower support costs, reduce remote PC LAN staffing needs, consolidate NT servers, and provide shared infrastructure services and faster data transfer. `[ps=4]`
- [OBS-018] Aberdeen projects that enterprises replacing end-user PCs with network computers or Windows Terminals could use Microsoft's Hydra terminal server with NT Server on the IPCS to deliver productivity applications. `[ps=4]`
- [OBS-021] Aberdeen anticipates excellent AS/400 customer acceptance of the Windows NT Server IPCS, including consolidation of existing standalone NT Server functions, and expects new accounts to select the AS/400e for next-generation business-critical applications. `[ps=3]`
- [OBS-005] Aberdeen told users to anticipate support for NT 5.0 on OS/400 V4R3 once both were generally available: later in 1998 for OS/400 V4R3 and not until 1999 for NT 5.0. `[ps=1.5]`
- [OBS-015] Aberdeen believes the acquisition price of an IPCS or standalone PC server will be a neutral factor in evaluations. `[ps=1]`
- [OBS-009] Aberdeen describes AS/400 Client Access as a more efficient way than generic ODBC to move data between DB2/400 and an NT Server database. `[ps=0]`
- [OBS-001] IBM designed the IPCS as an add-on board with an Intel Pentium Pro processor for RISC-based AS/400 systems.
- [OBS-002] The Windows NT Server IPCS has one 200-MHz Pentium Pro processor, 64 MB to 512 MB of memory, Ethernet and Token Ring adapter options, and serial and parallel ports.
- [OBS-003] The Windows NT Server IPCS is supported with OS/400 V4R2 and future operating systems, and runs only on RISC-based AS/400 models.
- [OBS-004] Microsoft certified the AS/400 Windows NT Server IPCS as an approved hardware platform for NT 4.0.
- [OBS-006] The IPCS can support up to 16 installations in one AS/400, and a designated hot spare can take over for a failed IPCS without reloading NT.
- [OBS-007] IBM's integrated administration can add AS/400 users to NT, delete them when removed from AS/400, and synchronize password changes.
- [OBS-008] NT Server files can be backed up to AS/400 tape using NT Server's Backup Utility or Seagate's Backup Exec.
- [OBS-010] Aberdeen says DataPropagator, packaged with DB2/NT and DB2/400, provides data interchange functionality and options.
- [OBS-011] IBM's MQSeries can establish transactions between AS/400 and NT Server applications, but this approach requires more custom programming and translation.
- [OBS-012] Aberdeen reports that NetFinity can distribute software, control remote NT consoles and PCs, inventory hardware and software, and monitor events, processes, and key files.
- [OBS-014] Aberdeen reports that standalone PC servers can use newer Intel processors sooner and can scale with multiple processors, while many larger NT applications become I/O-bound and rarely use more than 2 CPUs effectively.
- [OBS-016] Aberdeen reports that over 20,000 AS/400 customers had implemented NetWare, Lotus Domino, Warp Server/400, and other IPCS implementations with highly positive results.
- [OBS-017] Aberdeen reports that Novell NetWare was the most commonly installed NOS at AS/400 sites at the time.
- [OBS-019] Aberdeen says complementary applications not yet available on OS/400 but available on NT can be hosted on the IPCS and integrated with appropriate security controls.
- [OBS-020] Microsoft had postponed NT Server 5.0 general availability well into 1999, according to Aberdeen.
