Single-author papers have gone from the norm to a minority in almost every field of research. In 1950 most articles in core journals had a single author: 64% in physics, 57% in medicine and 87% in mathematics. By 2025 those shares were 9%, 6% and 21%. The humanities are the exception: just over half of articles (53%) still have one author, down from 80%. This dataset counts articles by number of authors for every year from 1950 to 2025, overall and for 26 fields, from [OpenAlex](https://openalex.org/), the open catalogue of scholarly works.

## What stands out

- **Single authors are a minority in 25 of 26 fields.** In core journals their share fell from 63% of all articles in 1950 to 9% in 2025.
- **Chemistry, physics and medicine moved early**; mathematics, economics and computer science came later. By 1980 single authors wrote 12% of chemistry articles, 32% in physics and 27% in medicine, against 67% in mathematics. In 2000 just over half of economics articles (52%) still had one author; in 2025 it was 22%.
- **The humanities started late.** The single-author share was still 73% in 2010, little changed from 78% in 1970; by 2025 it was 53%.
- **Big teams are now common.** One medical article in six (17%) has more than ten authors, and one in five in immunology and in biochemistry and genetics.

These figures are for core journals. The full catalogue gives higher shares for single authors, because it files newsletters, trade papers and repository items as articles: see the caveats.

## Data

- `data/single-author-share-core.csv`: the share of single-author articles in core journals, for all fields and the five in the chart, one row per year (76 rows).
- `data/core-journals.csv`: for core journals, one row per field and year: articles with a recorded author, the share with one author and the share with eleven or more (2,052 rows).
- `data/team-size.csv`: the full catalogue, one row per field and year, 1950 to 2025 (2,052 rows): the number of articles, the share with one author, two or three, four to ten and eleven or more (among articles with at least one recorded author), the median number of authors, and the share with no author recorded.
- `data/single-author-share.csv`: the same shares in the full catalogue, one row per year (76 rows).
- `data/articles-by-authors.csv`: the underlying counts: articles by field, year and number of authors (0 to 10, and 11+) (24,624 rows).

"Articles" are records OpenAlex classifies as `type:article`; reviews, letters and other journal content have their own types. Fields are OpenAlex's 26 fields, assigned by each article's primary topic. "All fields" includes articles without a primary topic, so it is slightly more than the sum of the fields.

## Caveats

- **The full catalogue overstates single authorship.** OpenAlex files newsletters, trade papers, repository items and many small journals' back files as articles. In economics it puts single authors at 70% in 2000, against 52% in core journals and 56% in [Jones (2021)](https://doi.org/10.1257/jep.35.2.191); in medicine it shows a rise between 1990 and 2010 that core journals do not. Core journals are those on the CWTS Core sources list, as marked by OpenAlex; the list favours international, mostly English-language journals, which matters most for the humanities.
- **Treat 2025 in the full catalogue as provisional.** Its single-author share jumps in 2025 (physics from 12% to 16%) with no such jump in core journals. Use 2024 as its latest year.
- **Compare within a field.** The mix of fields in OpenAlex changes over time: in the full catalogue the all-fields share of single authors rises from 42% in 1990 to 48% in 2010, partly because mostly single-author fields such as the humanities make up a larger share of articles in those years and partly because of the non-journal items described above. In core journals it falls, from 28% to 18%. OpenAlex's coverage and its classification of topics also change.
- **Author counts are recorded authorships**, from OpenAlex's metadata, and can include organisations as authors; they do not count everyone who did the research. Partly missing bylines can make an article look single-authored. About 2% of recent articles (11% of those from 1950) have no author recorded and are left out of the shares.
- Counts for 2025 may still grow a little as OpenAlex indexes late records.

## Source and licence

OpenAlex works API (OurResearch), queried on 13 December 2026: articles (`type:article`) published 1950-2025, counted by `authors_count` and grouped by publication year, overall and by primary-topic field. Normalised extracts of the API responses are in `archive/raw/`. The core-journal counts were queried on 26 December 2026.

Licence: OpenAlex data is released under [CC0](https://openalex.org/transparency) (public domain); please cite OpenAlex (Priem, Piwowar and Orr 2022, [arXiv:2205.01833](https://arxiv.org/abs/2205.01833)).

## Upkeep

Frozen snapshot, retrieved on 13 December 2026 (core journals on 26 December). `scripts/fetch.py` repeats the 325 API requests, `scripts/fetch_core.py` the 81 for core journals, and `scripts/build.py` rebuilds the tables with checks.
