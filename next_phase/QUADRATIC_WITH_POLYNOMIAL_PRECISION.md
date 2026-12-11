# A quadratic numerator with several polynomial precision bounds

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and $v(0)=\infty$. Let $F$ be a polynomial of total degree at most two on $O^n$, and $D_1,\dots,D_m$ arbitrary polynomials on the same variables; all coefficients are field parameters. Fix any positive Boolean combination $\mathcal P$ of the comparisons

$$ v(F(x))\ge v(D_i(x)). $$

There is an effective existential formula, with the coefficients free, for **absence** of an integral $x$ satisfying $\mathcal P$. In particular all the listed inequalities can be required simultaneously; this allows a maximum of the divisor valuations, as well as a minimum. A positive Boolean combination uses conjunction and disjunction. Constant cases can be handled separately; every nonconstant such Boolean function is true when all comparisons are true. A zero divisor requests an exact zero of the common numerator in its atom. There is no degree or height restriction on a divisor except the degree bound furnished by the fixed syntax. Only one quadratic numerator is shared by all the comparisons.

## A grid preserving several upper bounds at once

For univariate polynomials $P_i$ of total degree sum at most $d$, take the finite grid $G_d=\mathbb F_p[t]_{\le d}$. For every $x\in O$ there exists $z\in G_d$ such that

$$ v(P_i(z))\le v(P_i(x)) \quad\text{for every }i. $$

Discard constants and identically zero polynomials, for which the assertion always holds. Factor the others over a valued algebraic closure. For each of their at most $d$ roots $\alpha$ (repetitions do no harm), exclude the set $v(z-\alpha)>v(x-\alpha)$. This is an open ball disjoint from $x$, or the empty set. For each $j=0,\dots,d$ take one grid candidate agreeing with $x$ on digits below $j$, differing at $j$, and with all higher digits zero. Its distance from $x$ has value $j$. A ball disjoint from $x$ cannot contain two of these candidates: for two different values $j<k$, their mutual difference has value $j$, equal to the distance value of the first candidate from $x$. An open ball containing both would also contain $x$. One of the $d+1$ candidates therefore avoids every forbidden ball. Factoring each polynomial proves the claim. This proof does not require effective factorization or access to the digits of a chosen witness in the defining formula; that formula uses the entire fixed finite grid.

The product grid $G_d^n$ works for multivariate polynomials if $d$ bounds the sum of their total degrees. Replace coordinates successively, specializing all other coordinates to their current values. At every replacement no listed valuation increases. Thus existence of an integral tuple meeting finitely many upper bounds for polynomial valuations is decided by simultaneous grid tests, even if the thresholds and coefficients vary. An arbitrary affine lattice parametrized by $x=x_0+T w$, $w\in O^n$, has the same property in the $w$ coordinates. It is important here that the tests used at the grid stage persist when divisor valuations decrease.

## Isotropic pivot with a positive Boolean condition

Use the projective change and integral basis change from the [quadratic omission theorem](QUADRATIC_OMISSION_BY_PROJECTIVE_PIVOTS.md). If the degree-two homogenization has a zero at infinity, choose that direction for the integral pivot. A finite integral root solves every comparison because their left side is infinity. A finite nonintegral root can be sent to infinity by the chart $Z'=Z-cX_j$ with $c\in tO$; both directions between the integral affine charts have unit denominators. Homogenize each divisor at its own fixed polynomial degree bound, including when its specialized degree drops. Its valuation after the change is unchanged because its denominator is a power of a unit.

In the pivot coordinates write $F(y,z)=B(y)+A(y)z$, and denote the transformed divisors by $D_i(y,z)$. After eliminating $z\in O$ the condition at the remaining tuple $y$ is exactly

$$
\bigl[v(B(y))\ge v(A(y))\bigr]
\quad\lor\quad
\bigvee_{z_0\in G_d}\mathcal P\bigl((v(B(y))\ge v(D_i(y,z_0)))_{i=1}^m\bigr),
$$

