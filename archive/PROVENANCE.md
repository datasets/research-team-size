# Provenance

Retrieved 2026-12-13 by `scripts/fetch.py` from the OpenAlex API (`https://api.openalex.org`), no API key (each request costs a small part of a shared free daily budget; 325 requests in all), `mailto=hello@datahub.io`.

| File here | Request | Notes |
|---|---|---|
| `raw/fields.json` | `/fields?per_page=50` | OpenAlex's 26 fields: id, name, domain. |
| `raw/counts.json` (normalised extract: response metadata dropped, counts restructured) | `/works?filter=type:article,publication_year:1950-2025,authors_count:<n>[,primary_topic.field.id:<id>]&group_by=publication_year` for n = 0 to 10 and >10, for all works and each field | Key `<field id or all>|<n>`: total count and counts by publication year. |
| `raw/counts-core.json` | The same query with `primary_location.source.is_core:true`, for authors >0, 1 and >10 | Retrieved 2026-12-26 by `scripts/fetch_core.py`; 81 requests. |

## What the build does

`scripts/build.py` writes the counts in long form, computes shares (among articles with at least one recorded author) of articles with one, two or three, four to ten and eleven or more authors among articles with at least one author, the median number of authors (mean of the two middle articles when the count is even), and the share with no author recorded. Checks (the build stops if any fails): each request's yearly counts add up to its total; the 26 fields add up to no more than "all" in every year; shares add up to 100 where there are at least 100 articles.

## Licence

OpenAlex releases its data under CC0 (https://openalex.org/transparency). Citation: Priem, J., Piwowar, H., & Orr, R. (2022). OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts. arXiv:2205.01833.
