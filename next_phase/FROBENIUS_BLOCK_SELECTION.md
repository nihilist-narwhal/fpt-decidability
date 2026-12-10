# Selecting coordinate blocks in simultaneous additive diagrams

Let $K\subset E$ be the project's fine-immediate pair of characteristic $p$. Use the fine valuation $v$, the common $\mathbb Z$-group with least positive element $v(t)=1$, and the common residue field. Assume $K$ is henselian and defectless and $t$ is a $p$-basis of both fields. Write $\wp(w)=w^p-w$. An affine additive expression means a constant plus a sum of univariate polynomials $\sum_h a_{ih}X_i^{p^h}$ with coefficients in $K$. We allow arbitrary finite systems, so AS equations on several possibly correlated representatives are included.

A height bound compresses an entire diagram of additive tests without freezing any upper coordinate. An initial-term criterion proves actual point reflection for additive rows of unbounded height. A matrix calculation over a perfect coefficient subfield solves exact additive systems and arbitrary polynomial nonvanishing conditions without a height bound.

## Encode the guards before discarding coordinates

Given one upper realization, record zero expressions as exact equations. For each nonzero additive expression $F$ whose value is tested, choose $a_F\in K^\times$ with $v(F-a_F)>v(a_F)$ by immediacy. Impose $v((F-a_F)/(t a_F))\ge0$, which preserves even its leading term. The unit step here is legitimate in a possibly nonstandard $\mathbb Z$-group. Thus simultaneous value comparisons, equality or inequality with zero, and values of products or quotients of such expressions on their domains are preserved. For Boolean combinations take the truth pattern at the given witness. Fixed integral constants do not force $E/K$ to be dense at arbitrary precision.

Each ball condition is itself an additive equation with one auxiliary variable:
$$
                v(z)\ge0\quad\Longleftrightarrow\quad
                        \exists w\quad \wp(w)=t z^p.
$$
Indeed an integral $z$ gives a positive right side, hence a simple root near zero by Hensel. If $v(z)<0$ the right side has negative value $1+p v(z)$ outside $p vK$; a negative AS value always belongs to $p vK$. The same argument works in the upper field, assumed henselian as in the project. AS image membership can be included by retaining its representative variable before these operations.

For $m\ge1$ resulting equations $f_j=0$ choose $Q=p^b\ge m$. Replace them by
$$
                 \sum_{j=0}^{m-1}t^j f_j^Q=0.                      \tag{1}
$$
The summands have different finite value classes modulo $QvK$ and modulo $QvE$, so this is exactly their conjunction. For one equation take $Q=1$. Split off the constant to obtain a single row $P(\mathbf X)=c$. If the original expressions have Frobenius height at most $h$, the new row has height at most $H=h+1+b$ (or use its actual maximum degree). The chosen $a_F$ are certificates relative to this witness. The reduction is not an algorithm for discovering its values from the original formula alone.

## Strict degree descent and the arity bound

Remove zero columns from the row. Write $P=\sum P_i(X_i)$ with nonzero additive columns, top terms $a_i X_i^{q_i}$ and $q_i=p^{h_i}$. Test whether the subspaces $a_i K^{q_i}$ form a direct sum inside $K$, over $K^{p^H}$. This is finite linear algebra in the basis $1,t,\ldots,t^{p^H-1}$; for $K^{q_i}$ one uses $1,t^{q_i},\ldots,t^{p^H-q_i}$ over $K^{p^H}$. The test and coordinate changes are effective relative to arithmetic and the finite $p$-basis decomposition in the coefficient field.

For a dependence choose $u_i\in K$, not all zero, with $\sum a_i u_i^{q_i}=0$. Choose a participating $j$ of largest height. Keep $X_j$ and, for each other participating $i$, substitute
$$
 X_i=X_i'+\frac{u_i}{u_j^{q_j/q_i}}\,X_j^{q_j/q_i}.
$$
This is a polynomial automorphism with explicit inverse. Its new $j$th column has zero coefficient at $X_j^{q_j}$ by the chosen dependence divided by $u_j^{q_j}$. All other columns are unchanged and no larger power was introduced. Therefore $\sum_{P_i\ne0}(1+h_i)$ decreases strictly, including when a column vanishes. Repeat until the top subspaces form a direct sum. Comparing dimensions over $K^{p^H}$ gives
$$
                 \sum_{\mathrm{active}\ i}p^{-h_i}\le1,
                 \qquad \#\{\mathrm{active}\ i\}\le p^H.            \tag{2}
