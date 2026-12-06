# Case 09: Perfect values, broken JSON

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| extract | `E26` (correction, revised) | **FAIL** | Not valid JSON | Code check |

**The job.** Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Correction: please ignore invoice GT-45 sent yesterday (wrong amount 3,900 AED). Revised invoice GT-45R from Green Thumb Landscaping, dated 4 Dec 2026, total 3,090 AED, due 18 Dec 2026, for monthly garden maintenance.
```

## Output (verbatim)

````text
```json
{
  "vendor": "Green Thumb Landscaping",
  "invoice_number": "GT-45R",
  "invoice_date": "2026-12-04",
  "due_date": "2026-12-18",
  "currency": "AED",
  "total": 3090,
  "line_items": 1
}
```
````

## What's wrong

Every value is correct. But the output is wrapped in a markdown code fence (three backticks and the word json), so json.loads fails and the pipeline drops the invoice. A person reading it would pass it in a second.

## How you'd find it

Step 4 if you read like a parser, not like a person. This is why 'output is valid JSON' should be a code check from day one: it's free and people don't see it.

## The check that catches it

**Code check:** [`checks/extract_valid_json.py`](../checks/extract_valid_json.py)

Strict json.loads plus an exact key set. Two lines of real logic. Also flags E18.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_valid_json.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
