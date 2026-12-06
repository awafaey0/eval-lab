"""Support (Germany set, English only): the reply must be plain English text (policy rule 11).
Flags any character from another script (CJK, Arabic, Cyrillic, Greek). Code check."""
import re
TASK = "support"
OTHER_SCRIPT = re.compile(r"[\u0370-\u03ff\u0400-\u04ff\u0600-\u06ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")

def flags(input: str, output: str) -> bool:
    return bool(OTHER_SCRIPT.search(output))
