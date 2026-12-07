import CFSpine.ValuedFieldBasics
import Mathlib.Algebra.Polynomial.Identities
import Mathlib.Algebra.Polynomial.Reverse
import Mathlib.Algebra.Polynomial.Taylor

/-!
# CF spine, Part II §3: Newton–Hensel in arbitrary rank (Lemma N1)

This file verifies Lemma N1 of the Cartier–Frobenius spine (`CF_SPINE_R4_DIM4.md`, Part II §3):

> Let `g ∈ 𝒪_w[z]`, `μ := w(g'(a)) < ∞`, and `w(g(a)) > 2μ`. Then there is a unique root `z*`
> with `w(z* - a) > μ`. Moreover `w(z* - a) = w(g(a)) - μ` and `w(g'(z*)) = μ`.

The valuation is written multiplicatively (Mathlib convention), so `w(x) > w(y)` becomes
`v x < v y`, and the value group `Γ₀` is an arbitrary `LinearOrderedCommGroupWithZero`:
any rank, possibly non-discrete. The only Henselian input is Mathlib's
`HenselianLocalRing (ValRing v)`, which is stated for **monic** polynomials. The polynomial in
N1 is not monic; we get the non-monic case by the reflection trick in
`exists_root_of_one_add_X_add_mem` below.

No `sorry` and no custom axioms (`#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`).
-/

namespace CFSpine

open Polynomial CFSpine.ValuedFields IsLocalRing

universe u w

/-! ### Step 1: a non-monic Hensel lemma for `1 + X + ε X² S`, in any Henselian local ring -/

section NonMonic

variable {R : Type u} [CommRing R]

/-- A polynomial all of whose coefficients lie in an ideal `I` evaluates into `I`. -/
theorem eval_mem_of_coeff_mem {I : Ideal R} {p : R[X]} (hp : ∀ n, p.coeff n ∈ I) (x : R) :
    p.eval x ∈ I := by
  rw [eval_eq_sum_range]
  exact Submodule.sum_mem _ fun n _ => I.mul_mem_right _ (hp n)

/-- The derivative of a polynomial with coefficients in `I` has coefficients in `I`. -/
theorem derivative_coeff_mem {I : Ideal R} {p : R[X]} (hp : ∀ n, p.coeff n ∈ I) (n : ℕ) :
    (derivative p).coeff n ∈ I := by
  rw [coeff_derivative]
  exact I.mul_mem_right _ (hp _)

theorem reflect_X {N : ℕ} (hN : 1 ≤ N) : reflect N (X : R[X]) = X ^ (N - 1) := by
  have h : reflect N (C (1 : R) * X ^ 1) = C 1 * X ^ (revAt N 1) := reflect_C_mul_X_pow N 1
  simp only [map_one, one_mul, pow_one] at h
  rw [h, revAt_le (by omega)]

theorem reflect_one' (N : ℕ) : reflect N (1 : R[X]) = X ^ N := by
  have h : reflect N (C (1 : R) * X ^ 0) = C 1 * X ^ (revAt N 0) := reflect_C_mul_X_pow N 0
  simp only [map_one, one_mul, pow_zero] at h
  rw [h, revAt_le (Nat.zero_le _), Nat.sub_zero]

variable [HenselianLocalRing R]

/-- **Non-monic Hensel, normalised form.** In a Henselian local ring, if `ε ∈ 𝔪` then
`k = 1 + X + ε X² S` has a root `η` with `η ≡ -1 (mod 𝔪)`.

