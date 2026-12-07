import CFSpine.NewtonHenselMulti

/-!
# CF spine, Part II §5: the Hensel step of Exit 2 (Prop. E2, steps 1–3)

Setting. The coordinates of a CF state split as `J ⊕ τ`: the `k` columns `J` of the chosen
`k × k` minor `Δ_J`, and the remaining coordinates `τ` (which contain the slice coordinate `m`
and the coordinates held fixed). Rows `E_1..E_k ∈ 𝒪[y]` (the rows `I` of the minor; hypothesis
(H0) of the spine is what makes these all of `𝐄`, and is not modelled here). The point is
`P = (x, y)`, and `Δ_J(P) = det (∂E_i/∂y_{J_j})(P)`, `μ = w(Δ_J(P))`.

Verified (`exit2_hensel_step`), with `δ = ȳ_m - y_m` and `P₁ = P[y_m := ȳ_m]`:
1. if `E(P) = 0` and (H1) `w(δ) > 2μ`, there is `Q₂ = (b, y[m := ȳ_m])` with `E(Q₂) = 0`;
2. `w(Δ_J(Q₂)) = μ`;
3. `w(b_j - x_j) ≥ w(δ) - μ` for every `j ∈ J`;
4. **(H2) placement:** if `w(δ) - μ > w(x_e)` for a coordinate `e ∈ J`, then `w(b_e) = w(x_e)`
   (so an exceptional coordinate stays nonzero);
5. **unit factors persist:** every `U ∈ 𝒪[y]` with `w(U(P)) = 0` has `w(U(Q₂)) = 0`;
6. `Q₂` is the only root with the same `τ`-part in the ball `w(b - x) > μ`.

The only cited input is the named hypothesis `MultivariateHensel` (Stacks 04GG).
Steps 4–5 of the spine's proof (smoothness of the slice and the bridge B(iii)) need the
algebraic-geometry hypotheses and are not formalized yet.
-/

namespace CFSpine

open MvPolynomial CFSpine.ValuedFields IsLocalRing

universe u w

/-! ### Polynomial facts over an arbitrary index type -/

section Generic

variable {R : Type u} [CommRing R] {σ : Type*}

theorem eval_sub_mem_span' (P : MvPolynomial σ R) (a b : σ → R) :
    eval b P - eval a P ∈ Ideal.span (Set.range fun i => b i - a i) := by
  induction P using MvPolynomial.induction_on with
  | C c => simp
  | add p q hp hq =>
    have := Ideal.add_mem _ hp hq
    simp only [map_add]; convert this using 1; ring
  | mul_X p n hp =>
    simp only [map_mul, eval_X]
    have h1 := Ideal.mul_mem_right (b n) _ hp
    have h2 : eval a p * (b n - a n) ∈ Ideal.span (Set.range fun i => b i - a i) :=
      Ideal.mul_mem_left _ _ (Ideal.subset_span ⟨n, rfl⟩)
    convert Ideal.add_mem _ h1 h2 using 1; ring

variable {k : ℕ} {τ : Type*}

/-- Substitute fixed values `y` for the `τ`-coordinates, leaving a polynomial in the
`J`-coordinates. -/
noncomputable def restrictTo (E : MvPolynomial (Fin k ⊕ τ) R) (y : τ → R) :
    MvPolynomial (Fin k) R :=
  aeval (Sum.elim X fun t => C (y t)) E

theorem eval_restrictTo (E : MvPolynomial (Fin k ⊕ τ) R) (x : Fin k → R) (y : τ → R) :
    eval x (restrictTo E y) = eval (Sum.elim x y) E := by
  induction E using MvPolynomial.induction_on with
  | C c => simp [restrictTo]
  | add p q hp hq => simp only [restrictTo, map_add] at hp hq ⊢; rw [hp, hq]
  | mul_X p s hp =>
    simp only [restrictTo, map_mul, aeval_X] at hp ⊢
    rw [hp]
    rcases s with j | t <;> simp

theorem eval_pderiv_restrictTo (E : MvPolynomial (Fin k ⊕ τ) R) (x : Fin k → R) (y : τ → R)
    (j : Fin k) :
    eval x (pderiv j (restrictTo E y)) = eval (Sum.elim x y) (pderiv (Sum.inl j) E) := by
  induction E using MvPolynomial.induction_on with
  | C c => simp [restrictTo]
  | add p q hp hq => simp only [restrictTo, map_add] at hp hq ⊢; rw [hp, hq]
  | mul_X p s hp =>
    simp only [restrictTo, map_mul, aeval_X, Derivation.leibniz, smul_eq_mul, map_add,
      pderiv_X] at hp ⊢
    rw [hp]
    have h1 := eval_restrictTo p x y
    simp only [restrictTo] at h1
    rcases s with i | t
    · simp only [Sum.elim_inl, eval_X, pderiv_X, h1]
      by_cases h : i = j
      · subst h; simp
      · simp [Pi.single_apply, h, Ne.symm h]
    · simp [h1]

