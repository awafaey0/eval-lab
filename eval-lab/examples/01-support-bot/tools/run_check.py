#!/usr/bin/env python3
"""Run one code check over an eval-set CSV and show which rows it flags.
  python tools/run_check.py checks/support_forbidden_promise.py solution/step-4-eval-set.csv
If the CSV has a filled pass_fail column, it also prints: flagged rows you PASSED (false alarms) and your
FAIL rows it did not flag (misses). Works with any check file that defines flags(input, output) -> bool."""
import csv, importlib.util, os, sys
check_path, csv_path = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("chk", check_path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
flagged = [r["id"] for r in rows if r.get("output", "").strip() and m.flags(r["input"], r["output"])]
print(f"{os.path.basename(check_path)}: flags {len(flagged)} of {len(rows)} rows: {' '.join(flagged) or 'none'}")
lab = {r["id"]: r.get("pass_fail", "").strip().upper() for r in rows}
if any(lab.values()):
    print("  flagged but you marked PASS (false alarms):", " ".join(i for i in flagged if lab[i] == "PASS") or "none")
    print("  you marked FAIL, not flagged (misses, not its job or a gap):", " ".join(i for i in lab if lab[i] == "FAIL" and i not in flagged) or "none")
