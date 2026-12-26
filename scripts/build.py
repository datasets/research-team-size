#!/usr/bin/env python3
"""Build data/ from the OpenAlex counts in archive/raw/ (see scripts/fetch.py)."""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "archive" / "raw", ROOT / "data"
FIRST, LAST = 1950, 2025
BUCKETS = [str(n) for n in range(0, 11)] + [">10"]
LABEL = {b: b for b in BUCKETS} | {">10": "11+"}
# Fields drawn in the chart (OpenAlex field ids), with short names for the chart table.
CHART = [("all", "all_fields"), ("31", "physics"), ("27", "medicine"), ("26", "mathematics"), ("20", "economics"), ("12", "arts_humanities")]

counts = json.loads((RAW / "counts.json").read_text())
fields = json.loads((RAW / "fields.json").read_text())
names = {f["id"].rsplit("/", 1)[-1]: (f["display_name"], f["domain"]) for f in fields} | {"all": ("All fields", "")}
order = ["all"] + sorted((k for k in names if k != "all"), key=lambda k: names[k][0])
assert len(order) == 27


def write(name, fieldnames, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def pct(a, b):
    return round(100 * a / b, 1) if b else ""


long, summary, solo = [], [], {}
for fid in order:
    name, domain = names[fid]
    for y in range(FIRST, LAST + 1):
        n = {b: counts[f"{fid}|{b}"]["groups"].get(str(y), 0) for b in BUCKETS}
        for b in BUCKETS:
            long.append(dict(field=name, year=y, authors=LABEL[b], articles=n[b]))
        known = sum(n[b] for b in BUCKETS[1:])
        # Median number of authors among articles with author data: the middle article, or the mean of the
        # two middle articles when the count is even; "11+" when the median falls in the open bucket.
        def nth(k):  # number of authors of the k-th article (1-based) in order of team size
            run = 0
            for b in BUCKETS[1:]:
                run += n[b]
                if run >= k:
                    return b
        median = ""
        if known:
            lo, hi = nth((known + 1) // 2), nth(known // 2 + 1)
            if ">10" in (lo, hi):
                median = "11+"
            else:
                m = (int(lo) + int(hi)) / 2
                median = str(int(m)) if m == int(m) else str(m)
        row = dict(field=name, domain=domain, year=y, articles=known + n["0"], articles_with_authors=known,
                   one_author_pct=pct(n["1"], known), two_or_three_pct=pct(n["2"] + n["3"], known),
                   four_to_ten_pct=pct(sum(n[str(k)] for k in range(4, 11)), known), eleven_plus_pct=pct(n[">10"], known),
                   median_authors=median, no_author_data_pct=pct(n["0"], known + n["0"]))
        summary.append(row)
        solo[(fid, y)] = row["one_author_pct"]

write("articles-by-authors.csv", ["field", "year", "authors", "articles"], long)
write("team-size.csv", list(summary[0]), summary)
chart = [dict(year=y, **{short: solo[(fid, y)] for fid, short in CHART}) for y in range(FIRST, LAST + 1)]
write("single-author-share.csv", ["year"] + [s for _, s in CHART], chart)

# Core journals only (OpenAlex is_core; see scripts/fetch_core.py): the full catalogue also holds newsletters, repository
# items and trade papers filed as articles, which inflate single-author shares.
core = json.loads((RAW / "counts-core.json").read_text())
crow, csolo = [], {}
for fid in order:
    for y in range(FIRST, LAST + 1):
        known, one, big = (core[f"{fid}|{b}"]["groups"].get(str(y), 0) for b in (">0", "1", ">10"))
        assert known >= one + big and known <= sum(counts[f"{fid}|{b}"]["groups"].get(str(y), 0) for b in BUCKETS[1:]) * 1.05, (fid, y)
        crow.append(dict(field=names[fid][0], year=y, articles_with_authors=known, one_author_pct=pct(one, known), eleven_plus_pct=pct(big, known)))
        csolo[(fid, y)] = pct(one, known)
write("core-journals.csv", list(crow[0]), crow)
write("single-author-share-core.csv", ["year"] + [s for _, s in CHART], [dict(year=y, **{short: csolo[(fid, y)] for fid, short in CHART}) for y in range(FIRST, LAST + 1)])

# Checks: every bucket's yearly groups add up to the bucket total, fields add up to roughly "all"
# (works without a primary topic are in "all" only), shares add up to 100.
for key, v in counts.items():
    assert sum(v["groups"].values()) == v["count"], key
for y in range(FIRST, LAST + 1):
    a = sum(counts[f"all|{b}"]["groups"].get(str(y), 0) for b in BUCKETS)
    f = sum(counts[f"{fid}|{b}"]["groups"].get(str(y), 0) for fid in order[1:] for b in BUCKETS)
    assert f <= a, (y, f, a)
for r in summary:
    if r["articles_with_authors"] >= 100:
        s = r["one_author_pct"] + r["two_or_three_pct"] + r["four_to_ten_pct"] + r["eleven_plus_pct"]
        assert abs(s - 100) < 0.3, r
print(f"ok: {len(long)} count rows, {len(summary)} field-years, {len(chart)} chart rows")
