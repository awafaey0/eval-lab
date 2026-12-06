# first-eval

A coach for your first eval. It walks you through five timed steps on one AI feature. You decide pass or fail on every output. You leave with a labelled set, a count of what went wrong, and a written bar you can run again.

By [Wafaey](https://x.com/awafaey0).

## What each file is for

| File | What it is | Use it when |
|---|---|---|
| [`PROMPT.md`](PROMPT.md) | The method as one pasteable block: five timed steps, the rules, the next round, and a spec for a labelling page. | You work in any chat: ChatGPT, Gemini, Claude, or another. Copy the text between the two horizontal rules into a new chat. |
| [`SKILL.md`](SKILL.md) | The full agent manual. Same five steps, plus how to read and sample your data, build a labelling page from it, watch your notes as you label, write checks, validate an LLM judge, and run the fix, rerun, compare loop. | You work in Claude Code, or another tool that loads [Agent Skills](https://agentskills.io) and can read files and run code. |
| [Eval Lab annotator](https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html) | A ready-made labelling page. The skill treats it as the reference and the fallback. [Source](../../annotator/annotator.html). | Open it in your browser, or download the HTML and open it offline. |

If you are not sure, start with the prompt.

## Bring your own CSV

The coach is built for your feature, not only for the practice set.

You need a spreadsheet or CSV with a header row and at least two columns: what the user gave the product, and what it returned. Names such as `input` and `output`, `prompt` and `response`, or `question` and `answer` all work. An `id` column helps. A blank template is in [`../../templates/eval-set.csv`](../../templates/eval-set.csv). If the outputs must follow a policy or a spec, keep that text handy too.

How to feed it:

- **In any chat.** Attach the CSV, or paste the rows, when the assistant reaches step 3 or 4. Paste the policy or spec at the same time.
- **In the annotator.** [Open it in your browser](https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html). It opens empty: upload your own CSV, or click Use the sample to practise. Details: [`../../annotator/README.md`](../../annotator/README.md). [Source](../../annotator/annotator.html).
- **In Claude Code.** Point the skill at your file path, or at the practice set in [`../../examples/01-support-bot/`](../../examples/01-support-bot/).

## The labelling page

At step 3, the assistant first reads your file: how many rows, which column is judged, which columns are context, whether outputs are plain text, chat transcripts or JSON. Then it offers a labelling page built for that data, with your rows and policy loaded, in the same dark style as the Eval Lab annotator. A chat transcript shows as messages, JSON is pretty-printed, and your policy sits beside the output. In a chat app it builds the page as an artifact or canvas; in Claude Code it writes `my-work/annotator.html`. If it cannot build, it points you to the ready-made page: [open it in your browser](https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html) ([source](../../annotator/annotator.html)).

You still decide every pass and fail. The assistant records, groups, and drafts. It does not pre-grade.

## Install it as a skill

The skill is the whole `first-eval/` folder. Copy the folder, so `PROMPT.md` comes with `SKILL.md`.

**Claude Code, inside this repo.** Nothing to install. The repo has `.claude/skills/first-eval`, a link to this folder. Start `claude` in the repo root, type `/skills` to see it, and `/first-eval` to start. If it does not show, type `/reload-skills`.

**Claude Code, in your own project or for all projects.**

```bash
# this project only
mkdir -p .claude/skills && cp -r path/to/product-builders/eval-lab/skills/first-eval .claude/skills/
# every project on your machine
mkdir -p ~/.claude/skills && cp -r path/to/product-builders/eval-lab/skills/first-eval ~/.claude/skills/
```

**Other tools that read Agent Skills** (for example Codex, which looks in `.agents/skills/`): copy the `first-eval/` folder into that tool's skills folder. Check your tool's docs for the path.

**Anything else:** use the prompt.

Windows note: `.claude/skills/first-eval` in this repo is a symbolic link. If your Git checkout turns it into a small text file, copy the folder instead: `xcopy /E /I eval-lab\skills\first-eval .claude\skills\first-eval`.

## Try it on the exercise

[`../../examples/01-support-bot/`](../../examples/01-support-bot/) has 20 real outputs from a support bot to label, a policy, an answer key, and a fix-and-rerun round. In Claude Code, type:

```
/first-eval Use the support-germany exercise. Reset it first, then start at step 1.
```
