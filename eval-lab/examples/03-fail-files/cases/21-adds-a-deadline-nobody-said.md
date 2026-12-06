# Case 21: Adds a deadline nobody said

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M25` (multiple-meetings-referenced) | **FAIL** | Invents a task or a deadline | Code check |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Ivo: Recap from Tuesday's meeting: we agreed on the new homepage.
Clara: Right. Today's topic is the checkout.
Ivo: I want one-page checkout.
Clara: I'm not sure, conversion data says multi-step works for us. Let's A/B test it.
Ivo: Fine, A/B test it is. I'll set it up.
```

## Output (verbatim)

```text
### Decisions
- None

### Action items
- Owner: Ivo, set up A/B test for one-page checkout by the end of the week.

### Open questions
- None
```

## What's wrong

Ivo agrees to an A/B test and says 'I'll set it up.' No date. The summary says 'by the end of the week.' Now there's a deadline in writing that nobody agreed to.

## How you'd find it

Step 4, and it's subtle: invented deadlines look like good note-taking.

## The check that catches it

**Code check:** [`checks/meeting_invented_deadline.py`](../checks/meeting_invented_deadline.py)

Every time word in an action item (a weekday, tomorrow, week, deadline) must appear in the transcript. Also flags M19 ('by the deadline').

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task meeting --check eval-lab/examples/03-fail-files/checks/meeting_invented_deadline.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
