---
title: "Stratus/32 Continuous Processing System"
slug: "stratus-32"
page_type: "technology"
tags: ["type/technology", "category/computing-system", "era/1981-1990s"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "stratus-32"
category: "computing-system"
vendor: "Stratus Computer"
era: "1981-1990s"
lifecycle_at_study: "introduced"
lifecycle_current: "obsolete"
occurrence_count: 8
prescience_max: 5.0
prescience_mean: 3.12
prescience_obs_count: 22
---

# Stratus/32 Continuous Processing System

> 32-module fault-tolerant supermini for OLTP. Up to 32 processing modules per system; each module has 2 software-visible Motorola 68000 CPUs and up to 16MB memory.
>
> [merged from stratus-32-cps] Stratus's first commercial product; 32-bit super-mini with VOS


## Summary

The Stratus/32 Continuous Processing System, developed by Stratus Computer, emerged in the early 1980s under the marketing tenure of Kastner ([[study-stratus-fault-tolerant-revolution-ad-198-797e0e|OBS-009]]). The system was designed as a fault-tolerant computing platform, with hardware costs projected to continue falling while software and personnel costs rose ([[study-stratus-fault-tolerant-revolution-ad-198-797e0e|OBS-001]]). By 1981, the entry price for a fully-duplexed system with 2MB of memory, peripherals, and software was $130,000 ([[study-stratus-fault-tolerant-revolution-ad-198-797e0e|OBS-003]]). A typical configuration in 1982, featuring 4MB of memory, dual 43MB disks, a 600 lpm printer, magnetic tape, and COBOL plus VOS licenses, was priced at $172,000 ([[study-mini-micro-stratus-32-arch-freiburghouse-6dc03e|OBS-008]]). This pricing positioned the Stratus/32 against competitors such as the Prime 750, DEC VAX 11/750, and IBM 4341 Model 1, rather than directly competing with Tandem on price and performance ([[study-cbn-bochner-stratus-oem-strategy-1982-06-245fd5|OBS-006]]).

Technically, the Stratus/32 relied on module redundancy to ensure continuous processing. Each CPU board contained four Motorola 68000 processors organized as two software-visible CPUs, with redundant virtual and physical address-translation maps and a redundant partner board for fault tolerance ([[study-ieee-db-stratus-32-psk-1d4564|OBS-009]]). The system supported fully redundant, partially redundant, or non-redundant modes, configurable per module and reconfigurable on-line without affecting running programs ([[study-ieee-db-stratus-32-psk-1d4564|OBS-003]]). Multiple modules could be added to increase system capacity, with a maximum of 32 processing modules per system, but these modules served only to expand capacity and never acted as backups for other modules ([[study-ieee-db-stratus-32-psk-1d4564|OBS-004]]).

Adoption and serviceability were key features of the system's design. The architecture allowed for hot-swap field service, enabling a non-technical person to replace a failed board in a running system without special tools or interruption to user programs, as the VOS operating system dynamically reconfigured the hardware ([[study-ieee-db-stratus-32-psk-1d4564|OBS-015]]). In 1982, Stratus aimed to ship 30 systems at prices ranging from $150,000 to $300,000 ([[study-stratus-olivetti-40m-deal-eagle-tribune--b7e3b1|OBS-004]]). Early customers included West Lynn Creamery and Thom McAn Shoe Co., among four firms that had received shipments by that time ([[study-stratus-olivetti-40m-deal-eagle-tribune--b7e3b1|OBS-006]]).

Stratus faced challenges in scaling production and development. Kastner indicated that the second generation of the system was at least a year away from release in 1982, with plans to maintain compatibility while potentially changing the CPU base via a code-generator update ([[study-cbn-bochner-stratus-oem-strategy-1982-06-245fd5|OBS-005]]). The company acknowledged it could not build $40 million worth of computers in 1982, noting that partner Olivetti needed time for integration ([[study-stratus-olivetti-40m-deal-eagle-tribune--b7e3b1|OBS-003]]). Industry observers warned that startups often struggled with second-generation products and that established companies like Data General had not yet released fault-tolerant computers due to compatibility difficulties ([[study-cbn-bochner-stratus-oem-strategy-1982-06-245fd5|OBS-008]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Ad asserts hardware-component cost trajectory continues downward while software/people costs rise `[ps=5]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
- Stratus' second generation is at least a year away; will do best to maintain compatibility; would not rule out different CPU base via code-generator change `[ps=4]` — [[study-cbn-bochner-stratus-oem-strategy-1982-06-245fd5]]
- Fully redundant / partially redundant / non-redundant; configurable per module; reconfiguration on-line without affecting running programs `[ps=4]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- A failed board can be replaced in a running system by a non-technical person without special tools and without affecting any user's program; VOS dynamically reconfigures `[ps=4]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Most sales volume in later years; Stratus cannot build $40M of computers in 1982; Olivetti needs time to integrate `[ps=3]` — [[study-stratus-olivetti-40m-deal-eagle-tribune--b7e3b1]]
- Companies such as DG have not yet come out with FT computers because of difficulty of compatibility; startups often have problems getting out second-generation products `[ps=2]` — [[study-cbn-bochner-stratus-oem-strategy-1982-06-245fd5]]
- Single CPU board = 4 Motorola 68000s organized as 2 software-visible CPUs; redundant virtual/physical address-translation maps; redundant partner CPU board for board-level fault tolerance `[ps=2]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- 'Multiple modules are used only to achieve greater system capacity; they never serve as backup for other modules.' `[ps=1]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Up to 32 processing modules per Stratus system, connected via StrataLINK high-speed coax `[ps=0]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Memory + 2 Motorola 68000 CPUs (software-visible) + ≥1 disk + peripheral controllers; CPU board contains 4 actual 68000 dies (2 self-checking pairs) `[ps=0]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Single 125 nsec cycle-time high-speed bus implemented as two parallel buses with independent data and control-logic paths `[ps=0]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Each board runs two parallel sets of logic; on output, results are compared; mismatch lights red LED, raises bus interrupt, takes board off-line; redundant partner continues; no other component is aware `[ps=0]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Redundant config: N MB program-visible memory implemented as 2N MB physical, split across 2 controllers; 64K RAMs on 2MB boards; 375 nsec read cycle; 4-way interleaved; redundancy can be turned on/off dynamically `[ps=0]` — [[study-ieee-db-stratus-32-psk-1d4564]]
- Up to 32 processing modules per system `[ps=0]` — [[study-mini-micro-stratus-32-arch-freiburghouse-6dc03e]]
- $172,000 typical: 4 MB memory, dual i43 MB disks, 600 lpm printer, mag tape, COBOL + VOS licenses `[ps=0]` — [[study-mini-micro-stratus-32-arch-freiburghouse-6dc03e]]
- $130,000 fully-duplexed, 2MB memory, peripherals, and software included `[ps=0]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
- 17 Strathmore Road, Natick MA 01760; HQ marketing 617-653-1466 ext. 32 `[ps=0]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
- Ad dates to Kastner's Stratus Computer marketing tenure (early 1980s) `[ps=0]` — [[study-stratus-fault-tolerant-revolution-ad-198-797e0e]]
- 30 systems shipped in 1982 at $150,000-$300,000 each `[ps=0]` — [[study-stratus-olivetti-40m-deal-eagle-tribune--b7e3b1]]
- Four firms shipped, including West Lynn Creamery and Thom McAn Shoe Co. `[ps=0]` — [[study-stratus-olivetti-40m-deal-eagle-tribune--b7e3b1]]
