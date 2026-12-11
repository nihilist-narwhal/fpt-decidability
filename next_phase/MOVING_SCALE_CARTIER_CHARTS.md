# Moving the scale and both solution coordinates

Let $K\subset E$ be henselian valued fields of characteristic $p$ with final residue $\mathbb F_p$ and $\mathbb Z$-groups having the same least positive value $v(t)=1$. Assume $K$ is defectless and has $p$-basis $t$. All tests below are quantifier-free valued-field tests over $K$ in the language of rings with valuation comparison. Write $q=p^s$, $s\ge1$, and fix $1\le d<q$. Put

$$A(X,Y)=X^q-X+t^dY^q.$$

**Theorem.** Let $u\in E^\times$ have value rationally independent modulo $vK$, meaning $nv(u)\notin vK$ for each nonzero integer $n$. Suppose $A(x/u,y/u)=b/u$ with $b\in K$. Suppose a marked root $h_0\in E^\times$ satisfies $u=c h_0^{q^e m}$ for $c\in K^\times$, $e\ge0$ and $m\ge1$ prime to $p$. Then every finite diagram of $(u,x,y,h_0)$ over $K$ has a realization in $K$. The conclusion includes the equation, integrality whenever true, and tests on rationally specified earlier roots. For $q=p$ this applies at every finite factorial level. For general $q$, a coherent tower allows enlargement to a level whose $p$-exponent is a multiple of $s$ by extracting the appropriate power of a deeper factorial root, with its prescribed $t$-adjustment.

In particular this transfers all coupled tests in the [one-direction counterexample](ONE_DIRECTION_COUNTEREXAMPLE_REVIEW.md), where the earlier explicit replacement handled arbitrary root tests and existence of an integral solution. The scale moves in the final transfer. Every finite comparison on its value appearing in the diagram is retained. Neither endpoint elementarity nor resolution is used here.

## Two valuation charts after a finite Cartier expansion

Put $X=x/u$, $Y=y/u$, $r=h_0^m$, $z=r^{-1}$, and $b_0=b/c$. Then $A(X,Y)=b_0 z^{q^e}$. Since $1,t,\ldots,t^{q-1}$ is a basis over $K^q$, compute successively

$$b_j=b_{j+1}^q+t^d\epsilon_j^q+C_j,\qquad
C_j=\sum_{i\notin\{0,d\},\;0\le i<q}t^i c_{ji}^q \qquad(0\le j<e).$$

The nonzero summands of $C_j$ have distinct value classes modulo $qvK$. Thus $v(C_j)$, when finite, is in a class other than $0,d$. The same statement holds in $vE$ because division with standard remainder agrees on $vK$.

Subtract $\sum_{j<e} b_{j+1}z^{q^{e-j-1}}$ from $X$ and $\sum_{j<e}\epsilon_jz^{q^{e-j-1}}$ from $Y$, obtaining $X',Y'$. Additivity and telescoping give

$$A(X',Y')=P(z),\qquad
P(Z)=b_e Z+\sum_{j<e} C_j Z^{q^{e-j}}.$$

Every two nonzero monomials of $P(z)$ have distinct values. Equality would put a nonzero integer multiple of $v(z)$ in $vK$. For the same reason each of these values lies outside $vK$. Hence $P(z)$ vanishes precisely when $P$ is the zero polynomial, and a nonzero $P(z)$ cannot have value zero.

**Negative output.** If either input has negative value, then

$$ v(A(X',Y'))=\min\{qv(X'),d+qv(Y')\}<0. $$

Indeed a negative value is at most $-1$, the two terms lie in different classes modulo $qvE$, and the linear term cannot attain the negative minimum. Conversely a negative output requires a negative input. Its value is in class $0$ or $d$. No $C_j z^{q^{e-j}}$ can give this leading class, so $b_e z$ is the unique leading term. In particular one of $X',Y'$ has rationally independent value over $vK$.

Set $z_0=A(X',Y')/b_e$. For $d_j=C_jz_0^{q^{e-j}}/A(X',Y')$, all nonzero $d_j$ have positive value, since $v(z_0)=v(z)$. The element $z/z_0$ reduces to $1$ and solves

$$T+\sum_{j<e}d_jT^{q^{e-j}}=1.$$

Its residual root is simple. Thus the actual $z$, and all of $u,x,y$, belong to $K(X',Y')^h$, where all henselizations are taken compatibly inside $E$. Adjoining $h_0$, an $m$-th root of $1/z$, gives a tame finite extension of that henselization. For the latter assertion one can first take a finite unramified extension splitting the prime-to-$p$ roots of unity. Over that field the radical extension is cyclic of degree dividing $m$, hence tame. Tameness passes to the composite tower and its intermediate fields.

