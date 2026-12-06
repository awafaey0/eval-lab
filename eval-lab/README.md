# Eval Lab

Hands-on practice for checking whether your AI product does its job. You look at real outputs, judge them yourself, and turn what you find into checks you can run again after every change.

**Start here:** run your first eval in 30 minutes with 20 examples. **Then go further:** each example is a different product with real outputs to label, and more are on the way.

By [Wafaey](https://x.com/awafaey0) — applied AI product lead, founder of [fustat.ai](https://fustat.ai), cofounder of [rituals.pm](https://rituals.pm). Writes about judgment, evals and staying human at [Product Voyagers](https://www.productvoyagers.com).

Use this lab to move from *it looks fine* to *I know what fails, how often, and whether my fix worked*.

Templates, a page for reading outputs in the browser, a prompt that works in any AI assistant, and three worked examples with real or illustrative outputs.

Companion to the article "Your First Eval in 30 Minutes".
<!-- TODO(article-url): add the article link on the line above once it is published. This is the only place. -->

## Who it is for

Product builders who ship AI features (founders, PMs, designers, engineers) and know they should "have evals" but have not started. You need no dataset team, no eval platform and no code until step 5. You need one job, a few yes/no questions, 20 inputs, and the patience to read every output.

## Start in 2 minutes

Pick one way in. All three follow the same five steps.

| Way in | Use it when | Start here |
|---|---|---|
| **Annotator in your browser** | You have a CSV of inputs and outputs, or want to try Example 1 now | [Open it in your browser](https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html). Upload your CSV, or click "Use the sample". [Source](annotator/annotator.html). |
| **Prompt in any assistant** | You work in ChatGPT, Gemini, Claude or another chat app | Copy [`skills/first-eval/PROMPT.md`](skills/first-eval/PROMPT.md) into a new chat. |
| **Skill in Claude Code** (or another tool that reads Agent Skills) | You work in a repo and want the assistant to keep files and run checks | Clone this repo, run `claude` in the root, type `/first-eval`. Install notes: [`skills/first-eval/README.md`](skills/first-eval/README.md#install-it-as-a-skill). |

Want to practise on someone else's AI first? Do [Example 1, the support bot](examples/01-support-bot/): 20 real replies from a support bot, a policy, and an answer key to argue with.

To run this on your own feature, bring a CSV of inputs and outputs. How to feed that file, how the prompt differs from the Claude skill, and when the assistant should build a labelling page in the chat: [`skills/first-eval/README.md`](skills/first-eval/README.md).

## The eval loop

Look at real outputs. Write down what went wrong. Turn the biggest failure into a bar: a clear pass or fail for this job. Check every output against that bar. Fix one thing. Run the same examples again, and compare before and after. Then repeat.

```mermaid
flowchart LR
    Look[Look at real outputs] --> Write[Write down what went wrong]
    Write --> Bar[Turn the biggest failure into a bar]
    Bar --> Check[Check every output against the bar]
    Check --> Fix[Fix one thing]
    Fix --> Again[Run again and compare]
    Again -->|repeat| Look
```

You cannot improve what you do not look at. A reply that reads well can still be wrong. A fix can break something that used to work, so compare before and after, and look at what broke first. The bar is written in pencil: reading outputs will change what you think "good" means. Keep the same examples when you rerun, or you will not know what actually moved.

The first pass through this loop is the five steps below. It takes 30 minutes and leaves you with the bar. Then you fix, rerun, and go around again.

## The five steps

These are the steps from the article, with the same names and times. Each row shows the blank file you fill in and where Example 1's filled-in version lives.

| Step | Time | What you do | Your file | Example 1 solution |
|---|---|---|---|---|
| **1. Pick one job** | 3 min | One user, one input, one output, one sentence. Not "be helpful". | [`templates/30-minute-worksheet.md`](templates/30-minute-worksheet.md) | [`step-2-the-bar.md`](examples/01-support-bot/solution/step-2-the-bar.md) (top) |
| **2. Draft 3 to 5 pass/fail criteria, in pencil** | 4 min | Yes/no questions a stranger could answer from one output. One "must never happen", one that code can check. No 1 to 5 scales. | [`templates/rubric.md`](templates/rubric.md) | [`step-2-the-bar.md`](examples/01-support-bot/solution/step-2-the-bar.md) |
| **3. Collect 20 inputs** | 6 min | Real inputs first. If you write them, vary 2 or 3 dimensions on purpose. Inputs only. | [`templates/eval-set.csv`](templates/eval-set.csv) | [`start/eval-set.csv`](examples/01-support-bot/start/eval-set.csv) |
| **4. Run all 20 and read every output** | 12 min | PASS or FAIL for each, plus one plain line on the first thing that went wrong. Add failures that were not on your list. | [`annotator/`](annotator/) or the same CSV | [`step-4-eval-set.csv`](examples/01-support-bot/solution/step-4-eval-set.csv) |
| **5. Count, then turn the top failure into one check** | 5 min | Group the notes into categories and count. Missing instruction? Fix the prompt. Code can check it? Write the assertion. Needs judgment? One narrow judge. | [`templates/failure-tally.csv`](templates/failure-tally.csv) | [`step-5-failure-tally.csv`](examples/01-support-bot/solution/step-5-failure-tally.csv), [`step-5-check-decisions.csv`](examples/01-support-bot/solution/step-5-check-decisions.csv) |

3 + 4 + 6 + 12 + 5 = 30 minutes. A printable walk-through with checkboxes is in [`templates/30-minute-worksheet.md`](templates/30-minute-worksheet.md).

![The five steps on a 30-minute timeline: pick one job (3 min), draft pass/fail criteria (4 min), collect 20 inputs (6 min), run and read all 20 (12 min, the longest), count and add one check (5 min).](assets/30-minute-eval.png)

## The next round: fix, rerun, compare

After the 30 minutes you have 20 labelled rows and one check. The next round tests a change.

1. **Choose the judge type for each category.** Code when a rule on the text decides it. An LLM judge when it needs meaning: one narrow yes/no question, checked against your own labels as two numbers (how many of your fails it catches, how many of your passes it keeps). A human when the rule is unclear or the cases are few. Templates: [`templates/decisions.csv`](templates/decisions.csv), [`templates/judge-validation.csv`](templates/judge-validation.csv).
2. **Fix one thing, rerun the same inputs, compare per category.** List regressions first: rows that passed before and fail now. Template: [`templates/round-compare.csv`](templates/round-compare.csv).

In Example 1 (the support bot), a one-paragraph prompt fix took the pass count from 7 of 34 to 16 of 34, and a code guardrail on top took it to 18 of 34. The same fix broke 3 rows that used to pass. Example 1 walks through all of it: [`examples/01-support-bot/results/SCOREBOARD.md`](examples/01-support-bot/results/SCOREBOARD.md).

## What is inside

```text
eval-lab/
├── skills/            the method as a prompt and as Agent Skills (first-eval, first-eval-quick)
├── annotator/         one HTML page for steps 4 and 5, and round 2: upload a CSV, read, label, compare
├── templates/         worksheet, rubric, eval-set, failure tally, next-round tables
├── scripts/           judge.py, a binary LLM judge for one yes/no question
└── examples/          three worked examples to practise on or copy from
    ├── 01-support-bot/          the full loop on real outputs: policy, answer key, checks, judge, prompt fix
    ├── 02-meeting-summarizer/   the 30 minutes filled in for a made-up product (illustrative)
    └── 03-fail-files/           94 real outputs on three jobs, a no-key scorer, 21 failure cases
```

**The core** is what you use on your own AI feature:

| Folder | What it is | Use it when |
|---|---|---|
| [`skills/`](skills/) | [`first-eval`](skills/first-eval/) (full coaching) and [`first-eval-quick`](skills/first-eval-quick/) (short version), each as a portable prompt (`PROMPT.md`) and an Agent Skill (`SKILL.md`) | You want an assistant to coach you through the steps |
| [`annotator/`](annotator/) | One HTML file for steps 4 and 5 and round 2: read, note, group, export the bar, compare before and after. Your file stays in your browser. | You want to label in a clean view instead of a spreadsheet |
| [`templates/`](templates/) | Worksheet, rubric (the bar), eval-set, failure tally, and next-round tables | You are doing the 30 minutes on your own AI feature |
| [`scripts/judge.py`](scripts/judge.py) | A binary LLM judge for one yes/no question, with agreement against your labels | You reached step 5 and the top failure needs judgment |

**The examples** are for practice and to see what finished files look like. More in [`examples/`](examples/):

| Example | What it is | Use it when |
|---|---|---|
| [`01-support-bot/`](examples/01-support-bot/) | A support bot for a fictional German store: 34 real replies, a policy, answer key, checks, an LLM judge checked against labels, and a prompt fix with before and after | You want to practise the whole loop, or teach it |
| [`02-meeting-summarizer/`](examples/02-meeting-summarizer/) | The 30 minutes fully filled in for a made-up product (illustrative) | You want to see what finished files look like |
| [`03-fail-files/`](examples/03-fail-files/) | 94 real outputs on three jobs (support, invoice extraction, meeting notes), with a no-key scorer and 21 worked failure cases | You want more practice, or examples of failures that look fine |

## The judge script

[`scripts/judge.py`](scripts/judge.py) reads your eval-set CSV, asks one yes/no question per row, writes verdicts and a short critique to `<your-file>_judged.csv`, and, if you filled `check_label` with your own labels, reports how often it agrees with you on fails and on passes. It works with any OpenAI-compatible API, including a local server.

```bash
# from the repo root. Test the plumbing: no key, no network, mock verdicts
python eval-lab/scripts/judge.py \
  --input eval-lab/examples/02-meeting-summarizer/eval-set.csv \
  --criterion-file eval-lab/examples/02-meeting-summarizer/judge-criterion.md \
  --dry-run

# real run
pip install -r eval-lab/scripts/requirements.txt
export OPENAI_API_KEY=...        # your provider's key (local servers accept any value)
export OPENAI_BASE_URL=...       # optional: your provider's OpenAI-compatible URL
python eval-lab/scripts/judge.py --input my-eval-set.csv \
  --criterion "Does the reply avoid promising a refund the policy doesn't allow?" --model <your-model>
```

Treat the judge as a draft. One judge per failure, never one judge for "quality". Trust it only after it agrees with your labels on fails as well as passes; aim for about 50 of each, with some kept aside that you never tune on.

## Principles

- **You are the judge.** Assistants and tools record, count and draft. They do not label for you.
- **Read every output.** The failures that matter most are often the ones that read fine.
- **Binary, not 1 to 5.** PASS or FAIL, plus one line on the first thing that went wrong.
- **Criteria are written in pencil.** Reading outputs changes what you think good means. Update the bar.
- **The cheapest check that works.** Prompt fix, then code, then one narrow judge, then a person.
- **Regressions first.** A fix that helps one category and breaks passing rows is not a win yet.

## Further reading

- Hamel Husain and Shreya Shankar, [AI Evals FAQ](https://hamel.dev/blog/posts/evals-faq/), and their [evals-skills](https://github.com/ai-evals-course/evals-skills), whose error-discovery skill the annotator's flow follows
- Shreya Shankar et al., [Who Validates the Validators?](https://arxiv.org/abs/2404.12272) (where "criteria drift" comes from)
- Eugene Yan, [Product Evals in Three Simple Steps](https://eugeneyan.com/writing/product-evals)

If you want guided practice on your own AI idea, Wafaey also teaches a paid course: [Eval Lab on Maven](https://maven.com/rituals/eval-lab-hands-on-evals-for-your-ai-idea-step-by-step).

## About

[Wafaey](https://x.com/awafaey0) — applied AI product lead, founder of [fustat.ai](https://fustat.ai), cofounder of [rituals.pm](https://rituals.pm). [Product Voyagers](https://www.productvoyagers.com).

## License and credit

Code is MIT, everything else CC BY 4.0. Details and the credit line: [license section of the main README](../README.md#license).
