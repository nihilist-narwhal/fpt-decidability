# Eliminating polynomial upper bounds on moving affine lattices

Work over $K=\mathbb F_p((t))$ with named $t$, $O=\mathbb F_p[[t]]$ and $v(0)=\infty$. Fix affine-linear forms $L_j(x)$ and arbitrary polynomials $P_i(x)$ in any number of common integral variables. Their field coefficients are free parameters. Consider
$$
 \exists x\in O^n\ \exists \lambda,\nu\quad
   \Psi(\lambda,\nu)\ \land\
   \bigwedge_j v(L_j(x))=\lambda_j\ \land\
   \bigwedge_i v(P_i(x))\le\nu_i .
$$
Here $\Psi$ is any Presburger condition, also allowing valuations of parameter expressions. Infinite affine values are handled on separate branches. An infinite polynomial upper bound is vacuous. Both this predicate and its complement have effective existential field formulas with all parameters retained. There is no common degree, dimension, number of scales, or requirement that the polynomials depend on separate variables. The construction depends effectively on the input syntax and the fixed prime.

In particular any number of polynomial precision comparisons can be imposed jointly if their left sides are certified Presburger expressions in affine-linear valuations and their right sides are valuations of arbitrary polynomials. For example, several independent anisotropic quadratic or cubic homogenizations, each with its own certified splitting basis, can all be used on the left, with unrelated moving polynomial bounds on the right. Products of such forms give sums of the respective values. Guess the bases and apply their finite checks before applying the elimination to the affine coordinates of the common tuple. This application concerns instances admitting the stated certificates. [Splitting-basis certificates](QUADRATIC_OMISSION_BY_PROJECTIVE_PIVOTS.md)

## The affine domain at fixed radii

Split off zero linear forms and infinite values. Exact affine equations can first be solved by ordinary field substitution, retaining the integrality restrictions on the substituted expressions and the original free coordinates. For each finite affine value split equality into its lower and upper bound. Put the upper bound in the list of polynomial upper bounds. The domain left over is an intersection of conditions $v(L_j(x))\ge\gamma_j$, including integrality, at prescribed finite integer radii.

For one variable $z$, every row involving it gives a ball of center $c_j(y)$ affine in the remaining coordinates and exponent $\gamma_j-v(a_j)$, where $a_j\ne0$ is its coefficient. Include the integrality ball with center zero. Choose the largest exponent, breaking ties by index. Its ball is contained in every other ball precisely when the difference between its center and each other center has value at least the other ball's exponent. These are affine conditions in $y$. Retain rows independent of $z$ as well. Repeated elimination gives finite Presburger cases for consistency and pivot choices. The coefficient and center data on each piece are rational in the original field parameters, independently of the radii.

Back substitution expresses the entire nonempty fiber as
$$
        x=c+\sum_{j=1}^s b_j t^{\ell_j} W_j,\qquad W\in O^s .
$$
Indeed each eliminated coordinate equals the chosen affine center in the remaining coordinates plus its own independent ball parameter. Each $\ell_j$ is an integer affine expression in the given radii and valuations of parameter data on the current piece. The vectors $c,b_j$ are fixed on the piece as the radii vary. The powers $t^{\ell_j}$ describe actual lattices in the proof. They do not occur as a value-group section in the resulting formulas.

## A uniform bound on the precision of successful upper tests

For an integral tuple $W$ and a nonzero polynomial $A_i(W)$ over $K$, write $m_i$ for the least valuation among its coefficients. For a list of $k$ such polynomials of degree at most $D\ge1$, there is an effective $B$, depending only on the sizes and degrees, with this property:
$$
 \exists W\ \bigwedge_i v(A_i(W))\le n_i
 \quad\Longleftrightarrow\quad
 \exists W\ \bigwedge_i v(A_i(W))\le\min(n_i,m_i+B).
$$
Both searches are over the same integral cube. A zero polynomial with a finite upper bound makes the system infeasible.

To prove the forward implication fix a witness $W_0$. Let $C$ be a uniform interpolation constant for degree $kD$ in $s$ variables: every polynomial whose least coefficient value is zero has an integral grid point where its value is at most $C$. Take any fixed tensor grid on $kD+1$ distinct integral nodes in each coordinate. Multiplication by the inverse interpolation matrix bounds the smallest coefficient value below by the smallest grid value minus a computable $C$.

Start at $h_0=1$ and put $h_{j+1}=D h_j+C+1$. The $k+1$ disjoint integer intervals $[h_j,Dh_j+C]$ for $0\le j\le k$ cannot all contain one of the $k$ finite gaps $n_i-m_i$. Choose an empty interval at $h=h_j$. In the box $W=W_0+t^h Z$ every row with gap $<h$ retains its successful valuation, because every change has value at least $m_i+h$. Other gaps are greater than $Dh+C$.

Integral translation preserves the least coefficient value by applying the translation and its inverse. Rescaling each variable by $t^h$ then raises it by at most $Dh$. Let $m'_i$ be the resulting least coefficient values. Normalize each transformed row to least coefficient value zero. Their product still has least coefficient value zero, since reduction modulo $t$ gives a product of nonzero polynomials. At one interpolation grid point the sum of their excess values over $m'_i$ is at most $C$. Each excess is nonnegative, so every row has value at most $m_i+Dh+C$ at this point. The loose bounds are respected, and the tight ones already held throughout the box. Take $B=Dh_k+C$. Constants, an empty list, and zero-dimensional cubes also admit direct tests.

## A quantitative form of the precision bound

