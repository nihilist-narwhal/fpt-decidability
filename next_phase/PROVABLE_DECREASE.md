# When a stalled lifting step forces a smaller equation

> **Subsequent round.** The previously open quintic test now transfers for every diagonal rational coefficient. The new contact-order theorem also works with arbitrarily many fully visible coefficient directions. [Updated checkpoint](ARTIN_SCHREIER_DIMENSION_CHECKPOINT.md)

Research checkpoint, 10 December 2026. These are research proof drafts, with exact arithmetic checks of the displayed identities and independent internal reviews of the two principal descents. The main progress is a well-founded integer for a family in which the degree, fiber genus and valuation precision have no fixed bound.

## The main decrease

For any prime p and $q=p^r$ with $r\ge1$, consider
$$
 y^p-y=b\bigl(z+D(U)z^{q+1}\bigr)+c .
$$
Assume the residue of U is transcendental over the lower coarse residue field, D is rational over the diagonal coefficient field, and the specified monomial scales are available. If the elementary coordinate lifts stall, the equation forces $D=J^{q^2}$ in the original rational function field. Explicit shifts return to exactly the same equation with coefficient $-J$. The new nonconstant coefficient has degree $\deg D/q^2$. The procedure makes at most $\lfloor\log_{q^2}\deg D\rfloor$ resets. Constant coefficients give a fixed curve. The proof also covers zero and nonunit transformed coordinates, and cancellation between tied leading terms. Full finite-test transfer uses the project's lower curve hypothesis. [Proof and both groups of root tests](PRIME_POWER_DESCENT.md)

The motivating balanced four-pole collision in characteristic two reduces to this normal form with $q=2$ after an integral Artin–Schreier correction. Thus every affine branch over the specified visible base transfers for every nonzero rational separation f in the stated coefficient field. This includes the reciprocal example that had survived all the earlier necessary power tests. The original surface has moving poles. The auxiliary clean curves for fixed p,q are geometrically isotrivial. [Reduction and witness recovery](FOURTH_POWER_DESCENT.md) · [Other collision branches](DECREASE_COLLISION.md)

Adding a separately varying cubic coefficient to a quintic in characteristic two gives a genus-two family with varying geometric moduli. Its tests terminate on every affine branch whenever the cubic coefficient A is not a rational sixteenth power. For a surviving branch four successive square roots of A are forced, and the varying cubic coefficient obstructs a birational reset fixing U to the same family with coefficient $A^{1/4}$. An explicit next test on the remaining critical branch is $A=U^{16}$, and then higher powers of U to distinguish a one-off coordinate recovery from an iterable one. [Proof for the quintic](VARYING_QUINTIC_DECREASE.md)

## Other measures and the boundary

| Measure | What has to happen for it to decrease |
|---|---|
| Number of nearby poles | Passing to a strict child discards poles. The terminal residue multiplicity is small enough for explicit classes of split trees of unbounded depth. [Cluster theorem](DECREASE_CLUSTER_TREE.md) |
| Local defect degree | A chart with strictly smaller residual local length or the indicated smaller inseparable multiplicity forces a drop in the p-primary local degree. Chart existence is a separate condition. [Local degree](DECREASE_LOCAL_DEGREE.md) |
| Plane-curve singularity and intersection numbers | With a geometrically reduced reference curve and enough valuation margin to control its deformation, point blowups give a strict lexicographic decrease through the terminal transverse chart. [Plane-curve proof](DECREASE_PLANE_BRANCH.md) |
| Missing residue directions and total dimension | A defectless hidden projection or the specified separably generated visible specialization strictly improves the pair. An intermediate field can fail the required tests. [Dimension arguments](DECREASE_TRANSCENDENCE.md) |

A fixed immediate extension of degree p keeps the same repeated residual root under primitive-element and center changes, even as approximation improves. A separate surface defeats every single toric direction after separate integral translations. Together these explain why increasing precision or enlarging the list of monomial projections does not supply a universal progress measure. [Fixed projection](DECREASE_PLATEAU.md) · [Toric directions and exact Frobenius rows](DECREASE_TORIC.md)

The all-dimension proof still needs a way to produce a decreasing chart for an arbitrary remaining witness, or a different specialization theorem which disposes of it. Assuming full resolution of singularities leaves this choice of chart open in the current argument. The separate nonconvex embedding question also remains. [Previous overall checkpoint](FINITE_TEST_ASSAULT.md)

[Exact Laurent-polynomial checks of the resets, signs, shifts and examples](scripts/proof_decrease_checks.py)
