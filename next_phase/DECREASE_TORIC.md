# A finite test for every single torus direction

Fix a fine-immediate pair in the project's setting, a henselian upper field $E$, and its coarsening $w$ by the standard integers. The two fields have the same coarse value group. A finite calculation on the support of one Laurent polynomial decides which **single monomial changes of coordinates** can expose a simple residual root at a given witness. A smooth rational surface with one missing coarse residue direction defeats every such change, even after arbitrary separate integral translations of its three coordinates. For that surface a polynomial change succeeds. These statements concern the geometric steps at a witness, under the same assumptions on the lower field as the [finite-test analysis](FINITE_TEST_WILD_TRANSFER.md).

## Group the terms before differentiating

Let $F=\sum_{a\in A}c_a X^a$ have finite support in $\mathbb Z^n$, and let $u$ be an upper torus point with $F(u)=0$. A primitive integer vector $d$ specifies a one-dimensional subtorus direction. Fix the $n-1$ characters from a basis of its annihilator, and let $W$ be a complementary character whose exponent pairs to one with $d$. This is an invertible monomial coordinate change. For each integer $j$ form the **actual sum at the witness**

$$
 S_j=\sum_{a\cdot d=j}c_a u^a,\qquad
 m_d=\min_j w(S_j),\qquad
 \Delta_d=\sum_{a\in A}(a\cdot d)c_a u^a=\sum_j jS_j .
$$

If $m_d$ is finite, the resulting univariate Laurent equation has a simple root at the residual witness after scaling exactly when

$$
 w(\Delta_d)=m_d.
$$

Indeed take $e\in K^\times$ with $w(e)=w(W(u))$ and put $T=W/e$. In the field of the retained characters the coefficient of $T^j$ has value $w(S_j)$ since $T(u)$ is a unit. Divide all coefficients by a $K$-element of value $m_d$. The logarithmic derivative $T\partial_T$ on this normalized equation gives exactly the test above. Clearing negative powers by a unit monomial preserves the test at a root. If all $S_j$ vanish, the restricted equation is identically zero and imposes no condition on the remaining torus coordinate.

The simple-root case recovers the *actual* missing coordinate in the fine henselization of the field of the retained characters. Its residue is separably algebraic over the coarse residue of that henselization. The latter field is henselian for its induced discrete valuation and dense in $\mathbb F_p((t))$, which also contains the upper coarse residue. Simple algebraic roots in the completion already belong to the henselian dense subfield, by approximation and Hensel uniqueness. Apply coarse Hensel to the normalized equation and use uniqueness again. For $n=3$ this puts the original tuple in a two-generator fine henselization and hence gives finite-test descent under the [bivariate theorem](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md). In larger dimension this calculation provides a chart and leaves transfer for its retained parameters as a separate obligation.

There are only finitely many different tests, despite the infinitely many primitive vectors. The partition of $A$ into equal-weight blocks determines $m_d$. The projective class of $d\bmod p$ determines $w(\Delta_d)$, allowing the value infinity. Both lists can be generated from the integral support. For any proposed partition take the saturated integer kernel of all within-block differences. Discard it if some between-block difference vanishes identically on that kernel. Otherwise take each nonzero residue class of the kernel modulo $p$ in $\mathbb F_p^n$. Its lifts avoid all the remaining finitely many rational hyperplanes for a suitable choice, since the translate of $p$ times the kernel is Zariski dense in its rational span. Divide the chosen lift by the gcd of its coordinates. This division preserves the partition and the projective residue class, and yields a primitive representative. Rank-zero kernels contribute none. This is a finite geometric test **at the specified point**. Computing coarse valuations from an arbitrary finite encoding of the point would require a separate procedure.

For example, on the unit locus of $(XY-1)^{p^a}+hX^m=0$ with $w(h)>0$ and $p\nmid m$, the first reduction is a repeated power. The direction $(1,-1)$ fixes $XY$. Its two exact term sums have common value $w(h)$, and its logarithmic derivative has this same value. The test succeeds for every such witness and every exponent $a\ge1$. Combining terms with an identical weight before evaluating the minimum is essential.

## A one-missing-direction surface that fails every test

Put $P=p^a$ with $a\ge1$ and choose $s\in K$ of positive coarse value. Define

$$
 G=Z-X^2-Y^3-XY,\qquad F=G^P+s^P X .
$$

The affine surface is smooth and rational. In fact $U=G/s$ gives $X=-U^P$ and $Z=sU+X^2+Y^3+XY$. The pair $(U,Y)$ parametrizes the entire surface.

For a witness with exactly one missing coarse residue direction, use the countable Hahn setup of the [joint specialization example](JOINT_WILD_SPECIALIZATION.md) with $w(s)=1$. Take a constant $\lambda$ transcendental over $k=Kw$, and a bounded-cut element $r$ over $K(\lambda)^h$ as constructed there, with $w(r)=-1$. Choose an integer $N>6P$ and set

$$
 U=\lambda,\qquad Y=\lambda^N+s^2r .
$$

