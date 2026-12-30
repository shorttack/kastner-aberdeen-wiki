---
title: "Who Cares If The Computer Breaks?"
slug: "study-ft-mitfor-1-a56a9d"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "ft-mitfor~1-a56a9d"
author: "Peter S. Kastner"
date: "1995-10-01"
pub_year: 1995
type: "white-paper"
subject_domain: "fault-tolerance, high-availability"
methodology: "industry-analysis, expert-opinion"
source_file: "FT MITFOR~1.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.9
prescience_obs_count: 24
---

# Who Cares If The Computer Breaks?


## Overall prescience

- **Overall verdict:** medium, average 3.90 of 5 on 10 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=4.04 over 24 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.29 over 24 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> A presentation delivered at the MIT Forum in October 1995 examining why computer failures are increasingly catastrophic as society's dependence on computing grows. Kastner surveys the causes of hardware, software, and network failure, then presents a spectrum of high-availability and fault-tolerance strategies ranging from RAID to fully redundant failover architectures. The talk concludes that future availability gains will depend on system software enabling application failover without prohibitive development costs.


_Published 1995, author **Peter S. Kastner**, type **white-paper**._


## Summary

The 1995 white paper by Peter S. Kastner examines the escalating severity of computer failures as society’s reliance on computing shifts from batch bookkeeping to real-time, money-making operations [OBS-002]. With 45% of U.S. workers using PCs, the study highlights that while individual hardware reliability improves, overall system reliability declines due to increasing component complexity [OBS-003]. Software failures are attributed to complexity exceeding human capacity, poor design, and repeated rework, while network availability remains a critical inhibitor to the growth of distributed computing [OBS-004] [OBS-005].

Kastner outlines a spectrum of high-availability strategies, noting that 99.9% uptime is merely a floor for modern business [OBS-006]. The study details specific downtime metrics, ranging from 5,259.6 minutes annually at 99.0% uptime down to 0.5 minutes at 99.9999% uptime [OBS-007–OBS-011]. Hardware approaches include RAID storage to minimize downtime [OBS-012], while architectural examples include Stratus’s self-checking failover [OBS-014], Tandem’s N+1 failover [OBS-015], and DEC’s shared-disk failover [OBS-016]. Classic primary/secondary heartbeat architectures are also described, where a secondary system monitors and restarts upon failure [OBS-013].

The study forecasts that future availability gains will depend on system software enabling application failover without prohibitive development costs or dramatic increases in complexity [OBS-018]. It identifies specific market opportunities in systems management tools down to the application-object level [OBS-022], self-repairing networks [OBS-021], and disaster backup services for client-server applications [OBS-023]. The material confirms that systems management and monitoring evolved into a multi-billion-dollar market involving companies like Tivoli, BMC, CA, Datadog, Splunk, and Dynatrace [OBS-019]. Additionally, disaster recovery for distributed systems became standard practice, with cloud DR services now mainstream [OBS-024].

Despite the critical need for high availability, buyers exhibit a contradiction by demanding the highest availability levels while remaining unwilling to pay significantly more than commodity prices [OBS-020]. The study concludes that RDBMS and OLTP software play a vital role in ensuring data recoverability within these high-availability frameworks [OBS-017].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-021] Self-repairing networks identified as an emerging opportunity `[ps=5]`
- [OBS-022] Systems management tools down to application-object level represent opportunity `[ps=5]`
- [OBS-023] Disaster backup services for client-server applications identified as new business opportunity `[ps=5]`
- [OBS-006] 99.9% uptime is a floor not the ceiling in today's business world `[ps=4]`
- [OBS-017] RDBMS and OLTP software ensures data recoverability `[ps=4]`
- [OBS-018] Most future availability improvements will depend on system software enabling application failover without dramatic cost/complexity increase `[ps=4]`
- [OBS-003] Unit reliability improves; system reliability declines due to more components `[ps=3]`
- [OBS-004] Software fails due to complexity exceeding human capacity, poor design/testing, repeated rework `[ps=3]`
- [OBS-005] Network availability is a key inhibitor to growth of distributed computing `[ps=3]`
- [OBS-020] Buyers want highest availability but unwilling to pay much more than commodity prices `[ps=3]`
- [OBS-001] 45% of U.S. workers now using PCs `[ps=0]`
- [OBS-007] 5,259.6 minutes per year `[ps=0]`
- [OBS-008] 526.0 minutes per year `[ps=0]`
- [OBS-009] 52.6 minutes per year `[ps=0]`
- [OBS-010] 5.3 minutes per year `[ps=0]`
- [OBS-011] 0.5 minutes per year `[ps=0]`
- [OBS-002] Commercial computers transitioned from book-keeping to money-making role; failures now catastrophic `[ps=-1]`
- [OBS-012] RAID disk storage is a recommended hardware approach to minimize downtime `[ps=-1]`
- [OBS-013] Primary/secondary heartbeat failover: primary saves key data, sends heartbeat; secondary monitors and restarts `[ps=-1]`
- [OBS-014] Stratus exemplifies hardware self-checking failover architecture `[ps=-1]`
- [OBS-015] Tandem exemplifies N+1 failover architecture `[ps=-1]`
- [OBS-016] Digital Equipment exemplifies shared disk failover architecture `[ps=-1]`
- [OBS-019] Confirmed — systems management/monitoring became multi-billion-dollar market (Tivoli, BMC, CA, now Datadog, Splunk, Dynatrace) `[ps=-1]`
- [OBS-024] Confirmed — disaster recovery for distributed systems became standard practice; cloud DR services now mainstream `[ps=-1]`
