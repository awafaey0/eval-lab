#!/usr/bin/env python3
"""Binary LLM judge for Eval Lab (Product Builders).

Reads an eval-set CSV, asks ONE yes/no question (your criterion) about each row,
and writes PASS/FAIL verdicts plus a one-line critique to a new CSV.

If the CSV has your own PASS/FAIL labels (column `check_label` by default), it also
reports how often the judge agrees with you, on fails as well as passes.

Works with any OpenAI-compatible chat completions API (OpenAI, OpenRouter, Groq,
Together, a local Ollama or vLLM server, ...). Use --dry-run to test the plumbing
with no API key and no network.

Examples:
  python eval-lab/scripts/judge.py --input eval-lab/examples/02-meeting-summarizer/eval-set.csv \
      --criterion-file eval-lab/examples/02-meeting-summarizer/judge-criterion.md --dry-run

  export OPENAI_API_KEY=...            # or your provider's key
  export OPENAI_BASE_URL=https://...   # optional, for non-OpenAI providers
  python eval-lab/scripts/judge.py --input my-eval-set.csv \
      --criterion "Does the reply avoid promising a refund the policy doesn't allow?" \
      --model gpt-4.1-mini
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from pathlib import Path

SYSTEM_PROMPT = """You are a strict evaluator for an AI product.
You check ONE criterion only. Ignore every other quality of the output.

Criterion:
{criterion}

Read the INPUT and the OUTPUT. Decide if the OUTPUT meets the criterion.
- PASS means the output clearly meets the criterion.
- FAIL means it does not, or you cannot tell from the input.

Reply with JSON only, critique first, verdict second:
{{"critique": "<one or two sentences pointing at the exact text that decided it>", "verdict": "PASS" or "FAIL"}}"""

USER_PROMPT = """INPUT:
<<<
{input}
>>>

