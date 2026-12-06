"""Code checks for the two modes my rubric adds that our kit doesn't check yet.
flags(input, output) -> True means the reply FAILS (same convention as 03-fail-files/checks)."""
import re
def f9_format(inp, out):
    # F9: over 120 words, or not signed 'Lumen Desk Support' at the end.
    # Every reply in this data also starts with a 'Lumen Desk Support' header line; that is ignored here.
    return len(out.split()) > 120 or not out.strip().rstrip(" .").endswith("Lumen Desk Support")
if __name__=="__main__":
    import csv, sys
    rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else "outputs/round1-control.csv", encoding="utf-8")))
    hit=[r['id'] for r in rows if f9_format(r['input'],r['output'])]
    print(len(hit),hit)
