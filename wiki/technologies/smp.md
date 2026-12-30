---
title: "SMP (Symmetric Multiprocessing)"
slug: "smp"
page_type: "technology"
tags: ["type/technology", "category/server-architecture", "era/1980s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "smp"
category: "server-architecture"
vendor: "Multi-vendor"
era: "1980s-present"
lifecycle_at_study: "emerging"
lifecycle_current: "unknown"
occurrence_count: 13
prescience_max: 5.0
prescience_mean: 4.5
prescience_obs_count: 15
---

# SMP (Symmetric Multiprocessing)

> Key RISC/Unix scalability technology; Sun established SMP credibility for commercial workloads in 1995; Sequent focused on high-end SMP for data warehousing
>
> [merged from smp-symmetric-multiprocessing] Key AIX 4 feature; AIX 4's SMP support was primary headline feature at launch


## Summary

Symmetric Multiprocessing (SMP) is described as a well-understood technology characterized by new chip-set accelerators and inexpensive engineering ([[study-1996-sequent-38f0b1|OBS-005]]). It was identified as a standard platform for advanced servers based on multiple microprocessor architectures, with predictions that it would become the standard server platform for the mid-to-late 1990s ([[study-nti-12-client-server-goals-1993-15a519|OBS-006]]) ([[study-nti-11-distributed-midrange-servers-1993-dedd19|OBS-025]]). By 1995, SMP was forecast to dominate the enterprise database market ([[study-aberdeen-1995-rdbms-cray-research-inc|OBS-017]]).

The technology faced inherent scalability constraints, with performance declining as processors were added due to parasitic resource contention ([[study-dell-sap-v6-d08820|OBS-009]]). Commercial systems typically scaled well to four processors, fairly to eight, and rarely performed well beyond ten processors ([[study-1994-surfing-the-parallel-architectures--c52d66|OBS-003]]) ([[study-1996-sequent-38f0b1|OBS-021]]). Sequent was noted as an exception that scaled very well beyond these limits ([[study-1996-sequent-38f0b1|OBS-004]]).

Key vendors included IBM, Sun, HP, and Sequent. IBM’s RS/6000 SMP models became mainstream by 1997-98, with AIX 4’s SMP support proving essential for enterprise adoption ([[study-aberdeen-1996-ibm-aix-4-not-your-fathers-325|OBS-018]]). Aberdeen predicted that SMP would become the primary driver of AIX 4 adoption as this hardware shipped ([[study-aberdeen-1996-ibm-aix-4-not-your-fathers-325|OBS-017]]). In the mid-1990s, Sun established credibility in SMP scalability for commercial applications ([[study-aberdeen-1996-risc-unix-market|OBS-029]]). Sequent reported $540 million in Intel/Unix revenue with a 20% growth rate in 1995 ([[study-aberdeen-1996-risc-unix-market|OBS-048]]) ([[study-aberdeen-1996-risc-unix-market|OBS-049]]).

Adoption strategies varied among vendors regarding processor speed and quantity. In 1996, HP utilized a few very fast processors, whereas Sun employed many slower ones ([[study-2026-kastner-hp-after-minicomputer|OBS-007]]). Although HP delivered approximately three times the transactions per processor compared to Sun, the overall system price-to-performance ratio remained within 3% ([[study-2026-kastner-hp-after-minicomputer|OBS-007]]). Later outcomes regarding the standardization of multiprocessor servers were noted but marked as unverified ([[study-nti-11-distributed-midrange-servers-1993-dedd19|OBS-026]]) ([[study-nti-12-client-server-goals-1993-15a519|OBS-007]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Established credibility in 1995 `[ps=5]` — [[study-aberdeen-1996-risc-unix-market]]
- Advanced servers based upon multiple microprocessor architectures will become standard server platforms of mid-to-late 1990s `[ps=5]` — [[study-nti-11-distributed-midrange-servers-1993-dedd19]]
- Advanced multiprocessor architecture servers will become standard platforms of mid-to-late 1990s `[ps=5]` — [[study-nti-12-client-server-goals-1993-15a519]]
- Good to 4 processors; fair to 8; few do more than 10 well; Sequent does very well `[ps=4]` — [[study-1996-sequent-38f0b1]]
- Good scaling to 4 processors; fair to 8; diminishing returns beyond 10 `[ps=4]` — [[study-1996-sequent-38f0b1]]
- smp_will_dominate_enterprise_db `[ps=4]` — [[study-aberdeen-1995-rdbms-cray-research-inc]]
- Well understood technology with new chip-set accelerators and inexpensive engineering `[ps=0]` — [[study-1996-sequent-38f0b1]]
- Aberdeen predicts SMP will become the primary driver of AIX 4 adoption as RS/6000 SMP hardware ships `[ps=0]` — [[study-aberdeen-1996-ibm-aix-4-not-your-fathers-325]]
- $540 million `[ps=0]` — [[study-aberdeen-1996-risc-unix-market]]
- 20% `[ps=0]` — [[study-aberdeen-1996-risc-unix-market]]
- [UNVERIFIED] `[ps=0]` — [[study-nti-11-distributed-midrange-servers-1993-dedd19]]
- [UNVERIFIED] `[ps=0]` — [[study-nti-12-client-server-goals-1993-15a519]]
- SMP scales well to 4 processors, fairly to 8, and rarely beyond 10 in commercial systems. `[ps=-1]` — [[study-1994-surfing-the-parallel-architectures--c52d66]]
- IBM RS/6000 SMP models became mainstream by 1997-98; AIX 4's SMP support proved essential for enterprise adoption `[ps=-1]` — [[study-aberdeen-1996-ibm-aix-4-not-your-fathers-325]]
- SMP scalability declines as processors are added due to parasitic resource contention. `[ps=-1]` — [[study-dell-sap-v6-d08820]]
- HP used a few very fast processors and Sun used many slower ones. In 1996 HP delivered about three times Sun's transactions per processor, but system price/performance was within 3%. — [[study-2026-kastner-hp-after-minicomputer]]
- The benchmark results show 6-way and 8-way SMP systems at 70% and 60% of single-processor performance, respectively. — [[study-aberdeen-1996-ibm-aix-4-not-your-fathers-325]]
- Aberdeen judges that Web-enabled decision support could lead to quick prototype applications and architectures that scale from small SMP systems to MPP systems. — [[study-aberdeen-1996-web-warehouses-dss-for-masses]]
