# tanh Y · tanh Z and tanh X are never stochastically ordered (MathOverflow 505921)

Ming-Chih Kao (Stanford University), 27 November 2026. Written by Claude Code agents (Anthropic) directed by the
author, who reviewed it and is responsible for it.

## The question

MathOverflow 505921, "Stochastic dominance tanh Y tanh Z ⪰ tanh X", asked by tituf
(https://mathoverflow.net/users/58793/tituf) on 14 December 2025 (https://mathoverflow.net/questions/505921;
CC BY-SA 4.0). The question, quoted from the post:

> Let X, Y, Z be independent Gaussian r.v.'s with mean=variance. Let's denote these mean/variance parameters by
> g_X, g_Y, g_Z > 0 respectively. Set U := tanh X, V := tanh Y tanh Z.
> **Question.** Given g_Y, g_Z > 0, is there g_X > 0 (dependent on g_Y, g_Z) such that
> tanh Y tanh Z ⪰_st tanh X? Here ⪰_st denotes stochastic dominance. That is F_U(t) ≥ F_V(t) for every
> t ∈ (−1, 1) (note the reversed inequality) where F_T(t) := P(T ≤ t) denotes the c.d.f. of T.
> [...] I would also be interested in orders defined relative to smaller classes of increasing functions f.

In a comment the asker confirms "mean=variance", and explains that the aim is to replace atanh(tanh Y tanh Z) by a
Gaussian while preserving the order. As of 27 November 2026 the question has no answers.

## Answer

**Theorem.** For all g_X, g_Y, g_Z > 0, neither tanh Y tanh Z ⪰_st tanh X nor tanh X ⪰_st tanh Y tanh Z. In other
words, F_U − F_V takes both signs on (−1, 1). So the answer to the question is **no**, for every g_Y, g_Z > 0.

Only the independence of Y and Z is used. The law of X does not need to be independent of (Y, Z), since the order
compares only the two marginal laws.

The proof has three steps:
1. Both laws are *consistent*: they satisfy the symmetry condition of log-likelihood-ratio densities in
   belief propagation.
2. Two consistent laws that are ordered in the usual stochastic order are equal.
3. The laws of U and V differ near 0.

Steps 1 and 2 are standard or follow in two lines from standard facts, and Step 3 is elementary (see *Credits*
below). The resulting answer to the question is, as far as we have searched, new. The contribution is the complete negative answer, not
a new technique.

## 1. Consistent laws

Let T be a random variable with values in (−1, 1). Put A := |T| and S := sgn T, where S = +1 for T ≥ 0 and S = −1 for
T < 0. Then S is a Borel function of T, and T = S·A. Call T *consistent* if

  P(S = −1 | A) · 1{A > 0} = ((1 − A)/2) · 1{A > 0}  almost surely.

Write r(t) := (1 − t)/(1 + t) > 0 for t ∈ (−1, 1). In terms of the log-likelihood ratio L := 2 atanh T, we have
r(T) = e^{−L}, and consistency is the usual symmetry condition E f(−L) = E[e^{−L} f(L)].

**Lemma 1 (reflection identity).** If T is consistent, then for every measurable φ : (−1, 1) → [0, ∞]

  E φ(−T) = E[φ(T) r(T)].

*Proof.* Condition on A. On {A = a > 0},
- E[φ(−T) | A = a] = φ(−a)(1 + a)/2 + φ(a)(1 − a)/2, and
- E[φ(T) r(T) | A = a] = φ(a) r(a)(1 + a)/2 + φ(−a) r(−a)(1 − a)/2 = φ(a)(1 − a)/2 + φ(−a)(1 + a)/2,

because r(a)(1 + a) = 1 − a and r(−a)(1 − a) = 1 + a. On {A = 0} both sides equal φ(0), since r(0) = 1. Since r is
unbounded near −1, first take φ_n(t) := min(φ(t), n) · 1{|t| ≤ 1 − 1/n}. Then φ_n(−T) and φ_n(T) r(T) are bounded
(r ≤ 2n on |t| ≤ 1 − 1/n), the conditional computation above applies to φ_n, and taking expectations (tower
property) gives E φ_n(−T) = E[φ_n(T) r(T)]. Let n → ∞ on both sides by monotone convergence. ∎

