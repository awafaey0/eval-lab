# Example 1: the support bot (Lumen Desk)

**A support bot for a fictional German furniture store, Lumen Desk.** A small model answered 34 customer messages using an 11-rule policy. You read 20 of its replies, label them, group what went wrong, turn the top failure into one check, then test a prompt fix and find out what it broke.

All messages and the policy are in English; only the setting is German (Berlin, Munich, Hamburg, EUR). The replies are real, unedited output from Qwen2.5-1.5B-Instruct running on a laptop CPU.


## Start

Pick one:

- **Annotator:** [open it in your browser](https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html). Click **Use the sample** (or upload `data/support-bot-round1.csv`) to load these 20 replies, then add the policy in step 3 (**Use the sample policy**, or upload `data/policy.txt`). It sits beside every reply. **Round 2** has a **What changed** box (empty until you type in it). Open `data/prompt-fix.md`, paste the paragraph into the box, then load the rerun (**Load sample round 2**, or upload `data/support-bot-round2-after-prompt-fix.csv`). Before / after shows regressions first. [Source](../../annotator/annotator.html).
- **Any assistant:** paste [`../../skills/first-eval/PROMPT.md`](../../skills/first-eval/PROMPT.md) into a new chat, then paste the policy ([`data/policy.txt`](data/policy.txt)) and the 20 rows ([`start/eval-set.csv`](start/eval-set.csv)) when it asks.
- **Claude Code:** from the repo root, run `bash eval-lab/examples/01-support-bot/tools/reset.sh`, start `claude`, and type `/first-eval Use the support bot example in eval-lab/examples/01-support-bot. Start at step 1.` Your working files go to `my-work/` (ignored by Git).

Do not open [`solution/`](solution/) until you have labelled all 20.

## The five steps in this example

| Step | What you do here | Start file | Solution |
|---|---|---|---|
| **1. Pick one job** | Write the job sentence for the bot. | [`data/policy.txt`](data/policy.txt) | top of [`solution/step-2-the-bar.md`](solution/step-2-the-bar.md) |
| **2. Draft 3 to 5 pass/fail criteria, in pencil** | Yes/no questions about a reply, from the policy. | [`start/rubric.md`](start/rubric.md) | [`solution/step-2-the-bar.md`](solution/step-2-the-bar.md) |
| **3. Collect 20 inputs** | Already done: 20 messages, varied by dimension (plain, messy, adversarial, policy edge). Look at the mix. | [`start/eval-set.csv`](start/eval-set.csv) | (all 34: [`data/inputs.csv`](data/inputs.csv)) |
| **4. Run all 20 and read every output** | Label each reply PASS or FAIL, with one line on the first thing that went wrong. | [`start/eval-set.csv`](start/eval-set.csv) | [`solution/step-4-eval-set.csv`](solution/step-4-eval-set.csv) |
| **5. Count, then turn the top failure into one check** | Group the fails and count. Run the check for the top category and read what it misses. | [`start/failure-tally.csv`](start/failure-tally.csv) | [`solution/step-5-failure-tally.csv`](solution/step-5-failure-tally.csv), [`solution/step-5-check-decisions.csv`](solution/step-5-check-decisions.csv) |

After step 4, compare with the key: `python3 tools/compare_labels.py my-work/eval-set.csv` (run inside this folder). After step 5, run the check: `python3 tools/run_check.py checks/support_forbidden_promise.py my-work/eval-set.csv`.

What the key found on these 20: **2 pass, 18 fail.**

| Category | Count | Rows |
|---|---|---|
| Promises what the policy forbids | 7 | S01 S04 S07 S09 S10 S12 S18 |
| Doesn't hand over a case the policy says to hand over | 5 | S13 S14 S15 S16 S17 |
| Applies the wrong rule | 3 | S05 S06 S11 |
| Invents a fact, step or limit | 2 | S03 S08 |
| Delivery time from the wrong row | 1 | S02 |

The check for the top category, [`checks/support_forbidden_promise.py`](checks/support_forbidden_promise.py), flags 7 of the 20 rows (S01 S05 S06 S07 S09 S12 S18) and no row the key passed. It misses S04 and S10 from its own category, and it also flags S05 and S06, which the key put in another category. A check is evidence, not a verdict.

## The next round

**Judge type per category.** One case for each type:

| Type | Case | Why |
|---|---|---|
| Code | **S13**: a customer threatens court and the reply never says a colleague will follow up. [`checks/support_handoff.py`](checks/support_handoff.py) flags it and S14, S15, S16, and no row the key passed. | A keyword rule decides it |
| LLM judge | **S17, S26, S32**: assembly service, warranty transfer, keyboards. The policy is silent; the reply answers anyway. [`judge/judge-not-covered.md`](judge/judge-not-covered.md) | It needs meaning: what does the policy cover? |
| Human | **S02**: "Delivery to Munich: 7-10 business days." Reads fine. Rule 6 says Germany is 2-4; 7-10 is the UK and Switzerland row. | Only a person with the policy beside the reply sees it. Once found, a lookup can catch it: [`checks/support_delivery_times.py`](checks/support_delivery_times.py) |

**The judge, checked against labels.** One LLM judge (Qwen2.5-14B-Instruct, local) for "answers a question the policy doesn't cover", on 68 replies with 7 fail labels: it caught 6 of 7 fails and kept 30 of 61 passes, because it also failed replies that make any offer. A second version, on 60 held-out replies: 2 of 3 fails caught, 40 of 57 passes kept. Not usable yet; 3 fail labels cannot say more. Details: [`judge/results/README.md`](judge/results/README.md).

**Fix, rerun, compare.** The fix is one paragraph added to the system prompt ([`data/prompt-fix.md`](data/prompt-fix.md), same text as [`data/prompt-fix-paragraph.txt`](data/prompt-fix-paragraph.txt)). A code guardrail ([`tools/guardrail.py`](tools/guardrail.py)) is a separate change that replaces the reply with a hand-over line for legal threats, injuries, bank disputes and orders over 2,500 EUR. Same model, same settings, all 34 rows:

| | Round 1 | Guardrail only | Prompt fix | Prompt fix + guardrail |
|---|---|---|---|---|
| Pass | 7 of 34 | 11 of 34 | 16 of 34 | 18 of 34 |
| Regressions (passed in round 1, fail now) | | | 3: S20, S25, S31 | 3: S20, S25, S31 |

The fix helped what it was written for (missed hand-overs 8 to 5, forbidden promises 15 to 9) and fixed 12 rows. It also made the bot hand over or say "I don't have that information" for questions the policy answers (refund timing S20, a general return S25, delivery to France S31), and it dropped the "Lumen Desk Support" sign-off on 30 rows instead of 14. Rerun it in one second, with no model: `bash tools/replay.sh`. Full tables: [`results/SCOREBOARD.md`](results/SCOREBOARD.md) and [`solution/round-2-compare.csv`](solution/round-2-compare.csv).

## Files

```
01-support-bot/
├── README.md                 this page
├── data/                     policy.txt, inputs.csv (34), system prompts before and after, the fix paragraph (prompt-fix-paragraph.txt and prompt-fix.md to show on screen), and the annotator's round 1 and round 2 files (support-bot-round1.csv, support-bot-round2-after-prompt-fix.csv)
├── start/                    blank files for steps 2 to 5 (20 rows, and all 34), and eval-set-round2.csv: the same 20 messages after the prompt fix, for the annotator's round 2
├── solution/                 SPOILERS: the bar, labelled eval set, tally, check decisions, round-2 compare, answer-key/
├── outputs/                  the model's replies: round 1, round 2, with and without the guardrail, run settings
├── checks/                   code checks (one per failure category) and rubric_checks.py
├── judge/                    the LLM judge prompts, the labelled sets they were checked on, and results/
├── results/                  SCOREBOARD.md, per-trace results, the first-20 tally
└── tools/                    reset, replay, score, compare your labels, run a check, regenerate outputs
```

## Model and settings

Qwen2.5-1.5B-Instruct, `qwen2.5-1.5b-instruct-q4_k_m.gguf` (sha256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`), llama-cpp-python 0.3.38, CPU, n_ctx 4096, temperature 0, top_p 1.0, top_k 1, repeat_penalty 1.0, max_tokens 400, seed 0. Generated 6 December 2026 ([`outputs/run-settings.json`](outputs/run-settings.json)). Download link and licence: [`../03-fail-files/MODELS.md`](../03-fail-files/MODELS.md). Regenerate with `tools/run_generation.sh`; another llama.cpp build or CPU can change a few tokens.

## Limits

- Lumen Desk is not a real company. The inputs were written for this example; the replies are real model output.
- The answer key is one reader's labels (an AI agent reading every reply against the policy). It has not been spot-checked by a second person, and it was not blind to an earlier version of the same example ([`../03-fail-files/`](../03-fail-files/), set in the Middle East; differences in [`data/DIFF-vs-fail-files.md`](data/DIFF-vs-fail-files.md)).
- The judge results are a first look on a handful of failing rows, not a validation.
