import CFSpine.NewtonHensel
import Mathlib.Algebra.MvPolynomial.PDeriv

/-!
# CF spine, Part III §1–2: weighted chart, chain rule, and the point-blowup drop

Weighted chart centred at `c` with weights `w_i` (`i ≠ c`):
`φ : x_c = x_c', x_i = x_c'^{w_i} x_i'`. If `x_c^m` divides `F ∘ φ` we write
`F ∘ φ = x_c'^m F'`. (The spine takes `m` to be the exact weighted order; the statements below
only use the divisibility, so they hold for any such `m`.)

Verified:
* `pderiv_aeval`: the multivariate chain rule `∂_k(F ∘ φ) = ∑_i (∂_iF ∘ φ) ∂_k φ_i`.
* **Lemma 1.1(a)** (`chart_pderiv_ne`): for `k ≠ c`, `x_c^m ∂_kF' = x_c^{w_k} (∂_kF) ∘ φ`.
* **Exact Jacobian law** (`val_chart_pderiv_ne`): for `k ≠ c`,
  `w(∂_kF'(P')) = w(∂_kF(P)) - (m - w_k) v_c`.
* **Lemma 1.1(b)** at a point (`chart_pderiv_c_eval`): if `F(P) = 0` and `x_c' ≠ 0`, then
  `x_c'^{m+1} ∂_cF'(P') = ∑_i w_i x_i ∂_iF(P)` (the term `mF` drops out; no Euler identity).
* **Theorem 2.1(2)** (`val_chart_pderiv_c_unique`): if `c` is the unique minimiser of
  `w(∂_kF(P))`, then `w(∂_cF'(P')) = J(P) - m v_c`, in every characteristic.
* **Theorem 2.1(3)** (`val_chart_pderiv_ge`): `J(P') ≥ J(P) - m v_c`.
* Theorem 2.1(1) is the exact law above applied to a minimiser `k* ≠ c`.

Valuations are multiplicative, so these are stated as product identities with no division.
Arbitrary rank. No `sorry`, no axioms beyond Lean's standard three.
-/

namespace CFSpine

open MvPolynomial CFSpine.ValuedFields

universe u w

/-! ### The chain rule -/

section Chain

variable {R : Type u} [CommRing R] {σ : Type*} [Fintype σ] [DecidableEq σ]

theorem pderiv_aeval (F : MvPolynomial σ R) (φ : σ → MvPolynomial σ R) (k : σ) :
    pderiv k (aeval φ F) = ∑ i, aeval φ (pderiv i F) * pderiv k (φ i) := by
  induction F using MvPolynomial.induction_on with
  | C a => simp
  | add p q hp hq => simp [hp, hq, add_mul, Finset.sum_add_distrib]
  | mul_X p n hp =>
    rw [map_mul, aeval_X, Derivation.leibniz, smul_eq_mul, smul_eq_mul, hp]
    have e : ∀ i, pderiv i (p * X n) = pderiv i p * X n + p * (if n = i then 1 else 0) := by
      intro i
      rw [Derivation.leibniz, pderiv_X, smul_eq_mul, smul_eq_mul, Pi.single_apply]
      ring
    simp only [e, map_add, map_mul, aeval_X, add_mul, Finset.sum_add_distrib]
    have s2 : ∑ i, aeval φ p * aeval φ (if n = i then (1 : MvPolynomial σ R) else 0) *
        pderiv k (φ i) = aeval φ p * pderiv k (φ n) := by
      rw [Finset.sum_eq_single n]
      · simp
      · intro b _ hb; simp [Ne.symm hb]
      · simp
    rw [s2, Finset.mul_sum, add_comm]
    congr 1
    exact Finset.sum_congr rfl fun i _ => by ring

/-- The weighted chart `φ`, centred at `c` with weights `w`. -/
noncomputable def chart (c : σ) (w : σ → ℕ) : σ → MvPolynomial σ R :=
  fun i => if i = c then X c else X c ^ w i * X i

