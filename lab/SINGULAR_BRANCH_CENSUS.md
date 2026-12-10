# What finite lift counts tell us about a singular branch

Research note, 10 December 2026. Write $R=\mathbb F_p[[t]]$ and $v(t)=1$. We tested the integral equations

$$ L_a(Z)=Z^p+t^aZ=tG(X)+t^2H(X),\qquad a\ge2. $$

Their reduction is $Z^p=0$. Each $X(0)=r$ is a candidate singular branch. The experimental question was whether the branches with the most solutions modulo $t^n$ are the ones containing a power-series solution. A second question was whether branches that work for two equations separately still work with the same $X$.

## What we counted

We enumerated every ordered pair of univariate polynomials $G,H$ of degree at most three over $\mathbb F_2$ and $\mathbb F_3$, including zero, for each $a=2,3,4$. This gives 20,451 equation instances. At precision $n$ the coefficients of $L_a$ give a linear map over $\mathbb F_p$. We evaluated $G,H$ on every truncated $X$ and counted which values land in the image, grouping them by $r$. Every accepted $X$ has the same number of $Z$ lifts at this precision, so ranking by accepted $X$ gives the exact ranking by pairs. Direct enumeration of the additive image checks the linear tests. The conductor proof below supplies the ground truth.

| $p$ | $a$ | Instances | Precision sufficient for exact answers | Instances with a root | Residue branches with a root |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 256 | 5 | 171 | 216 |
| 2 | 3 | 256 | 7 | 187 | 244 |
| 2 | 4 | 256 | 9 | 187 | 244 |
| 3 | 2 | 6,561 | 3 | 3,945 | 5,103 |
| 3 | 3 | 6,561 | 5 | 3,945 | 5,103 |
| 3 | 4 | 6,561 | 6 | 3,945 | 5,103 |

The precision column gives the conductor of the additive map. Some right-hand sides allow a shorter test. In characteristic three every branch was settled at precision three. At precision two, 1,458 branch incidences for each $a$ still gave false positives.

In characteristic two with $a=3$, two of 187 soluble instances had a **strictly losing leader** at both precisions four and five. They have $G=0$ and respectively $H=1+X^2+X^3$ and $H=1+X+X^3$. At precision four the first has eight accepted $X$ on residue zero and four on residue one. Only residue one contains a root. The second reverses the residues. These counts motivated a separate adversarial family.

## A three-digit rule in odd characteristic

For every odd $p$, every $a\ge2$, and arbitrary polynomials $G,H$ over $\mathbb F_p$ in any finite tuple $X$, the branch with residue tuple $r$ contains a root exactly when

$$ G(r)=0\quad\text{and}\quad (\nabla G(r)\ne0\ \text{or}\ H(r)=0). $$

Indeed $Z\in tR$, so $L_a(Z)\in t^3R$. Reducing the equation modulo $t^2$ forces $G(r)=0$. For $X=r+tu$, the coefficient of $t^2$ on the right is $\nabla G(r)\cdot\bar u+H(r)$. If $H(r)=0$, take $(X,Z)=(r,0)$. If one partial derivative is nonzero, fix the other coordinates and lift the corresponding simple root of $G(X)+tH(X)=0$ with $Z=0$. This also proves sufficiency in a henselian equal-characteristic field with the same residue field and least positive value $v(t)=1$.

For **any number of rows** with the same $X$, separate $Z_i$, and all $a_i=2$, there is a simultaneous root on residue $r$ exactly when every $G_i(r)=0$ and the single linear system
$$ \nabla G_i(r)\cdot u=-H_i(r)\qquad(\text{all }i) $$
has a solution over $\mathbb F_p$. Necessity is the expansion above. For sufficiency take $X=r+tu$. All right-hand sides then lie in $t^3R$, which is in the image of every $L_2$ for odd $p$. Thus the number of equations, input variables, and polynomial degrees are unrestricted in this subfamily. The script checks the allowed common first-digit masks for each of 6,561 cubic pairs at $p=3$ and 625 linear pairs at $p=5$.

