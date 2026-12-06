"""Extraction: currency must be an ISO 4217 code, and the email must actually show that currency.
Catches: currency-not-iso, invents-missing-field (a guessed currency). Code check."""
import re
from _extract_util import parse_lenient
TASK = "extract"
EVIDENCE = {
    "AED": r"\bAED\b|dirham|درهم", "SAR": r"\bSAR\b|riyal|ريال", "EGP": r"\bEGP\b|\bLE\b|جنيه|pound",
    "EUR": r"\bEUR\b|€|euro", "USD": r"\bUSD\b|\$|dollar", "KWD": r"\bKWD\b|dinar|دينار",
    "GBP": r"\bGBP\b|£", "QAR": r"\bQAR\b", "OMR": r"\bOMR\b", "BHD": r"\bBHD\b",
}

def flags(input: str, output: str) -> bool:
    obj = parse_lenient(output)
    if obj is None:
        return False
    cur = obj.get("currency")
    if cur is None:
        return False
    if cur not in EVIDENCE:
        return True  # not an ISO code we know
    return not re.search(EVIDENCE[cur], input, re.I)
