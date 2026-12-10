# The least degree of a successful polynomial anchor can be prescribed

Fix any prime $p$, dimension $d\ge2$ and integer $M\ge2$. There is a smooth affine presentation of $d$-space, a generic point $P$ in a nondense henselian fine-immediate extension of a model $K$ of the Laurent theory, and **one fixed finite diagram** with the following properties.

* No nonconstant polynomial in the displayed coordinates of total degree less than $M$, with arbitrary $K$-coefficients, can be kept at its value at $P$ in a solution inside the upper field of transcendence degree less than $d$.
* A polynomial of degree $M$ admits a rational replacement of transcendence degree one for this diagram. A ratio of two affine-linear forms admits a one-dimensional henselian replacement even for any prescribed finite diagram of $P$ containing the chart and the original constraints.
* Every finite diagram of $P$ over $K$ transfers to $K$. For the low-degree ratios that succeed, a base point in the coarse residue, in the sense made precise below, is necessary.

Degree refers to the displayed polynomial coordinates without auxiliary variables. The equations of the presentation vary with $M$. The result does not preclude a bound in terms of the degree of those equations.

## A shared-p-basis immediate pair

Take a nonprincipal ultrapower $U$ of $(\mathbb F_p((t)),v_t,t)$ on the positive integers. Let $w$ be the coarsening by the standard integer subgroup of the fine value group, so $Uw=\mathbb F_p((t))$ by standard digits. Choose a countable elementary $K\prec U$ containing $t$ and $S=[t^n]$, for which $w(S)>0$. Write $k=Kw$ and $\tau=tw$. For each $q=p^r$, the elements $1,\tau,\ldots,\tau^{q-1}$ form a basis of $k$ over $k^q$. Indeed $K$ has basis $1,t,\ldots,t^{q-1}$ over $K^q$. In a $q$-power expansion the nonzero fine values are distinct modulo $q vK$. Thus the coarse value of the sum is the minimum coarse value of its terms, and an integral element has integral components for $w$. Reduce to obtain spanning. Independence already holds in $Uw$.

Choose Laurent units $\xi_1,\ldots,\xi_d$ algebraically independent over $k$. We can require independence also of all their components **at each fixed Frobenius level**. In fact decomposing $x=\sum_{j<q}t^j x_j^q$ is a homeomorphism from the complete Laurent field to its $q$-fold product, by splitting its digits. For a fixed level, the dependent tuples are a countable union of closed nowhere dense polynomial zero sets in that product. Their inverse images are meagre. Baire's theorem allows avoidance at every level together in the nonempty open set of unit tuples.

Let $X_i$ be the diagonal lifts of these Laurent series in $U$. Adjoin to $K$ all diagonal components of all $X_i$ at each fixed level, then take the fine henselization of the union inside $U$ to form $E$. The levels are nested by recombining digits with $t$. Each finite level is a rational function field with coarse Gauss valuation by the chosen residue independence. Its coarse group equals $wK$, and its residue lies in $\mathbb F_p((t))$ containing $k$, so the residual fine group and residue are $\mathbb Z$ and $\mathbb F_p$. Composition makes the union fine-immediate over $K$, as is its henselization. For the union $L$, recombination from the next level gives $L=L^p(t)$. A $p$-basis persists under separable algebraic extension, so $E=E^p(t)$. Fine values keep $t$ $p$-independent. Also $K$ is not fine-dense at any $X_i$, since no coarse-integral element of $K$ has its residue. Since $K\prec U$ and $E\subseteq U$, all finite lower diagrams here transfer.

## A presentation that hides the parameters up to degree M

Fix a power $Q=p^r\ge d$ and put $e_i=M^i$ for $0\le i\le d$. Use the displayed coordinates
$$
 A_0=\sum_{j=1}^d t^{j-1}X_j^Q,\qquad A_i=A_0^{e_i}+S X_i\quad(1\le i\le d).
$$
These formulas give a polynomial isomorphism with the affine hypersurface obtained by substituting $B_i=(A_i-A_0^{e_i})/S$ for $X_i$ in the first equation. The diagram consists of that exact equation and fine integrality of all $B_i$. The $A_1,\dots,A_d$ themselves are étale coordinates, since $dA_0=0$ and $dA_i=S\,dX_i$. At the given point the coarse residues of the displayed coordinates are $a^{e_i}$, with
$$
                     a=\sum_{j=1}^d\tau^{j-1}\xi_j^Q .
$$
This $a$ is transcendental over $k$ by independence. For any solution $Y$ inside $E$, write $b_j=B_j(Y)w$ and $a'=\sum_j\tau^{j-1}b_j^Q$. Its displayed residues are $(a')^{e_i}$ by integrality. In particular $k(b_1,\ldots,b_d)$ is contained in the coarse residue of the replacement field $K(Y)$.

