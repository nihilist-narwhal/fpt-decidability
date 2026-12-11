# Independent input wires, a single power, and the full omission problem

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and name $t$. An input is used once if its field variable labels only one leaf of the expression tree. The same visible coefficient or precision parameter can occur in many places. A unary gate counts as one operation on its input. Read-once concerns this circuit presentation, including its specified unary operations.

There are two results. First, for independent integral witnesses we can propagate exact sets of attainable values through addition, subtraction, multiplication and the unary gates described below. Second, allowing a specific **one-parameter family of everywhere tamely ramified polynomials** as the unary operation already gives the full two-block difficulty under resolution. In the reduction the only additional nonlinear operation needed is the single fixed power $Y\mapsto Y^{p+1}$, even on principal units. There are no products of two different hidden wires in that presentation.

## Exact sets of possible values on a tree

Describe a set of values $u$ by finite Boolean combinations of Presburger tests on $v(u-c_j)$, their zero tests and leading residues, allowing finite field parameter data. Equivalently use affine forms with arbitrary fixed slopes. The descriptions can employ existentially certified centers. For use higher in a tree, the certificates must work for the entire set of $u$ at once with all original parameters retained.

For independent subtrees with value sets $A$ and $B$, the attainable sums and differences have the same description. For instance $z=x+y$ becomes $A(x)\land B(z-x)$. Eliminate $x$ by the [affine valuation and leading-residue rule](EXPONENT_MATRICES_AND_ONE_WILD_MULTIPLICATION.md#express-the-remaining-equations-in-linear-coordinates). All slopes in $x$ are independent of $z$, and all new center differences are affine in $z$, so the result has the required form.

For the product $z=xy$, take $x\ne0$ and substitute $y=z/x$. Each measured difference $y-c$ is $(z-cx)/x$. Its value and leading residue come from the two affine functions $z-cx$ and $x$, with exact zeros split off. When $x=0$, test $0\in A$, $z=0$, and nonemptiness of $B$ by the same affine elimination. Parameter-dependent affine transformations and finite unions work directly, including constant images. Thus the multiplication of two genuinely moving witnesses already fits this propagation rule. Independence ensures that any two attained child values can be chosen together.

On a unary edge use the [polynomial phase theorem](TAME_PHASES_AND_UNBOUNDED_CENTERS.md). It applies to polynomials of degree less than $p$ with moving integral coefficients, and to arbitrary degree given a uniform good-phase certificate. It also applies to any fixed polynomial on $O$ whose local multiplicity at every integral rational point is prime to $p$. The centered residue phases account for the child guards; on each admitted phase Hensel supplies the entire predicted output ball. This gives the descriptions for the next operation. The integral range convention can be ensured by using integral coefficients and leaf domains, or by imposing the input restriction on the nonlinear edge. The certificate data at all nodes are chosen once per visible parameter tuple. Every valid tree of certificates gives the correct set, so existence and absence for a prescribed target both have existential formulas. This includes a final tolerance or further affine valuation tests on independent outputs by affine elimination.

## Packing the source system into a single tame power

Start from an arbitrary finite integral circuit system, at a common precision $sO$ with $0<v(s)<\infty$. Its constraints before the conversion are affine rows and product gates $xy=z$. Coefficients may depend on free input parameters. Put $\tau=s^p$. For each multiplication introduce a fresh integral wire $T$ and use
$$
     T-y^p=0,\qquad x^p T-z^p=0\pmod {\tau}.
$$
For each original affine row use its $p$th power modulo $\tau$. These tests are equivalent to the original constraints modulo $s$: taking $T=y^p$ proves one direction and $v(b^p)=pv(b)$ proves the other. The wiring also works for $x=y$, since $T$ is a distinct variable. The only required monomials in the entire tuple $X$ now have exponents $0$, $e_i$, $p e_i$ or $p e_i+e_j$. Exact equalities instead of congruences obey the same conversion by injectivity of Frobenius.

Assign the $n$ wires positive integer weights $d_i=(p+2)^i$, $0\le i<n$. The labels of monomials of degree at most $p+1$ given by sums of these weights with multiplicities are distinct for different exponent vectors by base-$p+2$ expansion. Choose $q_0=p$ for odd $p$, $q_0=4$ for $p=2$. Take $Q=q_0^h$ larger than $(p+1)\max_i d_i$ plus the number of constraint rows and one. Empty wire lists are trivial. Form
$$
 L=\sum_i t^{d_i}X_i^Q,\qquad G(L)=(1+L)^{p+1}=1+L+L^p+L^p L.
$$
In the expansion $\sum_{j<Q} t^j Y_j^Q$, the slot $j=d_i$ records $X_i$, the slot $p d_i$ records $X_i^p$, and $p d_i+d_k$ records $X_i^p X_k$. This includes $k=i$. Distinct ordered exponents do not collide, including at $p=2$. The constant slot is one. This is an exact polynomial identity. Also $L\in tO$ and the power map is a bijection of $1+tO$ with unit derivative there.

For each nonconstant data slot introduce an independent integral variable $B_j$. Include all slots that occur, even when the corresponding monomial is unused by the original constraints. Each transformed constraint becomes an ordinary affine expression $E_i(B)$ by reading its monomials from these slots. Assign each $E_i$ a fresh slot $k_i$ strictly beyond the largest used label and below $Q$. Define
$$
 U(B)=1+\sum_{j\text{ data}}t^j B_j^Q+\sum_i t^{k_i}E_i(B)^Q .
$$
By Frobenius this collects into $u_0+\sum_j u_j B_j^Q$ with explicit integral parameter coefficients. Thus in the collected circuit each $B_j$ occurs only once. All $X_i$ also occur once in $L$. No matrix inversion, definable choice of field representatives, or extra field witness is needed.

Now the **single** test
$$
                 (1+L)^{p+1}-U(B)\in \tau^Q O
$$
has a solution exactly when the original circuit has one modulo $s$. Different slots have different finite value classes modulo $Q$, and for $0\le j<Q$ the inequality $j+Qv(z)\ge Qv(\tau)$ is equivalent to $v(z)\ge v(\tau)$. Hence each $B_j$ equals its corresponding actual monomial modulo $\tau$, and each $E_i(B)$ vanishes modulo $\tau$. Conversely one can choose the actual monomials as $B_j$. The same argument with exact zero on both sides recovers exact integral circuit feasibility. This packing uses the missing slots to check the affine equations and the factor $L^pL$ to perform all of the original multiplications. It explains how a single smooth power on a one-dimensional group can retain a full circuit when both of its permitted input and output sets contain Frobenius data.

## Replacing every Frobenius gate by the same tame family

Let $m=p-1$ for odd $p$ and $m=3$ for $p=2$. Then $m<q_0<m^2$ and $p\nmid m$. For each nonzero $a$ put
$$
 H_a(X)=X^{q_0}+a(X^m+1)^m .
$$
Its finite critical points over an algebraic closure are $0$ and the roots of $X^m+1$. The local ramification index is $m$ at each, since $m<q_0$. At infinity the index is $m^2$, also prime to $p$. Thus each individual cover is separable and everywhere tame. For $a=\tau^Q$ and every $x\in O$, $H_a(x)\equiv x^{q_0}\pmod a$. Integral polynomial operations preserve this congruence. The $h$-fold iterate gives $H_a^{\circ h}(x)\equiv x^Q\pmod a$ on the entire integral domain.

In the collected expressions for $U$ and $L$, replace each input power by that iterate. Their single final test is unchanged at precision $a$. Alternatively subtract $aW$ for one fresh integral leaf and ask for exact zero. Every hidden variable still occurs once, and only additions, parameter-affine operations, the repeated unary operation $H_a$, and the one fixed tame power $Y\mapsto Y^{p+1}$ are used. All occurrences of $H_a$ use the same nonzero coefficient $a$. The iteration depth and the number of leaves vary with the source syntax. The input to the final power stays in $1+tO$.

Consequently, a **parameter-preserving effective existential omission formula** for these read-once circuits would decide the full named Laurent theory under the standing resolution hypothesis. Apply it to the construction above at an arbitrary precision to obtain omission for general integral quadratic systems. The [proper-replacement and finite-precision argument](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#every-diverging-additive-allowance-for-uniform-omission) then gives complements of arbitrary existential formulas. For closed universal–existential tests this is already the [two-block decision reduction](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md). The encoding does not assert undecidability. The simpler standalone [tame-cover obstruction](TAME_PHASES_AND_UNBOUNDED_CENTERS.md) proves the failure of bounded affine descriptions as $a$ varies. Together these results locate the issue at uniform control of how a varying one-variable map behaves on residue disks, even within read-once arithmetic.

## Even the limiting monic cover can be tame

The phenomenon survives in a polynomial family of constant degree that is monic and tame at **every** geometric parameter value, including zero. With the same $m,q_0$ choose an integer $k$ with $A=k(m^2-q_0)-1>0$. Set
$$
         F_b(X)=(X^m+b^{km})^m+b^A X^{q_0}.
$$
At $b=0$ this specializes to $X^{m^2}$. At $b\ne0$ its finite ramification indices at the critical points are $m$, and its degree at infinity is $m^2$. On an integral disk the identity
$$
        b^{-(A+kq_0)} F_b(b^k W)=W^{q_0}+b(W^m+1)^m
$$
holds for nonzero $b$. Thus the gate $H_a$ above can be implemented exactly with one $F_a$ and two affine rescalings in the visible parameter. The output of this composite gate on the integral disk is integral. One affine multiplier in this presentation is the inverse of a known nonzero power of $a$. The earlier presentation with $H_a$ itself uses integral coefficients throughout. The [all-fiber tame example and unguarded obstruction](TAME_PHASES_AND_UNBOUNDED_CENTERS.md) also exhibits unbounded output-center complexity without these rescalings. The reduction exploits behavior on shrinking disks while the ordinary ramification indices of all fibers stay prime to $p$.
