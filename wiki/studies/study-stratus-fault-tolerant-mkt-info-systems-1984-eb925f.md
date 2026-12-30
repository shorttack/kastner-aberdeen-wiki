---
title: "Fault-Tolerant Systems Special Report — Information Systems News, 6 August 1984 (PSK at Stratus)"
slug: "study-stratus-fault-tolerant-mkt-info-systems-1984-eb925f"
page_type: "study"
tags: ["type/study", "collection/press-article"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "stratus-fault-tolerant-mkt-info-systems-1984-eb925f"
author: "Omri Serlin; Paul E. Schindler Jr.; Jean S. Bozman (Information Systems News)"
date: "1984-08-06"
pub_year: 1984
type: "press-article"
subject_domain: "fault-tolerant-computing-market-analysis"
methodology: "industry-analysis, expert-opinion, market-sizing"
source_file: "FT-market-InfoSystems-1984-08-06.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 3.0
prescience_mean: null
prescience_obs_count: 8
---

# Fault-Tolerant Systems Special Report — Information Systems News, 6 August 1984 (PSK at Stratus)


## Overall prescience

- **Overall verdict:** no rating, only 2 scored claims and at least 3 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.62 over 8 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.62 over 8 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Multi-article fault-tolerant systems special report from Information Systems News, 6 August 1984, comprising three companion pieces by Omri Serlin ("Nonstop Challenges in Fault-Tolerant Market"), Paul E. Schindler Jr. ("Fault-Tolerant Solutions Vary With Vendor") and Jean S. Bozman ("Users Find 'Fault Tolerance' a Relative Term"). The report frames Tandem Computers and Stratus Computer as the only FT/OLTP suppliers to have successfully transitioned from development to full production by 1984, while ~24 startups stalled. Includes 1984 transaction-processing market projection charts ($22.5B total; IBM $17.5B / 77.8%; FT suppliers $712M / 3.2%; Tandem $585M / 82% of FT segment, Stratus $40M / 5.6%, Computer Consoles $67M / 9.4%, Synapse/Auragen/Tolerant/Sequoia $20M / 2.8%). Schindler's piece positions "the philosophical leader of the hardware fault-tolerant camp" as Stratus and quotes **Peter Kastner, manager of Stratus' corporate business development**, summing up the Stratus philosophy as "hardware redundancy which is controlled by hardware, rather than by software" — and arguing that the four-CPU checking design has "definite advantages" over software-based systems, with chips only 2 percent of system selling price. Bozman's user-experience piece reports a New York investment firm pulled boards at random from a Stratus system to test resilience: "the only way we got it to stop was to pull out enough CPU boards to make it non-functional. However, the moment we replaced the CPU boards, it was off and running again."


_Published 1984, author **Omri Serlin; Paul E. Schindler Jr.; Jean S. Bozman (Information Systems News)**, type **press-article**._


## Summary

The 1984 special report from Information Systems News examined the fault-tolerant (FT) computing market, identifying Tandem Computers and Stratus Computer as the only suppliers to successfully transition from development to full production by that year, while approximately 24 other startups stalled due to product delays and capital-raising difficulties [OBS-006]. The analysis provided a detailed breakdown of the $22.5 billion total transaction-processing market, noting that IBM held 77.8% of the share, while the broader FT supplier segment accounted for 3.2% or $712 million [OBS-001]. Within this FT segment, Tandem dominated with 82% of the market ($585 million), followed by Computer Consoles at 9.4% ($67 million), Stratus at 5.6% ($40 million), and other entrants like Synapse and Auragen sharing 2.8% ($20 million) [OBS-002].

The report highlighted divergent technical philosophies, positioning Stratus as a leader in hardware-based fault tolerance. Peter Kastner, manager of Stratus' corporate business development, argued that Stratus utilized hardware redundancy controlled by hardware rather than software, claiming this four-CPU checking design offered definite advantages [OBS-003]. Kastner further contended that the cost disadvantage of redundant hardware was overstated, noting that chips constituted only 2 percent of a typical system's selling price [OBS-004]. This hardware-centric approach was contrasted with the prevailing view that hardware faults were far more infrequent than software faults [OBS-005].

User experiences and operational challenges were also analyzed, with mounting evidence suggesting that operator errors and remote-communications-line problems were far more significant causes of downtime than processor failures or disk crashes [OBS-007]. The report noted that neither of these primary downtime factors was effectively addressed by any current FT systems at the time [OBS-007]. To demonstrate resilience, a New York investment firm conducted a stress test on a Stratus system by pulling printed-circuit boards at random, finding that the system only stopped when enough CPU boards were removed to render it non-functional, and resumed operation immediately upon their replacement [OBS-008].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-004] Chips amount to only 2 percent of the selling price of a typical system; cost disadvantage of redundant hardware is overstated `[ps=3]`
- [OBS-007] Mounting evidence that 'operator errors' and remote-communications-line problems are far more significant downtime factors than processor failures and disk crashes — neither problem effectively addressed in any current FT systems `[ps=3]`
- [OBS-001] $22.5B total: IBM $17.5B (77.8%); BUNCH/Amdahl/NAS $3B (13.3%); DEC/DG/HP/Prime/superminis $1B (4.4%); Fault-Tolerant suppliers $712M (3.2%) `[ps=0]`
- [OBS-002] Tandem $585M/82%; Computer Consoles $67M/9.4%; Stratus $40M/5.6%; Synapse/Auragen/Tolerant/Sequoia et al $20M/2.8% — total $712M `[ps=0]`
- [OBS-008] New York investment firm tested by pulling printed-circuit boards at random; only way to stop the system was to pull enough CPU boards to make it non-functional, and once replaced it was off and running again `[ps=0]`
- [OBS-003] Hardware redundancy controlled by hardware, rather than by software `[ps=-1]`
- [OBS-005] Hardware faults are far more infrequent than software faults `[ps=-1]`
- [OBS-006] Of ~24 FT/OLTP entrants 1980-1983, only Tandem and Stratus had completed transition from development to full production by 1984; many had product delays and capital-raising difficulties `[ps=-1]`
