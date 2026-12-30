---
title: "IBM Network Computing: Enterprise Communications Family"
slug: "study-1997-ibm-s-enterprise-communications-fam-14559a"
page_type: "study"
tags: ["type/study", "collection/profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-ibm-s-enterprise-communications-fam-14559a"
author: "Aberdeen Group"
date: "1997-06-01"
pub_year: 1997
type: "profile"
subject_domain: "Enterprise Networking / Communications Software"
methodology: "vendor-briefing,product-evaluation,user-interviews"
source_file: "1997 IBM_s Enterprise Communications Family pr.pdf"
license: "CC-BY-4.0"
importance: "low"
relevance: "low"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.86
prescience_obs_count: 18
---

# IBM Network Computing: Enterprise Communications Family


## Overall prescience

- **Overall verdict:** medium, average 3.86 of 5 on 7 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.50 over 16 usable obs (0 prefiltered, 2 pending) -> high; 2 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.19 over 16 usable obs (0 prefiltered, 2 pending) -> medium; 2 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> Aberdeen Group evaluates IBM's Enterprise Communications Family, a suite of communications software for enterprise network computing. The study assesses IBM's advanced multiprotocol support (AnyNet/MPTN) and High Performance Routing (HPR) technologies, covering products including Communications Server (CS/2, CS/NT, CS/AIX, OS/400, CS/MVS) and Personal Communications. Aberdeen concludes that IBM's approach delivers scalability, flexibility, and ease of SNA-to-TCP/IP migration for enterprises transitioning to network computing architectures.


_Published 1997, author **Aberdeen Group**, type **profile**._


## Summary

The Aberdeen Group study from 1997 evaluated IBM’s Enterprise Communications Family, a suite of software designed for enterprise network computing [Abstract]. The assessment focused on IBM’s advanced multiprotocol support, specifically AnyNet/MPTN, and High Performance Routing (HPR) technologies [Abstract]. The scope included various products such as Communications Server for platforms like CS/2, CS/NT, CS/AIX, OS/400, and CS/MVS, as well as Personal Communications [Abstract].

Key findings highlighted the technical advantages of IBM’s approach, including scalability, flexibility, and ease of migration from SNA to TCP/IP [Abstract]. AnyNet/MPTN was noted for its smaller software footprint and superior performance compared to encapsulation methods [OBS-001]. HPR provided dynamic rerouting capabilities that allowed for automatic traffic adjustment without network downtime, along with congestion control [OBS-002]. Additionally, the hot standby feature in CS/AIX enabled automated failover in the event of server hardware failure [OBS-017]. The study also emphasized that AnyNet facilitated integration between SNA and TCP/IP through gateways, allowing SNA over TCP/IP and vice versa [OBS-005].

The report identified specific benefits for enterprises managing legacy systems, noting that the top-layer replacement strategy for AnyNet preserved existing SNA infrastructure with low risk [OBS-003]. Native sockets implementation in Communications Server for OS/390 was found to improve TCP/IP performance on mainframes [OBS-016]. Aberdeen concluded that IBM’s broad service and support offerings served as a significant competitive differentiator [OBS-018]. Consequently, the firm recommended that enterprises place the Enterprise Communications Family high on their purchase lists [OBS-006].

The study included several forecasts regarding the future of networking technologies. It predicted that AnyNet/MPTN would remain strategically important for enterprise networking [OBS-007]. Similarly, the report forecasted that ATM would expand as standards evolved and grow for high-bandwidth applications in enterprise intranets [OBS-008], [OBS-004]. The analysis also suggested that SNA would maintain long-term relevance through multiprotocol bridging strategies [OBS-009].

Later outcomes described in the material indicate that these predictions did not materialize as expected. AnyNet/MPTN became obsolete by the mid-2000s, as TCP/IP won outright without the need for a bridging layer [OBS-011]. ATM failed to gain broad adoption in enterprise LANs and WANs, eventually being displaced by Gigabit Ethernet and MPLS [OBS-012]. SNA was largely replaced by TCP/IP, leading IBM to deprecate the protocol in IBM i 7.4 in 2024 [OBS-013]. Furthermore, distributed versions of the Communications Server reached end-of-support in April 2024, although the z/OS version continued [OBS-010].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-009] Predicted to remain important via multiprotocol bridging strategies `[ps=5]`
- [OBS-001] Positive: smaller software footprint, better performance than encapsulation `[ps=4]`
- [OBS-003] Low-risk: top-layer replacement preserves existing SNA infrastructure `[ps=4]`
- [OBS-004] Positive outlook: expected to grow for high-bandwidth applications `[ps=4]`
- [OBS-006] Aberdeen recommends placing ECF high on lists to buy `[ps=4]`
- [OBS-018] IBM's one-stop-shop service and support described as unmatched advantage `[ps=4]`
- [OBS-007] Predicted to remain strategically important for enterprise networking `[ps=2]`
- [OBS-005] Supported via AnyNet: SNA over TCP/IP and TCP/IP over SNA gateways `[ps=0]`
- [OBS-010] Distributed CS end-of-support announced April 2024; z/OS version continued `[ps=0]`
- [OBS-014] Server-side (CS/2, CS/NT, CS/AIX, OS/400, NetWare, CS/MVS) + client-side (Personal Communications) `[ps=0]`
- [OBS-015] Performance/scalability; open flexibility; robustness; ease of migration `[ps=0]`
- [OBS-002] Positive: automatic rerouting without network downtime; congestion control `[ps=-1]`
- [OBS-008] ATM predicted to expand as standards evolve `[ps=-1]`
- [OBS-011] Obsolete by mid-2000s; TCP/IP won outright without bridging layer `[ps=-1]`
- [OBS-012] ATM failed to gain broad enterprise LAN/WAN adoption; displaced by Gigabit Ethernet and MPLS `[ps=-1]`
- [OBS-013] IBM deprecated SNA in IBM i 7.4 (2024); SNA largely replaced by TCP/IP `[ps=-1]`
- [OBS-016] Positive: native sockets implementation improves TCP/IP performance on mainframe `[ps=-1]`
- [OBS-017] Positive: CS/AIX hot standby allows failover if server hardware fails `[ps=-1]`
