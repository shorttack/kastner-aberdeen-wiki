---
title: "IBM AS/400 vs. HP 3000 Marketplace Analysis for Stanley-Vidmar"
slug: "study-1989-vidmar-as400-hp3000-and-metadata-a32d04"
page_type: "study"
tags: ["type/study", "collection/consulting-report"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1989-vidmar-as400-hp3000-and-metadata-a32d04"
author: "Peter S. Kastner / Aberdeen Group"
date: "1989-01-01"
pub_year: 1989
type: "consulting-report"
subject_domain: "midrange-computing-platform-selection"
methodology: "benchmarking,competitive-analysis,user-interviews,expert-opinion"
source_file: "1989 Vidmar AS400 HP3000 and metadata.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "low"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 2.5
prescience_obs_count: 20
---

# IBM AS/400 vs. HP 3000 Marketplace Analysis for Stanley-Vidmar


## Overall prescience

- **Overall verdict:** low, average 2.50 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.61 over 18 usable obs (0 prefiltered, 2 pending) -> high; 2 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.72 over 18 usable obs (0 prefiltered, 2 pending) -> high; 2 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> This 1989 Aberdeen Group consulting report advises Stanley-Vidmar on the choice between upgrading to an HP Precision Architecture (HPPA) system versus converting to an IBM AS/400. Drawing on normalized DebitCredit benchmark data and analysis of Stanley-Vidmar's current HP 3000 Models 48 and 70, Aberdeen demonstrates that the AS/400 cannot provide adequate throughput growth while HPPA offers 2.5x capacity improvement with lower risk and conversion cost. The report recommends the HP 3000 Model 950 as the minimum entry point, upgradable to the 955 and 960.


_Published 1989, author **Peter S. Kastner / Aberdeen Group**, type **consulting-report**._


## Summary

This 1989 Aberdeen Group consulting report advised Stanley-Vidmar on whether to upgrade to an HP Precision Architecture (HPPA) system or convert to an IBM AS/400 [Abstract]. The analysis relied on normalized DebitCredit benchmark data and an evaluation of the company’s existing HP 3000 Models 48 and 70 [Abstract]. Aberdeen concluded that the AS/400 could not provide adequate throughput growth, whereas HPPA offered a 2.5x capacity improvement with lower risk and conversion costs [Abstract]. Consequently, the report recommended the HP 3000 Model 950 as the minimum entry point, with options to upgrade to the 955 and 960 [Abstract].

The study identified significant technical and operational risks associated with the AS/400, noting that the platform was not yet mature due to issues such as a 1MB program size limit, lack of a C compiler, and an immature OS/400 [OBS-001]. Performance comparisons showed the AS/400 B60 offered approximately 25% less performance than the HP 3000 Model 70, while the B70 only approximated the Model 70 [OBS-003]. Furthermore, recommended journaling and checksum features for production systems could reduce AS/400 throughput by up to 60% [OBS-007]. The report also highlighted that MIPS was an invalid comparative benchmark because IBM did not disclose AS/400 MIPS figures and the multiprocessor architecture made definitions unclear [OBS-008].

Aberdeen determined that converting to the AS/400 presented high risk for Stanley-Vidmar, citing the need for MIS staff retraining, software conversion, and the development of a new sales analysis system from scratch [OBS-004]. In contrast, the firm’s existing expertise in the HP MPE OS was viewed as a significant intangible asset, allowing low-priority programs to run in MPE V emulation indefinitely [OBS-009]. The report projected that HP Allbase SQL performance would improve by 50% during 1990, and TurboImage performance on HPPA would improve by 20% in the same year [OBS-011][OBS-012].

Later outcomes recorded in the material indicate that Stanley-Vidmar became the Vidmar division of Stanley Black & Decker and continued manufacturing heavy-duty storage cabinets in Allentown, PA [OBS-016]. The IBM AS/400 platform evolved through the iSeries and System i to become IBM i on Power Systems, remaining actively supported in 2026 with over 100,000 installations [OBS-014]. Conversely, HP ended support for the HP 3000 on December 31, 2010, after which Stromasys released an emulator for legacy sites in 2012 [OBS-015]. The material also notes that Arthur Andersen, which had previously OEM’d HP systems after praising TurboImage, dissolved in 2002 following the Enron audit scandal [OBS-006][OBS-017].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-008] MIPS invalid for AS/400 vs. HPPA comparison; AS/400 MIPS undisclosed by IBM; multiprocessor architecture makes definition unclear `[ps=4]`
- [OBS-020] AS/400 OS/400 single-level storage more likely to require lengthy restores after system failure than conventional midrange approach `[ps=3]`
- [OBS-001] Not yet mature: no C compiler, 1MB program size limit, frequent OS patch tapes, OS/400 immature `[ps=2]`
- [OBS-013] AS/400 lacks growth path today; multiple-AS/400 clustering not a reasonable alternative `[ps=1]`
- [OBS-002] 2.5x the performance of Model 70; CPU-upgradable to 955 and 960 `[ps=0]`
- [OBS-003] AS/400 B60 offers ~25% less performance than HP 3000 Model 70; B70 approximates Model 70 `[ps=0]`
- [OBS-004] High risk: MIS staff retraining, software conversion, new sales analysis system from scratch, cost escalation foreseeable `[ps=0]`
- [OBS-005] Aberdeen recommends HP 950 as entry point; 955 if >25% growth per annum expected in 2 years `[ps=0]`
- [OBS-006] Partner Richard Stuckey stated HP TurboImage was most impressive system in IBM's tests; AA subsequently OEM'd HP systems `[ps=0]`
- [OBS-009] MIS staff expertise in HP MPE OS is a significant intangible asset; existing low-priority programs run in MPE V emulation indefinitely `[ps=0]`
- [OBS-011] Aberdeen expects Allbase SQL performance to improve 50% during 1990 `[ps=0]`
- [OBS-012] Aberdeen expects TurboImage performance on HPPA to improve 20% in 1990 `[ps=0]`
- [OBS-015] HP ended support December 31, 2010; Stromasys emulator released 2012 for legacy sites `[ps=0]`
- [OBS-017] Arthur Andersen dissolved 2002 following Enron audit scandal; Accenture (formerly Andersen Consulting) spun off 2001 `[ps=0]`
- [OBS-018] 935 70% capacity improvement over Model 70 but not expandable; 950 CPU-upgradable to 955/960 for higher initial cost `[ps=0]`
- [OBS-019] Aberdeen normalized DebitCredit results across HP's and IBM's vendor-specific benchmark runs to enable cross-vendor comparison `[ps=0]`
- [OBS-007] Journaling and Checksum recommended for production systems can reduce throughput by up to 60% `[ps=-1]`
- [OBS-010] Aberdeen: custom consulting from user interviews; Gartner: subscription research from supplier sources `[ps=-1]`
- [OBS-014] AS/400 evolved through iSeries, System i to IBM i on Power Systems; still actively supported in 2026 with 100,000+ installations `[ps=-1]`
- [OBS-016] Stanley Vidmar now Vidmar division of Stanley Black & Decker; still manufacturing heavy-duty storage cabinets in Allentown PA `[ps=-1]`
