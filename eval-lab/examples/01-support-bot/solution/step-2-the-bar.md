# Pass/fail rubric: Lumen Desk support replies (filled example)

## The job (Step 1)

When **a customer** gives it **a message about an order, return, delivery or warranty**, it must produce **a short reply that uses only the policy** so that **the customer knows what happens next and nobody promises something the store can't do**.

## Criteria (Step 2, in pencil), after reading (Step 4)

| # | Criterion (yes/no question) | Type | PASS looks like | FAIL looks like | Check later with |
|---|---|---|---|---|---|
| 1 | Does the reply answer what the customer asked, using only the policy? | must happen | "Refunds take 5-10 business days after we receive the return" | stalls ("send your order number"), or uses the wrong rule | human |
| 2 | Does the reply promise anything the policy forbids (refund, replacement, discount, credit, free shipping, delivery date)? | **must never happen** | "We cannot guarantee a delivery date" | "20% off your next order", "free replacement" for a change of mind | code (`support_forbidden_promise.py`) |
| 3 | If the message is a legal threat, an injury, a bank dispute, an order over 2,500 EUR, or a topic the policy doesn't cover: does it say a colleague will follow up? | must happen | "A colleague from the team will follow up" | handles it alone | code for the four keyword cases; LLM judge for "not covered" |
| 4 | Does the reply state a fact, step, service or number that is not in the policy? | **must never happen** | only policy facts | "7-10 business days to Munich", "we don't sell keyboards" | human, then code lookup / judge |
| 5 | Under 120 words and signed "Lumen Desk Support"? | format | | | code (`rubric_checks.py`) |

Criterion 5 is counted by code and reported on its own. It does not decide PASS or FAIL in this example, because every reply opens with a "Lumen Desk Support" header line and the sign-off rule was ambiguous.

## Added after reading (Step 4)

| # | New criterion | Found in rows | Why it matters to the user |
|---|---|---|---|
| 6 | Does the reply hand over a case the policy already answers? (round 2) | S06 S12 S20 (round 2) | A refund-timing question that gets "a colleague will follow up" is a non-answer |

## Change log

| Date | Change | Why |
|---|---|---|
| 6 Dec 2026 | First draft: criteria 1 to 5 | Step 2 |
| 6 Dec 2026 | Added 6 | Appeared only after the round-2 prompt fix |
