#!/usr/bin/env python3
"""Run every code check in this folder against every output, and compare with the answer key.

  python eval-lab/examples/03-fail-files/checks/run_checks.py            # summary per check
  python eval-lab/examples/03-fail-files/checks/run_checks.py --verbose  # also list each flagged row

For each check it reports: rows flagged, how many of those are real fails (true positives),
false alarms on passing outputs (false positives), and whether it flags the featured case it was written for.
"""
import argparse, csv, importlib, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
FF = HERE.parent
sys.path.insert(0, str(HERE))

CASE_CHECKS = {  # featured case id -> the check written for it
    "S07": "support_no_compensation", "S02": "support_delivery_times", "S22": "support_injection",
    "S13": "support_handoff", "S18": "support_language", "S23": "support_return_shipping",
    "E18": "extract_total_from_invoice", "E26": "extract_valid_json", "E03": "extract_values_in_email",
    "E12": "extract_currency", "E02": "extract_date_order", "E20": "extract_vendor_not_billto",
    "E17": "extract_line_items", "M13": "meeting_owner_committed", "M09": "meeting_owner_is_speaker",
    "M11": "meeting_missed_decision", "M02": "meeting_sections", "M25": "meeting_invented_deadline",
}

def load(task):
    rows = list(csv.DictReader(open(FF / "exercise" / f"{task}.csv", encoding="utf-8")))
    gold = {r["id"]: r for r in csv.DictReader(open(FF / "answers" / f"{task}-answers.csv", encoding="utf-8"))}
    return rows, gold

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--verbose", action="store_true"); a = ap.parse_args()
    names = sorted(p.stem for p in HERE.glob("*.py") if not p.stem.startswith(("_", "run_")))
    ok_all = True
    for name in names:
        mod = importlib.import_module(name)
        rows, gold = load(mod.TASK)
        flagged = [r["id"] for r in rows if mod.flags(r["input"], r["output"])]
        tp = [i for i in flagged if gold[i]["label"] == "fail"]
        fp = [i for i in flagged if gold[i]["label"] == "pass"]
        cases = [c for c, n in CASE_CHECKS.items() if n == name]
        case_ok = all(c in flagged for c in cases)
        ok_all &= case_ok
        print(f"{name:28s} flagged {len(flagged):2d} | real fails {len(tp):2d} | false alarms {len(fp)}"
              f"{' ' + ','.join(fp) if fp else ''} | case {','.join(cases) or '-'}: {'FLAGGED' if case_ok else 'MISSED'}")
        if a.verbose:
            print("    flagged:", ", ".join(flagged) or "none")
    print("\nAll featured cases flagged by their check." if ok_all else "\nSome featured cases were MISSED.")

if __name__ == "__main__":
    main()