end Generic

/-! ### Valuation facts -/

section Val

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀) {σ : Type*} [Fintype σ]

theorem val_eval_sub_le_of_forall' (P : MvPolynomial σ (ValRing v)) (a b : σ → ValRing v)
    (γ : Γ₀) (hγ : ∀ i, v ((b i : K) - a i) ≤ γ) :
    v (((eval b P : ValRing v) : K) - (eval a P : ValRing v)) ≤ γ := by
  have hmem := eval_sub_mem_span' P a b
  rw [Ideal.span, Submodule.mem_span_range_iff_exists_fun] at hmem
  obtain ⟨c, hc⟩ := hmem
  simp only [smul_eq_mul] at hc
  have hcast := congrArg (fun z : ValRing v => (z : K)) hc
  push_cast at hcast
  rw [← hcast]
  refine Valuation.map_sum_le v fun i _ => ?_
  rw [map_mul]
  exact (mul_le_of_le_one_left' (val_le_one v _)).trans (hγ i)

end Val

/-! ### Exit 2, the Hensel step -/

section Exit2

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀) {k : ℕ} {τ : Type*} [Fintype τ] [DecidableEq τ]

/-- The minor `Δ_J` at the point `(x, y)`: the determinant of the `J`-columns of the Jacobian. -/
noncomputable def minorJ (E : Fin k → MvPolynomial (Fin k ⊕ τ) (ValRing v)) (x : Fin k → ValRing v)
    (y : τ → ValRing v) : ValRing v :=
  (jacobianAt (fun i => restrictTo (E i) y) x).det

