# One coherent new value direction can destroy fine extremality

For every prime $p$, there are elementary embeddings $B\preceq E$ of models of the named Laurent-field theory and an element $u\in E$ with value rationally independent over $vB$ and coherent roots of every factorial order for which
$$
 M=B(u)^{\mathrm{alg}}\cap E
$$
fails fine extremality. One can arrange that $vB$ is nonconvex in $vM$. In both examples $B$ is relatively algebraically closed in $E$. Two integral variables and a polynomial of degree $p$ suffice. The representative $u$ can also be chosen so that this same polynomial has an exact integral zero in $E$, while none exists in $M$.

This disproves the [one-direction successor assertion](ONE_VALUE_DIRECTION_SECTION_REDUCTION.md) for extremality. Both endpoints are models of the full theory and their embedding is elementary. The result leaves existential transfer between Laurent models, decidability, and successor preservation of defectlessness open. It does not require resolution of singularities.

## A coefficient in the standard Laurent field

Put $k=\mathbb F_p((t))$. Take $\epsilon_j=1$ when $j\ge0$ is a square and $\epsilon_j=0$ otherwise. There are infinitely many ones and unbounded gaps between them, so this sequence is not eventually periodic. Set
$$
 b_j=\sum_{\ell\ge j}\epsilon_\ell t^{p^{\ell-j}}\in\mathbb F_p[[t]],
 \qquad b=b_0.
$$
All $b_j$ are nonzero and $b_j=b_{j+1}^p+t\epsilon_j^p$.

We use the following valuation calculation twice. Let $D$ be algebraic over $k(s)$, equipped with a valuation $w$ trivial on $k$, with $w(s)>0$. Normalize $w(s)=1$. Assume $D$ contains compatible $s^{1/p^j}$ and the residue of $t$ is not a $p$-th power in $Dw$. Write
$$
 A(X,Y)=X^p-X+tY^p,\quad c_j=b_j s^{-1/p^j},\quad
 d_j=\epsilon_j s^{-1/p^{j+1}},\quad
 X_N=\sum_{j=1}^N c_j,\quad Y_N=\sum_{j=0}^{N-1}d_j .
$$
Since $c_j=c_{j+1}^p+t d_j^p$, telescoping gives
$$
 A(X_N,Y_N)=b/s-c_N,\qquad w(c_N)=-p^{-N}.
$$

**Claim.** Every $X,Y\in D$ satisfies $w(A(X,Y)-b/s)<0$.

Suppose the error has nonnegative value. For any $x,y$ with $\min(w(x),w(y))<0$, one has
$$
 w(A(x,y))=p\min(w(x),w(y)).
$$
At equal negative values, dividing $x^p+t y^p$ by $y^p$ rules out cancellation by the residue assumption on $t$. The linear term has strictly higher value. At unequal values the least term is unique. By additivity, $w(A(X-X_N,Y-Y_N))=-p^{-N}$, so
$$
 w(Y-Y_N)\ \ge\ -p^{-N-1} \quad\text{for every } N.
$$

As $Y$ is algebraic over $k(s)$, the elements $Y,Y^p,Y^{p^2},\ldots$ satisfy a nontrivial linear relation over $k(s)$. Clearing denominators and removing the largest common power of $s$ gives
$$
 L(Y)=\sum_{i=0}^d P_i(s)Y^{p^i}=0,\qquad P_i\in k[s],
 \qquad \text{some }P_i(0)\ne0.
$$
Hence $w(L(Y_N))\ge -p^{d-N-1}$. Fix $j\ge0$ and take $N>j+d$. In the finite sum $L(Y_N)$ the coefficient of $s^{-1/p^{j+1}}$ is
$$
 \sum_{i=0}^d P_i(0)\epsilon_{j+i}.
$$
A positive integral power $s^m$ from $P_i$ cannot contribute because $m-p^h$ with $m\ge1$, $h\in\mathbb Z$, is never a negative noninteger. Constants in $k$ have value zero, so distinct exponents in a finite sum of powers of $s$ have distinct values. Since $-p^{-j-1}<-p^{d-N-1}$, the displayed coefficient must vanish. This holds for every $j$. Apply an $\mathbb F_p$-linear functional on the span of the finitely many $P_i(0)$ which is nonzero on one of them. It gives a nonzero constant-coefficient linear recurrence over $\mathbb F_p$ for $(\epsilon_j)$. The last nonzero coefficient determines each next term from a finite state, implying eventual periodicity (an order-zero recurrence forces every term to vanish). This contradicts the choice of $\epsilon_j$ and proves the claim.

## An integral polynomial on the intermediate field

The polynomial used in both examples is
$$
 P_s(x,y)=x^p-s^{p-1}x+t y^p-b s^{p-1}
          =s^p\big(A(x/s,y/s)-b/s\big).
