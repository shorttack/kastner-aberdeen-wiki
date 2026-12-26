---
title: "Digital's ObjectBroker -- Advanced Integration of Distributed Resources"
slug: "study-aberdeen-1995-digital-objectbroker"
page_type: "study"
tags: ["type/study", "collection/product-profile"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "aberdeen-1995-digital-objectbroker"
author: "Aberdeen Group"
date: "1995-08-01"
pub_year: 1995
type: "product-profile"
subject_domain: "distributed-object-computing"
methodology: "industry-analysis,competitive-profiling,field-research"
source_file: "1995-oo-dev-Digital_s-Object-Broker-pr-9.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "medium"
prescience_max: 5.0
prescience_mean: 3.5
prescience_obs_count: 55
---

# Digital's ObjectBroker -- Advanced Integration of Distributed Resources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.53 over 55 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.25 over 55 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Profile evaluating Digital Equipment Corporation's ObjectBroker, a CORBA-compliant object request broker for integrating distributed heterogeneous resources. Examines ORB technology, legacy system encapsulation, OLE-COM integration, and 19-platform support.


_Published 1995, author **Aberdeen Group**, type **product-profile**._


## Summary

The Aberdeen Group study profiles Digital Equipment Corporation’s ObjectBroker, a CORBA-compliant object request broker designed to integrate distributed heterogeneous resources [Abstract]. The report examines the technology’s capabilities, including legacy system encapsulation, OLE-COM integration, and support for 19 platform combinations [Abstract]. It positions the product within a market context where heterogeneous multi-vendor enterprise IT infrastructure is the norm among Fortune 1000 companies [OBS-045]. The study identifies systems integration as a dominant development activity and highlights Independent Software Vendors building distributed multi-application integrations as a key target segment [OBS-043] [OBS-046].

Key technical findings detail the product’s architecture and features. ObjectBroker utilizes an Interface Module Language (IML) to describe object implementations and a Module Module Language (MML) to select among them [OBS-023]. The version reviewed, 2.5, included C and Visual Basic DLL bindings, with C++ bindings planned for version 2.6 [OBS-009] [OBS-010]. Version 2.6 also introduced secure ORB capabilities using GSS API, DCE, and Kerberos, as well as OLE Automation for remote CORBA object access from clients like Excel [OBS-026] [OBS-027]. The product offered CORBA 1.2 compliance with a roadmap for CORBA 2.0 in version 2.6 [OBS-007] [OBS-008].

The study outlines specific pricing and market positioning strategies. Runtime licensing was priced at $149, with a per-machine hardware-tiered model offering volume discounts [OBS-001] [OBS-004]. Development kits were priced at $5000 for Unix and $980 for NT [OBS-002] [OBS-003]. Digital claimed market leadership in OLE-CORBA bridging and emphasized a multi-billion dollar advantage held by full-service systems integrators [OBS-038] [OBS-040]. The product had been available since 1991 and was included in more than 50% of Digital’s installed base [OBS-011] [OBS-012].

The material contains forecasts regarding the strategic importance of ORB technology. The study forecasted growing strategic importance for ORBs [OBS-047]. Regarding the actual outcomes of these technological trajectories, CORBA adoption peaked between 1998 and 2002 in enterprise sectors like telecom and finance but was largely replaced by web services, SOA, and microservices by 2010 [OBS-1997]. The OLE-CORBA integration standard, published in 1999, failed to gain wide implementation as Microsoft pivoted to DCOM/COM+ and later.NET [OBS-1999]. Additionally, DEC’s leadership in multi-platform ORBs ended with its acquisition by Compaq in 1998 and the subsequent discontinuation of ObjectBroker, with IONA, Borland, and IBM becoming the new enterprise middleware leaders [OBS-2000].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-045] Heterogeneous multi-vendor enterprise IT is the norm `[ps=5]`
- [OBS-023] IML: describe object implementations; MML: select among implementations `[ps=4]`
- [OBS-040] Full-service systems integrator advantage `[ps=4]`
- [OBS-043] ISVs building distributed multi-application integrations `[ps=4]`
- [OBS-046] Integration is a dominant development activity `[ps=4]`
- [OBS-1997] Mixed: CORBA adoption peaked ~1998-2002 in enterprise (telecom, finance) but web services (SOAP 1998, REST 2000) emerged as dominant integration paradigm; CORBA largely replaced by SOA/REST/microservices by 2010 `[ps=4]`
- [OBS-1999] Failed: Microsoft pivoted to DCOM/COM+ and rejected CORBA interop; OMG OLE-CORBA bridging standard was published (1999) but never widely implemented; .NET (2002) replaced COM for new development `[ps=4]`
- [OBS-2000] Failed: DEC acquired by Compaq 1998; ObjectBroker discontinued; IONA Technologies Orbix, Borland VisiBroker, and then IBM WebSphere MQ became enterprise middleware leaders `[ps=4]`
- [OBS-004] per-machine hardware-tiered with volume discounts `[ps=3]`
- [OBS-022] CORBA wrapper for legacy/procedural code `[ps=3]`
- [OBS-026] GSS API / DCE / Kerberos security `[ps=3]`
- [OBS-047] Growing strategic importance forecast `[ps=3]`
- [OBS-027] Remote CORBA object access from OLE clients (e.g. Excel) `[ps=2]`
- [OBS-038] Market leadership in OLE-CORBA bridging `[ps=2]`
- [OBS-001] $149 `[ps=0]`
- [OBS-002] $5000 `[ps=0]`
- [OBS-003] $980 `[ps=0]`
- [OBS-005] 2.5 `[ps=0]`
- [OBS-006] 19 platform combinations `[ps=0]`
- [OBS-007] CORBA 1.2 `[ps=0]`
- [OBS-008] Planned for ObjectBroker 2.6 `[ps=0]`
- [OBS-009] C binding, Visual Basic DLL binding `[ps=0]`
- [OBS-010] Planned for ObjectBroker 2.6 `[ps=0]`
- [OBS-011] 1991 `[ps=0]`
- [OBS-012] >50% of Digital installed base `[ps=0]`
