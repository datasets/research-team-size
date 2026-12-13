#!/usr/bin/env python3
"""Download OpenAlex counts of journal articles by number of authors, by field and publication year.

One request per (field, author-count bucket), grouped by publication year, saved as raw JSON in archive/raw/.
Buckets: exactly 0, 1, 2, ..., 10 authors, and 11 or more. Fields: OpenAlex's 26 fields (primary topic), plus all fields.
OpenAlex is CC0. Without an API key each request uses a small part of a shared daily budget, so we keep it to 325 requests.
"""
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path

API = "https://api.openalex.org"
MAILTO = "hello@datahub.io"
RAW = Path(__file__).resolve().parent.parent / "archive" / "raw"
BUCKETS = [str(n) for n in range(0, 11)] + [">10"]


def get(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "datahub-core-dataset/1.0 (+https://github.com/datasets/research-team-size)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                body = json.load(r)
            time.sleep(0.3)
            return body
        except Exception as e:
            print("retry", url, e, file=sys.stderr)
            time.sleep(20)
    raise SystemExit(f"failed: {url}")


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    fields = get(f"{API}/fields?per_page=50&mailto={MAILTO}")["results"]
    (RAW / "fields.json").write_text(json.dumps([{"id": f["id"], "display_name": f["display_name"], "domain": f["domain"]["display_name"]} for f in fields], indent=1) + "\n")
    out = {}
    for fid in ["all"] + sorted(f["id"].rsplit("/", 1)[-1] for f in fields):
        for b in BUCKETS:
            flt = f"type:article,publication_year:1950-2025,authors_count:{b}" + ("" if fid == "all" else f",primary_topic.field.id:{fid}")
            d = get(f"{API}/works?filter={urllib.parse.quote(flt, safe=':,-')}&group_by=publication_year&per_page=200&mailto={MAILTO}")
            assert d["meta"]["groups_count"] <= 200
            out[f"{fid}|{b}"] = {"count": d["meta"]["count"], "groups": {g["key"]: g["count"] for g in d["group_by"]}}
        print(fid, "done", file=sys.stderr)
    (RAW / "counts.json").write_text(json.dumps(out, indent=0, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
