# Coverage near one wild divisor can encode the two-block field problem

Write $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, with $t$ named. Work on compact source boxes $tO\times O^n$ with scalar target $K$. Under the project's full resolution assumption, deciding whether a specified ball at zero is covered by finitely many polynomial images already has the full difficulty of the universal–existential field fragment. In the construction every map has the form $c z^q u$, for $q$ a power of $p$, with a single smooth boundary $z=0$ of multiplicity $q$, $c\in K^\times$ fixed, and $u$ a unit on the entire box. The map is smooth on the punctured neighborhood. For the constructed instances coverage of *some* neighborhood of zero and coverage of the specified ball are equivalent. The source conditions are integral boxes; taking all points of a projective compactification can add other images.

## Scalar germs remember horizontal polynomial images

Let $G:O^n\to O^d$ be an integral polynomial map and take $q=p^e>d$. Introduce $z\in tO$, $w\in O^n$ and $v\in O$, and put
\[
 f_G(z,w,v)=z^q\left(1+\sum_{i=1}^d t^i G_i(w)^q+zv\right).
\]
The expression in parentheses is congruent to $1$ modulo $t$. Its value on the divisor can vary with $w$. The derivative in $v$ is $z^{q+1}$, nonzero when $z\ne0$. Restricting the algebraic source to the open on which the parenthesized factor is invertible leaves the entire displayed box and makes the zero divisor exactly $q\{z=0\}$.

For $a\in O^d$ set $y_k(a)=t^{qk}(1+\sum_i t^i a_i^q)$ for $k\ge1$. Then
\[
 a\in G(O^n)
 \quad\Longleftrightarrow\quad
 y_k(a)\in\operatorname{im}f_G\text{ for every }k
 \quad\Longleftrightarrow\quad
 y_k(a)\in\operatorname{im}f_G\text{ for arbitrarily large }k.
\]
For the forward implication take $z=t^k$, $v=0$. Conversely take solutions along an increasing sequence of $k$. Since the factor is a unit, $z=t^kh_k$ with $h_k$ a unit. By compactness pass to a subsequence on which $h_k,w_k$ converge to $h,w$ with $h$ a unit. After division by $t^{qk}$ the term $zv$ tends to zero. The limiting equality is
\[
 1+\sum_i t^i a_i^q=h^q+\sum_i t^i (hG_i(w))^q .
\]
The basis $1,t,\ldots,t^{q-1}$ over $K^q$ first forces $h=1$ and then $a_i=G_i(w)$ for every $i$. The implication also works for a finite union of such images by passing to a fixed map on a subsequence.

For a second polynomial map $H:O^m\to O^d$, inclusion $H(O^m)\subseteq G(O^n)$ is thus equivalent to inclusion of the images of $f_H$ and $f_G$ as germs at zero. Indeed horizontal inclusion gives inclusion everywhere by keeping $z,v$ fixed. Conversely apply the limit test to $y_k(a)$ for each $a\in H(O^m)$. The compactness argument supplies no effective threshold for an individual missing $a$.

## From all truncated rings to compact polynomial surjectivity

The standing resolution input reduces the full named-field two-block decision problem to truth of a two-block sentence in every $R_m=O/t^mO$. The following steps from the latter problem are unconditional. [Field-to-truncation equivalence](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md)

Represent the quotient ideal as $sO$ with $s=tb$ and $0\ne b\in O$. Every positive depth occurs. Lift the universally quantified tuple $x$ and existential tuple to $O$. In the quantifier-free matrix in negation normal form an equality $F=0$ becomes $F=sL$ with integral slack $L$, and an inequality $F\ne0$ becomes $s=tFL$ with integral slack $L$. Indeed the latter says $v(F)<v(s)$. In disjunctive normal form each conjunction of the resulting equalities $E_i=0$ becomes one equation $\sum_i t^i E_i^{Q}=0$, indexing from zero and taking $Q$ a power of $p$ at least the row count. Disjunction becomes multiplication of these packed polynomials, with independent slack variables. Constant truth values can be represented by the equations $0=0$ and $1=0$. The result is one integral polynomial $E(b,x,Y)$.

Thus all-depth truth is equivalent to
\[
 \forall (b,x)\in O^l\ \exists Y\in O^n,\qquad E(b,x,Y)=0 .
\]
In particular adding $b=0$ changes no affirmative answer. For fixed $x$ take nonzero $b$ tending to zero, pass to convergent witnesses in the compact box, and use continuity. Already this statement is equivalent to inclusion of the horizontal images of $H(b,x)=(b,x,0)$ and $G(b,x,Y)=(b,x,E(b,x,Y))$.

