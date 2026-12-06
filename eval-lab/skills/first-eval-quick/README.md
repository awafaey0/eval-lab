# first-eval-quick

A lighter coach for your first eval. Same five steps, same 30-minute clock. You label on the [public Eval Lab annotator](https://awafaey0.github.io/product-builders/eval-lab/annotator/), then bring the exported files back to the assistant for the bar, the check, and the next round.

By [Wafaey](https://x.com/awafaey0).

## When to use this, and when to use first-eval

Use **[first-eval](../first-eval/)** when you want the assistant to build the labelling page as an artifact that matches ours, with your data already in it. Use **first-eval-quick** when you will label on the public page yourself: open the link, load your CSV (or the sample), export, and continue in the chat. The method is the same; only the labelling place changes.

## What each file is for

| File | What it is |
|---|---|
| [`PROMPT.md`](PROMPT.md) | The method as one pasteable block. Copy the text between the two horizontal rules into a new chat in ChatGPT, Gemini, Claude, or another assistant. |
| [`SKILL.md`](SKILL.md) | The same method, wrapped for tools that load [Agent Skills](https://agentskills.io). |
| [Eval Lab annotator](https://awafaey0.github.io/product-builders/eval-lab/annotator/) | The public labelling page this skill always uses. [Source](../../annotator/annotator.html). |

## Try it on the exercise

The [support-germany](../../examples/01-support-bot/) practice set has 20 real outputs to label. Open the public page, click Use the sample (or download [`start/eval-set.csv`](../../examples/01-support-bot/start/eval-set.csv)), and paste [`data/policy.txt`](../../examples/01-support-bot/data/policy.txt) as the policy.
