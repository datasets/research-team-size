#!/usr/bin/env python3
"""Download OpenAlex counts for core journals only (sources on the CWTS Core list, OpenAlex `is_core`).

Three requests per field, grouped by publication year: articles with any author, with one, and with eleven or more.
Saved as archive/raw/counts-core.json, which scripts/build.py reads.
"""
import json, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAW = Path(__file__).resolve().parent.parent / "archive" / "raw"
fields = [f["id"].rsplit("/", 1)[-1] for f in json.loads((RAW / "fields.json").read_text())]


def get(job):
    fid, b = job
    flt = f"type:article,publication_year:1950-2025,primary_location.source.is_core:true,authors_count:{b}" + ("" if fid == "all" else f",primary_topic.field.id:{fid}")
    url = f"https://api.openalex.org/works?filter={urllib.parse.quote(flt, safe=':,-')}&group_by=publication_year&per_page=200"
    req = urllib.request.Request(url, headers={"User-Agent": "DataHub (datahub.io)"})
    with urllib.request.urlopen(req, timeout=90) as r:
        d = json.load(r)
    return f"{fid}|{b}", {"count": d["meta"]["count"], "groups": {g["key"]: g["count"] for g in d["group_by"]}}


with ThreadPoolExecutor(4) as pool:
    out = dict(pool.map(get, [(f, b) for f in ["all"] + sorted(fields) for b in (">0", "1", ">10")]))
(RAW / "counts-core.json").write_text(json.dumps(out, indent=0, sort_keys=True) + "\n")
print(len(out), "series")
