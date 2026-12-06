"""Extraction: numeric dates like 02/12/2026 must be read day-first, unless the invoice is clearly American.
Catches: date-misread. Code check."""
import re
from _extract_util import norm, parse_lenient
TASK = "extract"
US_HINTS = re.compile(r"\(US\)|\bNet \d+\b|sales tax|\bUSA\b", re.I)
NUMERIC_DATE = re.compile(r"\b(\d{1,2})[/.\-](\d{1,2})[/.\-](\d{4})\b")

def flags(input: str, output: str) -> bool:
    obj = parse_lenient(output)
    if obj is None or not obj.get("invoice_date"):
        return False
    m = NUMERIC_DATE.search(norm(input))
    if not m:
        return False
    a, b, y = (int(x) for x in m.groups())
    month, day = (a, b) if US_HINTS.search(input) else (b, a)
    return obj["invoice_date"] != f"{y:04d}-{month:02d}-{day:02d}"
