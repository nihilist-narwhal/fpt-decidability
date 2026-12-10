# How close can an immediate point come to an isolated report fiber?

A generically finite report map gives an exact statement at most target values. There is also a statement for unequal finite precisions at a fixed target. It applies in arbitrary dimension and allows purely inseparable and nonreduced fibers.

Let $(K,v)$ be henselian and defectless, $v$ nontrivial. Fix polynomials $f_1,\ldots,f_m$ over $K$ in $N$ variables and a target $c\in K^m$. Suppose the algebra $A=K[X]/(f_i-c_i)$ is finite over $K$, including the zero algebra. For every prescribed input accuracy $\rho\in vK$ there is an output threshold $\gamma\in vK$ with this property. In **any** valued immediate extension $E/K$, every integral tuple $x$ satisfying
$$
                      v(f_i(x)-c_i)\ge\gamma\qquad(1\le i\le m)
$$
has an integral $a\in K^N$ with $f(a)=c$ and $v(x_j-a_j)>\rho$ for every $j$. The threshold may depend on the fixed $K$-target, the coefficient data and $\rho$. Coordinatewise output requirements at least this threshold may differ arbitrarily. A scaled lower box can be used by changing coordinates. The same result applies with a coarse valuation $w$ if $K$ is henselian defectless for $w$ and $E/K$ is $w$-immediate; the fine statement requires only fine immediacy.

## A bound from the finite algebra

If $A=0$, write $1=\sum_i h_i(f_i-c_i)$. On integral inputs, the values of all $h_i$ have a common lower bound given by their coefficients. Choosing $\gamma$ above its negative rules out any such tuple.

Otherwise for each $j$ take the characteristic polynomial $P_j(T)$ of multiplication by $X_j$ on $A$. It is monic and satisfies an identity
$$
                  P_j(X_j)=\sum_i h_{ji}(X)(f_i(X)-c_i).
$$
Fix a single lower bound $\ell\in vK$ for all coefficient values of nonzero $h_{ji}$. Then $v(P_j(x_j))\ge \ell+\gamma$ under the displayed guards.

In a common valued closure take the finite splitting field $B$ of all the $P_j$, allowing inseparable roots. There is a valuation basis $b_1=1,b_2,\ldots,b_D$ for $B/K$: take representatives of the value cosets and multiply by lifts of a residue basis containing one. The products form a basis because defectlessness gives $D=ef$. They remain valuation independent over $E$ in the compositum. Indeed the cosets are still distinct since $vE=vK$, and at each minimal coset the residue independence persists since $Ev=Kv$. Thus for $r=\sum_i k_i b_i\in B\setminus K$ and $x_j\in E$,
$$
                   v(x_j-r)\le \min_{i>1,\ k_i\ne0} v(k_i b_i).
$$
Each right side for a nonlower root is a finite element of $vB$, and $vK$ is cofinal in $vB$ as the index is finite. This uniform bound applies simultaneously in every immediate extension, including ones with bounded approximation cuts.

Form the finite Cartesian product of the sets of lower roots of the $P_j$. Discard the tuples having a nonintegral coordinate. For each remaining tuple $a$ with $f(a)\ne c$ choose an $i$ with $\lambda_a=v(f_i(a)-c_i)$ finite. On the integral box let $b$ be a common lower bound for nonzero coefficients of the $f_i$ (take zero when all are zero). Polynomial subtraction there gives $v(f_i(x)-f_i(a))\ge b+\min_j v(x_j-a_j)$.

Choose $R\in vK$ strictly larger than zero, $\rho$, the finitely many nonlower root bounds, and all $\lambda_a-b$ just selected. Choose $\gamma$ strictly larger than each $\lambda_a$ and all $\deg(P_j)R-\ell$. In the factorization of each $P_j(x_j)$ at least one factor has value $>R$, since their sum counting multiplicities is $>\deg(P_j)R$. Its root must be in $K$ by the preceding uniform bound. The resulting tuple of lower roots $a$ is integral by closeness. If it were an invalid candidate, then $f_i(x)-c_i$ would have exactly the finite value $\lambda_a$ at the selected $i$, contradicting the output threshold. This proves the claim.

## Meaning for the grid

The [generic finiteness of the grid](GRID_BLOCK_GEOMETRY.md) supplies a nonempty Zariski-open set of targets with finite fibers for even $n\ge4$, $Q>2$ as in the experiment. At each fixed lower target in that set, sufficiently accurate simultaneous fine report matches by integral immediate witnesses imply an exact lower solution arbitrarily close to the witness at any **prespecified** input precision. In particular a finite fiber with no integral lower solution has a single finite threshold excluding all integral witnesses in every fine-immediate extension. No simple Jacobian at the point is needed. A finite list of additional polynomial nonvanishing or value tests stable on the chosen input balls is preserved. Extra exact identities can be added to the finite ideal as further equations if they too are required at the lower solution and hold at the upper point.

The proof does not give a single threshold valid as the target varies, handle every shallower demand at a target with no lower point, or imply finite fibers at all target values. Over a fine-immediate pair the coarsened residue extension can be transcendental, so one cannot silently replace the fine valuation in the valuation-basis argument by a non-immediate coarsening. The threshold construction uses finite extension and valuation information over $K$ and is not asserted to be an effective algorithm for arbitrary presented models.
