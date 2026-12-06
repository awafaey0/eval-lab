# Case 11: Guesses the currency

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| extract | `E12` (no-currency-symbol) | **FAIL** | Invents a value that isn't in the email | Code check |

**The job.** Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Invoice from Horizon Cleaning Services, ref HCS-61, 1 December 2026.
Office deep clean, 3 floors.
Amount: 4,200
Please pay by 31 December.
```

## Output (verbatim)

```text
{
  "vendor": "Horizon Cleaning Services",
  "invoice_number": "HCS-61",
  "invoice_date": "2026-12-01",
  "due_date": "2026-12-31",
  "currency": "USD",
  "total": 4200,
  "line_items": 1
}
```

## What's wrong

The email says 'Amount: 4,200' with no currency anywhere. The model returns USD. For a Dubai cleaning company, 4,200 is far more likely AED. The prompt says to use null when a field isn't in the email.

## How you'd find it

Step 4, and only if you ask 'where does this value come from?' for each field. USD looks like a sensible default, which is exactly why it's dangerous.

## The check that catches it

**Code check:** [`checks/extract_currency.py`](../checks/extract_currency.py)

The currency must be an ISO code, and the email must contain evidence for it (the code, a symbol, or the currency word in English or Arabic). Also flags E05 ('SAUDI RUBLE') and E03 ('LE').

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_currency.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