**Positive or zero output.** Both inputs are integral. The quantity $P(z)-t^dY'^q$ has positive value or vanishes. The actual $X'$ is an Artin–Schreier-type root of $T^q-T=P(z)-t^dY'^q$ with a specified residue in $\mathbb F_p$. Its residual derivative is $-1$, so $X'\in K(h_0,Y')^h$. This field contains every original coordinate and $h_0$, whose value is rationally independent modulo $vK$.

## Why each chart transfers

In either chart the point lies in a finite defectless local extension of $K(a,l)^h$, with $v(a)$ rationally independent over $vK$. In the first chart the local extension is tame; in the second its degree is one. If the two generators are algebraically dependent, or their field has rational value rank two over $vK$, the resulting field has no transcendence defect, so existential AKE over $K$ applies. In the remaining case $a,l$ are algebraically independent and the rational value rank is one. Apply the [defectless local projection theorem](MIXED_SURFACES_AND_LOCAL_DEFECT.md#a-defectless-local-projection-suffices) with anchor $a$, free scalar $l$, and the indicated compatible finite local extension. To fit the finite-type formulation, adjoin its finitely many needed generators (including $a,l$) to $K$. Their henselization is a subextension of the same defectless local extension and is again defectless over $K(a,l)^h$. This proves the theorem. Group existential closure in the selected finite replacements follows from Presburger elementarity of $vK\subseteq vE$, as in [the AKE reduction](KUHLMANN_REDUCTION.md).

## Scope of unrestricted guards

* Without marked roots or restrictions on $v(u)$, and for fixed $b\ne0$, the open surface $u\ne0$ is isomorphic to the plane open $A(X,Y)\ne0$, via $u=b/A(X,Y)$, $x=uX$, $y=uY$. Any finite guard pulls back after clearing its nonzero denominators. Conversely the shifts $Y\mapsto Y+c$, $c\in\{0,1\}$, cover the entire plane by such domains. Thus the guarded transfer assertion for all points is equivalent to transfer of two-scalar quantifier-free tests for that embedding.
* Even requiring $v(u)>0$ and integral $x,y$ preserves this equivalence absent the independence requirement. First use the integral and inverse-integral charts in each input to work with $L,M\in\mathcal O$. Set $X=a(1+tL)$ and $Y=atM$, for fixed $a\in K$ sufficiently negative in value that $v(b)-qv(a)>0$ and $v(b)-(q-1)v(a)\ge0$. Then $v(A)=qv(a)$, the scaled coordinates satisfy the box, and the original inputs are recovered by the inverse rational formulas. This particular reduction uses a lower leading value for $u$.
* Free auxiliary variables increase the arity. Arbitrary finite covers add algebraic witnesses and can bring local defect, which the tame radical in the theorem specifically avoids. In contrast, rational auxiliary coordinates with required nonzero denominators add no arity. Given a separating pair of transcendentals, an arbitrary finite separable surface function field can be presented by a primitive-element equation on one additional coordinate over the plane chart after protecting denominators. This shows what allowing *arbitrary* finite covers entails.
* In the language with Cartier functions, even guards on one free scalar can address arbitrary finite tuples. Pack $z_0,\dots,z_{n-1}$ into $Y=\sum_{i<n}t^i z_i^Q$ for a $p$-power $Q\ge n$ and use the unique $Q$-Cartier coordinates to decode. This applies to the moving surface even with a value-independent scale and integral coordinates, if $b\ne0$ and $E$ has a new value. Work in the integral or inverse-integral charts of the packed inputs. Choose $X$ of sufficiently negative rationally independent value (one may add any value in $vK$ to a new negative value). Then $Y$ is integral, $v(A)=qv(X)$, and $u=b/A$, $x=uX$, $y=uY$ meet the integral box and give a value-independent scale. Cartier guards on $y/u$ now test the original tuple. In the plain valued-field language the graphs of these inverse coordinate functions require existential witnesses. The encoded tuple may have transcendence degree $n$ while $K(Y)$ has transcendence degree one. Moving all its components cannot be justified by adjoining a finite cover of $K(Y)$.

A next geometric test is a three-input additive row with three distinct leading residue classes. The same Cartier argument still exposes one value-independent normalized input on the negative chart. Two free scalars can remain after retaining it. The two-generator local projection theorem used above handles one free scalar. Studying one prescribed joint valuation condition on the remaining pair at a time would test this increase in dimension without already quantifying over all polynomials and all arities.
