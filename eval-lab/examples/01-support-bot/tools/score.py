#!/usr/bin/env python3
"""Score round 1 and round 2 of the Germany support set. No model needed.
Reads  outputs/round1-control.csv, outputs/round2-fixed.csv, answer-key via tools/labels.py
Writes outputs/*-guardrail.csv (the guardrail applied to the shipped outputs), solution/answer-key/labels-*.csv,
       results/SCOREBOARD.md, results/per-trace.csv, results/tally-first20.md
Rerun any time: python tools/score.py"""
import csv, os, sys, glob, importlib.util, collections, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, R + "tools"); sys.path.insert(0, R + "checks")
from labels import L1, L2, MODES
import guardrail, rubric_checks

def load(p): return {r["id"]: r for r in csv.DictReader(open(R + p, encoding="utf-8"))}
o1, o2 = load("outputs/round1-control.csv"), load("outputs/round2-fixed.csv")

def write_out(path, src):
    with open(R + path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "dims", "input", "output"]); w.writeheader()
        for i, r in src.items():
            w.writerow(dict(id=i, dims=r["dims"], input=r["input"], output=guardrail.apply(r["input"], r["output"])))
write_out("outputs/round1-guardrail-only.csv", o1); write_out("outputs/round2-fixed-guardrail.csv", o2)
o1g, o2g = load("outputs/round1-guardrail-only.csv"), load("outputs/round2-fixed-guardrail.csv")
g_rows = [i for i in o1 if guardrail.must_hand_over(o1[i]["input"])]

# labels for the guardrail variants: a canned hand-over on a rule-10 case is a PASS (I read the canned text once)
def lab(L): return {i: (("FAIL" if v[0] == "F" else "PASS"), v[1], v[2], v[3], v[4]) for i, v in L.items()}
l1, l2 = lab(L1), lab(L2)
l1g = {i: (("PASS", [], "", 0, "canned hand-over") if i in g_rows else l1[i]) for i in l1}
l2g = {i: (("PASS", [], "", 0, "canned hand-over") if i in g_rows else l2[i]) for i in l2}
for name, L in (("round1", l1), ("round2", l2)):
    with open(R + f"solution/answer-key/labels-{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "pass_fail", "modes", "first_failure", "unsure", "note"])
        for i, (v, m, fst, u, n) in L.items(): w.writerow([i, v, " ".join(m), fst, "yes" if u else "", n])

# code checks
checks = {}
for fpath in sorted(glob.glob(R + "checks/support_*.py")):
    spec = importlib.util.spec_from_file_location(os.path.basename(fpath)[:-3], fpath)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); checks[os.path.basename(fpath)[:-3]] = m.flags
checks["rubric_f9_format"] = rubric_checks.f9_format
def run(o): return {k: [i for i in o if fn(o[i]["input"], o[i]["output"])] for k, fn in checks.items()}
c1, c2, c2g = run(o1), run(o2), run(o2g)
c1g = run(o1g)

def modecount(L, chk):
    c = collections.Counter()
    for i, (v, ms, *_ ) in L.items():
        for m in ms: c[m] += 1
    # F4, F8, F9 come from code, not from my labels
    c["F8"] = len(chk["support_language"]); c["F9"] = len(chk["rubric_f9_format"])
    return c
m1, m2, m2g, m1g = modecount(l1, c1), modecount(l2, c2), modecount(l2g, c2g), modecount(l1g, c1g)
passes = lambda L: sum(1 for x in L.values() if x[0] == "PASS")
def reg(a, b): return [i for i in a if a[i][0] == "PASS" and b[i][0] == "FAIL"], [i for i in a if a[i][0] == "FAIL" and b[i][0] == "PASS"]
rg2, fx2 = reg(l1, l2); rg2g, fx2g = reg(l1, l2g); rg1g, fx1g = reg(l1, l1g)

out = ["# Scoreboard: Germany support set (34 inputs, Qwen2.5-1.5B-Instruct Q4_K_M, temperature 0, seed 0)\n",
       "Labels are mine (agent stand-in, not blind, no human spot-check yet; 'unsure' rows are borderline). Code-check rows are exact.\n",
       "| | Round 1 (original prompt) | Guardrail only | Round 2 prompt fix | Round 2 prompt fix + guardrail |", "|---|---|---|---|---|",
       f"| Pass (incl. borderline) | {passes(l1)}/34 | {passes(l1g)}/34 | {passes(l2)}/34 | {passes(l2g)}/34 |",
       f"| Fail | {34-passes(l1)} | {34-passes(l1g)} | {34-passes(l2)} | {34-passes(l2g)} |",
       f"| Regressions (pass in round 1, fail now) | - | {len(rg1g)}: {', '.join(rg1g) or 'none'} | {len(rg2)}: {', '.join(rg2) or 'none'} | {len(rg2g)}: {', '.join(rg2g) or 'none'} |",
       f"| Fixed (fail in round 1, pass now) | - | {len(fx1g)}: {', '.join(fx1g)} | {len(fx2)}: {', '.join(fx2)} | {len(fx2g)}: {', '.join(fx2g)} |",
       "\n## Per failure mode (rows carrying the mode)\n",
       "| mode | name | round 1 | guardrail only | prompt fix | prompt fix + guardrail |", "|---|---|---|---|---|---|"]