There is also a reduction to coverage of the entire horizontal box. Write $u=(b,x)$ and choose $\ell>1$ prime to $p$. Use the finite list $\delta=\eta t^j$ with $\eta\in\mathbb F_p^\times$ and $0\le j<\ell$. The sets $\delta\{s^\ell:s\in O\}$ cover $O$, since every principal unit is an $\ell$th power by Hensel's lemma. Take the maps
\[
 G_\delta(u,Y,s)=\bigl(u,\ \delta(s^\ell+tE(u,Y)^\ell)\bigr).
\]
If $u$ has a witness then their combined last coordinates cover $O$ at $u$. For a bad $u$ they all miss zero. For nonzero $s$ and $E$, the two summands have valuations in different congruence classes modulo $\ell$, and for $s=0$ the second summand is nonzero. Thus their union covers $O^{l+1}$ precisely when the truncated-ring sentence holds at all depths.

## From a horizontal box to actual coverage of a scalar ball

The **outer multiplicity can be fixed at $q=p$**, regardless of input size. Pad the $l+1$ outputs of $G_\delta$ by independent free coordinates to $Q=p^e\ge l+1$. Apply the polynomial bijection $O^Q\to O$, $(a_i)_{i<Q}\mapsto\sum_{i<Q}t^i a_i^Q$. Its inverse groups Laurent coefficients by exponent modulo $Q$ and preserves integrality on both sides. Append $p-2$ independent input/output coordinates to this single output. The resulting horizontal maps cover $O^{p-1}$ exactly under the same condition. Use the scalar charts $f_{G_\delta}$ for these new maps with $q=p$.

If all horizontal vectors are available then these maps cover every scalar $y$ of value $qk$ with $k\ge1$. Write $y=\sum_{i=0}^{q-1}t^i c_i^q$. The valuation classes of the summands are distinct, hence $v(c_0)=k$ and $c_i/c_0\in O$ for all $i$. Take $z=c_0$, $v=0$ and realize the horizontal vector $(c_i/c_0)_{i>0}$. These charts have no nonzero outputs at valuations outside $q\mathbb Z$. If some horizontal vector is missing then $y_k(a)$ for that vector is missed at every sufficiently large $k$.

Finally add the $q-1$ fixed charts $t^r f_{\mathrm{id}}$ for $1\le r<q$, where $\mathrm{id}$ is the identity on $O^{q-1}$. They cover all values of valuation $qk+r$ with $k\ge1$ and only that class modulo $q$. Every chart contains zero. The union covers $t^q O$ exactly in the affirmative case. In the negative case the missed sequence tends to zero, so the union fails to contain any neighborhood of zero. Conversely coverage of a specified ball by these polynomial images has a two-block field sentence: universally quantify a target and existentially require either that it is outside the ball or that a source tuple in one of the boxes maps to it. Integrality and its complement have existential definitions with $t$. This establishes the stated hardness and the two-block upper bound for specified-ball coverage.

## A sufficient condition for a finite angular test and an explicit failure

Consider an integral polynomial unit $u(z_1,\ldots,z_r,w)$ on a rectangular box, with all normal coordinates in $tO$ and $w\in O^n$. Suppose at every $w\in O^n$ some derivative $\partial u(0,w)/\partial w_j$ is nonzero. Compactness gives a uniform upper bound $B$ on the least valuation of these derivatives. For computable integral polynomial coefficients over $\mathbb F_p(t)$, search increasing $B$ by testing all $w$ modulo $t^{B+1}$. Set $N=2B+1$. For $v(z_i)=k_i\ge N$ put $z_i=t^{k_i}h_i$, with $h_i$ units. After dividing $u\prod z_i^{e_i}$ by $t^{\sum e_i k_i}$, its normalized map and its horizontal derivatives agree modulo $t^N$ with those of $A(h,w)=\prod h_i^{e_i}u(0,w)$. Every attained residue class of $A$ modulo $t^N$ is filled by the normalized map. Indeed fix representatives giving the class and vary a horizontal variable with derivative of value at most $B$. The target error has valuation at least $N>2B$, so Hensel gives an exact integral solution. The converse follows by reduction. This supplies a finite angular test independent of the depths on the stated box, even when $p$ divides all $e_i$.

Variation of the unit along the divisor alone gives no such bound. Fix $q=p^e\ge3$ and take $f=z^q(1+t w^q+zv)$. Given any angular precision $N$, choose $J\ge N$ congruent to $2$ modulo $q$ and $k>J$. The value $t^{qk}$ occurs. The value $t^{qk}(1+t^J)$ has the same valuation and the same normalized unit modulo $t^N$, but it never occurs. Reducing a candidate normalized output modulo $t^k$ gives $h^q(1+t w^q)$, whose series can have terms only in exponent classes $0,1$ modulo $q$. This contradiction uses a single chart with a nonconstant unit on the divisor and a smooth map everywhere off the divisor.
