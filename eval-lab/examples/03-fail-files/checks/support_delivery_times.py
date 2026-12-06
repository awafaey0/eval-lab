"""Support: delivery times quoted in the reply must match the policy for the customer's country.
Catches: wrong-policy-fact (delivery times). Code check."""
import re
TASK = "support"
POLICY_DAYS = [  # (words in the customer's message, allowed range)
    (r"riyadh|jeddah|saudi|ksa|dubai|abu dhabi|sharjah|uae|emirates", (3, 5)),
    (r"egypt|cairo|alexandria|giza", (7, 10)),
    (r"berlin|germany|deutschland|france|paris|spain|italy|netherlands|\beu\b|europe", (5, 8)),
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
