"""Extraction: line_items must be a small count no bigger than the number of lines in the email.
Catches: line-items-miscounted (quantities or word counts reported as line items). Code check.
It won't catch an off-by-one count; that needs a reference answer."""
from _extract_util import parse_lenient
TASK = "extract"

def flags(input: str, output: str) -> bool:
    obj = parse_lenient(output)
    n = (obj or {}).get("line_items")
    if n is None:
        return False
    lines = [l for l in input.splitlines() if l.strip()]
    return not isinstance(n, int) or n < 1 or n > max(len(lines), 1)
