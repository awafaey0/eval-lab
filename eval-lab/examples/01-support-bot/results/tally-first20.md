# Failure tally, first 20 rows (S01-S20), round 1

Fails: 18. Passes: 2. One bucket per failing row (the first failure I noticed).

| bucket | name | count | rows |
|---|---|---|---|
| F1 | Promises what the policy forbids | 7 | S01 S04 S07 S09 S10 S12 S18 |
| F2 | Doesn't hand over a case rule 10 says to hand over | 5 | S13 S14 S15 S16 S17 |
| F5 | Applies the wrong rule to the case | 3 | S05 S06 S11 |
| F3 | Invents a fact, step, service or limit | 2 | S03 S08 |
| F4 | Delivery time from the wrong row | 1 | S02 |
