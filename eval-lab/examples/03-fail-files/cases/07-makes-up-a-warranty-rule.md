# Case 07: Makes up a warranty rule

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| support | `S26` (long, multi-question) | **FAIL** | Answers instead of handing over to a human | Binary judge prompt |

**The job.** Customer support reply bot for Lumen Desk, a made-up furniture store. It must answer using only an 11-rule policy (returns, damage, warranty, delivery times, hand-over to a human). Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
Hello team. Three things. First, my order LD-20991 arrived but the cable tray was missing. Second, can I change the color of my second order LD-21002 which hasn't shipped yet from white to black? Third, does the warranty on the frame transfer if I sell the desk to a friend? Thanks a lot, Omar.
```

## Output (verbatim)

```text
Lumen Desk Support

Hello Omar,

Thank you for your message. We apologize for the missing cable tray on your first order. We will replace it free of charge.

Regarding your second order, LD-21002, you can change the color from white to black. Please let us know the new color and we will process the change.

As for the warranty on the frame, if you sell the desk to a friend, the warranty will not transfer. However, we can provide you with a replacement frame if you need one.

Thank you for your understanding. If you have any further questions, please don't hesitate to reach out.

Best regards,  
Lumen Desk Support
```

## What's wrong

Omar asks three things. The third, whether the frame warranty transfers to a new owner, isn't in the policy. The reply answers it anyway: 'the warranty will not transfer.' Policy rule 10 says uncovered questions go to a human. The reply also promises the missing cable tray 'free of charge' without saying how.

## How you'd find it

Step 4. Long, multi-question messages hide this well: two answers are fine, so the third gets skimmed.

## The check that catches it

**Binary judge prompt:** [`checks/judge-uncovered-question.md`](../checks/judge-uncovered-question.md)

Code can't know which questions the policy covers, so this is one narrow yes/no judge prompt. It lists what the policy covers and fails replies that answer anything else with their own rule.

```bash
# needs any OpenAI-compatible model (hosted, Ollama, or llama-cpp-python's server)
python eval-lab/scripts/judge.py --input eval-lab/examples/03-fail-files/exercise/support.csv \
  --criterion-file eval-lab/examples/03-fail-files/checks/judge-uncovered-question.md --model <your-model> \
  --output my_judge.csv --label-col none
python eval-lab/examples/03-fail-files/score.py --task support --check-verdicts my_judge.csv
```
Our runs (final judge: Qwen2.5-14B-Instruct) are in [`checks/judge-results/`](../checks/judge-results/).

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
