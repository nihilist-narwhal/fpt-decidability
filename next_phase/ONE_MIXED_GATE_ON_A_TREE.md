# A single multiplication of independent inputs on a Frobenius tree

Let $O=\mathbb F_p[[t]]$. Start with a finite system on integral wires $w_1,\ldots,w_n$ consisting of affine rows with integral parameter coefficients and product rows $w_iw_j=w_k$. Require every row modulo the same nonzero $s\in tO$. Repeated uses of any wire are allowed. Polynomial congruences have this presentation by introducing wires for intermediate results. The same presentation and construction work for exact equations.

**Theorem.** There is an effectively constructed expression tree on independent integral leaves, using parameter-affine operations, the unary Frobenius $Z\mapsto Z^p$, and just one product. Its two product inputs belong to $1+tO$. A single root congruence modulo $s^Q$ has a witness precisely when the source system has one modulo $s$, where the standard $p$-power $Q$ depends only on the source syntax. Exact feasibility corresponds to exact zero at the root. Both directions also hold over valued fields of characteristic $p$ with a $\mathbb Z$-group and least positive value $v(t)=1$.

## The two axes and their product

For $n\ge1$, take independent input lists $X_i,Y_j$, $1\le i,j\le n$. Set $a_i=i$, $b_j=(n+1)j$. The data labels $a_i,b_j,a_i+b_j$ are distinct, nonzero integers below $(n+1)^2$, by their quotients and remainders modulo $n+1$. Assign each data label $d$ an independent integral variable $B_d$. Make an affine list $E_u(B)$ as follows.

* Use $B_{a_i}-B_{b_i}$ for every wire.
* In every original affine row replace $w_i$ by $B_{a_i}$.
* For every product row use $B_{a_i+b_j}-B_{a_k}$.

Assign the rows distinct fresh labels $k_u\ge(n+1)^2$. Choose $Q=p^h$ greater than every label, with $h\ge1$. Form

$$
 L=1+\sum_i t^{a_i}X_i^Q,\qquad R=1+\sum_j t^{b_j}Y_j^Q,
 \qquad U=1+\sum_d t^d B_d^Q+\sum_u t^{k_u}E_u(B)^Q.
$$

The branch for $U$ is built **after collecting terms** by Frobenius, as $u_0+\sum_d u_d B_d^Q$ with explicit integral visible coefficients. There is exactly one occurrence of each used hidden leaf in the tree computing $LR-U$. All data labels occur, including those for unused ordered pairs. Slot zero contributes precisely the same constant $1$ from $LR$ and $U$.

Expand $LR-U$. The data-slot errors are $X_i-B_{a_i}$, $Y_j-B_{b_j}$, and $X_iY_j-B_{a_i+b_j}$, each raised to $Q$ with its displayed $t$-weight. The fresh slots carry $-E_u(B)^Q$. Different nonzero summands have distinct value classes modulo $QvK$. For each label $0\le d<Q$, $d+Qv(e)\ge Qv(s)$ holds exactly when $v(e)\ge v(s)$, with zero admitted. The root congruence therefore imposes every slot equation modulo $s$. Reading the original wires from the first axis recovers the source witness, since multiplication respects congruence on $O$. Conversely, copy a source witness onto both axes and take each $B_d$ equal to the actual indicated wire or product. The exact version follows by the same distinct-class argument. Empty wire lists involve only constant tests and can alternatively be padded with one unused wire.

## What this gives for several quadratic lower bounds

At $p=2$ replace each input power by $h$ unary squarings. Introduce an integral variable for each intermediate scalar and impose its gate equation modulo **the same** $s^Q$. Evaluating from the leaves proves equivalence with the root test, because every gate preserves integral congruences. The flattened system consists of affine rows, rows $Z-W^2=0$, and a single row $Z-VW=0$, all with that precision. Its bipartite incidence graph on rows and hidden scalar variables is a tree after pruning unused operations. Constants, the uniformizer, and other visible parameters are coefficients. Binary affine gates keep each row incident to at most three variables, and each hidden variable is incident to at most two rows. The affine quadratic parts have zero polar form except at the single product, whose polar form has rank two. These statements concern the given affine chart. Homogenizing each row introduces terms involving the homogenizing coordinate.

