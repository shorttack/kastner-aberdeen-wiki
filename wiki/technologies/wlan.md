---
title: "Wireless LAN (WLAN)"
slug: "wlan"
page_type: "technology"
tags: ["type/technology", "category/protocol", "era/1999-present"]
tier: 1
source_csv: "_master_technologies.csv"
tech_id: "wlan"
category: "protocol"
vendor: "IEEE"
era: "1999-present"
lifecycle_at_study: "emerging"
lifecycle_current: "active"
occurrence_count: 8
prescience_max: 5.0
prescience_mean: null
prescience_obs_count: 10
---

# Wireless LAN (WLAN)

> IEEE 802.11 wireless networking; growing enterprise adoption in 2002
>
> [merged from wireless-lan] Enterprise WLAN adoption; Reefedge Connect System profiled Dec 2001
>
> [merged from wifi-80211-goremote] Enabling mobile workers to connect at access points; GoRemote supports 802.11-enabled WiFi laptops.
>
> [merged from wireless-802-11] Ratified standard helping interoperability; bandwidth ~10 Mbps; niche vertical markets (healthcare, retail, education).
>
> [merged from wireless-lan-802-11] XP provided zero-configuration wireless support; WEP encryption current standard at time
>
> [merged from wlan-wifi] Required Windows wired-Ethernet activation first.


## Summary

Wireless LAN (WLAN) is identified as a protocol technology with the IEEE listed as a vendor, maintaining an active lifecycle from 1999 to the present [Technology: Wireless LAN (WLAN) (wlan)]. By 1998, the wireless LAN market occupied a niche position, though the ratification of 802.11 improved interoperability and bandwidth approached 10 Mbps ([[study-networ~1-96462b|OBS-007]]).

Adoption faced significant administrative and technical hurdles in its early years. In 2001, it was noted that enterprise WLANs required robust security and management systems to achieve enterprise-strength capabilities ([[study-2001-aberdeen-group-recent-publications-psk-2be54d|OBS-021]]). While Microsoft Windows XP introduced zero-configuration features to simplify connecting to wireless LANs in 2001 ([[study-2001-living-with-windows-xp-media-player-and-wireless-s-02f8a8|OBS-003]]), specific hardware implementations like the CMPC encountered setup issues in 2008, including activation gating that required a wired Ethernet connection before WLAN setup ([[study-classmate-pc-evaluation-notes-8-103667|OBS-009]]) and network wizard failures that added over an hour to classroom installations ([[study-classmate-pc-evaluation-notes-8-103667|OBS-012]]). As wireless access increased in 2002, the problems faced by IT administrators grew correspondingly ([[study-2002-wireless-lan-security-an-adolescent-market-88de03|OBS-002]]).

The security aspect of the market was described as adolescent in 2002, characterized by growth but a lack of mature security solutions ([[study-2002-wireless-lan-security-an-adolescent-market-88de03|OBS-001]]). This immaturity led to expectations of market consolidation through vendor mergers or acquisitions ([[study-2002-wireless-lan-security-an-adolescent-market-88de03|OBS-014]]). By 2010, this consolidation had occurred, with most specialist WLAN security startups dissolved or acquired, leaving Cisco, Aruba, and Motorola as the dominant players ([[study-2002-wireless-lan-security-an-adolescent-market-88de03|OBS-015]]). The technology also involved network dual-speed architectures, distinguishing between high-speed devices like PCs and printers and low-speed appliances or security components ([[study-dct-sony-personal-electronic-vision-2002|OBS-009]]).

_Summary written by qwen3.6:27b-mlx from the cited observations._


## Top observations

- Market described as adolescent — growing but lacking mature security solutions `[ps=5]` — [[study-2002-wireless-lan-security-an-adolescent-market-88de03]]
- As wireless LAN access increases so too do the problems of IT administrators `[ps=5]` — [[study-2002-wireless-lan-security-an-adolescent-market-88de03]]
- Adolescent market expected to mature through vendor consolidation `[ps=5]` — [[study-2002-wireless-lan-security-an-adolescent-market-88de03]]
- XP makes connecting to wireless LANs 'a snap' — zero-configuration wireless `[ps=3]` — [[study-2001-living-with-windows-xp-media-player-and-wireless-s-02f8a8]]
- Enterprise WLANs need security/management systems to become enterprise-strength `[ps=0]` — [[study-2001-aberdeen-group-recent-publications-psk-2be54d]]
- Install Bug #2: CMPC initial boot encountered Microsoft activation; impossible to set up WLAN without first activating Windows from a wired Ethernet connection. `[ps=0]` — [[study-classmate-pc-evaluation-notes-8-103667]]
- Install Bug #5: CMPC initial network settings do not find the Internet even when router provides an IP address. Requires running Microsoft's network setup wizard — would add more than an hour per classroom install. `[ps=0]` — [[study-classmate-pc-evaluation-notes-8-103667]]
- Most specialist WLAN security startups dissolved or acquired by 2010; Cisco, Aruba, Motorola dominated `[ps=-1]` — [[study-2002-wireless-lan-security-an-adolescent-market-88de03]]
- High (PCs/printers/phones) + Low (appliance/security) `[ps=-1]` — [[study-dct-sony-personal-electronic-vision-2002]]
- Wireless occupies niche; 802.11 ratification improves interoperability; bandwidth approaching 10 Mbps `[ps=-1]` — [[study-networ~1-96462b]]