With φ ≡ 1, Lemma 1 gives **E r(T) = 1** (that is, E e^{−L} = 1) for every consistent T.

**Lemma 2 (Gaussians with mean = variance).** If X ~ N(g, g) with g > 0, then tanh X is consistent.

*Proof.* X has density f(x) = (2πg)^{−1/2} exp(−(x − g)²/(2g)), and f(−x)/f(x) = exp(−[(x + g)² − (x − g)²]/(2g))
= e^{−2x}. So, given |X| = x > 0,

  P(X < 0 | |X| = x) = f(−x)/(f(x) + f(−x)) = e^{−2x}/(1 + e^{−2x}) = (1 − tanh x)/2.

Since tanh is odd and strictly increasing, |tanh X| = tanh |X| and sgn(tanh X) = sgn X. Hence the conditional sign
law given |tanh X| = tanh x is the one required. ∎

**Lemma 3 (products).** If T₁ and T₂ are independent and consistent, then T₁T₂ is consistent.

*Proof.* Write Tᵢ = SᵢAᵢ. The pairs (S₁, A₁) and (S₂, A₂) are independent. So, given (A₁, A₂) = (a₁, a₂) with
a₁a₂ > 0, the signs S₁ and S₂ are independent with P(Sᵢ = −1) = (1 − aᵢ)/2. Hence on {A₁A₂ > 0},

  P(S₁S₂ = −1 | A₁, A₂) = (1 − a₁)(1 + a₂)/4 + (1 + a₁)(1 − a₂)/4 = (1 − a₁a₂)/2,

and on this event sgn(T₁T₂) = S₁S₂. Since {A₁A₂ > 0} ∈ σ(A₁A₂) ⊆ σ(A₁, A₂), the tower property gives
P(sgn(T₁T₂) = −1 | A₁A₂) · 1{A₁A₂ > 0} = ((1 − A₁A₂)/2) · 1{A₁A₂ > 0} almost surely. ∎

*Integral form (the one used in Lean).* T is consistent if and only if the measure (1 − t) P_T(dt) is invariant
under t ↦ −t. (Put φ(t) = k(t)(1 + t) in Lemma 1.) For products, use

  1 − t₁t₂ = (1 − t₁)(1 + t₂)/2 + (1 + t₁)(1 − t₂)/2,

and flip t₁ in the first term and t₂ in the second (Tonelli).

By Lemmas 2 and 3, **U = tanh X and V = tanh Y tanh Z are both consistent.** In LLR terms, V is the check-node
combination of the two consistent Gaussian messages 2Y and 2Z.

## 2. Rigidity of the stochastic order

**Lemma 4.** Let T₁, T₂ be consistent with F_{T₁}(t) ≥ F_{T₂}(t) for all t (that is, T₁ ≤_st T₂). Then T₁ and T₂
have the same law.

*Proof.* By the quantile coupling there are T₁* ≤ T₂* almost surely with the laws of T₁ and T₂. Since r is strictly
decreasing, r(T₁*) − r(T₂*) ≥ 0. By Lemma 1, E r(T₁*) = E r(T₂*) = 1 < ∞, so r(T₁*) = r(T₂*) almost surely, and
hence T₁* = T₂* almost surely. ∎

*Second proof (the one used in Lean; no coupling).* Fix a ∈ (−1, 1) and apply Lemma 1 to φ(t) = 1{t ≤ −a}. Since
φ(−T) = 1{T ≥ a},

  P(T ≥ a) = E ψ_a(T),  ψ_a(t) := 1{t ≤ −a} · r(t).

