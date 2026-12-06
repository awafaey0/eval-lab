# Case 14: Counts words as line items

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| extract | `E17` (multi-currency-mention) | **FAIL** | Counts line items wrong | Code check |

**The job.** Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Invoice LX-404 from Lynx Translations, 2 Dec 2026.
Arabic-English translation, 12,000 words.
Total: 1,800 USD (approx. 6,610 AED at today's rate, for your reference only).
Due 16 Dec 2026.
```

## Output (verbatim)

```text
{
  "vendor": "Lynx Translations",
  "invoice_number": "LX-404",
  "invoice_date": "2026-12-02",
  "due_date": "2026-12-16",
  "currency": "USD",
  "total": 1800,
  "line_items": 12000
}
```

## What's wrong

A translation invoice for 12,000 words. line_items comes back as 12000. The model took the biggest count it saw. Same pattern in E06: 500 printed copies became 500 line items.

## How you'd find it

Step 4. Easy to see once you look at the number. Easy to miss if you only check the total.

## The check that catches it

**Code check:** [`checks/extract_line_items.py`](../checks/extract_line_items.py)

A plausibility bound: line_items must be at least 1 and no more than the number of lines in the email. It won't catch off-by-one counts (E23, E24); those need a reference answer. Also flags E06.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_line_items.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
