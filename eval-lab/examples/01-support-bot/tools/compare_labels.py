#!/usr/bin/env python3
"""Compare your pass_fail labels with the answer key (rows 1-20 or all 34).
  python tools/compare_labels.py my-work/eval-set.csv
Prints agreement, and every row where you differ, with my note. 'unsure' rows are the ones I found borderline.
Disagreeing is fine: the key is one agent's reading. Read the row, then decide who is right."""
import csv, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
key = {r["id"]: r for r in csv.DictReader(open(R + "solution/answer-key/labels-round1.csv", encoding="utf-8"))}
mine = {r["id"]: r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if r.get("pass_fail", "").strip()}
diff = [(i, mine[i]["pass_fail"].strip().upper(), key[i]) for i in mine if i in key and mine[i]["pass_fail"].strip().upper() != key[i]["pass_fail"]]
print(f"You labelled {len(mine)} rows. You agree with the key on {len(mine)-len(diff)}.")
for i, v, k in diff:
    print(f"  {i}: you {v}, key {k['pass_fail']}{' (key unsure)' if k['unsure'] else ''}: {k['note']}")
