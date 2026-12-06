# Annotator

One HTML file for steps 4 and 5, and for round 2: read every output, write what went wrong in your own words, group your notes into failure categories, export the bar, then load your rerun, label it against the same bar and see before and after. No server, no account.

Your file stays in your browser. Nothing is uploaded. Work autosaves on this device only, so export before you close or switch browsers.

**Open it in your browser:** [https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html](https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html). It opens empty on **Upload your CSV** (drag and drop, or choose a file). No file yet? **Use the sample** loads [Example 1, the support bot](../examples/01-support-bot/), and **Download sample CSV** gives you the same file. You can also download [`annotator.html`](annotator.html) and open it offline. Source: [`annotator.html`](annotator.html).

If you come back to a browser that has saved work, the first screen offers **Continue where you left off** or **Start fresh**. Nothing is restored silently. **Start over** (top right, after you load a file) deletes everything the page saved on this device, after a confirm.

![The annotator on row S03 of the exercise: the output with a quoted phrase highlighted, the note beside it, PASS, FAIL and Defer buttons, and the policy on the right. (Taken before the start screen and round 2 were added.)](../assets/annotator.png)

## How it works

| Tab | What you do |
|---|---|
| 1 Pick one job | Fill in the job sentence. |
| 2 Draft 3 to 5 pass/fail criteria | Write yes/no questions. They stay visible while you read. |
| 3 Collect 20 inputs | Check the CSV you loaded (any file with an input and an output column), load a different one, then add the policy or spec the outputs must follow: type or paste it, upload a `.txt` or `.md` file, or (for the sample) click **Use the sample policy**. Nothing is attached for you, and you can skip it if your data has no policy. |
| 4 Run all 20 and read every output | One row at a time, with your criteria and the policy beside it. The policy you added in step 3 is the first card on the right, as spaced paragraphs and numbered rules, with an **Edit** button. For the sample the panel is titled "The bot's policy (what we judge against)"; for your own CSV it is "Your policy or spec". If you added none, it says so and links back to step 3. Select words in the output to quote them in a note; the words stay highlighted and the note sits in the margin. Mark the row PASS, FAIL or Defer. Your first note becomes the row's "first thing that went wrong". |
| 5 Count, then turn the top failure into one check | Your notes appear as blocks, one per category, sized by count. Add or rename categories and move notes between them. Or copy your notes to any assistant, paste back its grouping and its suggestions, and accept or dismiss each one. Pick a check type for each category. |
| Export the bar | Download `bar.md` (the job, criteria, categories, counts and the loop), the labelled CSV, a failure-tally CSV and a JSON file with every note and quote. |
| Round 2 | Fix one thing, rerun the same inputs, then load the new outputs (a CSV with the same ids). A **What changed** card comes first, with a box to write what you changed (saved in this browser). It is empty for the sample too: nothing about the fix is hard-coded in the page. The sample has **Load sample round 2** and **Download sample round 2 CSV** (also `../examples/01-support-bot/data/support-bot-round2-after-prompt-fix.csv`): the same 20 messages after one prompt fix. For Example 1, copy the paragraph from `../examples/01-support-bot/data/prompt-fix.md` into the box. Label every row PASS or FAIL against the same bar with the same screen, and put each FAIL in one of your categories (or add a new one). Your round 1 label sits beside each row. |
| Before / after | The same ids in both rounds. Regressions first (passed before, fail now), then the failure categories that did not move, then those that improved, each with before and after counts and clickable row ids. Download `round-compare.csv` (the layout of [`../templates/round-compare.csv`](../templates/round-compare.csv), plus the row ids). For the sample, an answer-key check appears after you read all 20. |

Keys in step 4 and round 2: `P` or `1` pass, `F` or `2` fail, `D` defer, `C` comment, arrows or `J`/`K` next and previous, `N` next unread, `G` go to a row id, `U` clear.

## Your own CSV

- A header row is required. Comma, semicolon and tab files all work, and quoted fields can contain line breaks.
- Column names are matched in any case: `input`, `prompt`, `question` or `message` for the input; `output`, `response`, `answer` or `reply` for the output; optional `id`, `pass_fail` (or `label`, `verdict`), `first_failure_note` (or `note`, `comment`), `failure_category`, and `context` (or `policy`, `reference`).
- An input or output that is a JSON list of `{"role", "content"}` messages is shown as a conversation.
- The labelled CSV you export keeps your columns in their order and fills `pass_fail`, `first_failure_note` and `failure_category`, the same layout as [`../templates/eval-set.csv`](../templates/eval-set.csv).

## The assistant hand-off

In step 5, **Copy notes for my assistant** copies your notes, labels, outputs and policy with instructions. Paste that into any assistant. It replies with JSON listing categories (which FAIL rows go where) and suggestions (quotes in other rows where a category may appear). Paste the reply into the box and press **Import the reply**. Categories group only rows you marked FAIL. Suggestions show with a dashed highlight until you accept or dismiss them. Nothing changes your PASS or FAIL labels.

## Reading comfort

Inter (loaded from Google Fonts) for all text, with the system font as the fallback when you are offline. No monospace. Body text is 17 px and the text you read is 18 px with generous line spacing, on a dark theme with high-contrast text, sized to read on a projector. The font is the only thing the page fetches; your CSV never leaves the browser.

## For maintainers

- `python3 build_annotator.py` re-embeds the sample (20 rows from `../examples/01-support-bot/start/eval-set.csv`, the policy, the round 1 answer key that is shown only after all 20 rows are read, and the round 2 rerun and key) and rewrites `../examples/01-support-bot/start/eval-set-round2.csv` and the two CSVs in `../examples/01-support-bot/data/` (`support-bot-round1.csv`, `support-bot-round2-after-prompt-fix.csv`). The round 2 outputs come from `outputs/round2-fixed.csv`, the first 20 ids, with nothing new generated.
- `node test_annotator.mjs` tests the CSV parsing and the embedded data (11 tests, no dependencies).
- `node test_browser.mjs [--shots DIR]` runs the whole flow in headless Chrome on a fresh profile (27 checks: empty start, upload, start over, sample, the policy card, labelling, continue and start fresh, step 5, exports, round 2 from the data/ CSVs, before/after, 0 console errors, no overflow at 1024 and 1280). Needs Chrome or Chromium (`CHROME=/path` to override).

The flow (notes written on the text, grouped into failure modes, suggestions you accept or dismiss) follows the error-discovery skill in Hamel Husain and Shreya Shankar's [evals-skills](https://github.com/ai-evals-course/evals-skills). The design and code here are our own. MIT licence.
