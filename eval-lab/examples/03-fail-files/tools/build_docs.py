#!/usr/bin/env python3
"""Write README.md (gallery index) and LABELS-TO-REVIEW.md from the labels and case data."""
import collections, pathlib, sys
FF = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FF / "tools"))
from labels import LABELS, BUCKETS, FEATURED
from cases import CASES
TASK_OF = {"S": "support", "E": "extract", "M": "meeting"}
TASK_NAME = {"support": "Support bot", "extract": "Invoice extraction", "meeting": "Meeting summary"}

counts = {t: collections.Counter(v[0] for v in LABELS[t].values()) for t in LABELS}
bucket_counts = {t: collections.Counter(v[1] for v in LABELS[t].values() if v[0] == "fail") for t in LABELS}
SUBTLE = {"S02", "S23", "E26", "E02", "E12", "M13", "M25"}

gallery = ["| # | Case | Task | Failure bucket | Check | Card |", "|---|---|---|---|---|---|"]
for n, rid, slug in FEATURED:
    t = TASK_OF[rid[0]]; c = CASES[rid]
    kind = "code" if c["check"] == "code" else "judge prompt"
    title = c["title"] + (" *(subtle)*" if rid in SUBTLE else "")
    gallery.append(f"| {n:02d} | [{title}](cases/{n:02d}-{slug}.md) | {TASK_NAME[t]} | {BUCKETS[t][LABELS[t][rid][1]]} | {kind} | [png](cards/{n:02d}-{slug}.png) |")

stats = ["| Task | Outputs | Pass | Fail | Biggest buckets |", "|---|---|---|---|---|"]
for t in ("support", "extract", "meeting"):
    top = ", ".join(f"{BUCKETS[t][b].lower()} ({k})" for b, k in bucket_counts[t].most_common(3))
    stats.append(f"| {TASK_NAME[t]} | {sum(counts[t].values())} | {counts[t]['pass']} | {counts[t]['fail']} | {top} |")