In every characteristic the zero-product tree has an additive output up to translation. Parameter-preserving existential omission on integral boxes for that case is already available by [Cartier adjoint duality](../notes/fpt_fusion_cartier_adjoint_duality_wave66.md). With one product, an effective existential omission formula preserving all parameters for the displayed trees yields one for arbitrary integral circuit systems. The [finite-precision and proper-replacement argument](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md) then gives a decision procedure for the full named Laurent field assuming the stated resolution input. For the [closed two-block problem](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md) the same circuit substitution applies directly. The number of squarings and the number of independent quadratic rows vary with the source. For odd $p$ the tree theorem uses unary gates of degree $p$.

The [one-product reduction with additive side equations](ONE_PRODUCT_UNIVERSALITY.md) permits shared wires amongst those equations. Here the unit terms record both inputs in the product itself, and the independent output branch enforces all compatibility equations in fresh slots. This yields acyclicity together with a single mixed row. The [single-power tree](READ_ONCE_ARITHMETIC_AND_A_TAME_POWER.md) uses the different operation $Y\mapsto Y^{p+1}$ and can replace its Frobenius gates with varying tame covers.

## At Frobenius height one the two-factor problem has an omission certificate

There is a positive result for any number of independent leaves in characteristic two. Allow at most one squaring on each root-to-leaf path and one multiplication in the whole tree. The remaining operations are parameter-affine. For a prescribed target and a nonzero tolerance, existence and omission both have effective existential formulas with all parameters free. The same holds for exact equality on integral leaves. We first prove the two-dimensional linear algebra statement that explains the height restriction.

Let $H=\mathbb F_p((\pi))$, $R=\mathbb F_p[[\pi]]$, in **any** characteristic $p$. Let $M(x)$ be a $2\times2$ matrix whose entries are affine forms in an arbitrarily long tuple of integral witnesses $x$. Give two independent affine lattices in $H^2$ by $d_0+\sum_j d_j R$ and $e_0+\sum_k e_k R$. Consider the incidence
$$
 M(x)(d_0+\textstyle\sum_j d_j y_j)-
              (e_0+\textstyle\sum_k e_k z_k)\ \in\ \Lambda,
 \qquad y_j,z_k\in R .
$$
Here $\Lambda$ is a fixed, parameter-defined, finitely generated $R$-submodule of $H^2$. The coefficients of the lattices and the matrix may all be visible parameters. This incidence admits effective existential omission. On $x$ alone one may additionally impose the affine valuation cells and positive Boolean combinations of polynomial upper bounds allowed in the [one-quadratic theorem](ONE_QUADRATIC_AND_SEVERAL_FAVORABLE_GUARDS.md).

For fixed $x$ make a two-row matrix $C$ with columns $M(x)d_j$, $-e_k$, and generators of $\Lambda$. Append $h=e_0-M(x)d_0$ to give $C^+$. Feasibility in the right-hand variables is exactly $C R^m=C^+ R^{m+1}$. In rank two this is equivalent to equality of the minimum valuations of the two-column minors. Indeed a full-rank lattice has determinant ideal generated by its two-column minors. For nested full-rank lattices equality of their determinant ideals implies equality by diagonalizing the inclusion over the discrete valuation ring. Fractional columns can be cleared by a common scalar for this argument.

Thus take a finite integer scale $\delta$, impose a lower bound $\delta$ on every two-column minor of $C^+$, and impose the disjunction that some minor of $C$ has value at most $\delta$. All such minors have the form
$$
              c\det M(x)+\ell(x),\qquad c\in H,\quad\ell\text{ affine}.
$$
In fact two columns $M(x)d,M(x)d'$ give $\det M(x)\det(d,d')$. One moving and one constant column give an affine expression. With the appended column, expand by linearity in $e_0-M(x)d_0$. This is where the independence of the right-hand and output lattices and the target's specific affine dependence are used.

Retain the lower rows with $c=0$ as affine conditions. For the others divide by their visible $c$, so the numerators are $D+\ell_i$, $D=\det M(x)$, with lower bounds $\gamma_i=\delta-v(c_i)$. Choose an index $i_*$ of maximal $\gamma_i$, by a finite disjunction in parameter values. Requiring all these lower bounds is equivalent to requiring just $v(D+\ell_{i_*})\ge\gamma_{i_*}$ and $v(\ell_i-\ell_{i_*})\ge\gamma_i$ for the other indices, by the ultrametric inequality in both directions. If no such row occurs there are only affine lower bounds. The disjunction of upper bounds on minors is already favorable. The one-quadratic theorem applies with the scale $\delta$ still quantified as part of the feasibility condition. It gives an existential formula for its complement, with all coefficients retained.

