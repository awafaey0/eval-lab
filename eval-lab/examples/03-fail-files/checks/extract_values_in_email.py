"""Extraction: every non-null invoice number and date must be traceable to the email.
Catches: invents-missing-field (made-up invoice numbers, years or days that aren't in the text). Code check."""
import re
from _extract_util import norm, parse_lenient, numbers_in
TASK = "extract"

def flags(input: str, output: str) -> bool:
    obj = parse_lenient(output)
    if obj is None:
        return False  # extract_valid_json reports this
    email = norm(input)
    num = obj.get("invoice_number")
    if num not in (None, "") and norm(str(num)).lower() not in email.lower():
        return True
    nums = numbers_in(email)
    for key in ("invoice_date", "due_date"):
        val = obj.get(key)
        if not val:
            continue
        m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", str(val))
        if not m:
            return True
        year, _, day = (int(x) for x in m.groups())
        if year not in nums or day not in nums:
            return True
    return False
