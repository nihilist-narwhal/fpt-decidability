# One smooth hypersurface just below the automatic-point bound

Let $K=\mathbb F_p((t))$, $k=\mathbb F_p(t)$, with $t$ named. Fix any computable nondecreasing unbounded function $g$ on positive integers with positive integer values. Under the standing resolution hypothesis, the following two decision problems are computably many-one equivalent.

* Decide universal–existential ring sentences over $(K,t)$.
* Decide point coverage $X(K)\to B_0(K)$ for families of **single smooth geometrically integral projective hypersurfaces** of degree $d$ in $V'$ homogeneous variables, with $0\le d^2-V'\le g(d)$. The base $B_0$ can be restricted to a principal open in affine space over $k$. The fibers can have arbitrarily high Fano index.

Here $d$ grows with the input. The result allows a band whose width grows as slowly as prescribed. It leaves the problem at a fixed additive deficit open. It also gives a route to higher quantifiers: an effective existential definition, with parameters free, of absence of $K$-points for every family produced here would give the uniform complementation step in the [full decision route](DECISION_ROUTE_THROUGH_SMOOTH_QUADRICS.md).

## Starting presentation

Use the [integral congruence and quadratic guards](SMOOTH_PROJECTIVE_COVERAGE_REDUCTION.md) under the [two-block equivalence](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md). Work **before** any generic perturbation. At fixed integral parameters and nonzero $A\in t\mathcal O$, write the $s$ homogeneous quadratic rows as $H_1(X),\ldots,H_s(X)$ with integral coefficients, in $V$ homogeneous variables including $T$. If needed use the four-variable padding rows of the [quadratic bound](QUADRATIC_COVERAGE_THRESHOLD.md). This preserves $\delta=4s-V\ge0$. These presentations have the following two properties.

* For a successful instance there is a normalized integral vector with $T=1$ and all $H_i=0$. In affine coordinates with $T=1$, a square minor in $s$ witness coordinates has determinant of valuation $m v(A)$, where $m$ is the number of original slack rows. The padding rows have unit pivots.
* For an unsuccessful instance, every primitive integral $X$ has some $v(H_i(X))<2v(A)$. Indeed, if all the rows vanished modulo $A^2$, the quadratic integrality guards would force $T$ to be a unit. If new padding coordinates furnished the only unit, a padding norm block would have valuation zero or one with $T$ a nonunit, which also excludes vanishing modulo $A^2$. Dividing by $T$ would give a solution of the original congruences modulo $A$.

A primitive vector here has at least one unit coordinate. Small perturbations used to ensure smoothness will be made only after the following compression.

## Compress the rows without losing a derivative

Let $L_s/K$ be the unramified constant extension of degree $s$ and choose an integral constant basis $e_1,\ldots,e_s$ lifting a residue basis. Set $b=A^2$, $d=2s$, and form a single homogeneous polynomial
$$
F(X)=N_{L_s/K}\left(\sum_{i=1}^s e_i H_i(X)+b T^2\right)-b^s T^{2s}.
$$
All norm forms are computable over $\mathbb F_p$ by a multiplication determinant. The norm of a nonzero vector in this basis has valuation $s$ times the minimum coefficient valuation, by reduction of its primitive unit.

At a successful point $F(X)=0$. On the fixed $T=1$ chart, the derivative on the $s$ selected witness coordinates is the row $b^{s-1}(\mathrm{Tr}(e_i))_i J$, where $J$ is the old invertible minor matrix. The trace row has a unit entry by separability of the finite residue extension. This remains true when $p$ divides $s$. Multiplication on the right by the integral adjugate of $J$ shows that at least one partial derivative has valuation at most
$$
(s-1)v(b)+m v(A).
$$
Thus a scalar Hensel correction survives sufficiently small arbitrary changes of all coefficients.

For an unsuccessful instance and primitive $X$, put $h=\min_i v(H_i(X))<v(b)$. Adding $bT^2$ cannot change the value $h$ in the extension. Its norm has valuation $sh$, strictly below that of $b^sT^{2s}$, so $v(F(X))=sh<sv(b)$. In particular $F$ has no nonzero zero, and at **every** nonzero $X$ the only possible valuation classes modulo $d$ are $0$ and $s$. To see the last assertion on a nonprimitive vector, normalize it and use homogeneity of degree $d$.

## Fill the other valuation classes

