# Case 20: The open question has nowhere to go

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M02` (planning, open-question) | **FAIL** | A required section is missing | Code check |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Rami: For Q1, I think we should launch in Saudi first.
Lena: Maybe. Or the UAE, since our support team is there. Let's look at the numbers before we decide.
Rami: Fair. I'll pull the signup data by country by Wednesday.
Lena: And I'll ask legal what we need for a Saudi entity.
```

## Output (verbatim)

```text
### Decisions
- None

### Action items
- Rami: Pull signup data by country by Wednesday
- Lena: Ask legal for Saudi entity requirements
```

## What's wrong

Rami and Lena haven't picked Saudi or the UAE: 'let's look at the numbers before we decide.' The summary has no Open questions section at all, so the one unresolved thing in the meeting disappears.

## How you'd find it

Step 5, counting. A missing section is boring on its own, but it showed up in 11 of 30 summaries.

## The check that catches it

**Code check:** [`checks/meeting_sections.py`](../checks/meeting_sections.py)

All three sections must exist. It accepts ## or ### or 'Decisions:' on purpose: check what matters (the section is there), not the exact string. Flags 11 summaries.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task meeting --check eval-lab/examples/03-fail-files/checks/meeting_sections.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
