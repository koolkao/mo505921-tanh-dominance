# gemini (415 s)

### Scope and What Cannot Be Certified by Inspection

Because no tools or commands were run, I am reviewing purely from the attached files and **cannot certify**:
- that `lake build` actually succeeds on Lean v4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, or that the Mathlib lemma names/types used in `MO505921.lean` and `Check.lean` (e.g., `Measure.ext_of_Ici`, `lintegral_eq_lintegral_meas_le`, `hasLaw_fun_mul`, `ofReal_cdf`, `cdf_eq_real`, `gaussianReal_of_var_ne_zero`, `gaussianReal_apply`, `hasSum_log_sub_log_of_abs_lt_one`) compile as written;
- that the kernel reports only `[propext, Classical.choice, Quot.sound]` (I rely on `BUILD-LOG.txt`, which has an unresolved warning discrepancy flagged in Finding 1 below);
- the contents or consistency of unattached repository files referenced by `README.md` (`lean-toolchain`, `lake-manifest.json`, `LICENSE`, `code/verify.py`, `code/verify.out`, `code/scan.py`, `REVIEW-RESPONSES.md`, `reviews/`);
- the exact theorem/equation numbers in the 2008 Cambridge University Press print edition of Richardson & Urbanke versus the 2007 draft cited in `NOTE.md`.

---

### Summary Assessment of the Five Review Criteria

