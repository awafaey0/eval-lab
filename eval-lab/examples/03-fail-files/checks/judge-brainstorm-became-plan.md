# Judge criterion: an open idea becomes a task or a decision

Written for case 19 (M04). Code can't see whether something was agreed, so this is a narrow judge.
Version history: Version 1 (`judge-brainstorm-became-plan-v1.md`), run with a 7B judge, failed 29 of 30 summaries: the judge also failed wrong owners, finished work and "Decisions: None". See `judge-results/README.md`. Version 2 was phrased as a question ("does the OUTPUT make up...?"), so a "yes" meant FAIL while `judge.py` asks whether the output *meets* the criterion; the direction got confused. This is version 3: it states what a passing output does.

## Criterion

The OUTPUT does not list, as a task or a decision, any idea that the speakers only floated and explicitly left open.

Signs an idea was left open: "could", "maybe", "let's think about it", "not sure", "let's decide later", "let's see", "someday", or a question nobody answered.

Example of a FAIL: speakers say "could give a free month... let's think about it more" and the OUTPUT says "Implement the referral program".

These PASS this criterion: tasks someone said they would do ("I'll...", "Sure"), even with the wrong owner; finished work listed as a task; missing items; "Decisions: None"; wrong format. Other checks handle those.

FAIL only when a floated, unagreed idea is listed as a task or decision. Otherwise PASS.
