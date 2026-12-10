# Generic fibers of the cyclic grid map

Let $k$ be a field of characteristic two, let $s\in k^\times$, and use cyclic indices modulo $n$. For a Frobenius power $Q=2^e\ge2$, set

$$
 L_{ij}=X_{ij}+X_{i+1,j}+X_{i,j+1}+X_{i+1,j+1},\quad
 M_{ij}=X_{i+1,j}X_{i,j+1},\quad F_{ij}=L_{ij}^Q+sM_{ij}.
$$

For even $n\ge4$, the $n^2$ reports $F_{ij}$ are algebraically independent over $k$. The generic extension $k(X)/k(F)$ is finite of **inseparable degree $Q^n$**. Its differential rank is $n(n-1)$. For the $32\times32$ grid with $Q=256$, the image has dimension $1024$, the rank is $992$, and the inseparable degree is $2^{256}$.

This rules out a universal algebraic parametrization of every generic report by fewer than $n^2$ scalar parameters. It also identifies a limitation of passing to the first derivatives: the $n$ missing differential directions contribute to the generic image dimension. The calculation leaves room for proofs that keep the reports in the lower field or move them subject to finite tests. It does not settle valued-field transfer.

## Product coordinates and the intermediate field

Write $x_i^d=X_{i,d-i}$. Index each report by the anti-diagonal $d$ of its two product vertices and by the first vertex index $i$. Then

$$
 M_i^d=x_i^d x_{i+1}^d,\qquad
 L_i^d=x_i^{d-1}+x_i^d+x_{i+1}^d+x_{i+1}^{d+1}.
$$

On the input torus, the products on an even anti-diagonal obey exactly one equation,
$\prod_{i\ {\rm even}}M_i^d=\prod_{i\ {\rm odd}}M_i^d$.
Take $n-1$ successive edges as independent coordinates. Given them and $\lambda_d=x_0^d$, recover all vertices recursively. Equivalently, write
$x_i^d=c_i^d\lambda_d^{(-1)^i}$ with $c_0^d=1$.
The other $c_i^d$ are independent coordinates for the product field, and $M_i^d=c_i^d c_{i+1}^d$. In particular $dF=s\,dM$ has the claimed rank. Put

$$
 E=k(M,\mu_0,\ldots,\mu_{n-1}),\qquad \mu_d=\lambda_d^Q.
$$

Every report belongs to $E$, and $k(X)/E$ is purely inseparable of degree $Q^n$. It remains to prove $E/k(F)$ is finite separable.

## The mixed-coordinate Jacobian and its pivot test

Each $(x_i^d)^Q=(c_i^d)^Q\mu_d^{(-1)^i}$ belongs to $E$. In the mixed coordinates its differential is $(x_i^d)^Q\,d\log\mu_d$: the coefficient is a $Q$th power and both signs agree in characteristic two. Each $dF_i^d$ therefore has product-coordinate part $s\,dM_i^d$. Form the following $n\times n$ cyclic matrix $H$, writing only its possibly nonzero entries in row $d$:
$$
\begin{split}
H_{d,d-1}&=\sum_i (x_i^{d-1})^Q/M_i^d,\\
H_{d,d}&=\sum_i\big((x_i^d)^Q+(x_{i+1}^d)^Q\big)/M_i^d,\\
H_{d,d+1}&=\sum_i(x_{i+1}^{d+1})^Q/M_i^d .
\end{split}
$$
These are ordinary rational expressions at the original input point. They also belong to the intermediate coordinate ring on the torus. In the row sum $\sum_i dF_i^d/M_i^d$, the product-coordinate terms vanish by logarithmic differentiation of the alternating product identity. What remains is $\sum_j H_{d,j}\,d\log\mu_j$. This is an operation on rows of a Jacobian evaluated at the chosen point. The $n-1$ retained rows per diagonal still have product-coordinate part $s$ times the independent path-edge differentials. Hence the report map on the mixed-coordinate torus has rank exactly $n(n-1)+\operatorname{rank}H$ there.

