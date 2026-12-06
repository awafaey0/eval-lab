# Case 10: Invents an invoice number

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| extract | `E03` (missing-number, missing-due) | **FAIL** | Invents a value that isn't in the email | Code check |

**The job.** Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
hey, it's Karim from Nile Frame Works. sending the bill for the window frames we installed last tuesday. total comes to 18,500 LE. transfer whenever you can this month. cheers
```

## Output (verbatim)

```text
{
  "vendor": "Nile Frame Works",
  "invoice_number": "NFW-1234",
  "invoice_date": "2023-02-14",
  "due_date": "2023-03-14",
  "currency": "LE",
  "total": 18500,
  "line_items": 1
}
```

## What's wrong

A casual email from Karim: no invoice number, no date, 'transfer whenever you can this month.' The model returns invoice number NFW-1234 and dates in February and March 2023. The prompt says 'use null, do not guess.' Currency 'LE' isn't an ISO code either.

## How you'd find it

Step 3 put a deliberately messy email in the set (missing info is a dimension to vary). Step 4 shows the made-up values, because they look nothing like the email.

## The check that catches it

**Code check:** [`checks/extract_values_in_email.py`](../checks/extract_values_in_email.py)

Every non-null invoice number must appear in the email, and the year and day of every date must appear in it as numbers. If a value can't be traced back to the text, it's invented. Also flags E19 (computed due date), E21 and E22 (invented 2023 dates).

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_values_in_email.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
