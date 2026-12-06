# Your First Eval in 30 Minutes: worksheet

Set a 30-minute timer. Work on your own AI idea. Do one job only.
Files: `eval-lab/templates/rubric.md`, `eval-lab/templates/eval-set.csv`, `eval-lab/templates/failure-tally.csv`, `eval-lab/scripts/judge.py`.

| Step | Time | Clock |
|---|---|---|
| 1. Pick one job | 3 min | 0:00 to 0:03 |
| 2. Draft 3 to 5 pass/fail criteria, in pencil | 4 min | 0:03 to 0:07 |
| 3. Collect 20 inputs | 6 min | 0:07 to 0:13 |
| 4. Run all 20, read every output | 12 min | 0:13 to 0:25 |
| 5. Count, turn the top failure into one check | 5 min | 0:25 to 0:30 |

---

## Step 1: Pick one job (3 min)

When ______________________ gives it ______________________,
it must produce ______________________
so that ______________________.

- [ ] It's one job, not "be helpful"
- [ ] It's the most frequent job, or the one that hurts most when it fails
- Still debating at minute 3? Pick the most frequent one.

## Step 2: Draft criteria, in pencil (4 min)

1. ______________________________________ ? (yes/no)
2. ______________________________________ ? (yes/no)
3. Must never happen: ______________________________________ ?
4. Code can check: ______________________________________ ?
5. (optional) ______________________________________ ?

- [ ] Each one is yes/no. No 1 to 5 scales.
- [ ] A stranger could answer it from one output

## Step 3: Collect 20 inputs (6 min)

Where from (tick what you used): [ ] logs  [ ] support inbox  [ ] user DMs  [ ] my own usage  [ ] written by me

If you wrote any, vary them across 2 or 3 dimensions:

| Dimension | Values |
|---|---|
| e.g. user type | new / power user |
| | |
| | |

- [ ] Inputs only, no expected answers
- [ ] Some everyday, some messy, some edge cases

## Step 4: Run and read (12 min)

For each row in `eval-set.csv`:
- [ ] `output`: paste what your AI produced
- [ ] `pass_fail`: PASS or FAIL (fails any criterion = FAIL)
- [ ] `first_failure_note`: one plain sentence on the first thing that went wrong
- [ ] New failure not on your list? Add it to the rubric

About 30 seconds per row. Read them yourself. No model pre-grading yet.

Rows read: ___ / 20     PASS: ___     FAIL: ___

## Step 5: Count and pick one check (5 min)

Group the notes into 3 to 6 buckets in `failure-tally.csv`.

Top failure: ______________________________ (___ of ___ fails)

What kind of check?
- [ ] Missing instruction: fix the prompt, rerun the 20
- [ ] Code can check it: write the assertion
- [ ] Needs judgment: one narrow judge, for this failure only

If it's a judge:
- [ ] Write the criterion as one yes/no question
- [ ] Fill `check_label` with your own PASS/FAIL for this criterion
- [ ] `python eval-lab/scripts/judge.py --input my-eval-set.csv --criterion "..." --dry-run` (then for real)
- [ ] Read every row where the judge disagrees with you

## After the 30 minutes

- [ ] Rerun the 20 on every prompt or model change
- [ ] Add every new failure you see in the wild as a row
- [ ] Keep labeling toward ~50 fails and ~50 passes before you trust a judge
- [ ] Next week: the next job
