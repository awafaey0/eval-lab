"""Shared helpers for the extraction checks (stdlib only)."""
import json, re
ARABIC_INDIC = str.maketrans("٠١٢٣٤٥٦٧٨٩٬٫", "0123456789,.")

def norm(text: str) -> str:
    return text.translate(ARABIC_INDIC)

def parse(output: str):
    """Strict parse: the task says JSON only, so anything else is None."""
    try:
        obj = json.loads(output)
        return obj if isinstance(obj, dict) else None
    except Exception:
        return None

def parse_lenient(output: str):
    """Strip a code fence before parsing, so other checks can still look at the values."""
    obj = parse(output)
    if obj is None:
        m = re.search(r"\{.*\}", output, re.S)
        if m:
            try:
                obj = json.loads(m.group(0))
            except Exception:
                obj = None
    return obj if isinstance(obj, dict) else None

def numbers_in(text: str) -> set:
    """All numbers in the text, read both as 1,234.50 and as German-style 1.234,50, plus bare integers."""
    text = norm(text)
    out = {int(d) for d in re.findall(r"\d+", text)}
    for m in re.finditer(r"\d[\d,.]*\d|\d", text):
        tok = m.group(0)
        for cand in (tok.replace(",", ""), tok.replace(".", "").replace(",", ".")):
            try:
                out.add(round(float(cand), 3))
            except ValueError:
                pass
    return out
