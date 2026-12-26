---
title: "Itanium (IA-64)"
slug: "itanium-ia-64"
page_type: "technology"
tags: ["type/technology", "category/processor-architecture", "era/2001-2017"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "itanium-ia-64"
category: "processor-architecture"
vendor: "Intel/HP"
era: "2001-2017"
lifecycle_at_study: "novel-launching"
lifecycle_current: "discontinued"
occurrence_count: 22
prescience_max: 5.0
prescience_mean: 3.55
prescience_obs_count: 33
---

# Itanium (IA-64)

> Subject of story; first version shipped May 2001
>
> [merged from ia-64-itanium] THREAD-2 subject; 28 obs across archive; discontinued July 2021
>
> [merged from itanium] HP co-developed with Intel; commercial failure vs x86-64; last shipment 2021; key part of HP server strategy in 2002
>
> [merged from titanium] Common 64-bit architecture for future Windows and Unix operating environments; both HP and Compaq working with Itanium.
>
> [merged from itanium-ia64] #2 architecture for mission-critical; not instruction-compatible with IA x86; RAS DNA feeds into Xeon.
>
> [merged from titanium-ia64] Madison Itanium 2 released mid-2003; E8870 chipset; winning benchmark tests vs. RISC/Unix.


## Summary

Itanium, also known as IA-64, was a 64-bit processor architecture co-designed by Intel and Hewlett-Packard for high-end servers ([[study-64-bit-computing-59b60f|OBS-007]]). The technology first shipped in 2001, arriving two years later than Intel’s original 1999 target ([[study-2026-kastner-intel-longitudinal-776f7e|OBS-022]]). Both HP and Compaq adopted Itanium as a common architecture for future Windows and Unix environments, with Compaq specifically announcing it would replace the Alpha architecture across its server platforms ([[study-09010004-25b35c|OBS-004]]) ([[study-09010008-931106|OBS-005]]). HP integrated Itanium into a multi-OS strategy that included Windows, HP-UX, and Linux, aiming to migrate its Unix customer base from RISC platforms like Alpha and PA-RISC to HP-UX on Itanium ([[study-2001-hp-cpq-merger-collection-edbca1|OBS-026]]) ([[study-09010007-2a8be4|OBS-007]]).

Adoption faced significant hurdles characterized by a "chicken-and-egg" dynamic where independent software vendors, OEMs, and buyers were all reluctant to commit ([[study-usatoday-kessler-itanium-mckinley-kastne-77362b|OBS-010]]). This reluctance was compounded by the fact that Itanium required software to be rewritten, whereas competitors like AMD’s Opteron could run existing software without starting over ([[study-2026-kastner-hp-after-minicomputer|OBS-013]]). The merger of HP and Compaq in 2002 introduced risks regarding server line consolidation, potentially impacting Itanium volume ([[study-usatoday-kessler-itanium-mckinley-kastne-77362b|OBS-006]]). Despite these challenges, HP positioned Itanium as a key strategic pillar for enterprise server differentiation and a differentiator against competitors like Dell and IBM ([[study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a|OBS-013]]) ([[study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a|OBS-006]]) ([[study-09010007-2a8be4|OBS-012]]).

Aberdeen Group initially forecasted that Itanium would be successful ([[study-09010002-18ee8a|OBS-011]]). However, the architecture never achieved mass-market status ([[study-2026-kastner-intel-longitudinal-776f7e|OBS-024]]). By 2004, analysts noted that Itanium’s approach of asking software to come later hindered its Unix adoption compared to architectures that leveraged existing software ecosystems ([[study-2026-kastner-hp-after-minicomputer|OBS-013]]). While Peter Kastner argued that Itanium’s performance allowed for server consolidation, with two-way Itanium chips matching four-way Xeon systems and four-way Itanium systems matching eight-way Xeons, the broader market did not adopt the platform at the scale anticipated ([[study-64-bit-computing-59b60f|OBS-003]]) ([[study-dell-debuts-64-bit-itanium-server-6aba11|OBS-001]]) ([[study-dell-debuts-64-bit-itanium-server-6aba11|OBS-002]]).

The commercial outcome was ultimately a failure, with Intel ending production in 2019 and the last HP systems shipping in 2021 ([[study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a|OBS-016]]). HP’s strategy to use Itanium-based Unix to achieve dominance failed ([[study-2001-hp-cpq-merger-collection-edbca1|OBS-027]]). Instead of Itanium, x86-64 and cloud technologies became the primary destinations for mainframe migration ([[study-intelitaniummfewp1[1]-773ea2|OBS-050]]). The platform remained a secondary option for mission-critical workloads, ranking behind IBM mainframes and Power systems ([[study-2010-intel-ia-continuum-wp-1-2-fc5653|OBS-028]]).

The lifecycle of Itanium concluded with HPE ending support for Integrity servers on December 31, 2025 ([[study-2026-kastner-intel-longitudinal-776f7e|OBS-025]]). The technology is now classified as discontinued and legacy-supported ([[study-2026-kastner-dec-longitudinal-22d177|OBS-076]]) ([[study-intelitaniummfewp1[1]-773ea2|OBS-037]]). The initial prediction that Itanium would displace x86 in the server market was proven incorrect, as x86-64 dominated the market instead ([[study-2026-kastner-intel-longitudinal-776f7e|OBS-081]]) ([[study-intelitaniummfewp1[1]-773ea2|OBS-051]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- HP planned to migrate Unix customer base from RISC (Alpha/PA-RISC) to HP-UX on Itanium `[ps=5]` — [[study-2001-hp-cpq-merger-collection-edbca1]]
- Intel discontinued Itanium in 2021; HP's Itanium-based Unix strategy failed to achieve dominance `[ps=5]` — [[study-2001-hp-cpq-merger-collection-edbca1]]
- Shipped 2001, two years later than 1999 Intel target `[ps=5]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
- IA-64 never achieved mass market `[ps=5]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
- Itanium will not displace x86 in server market; tracked across 17 archive observations of slippage `[ps=5]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
- x86-64 and cloud not Itanium `[ps=5]` — [[study-intelitaniummfewp1[1]-773ea2]]
- Intel and H-P holding party, nobody's coming `[ps=5]` — [[study-usatoday-kessler-itanium-mckinley-kastne-77362b]]
- ISVs reluctant, OEMs reluctant, buyers reluctant `[ps=5]` — [[study-usatoday-kessler-itanium-mckinley-kastne-77362b]]
- Itanium commercial failure; Intel ended production 2019; last HP systems shipped 2021; x86-64 dominated market `[ps=4]` — [[study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a]]
- HPE ended Integrity server support December 31 2025 `[ps=4]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
- Intel's 7x performance claim over 3 years; never delivered `[ps=4]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
- Intel's cost-parity claim; never achieved `[ps=4]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
- Partially correct via x86-64 `[ps=4]` — [[study-intelitaniummfewp1[1]-773ea2]]
- consolidation reduces server lines `[ps=4]` — [[study-usatoday-kessler-itanium-mckinley-kastne-77362b]]
- Itanium positioned as strategic enterprise server platform differentiator for HP `[ps=3]` — [[study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a]]
- Itanium identified as key strategic pillar for HP enterprise server differentiation `[ps=2]` — [[study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a]]
- #2 architecture for mission-critical; behind IBM mainframe/Power `[ps=2]` — [[study-2010-intel-ia-continuum-wp-1-2-fc5653]]
- Both HP and Compaq working with Intel Itanium as common 64-bit architecture for future Windows and Unix environments `[ps=2]` — [[study-hp-compaq-kastner-insight1-a5a4e0]]
- new version every year through 2005 `[ps=2]` — [[study-usatoday-kessler-itanium-mckinley-kastne-77362b]]
- Intel and HP would migrate the 64-bit server market from x86/RISC to IA-64 `[ps=1]` — [[study-2026-kastner-intel-longitudinal-776f7e]]
