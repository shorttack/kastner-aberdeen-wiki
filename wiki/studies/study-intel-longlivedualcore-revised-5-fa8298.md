---
title: "Intel's Fall Developer Forum (IDF): Megahertz is Dead, Long Live Dual-Core (Revised)"
slug: "study-intel-longlivedualcore-revised-5-fa8298"
page_type: "study"
tags: ["type/study", "collection/market-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "intel-longlivedualcore-revised-5-fa8298"
author: "Nathan Brookwood (Insight 64)"
date: "2004-09-16"
pub_year: 2004
type: "market-study"
subject_domain: "microprocessors/multicore-transition"
methodology: "industry-analysis, competitive-profiling, expert-opinion"
source_file: "Intel-LongLiveDualCore-Revised-5.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.6
prescience_obs_count: 18
---

# Intel's Fall Developer Forum (IDF): Megahertz is Dead, Long Live Dual-Core (Revised)


## Overall prescience

- **Overall verdict:** high, average 4.60 of 5 on 5 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.00 over 18 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.00 over 18 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Insight 64 analyst report by Nathan Brookwood on Intel Fall 2004 IDF. Paul Otellini officially closed two decades of MHz-driven CPU scaling and announced the shift to multi-core parallelism. Analyzes the NetBurst power/performance trend, Pentium M Dothan (2GHz/21W, 140M transistors) versus Prescott (3.2GHz/82W, 125M) as exemplars of architecture over brute-force frequency, and the competitive bus-bandwidth disadvantage (3.2GB/s versus AMD's 13.2GB/s) if Intel used an inelegant dual-core design. Preserved in the Kastner archive as external reference material.


_Published 2004, author **Nathan Brookwood (Insight 64)**, type **market-study**._


## Summary

The study examines Intel’s strategic pivot at the 2004 Fall Developer Forum, where Paul Otellini officially ended the two-decade reliance on increasing clock frequencies as the primary method for boosting performance, shifting instead toward multi-core parallelism [OBS-001]. This transition was driven by the limitations of the NetBurst architecture, which saw performance increase 3.2x while thermal design power rose 2.1x over four years, with each 100MHz increment adding 2.5W of heat [OBS-006]. The report highlights that Moore’s Law originally specified doubling transistor density, not frequency, leaving designers to determine how to utilize extra transistors for value [OBS-004].

Key findings illustrate the superiority of architectural efficiency over brute-force frequency, exemplified by the Pentium M Dothan, which matched the performance of the 3.2GHz Prescott at 2GHz while consuming only 21W compared to Prescott’s 82W [OBS-007]. At the 90nm node, designers faced a trade-off allowing only two of three attributes—smaller size, higher speed, or lower power—favoring products based on parallelism [OBS-005]. The analysis also notes that the transition to multi-core posed few software challenges, as major operating systems already supported multiprocessor configurations and HyperThreading investments were directly applicable [OBS-010].

The material presents a projection that Intel’s dual-core desktop processors would operate at 2.5GHz per core with 40W each, achieving approximately 2400 SPECint performance at 100W total, whereas a single-core equivalent would require 4.6GHz and over 130W [OBS-008]. However, the study records that Intel’s first-generation dual-core offerings, the Pentium D and Paxville, delivered disappointing performance-per-watt due to inefficiencies in the 90nm process [OBS-009]. Significant improvements in performance-per-watt were not realized until the release of the Core 2 Duo (Conroe/Merom) in July 2006 [OBS-009].

Regarding competitive dynamics, Insight 64 believed AMD held a technology advantage for the next six quarters assuming smooth execution, describing the market as a "bitter dogfight" [OBS-002]. AMD’s dual-core design was considered simpler because its initial 130nm Opteron chips already included slots for a second core, making replication trivial compared to retrofits by Sun or Intel [OBS-013]. The report also identifies potential bus bandwidth bottlenecks for Intel’s early dual-core designs, noting that shared front-side bus architectures could limit throughput to 3.2GB/s, a disadvantage compared to AMD’s 13.2GB/s [OBS-015].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] Insight 64 believes AMD may have a technology advantage over the next six quarters if it continues smooth execution; Intel and AMD remain in a 'bitter dogfight.' `[ps=5]`
- [OBS-005] At 90nm generation, chip designers could only achieve 2 of 3 attributes (smaller, faster, less power). Products relying on architectural parallelism will have inherent advantages over brute-force (MHz) products. `[ps=5]`
- [OBS-013] AMD started with dual-core chip designs (Hammer/POWER4 style); initial 130nm Opteron had room for only one core but slots for second already present. Replication of CPU0+L2 cache boxes was trivially simple compared to Sun/Intel retrofits. `[ps=5]`
- [OBS-010] Transition to multi-core raises few software-visible issues. All major x86 OSes (Windows, Linux, UNIX) already support multiprocessor configurations; HyperThreading investments apply directly to dual-core. `[ps=4]`
- [OBS-018] Unlike 64-bit x86 computing (on hold pending Windows for 64-bit Extended x86 release), there is little Microsoft can do to slow multi-core migration — other than raising prices on multi-processor OS versions. `[ps=4]`
- [OBS-008] Projection: Intel dual-core desktop at 2.5GHz per core @ 40W each → combined ~2400 SPECint at 100W. A single-core equivalent would need 4.6GHz and 130W+. `[ps=0]`
- [OBS-014] Intel demonstrated dual-core Itanium (Montecito) at Fall 2004 IDF alongside Xeon roadmap entries. `[ps=0]`
- [OBS-015] Physics concern: if Intel connects both on-die cores to the external bus directly, a two-socket four-core Xeon sees capacitance of 4 CPUs and a four-socket eight-core system sees 8 CPUs. Today's DP (3 loads) runs at 800MHz; 4-way (5 loads) runs at 400MHz. Two-socket four-core Xeon may see only 3.2GB/s bus bandwidth — step down from current 6.4GB/s; AMD can deliver 13.2GB/s. `[ps=0]`
- [OBS-001] Paul Otellini at Fall 2004 IDF officially lowered the curtain on two decades of ever-increasing clock frequencies as the principal tactic for increasing PC/server performance — shifting to parallelism (multi-core). `[ps=-1]`
- [OBS-003] Users segment into (a) ~70% basic productivity/Internet/email (any system suffices) and (b) power users (large DB updates, risk arb, multi-player games, video/DVD editing) who truly benefit from increased CPU performance. `[ps=-1]`
- [OBS-004] Moore's Law (1965) specified transistor-density doubling via lithography, not clock frequency. Moore never specified what designers should do with extra transistors — basic economics dictated value-add via performance or function. `[ps=-1]`
- [OBS-006] Over 4 years (2000-2004), NetBurst processors increased performance 3.2x while max TDP rose 2.1x. Each 100MHz adds 2.5W; fastest P4s consume almost 110W. `[ps=-1]`
- [OBS-007] Pentium M Dothan: 2GHz, 21W, 140M transistors — matches 3.2GHz Prescott (82W, 125M transistors) performance at ~1/4 the power. Dothan uses slightly slower transistors, a dramatic power-consumption win. `[ps=-1]`
- [OBS-009] Intel's first-generation dual-core (Pentium D/Paxville) delivered disappointing performance-per-watt. Pentium D ran hot and power-inefficient under 90nm process. Core 2 Duo (Conroe/Merom, July 2006) delivered the significant performance-per-watt improvement. The prediction that dual-core would bring meaningful efficiency gains was validated by Core 2, though the first-gen Pentium D was inefficient `[ps=-1]`
- [OBS-011] IBM delivered first dual-core POWER4-based systems three years prior (2001); second-generation dual-core shipped spring 2004. `[ps=-1]`
- [OBS-012] Sun and HP began deliveries of dual-core RISC systems in February 2004. `[ps=-1]`
- [OBS-016] First-generation dual-core Xeon (Paxville DP, November 2005, Lindenhurst platform) had a known front-side bus bottleneck. The shared FSB architecture meant both cores competed for memory bandwidth. The Paxville/Lindenhurst platform used DDR2 with a single shared bus per processor pair, resulting in bandwidth contention confirmed by benchmark reviews. `[ps=-1]`
- [OBS-017] Bill Siu (GM Intel Desktop Platforms) narrated dual-core demo on 915 Grantsdale platform, described as 'engineering prototype' with 'real silicon.' Three possibilities: (1) first-silicon production sample (discounted); (2) multi-chip package of two Pentium chips; (3) more likely — custom DP motherboard around 915 chipset (normally uniprocessor-only). `[ps=-1]`
