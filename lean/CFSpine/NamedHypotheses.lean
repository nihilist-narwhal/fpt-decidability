import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.RingTheory.LocalRing.MaximalIdeal.Basic

/-!
# CF spine: the registry of named hypotheses

**Every** cited input that the CF-spine verification does not prove lives in this file, as a
`Prop`-valued definition. A theorem that depends on one takes it as an explicit argument
(e.g. `(hNk : MultivariateHensel R)`), so the dependency shows in its signature and
`#print axioms` stays at Lean's standard three. Nothing here is an `axiom` or a `sorry`.

The long-term goal is to discharge every entry. Current list:

| Name | Spine use | Source | Status |
|---|---|---|---|
| `MultivariateHensel` | Lemma N_k, Exit 2 (Part II §5) | Stacks 04GG (7)–(8) | stated |
| Cossart–Piltant (resolution, dim ≤ 3) | Bridge B(ii), Route A | CP19 Thm 1.1 via AF26 Thm 7.1 | not yet stated |
| Largeness of `𝔽_p((t))` | consequence of (L), Exits 1–2 | Pop 1996; BSF Prop 2.1(2) | not yet stated |
| Dimension-3 bridge `(R4₄)` | Bridge B(ii), Route B | AF26 Cor 7.4 | not yet stated |

The last three need algebraic-geometry vocabulary (varieties, smooth points, function fields)
and will be stated when the first theorem that uses them is formalized.
-/

namespace CFSpine

open MvPolynomial IsLocalRing

universe u

/-- The Jacobian matrix `(∂G_i/∂x_j)(a)` of a square system `G : Fin k → R[x_0..x_{k-1}]`. -/
noncomputable def jacobianAt {R : Type u} [CommRing R] {k : ℕ}
    (G : Fin k → MvPolynomial (Fin k) R) (a : Fin k → R) : Matrix (Fin k) (Fin k) R :=
  fun i j => eval a (pderiv j (G i))

/-- **Named hypothesis: multivariate Hensel lemma for square systems.**

For a local ring `R`: if `G : Fin k → R[x_0..x_{k-1}]`, `a ∈ R^k`, every `G_i(a) ∈ 𝔪` and
`det J_G(a)` is a unit, then there is a **unique** `b ∈ R^k` with `G(b) = 0` and
`b ≡ a (mod 𝔪)`.

Source: Stacks Project, Tag 04GG, items (7)–(8) (a Henselian local ring has this property
for every étale algebra with a rational point over the closed point; a standard-étale
presentation `(R[x]/(G))_{det J}` reduces the statement to that one). In the spine this is
the input to Lemma N_k (Part II §3) and hence to Exit 2 (Part II §5).

Status: cited, not proved here. Mathlib (v4.36.0) proves only the one-variable monic case
(`HenselianLocalRing`), and the one-variable non-monic case is proved in
`CFSpine/NewtonHensel.lean`. -/
def MultivariateHensel (R : Type u) [CommRing R] [IsLocalRing R] : Prop :=
  ∀ (k : ℕ) (G : Fin k → MvPolynomial (Fin k) R) (a : Fin k → R),
    (∀ i, eval a (G i) ∈ maximalIdeal R) → IsUnit (jacobianAt G a).det →
      ∃! b : Fin k → R, (∀ i, eval b (G i) = 0) ∧ ∀ i, b i - a i ∈ maximalIdeal R

end CFSpine