The prime-field coefficient hypothesis matters even for one row. For odd $p$ allow $G=X^{p^2}(1-X)$ and $H=t^{p-2}(1-X)^p$, and take $a>p-1$ divisible by $p$ but not $p^2$. Substituting $Z=t(1-X)+D$ gives
$$ L_a(D)=t(1-X)(X^{p^2}-t^a). $$
On residue zero the right side has order $1+\min(p^2vX,a)$, congruent to one modulo $p$ and strictly below $pa/(p-1)$. Below this break every finite image order is divisible by $p$. Hence this branch fails, although $X=D=0$ works modulo $t^{a+1}$. Residue one has the exact point $(1,0)$. Thus a single $t$-dependent coefficient already permits an arbitrarily long delay at odd primes. This is an algebraic stress test outside the census.

## When finite data certify a power-series root

Let $a=(p-1)d+s$, $0\le s<p-1$. The least $C$ with $t^C R\subseteq L_a(R)$ is $C=a+d$ when $s=0$ and $p$ is odd, and $C=a+d+1$ otherwise.

For $m>d$, substitution $Z=t^mW$ gives $t^{a+m}(W+t^{(p-1)m-a}W^p)$. The parenthesis takes every integral value by simple-root Hensel lifting. When $s=0$ and $p$ is odd, $m=d$ gives $W+W^p$, which acts as $2W$ on $\mathbb F_p$ and has derivative one. For minimality when $s>0$, input orders at most $d$ give image orders at most $pd<a+d$, and larger input orders give at least $a+d+1$. When $s=0$ and $p$ is odd, the order $pd-1$ is missed. In characteristic two, input order $a$ cancels at order $2a$ and every other order gives a strictly smaller or larger value. In particular $t^{2a}$ is missed.

Given a solution modulo $t^C$, lift $X,Z$ arbitrarily and correct its error in $t^C R$ by adding a preimage to $Z$. The correction can be taken in $tR$ for the drifts here. This certifies the residue branch and keeps the chosen $X$ fixed. The corrected $Z$ can change some of its higher digits. For a system with separate additive variables and known standard drifts, the maximum conductor gives a joint test by intersecting the allowed sets of full $X$ prefixes.

## A wrong branch can win for arbitrarily long at fixed degree in the unknowns

Fix $p=2$, $G=X^4(1+X)$ and $H=(1+X)^2$. The residue-one branch always has $(X,Z)=(1,0)$. Since $G'(1)=1$, for each $Z\in tR/(t^n)$ there is a unique $X$ on that branch modulo $t^{n-1}$ solving the divided equation. This gives $2^n$ pairs modulo $t^n$ for $n\ge2$.

On residue zero put $D=Z+t(1+X)$. The equation becomes
$$ L_a(D)=t(1+X)(X^4+t^a). $$
For $a\equiv2\pmod4$, $a\ge6$, its right-hand side has odd order $1+\min(4vX,a)<2a$, taking $v(0)=\infty$. Such an order is impossible for $L_a(D)$: below $2a$ every finite image order is even. At precisions $2\le n\le a+1$, the same parity mismatch forces both sides to vanish modulo $t^n$. This means $vX\ge\lceil(n-1)/4\rceil$ and $vD\ge\lceil n/2\rceil$. The number of pairs on this failing branch is therefore
$$ 2^{2n-\lceil(n-1)/4\rceil-\lceil n/2\rceil}. $$
It strictly outnumbers the successful branch at every depth from four through $a+1$ and disappears at $a+2$.

| Precision $n$, for $a=10$ | Pairs on residue zero | Pairs on residue one |
|---:|---:|---:|
| 4 | 32 | 16 |
| 8 | 1,024 | 256 |
| 11 | 8,192 | 2,048 |
| 12 | 0 | 4,096 |