Suppose an $r\times r$ minor of $H$ is nonzero at the witness. Retain all reports for these $r$ diagonal rows and the $n-1$ path reports on each other diagonal. Also retain the $n-r$ coordinates $\mu_j$ outside the pivot columns. The resulting square Jacobian on the mixed-coordinate torus is invertible, by the displayed row operations. The map to the selected scalar values is étale there. In particular the field generated over the ground field by all mixed coordinates is finite separable over that of the selected scalar values at the point. This applies to the residue fields of points by the local criterion for an étale map, including at nongeneric witnesses.

Equivalently, keep the original anchors $\lambda_j=x_0^j$ for the $n-r$ nonpivot columns. After adjoining these to the selected report field, base change preserves the finite separable extension of the mixed-coordinate field. Adjoining the other $r$ anchors then recovers all original coordinates by a purely inseparable extension of exponent at most $e$ (every $Q$th power lies in the prior field) and degree at most $Q^r$. Here the exponent uses the convention that a purely inseparable extension of exponent $e$ has all $2^e$th powers downstairs. In particular
$$
 \operatorname{trdeg}_{k(F(x))} k(x)\le n-\operatorname{rank}H(x)
$$
at every unit witness. The same bound holds for the local dimension of the geometric fixed-report fiber there by the Jacobian bound on the mixed-coordinate fiber and the finite radicial map from the original torus. In the rank-zero case, with the reports fixed, the input field is finite separable over all $n$ anchors. Membership in the henselization of those anchors requires additional information on the chosen valuation and root.

## The determinant certificate

We prove $\det H\ne0$ as a rational function. Column $j$ has the form $\mu_j A_j+\mu_j^{-1}B_j$, since even vertices contribute the first power of $\mu_j$ and odd ones its inverse. The coefficient of $\prod_j\mu_j$ in the determinant is $\det A$. Every denominator in row $d$ of $A$ has one odd $c_i^d$ to the first power. Every numerator uses only even $c$'s. Extract the coefficient of $\prod_d(c_1^d)^{-1}$ in $\det A$, treating the odd $c$'s as independent. In row $d$, only the two edges incident to vertex 1 remain. Write $g_d=c_2^d$, with $c_0^d=1$. The resulting three entries in columns $d-1,d,d+1$ are
$$
 1,\qquad 1+g_d^{Q-1},\qquad g_{d+1}^Q/g_d.
$$
The two edges contribute respectively the even vertices $x_0^{d-1},x_0^d$ and $x_2^d,x_2^{d+1}$. The condition $n\ge4$ ensures 0 and 2 are distinct vertices.

Set $g_d=1$ on even $d$ and $g_d=a$ on odd $d$, over $k(a)$ for an indeterminate $a$. Even rows have zero diagonal and must occupy all odd columns in a nonzero determinant term. Odd rows must occupy all even columns. Each resulting square block is cyclic bidiagonal with size $m=n/2\ge2$. In the even-row block the two cyclic matchings contribute $1$ and $a^{Qm}$. In the odd-row block they contribute $1$ and $a^{-m}$. Their product is nonzero. Thus $\det A$ and $\det H$ are nonzero.

