---
title: "CORBA (Common Object Request Broker Architecture)"
slug: "corba"
page_type: "technology"
tags: ["type/technology", "category/middleware", "era/1991-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "corba"
category: "middleware"
vendor: "Object Management Group"
era: "1991-present"
lifecycle_at_study: "emerging"
lifecycle_current: "legacy-supported"
occurrence_count: 25
prescience_max: 5.0
prescience_mean: 3.14
prescience_obs_count: 36
---

# CORBA (Common Object Request Broker Architecture)

> OMG standard for distributed object communication; Aberdeen reports Oracle and BroadVision promoting CORBA for enterprise internet commerce; InterWorld's Oasis neutral between CORBA and DCOM; CORBA largely superseded by REST, SOAP, and API-based integration by 2010.
>
> [merged from TECH-DOT-002] CORBA became popular in mid-1990s then declined after early 2000s; still used in legacy telecom and defense systems
>
> [merged from TECH-IRP-005] OMG standard for distributed object communication; superseded by REST/web services
>
> [merged from corba-common-object-request-broker-architecture] description=OMG standard for distributed object interoperability using Interface Definition Language (IDL). ObjectBroker conforms to CORBA 1.2 at time of study.; lifecycle_notes=CORBA remains technically active in some sectors (finance, defense, telecoms via IONA/Micro Focus) but is broadly considered legacy middleware displaced by REST/SOAP/gRPC.; related_entity_id=OMG
>
> [merged from corba-general] Still listed among enterprise integration technologies in 2006 Aberdeen coverage, indicating continued but declining relevance.


## Summary

CORBA, or Common Object Request Broker Architecture, is a middleware standard developed by the Object Management Group to standardize service requests and object behavior in distributed systems ([[study-nti-5-development-toolsets-0e71c5|OBS-024]]). It enables location-independent component invocation across platforms, such as bridging Oracle NCA to Microsoft COM ([[study-aberdeen-1996-oracle-network-computing-architecture|OBS-007]]). By 1995, the technology was at version 1.2, with version 2.0 planned for release ([[study-aberdeen-1995-digital-objectbroker|OBS-007]]) ([[study-aberdeen-1995-digital-objectbroker|OBS-008]]).

The technology reached the market alongside Java in 1997, a period when object-oriented software issues were predicted to dominate the late 1990s ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-033]]) ([[study-1997-infinite-resource-planning-wp-893815|OBS-007]]). During this era, major vendors including Oracle, BroadVision, and IBM promoted CORBA, with IBM specifically endorsing it alongside Java Beans for distributed object architecture ([[study-1997-commerce-exchange-pvp-250db8|OBS-009]]) ([[study-1997-ibm’s-network-computing-solution----e74e8a|OBS-005]]). BroadVision utilized CORBA for scalable systems that communicated with existing applications via screen scraping ([[study-1997-broadvision-dynamic-web-application-5f10bb|OBS-022]]). However, adoption faced hurdles, as less than 50 percent of browsers supported Java, which was integral to CORBA's integration path ([[study-1997-dec-linkworks-webworker---an-object-db2d2a|OBS-004]]).

Adoption peaked in enterprise sectors like telecom and finance between 1998 and 2002, but the technology failed to achieve dominance ([[study-aberdeen-1995-digital-objectbroker|OBS-1997]]). A standards war against Microsoft’s DCOM remained undetermined in 1999, with both technologies struggling to interoperate ([[study-1999-aberdeengroup-newsletter-april-1999-d157ec|OBS-014]]) ([[study-middle~1-a64fa0|OBS-010]]) ([[study-1999-aberdeengroup-newsletter-april-1999-d157ec|OBS-013]]). Aberdeen predicted that CORBA would become the lingua franca between different Java environments and that no single request-broker architecture would dominate the industry ([[study-tool-vendors-neglect-intranet-computing--97bde3|OBS-005]]) ([[study-intern~1-45df51|OBS-024]]). Despite these predictions, the distributed objects market was small, valued at under $10 million in 1995 ([[study-aberdeen-1995-commercial-messaging|OBS-005]]).

