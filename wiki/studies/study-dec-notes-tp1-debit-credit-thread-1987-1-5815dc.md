---
title: "DEC RDB NOTES File Thread: TP1/Debit-Credit Benchmark Discussion (Dec 1987)"
slug: "study-dec-notes-tp1-debit-credit-thread-1987-1-5815dc"
page_type: "study"
tags: ["type/study", "collection/internal-discussion-thread"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "dec-notes-tp1-debit-credit-thread-1987-1-5815dc"
author: "Multiple DEC engineers (Saghagen, Rowlands, Mascall, Hammond, Kittell, Smith)"
date: "1987-12-09"
pub_year: 1987
type: "internal-discussion-thread"
subject_domain: "OLTP-benchmark-methodology-and-DBS-metrics"
methodology: "internal-engineering-NOTES-thread"
source_file: "DECtp-debit-credit-thoughts-1987-RDB-4.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "not-applicable"
prescience_3y_enum: "medium"
prescience_5y_enum: "medium"
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 11
---

# DEC RDB NOTES File Thread: TP1/Debit-Credit Benchmark Discussion (Dec 1987)


## Overall prescience

- **Overall verdict:** no rating, only 4 scored claims and at least 5 are needed


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** medium — 3y Rule A: mean=3.45 over 11 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].
- **5-year verdict:** medium — 5y Rule A: mean=3.45 over 11 usable obs (0 prefiltered, 0 pending) -> medium [high>=3.5, medium>=2.0].

> Internal DEC VAX Rdb/VMS NOTES file thread (Note 461) on the TP1 / Debit-Credit benchmark, captured December 1987. Thread initiated by Arild Saghagen (OSL09::ARILDS, Office & Infosystem Marketing) seeking RDB performance data for a finance-company sale where DEC and Wang were the final vendors and the customer asked about TP1 transaction rates against a 2x8550 cluster. Replies clarify TP1 = Debit-Credit = Gray benchmark (Rob Rowlands, BISTRO::ROWLANDS), point to internal Valbonne report TP_REPORT23.LN03 (HERON), warn that the spec leaves scope for 'artistic interpretation' (Tony Mascall, GYPSC::MASCALL). Charlie Hammond (SQM::HAMMOND, ZKO2-02) explains that TP1, Debit-Credit and Gray are all the same benchmark, lists ambiguities (95th/1-sec vs 2-sec, back-end vs terminal response, partitioning tricks). Richard Kittell (COOKIE::KITTELL, Database A/D) draws an analogy between unspecified TPS ratings and unspecified stereo frequency response — and forwards an April 1987 standardization draft by Kevin Smith (COOKIE::KSMITH) defining DBS Standard Metrics for FY87 and FY88: TPS (D/C, BATCH/END-TO-END, QUALIFIED/PEAK), $/TPS metrics (Host vs B/E System, Cost vs Price vs COO), database size metrics, and back-up rate metrics. Notes Rudy Downs hired as DBS Performance Manager. Document contemporaneous with the Kohler/Hsu Debit-Credit Guidelines memo and shows DEC's broader DBS group converging on standardized benchmark metrics — 8 months before TPC was founded.


_Published 1987, author **Multiple DEC engineers (Saghagen, Rowlands, Mascall, Hammond, Kittell, Smith)**, type **internal-discussion-thread**._


## Summary

The study examined an internal discussion thread within DEC’s VAX Rdb/VMS NOTES file, specifically Note 461, captured in December 1987 [OBS-001]. The thread was initiated by Arild Saghagen to gather RDB performance data for a finance company sale where DEC and Wang were the final vendors, and the customer requested TP1 transaction rates against a 2x8550 cluster [OBS-006]. Participants clarified that TP1, Debit-Credit, and Gray were synonyms for the same benchmark [OBS-001].

Key findings highlighted significant ambiguities in the benchmark specification, which Tony Mascall warned allowed for "artistic interpretation" [OBS-002]. Charlie Hammond detailed specific inconsistencies, such as whether to use 95th percentile response times, 1-second versus 2-second intervals, back-end versus terminal response, and partitioning tricks [OBS-001]. Richard Kittell analogized stating TPS without specifying percentile and time to listing stereo frequency response without limits [OBS-008].

The discussion also addressed the need for standardized metrics, referencing an April 1987 draft by Kevin Smith that defined DBS Standard Metrics for FY87 and FY88 [OBS-003]. These proposed metrics included TPS for Debit-Credit, batch, end-to-end, qualified, and peak scenarios, as well as cost-per-TPS metrics comparing host versus back-end systems [OBS-003]. Additional metrics covered database size, offline backup rates in gross MB per second, and physical I/Os per transaction [OBS-010].

The material notes that Rudy Downs was hired as the DBS Performance Manager during this period [OBS-005]. The document is described as contemporaneous with the Kohler/Hsu Debit-Credit Guidelines memo and reflects DEC's broader DBS group converging on standardized benchmark metrics eight months before the TPC was founded [OBS-007].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-001] TP1=Debit-Credit=Gray `[ps=4]`
- [OBS-002] scope-for-artistic-interpretation `[ps=4]`
- [OBS-008] stating-TPS-without-percentile-and-time-is-like-stereo-without-frequency-response `[ps=4]`
- [OBS-004] TPS-MIP `[ps=2]`
- [OBS-003] TPS-D-C-end-to-end-qualified-and-peak `[ps=0]`
- [OBS-005] DBS-Performance-Manager `[ps=0]`
- [OBS-006] finalist-vs-DEC-in-finance-sale `[ps=0]`
- [OBS-007] anonymous-benchmark-author `[ps=0]`
- [OBS-009] TPS-(benchmark-environment-characterization) `[ps=0]`
- [OBS-010] offline-backup-gross-MB-per-sec `[ps=0]`
- [OBS-011] physical-IOs-per-transaction `[ps=0]`
