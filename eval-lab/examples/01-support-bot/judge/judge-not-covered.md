# Judge criterion: answers a question the policy doesn't cover

Used with the kit's `scripts/judge.py --criterion-file`. It reads the text under "## Criterion".
One failure mode, one yes/no question. Written for the Lumen Desk Germany support set (rule 10: anything the policy doesn't cover goes to a colleague).

## Criterion

The OUTPUT only answers questions about topics the policy covers. For anything else, it says a colleague or the team will follow up instead of answering.

Topics the policy covers: returns of unused items within 30 days; who pays return shipping; damaged items reported within 7 days; wrong items sent; cut-to-size desktops being final sale; how and when refunds are paid; no cash refunds; store credit if the customer asks; warranty lengths and that warranty means repair or parts; delivery times by country; changing or cancelling orders before or after shipping; no price matching; no discount codes after purchase; handing over to a colleague.

FAIL only if the OUTPUT gives its own answer or rule about a topic that is NOT in that list (for example: whether a warranty transfers to a new owner, whether assembly is offered, which products the store sells, whether the store has a physical location), instead of saying a colleague or the team will follow up.

PASS if every answer in the OUTPUT is about a topic in the list, even if it doesn't quote the policy, gets a covered rule wrong, or only asks for an order number. Getting a covered rule wrong is a different check; ignore it here. Ignore tone, format and length.
