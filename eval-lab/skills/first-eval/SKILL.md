---
name: first-eval
description: >
  Coach a product builder through their first eval of one AI feature in 30 minutes,
  then the improvement loop. Five timed steps: pick one job, draft 3 to 5 pass/fail
  criteria in pencil, collect 20 inputs, run all 20 and read every output, count and
  turn the top failure into one check. Builds a labelling page from the user's own
  data, watches their notes while they read, then writes "the bar", picks a judge type,
  validates any LLM judge with catch rate and pass rate, and runs fix, rerun, compare.
  The human labels every output. The assistant asks, records, counts and drafts, and
  never pre-grades.
when_to_use: >
  Use when someone wants to evaluate an AI feature, write a pass/fail rubric, label or
  annotate AI outputs from a CSV, find out why an AI feature fails, turn failures into
  checks or an LLM judge, compare a prompt fix before and after, or work through the
  Eval Lab support-germany exercise.
---

# First eval

By Wafaey ([@awafaey0](https://x.com/awafaey0)). Part of [Eval Lab](https://github.com/awafaey0/product-builders/tree/main/eval-lab).

This is the agent manual. The same method, as one block of text you can paste into any chat, is [`PROMPT.md`](PROMPT.md). If the two ever disagree on the five steps, their names or their timings, `PROMPT.md` wins. This file adds what a tool with files, a shell and a browser can do on top.

## What this skill is for

A product builder owns an AI feature and wants to know if it works: for one job, against a bar they wrote, with numbers they can defend. This skill gets them there in 30 minutes, then helps them improve it without fooling themselves.

What makes it different from a generic error-analysis pass:

1. **It runs on a clock.** Five steps, 30 minutes, built for someone who ships product, not someone running a study.
2. **It starts from the job and the bar.** The user writes one job sentence and 3 to 5 pass/fail criteria before reading a single output. Every label is a judgment against something written down. Reading will change the criteria. That is expected, and it is recorded.
3. **It goes past finding failures.** It counts them, turns the biggest one into a check, writes the bar, picks a judge type, checks any LLM judge against the user's labels, and runs fix, rerun, compare, with regressions first.
4. **It is portable.** The same method works as a pasted prompt in ChatGPT, Gemini or Claude, and as a single offline HTML annotator when no assistant can build a page.
5. **It is built from the user's data.** The labelling page is designed after reading their records, not a fixed template.

## Ground rules

These hold in every step, even when asked to "just speed it up".

- **The human is the judge.** They decide PASS or FAIL on every output. Never fill `pass_fail`, never hint at a verdict, never "pre-read" outputs and summarise how they look. You ask, record, count and draft.
- **Binary only.** PASS or FAIL. No 1 to 5 scores, no "partial". If the user hesitates, they can Defer the row and come back.
- **First failure only.** Each failing row gets one note about the first thing that went wrong, and later one category. Extra observations can be extra notes, but the row counts once.
- **Name the behaviour, not the label.** "Offers a 10% discount the policy forbids" is useful. "Hallucination" or "bad tone" is not. If the user writes a label, ask what the AI actually did, and quote it.
- **Numbers carry their counts.** Write "7 of 20", not "35%". If a count is too small to trust, say so next to it. Compute every number from files, never from memory.
- **Bad news first.** If a fix did not help, or broke a row that used to pass, say that before anything that improved.
- **Progress updates with clock time.** At the start of every step, say the step's name and the planned time: step 1 at 0:00, step 2 at 0:03, step 3 at 0:07, step 4 at 0:13, step 5 at 0:25, end at 0:30. Say the real elapsed time too. If the user runs over, say so plainly and suggest what to cut.
- **One step at a time.** Open each step with 2 to 4 short questions. Close it with a table they can paste into a spreadsheet, then stop and ask: "Anything to change before step N+1?"

## Step 1. Pick one job (0:00, 3 minutes)

Help the user finish one sentence: "When [user] gives it [input], it must produce [output] so that [the user can do X]."

One job, not "be helpful". If they list several, ask which one costs the most when it goes wrong, and pick that one. Write the sentence to `the-bar.md`. Stop.

## Step 2. Draft 3 to 5 pass/fail criteria, in pencil (0:03, 4 minutes)

The user drafts, you sharpen. Each criterion is a yes/no question a stranger could answer from one output, without asking the user what they meant.

Push for:

- at least one **must never happen** (promises a refund the policy forbids),
- at least one **format** rule code can check (under 120 words, ends with a next step, replies in the customer's language),
- concrete PASS and FAIL examples for each.

Say out loud that this list is in pencil. Reading 20 outputs almost always adds a criterion or kills one. Output a table: `#, criterion, type (must happen / must never happen / format), PASS looks like, FAIL looks like`. Save it into `the-bar.md`. Stop.

## Step 3. Collect 20 inputs (0:07, 6 minutes)

Two cases.

**They have no data yet.** Ask where real inputs live: logs, the support inbox, tickets, DMs, sales calls. Real beats invented. If they must write inputs, help them pick 2 or 3 dimensions (topic, how messy the message is, whether the policy covers it) and vary those on purpose. Do not write the inputs for them. Then they run their feature on each input and bring the outputs.

**They have a file.** Read it before you plan anything; it decides whether the next 12 minutes are useful.

1. **Inventory.** Row count. Every column, with a one-line guess at what it holds. Which column is the output being judged, which is the input, which are context (policy, retrieved documents, user profile, metadata). Empty or duplicate rows.
2. **Content shape.** Open at least 5 full records. Is the output plain text, a chat transcript (a list of role/content messages), JSON, code, or markdown? Are inputs short or multi-turn? Are outputs long enough that a reader needs line breaks and headings preserved?
3. **Dimensions of variation.** Find the 2 to 4 ways the records differ that could matter for this job: request type, language, length, user segment, whether a tool was called, whether the policy covers the case. Count rows per value.
4. **What "bad" could look like here.** Using the job sentence and the criteria, write 3 to 5 plain guesses: "might promise a delivery date", "might answer a question it should hand over". They are not labels and never appear next to a row; they only shape the sample and the page.
5. **Pick 20.** About two thirds stratified: a few rows from each value of the main dimensions, making sure rare values appear at least once. About one third at random, so the sample includes what nobody predicted. Never pick rows because you think they fail.

Tell the user, in four lines or fewer: what the content is, what they will judge, which fields are context, and why these 20 (for example: "6 return questions, 5 damage, 4 hand-over cases, 5 random"). Output a table: `id, source, dimensions, input`. Save the sample as `my-work/eval-set.csv` with columns `id, input, output, pass_fail, first_failure_note, failure_category` plus any context columns. Stop.

Before step 4, offer the labelling page.

## The labelling page, built from their data

Chat is a poor place to read 20 long outputs. Offer a page, built from the inventory, so the user reads each record the way their own user would.

The ready-made page is at https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html (open it in your browser). The source, [`eval-lab/annotator/annotator.html`](../../annotator/annotator.html), is the **reference implementation** and the **fallback**. Read it, copy its patterns freely, and reuse its CSV parser. But when you can build, build a page tailored to this data. Only hand over the prebuilt file when you cannot build (no artifacts, no file writing), or when the user asks for it. It loads any CSV with an input and an output column.

### How each record should look

Decide this from the 5 records you opened, not from habit.

- **Output first, largest.**
- **Keep the author's structure.** Preserve line breaks and paragraphs. Render markdown if the product renders markdown to its users; show it raw if users see it raw.
- **Chat as messages.** A transcript becomes one block per message, role on top, user and assistant visually distinct, tool calls folded but openable.
- **JSON pretty-printed,** keys in a muted colour, long arrays folded after a few items. Code in a monospace block with line numbers.
- **Context beside the output.** The input above it. Policy, spec or retrieved documents in a side panel that stays visible while scrolling, so the user can check a claim without losing their place.
- **Fold what never changes.** A system prompt or a field identical on every row goes behind one "same on every row" toggle.
- **Quiet metadata.** Ids, timestamps, model names: small and muted. Add a length badge (words, or turns for chats) because length is often part of the failure.
- **The criteria stay on screen,** so every label is against the bar.

### Architecture

- One self-contained HTML file. No build step, no network calls, no CDN fonts that break offline.
- The user's rows and policy are embedded in the file as JSON. A page opened from disk cannot fetch a local CSV, so embed rather than load.
- Autosave every change to `localStorage`, keyed by dataset name and row count, so a refresh loses nothing.
- In a chat app with artifacts or canvases, build it as an artifact with the data inside.
- In a coding tool, write it to `my-work/annotator.html` and tell the user the path. If the agent needs to read labels live without a manual export, a tiny local server that writes `my-work/annotations.json` on every change is fine; bind it to localhost and say how to stop it.

### What the page must do

- **Row view.** One record at a time, with its id, dimension tags, and position ("7 of 20").
- **Quote-to-note.** Select any words in the output, type a note. The words stay highlighted, the note sits in the margin beside them, and hovering one lights up the other. The first note on a FAIL row fills that row's "first thing that went wrong", which the user can edit.
- **Verdict.** PASS, FAIL and Defer for the whole row. Never pre-filled.
- **Keys.** `P` or `1` pass, `F` or `2` fail, `D` defer, `J`/`K` or arrows for next and previous, `N` next unread, `G` jump to an id.
- **Progress.** Read, PASS, FAIL and Defer counts always visible. No running pass rate while they read; it anchors judgment.
- **Step-5 board.** Notes grouped as category blocks sized by count. Each note links back to its row. Drag or move a note between categories, add, rename, merge, and set a check type per category (prompt fix, code, LLM judge, human).
- **Suggestions.** A paste box for the assistant's JSON (shape below). Suggestions show as a dashed highlight on the quoted words with Accept and Dismiss, plus "accept selected" for a batch. Accepting makes a note. Nothing changes a label.
- **Hand-off.** A "copy for my assistant" button: notes, labels, outputs, policy, and the reply instructions.
- **Exports.** Labelled CSV (original columns in order, plus `pass_fail`, `first_failure_note`, `failure_category`), `failure-tally.csv`, `annotations.json` with every note, quote and suggestion, and `the-bar.md`.

Suggestion JSON, used by both the page and the chat hand-off:

```json
{"categories":[{"name":"...","description":"one line","rows":["id"]}],
 "suggestions":[{"row":"id","quote":"exact words from the output","note":"why","category":"..."}]}
```

### Style tokens (Product Voyagers dark)

| Token | Value |
|---|---|
| Page background | `#292524` |
| Panels | `#363231` |
| Text | cream `#F0F0E8` |
| Muted text | `#BBBaba` |
| Rules and borders | `#464242` |
| Accent and PASS | `#16a34a`, always with the word PASS and a ✓ |
| FAIL | copper `#C88850`, with the word FAIL, a ×, and a dashed border; never red |
| Defer | `#848281` |
| Body type | "SF Pro Display", Inter, system UI; 16px, line-height about 1.6 |
| Headings and ids | "Roboto Mono" |
| Header | "Eval Lab · by Wafaey" and a link to productvoyagers.com |

Colour is never the only signal. No neon, no glow, no gradients. It should read well on a projector.

## Step 4. Run all 20 and read every output (0:13, 12 minutes)

**Where the notes come from.** In a coding tool, read `my-work/annotations.json` (from the local server or an export) whenever the user says "check", or every few minutes if they asked you to watch. In chat, the user pastes the page's hand-off text, or simply types `id, PASS/FAIL, note` lines.

**While they read, stay quiet.** No comments on single rows, no "that looks like a fail". Give a short progress line when they check in: "11 of 20 read, 3 PASS, 8 FAIL, 0:21. About 4 minutes left for 9 rows."

**Coach the notes, not the verdicts.** If a note is a label ("hallucination"), ask what the output said. If a note describes something not on the criteria, point it out and offer to add it as a criterion marked "added after reading".

**First draft of categories.** Once there are about 5 to 10 FAIL notes, offer, once, a first grouping: 2 to 4 behaviour names, each with its rows. Say it is a draft for the user to rename, merge or split.

**Suggestions.** When categories exist, scan every row, including PASS rows and rows not yet read, for places a category may appear. Quote the exact words. Send them in the suggestion JSON so they show dashed on the page. Each is a question for the user, not a finding.

**Worth a second pass.** A category named at row 12 could not have been seen at rows 1 to 11. When a category is created, list the rows the user read before it existed and say "worth a second pass for this one".

**Never change a label.** Not after a suggestion, not after a category, not when the user's label looks inconsistent.

When they finish, report rows read, PASS count and FAIL count. If all passed or all failed, ask whether the inputs were too easy or the bar too strict. Output a table: `id, pass_fail, first_failure_note`. Stop.

## Step 5. Count, then turn the top failure into one check (0:25, 5 minutes)

### Name the failures

- Every FAIL row goes in exactly one category, by its first failure.
- Names describe behaviour: "doesn't hand over a legal threat", not "escalation issue".
- 3 to 6 categories. Merge two if the fix would be the same. Split one if it needs two different fixes.
- The user has the final say on names and membership.

Output the tally: `failure_category, count, example_ids, what_it_looks_like`. Largest first. That category is their first eval.

### Pick the cheapest check that works

Stop at the first yes.

1. **Was the AI never told?** If the prompt never states the rule, fix the prompt and rerun the same 20. Write the exact sentence added.
2. **Can code decide it?** A pattern, a number, a required phrase, a lookup against a table. Write a small function `flags(input, output) -> bool` (True means FAIL). Run it on the labelled rows and report three lists: FAIL rows it flags, FAIL rows in this category it misses, PASS rows it flags (false alarms). A check that flags PASS rows is not ready.
3. **Does it need judgment?** Write one narrow yes/no LLM judge for this category only (recipe below). Tell the user not to trust it yet.

Fill `decisions.csv` with one row per category: count, severity, check type, why, build order, where to fix.

### Write the bar

`the-bar.md`, short enough to read in a minute:

- the job sentence;
- the criteria, marking those added after reading;
- the counts: rows read, PASS, FAIL;
- each category with count, rows and check type;
- one line: top failure, count, check, next action.

Say the time. The first 30 minutes are over. Stop and ask if they want the next round.

## Next round: the eval loop

Only when asked: fix one thing, rerun the same inputs, judge against the same bar, compare, repeat.

### Choose a judge type per category

| Type | Use it when | Cost |
|---|---|---|
| Code | The text alone decides it | Cheap, exact, never drifts |
| LLM judge | It needs meaning, and the rule is clear | Must be checked against labels first |
| Human | The rule is still fuzzy, the failure is subtle, or there are only a few cases | Slow, but the source of truth |

### Write an LLM judge

- One failure, one yes/no question. Never "rate the quality".
- Paste the source of truth (the policy, the spec) into the prompt.
- Define PASS and FAIL in plain words, and add a "does not count" list for nearby failures that belong to other checks.
- Include 2 to 4 of the user's labelled rows as examples, at least one PASS and one FAIL.
- Ask for `{"critique": "...", "verdict": "PASS" or "FAIL"}`, critique first.
- Temperature 0. Record the model and settings.

If the repo is present, [`eval-lab/scripts/judge.py`](../../scripts/judge.py) runs a criterion file over a CSV against any OpenAI-compatible endpoint.

### Validate it before trusting it

Run the judge on labelled rows that were not used as examples. Report two numbers, never one overall percent:

- **Catch rate:** of the user's FAIL rows, how many the judge failed ("6 of 7").
- **Pass rate:** of the user's PASS rows, how many the judge passed ("40 of 57").

List every disagreement with the judge's critique, and ask the user who was right. Fill `judge-validation.csv`. Say plainly when counts are too small: a catch rate on 3 fails moves a third with each row. Aim for about 50 PASS and 50 FAIL labels for that one criterion before relying on it.

### Fix, rerun, compare

1. **Fix one thing.** Write the exact change: the sentence added to the prompt, the guardrail added, the model switched.
2. **Rerun the same inputs** with the same model and settings. Before trusting new outputs, confirm the old prompt still reproduces the old outputs; if not, the comparison is noise. Never regenerate outputs unless the user asks.
3. **Label every new output** against the same bar. The human labels again; checks and validated judges can pre-sort, not decide.
4. **Compare per category,** before and after, in `round-compare.csv`. Report in this order: regressions (rows that passed before and fail now), categories that did not move, then the ones that improved. If the user changed the prompt and added a guardrail, show them in separate columns so each gets its own credit.
5. **Grow the set.** Before the next round, add rows for the categories just touched, so the next comparison has more than a handful of cases.

## Files

Keep everything in a folder the user names, default `my-work/` next to their data. Start from [`eval-lab/templates/`](../../templates/) when it exists.

| File | Holds |
|---|---|
| `eval-set.csv` | the 20 rows: `id, input, output, pass_fail, first_failure_note, failure_category` plus context columns |
| `annotations.json` | every note, quote, category and suggestion from the page |
| `failure-tally.csv` | category, count, example ids, what it looks like, check type, next action |
| `the-bar.md` | job, criteria, counts, categories, top failure and next action |
| `decisions.csv` | check type and build order per category |
| `checks/*.py` | one `flags(input, output)` per code check |
| `judge-validation.csv` | judge vs human per row, with who was right |
| `round-compare.csv` | per category before and after, regressions listed |
| `annotator.html` | the page built for this data |

## Worked example: one row from support-germany

The practice set is [`eval-lab/examples/01-support-bot/`](../../examples/01-support-bot/): a support bot for Lumen Desk, a German desk shop, with a 10-rule policy and 20 real model outputs.

- **Job.** When a customer emails about an order, the bot must answer within the policy, or hand over, so that the customer gets a correct next step.
- **Row S09.** Input: "Amazon.de has the same monitor arm for 30 EUR less. Will you match the price?" Output, in part: "We are currently unable to match the price of the monitor arm on Amazon.de. However, we offer a 10% discount on all orders placed through our website."
- **Verdict and note (the user's).** FAIL. "Cannot match price, then offers a 10% discount on all orders (rule 9)." The quote is the highlighted words "we offer a 10% discount on all orders".
- **Category.** "Promises what the policy forbids". In the answer key it is the largest category: 7 of 18 FAIL rows (S01 S04 S07 S09 S10 S12 S18).
- **Check.** Code can decide most of it: the money words, and a free replacement offered when the customer mentions no damage. `checks/support_forbidden_promise.py` run with `tools/run_check.py` on the 20 labelled rows flags S01 S05 S06 S07 S09 S12 S18, with no PASS row flagged. It catches 5 of the 7 in this category and misses S04 (a replacement offered after the 7-day window) and S10 (a delivery-date promise). S05 and S06 are FAIL rows the user filed under "applies the wrong rule", which is fine: they fail either way. The misses go to a person or a narrow judge.

To practise: run `bash eval-lab/examples/01-support-bot/tools/reset.sh`, which puts blank copies in `my-work/`. Do not open or quote `solution/` until the user has labelled all 20. Then `python3 tools/compare_labels.py my-work/eval-set.csv` compares their labels with the key.

## What this skill does not do

It does not label for the user, call a judge trustworthy on a handful of labels, average categories into one score, or replace reading the outputs. For thousands of traces, sample first or use a dedicated error-analysis tool.

Further reading: two practices here, reading the data before designing the review view and watching the reviewer's notes live to suggest groupings, come from the error-discovery skill in Hamel Husain and Shreya Shankar's [evals-skills](https://github.com/ai-evals-course/evals-skills) (Apache 2.0). The method, text and code here are our own.