For every $r\in\{0,\ldots,d-1\}\setminus\{0,s\}$ add $d$ fresh homogeneous coordinates $Z_r$ and form
$$
G(X,Z)=F(X)+\sum_{r\ne0,s}t^r N_{L_d/K}(Z_r).
$$
In an unsuccessful instance, every nonzero summand has a different valuation class from the others. The minimum is unique. At a primitive combined vector its valuation is at most $\max(sv(b),d-1)$: either $X$ is primitive or a norm block is primitive. In a successful instance use the previous point with all new coordinates zero. The derivative bound is unchanged.

Now perturb every degree-$d$ coefficient independently by $A^M u$, $u\in\mathcal O$, for instance $M=4s+2m+4$. This exceeds both twice the derivative bound and the unsuccessful valuation bound when measured in fine valuation. A successful point lifts by Hensel in its one pivot coordinate. An unsuccessful instance stays empty on all normalized projective tuples. Both statements hold for **every** allowed perturbation. The smooth hypersurfaces contain a nonempty open in the full coefficient space by Bertini for the Veronese embedding in any characteristic. Positive-dimensional smooth hypersurfaces here are geometrically integral. Use a computable nonzero polynomial whose principal nonvanishing locus is in that open. For each old input the integral perturbations are Zariski dense, so some admissible good perturbation exists. As in the quadratic reduction, parameterize the integral coordinates by $u=z/(z^2-t)$ on its affine principal domain, retaining all prescribed nonvanishing conditions. The parameter base is a principal open; the families over it are smooth and projective.

The variable count is
$$
 V'=V+d(d-2)=d^2-(4s-V)=d^2-\delta.
$$
Before compression add as many four-variable quadratic padding rows as needed to make $g(2s)\ge\delta$, the fiber dimension positive and $V'-d$ as large as desired. This is a terminating computation because padding keeps $\delta$ fixed while increasing $s$. The anticanonical bundle is $\mathcal O(V'-d)$ by adjunction. This proves the forward reduction. The reverse writes the projective point test on finitely many affine charts. For the uniform absence assertion, use the same pointwise success and failure equivalence at each precision and the parameterwise projective replacement in the quadratic reduction. Witnesses for a good perturbation, its nonzero scale, and the existential absence formula can all be quantified existentially.

For comparison, a homogeneous form of degree $d$ in more than $d^2$ variables over $K$ always has a nonzero zero. Over $k$ substitute polynomial unknowns of degree at most $D$. Clearing coefficients of degrees at most $H$ gives at most $dD+H+1$ homogeneous degree-$d$ equations over $\mathbb F_p$. For large $D$ the $V'(D+1)$ scalar unknowns exceed the sum of the degrees, so Chevalley–Warning applies. Approximation of coefficients and compactness of normalized projective vectors gives the result over $K$. At $V'=d^2$ the homogeneous form $\sum_{r=0}^{d-1}t^r N_{L_d/K}(Z_r)$ has no point by distinct valuation classes. Arbitrarily small generic degree-$d$ perturbations preserve emptiness and give smooth examples for $d\ge2$. The automatic-point bound and this equality example do not provide an absence test throughout the band.

## Restricting to degrees prime to the field characteristic

In fact fix any prime $\ell\ne p$. The reduction still works with degrees restricted to powers of $\ell$. Set $e=\ell$, homogenize all original slack equations at degree $e$, and use a separate guard $Z_j^e=T^e+t V_j^e$ for each old integral coordinate. In the chart $T=1$ this admits a root congruent to 1 with derivative a unit. If $T$ is a nonunit and $V_j$ a unit the right side has valuation one, which excludes an exact congruence of precision at least $e$ in normalized coordinates. When all old $V_j$ are nonunits, these guards exclude unit $Z_j$ as well. The separate-guard version has $V=1+2(n+m)$, $s=n+2m$ before padding, so $e^2s-V\ge0$.

Use degree-$e$ padding equations
$$
 \sum_{j=0}^{e-1}t^j N_{L_e/K}(U_j)=T^e,
$$
one on $e^2$ new coordinates per row. A primitive block has left side of valuation at most $e-1$, too low when $T$ is a nonunit. At $T=1$ the point with first block equal to the field element 1 and all other blocks zero has a unit pivot by the residue trace. Pad $s$ to a power of $\ell$, as large as required. Put $b=A^e$, $d=es$. In the compression polynomial use $bT^e$ inside the norm and subtract $b^sT^d$. The bad-instance valuation classes are now $0,s,\ldots,(e-1)s$ modulo $d$, by the same argument. All other classes can take a $d$-variable norm block. The final number of coordinates is $d^2-(e^2s-V)$. A perturbation of order $A^{2es+2m+2}$ suffices for both the derivative and the primitive-value bounds. This gives the same slowly widening band along the chosen sequence of prime-power degrees. The construction does not assert tame reduction of the resulting integral model.
