#!/usr/bin/env python3
"""Build exercise worksheets (no labels) and the answer key (labels) from data/raw-*.csv and tools/labels.py."""
import csv, pathlib, sys
FF = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FF / "tools"))
from labels import LABELS, BUCKETS, FEATURED
case_of = {i: f"cases/{n:02d}-{slug}.md" for n, i, slug in FEATURED}
for task in ("support", "extract", "meeting"):
    raw = list(csv.DictReader(open(FF / "data" / f"raw-{task}.csv", encoding="utf-8")))
    assert set(r["id"] for r in raw) == set(LABELS[task]), task
    with open(FF / "exercise" / f"{task}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "dims", "input", "output", "label", "reason", "bucket"])
        w.writeheader()
        for r in raw:
            w.writerow(dict(id=r["id"], dims=r["dims"], input=r["input"], output=r["output"], label="", reason="", bucket=""))
    with open(FF / "answers" / f"{task}-answers.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "label", "bucket", "bucket_name", "reason", "worked_solution", "review_status"])
        w.writeheader()
        for r in raw:
            lab, b, reason = LABELS[task][r["id"]]
            w.writerow(dict(id=r["id"], label=lab, bucket=b, bucket_name=BUCKETS[task].get(b, ""), reason=reason,
                            worked_solution=case_of.get(r["id"], ""), review_status="draft label, pending Wafaey review"))
    n = len(raw); fails = sum(LABELS[task][i][0] == "fail" for i in LABELS[task])
    print(f"{task}: {n} rows, {n-fails} pass, {fails} fail")
