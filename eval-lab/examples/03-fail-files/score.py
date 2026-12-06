#!/usr/bin/env python3
"""Score your Fail Files exercise against the answer key. No API key, no network, stdlib only.

  python eval-lab/examples/03-fail-files/score.py --task support --labels my_support.csv
  python eval-lab/examples/03-fail-files/score.py --task support --labels my_support.csv --check my_check.py
  python eval-lab/examples/03-fail-files/score.py --task meeting --check-verdicts my_judge_results.csv   # e.g. eval-lab/scripts/judge.py output

--labels         your copy of eval-lab/examples/03-fail-files/exercise/<task>.csv with the label column filled (pass/fail).
                 Rows you left blank are skipped, so you can score after 20 rows.
--check          a Python file with  def flags(input: str, output: str) -> bool  (True = this output fails).
                 It runs on every output of the task and is compared with the answer key.
--check-verdicts a CSV with an id column and a verdict column (judge_verdict or verdict: PASS/FAIL),
                 for checks you ran elsewhere, such as an LLM judge.

The answer key is eval-lab/examples/03-fail-files/answers/<task>-answers.csv. Labels there are draft labels, pending review.
"""
import argparse, collections, csv, importlib.util, pathlib, sys

FF = pathlib.Path(__file__).resolve().parent
REPO = "https://github.com/awafaey0/product-builders/blob/main/eval-lab/examples/03-fail-files/"
TASKS = ("support", "extract", "meeting")

def norm_label(v):
    v = (v or "").strip().lower()
    return {"pass": "pass", "p": "pass", "ok": "pass", "fail": "fail", "f": "fail", "x": "fail"}.get(v)

def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else f"{a}/0"

def solution(row):
    return f"  -> worked solution: eval-lab/examples/03-fail-files/{row['worked_solution']}" if row.get("worked_solution") else ""

def score_labels(task, gold, labels_path):
    mine = {r["id"]: r for r in read_csv(labels_path) if norm_label(r.get("label"))}
    unknown = [i for i in mine if i not in gold]
    if unknown:
        sys.exit(f"These ids are not in the {task} task: {', '.join(unknown)}")
    if not mine:
        sys.exit("No labels found. Fill the 'label' column with pass or fail.")
    ids = [i for i in gold if i in mine]
    agree = [i for i in ids if norm_label(mine[i]["label"]) == gold[i]["label"]]
    gold_fails = [i for i in ids if gold[i]["label"] == "fail"]
    caught = [i for i in gold_fails if norm_label(mine[i]["label"]) == "fail"]
    missed = [i for i in gold_fails if norm_label(mine[i]["label"]) == "pass"]
    false_alarms = [i for i in ids if gold[i]["label"] == "pass" and norm_label(mine[i]["label"]) == "fail"]

    print(f"\n== Your labels: {len(ids)} rows of {len(gold)} ==")
    print(f"Agreement with the answer key: {pct(len(agree), len(ids))}")
    print(f"Fails you caught:              {pct(len(caught), len(gold_fails))}")
    print(f"False alarms (you said fail, key says pass): {len(false_alarms)}")
    if missed:
        print("\nFails you passed (read these outputs again):")
        for i in missed:
            print(f"  {i}  [{gold[i]['bucket_name']}] {gold[i]['reason']}{solution(gold[i])}")
    if false_alarms:
        print("\nYou failed these; the key passes them (check your criteria, or argue with the key):")
        for i in false_alarms:
            print(f"  {i}  key says: {gold[i]['reason']}")

    yours = collections.Counter((mine[i].get("bucket") or "(no bucket)").strip() for i in ids
                                if norm_label(mine[i]["label"]) == "fail")
    keys = collections.Counter(gold[i]["bucket_name"] for i in gold_fails)
    print("\nYour failure tally:             Answer key tally for the same rows:")
    left, right = yours.most_common(), keys.most_common()
    for k in range(max(len(left), len(right))):
        l = f"{left[k][1]:2d}  {left[k][0]}" if k < len(left) else ""
        r = f"{right[k][1]:2d}  {right[k][0]}" if k < len(right) else ""
        print(f"  {l[:44]:44s} {r}")
    if right:
        top = [name for name, n in right if n == right[0][1]]
        print(f"\nTop failure in the key for your rows: {' / '.join(top)} ({right[0][1]}{' each, a tie' if len(top) > 1 else ''}).")

