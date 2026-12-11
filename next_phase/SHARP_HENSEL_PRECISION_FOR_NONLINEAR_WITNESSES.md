# A precision threshold for nonlinear witnesses near simple roots

Put $K=\mathbb F_p((t))$ and $O=\mathbb F_p[[t]]$, and name $t$. A sufficiently accurate solution of a square polynomial system is near one of finitely many simple exact roots. Its allowed displacement can still affect a second system at comparable precision. The following criterion keeps that displacement as a tuple of ordinary linear witnesses. The Jacobian loss can be unbounded across the parameter family.

## Uniform omission on the Hensel range

Let $H(c,X)$ be $d$ integral polynomials in $d$ variables with parameters $c$, and put $J=\det(\partial H/\partial X)$. Let $a\in tO\setminus\{0\}$ be a free parameter of valuation $n$. Consider witnesses $X\in O^d$, $u\in O$ required to satisfy
\[
 H(c,X)\in aO^d,\qquad J(c,X)\ne0,\qquad n>2v(J(c,X)).
\]
The scalar $u$ is optional and does not occur in $H$. Allow a finite Boolean combination of further tests
\[
 F_i(c,X,u)\in s_iO ,
\]
where the $F_i$ are integral polynomials of arbitrary degrees and the prescribed $s_i$ are nonzero integral parameters. Fix a nonnegative integer $C$ as part of the formula. Require every precision $m_i=v(s_i)$ to satisfy
\[
                    m_i\le 2(n-v(J(c,X)))+C .
\]
Then nonexistence of a witness has an effective existential formula with $c,a,s_i$ free. The same proof allows nonzero $s_i$ given by integral polynomials in $c,u$ with their precision bounds as guards on $u$. Under the standing existential decision theorem this supplies a decision procedure for universal coverage on such a domain. The inequalities specify which witnesses are admitted; arbitrary singular witnesses in the unrestricted original problem need separate treatment.

**Exact heads.** Given a witness, multivariable Hensel over the complete DVR gives $r\in O^d$ with $H(c,r)=0$ and $v(X_j-r_j)\ge n-b$ in every coordinate, where $b=v(J(c,X))$. For example, the adjugate formula gives first Newton correction of valuation at least $n-b$ and new error of valuation at least $2(n-b)>n$. The determinant valuation stays $b$ because $n-b>b$. Iteration converges. In particular $J(c,r)$ is nonzero with valuation $b$. Conversely, at any such integral simple root $r$, let $\delta=a/J(c,r)$ and write $X=r+\delta w$ for $w\in O^d$. The determinant retains value $b$ everywhere in this box. We will recheck every head congruence as well as the downstream conditions on these points.

All simple roots can be accounted for uniformly. For fixed parameters the algebra cut out by $H(c,r)=0$ and $hJ(c,r)=1$ is finite over $K$, including the case of the zero algebra. Indeed, over an algebraic closure, the Jacobian of the $d+1$ equations in $(r,h)$ has determinant $J^2\ne0$ on this locus. Every point is isolated, and a zero-dimensional finite-type algebra over a field is finite. This argument allows other components of $H=0$ of positive dimension. For the symbolic parameter family, stratification and multiplication matrices from the finite-fiber certificate give a computable bound on the algebra dimension. One may existentially list up to that many distinct $K$-points and certify completeness of the list: restrict the finite scheme to points different from every listed point and apply the finite-algebra emptiness formula. Such a restriction is a finite union of principal localizations, obtained by choosing a nonzero coordinate difference for each listed point. Each localization is finite again. The empty list and roots outside $O^d$ are allowed. On a complete list one checks every eligible integral root separately. [Finite-algebra nonmembership and effectivity](FINITE_FIBER_ROOT_CERTIFICATES.md)

