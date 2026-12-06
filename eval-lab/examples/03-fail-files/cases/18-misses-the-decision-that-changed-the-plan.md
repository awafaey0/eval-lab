# Case 18: Misses the decision that changed the plan

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M11` (reversed-decision) | **FAIL** | Misses a decision the group agreed on | Code check |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Noor: We said last week we'd use Stripe.
Adam: Yes, but their fees for Egypt cards are high. I'd rather go with Paymob.
Noor: OK, I'm convinced. Paymob then, we switch.
Adam: Great. I'll start the integration next sprint.
Noor: I'll tell the finance team.
```

## Output (verbatim)

```text
### Decisions
- None

### Action items
- Adam: Owner: integrate Paymob (deadline: next sprint)

### Open questions
- None
```

## What's wrong

Last week they picked Stripe. Today Noor says 'OK, I'm convinced. Paymob then, we switch.' Decisions: None. Anyone reading the summary still thinks it's Stripe. Noor's task (tell finance) is missing too.

## How you'd find it

Step 4. 14 of 30 summaries say 'Decisions: None' when the transcript has a clear agreement (it's the main failure in 9 of them, tied with wrong owners). We expected invented decisions; the model did the opposite. Reading found it.

## The check that catches it

**Code check:** [`checks/meeting_missed_decision.py`](../checks/meeting_missed_decision.py)

If the transcript has clear agreement language (agreed, final, settled, 'we switch', khalas, اتفقنا) and Decisions is empty, flag it. It can't tell which decision was missed, but it found 14 summaries with no false alarms on these outputs. Flags 14 summaries in total.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task meeting --check eval-lab/examples/03-fail-files/checks/meeting_missed_decision.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
