---
title: "Frame Relay Access Devices"
slug: "study-aberdeen-1996-frame-relay-access-devices"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1996-frame-relay-access-devices"
author: "Aberdeen Group"
date: "1996-06-01"
pub_year: 1996
type: "market-study"
subject_domain: "networking-WAN-frame-relay"
methodology: "industry-analysis, competitive-profiling, field-research"
source_file: "1996 Frame Relay Access Devices pr.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "low"
study_prescience_enum: "high"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 4.38
prescience_obs_count: 18
---

# Frame Relay Access Devices


## Overall prescience

- **Overall verdict:** high, average 4.38 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.33 over 18 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=2.67 over 18 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> This Aberdeen Group profile evaluates Netlink, Inc.'s family of Frame Relay Access Devices (FRADs) including TurboFRAD, OmniFRAD, NetFRAD, and the OmniLinx 8000 edge switch. The study examines the technical advantages of FRADs over routers for mixed SNA/LAN enterprise WAN environments, documents customer ROI through 20-25% leased-line cost savings, and predicts that frame relay will remain integral to the eventual ATM migration as an edge network.


_Published 1996, author **Aberdeen Group**, type **market-study**._


## Summary

The 1996 Aberdeen Group study evaluated Netlink, Inc.’s family of Frame Relay Access Devices (FRADs), specifically the TurboFRAD, OmniFRAD, NetFRAD, and the OmniLinx 8000 edge switch [OBS-001]. The analysis focused on the technical advantages of these FRADs over routers within mixed SNA/LAN enterprise WAN environments [Abstract]. It highlighted that FRADs were significantly more efficient for handling SNA traffic, particularly in enterprises where SNA traffic exceeded 40% or where performance was critical, as routers consumed over 50% of SNA frame capacity at peak loading due to higher overhead [OBS-014]. Specifically, RFC 1490 FRADs added only 9 bytes per frame, compared to 70 bytes for TCP/IP SDLC encapsulation and 50 bytes for DLS in routers [OBS-002].

The study documented substantial return on investment for customers, citing a payback period of 12 to 18 months, with some achieving returns in less than a year [OBS-003]. These savings were driven by a 20-25% reduction in leased-line costs, alongside additional savings in MIS labor and network licensing [OBS-003]. The report characterized frame relay as a rapidly growing service since its 1991 introduction, noting that independent exchange carriers dominated the segment while regional Bell operating companies were gaining a foothold, thereby eroding the traditional leased-lines market [OBS-008].

Aberdeen forecasted that frame relay would remain integral to the eventual migration to Asynchronous Transfer Mode (ATM), predicting that ATM would serve as the backbone transmission fed by a frame relay edge network, and that frame relay would not be displaced by ATM [OBS-009]. The material states that this prediction was partially accurate in the short term, as ATM was deployed as a backbone in telecommunications networks while frame relay persisted as edge access through the early 2000s [OBS-010]. However, the forecast that frame relay would not be displaced was ultimately incorrect, as both technologies were eventually superseded by MPLS and IP, rather than one replacing the other as Aberdeen had predicted [OBS-010].

Regarding the vendor, Aberdeen believed Netlink’s FRADs represented a sound investment decision, citing a robust data services market expected to continue into the next century and a smooth transition to future capabilities via Matrix VC switching architecture [OBS-011]. The material notes that Netlink was acquired by Cabletron Systems for approximately $158-160 million in stock in September 1996, the same month the profile was published [OBS-012]. Cabletron subsequently dissolved into four entities by 2001, and the frame relay products were eventually discontinued [OBS-012].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-008] Rapidly growing service since 1991 offerings; IXCs dominate segment; RBOCs gaining foothold; frame relay eroding portion of leased-lines market `[ps=5]`
- [OBS-009] Aberdeen predicts ATM will appear first as backbone transmission fed by frame relay 'edge network'; frame relay will NOT be displaced by ATM `[ps=5]`
- [OBS-014] Enterprises with SNA traffic >40% or performance-sensitive SNA will benefit greatly from FRADs over routers; routers far less efficient at SNA traffic handling `[ps=4]`
- [OBS-003] Payback in 12-18 months; some customers in less than 12 months; driven by 20-25% reduction in leased-line costs plus MIS labor and network licensing savings `[ps=3.5]`
- [OBS-001] Single consistent FRAD product line for enterprise data interconnect; TurboFRAD (branch), OmniFRAD (hub), NetFRAD (carrier); Matrix VC switching architecture `[ps=0]`
- [OBS-002] RFC 1490 FRAD: 9 bytes/frame; TCP/IP SDLC encapsulation (router): 70 bytes; DLS (router): 50 bytes. Routers consume 50%+ of SNA frame at peak loading. `[ps=0]`
- [OBS-004] One customer moved from 'maybe 5 users' with prior FRAD to 10x increase using OmniFRAD RISC architecture `[ps=0]`
- [OBS-005] Standard 4 ports; max 8 ports; routes IP/IPX; RFC 1490; flash storage; 1 Ethernet or Token Ring LAN `[ps=0]`
- [OBS-007] Standard 2 T-1 or 4 serial; max 22 T-1 or 96 serial; carrier solution; 2 hard drives; 2 Ethernet and/or Token Ring `[ps=0]`
- [OBS-011] Aberdeen believes Netlink FRADs represent a sound investment decision with robust data services market continuing into next century; Matrix VC provides smooth transition to future capabilities `[ps=0]`
- [OBS-013] Only FRADs using all available bandwidth of frame relay line; local SNA acknowledgment reduces WAN load; transparent backup reroutes around network failures `[ps=0]`
- [OBS-016] Private/hybrid frame relay edge switch with backbone switch capabilities plus multiprotocol FRAD and routing functions; SNMP-managed via OmniView on HP OpenView `[ps=0]`
- [OBS-017] IBM and Netlink have nationwide service agreement enabling quick response for SNA network customers; Anixter as global SI partner `[ps=0]`
- [OBS-006] Standard 4 ports; max 64 ports; routes IP/IPX; RFC 1490; hard drive storage; 2 Ethernet or Token Ring LAN; hub for star network `[ps=-1]`
- [OBS-010] ATM was deployed as backbone in telco networks while frame relay persisted as edge access through early 2000s; both eventually superseded by MPLS/IP, not one replacing the other as Aberdeen predicted `[ps=-1]`
- [OBS-012] Netlink acquired by Cabletron Systems for ~$158-160M in stock in September 1996 — same month as this profile; Cabletron subsequently dissolved into 4 entities by 2001; frame relay products eventually discontinued `[ps=-1]`
- [OBS-015] Frame relay evolved from X.25 digital packet switching; eliminated X.25 error correction/flow overhead in network layer; error correction delegated to end-user device (FRAD/router) `[ps=-1]`
- [OBS-018] Cell-relay ATM for high-throughput T3+ real-time apps being developed to integrate with frame relay base; ATM targets integrated voice/video/data `[ps=-1]`
