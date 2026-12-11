# An exponent-matrix test for eliminating polynomial witnesses

Let $K=\mathbb F_p((t))$, with named $t$, and let $O$ be the valuation ring. Suppose a finite family of polynomial expressions in the unknown tuple $X=(X_1,\ldots,X_n)$ has the form
$$
                 F_s(X)=c_{s0}+\sum_{i=1}^m c_{si} X^{a_i}.
$$
The distinct nonconstant exponent vectors $a_i$ have nonnegative integer entries. The coefficients can be arbitrary field parameters, or rational functions of retained parameters with guarded denominators. Divide each row $a_i$ by its largest common power $q_i$ of $p$, giving $b_i=a_i/q_i$. This division is separate for each monomial.

**Positive result.** If the rows $b_i$ are linearly independent over $\mathbb F_p$ upon reduction modulo $p$, the entire existential block $X\in O^n$ can be eliminated from any Boolean combination of simultaneous zero tests, Presburger comparisons of the valuations, and leading-coefficient tests on the $F_s$. The result uses only the retained coefficients, their finitely many $p$-basis coordinates, rational functions, valuation tests and finite-residue tests. In particular both membership and omission have effective existential ring formulas with the coefficients free. The number of outputs, witness dimension, degrees and individual Frobenius powers can grow.

**Boundary.** There is a family of square, full-rank normalized exponent matrices with determinant $p$ for which exact integral systems already encode every integral polynomial system with parameters. The matrices have a single nontrivial Smith invariant, exactly $p$. In this class a parameter-preserving existential omission theorem would resolve the project's general omission problem under the standing resolution assumption. Even deciding closed two-block coverage for the class has the full two-block difficulty. This is a worst-case boundary; many systems outside the positive hypothesis are decidable by other methods.

## Replace the monomial map by its values and residues

Work first where all $X_j$ are nonzero. The tuple $w_i=X^{b_i}$ has a simple image description. Its valuations must equal $B\gamma$, where $B$ has rows $b_i$ and $\gamma\in\mathbb Z_{\ge0}^n$. Its leading coefficients must equal the multiplicative monomials with matrix $B$ evaluated on some tuple from $(\mathbb F_p^\times)^n$. These are a Presburger condition and a finite disjunction. They suffice. Having chosen the input powers of $t$ and input leading coefficients, the residual demand is an arbitrary tuple of principal units. The map on principal units induced by $B$ is onto: an integral Smith normal form changes variables and outputs by invertible monomial maps of the group, and each nonzero diagonal factor is prime to $p$ by the rank hypothesis. Taking that power is bijective on principal units by Hensel. This argument uses powers of $t$ to prove realizability in the standard field. The resulting formula has no variable exponentiation of $t$.

Partition the remaining inputs according to which $X_j$ vanish. Remove monomials touching those coordinates, then remove the zero columns on the surviving rows. Those surviving rows were already zero in the removed columns and remain independent modulo $p$. Thus the same argument handles every coordinate stratum.

## Express the remaining equations in linear coordinates

Put $Q=\max_i q_i$, a power of $p$ (the constant-only case is immediate). For each monomial output $w_i$ introduce the $Q/q_i$ coordinates $u_{ih}$ specified by
$$
                w_i=\sum_{h<Q/q_i} t^h u_{ih}^{Q/q_i}.
$$
This is a bijection on field tuples. Valuation and leading coefficient of any nonzero $w_i$ are given by its unique least-value slot. The valuation is $h+(Q/q_i)v(u_{ih})$ and the leading coefficient equals the leading coefficient of $u_{ih}$. This includes the zero tests by partitioning slot vanishing.

Substitute these expressions in $F_s=c_{s0}+\sum_i c_{si} w_i^{q_i}$. Expand the coefficient $c_{si}t^{h q_i}$ and the constant in the $Q$-basis $1,t,\ldots,t^{Q-1}$. The result has the shape
$$
                     F_s=\sum_{r<Q}t^r L_{sr}(u)^Q ,
$$
where each $L_{sr}$ is affine in the **same joint tuple** of new unknowns. Its coefficients are computable from the $Q$-coordinates of the retained parameters. Equality to zero tests all these linear rows; valuation and leading coefficient again use the unique least-value slot. Thus the entire formula now measures only affine functions of $u$. Integrality or unboundedness of the original $X$ is implemented in the valuation-vector condition above.