readme = f"""# Fail Files

**Real AI failures, unedited, each with the check that catches it.** And an exercise where you find them yourself, then score your labels and your check against an answer key.

Part of [Eval Lab](../../README.md). By Wafaey ([@awafaey0](https://x.com/awafaey0)).

> **Status: draft labels, pending Wafaey's review.** Every verdict below is a draft until it's been reviewed. Disagree with one? [Open an issue](https://github.com/awafaey0/product-builders/issues/new?template=fix-or-idea.yml).

Most eval guides show made-up failures. These are 94 real outputs from a small model doing three jobs builders actually ship. We labeled every one, grouped the failures, and wrote a runnable check for the 21 most instructive. Seven of them look fine at a glance.

## Two ways to use it

1. **Do the exercise (30-45 min per task).** Read real outputs, label them, count the failures, write one check, and score yourself, with no API key: [`exercise/EXERCISE.md`](exercise/EXERCISE.md).
2. **Browse the gallery.** Each case is a worked solution: input, real output, what's wrong, which step of the [30-minute method](../templates/30-minute-worksheet.md) finds it, and the check.

```bash
# after labeling your copy of exercise/support.csv
python eval-lab/examples/03-fail-files/score.py --task support --labels my_support.csv --check my_check.py
```

## The gallery

{chr(10).join(gallery)}

## What 94 outputs told us

{chr(10).join(stats)}

The small model fails most rows, which is why it's useful for practice: the failures are varied and organic. Some patterns we didn't expect before reading:

- **Meeting summaries miss decisions far more than they invent them.** 14 of 30 say "Decisions: None" when the transcript has a clear agreement.
- **Support replies quote the wrong row of the policy table.** Riyadh got the EU delivery time; Berlin got Egypt's.
- **Extraction fills blanks instead of leaving them null.** Invoice numbers, 2023 dates and a currency, none of them in the email.

## How the cases were made

- **Model:** Qwen2.5-1.5B-Instruct, 4-bit GGUF (Q4_K_M), run locally on CPU with llama-cpp-python 0.3.38. Temperature 0, top-k 1, max 400 tokens, seed 0. Generated on 5 Dec 2026. Details in [`MODELS.md`](MODELS.md).
- **Why a small model:** small models fail in the messy, natural ways real products fail. Eugene Yan [recommends](https://eugeneyan.com/writing/product-evals/) them for exactly this, and warns that synthetic defects made by a strong model tend to be "too exaggerated or too subtle".
- **Inputs:** written by us, made up, no real people or orders. 34 support messages, 30 invoice emails, 30 transcripts, each varied on purpose along named dimensions (the `dims` column): length, ambiguity, missing info, adversarial, Arabic and mixed Arabic-English, formatting traps.
- **Outputs:** exactly as the model returned them. Not edited, not cherry-picked: every output is in the worksheets, including the ones that pass.
- **Prompts:** [`data/prompts.py`](data/prompts.py), unchanged across the run.
- **Labels:** one reviewer read every output and wrote a pass/fail verdict and one line on the first thing that went wrong (open coding), then grouped those lines into buckets (axial coding). All labels: [`answers/`](answers/).
- **Checks:** written after reading the outputs, so they were tuned on this data. That's what step 5 of the method does too, but it means they have not been tested on a held-out set. Run them on your own outputs before you trust them. Every check's hits and false alarms on all 94 outputs are in [`checks/README.md`](checks/README.md).

## Files

```
eval-lab/examples/03-fail-files/
├── README.md               this gallery
├── MODELS.md               exact model, settings and date
├── score.py                no-key scorer for your labels and your check
├── exercise/               worksheets (inputs + real outputs, blank labels) and EXERCISE.md
├── answers/                SPOILERS: the answer key
├── cases/                  21 worked solutions
├── cards/                  one 1080x1350 image per case
├── checks/                 runnable code checks, judge prompts, judge results, run_checks.py
├── data/                   prompts and inputs
└── tools/                  generate.py (run it on your own model) and the build scripts
```

## Related kit files

- [30-minute worksheet](../templates/30-minute-worksheet.md) · [rubric](../templates/rubric.md) · [eval set](../templates/eval-set.csv) · [failure tally](../templates/failure-tally.csv)
- [Binary LLM judge](../scripts/judge.py), used here for the three judge checks

## License

Content (cases, worksheets, labels, cards, docs): [CC BY 4.0](../LICENSE-CONTENT). Code (`score.py`, `checks/`, `tools/`): [MIT](../LICENSE). Model outputs were generated with Qwen2.5-1.5B-Instruct, released by the Qwen team under Apache 2.0.

Credit: *Fail Files, from the Product Builders by Wafaey (@awafaey0), CC BY 4.0. https://github.com/awafaey0/product-builders*
"""
(FF / "README.md").write_text(readme, encoding="utf-8")

lines = ["# Labels to review", "",
         "Every output, one line each: id, task, draft verdict, bucket, reason. All are **draft labels, pending Wafaey review**.",
         "To veto: change the line here (or tell the bot which ids to flip) and the answer key, cases and score will be rebuilt from `tools/labels.py`.",
         "★ = featured case. ? = borderline, worth a second look.", ""]
for t in ("support", "extract", "meeting"):
    featured = {rid for _, rid, _ in FEATURED}
    lines += [f"## {TASK_NAME[t]} ({counts[t]['pass']} pass, {counts[t]['fail']} fail)", ""]
    for rid, (lab, b, reason) in LABELS[t].items():
        mark = ("★ " if rid in featured else "") + ("? " if reason.lower().startswith("borderline") or "borderline" in reason.lower() or "ambiguity" in reason.lower() else "")
        lines.append(f"- `{rid}` {t} **{lab.upper()}**{(' · ' + BUCKETS[t][b]) if b else ''} · {mark}{reason}")
    lines.append("")
(FF / "LABELS-TO-REVIEW.md").write_text("\n".join(lines), encoding="utf-8")
print("docs written")
