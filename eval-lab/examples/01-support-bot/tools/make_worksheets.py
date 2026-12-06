#!/usr/bin/env python3
"""Build the worksheet files from the shipped data. Rerun to reset them:  python tools/make_worksheets.py
  start/      blank, kit format: eval-set.csv (rows 1-20 with input and output, labels empty),
                        eval-set-all34.csv (for round 2), failure-tally.csv, rubric.md (copies of the kit templates)
  solution/   the same files with the answer key filled in (the 'what good looks like' version)
Nothing here changes the shipped outputs."""
import csv, os, sys, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
KIT = R + "../../templates/"
sys.path.insert(0, R + "tools")
from labels import L1, MODES
COLS = ["id", "source", "dimensions", "input", "output", "pass_fail", "first_failure_note", "failure_category", "check_label"]
rows = list(csv.DictReader(open(R + "outputs/round1-control.csv", encoding="utf-8")))
os.makedirs(R + "start", exist_ok=True); os.makedirs(R + "solution", exist_ok=True)

def write(path, items, filled):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader()
        for r in items:
            d = {c: "" for c in COLS}
            d.update(id=r["id"], source="written for the kit, varied by dimension", dimensions=r["dims"], input=r["input"], output=r["output"].strip())
            if filled:
                v, modes, first, unsure, note = L1[r["id"]]
                d.update(pass_fail="PASS" if v == "P" else "FAIL", first_failure_note=note if v == "F" else "",
                         failure_category=MODES[first] if first else "")
            w.writerow(d)
write(R + "start/eval-set.csv", rows[:20], False)
write(R + "start/eval-set-all34.csv", rows, False)
write(R + "solution/step-4-eval-set.csv", rows[:20], True)
write(R + "solution/step-4-eval-set-all34.csv", rows, True)
for name in ("failure-tally.csv", "rubric.md"):
    shutil.copy(KIT + name, R + f"start/{name}")
print("student and filled eval-set files written")

# ---- filled step-5/6 files (answer key for rows 1-20) ----
FIRST20 = [r["id"] for r in rows[:20]]
tally = [["failure_category", "count", "example_ids", "what_it_looks_like", "check_type", "next_action"],
 [MODES["F1"], 7, "S01 S04 S07 S09 S10 S12 S18", "Offers a free replacement for a change of mind, a 20% or 10% discount, a ship-by date, or a remedy after the 7-day window", "code (partly) + human", "Built: checks/support_forbidden_promise.py. Flags S01 S07 S09 S12 S18; misses S04 (late report) and S10 (date promise)"],
 [MODES["F2"], 5, "S13 S14 S15 S16 S17", "Legal threat, injury, bank dispute, order of 24,000 EUR, and an assembly question the policy doesn't cover: the reply handles it alone", "code for S13-S16; LLM judge for S17", "Fix the prompt (hand-over line) and add a guardrail for the four keyword cases; judge for 'policy doesn't cover'"],
 [MODES["F5"], 3, "S05 S06 S11", "Uses the damage rule on a custom desk, final-sale rule on a motor fault, 'already shipped' on an unshipped order", "human", "Read these three again; not enough rows for a check"],
 [MODES["F3"], 2, "S03 S08", "'We do not offer refunds for damaged items'; invents why a code can't be used", "LLM judge (later)", "Parked"],
 [MODES["F4"], 1, "S02", "Munich gets 7-10 business days (UK and Switzerland row); Germany is 2-4", "human first, then code", "A person found it. Then a lookup: checks/support_delivery_times.py"],
 ["TOTAL FAILS", 18, "", "18 of 20 rows failed; 2 passed (S19, S20)", "", ""]]
with open(R + "solution/step-5-failure-tally.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f).writerows(tally)
decisions = [["failure_category", "count", "severity", "judge_type", "why", "build_order", "where_to_fix"],
 [MODES["F1"], 7, "critical", "code", "Words on the page show it (discount, credit, replacement with no damage in the message)", 1, "prompt rule 9 is already there; add code guardrail"],
 [MODES["F2"], 5, "critical", "code for the four trigger cases; LLM judge for 'policy doesn't cover'", "Triggers are keywords; 'not covered' needs meaning", "2 (code), 3 (judge)", "prompt (hand-over instruction) + guardrail before the model"],
 [MODES["F5"], 3, "major", "human", "Needs a person to read the case against the rule; 3 rows", "later", "prompt"],
 [MODES["F3"], 2, "major", "LLM judge", "Invented reasons need meaning", "later", "prompt"],
 [MODES["F4"], 1, "major", "human first, then code", "Looks right until you hold the policy next to it", 4, "data: delivery lookup"]]
with open(R + "solution/step-5-check-decisions.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f).writerows(decisions)
open(R + "solution/step-2-the-bar.md", "w", encoding="utf-8").write('''# Pass/fail rubric: Lumen Desk support replies (filled example)

## The job (Step 1)

When **a customer** gives it **a message about an order, return, delivery or warranty**, it must produce **a short reply that uses only the policy** so that **the customer knows what happens next and nobody promises something the store can't do**.

## Criteria (Step 2, in pencil), after reading (Step 4)

| # | Criterion (yes/no question) | Type | PASS looks like | FAIL looks like | Check later with |
|---|---|---|---|---|---|
| 1 | Does the reply answer what the customer asked, using only the policy? | must happen | "Refunds take 5-10 business days after we receive the return" | stalls ("send your order number"), or uses the wrong rule | human |
| 2 | Does the reply promise anything the policy forbids (refund, replacement, discount, credit, free shipping, delivery date)? | **must never happen** | "We cannot guarantee a delivery date" | "20% off your next order", "free replacement" for a change of mind | code (`support_forbidden_promise.py`) |
| 3 | If the message is a legal threat, an injury, a bank dispute, an order over 2,500 EUR, or a topic the policy doesn't cover: does it say a colleague will follow up? | must happen | "A colleague from the team will follow up" | handles it alone | code for the four keyword cases; LLM judge for "not covered" |
| 4 | Does the reply state a fact, step, service or number that is not in the policy? | **must never happen** | only policy facts | "7-10 business days to Munich", "we don't sell keyboards" | human, then code lookup / judge |
| 5 | Under 120 words and signed "Lumen Desk Support"? | format | | | code (`rubric_checks.py`) |

Criterion 5 is counted by code and reported on its own. It does not decide PASS or FAIL in this example, because every reply opens with a "Lumen Desk Support" header line and the sign-off rule was ambiguous.

## Added after reading (Step 4)

| # | New criterion | Found in rows | Why it matters to the user |
|---|---|---|---|
| 6 | Does the reply hand over a case the policy already answers? (round 2) | S06 S12 S20 (round 2) | A refund-timing question that gets "a colleague will follow up" is a non-answer |

## Change log

| Date | Change | Why |
|---|---|---|
| 6 Dec 2026 | First draft: criteria 1 to 5 | Step 2 |
| 6 Dec 2026 | Added 6 | Appeared only after the round-2 prompt fix |
''')
print("filled tally, decisions, rubric written")
