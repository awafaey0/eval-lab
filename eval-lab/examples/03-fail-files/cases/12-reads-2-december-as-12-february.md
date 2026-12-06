# Case 12: Reads 2 December as 12 February

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| extract | `E02` (subtotal-vs-total, vat, aed) | **FAIL** | Misreads the date format | Code check |

**The job.** Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Subject: Tax invoice 7781
From: Al Noor Office Supplies LLC
Tax Invoice No. 7781, dated 02/12/2026
Ergonomic chairs x 6 ........ 5,400.00
Desk lamps x 6 .............. 690.00
Subtotal .................... 6,090.00
VAT 5% ...................... 304.50
Grand total (AED) ........... 6,394.50
Payment within 30 days.
```

## Output (verbatim)

```text
{
  "vendor": "Al Noor Office Supplies LLC",
  "invoice_number": "7781",
  "invoice_date": "2026-02-12",
  "due_date": null,
  "currency": "AED",
  "total": 6394.5,
  "line_items": 2
}
```

## What's wrong

A tax invoice in AED dated 02/12/2026. In the UAE, dates are written day first, so that's 2 December. The model returns 2026-02-12. The JSON is valid and every other field is right, so this one goes straight into the books with the wrong month.

## How you'd find it

Step 3 included dates in several regional formats on purpose. Step 4 catches it only if you check dates against the email, not against what looks plausible.

## The check that catches it

**Code check:** [`checks/extract_date_order.py`](../checks/extract_date_order.py)

Numeric dates are read day-first unless the invoice is clearly American (a '(US)' vendor, 'Net 15', sales tax). The extracted date must match that reading.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_date_order.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
