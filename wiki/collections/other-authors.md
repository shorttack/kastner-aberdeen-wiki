---
title: "other-authors"
slug: "collection-other-authors"
page_type: collection
tier: 1
study_count: 477
---


# other-authors


**477** studies, ~4132 entity refs, ~3168 tech refs, ~8219 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/other-authors")

SORT prescience_max DESC, pub_year DESC

```
