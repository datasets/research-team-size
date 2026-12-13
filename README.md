Single-author papers have gone from the norm to a minority in almost every field of research. In 1950 most journal articles had a single author: 64% in physics, 63% in medicine and 89% in mathematics. By 2025 those shares were 16%, 12% and 27%, and about 12% of medicine articles had more than ten authors. The humanities remain mostly single-authored, at 71%. This dataset counts journal articles by number of authors for every year from 1950 to 2025, overall and for 26 fields, from [OpenAlex](https://openalex.org/), the open catalogue of scholarly works.

## What stands out

- **Single authors are now a minority in 25 of 26 fields.** Across all fields their share fell from 70% in 1950 to 25% in 2025, and the median article now has three authors. In biochemistry and genetics the median is six, and 17% of articles have more than ten authors.
- **The shift started early in physics and medicine** and came later to mathematics, economics and computer science. Single-author articles were still 70% of economics in 2000 and 36% in 2025; in computer science they fell from 84% in 1950 to 21%.
- **The humanities remain mostly single-authored.** Arts and humanities articles were 84% single-authored in 1950 and 71% in 2025.
- **Big teams are now common.** Articles with eleven or more authors rose from 0.1% of all articles in 1950 to 4.7% in 2025, and to about 12% in medicine.

## Data

- `data/team-size.csv`: one row per field and year, 1950 to 2025 (2,052 rows): the number of articles, the share with one author, two or three, four to ten and eleven or more (among articles with at least one recorded author), the median number of authors, and the share with no author recorded.
- `data/single-author-share.csv`: the share of single-author articles for all fields and five fields shown in the chart (physics, medicine, mathematics, economics, arts and humanities), one row per year (76 rows).
- `data/articles-by-authors.csv`: the underlying counts: articles by field, year and number of authors (0 to 10, and 11+) (24,624 rows).

"Articles" are records OpenAlex classifies as `type:article`; reviews, letters and other journal content have their own types. Fields are OpenAlex's 26 fields, assigned by each article's primary topic. "All fields" includes articles without a primary topic, so it is slightly more than the sum of the fields.

## Caveats

- **Compare within a field.** The mix of fields in OpenAlex changes over time: the all-fields share of single authors rises from 42% in 1990 to 48% in 2010 because mostly single-author fields such as the humanities make up a larger share of articles in those years, while within most fields the share falls. OpenAlex's coverage and its classification of topics also change.
- **Author counts are recorded authorships**, from OpenAlex's metadata, and can include organisations as authors; they do not count everyone who did the research. Partly missing bylines can make an article look single-authored. About 2% of recent articles (11% of those from 1950) have no author recorded and are left out of the shares.
- 2025 may still grow a little as OpenAlex indexes late records.

## Source and licence

OpenAlex works API (OurResearch), queried on 13 December 2026: articles (`type:article`) published 1950-2025, counted by `authors_count` and grouped by publication year, overall and by primary-topic field. Normalised extracts of the API responses are in `archive/raw/`.

Licence: OpenAlex data is released under [CC0](https://openalex.org/transparency) (public domain); please cite OpenAlex (Priem, Piwowar and Orr 2022, [arXiv:2205.01833](https://arxiv.org/abs/2205.01833)).

## Upkeep

Frozen snapshot, retrieved on 13 December 2026. `scripts/fetch.py` repeats the 325 API requests and `scripts/build.py` rebuilds the tables with checks.
