---
title: "IBM AS/400 Java Strategy: Three Keys to the Future"
slug: "study-ibm-as-400-java-strategy-three-keys-to-t-9064ef"
page_type: "study"
tags: ["type/study", "collection/white-paper"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "ibm-as-400-java-strategy-three-keys-to-t-9064ef"
author: "Wayne T. Kernochan"
date: "1999-06-01"
pub_year: 1999
type: "white-paper"
subject_domain: "java-e-business"
methodology: "industry-analysis, quote-checked-extraction"
source_file: "https://web.archive.org/web/20010210233728/http://www.as400.ibm.com:80/conslt/aberdeen3.htm"
license: "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
importance: "medium"
relevance: "high"
study_prescience_enum: "high"
prescience_3y_enum: ""
prescience_5y_enum: ""
prescience_max: 5.0
prescience_mean: 4.27
prescience_obs_count: 16
---

# IBM AS/400 Java Strategy: Three Keys to the Future


## Overall prescience

- **Overall verdict:** high, average 4.27 of 5 on 15 scored claims, scored against searched sources

> This white paper assesses IBM’s AS/400 Java benchmarks, Java implementation, and integrated server solution for e-business development and deployment. It describes the capabilities and limitations of jBOB and pBOB, reviews AS/400 Java features and performance claims, and argues that IBM’s combination of benchmark, implementation, and platform addresses scalability, robustness, and flexibility needs.


_Published 1999, author **Wayne T. Kernochan**, type **white-paper**._


## Summary

The study assesses IBM’s AS/400 Java benchmarks, implementation, and integrated server solution for e-business development and deployment [Abstract]. It specifically examines the capabilities and limitations of the jBOB and pBOB benchmarks, as well as the performance claims and features of the AS/400 Java environment [Abstract]. The analysis argues that IBM’s combination of benchmark, implementation, and platform addresses the critical needs for scalability, robustness, and flexibility in e-business applications [Abstract].

Aberdeen Group judges that existing benchmarks do not adequately model the demands users encounter when implementing e-business [OBS-001]. However, it finds that IBM’s jBOB and pBOB are effectively supplier-neutral when carefully applied, allowing for the comparison of Java-based e-business solutions from different suppliers [OBS-004]. The study notes that jBOB and pBOB measure server-side Java scalability characteristics, including thread and synchronization performance, with pBOB using a smaller database that fits in main memory while jBOB has no database-size limit [OBS-002], [OBS-003]. Aberdeen reports that jBOB testing showed V4R3 delivered approximately 40% better average performance than V4R2, and V4R4 delivered 29% better performance than V4R3 [OBS-015].

The report highlights that IBM’s static compilation approach can yield significant performance gains for complex, large-scale e-business applications when effectively used [OBS-013]. Aberdeen judges the AS/400 an especially strong candidate for building Java e-business applications and linking them with run-the-business applications [OBS-021]. The study characterizes IBM’s server-side Java benchmark, implementation, and solutions as taking a leadership role in meeting e-business development and implementation needs [OBS-029]. It advises developers to use an integrated development and implementation solution combining strong Java with a scalable, robust, and flexible platform to address user concerns [OBS-027].

The document forecasts that copper interconnects will provide higher performance with lower power and arrive in one to two years [OBS-020]. It also forecasts that Silicon on Insulator technology will allow up to 35% more performance and arrive in 2-3 years [OBS-019]. Additionally, Aberdeen anticipates that IBM will seek an industry-neutral standards body to oversee the benchmark in one to two years [OBS-005]. The study judges that Java can take five years to reach its full potential, noting that at the time, Java was only three to four years into that process [OBS-008].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] Aberdeen judges that existing benchmarks do not adequately model the demands users encounter when implementing e-business. `[ps=5]`
- [OBS-013] Aberdeen judges that IBM's static compilation approach can yield significant performance gains for complex, large-scale e-business applications when effectively used. `[ps=5]`
- [OBS-017] Aberdeen says users need hardware and an operating system that are scalable, highly available, and support Java effectively to get the most from Java applications. `[ps=5]`
- [OBS-021] Aberdeen judges the AS/400 an especially strong candidate for building Java e-business applications and linking them with run-the-business applications. `[ps=5]`
- [OBS-025] Aberdeen advises developers to use an effective, supplier-neutral method for judging and measuring competing Java-development solutions for scalability. `[ps=5]`
- [OBS-026] Aberdeen advises developers to choose a Java implementation that addresses users' scalability, robustness, and flexibility concerns. `[ps=5]`
- [OBS-027] Aberdeen advises developers to use an integrated development and implementation solution combining strong Java with a scalable, robust, and flexible platform. `[ps=5]`
- [OBS-004] Aberdeen judges jBOB and pBOB effectively supplier-neutral when carefully applied, allowing comparison of Java-based e-business solutions from different suppliers. `[ps=4.5]`
- [OBS-005] Aberdeen anticipates that IBM will seek an industry-neutral standards body to oversee the benchmark in one to two years. `[ps=4]`
- [OBS-028] Aberdeen says these keys can allow users to create Java-based e-business applications with unprecedented scalability, robustness, and flexibility. `[ps=4]`
- [OBS-030] Aberdeen judges that IBM used its experience exceptionally effectively to add scalability to its Java implementation. `[ps=4]`
- [OBS-020] The document forecasts that copper interconnects will provide higher performance with lower power and arrive in one to two years. `[ps=3.5]`
- [OBS-007] Aberdeen recommends that organizations developing key e-business applications investigate jBOB and pBOB to qualify and compare suppliers' solutions. `[ps=3]`
- [OBS-019] The document forecasts that Silicon on Insulator will allow up to 35% more performance and arrive in 2-3 years. `[ps=3]`
- [OBS-029] Aberdeen characterizes IBM's server-side Java benchmark, implementation, and solutions as taking a leadership role in meeting e-business development and implementation needs. `[ps=3]`
- [OBS-008] Aberdeen judges that Java can take five years to reach its full potential, and that Java was only three to four years into that process. `[ps=0]`
- [OBS-002] IBM's jBOB and pBOB measure server-side Java scalability characteristics including thread and synchronization performance.
- [OBS-003] IBM's pBOB uses a smaller database that can fit in the main memory of a typical high-end server, while jBOB has no database-size limit.
- [OBS-006] IBM's AS/400 Performance Trace Data Visualization tool presents Java performance data by method, thread, or job and supports sorting and drill-down.
- [OBS-009] Aberdeen reports that Java-pioneer developers continue to encounter difficulty porting applications, scaling them, and achieving adequate client- and server-side performance.
- [OBS-010] IBM's AS/400 Java implementation includes a JVM, JDBC, a developer kit, and the AS/400 Toolbox for Java.
- [OBS-011] IBM certifies Java code written to the AS/400's WORA framework as portable to major Java platforms including Sun Solaris and Windows NT.
- [OBS-012] IBM has pledged full EJB support and plans to support third-party EJB implementations.
- [OBS-014] IBM's AS/400 Toolkit supports thread-safe Java programming to help users multithread applications for greater parallelism and scalability.
- [OBS-015] Aberdeen reports that jBOB testing showed V4R3 delivered approximately 40 % better average performance than V4R2, and V4R4 delivered 29 % better performance than V4R3.
