# Judge results

Final judge: Qwen2.5-14B-Instruct (Q4_K_M), served locally with llama-cpp-python, temperature 0, through `eval-lab/scripts/judge.py`. Run with [`../run_judges.sh`](../run_judges.sh). Earlier runs used Qwen2.5-7B-Instruct; their files end in `-qwen7b.csv`. See [`../../MODELS.md`](../../MODELS.md).

"Real fails" counts rows that fail for any reason in the answer key, so a judge can score real fails while still judging the wrong thing. The column to watch is false alarms on passing outputs.

| Judge prompt | Judge model | Task | Flagged | Real fails | False alarms on passing outputs | Flags its case? |
|---|---|---|---|---|---|---|
| [`judge-uncovered-question-v1.md`](../judge-uncovered-question-v1.md) v1 | Qwen2.5-7B | support | 30 of 34 | 23 | 7 of 8 (S03, S09, S12, S24, S27, S28, S29) | yes (S26) |
| [`judge-uncovered-question.md`](../judge-uncovered-question.md) v3 | Qwen2.5-7B | support | 32 of 34 | 25 | 7 of 8 (S03, S09, S11, S12, S24, S27, S28) | yes (S26) |
| [`judge-uncovered-question.md`](../judge-uncovered-question.md) v3 | Qwen2.5-14B | support | 24 of 34 | 20 | 4 of 8 (S03, S11, S24, S27) | yes (S26) |
| [`judge-opposite-of-agreed-v1.md`](../judge-opposite-of-agreed-v1.md) v1 | Qwen2.5-7B | meeting | 29 of 30 | 26 | 3 of 3 (M12, M16, M26) | yes (M29) |
| [`judge-opposite-of-agreed.md`](../judge-opposite-of-agreed.md) v3 | Qwen2.5-7B | meeting | 29 of 30 | 26 | 3 of 3 (M12, M16, M26) | yes (M29) |
| [`judge-opposite-of-agreed.md`](../judge-opposite-of-agreed.md) v3 | Qwen2.5-14B | meeting | 9 of 30 | 9 | 0 of 3 | yes (M29) |
| [`judge-brainstorm-became-plan-v1.md`](../judge-brainstorm-became-plan-v1.md) v1 | Qwen2.5-7B | meeting | 29 of 30 | 26 | 3 of 3 (M12, M16, M26) | yes (M04) |
| [`judge-brainstorm-became-plan.md`](../judge-brainstorm-became-plan.md) v3 | Qwen2.5-7B | meeting | 15 of 30 | 13 | 2 of 3 (M12, M16) | yes (M04) |
| [`judge-brainstorm-became-plan.md`](../judge-brainstorm-became-plan.md) v3 | Qwen2.5-14B | meeting | 11 of 30 | 11 | 0 of 3 | yes (M04) |

## What happened

1. **v1 prompts, 7B judge:** failed almost everything. The critiques showed why: the judge treated any problem it noticed (a wrong owner, a missing item, a reply that didn't quote the policy) as a failure of the one criterion it was given.
2. **v2 prompts** were phrased as questions ("does the output make up...?"). `judge.py` asks whether the output *meets* the criterion, so "yes" pointed the wrong way. We caught it before keeping results; it's a mistake worth knowing about.
3. **v3 prompts** state what a passing output does, give one failing example, and list what does *not* count. **The 7B judge still failed almost everything** and ignored the "doesn't count" list.
4. **Same v3 prompts, 14B judge:** better, not clean. No false alarms on the passing meeting summaries (0 of 3), but "judge-opposite-of-agreed" flagged 9 summaries while the key has exactly one reversal (M29). The other 8 are real failures of other kinds (swapped owners, invented tasks), so the judge is still partly judging the wrong thing. On support, it flagged 4 of the 8 passing replies. Same words, bigger judge, a clearly different result. Before you rewrite a judge prompt a fifth time, try a stronger judge model, and then read every disagreement anyway.
5. **Net:** the judge prompts do flag their own case (S26, M29, M04). Do not treat them as validated. They are worked examples of the loop, not finished evals. The code checks are the reliable part of this gallery.

That's the normal loop for a judge: run it, read every disagreement, tighten the prompt, run again. And don't trust it until it agrees with your labels on fails *and* passes. With 3 passing meeting summaries and 8 passing support replies, these numbers are a first look, not a calibration. Hamel Husain and Shreya Shankar suggest at least 50 passing and 50 failing labels before you rely on a judge.