$$
Thus for bounded expression heights and bounded number of tests, the residual arity is bounded independently of the number of hidden input scalars. The [exact sample checks](scripts/frobenius_block_checks.py) verify a mixed-height shear and the breakpoint inequalities below in four characteristics. In fact the rank calculation can stop much earlier. For example, at $p=2$ a single row of height one has at most two active columns, even if the given row involves thousands of variables. The bound is sharp for the *linear-independence stopping rule*: $\sum_{j<p^H}t^j X_j^{p^H}$ reaches equality. The latter row is easy to solve by its $p$-basis components; it shows that (2) measures this procedure rather than minimal dimension.

After solving the terminal row in $K$, set every discarded new coordinate to zero and undo the shears, unpack (1), then forget the auxiliary AS roots. All original recorded guards hold together. This reason for dropping free coordinates uses the encoding of the whole diagram. If the terminal row has at most two variables, the lower project's curve transfer input suffices for bare point existence on that row (the constant and one-variable cases are immediate). In larger arity (2) alone does not prove reflection. An unrelated polynomial equation or a valuation of a sum of products is not, in general, an additive guard.

## Arbitrary arity with separated Frobenius blocks in the guards

There is a direct fully guarded exit without (A2) or the curve input. Suppose that in some invertible polynomial coordinate chart over $K$, each expression whose zero status or value is tested can be written
$$
                    F=\sum_j a_j\,L_j(\mathbf X)^{q_j}
$$
with $L_j$ affine linear over $K$, $q_j$ powers of $p$ (including one), and the cosets $v(a_j)+q_j vK$ pairwise disjoint within this expression. Different test expressions can have different decompositions, and their forms can share all the variables. Preserving the leading terms of all the $L_j$ preserves those of every $F$: unless all summands vanish, the unique minimum determines the result. In particular every expression consisting of a constant and terms of one common positive Frobenius degree has such a decomposition. Expand the constant and coefficients in $1,t,\ldots,t^{q-1}$ over $K^q$, then collect to give $\sum_{j<q}t^j L_j^q$. Distinct expressions may have different $q$.

For completeness, the following affine elimination preserves *leading terms*, including exact zeros, in an arbitrary immediate extension. This strengthens the value-only use of rational centers for these forms and does not require infinite residue. Given a finite list of affine forms in an upper tuple $(\mathbf z,x)$, write every form that depends on the last variable as $c_i(x-s_i(\mathbf z))$, where $c_i\in K^\times$ and every $s_i$ is affine over $K$. To the list of forms independent of $x$ add all $s_i-s_j$ and use induction to specialize $\mathbf z$ with the same leading terms for this shorter-arity list. If no form depends on $x$, choose any lower $x'$. Otherwise choose $j$ maximizing $\delta=v(x-s_j)$ at the original tuple, allowing infinity. Pick a lower $e$ having the same leading term as $x-s_j$, taking $e=0$ when it vanishes. Set $x'=s_j(\mathbf z')+e$. For each $i$,
$$
 v(x-s_i)=\min\{\delta,v(s_j-s_i)\} .
$$
At a tie a strictly greater value would contradict maximality of $\delta$; infinite values mean exact equality. Both summands defining $x'-s_i(\mathbf z')$ agree with their original counterparts to value strictly greater than this minimum, or agree exactly. This gives the claimed simultaneous leading-term preservation. Induction ends at constants. One may include all nonzero factors of products and quotients whose values are tested. Checking this hypothesis *after* a polynomial coordinate change matters: a general mixed-degree additive expression can exhibit cancellation between Frobenius degrees. The formula does not assume the upper tuple lies within a preassigned fine radius of any lower tuple.

## A high-degree exit by separated leading values

Here is a sufficient test for the terminal row, or for any row presented in this form. It extends the [height-one extremality argument](HEIGHT_ONE_ADDITIVE_SURFACES.md). Assume lower fine extremality (A2). Write
$$
 P_i(X)=a_i X^{q_i}+\sum_{0\le k<h_i}b_{ik}X^{p^k},\qquad \alpha_i=v(a_i).
$$
A purely linear column immediately makes $P$ surjective. Otherwise suppose the classes $\alpha_i+q_i vK$ are pairwise disjoint. The same holds in the common upper group. This is stronger than the direct-sum test and is separately checkable. When all lower terms vanish, point reflection holds by $p^H$-basis components: the lower coefficient spaces and $c$ have coordinates over $K^{p^H}$, and consistency of that linear system persists and reflects under scalar extension to $E^{p^H}$. The upper solutions for components lie in $E^{q_i}$ and have expansions in the indicated basis by the shared $p$-basis. A lower component solution gives a genuine lower $q_i$th power in each block.

Otherwise form the output value
$$
       \tau=\min_{b_{ik}\ne0}
          \frac{q_i v(b_{ik})-p^k\alpha_i}{q_i-p^k}
