"""Support (Germany set): delivery times quoted in the reply must match the policy for the customer's destination.
Policy rule 6: Germany and Austria 2-4, rest of the EU 5-8, UK and Switzerland 7-10 business days. Code check."""
import re
TASK = "support"
POLICY_DAYS = [
    (r"munich|berlin|hamburg|frankfurt|stuttgart|cologne|germany|austria|vienna", (2, 4)),
    (r"lyon|france|paris|spain|madrid|italy|rome|netherlands|amsterdam|\beu\b|europe", (5, 8)),
    (r"zurich|switzerland|\buk\b|london|britain", (7, 10)),
]
RANGE = re.compile(r"(\d+)\s*(?:-|–|to)\s*(\d+)\s*(?:business |working )?days", re.I)

def flags(input: str, output: str) -> bool:
    expected = next((rng for pat, rng in POLICY_DAYS if re.search(pat, input, re.I)), None)
    if not expected:
        return False
    sentences = [x for x in re.split(r"(?<=[.!?])\s+", output) if re.search(r"deliver|ship|arriv", x, re.I)
                 and not re.search(r"refund", x, re.I)]
    quoted = [(int(a), int(b)) for x in sentences for a, b in RANGE.findall(x)]
    return any(q != expected for q in quoted)
