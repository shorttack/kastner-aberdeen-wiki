---
title: "DECtp (Digital Transaction Processing)"
slug: "dectp"
page_type: "technology"
tags: ["type/technology", "category/transaction-processing", "era/1980s-1990s"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "dectp"
category: "transaction-processing"
vendor: "Digital Equipment Corporation"
era: "1980s-1990s"
lifecycle_at_study: "strategic OLTP initiative"
lifecycle_current: "legacy-discontinued"
occurrence_count: 9
prescience_max: 5.0
prescience_mean: 3.04
prescience_obs_count: 49
---

# DECtp (Digital Transaction Processing)

> Umbrella brand for DEC's integrated TP hardware and software product suite; announced 1988; includes ACMS, DECintact, DECdtm, DECdta, Rdb/VMS, DECforms, VAXft; Kastner led marketing work for this announcement


## Summary

DECtp, or Digital Transaction Processing, was a major product initiative launched by Digital Equipment Corporation in 1987, described internally as the most important launch following the VAX ([[study-volume-1-appendix-career-timeline|OBS-084]]). The initiative was led by marketing executive Peter S. Kastner, who arrived at DEC eight months before the launch and became the chair of the DECtp Task Force ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-011]]). Kastner directed the marketing strategy from 1987 to 1988, aiming to position Digital as a leader in transaction processing with enterprise-wide networking and the VAXcluster family ([[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954|OBS-032]]). The launch was characterized by a significant investment in proving the system's capabilities, including a secret midnight benchmark against IBM’s largest mainframes that became a widely discussed competitive move ([[study-volume-1-about-the-author|OBS-034]]).

The marketing campaign heavily utilized benchmark evidence, specifically the Debit-Credit benchmark, to demonstrate performance advantages over competitors ([[study-2026-kastner-fault-tolerant-wars|OBS-008]]). At the Plaza Hotel launch in July 1988, DEC presented data showing that the VAX 8830 achieved up to 27 transactions per second, compared to 38 transactions per second for the IBM 3090/200E, while claiming half the cost of a comparable IBM system ([[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836|OBS-018]]). DEC also highlighted that mid-range IBM systems like the AS/400 and 9370 Model 90 had a limited performance range of four to seven transactions per second ([[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836|OBS-011]]). This benchmark discipline was intended to escape vendor specmanship and quantify the mainframe cost-performance advantage ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-087]]).

Technologically, DECtp involved the convergence of two monitors: ACMS and DECintact ([[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c|OBS-037]]). ACMS utilized a 4GL task definition language, whereas DECintact relied on 3GL library calls, creating a persistent difference in application programming interfaces ([[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c|OBS-008]]). However, the two systems shared an increasing set of common features, with external convergence fostered by internal code sharing, ensuring that investment in either monitor was protected ([[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c|OBS-037]]). DEC positioned itself as the only company capable of integrating transaction processing, office, decision support, and timesharing in a single environment without requiring software changes ([[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954|OBS-035]]).

Adoption efforts included the establishment of a TP University training program to create experts who could train others, alongside Application Centers for Technology demonstrations ([[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954|OBS-036]]). The campaign resulted in measurable improvements in sales into OLTP accounts following the presentation of benchmark results to the press and analysts ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-032]]). The initiative also contributed to the founding of the Transaction Processing Performance Council (TPC) ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-087]]). By 1991, the strategy remained focused on leadership in transaction processing, although the broader market context showed that older centralized TP systems were becoming less flexible as businesses expanded beyond geographic boundaries ([[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c|OBS-039]]).

Retrospective analysis from 2026 characterizes DECtp as a serious enterprise OLTP challenge rather than merely a minicomputer engineering story ([[study-2026-kastner-dec-longitudinal-22d177|OBS-029]]). While DEC correctly anticipated that OLTP would not remain confined to special-purpose machines and that benchmarks would matter, the company faced a platform war as platform economics shifted ([[study-2026-kastner-fault-tolerant-wars|OBS-009]]). Although DEC was a serious participant in OLTP benchmarks and architecture, enterprise database and application economics eventually consolidated around other vendors ([[study-2026-kastner-dec-longitudinal-22d177|OBS-053]]). In the 64-bit field, which was previously dominated by DEC with Sun as a newer entrant, the landscape continued to evolve ([[study-2026-kastner-dec-longitudinal-22d177|OBS-045]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Partially verified: DEC was a serious OLTP benchmark and architecture participant, but enterprise database/application economics consolidated around other vendors. `[ps=5]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- DECtp was right that OLTP wouldn't stay confined to special-purpose machines and that benchmarks would matter, but DEC fought a platform war just as platform economics shifted beneath it. `[ps=5]` — [[study-2026-kastner-fault-tolerant-wars]]
- DEC's OLTP/TPC material shows a serious enterprise transaction-processing challenge rather than a purely engineering-centered minicomputer story. `[ps=4]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- Many older TP systems centralized and tied to particular vendor; as expansion continues beyond geographic boundaries, centralized single-vendor TP systems less able to offer needed flexibility `[ps=3.5]` — [[study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c]]
- 64-bit field previously dominated by DEC with Sun as newer entrant `[ps=3]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- Kastner recalls the Plaza Hotel launch, July 1988, was built around Debit-Credit benchmark evidence, because benchmark discipline was the only way to escape vendor specmanship. `[ps=3]` — [[study-2026-kastner-fault-tolerant-wars]]
- Digital is a leader in transaction processing with enterprise-wide networking and VAXcluster family; DECtp announced as major product initiative `[ps=3]` — [[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954]]
- Only company that can integrate TP, office, decision support and timesharing in a single environment; widest range of systems without software changes `[ps=3]` — [[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954]]
- DECtp was described internally as 'most important launch after VAX', reflecting significance of OLTP positioning. `[ps=3]` — [[study-volume-1-appendix-career-timeline]]
- DECtp campaign was a success: sales into OLTP accounts improved; TPC was founded; mainframe cost-performance advantage was documented, quantified, and published. `[ps=3]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- "VAX 8830 for 1.8 million." Hughes: "price performance at half the cost of a comparable IBM system." `[ps=2]` — [[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836]]
- Kastner led the DECtp launch at DEC; described as 'most important launch after VAX'. `[ps=2]` — [[study-volume-1-appendix-career-timeline]]
- DEC's senior marketing executive Jack Smith later told peers: 'DECtp was our most important launch after VAX.' `[ps=2]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- "IBM mid-range relational systems such as the IBM AS400 and 9370 Model 90 ... have a limited performance range of four to seven transactions per second." `[ps=1]` — [[study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836]]
- enterprise_transaction_processing_challenger `[ps=0]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- 406 `[ps=0]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- historical `[ps=0]` — [[study-2026-kastner-dec-longitudinal-22d177]]
- Kastner led the DECtp marketing strategy: costly and tedious to execute, spending months and hundreds of thousands of dollars proving IBM mainframe OLTP inferiority using IBM's own systems engineers. `[ps=0]` — [[study-2026-kastner-fault-tolerant-wars]]
- TP University training program underway; training people to be real experts who can train other experts; Application Centers for Technology demos `[ps=0]` — [[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954]]
- Peter S. Kastner was DEC Marketing executive who led the work behind the DECtp announcement presented in this document by Bob Glorioso `[ps=0]` — [[study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954]]
