# Complete moment sequences of finitely many orders cannot decide coverage

Let $R_N=\mathbb F_p[t]/(t^N)$ for $N\ge1$. For a quantifier-free ring formula $\Phi(x,y)$ with named $t$ and one scalar in each position, write
\[
 k_{\Phi,N}(x)=\#\{y\in R_N:\Phi(x,y)\},\qquad
 M_{\Phi,j}(N)=\sum_{x\in R_N} k_{\Phi,N}(x)^j\quad (j\ge1).
\]
Set $M_{\Phi,0}(N)=|R_N|$, counting all base points. A moment query of order $j$ returns the **entire sequence** in $N$, with the same answer for extensionally identical sequences. This may equivalently include canonical rational generating functions or arbitrarily detailed asymptotic information derived from the sequence. Under the standing resolution assumption these sequences for each fixed $j$ can be obtained by the [fiber-product counting calculation](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md).

**Theorem.** There is one fixed covered formula $\Phi_*(x,y)$ such that for every $J\ge1$ there is a quantifier-free formula $\Phi_J(x,y)$ of the same arity satisfying
\[
     M_{\Phi_J,j}(N)=M_{\Phi_*,j}(N)\qquad(0\le j\le J,\ N\ge1)
\]
while $\forall x\,\exists y\,\Phi_J(x,y)$ fails at every sufficiently large depth. The construction uses just finite combinatorics and holds for every fixed prime.

## A modification preserving all queried moments

Take $\Phi_*(x,y)$ to be $xy=0$. Every fiber contains zero. For $x$ of order $h<N$, its fiber is the annihilator of $x$, of size $p^h$. At $x=0$ the size is $p^N$.

Choose distinct nonnegative integers $h_1,\ldots,h_{J+1}$ and set $s_0=0$, $s_i=p^{h_i}$ for $i>0$. There exist nonzero **integer** weights $w_i$ with $w_0>0$ and
\[
           \sum_{i=0}^{J+1} w_i P(s_i)=0
            \quad\text{for every polynomial $P$ of degree at most $J$.}
\]
Indeed take $w_i=C/\prod_{\ell\ne i}(s_i-s_\ell)$, choosing a common integer numerator large enough to clear denominators and its sign to make $w_0>0$. In the Lagrange interpolation of $P$ at the $J+2$ nodes, the displayed sum divided by $C$ is the coefficient of degree $J+1$, which vanishes. Applying this to $P=1$ shows that total positive and negative multiplicities agree.

For each $i$ with $w_i<0$, choose $-w_i$ distinct polynomial constants $a\in\mathbb F_p[t]$ of order $h_i$. All these indices are positive and there are infinitely many choices at a prescribed order. Form the finite list of selected constants. Assign to them new desired fiber sizes, using each $s_i$ with $w_i>0$ exactly $w_i$ times. At least one is assigned size zero. Choose $D$ larger than all $h_i$ and all orders of differences between distinct selected constants. Then for $N>D$ their residue classes remain distinct and each original fiber at a selected constant has its prescribed old size.

The formula $\Phi_J$ uses $xy=0$ whenever $t^D=0$. Otherwise, at an $x$ unequal to every selected constant use $xy=0$ again. At $x=a$ assigned the positive size $p^{h_i}$ use the equation $t^{h_i}y=0$; at an $x=a$ assigned zero use the false formula. This finite list of cases is quantifier-free with coefficients in $\mathbb F_p[t]$.

For $N\le D$ the formulas coincide. For $N>D$ the selected sizes have been replaced with net frequency changes $w_i$ at $s_i$. The change in each queried positive moment is $\sum_i w_i s_i^j=0$, and the total number of base points is unchanged. Yet a selected base point with new size zero rejects coverage at every such depth. The formula is also false at that exact constant over the Laurent field when universally closed in $x$ and existentially closed in $y$.

## Consequence for a decision strategy

Suppose a terminating algorithm receives an unknown formula only through queries to these moment sequences and must decide coverage at all depths. Run it on the fixed affirmative input $\Phi_*$. Its finitely many queried orders have a maximum; choose $J$ at least that large. The negative input $\Phi_J$ gives exactly the same answers along this run, so even adaptive choice of orders produces the same decision. This contradiction allows arbitrary processing of each complete sequence and requires no quantitative restriction on the chosen orders.

The restriction to **moment queries as the only input information** is essential. The negative formulas depend on $J$, with growing descriptions. The theorem does not exclude algorithms inspecting their syntax or fiber geometry, querying other statistics, or obtaining a sufficient order from such additional information. For instance, all-depth coverage for these one-hidden-scalar formulas is already decidable under resolution by [counting balls in the fibers](COUNTING_PROJECTIONS_WITH_ONE_HIDDEN_SCALAR.md). The complete infinite collection of moments also determines the finite fiber distribution at each particular $N$. The obstruction is to terminating from finitely many complete moment sequences alone, including when the input on which the algorithm must terminate is just $xy=0$.
