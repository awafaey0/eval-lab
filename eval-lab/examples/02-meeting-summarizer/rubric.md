# Pass/fail rubric: meeting summarizer (illustrative)

*A made-up product with made-up data, to show the mechanics of the 30-minute walkthrough.*

## The job

When a **PM** pastes **a meeting transcript**, it must produce **decisions, action items with owners, and open questions**, so that **someone who missed the meeting knows what to do on Monday**.

## Criteria

| # | Criterion (yes/no) | Type | PASS looks like | FAIL looks like | Check with |
|---|---|---|---|---|---|
| 1 | Does every decision made in the meeting appear in the summary? | must happen | All agreed items listed under Decisions | A decision only hinted at, or missing | Human for now (1 fail: watch) |
| 2 | Is everything in the summary present in the transcript (no invented decisions, owners or dates)? | **must never happen** | Every line traceable to the transcript | A name, date or decision nobody said | Partly code (owners), partly human |
| 3 | Does every action item have an owner named in the transcript, or "owner: unassigned"? | must happen | "Karim: send the keys by noon" | "Omar: own the migration" when Omar wasn't there | Code: owner must be in speaker list |
| 4 | Does it have three sections: Decisions, Action items, Open questions? | format | All three headings, even if "None" | A paragraph, or a missing section | Code: headings present |
| 5 | Is everything under Decisions actually decided, not an open question? | **added after Step 4** | "maybe Q1?" listed under Open questions | "Launch in Q1" under Decisions | LLM judge (`judge-criterion.md`) |

## Added after reading (Step 4)

| # | New criterion | Found in rows | Why it matters to the user |
|---|---|---|---|
| 5 | Open questions must not be reported as decisions | 3, 7, 12, 16 | Someone who missed the meeting acts on a "decision" that was never made |

## Change log

| Date | Change | Why |
|---|---|---|
| Day 1, 0:07 | First draft, criteria 1 to 4 | Step 2 |
| Day 1, 0:25 | Added criterion 5 | 4 of 8 fails were open questions written up as decisions |
