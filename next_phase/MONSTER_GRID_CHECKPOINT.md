# A 1,024-variable test of simultaneous dimension reduction

Research checkpoint, 10 December 2026. We use the standing full RoS assumption for the broader decidability project. The grid calculations below are local algebra and valuation arguments and do not rely on resolution. Their target is a finite list of report inequalities over a lower valued field $K$, with a henselian fine-immediate upper $E$ in characteristic two.

> **Subsequent round.** Rational arity reductions now cover the intermediate precision range for all unit grids with the stated report demands. A new fixed-boundary obstruction quantifies the difference between retaining raw inputs and computed functions. [Updated results and open issue](GRID_GENERALIZATION_CHECKPOINT.md)

## The experiment

Place units $X_{ij}$ on an $n$-by-$n$ torus. Write $L_{ij}$ for the sum of the four corners of square $(i,j)$, choose a nonzero $s\in K$ of positive valuation $\sigma$, and report
$$
                    F_{ij}=L_{ij}^Q+sX_{i+1,j}X_{i,j+1}.
$$
The two factors occupy opposite corners that belong to the same antidiagonal. The choice of this pair matters. We ask to reproduce $w(F_{ij}-c_{ij})\ge\gamma_{ij}$ for specified lower targets and precisions. Fine and coarse hypotheses for each claim are given in the linked proofs.

The headline values are $n=32$, $Q=256$. At the first scale the product disappears and Frobenius is injective. Two residue arrays give the same reports exactly when their difference has zero four-corner sums. Such an array has entries $r_i+c_j$, with one redundancy in the $2n$ offsets. There are **63 invisible directions and 961 independent four-corner sums**. At the next scale the products couple adjacent cells along 32 cycles. For each cycle, deleting one edge leaves a path on which keeping one vertex makes the linearized system invertible.

## What scales

| Question | Research result |
|---|---|
| Do all 1,024 variables need to survive a finite-precision step? | For every unit witness and common precision $\gamma>256\sigma/255$, keep one actual vertex per antidiagonal and correct the other 992 coordinates simultaneously. The 992 selected reports become exact lower values. The other 32 keep their precision. The entire replacement is finite separable over the 32 retained vertices, in the same immediate upper. At size $n$ the bound is $n$, with threshold $Q\sigma/(Q-1)$. There are unequal-precision versions and a critical-endpoint version under residue density. The remaining finite extension need not lie in the retained henselization. [Correction and hypotheses](GRID_PRECISION_AND_FORESTS.md) |
| Can the reports be realized in $K$ itself? | At common depths $\gamma\le\sigma$ direct transfer holds. It also holds at arbitrary common depths on an explicit nonempty class identified by two ranks of leading coefficients, under the stated Cartier-basis hypotheses. There are additional cases with unequal levels. For power-of-two side lengths an antidiagonally constant family admits all output precisions, under a square-coefficient hypothesis, by inverting a nilpotent shift. [Direct low-precision proof](GRID_PRECISION_AND_FORESTS.md#direct-transfer-at-the-lower-precisions) · [Rank tests, examples and special families](GRID_REPORT_CONGRUENCES.md) |
| Is there a genuine cost to moving one input into $K$? | In an actual model of the Laurent theory there is a fine-immediate witness with all $n^2$ inputs independent and no new coarse residue transcendence. With the finite guards centered at $s$, putting any raw input in $K$ forces at least $n$ entries to change. For the same witness one entire row suffices, even with any further specified finite diagram of the point. On this same witness, changing **just one** interior entry to a function of other entries already lowers the dimension by one while preserving any given finite diagram. Doing this throughout the interior leaves exactly 63 original boundary coordinates. The all-ones grid also solves the original report guards. The lower bound measures raw rounding specifically. [Witness and proof](GRID_IMMEDIATE_WITNESS.md) |
| Is the grid just a small-dimensional family written redundantly? | For $n=32$ the generic reports have transcendence degree 1,024. The ordinary Jacobian has rank 992 on the torus, and the generic field extension has inseparable degree $256^{32}=2^{256}$. For fixed lower reports a rank test can further shrink the 32 retained anchors. On a nonempty open set of targets, every exact immediate witness is already lower. For fixed targets with finite fibers there is also a sufficiently fine threshold valid in **every** immediate extension. [Generic degree and specified anchors](GRID_BLOCK_GEOMETRY.md) · [Independent determinant proof](GRID_DIFFERENTIAL_TEST.md) · [Finite-fiber precision bound](GRID_FINITE_FIBER_PRECISION.md) |

## What remains hard

At uniform precision the first unresolved range for unrestricted unit residues in the canonical dense-residue setting is
$$
                            \sigma<\gamma<256\sigma/255 .
$$
This interval is nonempty in the intended coarse groups. Narrow width gives no induction in a nondiscrete group. Without the endpoint density hypothesis the endpoint can also need work. The sharp movement witness lies strictly inside the interval and has a lower solution. To test coverage next, take rank-deficient residues on an even grid, inside this interval, for which suitable lower centers for the input products are unavailable. The proof needs either a different joint change that lowers the dimension for the given tests, or a witnessed failure of a proposed change. Arbitrarily uneven edge demands and unrelated exact input identities also need separate treatment.

Above the breakpoint the separable remainder over up to 32 retained scalars is another open obligation for full transfer. The retained field can lose defectlessness. The result there is a dimension reduction, and positive conclusions about realization in $K$ have their own stated hypotheses. Enlarging the experiment to arbitrary extra guards on all input strata would already contain the original existential transfer problem, since zero fibers contain affine spaces of unbounded dimension. The example with all entries units does not use that embedding. [Scope of the zero-fiber observation](GRID_DIFFERENTIAL_TEST.md#exact-transfer-statements)

The grid therefore supplies both a uniform high-dimensional move and a witness that any bound on the size of a raw-coordinate rounding move must grow with dimension. Other polynomial families can have different coupling patterns. No coverage or termination theorem over arbitrary polynomials follows from this experiment.

[Finite grid and correction checks](scripts/grid_precision_checks.py) · [Cycle and determinant checks](scripts/grid_differential_checks.py) · [Cartier rank checks](scripts/grid_cartier_congruences.py) · [Earlier septic control](MOVING_COORDINATES_CHECKPOINT.md)
