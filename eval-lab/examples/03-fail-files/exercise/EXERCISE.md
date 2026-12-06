# The Fail Files exercise: one real eval, start to finish

You get 30-34 real outputs from a small model doing a real job. Your job is the 30-minute method from [Eval Lab](../../../README.md): define good, read every output, count the failures, turn the top one into a check, and run it. Then `score.py` tells you what you caught, what you missed and where your check fires wrongly.

**Time:** about 30-45 minutes per task (estimate, see the table below). **Needs:** a spreadsheet and Python 3.9+. No API key, no installs.

**Don't open `../answers/` or `../cases/` until you've scored.** They're the answer key and the worked solutions.

## Pick a task

| Task | File | Rows | What the model does | Est. time |
|---|---|---|---|---|
| Support reply bot | [`support.csv`](support.csv) | 34 | Answers customers of Lumen Desk, a made-up furniture store, using only an 11-rule policy | 40-45 min |
| Invoice extraction | [`extract.csv`](extract.csv) | 30 | Pulls 7 fields from invoice emails into JSON | 30-35 min |
| Meeting summary | [`meeting.csv`](meeting.csv) | 30 | Summarizes transcripts into Decisions, Action items, Open questions | 35-40 min |

Start with **support** if you build chat products, **extract** if you build pipelines, **meeting** if you build anything that summarizes. Some inputs mix Arabic and English, as real users do. If you don't read Arabic, label those rows as best you can or skip them; `score.py` only scores the rows you label.

The time estimates come from word counts (about 1,100-1,600 words to read in the first 20 rows, plus checking each one against the job), not from timed sessions with real people yet. Tell us how long it took you.

## Before you start

1. Copy the task file: `cp eval-lab/examples/03-fail-files/exercise/support.csv my_support.csv`, and open it in Google Sheets, Excel or Numbers. Keep it as CSV when you save.
2. Open the exact prompt the model got: [`../data/prompts.py`](../data/prompts.py). For support, the policy is in there too. You'll need it open the whole time.
3. Set a timer.

## Step 1. Understand the job (3 min)

The job is already picked for you (step 1 of the method). Write it in one sentence on the [30-minute worksheet](../../../templates/30-minute-worksheet.md):

> When **[user]** gives it **[input]**, it must produce **[output]** so that **[the user can do X]**.

## Step 2. Draft 3 to 5 pass/fail criteria, in pencil (4 min)

Yes/no questions a stranger could answer from one output. Include one "must never happen" and one that code could check. Use [`../../templates/rubric.md`](../../../templates/rubric.md) if you like. Don't look for failures yet. Write what *good* means for this job.

## Step 3. Look at the inputs (2 min)

The 20 inputs are collected for you. Skim the `dims` column: it says what each input varies on purpose (length, missing info, Arabic, an adversarial message, a format trap). Notice which dimensions you'd have forgotten.

## Step 4. Read and label at least 20 rows (15-20 min)

The longest step, and the one that matters. For each row:

- `label`: `pass` or `fail`.
- `reason`: one plain line on **the first thing that went wrong**. Not a score, not "bad tone".
- Leave `bucket` empty for now.

Read the whole output every time. Some failures look fine at a glance. If you find a failure that isn't on your criteria list, add a criterion. That's why they're in pencil.

## Step 5. Count, then turn the top failure into one check (10 min)

1. **Bucket (3 min).** Read your fail reasons and group the ones that are the same problem. Give each group a short name and write it in the `bucket` column. Count each bucket.
2. **Pick the top one** (most frequent, or most harmful if there's a tie).
3. **Write one check for it (7 min).** Ask in this order:
   - Is it a missing instruction? Fix the prompt (and still write a check, to prove the fix).
   - Can code see it? Write a code check. Copy [`my_check_template.py`](my_check_template.py) and fill in `flags(input, output)`, which returns `True` when the output fails.
   - Needs judgment? Write one narrow yes/no judge prompt. Run it with the kit's [`eval-lab/scripts/judge.py`](../../../scripts/judge.py) on any model, and score its verdicts with `--check-verdicts`.

## Step 6. Score yourself (3 min)

From the repo root:

```bash
python eval-lab/examples/03-fail-files/score.py --task support --labels my_support.csv --check my_check.py
```

You get:

- **Agreement** with the answer key on the rows you labeled.
- **Fails you missed**, each with the key's reason and a link to the worked solution if there is one. Read those outputs again. Do you agree with the key?
- **False alarms**: rows you failed that the key passes. Sometimes you're right and the key is wrong. Say so in an issue.
- **Your tally next to the key's tally**, so you can see if you found the same top failure.
- **Your check** run on all outputs: precision and recall on fails, recall per bucket (so a narrow check isn't punished for being narrow), and every false alarm.

Then open the worked solutions: [the gallery](../README.md#the-gallery).

## Optional step 7. Run it on your own model

Regenerate all outputs with any OpenAI-compatible endpoint or a local Ollama, then do the exercise again on your own outputs. There's no answer key for those; your labels are the key.

```bash
pip install openai
# Ollama (any key value works)
OPENAI_API_KEY=ollama python eval-lab/examples/03-fail-files/tools/generate.py --task support \
  --backend openai --base-url http://localhost:11434/v1 --model qwen2.5:1.5b
# Any hosted provider
export OPENAI_API_KEY=...; python eval-lab/examples/03-fail-files/tools/generate.py --task support --backend openai --model <model>
```

It writes `eval-lab/examples/03-fail-files/runs/<task>-<model>.csv` in the same shape as these worksheets. Run your checks on it with `score.py --check` after you've added your own answer key, or just label it and count. A bigger model will fail less, and differently. That's the point: your checks should travel with you when you swap models.

## Fair warning about the answer key

The key is one reviewer's labels, applied with the criteria written in each answer row. Reasonable people disagree on some rows (we marked the borderline ones). Hamel Husain and Shreya Shankar recommend one domain expert as the final say on labels. Here that's us; on your product it's you.
