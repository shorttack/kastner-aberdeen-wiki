---
title: "IBM SNA (Systems Network Architecture)"
slug: "ibm-sna"
page_type: "technology"
tags: ["type/technology", "category/protocol", "era/1974-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "ibm-sna"
category: "protocol"
vendor: "IBM"
era: "1974-present"
lifecycle_at_study: "declining"
lifecycle_current: "legacy-end-of-life"
occurrence_count: 12
prescience_max: 5.0
prescience_mean: 3.57
prescience_obs_count: 10
---

# IBM SNA (Systems Network Architecture)

> IBM's proprietary network architecture; characterized by DEC as 'closed, complex, IBM-controlled, hierarchical' and not meeting real enterprise networking needs
>
> [merged from sna] IBM network architecture; generated the 'SNA Tax' discovered during Westwood benchmark — over an hour of clock time just to establish 10,000 terminal sessions.


## Summary

IBM Systems Network Architecture (SNA) is a mainframe-centric protocol that was criticized in 1988 for its hierarchical structure, which was deemed ill-suited for distributed transaction processing ([[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc|OBS-027]]). This architecture imposed significant hidden overhead costs on enterprise customers, a phenomenon identified as the "SNA Tax" ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-014]]). In a specific 100 TPS scenario, this overhead required 10,000 CPU-seconds of session management, consuming over an hour of clock time on a 4-processor 3090-400 system before the first transaction could be processed ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-077]]). This discovery of hidden costs, described as costing enterprises millions of dollars they could not see, was considered the core competitive intelligence finding of the Westwood blind benchmark ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-069]]).

The limitations of SNA were evident in specific industry segments as early as 1981, when a lack of SNA support was cited as limiting the applicability of Prime systems within many major banks ([[study-prime-industry-product-5-year-plan-1981-0a3546|OBS-016]]). By 1996, IBM maintained support for the technology through service agreements, such as a nationwide arrangement with Netlink to ensure quick response for SNA network customers, with Anixter serving as a global systems integrator partner ([[study-aberdeen-1996-frame-relay-access-devices|OBS-017]]).

By the year 2000, SNA had largely been displaced by TCP/IP across the enterprise ([[study-2026-kastner-ibm-longitudinal|OBS-105]]). Despite this widespread displacement, the technology was maintained as a legacy system within the finance sector ([[study-2026-kastner-ibm-longitudinal|OBS-105]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- IBM SNA largely displaced by TCP/IP across enterprise by 2000; legacy maintained in finance `[ps=5]` — [[study-2026-kastner-ibm-longitudinal]]
- 'Lack of SNA limits Prime's applicability within many major banks.' `[ps=5]` — [[study-prime-industry-product-5-year-plan-1981-0a3546]]
- The SNA Tax: hidden overhead in IBM's mainframe architecture costing enterprise customers millions of dollars they couldn't see. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- The SNA Tax was the hidden overhead buried in IBM's mainframe architecture 'costing enterprise customers millions of dollars they couldn’t see.' `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- SNA architecture criticized as hierarchical and mainframe-centric, ill-suited to distributed TP `[ps=3]` — [[study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc]]
- Discovery was described as 'devastating to IBM's narrative and priceless to ours' — the SNA Tax was the core competitive intelligence finding of the Westwood blind benchmark. `[ps=3]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- 100 TPS requires 10,000 terminals; 10,000 × 1 CPU-second = 10,000 CPU-seconds of session overhead; on 4-processor 3090-400 = over an hour of clock time before first transaction. `[ps=1]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- IBM and Netlink have nationwide service agreement enabling quick response for SNA network customers; Anixter as global SI partner `[ps=0]` — [[study-aberdeen-1996-frame-relay-access-devices]]
- More than one full 3090 CPU-second required to log in a single 3270 terminal via VTAM. `[ps=0]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
-  `[ps=-1]` — [[study-10ibmiss-f66945]]