where $d$ is the sum of the current divisor degree bounds. For the first branch, if $B=0$ take $z=0$, and otherwise take $z=-B/A$; all comparisons then hold. If this branch fails, the numerator has value $v(B)$ throughout the integral $z$-ball, and the simultaneous grid preserves all true comparisons from any successful point. In the reverse direction the first branch already succeeds; when it fails a successful grid substitution directly gives the original witness. The formula itself is again a positive Boolean combination of comparisons with one quadratic numerator $B$ and polynomial divisors, including $A$. There is one fewer integral variable.

## Anisotropic terminal case

For an anisotropic homogenization take a verified splitting basis from the [finite basis certificate](QUADRATIC_OMISSION_BY_PROJECTIVE_PIVOTS.md#verifying-the-anisotropic-alternative-by-a-finite-calculation). With $y_j(x)$ the affine-linear basis coordinates of $(x,1)$, it gives

$$ v(F(x))=\min_j(2v(y_j(x))+r_j),\qquad r_j\in\{0,1\}. $$

In particular the numerator never vanishes. The condition at some $x$ is equivalent to existence of $x$ and a finite integer $\gamma$ with $v(F(x))\ge\gamma$ and $\mathcal P((\gamma\ge v(D_i(x)))_i)$ true. One may take $\gamma=v(F(x))$ in the forward direction and use monotonicity in the other. Write $\gamma=2v(h)+e$ for $h\in K^\times$, $e\in\{0,1\}$. For fixed $h,e$ the upper restriction on the numerator is exactly the affine lattice of integral inputs satisfying

$$ y_j(x)\in t^{\lceil(e-r_j)/2\rceil}hO \qquad\text{for every }j. $$

This lattice may be empty. Its nonempty branches have an integral parametrization $x=x_0(h)+T(h)w$. The dependence on the **one** pending scalar $h$ must remain explicit. To obtain it, divide each row by its rational scale and write the system as $b(h)+C(h)x\in O^l$, $x\in O^n$. Apply diagonal row and column reduction to $C(h)$, using a least-value nonzero entry as pivot and integral operations to eliminate its row and column. The row operations preserve $O^l$ and the column operations preserve $O^n$. Rational operations, zero tests and valuation comparisons give a finite case list, even for fractional matrix entries. Each nonzero diagonal row $b+d x\in O$ with $x\in O$ either allows the whole integral ball when $v(d)\ge0$ and $b\in O$, or for $v(d)<0$ gives the ball $-b/d+(1/d)O$ when $-b/d\in O$. The other cases are empty. Zero rows test $b\in O$. Applying the inverse coordinate change yields the promised rational parametrization on each branch, without an extra choice quantified after $h$.

Now evaluate every $D_i$ on the image of the same fixed product grid in $w$. The grid lemma shows that this finite disjunction tests the required Boolean condition exactly. Thus the remaining question is existence of just $h\in K^\times$ satisfying a Boolean combination of Presburger tests on valuations of rational functions of $h$ and the fixed parameters, including the basis data. To certify its failure, use the [univariate factor-center certificate](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#uniform-omission-on-the-hensel-range). Use the two integral charts $h\in O\setminus\{0\}$ and $h=1/u$ with $u\in tO\setminus\{0\}$, handle vanishing denominators, and require failure on both charts and for both parities. This supplies an existential omission certificate over the original parameters after adjoining the witnessed basis.

As in the original recursion, certificate alternatives are the checked anisotropic basis or an appropriate projective zero and the recursively certified reduced condition. Every successful certificate implies absence; every absent instance admits one. The recursion ends at zero variables. In particular the proof does not negate an existentially chosen family of lattice bases depending on $h$.

The terminal argument also applies when a cubic numerator has anisotropic degree-three homogenization. Its [verified splitting basis](QUADRATIC_OMISSION_BY_PROJECTIVE_PIVOTS.md#the-anisotropic-terminal-calculation-also-works-for-cubics) gives weights $r_j\in\{0,1,2\}$. Write $\gamma=3v(h)+e$, $e\in\{0,1,2\}$, and replace the ceiling denominator by three. The grid and one-scalar certificate are unchanged. This is a terminal case under the anisotropy hypothesis, not an isotropic cubic recursion. Several independent quadratic numerators also fall outside the common-numerator theorem.
