# What survives when both quintic directions are hidden

> **Later result.** Every witness on the separated positive tie now transfers under the lower curve input. The full calculation also handles the colliding roots below $B/40$. [Current results and remaining cases](QUINTIC_PROGRESS_CHECKPOINT.md)

Research proof drafts, 10 December 2026. In the previous round the coefficient parameter of a wild quintic was visible after coarse reduction. This round tests witnesses whose field has transcendence degree two over K but whose coarse residue adds **zero** transcendence degree. The fixed-parameter strategy fails on an explicit guarded point. Several joint charts still work. An all-branch theorem for this two-hidden quintic remains open.

The common standing hypotheses are the fine-immediate henselian pair, the coarse residue inside $\mathbb F_2((t))$, the indicated negative monomial scale $b$ and its roots, and $c\in K$ coarse integral. The general transfer results use the project's lower curve input, in addition to the standing full resolution assumption for the decision project.

## A genuine obstruction at a point that does transfer

For $y^2+y=b(z+U^{16}z^3+z^5)+c$, there is a witness with two algebraically independent hidden parameters and one polynomial valuation inequality in U,z which no point can satisfy in $K(U)^{h_v}$ while keeping the given U. The proof bounds the best possible approximation to a missing square root and shows that the inequality demands strictly better precision. Both hidden parameters have bounded approximation cuts. Permitting both to move transfers every finite joint test on this constructed witness, by two successive specializations. The obstruction also occurs over a lower model of the Laurent-field theory. It rules out this fixed henselization, without excluding replacements in other finite immediate extensions. [Construction, explicit guard and target-model version](TWO_HIDDEN_QUINTIC_WITNESSES.md)

## Uniform results

For every integer $m\ge0$, the equation with $A=U^{2^m}$ transfers on **every** branch with $w(U)\le0$. This includes points at which neither parameter is visible. At a critical point the two relevant roots can be separated. Translating and rescaling returns to a cubic whose coefficient is an explicitly known power. Each exact reset divides that exponent by four. The final rational function has a simple root after normalization at the *actual* parameter, including algebraic coarse residues. The decreasing integer therefore survives arbitrarily high Frobenius powers in this range. [Uniform proof](HIDDEN_QUINTIC_ALL_FROBENIUS_POWERS.md)

There is a separate family-wide result. Fix a one-dimensional coefficient curve, the exponent j prime to p, and the rational function L in $y^p-y=bz^jL(P,z^p)+c$. Its coefficient reductions outside a **finite set of closed points** all admit transfer, including witnesses with coarse residue transcendence degree zero over Kw. The localizations needed by the proof can be collected in a finite tree. Valuation scales and finite guards do not change the exceptional set. A single exceptional reduction can still contain infinitely many approaches of different depths. There is no uniform cardinality claim as L varies. [Cofinite open theorem](HIDDEN_COEFFICIENT_OPEN.md)

## Positive-value branches for the sixteenth power

Write $B=-w(b)>0$, $u=w(U)>0$ and $d=1+U^8z+z^2$.

| Range | Result |
|---|---|
| $u\ge B/32$ | Every point transfers. Two rescaled equations cover the boundary cancellations. [Positive-value proof](TWO_HIDDEN_POSITIVE_SHELLS.md) |
| $w(d)>16u$ | The two critical roots separate at the witness. All these points transfer except possibly when $u<B/48$ **and** $w(d)=B/4+4u$. This range condition applies to this interior only. [Interior calculation](HIDDEN_QUINTIC_UNITS.md) |
| $0<u<B/32$ generally | A branch surviving the first tests has $w(z-1)=4u$ and $w(z-1-U^4)=6u$, with specified matching residues. Below $B/40$ a third match at $7u$ is also necessary. The subsequent cubic has two coupled parameters. [Conditions and exact equation](TWO_HIDDEN_POSITIVE_SHELLS.md) |

The residual tie is real. One witness has $B=64$, $u=1$, and $w(d)=20$. Its parameter cannot be approximated by a lower-field coefficient at the precision required to freeze it, and the tied residual polynomial has a multiple root. That point nevertheless transfers under the lower curve input by a third construction. Although z itself is a nonsquare, subtracting a known K-constant yields an exact eighth power. The difference in the right side is small, and all original coordinates can be recovered. This supplies a test for similar witnesses. It gives no argument that such a recoverable perturbation exists at every point. [Witness on the tie](POSITIVE_QUINTIC_TIE_WITNESS.md) · [Perturbed Frobenius lift](RANK_ZERO_QUINTIC_TWISTS.md)

## Interpretation and next test

The positive result is strongest where the local variable can follow one exact critical root. The obstruction is strongest where a proposed proof tries to keep an invisible coefficient fixed. One next test is to keep $B=64$, $u=1$ and the tied valuations above, but allow z to have independent imperfect-field components at precision relevant to the equation. A proof now needs a joint chart or a finite-test specialization without assuming an exact root of z or an arbitrarily good lower approximation to U.

There is also a quantifier limitation. Even an ordinary smooth chart, if required to transfer **all** coupled finite tests over every immediate upper field, can encode arbitrary two-scalar tests by contracting the input into its coordinate balls. In the project’s setting the rank-zero version already recovers the lower curve obligation. Simplifying the equation locally does not, by itself, remove that hypothesis. [Chart equivalence and exact scope](RANK_ZERO_QUINTIC_TWISTS.md)

[Exact checks of translations, scale changes, critical factorizations and the guard](scripts/two_hidden_quintic_checks.py)
