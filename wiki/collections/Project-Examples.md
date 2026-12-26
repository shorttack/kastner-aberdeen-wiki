---
title: "Project Examples"
slug: "collection-Project-Examples"
page_type: collection
tier: 1
study_count: 44
---


# Project Examples


**44** studies, ~420 entity refs, ~389 tech refs, ~1302 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Project Examples")

SORT prescience_max DESC, pub_year DESC

```