The full-rank chart with $r=n$ now proves that the $n^2$ generic reports form a separating transcendence basis of $E$ over $k$. This also follows from their independent differentials in the rational function field $E$. Since $k(X)/E$ is purely inseparable of degree $Q^n$, the inseparable degree of $k(X)/k(F)$ is exactly $Q^n$. No deformation of the valued coefficient $s$ is required. A second determinant proof singles out a unique Laurent monomial. [Differential rank and fixed fibers](GRID_DIFFERENTIAL_TEST.md#even-side-length)

## Fixed lower-field reports

In even size at least four, if the reports lie in $K$ and the explicit matrix $H(x)$ has full rank, the witness is algebraic over $K$. It already lies in $K$ whenever $K$ is relatively algebraically closed in the ambient field. This guard can be tested at the input by clearing the nonzero edge denominators.

For every size above with finite generic extension, there is a nonzero polynomial $g$ in the reports such that the entire grid morphism is finite over the principal open $g\ne0$. To see this, take a monic minimal equation for each input coordinate over the rational report field. Invert a common denominator of all coefficients in the polynomial report ring. Every input coordinate is then integral and the localized input algebra is finite over the localized report algebra.

Suppose $k\subseteq K\subseteq M$ and $K$ is relatively algebraically closed in $M$. If $x\in M^{n^2}$ has fixed reports $a=F(x)\in K^{n^2}$ with $g(a)\ne0$, every coordinate of $x$ is algebraic over $K$ and therefore belongs to $K$. Any additional tests on this same tuple over $K$ are preserved. More generally the pointwise argument applies to a witness lying in a zero-dimensional component of its fixed fiber away from all positive-dimensional components. The open is existentially specified by the proof; no explicit equations for the exceptional target locus are needed for this implication. This argument requires fixed lower-field reports. For valuation declarations that allow the reports to move, the reports themselves may carry transcendence.

## Two block anchors for an even grid with period two along anti-diagonals

Suppose $n$ is even and $x_{i+2}^d=x_i^d$ on each anti-diagonal, with arbitrary variation between diagonals. This leaves $2n$ input scalars, written $u_d$ at even $i$ and $v_d$ at odd $i$. Put $T_d=u_d+v_d$ and denote the two report values on diagonal $d$ by $a_d$ at even $i$ and $b_d$ at odd $i$. Both have product term $s u_d v_d$. Directly from the four corners,
$$
\begin{split}
 a_d+b_d&=(T_{d-1}+T_{d+1})^Q,\\
 a_d&=(u_{d-1}+u_{d+1}+T_d+T_{d+1})^Q+s u_d(u_d+T_d).
\end{split}
$$
The first equality determines every $T_d$ algebraically from the reports and just $T_0,T_1$. In a relatively algebraically closed pair with fixed lower reports, the differences $T_{d-1}+T_{d+1}$ already lie in the lower field. Thus each $T_d$ is a lower-field translate of the anchor of its parity.

Fix all $T_d$ and reports as coefficients. When $T_d\ne0$, the second equation has derivative $sT_d$ in $u_d$ and zero derivatives in the other $u$ variables. When $T_d=0$, adjoin $\sqrt{a_d},\sqrt{s}$ to the coefficient field. The equivalent equation, valid by injectivity of squaring, is
$$
 \sqrt{a_d}=(u_{d-1}+u_{d+1}+T_{d+1})^{Q/2}+\sqrt{s}\,u_d .
$$
For $Q\ge4$ its derivative in $u_d$ is $\sqrt{s}$ and all others vanish. Thus the square system has invertible Jacobian in the $u_d$ at every point, including all patterns of vanishing $T_d$. It defines a finite separable coordinate-field extension over the enlarged coefficients at that point. Descending through the algebraic coefficient enlargements gives
$$
  \operatorname{trdeg}_{k(a,b)} k(x)
       =\operatorname{trdeg}_{k(a,b)} k(a,b,T_0,T_1)\le 2 .
$$
If some $T_d=0$, at most one anchor of the two parities can remain transcendental. If both parities have a zero, the entire witness is algebraic over the reports. In a relatively algebraically closed pair this last case descends every fixed-lower-report witness with all its guards. The two-dimensional example below shows that the general bound two is sharp, including on the unit torus.

For $Q=2$ and $w(s)>0$, the same conclusions hold. At rows with $T_d=0$ the adjacent $u$ entries now have derivative one, counted with multiplicity if the two neighbors coincide. Rows with $T_d\ne0$ still have only their nonzero diagonal. Expanding first in these rows leaves a matrix $\sqrt{s}I+B$ on the zero rows, with $B$ over $\mathbb F_2$. Its determinant is a monic polynomial at the transcendental $\sqrt{s}$.

The image and all fiber dimensions on this periodic subspace can be determined exactly over an algebraic closure. The necessary and sufficient report conditions are the two linear identities
$$
 \sum_{d\ {\rm even}}(a_d+b_d)=
 \sum_{d\ {\rm odd}}(a_d+b_d)=0 .
$$
Indeed, summing the first displayed relation over either parity gives necessity. Conversely, in the algebraic closure the two sums of the unique $Q$th roots vanish as well, exactly the consistency condition for the cyclic two-step recurrence in $T$. Choose $T_0,T_1$ arbitrarily and solve for the other $T$'s. For each such choice the remaining equations in $u$ are additive polynomials equal to constants, also after the square-root operations. After subtracting constants the resulting homomorphism $\mathbb G_a^n\to\mathbb G_a^n$ has invertible Jacobian. Its image contains an open subset and, being a subgroup, is the whole group on algebraically closed points. All of its fibers are translates of its zero-dimensional kernel and are finite. Thus each anchor pair has a finite, nonempty set of lifts. The geometric image of the periodic grid has dimension $2n-2$, and every compatible fixed-report fiber has dimension exactly two. This assertion concerns the full periodic affine space. It does not assert that every choice of reports and anchors gives a lift by units, or that a geometric lift belongs to a specified henselian field.

For a period $m\mid n$ along anti-diagonals, the four-corner formula gives a wider bound that tolerates zeros. Given two consecutive $m$-entry diagonals and all reports, recursively recover the next one using
$$
 x_{i+1}^{d+1}=x_i^{d-1}+x_i^d+x_{i+1}^d
                 +(F_i^d+s x_i^d x_{i+1}^d)^{1/Q}.
$$
Thus the fixed-report witness is purely inseparably algebraic over at most $2m$ entries, uniformly in the number of diagonals. Combined with the torus rank bound this gives dimension at most $\min(2m,n)$ there. The period-two argument removes two of the four anchors supplied by this recursion.

## Other sizes and exceptional unit fibers

For odd $n$, each anti-diagonal's edge products recover the square of any one vertex by multiplying alternating products of consecutive edges and taking their quotient. All vertices are rational in one vertex and the edges. More explicitly, the $n-1$ path edges together with the square of its first vertex generate the same field as all $n$ cycle edges. Consequently the products are algebraically independent and $k(X)/k(M)$ is purely inseparable of degree $2^n$. For $Q\ge4$, every $(L_i^d)^Q$ is a square in $k(M)$. Thus $dF=s\,dM$ relative to that field's product coordinates, and $k(M)/k(F)$ is finite separable. The image has dimension $n^2$ and the generic inseparable degree is $2^n$. For $n=2$, all faces have the same four-term sum. Opposite reports coincide and the two remaining ones have independent differentials. The image dimension is exactly two.

For odd $n$ and $Q=2$ the same generic degree holds provided $s$ is transcendental over $\mathbb F_2$, as it necessarily is when $w(s)>0$. Here the Jacobian of $F$ in the independent product coordinates is $sI+J$, with $J$ defined over $\mathbb F_2(M)$. Its determinant is monic in $s$, so is nonzero over $k(M)$ under the same assumption.

For any even $n$, repeat a $2\times2$ tile with rows $(A,B)$ and $(C,D)$. Put $T=A+B+C+D$. The two distinct report formulas are $T^Q+sBC$ and $T^Q+sAD$. At the all-ones point both equal $s$, and their Jacobian in $C,D$ is diagonal with entries $s,s$. Thus the fiber with all reports fixed at $s$ contains a two-dimensional tile subfamily smooth at this unit point. Over a henselian valued field, $A,B$ can vary independently sufficiently close to 1, and both equations have a branch through $C=D=1$ by the implicit-function form of Hensel's lemma.

An explicit one-dimensional subfamily for constant reports is obtained by setting $X_{ij}=u$ on even rows and $X_{ij}=h/u$ on odd rows, independently of $j$, with $h,u\ne0$. Every $L_{ij}=0$ and every $F_{ij}=sh$. This gives a one-dimensional torus in that fiber. Taking $u,h$ to be valuation units gives the same example under a positive valuation on $s$. Conversely, over a nontrivially valued field the unit torus is Zariski dense, since the unit group is infinite. No polynomial identity among generic reports can be imposed solely by the requirement that the inputs be units.

The rank test concerns algebraic dependence over the reports. It does not supply approximations to a prescribed valued witness or a section on every fiber.
