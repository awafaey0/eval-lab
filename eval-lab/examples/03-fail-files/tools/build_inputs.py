#!/usr/bin/env python3
"""Turn data/inputs_*.py into data/inputs-<task>.csv (and the extraction reference fields)."""
import csv, json, pathlib, sys
FF = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FF / "data"))
prefix = {"support": "S", "extract": "E", "meeting": "M"}
for task, p in prefix.items():
    mod = __import__(f"inputs_{task}")
    with open(FF / "data" / f"inputs-{task}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "dims", "input"])
        for i, item in enumerate(mod.INPUTS, 1):
            w.writerow([f"{p}{i:02d}", item[0], item[1]])
    if task == "extract":  # labeller's reference fields are spoilers: keep them in answers/
        with open(FF / "answers" / "extract-reference-fields.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["id", "reference_fields"])
            for i, item in enumerate(mod.INPUTS, 1):
                w.writerow([f"{p}{i:02d}", json.dumps(item[2], ensure_ascii=False)])
    print(task, len(mod.INPUTS))
