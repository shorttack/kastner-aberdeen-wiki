---
title: "aberdeen-group-inc"
slug: "collection-aberdeen-group-inc"
page_type: collection
tier: 1
study_count: 28
---


# aberdeen-group-inc


**28** studies, ~620 entity refs, ~411 tech refs, ~663 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/aberdeen-group-inc")

SORT prescience_max DESC, pub_year DESC

```
