---
title: "Tiger Responds to Security Warnings"
slug: "study-tiger-responds-security-warnings-eweek-b-95c721"
page_type: "study"
tags: ["type/study", "collection/news-article"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "tiger-responds-security-warnings-eweek-b-95c721"
author: "Ian Betteridge"
date: "2005-04-29"
pub_year: 2005
type: "news-article"
subject_domain: "Mac-OS-X-Tiger-security-posture-2005"
methodology: "news-reporting, analyst-quote-aggregation"
source_file: "Tiger-Responds-to-Security-Warnings-3.webarchive"
license: "CC-BY-4.0"
importance: "medium"
relevance: "medium"
study_prescience_enum: "medium"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 3.62
prescience_obs_count: 8
---

# Tiger Responds to Security Warnings


## Overall prescience

- **Overall verdict:** medium, average 3.62 of 5 on 4 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.62 over 8 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=4.12 over 8 usable obs (0 prefiltered, 0 pending) -> high [high>=3.5, medium>=2.0].

> eWEEK article reporting Mac OS X 10.4 'Tiger' launch features (Kerberos VPN, stealth-mode firewall, Safe Downloads, secure virtual memory) in the context of analyst warnings that Apple's rising market share will attract more attackers. Kastner (Vericours Inc. director) cites the Symantec Internet Security Threat Report figure of 37/1,403 new vulnerabilities involving Apple in H2 2004 and argues severity and organizational impact remain much lower than Microsoft's.


_Published 2005, author **Ian Betteridge**, type **news-article**._


## Summary

The study examines the security posture of Mac OS X 10.4 'Tiger' at its launch, highlighting features such as Kerberos VPN, stealth-mode firewall, Safe Downloads, and secure virtual memory [OBS-007]. This release occurred amidst analyst warnings that Apple’s rising market share would attract increased attacker attention [OBS-003]. Context for these warnings included data from the Symantec Internet Security Threat Report, which identified 37 of 1,403 new vulnerabilities involving Apple in the six months ended December 31, 2004 [OBS-001].

Key findings emphasize the disparity in impact between Apple and Microsoft platforms. Kastner noted that while the ratio of new Apple vulnerabilities approximated Apple's market share, the severity and organizational impact remained much lower than those associated with Microsoft operating systems [OBS-002]. This perspective was supported by Connell, who stated that Microsoft, with nearly 97 percent of the market, represented a much more appealing target for attackers [OBS-005]. Additionally, the material notes the existence of early Mac OS X malware, specifically Opener and Renepo, which were scripts that harvested passwords and copied themselves to mounted volumes but lacked effective propagation [OBS-008].

The material includes forecasts regarding future market dynamics and security trends. Morgan Stanley projected that Apple could see its market share double by the end of 2005 [OBS-006]. Regarding security, Kastner agreed with Symantec that Apple’s growing success would bring more attacks, but predicted that Apple had been able to keep up with, or stay a step ahead of, attackers [OBS-003].

Later outcomes described in the material indicate that macOS attacks did grow with market share, citing the 2012 Flashback Trojan, 2016 KeRanger ransomware, and 2020s campaigns such as XCSSET and Silver Sparrow [OBS-004]. Despite this increase in incidents, the material states that Apple-enterprise severity per incident generally remained lower than Windows ransomware events [OBS-004].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-003] 'I agree with Symantec that Apples growing success will bring more attacks, but so far Apple has been able to keep up with — if not a step ahead of — the bad guys.' — Kastner `[ps=5]`
- [OBS-005] 'Microsoft, with nearly 97 percent of the market, is a much more appealing target' — Connell `[ps=5]`
- [OBS-002] 'While the ratio of new Apple vulnerabilities to total new vulnerabilities approximates Apples market share, the severity and impact on organizations can only be categorized as much lower than with Microsoft operating systems.' `[ps=3]`
- [OBS-006] Morgan Stanley predicted Apple could see its market share double by end of 2005 `[ps=1.5]`
- [OBS-001] 37 of 1,403 new vulnerabilities involving Apple for six months ended Dec 31 2004 `[ps=0]`
- [OBS-008] Opener / Renepo discovered by Sophos — script to harvest passwords, copied itself to mounted volumes but lacked effective propagation `[ps=0]`
- [OBS-004] Yes — 2012 Flashback Trojan (~600K Macs), 2016 KeRanger ransomware, 2020s XCSSET, Silver Sparrow, ongoing enterprise-credential theft campaigns. Apple-enterprise severity per incident generally remained lower than Windows ransomware events. `[ps=-1]`
- [OBS-007] Kerberos VPN, stealth-mode firewall, Safe Downloads, secure virtual memory `[ps=-1]`
