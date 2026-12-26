---
title: "Chase Manhattan Bank"
slug: "chase-manhattan-bank"
page_type: "entity"
tags: ["type/entity", "entity-type/company"]
tier: 1
source_csv: "_master_entities.csv"
entity_id: "chase-manhattan-bank"
entity_type: "company"
sector: "banking/financial-services"
status: "acquired"
successor: "merged with JPMorgan 2000 -> JPMorgan Chase"
years_active: "Deferred Review"
occurrence_count: 12
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 7
---

# Chase Manhattan Bank

> Site of a securities migration project that Kastner participated in early in his career; cited as one of several formative institutional environments.
>
> [merged from ENT-DYS-010] Named BoKS user; merged with JPMorgan in 2000 to form JPMorgan Chase
>
> [merged from chase-manhattan] Kastner was lead designer of securities subsystem; 96-column to 80-column card bridge workflow
>
> [merged from e90-07] Ingres customer surveyed; financial institution seeking high-performance OLTP.


## Summary

Chase Manhattan Bank engaged Arthur D. Little Systems as a consulting client for a major technology initiative in the early 1970s ([[study-volume-1-about-the-author|OBS-020]]). The bank’s trust operations had previously relied on Univac hardware, specifically 96-column card processing, but were forced to seek a replacement when Univac exited the unit-record business in 1972 ([[study-adl-commercial-engagements-kastner-1972-1979-b8b001|OBS-001]]). Consequently, Chase selected the IBM 360/65 mainframe as the new platform for its trust operations ([[study-adl-commercial-engagements-kastner-1972-1979-b8b001|OBS-002]]). This transition involved migrating securities processing operations, which managed approximately $20 billion in assets, from the aging Univac infrastructure to IBM systems ([[study-volume-1-ch03-physics-of-consulting-1972-1979|OBS-005]]). The scope of this migration was significant, described as a $20 billion systems migration managed by Kastner during his tenure at Arthur D. Little ([[study-volume-1-appendix-career-timeline|OBS-015]]).

The technical execution of the migration presented substantial challenges, particularly in bridging workflows between 96-column and 80-column punched cards ([[study-management-skills-learned-1969-3e75d0|OBS-011]]). The original internal IT effort failed, producing 400 written COBOL programs without any system flow charts ([[study-adl-commercial-engagements-kastner-1972-1979-b8b001|OBS-004]]). To ensure accuracy, the securities subsystem logic required proof "to the penny" through manual audits, necessitating an army of workers to reprocess daily transactions ([[study-management-skills-learned-1969-3e75d0|OBS-012]]). The eventual successful migration was characterized by two Cosmos experts who delivered 25 million lines of bug-free COBOL code within a single year ([[study-volume-1-ch03-physics-of-consulting-1972-1979|OBS-008]]). A notable logistical incident during this period involved janitorial staff inadvertently dumping the world's supply of Univac unit-record spare parts at sea over a long weekend ([[study-adl-commercial-engagements-kastner-1972-1979-b8b001|OBS-003]]).

The architecture developed for this Chase migration demonstrated exceptional longevity, running for decades and surviving subsequent corporate mergers and hardware generations ([[study-volume-1-ch03-physics-of-consulting-1972-1979|OBS-013]]). Traces of this original DNA reportedly persist in modern financial plumbing ([[study-volume-1-ch03-physics-of-consulting-1972-1979|OBS-013]]). In a later retrospective analysis from 2026, Chase Manhattan was cited alongside Stratus, DEC, and Aberdeen as an example of organizational technology friction, illustrating institutions where technology changes but organizational physics remain static ([[study-volume-1-epilogue-argument-with-reality|OBS-029]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Architecture built for Chase ran for decades, surviving corporate mergers and hardware generations; DNA traces persist in modern financial plumbing. `[ps=5]` — [[study-volume-1-ch03-physics-of-consulting-1972-1979]]
- Kastner managed a $20 billion systems migration for Chase Manhattan while at Arthur D. Little. `[ps=0]` — [[study-volume-1-appendix-career-timeline]]
- Migrate Chase Manhattan Bank securities processing (~$20B in assets) from aging Univac hardware to IBM without losing a single share or penny. `[ps=0]` — [[study-volume-1-ch03-physics-of-consulting-1972-1979]]
- Approximately $20 billion in assets in securities processing operation. `[ps=0]` — [[study-volume-1-ch03-physics-of-consulting-1972-1979]]
- Two Cosmos experts delivered 25 million lines of bug-free COBOL code in one year. `[ps=0]` — [[study-volume-1-ch03-physics-of-consulting-1972-1979]]
- Chase assembled a small army of temp workers to reprocess days of transactions by hand to verify both Univac and IBM systems produced identical answers. `[ps=0]` — [[study-volume-1-ch03-physics-of-consulting-1972-1979]]
- Chase Manhattan cited alongside Stratus, DEC, and Aberdeen as institutions where technology changes but organizational physics does not. `[ps=0]` — [[study-volume-1-epilogue-argument-with-reality]]
- Chase Manhattan trust operations relied on Univac 96-column card processing; Univac exit from unit-record business in 1972 forced replacement — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Chase chose IBM 360/65 mainframe for new trust operations system — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Chase janitorial staff inadvertently dumped world's supply of Univac unit-record spare parts at sea over a long weekend — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Chase IT project produced 400 written COBOL programs with no system flow chart — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Once converted, IBM 360/65 processed 174,000 unique securities held by 25,000+ trust clients with combined value over $10 billion (1975 dollars) — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Kastner's COSMOS code at Chase reportedly never caused an application rerun once in production — [[study-adl-commercial-engagements-kastner-1972-1979-b8b001]]
- Lead designer of securities subsystem; responsible for workflow bridge between 96-column and 80-column punched cards — [[study-management-skills-learned-1969-3e75d0]]
- Securities subsystem logic required to be proven 'to the penny' by manual audit; army of workers reprocessed every day's work — [[study-management-skills-learned-1969-3e75d0]]
- Chase Manhattan Bank was a consulting client of Kastner at Arthur D. Little Systems — [[study-volume-1-about-the-author]]
- Kastner participated in a securities migration project at Chase Manhattan Bank. — [[study-volume-1-introduction-physics-of-the-machine]]
