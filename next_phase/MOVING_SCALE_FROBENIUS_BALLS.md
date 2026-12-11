# A simultaneous approximation theorem with a movable value direction

Let $K\subset E$ be as in [the moving-scale theorem](MOVING_SCALE_CARTIER_CHARTS.md). This argument only needs $K$ henselian with $p$-basis $t$, final residue $\mathbb F_p$ in both fields, and fine $\mathbb Z$-groups with least positive $v(t)=1$. Let $J\subseteq\{0,\dots,p-1\}$, and fix rational functions $f,c,g_d,k_d\in K(S)$ for $d\in J$. Use points where the chosen denominators are nonzero. Take $k_d\ne0$; a zero radius parameter simply fixes its input to $g_d$ and can be eliminated. Allow $c=0$, interpreting the output condition as equality.

**Theorem.** Suppose $s\in E^\times$ has value rationally independent modulo $vK$. If the following conditions hold in $E$, they have a simultaneous realization in $K$, together with every prescribed finite quantifier-free valued-field condition on $s$ alone:

$$
v(Y_d-g_d(s))\ge v(k_d(s))\quad(d\in J),\qquad
v\left(f(s)-\sum_{d\in J} t^dY_d^p\right)\ge v(c(s)).
$$

Each input radius may instead be omitted. A strict inequality against a finite radius becomes a closed inequality by multiplying its scale by $t$. No bound on degrees or on absolute precision is required.

**Proof.** Translate off each center, subtracting its output from $f$. Multiply by a common nonzero denominator raised to the $p$th power, scaling the inputs and their radii by that denominator and the output radius by its $p$th power. We may now take $f$ polynomial. The radii may remain rational functions.

For each coefficient of $S^i$ with $p\mid i$, write its unique expression $\sum_{h<p} t^h a_{ih}^p$. For $d\in J$ move its contribution into the $d$th input if $v(a_{id}s^{i/p})\ge v(k_d(s))$, or whenever the input is unrestricted. This shifts each input by a member of its allowed ball. Denote the polynomial left after the shifts by $P$. A nonzero coefficient at a $p$-divisible exponent has a unique least remaining Cartier slot. Its value class is the slot index $h$. If $h\in J$, this particular term was rejected, so at $s$ its output value is strictly below $h+p v(k_h(s))$.

Every nonzero univariate polynomial evaluated at $s$ has a unique least monomial. This follows from the rational independence of $v(s)$ modulo $vK$. Its value is consequently affine in $v(s)$ once that monomial is selected. Record finitely many linear constraints selecting those monomials for $P$, the rational functions of the conditions, and the ordinary polynomial tests on $s$. Record the required comparisons, including those used in the shifts. Conditions which are polynomial identities at transcendental $s$ hold identically. By Presburger elementarity we can choose a lower value $\alpha$ reproducing all these finite constraints, together with any of the congruences used below.

If $P=0$, or if $v(P(s))\ge v(c(s))$, take an $s'$ of value $\alpha$ and all shifted inputs zero. Otherwise the requested approximation forces a shifted output term to attain $v(P(s))$. Different input slots have different value classes modulo $p$, so precisely one slot $d\in J$ can do so. If that input is bounded, its lower bound gives $v(P(s))\ge d+p v(k_d(s))$. Let $a_iS^i$ be the least monomial of $P$ at $s$. If $p\mid i$, its coefficient's least remaining slot must be $d$ by the required congruence. The rejection inequality above contradicts the input bound; in an unrestricted slot such a term was already removed. Therefore $p\nmid i$.

Include $v(a_i)+i\alpha\equiv d\pmod p$ and the input-bound comparison in the lower choice. Take $s_0\in K$ of value $\alpha$. Choose $h\in K$ of value $(v(P(s_0))-d)/p$, with $t^dh^p/P(s_0)$ reducing to one. The residue can be arranged by multiplying $h$ by an element of $\mathbb F_p^\times$. The polynomial

$$\frac{P(s_0 W)-t^d h^p}{P(s_0)}$$

is integral with reduction $W^i-1$. The root $1$ is simple since $p\nmid i$. Lift it by Hensel and put $s'=s_0W$. The shifted input in slot $d$ can now be $h$, with all other shifted inputs zero. This yields exact equality and respects every input bound. The value of $s'$ is $\alpha$, so the previously selected least monomials and all prescribed guards on $s$ hold; undo all shifts and scalings.

The available guards on the free inputs here are separate balls with rational centers and radii over the scale. Requiring arbitrary joint polynomial conditions on them leads back to the [arity problem](MOVING_SCALE_CARTIER_CHARTS.md#the-precise-number-of-free-coordinates-in-longer-rows). The proof uses that exponents outside $p\mathbb Z$ have separable leading derivative. Direct substitution of $p^s$ for $p$ would also leave exponents divisible by $p$ but not $p^s$ and requires further work.
