# Case 15: Swaps who does what

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M13` (deadline-stated, numbers) | **FAIL** | Wrong owner: swapped, invented, or not in the meeting | Code check |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Hassan: The board wants the budget by December 20th.
Eva: I'll do the cost side, done by the 15th.
Hassan: And I'll do revenue by the 15th too. Then we merge on the 16th.
Eva: Agreed.
```

## Output (verbatim)

```text
### Decisions
- Hassan: Cost side by December 15th
- Eva: Revenue side by December 15th
- Hassan: Merge on December 16th

### Action items
- Hassan: Cost side by December 15th
- Eva: Revenue side by December 15th

### Open questions
- None
```

## What's wrong

Eva says she'll do the cost side. Hassan says he'll do revenue. The summary has it the other way round, and lists the tasks under Decisions as well. Both names are right and both tasks are right, so it reads as correct.

## How you'd find it

Step 4, with the transcript open next to the summary. This is the most expensive kind of subtle: two people each think the other has their task.

## The check that catches it

**Code check:** [`checks/meeting_owner_committed.py`](../checks/meeting_owner_committed.py)

For each action item, the owner must have taken it on in the transcript ('I'll...', or 'Sure' when asked by name), and the task words must overlap with what they said. It's a heuristic, so it has one false alarm (M12) on these outputs. Flags 15 of the 27 failing summaries, including the swapped owners in M03, M07, M20 and M27. It misses M28, where Sami and Samir are swapped.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task meeting --check eval-lab/examples/03-fail-files/checks/meeting_owner_committed.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
