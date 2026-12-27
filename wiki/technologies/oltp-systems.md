---
title: "OLTP (Online Transaction Processing)"
slug: "oltp-systems"
page_type: "technology"
tags: ["type/technology", "category/application", "era/1960s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "oltp-systems"
category: "application"
vendor: "Industry Standard"
era: "1960s-present"
lifecycle_at_study: "dominant"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'Online Transaction Processing (OLTP) systems are the backbone of transactional business applications. Modern OLTP runs on relational databases (Oracle, SQL Server, PostgreSQL) and cloud-native databases. Actively used and developed.', 'source': 'General knowledge'}"
occurrence_count: 12
prescience_max: 5.0
prescience_mean: 3.17
prescience_obs_count: 47
---

# OLTP (Online Transaction Processing)

> Read-write workload requiring high-performance tier; not a midline candidate. Bipolar response on read-only percentage.
>
> [merged from oltp-online-transaction-processing] Stratus's primary application target; foundational to financial services, telecom, retail


## Summary

Online Transaction Processing (OLTP) systems are characterized as the backbone of transactional business applications, specifically targeting distributed and networked environments where high availability is paramount ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-002]]). The technology is described as an industry standard that has remained active from the 1960s to the present, with modern implementations running on relational databases such as Oracle, SQL Server, and PostgreSQL, as well as cloud-native databases [notes].

The market for high-availability transaction processing experienced significant growth in the early 1980s. A forecast from September 1982 projected the market would expand from $6.4 billion in 1981 to $27 billion in 1986, representing a 4.2-fold increase over five years ([[study-stratus-corporate-overview-1982-11-a7e367|OBS-005]]). By 1988, the total transaction processing market was estimated at $21 billion per year, growing at twice the rate of the overall computer market ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-003]]).

Tandem was a dominant vendor in this space, generating approximately $1 billion in revenue annually in 1988 ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-011]]). The company retained a niche in fault-tolerant transaction processing, while competitors like Digital Equipment Corporation (DEC) positioned themselves in the middle ground between IBM’s scale and Tandem’s availability ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-034]]). Stratus was cited as a second source for fault-tolerant transaction processing, though it operated in a smaller market segment behind Tandem ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-035]]).

Adoption and scope evolved over time, with observations from 1998 noting a broadening of high-availability application scope beyond Unix-based OLTP systems ([[study-1998-hp-high-availability-and-metadata-7d1276|OBS-018]]). Operational definitions for OLTP metrics, such as closed transactions, were established to include events like shipped orders that occur after transaction closure ([[study-mid-line-storage-white-paper-06-13-03-3-7a2c62|OBS-024]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Tandem TP revenue ~$1B/year (Rick Case, DEC, comparing to DEC) `[ps=5]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- OLTP applications in distributed/networked environments where high availability is paramount `[ps=5]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- broaden-beyond-unix-oltp `[ps=4]` — [[study-1998-hp-high-availability-and-metadata-7d1276]]
- Kastner: TP market $21 billion/year, growing at more than twice the rate of the overall computer market `[ps=4]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Kastner: Tandem retains fault-tolerant TP niche; DEC plays middle ground between IBM scale and Tandem availability `[ps=4]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Stratus cited as the other fault-tolerant TP option behind Tandem; smaller market `[ps=4]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Kastner presents three-axis TP buyer framework: throughput, availability, cost-per-transaction `[ps=4]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- High-availability TP market forecast: $6.4B (1981) → $27B (1986) — 4.2x in 5 years `[ps=4]` — [[study-stratus-corporate-overview-1982-11-a7e367]]
- Kastner: DEC has less than 5% of the TP market; 'everyone projects' it will more than triple its size in TP in the next several years `[ps=1]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Kastner, as a Digital marketing executive: 'everyone projects' Digital will more than triple its size in transaction processing in the next several years `[ps=1]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Logan (Aberdeen), as quoted by Kastner: 'Digital may well become the vendor of choice for TP in the 1990s' `[ps=1]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- DEC becomes the preferred TP vendor in the 1990s (Aberdeen Group / Logan, 1988) `[ps=1]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- [DEFERRED] `[ps=0]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- [DEFERRED] `[ps=0]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Rick Case (DEC): DEC TP revenue ~$1B/year, equal to Tandem's TP revenue `[ps=0]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Eligible after transaction closure (shipped orders etc.) `[ps=0]` — [[study-mid-line-storage-white-paper-06-13-03-3-7a2c62]]
-  `[ps=-1]` — [[study-bbn1989-1e6838]]
-  `[ps=-1]` — [[study-bbn1989-1e6838]]
-  `[ps=-1]` — [[study-bbn1989-1e6838]]
-  `[ps=-1]` — [[study-bbn1989-1e6838]]
