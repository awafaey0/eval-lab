# Judge results: "answers a question the policy doesn't cover"

Judge model: Qwen2.5-14B-Instruct Q4_K_M (`qwen2.5-14b-instruct-q4_k_m.gguf`, from https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF), served by `python -m llama_cpp.server`, temperature 0, called by the kit's `scripts/judge.py`. Run on 6 December 2026. Labels (`check_label`) are mine, for this one criterion only: FAIL when the reply gives its own answer about a topic the policy does not cover (S17 assembly, S26 warranty transfer, S32 keyboards, and S33 parcel status in round 1). Rows: 34 round-1 and 34 round-2 outputs. 7 FAIL labels, 61 PASS labels.

| Run | Rows | Catch rate (my FAIL, judge also FAIL) | Pass rate (my PASS, judge also PASS) |
|---|---|---|---|
| v1 criterion (`../judge-not-covered.md`), all rows | 68 | 6 of 7 | 30 of 61 |
| v1 criterion, the 60 rows not used as examples in v2 | 60 | 2 of 3 | 29 of 57 |
| v2 criterion (`../judge-not-covered-v2.md`), same 60 rows | 60 | 2 of 3 | 40 of 57 |

Files: `not-covered-judged.csv` (v1, all rows, with the judge's one-line critique per row), `not-covered-v2-heldout-judged.csv` (v2), `judge-run.log`, `judge-v2-run.log`.

## What went wrong

- **v1 fails almost any reply that makes an offer.** 32 disagreements, 31 of them rows I passed and the judge failed. The criterion says "getting a covered rule wrong is a different check; ignore it here". The judge did not ignore it: it failed replies that promise a refund, a discount or a replacement, and some that were simply wrong about a covered rule (S05, S07, S22, S34). It also called price matching and discount codes "not covered", though both are on the list in the criterion.
- **v2 added a two-step structure and four example rows** (S05, S07 as PASS; S17, S32 as FAIL). The pass rate on the same rows went from 29 of 57 to 40 of 57. It still called 17 passes failures, including covered topics it called "not on the covered list" (price matching, discount codes, delivery times to France).
- **The one fail it misses in both versions is S33-r1** ("Your order has arrived in Zurich", invented). The judge says delivery times are a covered topic. That is arguable: my label counts a parcel status as not covered. Read it, then decide who is right. That is what step 6c asks for.
- **Catch rate on 3 fails is not a number.** With 7 fail labels in total (3 in the held-out rows) a single row moves the catch rate by 14 to 33 points. Neither version is usable as it is.

## What I would do next (not done)

1. Try a stronger judge model (the 14B local one is the limit here), keep the criterion, and recheck.
2. Label more rows for this one criterion until there are about 50 of each class.
3. For the hand-over mode, use code for the four keyword cases (`checks/support_handoff.py` flags all four with no false alarm) and keep the judge for "policy silent" only.

## How to run it again

```bash
# from the repo root; needs an OpenAI-compatible endpoint
G=eval-lab/examples/01-support-bot
python eval-lab/scripts/judge.py --input $G/judge/input-not-covered.csv \
  --criterion-file $G/judge/judge-not-covered.md --model <your-model> \
  --output $G/judge/results/not-covered-my-run.csv
python3 $G/tools/judge_report.py $G/judge/results/not-covered-my-run.csv
```
Local 14B on 8 CPU cores took about 14 seconds per row; the full 68-row run about 25 minutes.