$$
in the divisible hull. **If some minimizing entry is linear ($k=0$), every $c\in K\cap P(E^n)$ lies in $P(K^n)$.** Higher terms can share that minimum. This works in arbitrary additive height and arity.

For $c\ne0$ choose an upper solution and a common lower-value bound for a closed coordinate box containing zero and that solution. Choose it also below $v(c)-v(b_{j0})$ for a minimizing linear column $j$. Scaling by a lower element of the box bound, (A2) gives a lower tuple $A$ maximizing $\gamma=v(c-P(A))$ on the box. Suppose it is finite; $\gamma\ge v(c)$. If $\gamma>\tau$, add $(c-P(A))/b_{j0}$ to the $j$th coordinate. Its linear term matches the error. At $\gamma=\tau$ all terms of nonlinear degree in this column would have value at least $\tau$ at an input of value $\tau-v(b_{j0})=(\tau-\alpha_j)/q_j$. At $\gamma>\tau$ every such term has value strictly greater than $\gamma$ by its larger slope. The correction is inside the box and improves the maximum, a contradiction.

For $\gamma\le\tau$ let $\delta$ be the upper solution minus $A$, and put $m_0=\min_i(\alpha_i+q_i v(\delta_i))$. The minimum of the principal terms is unique by the disjoint classes. If $m_0<\tau$, every lower-degree term lies strictly above $m_0$, by substituting $v(\delta_i)\ge(m_0-\alpha_i)/q_i$ in the definition of $\tau$. Hence $\gamma=m_0$. If $m_0\ge\tau$, every term has value at least $\tau$. Thus in either case every individual term at $\delta$ has value at least $\gamma$. Choose one lower coordinate with the same leading term as each nonzero $\delta_i$, using zero if it vanishes. Add the resulting vector to $A$. It stays in the box. Each individual term then agrees with the corresponding correction term at $\delta$ to value strictly greater than $\gamma$, by additivity and the strict leading-term approximation. This again contradicts the attained maximum. The case $c=0$ has the zero solution.

For a full-size family at height $H$ this criterion handles
$$
     \sum_{i=0}^{p^H-1} t^i X_i^{p^H}+X_0+
       \sum_{i,\ 0<k<H}t^{p^H}X_i^{p^k} .
$$
The principal classes exhaust the group modulo $p^H$, the linear term has breakpoint zero, and all the other breakpoints are positive. In contrast, $X^{p^2}+t^{-1}X^p+X$ has its first breakpoint at the nonlinear term. The stated test is silent for this example, although one-variable algebraic closure already handles its image reflection. For an encoded diagram the test must be applied to its *actual* final row. For example the packing can remove all literal linear terms, so a separate exit is needed.

## Exact systems over a perfect coefficient block

There is a stronger exit when there are no valuation conditions and the positive-degree coefficients of every original equation belong to a common perfect subfield $k\subset K$. The affine constants may be any elements of $K$. Represent the additive matrix by the ring $k[F]$ with $F a=a^pF$ and multiplication given by composition. Both left and right Euclidean divisions by a nonzero polynomial are possible: cancellation of the leading coefficient uses either a Frobenius power or its inverse in $k$.

Choose a nonzero matrix entry as pivot and swap it into the corner. Clear its column by left division and row shears, and its row by right division and column shears. Any nonzero remainder has strictly smaller degree; put that remainder in the pivot position and repeat. If every division is exact, completing the clearing leaves a diagonal block of size one and a smaller matrix. Clearing the row after its column has been cleared preserves all the zeros in that column. The procedure terminates and gives a diagonal matrix without requiring divisibility among the diagonal entries. The elementary row operations act also on the right-side constants (by evaluation of their additive polynomials); the column operations invert by polynomial substitutions over $k$. Consequently solvability becomes consistency of constant zero rows and independent equations $D_i(z_i)=c_i'$ plus free coordinates.

Each constrained upper $z_i$ is algebraic over $K$, hence belongs to $K$ since a henselian defectless lower field has no proper finite immediate extension inside $E$. Arbitrary polynomial **nonvanishing** guards on the original tuple may be retained: substitute the inverse column change, specialize the constrained coordinates to their actual lower values, then the product of the finitely many remaining guards is a nonzero polynomial in the free coordinates. It is nonzero at a lower tuple since $K$ is infinite. This branch handles all additive heights and numbers of equations, including coupled AS representatives and polynomial open conditions. With valuations or arbitrary polynomial equalities imposed on the free coordinates, nonvanishing by Zariski density is no longer the relevant conclusion. In particular the uniformizer $t$ introduced by the ball encoding is not in any perfect subfield of $K$; the diagonalization cannot simply be asserted for the packed guards.