theorem pderiv_chart_ne (c : σ) (w : σ → ℕ) {k : σ} (hk : k ≠ c) (i : σ) :
    pderiv k (chart (R := R) c w i) = if i = k then X c ^ w k else 0 := by
  unfold chart
  by_cases hic : i = c
  · subst hic
    simp [pderiv_X, Pi.single_apply, Ne.symm hk, hk]
  · rw [if_neg hic, Derivation.leibniz, Derivation.leibniz_pow, pderiv_X, pderiv_X]
    by_cases hik : i = k
    · subst hik; simp [Pi.single_apply, hic]
    · simp [Pi.single_apply, hik, Ne.symm hik, hk]

theorem pderiv_chart_c (c : σ) (w : σ → ℕ) (i : σ) :
    pderiv c (chart (R := R) c w i) =
      if i = c then 1 else (w i : MvPolynomial σ R) * X c ^ (w i - 1) * X i := by
  unfold chart
  by_cases hic : i = c
  · subst hic; simp
  · rw [if_neg hic, if_neg hic, Derivation.leibniz, Derivation.leibniz_pow, pderiv_X, pderiv_X]
    simp [Pi.single_apply, hic, Ne.symm hic]
    ring

/-- **Lemma 1.1(a)** (spine Part III): for `k ≠ c`, `x_c^m ∂_kF' = x_c^{w_k} (∂_kF) ∘ φ`. -/
theorem chart_pderiv_ne (F F' : MvPolynomial σ R) (c : σ) (w : σ → ℕ) (m : ℕ)
    (hF' : X c ^ m * F' = aeval (chart c w) F) {k : σ} (hk : k ≠ c) :
    X c ^ m * pderiv k F' = X c ^ w k * aeval (chart c w) (pderiv k F) := by
  have h := congrArg (pderiv k) hF'
  rw [Derivation.leibniz, Derivation.leibniz_pow, pderiv_X, pderiv_aeval] at h
  simp only [Pi.single_apply, Ne.symm hk, if_false, smul_zero, mul_zero, zero_add,
    smul_eq_mul, pderiv_chart_ne c w hk, mul_ite, mul_zero, Finset.sum_ite_eq',
    Finset.mem_univ, if_true] at h
  rw [add_zero] at h
  rw [h, mul_comm]

end Chain

/-! ### Values at a point -/

section Values

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀) {σ : Type*} [Fintype σ] [DecidableEq σ]

local notation "𝒪" => ValRing v

