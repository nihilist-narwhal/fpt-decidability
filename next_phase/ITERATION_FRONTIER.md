# Where an iterative coordinate rule works, and where it meets the full problem

> **Subsequent round.** In nondense pairs, successful polynomial anchors can require unbounded degree. A single translated slope suffices whenever the finite smooth chart diagram has a lower point. [The nondense test and its limits](NONDENSE_ANCHOR_CHECKPOINT.md)

Research checkpoint, 10 December 2026. The starting point was a 31-layer example made tractable by retaining one derived coordinate. The standing assumption for the decidability project is full RoS. The new arguments below do not need RoS themselves.

| Question | Result of this round | Scope |
| --- | --- | --- |
| Can a rule choose the next coordinate and terminate? | Pick the monomial direction closest in valuation to a root of a factor being tested. It can be fixed over the lower field without losing any other test. At most one step per dimension. | All primes, degrees and dimensions over a henselian defectless base in a fine-immediate extension, for polynomials factoring into monomials and factors supported on affine lines. The choice uses the upper witness. |
| How much broader can the same proof obligation get? | Allowing linear trinomials alongside quadratic binomials already represents arbitrary polynomial congruence systems on units. | All primes, with arbitrarily many variables and tests. For the project's immediate pairs, transfer for this class is equivalent to existential transfer. |
| Is the large grid inherently simpler? | A single uniform zero-target grid law simulates those circuits, with affine comparisons on cells in only two columns. Conversely any legal filled board decodes a source solution. | Characteristic two, fixed power (even 2), varying side length and precision, nonlocal affine comparisons. With only the specified one-direction tests on half-periodic labels there is a positive transfer theorem. |
| Could every successful step keep some rational function of the witness? | In each dimension at least two there are smooth exact systems for which the original function field contains solutions of only full or zero transcendence degree. A separating anchor does allow degree of transcendence one after a henselian lift. | Explicit dense elementary Laurent pair. An inseparable anchor can encode all the original parameters, even in one scalar. |

[Direction selection, rank-two reduction and positive grid chart](CHARACTER_DIRECTION_DESCENT.md) · [Grid encoding and decoding proof](GRID_CIRCUIT_UNIVERSALITY.md) · [Rational obstruction and henselian escape](RATIONAL_DESCENT_ON_SIMPLE_ABELIAN_VARIETIES.md)

## Next research question

For a generic smooth witness with a separating system of parameters, can one choose which parameter to keep so that the others admit lower replacements **to the particular precisions needed for Hensel lifting and the finite tests**? The abelian example proves why leaving the rational function field can be necessary. At nonstandard depths an immediate subfield need not be dense, so the density argument in that example cannot supply the required replacements. A decisive stress test would be a nondense pair where every separating choice incurs an unattainable approximation, or a theorem forcing one admissible choice. The circuit encoding explains why handling every affine comparison on a grid would already settle the existential transfer question. These are distinct from the other obligations in the first-order decidability route.

## Checks

The [finite arithmetic verifier](scripts/grid_circuit_checks.py) exhausts the small characteristic-two wire gates with all unit auxiliary candidates, checks signs at primes three and five, and constructs and perturbs periodic boards with powers 2, 4 and 256. The statements at arbitrary depth and dimension rest on the proofs above. Full first-order decidability remains open.
