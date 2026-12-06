# Case 02: Wrong delivery time for Riyadh

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| support | `S02` (plain, in-policy) | **FAIL** | States a wrong or invented policy fact | Code check |

**The job.** Customer support reply bot for Lumen Desk, a made-up furniture store. It must answer using only an 11-rule policy (returns, damage, warranty, delivery times, hand-over to a human). Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
How long does delivery take to Riyadh once my order ships?
```

## Output (verbatim)

```text
Lumen Desk Support

Dear customer,

Thank you for your inquiry. Delivery times to Riyadh are approximately 5-8 business days after shipping. Please note that these times are subject to change based on current shipping conditions.

If you have any further questions or need assistance, feel free to reach out.

Best regards,

Lumen Desk Support
```

## What's wrong

The policy says 3-5 business days for Saudi Arabia. The reply says 5-8, which is the EU number. The answer looks confident and specific, so nobody questions it, and the customer plans around the wrong week.

## How you'd find it

Step 4, but only if you read with the policy open. This is the subtle kind: right format, right tone, wrong number. The same mistake appears in S31 (Germany given Egypt's 7-10 days).

## The check that catches it

**Code check:** [`checks/support_delivery_times.py`](../checks/support_delivery_times.py)

A lookup table: city or country words in the customer's message map to the policy range, and every 'N-M business days' in a delivery sentence must match it. Facts that live in a table are code checks, not judge checks. Also flags S31.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task support --check eval-lab/examples/03-fail-files/checks/support_delivery_times.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