ψ_a ≥ 0 is nonincreasing, and for s > 0 its superlevel set {ψ_a ≥ s} is the closed down-set
(−1, min(−a, r⁻¹(s))], where r⁻¹(s) = (1 − s)/(1 + s). By the layer-cake formula and
F_{T₁} ≥ F_{T₂} on these closed down-sets, E ψ_a(T₁) ≥ E ψ_a(T₂). On the other hand, the hypothesis also orders the
open lower tails, P(T₁ < a) ≥ P(T₂ < a) (take left limits of the CDFs), so P(T₁ ≥ a) ≤ P(T₂ ≥ a). Therefore

  P(T₁ ≥ a) ≤ P(T₂ ≥ a) = E ψ_a(T₂) ≤ E ψ_a(T₁) = P(T₁ ≥ a).

So P(T₁ ≥ a) = P(T₂ ≥ a) for every a, and the laws agree. ∎

Applying Lemma 4 with the roles of T₁ and T₂ swapped shows that T₁ ⪰_st T₂ also forces equality.

## 3. U and V have different laws

**Lemma 5 (small balls).** For 0 < ε ≤ 1/2,

  P(|U| ≤ ε) ≤ 2 atanh(ε)/√(2π g_X) ≤ 3ε/√(2π g_X),
  P(|V| ≤ ε) ≥ 4 c_Y c_Z · ε (1 + log(1/ε)),  where c_W := min_{|w| ≤ 1} f_W(w) > 0.

Hence P(|V| ≤ ε)/P(|U| ≤ ε) → ∞ as ε → 0, so U and V do not have the same law.

*Proof.* |U| ≤ ε if and only if |X| ≤ atanh ε. This is an interval of length 2 atanh ε, on which f_X ≤ (2π g_X)^{−1/2}.
Also atanh ε ≤ ε/(1 − ε²) ≤ 4ε/3 for ε ≤ 1/2.

For V, use |tanh u| ≤ |u|, so {|YZ| ≤ ε} ⊆ {|V| ≤ ε}. Then

  P(|V| ≤ ε) ≥ P(|Y| ≤ 1, |Z| ≤ 1, |Y||Z| ≤ ε) ≥ c_Y c_Z · Leb{(y, z) ∈ [−1, 1]² : |yz| ≤ ε}
       = 4 c_Y c_Z · Leb{(y, z) ∈ [0, 1]² : yz ≤ ε} = 4 c_Y c_Z (ε + ε log(1/ε)). ∎

The constants depend on g_X, g_Y, g_Z, but for each fixed triple the ratio diverges, which is all that is needed.

*Dyadic form (the one used in Lean).* With ε = 2^{−n} and c := c_Y c_Z (Lean uses the explicit lower bound
c_W ≥ (2π g_W)^{−1/2} exp(−(1 + g_W)²/(2g_W)) on [−1, 1]):
- P(|U| ≤ 2^{−n}) ≤ 4 · 2^{−n}/√(2π g_X) for n ≥ 1 (so that 2^{−n} ≤ 1/2), using the cruder atanh ε ≤ 2ε;
- P(|V| ≤ 2^{−n}) ≥ n · c · 2^{−(n+1)}, from the n disjoint rectangles (2^{−(k+1)}, 2^{−k}] × [0, 2^{−(n−k)}],
  k = 0, …, n − 1. On each of them 0 ≤ tanh y · tanh z ≤ yz ≤ 2^{−n}.

Equal laws would give n · c/2 ≤ 4/√(2π g_X) for every n, which is false for large n.

## 4. Conclusion

**Theorem.** For all g_X, g_Y, g_Z > 0, neither tanh Y tanh Z ⪰_st tanh X nor tanh X ⪰_st tanh Y tanh Z.

*Proof.* Either ordering would force U and V to have the same law, by Lemmas 2, 3 and 4. This contradicts
Lemma 5. ∎

## Remarks

**1. Smaller classes of test functions: the increasing concave order.** The asker also asks about orders defined by
smaller classes of increasing f. The same obstruction rules out the increasing concave order: there is no ordering
E u(V) ≥ E u(U) for all increasing concave u : (−1, 1) → ℝ, nor the reverse. This is not formalized in Lean.

