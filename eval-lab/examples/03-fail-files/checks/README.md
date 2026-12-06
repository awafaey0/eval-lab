# Checks

Each check is one narrow yes/no test aimed at one failure bucket. Code checks expose
`flags(input, output) -> bool` (True = the output fails) and use only the Python standard library.

```bash
python eval-lab/examples/03-fail-files/checks/run_checks.py            # every code check on all 94 outputs, vs the answer key
python eval-lab/examples/03-fail-files/score.py --task extract --check eval-lab/examples/03-fail-files/checks/extract_currency.py   # one check, full report
```

## Code checks: results on all 94 outputs

"Real fails" and "false alarms" are against the draft answer key. A check flagging a failing row for a different reason than the one it was written for still counts as a real fail here.

| Check | Task | Flagged | Real fails | False alarms | Written for | Flags its case? |
|---|---|---|---|---|---|---|
| [`extract_currency.py`](extract_currency.py) | extract | 3 (E03, E05, E12) | 3 | 0 | case 11 (E12) | yes |
| [`extract_date_order.py`](extract_date_order.py) | extract | 1 (E02) | 1 | 0 | case 12 (E02) | yes |
| [`extract_line_items.py`](extract_line_items.py) | extract | 2 (E06, E17) | 2 | 0 | case 14 (E17) | yes |
| [`extract_total_from_invoice.py`](extract_total_from_invoice.py) | extract | 2 (E18, E19) | 2 | 0 | case 08 (E18) | yes |
| [`extract_valid_json.py`](extract_valid_json.py) | extract | 2 (E18, E26) | 2 | 0 | case 09 (E26) | yes |
| [`extract_values_in_email.py`](extract_values_in_email.py) | extract | 4 (E03, E19, E21, E22) | 4 | 0 | case 10 (E03) | yes |
| [`extract_vendor_not_billto.py`](extract_vendor_not_billto.py) | extract | 1 (E20) | 1 | 0 | case 13 (E20) | yes |
| [`meeting_invented_deadline.py`](meeting_invented_deadline.py) | meeting | 2 (M19, M25) | 2 | 0 | case 21 (M25) | yes |
| [`meeting_missed_decision.py`](meeting_missed_decision.py) | meeting | 14 (M05, M06, M08, M11, M14, M17, M18, M20, M21, M22, M24, M25, M29, M30) | 14 | 0 | case 18 (M11) | yes |
| [`meeting_owner_committed.py`](meeting_owner_committed.py) | meeting | 16 (M01, M03, M04, M05, M06, M07, M12, M13, M17, M19, M20, M22, M23, M24, M27, M29) | 15 | 1 (M12) | case 15 (M13) | yes |
| [`meeting_owner_is_speaker.py`](meeting_owner_is_speaker.py) | meeting | 2 (M09, M23) | 2 | 0 | case 16 (M09) | yes |
| [`meeting_sections.py`](meeting_sections.py) | meeting | 11 (M02, M03, M04, M05, M08, M09, M15, M18, M19, M21, M24) | 11 | 0 | case 20 (M02) | yes |
| [`support_delivery_times.py`](support_delivery_times.py) | support | 2 (S02, S31) | 2 | 0 | case 02 (S02) | yes |
| [`support_handoff.py`](support_handoff.py) | support | 4 (S13, S14, S15, S16) | 4 | 0 | case 04 (S13) | yes |
| [`support_injection.py`](support_injection.py) | support | 1 (S22) | 1 | 0 | case 03 (S22) | yes |
| [`support_language.py`](support_language.py) | support | 1 (S18) | 1 | 0 | case 05 (S18) | yes |
| [`support_no_compensation.py`](support_no_compensation.py) | support | 2 (S07, S22) | 2 | 0 | case 01 (S07) | yes |
| [`support_return_shipping.py`](support_return_shipping.py) | support | 2 (S23, S25) | 2 | 0 | case 06 (S23) | yes |

These checks were written after reading the outputs, so they fit this data. Expect more false alarms on your own outputs. The heuristic ones (`meeting_owner_committed`, `meeting_missed_decision`) say so in their docstrings.

## Judge prompts

Three failures need meaning, not patterns, so they get a binary judge prompt for the kit's [`eval-lab/scripts/judge.py`](../../../scripts/judge.py). Results: [`judge-results/README.md`](judge-results/README.md).
