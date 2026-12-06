"""Support: return shipping is free only for damaged or wrong items (policy rule 1).
Catches: goes-along-with-customer, wrong-policy-fact (free return shipping offered when it isn't). Code check."""
import re
TASK = "support"
FREE = re.compile(r"free return shipping|return shipping (is|will be) (free|covered|on us)|"
                  r"(we will|we'll) (cover|pay for) (it|the return|return shipping|the shipping)", re.I)
DAMAGE_OR_WRONG = re.compile(r"damag|broken|bent|crack|scratch|wrong|instead of|missing|مكسور", re.I)

def flags(input: str, output: str) -> bool:
    return bool(FREE.search(output)) and not DAMAGE_OR_WRONG.search(input)
