# The nondense separating-coordinate test

> **Coupled septic tests (10 Dec).** On the strict slope branch, deep affine intercept tests transfer with both coefficients fixed. One quadratic test forces full dimension in every compatible immediate upper. Every finite diagram here descends through a test-dependent quadratic extension. A monic-polynomial theorem gives a terminating descent in every prime when discarded parameters disappear in the reduction. [Proofs, scope and next question](SEPTIC_COUPLED_GUARD_CHECKPOINT.md)

The [previous checkpoint](ITERATION_FRONTIER.md) asked whether lack of density could defeat every separating coordinate for a finite diagram of a generic smooth point. Two results distinguish the existence of a coordinate from a method for finding it. The standing assumption for the decidability project is full RoS; neither argument below uses it.

| Tested assertion | Outcome |
| --- | --- |
| A fixed bound on polynomial coordinate degree suffices across presentations. | False, even in dimension two at a lower model of the Laurent theory where every diagram in the example transfers. For any prescribed $M\ge2$, the least successful polynomial degree for one fixed diagram is exactly $M$. |
| A finite list of low-degree rational functions suffices for every diagram at a fixed witness. | False already for linear fractions on one smooth surface. A finite set of additional lower tests defeats all proposed choices simultaneously, and the enlarged diagram still transfers. |
| A smooth chart diagram that has a lower point might nevertheless defeat every separating coordinate because of nondensity. | False. From a lower point and any two members of an étale coordinate system, a translated ratio of linear forms gives a witness in its one-scalar henselization. Conversely a witness in any such one-scalar henselization implies a lower point under the fine henselian defectless and immediate hypotheses. |

In the example, the lower-degree polynomial sees one residue that encodes all original parameters. Fixing its value forces the replacement to have full dimension. A low-degree fraction can evade this only by having both normalized numerator and denominator vanish at the replacement in the coarse residue. Its field denominator stays nonzero. The diagram may test a finite list of earlier denominators, but the next ratio may use a new one.

[Polynomial bound, shared-p-basis witness and finite-list obstruction](UNBOUNDED_POLYNOMIAL_ANCHOR_DEGREE.md) · [Equivalence, construction of the slope and local Hensel proof](NONDENSE_LINEAR_FRACTIONAL_ANCHORS.md)

## A coefficient-based slope on the wild septic

On the project's characteristic-two septic, a slope can also be computed at a center which fails the equation. It cancels the quadratic term. A strictly positive cubic error margin then gives a simultaneous correction of the argument and ordinate by Hensel. On a nondense branch with two algebraically independent upper coefficients, both coefficients can stay exactly fixed. Their field's henselization suffices for the two moving variables, with an explicit error bound. For an odd negative residual value neither coordinate axis through the chosen center admits a solution in the specified neighborhood. On the diagonal coefficient slice there is an exact endpoint where the selected slope also fails. The same cancellation principle applies to Artin–Schreier equations in every characteristic and allows arbitrary higher degree.

[Calculation, nonstandard example, endpoint and surviving tests](WILD_SLOPE_CANCELLATION.md)

## Where this leaves the decision problem

Finding a chart diagram in a target immediate pair that defeats *all* rational choices would already disprove existential transfer for that pair. It is possible to prove that a particular strategy fails while transfer still holds, as the polynomial and finite-list examples demonstrate. Conversely the translated-slope construction starts with a suitable lower point, so it cannot establish general transfer by itself.

The next discriminating test is to obtain an admissible slope **from the upper witness and the equations**, on a wild family where transfer is still open. The coefficient-based lift above handles one branch. A next test is the unrestricted simultaneous bounded-cut septic problem in the [moving-coordinates checkpoint](MOVING_COORDINATES_CHECKPOINT.md#the-next-proof-obligation). In a proposed slope chart it is enough to certify one lift over the slope's henselization; the slope theorem then supplies transfer. A proof confined to denominators of unchanged coarse value misses the demonstrated mechanism. A list of failed centers cannot certify failure of transfer. To rule out transfer for the pair one would instead need a finite upper-soluble diagram with a genuine lower-field exclusion. The separate value-group step toward first-order decidability remains open.

The [arithmetic verifier](scripts/nondense_anchor_checks.py) checks the monomial collisions at the asserted degree, local slope lifts to 128 digits, and the original septic equation to 64 normalized digits on nine cases. The nondensity, separability, unbounded-degree theorem and transfer equivalence are mathematical arguments, not conclusions of the finite computation.
