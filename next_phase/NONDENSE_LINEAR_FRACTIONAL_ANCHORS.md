# One ratio of linear forms suffices as soon as the smooth diagram transfers

Let $(K,v)$ be a nontrivially valued henselian defectless field, $E/K$ henselian and fine-immediate. Let $P$ be a generic $E$-point of a smooth integral affine $K$-variety $V$ of dimension $d\ge2$, with displayed affine coordinates. Restrict to an open chart on which $d$ of those coordinates form an étale map. Write $z,w$ for **any two** of the chosen coordinates. Let $D$ be a finite conjunction of polynomial identities, nonvanishings and valuation comparisons over $K$ true at $P$, including membership in this chart. Rational tests can be used on their domains. The restriction to the generic locus matters: extra equations true at $P$ hold identically on $V$. For a general tuple take its smooth generic locus and include its equations and chart conditions.

The following are equivalent for this fixed diagram.

1. The diagram has a point in $K$ on the chart.
2. For some $z_0,w_0,c\in K$, $c\ne0$, the separating rational coordinate
   $$m=(z-z_0)/(w-w_0+c)$$
   is defined at $P$, and $D$ has a realization $Y$ in $K(m(P))^h\subset E$ with $m(Y)=m(P)$ and the denominator nonzero.
3. There is some single rational coordinate $f$, defined at $P$, for which $D$ has such a realization in $K(f(P))^h$.

The numerator and denominator in (2) have degree one in the displayed inputs. With the other étale coordinates fixed, replacing $z$ by $m$ is birational with inverse $z=z_0+m(w-w_0+c)$. The statement is pointwise in the finite diagram. Its proof never requires $K$ to be dense in $E$.

## From a lower center to the slope

Let $C\in V(K)$ satisfy $D$ on the chart. Put $z_0=z(C), w_0=w(C)$. Around $C$ every nonzero finite test keeps its leading term on a sufficiently small valuation neighborhood, and the identities hold on the variety. There is a radius $\gamma\in vK$ such that, over any henselian intermediate field, changing just $z(C)$ by an element of value greater than $\gamma$ and keeping the other étale parameters at $C$ has a lift satisfying $D$. To see uniformity, use a standard étale presentation at $C$ (shrinking around $C$), with simple polynomial root at the center and the other coordinates rational there. Clear denominators and rescale integrally. Polynomial continuity at the lower center bounds the finitely many coefficients and denominators. A sufficiently close parameter value leaves the derivative value unchanged and makes the equation error arbitrarily small. The simple-root Hensel estimate gives the required close lift in the field containing that value. All bounds involve only lower constants. This is local at $C$, which need not be close to $P$.

The two differences $z(P)-z_0,w(P)-w_0$ are nonzero by independence. Write their values as $a,b\in vK$. Choose $c$ with $v(c)>b$ and $v(c)+a-b>\gamma$. Then $v(m(P))=a-b$, independently of any further increase of $v(c)$. In the henselian field $K(m(P))^h$ prescribe
$$
          w(Y)=w_0,\qquad z(Y)=z_0+c m(P)
$$
and keep the remaining étale coordinates of $C$. The lift exists by the preceding estimate and satisfies $D$. Its denominator equals $c$, so the slope is exactly the original one. The change of parameters above also proves $dm\ne0$ and $m(P)$ is transcendental over $K$. Thus the witness has transcendence degree exactly one.

For (3) implies (1), the one-generator immediate rational field $K(u)$ with $u=f(P)$ realizes every finite list of its polynomial value tests over $K$ in $K$. For transcendental $u$ this is the [scalar root-distance lemma](CHARACTER_DIRECTION_DESCENT.md#a-scalar-approximation-fact), and an algebraic $u$ already belongs to $K$. Finite satisfiability of the valued diagram gives a valued $K$-embedding of $K(u)$ into an elementary extension of $K$. Henselianity extends it to the chosen henselization. A witness to $D$ there thus gives a witness in $K$ by elementarity. This proof of (3) implies (1) does not require retaining the value of $f$ once one descends to $K$.

## Consequence for the search

A nondense immediate pair with a finite smooth chart diagram defeating **every** separating anchor in its own henselization would already exhibit a failure of existential transfer for that pair. If that diagram transfers, translated slopes from any one étale pair cover it pointwise. Finding a suitable lower center by assumption is circular as a proof of transfer. The gap is finding a successful slope or another certificate from the equations and the upper witness alone.

The slope construction can use a denominator with very different values at $P$ and $Y$. Requiring the replacement to retain the leading term of a chosen denominator adds a further test depending on the choice. [A sharp family in every dimension](UNBOUNDED_POLYNOMIAL_ANCHOR_DEGREE.md) shows why this freedom can be necessary even when every finite lower diagram transfers.