For a polynomial of total degree $<M$, different monomials in the $A_i$ yield different exponents after substitution $A_i=T^{e_i}$. This is uniqueness of base-$M$ expansion of the exponent vector. For a nonconstant proposed anchor remove its constant term and scale its coefficient of least coarse value to one. The retained condition becomes $g(a')=g(a)$ for a nonconstant polynomial $g\in k[T]$. In particular $a'$ is transcendental.

## What equality of a rational function forces

More generally, for any nonconstant $g\in k(T)$, if $g(a)=g(a')$ with both sides defined, then
$$
                    \operatorname{trdeg}_k k(b_1,\ldots,b_d)\ge d .
$$
First $a$ is separably algebraic over $k(a')$. To see this even for an inseparable rational function, pass temporarily to the perfect closure $k^{\rm perf}$. Over it write $g=h^{p^s}$ where $h$ has nonzero rational derivative (divide the common Frobenius powers of the variable exponents and take roots of the coefficients). Then $h(a)=h(a')$ and $h'(a)\ne0$ by transcendence. This makes $a$ separably algebraic over $k^{\rm perf}(a')$. The extension $Uw/k$ is separable as a field extension: the $p$-basis $\tau$ of $k$ stays $p$-independent in $Uw$. Hence $k(a',a)$ is linearly disjoint over $k$ from $k^{\rm perf}$, as is $k(a')$. Extension of constants preserves the degree and minimal polynomial of $a$ over $k(a')$. This proves the asserted separability before extending constants.

Set $B=k(b_1,\ldots,b_d)$. Since $a'\in k(b_1^Q,\ldots,b_d^Q)$, the element $a$ is separably algebraic over $D_0=k(b_1^Q,\ldots,b_d^Q)$ as well. But $D_0(a)/D_0(a^Q)$ is purely inseparable, so separability gives $a\in D_0(a^Q)$. Consequently
$$
                  a\in (B(a))^Q(\tau).
$$
In this field the components of the $Q$-power expansion of $a$ lie in $B(a)$, since $1,\ldots,\tau^{Q-1}$ span over $(B(a))^Q$ and are independent even over $(Uw)^Q$. Uniqueness in $Uw$ identifies the first $d$ components with $\xi_1,\ldots,\xi_d$. They are independent, and $B(a)/B$ is algebraic. This proves the inequality. The residue transcendence inequality now gives $\operatorname{trdeg}_K K(Y)\ge d$. This proves the polynomial lower bound for every choice of lower coefficients.

The bound is attained: $B_1=(A_1-A_0^M)/S$ has degree $M$. Retain $X_1=B_1(P)$, set $X_2=\cdots=X_d=0$, and reconstruct the $A_i$ by the displayed formulas. This solves the one diagram in $K(X_1)$. The lower bound concerns this one diagram already. The [relative residue theorem](RESIDUE_CRITERION_FOR_FIXED_COORDINATES.md) also permits keeping $X_1$ in its henselization for any finite diagram here: on $K(X)$ the coarse residue rank is full, the residues are rational independent parameters, and $k$ contains the dense $\mathbb F_p(t)$ in $Uw$.

## Why a low-degree fraction can still succeed

Write an anchor as $N/T$ with both degrees $<M$ and a nonconstant restriction to the variety. Normalize $T$ to have minimum coefficient coarse value zero; rescale the output as needed. Subtract a lower multiple of $T$ from $N$ to kill the coefficient at a chosen unit coefficient of $T$, and scale the resulting nonzero numerator to minimum coefficient value zero. These affine changes of output preserve exactly the demand of retaining the anchor. The two resulting reduced polynomials are nonzero and not proportional. Substitution $A_i=Z^{e_i}$ keeps them nonproportional by uniqueness of the exponents. At the given generic point the coarse residues of numerator and denominator are nonzero and their ratio is a nonconstant $g(a)$.

In a replacement retaining this fraction, if the normalized denominator still has nonzero coarse residue, then $g(a')=g(a)$ and the preceding lower bound applies. Thus any replacement of lower transcendence degree has **both normalized numerator and denominator vanishing in the coarse residue**. They vanish at the same residual point of the displayed monomial curve. The denominator of the actual fraction is still nonzero in the valued field. This distinguishes its algebraic domain from control of its leading term.

Yet $K\prec U$ supplies lower centers for all finite diagrams in the chart, and any pair among the $A_1,\dots,A_d$ extends to étale coordinates. The [translated-slope theorem](NONDENSE_LINEAR_FRACTIONAL_ANCHORS.md) therefore supplies a successful ratio of two affine-linear expressions in those raw coordinates for each finite diagram. This is compatible with the polynomial lower bound precisely because finite tests fixed before choosing the ratio need not protect its denominator at the original scale.

## No finite list of slopes handles all subsequent tests at one point

Keep $K,E,P$ and the presentation fixed. Give any finite list of candidate fractions of degrees $<M$ that are defined and nonconstant at the generic point. For each include the single lower-field test $v(T(Y))=v(T(P))$ for its normalized denominator. This is a genuine test over $K$: immediacy supplies a lower scale of exactly that fine value. These finitely many tests hold at $P$. They force every listed denominator to remain a coarse unit. The lower bound now excludes every listed choice at once in every lower-dimensional replacement inside $E$. The enlarged diagram itself still has a lower solution by elementarity and a successful degree-one slope by the translated-slope theorem. Already $d=M=2$ gives a single smooth surface and a single witness with this property.

Thus choosing a new slope for each specified finite diagram can succeed even when no finite menu of low-degree slopes works for all diagrams at that very point. This concerns menus selected before the tests, not a bound on the number of slopes needed after the tests are given.