/-- **Exit 2, Hensel step** (spine Part II §5, Prop. E2 steps 1–3, plus the uses of (H2) and of
the unit factors). See the module docstring for the statement in additive notation. -/
theorem exit2_hensel_step (hNk : MultivariateHensel (ValRing v))
    (E : Fin k → MvPolynomial (Fin k ⊕ τ) (ValRing v)) (x : Fin k → ValRing v)
    (y : τ → ValRing v) (m : τ) (ybar : ValRing v)
    (hE : ∀ i, eval (Sum.elim x y) (E i) = 0)
    -- (H1) `w(y_m - ȳ_m) > 2μ`
    (H1 : v ((y m : K) - ybar) < v ((minorJ v E x y : ValRing v) : K) ^ 2) :
    let μ := v ((minorJ v E x y : ValRing v) : K)
    let y₁ := Function.update y m ybar
    ∃ b : Fin k → ValRing v,
      (∀ i, eval (Sum.elim b y₁) (E i) = 0) ∧
      v ((minorJ v E b y₁ : ValRing v) : K) = μ ∧
      (∀ j, v ((b j : K) - x j) * μ ≤ v ((y m : K) - ybar)) ∧
      -- (H2) placement
      (∀ j, v ((y m : K) - ybar) < v (x j : K) * μ → v (b j : K) = v (x j : K)) ∧
      -- unit factors persist
      (∀ U : MvPolynomial (Fin k ⊕ τ) (ValRing v),
        v ((eval (Sum.elim x y) U : ValRing v) : K) = 1 →
        v ((eval (Sum.elim b y₁) U : ValRing v) : K) = 1) ∧
      -- uniqueness in the ball
      (∀ b' : Fin k → ValRing v, (∀ i, eval (Sum.elim b' y₁) (E i) = 0) →
        (∀ j, v ((b' j : K) - x j) < μ) → b' = b) := by
  intro μ y₁
  set δv := v ((y m : K) - ybar) with hδv
  have hμ0 : μ ≠ 0 := by
    intro h0
    apply not_lt_zero (a := δv)
    calc δv < μ ^ 2 := H1
      _ = 0 := by rw [h0, zero_pow two_ne_zero]
  have hμpos : 0 < μ := zero_lt_iff.mpr hμ0
  have hμ1 : μ ≤ 1 := val_le_one v _
  have hμsq : μ ^ 2 ≤ μ := by rw [sq]; exact mul_le_of_le_one_right' hμ1
  have hδμ : δv < μ := H1.trans_le hμsq
  have hδ1 : δv < 1 := hδμ.trans_le hμ1
  -- the change of point `P ↦ P₁` moves every coordinate by at most `δv`
  have hmove : ∀ s, v (((Sum.elim x y₁ s : ValRing v) : K) - (Sum.elim x y s : ValRing v)) ≤ δv := by
    rintro (j | t)
    · simp
    · by_cases ht : t = m
      · subst ht
        simp only [Sum.elim_inr, y₁, Function.update_self]
        rw [Valuation.map_sub_swap]
      · simp [y₁, Function.update_of_ne ht]
  -- the restricted system at `y₁`
  set G : Fin k → MvPolynomial (Fin k) (ValRing v) := fun i => restrictTo (E i) y₁ with hG
  -- determinant as a polynomial
  let Jp : Matrix (Fin k) (Fin k) (MvPolynomial (Fin k ⊕ τ) (ValRing v)) :=
    fun i j => pderiv (Sum.inl j) (E i)
  have hdetP : ∀ z (yy : τ → ValRing v), (jacobianAt (fun i => restrictTo (E i) yy) z).det =
      eval (Sum.elim z yy) Jp.det := fun z yy => by
    rw [RingHom.map_det]; congr 1; funext i j; exact eval_pderiv_restrictTo _ _ _ _
  -- Step 1: `Δ_J(P₁)` keeps the value `μ`
  have hΔ₁ : v (((jacobianAt G x).det : ValRing v) : K) = μ := by
    apply val_eq_of_val_sub_lt v
    show v ((((jacobianAt G x).det : ValRing v) : K) - ((minorJ v E x y : ValRing v) : K)) < μ
    rw [minorJ, show jacobianAt G x = jacobianAt (fun i => restrictTo (E i) y₁) x from rfl,
      hdetP x y₁, hdetP x y]
    exact (val_eval_sub_le_of_forall' v _ _ _ δv hmove).trans_lt hδμ
  -- and `E(P₁)` is small
  have hE₁ : ∀ i, v ((eval x (G i) : ValRing v) : K) ≤ δv := fun i => by
    have h := val_eval_sub_le_of_forall' v (E i) (Sum.elim x y) (Sum.elim x y₁) δv hmove
    rw [hE i] at h
    simpa [hG, eval_restrictTo] using h
  -- Step 2: apply `N_k`
  have hγ : ∀ i, v ((((jacobianAt G x).adjugate.mulVec fun l => eval x (G l)) i : ValRing v) : K)
      ≤ δv := fun i => by
    simp only [Matrix.mulVec, dotProduct]
    push_cast
    refine Valuation.map_sum_le v fun l _ => ?_
    rw [map_mul]
    exact (mul_le_of_le_one_left' (val_le_one v _)).trans (hE₁ l)
  obtain ⟨b, hb, hdisp, hball, hdet, huniq⟩ :=
    newton_hensel_multi v hNk G x δv hγ (by rw [hΔ₁]; exact H1)
  rw [hΔ₁] at hdisp hball hdet
  refine ⟨b, fun i => ?_, ?_, hdisp, fun j hj => ?_, fun U hU => ?_, fun b' hb' hb'ball => ?_⟩
  · have := hb i; rwa [hG, eval_restrictTo] at this
  · exact hdet
  · -- (H2): `v(b_j - x_j) ≤ δv / μ < v(x_j)`
    have hlt : v ((b j : K) - x j) < v (x j : K) := by
      by_contra hcon
      push Not at hcon
      have : v (x j : K) * μ ≤ δv := (mul_le_mul_of_nonneg_right hcon zero_le).trans (hdisp j)
      exact absurd (hj.trans_le this) (lt_irrefl _)
    exact (val_eq_of_val_sub_lt v hlt)
  · -- unit factors
    have hmove' : ∀ s, v (((Sum.elim b y₁ s : ValRing v) : K) - (Sum.elim x y s : ValRing v)) < 1 := by
      rintro (j | t)
      · simp only [Sum.elim_inl]; exact (hball j).trans_le hμ1
      · exact (hmove (Sum.inr t)).trans_lt hδ1
    have hmax : ∃ γ : Γ₀, γ < 1 ∧ ∀ s, v (((Sum.elim b y₁ s : ValRing v) : K) -
        (Sum.elim x y s : ValRing v)) ≤ γ := by
      rcases isEmpty_or_nonempty (Fin k ⊕ τ) with he | he
      · exact ⟨0, zero_lt_one, fun s => (IsEmpty.false s).elim⟩
      obtain ⟨s₀, -, hs₀⟩ := Finset.exists_max_image Finset.univ
        (fun s => v (((Sum.elim b y₁ s : ValRing v) : K) - (Sum.elim x y s : ValRing v)))
        Finset.univ_nonempty
      exact ⟨_, hmove' s₀, fun s => hs₀ s (Finset.mem_univ _)⟩
    obtain ⟨γ, hγ1, hγs⟩ := hmax
    have := (val_eval_sub_le_of_forall' v U _ _ γ hγs).trans_lt hγ1
    rw [← hU] at this
    exact (val_eq_of_val_sub_lt v this).trans hU
  · apply huniq b' (fun i => ?_) (fun j => by rw [hΔ₁]; exact hb'ball j)
    rw [hG, eval_restrictTo]; exact hb' i

end Exit2

end CFSpine