There is a positive control with the same $G,H$. At $a=4k$ residue zero has the exact point $X=t^k$, $Z=t(1+X)$. The equations for $a=4k$ and $4k+2$ have identical labeled solution sets through precision $4k+1$, since on every candidate $Z\in tR$ the difference of their left sides vanishes to that order. The explicit translation distinguishes them from their coefficients. It even works at nonstandard scales when $t^a$ is replaced by $B^4$ or $t^2B^4$ for $v(B)>0$ in a field with the stated discrete ordered-group axioms. The first choice gives $X=B$ on residue zero. For the second, the two valuations inside $X^4+t^2B^4$ disagree modulo four and its product with $t(1+X)$ has odd value below $2v(t^2B^4)$.

## Even the entire tree at a known drift can agree until the sharp cutoff

In characteristic two fix $a=2^j\ge4$, write $U=1+X$, and take the same $H=U^2$ for these two inputs:
$$ G_+=UX^a+X^{4a}U^2,\qquad G_-=G_++(XU)^{2a-1}. $$
They have the same degree, the same order $a$ at zero, and derivative one at residue one. For all $X\in R$, $XU\in tR$. Hence the two right-hand sides agree for **every input** modulo $t^{2a}$. Every labeled solution and every edge in the truncation trees up to that depth agrees.

On residue zero the same translation gives $tU(X^a+t^a)+tX^{4a}U^2$ for the plus input. If $vX\ge2$, both inputs have right side of order $a+1$, an impossible odd value below $2a$. If $vX=1$, write $X=t(1+w)$ with $w\in tR$. Then $X^a+t^a=t^aw^a$ has order at least $2a$. The whole plus right-hand side belongs to $t^{2a+1}R$ and lifts. For the minus input the perturbation has order exactly $2a$, which is missed by $L_a$.

At precision $2a$ the shared residue-zero branch has $2^{3a-2}$ pairs: $2^{2a-2}$ choices with $vX=1$ and $2^a$ choices with $vD\ge a$. Residue one has $2^{2a}$ pairs and an exact root in both inputs. At precision $2a+1$ the minus input loses the whole residue-zero branch. Thus even the full labeled observations one digit short of the proved cutoff do not decide the fate of the most populous branch. This pair uses degrees growing with $a$; the preceding example keeps the degree fixed. The script directly checks this sharp construction for $a=4,8$.

## What coupling changes

We tested every unordered pair of **distinct** equations at the stated degree and drift, imposing a common $X$ and independent $Z_1,Z_2$. We compared their separate sets of successful residues with the intersection of their full acceptable $X$ prefixes at the conductor. A nonempty intersection at full precision certifies a joint root.

| $p$ | $a$ | Maximum degree of $G,H$ | Pairs tested | Share a successful residue | Of those, no joint root |
|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 3 | 32,640 | 13,166 | 4,103 |
| 3 | 3 | 2 | 265,356 | 48,510 | 26,244 |

For example, at $p=a=3$ take right-hand sides $tX+t^2$ and $t^2X^2$. Each works separately on residue zero, using $X=-t$ and $X=0$ respectively. Jointly the first row forces $X=-t\bmod t^2$ since its left side has order at least three there. The second right side would then have order four. But $Z^3+t^3Z$ has order three for $vZ=1$ and at least five for $vZ\ge2$. Residue zero is the only candidate allowed by the first row. This gives a soluble pair of individual branch tests with an insoluble conjunction.

## Significance for the transfer question

The odd-prime linear system and the dyadic translation each give an input-derived choice in an explicit family. The census rules out committing to the most numerous lifts, and the paired tests show the loss incurred by keeping only a yes/no answer for each row on each residue. A next experiment should ask whether exact transformations of coupled rows can compress their shared conditions when the coefficient valuations grow, and measure which valuations still enter the resulting test. The conductor by itself can grow without bound. Finite enumeration over $R$ gives no arbitrary mixed-surface descent or general all-degree decidability result.

Reproduce with Python and NumPy from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 python lab/singular_branch_census.py
```
