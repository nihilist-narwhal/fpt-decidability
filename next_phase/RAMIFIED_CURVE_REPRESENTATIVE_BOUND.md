# A bound after projection along a ramified curve

Use the [finite-representative test](FINITE_VALUATION_REPRESENTATIVES_AND_ARITHMETIC.md). For a fixed rational map from the parameter line, restricted by arbitrary quantifier-free guards, the interval length is bounded independently of all coefficients. The bound persists after projection from any fixed tower of prime-to-residue-characteristic Kummer covers, including curves of positive genus and quantifier-free guards on the cover coordinates.

## Statement

Over the standard Laurent field K of residue characteristic p consider a nonzero representative s given by

1. Choosing a parameter x and requiring finitely many fixed-degree equations
   $y_i^{e_i}=G_i(x)\prod_{j<i}y_j^{a_{ij}}$, where $p\nmid e_i$, the $a_{ij}$ are fixed integers, and the rational functions $G_i$ are finite and nonzero on the domain.
2. Setting $s=F(x)\prod y_i^{b_i}$ for fixed integers $b_i$ and a rational function $F$ finite and nonzero on the domain.
3. Requiring an arbitrary fixed quantifier-free valued-field formula on these coordinates. Substitute s and clear denominators on their domains. Additional rational-function domain guards can be included.

