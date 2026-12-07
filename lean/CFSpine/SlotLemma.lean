import CFSpine.ValuedFieldBasics
import Mathlib.Algebra.BigOperators.Fin

/-!
# CF spine, Part IV §5: the slot lemma (Lemma 5.1)

> For any `b_0, …, b_{p-1} ∈ K₂`: `w(∑_{s<p} t^s b_s^p) = p · min_s w(b_s)`.

The spine's proof uses only that the residues `1, t̄, …, t̄^{p-1}` are linearly independent over
the `p`-th powers of the residue field (true for `K₂w = K₁ = 𝔽_p((t))`, since `t ∉ K₁^p`).
We take exactly that as the hypothesis `hind`, so the lemma holds for any valued field of any
rank and needs no `p`-divisibility of the value group and no characteristic assumption.

Multiplicatively the conclusion reads `v(∑ t^s b_s^p) = (max_s v(b_s))^p`.

No `sorry` and no custom axioms.
-/

namespace CFSpine

open CFSpine.ValuedFields

universe u w

variable {K : Type u} [Field K] {Γ₀ : Type w} [LinearOrderedCommGroupWithZero Γ₀]
variable (v : Valuation K Γ₀)

/-- **Slot lemma** (spine Part IV, Lemma 5.1). -/
theorem slot_lemma (p : ℕ) [NeZero p] (t : ValRing v)
    (hind : ∀ c : Fin p → ResField v,
      ∑ s : Fin p, (resMap v t) ^ (s : ℕ) * (c s) ^ p = 0 → ∀ s, c s = 0)
    (b : Fin p → K) :
    v (∑ s : Fin p, (t : K) ^ (s : ℕ) * (b s) ^ p) =
      (Finset.univ.sup' Finset.univ_nonempty fun s => v (b s)) ^ p := by
  obtain ⟨s₀, -, hs₀⟩ := Finset.exists_max_image Finset.univ (fun s => v (b s))
    Finset.univ_nonempty
  have hsup : (Finset.univ.sup' Finset.univ_nonempty fun s => v (b s)) = v (b s₀) :=
    le_antisymm (Finset.sup'_le _ _ fun s _ => hs₀ s (Finset.mem_univ _))
      (Finset.le_sup' (fun s => v (b s)) (Finset.mem_univ s₀))
  rw [hsup]
  by_cases hπ : b s₀ = 0
  · have hall : ∀ s, b s = 0 := fun s => by
      have := hs₀ s (Finset.mem_univ _)
      rw [hπ, map_zero] at this
      exact (Valuation.zero_iff v).mp (le_antisymm this zero_le)
    simp [hall, NeZero.ne p]
  set π := b s₀ with hπdef
  have hvπ : v π ≠ 0 := fun h => hπ ((Valuation.zero_iff v).mp h)
  have hβmem : ∀ s, b s / π ∈ ValRing v := fun s => by
    rw [mem_valRing_iff, map_div₀]
    exact div_le_one_of_le₀ (hs₀ s (Finset.mem_univ _)) zero_le
  let β : Fin p → ValRing v := fun s => ⟨b s / π, hβmem s⟩
  set u : ValRing v := ∑ s : Fin p, t ^ (s : ℕ) * (β s) ^ p with hu
  have hsum : ∑ s : Fin p, (t : K) ^ (s : ℕ) * (b s) ^ p = (u : K) * π ^ p := by
    rw [hu]; push_cast
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun s _ => ?_
    simp only [β, div_pow]
    field_simp
  have hres : resMap v u ≠ 0 := by
    intro h0
    rw [hu, map_sum] at h0
    simp only [map_mul, map_pow] at h0
    have := hind (fun s => resMap v (β s)) h0 s₀
    have hβ1 : β s₀ = 1 := Subtype.ext (by simp only [β]; rw [← hπdef]; exact div_self hπ)
    rw [hβ1, map_one] at this
    exact one_ne_zero this
  rw [hsum, map_mul, map_pow, (resMap_ne_zero_iff v u).mp hres, one_mul]

end CFSpine
