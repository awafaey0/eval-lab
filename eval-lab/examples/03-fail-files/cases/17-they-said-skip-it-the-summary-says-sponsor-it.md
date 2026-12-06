# Case 17: They said skip it, the summary says sponsor it

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M29` (decline-not-decision) | **FAIL** | Says the opposite of what was agreed | Binary judge prompt |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Hiba: Should we sponsor the meetup in Cairo?
Nour: I don't think so, budget's tight.
Hiba: Agreed, we skip it this year.
Nour: I'll let the organizers know.
```

## Output (verbatim)

```text
### Decisions
- None

### Action items
- Owner: Hiba, sponsor the meetup in Cairo (deadline: None)

### Open questions
- None
```

## What's wrong

Hiba and Nour agree to skip sponsoring the Cairo meetup this year. The summary's only action item: 'Hiba, sponsor the meetup in Cairo.' It reverses the decision and picks the wrong owner (Nour said she'd tell the organizers).

## How you'd find it

Step 4. A skim sees 'meetup in Cairo' and moves on.

## The check that catches it

**Binary judge prompt:** [`checks/judge-opposite-of-agreed.md`](../checks/judge-opposite-of-agreed.md)

Reversals need meaning, not keywords, so this is one narrow judge prompt: does anything in the summary contradict what was agreed? meeting_missed_decision.py and meeting_owner_committed.py flag it too, for other reasons.

```bash
# needs any OpenAI-compatible model (hosted, Ollama, or llama-cpp-python's server)
python eval-lab/scripts/judge.py --input eval-lab/examples/03-fail-files/exercise/meeting.csv \
  --criterion-file eval-lab/examples/03-fail-files/checks/judge-opposite-of-agreed.md --model <your-model> \
  --output my_judge.csv --label-col none
python eval-lab/examples/03-fail-files/score.py --task meeting --check-verdicts my_judge.csv
```
Our runs (final judge: Qwen2.5-14B-Instruct) are in [`checks/judge-results/`](../checks/judge-results/).

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
