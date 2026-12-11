# The number of independent coordinates in a packed multiplier

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$ and a power $q=p^e$. Write $\lambda_h(a)$ for the unique coordinates in $a=\sum_{h<q}t^h\lambda_h(a)^q$. The earlier circuit encoding uses one product and can choose its Frobenius height large enough for the number of gates. The number of independent coefficients in **one factor** gives a different bound. For a single independent coefficient it yields an effective omission formula at every height. For $r$ independent coefficients the reduction can return an arbitrary polynomial problem in $r$ ordinary variables, even when all the internal linear pivots are units. [Earlier packing and all-depth precision](ONE_PRODUCT_UNIVERSALITY.md)

## Elimination for an affine family over $O^q$

Take $x=(x_1,\ldots,x_n)\in O^n$ and give the multiplier by the exact expression
\[
                  U=u_0+\sum_{j=1}^n a_j x_j^q .
\]
Allow any fixed finite number of tested expressions of the form
\[
                  b(U)+\sum_{j=1}^n c_j(U)x_j^q ,
\]
where $b,c_j$ are rational functions of $U$ and the free parameters on specified domains. Use zero tests and Boolean combinations of Presburger tests on valuations, with zero values handled separately. In particular this covers an affine $O^q$-module of triples $(U,V,W)$, presented by translates and generating columns in $K^3$, tested for $UV=W$ or a valuation tolerance on $UV-W$. Further affine conditions in the $q$th powers may be tested at the same time. Degrees of the coefficient functions, the number of rows and columns and $q$ can vary with the input.

Let $r$ be the $K^q$-linear rank of $\{a_1,\ldots,a_n\}\subset K$. The existential question reduces effectively to a test in **$r$ ordinary integral variables**, whose matrix consists of valuation and zero tests on rational functions and Presburger conditions. In particular when $r\le1$ both the original predicate and its complement have effective existential formulas with all parameters free. For a product one may use the smaller of the ranks of its two factors if the other conditions admit the indicated presentation in that orientation.

Form the $q\times n$ matrix $\Gamma_{hj}=\lambda_h(a_j)$. Its rank over $K$ is $r$, since raising a linear relation to the $q$th power identifies its coefficient field with $K^q$. The coordinates of $U-u_0$ are $\Gamma x$. Clear a common nonzero denominator if needed. Smith reduction over $O$ gives an invertible integral column change $x=S y$ such that the last $n-r$ columns of $\Gamma S$ are zero. The first $r$ columns are independent. Thus
\[
                  U=u_0+\sum_{j=1}^{r}d_j y_j^q
\]
with $K^q$-independent $d_j$. This change maps the whole integral box bijectively to itself. It can be found by a fixed finite number of valuation-guarded pivot steps for the given matrix size: choose an entry of least finite order, clear its row and column by integral quotients, and recurse. This only needs a diagonal matrix with zero residual columns. The rank branches, digit coordinates and all required rational operations can be expressed in the named language.

Write $Y=(y_1,\ldots,y_r)$. Substituting the column change keeps every tested row affine in $y_{r+1}^q,\ldots,y_n^q$ with coefficients in $K(Y_1^q,\ldots,Y_r^q)$. Each such coefficient has an effective expression $\sum_{h<q}t^h C_h(Y)^q$ with $C_h$ rational. For polynomials expand the field coefficients in the $q$-basis. For a quotient multiply its numerator by the denominator to the power $q-1$ and take the original denominator as the denominator of every resulting coordinate. Consequently each tested row is a sum $\sum_h t^h L_h^q$ with $L_h$ affine **in the same remaining variables** $y_{r+1},\ldots,y_n$ and rational in $Y$. A nonzero row has valuation $\min_h(h+qv(L_h))$ since its finite slot values are distinct modulo $q$. Its vanishing is equivalent to all slots vanishing. After these substitutions ordinary valued linear elimination removes all the remaining affine variables, with $Y$ still free. In rank one the univariate center and residue-ball test also certifies omission of $Y$; in rank zero there is no such variable left. [Linear elimination](PROJECTED_LINEAR_VALUATION_COMPARISONS.md) · [All-prime univariate omission proof](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md)

