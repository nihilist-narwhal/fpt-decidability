# CFSpine handoff (updated 2026-12-05)

Lean 4 formalization of the proved, stable parts of the Cartier–Frobenius spine for (R4) in dimension 4 over F_p((t)).
- Spine source: `fpt_decidability/CF_SPINE/CF_SPINE_R4_DIM4.md`.
- Manuscript: `CARTIER_FROBENIUS_GRAPH_R4_DIM4.tex`.

## Build

This folder is a standalone Lake project.
- Toolchain: Lean `v4.36.0` and Mathlib `v4.36.0`, the latest stable release as of 2026-12-05.
- To build, run from this folder:
  ```
  lake exe cache get
  lake build
  ```
- Library: `CFSpine`. The root module `CFSpine.lean` imports everything.
- Status: the build is clean. The only output is linter warnings. There is no `sorry`. `#print axioms` on the main theorems shows only `propext`, `Classical.choice` and `Quot.sound`.

## Rules for anyone continuing this work

1. **No `sorry` and no `axiom`.** Cited results that are not yet proved go in `CFSpine/NamedHypotheses.lean` as `Prop`-valued `def`s. Pass them as explicit arguments to the theorems that use them. Keep that file as the single registry, because the long-term goal is zero named hypotheses.
2. **Valuation conventions:**
   - Use multiplicative valuations `v : Valuation K Γ₀` with `[LinearOrderedCommGroupWithZero Γ₀]`, so every result holds in any rank.
   - Additive `w(x) > w(y)` is multiplicative `v x < v y`.
   - Use `ValRing v`, `ResField v` and `resMap v` from `CFSpine/ValuedFieldBasics.lean`.
   - Henselian means `[HenselianLocalRing (ValRing v)]`. Mathlib's version is monic-only. For non-monic roots, see `exists_root_of_one_add_X_add_mem` in `NewtonHensel.lean`.
3. **Check every new theorem** with `#print axioms`, and report the build status honestly.
4. **Out of scope by agreement:** the engine ops, T1, T2 and Op 5*.
5. Put new files in `CFSpine/`, add them to `CFSpine.lean`, and keep namespace `CFSpine`.

## Done

| File | Content (spine reference) |
|---|---|
| `ValuedFieldBasics.lean` | `ValRing`, `MaxIdeal`, `ResField`, `resMap` and basic lemmas. These are copied unchanged from MVLean's `Algebra/ValuedFields/Basic.lean`. |
| `NamedHypotheses.lean` | **The registry of cited inputs.** `MultivariateHensel` (N_k, Stacks 04GG). CP, largeness of F_p((t)) and the dimension-3 bridge are listed but not stated yet. |
| `NewtonHensel.lean` | Non-monic Hensel via reflection, and **Lemma N1** (II §3), in any rank. |
| `SlicingS1Plus.lean` | **Theorem S1+** (II §3), with a correction to the spine. The spine's bound `w(a'−a_k*) ≥ w(a_j−ā_j)` is false when F(P) ≠ 0. The correct form is `w(F(P₁)) ≥ min(w(F(P)), μ+w(δ))`. |
| `NewtonHenselMulti.lean` | **Lemma N_k**, from `MultivariateHensel`: existence, displacement, `w(det J_G(b)) = μ` and uniqueness. |
| `Exit2Hensel.lean` | **Exit 2, Hensel step** (II §5, E2 steps 1–3): root, minor value μ, displacement, (H2) placement, unit factors and uniqueness. |
| `WeightedChart.lean` | The chain rule; **Lemma 1.1(a)–(b)** (III §1); the exact Jacobian law; **Theorem 2.1(1)–(3)** (III §2). These hold in every characteristic. |
| `UnitPruning.lean` | **Lemma 4.1** (unit permanence) and **Lemma 4.2** (Schur-complement Jacobian) for (3′) (IV §4). The interface is the identity `U^d E_s = E'_s + E_r T_s` together with `∂_v E'_s = 0`. |
| `SlotLemma.lean` | **Lemma 5.1** (IV §5), in any rank, with no char-p assumption. |
| `LemmaCBlock.lean` | The valuation content of **Lemma C** (IV §3), under an explicit floor-weight hypothesis; **block law Thm 5.2(a)** (IV §5). |

## Next, in order

1. **Prop. 4.3: minor preservation over all `k × k` minors** (`UnitPruning.lean`).
   - It needs the column-operation invariance of the minimal minor value over a valuation ring.
2. **Existence of the (3′) decomposition `U^d E_s = E'_s + E_r T_s`**, with `E'_s` free of `y_v`.
   - Take `E_r = U y_v + R`, with U and R free of `y_v`.
   - This is degree bookkeeping in `y_v`. A possible route is `MvPolynomial` → `Polynomial` over the other variables (`MvPolynomial.optionEquivLeft` or `finSuccEquiv`).
3. **Block law Thm 5.2(b)**, comparison with the monomial minimum.
   - It goes via a `p`-basis expansion of polynomials (spine IV Lemma 1.1).
   - Related code is in MVLean's `LaurentDecidability/W12PBasisAndTilt.lean`. It is not imported here.
4. **E2+**: sharpened Exit 2, by the Cramer argument.
5. **S1+ conservation identity** (III Prop 3.1).
6. When B(ii)/B(iii), Prop H and Exit 1 are formalized, state Cossart–Piltant, largeness of F_p((t)) and the dimension-3 bridge in `NamedHypotheses.lean`.

## Lean/Mathlib API pitfalls already hit

- Name changes:
  - `Ideal.sum_mem` → `Submodule.sum_mem`.
  - `mul_le_mul_left'` is missing; use `mul_le_mul_of_nonneg_left h zero_le`.
  - `zero_le'` → `zero_le`; `not_lt_zero'` → `not_lt_zero`.
  - `push_neg` → `push Not`.
- Tactics in `Γ₀`:
  - `ring` fails in `Γ₀`; rewrite with `mul_assoc` and `mul_left_comm` instead.
  - `simp` turns `eval 0` into `constantCoeff`, so use `rw`.
- `ValuationSubring` has no `coe_sub`; use `congrArg Subtype.val` together with `push_cast`.
- `ext` on matrices over `ValRing v` goes down to the coercion level; use `funext` instead.

## Prompt for an outside agent (copy below the line)

---
You are continuing a Lean 4 formalization project. The folder is `research/fpt_decidability/lean` in the Lean-rs repository. It is a Lake project on Lean v4.36.0 and Mathlib v4.36.0. Run `lake exe cache get`, then `lake build`.

Read `HANDOFF.md` first. Then read the source file of the spine section you are working on, from `fpt_decidability/CF_SPINE/CF_SPINE_R4_DIM4.md`.

Work through the "Next, in order" list, one item at a time. For each item:
1. Read the spine's statement and proof.
2. State the theorem faithfully in Lean, in a new or existing file under `CFSpine/`. Follow the conventions in HANDOFF.md.
3. Prove it with no `sorry` and no `axiom`. If a step needs a deep external result, state that result as a `Prop`-valued `def` in `CFSpine/NamedHypotheses.lean`, cite its source, and take it as an explicit hypothesis. Never weaken the statement to make it provable without saying so.
4. Run `lake build` and `#print axioms` on the new theorems. Only `propext`, `Classical.choice` and `Quot.sound` may appear.
5. Update the tables in HANDOFF.md.

If the spine's statement turns out to be false as written, record a concrete counterexample in the docstring and prove the corrected form. The S1+ entry in HANDOFF.md is an example of this.

Do not modify the toolchain or the Mathlib version, and do not commit, without asking. Report exactly what builds and what does not.
---