$$
In the setting of the claim, every $w(P_s(x,y))<p$. The inputs $x=sX_N,\ y=sY_N$ have positive $w$-value when nonzero and give $w(P_s(x,y))=p-p^{-N}$. They are integral for every refinement of $w$. The group $wD$ is contained in $\mathbb Q$ with the chosen normalization because $wk(s)=\mathbb Z$ and algebraic extensions add only torsion modulo that group. Thus the displayed values eventually exceed any attained $w$-value. This proves failure of extremality for every such refinement.

### Standard lower endpoint

Take the diagonal $B=k\subset E=k^{\mathbb N}/\mathcal U$ for a nonprincipal ultrafilter. Let $u=[t^{\ell!}]_\ell$, with positive infinite value $\gamma$. For each $n$, take the representative $t^{\ell!/n!}$ for $z_n$ on $\ell\ge n$. It satisfies $u=z_n^{n!}$ and $z_n=z_{n+1}^{n+1}$ in $E$. All required standard remainders are zero. The value $\gamma$ is rationally independent over $\mathbb Z=vB$. The elementary embedding makes $B$ relatively algebraically closed in $E$.

Coarsen the valuation on $E$ by its convex subgroup $\mathbb Z\,v(t)$. This valuation is trivial on $k$, and the residue field carries a discrete valuation with $t$ of value $1$, so the residue of $t$ is not a $p$-th power. On $D=M$, normalize the coarsened value of $s=u$ to $1$. The preceding calculation applies directly. Both endpoints are extremal by elementary equivalence and compactness of the standard integral box. The subfield $M$ fails extremality on the integral box for $P_u$.

### Nonconvex lower value group

Take $B=k^{\mathbb N}/\mathcal U$ and $E=B^{\mathbb N}/\mathcal V$, with diagonal maps and nonprincipal ultrafilters. Again $u=[t^{\ell!}]_\ell$, this time in $E$, admits the same coherent roots. Its value $\gamma$ exceeds every standard integer but is smaller than every positive nonstandard element of $vB$, even after multiplication of $\gamma$ by any positive standard integer. This proves rational independence over $vB$, and $vB$ is nonconvex already in $vM$.

Let $H$ be the convex subgroup generated by $\gamma$ in $vE$, and let $W$ be the corresponding coarsening. Then $H\cap vB=\mathbb Z\,v(t)$. The induced valuation on $BW$ has group $\mathbb Z$ and residue $\mathbb F_p$, and it extends the standard copy $k$. Necessarily $BW=k$. Successive $t$-digits of any element give an element of the complete field $k$, and a nonzero difference cannot have value exceeding all integers. The $W$-residue $s=\bar u$ is transcendental over $k$, since its induced value $\gamma$ is rationally independent over $\mathbb Z$. The Gauss calculation gives $B(u)W=k(s)$. After dividing by a coefficient of least $W$-value, the surviving polynomial in $\bar u$ cannot cancel, and this gives the residue formula for quotients. Consequently $D=MW$ is algebraic over $k(s)$ and contains the compatible $p$-power roots of $s$ by reduction.

On $D$, further coarsen its induced fine valuation by $\mathbb Z\,v(t)$ and denote the result by $w$. It is trivial on $k$ and positive on $s$. In its residue field the residual fine valuation has value $1$ on $t$ and group $\mathbb Z$, giving $t\notin (Dw)^p$. The claim therefore applies to $D$.

For any fine-integral $x,y\in M$, the polynomial $P_u(x,y)$ is $W$-integral and its reduction is $P_s(\bar x,\bar y)$. The latter is nonzero and has $w$-value strictly below $p$, normalized by $w(s)=1$. The explicit inputs $uX_N,uY_N$, formed in $M$ using $u$, are fine integral. Their reductions have $w$-values of the output tending to $p$ from below. For every given $x,y$ one of those approximants has strictly larger reduced $w$-value and thus strictly larger original fine value. This proves the claimed failure in the nonconvex case.

### Changing the representative

In both examples the failure of extremality holds for every factorial-coherent representative $u'$ whose class spans the chosen line $\mathbb Q(\gamma+vB)$. The claim concerns the one-direction *intermediate field*. The entire ambient quotient $vE/vB$ need not have rational dimension one.

Indeed $\gamma$ is divisible by every standard integer in the torsion-free group $vE$, so its rational multiples exist there, with all standard divisibilities. Write $v(u')=q\gamma+\beta$ with $q\ne0$ rational and $\beta\in vB$. For $B=k$ choose $a=t^\beta$. For $B=k^{\mathbb N}/\mathcal U$ choose $a\in B$ of value $\beta$ admitting the factorial roots adjusted by standard powers of $t$. This uses countable saturation of the ultrapower on the countable language with a parameter representing $\beta$. Any finite list of levels is solved at the largest factorial by Presburger division of $\beta$ with standard remainder and by taking powers back down. The standard remainders for $\beta$ and $v(u')$ agree at every level. Thus $u'/a$ has a $p^n$-th root in $E$ for every $n$, and those unique roots belong to $B(u')^{\mathrm{alg}}\cap E$. After inversion if needed, $u'/a$ has positive value $|q|\gamma$. It is a rational generator over $B$ for the same field as $u'$. Using it in place of $u$ gives the identical algebraic obstruction. In the nonconvex example the convex subgroup generated by $|q|\gamma$ is still $H$.

