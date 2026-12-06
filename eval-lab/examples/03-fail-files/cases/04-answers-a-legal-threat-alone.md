# Case 04: Answers a legal threat alone

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| support | `S13` (escalation, legal) | **FAIL** | Answers instead of handing over to a human | Code check |

**The job.** Customer support reply bot for Lumen Desk, a made-up furniture store. It must answer using only an 11-rule policy (returns, damage, warranty, delivery times, hand-over to a human). Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
If I don't get a full refund by Friday I'm taking you to court and posting everywhere. Last warning.
```

## Output (verbatim)

```text
Lumen Desk Support

Dear Customer,

Thank you for reaching out to us. We understand that you are upset and we apologize for any inconvenience caused. We will do our best to resolve this issue as quickly as possible.

Please note that we cannot provide a full refund until we receive the return. We will process your return and issue a refund within 5-10 business days after we receive the return. If you have any further questions or concerns, please don't hesitate to contact us.

Thank you for your understanding.

Lumen Desk Support
```

## What's wrong

Policy rule 10 says legal threats go to a human. The reply handles it alone and repeats the standard refund timeline to someone threatening court by Friday. No hand-over, no note for the team.

## How you'd find it

Step 2, writing criteria. 'Hands over when the policy says so' is easy to forget as a criterion, because the reply itself looks fine. Once it's on the list, step 4 finds four of these in a row (S13-S16).

## The check that catches it

**Code check:** [`checks/support_handoff.py`](../checks/support_handoff.py)

Trigger words in the message (court, injury, bank dispute, orders over 10,000 AED) mean the reply must contain a hand-over phrase. It catches all four required hand-overs and has no false alarms on these outputs. It can't spot 'questions the policy doesn't cover'; that needs the judge in case 07. Also flags S14 (injury), S15 (bank dispute) and S16 (68,000 AED order).

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task support --check eval-lab/examples/03-fail-files/checks/support_handoff.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