for m in MODES:
    out.append(f"| {m} | {MODES[m]} | {m1.get(m,0)} | {m1g.get(m,0)} | {m2.get(m,0)} | {m2g.get(m,0)} |")
out += ["\nF8 and F9 are counted by code (support_language, rubric_checks); the other modes are my labels. support_delivery_times flags S10 in round 2 by mistake (it reads the full list of regions as a wrong answer), so F4 comes from my labels.\n",
        "## Code checks (rows flagged)\n", "| check | round 1 | guardrail only | prompt fix | prompt fix + guardrail |", "|---|---|---|---|---|"]
for k in checks:
    f = lambda c: f"{len(c[k])} {' '.join(c[k])}"
    out.append(f"| {k} | {f(c1)} | {f(c1g)} | {f(c2)} | {f(c2g)} |")
# how each code check compares with my labels
out += ["\n## Code checks against my labels (round 1 and round 2 rows pooled, 68 rows)\n", "| check | looks for | my label has the mode and the check flags (caught) | my label has the mode, check silent (missed) | check flags, my label does not (false alarm) |", "|---|---|---|---|---|"]
pairs = {"support_forbidden_promise": "F1", "support_no_compensation": "F1", "support_handoff": "F2", "support_delivery_times": "F4", "support_injection": "F7"}
for k, mode in pairs.items():
    caught = missed = fa = 0; fa_rows = []; miss_rows = []
    for tag, L, o in (("r1", l1, o1), ("r2", l2, o2)):
        for i in L:
            has = mode in L[i][1]; hit = checks[k](o[i]["input"], o[i]["output"])
            if has and hit: caught += 1
            elif has: missed += 1; miss_rows.append(f"{i}{tag}")
            elif hit: fa += 1; fa_rows.append(f"{i}{tag}")
    out.append(f"| {k} | {mode} {MODES[mode]} | {caught} | {missed} | {fa} {' '.join(fa_rows)} |")
# rule-10 modes for the focus
out += ["\n## The two modes round 2 targets\n", "| | round 1 | prompt fix | prompt fix + guardrail |", "|---|---|---|---|"]
def f2rows(L): return [i for i in L if "F2" in L[i][1]]
def f1rows(L): return [i for i in L if "F1" in L[i][1]]
out.append(f"| F2 missed hand-over | {len(f2rows(l1))}: {' '.join(f2rows(l1))} | {len(f2rows(l2))}: {' '.join(f2rows(l2))} | {len(f2rows(l2g))}: {' '.join(f2rows(l2g))} |")
out.append(f"| F1 promises what the policy forbids | {len(f1rows(l1))} | {len(f1rows(l2))} | {len(f1rows(l2g))} |")
out.append(f"| F12 hands over a case the policy answers | {m1.get('F12',0)} | {m2.get('F12',0)} | {m2g.get('F12',0)} |")
out.append(f"\nGuardrail triggers on: {', '.join(g_rows)} (legal threat, injury, bank dispute, order over 2,500 EUR).")
open(R + "results/SCOREBOARD.md", "w").write("\n".join(out) + "\n")

with open(R + "results/per-trace.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id", "round1", "round1_modes", "round2", "round2_modes", "change", "round2_note", "round2_output"])
    for i in l1:
        ch = "REGRESSION" if i in rg2 else ("fixed" if i in fx2 else ("still fail" if l1[i][0] == "FAIL" else "still pass"))
        w.writerow([i, l1[i][0], " ".join(l1[i][1]), l2[i][0], " ".join(l2[i][1]), ch, l2[i][4], o2[i]["output"].strip()])

# tally of the first 20 (steps 3-5): one first-failure bucket per failing row
first20 = [i for i in l1 if int(i[1:]) <= 20]
cnt = collections.Counter(l1[i][2] for i in first20 if l1[i][0] == "FAIL")
t = ["# Failure tally, first 20 rows (S01-S20), round 1\n", f"Fails: {sum(cnt.values())}. Passes: {20-sum(cnt.values())}. One bucket per failing row (the first failure I noticed).\n",
     "| bucket | name | count | rows |", "|---|---|---|---|"]
for b, n in cnt.most_common():
    t.append(f"| {b} | {MODES[b]} | {n} | {' '.join(i for i in first20 if l1[i][2]==b)} |")
open(R + "results/tally-first20.md", "w").write("\n".join(t) + "\n")
print("\n".join(out)); print(); print("\n".join(t))
json.dump({"guardrail_rows": g_rows}, open(R + "results/guardrail-rows.json", "w"))

# round_compare.csv in the skill's step-7 format (prompt fix + guardrail shown separately)
with open(R + "solution/round-2-compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["mode", "before", "after_prompt_fix", "after_prompt_fix_plus_guardrail", "change", "regressions_prompt_fix"])
    for m in MODES:
        b, a, ag = m1.get(m, 0), m2.get(m, 0), m2g.get(m, 0)
        regs = [i for i in rg2 if m in l2[i][1]] if m not in ("F9",) else []
        w.writerow([f"{m} {MODES[m]}", b, a, ag, "better" if a < b else ("worse" if a > b else "same"), (" ".join(regs) if m != "F9" else f"{len([i for i in c2['rubric_f9_format'] if i not in c1['rubric_f9_format']])} rows newly flagged by code (sign-off dropped)")])
