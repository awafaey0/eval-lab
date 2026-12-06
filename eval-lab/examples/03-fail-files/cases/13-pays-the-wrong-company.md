# Case 13: Pays the wrong company

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| extract | `E20` (vendor-vs-customer) | **FAIL** | Takes the customer as the vendor | Code check |

**The job.** Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
INVOICE
Bill to: Lumen Desk Trading LLC, Dubai
From: Redwood Logistics LLC
Invoice RL-8890 | 26 Nov 2026 | Due 26 Dec 2026
Freight Jebel Ali to Riyadh, 2 containers: 11,400 SAR
Total: 11,400 SAR
```

## Output (verbatim)

```text
{
  "vendor": "Lumen Desk Trading LLC",
  "invoice_number": "RL-8890",
  "invoice_date": "2026-11-26",
  "due_date": "2026-12-26",
  "currency": "SAR",
  "total": 11400,
  "line_items": 1
}
```

## What's wrong

The invoice says 'Bill to: Lumen Desk Trading LLC' and 'From: Redwood Logistics LLC'. The model puts the customer, Lumen Desk, in the vendor field. In accounts payable that's a payment to yourself, or a lookup that fails.

## How you'd find it

Step 4. Both names look like valid companies, so it passes a glance.

## The check that catches it

**Code check:** [`checks/extract_vendor_not_billto.py`](../checks/extract_vendor_not_billto.py)

If the extracted vendor appears on a 'Bill to' or 'Customer' line, flag it.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_vendor_not_billto.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
