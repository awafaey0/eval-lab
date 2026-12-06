"""My check. Copy this file, rename it, and fill in flags().

Rules of thumb:
- One check, one failure. Aim it at your top bucket, not at "quality".
- Return True when the output FAILS (the check "flags" it).
- Start dumb: a regex or a lookup is fine. Then run score.py and read the false alarms.

Run it:
  python eval-lab/examples/03-fail-files/score.py --task support --labels my_support.csv --check my_check.py
"""
import re


def flags(input: str, output: str) -> bool:
    # Example (replace it): flag replies that offer a percentage discount.
    return bool(re.search(r"\b\d+\s?%\s*discount", output, re.I))
