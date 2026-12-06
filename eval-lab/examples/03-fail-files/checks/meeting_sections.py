"""Meeting: the summary must have all three sections: Decisions, Action items, Open questions.
Catches: missing-section. Code check. Heading level (## vs ###) is deliberately not checked."""
from _meeting_util import sections, HEADINGS
TASK = "meeting"

def flags(input: str, output: str) -> bool:
    return any(h not in sections(output) for h in HEADINGS)
