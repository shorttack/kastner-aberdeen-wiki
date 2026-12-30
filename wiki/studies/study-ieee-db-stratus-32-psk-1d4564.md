---
title: "A Fault-Tolerant Transaction Processing Environment (Stratus/32, IEEE Database Engineering, June 1983)"
slug: "study-ieee-db-stratus-32-psk-1d4564"
page_type: "study"
tags: ["type/study", "collection/technical-article"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "ieee-db-stratus-32-psk-1d4564"
author: "Peter S. Kastner — Stratus Computer, Inc."
date: "1983-06-01"
pub_year: 1983
type: "technical-article"
subject_domain: "fault-tolerant-computing-OLTP"
methodology: "industry-analysis,technical-architecture-description,document-review"
source_file: "IEEE-DB-Stratus-32-PSK.md"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 28
---

# A Fault-Tolerant Transaction Processing Environment (Stratus/32, IEEE Database Engineering, June 1983)


## Overall prescience

- **Overall verdict:** no rating, only 1 scored claim and at least 3 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.68 over 28 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.00 over 28 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Peer-reviewed article by Peter S. Kastner of Stratus Computer, Inc., published in IEEE Computer Society Technical Committee on Database Engineering Bulletin (June 1983, Vol.6 No.2, pp.20-28). Describes the Stratus/32 multiprocessor fault-tolerant system architecture for commercial on-line transaction processing (OLTP). Each processing module contains paired self-checking logic (Motorola 68000 CPUs, memory, disk controllers), with up to 32 modules connected via the StrataLINK high-speed coaxial link. Stratus's Virtual Operating System (VOS) presents the federation as a single virtual computer, with transparent file/process distribution. Key software components covered: VOS file system, StrataNET networking, Transaction Processing Facility (TPF) with multi-tasking servers and START/COMMIT/ABORT primitives, two-phase commit protocol with 'Phase I Commit' flag, mirrored disks for write durability, and the Forms Management Facility. The article documents Stratus's continuous-processing thesis: hardware-detected failures with redundant pair-and-spare partners eliminate the need for checkpoint/restart programming at user or system level. This is Kastner's primary published technical exposition of Stratus architecture during his Stratus marketing tenure.


_Published 1983, author **Peter S. Kastner — Stratus Computer, Inc.**, type **technical-article**._


## Summary

The study examines the architecture of the Stratus/32 multiprocessor system, designed for commercial on-line transaction processing (OLTP) [Abstract]. The hardware consists of up to 32 processing modules connected via a high-speed coaxial StrataLINK, where each module contains paired self-checking logic, including Motorola 68000 CPUs, memory, and disk controllers [Abstract], [OBS-001], [OBS-002]. The system’s Virtual Operating System (VOS) presents this federation as a single virtual computer, ensuring that all modules are equal and that local networking remains transparent to programs and users [OBS-005].

Key findings detail the mechanisms for fault tolerance and transaction integrity. Hardware failures are handled by redundant pair-and-spare partners, such as dual StrataLINKs that retransmit data if one fails, and self-checking boards that take themselves off-line upon detecting mismatches without affecting other components [OBS-008], [OBS-013]. The Transaction Processing Facility (TPF) supports multi-tasking servers and uses START, COMMIT, and ABORT primitives, with ABORT restoring files to their pre-START state regardless of data distribution [OBS-017], [OBS-020]. Disk mirroring ensures write durability by sending writes to duplicate disks on separate controllers, while reads are directed to the less busy or better-positioned disk [OBS-012].

The material states that location-transparent distributed file systems, where paths resolve to remote storage, became universal in later systems such as NFS, AFS, DFS, and modern object stores [OBS-025]. It also notes that the two-phase commit protocol, including the Phase I Commit flag, became the textbook standard for distributed commits, with modern systems still implementing prepare-flag durability [OBS-026]. Additionally, the study observes that automatic call-home telemetry for predictive maintenance, exemplified by Stratus’s ability to notify service centers within a minute of a failure, became ubiquitous in enterprise hardware [OBS-014], [OBS-027].

Regarding storage redundancy, the material indicates that disk mirroring, formalized as RAID-1, became the default redundancy mode for transactional systems through the 2010s, though SSD/NVMe and erasure coding later dominated at hyperscale [OBS-028]. The study emphasizes that multiple modules are used solely to achieve greater system capacity and never serve as backup for other modules [OBS-004]. The synergy of this hardware-based fault tolerance with high data integrity system software is described as creating an efficient transaction processing environment that eliminates the need for checkpoint/restart programming [Abstract], [OBS-024].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-024] 'The synergy of hardware-based fault tolerance and high data integrity system software creates an efficient and friendly transaction processing environment.' `[ps=5]`
- [OBS-001] Up to 32 processing modules per Stratus system, connected via StrataLINK high-speed coax `[ps=0]`
- [OBS-002] Memory + 2 Motorola 68000 CPUs (software-visible) + ≥1 disk + peripheral controllers; CPU board contains 4 actual 68000 dies (2 self-checking pairs) `[ps=0]`
- [OBS-007] Single 125 nsec cycle-time high-speed bus implemented as two parallel buses with independent data and control-logic paths `[ps=0]`
- [OBS-008] Each board runs two parallel sets of logic; on output, results are compared; mismatch lights red LED, raises bus interrupt, takes board off-line; redundant partner continues; no other component is aware `[ps=0]`
- [OBS-010] Approximately $100 per Motorola 68000 in 1983 `[ps=0]`
- [OBS-011] Redundant config: N MB program-visible memory implemented as 2N MB physical, split across 2 controllers; 64K RAMs on 2MB boards; 375 nsec read cycle; 4-way interleaved; redundancy can be turned on/off dynamically `[ps=0]`
- [OBS-016] Application programs may be written in COBOL, PL/I, BASIC, FORTRAN or Pascal; all language features usable, including I/O statements `[ps=0]`
- [OBS-019] Phase I writes all updated records to disk and sets 'Phase I Commit' flag in file header; original disk image preserved; all involved nodes must report Phase I success before VOS authorizes Phase II commit; restart-salvage detects Phase I Commit flag `[ps=0]`
- [OBS-023] 'Stratus Computer uses hardware to detect failures before incorrect data can corrupt processing and databases. Redundant hardware allows the Stratus/32 to continue processing without performance loss in spite of a component failure.' `[ps=0]`
- [OBS-003] Fully redundant / partially redundant / non-redundant; configurable per module; reconfiguration on-line without affecting running programs `[ps=-1]`
- [OBS-004] 'Multiple modules are used only to achieve greater system capacity; they never serve as backup for other modules.' `[ps=-1]`
- [OBS-005] VOS runs in every module; all modules equal; transparent local networking makes the federation appear as a single virtual computer to programs, programmers and users `[ps=-1]`
- [OBS-006] All VOS service requests have a uniform interface independent of which module performs the work (e.g., file open is identical regardless of disk location) `[ps=-1]`
- [OBS-009] Single CPU board = 4 Motorola 68000s organized as 2 software-visible CPUs; redundant virtual/physical address-translation maps; redundant partner CPU board for board-level fault tolerance `[ps=-1]`
- [OBS-012] Each disk can have a duplicate on a separate controller; writes go to both; reads come from the disk that is not busy or whose heads are best positioned; read errors retried from mirror `[ps=-1]`
- [OBS-013] Dual StrataLINKs run as parallel separate links; on failure of one, data are retransmitted over the survivor without affecting users `[ps=-1]`
- [OBS-014] On hard failure, maintenance software process automatically calls the Stratus national service center and transmits a data packet with site and failure info; 'Stratus service people know within a minute of customer failures' `[ps=-1]`
- [OBS-015] A failed board can be replaced in a running system by a non-technical person without special tools and without affecting any user's program; VOS dynamically reconfigures `[ps=-1]`
- [OBS-017] Multi-tasking, multiple transaction servers, large program address space; terminal-handling requesters and application servers can reside anywhere within a system or network of systems `[ps=-1]`
- [OBS-018] Single message queue can connect any number of servers with any number of requesters; queues redirect dynamically by changing the pathname to point to another module — applications scale without recompile `[ps=-1]`
- [OBS-020] START / COMMIT / ABORT primitives in TPF; ABORT restores all files to pre-START state regardless of whether data is on a single processing module or distributed `[ps=-1]`
- [OBS-021] System administrator can permit, permit-after-network-password, or deny incoming requests on each system node; access-control lists enforced across the network `[ps=-1]`
- [OBS-022] Every file has an access-control list of (user-id, rights ∈ {execute, read, read/write}); per-user or per-group; no embedded passwords in programs; enforced regardless of access program/command `[ps=-1]`
- [OBS-025] Verified: location transparency (paths resolve to remote storage) became universal in NFS, AFS, DFS, modern object stores and global file systems `[ps=-1]`
