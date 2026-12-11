# A global test for a proposed decision method: finite valuation representatives

Work in the standard field $K=\mathbb F_p((t))$, with named $t$, $v(t)=1$ and $O=\mathbb F_p[[t]]$. View $\mathbb N$ as the interpreted nonnegative value monoid. Multiplication in $K$ gives addition there. The argument is first-order in the valued-field language, or in the field language with the project's definition of $O$. It needs no resolution assumption. The [earlier arithmetic audit](../notes/fullth_ae_definability_arithmetic_redteam_wave38.md) treats a definable set of exact monomials. This test allows different parameters for every finite interval, arbitrary units and even infinite fibers of representatives.

**Criterion.** Fix one formula $S(s;h)$ with a fixed finite tuple of parameter variables. Suppose that for arbitrarily large $N$ there are parameters $h$ such that:

1. For each $0\le n\le N$ some nonzero $s$ of value $n$ satisfies $S(s;h)$.
2. Any two such representatives $s,s'$ of the same $n\le N$ satisfy $v(s-s')>2n$ (including equality of the field elements by the usual infinity convention).

Then multiplication on the entire standard natural-number value monoid is first-order definable in $(K,t)$. Its full theory is consequently undecidable. This is a sufficient condition. We have no formula with this property. Under the working hypothesis of decidability, **each fixed formula must have a finite bound** on how long it can do this, even if one changes all its parameters with the interval. If a decision procedure existed, the bound would be effective in the formula: test successive standard endpoints for the sentence asserting existence of good parameters, stopping at the first failure. An upper bound by itself gives no decision procedure for general sentences.

## Reading a bit without naming a monomial

For $z\in K$ its coefficient at $t^0$ is zero precisely when
$$z=X^p-X+\sum_{i=1}^{p-1} t^iY_i^p$$
has a solution. The right side has constant coefficient zero. Conversely, each of the finitely many negative monomials can be handled separately: write its exponent as $p^k e$ with $p\nmid e$. Modulo the image of $X^p-X$ the monomial with its prime-field coefficient becomes the monomial of exponent $e$, which is in the slot $t^iK^p$ for $i\equiv e\pmod p$. The positive-valuation remainder lies in the Artin–Schreier image by Hensel. Subtracting $j\in\mathbb F_p$ therefore gives an existential test for coefficient $j$.

Write $C(z)$ for this coefficient map. For $b\in O$, two representatives of value $n$ agree on $C(b/s)$ for every $b$ exactly if $v(s-s')>2n$. Indeed $v(1/s-1/s')=v(s-s')-2n$ for distinct representatives. Positive value implies invisibility for every $b$. For value $-m\le0$, testing $b=t^m$ detects the nonzero leading residue. These powers are used in the proof; the formula for $C$ does not quantify over them.

Choose one representative $s_n=t^n e_n$ at each of the finitely many levels. The units $e_n$ may all be different and carry arbitrary tails. For $b=\sum_{j=0}^N b_jt^j$, $C(b/s_n)$ is a linear combination of $b_0,\dots,b_n$ with nonzero coefficient $\bar e_n^{-1}$ on $b_n$. We can therefore prescribe all $N+1$ readings independently by triangular substitution. With condition 2 the readings are independent of which representative is used. In particular a single $b$ can mark precisely any desired subset of $[0,N]$ by the test $C(b/s)=1$.

## From finite subsets to multiplication

The certificate that $h$ satisfies 1 and 2 through a variable endpoint $N$ is itself first-order. Both interval comparisons and doubling are available in the interpreted value monoid. No particular choice of representatives has to be definable. Coverage on arbitrarily large intervals gives coverage up to each requested endpoint by restriction.

For $a>0$ define $a\mid d$ by asking for a good $h$ through $d$ and a code $b\in O$ whose marked subset of $[0,d]$ contains $0$ and $d$, with every positive marked $j$ having a marked predecessor $i$ with $i+a=j$. If $a\mid d$, code the multiples of $a$ in the interval. Conversely descent from $d$ to zero proves divisibility in the standard integers. Define $0\mid d$ by $d=0$. This gives a single formula uniform in both inputs. For $n>0$ the least positive common multiple of $n,n+1$ is $n(n+1)$, so subtracting $n$ defines $n^2$; zero is handled separately. The identity $(x+y)^2=x^2+y^2+2xy$ now defines multiplication. The resulting interpretation reduces true first-order arithmetic effectively to the Laurent theory for a fixed successful formula $S$. Any fixed field parameters used to describe the family can be included among $h$, since the goodness tests suffice for soundness.

The interval need not start at zero in a proposed construction. For example, coverage of some $[A,A+N]$ with agreement $v(s-s')>v(s)+N$ at each common value in that interval suffices. Divide the representatives by an extra parameter of value $A$. A normalized level $k\le N$ then has agreement strictly beyond $k+N\ge 2k$. The normalized family still has fixed syntax.

## A uniform bound at the quantifier-free level

For any fixed quantifier-free valued-field formula $S(s;h)$ in ring terms with valuation comparison, let $D$ be the sum of the degrees in $s$ of the polynomials needed for its atoms (include differences for equalities). Specializing the parameters can only lower this bound. Ignore identically zero polynomials. In a valued algebraic closure, if none of the nonzero roots of these polynomials has value $n$, each polynomial has constant value throughout the shell $v(s)=n$. This follows by factoring: each distance to a root has value equal to the lesser of the two distinct valuations; a zero root contributes $n$. The Boolean formula is thus constant throughout the shell.

For $n\ge1$, an entire shell violates precision condition 2: $s$ and $s(1+t)$ have distance of value $n+1\le2n$. Therefore each positive level of a good interval $[0,N]$ consumes at least one of the at most $D$ root valuations. In particular **$N\le D$**, independently of the coefficients. Rational expressions on their domains can be handled by including their denominators. This proof does not extend just by counting roots after projecting a definable set with extra field variables.

## Research consequence

The perfect-hull project motivates seeking a uniform proof mechanism. Its [porting audit](ROUTE_B_PERFECTNESS_LEDGER.md) identifies where the discrete, imperfect field requires different lifting arguments. Here discreteness also creates a test for any proposed uniform choice of scales: once representatives become precise enough on long finite intervals, the existing additive equation reads independently chosen digits and gives arithmetic. A proof may use representatives externally, as in a finite Presburger specialization. The criterion concerns first-order access to whole intervals of them inside the named field. The unresolved test is whether the bound survives quantified families, beginning with projections. A violation would settle the original question negatively; preservation for a new class is strategically valuable if it gives a reusable projection theorem.

Quantified cases now have proofs. The [additive elimination argument](ADDITIVE_PROJECTIONS_AND_VALUATION_REPRESENTATIVES.md) handles all quantifier alternations under its coset hypotheses. Independent bounds cover [linear witnesses with moving coefficients](PROJECTED_LINEAR_VALUATION_COMPARISONS.md), [tame curve projections](RAMIFIED_CURVE_REPRESENTATIVE_BOUND.md), and [simultaneous wild Laurent pencils](THIN_LAURENT_PENCILS.md). A [logical comparison and duality criterion](WHAT_THE_REPRESENTATIVE_TEST_CAN_DECIDE.md) specify the implications for decidability.
