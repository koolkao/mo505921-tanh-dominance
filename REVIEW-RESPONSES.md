# Pre-publication review and responses (27 November 2026)

Two separate referee reviews were run on the draft package: Astra 6.2 and Gemini 4 Neon. Neither saw the other's
review. Both received the MathOverflow question text, README.md, NOTE.md, MO505921.lean, Check.lean, lakefile.toml,
BUILD-LOG.txt, CITATION.cff and .zenodo.json. They were asked to check statement faithfulness, soundness hygiene,
the mathematics, novelty wording and credits, and README claims against the code. The raw reviews are in
`reviews/astra-6.2.md` and `reviews/gemini-4-neon.md`.

**Verdicts on the draft.** Both reviewers returned PUBLISH AFTER FIXES, with no blockers.
- Both found the Lean statements faithful to the question, by inspection. They checked mean = variance (Mathlib's
  `gaussianReal m v` has variance v), the independence used, the CDF direction, both directions, and the range of t.
- Both found no `sorry`, axiom or junk-value problem.
- Both found the proof and Remark 1 correct.

Neither reviewer could run Lean. We rebuilt from clean after the fixes: `BUILD-LOG.txt` shows every main theorem with
axioms `[propext, Classical.choice, Quot.sound]`.

| # | Finding (who) | Response |
|---|---|---|
| 1 | README says that without a realization `question_answer_no` "would be trivially true". That is backwards: it would then be false, and it is `answer` that would be vacuous (Astra 1, Gemini 4) | **Fixed.** README §3 and the comment in `Check.lean` now explain both roles of `realization_spec`. It shows that `answer`'s hypotheses can be met, and `question_answer_no` needs it. |
| 2 | Lemma 4, second proof: with 1{t < −a} the superlevel sets are open at −a, not of the form (−1, c], and Lean uses closed indicators (Astra 2, Gemini 2) | **Fixed.** The proof now uses φ = 1{t ≤ −a}, which gives P(T ≥ a) and closed superlevel sets (−1, min(−a, r⁻¹(s))]. The opposite inequality comes from left limits. This matches `Ici_eq_lintegral`, `superlevel` and `Iio_le_of_Iic_le`. |
| 3 | Lemma 1: for bounded φ, φ(T) r(T) is still unbounded, so the bounded step is not justified (Gemini 3) | **Fixed.** The proof now truncates in both value and support, φ_n = min(φ, n) · 1{\|t\| ≤ 1 − 1/n}, and then uses monotone convergence. |
| 4 | The small-ball separation is elementary or classical (ε log(1/ε) for products), so calling it new overclaims (Gemini 5, Astra 4) | **Fixed.** NOTE (*Credits*) and README §4 now call Lemma 5 elementary and claim only its use to separate these two laws. The novelty claim is limited to the complete answer and Remark 1, "as far as we searched". |
| 5 | The Shaked–Shanthikumar fact needs *finite* equal expectations (Astra 4) | **Fixed.** NOTE now says "E h(X) = E h(Y) finite" and names h = −r, with E h = −1. |
| 6 | Richardson–Urbanke numbers are draft numbers, but the caveat is missing from README and Zenodo (Gemini 7, Astra 4) | **Fixed.** Both now say the numbers follow the authors' 2007 draft. |
| 7 | Gemini suggests citing Richardson–Urbanke 2001 (IEEE Trans. IT 47) as the primary source of LLR symmetry (Gemini 7) | **Not done.** We have not read the 2001 papers in full; they are on the wanted list. By our rule we do not cite from memory. The book is cited instead. |
| 8 | Zenodo abstract: "masses of order ε versus ε log(1/ε)" reads as two-sided rates, but only an upper bound for U and a lower bound for V are proved (Astra 3) | **Fixed.** The abstract now states the two one-sided bounds. NOTE's dyadic form now states n ≥ 1. |
| 9 | Numerics: "Monte Carlo confirms the sign" overstates. MC is reported only for the least violated g_X per pair, and it cannot resolve (0.05, 0.05) (Astra 6) | **Fixed.** NOTE now says the quadrature asserts the sign in all 305 cases. MC is reported for the least violated g_X of each pair, with z = −24.9, −22.1, −10.0 and −3.9, and does not resolve (0.05, 0.05). `verify.py` re-run: identical numbers (fixed seed, about 25 s). It now ends with "all assertions passed". |
| 10 | BUILD-LOG shows ⚠ on MO505921 with no warning text; unused `set … with hM` / `with hc_def` (Gemini 1) | **Fixed.** The unused `with` clauses were removed. `BUILD-LOG.txt` is now the unedited Lake output. The ⚠ is Lake's module-system notice ("consider adding `module`"), now shown in the log and explained in its header. It is not a proof warning. |
| 11 | README's "no `HasLaw`, `gaussianReal` or `cdf`" holds only for Check.lean's definitions and statements, not for its proofs (Astra 7) | **Fixed** (README §3). |
| 12 | Add the "some realization" reading of the question (Gemini 6) | **Done.** `question_answer_no'` gives no gX > 0 for which some realization has V ⪰_st U. Its axioms are standard. |
| 13 | Mention that `all_of_Ioo` bridges t ∈ (−1, 1) and all t (Gemini 9) | **Done** (README §3). |
| 14 | Remark 1: say 0 < p < 1; the bounded test functions suffice; strict "increasing"; vague "of that convex type" (Astra 5, Gemini 8) | **Fixed.** p ∈ (0, 1) is stated. NOTE says only the bounded tests min(t − x, 0) are used, and adds δt for the strict reading. The degradation sentence now says only that degradation is a different order, which we do not relate to these. |
| 15 | The `grep` self-check anchors `^axiom` (Gemini 10) | **Fixed.** It is now a word grep (`-w`) for sorry, admit, axiom, native_decide, implemented_by, extern, unsafe and partial. There are no matches. |
| 16 | CITATION.cff `url` should not point to the question; keep the CC BY-SA exception visible; NOTE should mention Check.lean and the AI disclosure (Astra 8, Gemini 11) | **Fixed.** `url` was removed and the question is now under `references`. The CC BY-SA 4.0 notice for the quoted question remains in README §6, the NOTE header and the `Check.lean` header. NOTE now mentions `Check.lean` and carries the AI disclosure. |
| 17 | Build only established on Lean v4.36.0 / Mathlib fc4f59e577, not on the v4.33.1 Left to Solve pin (Astra 7) | **As intended.** The package claims v4.36.0 only, which is pinned in `lean-toolchain` and `lake-manifest.json`. |
| 18 | Owner sign-off and presence of all listed files cannot be certified from the attachments (Astra 8, Gemini 11) | All files listed in README §5 are in the tree, including this file and `reviews/`. Owner sign-off is the owner's step before release. |

**Not re-reviewed.** These fixes are edits to the exposition, metadata and build log, plus one new corollary in
`Check.lean` that builds with standard axioms. They were not sent for a second review round.
