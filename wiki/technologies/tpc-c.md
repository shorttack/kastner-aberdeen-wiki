---
title: "TPC-C OLTP benchmark"
slug: "tpc-c"
page_type: "technology"
tags: ["type/technology", "category/benchmark", "era/1992-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "tpc-c"
category: "benchmark"
vendor: "Transaction Processing Performance Council"
era: "1992-present"
lifecycle_at_study: "dominant"
lifecycle_current: "TPC-C benchmark still used for OLTP performance measurement"
occurrence_count: 36
prescience_max: 5.0
prescience_mean: 3.97
prescience_obs_count: 37
---

# TPC-C OLTP benchmark

> Complex multi-table order-entry workload benchmark; became the definitive OLTP server benchmark through the 1990s and 2000s; results published quarterly in trade press.
>
> [merged from tech-rs6-006] S70 delivered estimated 18,000 TPM on TPC benchmarks; TPC benchmarks remain standard for OLTP performance measurement.
>
> [merged from tpc-c-benchmark] OLTP transaction processing benchmark; referenced for Informix (many TPC-Cs) and Microsoft SQL Server 7 (>13000 TPC-C).
>
> [merged from TECH-SGI-003] Industry-standard OLTP benchmark measuring transactions per minute (tpmC)
>
> [merged from tpcc-benchmark] OLTP benchmark; tpmC (transactions per minute C); used to segment server market by performance tier
>
> [merged from tpm-c] Performance rating used throughout (400-375,000 TPM-C)


## Summary

The TPC-C benchmark, developed by the Transaction Processing Performance Council, is an OLTP performance measurement standard that was announced in 1992 but had not yet been published at that time ([[study-tpcbench92-139998|OBS-021]]). It was predicted to become very important and closely watched ([[study-1992-tpc-benchmarks-vp-745fa1|OBS-030]]). By the 1990s and into the 2000s, TPC-C had become the definitive OLTP server benchmark, with results published quarterly in the trade press and tracked like stock prices ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-040]]). The benchmark operates at a database scale of 1.3TB ([[study-tandem-himalayan-airport-commercial-tpc-c-0b1c60|OBS-004]]).

Adoption of the benchmark was driven by its role in competitive market shifts. DEC, which helped create the industry standard for objective benchmarks to displace mainframes, was itself displaced by x86 vendors who used TPC benchmarks against proprietary minicomputers ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-055]]). Compaq and other x86 server vendors utilized these benchmarks, created with DEC's leadership, to displace DEC VAX and other proprietary architectures, mirroring the methodology DEC had used against IBM ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-074]]). In the mid-1990s, Informix-OnLine was frequently the highest-performing midrange-server database on TPC-C benchmarks ([[study-inforx95-3-9a45fe|OBS-017]]).

The benchmark served as a critical metric for comparing system tiers and vendors. Workgroup servers were defined as having less than 2,500 tpmC for file activities, while departmental or mid-range servers, including HP 9000, DEC AlphaServer, IBM RS/6000, AS/400, and Sun Ultra, ranged from 2,500 to 15,000 tpmC ([[study-aberdeen-1996-debunking-ntsmp-scalability-myth|OBS-011]]) ([[study-aberdeen-1996-debunking-ntsmp-scalability-myth|OBS-012]]). Specific performance records included Digital Alpha systems ranging from 10,000 to 12,000 tpmC, with a Digital-Oracle record of 11,456 tpmC ([[study-aberdeen-1995-limd-technology|OBS-011]]) ([[study-aberdeen-1995-limd-technology|OBS-012]]) ([[study-aberdeen-1995-limd-technology|OBS-018]]). A general world record with Oracle exceeded 11,000 tpmC, and a score of 1,300 tpmC-per-GB was noted ([[study-aberdeen-1995-limd-technology|OBS-009]]) ([[study-aberdeen-1996-risc-unix-market|OBS-034]]). SGI cited a "barnburner" TPC-C result as proof of commercial-scale performance, and an estimated 18,000 TPM was used as a competitive benchmark for the S70 ([[study-silicon-graphics-origin-servers-a-high-duct-with-p-447a86|OBS-009]]) ([[study-1997-ibm-ships-first-64-bit-rs-6000-serv-961e2c|OBS-014]]).

The credibility of TPC-C was attributed to its rigorous engineering standards. The specifications were set by a committee of engineers from Dell, HP, IBM, Sun, Oracle, and Microsoft, who competed competitively to establish the rules ([[study-open-tpc-database-benchmarks-9-058487|OBS-004]]). This process, combined with independent audits and peer review, established TPC benchmarks as the gold standard of commercial benchmarks, providing business IT seekers with confidence against misleading numbers ([[study-open-tpc-database-benchmarks-9-058487|OBS-001]]) ([[study-open-tpc-database-benchmarks-9-058487|OBS-005]]). The auditing practice evolved with TPC-C, requiring certified auditors with formal examinations under authorized firms, which was described as a productive and remunerative sideline ([[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988|OBS-049]]).

