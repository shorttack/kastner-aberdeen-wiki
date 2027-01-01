---
title: "Other web site"
slug: "collection-Other-web-site"
page_type: collection
tier: 1
study_count: 1
---


# Other web site


**1** studies, ~1 entity refs, ~8 tech refs, ~25 observations.


```dataview

TABLE prescience_max, prescience_mean, pub_year, author

FROM "studies"

WHERE contains(string(file.frontmatter.tags), "collection/Other web site")

SORT prescience_max DESC, pub_year DESC

```
