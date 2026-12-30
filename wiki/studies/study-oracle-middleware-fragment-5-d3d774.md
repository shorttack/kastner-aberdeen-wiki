---
title: "Middleware/EAI Alternatives and Portera Pre-Integration (Draft Fragment)"
slug: "study-oracle-middleware-fragment-5-d3d774"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "oracle-middleware-fragment-5-d3d774"
author: "Katherine Jones (Aberdeen Group)"
date: "2001-05-06"
pub_year: 2001
type: "white-paper"
subject_domain: "enterprise-software/middleware-eai"
methodology: "document-review, industry-analysis, expert-opinion"
source_file: "Oracle-middleware-fragment-5.doc"
license: "CC-BY-4.0"
importance: "low"
relevance: "medium"
study_prescience_enum: "high"
prescience_3y_enum: "medium"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.25
prescience_obs_count: 11
---

# Middleware/EAI Alternatives and Portera Pre-Integration (Draft Fragment)


## Overall prescience

- **Overall verdict:** high, average 4.25 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.27 over 11 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.64 over 11 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Draft fragment from Katherine Jones to Tom Dwyer revising a section on middleware/EAI alternatives for the Aberdeen Oracle ROI white paper. Defines middleware, documents a Senior VP of Infrastructure's negative experience with EAI tooling, and analyzes Portera's pre-integrated bundle (Oracle Financials + PeopleSoft HR + Siebel CRM) as a 'buy pre-integrated' alternative.


_Published 2001, author **Katherine Jones (Aberdeen Group)**, type **white-paper**._


## Summary

The study examines the landscape of middleware and Enterprise Application Integration (EAI) alternatives, specifically analyzing the viability of pre-integrated software bundles. Aberdeen defines middleware as a collection of enabling software based on widely accepted standards that creates bridges between disparate computing platforms and applications [OBS-001]. The analysis focuses on Portera’s pre-integrated bundle, which combined Oracle Financials, PeopleSoft HR, and Siebel CRM into a single solution where Portera assumed responsibility for maintaining the integration over time [OBS-005].

Key findings highlight significant operational challenges associated with traditional EAI platforms. EAI platforms can assume a life of their own within IT infrastructure, adding another layer of complexity to software selection and creating challenging maintenance problems in areas they were intended to enhance [OBS-002]. Consequently, compatibility with a chosen EAI solution can determine application selection criteria [OBS-003]. One Senior VP of Infrastructure rejected the middleware option because EAI was difficult to manage and bug maintenance was painfully slow, as each identified problem had to be taken back to the underlying application vendors [OBS-004].

The material presents forecasts regarding industry trends and specific vendor risks. It predicts that the future holds promise for eased application integration through adherence to XML standards, supported by major suppliers [OBS-009]. Additionally, it identifies a risk regarding integrator viability, noting that Portera-style integrators face the risk of vendor viability for the integrator itself, rather than for the companies whose software is integrated [OBS-006]. The study also suggests that traditional ERP vendors, who lost marketing cachet to upstart best-of-breed products, are the long-run winners with packaged, integrated cross-enterprise solutions [OBS-011].

Later outcomes described in the material validate these specific forecasts. Portera Systems failed as predicted, with its assets acquired circa 2003-2004, thereby validating the integrator-viability prediction [OBS-007]. Furthermore, XML/SOA/REST APIs emerged as the dominant integration layer as predicted, with XML-based web services and REST/JSON APIs becoming the universal enterprise integration standard by 2005-2010 and SOA adoption becoming mainstream by 2006-2008 [OBS-010]. The material also notes that the fear of being left behind by point solutions proved unrealized, aligning with the view that durable competitive advantage cannot be sustained from a software application over time [OBS-008].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] EAI platforms assume a life of their own in IT infrastructure, may add another layer of complexity to software selection, and create challenging maintenance problems in the very areas they were supposed to enhance. `[ps=5]`
- [OBS-006] Portera-style integrators add the risk of vendor viability — not for the companies whose software is integrated, but for the integrator itself. `[ps=5]`
- [OBS-011] The traditional ERP vendors of the 1990s — who lost marketing cachet to upstart best-of-breed single-function products — are the winners in the long run with packaged, integrated cross-enterprise solutions. `[ps=4]`
- [OBS-009] The future holds promise of eased application integration through adherence to XML standards, supported by the major suppliers. `[ps=3]`
- [OBS-004] A Senior VP of Infrastructure evaluated the middleware option and decided against it: EAI was difficult to manage and bug maintenance was painfully slow because each identified problem had to be taken back to the underlying application vendors. `[ps=0]`
- [OBS-008] Porter: inability to sustain a durable competitive advantage from a software application over time; point solutions addressed New Economy 'fear of being left behind' — a fear that proved unrealized. `[ps=0]`
- [OBS-001] Aberdeen defines middleware as 'a collection of enabling software, based on widely accepted standards, that creates bridges or conduits between and among a rich set of computing services found on disparate computing platforms and the applications that need easy access to those services.' `[ps=-1]`
- [OBS-003] Aberdeen research suggests compatibility with an enterprise's chosen EAI solution can determine application selection criteria. `[ps=-1]`
- [OBS-005] Portera offers pre-integrated solutions that include Oracle Financials, PeopleSoft HR, and Siebel CRM — applications not originally designed to integrate — and assumes responsibility for maintaining the integration over time. `[ps=-1]`
- [OBS-007] Portera Systems, a CRM/field service integrator, did fail as predicted. Portera's assets were acquired circa 2003-2004 (references to Journyx acquisition noted in source). The integrator-viability prediction was validated. `[ps=-1]`
- [OBS-010] XML/SOA/REST APIs emerged as the dominant integration layer as predicted. By 2005-2010, XML-based web services (SOAP/WSDL) and then REST/JSON APIs became the universal enterprise integration standard. SOA adoption was mainstream by 2006-2008. `[ps=-1]`
