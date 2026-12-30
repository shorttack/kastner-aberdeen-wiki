---
title: "Computer History Museum"
slug: "collection-Computer-History-Museum"
page_type: collection
tier: 1
study_count: 2
---


# Computer History Museum


**2** studies, ~11 entity refs, ~11 tech refs, ~61 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Computer History Museum")

SORT prescience_max DESC, pub_year DESC

```
