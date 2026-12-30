---
title: "A Primer on Comparing Debit Credit Tests (Kastner, DEC CSG, 1988)"
slug: "study-dec-primer-comparing-debit-credit-tests-c30cfa"
page_type: "study"
tags: ["type/study", "collection/internal-competitive-marketing-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "dec-primer-comparing-debit-credit-tests--c30cfa"
author: "Peter S. Kastner — DEC Corporate Systems Group, Competitive Marketing Programs"
date: "1988-01-01"
pub_year: 1988
type: "internal-competitive-marketing-paper"
subject_domain: "OLTP-benchmark-vendor-comparison"
methodology: "competitive-analysis-paper"
source_file: "DEC-debit-credit-primer-PSK-1988.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 11
---

# A Primer on Comparing Debit Credit Tests (Kastner, DEC CSG, 1988)


## Overall prescience

- **Overall verdict:** no rating, only 1 scored claim and at least 5 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.00 over 11 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.00 over 11 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Internal Digital Equipment Corporation Corporate Systems Group competitive marketing paper authored by Peter S. Kastner (Competitive Marketing Programs, PDM1-2(E1), DTN 291-0364) circa 1988. Provides DEC sales and marketing teams with a primer on interpreting and comparing Debit-Credit benchmark results across vendors (IBM, Tandem, Stratus, System/3X). Defines DEC's three styles of Debit-Credit: Style 1 (fully qualified, all presentation services in SUT — DEC's most rigorous; not directly comparable to competitors), Style 2 (forms/character offloaded to front-end VAX, cost included in COO), and Style 3 (MicroVAX or intelligent controllers in branches — recommended for vendor comparison since no other vendor tests presentation-services costs). Critiques IBM (RAMP-C obscures comparison; OneKay 1000-tps benchmark unfairly extrapolated to 750 Debit-Credit tps under IMS Fastpath), Tandem (TopGun March 1987: 90%/2-sec instead of 95%/1-sec, only 1000 tellers per 100 tps instead of 10,000, partitioned files, NonStop SQL relative-record-key extension), and Stratus (ET-1 ≠ Debit-Credit; no journaling; single-threaded logging caps at 15-17 tps; aggressive caching of account file). Provides DEC-eye estimates: Stratus Model 120 ≈ less than 8.5 Style-1 Debit-Credit tps. Notes Tandem reports 2.5 tps/processor on CLX to 6.5 tps/processor on VLX using TopGun. States Style 1 presentation services consume 40% of VUPS on an 8700. Document signed Peter S. Kastner, CSG Competitive Marketing Programs.


_Published 1988, author **Peter S. Kastner — DEC Corporate Systems Group, Competitive Marketing Programs**, type **internal-competitive-marketing-paper**._


## Summary

The 1988 internal paper by Peter S. Kastner of the DEC Corporate Systems Group served as a primer for sales and marketing teams on interpreting Debit-Credit benchmark results across vendors such as IBM, Tandem, Stratus, and System/3X [OBS-011]. The study defined three distinct styles of Debit-Credit testing to facilitate these comparisons [OBS-001]. Style 1 was described as the most rigorous, requiring all presentation services to be included in the System Under Test (SUT), though it was noted as not directly comparable to competitors [OBS-001]. Style 2 involved offloading forms and character processing to a front-end VAX, with costs included in the cost of ownership [OBS-002]. Style 3, which utilized MicroVAX or intelligent controllers in branches, was recommended for vendor comparisons because no other vendors tested presentation-services costs [OBS-002].

The document provided specific technical metrics and critiques regarding competitor methodologies. It stated that Style 1 presentation services consumed 40% of VUPS on an 8700 system [OBS-003]. Regarding Tandem, the study critiqued their TopGun benchmark from March 1987 for using a 90-percent/2-second response time specification instead of 95-percent/1-second, and for simulating only 1,000 tellers per 100 transactions per second rather than 10,000 [OBS-004]. Additionally, the study noted that Tandem reported throughput increasing from 2.5 transactions per processor on CLX to 6.5 transactions per processor on VLX using TopGun [OBS-008].

The analysis also addressed IBM and Stratus, highlighting perceived discrepancies in their testing approaches. IBM’s RAMP-C was criticized for obscuring comparison, and their OneKay benchmark was described as unfairly extrapolating 1,000 transactions per second to 750 Debit-Credit transactions per second under IMS Fastpath [OBS-005]. For Stratus, the study argued that their ET-1 test was not equivalent to Debit-Credit due to the lack of journaling and aggressive caching of the account file [OBS-007]. It further noted that Stratus’s single-threaded logging capped throughput at 15 to 17 transactions per second [OBS-007].

Based on these assessments, Kastner provided DEC’s internal estimates for competitor performance. The study estimated that the Stratus Model 120 performed at less than 8.5 Style-1 Debit-Credit transactions per second [OBS-006]. The document also referenced an internal rule regarding 70-percent CPU utilization for in-house tests [OBS-010].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-010] 70-pct-cpu-utilization-in-house-rule `[ps=4]`
- [OBS-001] fully-qualified-all-presentation-services-in-SUT `[ps=0]`
- [OBS-002] use-Style-3-for-vendor-comparison `[ps=0]`
- [OBS-003] 40 `[ps=0]`
- [OBS-004] 90pct-2sec `[ps=0]`
- [OBS-005] 1000-per-100-tps `[ps=0]`
- [OBS-006] less-than-8.5 `[ps=0]`
- [OBS-007] 15-17 `[ps=0]`
- [OBS-008] 2.5 `[ps=0]`
- [OBS-009] 6.5 `[ps=0]`
- [OBS-011] DEC-CSG-Competitive-Marketing-Programs `[ps=0]`
