---
title: "Microsoft NT Scalability Day: The Emperor Has No Clothes"
slug: "study-1997-microsoft-nt-scalability-day-the-e-6460e2"
page_type: "study"
tags: ["type/study", "collection/impact-brief"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "1997-microsoft-nt-scalability-day--the-e-6460e2"
author: "Peter S. Kastner"
date: "1997-05-21"
pub_year: 1997
type: "impact-brief"
subject_domain: "enterprise-server-platforms"
methodology: "industry-analysis, competitive-profiling"
source_file: "1997 Microsoft NT Scalability Day_ The Emperor Has No Clothes im.pdf"
license: "CC-BY-4.0"
importance: "high"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 4.0
prescience_mean: 3.39
prescience_obs_count: 22
---

# Microsoft NT Scalability Day: The Emperor Has No Clothes


## Overall prescience

- **Overall verdict:** medium, average 3.39 of 5 on 9 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.55 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.59 over 22 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> Peter S. Kastner of Aberdeen Group delivers a pointed critique of Microsoft's Scalability Day event in New York, where Bill Gates declared NT and BackOffice ready for any enterprise. Kastner dissects five benchmark demonstrations as unrealistic or misleading, argues NT remains best suited to departmental (not enterprise) applications, and warns that Microsoft's all-or-nothing platform claims risk opening a 'trust gap' with enterprise customers. He concludes Unix, the AS/400, and even the mainframe legitimately retain the enterprise high-end.


_Published 1997, author **Peter S. Kastner**, type **impact-brief**._


## Summary

Peter S. Kastner of the Aberdeen Group critiqued Microsoft’s 1997 Scalability Day event, where Bill Gates claimed that any business could run enterprise applications on Microsoft software and industry-standard hardware [OBS-001]. Kastner argued that the event’s demonstrations were unrealistic or misleading, designed to address ongoing scalability issues where line-of-business projects had pushed NT beyond its real-world capabilities [OBS-011]. He concluded that NT remained best suited for departmental applications rather than enterprise-wide use, noting that Aberdeen had considerable difficulty finding sites with more than a few hundred users running NT [OBS-014].

The study dissected five benchmark demonstrations, including a single two-processor Pentium Pro server processing 100 million Internet hits in 24 hours and an Exchange Server benchmark handling 1.8 million emails daily for 50,000 users [OBS-003]. Kastner noted that the Exchange product was not shipping until the first quarter of 1998, and much of the event relied on software scheduled for release the following year, offering scant help for executives designing current IT projects [OBS-005]. He also criticized Microsoft for giving scant credit to Intel microprocessor improvements for NT scalability and for pursuing an all-Microsoft strategy despite heavy dependencies on partners for enterprise-class features like high availability and fault tolerance [OBS-010].

Kastner warned that Microsoft’s aggressive claims risked opening a hard-to-close trust gap with enterprise customers by distancing the company from scalability reality [OBS-015]. He asserted that the real enterprise high-end remained the province of Unix, the AS/400, and mainframes, as NT was unable to scale to Fortune 500 enterprise loads in mid-1997 [OBS-013]. While he predicted that NT scalability would improve and that the platform would be better in 1998, he maintained that it remained primarily suited for departmental applications at that time [OBS-012].

The material states that Windows 2000 and 2003 subsequently substantially improved enterprise scalability, with NT Server licenses growing 50% faster than competitors in 1998 [OBS-017]. Exchange 2000 and 2003 also overcame earlier limitations to become a dominant enterprise email platform with over 400 million seats, proving Kastner’s scalability concerns to be temporary [OBS-018]. However, Unix maintained enterprise dominance through 2005, achieving revenue parity with Windows servers that year, before Linux ultimately displaced both Unix and Windows NT in data centers by the 2010s [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-012] NT will be 'better in 1998 than it is now' but remains best suited to departmental applications; unable to scale to Fortune 500 enterprise loads in mid-1997 `[ps=4]`
- [OBS-013] 'Real enterprise high-end legitimately remains the province of Unix, the AS/400, and even the mainframe' `[ps=4]`
- [OBS-016] NT scalability will improve; many world's applications are now NT-capable but enterprise high-end requires Unix/AS400/mainframe for now `[ps=4]`
- [OBS-010] Intel microprocessor performance improvements given 'scant credit' for NT scalability at Scalability Day `[ps=3.5]`
- [OBS-022] 'Let's not be distracted by marketing hype from reality — or caught by the Big Lie' `[ps=3.5]`
- [OBS-009] NT and BackOffice require capable partner help for enterprise-class: high transaction rates, high availability, fault tolerance, mainframe connectivity, systems management `[ps=3]`
- [OBS-011] Unstated reason for Scalability Day: address continuing NT scalability debacles where line-of-business projects push NT beyond real-world capabilities `[ps=3]`
- [OBS-015] Scalability Day demonstrations will 'distance the company even further from scalability reality' and 'open up a hard-to-close trust gap' `[ps=3]`
- [OBS-020] Microsoft pursuing 'all-Microsoft solutions' strategy from desktop to enterprise despite partner dependencies; schizophrenic about partnering `[ps=2.5]`
- [OBS-002] Aberdeen: NT jumped from workgroup to departmental (~250 users) by Nov 1995; NT Server 4.0 'a giant step forward' July 1996 `[ps=0]`
- [OBS-003] Single two-processor Pentium Pro with NT and IIS processed 100M hits in 24 hours — one-third greater than Microsoft's own site traffic `[ps=0]`
- [OBS-005] Exchange Server benchmark; all Internet POP3 and SMTP; workload spread over 24 hours; product not shipping until Q1-1998 `[ps=0]`
- [OBS-001] 'Any business of any size can now run its enterprise applications on Microsoft software and industry-standard hardware' — Bill Gates at Scalability Day, New York `[ps=-1]`
- [OBS-004] 'Demonstrates performance of computer system large enough to manage daily banking activities of a quarter of the world's population' `[ps=-1]`
- [OBS-006] Microsoft to sell satellite images over Internet starting October using future SQL Server version `[ps=-1]`
- [OBS-007] Future release of SQL Server on future release of NT will support Very Large Memories `[ps=-1]`
- [OBS-008] Oracle and Informix supported VLM on Digital Equipment's Unix on Alpha for over a year before Microsoft's announcement `[ps=-1]`
- [OBS-014] Aberdeen had 'considerable difficulty finding sites with more than a few hundred users' on NT `[ps=-1]`
- [OBS-017] Windows 2000/2003 substantially improved enterprise scalability; NT Server licenses grew 50% faster than competitors in 1998 per IDC; Windows eventually captured server market share from Unix but Unix/Linux maintained enterprise high-end into 2000s; Linux won server market by 2010s `[ps=-1]`
- [OBS-018] Exchange 2000/2003 substantially improved scalability beyond hundreds-of-user limitation; became dominant enterprise email platform with 400M+ seats; Kastner's scalability concern proved temporary `[ps=-1]`
- [OBS-019] Unix maintained enterprise dominance through 2005; Windows servers achieved revenue parity with Unix by 2005 per IDC; Linux ultimately displaced both Unix and Windows NT in data centers by 2010s; Kastner's Unix defense proved correct for 2000-2005 window `[ps=-1]`
- [OBS-021] 'Scant help for executives designing for today's IT projects' — much of Scalability Day demonstrations depended on next year's software `[ps=-1]`