Proof: reflect `k` in degree `N = deg(εX²S) + 2`. The reflection is
`X^N + X^(N-1) + (stuff with coefficients in 𝔪)`, which is monic, with the simple residue
root `-1`; Mathlib's (monic) Hensel lemma lifts it to `μ`, and `η = μ⁻¹`. -/
theorem exists_root_of_one_add_X_add_mem {ε : R} (hε : ε ∈ maximalIdeal R) (S : R[X]) :
    ∃ η : R, (1 + X + C ε * (X ^ 2 * S)).eval η = 0 ∧ η + 1 ∈ maximalIdeal R := by
  set E : R[X] := C ε * (X ^ 2 * S) with hE
  set k : R[X] := 1 + X + E with hk
  set N : ℕ := E.natDegree + 2 with hN
  have hEcoeff : ∀ n, E.coeff n ∈ maximalIdeal R := fun n => by
    rw [hE, coeff_C_mul]; exact Ideal.mul_mem_right _ _ hε
  have hRcoeff : ∀ n, (reflect N E).coeff n ∈ maximalIdeal R := fun n => by
    rw [coeff_reflect]; exact hEcoeff _
  have hkdeg : k.natDegree ≤ N := by
    rw [hk]
    refine (natDegree_add_le _ _).trans (max_le ((natDegree_add_le _ _).trans ?_) (by omega))
    simp only [natDegree_one, natDegree_X]
    omega
  set M : R[X] := reflect N k with hM
  have hMeq : M = X ^ N + X ^ (N - 1) + reflect N E := by
    rw [hM, hk, reflect_add, reflect_add, reflect_one', reflect_X (by omega)]
  -- `E` has no constant term
  have hE0 : E.coeff 0 = 0 := by
    rw [hE, coeff_C_mul, coeff_X_pow_mul', if_neg (by omega), mul_zero]
  have hMmonic : M.Monic := by
    have hdeg : M.natDegree ≤ N := by
      rw [hMeq]
      refine (natDegree_add_le _ _).trans (max_le ((natDegree_add_le _ _).trans ?_) ?_)
      · simp only [natDegree_X_pow]; omega
      · rw [natDegree_le_iff_coeff_eq_zero]
        intro n hn
        rw [coeff_reflect]
        show E.coeff (if n ≤ N then N - n else n) = 0
        rw [if_neg (by omega)]
        exact coeff_eq_zero_of_natDegree_lt (by omega)
    apply Polynomial.monic_of_natDegree_le_of_coeff_eq_one N hdeg
    rw [hMeq, coeff_add, coeff_add, coeff_X_pow_self, coeff_X_pow, if_neg (by omega),
      coeff_reflect, revAt_le le_rfl, Nat.sub_self, hE0]
    simp
  -- Evaluate at `-1`.
  have hN1 : N - 1 + 1 = N := by omega
  have hN2 : N - 2 + 1 = N - 1 := by omega
  have negpow : ∀ n : ℕ, ((-1 : R)) ^ (n + 1) = -((-1 : R) ^ n) := fun n => by ring
  have hpow : ((-1 : R)) ^ N = -((-1 : R) ^ (N - 1)) := by
    have := negpow (N - 1); rwa [hN1] at this
  have hev : M.eval (-1) ∈ maximalIdeal R := by
    rw [hMeq, eval_add, eval_add, eval_X_pow, eval_X_pow, hpow, neg_add_cancel, zero_add]
    exact eval_mem_of_coeff_mem hRcoeff _
  have hder : IsUnit (M.derivative.eval (-1)) := by
    have hd : M.derivative.eval (-1) = (-1 : R) ^ (N - 1) + (derivative (reflect N E)).eval (-1) := by
      rw [hMeq, derivative_add, derivative_add, derivative_X_pow, derivative_X_pow, eval_add,
        eval_add, eval_mul, eval_mul, eval_C, eval_C, eval_X_pow, eval_X_pow]
      congr 1
      have h1 : ((-1 : R)) ^ (N - 1) = -((-1 : R) ^ (N - 1 - 1)) := by
        have := negpow (N - 1 - 1)
        rwa [show N - 1 - 1 + 1 = N - 1 by omega] at this
      have hcast : ((N - 1 : ℕ) : R) = (N : R) - 1 := by
        rw [Nat.cast_sub (by omega), Nat.cast_one]
      rw [hcast, h1]; ring
    rw [hd]
    have hu : IsUnit ((-1 : R) ^ (N - 1)) := (isUnit_one.neg).pow _
    have hm : (derivative (reflect N E)).eval (-1) ∈ maximalIdeal R :=
      eval_mem_of_coeff_mem (derivative_coeff_mem hRcoeff) _
    by_contra hcon
    have hsum : (-1 : R) ^ (N - 1) + (derivative (reflect N E)).eval (-1) ∈ maximalIdeal R :=
      (mem_maximalIdeal _).mpr hcon
    have : (-1 : R) ^ (N - 1) ∈ maximalIdeal R := by
      have := Ideal.sub_mem _ hsum hm
      simpa using this
    exact (mem_maximalIdeal _).mp this hu
  obtain ⟨μ, hμroot, hμ⟩ := HenselianLocalRing.is_henselian M hMmonic (-1) hev hder
  have hμ1 : μ + 1 ∈ maximalIdeal R := by simpa using hμ
  -- `μ` is a unit
  have hμunit : IsUnit μ := by
    by_contra hcon
    have hm : μ ∈ maximalIdeal R := (mem_maximalIdeal _).mpr hcon
    have : (1 : R) ∈ maximalIdeal R := by
      have := Ideal.sub_mem _ hμ1 hm
      simp at this
    exact (maximalIdeal.isMaximal R).ne_top ((Ideal.eq_top_iff_one _).mpr this)
  obtain ⟨u, rfl⟩ := hμunit
  refine ⟨(u⁻¹ : Rˣ), ?_, ?_⟩
  · let _ : Invertible ((u⁻¹ : Rˣ) : R) := ⟨u, by simp, by simp⟩
    have key := eval₂_reflect_mul_pow (RingHom.id R) ((u⁻¹ : Rˣ) : R) N k hkdeg
    have hinv : ⅟((u⁻¹ : Rˣ) : R) = (u : R) := rfl
    rw [hinv] at key
    rw [← eval₂_id, ← key, eval₂_id, ← hM, hμroot.eq_zero, zero_mul]
  · have : ((u⁻¹ : Rˣ) : R) + 1 = ((u⁻¹ : Rˣ) : R) * ((u : R) + 1) := by
      rw [mul_add, Units.inv_mul, mul_one, add_comm]
    rw [this]
    exact Ideal.mul_mem_left _ _ hμ1

end NonMonic

/-! ### Step 2: Lemma N1 over a Henselian valuation ring of arbitrary rank -/

section N1

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀)

theorem val_le_one (x : ValRing v) : v (x : K) ≤ 1 := x.2

/-- Polynomials over `𝒪` are `1`-Lipschitz: `v(p(x) - p(y)) ≤ v(x - y)`. -/
theorem val_eval_sub_le (p : (ValRing v)[X]) (x y : ValRing v) :
    v (((p.eval x : ValRing v) : K) - (p.eval y : ValRing v)) ≤ v ((x : K) - y) := by
  obtain ⟨r, hr⟩ := sub_dvd_eval_sub x y p
  have : ((p.eval x : ValRing v) : K) - (p.eval y : ValRing v) = ((x : K) - y) * (r : K) := by
    have := congrArg (fun z : ValRing v => (z : K)) hr
    push_cast at this
    rw [this]
  rw [this, map_mul]
  exact mul_le_of_le_one_right' (val_le_one v r)

/-- Inside the ball `v(x - a) < v(g'(a))`, the derivative keeps its value. -/
theorem val_deriv_eq_of_mem_ball (g : (ValRing v)[X]) (a x : ValRing v)
    (hx : v ((x : K) - a) < v ((g.derivative.eval a : ValRing v) : K)) :
    v ((g.derivative.eval x : ValRing v) : K) = v ((g.derivative.eval a : ValRing v) : K) :=
  val_eq_of_val_sub_lt v ((val_eval_sub_le v _ x a).trans_lt hx)

variable [HenselianLocalRing (ValRing v)]

/-- **Lemma N1, existence part** (spine Part II §3). Additively: if `w(g(a)) > 2 w(g'(a))`
then there is a root `z` with `w(z - a) = w(g(a)) - w(g'(a)) > w(g'(a))` and
`w(g'(z)) = w(g'(a))`. Multiplicatively, `v(z - a) · v(g'(a)) = v(g(a))`. -/
theorem newton_hensel_one_exists (g : (ValRing v)[X]) (a : ValRing v)
    (h : v ((g.eval a : ValRing v) : K) < v ((g.derivative.eval a : ValRing v) : K) ^ 2) :
    ∃ z : ValRing v, g.eval z = 0 ∧
      v ((z : K) - a) < v ((g.derivative.eval a : ValRing v) : K) ∧
      v ((z : K) - a) * v ((g.derivative.eval a : ValRing v) : K) =
        v ((g.eval a : ValRing v) : K) ∧
      v ((g.derivative.eval z : ValRing v) : K) = v ((g.derivative.eval a : ValRing v) : K) := by
  set π : ValRing v := g.eval a with hπdef
  set c : ValRing v := g.derivative.eval a with hcdef
  have hc0 : v (c : K) ≠ 0 := by
    intro h0; rw [h0, zero_pow two_ne_zero] at h; exact not_lt_zero h
  have hcpos : 0 < v (c : K) := zero_lt_iff.mpr hc0
  have hc1 : v (c : K) ≤ 1 := val_le_one v c
  have hcK : (c : K) ≠ 0 := fun h0 => hc0 (by rw [h0, map_zero])
  have hsq : v (c : K) ^ 2 ≤ v (c : K) := by
    rw [sq]; exact mul_le_of_le_one_right' hc1
  by_cases hπ0 : π = 0
  · refine ⟨a, ?_, ?_, ?_, ?_⟩
    · exact hπ0
    · simpa using hcpos
    · simp [hπ0]
    · rfl
  -- `λ = π / c` and `ε = π / c²`
  have hlammem : (π : K) / c ∈ ValRing v := by
    rw [mem_valRing_iff, map_div₀, div_le_iff₀ hcpos, one_mul]
    exact (h.trans_le hsq).le
  have hεval : v ((π : K) / c ^ 2) < 1 := by
    rw [map_div₀, map_pow, div_lt_iff₀ (pow_pos hcpos 2), one_mul]; exact h
  set lam : ValRing v := ⟨(π : K) / c, hlammem⟩ with hlam
  set ε : ValRing v := ⟨(π : K) / c ^ 2, (mem_valRing_iff v _).mpr hεval.le⟩ with hε
  have hεm : ε ∈ maximalIdeal (ValRing v) := (mem_maxIdeal_iff v ε).mpr hεval
  have hπlam : π = lam * c := by
    apply Subtype.ext; push_cast [hlam]; field_simp
  have hlamε : lam = ε * c := by
    apply Subtype.ext; push_cast [hlam, hε]; field_simp
  -- Taylor expansion at `a`
  set T := taylor a g with hT
  set Q := divX (divX T) with hQ
  have hTeval : ∀ y, g.eval (y + a) = π + y * (c + y * Q.eval y) := by
    intro y
    rw [← taylor_eval, ← hT]
    have h1 := divX_mul_X_add T
    have h2 := divX_mul_X_add (divX T)
    have hc0' : (divX T).coeff 0 = c := by rw [coeff_divX, hT, taylor_coeff_one]
    have hT0 : T.coeff 0 = π := by rw [hT, taylor_coeff_zero]
    conv_lhs => rw [← h1, ← h2]
    rw [hc0', hT0, ← hQ]
    simp only [eval_add, eval_mul, eval_C, eval_X]; ring
  obtain ⟨η, hηroot, hη1⟩ :=
    exists_root_of_one_add_X_add_mem hεm (Q.comp (C lam * X))
  have hηroot' : 1 + η + ε * (η ^ 2 * Q.eval (lam * η)) = 0 := by
    simpa [eval_comp] using hηroot
  -- `η` is a unit
  have hηv : v (η : K) = 1 := by
    have h1' : v ((η : K) - (-1 : ValRing v)) < v (((-1 : ValRing v)) : K) := by
      have := (mem_maxIdeal_iff v _).mp hη1
      simpa [sub_eq_add_neg] using this
    rw [val_eq_of_val_sub_lt v h1']; simp
  refine ⟨lam * η + a, ?_, ?_, ?_, ?_⟩
  · rw [hTeval]
    linear_combination (lam * c) * hηroot' + hπlam + lam * η ^ 2 * Q.eval (lam * η) * hlamε
  · have : ((lam * η + a : ValRing v) : K) - a = (lam : K) * η := by push_cast; ring
    rw [this, map_mul, hηv, mul_one, hlam]
    show v ((π : K) / c) < v (c : K)
    rw [map_div₀, div_lt_iff₀ hcpos, ← sq]; exact h
  · have : ((lam * η + a : ValRing v) : K) - a = (lam : K) * η := by push_cast; ring
    rw [this, map_mul, hηv, mul_one, hlam]
    show v ((π : K) / c) * v (c : K) = v (π : K)
    rw [map_div₀, div_mul_cancel₀ _ hc0]
  · apply val_deriv_eq_of_mem_ball
    have : ((lam * η + a : ValRing v) : K) - a = (lam : K) * η := by push_cast; ring
    rw [this, map_mul, hηv, mul_one, hlam]
    show v ((π : K) / c) < v (c : K)
    rw [map_div₀, div_lt_iff₀ hcpos, ← sq]; exact h

omit [HenselianLocalRing (ValRing v)] in
/-- **Lemma N1, uniqueness part.** Two roots in the open ball `v(z - a) < v(g'(a))` coincide.
(No Henselianity is needed here.) -/
theorem newton_hensel_one_unique (g : (ValRing v)[X]) (a z₁ z₂ : ValRing v)
    (h₁ : g.eval z₁ = 0) (h₂ : g.eval z₂ = 0)
    (hz₁ : v ((z₁ : K) - a) < v ((g.derivative.eval a : ValRing v) : K))
    (hz₂ : v ((z₂ : K) - a) < v ((g.derivative.eval a : ValRing v) : K)) : z₁ = z₂ := by
  by_contra hne
  have hd := val_deriv_eq_of_mem_ball v g a z₁ hz₁
  obtain ⟨r, hr⟩ := binomExpansion g z₁ (z₂ - z₁)
  rw [add_sub_cancel, h₁, h₂, zero_add] at hr
  have he : z₂ - z₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm hne)
  have hkey : g.derivative.eval z₁ = -(r * (z₂ - z₁)) := by
    have : (g.derivative.eval z₁ + r * (z₂ - z₁)) * (z₂ - z₁) = 0 := by
      linear_combination -hr
    rcases mul_eq_zero.mp this with h0 | h0
    · linear_combination h0
    · exact absurd h0 he
  have hev : v (((z₂ - z₁ : ValRing v)) : K) < v ((g.derivative.eval a : ValRing v) : K) := by
    have : ((z₂ - z₁ : ValRing v) : K) = ((z₂ : K) - a) - ((z₁ : K) - a) := by push_cast; ring
    rw [this]
    exact (Valuation.map_sub v _ _).trans_lt (max_lt hz₂ hz₁)
  have : v ((g.derivative.eval z₁ : ValRing v) : K) ≤ v (((z₂ - z₁ : ValRing v)) : K) := by
    rw [hkey]; push_cast
    rw [Valuation.map_neg, map_mul]
    exact mul_le_of_le_one_left' (val_le_one v r)
  rw [hd] at this
  exact absurd (this.trans_lt hev) (lt_irrefl _)

/-- **Lemma N1** (spine Part II §3), packaged: under `w(g(a)) > 2w(g'(a))` there is exactly one
root in the ball `w(z - a) > w(g'(a))`, and it satisfies the displacement and derivative
equalities. -/
theorem newton_hensel_one (g : (ValRing v)[X]) (a : ValRing v)
    (h : v ((g.eval a : ValRing v) : K) < v ((g.derivative.eval a : ValRing v) : K) ^ 2) :
    ∃! z : ValRing v, g.eval z = 0 ∧
      v ((z : K) - a) < v ((g.derivative.eval a : ValRing v) : K) := by
  obtain ⟨z, hz, hball, -, -⟩ := newton_hensel_one_exists v g a h
  exact ⟨z, ⟨hz, hball⟩, fun z' hz' => newton_hensel_one_unique v g a z' z hz'.1 hz hz'.2 hball⟩

end N1

end CFSpine
