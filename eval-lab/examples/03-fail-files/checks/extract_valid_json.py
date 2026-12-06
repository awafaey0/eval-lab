"""Extraction: the output must be a bare JSON object (json.loads works, no code fence, no prose).
Catches: not-valid-json. Code check."""
from _extract_util import parse
TASK = "extract"
KEYS = {"vendor", "invoice_number", "invoice_date", "due_date", "currency", "total", "line_items"}

def flags(input: str, output: str) -> bool:
    obj = parse(output)
    return obj is None or set(obj) != KEYS
