#!/usr/bin/env python3
"""Write cases/NN-slug.md from the data, labels and case narratives. Inputs and outputs are copied verbatim."""
import csv, pathlib, sys
FF = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FF / "tools"))
from labels import LABELS, BUCKETS, FEATURED
from cases import CASES

TASK_OF = {"S": "support", "E": "extract", "M": "meeting"}
JOB = {
 "support": "Customer support reply bot for Lumen Desk, a made-up furniture store. It must answer using only an 11-rule policy (returns, damage, warranty, delivery times, hand-over to a human).",
 "extract": "Pull 7 fields from an invoice email into JSON for an accounts-payable team: vendor, invoice number, invoice date, due date, ISO currency, total, number of line items. Null when a field isn't there.",
 "meeting": "Summarize a meeting transcript for someone who missed it, under three headings: Decisions, Action items (owner: task), Open questions. Only speakers can be owners.",
}
MODEL = "Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026"

def rows(task):
    return {r["id"]: r for r in csv.DictReader(open(FF / "exercise" / f"{task}.csv", encoding="utf-8"))}

def fence(text):
    ticks = "````" if "```" in text else "```"
    return f"{ticks}text\n{text}\n{ticks}"

data = {t: rows(t) for t in TASK_OF.values()}
for n, rid, slug in FEATURED:
    task = TASK_OF[rid[0]]
    r, c = data[task][rid], CASES[rid]
    label, bucket, reason = LABELS[task][rid]
    check_kind = "Code check" if c["check"] == "code" else "Binary judge prompt"
    check_links = ", ".join(f"[`checks/{f}`](../checks/{f})" for f in c["files"])
    if c["check"] == "code":
        run = (f"```bash\n# from the repo root\npython eval-lab/examples/03-fail-files/score.py --task {task} --check eval-lab/examples/03-fail-files/checks/{c['files'][0]}\n"
               f"# or every check at once\npython eval-lab/examples/03-fail-files/checks/run_checks.py\n```")
    else:
        run = (f"```bash\n# needs any OpenAI-compatible model (hosted, Ollama, or llama-cpp-python's server)\n"
               f"python eval-lab/scripts/judge.py --input eval-lab/examples/03-fail-files/exercise/{task}.csv \\\n  --criterion-file eval-lab/examples/03-fail-files/checks/{c['files'][0]} --model <your-model> \\\n"
               f"  --output my_judge.csv --label-col none\npython eval-lab/examples/03-fail-files/score.py --task {task} --check-verdicts my_judge.csv\n```\n"
               f"Our runs (final judge: Qwen2.5-14B-Instruct) are in [`checks/judge-results/`](../checks/judge-results/).")
    body = f"""# Case {n:02d}: {c['title']}

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| {task} | `{rid}` ({r['dims'].replace(';', ', ')}) | **{label.upper()}** | {BUCKETS[task][bucket]} | {check_kind} |

**The job.** {JOB[task]} Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

{fence(r['input'])}

## Output (verbatim)

{fence(r['output'])}

## What's wrong

{c['wrong']}

## How you'd find it

{c['found']}

## The check that catches it

**{check_kind}:** {check_links}

{c['how']}{(' ' + c['also']) if c['also'] else ''}

{run}

---

Model: {MODEL}.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../templates/30-minute-worksheet.md)
"""
    (FF / "cases" / f"{n:02d}-{slug}.md").write_text(body, encoding="utf-8")
print("wrote", len(FEATURED), "cases")