There is a computable bound in the syntax and degrees on the number of distinct positive values n for which the indicated image meets the shell and all same-shell representatives satisfy $v(s-s')>2n$. Thus the bound in particular applies to consecutive intervals. The same bound applies to all models of the elementary Laurent theory, with arbitrary parameters in those models. A finite union costs the sum of the bounds. An empty tower allows every rational map, including purely inseparable ones. The assertion for rational maps alone holds directly over any henselian field of characteristic p with a Z-group and named uniformizer, without elementary equivalence.

Let $e=\prod e_i$. Raising the prescribed output monomial to this power and eliminating the $y_i$ gives $s^e=R(x)$, with R rational. If R is constant there is at most one finite value. If the specialization of any required nonzero rational function is identically zero, its prescribed nonzero domain is empty.

## Root list for mixed guards

Work first over the complete standard field, and embed it in the completed algebraic closure Ω. The generic tower over K(x) is a finite étale algebra of rank e with the usual reduced-power monomial basis. It can be a product of fields. For each polynomial H in a guard, form the characteristic polynomial of multiplication by H in this algebra. Remove the largest power of the characteristic indeterminate dividing it. Include the numerator and denominator of the remaining nonzero constant term $c_H(x)$ in a root list; if the remaining polynomial is 1, use 1. Include the nonzero numerators and denominators of R, F and all $G_i$, and any rational denominators after substitution. For an empty tower this just includes the usual guard polynomials. Bound the sum of degrees in the list by M≥1, counting multiplicities. Such an M is effective before specializing coefficients: reduce products in the indicated finite basis, compute determinants, and bound degrees for all finitely many possible trailing nonzero coefficients. Rational-function inversion of a nonzero earlier $y_j$ uses its displayed monomial equation. Zero tests of rational coefficients account for degenerate specializations.

Fix $x_0\in K$ outside the root list and a nonzero $h\in K$ with $v(h)>v(x_0-r)$ for every listed root r. All witnesses at $x_0$ persist at $x_0+h$, preserving the zero status and leading terms of every guard polynomial. To see this, set $x=x_0+hT$ in $\Omega\langle T\rangle$, the convergent power series algebra on the closed unit disk. Each listed nonzero rational function divided by its value at $x_0$ differs from 1 by an element of norm less than 1, by factoring into linear terms. Start all branches of the tower at T=0. Recursively the ratio of each new right side to its initial value is a 1-unit throughout the disk. Its unique $e_i$-th root congruent to 1 exists by Newton iteration in the complete algebra, since $e_i$ is a unit. This constructs every branch as a tuple of analytic units. Their distinct initial values in at least one coordinate distinguish all e branches. Over the fraction field of the Tate algebra those e tuples split the tower, so the characteristic polynomial for H factors with their evaluations as roots. The product of the evaluations that are not identically zero is $\pm c_H(x_0+hT)$, a unit. Every such evaluation is therefore a unit of the Tate algebra. A unit has constant term strictly dominating its higher coefficients: after dividing by an element of the Gauss norm, multiplicativity of that norm reduces a unit and its scaled inverse to polynomials whose product is a nonzero constant. Thus the evaluations at 0 and 1 have the same leading term. Identically zero evaluations agree as well, proving the assertion for all Boolean guards. The continuation of the original K-branch has K-rational endpoint: each successive ratio at T=1 is the unique root in $1+\mathfrak m$ of the corresponding K-valued 1-unit, by henselianity of K. For an empty tower the guard statement follows immediately from linear factorization over a valued algebraic closure, in any rank.

## Counting the exceptional values

At $x_0$ outside the list choose a closest listed root r and put $k=v(x_0-r)$. For every other listed root b,
$$
 v(x_0-b)=\min(k,v(r-b)).
$$
Even on a tie the closest-root choice rules out a larger value. In particular $n=v(R(x_0))/e$ depends only on r and k. If the list has no roots, R is constant.

Call k exceptional for r if it is within M+1 of $v(r-b)$ for a distinct listed root b. The value k lies in $(1/M!)vK$: the finite extension $K(r)/K$ has degree at most M and its value-group index is at most its degree. Every interval of length $2M+2$ therefore contains at most $(2M+2)M!+1$ possible k, including in nonstandard Z-groups. Only the candidates k need to be in this lattice. There are at most $M(M-1)$ ordered root pairs. Points $x_0$ equal to a listed root contribute at most M more values, since $s^e=R(x_0)$ wherever defined.

For a remaining k call a root near if it equals r or if $v(r-b)>k+M+1$, and far otherwise. All far depths are $<k-M-1$. Let m be the sum of the signed numerator-minus-denominator multiplicities of R in the near cluster. At fixed r the near cluster changes at most M times as k increases. If m=0, the distance formula makes $v(R(x_0))$ constant for the given cluster, accounting for at most $M(M+1)$ more values.

If $m\ne0$, choose $h\in K$ with $k<v(h)\le k+1$ using division in the Z-group and $k\in(1/M!)vK$. Put $z=h/(x_0-r)$, so $0<v(z)\le1$. In the factorization of $R(x_0+h)/R(x_0)$ each far factor differs from 1 by an element of value $>M$. Each near factor $1+h/(x_0-b)$ differs from $1+z$ by an element of value $>M$, since its two denominators agree to relative value $>M+1$. This congruence survives signed powers of units. The ratio is consequently congruent to $(1+z)^m$ modulo elements of value $>M$. In characteristic p,
$$
 v((1+z)^m-1)=p^{v_p(|m|)}v(z)\le M,
$$
also for negative m by inversion. Continue the chosen witness as above, writing s' for the resulting output. All coordinate ratios, hence $s'/s$, are 1-units. Because e is prime to p, taking the eth power preserves the positive value of a nonzero difference from 1. Therefore
$$
 v(s'-s)=n+p^{v_p(|m|)}v(z)\le n+M.
$$
All levels $n\ge M$ in this case violate precision. The argument supplies for example the uniform total bound
$$
 2M+M(M+1)+M(M-1)((2M+2)M!+1).
$$
It works at any location on the positive value axis. For the Kummer case the bound on the *number* of good levels is a single first-order sentence for each fixed formula: exclude that many plus one mutually distinct occupied precise valuations, uniformly in the parameters. Hence the standard-field proof covers arbitrary nonstandard parameters in every elementarily equivalent Laurent model. The rank-one analytic step is only used over the standard field.

For instance in characteristic two the cubic cover $y^3=x(x-1)$ is a smooth genus-one curve after normalization and completion (three totally ramified tame points). Projection away from its branch points, with any quantifier-free tests on x and y, satisfies this bound. Nonzero monomial outputs and arbitrary coefficient twists remain covered. Branch points over finite x map to finitely many additional outputs whenever retained as a finite locus; the theorem's torus formulation excludes them. An isolated parameter point at infinity likewise costs a finite fiber for a finite cover.

An unrestricted separable cover needs a new disk-lifting argument. The Artin–Schreier cover $y^p-y=t^{-A}x$ is étale on the entire affine line. At $x_0=0$ it has a K-point, but no K-point lies over $x=t^j$ when $0<j<A$ and $p\nmid(A-j)$, by the value of a negative Artin–Schreier element. A disk containing both points can have no finite branch point and still fail rational continuation. This curve is rational by the coordinate y, so it disproves the proposed local lifting lemma, not the projected bound. The general wild positive-genus case remains open.
