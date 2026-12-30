---
title: "kastner-author"
slug: "collection-kastner-author"
page_type: collection
tier: 1
study_count: 334
---


# kastner-author


**334** studies, ~3664 entity refs, ~3128 tech refs, ~7966 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/kastner-author")

SORT prescience_max DESC, pub_year DESC

```
