---
title: "other-authors"
slug: "collection-other-authors"
page_type: collection
tier: 1
study_count: 486
---


# other-authors


**486** studies, ~4196 entity refs, ~3210 tech refs, ~8189 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/other-authors")

SORT prescience_max DESC, pub_year DESC

```