For $s,k,D\ge1$ the bound $B$ above can be taken polynomial in the number of variables $s$, the number of rows $k$, and their maximum total degree $D$. Normalize Haar measure on $O^s$ to one. Put $H=\lfloor kD/(p-1)\rfloor+1$. A nonempty region defined just by the $k$ polynomial upper bounds in the $W$ coordinates has measure at least $p^{-sH}$, uniformly in coefficients and thresholds.

In one variable a forbidden sublevel $v(P)>n$ for a nonzero polynomial is a union of at most $\deg P$ balls on $O$, except for the trivial constant cases. To see this, factor over the valued algebraic closure. For a point in the sublevel choose a closest root and take the closed ball about this root through the point. All root distances on that ball have valuation at least their previous values, so it stays in the sublevel. Balls from the same root are nested. Their union intersected with $O$ is a ball, possibly empty or a singleton. For a successful point $w$, each forbidden ball intersects at most one of the $(p-1)H$ siblings of its residue path down to depth $H$. Each sibling is a residue ball diverging from the path at one specific digit and occupies at least one depth-$H$ class. At most $kD$ forbidden balls cannot cover all siblings. Therefore **any** choice of one representative per depth-$H$ class contains a successful point. In several variables replace one coordinate at a time while preserving every upper bound. The Cartesian product of any such representative sets meets the region. Choose each representative uniformly in its class. The expected number of successful grid points is $p^{sH}$ times the measure of the region, proving the lower bound.

For a polynomial $P$ of degree at most $D$ with least coefficient valuation zero, and any integer $u\ge1$,
$$
        \mu\{W:v(P(W))>sDu\}\le sD\,p^{-u}.
$$
In one variable the valuation in excess of the least coefficient value equals the sum of the root distances $v(W-\alpha)$ over integral geometric roots with multiplicity. This follows from Gauss multiplicativity applied to the factorization, since nonintegral roots contribute their own valuation at every integral input. Excess greater than $Du$ requires distance of valuation greater than $u$ to at least one root. Its intersection with $O$ has measure at most $p^{-u}$. For the induction choose one coefficient in the last variable which is a primitive polynomial in the preceding $s-1$ variables. By induction its value exceeds $(s-1)Du$ only on a set of measure at most $(s-1)D p^{-u}$. Elsewhere the specialized polynomial has least coefficient valuation at most $(s-1)Du$, so the one-variable bound applies in the last coordinate. Integration proves the displayed bound.

Choose $u=sH+\lceil\log_p(ksD)\rceil+1$. The union of the $k$ regions where the respective polynomials exceed their least coefficient value by more than $B=sDu$ has measure at most $ksD p^{-u}<p^{-sH}$. Every nonempty set of successful witnesses therefore contains one that also satisfies the clipped bounds for this explicit $B$. This estimate applies inside the independent integral coordinates on each lattice; lattice volumes in the original coordinates can shrink with the radii.

## Eliminating all the scales

On each affine piece first expand
$P_i(c+\sum b_j Z_j)=\sum_\alpha b_{i\alpha}Z^\alpha$, collecting like terms and splitting zero coefficients. After substituting $Z_j=t^{\ell_j}W_j$, the least coefficient value is
$$ m_i=\min_\alpha \bigl(v(b_{i\alpha})+\alpha\cdot\ell\bigr). $$
This is Presburger in the radii. After clipping as above it suffices to evaluate at the fixed list $W\bmod t^{B+1}$, since changing a coordinate within its residue box changes a row by an element of value at least $m_i+B+1$.

To evaluate a grid row divided by $t^{m_i}$ modulo $t^{B+1}$, discard terms with offset $v(b_{i\alpha})+\alpha\cdot\ell-m_i>B$. Each remaining offset belongs to a fixed finite list. Its term is obtained from this offset, the grid monomial, and the first $B+1$ digits of the unit $t^{-v(b_{i\alpha})}b_{i\alpha}$. All three are finite data except for the Presburger tests selecting offsets. Cancellation within these digits is tested in the finite quotient ring.

These unit digits are field-definable without a section. For $L=B+1$, choose $M=(p-1)p^e$ with $p^e\ge L$. For a fixed unit residue representative $u_0$ modulo $t^L$, the corresponding unit-digit class of $b\ne0$ is equivalent to
$$
   \bigvee_{0\le j<M}\ \exists z\in K^\times,\ w\in O:\qquad
             b=t^j z^M(u_0+t^L w).
$$
Every normalized unit raised to $M$ is one modulo $t^L$, and one can use a pure power of $t$ for $z$ to see completeness in $K$. These finitely many classes partition $K^\times$, so their complements also have existential definitions.

Only Presburger quantifiers over the radii and upper bounds remain. Eliminate them, and express the resulting comparisons and fixed congruences among parameter valuations in the field with named $t$. Every finite branch and its complement have existential field descriptions. This proves the theorem without resolution.

## What remains for the full theory

Upper tests have a genuine limitation even for one variable. Over every prime the polynomial $X^2-t^{2N+1}$ has least coefficient valuation zero. The two terms have different valuation parity at every nonzero input. Its only attained odd valuation is $2N+1$, which is arbitrarily far above zero. Thus replacing an upper test by a parity test already invalidates the uniform clipping conclusion.

The arbitrary polynomial rows enter through upper bounds on their valuations. Moving a witness to make such a polynomial vanish to *higher* precision can destroy the upper bound, which is precisely the behavior the finite-precision lemma avoids. Compiling a general circuit requires positive congruences on independent nonlinear outputs. The theorem allows some such outputs when their valuations have certified affine descriptions. The [single quadratic projective recursion](QUADRATIC_WITH_POLYNOMIAL_PRECISION.md) handles an arbitrary common quadratic numerator through a different argument. A general rule for simultaneous nonlinear lower bounds remains open.