1. **Statement faithfulness.** Overall **faithful and sound**.
   - *Mean = variance Gaussians:* `gaussianReal g g` in Mathlib is $N(\text{mean}=g, \text{var}=g)$ (confirmed internally by `gaussianPDFReal_neg` and `Check.lean`'s `density_eq` matching `density g x = (√(2 * π * g))⁻¹ * rexp (-(x - g)^2 / (2 * g))`). All theorems strictly require $g > 0$ (`g ≠ 0` on `ℝ≥0` in `MO505921.lean`; `0 < g` on `ℝ` in `Check.lean`), avoiding `g ≤ 0` junk values and making `g.toNNReal` lossless.
   - *Independence:* Weakening mutual independence of $(X,Y,Z)$ to `IndepFun Y Z P` in `MO505921.mo505921` is strictly stronger (and therefore legitimate) for a negative result. `mo505921_iIndep` uses Mathlib's `iIndepFun ![X, Y, Z] P`. `Check.lean`'s `Indep3` is faithful to mutual independence on a probability space (taking $A=\mathbb{R}$, $B=\mathbb{R}$, or $C=\mathbb{R}$ recovers all pairwise factorizations).
   - *Stochastic dominance direction and both directions:* The MO question defines $V \succeq_{\mathrm{st}} U$ as $F_U(t) \ge F_V(t)$, i.e., $F_V(t) \le F_U(t)$. `not_stochastic_order`, `mo505921`, `mo505921_iIndep`, `no_gX`, and `Check.lean`'s `Dominates` / `answer` / `question_answer_no` all get the inequality direction right. Both directions are negated in `mo505921`, `mo505921_iIndep`, and `Check.lean`'s `answer`.
   - *Range of $t$:* `MO505921.lean` negates `∀ t : ℝ, ...`, which is syntactically slightly weaker than negating `∀ t ∈ (-1, 1), ...`; `Check.lean` closes this gap explicitly via `all_of_Ioo`, proving the exact `(-1, 1)` statement.
   - *Quantifier structure and non-vacuity:* `question_answer_no` is neither vacuous nor trivially true/false, because `realization_spec` constructs a genuine realization on $\mathbb{R}^3$ for every $g_X, g_Y, g_Z > 0$. However, `README.md` misstates the vacuity logic (Finding 4), and `question_answer_no`'s inner `∀ Ω ...` is slightly weaker in isolation than `¬ ∃ gX > 0, ∃ Ω ..., spec ∧ Dominates` (Finding 6).
   - *Junk values:* `F P T t := (P {ω | T ω ≤ t}).toReal` is safe under `[IsProbabilityMeasure P]` since $P(S) \le 1 < \infty$. `IsGaussMV` enforces `Measurable W`, so `F_eq_cdf` and `P.map` never encounter non-measurable pushforward junk; in `MO505921.lean`, `HasLaw` ensures `AEMeasurable` and `P.map` equals the probability measures `lawU`/`lawV`, so `cdf` is applied only to probability measures.

2. **Soundness hygiene.** No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `partial`, `implemented_by`, or definitional tricks appear in `MO505921.lean` or `Check.lean`. The proof of `Real.tanh`'s defining identity (`rexp (-2 * x) * (1 + tanh x) = 1 - tanh x`) internally certifies that `Real.tanh` is the true hyperbolic tangent. The only hygiene issue is the unexplained `⚠` warning status on `MO505921` in `BUILD-LOG.txt` alongside unused `set ... with` bindings (Finding 1).

3. **Mathematics in `NOTE.md`.** The core proof strategy (consistency + rigidity + small-ball separation) and Remark 1 (including the Fubini integrability bound $\int_{-1}^1 w|D| \le 2 < \infty$ and the increasing-convex counterexample) are mathematically sound. There are two real local errors in the prose proofs of Lemma 1 and Lemma 4's second proof (Findings 2 and 3) and a minor missing hypothesis $p \in (0,1)$ in Remark 1 (Finding 8).

4. **Novelty wording and credits.** Overall fair and restrained, especially on Steps 1–2 and Shaked–Shanthikumar. Two issues need tightening: claiming "the small-ball separation" itself as new slightly overstates an elementary/classical fact about products of smooth densities near 0 (Finding 5), and the 2007 draft vs. 2008 print edition numbering caveat from `NOTE.md` is silently dropped in `README.md` and `.zenodo.json` (Finding 7).

5. **README / metadata vs. code.** Theorem signatures, names, line counts (`542` / `184`), toolchain pins, and AI disclosures align cleanly, aside from the `question_answer_no` explanation (Finding 4), the `BUILD-LOG.txt` warning anomaly (Finding 1), and minor metadata nits (Findings 9–11).

---

### Numbered Findings

#### BLOCKERS
*(None.)*

#### SHOULD FIX

1. **`[SHOULD FIX]` Unexplained build warning icon `⚠` for `MO505921` in `BUILD-LOG.txt` (with no warning text shown) and unused `with` bindings in `MO505921.lean`.**
   - *Where:* `BUILD-LOG.txt` line 3 (`⚠ [18250/18255] Built MO505921 (6.8s)` vs. line 7 `ℹ [18253/18255] Built Check (4.9s)`); `MO505921.lean` in `lawU_ne_lawV` (`set M := (√(2 * π * gX))⁻¹ with hM` and `set c := cLow gY gY * cLow gZ gZ with hc_def`, where `hM` and `hc_def` are unused).
   - *Problem:* Lake prints `⚠` when a module emits warnings and `ℹ` when it emits only `info:` messages (as seen on `Check`, which also runs `#print axioms`). Yet `BUILD-LOG.txt` shows only three `info:` lines under `MO505921` and zero `warning:` lines, while `README.md` (§2) presents `BUILD-LOG.txt` as "a record of a clean build." This makes `BUILD-LOG.txt` look either truncated/edited or recorded from a build with warnings.
   - *Fix:* Remove the unused `with hM` and `with hc_def` (and resolve any other warning Lean emitted on `MO505921.lean`), re-run `lake build` verbatim so both `MO505921` and `Check` build with `ℹ` (no `⚠`), and replace `BUILD-LOG.txt` with the unedited output.

2. **`[SHOULD FIX]` False superlevel-set claim in `NOTE.md`'s Second Proof of Lemma 4 (and mismatch with the Lean proof).**
   - *Where:* `NOTE.md`, Section 2, Lemma 4, *Second proof (the one used in Lean; no coupling)*:
     > "Fix $a \in (-1, 1)$ and apply Lemma 1 to $\varphi(t) = \mathbf{1}\{t < -a\}$. Since $\varphi(-T) = \mathbf{1}\{T > a\}$, $P(T > a) = E\psi_a(T)$, $\psi_a(t) := \mathbf{1}\{t < -a\} \cdot r(t)$. $\psi_a \ge 0$ is nonincreasing, and its superlevel sets $\{\psi_a \ge s\}$ ($s > 0$) are down-sets of the form $(-1, c]$."
   - *Problem:* For $0 < s \le r(-a)$, we have $\psi_a(t) = r(t) > r(-a) \ge s$ for all $t \in (-1, -a)$, while $\psi_a(-a) = 0 < s$. Hence $\{\psi_a \ge s\} = (-1, -a)$, which is **open** at $-a$, not of the form $(-1, c]$. Moreover, this is *not* what `MO505921.lean` does: Lean (`Ici_eq_lintegral`, `superlevel`, `eq_of_consistent_of_cdf_le`) takes the **closed** indicator $\mathbf{1}\{x \le -a\}$ (giving $P(X \ge a)$), so that its superlevel sets really are closed `Iic (min (-a) (-(log t) / 2))`, and uses left-limits (`Iio_le_of_Iic_le`) for the other inequality $P(T_1 \ge a) \le P(T_2 \ge a)$.
   - *Fix:* Change the second proof in `NOTE.md` to use $\varphi(t) = \mathbf{1}\{t \le -a\}$ (yielding $P(T \ge a) = E[\mathbf{1}\{T \le -a\} r(T)]$, closed superlevel sets $(-1, \min(-a, r^{-1}(s))]$, and $P(T_1 \ge a) \le P(T_2 \ge a)$ from $P(T_1 < a) \ge P(T_2 < a)$ via left-limits of $F$). That both fixes the error and makes "the one used in Lean" accurate.

3. **`[SHOULD FIX]` Integrability gap in `NOTE.md`'s proof of Lemma 1 before $E[r(T)] = 1$ is established.**
   - *Where:* `NOTE.md`, Section 1, Lemma 1 proof:
     > "For bounded $\varphi$, take expectations (tower property). For general $\varphi \ge 0$, apply this to $\min(\varphi, n)$ and let $n \to \infty$ on both sides by monotone convergence."
   - *Problem:* Even when $\varphi \ge 0$ is bounded (e.g., $\varphi \equiv 1$, which is used right after Lemma 1 to deduce $E[r(T)] = 1$), the right-hand integrand $\varphi(T) r(T)$ is **unbounded** as $T \to -1^+$ and is not yet known to be in $L^1$. Standard $L^1$ conditional expectation/tower property therefore does not justify taking expectations of $E[\varphi(T) r(T) \mid A]$ for general bounded $\varphi$ before Lemma 1 is proved.
   - *Fix:* Either truncate on both value and support—$\varphi_n(t) := \min(\varphi(t), n)\,\mathbf{1}\{|t| \le 1 - 1/n\}$, for which both $\varphi_n(-T)$ and $\varphi_n(T)r(T)$ are bounded (since $r(t) \le 2n$ on $|t| \le 1 - 1/n$), and then pass to $n \to \infty$ by monotone convergence—or explicitly invoke conditional expectation for nonnegative measurable random variables directly without the redundant bounded-$\varphi$ step.

4. **`[SHOULD FIX]` Inverted vacuity explanation for `question_answer_no` in `README.md` (and slightly blurred wording in `Check.lean`).**
   - *Where:* `README.md` §3 (`question_answer_no` bullet):
     > "`question_answer_no`: given gY, gZ > 0, there is no gX > 0 such that every realization has V ⪰_st U. Without a realization this would be trivially true, so the file builds one..."
     Also `Check.lean` lines 123–124:
     > "To make the negative answer non-vacuous we also exhibit a realization (the product space), so that 'for every realization, dominance holds' is not trivially true."
   - *Problem:* In `README.md`, "this" reads as referring to `question_answer_no`, which has the form $\neg \exists g_X > 0, (\forall \text{ realization}, V \succeq_{\mathrm{st}} U)$. If no realization existed, the *inner* universal $(\forall \text{ realization}, V \succeq_{\mathrm{st}} U)$ would be vacuously true, which would make `question_answer_no` **false** (unprovable), *not* trivially true. By contrast, `answer` ($\forall \text{ realization}, \neg(V \succeq_{\mathrm{st}} U)$) is the theorem that would be vacuously true without a realization.
   - *Fix:* Clarify in `README.md` (and tighten `Check.lean` lines 123–124) that exhibiting a realization (`realization_spec`) simultaneously (a) witnesses that `answer`'s hypotheses are satisfiable (non-vacuous), and (b) is required to refute the inner `∀ realization, Dominates ...` in `question_answer_no` (which would otherwise be vacuously true, making `question_answer_no` unprovable).

5. **`[SHOULD FIX]` Mild overclaiming of novelty on Lemma 5 (small-ball separation).**
   - *Where:* `README.md` §4 ("As far as we have searched, what is new is the small-ball separation and the resulting **complete negative answer** to the question..."); `NOTE.md` *Credits* ("**New.** Lemma 5 (the small-ball separation), Remark 1 and the complete answer...").
   - *Problem:* The fact that a product of two independent smooth random variables with positive density at $0$ has $P(|YZ| \le \varepsilon) = \Theta(\varepsilon \log(1/\varepsilon))$ (logarithmic density blow-up at $0$, as in the classical normal-product $K_0$ law) whereas a smooth single variable has $P(|U| \le \varepsilon) = O(\varepsilon)$ is standard/elementary probability, and the non-Gaussianity of BIAWGN check-node outputs is well known in coding theory. Calling "the small-ball separation" itself new risks pushback from probabilists and coding theorists.
   - *Fix:* Phrase Lemma 5 as an elementary separation argument (separating the two laws via the classical $\varepsilon \log(1/\varepsilon)$ vs. $O(\varepsilon)$ small-ball scaling at $0$), and restrict the novelty claim to combining these ingredients to give the **complete negative answer to MO 505921** (and Remark 1 on the increasing concave order, as far as searched).

---

#### NITS

6. **`[NIT]` Stronger existential phrasing of `question_answer_no` is available (and worth noting).**
   - *Where:* `Check.lean` lines 169–177 (`question_answer_no`).
   - *Detail:* `question_answer_no` proves `¬ ∃ gX > 0, ∀ Ω ..., spec → Dominates P V U` ("no $g_X > 0$ gives dominance in *every* realization"), whereas `answer` already gives the stronger `¬ ∃ gX > 0, ∃ Ω ..., spec ∧ Dominates P V U` ("no $g_X > 0$ gives dominance in *any* realization")—and together with `realization_spec` both are equivalent and non-vacuous. This is already sound as written, since `answer` is right above it, but either strengthening `question_answer_no` (or adding a one-line corollary `¬ ∃ gX > 0, ∃ Ω ..., ...`) would remove even a superficial reader's question about whether dominance could hold on some other probability space.

7. **`[NIT]` Richardson–Urbanke 2007 draft vs. 2008 print numbering caveat omitted in `README.md` and `.zenodo.json`.**
   - *Where:* `README.md` §4; `.zenodo.json` (`description`); cf. `NOTE.md` *Credits*.
   - *Detail:* `NOTE.md` properly warns that Def. 4.11, (4.13)–(4.14), Ex. 4.25, Thm 4.30 (and Def. 4.71, Thms 4.76, 4.78) are from the 2007 online draft and may differ in the 2008 CUP print edition. `README.md` and `.zenodo.json` cite those exact numbers alongside the 2008 year / CUP DOI without the caveat. Add `(2007 draft numbering; see NOTE.md)` in `README.md` (and optionally drop specific theorem numbers from `.zenodo.json` or note "Ch. 4"). Optionally, also cite Richardson & Urbanke (2001), *IEEE Trans. Inform. Theory* 47(2):599–618, as the primary source introducing LLR symmetry in density evolution.

8. **`[NIT]` Missing domain restriction $p \in (0, 1)$ in `NOTE.md` Remark 1 counterexample.**
   - *Where:* `NOTE.md`, *Remarks*, Remark 1, final paragraph:
     > "For example, $T_1 \equiv 0$ and $T_2 = \pm p$ with $P(T_2 = p) = (1+p)/2$ are both consistent..."
   - *Detail:* State $p \in (0, 1)$ explicitly (for $p = 0$ the laws are not distinct; for $p \ge 1$, $T_2 \notin (-1, 1)$). Also optionally cite Shaked & Shanthikumar (2007) §4.A for the integral characterization of the increasing concave order.

9. **`[NIT]` `MO505921.lean` statements quantify over `t : ℝ` rather than `t ∈ (-1, 1)`.**
   - *Where:* `MO505921.lean` (`not_stochastic_order`, `mo505921`, `mo505921_iIndep`, `no_gX`).
   - *Detail:* Negating `∀ t : ℝ, ...` is formally slightly weaker than negating `∀ t ∈ (-1, 1), ...`, though mathematically equivalent and explicitly bridged in `Check.lean` (`all_of_Ioo`, `answer`, `question_answer_no`). No code change is required since `README.md` §3 already notes that `Check.lean` uses the question's `(-1, 1)` range; optionally mention in `README.md` §3 that `all_of_Ioo` bridges the two.

10. **`[NIT]` `grep` regex in `BUILD-LOG.txt` anchors `^axiom` to column 0.**
    - *Where:* `BUILD-LOG.txt` line 15: `grep -nE "sorry|admit|^axiom|native_decide|implemented_by|extern" *.lean`.
    - *Detail:* `^axiom` would miss indented or modifier-prefixed declarations (e.g., `private axiom`). By inspection neither Lean file contains `axiom`, but changing `^axiom` to `\baxiom\b` (or `axiom\b`) makes the self-check script cleaner.

11. **`[NIT]` Minor metadata polish in `CITATION.cff` and `NOTE.md`.**
    - *Where:* `CITATION.cff` line 12 (`url: "https://mathoverflow.net/questions/505921"`); `NOTE.md` (*Lean 4 formalization*).
    - *Detail:* In CFF 1.2.0, `url` normally points to the software/project URL, while the MathOverflow thread belongs in `references` (just as `.zenodo.json` uses `related_identifiers` with `isSupplementTo`). In `NOTE.md`, mentioning `Check.lean` alongside `MO505921.lean` and echoing the brief AI-assistance disclosure from `README.md` makes `NOTE.md` self-contained if read standalone. Also verify before tagging/uploading that all files listed in `README.md` §5 (`REVIEW-RESPONSES.md`, `reviews/`, `code/verify.py`, `code/verify.out`, `code/scan.py`, `LICENSE`) are actually present in the release tree.

---

### Overall Verdict

**PUBLISH AFTER FIXES**

The mathematical argument is clean and valid, the Lean 4 formalization and independent `Check.lean` restatement are faithful to MathOverflow 505921 and free of soundness holes, and the framing is appropriately modest. Resolve Findings 1–5 (especially regenerating a warning-free verbatim `BUILD-LOG.txt` with `ℹ` instead of `⚠`, fixing the two local proof slips in `NOTE.md` Lemmas 1 and 4, correcting the vacuity sentence in `README.md`, and toning down the novelty claim on Lemma 5) before pushing to GitHub/Zenodo.

