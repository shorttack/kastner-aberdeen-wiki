---
title: "Network Attached Storage (NAS)"
slug: "network-attached-storage"
page_type: "technology"
tags: ["type/technology", "category/category", "era/1990s-present"]
tier: 2
source_csv: "_master_technologies.csv"
tech_id: "network-attached-storage"
category: "category"
vendor: "Multiple"
era: "1990s-present"
lifecycle_at_study: "production"
lifecycle_current: "{'lifecycle_current': 'active', 'notes': 'Network Attached Storage is actively growing. Enterprise NAS (NetApp, Dell PowerScale/Isilon, Pure Storage FlashBlade) and consumer NAS (Synology, QNAP, WD) are all actively developed.', 'source': 'General knowledge'}"
occurrence_count: 3
prescience_max: 4.0
prescience_mean: null
prescience_obs_count: 10
---

# Network Attached Storage (NAS)

> File-level storage appliances; NFS/CIFS/SMB protocols; NetApp, EMC Celerra, Snap Servers
>
> [merged from TECH-NAS-001] Server-independent file-level storage over Ethernet (NFS/SMB). NAS devices began gaining popularity mid-1990s. Now a mainstream enterprise and cloud storage paradigm.


## Top observations

- By the 2020s, unified NAS + iSCSI block storage in a single appliance became the standard configuration from NetApp, Dell EMC Unity, Synology, Qnap, TrueNAS, Pure Storage — fully validating the architectural direction of GuardianOS v3.1 though executed by different vendors. `[ps=4]` — [[study-snap-appliance-launches-new-release-of-i-373ab7]]
- Sony 480 GB NAS server retail price: $4,100-$4,400 per channel retailer `[ps=0]` — [[study-hostingtech-apple-xserve-asia-zieger-200-052af6]]
- Maxtor 480 GB models ~$3,600 per channel retailer `[ps=0]` — [[study-hostingtech-apple-xserve-asia-zieger-200-052af6]]
- NAS and SAN became dominant enterprise storage; cloud storage extended the model to internet scale `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
- New network storage facilities should have greater server independence than previous generations `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
- Throughput as key requirement for network storage architecture `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
- Flexibility as key requirement for network storage architecture `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
- Manageability as key requirement for network storage architecture `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
- New high-data-volume applications will trigger storage architecture failures `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
- AWS S3 launched 2006 extending network storage to cloud scale; validates server-independent storage model `[ps=-1]` — [[study-1997-network-storage--obtaining-the-payo-3bdc3d]]
