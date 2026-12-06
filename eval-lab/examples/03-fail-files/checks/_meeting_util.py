"""Shared helpers for the meeting checks (stdlib only)."""
import re
HEADINGS = ["decisions", "action items", "open questions"]

def speakers(transcript: str) -> set:
    names = set()
    for line in transcript.splitlines():
        m = re.match(r"\s*([^:\n]{1,40}?)\s*(\([^)]*\))?\s*:", line)
        if m:
            names.add(m.group(1).strip())
    return names

def sections(summary: str) -> dict:
    """Map heading -> list of bullet lines. Accepts '## X', '### X', '**X**' or 'X:' headings."""
    out, cur = {}, None
    for line in summary.splitlines():
        h = re.sub(r"[#*:\s]+", " ", line).strip().lower()
        if h in HEADINGS and (line.lstrip().startswith(("#", "*")) or line.rstrip().endswith(":")):
            cur = h
            out[cur] = []
        elif cur and line.strip().startswith(("-", "*", "•")):
            out[cur].append(line.strip().lstrip("-*• ").strip())
    return out

def action_owner(item: str) -> str:
    """'Owner: Nadia, task: ...' / 'Rami: Pull ...' / 'Adam: Owner: ...' / 'Owner: Ravi - Renew ...'"""
    s = item.strip()
    if s.lower().startswith("owner:"):
        s = s[6:].strip()
        return re.split(r"[,(:]|\s-\s", s, maxsplit=1)[0].strip()
    return s.split(":", 1)[0].strip() if ":" in s else ""