By the mid-2000s, CORBA had declined to niche status, largely superseded by XML Web Services (SOAP) and later REST APIs ([[study-1997-distributed-object-technology--dead-3cf2d1|OBS-012]]) ([[study-1997-ibm’s-network-computing-solution----e74e8a|OBS-006]]) ([[study-1997-commerce-exchange-pvp-250db8|OBS-019]]). The technology became largely obsolete by 2010, failing to provide mainstream commercial messaging capabilities as it had been predicted not to in 1995 ([[study-aberdeen-1995-commercial-messaging|OBS-032]]) ([[study-aberdeen-1995-commercial-messaging|OBS-009]]). Vendors such as Oracle shifted their strategies away from CORBA in response to this market displacement ([[study-aberdeen-1996-oracle-network-computing-architecture|OBS-018]]). While the abstraction layer approach championed by InterWorld in 1997 proved conceptually correct, it manifested through web services rather than CORBA ([[study-1997-commerce-exchange-pvp-250db8|OBS-019]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Reaching market alongside Java `[ps=5]` — [[study-1997-infinite-resource-planning-wp-893815]]
- Not until turn of the century (year 2000) `[ps=5]` — [[study-nti-4-nextgen-os-timing-1993-a45049]]
- The late 1990s will be dominated by object-oriented software issues. `[ps=4]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- Limited/Contested `[ps=4]` — [[study-1997-distributed-object-technology--dead-3cf2d1]]
- Emerging enterprise middleware; VISION should integrate with CORBA for object distribution `[ps=4]` — [[study-1997-unify-vision-8fcfc3]]
- 'Object-oriented and Internet-based technology will help to bring down IT ownership costs in the short term, but costs will initially rise... No single request-broker architecture will dominate the industry.' — Kastner `[ps=3.5]` — [[study-tool-vendors-neglect-intranet-computing--97bde3]]
- CORBA implied as viable standard path `[ps=3]` — [[study-1997-distributed-object-technology--dead-3cf2d1]]
- Dual-standard bridging architecture `[ps=3]` — [[study-aberdeen-1995-digital-objectbroker]]
- will not provide Commercial Messaging capabilities in near future `[ps=1]` — [[study-aberdeen-1995-commercial-messaging]]
- will not provide Commercial Messaging capabilities in near future `[ps=1]` — [[study-aberdeen-1995-commercial-messaging]]
- CORBA extends Java capabilities to legacy and disparate platforms; Aberdeen predicts CORBA will become lingua franca between different Java environments `[ps=1]` — [[study-intern~1-45df51]]
- [DEFERRED] `[ps=0]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- less_than_50pct_browsers_support_java `[ps=0]` — [[study-1997-dec-linkworks-webworker---an-object-db2d2a]]
- linkworks_can_choose_several_implementations `[ps=0]` — [[study-1997-dec-linkworks-webworker---an-object-db2d2a]]
- Crucial to ISV strategies; outcome undetermined in 1999 `[ps=0]` — [[study-1999-aberdeengroup-newsletter-april-1999-d157ec]]
- <$10 million `[ps=0]` — [[study-aberdeen-1995-commercial-messaging]]
- CORBA 1.2 `[ps=0]` — [[study-aberdeen-1995-digital-objectbroker]]
- Planned for ObjectBroker 2.6 `[ps=0]` — [[study-aberdeen-1995-digital-objectbroker]]
- 450+ companies supporting CORBA `[ps=0]` — [[study-aberdeen-1995-digital-objectbroker]]
- HP Distributed Smalltalk (DST) allows building CORBA-compliant Smalltalk systems conforming to OMG CORBA specification using an object request broker `[ps=0]` — [[study-aberdeen-1995-hp-softbench]]
