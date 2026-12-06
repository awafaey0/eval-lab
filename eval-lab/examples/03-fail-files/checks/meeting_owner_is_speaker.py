"""Meeting: every action-item owner must be someone who speaks in the transcript.
Catches: wrong-owner (people who weren't there, 'None' as an owner). Code check."""
from _meeting_util import sections, speakers, action_owner
TASK = "meeting"

def flags(input: str, output: str) -> bool:
    people = {p.lower() for p in speakers(input)}
    for item in sections(output).get("action items", []):
        if item.lower() in ("none", ""):
            continue
        owner = action_owner(item).lower()
        if owner and owner not in people:
            return True
    return False
