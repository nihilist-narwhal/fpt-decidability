# Finite tests on two fixed curves under value-group growth

Fix a prime $p$. Let $K\subset E$ be henselian valued fields in equal characteristic $p$, with residue field $\mathbb F_p$ and value groups that are $\mathbb Z$-groups with the same least positive value $v(t)=1$. Assume $K$ is defectless with $p$-basis $t$ and satisfies the project's **strengthened lower curve atlas**, including its point-or-exclusion input for the bivariate transfer theorem. Let $C_1,C_2$ be smooth projective geometrically integral curves over $K$. For $P_i\in C_i(E)$, let $F=K(P_1,P_2)^h\subset E$, with the indicated henselization. Then $K\preceq_\exists F$ in the valued-field language with named $t$. In particular every finite mixed polynomial and valuation test over $K$ witnessed by these points and elements of $F$ has a realization over $K$. Point coordinates can be taken in any affine charts containing the points. No cofinality hypothesis is needed.

The argument combines the existing unequal-group scalar comparison and the local calculation at a nodal chart with the strengthened atlas for pointed curves. The atlas is imposed on the lower field. Its standard-field construction remains a geometric proof draft. [Scalar comparisons](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) · [Earlier nodal calculation](MIXED_SURFACES_AND_LOCAL_DEFECT.md) · [Lower atlas](CURVE_WITNESS_CHARTS_AND_PRODUCTS.md)

## Two arbitrary scalars

Take $r_1,r_2\in E$ and a finite part of the valued-field diagram of $K(r_1,r_2)$ over $K$. Clear denominators, retaining their nonvanishing. This gives finitely many polynomial zero tests and value comparisons in $r_2$ over $H=K(r_1)^h\subset E$. The unequal-group scalar comparison lemma supplies a solution in a finite extension $J/H$ with residue field $\mathbb F_p$ and value group contained in $vE$ over $vH$. When $r_2$ is algebraic over $H$, take $J=H(r_2)$.

Now $\operatorname{trdeg}(J/K)\le1$. If $vJ=vK$, use the recorded immediate transcendence-degree-one descent theorem. Its hypotheses hold since $J$ is henselian and immediate over $K$, and every finite witness tuple has separably generated field over $K$ because $t$ stays $p$-independent. In detail, the theorem reduces a one-dimensional witness locus to a separable plane equation, protects its derivative, denominators and the leading terms of the finitely many nonzero test functions by lower-field congruences, and applies bivariate congruence transfer followed by Hensel correction. The zero-dimensional case follows from defectlessness. [Immediate descent and the lower curve hypothesis](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md)

If $vJ\ne vK$, purity of $vK\subset vE$ gives positive rational value rank over $K$. Abhyankar's inequality forces that rank and the transcendence degree both to be one. The inclusion of the lower value group in $vE$ is elementary by Presburger elimination. It follows that $vK\preceq_\exists vJ$ in the ordered abelian group language. The residue fields agree. Existential AKE for extensions without transcendence defect over a henselian defectless base gives $K\preceq_\exists J$. [AKE input](KUHLMANN_REDUCTION.md)

In either case the original finite list is realizable in $K$, with $r_1$ also free to move. Compactness embeds $K(r_1,r_2)$ over $K$ into a henselian elementary extension of $K$, and the embedding extends to $K(r_1,r_2)^h$. This proves existential descent from the latter field, including when the scalars are algebraically dependent.

## One scalar for a point on a curve

First take a curve of genus at least two. Use the generic isomorphism of the strengthened atlas to work at the actual reduction center of the upper point. A two-digit exclusion is impossible because both valuation rings have the same quotient modulo $t^2$. At a smooth center, fix the upper value of one free coordinate. The others are recovered over its henselization by the invertible Jacobian minor and the common rational residue point.

At a nodal center let $G,F,c,\lambda$ be the lower atlas data. Here there are $n-2$ independent equations $G$, $G(c)=0$, and the derivative of $A=F-\lambda G$ vanishes at $c$. Its residual quadratic term $Q$ has nondegenerate polar form on the tangent plane $T=\ker d\bar G$. Write the displacement of the upper point as $x$; the zero displacement case is already lower. Let $e_0$ be a nonzero coordinate of $x$ of minimum value and $d=\overline{x/e_0}\in T\setminus\{0\}$. The linear form $B_Q(d,-)$ on $T$ has a one-dimensional kernel $W$. Choose a linear form $L$ over $\mathbb F_p$ on the ambient coordinates with $L(d)\ne0$ and $L|_W\ne0$. The two forbidden proper hyperplanes in the dual do not cover it, including for $p=2$.

Set $e=L(x)$, so $v(e)=v(e_0)>0$. The actual vector $D=x/e$ is integral and satisfies $L(D)=1$. Over $K(e)^h$ take the scaled equations

\[
 G(c+eD)/e=0,\qquad
 [A(c+eD)-A(c)]/e^2=-F(c)/e^2,\qquad L(D)=1 .
\]

All coefficients are integral by the critical identities, and the right side is integral by the known upper solution. At its residue the derivatives restrict first to $T$, then to $W$, and finally to zero under $L$. The square system therefore has invertible Jacobian. The residue coordinates lie in $\mathbb F_p$. Multivariate Hensel in $K(e)^h$, followed by uniqueness at the same residue in $E$, recovers the actual $D$. Thus $K(P)\subseteq K(e)^h$. This implements the earlier plane-node argument directly on the constrained equations of the strengthened atlas, where $e$ may have value outside $vK$.

For genus zero or one, a point of algebraic locus over $K$ is already lower by purity, the common residue field and defectlessness. For a generic $P$, take a separating function $f_0$ on the smooth curve. Choose two finite $K$-rational nonbranch values with difference of value zero, possible by avoiding a finite set in each of two distinct residue classes. At least one, say $a$, satisfies $v(f_0(P)-a)\le0$. The function $f=1/(f_0-a)$ has geometrically simple poles and $f(P)$ is integral. This choice removes any need for lower values cofinal above $-v(f_0(P))$.

Take $\ell=2$ for odd $p$ and $\ell=3$ for $p=2$. Choose $N\ge6$ coprime to $p\ell$, and $s\in t\mathcal O_K\setminus\{0\}$ avoiding the finitely many values for which a zero of $1+sT^N$ is a branch value of $f$. The tame cover $z^\ell=1+sf^N$ has an upper point over $P$ by Hensel at 1. Its smooth projective model is geometrically integral of genus at least two, by its simple zeros, separable poles and tame Riemann–Hurwitz as in the original cover construction. Apply the atlas on the cover and project back. [Cover argument](CURVE_WITNESS_CHARTS_AND_PRODUCTS.md)

Applying the point construction twice embeds $K(P_1,P_2)^h$ in $K(r_1,r_2)^h$ inside $E$. The two-scalar result proves the assertion. It applies to products of fixed $K$-curves of every genus and arbitrary mixed tests on their witnesses. For a varying curve over $K(r_1)^h$ the local argument still works if the needed chart over that field is supplied. The present lower axioms give the atlas over $K$; obtaining an admissible chart for a general varying fiber remains open.

## Audit scope

An additional internal reading of the contraction, bounded polarization, critical-value tests and effective lower axioms found no counterexample to the unmarked certificate. The bare point-or-exclusion axiom yields existence descent. Recovering the particular points used here requires the stronger atlas on pointed curves as well. The argument uses neither a marked approximation theorem nor the withdrawn genus-one multiplicity bound. [Unmarked certificate](UNMARKED_CURVE_CERTIFICATE.md) · [Previous independent audit](UNMARKED_CURVE_SECOND_AUDIT.md)
