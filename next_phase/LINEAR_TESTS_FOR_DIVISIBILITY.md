# A uniform bound for linear tests of divisibility

Fix a prime $p$ and let $R_m=\mathbb F_p[t]/(t^m)$. The Jordan blocks of multiplication by an element of value $a$, with $1\le a<m$, all have the same length exactly when $a\mid m$. The [arithmetic test](WHAT_THE_REPRESENTATIVE_TEST_CAN_DECIDE.md) asks whether a single formula can recognize this at every depth. There is an unconditional obstruction even when the test has arbitrary quantifier depth and receives additional data at each depth.

## The bound

Use the additive group of $R_m$, its prime-field scalars, the distinguished vector $1$, and unary linear maps given by multiplication by $t$ and by a candidate $u$. Allow any fixed finite number of additional unary maps given by multiplication by $h_i\in R_m$, and any fixed finite number of distinguished vectors $c_j\in R_m$. Choose these additional data separately at each depth and keep them fixed as the candidate varies at that depth.

For each first-order sentence $\varphi$ of this language there is a constant $C_\varphi$ such that
\[
 \{a:1\le a<m,\ R_m\models\varphi\text{ with }u=t^a\}
\]
is a union of at most $C_\varphi$ integer intervals, uniformly in $m$ and in all the additional data. Consequently no such sentence recognizes equal Jordan lengths. Indeed, at depth $m=2^k$ the positive proper divisors are $1,2,4,\ldots,2^{k-1}$, giving $k-1$ interval components for $k\ge2$. Ordinary powers of two here work for every residue characteristic.

## Proof

View the structure as a module over the fixed polynomial ring $S=\mathbb F_p[T,U,H_1,\ldots,H_s]$. Replace the named vectors, including $1$, by free variables evaluated at their designated values. The Baur–Monk theorem for modules expresses the formula as a finite Boolean combination of positive primitive formulas and invariant sentences testing whether a specified index of positive primitive subgroups exceeds a fixed integer. A positive primitive formula is an existentially quantified system of linear equations over $S$.

Lift the $h_i,c_j$ once to $\mathbb F_p[[t]]$ at the given depth. A positive primitive membership test on the designated vectors asks whether $A x=b$ is soluble over $R_m$, where $b$ is obtained by evaluating the parameter terms on these vectors. Its truth is equivalent to equality of the image sizes of the two matrices $A$ and $[A\mid b]$, since adjoining the column includes the old image in the new one. For a positive primitive subgroup of vectors $x$ defined by $A x+B y=0$, its prime-field dimension is
\[
 \dim\ker[A\mid B]-\dim\ker B.
\]
This follows by projecting the joint solution space onto the $x$-coordinates. Intersections of these subgroups have the same description by conjoining equations. All index tests therefore reduce to fixed thresholds on differences of dimensions.

For each matrix in these tests, each minor of an integral lift, including minors using $b$, has the form
\[
 P(t^a)=\sum_{j=0}^{D} b_j t^{ja}
\]
with coefficients $b_j\in\mathbb F_p[[t]]$ independent of $a$. Its degree bound $D$ depends only on the matrix of terms in the formula. Drop zero coefficients and give an identically zero minor infinite order. Otherwise, away from the at most $\binom{D+1}{2}$ crossing values of distinct lines $v(b_j)+ja$, the minimum is unique and gives the order. Treat each integral crossing as a singleton, where cancellation can give any order, including infinity. Thus each minor order is affine or infinite on a partition into a uniformly bounded number of integer intervals. In taking a common refinement, also subdivide at crossings between the finitely many affine functions compared there.

Over the power series DVR, the least order of the nonzero $i$-rowed minors is the sum of the first $i$ Smith exponents. The largest such $i$ gives the rank. Successive differences on each rank stratum therefore give the finite exponents $s_i$ as piecewise affine functions, again with uniformly boundedly many pieces. A Smith entry of order $s_i$ contributes $\max(m-s_i,0)$ to the prime-field dimension of the image modulo $t^m$. Kernel dimensions follow by subtracting image dimensions from domain dimensions. The few remaining comparisons with $m$, comparisons of dimensions, index thresholds, and Boolean combinations introduce only boundedly many further interval cuts. This proves the claim.

Quantified vectors here range over all ring elements. Multiplication of two quantified vectors, or treating a quantified vector as a new scalar operator on another vector, lies outside this language. The proof also uses that the assisted scalar operators and designated vectors are fixed while $a$ varies at a given depth. A formula in the full field or ring language can use operations outside the bound.

The restriction to scalar multipliers among the auxiliary operators matters. If one may prescribe an arbitrary prime-field linear operator at each depth, let $E_m$ be the diagonal projection in the basis $1,t,\ldots,t^{m-1}$ onto the span of the $t^j$ with $1\le j<m$ and $j\mid m$. For every candidate $u$ of value $a$, the condition that some vector fixed by $E_m$ belongs to $uR_m\setminus tuR_m$ is then equivalent to $a\mid m$. Indeed this set difference is exactly the shell of value $a$, and the nonzero values attained in the fixed subspace are precisely the selected indices. The two ideals are images of the named operators $U$ and $TU$, so a fixed formula suffices in this enlarged language. The construction supplies the projection externally at each depth; a uniform field definition of these projections would be additional mathematical input.
