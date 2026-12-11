# Fixed scale in a perturbed Frobenius packing retains arbitrary integral equations

Let $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$ and $P_q(Y)=\sum_{i=0}^{q-1}t^iY_i^q$ for a positive power $q$ of $p$. At **the single fixed scale $s=t$**, the scalar family $F=P_q+t^{q-1}H$ already admits a parameter-preserving reduction from arbitrary integral scalar polynomial incidence, for exact targets and at arbitrary moving precision. The Frobenius height grows with the number of source inputs. Alternatively the height can be fixed at one with an increasing number of coupled output blocks. These are reductions for omission with the target free. Ordinary surjectivity of the particular compiled scalar map onto the entire disk is a separate question.

## A single output

Given an integral polynomial $G(U_1,\ldots,U_n)$ with integral coefficients, choose $q=p^h$ with $q/p\ge n$ and fix $D\ge\deg G$. Let $J$ consist of the positive labels $j<q$ congruent to $1$ modulo $p$; there are $q/p$ of them. Choose distinct $j_1,\ldots,j_n\in J$. Write $W=Y_{q-1}$ and take
$$
 H(Y)=-W^q-tW^p+\left[t^D G(Y_{j_1-1}/t,\ldots,Y_{j_n-1}/t)\right]^q .
$$
The bracket denotes a polynomial with integral coefficients: each degree-$d$ term of $G$ picks up the factor $t^{D-d}$. In particular the compiled map uses no inversion of a hidden scalar or coefficient parameter.

For $b\in O$ the target is $b'=t^{q-1+qD}b^q$. For a precision $aO$ with $a\in O\setminus\{0\}$ use $a'=t^{q-1+qD}a^q$; for exact equality use equality on both sides. Then
$$
 \exists U\in O^n:\ G(U)-b\in aO\quad\Longleftrightarrow\quad
 \exists Y\in O^q:\ F(Y)-b'\in a'O ,
$$
and the same equivalence holds for exact equations.

In either version a putative $Y$ satisfies $P_q(Y)=0\bmod t^{q-1}$. The distinct valuation classes of the summands force $Y_i=tX_i$ with $X_i\in O$ for $0\le i<q-1$. After division by $t^{q-1}$, the output equals
$$
       \sum_{j=1}^{q-1}t^j X_{j-1}^q-tW^p
            +\bigl(t^D G(X_{j_1-1},\ldots,X_{j_n-1})\bigr)^q .
$$
Only the displayed $q$th power contributes to the zero coordinate in the basis $1,t,\ldots,t^{q-1}$ over $K^q$. Indeed $tW^p$ has exponents congruent to $1\bmod p$; equivalently, expanding $W$ at height $q/p$ places its $p$th power times $t$ precisely in the labels $J$. Thus equality forces $G=b$. For the congruence, any zero-coordinate error of value less than $qD+qv(a)$ would survive in the output at a distinct value class modulo $q$. This forces $v(G-b)\ge v(a)$.

Conversely, place any source tuple in the selected $X$ coordinates and set all the other $X$ coordinates to zero. Choose
$$
              W=\sum_{j\in J} t^{(j-1)/p}X_{j-1}^{q/p}.
$$
Then $tW^p$ cancels the entire nonzero-coordinate sum exactly. Both the existence and omission assertions follow with their original visible parameters. Constant-only tests may be padded with an unused input. The anchor $F(0)=0$ can be imposed if desired by replacing $G$ by $G-G(0)$ and $b$ by $b-G(0)$.

General integral systems at a common precision reduce to one scalar test by packing their residuals at a further Frobenius height with distinct coordinate labels. Exact systems also pack by the same identity. Thus an effective parameter-preserving existential omission formula for this scalar family in all heights and degrees would give one for arbitrary integral systems. By [proper replacement and finite-precision omission](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md), this would decide the named Laurent theory under the standing resolution input. The [near-packing theorem](OMISSION_NEAR_FROBENIUS_PACKING.md) supplies certificates within its stated precision range; the present construction uses unbounded precision beyond that range. If the starting point is the normalization of a map at $v(s)>1$, its new perturbation has additional coefficient divisibilities. The reduction here establishes the complexity of unrestricted integral $H$ at $s=t$.

## Fixed height with several blocks

Alternatively fix any $q=p^h\ge2$ in advance. For $m$ integral polynomials $G_i$ in $n$ wires take $r\ge\max(m,n)$ blocks, set $W_i=Y_{i,q-1}$, and pad the output list by zero polynomials. Take
$$
 H_i=-W_i^q+G_i(W_1,\ldots,W_n)^q .
$$
The zero through $(q-2)$nd coordinates of each output of $P_q^{(r)}+t^{q-1}H$ are independent free coordinates. The last coordinate of output $i$ is $G_i(W)$. Hence ask for $t^{q-1}b_i^q$ at precision $t^{q-1}a_i^q$, or exact equality, row by row. Projection to the last coordinate gives the source tests, and all unused coordinates can be set to zero for the reverse implication. This covers separate precisions, mixed exact and finite rows, and $q=p$. It leaves open any smaller class that bounds both the block count and the Frobenius height while varying the remaining syntax.

## Exact targets of everywhere smooth scalar maps

One can compile an arbitrary **finite-precision** scalar source test to an **exact** target for a scalar map with a constant nonzero partial derivative. Take $a\in tO\setminus\{0\}$, choose $q/p\ge n+1$, and reserve a further label $j_*\in J$ outside the $n$ selected labels of $G$. Let $V=Y_{j_*-1}$ and use the preceding $F,b',a'$. Put
$$
                   F_*(Y)=F(Y)+(a'/t)V .
$$
It still has the form $P_q+t^{q-1}H_*$ with integral polynomial perturbation: the new coefficient in $H_*$ is $t^{qD-1}a^q$, integral also for $D=0$ since $a\in tO$. If polynomial dependence on visible inputs over $O$ is required, take $D\ge1$. Every term of the original $F$ involves only $p$th powers of variables. Thus $\partial F_*/\partial V=a'/t\ne0$ at every point. The map to the affine line is smooth, with a derivative valuation that can grow with the source precision.

Any exact witness for $F_*=b'$ has $V\in tO$ by the same low-slot argument, so it satisfies $F=b'\bmod a'O$ and gives a source witness. Conversely, if $G(U)-b=ac$, use the original assignment on the $n$ selected coordinates and put $X_{j_*-1}=-c^q$. Choose $W$ as before, including this extra coordinate in the cancellation. The resulting output is $F-b'=a'c^q$ and the added term is $-a'c^q$. Hence $F_*=b'$ exactly. The bounded-minor condition in the [positive exact-target result](OMISSION_NEAR_FROBENIUS_PACKING.md#exact-solutions-with-bounded-jacobian-loss) cannot simply be weakened to nonvanishing of the minor at every witness: an effective parameter-preserving omission formula after that weakening would settle the whole finite-incidence task.
