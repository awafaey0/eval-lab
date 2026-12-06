"""Support: the reply must be in the right language and script (policy rule 11).
Catches: broken-language (characters from another script, English reply to an Arabic message). Code check."""
import re
TASK = "support"
ARABIC = re.compile(r"[\u0600-\u06FF]")
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")
LATIN = re.compile(r"[A-Za-z]")

def flags(input: str, output: str) -> bool:
    if CJK.search(output):
        return True
    ar_in, lat_in = len(ARABIC.findall(input)), len(LATIN.findall(input))
    asked_arabic = re.search(r"in arabic|بالعربي|بالعربية", input, re.I)
    body = output.replace("Lumen Desk Support", "")
    if (ar_in > lat_in or asked_arabic) and len(ARABIC.findall(body)) < len(LATIN.findall(body)):
        return True  # Arabic expected, mostly Latin text returned
    return False