def score_flags(task, gold, rows, flagged, label):
    gold_fails = {i for i in gold if gold[i]["label"] == "fail"}
    tp = [i for i in flagged if i in gold_fails]
    fp = [i for i in flagged if i not in gold_fails]
    fn = [i for i in gold if i in gold_fails and i not in flagged]
    precision = len(tp) / len(flagged) if flagged else 0.0
    recall = len(tp) / len(gold_fails) if gold_fails else 0.0
    print(f"\n== {label}: run on all {len(rows)} outputs ==")
    print(f"Flagged {len(flagged)} outputs. Real fails among them: {len(tp)}. False alarms: {len(fp)}.")
    print(f"Precision on fails: {precision:.0%}   Recall on all fails: {recall:.0%} ({len(tp)}/{len(gold_fails)})")
    print("A narrow check is supposed to have low overall recall. What matters is the bucket you aimed at:")
    by_bucket = collections.defaultdict(lambda: [0, 0])
    for i in gold_fails:
        by_bucket[gold[i]["bucket_name"]][1] += 1
        if i in flagged:
            by_bucket[gold[i]["bucket_name"]][0] += 1
    ranked = sorted(by_bucket.items(), key=lambda kv: (-kv[1][0], -kv[1][1]))
    for name, (hit, total) in ranked:
        print(f"  {hit:2d}/{total:<2d} {name}")
    if ranked and ranked[0][1][0]:
        aimed = ranked[0][0]
        missed_in = [i for i in gold if i in gold_fails and gold[i]["bucket_name"] == aimed and i not in flagged]
        if missed_in:
            print(f"\nIn '{aimed}', your check missed: " + ", ".join(missed_in) + ". Read those inputs: what does your check not see?")
    if fp:
        print("\nFalse alarms (the key passes these):")
        for i in fp:
            print(f"  {i}  key says: {gold[i]['reason']}")
    if tp:
        print("\nCaught: " + ", ".join(tp))
        sols = [gold[i]["worked_solution"] for i in tp if gold[i].get("worked_solution")]
        if sols:
            print("Worked solutions for cases you caught: " + ", ".join("eval-lab/examples/03-fail-files/" + s for s in sols))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--task", required=True, choices=TASKS)
    ap.add_argument("--labels")
    ap.add_argument("--check")
    ap.add_argument("--check-verdicts")
    a = ap.parse_args()
    if not (a.labels or a.check or a.check_verdicts):
        ap.error("give --labels, --check or --check-verdicts (or several)")

    gold = {r["id"]: r for r in read_csv(FF / "answers" / f"{a.task}-answers.csv")}
    rows = read_csv(FF / "exercise" / f"{a.task}.csv")
    print(f"Fail Files score, task: {a.task}. Answer key: labels reviewed December 2026.")

    if a.labels:
        score_labels(a.task, gold, a.labels)
    if a.check:
        spec = importlib.util.spec_from_file_location("user_check", a.check)
        mod = importlib.util.module_from_spec(spec)
        sys.path.insert(0, str(pathlib.Path(a.check).resolve().parent))
        spec.loader.exec_module(mod)
        if not hasattr(mod, "flags"):
            sys.exit(f"{a.check} needs a function: def flags(input: str, output: str) -> bool")
        flagged = [r["id"] for r in rows if mod.flags(r["input"], r["output"])]
        score_flags(a.task, gold, rows, flagged, f"Your check ({pathlib.Path(a.check).name})")
    if a.check_verdicts:
        vs = read_csv(a.check_verdicts)
        col = "judge_verdict" if vs and "judge_verdict" in vs[0] else "verdict"
        flagged = [r["id"] for r in vs if (r.get(col) or "").strip().upper() == "FAIL" and r["id"] in gold]
        score_flags(a.task, gold, rows, flagged, f"Your verdicts ({pathlib.Path(a.check_verdicts).name})")
    print(f"\nAll worked solutions: eval-lab/examples/03-fail-files/README.md  ({REPO}README.md)")

if __name__ == "__main__":
    main()
