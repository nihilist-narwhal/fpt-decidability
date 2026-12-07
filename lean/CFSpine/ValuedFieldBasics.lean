import Mathlib.RingTheory.Valuation.ValuationSubring
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.RingTheory.Henselian

/-!
# Valued-field basics used by the CF-spine formalization

A self-contained copy of the few definitions and lemmas the CF-spine files need from David's
`MVLean/Algebra/ValuedFields/Basic.lean` (perfect-hull formalization), so that this project
does not depend on the MVLean package. Statements and proofs are unchanged.
-/

namespace CFSpine.ValuedFields

universe u v

variable {K : Type u} [Field K] {Γ₀ : Type v} [LinearOrderedCommGroupWithZero Γ₀]

/-- The valuation ring `𝒪 = {x ∈ K | v x ≤ 1}`, as a `ValuationSubring`. -/
abbrev ValRing (v : Valuation K Γ₀) : ValuationSubring K :=
  v.valuationSubring

/-- The maximal ideal of `ValRing v`. -/
abbrev MaxIdeal (v : Valuation K Γ₀) : Ideal (ValRing v) :=
  IsLocalRing.maximalIdeal (ValRing v)

/-- The residue field `𝒪 / 𝔪`. -/
abbrev ResField (v : Valuation K Γ₀) : Type u :=
  IsLocalRing.ResidueField (ValRing v)

/-- The residue map `𝒪 → 𝒪 / 𝔪`. -/
abbrev resMap (v : Valuation K Γ₀) : ValRing v →+* ResField v :=
  IsLocalRing.residue (ValRing v)

variable (v : Valuation K Γ₀)

@[simp]
theorem mem_valRing_iff (x : K) : x ∈ ValRing v ↔ v x ≤ 1 := Iff.rfl

@[simp]
theorem mem_maxIdeal_iff (a : ValRing v) : a ∈ MaxIdeal v ↔ v (a : K) < 1 :=
  v.mem_maximalIdeal_iff

theorem resMap_eq_zero_iff (a : ValRing v) : resMap v a = 0 ↔ v (a : K) < 1 := by
  rw [← RingHom.mem_ker, IsLocalRing.ker_residue, mem_maxIdeal_iff]

theorem resMap_ne_zero_iff (a : ValRing v) : resMap v a ≠ 0 ↔ v (a : K) = 1 := by
  rw [ne_eq, resMap_eq_zero_iff]
  have hle : v (a : K) ≤ 1 := a.2
  constructor
  · intro hlt
    exact le_antisymm hle (not_lt.mp hlt)
  · intro heq
    rw [heq]
    exact lt_irrefl 1

theorem val_eq_of_val_sub_lt {x y : K} (h : v (x - y) < v y) : v x = v y := by
  have hxy : x = (x - y) + y := (sub_add_cancel x y).symm
  rw [hxy, v.map_add_of_distinct_val h.ne, max_eq_right h.le]

end CFSpine.ValuedFields
