"""Meeting: any time word in an action item (Tuesday, tomorrow, end of the week, deadline...) must appear in the transcript.
Catches: invented-task-or-deadline (made-up deadlines). Code check."""
import re
from _meeting_util import sections
TASK = "meeting"
TIME = re.compile(r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday|today|tomorrow|tonight|"
                  r"week|month|quarter|end of day|eod|deadline|asap)\b", re.I)

def flags(input: str, output: str) -> bool:
    transcript = input.lower()
    for item in sections(output).get("action items", []):
        for m in TIME.finditer(item):
            w = m.group(1).lower()
            if w == "deadline" and re.search(r"deadline\s*:", item, re.I):
                continue  # 'deadline:' used as a label, not a made-up deadline
            if w not in transcript:
                return True
    return False
