import CFSpine.SlotLemma

/-!
# CF spine, Part IV §3 and §5: Lemma C (exceptional clearance) and the block law

* **Lemma C** (`lemmaC_clearance`), the valuation content. Let `0 < w(y_c) < ∞` be the centre
  and `w_e` a **floor weight** for the exceptional coordinate `y_e`
  (`w_e v_c ≤ v_e < (w_e + 1) v_c`). Then `y_e' = y_e / y_c^{w_e}` has
  `0 ≤ w(y_e') < v_c`, and `w(y_e') = 0` exactly when `v_e = w_e v_c`. The spine notes floor
  weights exist automatically only in rank 1, and that Lemma C is false without them
  (lexicographic `ℚ²`); so the floor-weight hypothesis is taken explicitly here, and the
  statement then holds for any value group.
* **Block law, Thm 5.2(a)** (`block_value`):
  `w(y^α(P) ∑_s t^s C_{α,s}(P)^p) = ⟨α, v⟩ + p · min_s w(C_{α,s}(P))`, from the slot lemma.
  Part (b) (comparison with the monomial minimum) needs the `p`-basis expansion of polynomials
  and is not formalized yet.

Multiplicative notation: additive `n v_c ≤ v_e` is `v_e ≤ v_c^n`.
-/

namespace CFSpine

open CFSpine.ValuedFields

universe u w

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀)

/-- **Lemma C** (spine Part IV §3), valuation content, under the floor-weight hypothesis. -/
theorem lemmaC_clearance (ye yc : K) (hyc : yc ≠ 0) (n : ℕ)
    (hfloor_le : v ye ≤ v yc ^ n) (hfloor_lt : v yc ^ (n + 1) < v ye) :
    v yc < v (ye / yc ^ n) ∧ v (ye / yc ^ n) ≤ 1 ∧
      (v (ye / yc ^ n) = 1 ↔ v ye = v yc ^ n) := by
  have hvc : v yc ≠ 0 := fun h => hyc ((Valuation.zero_iff v).mp h)
  have hpos : 0 < v yc ^ n := pow_pos (zero_lt_iff.mpr hvc) n
  rw [map_div₀, map_pow]
  refine ⟨?_, ?_, ?_⟩
  · rw [lt_div_iff₀ hpos, ← pow_succ']; exact hfloor_lt
  · rw [div_le_one₀ hpos]; exact hfloor_le
  · rw [div_eq_one_iff_eq hpos.ne']

/-- **Block law, Thm 5.2(a)** (spine Part IV §5). -/
theorem block_value (p : ℕ) [NeZero p] (t : ValRing v)
    (hind : ∀ c : Fin p → ResField v,
      ∑ s : Fin p, (resMap v t) ^ (s : ℕ) * (c s) ^ p = 0 → ∀ s, c s = 0)
    (ya : K) (C : Fin p → K) :
    v (ya * ∑ s : Fin p, (t : K) ^ (s : ℕ) * (C s) ^ p) =
      v ya * (Finset.univ.sup' Finset.univ_nonempty fun s => v (C s)) ^ p := by
  rw [map_mul, slot_lemma v p t hind C]

end CFSpine
