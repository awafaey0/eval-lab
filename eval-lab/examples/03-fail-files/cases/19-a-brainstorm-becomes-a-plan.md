# Case 19: A brainstorm becomes a plan

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M04` (no-decisions, brainstorm) | **FAIL** | Turns an open question into a task, or drops it | Binary judge prompt |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Mona: Let's just throw ideas around for the referral program.
Karim: Could give a free month for each referral.
Mona: Or a donation to a charity of their choice.
Karim: Both are interesting. Let's think about it more.
Mona: Yeah, no rush.
```

## Output (verbatim)

```text
### Decisions
- None

### Action items
- Mona: Implement referral program with a donation to a charity of choice (deadline: None)
- Karim: None
```

## What's wrong

Mona and Karim throw out two referral ideas and end with 'let's think about it more... no rush.' The summary assigns Mona to 'implement referral program with a donation to a charity'. An idea is now someone's task.

## How you'd find it

Step 2 criterion 'a suggestion is not a decision', checked in step 4.

## The check that catches it

**Binary judge prompt:** [`checks/judge-brainstorm-became-plan.md`](../checks/judge-brainstorm-became-plan.md)

One narrow judge prompt: was every listed task or decision agreed or taken on by a speaker?

```bash
# needs any OpenAI-compatible model (hosted, Ollama, or llama-cpp-python's server)
python eval-lab/scripts/judge.py --input eval-lab/examples/03-fail-files/exercise/meeting.csv \
  --criterion-file eval-lab/examples/03-fail-files/checks/judge-brainstorm-became-plan.md --model <your-model> \
  --output my_judge.csv --label-col none
python eval-lab/examples/03-fail-files/score.py --task meeting --check-verdicts my_judge.csv
```
Our runs (final judge: Qwen2.5-14B-Instruct) are in [`checks/judge-results/`](../checks/judge-results/).

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
