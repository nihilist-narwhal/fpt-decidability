import CFSpine.Exit2Hensel

/-!
# CF spine, Part IV §4: (3′) unit pruning — permanence and the Schur-complement Jacobian

**(3′)** eliminates `y_v` using a row `E_r = U y_v + R` (with `U, R` free of `y_v` and
`U(P)` a unit): each other row becomes `E'_s = U^{d_s} E_s|_{y_v = -R/U}`, a polynomial free of
`y_v`. The defining algebraic fact is that `y_v ↦ -R/U` is a root of `E_r`, so

  `U^{d_s} E_s = E'_s + E_r · T_s` for some polynomial `T_s`.          (★)

We take (★), together with `∂_v E'_s = 0`, as the interface: it is what the construction
produces, and everything in the spine's Lemma 4.2 follows from it.

Verified:
* **Lemma 4.2** (`schur_jacobian`): at a point `P` with `E_s(P) = E_r(P) = 0`,
  `J_rv · ∂_jE'_s(P) = U(P)^{d_s} (J_rv J_sj − J_sv J_rj)`, i.e. the Jacobian of the pruned
  state is `U(P)^{d_s}` times the Schur complement. Pure ring algebra, any characteristic
  (the `d_s U^{d_s-1} ∇U · E_s` term vanishes because `E_s(P) = 0`, also when `p ∣ d_s`).
* **Lemma 4.1** (`unit_permanence`): if `w(U(P)) = 0` then `w(U(Q)) = 0` for every integral
  `Q ≡ P (mod 𝔪)`.

Prop. 4.3 (minor preservation over all `k × k` minors) is not formalized yet.
-/

namespace CFSpine

open MvPolynomial CFSpine.ValuedFields

universe u w

section Schur

variable {R : Type u} [CommRing R] {σ : Type*}

/-- **Lemma 4.2** (spine Part IV §4), multiplied out so that no division is needed. -/
theorem schur_jacobian (Es Er E' T U : MvPolynomial σ R) (d : ℕ) (v j : σ)
    (hstar : U ^ d * Es = E' + Er * T) (hE'v : pderiv v E' = 0) (P : σ → R)
    (hEs : eval P Es = 0) (hEr : eval P Er = 0) :
    eval P (pderiv v Er) * eval P (pderiv j E') =
      eval P U ^ d * (eval P (pderiv v Er) * eval P (pderiv j Es) -
        eval P (pderiv v Es) * eval P (pderiv j Er)) := by
  have hj := congrArg (fun G => eval P (pderiv j G)) hstar
  have hv := congrArg (fun G => eval P (pderiv v G)) hstar
  simp only [Derivation.leibniz, smul_eq_mul, map_add, map_mul, hEs, hEr, mul_zero, zero_mul,
    add_zero, zero_add, hE'v, map_zero, map_pow] at hj hv
  -- hj : U^d ∂_jEs = ∂_jE' + T ∂_jEr ;  hv : U^d ∂_vEs = T ∂_vEr
  linear_combination (eval P (pderiv v Er)) * hj.symm + (eval P (pderiv j Er)) * hv

end Schur

section Permanence

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀) {σ : Type*} [Fintype σ]

/-- **Lemma 4.1** (spine Part IV §4): transported units stay units at every integral point
congruent to `P` modulo `𝔪`. -/
theorem unit_permanence (U : MvPolynomial σ (ValRing v)) (P Q : σ → ValRing v)
    (hU : v ((eval P U : ValRing v) : K) = 1)
    (hQ : ∀ i, v ((Q i : K) - P i) < 1) :
    v ((eval Q U : ValRing v) : K) = 1 := by
  obtain ⟨γ, hγ1, hγ⟩ : ∃ γ : Γ₀, γ < 1 ∧ ∀ i, v ((Q i : K) - P i) ≤ γ := by
    rcases isEmpty_or_nonempty σ with he | he
    · exact ⟨0, zero_lt_one, fun i => (IsEmpty.false i).elim⟩
    obtain ⟨i₀, -, hi₀⟩ := Finset.exists_max_image Finset.univ
      (fun i => v ((Q i : K) - P i)) Finset.univ_nonempty
    exact ⟨_, hQ i₀, fun i => hi₀ i (Finset.mem_univ _)⟩
  have h := (val_eval_sub_le_of_forall' v U P Q γ hγ).trans_lt hγ1
  rw [← hU] at h
  exact (val_eq_of_val_sub_lt v h).trans hU

end Permanence

end CFSpine
