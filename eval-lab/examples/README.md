# Examples

Three worked examples of the eval loop. Practise on someone else's AI before you run it on yours, or open one to see what finished files look like. The core of Eval Lab (skills, annotator, templates, scripts) lives one folder up and works on your own feature.

| Example | What you practise | Time | Start here |
|---|---|---|---|
| [`01-support-bot/`](01-support-bot/) | All five steps, then the next round: a support bot for a fictional German furniture store. Label 20 replies against an 11-rule policy, group the failures, turn the top one into a code check, check an LLM judge against labels, apply a prompt fix and read the regressions. Real model outputs. | 30 min for steps 1 to 5, about 30 more for the next round | [`01-support-bot/README.md`](01-support-bot/README.md) |
| [`02-meeting-summarizer/`](02-meeting-summarizer/) | What every file looks like after the 30 minutes, for a made-up meeting summarizer. Illustrative: made-up transcripts and numbers. | 10 min to read | [`02-meeting-summarizer/README.md`](02-meeting-summarizer/README.md) |
| [`03-fail-files/`](03-fail-files/) | Step 4 and step 5 on three jobs (support replies, invoice extraction, meeting notes): 94 real outputs, a no-key scorer for your labels and your check, and 21 worked failure cases. Real model outputs. | 20 to 40 min per job | [`03-fail-files/README.md`](03-fail-files/README.md) |

Example 1 also loads in the [annotator](../annotator/) with one click ("Use the sample"), and its rerun loads in round 2 ("Load sample round 2").

Labels in the answer keys of examples 1 and 3 were made by one reader. Treat them as a key to argue with, not ground truth.