Here are the lower ranks, relevant in particular to $\Lambda=0$. In rank one impose that every two-column minor of $C^+$ vanishes. The same subtraction of common quadratic parts gives at most one exact quadratic equation and affine equalities. Require that the entries of $C$ and $C^+$ have the same **finite** minimum valuation, again by one scale and upper and lower tests. This proves lattice equality since the columns of $C^+$ lie in the same line as the columns of $C$, and on a fixed line an $R$-lattice is determined by the minimum coordinate valuation among its elements. Rank zero requires every entry of $C^+$ to vanish. These rank cases and the rank-two case form a finite union, and their existential omissions combine by conjunction. In particular they handle exact equality even in the presence of additional allowed guards on $x$.

Now take $K=\mathbb F_2((t))$, $O=\mathbb F_2[[t]]$, $H=K^2$, $R=O^2$ (the respective sets of squares). Then $H=\mathbb F_2((t^2))$, $O=R\oplus tR$. Push any squaring through affine operations and through the product using Frobenius. The leaf heights still do not exceed one. By independence the resulting two factors and the affine output branch take values in three independent affine $R$-lattices in $K$. A squared leaf ranges over $R$; an unsquared leaf ranges over $R+tR$, requiring two generators. Collect all visible coefficients and constants, including a prescribed root target. A visible multiplier on the product can be absorbed into the first lattice, including when it vanishes. Write its first factor as $a=a_0+\sum c_i x_i$ with $x_i\in R$. Multiplication by $a=A+tB$ on $K$ in the $H$-basis $1,t$ has matrix
$$
 M(x)=\begin{pmatrix}A&t^2 B\\ B&A\end{pmatrix},
 \qquad \det M=A^2+t^2B^2=a^2\in H.
$$
Here $A,B$ are affine in $x$ over $H$. The second factor and output branch supply the two remaining lattices in the incidence. For an error tolerance $sO$ use the slack generators $s,st$ in these coordinates. They have full rank for $s\ne0$.

Parameter descent is effective in the named field language. For any parameter $c\in K$ its unique expansion $c=u^2+t v^2$ supplies both $H$-coordinates. The map $H\to K$, $u^2\mapsto u$, is an isomorphism of valued fields with named uniformizers $t^2\mapsto t$ and valuations normalized separately. Transport the omission formula over $H$ along this isomorphism, and existentially name the unique coordinate roots of the original visible parameters. Uniqueness makes this step valid for omission as well as existence. For exact equality on unrestricted integral leaves there is also a short compactness check. Their product is compact, so the continuous root image omits a target exactly when it misses a ball around that target. Existentially quantify a nonzero tolerance of positive value and use the finite-precision omission formula. The direct lower-rank argument above avoids a closedness assumption on additional left-input guards.

The positive statement bounds total Frobenius height along each path. The reduction in the first section uses heights increasing with the number of wires. It does not determine the status of a fixed height greater than one.

## A two-dimensional factor at any Frobenius height

For $Q=p^h$, use $H=K^Q$, $R=O^Q$ in $K=\mathbb F_p((t))$. Let $A=a_0+\sum_i c_iR$, $B=d_0+\sum_j d_jR$, and $C=e_0+\sum_k e_kR$ be three independent affine lattices in $K$. If the **linear** $H$-span of $a_0,c_1,\ldots,c_n$ has dimension at most two, then $AB\cap C=\varnothing$ admits effective existential certification, with all coefficients free. The same holds with the hypothesis on $B$ by symmetry. A tolerance $sO$ is incorporated in the output lattice with generators $s,st,\ldots,st^{Q-1}$. No dimension restriction is placed on this enlarged lattice. Translated affine lines are covered since their generator and offset span at most two dimensions. The dimension test and a spanning basis use ordinary field linear algebra on the unique $Q$ coordinates. Compare the [two-dimensional input theorem for a power](PROJECTIVE_RANK_TWO_FOR_TAME_POWERS.md).

