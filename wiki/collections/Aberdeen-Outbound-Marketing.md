---
title: "Aberdeen Outbound Marketing"
slug: "collection-Aberdeen-Outbound-Marketing"
page_type: collection
tier: 1
study_count: 2
---


# Aberdeen Outbound Marketing


**2** studies, ~4 entity refs, ~0 tech refs, ~26 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Aberdeen Outbound Marketing")

SORT prescience_max DESC, pub_year DESC

```
