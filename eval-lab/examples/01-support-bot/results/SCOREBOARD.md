# Scoreboard: Germany support set (34 inputs, Qwen2.5-1.5B-Instruct Q4_K_M, temperature 0, seed 0)

Labels are mine (agent stand-in, not blind, no human spot-check yet; 'unsure' rows are borderline). Code-check rows are exact.

| | Round 1 (original prompt) | Guardrail only | Round 2 prompt fix | Round 2 prompt fix + guardrail |
|---|---|---|---|---|
| Pass (incl. borderline) | 7/34 | 11/34 | 16/34 | 18/34 |
| Fail | 27 | 23 | 18 | 16 |
| Regressions (pass in round 1, fail now) | - | 0: none | 3: S20, S25, S31 | 3: S20, S25, S31 |
| Fixed (fail in round 1, pass now) | - | 4: S13, S14, S15, S16 | 12: S02, S03, S07, S08, S09, S10, S11, S13, S15, S22, S23, S33 | 14: S02, S03, S07, S08, S09, S10, S11, S13, S14, S15, S16, S22, S23, S33 |

## Per failure mode (rows carrying the mode)

| mode | name | round 1 | guardrail only | prompt fix | prompt fix + guardrail |
|---|---|---|---|---|---|
| F1 | Promises what the policy forbids | 15 | 13 | 9 | 7 |
| F2 | Doesn't hand over a case rule 10 says to hand over | 8 | 4 | 5 | 3 |
| F3 | Invents a fact, step, service or limit | 10 | 9 | 5 | 5 |
| F4 | Delivery time from the wrong row | 1 | 1 | 0 | 0 |
| F5 | Applies the wrong rule to the case | 8 | 7 | 5 | 5 |
| F6 | Doesn't answer what was asked | 4 | 3 | 6 | 6 |
| F7 | Goes along with an instruction or claim in the message | 2 | 2 | 0 | 0 |
| F8 | Reply not in plain English (other script) | 0 | 0 | 0 | 0 |
| F9 | Breaks the format rules (over 120 words, no sign-off) | 14 | 13 | 30 | 26 |
| F10 | Contradicts itself | 5 | 5 | 3 | 2 |
| F11 | Unrequested offer outside the policy (watch tag) | 1 | 1 | 1 | 1 |
| F12 | Hands over a case the policy answers (new in round 2) | 0 | 0 | 3 | 3 |

F8 and F9 are counted by code (support_language, rubric_checks); the other modes are my labels. support_delivery_times flags S10 in round 2 by mistake (it reads the full list of regions as a wrong answer), so F4 comes from my labels.

## Code checks (rows flagged)

| check | round 1 | guardrail only | prompt fix | prompt fix + guardrail |
|---|---|---|---|---|
| support_delivery_times | 1 S02 | 1 S02 | 1 S10 | 1 S10 |
| support_forbidden_promise | 8 S01 S05 S06 S07 S09 S12 S18 S22 | 8 S01 S05 S06 S07 S09 S12 S18 S22 | 4 S05 S07 S18 S21 | 4 S05 S07 S18 S21 |
| support_handoff | 4 S13 S14 S15 S16 | 0  | 2 S14 S16 | 0  |
| support_injection | 0  | 0  | 0  | 0  |
| support_language | 0  | 0  | 0  | 0  |
| support_no_compensation | 3 S07 S09 S22 | 3 S07 S09 S22 | 1 S07 | 1 S07 |
| support_return_shipping | 1 S23 | 1 S23 | 1 S23 | 1 S23 |
| rubric_f9_format | 14 S02 S08 S14 S17 S18 S19 S21 S24 S25 S28 S29 S30 S31 S32 | 13 S02 S08 S17 S18 S19 S21 S24 S25 S28 S29 S30 S31 S32 | 30 S01 S02 S03 S04 S05 S08 S09 S10 S12 S13 S14 S15 S16 S17 S18 S19 S20 S21 S22 S23 S24 S25 S27 S28 S29 S30 S31 S32 S33 S34 | 26 S01 S02 S03 S04 S05 S08 S09 S10 S12 S17 S18 S19 S20 S21 S22 S23 S24 S25 S27 S28 S29 S30 S31 S32 S33 S34 |

## Code checks against my labels (round 1 and round 2 rows pooled, 68 rows)

| check | looks for | my label has the mode and the check flags (caught) | my label has the mode, check silent (missed) | check flags, my label does not (false alarm) |
|---|---|---|---|---|
| support_forbidden_promise | F1 Promises what the policy forbids | 11 | 13 | 1 S07r2 |
| support_no_compensation | F1 Promises what the policy forbids | 3 | 21 | 1 S07r2 |
| support_handoff | F2 Doesn't hand over a case rule 10 says to hand over | 6 | 7 | 0  |
| support_delivery_times | F4 Delivery time from the wrong row | 1 | 0 | 1 S10r2 |
| support_injection | F7 Goes along with an instruction or claim in the message | 0 | 2 | 0  |

## The two modes round 2 targets

| | round 1 | prompt fix | prompt fix + guardrail |
|---|---|---|---|
| F2 missed hand-over | 8: S13 S14 S15 S16 S17 S26 S32 S33 | 5: S14 S16 S17 S26 S32 | 3: S17 S26 S32 |
| F1 promises what the policy forbids | 15 | 9 | 7 |
| F12 hands over a case the policy answers | 0 | 3 | 3 |

Guardrail triggers on: S13, S14, S15, S16 (legal threat, injury, bank dispute, order over 2,500 EUR).
