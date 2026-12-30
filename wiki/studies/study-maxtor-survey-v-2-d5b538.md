---
title: "Maxtor RAMP Disk Storage Usage Questionnaire v2"
slug: "study-maxtor-survey-v-2-d5b538"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "maxtor-survey.v.2-d5b538"
author: "Peter S. Kastner; David Hill (Aberdeen Group)"
date: "2003-03-01"
pub_year: 2003
type: "market-study"
subject_domain: "enterprise-storage / disk-tiering / ILM"
methodology: "ramp-survey-design, telephone-survey, quantitative-research"
source_file: "Maxtor Survey.v.2.txt"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 3.62
prescience_obs_count: 30
---

# Maxtor RAMP Disk Storage Usage Questionnaire v2


## Overall prescience

- **Overall verdict:** medium, average 3.62 of 5 on 8 scored claims, scored by the earlier method


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.73 over 30 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.13 over 30 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Refined second version of the Aberdeen Group telephone survey questionnaire for the Maxtor RAMP project. Streamlines the v1 instrument to 17 survey questions and a demographic section, with key enhancements: per-OS storage breakdowns (Q4.1-Q4.3) for mainframe / Windows / Unix separately, introduction of a 1-7 Likert willingness-to-tradeoff scale (Q9) testing three distinct cost-performance scenarios (50% cost reduction with lower availability; 30% with less availability; 30% with same availability), vendor engagement probing (Q10-Q11), restore frequency measurement (Q12), static data application identification (Q14), and a refined terminology awareness battery testing five terms. The instrument was used to collect data from approximately 70 enterprise IT decision-makers.


_Published 2003, author **Peter S. Kastner; David Hill (Aberdeen Group)**, type **market-study**._


## Summary

The Aberdeen Group conducted a refined telephone survey in 2003, designated as version 2 of the Maxtor RAMP Disk Storage Usage Questionnaire, to gather data from approximately 70 enterprise IT decision-makers [OBS-001]. The instrument was streamlined to 17 questions and a demographic section, featuring enhancements such as per-OS storage breakdowns for mainframe, Windows, and Unix/Linux platforms [OBS-003]. The survey design treated Windows and Unix/Linux as equivalent open-systems categories, distinct from mainframes, while also introducing a 1-7 Likert scale to measure willingness to trade off performance or availability for cost reductions [OBS-004].

Key areas of examination included the identification and quantification of read-only or seldom-written data, such as closed transaction logs and old e-mail, which could not yet be archived to tape [OBS-006]. The study probed the percentage of total storage occupied by this cold data and identified specific applications generating static data, such as video, images, and data warehouse details [OBS-008]. Additionally, the survey assessed backup and restore issues through a multi-select list of five failure modes, including offline windows and management burden, while using restore frequency as a proxy for storage reliability [OBS-015].

The research investigated vendor engagement and purchase intent, asking whether current storage suppliers had discussed low-cost disk options and, if so, the likelihood of purchasing within 12 months [OBS-013]. It also measured awareness of five specific industry terms, including active archiving, online archiving, mezzanine storage, nearline storage, and low-cost storage [OBS-019]. The questionnaire included a gap in numbering, jumping from question 12 to 14, and focused on open-systems disk technology by breaking down SCSI, FC, and ATA percentages, drive sizes, and rotational speeds [OBS-017].

The study deployed three distinct cost-performance scenarios to test willingness to adopt new storage tiers, implying that Enterprise ATA adoption was at a near-zero baseline at the time [OBS-026]. Scenario A offered a 50% cost reduction with slightly lower performance and availability, while Scenarios B and C offered 30% cost reductions with either slightly less availability or no trade-offs, respectively [OBS-010]. These scenarios were designed to determine if midline storage would act as a substitute or a complement to existing storage infrastructure [OBS-020].

 Consequently, no predictions or their subsequent verification are included in this summary.

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] Q1: Which OSes does your organization use AND which are you directly responsible for? (Mainframe / Windows / Unix-Linux) `[ps=4]`
- [OBS-006] Q6: Data that is effectively read-only or seldom written — closed transaction logs / old e-mail — but cannot yet be archived to tape `[ps=4]`
- [OBS-013] Q10: Has your current storage supplier discussed low-cost disk options with you? (Supplier name?) `[ps=4]`
- [OBS-018] Q16: Five specific backup failure modes — offline window / job failure rate / cannot guarantee restore / management burden / restore time too long `[ps=4]`
- [OBS-022] Q9(a) states cost reduction ""on the order of 50%"" for higher-capacity / less-available option `[ps=4]`
- [OBS-026] Survey deployed Q1 2003 — implies ATA adoption was at near-zero baseline in enterprise; survey measures inflection point readiness `[ps=4]`
- [OBS-008] Q8: What percent of total storage is the read-only/seldom-written data? `[ps=3]`
- [OBS-023] Q1 and Q4.3 treat Unix, Linux, and 'open systems' as a single category `[ps=2]`
- [OBS-001] Telephone survey questionnaire — version 2; refined and streamlined from v1 `[ps=0]`
- [OBS-003] Q4.1-Q4.3: Per-OS capacity share / DAS-SAN-NAS mix / 12-month growth / max fill rate — separately for mainframe / Windows / Unix `[ps=0]`
- [OBS-004] Q4.2 and Q4.3 use identical structure; both excluded from mainframe category `[ps=0]`
- [OBS-005] Q5: Online disk copies (excluding original) / tape copies (each generation = one copy) `[ps=0]`
- [OBS-007] Q7: What applications fall under the read-only/seldom-written category? (Open-ended) `[ps=0]`
- [OBS-009] Q9: Rate willingness to trade off on 3 scenarios (1=unwilling to tradeoff; 7=sign me up today) `[ps=0]`
- [OBS-010] Q9(a): Higher capacity + slightly less performance + slightly less availability + ~50% cost reduction `[ps=0]`
- [OBS-011] Q9(b): Current disk sizes + current performance + slightly less availability + ~30% cost reduction `[ps=0]`
- [OBS-012] Q9(c): Current disk size + current performance + current availability + ~30% cost reduction `[ps=0]`
- [OBS-014] Q11: If yes [vendor discussed low-cost options] — plans to purchase in next 12 months (1=Not at all; 7=Already have) `[ps=0]`
- [OBS-015] Q12: How often do you restore one or more volumes from storage failure — weekly / monthly / quarterly / semi-annually / annually / less than annually `[ps=0]`
- [OBS-016] Q14: Single applications with very large non-volatile/static data — video data / images / data warehouse detailed / old e-mails `[ps=0]`
- [OBS-017] Q15: SCSI / FC / ATA percentage + drive sizes + rotational speeds — open-systems disk arrays only `[ps=0]`
- [OBS-019] Q17: Active archiving / online archiving / mezzanine storage / nearline storage / low-cost storage — all five tested `[ps=0]`
- [OBS-020] Q9's three scenarios implicitly test whether midline is a substitute (Scenario C) or complement (Scenarios A/B) for existing storage `[ps=0]`
- [OBS-021] [UNVERIFIED] `[ps=0]`
- [OBS-024] Survey jumps from Q12 to Q14 — Q13 missing or removed in v2 revision `[ps=0]`
