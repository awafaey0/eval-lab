#!/usr/bin/env python3
"""Embed the sample (Example 1) into annotator.html so it works offline from file:// (browsers block fetch there).

  python eval-lab/annotator/build_annotator.py

Reads   ../examples/01-support-bot/start/eval-set.csv      (the 20 rows you label in round 1, labels blank)
        ../examples/01-support-bot/data/policy.txt          (one click away in step 3 via 'Use the sample policy'; not attached silently)
        ../examples/01-support-bot/solution/step-4-eval-set.csv  (round 1 answer key, shown only after all 20 are read)
        ../examples/01-support-bot/outputs/round2-fixed.csv      (the rerun after the one prompt fix; same 20 ids + 14 more)
        ../examples/01-support-bot/solution/answer-key/labels-round2.csv  (round 2 answer key)
Writes  the JSON between the DEFAULT-DATA markers in annotator.html, and
        ../examples/01-support-bot/start/eval-set-round2.csv  (the round 2 file you download or load; first 20 rows)
        ../examples/01-support-bot/data/support-bot-round1.csv  (the 20 round 1 rows, the same file 'Download sample CSV' gives)
        ../examples/01-support-bot/data/support-bot-round2-after-prompt-fix.csv  (the same 20 ids after the prompt fix, the same file 'Download sample round 2 CSV' gives)
Nothing else changes. No new data: every number comes from files already in the exercise.
"""
import csv, json, re, sys
sys.dont_write_bytecode = True
from pathlib import Path

HERE = Path(__file__).resolve().parent
EX = HERE.parent / "examples" / "01-support-bot"
sys.path.insert(0, str(EX / "tools"))
from labels import MODES  # failure-mode names, same wording as the round 1 categories
html_path = HERE / "annotator.html"

with open(EX / "start" / "eval-set.csv", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    header = reader.fieldnames
    rows = [{"id": r["id"], "input": r["input"], "output": r["output"], "orig": r} for r in reader]
with open(EX / "solution" / "step-4-eval-set.csv", encoding="utf-8", newline="") as f:
    key = {r["id"]: {"pass_fail": r["pass_fail"], "note": r["first_failure_note"], "category": r["failure_category"]} for r in csv.DictReader(f)}

# ---- round 2: the same 20 inputs, rerun after the prompt fix (outputs/round2-fixed.csv)
with open(EX / "outputs" / "round2-fixed.csv", encoding="utf-8", newline="") as f:
    rerun = {r["id"]: r for r in csv.DictReader(f)}
with open(EX / "solution" / "answer-key" / "labels-round2.csv", encoding="utf-8", newline="") as f:
    key2 = {r["id"]: r for r in csv.DictReader(f)}
r2_header = list(header)
r2_rows = []
for r in rows:
    new = rerun[r["id"]]
    assert new["input"] == r["input"], "round 2 input differs from round 1 for " + r["id"]
    orig = dict(r["orig"], output=new["output"], pass_fail="", first_failure_note="", failure_category="", check_label="")
    r2_rows.append({"id": r["id"], "input": r["input"], "output": new["output"], "orig": orig})
for name in ("start/eval-set-round2.csv", "data/support-bot-round2-after-prompt-fix.csv"):
    with open(EX / name, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=r2_header, lineterminator="\r\n")
        w.writeheader()
        for r in r2_rows:
            w.writerow(r["orig"])
with open(EX / "data" / "support-bot-round1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=header, lineterminator="\r\n")
    w.writeheader()
    for r in rows:
        w.writerow(r["orig"])
def cat2(i):
    k = key2[i]
    return MODES[k["first_failure"]] if k["pass_fail"] == "FAIL" else ""
round2 = {
    "name": "support-bot rerun after the prompt fix (round 2, same 20 messages)",
    "header": r2_header,
    "rows": r2_rows,
    "answerKey": {r["id"]: {"pass_fail": key2[r["id"]]["pass_fail"], "note": key2[r["id"]]["note"], "category": cat2(r["id"])} for r in rows},
}

data = {
    "name": "Support bot sample (Example 1, round 1, first 20 rows)",
    "header": header,
    "rows": rows,
    "policy": (EX / "data" / "policy.txt").read_text(encoding="utf-8").strip(),
    "answerKey": {r["id"]: key[r["id"]] for r in rows},
    "round2": round2,
}
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = html_path.read_text(encoding="utf-8")
new = re.sub(r"(<!-- DEFAULT-DATA:START -->\n<script type=\"application/json\" id=\"default-data\">).*?(</script>\n<!-- DEFAULT-DATA:END -->)",
             lambda m: m.group(1) + blob + m.group(2), html, flags=re.S)
assert new != html or blob in html, "markers not found"
html_path.write_text(new, encoding="utf-8")
print(f"embedded {len(rows)} rows (+{len(r2_rows)} round 2 rows), {len(blob):,} bytes")
