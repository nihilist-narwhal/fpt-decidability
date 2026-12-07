import CFSpine.NewtonHensel
import Mathlib.Algebra.MvPolynomial.PDeriv

/-!
# CF spine, Part II §3: Lemma S1+ (slicing at `w_{min J}`)

This file verifies Theorem S1+ of the Cartier–Frobenius spine (`CF_SPINE_R4_DIM4.md`,
Part II §3), over a Henselian valuation ring `𝒪 = ValRing v` of **arbitrary rank**
(the value group is any `LinearOrderedCommGroupWithZero`).

Notation (multiplicative valuation, so additive `w(x) > w(y)` is `v x < v y`):
* `F ∈ 𝒪[x_i : i ∈ σ]`, a point `P : σ → 𝒪`;
* `μ := v(∂_{k*}F(P))`, where `k*` minimises `w(∂_k F(P))` over **all** `k`
  (multiplicatively: `v(∂_k F(P)) ≤ μ` for all `k`);
* hypothesis `w(F(P)) > 2μ`, i.e. `v(F(P)) < μ²`;
* `j ≠ k*` and `b ∈ 𝒪` with `w(a_j - b) > μ`; `P₁ := P[x_j := b]`.

Conclusions verified (theorem `s1plus`):
1. there is a unique `a'` with `w(a' - a_{k*}) > μ` such that `P' := P₁[x_{k*} := a']` is a
   root of `F`;
2. `w(∂_{k*}F(P')) = μ`, so in particular `∂_{k*}F(P') ≠ 0` and `P'` is a smooth point of the
   slice `{F|_{x_j = b} = 0}` (the slice's `k*`-partial at `P'` *is* `∂_{k*}F(P')`, since
   `j ≠ k*`);
3. the displacement law `w(a' - a_{k*}) = w(F(P₁)) - μ`;
4. `w(F(P₁)) ≥ min(w(F(P)), μ + w(a_j - b))`; in particular, when `F(P) = 0`,
   `w(a' - a_{k*}) ≥ w(a_j - b)`.

**Correction to the spine.** The spine states `w(a' - a_{k*}) ≥ w(a_j - b)` unconditionally.
That is false when `F(P) ≠ 0`: take `F = x₀ - x₁`, `P = (s, 0)`, `b = 0`; then `μ = 0`,
`w(F(P)) = 1 > 0`, `w(a_1 - b) = ∞`, but `a' = 0` and `w(a' - a_0) = 1`. The correct bound is
item 4. In the spine's application (Prop. H) `F(P) = 0`, where item 4 gives the stated bound.

The `K₁`-rationality of `b` (so that the slice is defined over `K₁`) plays no role in the
analytic statement and is not modelled here. No `sorry` and no custom axioms
(`#print axioms s1plus` shows only `propext`, `Classical.choice`, `Quot.sound`).
-/

namespace CFSpine

open Polynomial CFSpine.ValuedFields

universe u w

/-! ### Restriction of a multivariate polynomial to a coordinate line -/

section Line

variable {R : Type u} [CommRing R] {σ : Type*} [DecidableEq σ]

/-- The restriction of `F` to the line through `P` in direction `x_j`, as a polynomial in `x_j`. -/
noncomputable def line (F : MvPolynomial σ R) (P : σ → R) (j : σ) : R[X] :=
  MvPolynomial.aeval (Function.update (fun i => C (P i)) j X) F

theorem eval_line (F : MvPolynomial σ R) (P : σ → R) (j : σ) (x : R) :
    (line F P j).eval x = MvPolynomial.eval (Function.update P j x) F := by
  induction F using MvPolynomial.induction_on with
  | C a => simp [line]
  | add p q hp hq => simp [line] at hp hq ⊢; rw [hp, hq]
  | mul_X p n hp =>
    simp only [line, map_mul, MvPolynomial.aeval_X, eval_mul] at hp ⊢
    rw [hp]
    congr 1
    by_cases h : n = j
    · subst h; simp
    · simp [Function.update_of_ne h]

theorem derivative_eval_line (F : MvPolynomial σ R) (P : σ → R) (j : σ) (x : R) :
    (line F P j).derivative.eval x =
      MvPolynomial.eval (Function.update P j x) (MvPolynomial.pderiv j F) := by
  induction F using MvPolynomial.induction_on with
  | C a => simp [line]
  | add p q hp hq => simp [line] at hp hq ⊢; rw [hp, hq]
  | mul_X p n hp =>
    simp only [line, map_mul, MvPolynomial.aeval_X, derivative_mul, eval_add, eval_mul,
      Derivation.leibniz, map_add, MvPolynomial.pderiv_X, smul_eq_mul] at hp ⊢
    rw [hp]
    have h1 := eval_line p P j x
    simp only [line] at h1
    rw [h1]
    by_cases h : n = j
    · subst h; simp; ring
    · simp [Function.update_of_ne h, Ne.symm h]; ring

theorem line_eval_self (F : MvPolynomial σ R) (P : σ → R) (j : σ) :
    (line F P j).eval (P j) = MvPolynomial.eval P F := by
  rw [eval_line, Function.update_eq_self]

end Line

/-! ### Lemma S1+ -/

section S1Plus

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀) {σ : Type*} [DecidableEq σ]