/-- The image point `P = φ(P')`. -/
def chartPoint (c : σ) (w : σ → ℕ) (P' : σ → 𝒪) : σ → 𝒪 :=
  fun i => if i = c then P' c else P' c ^ w i * P' i

theorem eval_chart (c : σ) (w : σ → ℕ) (P' : σ → 𝒪) (G : MvPolynomial σ 𝒪) :
    eval P' (aeval (chart c w) G) = eval (chartPoint v c w P') G := by
  induction G using MvPolynomial.induction_on with
  | C a => simp
  | add p q hp hq => simp only [map_add, hp, hq]
  | mul_X p n hp =>
    simp only [map_mul, aeval_X, eval_X, hp]
    congr 1
    simp only [chart, chartPoint]
    split_ifs with h <;> simp [h]

/-- **Exact Jacobian law** (spine Part III §1): for `k ≠ c`,
`v(x_c')^m · v(∂_kF'(P')) = v(x_c')^{w_k} · v(∂_kF(P))`, i.e. additively
`w(∂_kF'(P')) = w(∂_kF(P)) - (m - w_k) v_c`. -/
theorem val_chart_pderiv_ne (F F' : MvPolynomial σ 𝒪) (c : σ) (w : σ → ℕ) (m : ℕ)
    (hF' : X c ^ m * F' = aeval (chart c w) F) {k : σ} (hk : k ≠ c) (P' : σ → 𝒪) :
    v (P' c : K) ^ m * v ((eval P' (pderiv k F') : 𝒪) : K) =
      v (P' c : K) ^ w k * v ((eval (chartPoint v c w P') (pderiv k F) : 𝒪) : K) := by
  have h := congrArg (eval P') (chart_pderiv_ne F F' c w m hF' hk)
  simp only [map_mul, map_pow, eval_X, eval_chart] at h
  have h' := congrArg (fun z : 𝒪 => v (z : K)) h
  push_cast at h'
  simpa only [map_mul, map_pow] using h'

theorem le_of_mul_le_mul_left_g0 {a x y : Γ₀} (ha : a ≠ 0) (h : a * x ≤ a * y) : x ≤ y := by
  calc x = a⁻¹ * (a * x) := by rw [← mul_assoc, inv_mul_cancel₀ ha, one_mul]
    _ ≤ a⁻¹ * (a * y) := mul_le_mul_of_nonneg_left h zero_le
    _ = y := by rw [← mul_assoc, inv_mul_cancel₀ ha, one_mul]

/-- The weight used in the Euler-type sum: `1` at the centre, `w_i` elsewhere. -/
def wt (c : σ) (w : σ → ℕ) (i : σ) : ℕ := if i = c then 1 else w i

/-- **Lemma 1.1(b) at a point** (spine Part III §1): if `F(P) = 0` and `x_c' ≠ 0` then
`x_c'^{m+1} ∂_cF'(P') = ∑_i w_i x_i ∂_iF(P)` (with `w_c = 1`). No Euler identity is used,
and nothing is divided by `p`. -/
theorem chart_pderiv_c_eval (F F' : MvPolynomial σ 𝒪) (c : σ) (w : σ → ℕ) (m : ℕ)
    (hF' : X c ^ m * F' = aeval (chart c w) F) (P' : σ → 𝒪) (hPc : P' c ≠ 0)
    (hFP : eval (chartPoint v c w P') F = 0) :
    P' c ^ (m + 1) * eval P' (pderiv c F') =
      ∑ i, (wt c w i : 𝒪) * chartPoint v c w P' i * eval (chartPoint v c w P') (pderiv i F) := by
  -- `F'(P') = 0`
  have hF'0 : eval P' F' = 0 := by
    have h := congrArg (eval P') hF'
    rw [map_mul, map_pow, eval_X, eval_chart, hFP] at h
    rcases mul_eq_zero.mp h with h0 | h0
    · exact absurd (pow_eq_zero_iff'.mp h0).1 hPc
    · exact h0
  have h := congrArg (fun G => eval P' (pderiv c G)) hF'
  simp only [Derivation.leibniz, Derivation.leibniz_pow, pderiv_X, Pi.single_apply, if_true,
    smul_eq_mul, map_add, map_mul, hF'0, zero_mul, mul_zero, add_zero, pderiv_aeval,
    map_sum, pderiv_chart_c, eval_chart] at h
  rw [map_pow, eval_X] at h
  -- `h : P'_c^m ∂_cF'(P') = ∑_i ∂_iF(P) · eval(∂_c φ_i)`
  rw [show P' c ^ (m + 1) * eval P' (pderiv c F') = P' c * (P' c ^ m * eval P' (pderiv c F')) by
    ring, h, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases hic : i = c
  · subst hic; simp [wt, chartPoint]
  · simp only [wt, chartPoint, if_neg hic, map_mul, map_pow, map_natCast, eval_X]
    rcases Nat.eq_zero_or_pos (w i) with hw | hw
    · simp [hw]
    · have : P' c * P' c ^ (w i - 1) = P' c ^ w i := by
        rw [← pow_succ', Nat.sub_add_cancel hw]
      rw [← this]; ring

/-- **Theorem 2.1(2)** (spine Part III §2): if `c` is the unique minimiser of `w(∂_kF(P))`,
then `w(∂_cF'(P')) = J(P) - m v_c` exactly, in every characteristic (including `p ∣ m`).
Multiplicatively: `v(x_c')^{m+1} · v(∂_cF'(P')) = v(x_c') · v(∂_cF(P))`. -/
theorem val_chart_pderiv_c_unique (F F' : MvPolynomial σ 𝒪) (c : σ) (w : σ → ℕ) (m : ℕ)
    (hF' : X c ^ m * F' = aeval (chart c w) F) (P' : σ → 𝒪) (hPc : P' c ≠ 0)
    (hFP : eval (chartPoint v c w P') F = 0)
    (hJ : eval (chartPoint v c w P') (pderiv c F) ≠ 0)
    (huniq : ∀ i, i ≠ c → v ((eval (chartPoint v c w P') (pderiv i F) : 𝒪) : K) <
      v ((eval (chartPoint v c w P') (pderiv c F) : 𝒪) : K)) :
    v (P' c : K) ^ (m + 1) * v ((eval P' (pderiv c F') : 𝒪) : K) =
      v (P' c : K) * v ((eval (chartPoint v c w P') (pderiv c F) : 𝒪) : K) := by
  set P := chartPoint v c w P' with hP
  set S : σ → 𝒪 := fun i => (wt c w i : 𝒪) * P i * eval P (pderiv i F) with hS
  have h0 := chart_pderiv_c_eval v F F' c w m hF' P' hPc hFP
  have hlhs : v (P' c : K) ^ (m + 1) * v ((eval P' (pderiv c F') : 𝒪) : K) =
      v (((∑ i, S i : 𝒪)) : K) := by
    rw [← map_pow, ← map_mul]; congr 1
    exact congrArg Subtype.val h0
  rw [hlhs]
  have hPcK : (P' c : K) ≠ 0 := fun h0 => hPc (Subtype.ext h0)
  have hvc : v (P' c : K) ≠ 0 := fun h0 => hPcK ((Valuation.zero_iff v).mp h0)
  have hJK : v ((eval P (pderiv c F) : 𝒪) : K) ≠ 0 := fun h0 =>
    hJ (Subtype.ext ((Valuation.zero_iff v).mp h0))
  have hSc : v ((S c : 𝒪) : K) = v (P' c : K) * v ((eval P (pderiv c F) : 𝒪) : K) := by
    have : S c = P' c * eval P (pderiv c F) := by simp [hS, wt, hP, chartPoint]
    rw [this]; exact map_mul v _ _
  rw [← hSc, ← Finset.add_sum_erase _ _ (Finset.mem_univ c)]
  apply val_eq_of_val_sub_lt v
  have hsplit : (((S c + ∑ i ∈ Finset.univ.erase c, S i : 𝒪)) : K) - (S c : K) =
      ((∑ i ∈ Finset.univ.erase c, S i : 𝒪) : K) := by push_cast; ring
  rw [hsplit, hSc]
  have hpos : 0 < v (P' c : K) * v ((eval P (pderiv c F) : 𝒪) : K) :=
    zero_lt_iff.mpr (mul_ne_zero hvc hJK)
  push_cast
  rcases (Finset.univ.erase c).eq_empty_or_nonempty with he | hne
  · rw [he, Finset.sum_empty, map_zero]; exact hpos
  obtain ⟨i₀, hi₀, hmax⟩ := Finset.exists_max_image _ (fun i => v ((S i : 𝒪) : K)) hne
  refine (Valuation.map_sum_le v fun i hi => hmax i hi).trans_lt ?_
  have hic : i₀ ≠ c := Finset.ne_of_mem_erase hi₀
  rcases Nat.eq_zero_or_pos (w i₀) with hw | hw
  · have : S i₀ = 0 := by simp [hS, wt, hic, hw]
    rw [this]; simpa using hpos
  have hPi : v (P i₀ : K) ≤ v (P' c : K) := by
    have : P i₀ = P' c ^ w i₀ * P' i₀ := by simp [hP, chartPoint, hic]
    rw [this]
    show v ((P' c : K) ^ w i₀ * (P' i₀ : K)) ≤ _
    rw [map_mul, map_pow]
    calc v (P' c : K) ^ w i₀ * v (P' i₀ : K) ≤ v (P' c : K) ^ w i₀ :=
          mul_le_of_le_one_right' (val_le_one v _)
      _ ≤ v (P' c : K) ^ 1 := pow_le_pow_right_of_le_one' (val_le_one v _) hw
      _ = v (P' c : K) := pow_one _
  have hSi : v ((S i₀ : 𝒪) : K) ≤ v (P i₀ : K) * v ((eval P (pderiv i₀ F) : 𝒪) : K) := by
    show v (((wt c w i₀ : 𝒪) : K) * (P i₀ : K) * (eval P (pderiv i₀ F) : K)) ≤ _
    rw [mul_assoc, map_mul, map_mul]
    exact mul_le_of_le_one_left' (val_le_one v _)
  exact hSi.trans_lt (mul_lt_mul_of_le_of_lt_of_nonneg_of_pos hPi (huniq i₀ hic) zero_le
    (zero_lt_iff.mpr hvc))

/-- **Theorem 2.1(3)** (spine Part III §2): `J(P') ≥ J(P) - m v_c`. Multiplicatively: if every
`v(∂_iF(P)) ≤ Jm` then every `v(x_c')^m · v(∂_kF'(P')) ≤ Jm`. -/
theorem val_chart_pderiv_ge (F F' : MvPolynomial σ 𝒪) (c : σ) (w : σ → ℕ) (m : ℕ)
    (hF' : X c ^ m * F' = aeval (chart c w) F) (P' : σ → 𝒪) (hPc : P' c ≠ 0)
    (hFP : eval (chartPoint v c w P') F = 0) (Jm : Γ₀)
    (hJm : ∀ i, v ((eval (chartPoint v c w P') (pderiv i F) : 𝒪) : K) ≤ Jm) (k : σ) :
    v (P' c : K) ^ m * v ((eval P' (pderiv k F') : 𝒪) : K) ≤ Jm := by
  set P := chartPoint v c w P' with hP
  have hPcK : (P' c : K) ≠ 0 := fun h0 => hPc (Subtype.ext h0)
  have hvc : v (P' c : K) ≠ 0 := fun h0 => hPcK ((Valuation.zero_iff v).mp h0)
  by_cases hk : k = c
  · subst hk
    set S : σ → 𝒪 := fun i => (wt k w i : 𝒪) * P i * eval P (pderiv i F) with hS
    have h0 := chart_pderiv_c_eval v F F' k w m hF' P' hPc hFP
    have hlhs : v (P' k : K) ^ (m + 1) * v ((eval P' (pderiv k F') : 𝒪) : K) =
        v (((∑ i, S i : 𝒪)) : K) := by
      rw [← map_pow, ← map_mul]; congr 1
      exact congrArg Subtype.val h0
    have hSi : ∀ i, v ((S i : 𝒪) : K) ≤ v (P' k : K) * Jm := by
      intro i
      by_cases hik : i = k
      · subst hik
        have : S i = P' i * eval P (pderiv i F) := by simp [hS, wt, hP, chartPoint]
        rw [this]
        show v ((P' i : K) * (eval P (pderiv i F) : K)) ≤ _
        rw [map_mul]; exact mul_le_mul_of_nonneg_left (hJm i) zero_le
      rcases Nat.eq_zero_or_pos (w i) with hw | hw
      · have : S i = 0 := by simp [hS, wt, hik, hw]
        rw [this]; simp
      have hPi : v (P i : K) ≤ v (P' k : K) := by
        have : P i = P' k ^ w i * P' i := by simp [hP, chartPoint, hik]
        rw [this]
        show v ((P' k : K) ^ w i * (P' i : K)) ≤ _
        rw [map_mul, map_pow]
        calc v (P' k : K) ^ w i * v (P' i : K) ≤ v (P' k : K) ^ w i :=
              mul_le_of_le_one_right' (val_le_one v _)
          _ ≤ v (P' k : K) ^ 1 := pow_le_pow_right_of_le_one' (val_le_one v _) hw
          _ = v (P' k : K) := pow_one _
      show v (((wt k w i : 𝒪) : K) * (P i : K) * (eval P (pderiv i F) : K)) ≤ _
      rw [mul_assoc, map_mul, map_mul]
      exact (mul_le_of_le_one_left' (val_le_one v _)).trans
        (mul_le_mul' hPi (hJm i))
    have hsum : v (((∑ i, S i : 𝒪)) : K) ≤ v (P' k : K) * Jm := by
      push_cast
      exact Valuation.map_sum_le v fun i _ => hSi i
    apply le_of_mul_le_mul_left_g0 hvc
    calc v (P' k : K) * (v (P' k : K) ^ m * v ((eval P' (pderiv k F') : 𝒪) : K))
        = v (P' k : K) ^ (m + 1) * v ((eval P' (pderiv k F') : 𝒪) : K) := by
          rw [pow_succ]; exact (mul_left_comm _ _ _).trans (mul_assoc _ _ _).symm
      _ ≤ v (P' k : K) * Jm := hlhs ▸ hsum
  · rw [val_chart_pderiv_ne v F F' c w m hF' hk P']
    exact (mul_le_of_le_one_left' (pow_le_one₀ zero_le (val_le_one v _))).trans (hJm k)

end Values

end CFSpine