This hypothesis concerns an exact affine $O^q$ parametrization of the multiplier. An arbitrary set cut out by mixed-height additive polynomials need not be an $O^q$-module. Similarly, allowing an independent error in $U$ can enlarge its rank unless the other tests are insensitive to the error. The theorem directly allows congruences on its tested rows while retaining the stated exact presentation of $U$.

## What the reduction can return at rank $r$

Let $F_1,\ldots,F_m$ be arbitrary prescribed integral polynomials in $r$ integral unknowns $X_1,\ldots,X_r$, with integral coefficient parameters. Expand each into monomials. Each monomial can be evaluated by repeatedly multiplying an already known wire by **one original variable**. All remaining instructions are affine and define fresh output wires. Impose each final equality $F_\ell=0$ as the last multiplication instruction $1\cdot F_\ell=0$, where $F_\ell$ on the left denotes its output wire. This keeps the affine subsystem consistent for any assignment to the original variables before the multiplication test. Add redundant gates $X_j\cdot1=X_j$ so each original variable occurs as a left operand.

Number the resulting $g$ multiplication gates by $i=0,\ldots,g-1$, with left operands $l_i\in\{1,X_1,\ldots,X_r\}$, right operands $v_i$, and result $c_{ii}$. The result may be a specified constant or a preexisting wire in the final or redundant gates. Off-diagonal $c_{ij}$ are fresh free variables. Choose $q\ge g^2$ a power of $p$. Set
\[
 U=\sum_i t^i l_i^q,\qquad
 V=\sum_j t^{gj}v_j^q,\qquad
 W=\sum_{i,j}t^{i+gj}c_{ij}^q .
\]
Require $UV=W$, together with the affine instructions raised to the $q$th power. These constitute one product row and one pure-$q$ row per affine instruction. The nonconstant coefficient of $X_j^q$ in $U$ is $d_j=\sum_{i:l_i=X_j}t^i$. These $r$ coefficients have disjoint, nonempty sets of slots with indices below $q$, so they are $K^q$-independent. Constant left operands only translate $U$. The displayed presentation has multiplier rank exactly $r$, and every original tuple is possible in the affine instruction subsystem.

Retain the original $X_j$ as the independent variables. Unpacking the product row gives
\[
          l_i v_j=c_{ij}\qquad(0\le i,j<g)
\]
because the slots $i+gj$ are distinct and below $q$. At fixed $X$ each diagonal evaluation gate is linear in the previously computed right wire and its own fresh output, with output coefficient $1$ up to sign. Affine instructions likewise have coefficient $1$ on their fresh output. In evaluation order these rows form a lower unitriangular block. All off-diagonal outputs can then be read from their individual equations, again with unit pivots. The redundant gates contribute identities. The final consistency conditions after eliminating this block are exactly $F_\ell(X)=0$. In particular elimination of an everywhere invertible evaluation block can return an arbitrary prescribed polynomial on the remaining inputs. Reapplying the same circuit packing to those polynomials can reproduce the original packed problem. This is a limit on this particular reduction, not an obstruction to all other invariants or algorithms.

The example works at finite precision as well. For $0\ne a\in tO$, use $UV-W\in a^qO$ and the $q$th powers of the affine instructions in $a^qO$. The distinct-slot expansion gives $l_i v_j-c_{ij}\in aO$ for every pair, since $0\le i+gj<q$ and valuations are integral. Conversely these individual congruences give the packed congruence. Integral deterministic evaluation with its unit pivots now determines the output wires modulo $a$, leaving exactly $F_\ell(X)\in aO$. Here $U,V,W$ still stand for their actual packed terms. The proof asserts no recovery of all wires at the same input and output precision without this scaling.
