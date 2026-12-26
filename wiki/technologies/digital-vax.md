---
title: "Digital VAX/OpenVMS"
slug: "digital-vax"
page_type: "technology"
tags: ["type/technology", "category/platform", "era/1977-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "digital-vax"
category: "platform"
vendor: "Digital Equipment Corporation"
era: "1977-present"
lifecycle_at_study: "mature/declining"
lifecycle_current: "legacy"
occurrence_count: 10
prescience_max: 4.0
prescience_mean: 2.8
prescience_obs_count: 30
---

# Digital VAX/OpenVMS

> MicroVAX 3100-80 cited as best TPC-A price-performance leader March 1992; VAX 6000-640 SMP achieved 200+ TPS-A.


## Summary

Digital VAX/OpenVMS is a platform technology developed by Digital Equipment Corporation, with a lifecycle spanning from 1977 to the present, currently classified as legacy [Technology: Digital VAX/OpenVMS (digital-vax); Category: platform; Vendor: Digital Equipment Corporation; Era: 1977-present; Lifecycle now: legacy]. In 1987, DEC’s Senior Vice President Jack Smith described the integrated "DECtp" offering—bundling VAX, ACMS, Rdb, and DECnet—as the company's most important announcement since the introduction of the VAX ([[study-dec-resume-performance-review-3-1f133b|OBS-012]]). This positioning was supported by a marketing role focused on performance and competition for distributed commercial systems ([[study-dec-resume-performance-review-3-1f133b|OBS-009]]).

The platform gained attention in the late 1980s for its transaction processing capabilities, with observers noting that DEC transaction processing would drive demand for larger computers as workloads scaled ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-012]]). In 1988, Rick Case of DEC stated that the VAX 8830 nearly matched the throughput of the IBM 3090 Model 200E at approximately one-fifth of the cost ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-016]]). Logan identified a two-to-three-year window of opportunity for DEC to convert IBM transaction processing customers before the Systems Application Architecture matured ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-040]]). Performance benchmarks from this period included 49 TPS on a VAX 6240 running VMS with Oracle ([[study-debit-credit-ibm-dec-1988-2-2fc147|OBS-012]]).

By the early 1990s, DEC pursued an aggressive pricing strategy aimed at improving transaction processing price-performance, which helped rationalize VAX pricing ([[study-tpcbench92-139998|OBS-010]]). Between October 1990 and March 1992, the price-performance of the VAX 4000-300 improved by 50%, dropping from $31.90 per TPS-A to $10.71 per TPS-A ([[study-tpcbench92-139998|OBS-009]]). Specific benchmarks from March 1992 showed the MicroVAX 3100-80 at $7.69 per TPS-A ([[study-1992-tpc-benchmarks-vp-ed0e0d|OBS-007]]) and the VAX 6000-640 SMP achieving over 200 TPS-A ([[study-1992-tpc-benchmarks-vp-ed0e0d|OBS-009]]). This represented a significant improvement over earlier competitors; for instance, an HP system in January 1990 offered 38.2 TPS at $36.50 per TPS-A, whereas a DEC system in March 1992 offered 27.9 TPS at $7.69 per TPS-A ([[study-tpcbench92-139998|OBS-006]]) ([[study-tpcbench92-139998|OBS-007]]). Overall, VAX TPC-A price-performance improved by three times since August 1990, with a 50% increase in throughput ([[study-1992-tpc-benchmarks-vp-ed0e0d|OBS-011]]).

Despite these performance gains, the platform experienced significant financial decline in the mid-1990s. In 1994, Digital VAX revenue declined by 35% to 50% per annum ([[study-ibm-rs6000-midran~1-88f049|OBS-012]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- 50% throughput increase; 3x price-performance improvement `[ps=4]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Rick Case (DEC): VAX 8830 nearly matches IBM 3090 Model 200E TP throughput at ~1/5 the cost `[ps=3]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Aggressive pricing to TPC p/p; cost per TPS stable as performance rises; rationalizes VAX pricing; VAX 6640 actually lower cost than 6410 `[ps=3]` — [[study-tpcbench92-139998]]
- Smith (Payne-Webber): 'DEC TP will drive demand for bigger computers' as VAX TP workloads scale `[ps=2]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Logan: DEC has a 2-3 year window to convert IBM TP customers before SAA matures `[ps=2]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- 7.69 `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- 10.71 `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- 200+ `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- 27 `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Disk -24%; memory -25%; 32MB less memory required; 25% service discount `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Within 20% from MicroVAX 3100 entry-level to VAX 6000-640 `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Still-to-be-announced as of March 1992 `[ps=0]` — [[study-1992-tpc-benchmarks-vp-ed0e0d]]
- Rick Case closes with VAX/ACMS/Rdb/DECnet bundling as 'DECtp' integrated story `[ps=0]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- 35% to 50% decline `[ps=0]` — [[study-ibm-rs6000-midran~1-88f049]]
- 38.2 TPS at $36.50/TPS-A; $1.39M system `[ps=0]` — [[study-tpcbench92-139998]]
- 27.9 TPS at $7.69/TPS-A; $214K system (27 months after HP Jan-1990 result) `[ps=0]` — [[study-tpcbench92-139998]]
- $31.90/TPS-A in October 1990 to $10.71/TPS-A in March 1992; 50% improvement in 18 months `[ps=0]` — [[study-tpcbench92-139998]]
-  `[ps=-1]` — [[study-bbn1989-1e6838]]
-  `[ps=-1]` — [[study-dectp92-0ca51c]]
-  `[ps=-1]` — [[study-dectp92-0ca51c]]