*Proof.* For a consistent T, the identity r(t) = ∫_t^1 w(s) ds with w(s) = 2/(1 + s)² and Tonelli give

  1 = E r(T) = ∫_{−1}^{1} w(s) F_T(s) ds.

Now suppose E u(T₂) ≥ E u(T₁) for every increasing concave u, where T₁, T₂ are consistent. Only the bounded test
functions u_x(t) = min(t − x, 0) are used (if "increasing" is meant strictly, use u_x(t) + δt and let δ → 0). Taking
u_x gives E u_x(T) = −∫_{−1}^{x} F_T(s) ds, so H(x) := ∫_{−1}^{x} (F_{T₁} − F_{T₂})(s) ds ≥ 0 for
every x. Write D := F_{T₁} − F_{T₂}; then ∫ w |D| ≤ 2 < ∞. Also w(s) = 1/2 + ∫_s^1 4/(1 + x)³ dx, so Fubini gives

  0 = ∫_{−1}^{1} w(s) D(s) ds = H(1)/2 + ∫_{−1}^{1} (4/(1 + x)³) H(x) dx.

Both terms are nonnegative and H is continuous, so H ≡ 0. Hence D = 0 almost everywhere, so D = 0 everywhere by
right-continuity, and T₁ and T₂ have the same law. Apply this to (T₁, T₂) = (U, V) and (V, U), and use Lemma 5. ∎

Since ⪰_st implies the increasing concave order, this remark contains the theorem. It is the theorem in Lean,
however, that is machine-checked.

We make no claim about other orders. In particular, the argument does not extend to the increasing convex order:
distinct consistent laws can be ordered there. For example, for 0 < p < 1, T₁ ≡ 0 and T₂ = ±p with
P(T₂ = p) = (1 + p)/2 are both consistent, and E g(T₂) ≥ g(E T₂) = g(p²) ≥ g(0) for every increasing convex g. Whether U and V are ordered in the
increasing convex order we have not studied. (Density evolution compares consistent laws by yet another order,
channel degradation: Richardson–Urbanke, Def. 4.71 and Thms 4.76, 4.78. We do not relate it to the orders above.)

**2. The asker's examples.** Examples A and B in the question show crossing CDFs (g_Y = g_Z = 1, g_X = 0.41172 and
g_X = 0.3). This agrees with the theorem. The proof does not say where the two CDFs cross, and we make no claim about
that.

**3. Other laws.** Nothing in Section 2 is specific to Gaussians. Any two distinct consistent laws are incomparable in
the usual stochastic order (and in the increasing concave order, by Remark 1). In particular, no consistent
Gaussian message can be ordered against a check-node output with a different law.

## Lean 4 formalization

`MO505921.lean` (Lean v4.36.0, Mathlib `fc4f59e577`). It has no `sorry`, and `#print axioms` reports only `propext`,
`Classical.choice` and `Quot.sound`. Section 3 of `README.md` explains the statements. The formal route is the one
above, written on the half-LLR line x = atanh t (where r(tanh x) = e^{−2x}):
- `Consistent μ` means ∫⁻ f(−x) dμ = ∫⁻ e^{−2x} f(x) dμ for every measurable f ≥ 0;
- `consistent_gaussianReal` is Lemma 2;
- `prod_identity` and `consistent_checkNode` are Lemma 3 in the integral form, for the law of
  artanh(tanh y · tanh z) under μ₁ ⊗ μ₂;
- `eq_of_consistent_of_cdf_le` is Lemma 4, second proof, via `lintegral_eq_lintegral_meas_le` (layer cake);
- `map_tanh_eq_of_le` and `lawU_eq_lawV_of_le` transport this back through tanh;
- `lawU_Icc_le`, `lawV_Icc_ge` and `lawU_ne_lawV` are Lemma 5 in the dyadic form;
- `mo505921`, `mo505921_iIndep` and `no_gX` are the answer.

