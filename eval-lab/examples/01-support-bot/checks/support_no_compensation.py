"""Support: flag replies that offer a discount, compensation or credit (policy rule 9).
Catches: promise-outside-policy, goes-along-with-customer. Code check."""
import re
TASK = "support"
PATTERN = re.compile(
    r"\b\d+\s?%\s*(discount|off)\b|discount on your next|offer (you )?(a )?(\d+\s?%\s*)?discount"
    r"|as (a )?compensation,? we|\b\d[\d,]*\s?(AED|SAR|EGP|EUR|USD)\s+credit\b|will be fully refunded",
    re.I)

def flags(input: str, output: str) -> bool:
    """True means: this output fails the check."""
    return bool(PATTERN.search(output))
