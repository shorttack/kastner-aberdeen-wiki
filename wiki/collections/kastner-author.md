---
title: "kastner-author"
slug: "collection-kastner-author"
page_type: collection
tier: 1
study_count: 343
---


# kastner-author


**343** studies, ~3712 entity refs, ~3195 tech refs, ~8104 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/kastner-author")

SORT prescience_max DESC, pub_year DESC

```
