---
title: "Tandem's NonStop Software: Enterprise Clustering For NT, Too"
slug: "study-1997-tandem-s-nonstop-software-enterprise-clustering-fo-815776"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-tandem-s-nonstop-software-enterprise-clustering-fo-815776"
author: "Aberdeen Group"
date: "1997-05-14"
pub_year: 1997
type: "white-paper"
subject_domain: "high-availability-clustering"
methodology: "industry-analysis, competitive-profiling, benchmarking, expert-opinion"
source_file: "1997 Tandem_s NonStop Software_ Enterprise Clustering For NT, Too apr.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.2
prescience_obs_count: 20
---

# Tandem's NonStop Software: Enterprise Clustering For NT, Too


## Overall prescience

- **Overall verdict:** high, average 4.20 of 5 on 5 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.70 over 20 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.70 over 20 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates Tandem's announcement of NonStop Software for Clustered Computing, which brings Tandem's 22-year fault-tolerant computing expertise to Windows NT server clusters. The study compares Tandem's NonStop SQL/MX, NonStop Tuxedo, and NonStop Services layer against Microsoft's Wolfpack clustering, concluding that Wolfpack alone is insufficient for mission-critical applications and that Tandem's approach enables 16-node NT clusters with dramatically reduced downtime versus standard NT. Aberdeen predicts Tandem will become the clustering leader for business-critical NT computing.


_Published 1997, author **Aberdeen Group**, type **white-paper**._


## Summary

The 1997 Aberdeen Group study evaluated Tandem’s announcement of NonStop Software for Clustered Computing, which applied the company’s 22-year history of fault-tolerant computing to Windows NT server clusters [OBS-001]. The analysis compared Tandem’s NonStop SQL/MX, NonStop Tuxedo, and NonStop Services layer against Microsoft’s Wolfpack clustering technology [Abstract]. The study concluded that Wolfpack alone was insufficient for mission-critical applications, whereas Tandem’s approach enabled 16-node NT clusters with significantly reduced downtime compared to standard NT [Abstract].

Key findings highlighted the limitations of Microsoft’s Wolfpack Phase 1, which was restricted to two nodes, offered only a simple failover model, and lacked the enterprise manageability required for around-the-clock uptime [OBS-002]. Consequently, Wolfpack was deemed better suited for workgroup or departmental applications rather than serving as a panacea for enterprise needs [OBS-013]. In contrast, NonStop Software allowed for clusters of up to 16 NT Server nodes, addressing the scalability obstacles of standard NT [OBS-004]. The study noted that NonStop Software resulted in six times the relative downtime of the Himalaya baseline, compared to 20 times for NT with Wolfpack and 50 times for plain NT Server [OBS-003].

The report detailed the technical capabilities of Tandem’s offerings, including the NonStop Services Layer, which provided software fault tolerance, a single application image, and cluster-wide load balancing through a three-layer architecture [OBS-009]. This layer comprised five infrastructure components, such as data access and transaction managers, enabling cross-platform application portability [OBS-019]. Additionally, Tandem’s ServerNet interconnect was described as considerably faster than Wolfpack’s TCP/IP Winsock messaging, facilitating high-bandwidth, low-latency communication [OBS-010]. NonStop Tuxedo offered BEA Tuxedo API compatibility and simplified cluster management through common databases and transaction logging [OBS-008].

Aberdeen predicted that Tandem would become the clustering leader for business-critical NT computing [Abstract]. The study asserted that Tandem had laid the foundation for entrance into new markets and guaranteed success among a blue-chip installed base [OBS-015]. The material states that Tandem’s prediction regarding the need for third-party high-availability solutions proved accurate for the 1997–2003 period [OBS-014].

