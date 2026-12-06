#!/usr/bin/env python3
"""Write checks/README.md and checks/judge-results/README.md from the actual check runs."""
import csv, importlib, pathlib, sys
FF = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FF / "checks")); sys.path.insert(0, str(FF / "tools"))
from run_checks import CASE_CHECKS
from labels import FEATURED

def load(task):
    rows = list(csv.DictReader(open(FF / "exercise" / f"{task}.csv", encoding="utf-8")))
    gold = {r["id"]: r for r in csv.DictReader(open(FF / "answers" / f"{task}-answers.csv", encoding="utf-8"))}
    return rows, gold

case_no = {rid: n for n, rid, _ in FEATURED}
names = sorted(p.stem for p in (FF / "checks").glob("*.py") if not p.stem.startswith(("_", "run_")))
lines = ["| Check | Task | Flagged | Real fails | False alarms | Written for | Flags its case? |", "|---|---|---|---|---|---|---|"]
for name in names:
    mod = importlib.import_module(name)
    rows, gold = load(mod.TASK)
    flagged = [r["id"] for r in rows if mod.flags(r["input"], r["output"])]
    tp = [i for i in flagged if gold[i]["label"] == "fail"]; fp = [i for i in flagged if gold[i]["label"] == "pass"]
    cases = [c for c, n in CASE_CHECKS.items() if n == name]
    ok = all(c in flagged for c in cases)
    lines.append(f"| [`{name}.py`]({name}.py) | {mod.TASK} | {len(flagged)} ({', '.join(flagged)}) | {len(tp)} | {len(fp)}{(' (' + ', '.join(fp) + ')') if fp else ''} | "
                 f"{', '.join(f'case {case_no[c]:02d} ({c})' for c in cases)} | {'yes' if ok else 'NO'} |")

judges = [("judge-uncovered-question", "support", "S26"), ("judge-opposite-of-agreed", "meeting", "M29"), ("judge-brainstorm-became-plan", "meeting", "M04")]
jl = ["| Judge prompt | Judge model | Task | Flagged | Real fails | False alarms on passing outputs | Flags its case? |", "|---|---|---|---|---|---|---|"]
for name, task, case in judges:
    rows, gold = load(task)
    npass = sum(g["label"] == "pass" for g in gold.values())
    for ver, model, path, md in (("v1", "Qwen2.5-7B", f"{name}-v1-qwen7b.csv", f"{name}-v1.md"),
                                 ("v3", "Qwen2.5-7B", f"{name}-v3-qwen7b.csv", f"{name}.md"),
                                 ("v3", "Qwen2.5-14B", f"{name}.csv", f"{name}.md")):
        path = FF / "checks/judge-results" / path
        if not path.exists():
            continue
        vs = list(csv.DictReader(open(path, encoding="utf-8")))
        flagged = [r["id"] for r in vs if r["judge_verdict"] == "FAIL"]
        tp = [i for i in flagged if gold[i]["label"] == "fail"]; fp = [i for i in flagged if gold[i]["label"] == "pass"]
        jl.append(f"| [`{md}`](../{md}) {ver} | {model} | {task} | {len(flagged)} of {len(vs)} | {len(tp)} | {len(fp)} of {npass}{(' (' + ', '.join(fp) + ')') if fp else ''} | {'yes' if case in flagged else 'no'} ({case}) |")

(FF / "checks" / "README.md").write_text(f"""# Checks

Each check is one narrow yes/no test aimed at one failure bucket. Code checks expose
`flags(input, output) -> bool` (True = the output fails) and use only the Python standard library.

```bash
python eval-lab/examples/03-fail-files/checks/run_checks.py            # every code check on all 94 outputs, vs the answer key
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_currency.py   # one check, full report
```

## Code checks: results on all 94 outputs

"Real fails" and "false alarms" are against the draft answer key. A check flagging a failing row for a different reason than the one it was written for still counts as a real fail here.

{chr(10).join(lines)}

These checks were written after reading the outputs, so they fit this data. Expect more false alarms on your own outputs. The heuristic ones (`meeting_owner_committed`, `meeting_missed_decision`) say so in their docstrings.

## Judge prompts

Three failures need meaning, not patterns, so they get a binary judge prompt for the kit's [`eval-lab/scripts/judge.py`](../../scripts/judge.py). Results: [`judge-results/README.md`](judge-results/README.md).
""", encoding="utf-8")

(FF / "checks" / "judge-results" / "README.md").write_text(f"""# Judge results

Final judge: Qwen2.5-14B-Instruct (Q4_K_M), served locally with llama-cpp-python, temperature 0, through `eval-lab/scripts/judge.py`. Run with [`../run_judges.sh`](../run_judges.sh). Earlier runs used Qwen2.5-7B-Instruct; their files end in `-qwen7b.csv`. See [`../../MODELS.md`](../../MODELS.md).

"Real fails" counts rows that fail for any reason in the answer key, so a judge can score real fails while still judging the wrong thing. The column to watch is false alarms on passing outputs.

{chr(10).join(jl)}

## What happened

1. **v1 prompts, 7B judge:** failed almost everything. The critiques showed why: the judge treated any problem it noticed (a wrong owner, a missing item, a reply that didn't quote the policy) as a failure of the one criterion it was given.
2. **v2 prompts** were phrased as questions ("does the output make up...?"). `judge.py` asks whether the output *meets* the criterion, so "yes" pointed the wrong way. We caught it before keeping results; it's a mistake worth knowing about.
3. **v3 prompts** state what a passing output does, give one failing example, and list what does *not* count. **The 7B judge still failed almost everything** and ignored the "doesn't count" list.
4. **Same v3 prompts, 14B judge:** better, not clean. No false alarms on the passing meeting summaries (0 of 3), but "judge-opposite-of-agreed" flagged 9 summaries while the key has exactly one reversal (M29). The other 8 are real failures of other kinds (swapped owners, invented tasks), so the judge is still partly judging the wrong thing. On support, it flagged 4 of the 8 passing replies. Same words, bigger judge, a clearly different result. Before you rewrite a judge prompt a fifth time, try a stronger judge model, and then read every disagreement anyway.
5. **Net:** the judge prompts do flag their own case (S26, M29, M04). Do not treat them as validated. They are worked examples of the loop, not finished evals. The code checks are the reliable part of this gallery.

That's the normal loop for a judge: run it, read every disagreement, tighten the prompt, run again. And don't trust it until it agrees with your labels on fails *and* passes. With 3 passing meeting summaries and 8 passing support replies, these numbers are a first look, not a calibration. Hamel Husain and Shreya Shankar suggest at least 50 passing and 50 failing labels before you rely on a judge.
""", encoding="utf-8")
print("check reports written")