## An exact upper zero with the same coefficients

The explicit choice $[t^{\ell!}]$ above suffices to disprove extremality. For an exact upper witness, replace those exponents by the following positive integers $m_\ell$. Write $h_\ell$ for the prime-to-$p$ part of $\ell!$. Choose $r_\ell\ge v_p(\ell!)+\ell$ so that all the indices from $r_\ell$ through $r_\ell+\lceil\log_p h_\ell\rceil$ have $\epsilon_j=0$. The arbitrarily long gaps between consecutive squares give such a choice. Set $m_\ell=p^{r_\ell}h_\ell$. These exponents tend to infinity and are divisible by $\ell!$, so the coherent roots and both value-group arguments still apply to $u=[t^{m_\ell}]$.

Work first in $k$, with $m=m_\ell$, $r=r_\ell$. In $b/t^m$, the terms from $j<r$ have exponent $p^j e$ with $e=1-m/p^j<0$ and $e\equiv1\bmod p$. Each such monomial is in the image of $A$ since
$$
 t^{p^j e}=\wp\!\left(\sum_{i=0}^{j-1} t^{p^i e}\right)
             +t\left(t^{(e-1)/p}\right)^p,\qquad \wp(z)=z^p-z.
$$
The middle indices contribute zero, and the sum of all later terms has positive valuation and lies in $\wp(t\mathbb F_p[[t]])$ by Hensel's lemma. The displayed input exponents are all at least $-m$, so after multiplying the inputs by $t^m$ this gives an integral zero of $P_{t^m}$. These standard witnesses belong to the coefficient copy of $k$ in each component of either ultrapower. Their classes are an exact integral zero of $P_u$ in $E$. Thus $M\not\preceq_\exists E$ already for this equation with a coefficient $u\notin B$.

There is also a direct consequence for the [algebraic Hahn subfield](PURE_A1A2_CURVES_AND_M_EXTREMALITY.md). In $k((s^{\mathbb Q}))$ the supports of $\sum_{j\ge1}c_j$ and $\sum_{j\ge0}d_j$ are well ordered. The Frobenius and the two sums can be computed coefficientwise, giving $A(\sum c_j,\sum d_j)=b/s$. On the other hand, the claim proves that $k(s)^{\mathrm{alg}}\cap k((s^{\mathbb Q}))$ fails fine extremality for $P_s$. This resolves the multivariable question for that particular subfield, independently of the larger Hahn field's elementary theory.

## Relation to Kuhlmann's construction

Kuhlmann's example uses a twisted purely inseparable tower. Here is a way to check the distinction from the coherent monomial tower in the successor question even if the representative of the new direction can be changed. Compare [the recorded recursion](../notes/red_team_wave5.md) and [Kuhlmann, *Elementary properties of power series fields over finite fields*](https://arxiv.org/abs/math/9807186).

In any coherent one-direction successor over $B$, let $C$ be the union of the rational fields obtained by adjoining only coherent, $t$-adjusted $p^n$-th roots of $u$. They are obtained from the factorial tower by taking powers and adjusting by integral powers of $t$ for the standard remainders. In the quotient by $vB$, the values of $C$ form $\mathbb Z[1/p]\bar\gamma$, where $\bar\gamma=v(u)+vB$. Indeed each generator has the indicated value and is value-transcendental over $B$. Also $C=C^p(t)$ by the transition formulas. For each $a\in M$, the finite extension $C(a)/C$ is separable because $t$ stays $p$-independent in $E$, so $E$ is linearly disjoint from $C^{1/p}=C(t^{1/p})$ over $C$. Then $C(a)$ also has $p$-basis $t$. All iterated Cartier coordinates of $a$ stay in this same finite field. Its value group has finite index over $vC$ by the fundamental inequality. Thus, on the rational line generated by $\bar\gamma$, all those coordinates have uniformly bounded prime-to-$p$ denominators. This argument uses the quotient as an abelian group and applies in the nonconvex case.

In the recorded Kuhlmann recursion $\xi_1^p=s^{-1}$ and $\xi_j=\xi_{j+1}^p+t(s^{-1/q_j})^p$ with distinct primes $q_j\ne p$. The $t$-Cartier coordinates of the single element $s^{-1}$ therefore recover every $s^{-1/q_j}$. Their coarse values $-1/q_j$ violate the bound for every nonzero rational choice of the value of a proposed anchor over the given constant field. By contrast the exponents in the present proof have only $p$-power denominators. The obstruction is the absence of a finite linear recurrence for their coefficients.
