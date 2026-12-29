---
title: "Frame Relay Service"
slug: "frame-relay"
page_type: "technology"
tags: ["type/technology", "category/protocol", "era/1980s-2000s"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "frame-relay"
category: "protocol"
vendor: "ITU/ANSI standard"
era: "1980s-2000s"
lifecycle_at_study: "declining"
lifecycle_current: "{'lifecycle_current': 'discontinued', 'notes': 'Frame Relay is discontinued. Known answer applied.', 'source': 'known'}"
occurrence_count: 9
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 11
---

# Frame Relay Service

> MFS first to offer FR over ATM 1994; first FR at >1.5 Mbps; 30% faster than conventional packet switched data


## Summary

Frame Relay is a digital packet switching protocol that evolved from X.25, distinguishing itself by eliminating error correction and flow control overhead at the network layer and delegating these functions to end-user devices such as FRADs or routers ([[study-aberdeen-1996-frame-relay-access-devices|OBS-015]]). This architectural change allowed the technology to operate 30% faster than conventional packet-switched data while offering greater cost-effectiveness ([[study-aberdeen-1996-vpns-business-mfs-success-strategy|OBS-009]]). As an ITU/ANSI standard, it functioned as a foundational protocol for enterprise connectivity during its active lifecycle [Vendor].

Commercial offerings for Frame Relay began in 1991, initiating a period of rapid market growth ([[study-aberdeen-1996-frame-relay-access-devices|OBS-008]]). By 1996, the service was eroding the leased-line market, with Independent Exchange Carriers (IXCs) dominating the segment while Regional Bell Operating Companies (RBOCs) were gaining a foothold ([[study-aberdeen-1996-frame-relay-access-devices|OBS-008]]). The financial scale of this adoption was significant, with U.S. Frame Relay revenues reaching $2.5 billion in 1998 ([[study-teleco~1-c01702|OBS-003]]).

Aberdeen Group predicted in 1996 that Asynchronous Transfer Mode (ATM) would emerge first as a backbone transmission technology fed by Frame Relay edge networks, asserting that Frame Relay would not be displaced by ATM ([[study-aberdeen-1996-frame-relay-access-devices|OBS-009]]). The firm also noted that the convergence of Frame Relay and ATM enabled enterprises to combine voice and data networks onto a single public network connection ([[study-1998-network-integration-services-report-f75108|OBS-003]]). Additionally, the market for Network Integration Services, which included Planning, Design, Implementation, and Management (PDIM) frameworks, was expected to grow as enterprises adopted more public packet services and complexity increased ([[study-1998-network-integration-services-report-f75108|OBS-007]]), ([[study-1998-network-integration-services-report-f75108|OBS-020]]).

Technical efficiency was highlighted by a statistical multiplexing bandwidth ratio of 10:1 for access to the backbone ([[study-manage~1-b299e4|OBS-006]]). However, the technology eventually faced obsolescence as enterprises migrated to Multiprotocol Label Switching (MPLS) and broadband solutions in the mid-2000s ([[study-1998-network-integration-services-report-f75108|OBS-021]]). By 2010, Frame Relay was largely obsolete ([[study-1998-network-integration-services-report-f75108|OBS-021]]). The transition away from Frame Relay to alternatives like DSL or cable offered potential savings of hundreds of dollars per site per month ([[study-goremote-profile-5-2a-8fa814|OBS-012]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Network Integration Services market expected to grow as enterprises adopt more public packet services and complexity increases `[ps=5]` — [[study-1998-network-integration-services-report-f75108]]
- Rapidly growing service since 1991 offerings; IXCs dominate segment; RBOCs gaining foothold; frame relay eroding portion of leased-lines market `[ps=5]` — [[study-aberdeen-1996-frame-relay-access-devices]]
- Aberdeen predicts ATM will appear first as backbone transmission fed by frame relay 'edge network'; frame relay will NOT be displaced by ATM `[ps=5]` — [[study-aberdeen-1996-frame-relay-access-devices]]
- Hundreds of dollars per site per month when replaced with DSL or cable `[ps=5]` — [[study-goremote-profile-5-2a-8fa814]]
- 10:1 (access to backbone) `[ps=0]` — [[study-manage~1-b299e4]]
- $2.5 billion `[ps=0]` — [[study-teleco~1-c01702]]
- Addition of Frame Relay and ATM combined voice and data networks onto single public network connection `[ps=-1]` — [[study-1998-network-integration-services-report-f75108]]
- Planning, Design, Implementation, Management — foundational service framework `[ps=-1]` — [[study-1998-network-integration-services-report-f75108]]
- Frame Relay replaced by MPLS and broadband in enterprise WANs by mid-2000s; largely obsolete by 2010 `[ps=-1]` — [[study-1998-network-integration-services-report-f75108]]
- Frame relay evolved from X.25 digital packet switching; eliminated X.25 error correction/flow overhead in network layer; error correction delegated to end-user device (FRAD/router) `[ps=-1]` — [[study-aberdeen-1996-frame-relay-access-devices]]
- 30% faster than conventional packet switched data; more cost effective `[ps=-1]` — [[study-aberdeen-1996-vpns-business-mfs-success-strategy]]
