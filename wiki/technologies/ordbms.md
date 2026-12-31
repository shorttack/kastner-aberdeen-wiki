---
title: "Object-Relational DBMS (ORDBMS)"
slug: "ordbms"
page_type: "technology"
tags: ["type/technology", "category/application", "era/1994-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "ordbms"
category: "application"
vendor: "Oracle, IBM, Informix"
era: "1994-present"
lifecycle_at_study: "emerging"
lifecycle_current: "dominant"
occurrence_count: 11
prescience_max: 5.0
prescience_mean: 3.38
prescience_obs_count: 13
---

# Object-Relational DBMS (ORDBMS)

> Also called Universal Servers; adds object/complex data type support to relational engine; Oracle8 launch 1997 drove ORDBMS to >50% of new DBMS revenue; 1998 is first year ORDBMS revenues outpace pure RDBMS


## Summary

Object-Relational DBMS (ORDBMS) emerged as a technology category with early predictions pointing to a 1996 delivery by a partnership between CA Ingres and Fujitsu ([[study-rdbms-for-ibm-powera~1-7a44be|OBS-043]]) ([[study-jungle-6-7af8b7|OBS-030]]). However, the first actual deliveries occurred in 1997, with Informix Universal Server and Oracle 8 leading the market, while Fujitsu only shipped some features ([[study-rdbms-for-ibm-powera~1-7a44be|OBS-044]]). This timeline marked the beginning of the era, which has persisted from 1994 to the present [Era].

The technology was characterized by a strategic split among vendors regarding database architecture. IBM, Oracle, and Informix advocated for the ORDBMS approach, whereas Microsoft, CA, and Sybase supported maintaining separate relational and object databases ([[study-dbmspr~1-7c854e|OBS-019]]). By 1998, ORDBMS had achieved significant market penetration, accounting for more than 50% of new DBMS revenue, marking the first year that ORDBMS revenue exceeded that of pure RDBMS ([[study-dbmspr~1-7c854e|OBS-004]]).

Adoption patterns varied by industry, with complex-data platforms like ORDBMS experiencing slow uptake in the insurance sector as of 1998 ([[study-199x-us-insurance-industry-overview-saga-6ce857|OBS-018]]). Despite this specific lag, the broader market context suggested a shift away from traditional relational models. Phil White noted in 1996 that while the relational database market was valued at $8-10 billion, only 15-20% of organizational data consisted of numbers and characters, with 70-80% comprising text, video, spatial, and time-series data ([[study-informix-universal-server-launch-object-relational-fb2cd4|OBS-004]]).

Forecasting the technology's trajectory, Michael Stonebraker predicted in 1996 that object-relational systems would replace relational databases as the mainstream technology within the next few years ([[study-informix-universal-server-launch-object-relational-fb2cd4|OBS-005]]). This forecast was reiterated in 2001, stating that object-relational DBMS would replace pure relational systems as the mainstream within the next few years, referencing Stonebraker's earlier assertion ([[study-informix-universal-server-launch-object-relational-fb2cd4|OBS-006]]). The material also notes a deferred status regarding this replacement narrative in 2001 ([[study-informix-universal-server-launch-object-relational-fb2cd4|OBS-007]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Implied prediction: Oracle will follow with object-relational features within 1-2 years (Stonebraker framing) `[ps=5]` — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Aberdeen judges object-relational databases new and relatively unproven, with limited support for polymorphism and multiple inheritance. `[ps=4]` — [[study-cas-jasmine-changing-databases-for-chang-1fc4c1]]
- Implied prediction: IBM DB2 will add object-relational extensions (DB2 UDB) within ~2 years `[ps=4]` — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Pure OODBMS vendors fade; ORDBMS absorbs object features within ~4 years `[ps=4]` — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- CA-Ingres partnership with Fujitsu for first ORDBMS in 1996 `[ps=4]` — [[study-jungle-6-7af8b7]]
- Stonebraker: pure relational works for numbers/character strings but 'laid an egg' for geographic info, mechanical CAD, document imaging, medical imaging `[ps=3]` — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Stonebraker: world will not need separate OO DBs and relational DBs -- ORDBMS subsumes both `[ps=2]` — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Stonebraker: 'object-relational... will replace relational databases as the mainstream database technology over the next few years' `[ps=1]` — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Complex-data platforms such as ORDBMS are slow to take off in insurance `[ps=0]` — [[study-199x-us-insurance-industry-overview-saga-6ce857]]
- IBM/Oracle/Informix advocate ORDBMS; Microsoft/CA/Sybase advocate separate relational+object databases `[ps=0]` — [[study-dbmspr~1-7c854e]]
- CA Ingres partnership with Fujitsu to deliver first ORDBMS in 1996 `[ps=0]` — [[study-rdbms-for-ibm-powera~1-7a44be]]
- >50% of new DBMS revenue (first year ORDBMS > pure RDBMS) `[ps=-1]` — [[study-dbmspr~1-7c854e]]
- Partially confirmed — Fujitsu shipped some ORDBMS features but Informix Universal Server (1997) and Oracle 8 (1997) delivered first; ORDBMS absorbed into mainstream RDBMS `[ps=-1]` — [[study-rdbms-for-ibm-powera~1-7a44be]]
- Phil White: $8-10B relational database market; only 15-20% of organizational data is numbers/characters; 70-80% is text/video/spatial/time-series; market growing 30-50% — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Object-relational DBMS replaces pure relational as mainstream within 'the next few years' (Stonebraker, 1996) — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- [DEFERRED] — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Stonebraker authored 'Object Relational Databases, The Next Great Wave' ($29.95) summarizing the thesis — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- Tandem announced ORDBMS based on DataBlades, shipping 1997 — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- [DEFERRED] — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
- [DEFERRED] — [[study-informix-universal-server-launch-object-relational-fb2cd4]]
