# tanh Y · tanh Z never stochastically dominates tanh X: a complete negative answer to MathOverflow 505921

## 1. The question and the result

MathOverflow [505921](https://mathoverflow.net/questions/505921) (tituf, 14 December 2025; unanswered as of
27 November 2026) asks the following. Let X, Y, Z be independent Gaussians with mean = variance, with parameters
g_X, g_Y, g_Z > 0. Put U = tanh X and V = tanh Y · tanh Z. Given g_Y, g_Z > 0, is there g_X > 0 with
V ⪰_st U, that is, F_U(t) ≥ F_V(t) for every t ∈ (−1, 1)?

**Answer: no.** For all g_X, g_Y, g_Z > 0, F_U − F_V takes both signs on (−1, 1). So neither V ⪰_st U nor U ⪰_st V
holds.

**Why.** Both laws are *consistent*: they satisfy the symmetry condition of belief-propagation log-likelihood
ratios, E f(−L) = E[e^{−L} f(L)] for L = 2 atanh T. Two consistent laws that are ordered stochastically must be
equal, because E e^{−L} = 1 for both and e^{−L} is strictly decreasing in T. But U and V have different laws near 0:
P(|U| ≤ ε) ≤ Cε, while P(|V| ≤ ε) ≥ c ε log(1/ε).

The full proof is in [`NOTE.md`](NOTE.md). Remark 1 there also rules out the increasing concave order, one of the
"smaller classes" the asker mentions; that remark is proved on paper only.

## 2. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.36.0) and Mathlib (commit
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) are pinned by `lean-toolchain`, `lakefile.toml` and
`lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds MO505921.lean and Check.lean
```

The build prints `#print axioms` for every main theorem. Each must report only
`[propext, Classical.choice, Quot.sound]`; `BUILD-LOG.txt` is a record of a clean build. Neither file contains
`sorry`, `admit`, `axiom` or `native_decide`.

Numerics (optional; Python 3 with `mpmath` and `numpy`): `python3 code/verify.py` reproduces `code/verify.out` (about
30 seconds; fixed random seed). `python3 code/scan.py gY gZ [gX ...]` prints F_U − F_V on a grid that includes
both tails.

## 3. The Lean statements

- **`MO505921.lean`** contains the proof (542 lines). Its main theorem uses Mathlib's probability vocabulary.
  ```lean
  theorem mo505921 {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
      {gX gY gZ : ℝ≥0} (hgX : gX ≠ 0) (hgY : gY ≠ 0) (hgZ : gZ ≠ 0) {X Y Z : Ω → ℝ}
      (hX : HasLaw X (gaussianReal gX gX) P) (hY : HasLaw Y (gaussianReal gY gY) P)
      (hZ : HasLaw Z (gaussianReal gZ gZ) P) (hYZ : IndepFun Y Z P) :
      (¬ ∀ t, cdf (P.map fun ω => tanh (Y ω) * tanh (Z ω)) t ≤ cdf (P.map fun ω => tanh (X ω)) t) ∧
        (¬ ∀ t, cdf (P.map fun ω => tanh (X ω)) t ≤
          cdf (P.map fun ω => tanh (Y ω) * tanh (Z ω)) t)
  ```
  - `gaussianReal m v` is the Gaussian with mean m and variance v. So `gaussianReal gX gX` is mean = variance = gX.
  - `cdf (P.map T) t` is P(T ≤ t).
  - The first conjunct says that V ⪰_st U fails: F_V(t) ≤ F_U(t) does not hold for every t. The second says that
    U ⪰_st V fails.
  - Only the independence of Y and Z is assumed, which is weaker than the question's hypothesis.
    `mo505921_iIndep` restates the theorem with the three variables jointly independent (`iIndepFun ![X, Y, Z] P`).
  - `no_gX` is the law-level form: given gY, gZ > 0, no gX > 0 satisfies F_U ≥ F_V.
  - Mathlib has no definition of stochastic order, so the order is stated as a pointwise comparison of CDFs, which is
    the question's own definition.