Market dynamics influenced by TPC-C included the rise of Wintel systems. In 1997, Wintel systems with SQL Server achieved 35-50% of Unix absolute throughput at one-quarter to one-tenth the cost ([[study-sap-r-3-on-wintel-servers-712986|OBS-008]]). By 1996, many IS managers claimed that NT systems with tpmC scores above 6,750 rivaled the computing power of existing mainframe systems ([[study-aberdeen-1996-debunking-ntsmp-scalability-myth|OBS-024]]). The benchmark remained in use for high-end server performance breakthroughs, such as those associated with SAP in summer 2002 ([[study-2002-performance-breakthroughs-the-benchmarking-fanatic-6d41fa|OBS-001]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Will become very important and closely watched `[ps=5]` — [[study-1992-tpc-benchmarks-vp-745fa1]]
- Aberdeen judges TPC-C the best available standardized commercial benchmark for most user-OLTP environments. `[ps=5]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- Aberdeen recommends TPC-C results replace TPC-A and TPC-B as the commercial benchmark of choice for buyer evaluations. `[ps=5]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- Aberdeen recommends that buyers examine potential suppliers' full-disclosure reports and compare tested configurations and topologies with planned applications. `[ps=5]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- Aberdeen recommends that new IS Requests for Proposals require bidders to supply TPC-C benchmark results. `[ps=5]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- Aberdeen recommends that buyers in large or important acquisitions may use an independent TPC-C auditor to verify supplier claims or compare proposed and tested environments. `[ps=5]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- TPC-C became the definitive OLTP server benchmark through the 1990s and into the 2000s; results published in trade press quarterly and tracked like stock prices in the server market. `[ps=5]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- Aberdeen recommends obtaining the latest TPC summary results before making comparisons. `[ps=4.5]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- Informix-OnLine frequently highest performing midrange-server database on TPC-C benchmarks `[ps=4]` — [[study-inforx95-3-9a45fe]]
- The secret to the success of TPC benchmarks is that the specifications are set by a committee of benchmark-jaded engineers from Dell, HP, IBM, Sun, Oracle, and Microsoft. These men and women fight competitively every day — and lots of nights. `[ps=4]` — [[study-open-tpc-database-benchmarks-9-058487]]
- DEC, which showed the industry how to use objective benchmarks to displace the mainframe, was itself displaced by x86 vendors using those same TPC benchmarks against proprietary minicomputers. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- Compaq and other x86 server vendors used TPC benchmarks (created with DEC's leadership) to displace DEC VAX and other proprietary minicomputer architectures — same methodology DEC used against IBM mainframe. `[ps=4]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- Aberdeen judged that available commercial benchmarks did not measure mixed fat-client/integrated-server workloads, leaving server buyers without a relevant standardized comparison. `[ps=3]` — [[study-client-server-benchmarks-ibm-sets-the-st-9a5a38]]
- The combination of detailed benchmark standards, an independent audit, and in-the-sunlight peer review makes the TPC benchmarks the gold standard of commercial benchmarks. `[ps=3]` — [[study-open-tpc-database-benchmarks-9-058487]]
- Auditing practice ended with TPC-C, when council began requiring certified auditors with formal examinations under authorized firms. Described as 'a productive and pleasantly remunerative sideline.' `[ps=3]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- TPC-C era required 'certified' auditors with formal examinations operating under authorized firms; ended informal benchmark auditing practice. `[ps=3]` — [[study-volume-1-ch06-dec-mainframes-last-stand-1987-1988]]
- Aberdeen judges TPC-C the best-yet benchmark technology for predicting real-world application performance in most real-world IS production environments. `[ps=2]` — [[study-commercial-benchmarks-1993-as-easy-as-tp-0b7f36]]
- The TPC is a place where business IT seekers can go with greater confidence for numbers without fear of stacked configuration decks and misleading numbers. `[ps=2]` — [[study-open-tpc-database-benchmarks-9-058487]]
- TPC benchmarks used to demonstrate S70 performance; estimated 18000 TPM competitive benchmark `[ps=0]` — [[study-1997-ibm-ships-first-64-bit-rs-6000-serv-961e2c]]
- high-end server performance breakthrough `[ps=0]` — [[study-2002-performance-breakthroughs-the-benchmarking-fanatic-6d41fa]]
