# ⚠️ Spoilers: the answer key

Do the exercise first: [`../exercise/EXERCISE.md`](../exercise/EXERCISE.md). `score.py` reads these files for you, so you never need to open them.

| File | What's in it |
|---|---|
| `support-answers.csv`, `extract-answers.csv`, `meeting-answers.csv` | One row per output: `label` (pass/fail), `bucket`, `reason` (the first thing that went wrong), `worked_solution` (case file, if featured), `review_status` |
| `extract-reference-fields.csv` | The values we expected for each invoice, written before any model output was seen |

All labels are **draft labels, pending Wafaey review**. Borderline rows say so in the reason. Disagree? Open an issue with the id and your reasoning.
