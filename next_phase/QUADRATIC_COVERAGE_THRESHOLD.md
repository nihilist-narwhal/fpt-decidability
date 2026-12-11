# Where smooth quadratic coverage meets the four-variable bound

Fix $K=\mathbb F_p((t))$ and $k=\mathbb F_p(t)$. Write $s$ for the number of homogeneous quadratic equations and $V$ for the number of homogeneous variables, including the homogenizing coordinate. Two statements put the full two-block problem next to a region where coverage is automatic.

1. If $V>4s$, every system of $s$ homogeneous quadrics over $K$ has a nonzero common zero. This holds for arbitrary coefficients, including singular systems.
2. For each fixed rational $\varepsilon>0$, deciding coverage in the restricted range $4-\varepsilon<V/s\le4$ is as hard as arbitrary universal–existential truth over $(K,t)$ under the standing resolution hypothesis. The fibers in the reduction can all be smooth geometrically integral Fano complete intersections over a principal open in affine space. The additive deficit $4s-V$ in the reduction can grow with the input.

## Automatic coverage above four

First take coefficients in $k$, clear denominators, and bound the degrees in $t$ of the resulting coefficients by $H$. Substitute polynomials of degree at most $D$ in each unknown. The coefficient equations over $\mathbb F_p$ consist of at most $s(2D+H+1)$ homogeneous quadrics in $V(D+1)$ variables. When $V>4s$, choose $D$ large enough that the number of variables exceeds the sum of the degrees of the equations. Chevalley–Warning gives a number of common zeros divisible by $p$. The zero tuple is one, so a nonzero tuple exists. This gives an exact projective point over $k$.

For coefficients in $K$, scale the equations to be integral and approximate their coefficients to successive depths by elements of $\mathbb F_p[t]$. For each approximation the preceding argument gives a point. Normalize a homogeneous vector so that its coordinates are integral with one unit. The primitive integral vectors form a compact subset of $\mathcal O^V$. A convergent subsequence has a primitive limit satisfying the original equations. This verifies the bound over the standard field, without a resolution hypothesis.

## Padding the universal family

Start with the [smooth quadratic coverage reduction](SMOOTH_PROJECTIVE_COVERAGE_REDUCTION.md). Before perturbation the equations have a congruence precision $0\ne A\in t\mathcal O$, a homogeneous coordinate $T$, and a group of slack and guard pivots whose old determinant has valuation $m v(A)$. The original paired-guard construction, on $n$ free variables and $m$ slack rows, has $g=\lceil(n+m)/2\rceil$ guards, $V=1+n+m+g$ and $s=m+g$. In particular $V\le4s$ for $n,m\ge1$.

Choose $\alpha$ giving a basis $1,\alpha$ of the quadratic constant extension of $\mathbb F_p$. Let $N(U_1+\alpha U_2)$ be its binary norm form. It is anisotropic over the residue field, and is also the norm on constant-extension pairs over $K$. For each padding row insert four fresh homogeneous variables with equation
$$
N(U_1+\alpha U_2)+tN(U_3+\alpha U_4)=T^2.
$$
When $T=1$, the four coordinates $(1,0,0,0)$ give an integral point with a unit derivative in one direction of the first pair. In characteristic two choose a direction of nonzero trace, which exists for a separable quadratic extension. Thus the padded rows leave the old determinant valuation unchanged in the Hensel calculation. Keep the three unused coordinates per row fixed there. Perturb the padded quadrics as well as all the other rows by integral errors of valuation greater than $2m v(A)$ and greater than one, as in the original reduction.

Conversely take any normalized projective solution of the perturbed system. If $T$ is a nonunit the old guards force all old coordinates to be nonunits, even if a new coordinate is a unit, since every new coefficient error has valuation greater than one. If a new block has a unit, its left side has valuation zero when the first pair contains a unit, and valuation one when only the second pair does. This follows from anisotropy of the residue norm and excludes cancellation between the two summands. Both values are incompatible with $T^2$ of valuation at least two and the allowed coefficient errors. Thus $T$ is a unit, and the original congruences are recovered. The good smooth locus in the full perturbed coefficient space is populated by the same Bertini and density argument as before. Its principal open can be computed as in the earlier construction.

Each new equation adds four variables. The deficit $4s-V$ is unchanged and $V/s$ tends to four from below. Choose the number of rows to obtain any prescribed positive relative gap and, if desired, any prescribed lower bound on the index in the adjunction formula $-K_X=(V-2s)H$. This supplies a many-one reduction to the stated range. Conversely its coverage question is a universal–existential field sentence by the projective chart equations.

At equality there already exist empty smooth examples for every $s\ge1$. Begin with $s$ disjoint four-variable norm blocks whose right sides are zero. At a primitive vector at least one block has valuation zero or one. Perturb all coefficients by multiples of $t^2$. That block still cannot vanish. Choose perturbations in the nonempty Zariski-open locus of smooth positive-dimensional complete intersections over $k$, using the density of such small coefficients. These examples establish sharpness of the automatic-point bound. They do not establish the complexity of deciding the equality case. Padding changes the ratio while preserving the deficit, so a theorem for fixed deficit would need another argument to reach the entire field problem.
