---
title: "Internet Archive"
slug: "collection-Internet-Archive"
page_type: collection
tier: 1
study_count: 358
---


# Internet Archive


**358** studies, ~673 entity refs, ~1015 tech refs, ~4292 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Internet Archive")

SORT prescience_max DESC, pub_year DESC

```
