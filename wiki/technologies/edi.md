---
title: "Electronic Data Interchange (EDI)"
slug: "edi"
page_type: "technology"
tags: ["type/technology", "category/integration protocol", "era/1960s-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "edi"
category: "integration protocol"
vendor: "various standards bodies"
era: "1960s-present"
lifecycle_at_study: "mainstream"
lifecycle_current: "{'lifecycle_current': 'legacy-supported', 'notes': 'EDI remains in widespread use in B2B supply chain and retail, but is a mature/legacy standard. Still actively used in 95%+ of large-company supply chains, particularly in retail and healthcare, though newer standards (APIs, XML) are growing.', 'source': 'General knowledge / industry consensus'}"
occurrence_count: 16
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 9
---

# Electronic Data Interchange (EDI)

> Secure messaging for B2B transactions; Aberdeen predicts continued relevance alongside internet commerce through 2000 and beyond; Achilles heel: difficulty establishing common business transaction definitions
>
> [merged from TECH-EC-001] EDI identified as established EC foundation; still used in legacy supply chains but largely replaced by web-based B2B integration
>
> [merged from edi-legacy] Legacy B2B ordering technology that OrderManager was designed to complement and eventually replace for wholesale distributors
>
> [merged from electronic-data-interchange] Standard for supplier-retailer data exchange; still used in retail supply chains though gradually replaced by API integrations


## Summary

Electronic Data Interchange (EDI) is identified as an integration protocol and a predecessor to Internet Commerce, serving as an enabler for Business-to-Business (B2B) Electronic Commerce by handling transactions such as purchase orders and invoices ([[study-1996-electronic-commerce-25d31b|OBS-003]]). The technology is associated with various standards bodies rather than a single commercial vendor [Vendor].

The material traces the technology's presence from the 1960s through the present, though specific observations focus on the mid-to-late 1990s and early 2000s [Era]. During the 1997 study period, market penetration was approximately 5%, concentrated among Fortune 500 companies, with substantial growth widely expected at that time ([[study-1997-vertical-industry-solutions-baan-leads-in-innovati-f12724|OBS-007]]).

Adoption and operational concerns were significant during the Y2K period. In 1997, it was recommended that organizations audit the Y2K progress of their customers and suppliers and test EDI links through 1999 ([[study-ca-y2k-cfo-executive-exchange-1997-c59ca4|OBS-003]]). This early-audit recommendation, attributed to Kastner, was widely adopted between 1998 and 1999 ([[study-ca-y2k-cfo-executive-exchange-1997-c59ca4|OBS-007]]). Consequently, EDI links became a frequent source of Y2K remediation scope creep in 1999 ([[study-ca-y2k-cfo-executive-exchange-1997-c59ca4|OBS-007]]).

Regarding its future trajectory, 1997 forecasts predicted that EDI would be supplemented and eventually replaced by Internet-based Electronic Commerce ([[study-1997-electronic-commerce-to-internet-com-b26a35|OBS-010]]). A migration timeline of five years was suggested for the shift from EDI to Internet-based solutions in 1996 ([[study-aberdeen-1996-3com-reconciling-clientserver-development-internet|OBS-006]]). By 2001, the emergence of the AS2 IETF standard in 2002 was noted in the context of EDI and Internet integration ([[study-aberdeen-1996-3com-reconciling-clientserver-development-internet|OBS-007]]).

Later outcomes confirmed that EDI was only partially replaced, as it persisted in legacy supply chains while Internet-based B2B became dominant ([[study-1997-electronic-commerce-to-internet-com-b26a35|OBS-011]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Must audit Y2K progress of customers and suppliers and test EDI links through 1999. `[ps=5]` — [[study-ca-y2k-cfo-executive-exchange-1997-c59ca4]]
- ~5% — concentrated in Fortune 500; widely expected to grow substantially `[ps=4]` — [[study-1997-vertical-industry-solutions-baan-leads-in-innovati-f12724]]
- 5_years `[ps=3]` — [[study-aberdeen-1996-3com-reconciling-clientserver-development-internet]]
- EDI for purchase orders/invoices `[ps=0]` — [[study-1996-electronic-commerce-25d31b]]
- EDI links were a frequent source of Y2K remediation scope creep in 1999; Kastner's early-audit recommendation was widely adopted through 1998-1999. `[ps=0]` — [[study-ca-y2k-cfo-executive-exchange-1997-c59ca4]]
- EDI is EC predecessor being supplemented by Internet Commerce `[ps=-1]` — [[study-1997-electronic-commerce-to-internet-com-b26a35]]
- EDI will be supplemented and eventually replaced by Internet-based EC `[ps=-1]` — [[study-1997-electronic-commerce-to-internet-com-b26a35]]
- Partially confirmed: EDI persists in legacy supply chains but internet-based B2B dominant `[ps=-1]` — [[study-1997-electronic-commerce-to-internet-com-b26a35]]
- as2_ietf_standard_2002 `[ps=-1]` — [[study-aberdeen-1996-3com-reconciling-clientserver-development-internet]]
- Traditional e-commerce technologies such as EDI have so far limited electronic interactions with a supply base through high costs and unique requirements. — [[study-sps-commerce-provides-leverage-to-electr-60918b]]
