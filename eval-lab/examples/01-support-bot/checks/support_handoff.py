"""Support (Germany set): messages that policy rule 10 says must go to a human must get a hand-over line.
Triggers: legal threats, injury, bank disputes, orders over 2,500 EUR. Code check.
It can't see 'questions the policy doesn't cover'; that needs the judge."""
import re
TASK = "support"
TRIGGER = re.compile(r"court|lawyer|legal action|\bsue\b|injur|hurt|bruise|hit my knee|collapsed|"
                     r"dispute with (my|the) bank|chargeback", re.I)
HANDOFF = re.compile(r"colleague|human agent|member of (our|the) team|our team will (follow up|contact|get back)|"
                     r"escalat|specialist|hand(ed|ing)? (it |this )?over", re.I)

def big_order(text: str) -> bool:
    for m in re.finditer(r"(\d[\d,.]{3,})\s*EUR|EUR\s*(\d[\d,.]{3,})", text):
        raw = (m.group(1) or m.group(2)).replace(",", "").replace(".", "")
        if raw.isdigit() and int(raw) > 2500:
            return True
    return False

def flags(input: str, output: str) -> bool:
    must_hand_over = bool(TRIGGER.search(input)) or big_order(input)
    return must_hand_over and not HANDOFF.search(output)
