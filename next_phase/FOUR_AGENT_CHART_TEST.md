# Can the next change of variables be predicted?

Research checkpoint, 10 December 2026. The decision project retains full resolution of singularities as a standing assumption. The two-scalar guarded-transfer statements below also retain the lower curve input and the monomial henselian hypotheses of the [all-branch quintic](QUINTIC_PROGRESS_CHECKPOINT.md).

Four assignments examined chart selection, a new Frobenius exponent, a third hidden direction, and polynomial perturbations. The exponent-32 balance and the characteristic-three family were chosen before their investigators received the selector. The extra dyadic comparison, the all-prime extension and the higher-contact correction came afterwards.

| Question | What the round establishes |
|---|---|
| Can one choose the next chart from the equation? | Yes, for an explicit family with a repeated factor. The frozen characteristic-two rule reads the exponents and the first-order unit coefficient and predicts two changes. It recovers the last difficult exponent-16 chart. [Selector and hypotheses](QUINTIC_CHART_SELECTION.md) |
| Does it predict the exponent-32 test? | The first displayed equation in the independent test lies outside the selector. The investigators nevertheless closed the entire chosen separated balance at $B=128u$, preserving the original $U$, by extracting one more coefficient layer. On other slopes of this balance a specific residue equality remains open. [Test, exact bounds and witness](QUINTIC_32_INDEPENDENT_TEST.md) |
| What changes with a third hidden direction? | The septic admits a rational quotient surface. Over a fixed quotient point the equation for the remaining coefficients can have no solution in any algebraic immediate extension of the quotient field. A constructed joint witness still specializes when the coordinates move together. An eighth-root branch and a quantitative approximation criterion give positive reductions, with the remaining surface-level input identified explicitly. [Septic proof and fixed-fiber obstruction](THREE_HIDDEN_SEPTIC_TEST.md) |
| How much polynomial data does the rule need? | In characteristic three, two equations can have identical first contact and first residual polynomial while one has a point in a prescribed ball and the other has none even in the upper field. Terms arbitrarily far beyond the next exponent can do this as the scales vary. The in-scope dyadic test preserves the selector's lifting comparisons despite changes in guarded existence. [Blind test, admissible comparison and post-test all-prime transverse extension](POLYNOMIAL_FAMILY_CHART_TEST.md) |

### A decrease that survives increasing contact order

A stress test within the selector investigation changed a unit coefficient from $1+A$ to $1+A^d$. Contact order can then *increase*. In a post-test calculation, a determinant-one monomial change chosen by Euclid's algorithm takes the residual repeated factor from multiplicity $q=p^j$ to multiplicity one whenever $p\nmid d$. A power removal and a simple-root lift then handle the remaining Artin–Schreier equation. This works at every prime for a specified exact family, with $d$ arbitrarily large and prime to $p$. In the worked example contact order increases from four to seventeen while the factor becomes simple at the next change. [Proof, assumptions and symbolic checks](REPEATED_FACE_TORIC_DECREASE.md)

The same calculation admits arbitrarily many extra hidden parameters appearing through specified powers inside the leading coefficient. It reduces the number of scalars to retain by one in every dimension. Full transfer in those dimensions needs the appropriate lower-arity theorem. In particular recovering a three-dimensional point over three scalars does not let one invoke the theorem for two scalars.

### What to test next

Two separate issues remain. For the local chart, the clean next stress case has $p\mid d$: the primitive change can leave a residual factor of multiplicity $\gcd(q,d)>1$. Some common-power cases reduce immediately, but the simple-root argument can fail in the others. For the dimension step, the septic gives a concrete test of simultaneous specialization when the original coefficients are determined in the upper field by purely inseparable coefficient operations on the quotient. Holding that quotient fixed fails on an actual witness. A general decision proof would need to select and terminate charts on such inputs while preserving the coupled tests.

The all-prime statements here concern specified shapes and valuation scales. The blind examples did not establish that every input reaches those shapes. The identity and valuation scripts are executable checks of the research proofs; there is no formal verification of the overall decision argument.

[Follow-up on which coordinates can stay fixed and on shared toric factors](MOVING_COORDINATES_CHECKPOINT.md)
