# A uniform length bound for simultaneous Laurent Artin–Schreier pencils

Work in $K=\mathbb F_p((t))$, with $v(t)=1$. Consider the [finite-representative test](FINITE_VALUATION_REPRESENTATIVES_AND_ARITHMETIC.md). A parameter set covers all levels $0,\ldots,N$ and is *thin* there if any two selected elements of the same value $n$ differ by value strictly greater than $2n$.

Fix finitely many finite Laurent supports $I_j\subset\mathbb Z$ and powers $q_j=p^{e_j}>1$. Allow all coefficients and the drifts $a_j$ to vary arbitrarily in $K$. The following selector has a uniform length bound:
$$
 S(s)\iff s\ne0\ \land\ \bigwedge_j \exists y_j\in K\quad
       y_j^{q_j}-a_jy_j=F_j(s),\qquad F_j(s)=\sum_{i\in I_j}b_{ji}s^i.
$$
Each row has its own unrestricted root, and all rows use the same representative $s$. Put
$$
 M_j=\left|\{0\}\cup\{i/q_j^h : 0\ne i\in I_j,\ h\ge0,\ q_j^h\mid i\}\right|.
$$
Then **$N\le\sum_j(2M_j-1)$**. A further quantifier-free restriction on $s$ adds at most the sum of the degrees of the polynomials in its atoms to this bound. The bound concerns consecutive covered levels. Some isolated levels may have additional lifts or obstructions. No bound on coefficient valuations or digit lengths is assumed.

## Normalizing imperfect coefficients

Write $q=q_j$, $a=a_j$ within one row. If $i\ne0$ is divisible by $q$, expand its coefficient uniquely as $b_0^q+\sum_{r=1}^{q-1}t^r b_r^q$. Subtract
$$
 (b_0s^{i/q})^q-a b_0s^{i/q}
$$
from the right side and translate the root by $-b_0s^{i/q}$. The coefficient remaining at $i$, if nonzero, has value outside $q\mathbb Z$, because the components have distinct values modulo $q$. The carried coefficient $a b_0$ enters exponent $i/q$. Process larger powers of $q$ dividing the exponents first, combining all carries before processing an exponent. Only the exponents counted by $M_j$ occur; this works for poles as well as zeros.

For $a\ne0$ put $C=qv(a)/(q-1)$. Normalize the constant as follows. While its lowest value $m$ is below $C$ and divisible by $q$, cancel its leading term with $(ct^{m/q})^q-a c t^{m/q}$, taking $c\in\mathbb F_p$ equal to its leading coefficient. The drift term has value strictly larger than $m$. The integer value of the constant strictly increases, so this stops in the standard Laurent field. The resulting constant has value at least $C$, or value outside $q\mathbb Z$. This external normalization proves the bound even when its number of steps varies with the parameters. For $a=0$, discard the constant's entire $q$th-power component in its basis expansion. Any remaining constant again has value outside $q\mathbb Z$.

## Counting bad levels before choosing one simultaneous move

For $a\ne0$, if $v(y^q-ay)<C$ then $v(y^q-ay)=qv(y)$. Indeed at $v(y)=v(a)/(q-1)$ both terms have value $C$, and above this threshold both have larger value. Conversely every $e$ with $v(e)>C$ has a root: for $e\ne0$ substitute $y=(-e/a)z$ and divide by $e$; the reduction is $z-1$ at the unit root. For $a=0$ every nonzero output value belongs to $q\mathbb Z$.

Let $m\le M_j$ be the number of nonzero terms of the normalized polynomial. An empty row is vacuous. For $m>0$ their minimum value on the shell of value $n$ is the lower envelope of $m$ distinct-slope affine functions $v(b_i)+in$. There are at most $m-1$ levels where the minimum ties. On an open segment with one minimizing exponent, restrict to the subinterval where its value is strictly below $C$ (the whole segment for $a=0$). If $q\mid i$, including $i=0$, the normalization rules out a root at every integer in this subinterval. If $q\nmid i$, two consecutive integer levels cannot both give values in $q\mathbb Z$. Coverage of **every** level in $[0,N]$ therefore permits at most one integer of this open subinterval in $[0,N]$. There are at most $m$ such segments. Thus at most $2m-1$ covered levels in $[0,N]$ have minimum strictly below $C$. For a nonzero pure-power row the same count applies to *all* levels and already proves the bound.

In the other case, outside the union of the counted levels, every nonvacuous row has minimum at least its own $C_j$. For any representative $s$ there put $s'=s(1+t)$. Every monomial of $F_j$ changes by a quantity of value strictly greater than $C_j$, since $(1+t)^i$ has residue one, also for negative $i$. Each row absorbs its difference independently by the preceding lifting observation. The same $s'$ works in all rows. At $n\ge1$ one has $v(s'-s)=n+1\le2n$. Each positive level of a thin interval must consequently have been counted. For the additional quantifier-free condition exclude the finitely many values of nonzero algebraic roots of its nonzero atom polynomials. Elsewhere that condition is constant on the shell by factorization.

## A single-shell move when the leading exponent is prime to p

For the ordinary Artin–Schreier row $y^p-y=F(s)$ there is also a test that needs no neighboring successful shells. Ignore the constant, and suppose a nonconstant term of exponent $i$ prime to $p$ is uniquely least among nonconstant terms at $s$, of value $b$. Then $v(s F'(s))=b$. Pick $d\in K$ with
$$
 1\le m=v(d^p-d)-b\le p+1 .
$$
Such a $d$ exists since negative multiples of $p$ and all positive integers occur as Artin–Schreier values. In $F(s(1+t^m Z))-F(s)$ the linear coefficient has value $b+m$ and the terms of order at least two have value at least $b+2m$. For negative powers clear the denominator $(1+t^mZ)^k$, which reduces to one; the same linear reduction follows from the binomial expansion modulo $t^{2m}$. After division by a scale of value $b+m$ the equation equating the difference to $d^p-d$ has a simple nonzero residue root. Hensel supplies $Z$ of value zero. Hence every point moves horizontally by distance of value $n+m$ with root translated by $d$. This excludes thinness of that shell for $n\ge p+1$.

## Coupled additive auxiliaries seeing one common monomial

There is a different argument for rows that share root variables. Suppose all dependence on $s$ enters through $s^d\in C$ for a fixed nonzero integer $d$, where $C$ is any affine coset of an additive subgroup of $K$. This includes arbitrary simultaneous inhomogeneous additive equations in $s^d$ and shared existential variables with an affine additive domain: projection of their solution set is empty or an affine additive coset. Here the coefficients may again vary.

Write $d=p^r e$ with $p\nmid e$. For $d>0$ suppose the three levels $n,n+1,n+2$ have representatives. The difference of the $d$th powers of the last two has value $d(n+1)$. Add it to $s_n^d$: the result stays in $C$. Its ratio to $s_n^d$ is $1+z^{p^r}$ with $v(z)=e$, because all the summands are $p^r$th powers. Lift the principal $e$th root $u$ of $1+z$. Then $s_nu$ has its $d$th power in $C$ and $v(s_nu-s_n)=n+e$. For $d<0$ use the representatives at $n-1,n-2$ instead, so the difference has value $d(n-1)$; the principal root for the negative exponent is obtained by inversion and the same distance is $n+|e|$. Thus a long interval fails thinness even for coupled roots, without any Laurent coefficient normalization. For example $N\ge |e|+2$ always suffices to force failure by choosing a level with the two required neighbors. This coset argument does not cover arbitrary coupled polynomial curves in several different powers of $s$.
