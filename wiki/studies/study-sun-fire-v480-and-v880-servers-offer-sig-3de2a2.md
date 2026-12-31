---
title: "Sun Fire V480 and V880 Servers Offer Significant Cost Savings over IBM p630 and p650 Servers"
slug: "study-sun-fire-v480-and-v880-servers-offer-sig-3de2a2"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "sun-fire-v480-and-v880-servers-offer-sig-3de2a2"
author: "Aberdeen Group"
date: "2003-05-01"
pub_year: 2003
type: "white-paper"
subject_domain: "server-cost-comparison"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/20031004165053/http://www.sun.com:80/servers/entry/docs/aberdeen_ibm_wp.pdf"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 4.5
prescience_mean: 3.25
prescience_obs_count: 8
---

# Sun Fire V480 and V880 Servers Offer Significant Cost Savings over IBM p630 and p650 Servers


## Overall prescience

- **Overall verdict:** medium, average 3.25 of 5 on 4 scored claims, scored against searched sources

> This white paper compares Sun Fire V480 and V880 servers with IBM p630, p650, and x440 servers, focusing on purchase and upgrade costs, standard features, software, compatibility, and logical partitioning. It argues that Sun servers offer advantages in cost and complexity, and discloses that Sun underwrote the research.


_Published 2003, author **Aberdeen Group**, type **white-paper**._


## Summary

The Aberdeen Group study examined the cost and feature differences between Sun Fire V480 and V880 servers and IBM p630, p650, and x440 servers [Abstract]. The analysis focused on purchase and upgrade costs, standard features, software compatibility, and logical partitioning capabilities [Abstract]. The research concluded that Sun servers provided advantages in both cost and complexity compared to the IBM alternatives [Abstract].

Key findings indicated that IBM base configurations generally offered less capability than Sun Fire V480 and V880 base configurations [OBS-011]. When IBM systems were upgraded to match Sun’s capabilities, they were typically thousands of dollars more expensive [OBS-012]. For instance, a two-way Sun Fire V880 configuration cost $36,995, whereas the comparable IBM p650 setup totaled $39,403 [OBS-013]. Similarly, an eight-way V880 cost $99,995, while the comparable p650 total was $113,077 [OBS-014].

The study highlighted significant trade-offs regarding logical partitioning (LPAR) on IBM systems. Aberdeen advised that users considering an eight-way p650 with LPARs for consolidation should account for significant configuration costs and a performance drop [OBS-022]. Specifically, a p650 with two LPARs lost up to 5% of its processing power [OBS-020]. The hardware costs for such a configuration were substantial, with examples ranging from $127,489 to $165,540 depending on disk choices, adding at least $16,591 in hardware costs [OBS-018], [OBS-019]. Consequently, Aberdeen judged the p630 to be an unsuitable candidate for LPAR configurations due to its four-processor limit and high hardware costs relative to benefits [OBS-021].

Regarding software and compatibility, Aberdeen judged Sun to have the best binary-compatibility story among large systems vendors [OBS-001]. Sun offered scalability from one to 106 processors using the same software, which was described as a significant capability [OBS-003]. In contrast, IBM had designated only about 3% of its 300 middleware products for porting to Linux for pSeries by the first half of 2003 [OBS-005]. At the time, only a few ISV applications had been ported to Linux for pSeries, and most were infrastructure applications from small companies [OBS-007].

The material includes specific forecasts regarding software availability and features. It was stated that DB2 should be available for deployment on Linux for pSeries in 2003 [OBS-006]. Additionally, the study noted that only statically configured partitions were expected to be available for Linux for the foreseeable future, as no Linux distributions supported dynamic partitioning at the time [OBS-015].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Aberdeen judges that Sun has the best binary-compatibility story among large systems vendors. `[ps=4.5]`
- [OBS-006] DB2 was in beta on SuSE Linux Enterprise Server 8 for pSeries and should be available for deployment on Linux for pSeries in 2003. `[ps=4.5]`
- [OBS-022] Aberdeen advises users considering an eight-way p650 with LPARs for consolidation to consider the significant configuration cost and performance drop. `[ps=3]`
- [OBS-015] Only statically configured partitions were expected to be available for Linux for the foreseeable future because no Linux distributions supported dynamic partitioning. `[ps=1]`
- [OBS-011] Aberdeen judges that IBM base configurations generally provide less capability than Sun Fire V480 and V880 base configurations. `[ps=0]`
- [OBS-012] Aberdeen reports that when IBM base configurations are upgraded to match Sun Fire capabilities, they are generally thousands of dollars more expensive. `[ps=0]`
- [OBS-021] Aberdeen judges that the p630 is not a serious candidate for LPAR configurations because it has only four processors and the LPAR hardware cost outweighs most benefits. `[ps=0]`
- [OBS-025] Aberdeen says the p630 and p650 cost thousands of dollars more when their feature sets are made comparable to standard Sun Fire V480 and V880 configurations. `[ps=0]`
- [OBS-002] Sun says Solaris-based servers support applications from previous and future UltraSPARC processor-based servers.
- [OBS-003] Sun offers systems ranging from one to 106 processors using the same software, which Aberdeen calls a significant scalability capability.
- [OBS-004] More than 6,000 ISV applications are certified for Solaris 8, and more than 12,000 applications run on Solaris.
- [OBS-005] IBM had designated about 3% of its 300 middleware products for porting to Linux for pSeries by the first half of 2003.
- [OBS-007] Only a few ISV applications had been ported to Linux for pSeries, and almost all were infrastructure applications from small companies.
- [OBS-008] Project Orion was planned to integrate Sun system software and middleware into Solaris, Solaris/x86, and Linux, with a single software distribution and uniform pricing model.
- [OBS-009] Sun says N1 is designed for heterogeneous environments and reduces data-center system-administration complexity and cost.
- [OBS-010] Sun was conducting three pilot N1 projects in companies with heterogeneous system components.
- [OBS-013] The listed two-way Sun Fire V880 configuration cost $36,995, while the IBM p650 base price plus listed upgrades totaled $39,403.
- [OBS-014] Buying an eight-way V880 outright cost $99,995; the stated comparable p650 total was $113,077.
- [OBS-016] The p630 can run Linux and AIX 5.2 at the same time, with Linux installed and run independently of AIX.
- [OBS-017] IBM LPAR I/O assignments generally operate at the individual PCI slot or adapter level, rather than allocating devices beyond an adapter individually.
- [OBS-018] Aberdeen’s example estimates that a two-LPAR p650 adds at least $16,591 in hardware costs with two 10K Ultra SCSI disk drives.
- [OBS-019] Aberdeen’s two-LPAR p650 example lists prices of $127,489 with Ultra SCSI disks, $143,825 with IBM 2104 disks, and $165,540 with IBM 7133 disks.
- [OBS-020] Aberdeen reports that a p650 with two LPARs loses up to 5% of its processing power due to LPAR use.
- [OBS-023] Sun buyers receive an integrated Solaris software stack with the server purchase, while some IBM and Microsoft middleware requires extra payment.
- [OBS-024] IBM’s WebSphere Application Server was listed at $8,000 per processor, or $12,000 per processor for network deployment.
