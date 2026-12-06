#!/usr/bin/env python3
"""Two code checks for the illustrative meeting summarizer (Step 5: 'Can code check it?').

Free, instant, deterministic. Run from the repo root:
    python eval-lab/examples/02-meeting-summarizer/code_checks.py
"""
import csv
import re
from pathlib import Path

CSV = Path(__file__).with_name("eval-set.csv")


def check_format(output: str) -> bool:
    """Criterion 4: all three sections are present."""
    return all(h in output for h in ("Decisions:", "Action items:", "Open questions:"))


def check_owners(transcript: str, output: str) -> bool:
    """Criterion 3: every action-item owner is a speaker in the transcript.
    Lines like '- owner: unassigned' are allowed."""
    speakers = {re.sub(r"\s*\(.*\)", "", line.split(":")[0]).strip()
                for line in transcript.splitlines() if ":" in line}
    speakers |= set(re.findall(r"\((\w+)\)", transcript))  # e.g. "Customer (Nour)"
    actions = output.split("Action items:")[-1].split("Open questions:")[0]
    owners = re.findall(r"^- ([A-Z]\w+)", actions, re.M)
    return all(o in speakers or o == "Owner" for o in owners)


if __name__ == "__main__":
    with CSV.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            fmt, own = check_format(row["output"]), check_owners(row["input"], row["output"])
            if not (fmt and own):
                print(f"id={row['id']}: format={'PASS' if fmt else 'FAIL'} owners={'PASS' if own else 'FAIL'}")
    print("Rows not listed passed both checks.")