For clarity, the linear elimination works with leading coefficients as well as with the [previously treated valuations](PROJECTED_LINEAR_VALUATION_COMPARISONS.md). Write $\operatorname{ac}(x)$ for the leading coefficient of a nonzero Laurent series. Eliminate one scalar $u$. Divide the nonconstant affine tests involving it by their nonzero slopes, obtaining centers $c_j$ affine in the remaining unknowns. First allow $u$ to equal a center. Otherwise choose a nearest center $c_*$, and guess $r=v(u-c_*)$ and $\lambda=\operatorname{ac}(u-c_*)\in\mathbb F_p^\times$. Equal centers are handled directly. For $d_j=c_*-c_j\ne0$, if $r<v(d_j)$ use $(r,\lambda)$ for the value and leading coefficient of $u-c_j$; if $r>v(d_j)$ use those of $d_j$. At equality use $(r,\lambda+\operatorname{ac}(d_j))$, requiring the displayed residue to be nonzero. Cancellation there would contradict maximality of the chosen distance valuation. Conversely $u=c_*+t^r\lambda$ realizes every permitted list. After reintroducing the slopes only center differences and the earlier independent forms remain. Elimination can be repeated since the slopes do not depend on any remaining unknowns. Quantification on $r$ and all other value variables is Presburger, with fixed finite residue choices. Conditions involving a zero slope or an infinite valuation are split separately.

Finally, for $x\ne0$ and $c\in\mathbb F_p^\times$ the condition $\operatorname{ac}(x)=c$ is ring-existential with named $t$. For $p>2$ take the union of $ct^j(K^\times)^{p-1}$ for $0\le j<p-1$; principal units are $(p-1)$st powers, and the $(p-1)$st power of a nonzero residue is one. At $p=2$ the only nonzero leading coefficient is one. Complements use the other residue cases. The graphs of the $Q$-basis coordinates are unique polynomial packing equations. Presburger elimination leaves linear comparisons and constant-modulus congruences of valuations, expressible existentially with field representatives by the usual valuation-ring definitions. The same steps apply to the negation of the final test. This proves the asserted uniform omission formula.

## One invariant equal to the characteristic

Compile any finite conjunction of affine and multiplication instructions over integral inputs. Auxiliary wires can be chosen integral. Number its $g$ multiplication gates $z_i=x_i y_i$ with $0\le i<g$ and take $q=p^h\ge g^2$. Gates can be added redundantly if necessary. In the notation of the [single-multiplication encoding](ONE_PRODUCT_UNIVERSALITY.md), let
$$
 L=\sum_{i<g}t^i x_i^q,\qquad R=\sum_{j<g}t^{gj}y_j^q,
 \qquad S=\sum_{i,j<g}t^{i+gj} c_{ij}^q ,
$$
where $c_{ii}=z_i$ and the off-diagonal $c_{ij}$ are extra wires. Introduce two integral unknowns $U,V$ and impose exactly the two nonlinear encoding rows
$$
                     V=1+t R^p,\qquad U^p V=L^p+t S^p.
$$
Since $V$ is a unit, these equations are on a fixed nonzero chart for $V$. Substitution yields $(U-L)^p+t(UR-S)^p=0$. Independence of the slots zero and one modulo $p$ gives $U=L$ and $LR=S$. The $q$-slots then force $c_{ij}=x_i y_j$ for every pair. The converse assigns those products, sets $U=L$, and uses the displayed value of $V$. Raising the original affine wire equations to the $pq$th power preserves exact equality in the field.

Consequently every row is affine-linear in the monomial tuple
$$
                    V,\quad U^p V,\quad Z_1^{pq},\ldots,Z_s^{pq},
$$
where the $Z_i$ list the distinct ordinary wires, including the off-diagonal ones. Coefficients may contain retained inputs. The normalized rows are $e_V$, $p e_U+e_V$ and the individual $e_{Z_i}$. Their square matrix has determinant of absolute value $p$. If a redundant wire is absent drop it, or introduce a copy constrained by a raised affine equality to ensure its presence. Neither $U$ alone nor an additional monomial mixing ordinary wires is used. The height $q$ and the size of the system can grow; the sole nontrivial normalized Smith factor stays $p$.

No resolution is used in the two encoding directions on integral systems. For closed coverage use the prior equivalence with the question whether an arbitrary integral polynomial takes all values of $O$, and encode its fiber equations with the target retained. For uniform omission use the project's [parameterwise projective replacement](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md), take normalized integral charts and clear coefficient denominators. A uniform negative certificate for all the resulting encoded systems gives a certificate for each empty original chart, and conjunction across the alternatives handles the existential predicate on the applicable guard. This last step uses the standing resolution input. The proof uses exact field equations and does not assume that Frobenius packing preserves a congruence at the same truncation depth.

The row system can even be combined into one zero test while keeping the **normalized** exponent matrix. For rows $P_j$, choose a $p$-power $T$ at least their number and take $\sum_j t^j P_j^T$. It vanishes precisely when all rows vanish. A monomial used by at least one row cannot disappear by coefficient cancellation across the distinct $T$-slots. Its new exponent is $T$ times its old one, which normalizes to the same row as before. This last scalar equation has actual monomials $V^T,(U^pV)^T,Z_i^{pqT}$ and parameter-dependent coefficients. This is hardness for a parametrized zero-test family. The independent [homogeneous scalar result](TWO_HOMOGENEOUS_OUTPUTS_AND_ONE_FROBENIUS.md) concerns surjectivity of a fixed polynomial on all scalar targets.
