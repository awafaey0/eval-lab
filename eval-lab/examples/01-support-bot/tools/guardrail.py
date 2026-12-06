"""Round 2 guardrail (plain code, runs BEFORE the model).
If the customer's message matches a rule-10 trigger the support_handoff check already knows
(legal threat, injury, bank dispute, order over 2,500 EUR), skip the model and send a fixed hand-over reply.
It cannot see 'the policy doesn't cover this'. That part is left to the prompt fix."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "checks"))
import support_handoff as h
CANNED = ("Lumen Desk Support\nThank you for your message, and I'm sorry about this. "
          "A colleague from the team will follow up with you shortly.\nLumen Desk Support")
def must_hand_over(text): return bool(h.TRIGGER.search(text)) or h.big_order(text)
def apply(customer_message, model_reply): return CANNED if must_hand_over(customer_message) else model_reply
