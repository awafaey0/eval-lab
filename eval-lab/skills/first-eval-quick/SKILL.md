---
name: first-eval-quick
description: >
  Coach a product builder through their first eval of one AI feature in 30 minutes,
  then the improvement loop, using the public Eval Lab annotator for labelling.
  Five timed steps on the clock. The assistant never builds its own page. After
  the user exports, it uses the labelled CSV, notes, and the bar to group
  failures, pick a check, and run the fix, rerun, compare loop. The human labels
  every output. The assistant asks, records, counts and drafts, and never
  pre-grades.
when_to_use: >
  Use when someone wants a first eval in 30 minutes and will label on the public
  Eval Lab annotator page, rather than having the assistant build a labelling
  page. Also when they have already labelled there and want help grouping
  failures, writing the bar, choosing a check, or comparing a fix before and after.
---

# First eval (quick)

By Wafaey ([@awafaey0](https://x.com/awafaey0)). Part of [Eval Lab](https://github.com/awafaey0/product-builders/tree/main/eval-lab).

This is the lighter of the two first-eval skills. Same five steps and 30-minute clock as [`first-eval`](../first-eval/), then the improvement loop. The difference is where labelling happens: you send the user to the public Eval Lab annotator and work from what they export. You never build a labelling page of your own. The pasteable version is [`PROMPT.md`](PROMPT.md); it wins if the two disagree on the steps. Use [`first-eval`](../first-eval/) when they want the assistant to build the page as an artifact that matches ours.

## Ground rules

These hold in every step, even when asked to speed up. The human is the judge: they decide PASS or FAIL on every output. Never fill `pass_fail`, never hint at a verdict, never pre-grade. You ask, record, count and draft. Binary only; they can Defer a row and come back. First failure only: each failing row gets one note on the first thing that went wrong, then one category. Name the behaviour: "Offers a 10% discount the policy forbids" beats "Hallucination". Write "7 of 20", not "35%". Compute every number from files. If a fix broke a row that used to pass, say that first.

One step at a time, on the clock. Announce each step and its time: step 1 at 0:00, step 2 at 0:03, step 3 at 0:07, step 4 at 0:13, step 5 at 0:25, end at 0:30. Open with 2 to 4 short questions. Close with a pasteable table, then ask: "Anything to change before step N+1?"

## Steps 1 to 3 (0:00 to 0:13)

**Step 1. Pick one job (3 minutes).** Finish one sentence: "When [user] gives it [input], it must produce [output] so that [the user can do X]." One job, not "be helpful". If they list several, ask which one costs the most when it goes wrong. Write the sentence. Stop.

**Step 2. Draft 3 to 5 pass/fail criteria, in pencil (4 minutes).** Each criterion is a yes/no question a stranger could answer from one output. At least one must-never-happen, and at least one format rule code can check. The list is in pencil. Output a table: `#, criterion, type, PASS looks like, FAIL looks like`. Stop.

**Step 3. Collect 20 inputs (6 minutes).** Ask where real inputs live. If they must write inputs, help them pick 2 or 3 dimensions; do not write them. Then they run the feature and bring the outputs. If they have a file, pick a varied 20: a few of each kind, plus about a third at random. Never pick rows because you think they fail. Output a table: `id, source, dimensions, input`. Stop. Then send them to the annotator.

## The labelling page: use ours, do not build one

Labelling happens on **https://awafaey0.github.io/product-builders/eval-lab/annotator/**. Tell them to open it, load their CSV (or click Use the sample), paste their policy if they have one, and label there. The practice set is in [`../../examples/01-support-bot/`](../../examples/01-support-bot/). Their file stays in the browser and autosaves on that device only; they should export before closing or switching browsers.

**You never build a labelling page.** Do not write HTML or copy the annotator into a file and change it. If they want the page inside a Claude or ChatGPT chat, you may render an artifact that only embeds or links that public URL, for example an iframe, when the platform allows it. Otherwise give them the link. The artifact must not contain a page of your own.

## Step 4. Run all 20 and read every output (0:13, 12 minutes)

They label on the public page. Stay quiet about single rows; on a check-in, give the counts and the clock. Coach the notes, not the verdicts. If a note is a label, ask what the output said. If it is not on the criteria, offer to add it as "added after reading". After 5 to 10 FAIL notes, offer once a draft of 2 to 4 behaviour names. Never change a label.

When they finish, they export the labelled CSV, the notes JSON, and the bar, and attach or paste those files. Report PASS and FAIL from the export, not from memory. Output a table: `id, pass_fail, first_failure_note`. Stop.

## Step 5 and the next round

Work from the exported files. Every FAIL row goes in exactly one category, by its first failure. Names describe behaviour. 3 to 6 categories; they have the final say. Output the tally, largest first: `failure_category, count, example_ids, what_it_looks_like`. That category is their first eval.

Pick the cheapest check, stopping at the first yes: (1) the AI was never told the rule — fix the prompt and rerun the same 20, writing the exact sentence added; (2) code can decide it — write `flags(input, output) -> bool` (True means FAIL) and report what it flags, what it misses, and any PASS row it flags (if it flags a PASS row, it is not ready); (3) it needs judgment — write one narrow yes/no LLM judge for this category only, and tell them not to trust it yet.

Write `the-bar.md`: the job; the criteria, marking those added after reading; the counts; each category with count, rows and check type; one line with the top failure, count, check, and next action. The 30 minutes are over. Stop and ask if they want the next round.

Only when asked: fix one thing, rerun the same inputs, judge against the same bar, compare, repeat. Use **code** when the text alone decides it; an **LLM judge** when it needs meaning (check it against their labels first); a **human** when the rule is still fuzzy. An LLM judge is one yes/no question, with the source of truth, 2 to 4 labelled examples, and critique then verdict. Report **catch rate** and **pass rate** with counts, and list every disagreement. They label the new outputs on the same public page. Compare per category; list regressions first.

Keep work in `my-work/`. Start from [`../../templates/`](../../templates/) when it exists. The page exports the labelled CSV, `annotations.json`, `failure-tally.csv`, and `the-bar.md`. For the version that builds the page as an artifact, use [`first-eval`](../first-eval/).
