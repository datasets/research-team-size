# Fact check: research-team-size

Claims to check: README lede, "What stands out", Data counts, Caveats, the `description`, and the view (title and end labels).

Rebuild: `python3 scripts/build.py` (must leave `data/` unchanged). Recompute every number from `data/*.csv` and check a few counts against the live API, e.g. `https://api.openalex.org/works?filter=type:article,publication_year:1950-2025,authors_count:1,primary_topic.field.id:31&group_by=publication_year` (counts drift slightly as OpenAlex updates).

Claims not in the data: OpenAlex licence (CC0, https://openalex.org/about or docs); that OpenAlex added many humanities and smaller journals in the 2000s (inferred from counts by field); Jones (2021), "The Rise of Research Teams", JEP 35(2).
