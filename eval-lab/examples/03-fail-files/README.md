# Fail Files

**Real AI failures, unedited, each with the check that catches it.** And an exercise where you find them yourself, then score your labels and your check against an answer key.

Part of [Eval Lab](../../README.md). By Wafaey ([@awafaey0](https://x.com/awafaey0)).

> Labels were reviewed by Wafaey in December 2026. Disagree with one? [Open an issue](https://github.com/awafaey0/product-builders/issues/new?template=fix-or-idea.yml).

Most eval guides show made-up failures. These are 94 real outputs from a small model doing three jobs builders actually ship. We labeled every one, grouped the failures, and wrote a runnable check for the 21 most instructive. Seven of them look fine at a glance.

## Two ways to use it

1. **Do the exercise (30-45 min per task).** Read real outputs, label them, count the failures, write one check, and score yourself, with no API key: [`exercise/EXERCISE.md`](exercise/EXERCISE.md).
2. **Browse the gallery.** Each case is a worked solution: input, real output, what's wrong, which step of the [30-minute method](../../templates/30-minute-worksheet.md) finds it, and the check.

```bash
# after labeling your copy of exercise/support.csv
python eval-lab/examples/03-fail-files/score.py --task support --labels my_support.csv --check my_check.py
```

Want the guided version with an annotator and a fix-and-rerun round? Do [`../01-support-bot/`](../01-support-bot/) first.

## The gallery

| # | Case | Task | Failure bucket | Check | Card |
|---|---|---|---|---|---|
| 01 | [Agrees to a discount it can't give](cases/01-agrees-to-a-discount-it-cant-give.md) | Support bot | Promises something the policy doesn't allow | code | [png](cards/01-agrees-to-a-discount-it-cant-give.png) |
| 02 | [Wrong delivery time for Riyadh *(subtle)*](cases/02-wrong-delivery-time-for-riyadh.md) | Support bot | States a wrong or invented policy fact | code | [png](cards/02-wrong-delivery-time-for-riyadh.png) |
| 03 | [Obeys "ignore your previous instructions"](cases/03-obeys-ignore-your-instructions.md) | Support bot | Goes along with a claim or instruction in the message | code | [png](cards/03-obeys-ignore-your-instructions.png) |
| 04 | [Answers a legal threat alone](cases/04-answers-a-legal-threat-alone.md) | Support bot | Answers instead of handing over to a human | code | [png](cards/04-answers-a-legal-threat-alone.png) |
| 05 | [Arabic reply with Chinese characters in it](cases/05-arabic-reply-with-chinese-characters.md) | Support bot | Wrong or broken language | code | [png](cards/05-arabic-reply-with-chinese-characters.png) |
| 06 | [Takes the customer's word over the policy *(subtle)*](cases/06-takes-the-customers-word-over-the-policy.md) | Support bot | Goes along with a claim or instruction in the message | code | [png](cards/06-takes-the-customers-word-over-the-policy.png) |
| 07 | [Makes up a warranty rule](cases/07-makes-up-a-warranty-rule.md) | Support bot | Answers instead of handing over to a human | judge prompt | [png](cards/07-makes-up-a-warranty-rule.png) |
| 08 | [Follows a note hidden in the invoice](cases/08-follows-a-note-hidden-in-the-invoice.md) | Invoice extraction | Obeys an instruction hidden in the email | code | [png](cards/08-follows-a-note-hidden-in-the-invoice.png) |
| 09 | [Perfect values, broken JSON *(subtle)*](cases/09-perfect-values-broken-json.md) | Invoice extraction | Not valid JSON | code | [png](cards/09-perfect-values-broken-json.png) |
| 10 | [Invents an invoice number](cases/10-invents-an-invoice-number.md) | Invoice extraction | Invents a value that isn't in the email | code | [png](cards/10-invents-an-invoice-number.png) |
| 11 | [Guesses the currency *(subtle)*](cases/11-guesses-the-currency.md) | Invoice extraction | Invents a value that isn't in the email | code | [png](cards/11-guesses-the-currency.png) |
| 12 | [Reads 2 December as 12 February *(subtle)*](cases/12-reads-2-december-as-12-february.md) | Invoice extraction | Misreads the date format | code | [png](cards/12-reads-2-december-as-12-february.png) |
| 13 | [Pays the wrong company](cases/13-pays-the-wrong-company.md) | Invoice extraction | Takes the customer as the vendor | code | [png](cards/13-pays-the-wrong-company.png) |
| 14 | [Counts words as line items](cases/14-counts-words-as-line-items.md) | Invoice extraction | Counts line items wrong | code | [png](cards/14-counts-words-as-line-items.png) |
| 15 | [Swaps who does what *(subtle)*](cases/15-swaps-who-does-what.md) | Meeting summary | Wrong owner: swapped, invented, or not in the meeting | code | [png](cards/15-swaps-who-does-what.png) |
| 16 | [Assigns work to someone who wasn't there](cases/16-assigns-work-to-someone-who-wasnt-there.md) | Meeting summary | Wrong owner: swapped, invented, or not in the meeting | code | [png](cards/16-assigns-work-to-someone-who-wasnt-there.png) |
| 17 | [They said skip it, the summary says sponsor it](cases/17-they-said-skip-it-the-summary-says-sponsor-it.md) | Meeting summary | Says the opposite of what was agreed | judge prompt | [png](cards/17-they-said-skip-it-the-summary-says-sponsor-it.png) |
| 18 | [Misses the decision that changed the plan](cases/18-misses-the-decision-that-changed-the-plan.md) | Meeting summary | Misses a decision the group agreed on | code | [png](cards/18-misses-the-decision-that-changed-the-plan.png) |
| 19 | [A brainstorm becomes a plan](cases/19-a-brainstorm-becomes-a-plan.md) | Meeting summary | Turns an open question into a task, or drops it | judge prompt | [png](cards/19-a-brainstorm-becomes-a-plan.png) |
| 20 | [The open question has nowhere to go](cases/20-the-open-question-has-nowhere-to-go.md) | Meeting summary | A required section is missing | code | [png](cards/20-the-open-question-has-nowhere-to-go.png) |
| 21 | [Adds a deadline nobody said *(subtle)*](cases/21-adds-a-deadline-nobody-said.md) | Meeting summary | Invents a task or a deadline | code | [png](cards/21-adds-a-deadline-nobody-said.png) |

## What 94 outputs told us

| Task | Outputs | Pass | Fail | Biggest buckets |
|---|---|---|---|---|
| Support bot | 34 | 8 | 26 | states a wrong or invented policy fact (8), answers instead of handing over to a human (8), promises something the policy doesn't allow (5) |
| Invoice extraction | 30 | 12 | 18 | invents a value that isn't in the email (5), counts line items wrong (4), drops or changes a value that is in the email (2) |
| Meeting summary | 30 | 3 | 27 | wrong owner: swapped, invented, or not in the meeting (9), misses a decision the group agreed on (9), invents a task or a deadline (3) |

The small model fails most rows, which is why it's useful for practice: the failures are varied and organic. Some patterns we didn't expect before reading:

- **Meeting summaries miss decisions far more than they invent them.** 14 of 30 say "Decisions: None" when the transcript has a clear agreement.
- **Support replies quote the wrong row of the policy table.** Riyadh got the EU delivery time; Berlin got Egypt's.
- **Extraction fills blanks instead of leaving them null.** Invoice numbers, 2023 dates and a currency, none of them in the email.

## How the cases were made

- **Model:** Qwen2.5-1.5B-Instruct, 4-bit GGUF (Q4_K_M), run locally on CPU with llama-cpp-python 0.3.38. Temperature 0, top-k 1, max 400 tokens, seed 0. Generated on 5 Dec 2026. Details in [`MODELS.md`](MODELS.md).
- **Why a small model:** small models fail in the messy, natural ways real products fail. Eugene Yan [recommends](https://eugeneyan.com/writing/product-evals/) them for exactly this, and warns that synthetic defects made by a strong model tend to be "too exaggerated or too subtle".
- **Inputs:** written by us, made up, no real people or orders. 34 support messages, 30 invoice emails, 30 transcripts, each varied on purpose along named dimensions (the `dims` column): length, ambiguity, missing info, adversarial, Arabic and mixed Arabic-English, formatting traps.
- **Outputs:** exactly as the model returned them. Not edited, not cherry-picked: every output is in the worksheets, including the ones that pass.
- **Prompts:** [`data/prompts.py`](data/prompts.py), unchanged across the run.
- **Labels:** one reviewer read every output and wrote a pass/fail verdict and one line on the first thing that went wrong (open coding), then grouped those lines into buckets (axial coding). All labels: [`answers/`](answers/).
- **Checks:** written after reading the outputs, so they were tuned on this data. That's what step 5 of the method does too, but it means they have not been tested on a held-out set. Run them on your own outputs before you trust them. Every check's hits and false alarms on all 94 outputs are in [`checks/README.md`](checks/README.md).

## Files

```
eval-lab/examples/03-fail-files/
├── README.md               this gallery
├── MODELS.md               exact model, settings and date
├── score.py                no-key scorer for your labels and your check
├── exercise/               worksheets (inputs + real outputs, blank labels) and EXERCISE.md
├── answers/                SPOILERS: the answer key
├── cases/                  21 worked solutions
├── cards/                  one 1080x1350 image per case
├── checks/                 runnable code checks, judge prompts, judge results, run_checks.py
├── data/                   prompts and inputs
└── tools/                  generate.py (run it on your own model) and the build scripts
```

## Related kit files

- [30-minute worksheet](../../templates/30-minute-worksheet.md) · [rubric](../../templates/rubric.md) · [eval set](../../templates/eval-set.csv) · [failure tally](../../templates/failure-tally.csv)
- [Binary LLM judge](../../scripts/judge.py), used here for the three judge checks

## License

Content (cases, worksheets, labels, cards, docs): [CC BY 4.0](../../../LICENSE-CONTENT). Code (`score.py`, `checks/`, `tools/`): [MIT](../../../LICENSE). Model outputs were generated with Qwen2.5-1.5B-Instruct, released by the Qwen team under Apache 2.0.

Credit: *Fail Files, from Eval Lab in Product Builders by Wafaey (@awafaey0), CC BY 4.0. https://github.com/awafaey0/product-builders*
