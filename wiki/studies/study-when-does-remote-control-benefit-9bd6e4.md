---
title: "When Does Remote Control Benefit Remote Node Architecture?"
slug: "study-when-does-remote-control-benefit-9bd6e4"
page_type: "study"
tags: ["type/study", "collection/impact-study"]
tier: 1
source_csv: "_master_studies.csv"
study_id: "when-does-remote-control-benefit-9bd6e4"
author: "Aberdeen Group (Virginia Brooks)"
date: "1997-06-01"
pub_year: 1997
type: "impact-study"
subject_domain: "remote-access-technology"
methodology: "industry-analysis, expert-opinion, field-research"
source_file: "1997 When Does Remote Control Benefit Remote Node Architecture im.pdf"
license: "CC-BY-4.0"
importance: "medium"
relevance: "low"
study_prescience_enum: "high"
prescience_3y_enum: "high"
prescience_5y_enum: "high"
prescience_max: 5.0
prescience_mean: 4.33
prescience_obs_count: 20
---

# When Does Remote Control Benefit Remote Node Architecture?


## Overall prescience

- **Overall verdict:** high, average 4.33 of 5 on 3 scored claims, scored against searched sources


## Short-horizon prescience (3-year / 5-year)

- **3-year verdict:** high — 3y Rule A: mean=3.79 over 19 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].
- **5-year verdict:** high — 5y Rule A: mean=3.89 over 19 usable obs (0 prefiltered, 1 pending) -> high; 1 obs still pending (verdict may shift) [high>=3.5, medium>=2.0].

> This 1997 Aberdeen Group impact study examines the trade-offs between remote node and remote control architectures for corporate remote access, finding that hybrid deployments combining remote node with remote control software (specifically Traveling Software's LapLink) deliver superior performance. Aberdeen's end-user research identifies five specific deployment conditions where remote control over remote node is advantageous, including mobile user concentrations above 10%, large database access, and frequent software upgrade cycles.


_Published 1997, author **Aberdeen Group (Virginia Brooks)**, type **impact-study**._


## Summary

The 1997 Aberdeen Group impact study examined the trade-offs between remote node and remote control architectures for corporate remote access, concluding that hybrid deployments combining remote node with remote control software, specifically Traveling Software's LapLink, deliver superior performance [Abstract]. The research identified five specific deployment conditions where remote control over remote node is advantageous, including mobile user concentrations above 10%, large database access, and frequent software upgrade cycles [Abstract].

The study found that while remote node solutions dominated corporate environments, they suffered from limitations such as sacrificing benefits provided by remote control and clogging remote pipes with large data volumes streaming across slow links [OBS-001] [OBS-002] [OBS-004]. In contrast, remote control architectures enabled full advantage of corporate desktop horsepower from remote locations, with computing done at the corporate site, resulting in almost continuous but small traffic flows where only GUIs, mouse movements, and keystrokes traversed the link [OBS-006] [OBS-005]. Most remote connections at the time ran at 28.8 kbps, a speed that frustrated business users and drove the rise of remote control implementation [OBS-003] [OBS-016].

Key decision criteria for adopting remote control included a mobile user concentration of 10% or higher needing LAN application access, the requirement for access to large databases and legacy applications, and software or systems upgraded every 90-120 days [OBS-010] [OBS-011] [OBS-012]. Additional factors included the need for continuous remote support, where personnel could configure, fine-tune, and update remote devices via remote control to diagnose problems, and concerns regarding data interception by outsiders [OBS-013] [OBS-007] [OBS-014]. While remote node security was considered secure because users were subject to the same LAN security, the study noted that captured data streams were more harmful than screen or mouse captures, whereas remote control provided encryption, access control, and parameter-setting for heightened security [OBS-008] [OBS-009].

The material states that Traveling Software positioned LapLink as solving core remote access cost, time, and experience problems for IT [OBS-018]. Regarding later outcomes, the study notes that Remote Desktop Protocol (RDP) and Citrix ICA became dominant enterprise remote access solutions, while remote node and dial-up were displaced by VPN over broadband by 2003-2005 [OBS-017]. Specifically, dial-up remote node (RAS) was displaced by IPSec VPN over DSL/cable broadband by 2003, rendering the modem-era constraints that justified the hybrid approach irrelevant [OBS-020]. Traveling Software renamed itself Laplink Software circa 2003 and remained active in 2026 as a PC migration software vendor, with partnerships with Microsoft in 2014 and Intel in 2022 [OBS-019].

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- [OBS-002] Move to remote node sacrifices important benefits provided by remote control `[ps=5]`
- [OBS-014] Data interception by outsiders is a concern `[ps=5]`
- [OBS-008] Considered secure because users subject to same LAN security; but captured data streams more harmful than screen/mouse captures `[ps=3]`
- [OBS-016] Remote control implementation on the rise as business users frustrated with 28.8kbps data streaming `[ps=0]`
- [OBS-001] Remote node solutions dominate corporate remote access environments `[ps=-1]`
- [OBS-003] 28.8 kbps; most remote connections run at this speed `[ps=-1]`
- [OBS-004] Large data volumes stream continuously across slow link; clogs remote pipes for bandwidth-intensive apps `[ps=-1]`
- [OBS-005] Almost continuous but small traffic flow; only GUIs mouse movements and keystrokes traverse link `[ps=-1]`
- [OBS-006] Enables full advantage of corporate desktop horsepower from remote location; computing done at corporate site `[ps=-1]`
- [OBS-007] Support personnel can configure fine-tune and update remote devices via remote control; take control to diagnose problems `[ps=-1]`
- [OBS-009] Remote control over remote node provides encryption access control and parameter-setting for heightened security `[ps=-1]`
- [OBS-010] 10% or higher concentration of mobile users needing LAN application access when out of office `[ps=-1]`
- [OBS-011] Access to large databases and legacy applications from remote locations is required `[ps=-1]`
- [OBS-012] Software/systems upgraded every 90-120 days `[ps=-1]`
- [OBS-013] IT needs to provide continuous support to remote users `[ps=-1]`
- [OBS-015] Traveling Software's LapLink positioned as enabling remote control over remote node hybrid architecture `[ps=-1]`
- [OBS-017] Remote Desktop Protocol (RDP) and Citrix ICA became dominant enterprise remote access; remote node/dial-up displaced by VPN over broadband by 2003-2005 `[ps=-1]`
- [OBS-018] LapLink positions as solving core remote access cost/time/experience problems for IT `[ps=-1]`
- [OBS-019] Traveling Software renamed Laplink Software circa 2003; active in 2026 as PC migration software vendor; partnerships with Microsoft (2014) and Intel (2022) `[ps=-1]`
- [OBS-020] Dial-up remote node (RAS) displaced by IPSec VPN over DSL/cable broadband by 2003; modem-era constraints that justified hybrid approach became irrelevant `[ps=-1]`
