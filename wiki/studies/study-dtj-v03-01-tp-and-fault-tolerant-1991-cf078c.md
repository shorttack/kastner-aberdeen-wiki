---
title: "Digital Technical Journal — Transaction Processing, Databases, and Fault-tolerant Systems (Volume 3, Number 1, Winter 1991)"
slug: "study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c"
page_type: "study"
tags: ["type/study", "collection/employer-record"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "dtj-v03-01-tp-and-fault-tolerant-1991-cf078c"
author: "Digital Equipment Corporation"
date: "1991-01-01"
pub_year: 1991
type: "employer-record"
subject_domain: "transaction-processing"
methodology: "document-review, industry-analysis"
source_file: "dtj-v03-01-1991.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "high"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.88
prescience_obs_count: 40
---

# Digital Technical Journal — Transaction Processing, Databases, and Fault-tolerant Systems (Volume 3, Number 1, Winter 1991)


## Overall prescience

- **Overall verdict:** medium, average 3.88 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.80 over 40 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.65 over 40 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> This issue of the Digital Technical Journal presents eight peer-reviewed technical papers documenting DEC's complete distributed transaction processing stack, including the DECdta architecture, ACMS and DECintact TP monitors, DECdtm kernel-level transaction management, TPC Benchmark A performance results, database availability strategies, optimized commit protocols, and VAXft 3000 fault-tolerant system verification. The papers collectively define DEC's strategy to lead the distributed TP market through an integrated, standards-aligned, client/server architecture. Formal TPC Benchmark A results are disclosed: 69.4 tpsA-Local on VAX 9000 Model 210 and 21.6 tpsA-Local on VAX 4000 Model 300.


_Published 1991, author **Digital Equipment Corporation**, type **employer-record**._


## Summary

The study examines Digital Equipment Corporation’s distributed transaction processing stack, detailing the DECdta architecture, ACMS and DECintact TP monitors, and the DECdtm kernel-level transaction management system [OBS-001]. It documents the technical components of this stack, including six specific elements within the DECdta architecture such as the application program, resource manager, and transaction manager [OBS-002]. The material also covers database availability strategies, optimized commit protocols, and the verification of the VAXft 3000 fault-tolerant system [OBS-001].

Key findings include formal TPC Benchmark A performance results, which recorded 69.4 tpsA-Local on the VAX 9000 Model 210 and 21.6 tpsA-Local on the VAX 4000 Model 300 [OBS-001]. The study defines transaction properties as atomicity, serializability, and durability [OBS-003], and notes that for short transactions modifying one record, commit processing accounts for 36 percent of total duration, whereas for batch transactions modifying 500 records, it represents only 0.2 percent [OBS-036]. Technical mechanisms described include the use of snapshot transactions and after-image journal files for high availability in VAX Rdb/VMS [OBS-024], and a node failover process where a surviving node rolls back lost transactions from a failed node [OBS-027].

The material presents a forecast that Digital’s combination of architecture, software, hardware technology, and support for emerging industry standards would place it in an excellent position to become the industry leader for distributed portable transaction processing systems [OBS-033]. This strategic intent was grounded in the belief that open-standards alignment would enable market leadership [OBS-033].

Regarding the outcome of this forecast, the material states that DEC was acquired by Compaq in 1998 and did not achieve the stated goal of TP market leadership [OBS-034]. Instead, Oracle, IBM, and Tandem/HP dominated the TP markets through the 1990s [OBS-034].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-031] TPC-A represents limited class of applications; additional benchmarks representing broader range of commercial applications expected to be standardized by TPC in coming years `[ps=5]`
- [OBS-004] Embedding transaction semantics in VMS kernel provides consistency, interoperability, and flexibility across all applications not limited to traditional TP `[ps=4]`
- [OBS-039] Many older TP systems centralized and tied to particular vendor; as expansion continues beyond geographic boundaries, centralized single-vendor TP systems less able to offer needed flexibility `[ps=3.5]`
- [OBS-033] This combination of architecture, software, hardware technology, and support for emerging industry standards places Digital in excellent position to become industry leader for distributed portable transaction processing systems `[ps=3]`
- [OBS-006] 1984 `[ps=0]`
- [OBS-007] 1988 `[ps=0]`
- [OBS-009] DECforms is first implementation of ANSI/ISO Forms Interface Management Systems standard (CODASYL FIMS) `[ps=0]`
- [OBS-012] 69.4 `[ps=0]`
- [OBS-013] 21.6 `[ps=0]`
- [OBS-014] Model predicted 62-70 TPS (high end 70); actual audited result 69.4 TPS; within 1 percent of high-end prediction `[ps=0]`
- [OBS-015] Model predicted 20.8 TPS; actual audited result 21.5 TPS; within 7 percent of model prediction `[ps=0]`
- [OBS-016] >90 percent `[ps=0]`
- [OBS-017] 300 TPS `[ps=0]`
- [OBS-018] 464 TPS `[ps=0]`
- [OBS-019] 500 TPS `[ps=0]`
- [OBS-020] Up to 66 percent improvement in transaction throughput using more efficient grouping designs `[ps=0]`
- [OBS-022] Designed to recover from any single point of hardware failure; fault tolerance provided transparently for all VMS applications `[ps=0]`
- [OBS-025] Rdb/VMS and VAX DBMS share KODA kernel providing transaction capabilities and commit processing; data access independent of data model `[ps=0]`
- [OBS-038] Banking, laboratory automation, manufacturing, government, insurance, retail, health care, transportation, communications `[ps=0]`
- [OBS-040] $START_TRANSW, $END_TRANSW, $ADD_BRANCHW, $START_BRANCHW, $READY_TO_COMMITW, $DECLARE_RMW, $JOIN_RMW, $FINISH_RMOPW system service calls `[ps=0]`
- [OBS-001] Digital's strategy is to be a leader in transaction processing `[ps=-1]`
- [OBS-002] Six components: application program, resource manager, transaction manager, communication manager, presentation manager, request manager `[ps=-1]`
- [OBS-003] Atomicity, Serializability, Durability — the three transaction properties `[ps=-1]`
- [OBS-005] DECdtm uses optimized variant of 2PC; VAXcluster capabilities greatly reduce potential for blocking versus traditional 2PC `[ps=-1]`
- [OBS-008] ACMS uses 4GL task definition language (divide and conquer); DECintact uses 3GL library calls; persistent difference will be different application programming interfaces `[ps=-1]`