**Recentering.** Discard roots with $n\le2b$. Put $h=\lceil C/2\rceil$. Split each coordinate of $w$ into its residue $w^*$ modulo $t^h$ and a remainder $t^h V$ with $V$ integral. A fixed finite list of polynomials of degree below $h$ represents the residues, with one representative $0$ when $h=0$. Write $X^*=r+\delta w^*$. Taylor expansion in $X$ gives, for all integral $u,V$,
\[
 F_i(c,X^*+\delta t^h V,u)
 \equiv F_i(c,X^*,u)
       +\delta t^h\sum_j(\partial_{X_j}F_i)(c,X^*,u)V_j
                    \pmod {s_iO}.
\]
The terms of degree at least two in the displacement have valuation at least $2(n-b+h)\ge m_i$. This uses polynomial arithmetic in integral coefficients, including in characteristic two. It is valid simultaneously for negative and positive membership tests. The identical first-order expansion of each $H_j$ is valid modulo $a$ since $2(n-b)>n$. For this root and residue vector the remaining predicate is therefore affine in the joint tuple $V$, with coefficients polynomial in the single scalar $u$. The prior linear elimination replaces the quantified tuple $V$ by Presburger tests on valuations of finitely many rational functions of $u$ and the parameters, together with zero and domain tests. Integrality of $V$ is itself a valuation test. [Linear elimination](PROJECTED_LINEAR_VALUATION_COMPARISONS.md)

**The last scalar, for every prime.** Here are the details extending the characteristic-two center certificate to general $\mathbb F_p$. Clear rational-function denominators, keeping their domain and zero tests. Factor each nonzero specialized univariate polynomial over $K$, retaining its leading scalar and monic factors. For a monic irreducible factor $f$ of degree $e$, compactness of $O$ gives a center $c_0\in O$ maximizing $v(f(c_0))$. If this value is infinite then $f=X-c_0$. Otherwise put $h_0=v(f(c_0))/e$. All roots, counted with multiplicity, have distance of value $h_0$ from $c_0$ because the valuation is invariant under conjugation. In $f(c_0+Z)=\sum_i d_i Z^i$ it follows that $e v(d_i)\ge(e-i)v(d_0)$ for intermediate coefficients. For $v(Z)\ne h_0$ the constant or highest term is uniquely least. At a finite tie $v(Z)=h_0\ge0$, choose $s\in K$ of that value. For each $\lambda\in\mathbb F_p^\times$ maximality and the coefficient inequalities force $v(f(c_0+\lambda s))=v(d_0)$. Changing $\lambda$ by a term of positive valuation in $Z/s$ preserves this equality by the same coefficient inequalities. Hence throughout $O$,
\[
          v(f(x))=\min\{e\,v(x-c_0),\,v(f(c_0))\}.
\]
To certify the formula it suffices to witness the monic factorization, centers, coefficient inequalities and the $p-1$ displayed tie tests, or the Presburger condition that no integral tie exists. No verification of maximality or irreducibility is required. The separate linear identity handles vanishing at a center. Constants and zero polynomials are checked by their coefficients.

Include $0$ among the centers to enforce integrality. Evaluate the original test at every center. Else take a nearest center $c_j$ at distance of value $\gamma$. All other distances have values $\min(\gamma,v(c_i-c_j))$. This distance vector is attainable exactly when the centers inside the radius-$\gamma$ ball about $c_j$ occupy fewer than $p$ residue subballs: equivalently, it is impossible to choose $p$ of those centers with every pairwise distance of value $\gamma$. An unoccupied subball supplies a point with the required distances. Thus the remaining search over $u$ and its negation are finite center tests and Presburger conditions in $\gamma$ and parameter values. Eliminate group quantifiers, splitting infinity and minimum cases. Resulting value comparisons and fixed congruences have existential field expressions in the named language (split nonzero cases, represent integer values by field valuations, and use integrality and its complement). Witnessing the factor data and certifying failure in all these cases proves existential omission at this root and residue vector. Taking the finite conjunction for every eligible head and residue, together with completeness of the root list, proves the theorem. [Characteristic-two starting point](CHAR2_SINGULAR_CONTACT_REVIEW.md) · [Residue-subball criterion](PROJECTED_LINEAR_VALUATION_COMPARISONS.md)

## Every fixed multiplicative excess already carries arbitrary quadratic systems

For every fixed $\epsilon>0$, allowing downstream thresholds $m_i\le(2+\epsilon)(n-b)$ includes the entire common two-block decision problem of the truncated rings, even with $H(X)=X$, no scalar $u$, and degree at most two in the downstream witnesses. This is a reduction of decision problems. It does not assert undecidability.

To see it, use integral input tuples and a nonzero varying original scale $s\in tO$. The all-depth quotient problem can be written as finite disjunctions of simultaneous polynomial congruences at a common precision. In detail, modulo $sO$ an atom $F=0$ may be expressed as $tF=0$ modulo $tsO$, and $F\ne0$ as $s-tFh=0$ modulo $tsO$ with $h\in O$. The latter equality is equivalent to $tFh=s(1-tz)$ for some $z\in O$ and hence to $v(F)<v(s)$. Use fresh integral circuit wires for products and sums *at the working precision* $a_0=ts$; their defining congruences force the intended evaluations modulo $a_0O$. The resulting conditions in a branch are $Q_i(W;c)\in a_0O$ of witness degree at most two. Padding and finite disjunction handle different branches. All free input parameters are preserved. [Common two-block reduction](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md)