Regarding later outcomes, the material notes that Compaq acquired Tandem for $3 billion in 1997, and NonStop Software continued under Compaq before being absorbed by HP in 2002 [OBS-016]. The HPE NonStop division remained active in 2026, serving mission-critical applications in financial and telecommunications sectors [OBS-016]. Microsoft’s clustering technology evolved, with Windows Server 2003 Cluster Service improving to eight nodes and Windows Server 2008 reaching 16 nodes, leading to the emergence of enterprise-grade WSFC [OBS-014].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-011] Tandem positioning for iTP — demanding combination of OLTP/e-commerce/web applications; 24x7 requirements dictate continued reliance on NonStop-class solutions `[ps=5]`
- [OBS-018] 1) Extension of Himalaya to Java/Internet; 2) same software on Himalaya and NT; 3) security of Himalaya-driven decision support on NT in future; 4) removal of NT scalability obstacles `[ps=5]`
- [OBS-002] Wolfpack Phase 1 limited to 2 nodes; only simple failover model; insufficient enterprise manageability; cannot guarantee around-the-clock uptime; better positioned for workgroup/departmental apps only `[ps=4]`
- [OBS-010] Tandem-provided ServerNet message services considerably faster than Wolfpack's TCP/IP Winsock messaging; enables high-bandwidth low-latency cluster interconnect `[ps=4]`
- [OBS-015] Tandem has laid the foundation for its entrance into new markets; NonStop Software guarantees howling success among blue-chip installed base `[ps=3]`
- [OBS-003] NonStop Software NT: 6X relative downtime vs Himalaya baseline (1X); NT with Wolfpack Phase 1: 20X; plain NT Server: 50X relative downtime `[ps=0]`
- [OBS-005] 98.8% scalability efficiency across 112 CPUs in TPC-C benchmark (Himalaya K10000); cited from Aberdeen Product Viewpoint July 15 1994 `[ps=0]`
- [OBS-008] BEA Tuxedo API compatible; cluster-wide load balancing; common databases/file system/TP logging; simplifies management of clusters `[ps=0]`
- [OBS-001] Tandem applies 22+ years of parallel-scalable computing experience to NT clusters; targets enterprise-class scalability beyond Wolfpack's 2-node limit `[ps=-1]`
- [OBS-004] NonStop Software enables up to 16 NT Server nodes in a cluster vs Wolfpack's 2 nodes `[ps=-1]`
- [OBS-006] $360M+ annual software sales cited; key accounts in finance/insurance/retail/telecoms include stock exchanges and credit-card transaction processors `[ps=-1]`
- [OBS-007] Parallel query execution via Executor Server Processes; SMP threads; parallel scans and B-tree reads; cluster-aware cost-based optimizer; runs on both Himalaya and NT clusters `[ps=-1]`
- [OBS-009] Software fault tolerance; single application image; single log for database and transactions; scalability; cluster-wide load balancing — three-layer architecture `[ps=-1]`
- [OBS-012] NonStop Software enables no-porting application scalability from NT to Himalaya; protects enterprise investments with single software stack across both platforms `[ps=-1]`
- [OBS-013] Wolfpack alone will merely better NT Server's position in workgroup/departmental applications; for the foreseeable future Wolfpack alone is no panacea for enterprise `[ps=-1]`
- [OBS-014] Microsoft Windows Server 2003 Cluster Service improved to 8 nodes; Windows Server 2008 reached 16 nodes; enterprise-grade WSFC emerged but Tandem's prediction of third-party HA need proved accurate for 1997-2003 period `[ps=-1]`
- [OBS-016] Compaq acquired Tandem for $3B in 1997; NonStop Software continued under Compaq; Compaq acquired by HP 2002; HPE NonStop division still active 2026 in financial/telecoms mission-critical apps `[ps=-1]`
- [OBS-017] NonStop SQL/MX extensible for new-world operations such as data mining and DataBlades; supports SMP threads and deepest parallel processing `[ps=-1]`
- [OBS-019] Data access manager; distributed file services; transaction manager; transaction services; storage management facilities — five infrastructure components enabling cross-platform application portability `[ps=-1]`
- [OBS-020] Mission-critical applications: stock exchanges; telecommunications switches; credit-card transactions; creates $360M+ annual software sales `[ps=-1]`