- **`Check.lean`** is an independent restatement from the MathOverflow text. Its definitions and theorem statements
  avoid the vocabulary of `MO505921.lean` (no `HasLaw`, `gaussianReal` or `cdf`); its proofs translate into that
  vocabulary and apply `mo505921`.
  - `IsGaussMV P W g`: W is measurable and P(W ∈ s) = ∫_s (2πg)^{−1/2} exp(−(x − g)²/(2g)) dx for every Borel s.
  - `Indep3`: P(X ∈ A, Y ∈ B, Z ∈ C) = P(X ∈ A) P(Y ∈ B) P(Z ∈ C).
  - `F P T t := (P {ω | T ω ≤ t}).toReal`.
  - `Dominates P A B` means F_B(t) ≥ F_A(t) for every t ∈ (−1, 1). This is the question's own range of t; the lemma
    `all_of_Ioo` bridges it to the all-t comparison in `MO505921.lean` (both variables take values in (−1, 1)).

  It proves two theorems from `mo505921`:
  - `answer`: for g's > 0 and such X, Y, Z, `¬ Dominates P V U ∧ ¬ Dominates P U V`.
  - `question_answer_no`: given gY, gZ > 0, there is no gX > 0 such that every realization has V ⪰_st U.
  - `question_answer_no'`: given gY, gZ > 0, there is no gX > 0 such that some realization has V ⪰_st U.
  - A realization exists: the file builds one, the product of the three Gaussian laws on ℝ³, with `Indep3` proved
    for it (`realization_spec`). This matters twice. It shows that the hypotheses of `answer` can be met, so
    `answer` is not vacuous. And `question_answer_no` needs it: if no realization existed, "every realization has
    V ⪰_st U" would be vacuously true and `question_answer_no` would be false.

## 4. What is standard and what is new

The tools are standard (details are in `NOTE.md`, *Credits*; the numbers below follow the authors' 2007 draft of
Richardson–Urbanke and may differ in the print edition):
- the consistency (symmetry) condition and E e^{−L} = 1: Richardson and Urbanke, *Modern Coding Theory* (2008),
  Def. 4.11, (4.13)–(4.14);
- the consistency of N(g, g): their Example 4.25;
- the preservation of consistency at check nodes: their Thm 4.30;
- the rigidity step, which follows in two lines from E e^{−L} = 1 and a textbook fact on the usual stochastic order
  (Shaked and Shanthikumar, *Stochastic Orders*, 2007, §1.A). We did not find it stated, but it is folklore-level;
- the small-ball separation, which is elementary (the area of {yz ≤ ε} in the unit square is ε(1 + log(1/ε))).

As far as we have searched, what is new is the **complete negative answer** to the question, for every
g_X, g_Y, g_Z > 0 and in both directions, together with the extension to the increasing concave order (NOTE.md,
Remark 1). We do not claim a new technique.

## 5. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics, with credits |
| `MO505921.lean` | the Lean proof |
| `Check.lean` | the restatement from the MathOverflow text, and the axiom report |
| `BUILD-LOG.txt` | a clean build on the pinned toolchain |
| `code/verify.py`, `code/verify.out`, `code/scan.py` | the numerical cross-checks (not needed for the proof) |
| `REVIEW-RESPONSES.md`, `reviews/` | the pre-publication referee reviews and our responses |

## 6. Authorship, AI disclosure, license

- Ming-Chih Kao (Stanford University, GitHub @koolkao).
- The proof, the Lean code and this text were written by Claude Code agents (Anthropic) directed by the owner.
  They were checked by independent automated referee reviews (Astra 6.2 and Gemini 4 Neon) before publication.
- The owner reviewed the work and is responsible for it.
- Code and text: Apache License 2.0 (`LICENSE`). The question quoted in `NOTE.md` and in the header of `Check.lean`
  is by tituf on MathOverflow, licensed CC BY-SA 4.0.
