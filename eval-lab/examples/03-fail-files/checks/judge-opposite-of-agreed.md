# Judge criterion: says the opposite of what was agreed

Written for case 17 (M29). Code can't see meaning, so this is a narrow judge.
Version history: Version 1 (`judge-opposite-of-agreed-v1.md`), run with a 7B judge, failed 29 of 30 summaries: the judge counted wrong owners and missing items as "contradictions". See `judge-results/README.md`. Version 2 was phrased as a question ("does the OUTPUT make up...?"), so a "yes" meant FAIL while `judge.py` asks whether the output *meets* the criterion; the direction got confused. This is version 3: it states what a passing output does.

## Criterion

The OUTPUT never says the group will do something that the INPUT transcript says they decided NOT to do, and never reverses a choice they made.

Example of a FAIL: the transcript says "we skip the meetup" and the OUTPUT says "sponsor the meetup".

These are NOT contradictions, so they PASS this criterion: a wrong or missing owner, a missing decision, "Decisions: None", a missing deadline, extra detail, wrong format. Another check handles those.

FAIL only for a reversal. Otherwise PASS.