/-- Changing one coordinate by `δ` moves the value of a polynomial by at most `v(δ)`. -/
theorem val_eval_update_sub_le (G : MvPolynomial σ (ValRing v)) (P : σ → ValRing v) (j : σ)
    (b : ValRing v) :
    v (((MvPolynomial.eval (Function.update P j b) G : ValRing v) : K) -
        (MvPolynomial.eval P G : ValRing v)) ≤ v ((b : K) - P j) := by
  rw [← eval_line, ← line_eval_self]
  exact val_eval_sub_le v _ _ _

variable [HenselianLocalRing (ValRing v)]

/-- **Theorem S1+** (spine Part II §3), arbitrary rank. See the module docstring for the
statement in additive notation. -/
theorem s1plus (F : MvPolynomial σ (ValRing v)) (P : σ → ValRing v) (kstar j : σ)
    (hjk : j ≠ kstar) (b : ValRing v)
    -- `k*` minimises `w(∂_k F(P))` over all `k`
    (hmin : ∀ k, v ((MvPolynomial.eval P (MvPolynomial.pderiv k F) : ValRing v) : K) ≤
      v ((MvPolynomial.eval P (MvPolynomial.pderiv kstar F) : ValRing v) : K))
    -- `w(F(P)) > 2μ`
    (hF : v ((MvPolynomial.eval P F : ValRing v) : K) <
      v ((MvPolynomial.eval P (MvPolynomial.pderiv kstar F) : ValRing v) : K) ^ 2)
    -- `w(a_j - b) > μ`
    (hb : v ((P j : K) - b) <
      v ((MvPolynomial.eval P (MvPolynomial.pderiv kstar F) : ValRing v) : K)) :
    let μ := v ((MvPolynomial.eval P (MvPolynomial.pderiv kstar F) : ValRing v) : K)
    let P₁ := Function.update P j b
    ∃! a' : ValRing v,
      MvPolynomial.eval (Function.update P₁ kstar a') F = 0 ∧ v ((a' : K) - P kstar) < μ ∧
      -- (2) the `k*`-partial keeps the value `μ` at `P'`
      v ((MvPolynomial.eval (Function.update P₁ kstar a') (MvPolynomial.pderiv kstar F) :
          ValRing v) : K) = μ ∧
      -- (3) displacement law `w(a' - a_{k*}) = w(F(P₁)) - μ`
      v ((a' : K) - P kstar) * μ = v ((MvPolynomial.eval P₁ F : ValRing v) : K) ∧
      -- (4) `w(F(P₁)) ≥ min(w(F(P)), μ + w(a_j - b))`
      v ((MvPolynomial.eval P₁ F : ValRing v) : K) ≤
        max (v ((MvPolynomial.eval P F : ValRing v) : K)) (v ((P j : K) - b) * μ) := by
  intro μ P₁
  have hμ0 : μ ≠ 0 := by
    intro h0
    apply not_lt_zero (a := v ((MvPolynomial.eval P F : ValRing v) : K))
    calc _ < μ ^ 2 := hF
      _ = 0 := by rw [h0, zero_pow two_ne_zero]
  have hμpos : 0 < μ := zero_lt_iff.mpr hμ0
  set δ : ValRing v := b - P j with hδ
  have hδv : v (δ : K) = v ((P j : K) - b) := by
    rw [hδ]; push_cast; exact Valuation.map_sub_swap v _ _
  -- Step 1: first-order expansion of `F` along `x_j`.
  obtain ⟨r, hr⟩ := binomExpansion (line F P j) (P j) δ
  rw [show P j + δ = b by rw [hδ]; ring, eval_line, line_eval_self,
    derivative_eval_line, Function.update_eq_self] at hr
  -- `hr : F(P₁) = F(P) + ∂_j F(P) δ + r δ²`
  have hbound : v ((MvPolynomial.eval P₁ F : ValRing v) : K) ≤
      max (v ((MvPolynomial.eval P F : ValRing v) : K)) (v ((P j : K) - b) * μ) := by
    have hcast := congrArg (fun z : ValRing v => (z : K)) hr
    push_cast at hcast
    show v ((MvPolynomial.eval (Function.update P j b) F : ValRing v) : K) ≤ _
    rw [hcast]
    refine (Valuation.map_add v _ _).trans (max_le ((Valuation.map_add v _ _).trans
      (max_le (le_max_left _ _) ?_)) ?_)
    · rw [map_mul, hδv, mul_comm]
      exact le_max_of_le_right (mul_le_mul_of_nonneg_left (hmin j) zero_le)
    · rw [map_mul, map_pow, ← hδv]
      refine le_max_of_le_right ?_
      calc v (r : K) * v (δ : K) ^ 2 ≤ v (δ : K) ^ 2 := mul_le_of_le_one_left' (val_le_one v r)
        _ = v (δ : K) * v (δ : K) := sq _
        _ ≤ v (δ : K) * μ := mul_le_mul_of_nonneg_left (hδv ▸ hb.le) zero_le
  have hF₁ : v ((MvPolynomial.eval P₁ F : ValRing v) : K) < μ ^ 2 := by
    refine hbound.trans_lt (max_lt hF ?_)
    rw [sq]; exact mul_lt_mul_of_pos_right hb hμpos
  -- Step 2: the `k*`-partial keeps its value at `P₁`.
  have hpart₁ : v ((MvPolynomial.eval P₁ (MvPolynomial.pderiv kstar F) : ValRing v) : K) = μ := by
    apply val_eq_of_val_sub_lt v
    refine (val_eval_update_sub_le v _ P j b).trans_lt ?_
    rw [Valuation.map_sub_swap]; exact hb
  -- Step 3: one-variable Newton–Hensel along `x_{k*}` at `P₁`.
  set g := line F P₁ kstar with hg
  have hP₁k : P₁ kstar = P kstar := Function.update_of_ne (Ne.symm hjk) _ _
  have hg0 : g.eval (P kstar) = MvPolynomial.eval P₁ F := by
    rw [hg, ← hP₁k, line_eval_self]
  have hg1 : g.derivative.eval (P kstar) = MvPolynomial.eval P₁ (MvPolynomial.pderiv kstar F) := by
    rw [hg, derivative_eval_line, ← hP₁k, Function.update_eq_self]
  have hN1 : v ((g.eval (P kstar) : ValRing v) : K) <
      v ((g.derivative.eval (P kstar) : ValRing v) : K) ^ 2 := by
    rw [hg0, hg1, hpart₁]; exact hF₁
  obtain ⟨z, hz, hzball, hzdisp, hzder⟩ := newton_hensel_one_exists v g (P kstar) hN1
  rw [hg1, hpart₁] at hzball hzdisp hzder
  rw [hg0] at hzdisp
  refine ⟨z, ⟨?_, hzball, ?_, hzdisp, hbound⟩, ?_⟩
  · rw [← eval_line]; exact hz
  · rw [← derivative_eval_line]; exact hzder
  · rintro z' ⟨hz', hz'ball, -⟩
    have hball' : v ((z' : K) - P kstar) < v ((g.derivative.eval (P kstar) : ValRing v) : K) := by
      rw [hg1, hpart₁]; exact hz'ball
    have hzball' : v ((z : K) - P kstar) < v ((g.derivative.eval (P kstar) : ValRing v) : K) := by
      rw [hg1, hpart₁]; exact hzball
    exact newton_hensel_one_unique v g (P kstar) z' z (by rw [hg, eval_line]; exact hz') hz
      hball' hzball'

end S1Plus

end CFSpine
