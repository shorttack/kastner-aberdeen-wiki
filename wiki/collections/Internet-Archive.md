---
title: "Internet Archive"
slug: "collection-Internet-Archive"
page_type: collection
tier: 1
study_count: 352
---


# Internet Archive


**352** studies, ~646 entity refs, ~958 tech refs, ~4085 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Internet Archive")

SORT prescience_max DESC, pub_year DESC

```