Recover $X,Z$ by the displayed parametrization. Their three residues are $\xi=-\lambda^P$, $\eta=\lambda^N$, and $\zeta=\xi^2+\eta^3+\xi\eta$. They are all transcendental over $k$. The witness field is $K(\lambda,r)$ since $r=(Y-U^N)/s^2$. Its transcendence degree is two, its coarse residue transcendence degree is one, and its extension of the base is fine immediate by the bounded-cut construction. For the application to geometry this uses the structural Hahn pair from that construction.

Translate $X,Y,Z$ separately by any constants of the coarse valuation ring of $K$. The coordinates remain units. Modulo the coarse maximal ideal the translated equation is the $P$th power of the translate $G_0$ of $G$. In this polynomial the monomials $Z,X^2,Y^3,XY$ all retain their nonzero coefficients, in every characteristic. No nonempty **proper** subsum of the nonzero monomials of $G_0$ can vanish at the translated residue witness. To see this, undo the translation and substitute $Z=X^2+Y^3+XY$. A degree-at-most-three polynomial becomes a polynomial of $X$-degree at most six. On substituting $X=-\lambda^P$, $Y=\lambda^N$, distinct monomials remain distinct powers of $\lambda$ because $N>6P$. Vanishing at the witness would force a polynomial identity on the graph of $G_0$. Its ideal is generated by $G_0$, so a nonzero polynomial of degree at most three vanishing there must be a constant multiple of $G_0$. A proper subsum cannot be such a multiple.

For a nonzero direction $d$, the four displayed monomials cannot have equal weight. Equality would give

$$
 d_Z=2d_X=3d_Y=d_X+d_Y,
$$

which forces all three integers to vanish. Thus at least two weight blocks occur among the unit terms of $F$. In each, the sum of their reductions is the $P$th power of a nonvanishing proper subsum just considered. In particular $m_d=0$. On the other hand every translated top exponent is divisible by $p$. The contribution from the translated $s^P X$ has positive valuation or vanishes. Hence $w(\Delta_d)>0$ for **every** direction. Independent monomial scalings over the base do not change the test, since the values of the evaluated summands and their weights are unchanged. This rules out the simple-residue test simultaneously for all primitive toric directions after any separate coarse-integral translations and subsequent scalings. It leaves other orders or iterations of translations and monomial changes open.

Here the nonlinear parameter $G/s$ yields an exact chart. Under the bivariate input all finite guards transfer through this chart. Every total degree $3p^a$ occurs, and failure is already visible for $p=2$, $a=1$. The example locates a limitation of lattice directions while preserving a successful joint specialization.

**A geometrically nonrational version.** Choose $m$ prime to $p$ with $(m-1)(p-1)\ge2$. Replace the equation by

$$
 G^p-s^{p-1}G-s^pX^m=0 .
$$

With $U=G/s$ the surface is the Artin–Schreier curve $U^p-U=X^m$ times the affine $Y$-line. Its smooth projective base curve has genus $(p-1)(m-1)/2$ by the single-pole different formula. A rational surface cannot dominate a positive-genus curve, as restriction to a suitable line and Lüroth's theorem show. For a rank-one residue witness take a diagonal $X=\lambda$ of positive fine value transcendental over $k$, and $Y=\lambda^N+s^2r$ as above with $N>6p$. Hensel at zero supplies the unique fine-positive $U$ in $K(X)^{h_v}$. Set $Z=sU+X^2+Y^3+XY$. The resulting witness field is $K(\lambda,U,r)$, algebraic over the previous type of bounded-cut field $K(\lambda,r)$ and inside its fine henselization. Consequently the fine extension is immediate and its coarse residue transcendence degree is one.

All higher terms of the displayed polynomial still have positive coarse value after separate integral translations, since the translated coordinates are units. The proof with $\xi=\lambda$ and $\eta=\lambda^N$ now uses distinct powers $i+Nj$ for $0\le i\le6$. It shows again that every proper subsum of the translated residual $G$ is nonzero. All single torus directions therefore fail here as well. Yet the actual witness lies in $K(X,Y)^{h_v}$ because $U\in K(X)^{h_v}$. The obstruction survives positive genus while finite tests on this branch descend under the bivariate input.

## Where exact Frobenius division does terminate

There is a distinct positive case in which the entire Laurent polynomial, after removal of a unit monomial, has support in $p\mathbb Z^n$. Write it as $\sum c_a X^{pa}$, and use the lower $p$-basis to write $c_a=\sum_{i=0}^{p-1} t^i b_{ia}^p$. Then over any fine-immediate upper field the equation is equivalent to all of

$$
 \sum_a b_{ia}X^a=0,\qquad 0\le i<p.
$$

Indeed $1,t,\ldots,t^{p-1}$ remain independent over upper $p$th powers, as their nonzero summands have distinct valuations modulo $p$. This keeps the variables and all side conditions. Repetition terminates along every branch, since after translating supports the positive maximum coordinate width drops by at least a factor of $p$; constants can be checked directly. The argument also permits splitting any rows of a system that meet the condition. It does not make a remaining row with other support smooth. In the surface example the term $s^PX$ prevents this division on the full equation even though the entire leading equation is a power. A termination argument that covers the example has to admit a nonmonomial parameter or a further operation, together with a quantity that controls its iteration.