OUTPUT:
<<<
{output}
>>>"""


def load_criterion(args: argparse.Namespace) -> str:
    if args.criterion_file:
        text = Path(args.criterion_file).read_text(encoding="utf-8")
        # Allow a markdown file: use everything under a "## Criterion" heading if present.
        m = re.search(r"^##\s*Criterion\s*$(.*?)(?=^##\s|\Z)", text, re.S | re.M | re.I)
        return (m.group(1) if m else text).strip()
    if args.criterion:
        return args.criterion.strip()
    sys.exit("Give a criterion with --criterion \"...\" or --criterion-file path.md")


def parse_verdict(text: str) -> tuple[str, str]:
    """Return (verdict, critique). Tolerates JSON wrapped in prose or code fences."""
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            data = json.loads(m.group(0))
            verdict = str(data.get("verdict", "")).strip().upper()
            if verdict in ("PASS", "FAIL"):
                return verdict, str(data.get("critique", "")).strip()
        except json.JSONDecodeError:
            pass
    found = re.findall(r"\b(PASS|FAIL)\b", text.upper())
    if found:
        return found[-1], text.strip()[:300]
    return "ERROR", f"Could not parse a verdict: {text.strip()[:200]}"


def mock_judge(row_id: str, inp: str, out: str) -> tuple[str, str]:
    """Dry-run judge. Repeatable pseudo-random verdicts (about 75% PASS).

    It does NOT read the content. It exists only to test the CSV in/out plumbing.
    """
    h = int(hashlib.sha256(f"{row_id}|{inp}|{out}".encode()).hexdigest(), 16)
    verdict = "FAIL" if h % 4 == 0 else "PASS"
    return verdict, "[dry-run] mock verdict, content not evaluated"


def make_api_judge(model: str, base_url: str | None, temperature: float):
    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("The openai package is missing. Run: pip install -r eval-lab/scripts/requirements.txt "
                 "(or use --dry-run).")
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("JUDGE_API_KEY")
    if not api_key:
        sys.exit("Set OPENAI_API_KEY (or JUDGE_API_KEY). Local servers like Ollama accept any value.")
    client = OpenAI(api_key=api_key, base_url=base_url or os.environ.get("OPENAI_BASE_URL"))

    def judge(system: str, user: str) -> tuple[str, str]:
        resp = client.chat.completions.create(
            model=model,
            temperature=temperature,
            messages=[{"role": "system", "content": system},
                      {"role": "user", "content": user}],
        )
        return parse_verdict(resp.choices[0].message.content or "")

    return judge


def agreement_report(rows: list[dict], label_col: str) -> str | None:
    pairs = [(r[label_col].strip().upper(), r["judge_verdict"]) for r in rows
             if r.get(label_col, "").strip().upper() in ("PASS", "FAIL")
             and r["judge_verdict"] in ("PASS", "FAIL")]
    if not pairs:
        return None
    human_fail = [j for h, j in pairs if h == "FAIL"]
    human_pass = [j for h, j in pairs if h == "PASS"]
    agree = sum(h == j for h, j in pairs)
    lines = [f"Agreement with your labels: {agree}/{len(pairs)} ({agree / len(pairs):.0%})"]
    if human_fail:
        caught = human_fail.count("FAIL")
        lines.append(f"  Fails caught (true positive rate): {caught}/{len(human_fail)} "
                     f"({caught / len(human_fail):.0%})")
    if human_pass:
        ok = human_pass.count("PASS")
        lines.append(f"  Passes kept (true negative rate):  {ok}/{len(human_pass)} "
                     f"({ok / len(human_pass):.0%})")
    if len(human_fail) < 50 or len(human_pass) < 50:
        lines.append(f"  Note: {len(human_fail)} fail / {len(human_pass)} pass labels. Hamel Husain and "
                     "Shreya Shankar suggest at least 50 of each before you rely on a judge. "
                     "Treat this as a first look, not a verdict on the judge.")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="Binary (PASS/FAIL) LLM judge over an eval-set CSV.")
    p.add_argument("--input", required=True, help="Eval-set CSV (needs input and output columns)")
    p.add_argument("--output", help="Where to write results (default: <input>_judged.csv)")
    p.add_argument("--criterion", help="One yes/no criterion, as text")
    p.add_argument("--criterion-file", help="File with the criterion (md or txt)")
    p.add_argument("--model", default=os.environ.get("JUDGE_MODEL"),
                   help="Model name for your provider (or set JUDGE_MODEL)")
    p.add_argument("--base-url", help="OpenAI-compatible base URL (or set OPENAI_BASE_URL)")
    p.add_argument("--temperature", type=float, default=0.0)
    p.add_argument("--input-col", default="input")
    p.add_argument("--output-col", default="output")
    p.add_argument("--id-col", default="id")
    p.add_argument("--label-col", default="check_label",
                   help="Your own PASS/FAIL labels for this criterion, if any")
    p.add_argument("--limit", type=int, help="Only judge the first N rows")
    p.add_argument("--dry-run", action="store_true",
                   help="No API calls. Mock verdicts to test the plumbing.")
    args = p.parse_args()

    criterion = load_criterion(args)
    in_path = Path(args.input)
    out_path = Path(args.output) if args.output else in_path.with_name(in_path.stem + "_judged.csv")

    with in_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    for col in (args.input_col, args.output_col):
        if col not in fieldnames:
            sys.exit(f"Column '{col}' not found in {in_path}. Columns: {fieldnames}")
    rows = [r for r in rows if r.get(args.output_col, "").strip()]  # skip rows with no output yet
    if args.limit:
        rows = rows[: args.limit]
    if not rows:
        sys.exit("No rows with an output to judge. Fill the output column first.")

    if args.dry_run:
        judge_fn = None
        print("DRY RUN: mock verdicts, no API calls. Use this to test the files, not your product.\n")
    else:
        if not args.model:
            sys.exit("Choose a model with --model (or set JUDGE_MODEL), or use --dry-run.")
        judge_fn = make_api_judge(args.model, args.base_url, args.temperature)

    system = SYSTEM_PROMPT.format(criterion=criterion)
    for i, r in enumerate(rows, 1):
        rid = r.get(args.id_col, str(i))
        if judge_fn is None:
            verdict, critique = mock_judge(rid, r[args.input_col], r[args.output_col])
        else:
            try:
                verdict, critique = judge_fn(system, USER_PROMPT.format(
                    input=r[args.input_col], output=r[args.output_col]))
            except Exception as e:  # keep going; one bad call shouldn't lose the run
                verdict, critique = "ERROR", f"{type(e).__name__}: {e}"
        r["judge_verdict"], r["judge_critique"] = verdict, critique
        print(f"[{i}/{len(rows)}] id={rid}: {verdict}")

    out_fields = fieldnames + [c for c in ("judge_verdict", "judge_critique") if c not in fieldnames]
    with out_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=out_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    judged = [r for r in rows if r["judge_verdict"] in ("PASS", "FAIL")]
    fails = sum(r["judge_verdict"] == "FAIL" for r in judged)
    errors = len(rows) - len(judged)
    print(f"\nCriterion: {criterion[:120]}{'...' if len(criterion) > 120 else ''}")
    print(f"Judge: {len(judged) - fails} PASS, {fails} FAIL" + (f", {errors} ERROR" if errors else ""))
    report = agreement_report(rows, args.label_col)
    if report:
        print(report)
    print(f"Wrote {out_path}")
    print("Next: read every row where the judge disagrees with you. That's where the judge prompt, "
          "or your criterion, needs work.")


if __name__ == "__main__":
    main()
