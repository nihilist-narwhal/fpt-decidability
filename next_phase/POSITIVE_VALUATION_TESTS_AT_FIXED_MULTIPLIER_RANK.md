# Exact product sections at fixed multiplier rank

Let $K=\mathbb F_p((t))$, $H=K^Q$, $R=O^Q$ for a specified $p$-power $Q$. Consider one exact product $UV=W$ with $(U,V,W)$ in a jointly parametrized affine $R$-lattice in $K^3$. The rank $r$ is the dimension of the $H$-span of the projected lattice directions in $U$. The [earlier rank reduction](CARTIER_RANK_OF_A_PACKED_MULTIPLIER.md) removes all but $r$ scalar witnesses. For this exact problem one can identify the residual language more precisely.

**Theorem.** Feasibility reduces to a positive Boolean combination of comparisons $v(P(h))\ge v(D(h))$ in $r$ integral unknowns over $H$, taking $v(0)=\infty$. Conversely any such feasibility problem in $r$ integral unknowns can be represented by one product at rank $r$, allowing $Q$ to grow with the syntax. The reduction is parameter-preserving. In the forward direction the finitely many preliminary choices of bases and pivots use tests on visible parameters alone.

## Upper direction

Expand the given lattice directions into $Q$ coordinates over $H$. Apply integral column operations to the $U$-projection to choose $r$ independent generator columns and kernel columns. For example, Smith reduction after clearing denominators also uses row operations on the coordinate description, whose inverses recover the original $U$. This gives $U=u_0+\sum_{i=1}^r a_i h_i$, $h_i\in R$. In $V,W$ use the same change of variables. At fixed $h$, all remaining directions enter linearly. Expanding $UV=W$ in $H$ coordinates gives $A(h)y=b(h)$ over $H$ with $y$ integral, $A$ affine and $b$ of degree at most two.

For each $k$ from 1 through the number of output rows, and each $k$-minor $m'$ of $[A\mid b]$, impose
$$
 v(m')\ \ge\ \min_{m\text{ a }k\text{-minor of }A} v(m).
$$
An empty minimum is infinity. These conditions are necessary by multilinearity. They force equal rank by testing the first size beyond the rank of $A$. In the common column span, equality of top determinant ideals then forces equality of the nested column lattices: in a basis of the larger lattice the determinant of a basis of the smaller is a unit. The same statement for the fractional coordinate minors follows by clearing denominators or factoring the common nonzero maximal minors of the chosen span basis. Rank zero requires $b=0$. Thus the conditions suffice. A minimum expands as a finite disjunction. Equivalently zero minors can be included. Every unaugmented minor has degree at most $k$ and every augmented one at most $k+1$.

## Converse, including disjunction

Put the positive formula into disjunctive normal form. For each branch $a$ introduce an integral selector $s_a$, with $\sum_a s_a=1$. For each comparison $v(P)\ge v(D)$ in that branch impose
$$
 D(h)y=P(h)s_a
$$
with a fresh integral $y$. One selector must be a unit, so all the comparisons of its branch hold, also if $D=0$. Conversely take one successful selector to be one and the others zero. An identically false formula can be handled by an inconsistent target. Thus every term that needs evaluation is a polynomial in $h$ times a single integral wire or a constant.

Compute each monomial by repeatedly multiplying a prior wire by one original $h_i$. Add coefficients only in the final affine rows, so fractional coefficients cause no integrality issue for monomial wires. A single product encodes every such instruction: take the first factor $U=\sum_{i<r} t^i h_i$ with the indices starting at zero, and the second $V=\sum_j t^{rj}v_j$ for the required right wires. Use $Q$ larger than every product index $i+rj$. As in the earlier packing argument first transport the source over $R$ by Frobenius. Set each used slot of $W$ to its designated result and let unused cross-products have free integral slots. Enforce an affine circuit equation by setting a spare slot of $W$ to its affine residual. No term of $UV$ occupies that slot. Thus the joint lattice itself is parametrized by all independent wires, and the projection of $U$ has precisely rank $r$. Rank zero reduces to tests on constants and can also use $U=V=0$ with residuals in $W$.

## Consequence at rank two

Every residual comparison is a quantifier-free *valued-field* predicate, including when a denominator is zero. For a nonzero denominator it tests membership of the quotient in the valuation ring. The field $H$ with uniformizer $t^Q$ is isomorphic to the named Laurent field by Frobenius. The upper theorem therefore puts rank two in the exact scope of the [two-witness omission theorem](COVERAGE_WITH_CURVE_FIBERS.md). This gives parameter-preserving existential omission **conditional on the repository's bounded unmarked curve certificate draft**, in addition to the standing resolution assumption when the resulting existential sentences are to be decided. Frobenius-coordinate parameters are uniquely and existentially specifiable in the original field. The application covers arbitrarily many correlated lattice generators and exact or individually scaled precision equations expressible by integral linear slack directions. It does not require a modulus predicate on value-group variables. The univariate method already handles rank one without the curve input. At rank three the same reduction can return any positive polynomial valuation problem in three unknowns.
