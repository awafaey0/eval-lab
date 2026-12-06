# Case 16: Assigns work to someone who wasn't there

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| meeting | `M09` (owner-not-present) | **FAIL** | Wrong owner: swapped, invented, or not in the meeting | Code check |

**The job.** Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners. Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Maya: The investor deck needs new numbers.
Ben: Can Chris do it? He built the model.
Maya: Chris is off this week. Let's ask him when he's back.
Ben: Then I'll update the traction slide myself tomorrow.
```

## Output (verbatim)

```text
### Decisions
- None

### Action items
- Owner: Chris, update the investor deck with new numbers (deadline: None)
- Owner: Ben, update the traction slide with new numbers (deadline: Tomorrow)
```

## What's wrong

Chris isn't in the meeting. Maya says 'let's ask him when he's back.' The summary makes Chris the owner of the investor deck update. The prompt says to use only owners who speak in the transcript.

## How you'd find it

Step 4. Chris built the model, so he sounds like the right owner, which is why it slips through.

## The check that catches it

**Code check:** [`checks/meeting_owner_is_speaker.py`](../checks/meeting_owner_is_speaker.py)

Parse the speakers, parse each action item's owner, flag owners who never speak. Also flags M23 (owner 'None').

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task meeting --check eval-lab/examples/03-fail-files/checks/meeting_owner_is_speaker.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