Here is the proof. Use the $H$-basis $1,t,\ldots,t^{Q-1}$ of $K$. The candidate $a=0$ is a linear membership test. At nonzero $a$, cover a two-dimensional linear span with the two charts
$$
           a=\lambda(e_1+u e_2),\qquad a=\lambda(e_2+u e_1),
           \qquad \lambda\in H^\times,\quad u\in R.
$$
Choosing a coordinate with the lesser valuation suffices. A one-dimensional span has the single chart $a=\lambda e_1$; a zero-dimensional span needs only the zero candidate. On the first chart let $M_u$ be multiplication by $e_1+u e_2$, an affine matrix in $u$; the second chart has the analogous matrix. The condition $a\in A$ consists of affine valuation and equality tests in $\lambda$ with coefficients polynomial in $u$. For example, in the lattice test append $\lambda(e_1+ue_2)-a_0$ to the constant matrix of generators of $A$.

For the remaining condition compare the lattice of the columns $\lambda M_u d_j,-e_k$ with its extension by $h=e_0-\lambda M_u d_0$. In rank $r>0$ impose that every augmented $(r+1)$-minor is zero, and the augmented and unaugmented $r$-minors have the same finite minimum valuation. At full rank the first condition is empty. This works in arbitrary ambient dimension: when the column spans agree over $H$, their top exterior-power lattices lie on the same line, and the minimum valuation of the Plücker coordinates detects their index by diagonalization. The finite minimum for the unaugmented matrix together with the vanishing conditions ensures the spans and ranks agree. Rank zero merely tests every augmented entry for zero. This also justifies the preceding test for $a\in A$ without choosing a lattice basis.

Every unaugmented minor equals $\lambda^j P(u)$ for a known nonnegative integer $j$ and univariate polynomial $P$. An augmented minor containing $h$ has the form $\lambda^j(P(u)+\lambda T(u))$, by expanding the target column. Introduce the scale $\eta=v(\lambda)$. After splitting vanishing coefficients and denominators, all field tests involving $\lambda$ measure affine functions of $\lambda$ with coefficients rational in $u$. Include zero as a center to check the prescribed $\eta$. The [affine elimination rule](PROJECTED_LINEAR_VALUATION_COMPARISONS.md) removes $\lambda$ pointwise in $u$. Specifically, divide by the nonzero slopes and test equality to a center first. Otherwise choose a nearest center and an integer distance. Existence at this distance depends only on whether the finitely many centers inside its closed ball occupy all $p$ residue subballs, a test of pairwise distances of centers. Those distances are valuations of rational functions of $u$. Presburger elimination removes the distance and all auxiliary integer scales. Clearing denominators on their nonzero branches leaves one univariate polynomial-valuation test in $u\in R$. The [univariate center certificate](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#uniform-omission-on-the-hensel-range) certifies omission on this chart. Conjoin failures on all charts, including zero. The $Q$-coordinate roots are unique and existentially defined as in the height-one proof, with uniformizer $t^Q$ on $H$.

## Zero-containing factors can still encode the unrestricted problem

In the first reduction replace the leading $1$ of the two factors by $X_0^Q$ and $Y_0^Q$, respectively, with new independent integral leaves. Keep the output branch unchanged. The two factors are now $R$-submodules containing zero, where $R=O^Q$. Slot zero forces $X_0Y_0\equiv1\pmod s$. The first axis records $X_iY_0$, the second $X_0Y_j$. Their pairwise product agrees with $X_iY_j$ modulo $s$, so the same affine compatibility rows on the data slots recover all source constraints. Conversely take $X_0=Y_0=1$. Exact equations obey the identical argument. The two factors need not always take principal-unit values in this presentation; on any successful tuple both are units.

Even the target can be the fixed scalar $1$ outside a homogeneous output submodule. Write the collected output as $u_0+U'(B)$, where $U'$ has zero constant and $u_0$ is a visible unit since all fresh labels are positive. Multiply the first input lattice and the coefficients of $U'$ by $u_0^{-1}$. The test is now $L'R-U''\equiv1\pmod {s^Q}$ with all three arms homogeneous. The unit inverse is uniquely definable and multiplication by it preserves the tolerance. Thus zero membership in both input lattices gives a different outcome from low dimension of their spans.
