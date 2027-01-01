---
title: "Internet Archive"
slug: "collection-Internet-Archive"
page_type: collection
tier: 1
study_count: 360
---


# Internet Archive


**360** studies, ~677 entity refs, ~1022 tech refs, ~4343 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Internet Archive")

SORT prescience_max DESC, pub_year DESC

```
