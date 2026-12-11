# Algebraic winning parameters and a compact total map with no smaller witness selections

Let \(K=\mathbb F_p((t))\), \(O=\mathbb F_p[[t]]\), and \(k_0=\mathbb F_p(t)^h\subset K\). A parameter \(c\) wins a compact polynomial game when, for every target \(x\in O^d\), the polynomial witness conditions \(R(c,x,y)\) have a solution in an integral box. Finite unions of polynomial systems are allowed. Coefficients of the game lie in \(k_0\). We give a sufficient condition for approximating a particular winner by winners over \(k_0\), then an unconditional total compact game showing the condition need not hold at all. The example has an arithmetic proof of totality independent of witness selection.

## A pointwise certificate suffices

Assume the standing full resolution hypothesis and the [two-block agreement of \(k_0\) and \(K\)](THREE_BLOCK_SENTENCE_COMPLEXITY.md#the-rational-henselization-agrees-through-two-quantifier-blocks). Suppose at **one** winning \(c\in K^m\) there are finitely many algebraic selections supplying at least one witness at every target. They may use arbitrary coefficients \(\theta\in K^h\), and may first unpack the target to any fixed finite depth into its \(p\)-basis coordinates. Each selected chart has geometrically zero-dimensional or empty fibers over the targets where it is used. We use finite-type algebraic selections: they are given by polynomial equations and localizations, possibly with auxiliary coordinates, and the original witness is a regular function on the chart. The fiber dimension bound applies to all chart variables, not just the displayed witness. There is no uniform bound on the descriptions over different games or different winning parameters.

Then every digit neighborhood of \(c\) contains a winning parameter from \(k_0\). The selection coefficients may be approximated at the same time by lower coefficients for new selections covering every **Laurent** target. Only existence of the asserted selections at this particular parameter is required.

To prove this, treat their finitely many coefficients \(\theta\) as new existential variables together with \(c\). Unpacking is expressed by quantifying over the full tuple of digit coordinates and packing by a polynomial; this gives all integral targets in both fields. Take the conjunction of each chart's equations, the graph of its witness map and the original witness requirements. Localize by adding inverse variables. On the joint \((c,\theta,x)\)-parameter space retain a chart only on the constructible locus where its geometric fiber is zero-dimensional or empty. This locus can be obtained by stratifying the polynomial presentation by its Gröbner basis. The cutoff removes no chart needed at the given winner. It prevents dimension jumps after specializing coefficients from invalidating the argument. Integrality of required coordinates can be imposed by adjoining solutions of the finite equations \(z^p-z=t u^p\), which in both fields test \(u\in O\) and preserve finiteness.

For these finite fibers, failure of the entire list has an existential formula \(E(c,\theta,x)\) over the base coefficients, by the [finite-algebra root certificate](FINITE_FIBER_ROOT_CERTIFICATES.md#uniform-families-and-the-decision-consequence). In \(K\) existence of a chart witness and \(E\) are disjoint and exhaustive at every parameter. These two correctness statements are universal or universal–existential sentences: at least one of the two existential predicates holds everywhere, and they never hold simultaneously. Thus they hold in \(k_0\) by the same two-block agreement. Coverage at fixed \(c,\theta\) now says that there is no integral target \(x\) satisfying \(E\); it is universal, since both membership in the integral box and \(E\) are existential.

Add lower-centered digit-ball conditions on \(c,\theta\) to the outer existential block. Such balls about the actual tuple at arbitrary prescribed precision exist by density and have existential field descriptions. The assertion that some parameter and chart coefficients in these balls give coverage is now an \(\exists\forall\) sentence over \(k_0\). It holds in \(K\), hence in \(k_0\). For the resulting lower parameters the universal coverage formula holds back in \(K\) by two-block agreement with those parameters named. Chart witnesses give original witnesses there.

In particular, a counterexample to algebraic winner existence must defeat these pointwise finite algebraic selections at **every** winning parameter. Even without selections, if omission of \(R(c,x,y)\) itself has a uniform existential formula, the same two-block argument applies directly. Thus an actual three-block separator would refute that single inner omission assertion; a separate elimination of the complementary coverage predicate is unnecessary.

## A total compact family attaining the full selection dimension

Fix any \(q=p^e\ge2\), put \(P_q(Y)=\sum_{i=0}^{q-1}t^iY_i^q\), and let \(\ell\) range through \(\mathbb F_p\), using the equation \(\ell^p=\ell\). Consider the single positive compact game
\[
 \forall (r,b)\in O^2\quad \exists Y\in O^q,\ \ell\in O:
 \qquad \ell^p=\ell,\qquad
 P_q(Y)-r^{q-1}Y_0+\ell r^q=b.                                    \tag{1}
\]
Equivalently this is a finite union of compact polynomial images, indexed by the tag \(\ell\). It covers **every** target. For \(r=0\) the coordinates of \(Y\) are uniquely determined by \(b\) by digit unpacking. For \(r\ne0\), divide (1) by \(r^q\) and put \(Z=Y/r\). The image of \(Z\mapsto P_q(Z)-Z_0\) on \(K^q\) is the kernel of the map taking the coefficient of \(t^0\) in the Laurent expansion. Every summand has zero constant coefficient after the indicated subtraction. Conversely every positive-order tail is \(Z_0^q-Z_0\) by Hensel. Monomials of exponent not divisible by \(q\) occur in the other slots; the relation \([t^{qj}]=[t^j]\) modulo the image reduces every remaining negative exponent to one of these. Thus a constant tag \(\ell\) gives a preimage of \(b/r^q\).

Every resulting \(Y\) is integral when \(r,b\) are integral. If \(v(Y_0)<0\), then \(v(P_q(Y))\le qv(Y_0)<v(r^{q-1}Y_0)\) by the distinct value classes of its summands. If \(Y_0\) is integral and some other coordinate has negative value, then \(P_q(Y)\) has negative value while all remaining terms of (1) are integral. Both possibilities contradict (1).

**Sharp lower bound.** Even after any prescribed finite unpacking of both target coordinates, a finite list of algebraic selections covering all of (1) must have a chart with geometric fiber dimension at least \(q-1\). The full source satisfies this dimension bound: at each fixed tag and target its fiber is a nonconstant hypersurface in \(q\) variables. The following argument adapts the [self-similar selection obstruction](SELF_SIMILAR_SMOOTH_MULTISECTION_OBSTRUCTION.md) to total coverage on the compact box.

First use the original target. If all selection fibers have dimension at most \(d\), the closure of their chart images in the \((r,b,Y,\ell)\)-space has dimension at most \(2+d\). Use only the parts at \(r\ne0\); every component of their closure meets that open. The boundary \(r=0\) has dimension at most \(1+d\). For each \(c\in O^q\), take \(r_j=t^j\), \(b=P_q(c)\). Total coverage gives integral selected witnesses for these targets. Compactness gives a subsequence converging to \(Y=c\), since at \(r=0\) the unpacking is unique; the finite tags may be made constant on the subsequence. The boundary's projection to \(Y\)-space therefore contains \(O^q\), which is Zariski dense in \(\mathbb A^q\). This forces \(q\le1+d\).

For the unpacked target, put \(r=R^q,b=B^q\). On \(R\ne0\) make the invertible change
\[
       Y_0=B+R^{q-1}Z_0,\qquad Y_i=R^{q-1}Z_i\quad (1\le i<q).
\]
The exact difference between the two sides of (1) becomes
\[
 R^{q(q-1)}\big(P_q(Z)-R^{q-1}Z_0+\ell R^q-B\big).
\]
In particular the *same tag* works in both directions, in every characteristic. The transformed solutions in the \((R,B)\)-coordinates are integral by the integrality argument above. Iterate \(k\) times on \(r=R^{q^k}, b=B^{q^k}\), with \(ek\) at least the proposed depth. All unpacked target coordinates on this slice are polynomial functions of \(R,B\): the only possibly nonzero terminal coordinate of each is its zero-word coordinate. Pulling the selections back along this polynomial map preserves their fiber dimension bound. The invertible changes on \(R\ne0\) would then cover every integral \((R,B)\) with \(R\ne0\) by selections with fiber dimension bound \(d\), contradicting the original boundary dimension argument for \(d<q-1\).

The example rules out requiring lower-dimensional selections even for a true positive game with compact source and target. Each tag component is relatively smooth over \(r\ne0\), but smoothness there does not control the limiting targets at \(r=0\). The explicit tag computation proves totality without choosing algebraic sections. This game has coefficients in \(\mathbb F_p(t)\) and no outer parameter requiring a transcendental value.

## One polynomial on a full integral box

The same lower bound applies to a surjective scalar polynomial with unrestricted integral source. Free the tag, using an integral variable $w$ in $B=P_q(Y)-r^{q-1}Y_0+wr^q$. Set
$$
 g(r,Y,w,D)=r^p+tB^p+\sum_{j=2}^{p-1}t^jD_j^p .
$$
Packing and the successful constant tags show that $g$ covers $O$. The boundary proof still projects to every limiting $Y=c$, since $w$ is bounded, and $w$ stays unchanged in the self-similar identity. On the targets $r^p+tb^p$, any witness must reproduce precisely the input pair $(r,b)$ by uniqueness of the first digit unpacking. Every finite-height scalar-target selection restricts to algebraic selections at a finite digit height on this pair, since the finitely many target digits on this slice are polynomial in finitely many digits of $r,b$. A bound on all the geometric fiber dimensions persists under this base change. Consequently some chart must still have fiber dimension at least $q-1$. At scalar Cartier height one, the old constant-tag charts attain $q-1$.
