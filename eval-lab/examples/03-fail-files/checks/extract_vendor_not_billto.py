"""Extraction: the vendor must not be the party on the 'Bill to' line.
Catches: wrong-party. Code check."""
import re
from _extract_util import parse_lenient
TASK = "extract"

def flags(input: str, output: str) -> bool:
    obj = parse_lenient(output)
    vendor = (obj or {}).get("vendor") or ""
    for line in input.splitlines():
        if re.match(r"\s*(bill(ed)? to|customer|sold to)\s*:", line, re.I):
            if vendor and vendor.lower() in line.lower():
                return True
    return False