Fix an integer $j\ge1$ with $1/j\le\epsilon$. Set $a=a_0^j$ and require $H(X)=X\in aO^d$. Here $n=jv(a_0)$, $J=1$, and $b=0$. Put
\[
       F_i(X;c)=a^2 Q_i(X/a;c),\qquad s_i=a^2a_0 .
\]
These are integral polynomials in $X$ and the data since $\deg_W Q_i\le2$. Their precision is $2n+v(a_0)\le(2+\epsilon)n$. Substituting $X=aW$ is a bijection between permitted heads and all $W\in O^d$ and recovers exactly the original congruences. Universally testing the lifted input parameters and nonzero scales with these witnesses therefore retains the full common two-block difficulty, equivalent under standing resolution to the named-field two-block problem. Arbitrary fixed additive overhead $C$ on the positive side and the unrestricted number of witnesses on the hardness side are essential parts of the comparison.

## Every diverging additive allowance for uniform omission

Assume the standing resolution input and the resulting effective fiberwise closure theorem: for an existential $\Phi(c,a)$ one can compute an existential definition of $a'\in\overline{\{a:\Phi(c,a)\}}$, holding $c$ fixed. Let $h:\mathbb N\to\mathbb R$ satisfy $h(n)\to+\infty$. Suppose a procedure, for each input family, produces an existential omission formula with parameters free whose answers are correct **at every parameter tuple** in the range
\[
                  m_i\le 2(n-b)+h(n-b).
\]
Allow arbitrary answers outside that range. Even with the identity head and quadratic downstream tests, such a procedure would yield effective existential complements for arbitrary existential predicates over the named Laurent field. [Fiberwise closure theorem and proper replacement](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md)

Indeed fix a nonzero original precision $a_0\in tO$ and integral quadratic rows $Q_i(W;c)$ to be tested modulo $a_0O$. Make $a\in tO\setminus\{0\}$ a new free scale. Use the head $X\in aO^d$ and the downstream tests
\[
        a^2 Q_i(X/a;c)\in a^2a_0 O .
\]
Their actual solvability is independent of $a$, by $X=aW$. The head has $b=0$, $n=v(a)$; the downstream precision is $m=2n+v(a_0)$. For the fixed $a_0$, every sufficiently small nonzero $a$ lies in the promised range, because $h(n)\ge v(a_0)$ eventually. Let $S(c,a_0)$ be the set of such scales in $tO\setminus\{0\}$ on which the procedure's formula says omitted, **without imposing the precision promise in the formula**. This is an existential set. If the original system is insoluble then $S$ contains a punctured neighborhood of zero. If it is soluble then $S$ avoids a neighborhood of zero. Consequently original omission is equivalent to $0\in\overline{S(c,a_0)}$. The cited theorem turns the latter into an existential formula uniformly in the unchanged $c,a_0$. No evaluation, computability or field definition of $h$ is required by this translation.

For the full implication, represent an arbitrary existential predicate by its finite guarded projective alternatives under resolution. Each guard and its negation can be tested existentially using the unique field-digit coordinates. On each normalized integral witness chart of a projective alternative, scale the coefficients to integrality by a nonzero multiplier. By compactness, the chart lacks an exact point if and only if some nonzero principal precision already makes its polynomial congruences insoluble. At that precision introduce circuit wires to reduce the congruences to degree two, as above. Existentially guess the scaling and failed precision and apply the derived omission formula for the quadratic system. Conjunction over the finitely many charts and alternatives on the applicable guard certifies failure of the original predicate. Effective complementation of existential formulas, together with existential decision, decides arbitrary sentences by induction.

This sharpening uses effective, parameter-preserving formulas with pointwise correctness on the promise, even for a family containing off-promise parameter tuples. A decision algorithm only for closed sentences, or a procedure restricted to input families known globally to satisfy a bound, supplies a different guarantee. Mere unboundedness of $h$ along a subsequence also fails to justify the punctured-neighborhood argument, since incorrect off-promise answers might then accumulate at zero.
