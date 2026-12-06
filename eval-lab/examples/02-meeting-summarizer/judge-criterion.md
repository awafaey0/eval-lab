# Judge criterion: open question reported as a decision

The top failure in the illustrative meeting-summarizer example (4 of 8 fails). It needs judgment, so it gets one narrow judge. `eval-lab/scripts/judge.py --criterion-file` reads the text under "## Criterion".

## Criterion

Every item listed under "Decisions" in the OUTPUT was actually decided in the INPUT transcript.

FAIL if the OUTPUT presents anything as decided that the transcript leaves open, for example:
- the speakers say "maybe", "we're considering", "depends on", "let's revisit" or "let's park it", or
- the choice is explicitly deferred to a later meeting or to someone else's answer.

PASS if every listed decision was clearly agreed in the transcript, or if the Decisions section says "None" and nothing was decided.
Judge ONLY this. Ignore owners, format, tone and missing items.

## Notes

- Your labels for this criterion are in the `check_label` column of `eval-set.csv` (4 FAIL, 16 PASS).
- 20 labels is a start, not a calibration set. Keep labeling until you have roughly 50 fails and 50 passes, keep some aside that you never tune on, and check the judge against them.
