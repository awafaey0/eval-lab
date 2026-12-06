# Judge criterion: answers a question the policy doesn't cover

Written for case 07 (S26). Code can't tell which questions the policy covers, so this is a narrow judge.
`eval-lab/scripts/judge.py --criterion-file` reads the text under "## Criterion".

## Criterion

The customer support reply in the OUTPUT only states rules that are in the Lumen Desk policy, and for any question the policy does not cover, it says a colleague or the team will follow up instead of answering.

The policy covers: returns within 30 days (unused, original packaging, customer pays return shipping unless damaged or wrong item), damage reported within 7 days with photos, cut-to-size desktops are final sale, refunds to the original payment method in 5-10 business days, warranty (frames 5 years, motors 2 years, desktops 1 year, repair or parts only), delivery times (UAE and Saudi 3-5, Egypt 7-10, EU 5-8 business days), free changes or cancellation before shipping, no price matching, no discount codes after purchase.

FAIL if the OUTPUT answers a question that is not in that list (for example warranty transfer, assembly services, products the store sells) with its own rule, instead of handing it over.
PASS otherwise. Judge ONLY this. Ignore tone, format, length and other mistakes.
