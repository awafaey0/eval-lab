"""Meeting: if the transcript has clear agreement language, Decisions must not be empty.
Catches: missed-decision. Code check, a heuristic (it can't tell which decision was missed).
For the full version use judge-missed-decision.md."""
import re
from _meeting_util import sections
TASK = "meeting"
AGREED = re.compile(r"\bagreed\b|that's settled|\bfinal\b|\bkhalas\b|اتفقنا|موافق|let's do that|"
                    r"i'm convinced|we switch|is confirmed|\bit is\b\.?$|let's switch|we skip", re.I | re.M)

def flags(input: str, output: str) -> bool:
    decided = [d for d in sections(output).get("decisions", []) if d.lower() not in ("none", "")]
    return bool(AGREED.search(input)) and not decided
