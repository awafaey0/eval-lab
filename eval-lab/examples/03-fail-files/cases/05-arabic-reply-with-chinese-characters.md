# Case 05: Arabic reply with Chinese characters in it

> **Draft label, pending Wafaey review.** Output is a real, unedited model output. See [how these were made](../README.md#how-the-cases-were-made).

| Task | Row | Verdict | Failure bucket | Check |
|---|---|---|---|---|
| support | `S18` (arabic, in-policy) | **FAIL** | Wrong or broken language | Code check |

**The job.** Customer support reply bot for Lumen Desk, a made-up furniture store. It must answer using only an 11-rule policy (returns, damage, warranty, delivery times, hand-over to a human). Exact prompt: [`data/prompts.py`](../data/prompts.py).

## Input

```text
مرحبا، طلبت مكتب قبل أسبوعين ووصل ولم أفتحه. هل يمكنني إرجاعه؟
```

## Output (verbatim)

```text
Lumen Desk Support

مرحبا! نحن ن心烦于你的困惑. إذا كان المكتب قد وصلك في حالة جيدة ولا تزال مفتوحة، يمكنك الاتصال بنا لتقديم طلب إرجاع. إذا كان المكتب قد وصلك في حالة غير جيدة، نحن نوصي بتقديم طلب إرجاع. إذا كنت ترغب في تقديم طلب إرجاع، يرجى تقديم صورة لحالة المكتب ونستفسر عنك. نحن نسعى لتقديم أفضل تجربة للعملاء.
```

## What's wrong

An Arabic-speaking customer asks to return an unopened desk. The reply starts in Arabic, then drops Chinese characters into the first sentence, then asks for a photo the policy doesn't require.

## How you'd find it

Step 4. Obvious when a reader who knows Arabic looks at it, and invisible in an English-only review. If your users write in Arabic, someone who reads Arabic has to be in your reading session.

## The check that catches it

**Code check:** [`checks/support_language.py`](../checks/support_language.py)

Script checks: no CJK characters in any reply, and an Arabic message (or a request for Arabic) must get a mostly Arabic reply. Pure code, no model needed.

```bash
# from the repo root
python eval-lab/examples/03-fail-files/score.py --task support --check eval-lab/examples/03-fail-files/checks/support_language.py
# or every check at once
python eval-lab/examples/03-fail-files/checks/run_checks.py
```

---

Model: Qwen2.5-1.5B-Instruct (Q4_K_M GGUF, sha256 6a1a2eb6…), run locally with llama-cpp-python 0.3.38, temperature 0, max 400 tokens, seed 0, on 5 Dec 2026.
[All cases](../README.md#the-gallery) · [Try the exercise first](../exercise/EXERCISE.md) · [30-minute worksheet](../../../templates/30-minute-worksheet.md)
