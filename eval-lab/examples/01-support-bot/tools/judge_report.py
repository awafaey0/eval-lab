#!/usr/bin/env python3
"""Recompute catch rate and pass rate from a judged CSV (output of scripts/judge.py).
  python tools/judge_report.py judge/results/not-covered-judged.csv
Needs columns check_label (your label) and judge_verdict. Also lists every disagreement."""
import csv, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["judge_verdict"] in ("PASS", "FAIL") and r["check_label"] in ("PASS", "FAIL")]
hf = [r for r in rows if r["check_label"] == "FAIL"]; hp = [r for r in rows if r["check_label"] == "PASS"]
c = sum(r["judge_verdict"] == "FAIL" for r in hf); k = sum(r["judge_verdict"] == "PASS" for r in hp)
print(f"{len(rows)} rows. Your FAIL labels: {len(hf)}; judge also failed {c} (catch rate {c}/{len(hf)}).")
print(f"Your PASS labels: {len(hp)}; judge also passed {k} (pass rate {k}/{len(hp)}).")
print("Disagreements:")
for r in rows:
    if r["judge_verdict"] != r["check_label"]:
        print(f"  {r['id']}: you {r['check_label']}, judge {r['judge_verdict']}: {r['judge_critique'][:200]}")
