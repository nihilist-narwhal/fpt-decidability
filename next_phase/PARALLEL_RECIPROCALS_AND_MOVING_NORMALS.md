# One parallel layer of reciprocal gates carries the general omission problem

Let $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and fix the prime. For every integral circuit system at free precision $s\in tO\setminus\{0\}$ there is an equivalent feasibility test with integral variables $X,y_1,\ldots,y_m$ of the form
$$
 (1-\rho L_j(X))y_j=1\pmod {aO}\quad(1\le j\le m),\qquad
                  \sum_{j=1}^m c_j y_j=0\pmod {aO}.
$$
The $L_j$ are **fixed homogeneous linear forms for the source format**, the $c_j$ are explicit integral parameter expressions, and $a,\rho$ are nonzero multiples of powers of $s$ by constants from $\mathbb F_p[t]$. Every denominator belongs to $1+\rho O$. One can equally use the exact reciprocal in each gate. The only nonlinear functions evaluated are independent occurrences of the fixed unary rational function $z\mapsto1/z$, all applied in parallel to affine observations of the *same* tuple. The number of observations and their joint dependence on the tuple are unrestricted. The result preserves finite-precision feasibility and visible parameters. In particular effective uniform omission here suffices for full decidability under the [standing proper-replacement argument](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#every-diverging-additive-allowance-for-uniform-omission).

Earlier, a [single reciprocal between Frobenius images](ONE_RECIPROCAL_ON_DEEP_PRINCIPAL_UNITS.md) sufficed. Here there are no Frobenius gates in the witness circuit, and there is no composition of nonlinear gates. The proof uses a finite interpolation grid to pay for this with more poles and shared inputs.

## Polynomial preparation and interpolation

Write the source with affine equations and products $xy=z$ modulo $sO$. Set $\tau=s^p$. Introduce a fresh variable $T$ for each product and impose $T-y^p=0$, $x^p T-z^p=0$ modulo $\tau O$. Raise the affine equations to the $p$th power. Integrality and $v(u^p)=pv(u)$ prove equivalence; $T$ is distinct from $x$ even when $x=y$. Call the new polynomial rows $F_j(X)$ and number them starting at zero. Take a $p$-power $Q$ larger than every row index and put
$$
      P(X)=\sum_j t^j F_j(X)^Q,\qquad \sigma=\tau^Q .
$$
The nonzero terms have values in distinct classes modulo $Q$. Thus $P(X)\in\sigma O$ is equivalent to the entire system at $X$. This step explains the use of positive characteristic; the resulting pole equations themselves are ordinary bilinear equations. [Earlier monomial preparation](READ_ONCE_ARITHMETIC_AND_A_TAME_POWER.md)

Take $D=(p+1)Q$ and write $P=\sum_\alpha b_\alpha X^\alpha$ after collecting terms. For every possibly present monomial, $\kappa_\alpha=\binom{|\alpha|}{\alpha}$ is nonzero in $\mathbb F_p$. Before the $Q$th power the mixed case is exponents $(p,1)$ on different variables and has coefficient $p+1$. Raising a sum to a $Q$th power shifts all these exponents and preserves this coefficient. The constant and single-variable monomials also have coefficient one.

In $n$ variables $U$ fix a tensor grid $\mathcal G$ on $D+1$ distinct integral nodes per coordinate, for example $0,1,t,\ldots,t^{D-1}$. By interpolation there are coefficient-extraction weights $w_{u,\alpha}\in\mathbb F_p(t)$ for polynomials of coordinate degrees at most $D$. Fix $C\ge0$ such that all $t^C w_{u,\alpha}$ are integral. Rational constants in these weights are permitted in the named field by clearing their fixed denominators. Write $L_u(X)=\sum_i u_i X_i$ and choose any $0\ne\rho\in t^{C+1}\sigma O$, e.g. $t^{C+1}\sigma$. On the whole integral input domain,
$$
 (1-\rho L_u(X))^{-1}=\sum_{k=0}^D \rho^k L_u(X)^k
                                      \pmod {\rho^{D+1}O}.
$$
Multiply by the integral weights $t^Cw_{u,\alpha}$ and sum over the grid. In the finite sum extraction of $U^\alpha$ selects just $k=|\alpha|$, yielding $t^C\rho^{|\alpha|}\kappa_\alpha X^\alpha$. The error is still in $\rho^{D+1}O$. Now set
$$
 c_u=\sum_\alpha b_\alpha\,\kappa_\alpha^{-1}
                       \rho^{D-|\alpha|}\,t^Cw_{u,\alpha},
 \qquad a=t^C\rho^D\sigma .
$$
These coefficients are integral. Since $\rho^{D+1}O\subset aO$, the output sum at the exact reciprocals equals $t^C\rho^D P(X)$ modulo $aO$. Its vanishing is equivalent to the source test. Taking the reciprocal equations modulo $aO$ leaves the answer unchanged, since their pivots are units and the output sum is integral. The grid can be large even for small circuits. This is an effective reduction, without a complexity bound of practical size.

## What one fixed input sees

At fixed $X$ let $M(X)$ be the diagonal matrix with entries $1-\rho L_u(X)$, let $c$ be the output coefficient row, and write
$$
 \Lambda_X=\{(M(X)y,cy):y\in O^m\}+aO^{m+1}.
$$
The target is $(\mathbf 1,0)$. Since $M(X)$ is integrally invertible, $\Lambda_X$ is exactly the inverse image of zero under the surjective functional
$$
       (w,z)\longmapsto z-cM(X)^{-1}w\pmod {aO}.
$$
For **every** $X$ the quotient is $O/aO$, all diagonal gate pivots are units in one fixed basis, and the normalized functional $(-cM(X)^{-1},1)$ agrees with the same $(-c,1)$ modulo $\rho O$. Agreement of the candidate normals can occupy an arbitrarily large fraction of the available precision. Multiply the output coefficients by any $0\ne d\in O$ and use the common precision $daO$. The equivalence is unchanged; the rescaled normals now agree with $(-dc,1)$ modulo $d\rho O$. For $d=a^j$, the ratio $v(d\rho)/v(da)$ is at least $j/(j+1)$. Thus even knowing nearly all the leading digits of every normal, in this proportional sense, does not settle whether some input hits the target.

The [two-output theorem](TWO_DEEP_OUTPUT_DIRECTIONS_FOR_PRODUCTS.md) counts output constraints on a module fixed **before** the hidden input is chosen. The example above has a one-generator quotient **after** choosing that input. Effective omission based on just the latter promise would already decide the full problem. The negative result is about proposed hypotheses; there is no inference of undecidability.

## A positive test for the motion of a normal

There is a different sufficient condition for a cyclic quotient. Suppose $C(X)$ and the target $h(X)$ are affine in a shared integral block $X$, the coefficient columns are integral, and $L_X=C(X)O^l+aO^r$ has quotient isomorphic to $O/aO$ for all admitted $X$, with $a\ne0$ a visible parameter of positive value. Suppose finitely many supplied one-parameter charts of integral row vectors $n(u)$ have rational entries in $u$ and the visible parameters, with explicit univariate valuation and denominator guards. Assume every $L_X$ has at least one primitive normal modulo $a$ among their values at actual $K$-points. A primitive row has a unit entry.

Feasibility is now existence of $u,X$ with the chart guard, primitivity, $n(u)C(X)\in aO^l$ and $n(u)h(X)\in aO$. Indeed the former condition gives $L_X\subseteq\ker(n(u)\bmod a)$, and both have the same finite index $|O/aO|$. Thus the containment is equality. Conversely a qualifying actual normal exists for each admitted input by hypothesis. For fixed $u$ all tests on $X$ are affine, including possible affine valuation guards. [Affine elimination](PROJECTED_LINEAR_VALUATION_COMPARISONS.md) leaves tests on rational functions of one scalar, for which [univariate omission](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#uniform-omission-on-the-hensel-range) is available over all primes. Additional chart values do no harm because the annihilation and index checks guarantee soundness. Coverage of the needed residue classes by actual chart points is a hypothesis; equations of a curve modulo $a$ alone do not ensure it. For example $(0,t^{\lceil N/2\rceil})$ is on the cusp $v^2=u^3$ modulo $t^N$ ($N\ge2$) but cannot equal $(w^2,w^3)$ there.

Nor must the direction locus be one-dimensional. In the elementary system $y_i=x_i$ together with $d\sum_i x_i y_i=d\theta$ at a precision divisible by $d$, the primitive normal has entries $(-d x_1,\ldots,-d x_n,1)$. Its exact lifts vary over a Zariski-dense subset of an $n$-dimensional affine chart. This example itself reduces to one quadratic. It illustrates why control of a normal curve needs proof or some other joint simplification.