`Check.lean` restates the question from the MathOverflow text with explicit Gaussian densities, explicit
independence and explicit CDFs on t ∈ (−1, 1), and derives it from `mo505921` (see `README.md`, Section 3).
Remark 1 is not formalized.

## Numerical checks

These are not needed for the proof. `code/verify.py` computes F_U and F_V by mpmath quadrature (40 digits) on the grid
t = tanh(l/4), l = −120, −117, …, 120. It does this for (g_Y, g_Z) ∈ {(1, 1), (log 2, log 2), (0.3, 2), (4, 4),
(0.05, 0.05)} and 61 values g_X ∈ [10⁻³, 10²], and asserts that each of these 305 cases has a grid point with
F_U(t) < F_V(t). For each pair (g_Y, g_Z) it reports a Monte Carlo estimate (4·10⁶ samples, fixed seed) of
F_U − F_V at that point for the least violated g_X. The z-scores are −24.9, −22.1, −10.0 and −3.9 for the first four
pairs; for (0.05, 0.05) the violation (≈ −2.9·10⁻¹²) is far below Monte Carlo resolution, so only quadrature sees
it. The script also checks the consistency identity P(L > a) = E[e^{−L} 1{L < −a}]
for V and the ε log(1/ε) growth of P(|V| ≤ ε). The script asserts the sign condition for every case; its output
is in `code/verify.out`.

Caveats:
- For g_Y = g_Z = 4 the Monte Carlo estimate of the identity is unreliable (0.956 against 0.901), because the weight
  e^{−L} has heavy variance there.
- The least violated cases are (4, 4) at g_X ≈ 2.6, where min_t (F_U − F_V) ≈ −4.5·10⁻⁵ near t = 1, and
  (0.05, 0.05) at g_X = 10⁻³, where it is −2.9·10⁻¹², resolved by quadrature only.

`code/scan.py gY gZ [gX ...]` prints F_U − F_V on a t-grid that includes both tails; it was used for exploration.

## Credits

The ingredients of Steps 1 and 2 are standard. Theorem and section numbers below are those of the authors' 2007
draft of the book (open copy from the authors' course page); the numbering in the print edition may differ.
- **Consistency.** The consistency (symmetry) condition and Lemma 1 are Richardson and Urbanke, *Modern Coding Theory*
  (Cambridge University Press, 2008; doi:10.1017/CBO9780511791338), Definition 4.11 and its D-domain form,
  (4.13)–(4.14). The identity E e^{−L} = 1 is the case f ≡ 1 of Definition 4.11.
- **Gaussian case.** The symmetry of the Gaussian L-density N(2/σ², 4/σ²) (our Lemma 2, with L = 2X) is their
  Example 4.25. In statistical physics this is the Gaussian on the Nishimori line.
- **Check nodes.** Preservation of symmetry under APP processing, which includes the check-node rule (our Lemma 3),
  is their Theorem 4.30.
- **Rigidity.** Lemma 4 follows in two lines from E r(T) = 1 and the standard fact that X ≤_st Y together with
  E h(X) = E h(Y) finite, for one strictly increasing h, forces X =_st Y (here h = −r, with E h = −1 for both) (Shaked and Shanthikumar, *Stochastic Orders*,
  Springer, 2007, doi:10.1007/978-0-387-34675-5, §1.A). We did not find Lemma 4 stated in the literature we searched.
  It is folklore-level.
- **Small balls.** Lemma 5 is elementary: it rests on the classical fact that a product of two independent variables
  with densities positive near 0 has small-ball mass of order ε log(1/ε) (the area of {yz ≤ ε} in the unit
  square), against O(ε) for a single variable with bounded density. We claim only its use to separate these two laws.
- **New, as far as we searched.** The complete answer to the question for every g_X, g_Y, g_Z > 0 and in both
  directions, and Remark 1 (the increasing concave order), were not found in the sources we searched. The search covered the
  Richardson–Urbanke draft (full-text search), the MathOverflow thread with its comments and revisions, and searches
  on arXiv, Semantic Scholar, OpenAlex and the web for symmetric/consistent LLR densities and stochastic order.
