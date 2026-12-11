# Existential images and the coverage problem

Fix a prime $p$, let $K=\mathbb F_p((t))$, and name $t$. Under the project's resolution hypothesis the existential theory is decidable. This round gives an internal proof draft of an effective reduction for one further operation on sets. Given an existential description of $S_c\subset K^m$, with parameters $c$, one can produce an existential description of the condition that **some open ball lies in $S_c$**. In the standard field this is equivalent to positive additive Haar measure. The output keeps the parameters free, so the operation can be used inside another existential test. One certificate is a nonzero determinant of polynomial evaluations at finitely many solutions after coordinate unpacking. Its required degree can be found by proof search. The argument gives no practical runtime estimate. [Proof and hypotheses](INSEPARABLE_PROJECTION_DECREASE.md)

## What actually decreases

Think of $S_c$ as the set of inputs at which a polynomial system has a witness. In characteristic $p$ the derivative of every $p$-th power vanishes. A projection can therefore appear singular even when its image fills the entire target. Each field element has unique coordinates in the basis $1,t,\ldots,t^{p-1}$ over the $p$-th powers. Unpacking the dependent outputs in these coordinates keeps all equations on the same witness. If the target has dimension $m$ and the differential has rank $r<m$, the source dimension minus the displayed target dimension falls by $(p-1)(m-r)$.

There is also a decrease if we reset the target to the Zariski closure of the image. Use the lexicographic order on the largest geometric fiber dimension, the largest generic component length among fibers of that dimension, and the source dimension. The length counts multiplicity at the generic point of a component. After shrinking to the dense target chart with the generic fiber dimension, unpacking either lowers the maximum dimension or cuts the maximum length by a factor of at least $p^{m-r}$. Restricting separately to a lower-dimensional exceptional source cannot increase the ordered pair of the first two entries. The third entry then breaks a tie. This yields a finite decomposition into smooth images on locally closed targets in unpacked coordinates. Their images on field points are relatively open in those targets.

The proof of the existential interior test needs only the simpler, displayed-target decrease. The stronger three-integer decrease explains how the geometry behaves inside the exceptional sets. The projection argument uses algebraic geometry over fields with a named $p$-basis. It takes no immediate-extension or lower curve certificate as input. Other agents checked the length comparison and the passage from geometric charts to a uniform formula with free parameters. These are internal reviews. We make no claim of publication priority. [Projection proof](INSEPARABLE_PROJECTION_DECREASE.md)

## What a coverage theorem would still have to prove

Let $R(w)$ say that a polynomial system has a witness at $w$. Define an existential set in one extra scalar coordinate by

\[
H(u,v)\quad\Longleftrightarrow\quad
 v=0\quad\lor\quad \exists w\,(u=vw\ \land\ R(w)).
\]

The origin has a neighborhood in $H$ exactly when $R(w)$ holds for every $w$. If $w$ is missing, the points $(vw,v)$ for arbitrarily small nonzero $v$ stay outside $H$. Thus prescribing the center of the ball already recovers the entire universal–existential coverage question. A uniform existential translation for prescribed centers would also translate complements of existential formulas by taking $R$ quantifier-free. That stronger result would address arbitrary alternation. The round supplies the translation for existence of some center.

Even a smooth family can miss whole open sets after the derivative problem has been resolved. For example, take the projective conic families over $b\in K^\times$ given by $XY=bZ^2$ and $N(X+\alpha Y)=bZ^2$, where $N$ is the unramified quadratic norm and $1,\alpha$ is a basis. They become isomorphic over the unramified quadratic extension. Each morphism is smooth and proper over this base, with one-dimensional geometric fibers of multiplicity one. The split family has a point for every $b$. In the norm family the line at infinity has no $K$-point, and a nonzero norm has even valuation. Every odd-valuation input is therefore missing. Inputs near $1$ have points by smooth lifting from the solution at $1$. The dimension and multiplicity data are identical. Coverage needs arithmetic information about the fibers.

The next test with consequences for the full problem is an effective criterion for **a missing input of a positive-dimensional smooth image**, with parameters retained. The conics give an explicit calibration case. The cone gives an exact test of the scope of any proposed extension to boundary points.

## Parallel results and their limits

| Investigation | Result and remaining hypothesis |
|---|---|
| Immediate extensions | A smooth center on a supplied equivariant projective model gives point descent under a standard discriminant-value hypothesis. A wild cyclic extension of fixed degree forces arbitrarily many digits before an approximate invariant is exposed. Existence of the model remains an input. [Equivariant descent](EQUIVARIANT_MODELS_AND_IMMEDIATE_TRANSFER.md) |
| Moving value directions | In an appropriate smooth residual presentation the witness loses at least one unit of transcendence degree per independent coarse value direction retained above the cut. A smooth rational example defeats every cut on its given presentation. Changing coordinates remains necessary. [Descent and all-cuts obstruction](JOINT_INITIAL_FACE_TRANSFER.md) |
| Shared quadratic witnesses | At odd primes, square systems with one unimodular source–target pair reduce to linear equations for any number of forms. A residual rank bound gives every target in a rectangular system. Rectangular systems outside the bound remain open. [Simultaneous Gram tests](SIMULTANEOUS_GRAM_TESTS.md) |
| Finite fibers and ramification | Empty finite fibers of dimension $D$ as algebras on $n\ge1$ generators are detected by at most $D(n-1)+1$ predetermined univariate tests, using the earlier no-root theorem. The projection note also distinguishes tame and wild branches for local coverage by rational maps of the line. [Finite-fiber certificates](FINITE_FIBER_ROOT_CERTIFICATES.md) · [Local branch criterion](INSEPARABLE_PROJECTION_DECREASE.md) |
| Curve foundation | Under the strengthened lower atlas, arbitrary mixed tests from two fixed smooth projective curves descend even if value groups grow nonconvexly. The atlas is an existing proof draft. A curve varying with an upper parameter still needs its own chart. [Two-curve transfer and audit](TWO_CURVES_WITH_VALUE_GROUP_GROWTH.md) |
| Arithmetic interpretation | In the specified additive language with named scalar multipliers, every fixed formula picks out boundedly many intervals of candidate exponents, even with per-depth advice. Divisibility violates that bound. Multiplication of quantified elements in the full field remains available. [Jordan-block obstruction](LINEAR_TESTS_FOR_DIVISIBILITY.md) |

The full theory remains open. The results above give separate statements for the standard field, for a recursively axiomatized class of valued fields, and for embeddings satisfying extra geometric hypotheses. They do not assume these classes coincide.
