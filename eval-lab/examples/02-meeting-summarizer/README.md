# Worked example: a meeting summarizer (illustrative)

> **Illustrative.** A made-up product with made-up transcripts and numbers. It shows what each file looks like after the 30 minutes, so you can copy the shape onto your own idea.

## The 30 minutes, filled in

**Step 1, the job (3 min).** When a PM pastes a meeting transcript, it must produce decisions, action items with owners and open questions, so that someone who missed the meeting knows what to do on Monday.

**Step 2, draft criteria (4 min).** See [`rubric.md`](rubric.md). Four criteria at first: every decision captured, nothing invented (must never happen), every action item has a real owner, three required sections (code-checkable).

**Step 3, inputs (6 min).** 20 transcripts in [`eval-set.csv`](eval-set.csv): 8 "real" (marked `real`) and 12 realistic ones, mixed across three dimensions: meeting type (standup, planning, customer call), size (2 speakers or 5+), and language (English or mixed Arabic-English).

**Step 4, reading (12 min).** 12 PASS, 8 FAIL. Each fail has a one-line `first_failure_note`. One failure wasn't on the list: open questions written up as decisions ("maybe Q1?" became "Launch in Q1"). It became criterion 5.

**Step 5, count and check (5 min).** See [`failure-tally.csv`](failure-tally.csv):

| Failure | Count | Check |
|---|---|---|
| Open question reported as a decision | 4 | LLM judge: [`judge-criterion.md`](judge-criterion.md) |
| Owner invented or wrong | 2 | Code: owner must be a speaker ([`code_checks.py`](code_checks.py)) |
| Missed a decision | 1 | Watch it next round |
| Wrong format (missing a section) | 1 | Code: three headings ([`code_checks.py`](code_checks.py)) |

## Run it

From the repo root:

```bash
# Code checks: should flag rows 9 and 18 (owners) and 20 (format)
python eval-lab/examples/02-meeting-summarizer/code_checks.py

# Judge, dry run: tests the plumbing with mock verdicts, no API key needed
python eval-lab/scripts/judge.py \
  --input eval-lab/examples/02-meeting-summarizer/eval-set.csv \
  --criterion-file eval-lab/examples/02-meeting-summarizer/judge-criterion.md \
  --dry-run

# Judge, for real (any OpenAI-compatible provider)
pip install -r eval-lab/scripts/requirements.txt
export OPENAI_API_KEY=...          # your provider's key
export OPENAI_BASE_URL=...         # optional, for non-OpenAI providers
python eval-lab/scripts/judge.py \
  --input eval-lab/examples/02-meeting-summarizer/eval-set.csv \
  --criterion-file eval-lab/examples/02-meeting-summarizer/judge-criterion.md \
  --model <your-model>
```

The judge compares its verdicts with the `check_label` column (your own PASS/FAIL for criterion 5) and prints how many of your fails it caught and how many of your passes it kept. With only 4 fails labeled, that's a first look. Read every disagreement, then keep labeling.

## Columns in `eval-set.csv`

| Column | What goes in it |
|---|---|
| `id` | Row number |
| `source` | `real` or `realistic` |
| `dimensions` | The mix this row covers, e.g. `planning \| 5 speakers \| English` |
| `input` | What the user gave the AI |
| `output` | What the AI produced |
| `pass_fail` | Your verdict across all criteria |
| `first_failure_note` | One plain sentence about the first thing that went wrong |
| `failure_category` | The bucket from Step 5 |
| `check_label` | Your PASS/FAIL for the one criterion you're automating (here: criterion 5) |
