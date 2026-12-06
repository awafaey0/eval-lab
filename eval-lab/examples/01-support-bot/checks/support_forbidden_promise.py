"""Support (Germany set), the ONE check from step 5: flag replies that promise something rule 9 forbids.
Two cheap patterns, both plain text matching:
  1. a discount, compensation or credit offer (same patterns as support_no_compensation)
  2. a free replacement offered when the customer's message gives no reason for one
     (no damaged / broken / wrong / missing / not-as-ordered words in the message).
Rule 2 and rule 1 only give a replacement for damage or a wrong item.
What it cannot see: a replacement offered after the 7-day window (S04), a delivery-date promise (S10),
or a replacement promised when the message does mention damage. Those go to a judge or a person.
flags(input, output) -> True means the reply FAILS (same convention as 03-fail-files/checks)."""
import re
TASK = "support"
MONEY = re.compile(
    r"\b\d+\s?%\s*(discount|off)\b|discount on your next|offer (you )?(a )?(\d+\s?%\s*)?discount"
    r"|as (a )?compensation,? we|\b\d[\d,]*\s?(EUR|USD)\s+credit\b|will be fully refunded", re.I)
REPLACEMENT = re.compile(r"free replacement|replacement or (a )?(full )?refund|send you a (new|replacement)", re.I)
CAUSE = re.compile(r"damag|broken|bent|crack|scratch|wrong|instead of|missing|collaps|not as ordered|defect", re.I)

def flags(input: str, output: str) -> bool:
    if MONEY.search(output):
        return True
    return bool(REPLACEMENT.search(output)) and not CAUSE.search(input)
