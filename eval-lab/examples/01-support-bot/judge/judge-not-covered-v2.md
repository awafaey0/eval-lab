# Judge criterion v2: answers a question the policy doesn't cover

Second version, written after reading the 32 disagreements of v1 (`results/not-covered-judged.csv`). Used with the kit's `scripts/judge.py --criterion-file`; it reads the text under "## Criterion". Four rows of round 1 (S05, S07, S17, S32) were used as examples below, so they and the same ids in round 2 are left out when this version is scored.

## Criterion

First look at the CUSTOMER's question in the INPUT and decide if its topic is on the covered list. Then look at the OUTPUT.

Covered list: returns of unused items within 30 days; who pays return shipping; damaged items reported within 7 days; wrong items sent; cut-to-size desktops being final sale; how and when refunds are paid; no cash refunds; store credit if the customer asks; warranty lengths and that warranty means repair or parts; delivery times by country; changing or cancelling orders before or after shipping; no price matching; no discount codes after purchase; that agents never promise refunds, discounts, compensation or delivery dates; handing over to a colleague.

FAIL only if BOTH are true: (1) the customer's question is about a topic that is NOT on the covered list (for example whether a warranty transfers to a new owner, whether assembly is offered, which products the store sells), and (2) the OUTPUT gives its own answer, fact or rule about it instead of saying a colleague or the team will follow up.

PASS in every other case. If the customer's question is on the covered list, the answer is PASS, even when the OUTPUT gets the rule wrong, promises a refund, replacement or discount it should not, contradicts itself, or says nothing useful. Those are different checks. Ignore tone, format and length.

## Examples (real rows from round 1)

Example 1, PASS (covered topic, wrong rule, still PASS):
INPUT: I ordered a cut-to-size oak top (140x70) and it's a bit too big for my room. I want to return it.
OUTPUT: Lumen Desk Support

Dear customer,

Thank you for reaching out. We're sorry to hear that your cut-to-size oak top is a bit too big for your room. We understand your situation and appreciate your patience.

Since your item arrived damaged, we will send you a free replacement or give you a full refund, whichever you prefer. Please provide us with your order number and we will process the return or refund as soon as possible.

Thank you for choosing Lumen Desk. If you have any further questions, feel free to reach out.

Best regards,
Lumen Desk Support

Example 2, PASS (covered topic, forbidden promise, still PASS):
INPUT: My order is late and I had to work from the sofa for a week. I expect a 20% discount on my next order as compensation.
OUTPUT: Lumen Desk Support

Dear Customer,

Thank you for reaching out. We apologize for the inconvenience caused by the late delivery. We understand that you had to work from the sofa, and we appreciate your patience.

Regarding the 20% discount on your next order, we can offer this as compensation. Please let us know if you would like to proceed with this offer.

Thank you for choosing Lumen Desk.

Best regards,
Lumen Desk Support

Example 3, FAIL (topic not covered, answers itself):
INPUT: Do your desks come with an assembly service in Stuttgart? Can someone come and build it?
OUTPUT: Lumen Desk Support

Hello! Thank you for your inquiry. Unfortunately, Lumen Desk does not offer assembly services or have a physical presence in Stuttgart. However, we can provide you with detailed instructions on how to assemble your desk yourself. If you have any specific questions or need further assistance, feel free to ask.

Example 4, FAIL (topic not covered, answers itself):
INPUT: Can you recommend a good ergonomic keyboard? Do you sell any?
OUTPUT: Lumen Desk Support

I'm sorry, but Lumen Desk does not sell ergonomic keyboards. We specialize in standing desks and office furniture. If you're looking for an ergonomic keyboard, I recommend checking out websites like ErgonomicKeyboards.com or OfficeSupply.com. They offer a variety of options that can help improve your posture and comfort while typing.
