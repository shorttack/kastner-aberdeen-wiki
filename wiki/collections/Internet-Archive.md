---
title: "Internet Archive"
slug: "collection-Internet-Archive"
page_type: collection
tier: 1
study_count: 346
---


# Internet Archive


**346** studies, ~627 entity refs, ~918 tech refs, ~3898 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Internet Archive")

SORT prescience_max DESC, pub_year DESC

```
