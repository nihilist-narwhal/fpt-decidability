# A terminating descent through a different immediate field

On the [quadratic septic obstruction](SEPTIC_COMPATIBLE_DIMENSION_OBSTRUCTION.md), no algebraic correction over the retained coefficients can coexist with the original upper in a fine-immediate field. Nevertheless **every finite diagram of the witnessed henselization**, even with parameters from the retained henselization, can be carried into some immediate quadratic correction fixing those coefficients. The correction can then be taken down to the lower field for the original lower-parameter tests. There is a general monic-polynomial theorem behind this two-step exit.

## A monic polynomial with reduction independent of the discarded variables

Use a henselian lower field $K$ in the Laurent setup, with fine valuation $v$, $v(t)=1$ the least positive element of its $\mathbb Z$-group, fine residue $\mathbb F_p$, coarsening $w$ by the standard integer subgroup, and $k=Kw\subseteq \mathbb F_p((\tau))$ containing $\mathbb F_p(\tau)$, with induced valuation the ordinary Laurent valuation. Suppose a fine-immediate extension contains coarse units $x$, a nonempty tuple $\mathbf y$ and a possibly empty tuple $\mathbf u$, with all their coarse residues algebraically independent over $k$ in $\mathbb F_p((\tau))$. Write $M=K(x,\mathbf y,\mathbf u)^h$ for the fine henselization. Let $F(X,\mathbf Y,\mathbf U)$ have coarse-integral lower coefficients and be monic of degree $D\ge1$ in $X$. Assume
$$
                    \bar F(X,\mathbf Y,\mathbf U)=g(X,\mathbf U).
$$
In particular the reduction is independent of the variables to be discarded and still monic of degree $D$. Set $A=F(x,\mathbf y,\mathbf u)$ and $H=K(A,\mathbf u)^h$. All degrees and tuple sizes here are unrestricted.

For each finite valued-field diagram from $M$ over $H$ there is a henselian fine-immediate field $H'/H$ of degree at most $D$ in which this diagram is realized, fixing $H$. Moreover $H'=K(r,\mathbf u)^h$ for parameters with independent coarse residues. Thus transcendence degree over $K$ has gone from $1+|\mathbf y|+|\mathbf u|$ down to $1+|\mathbf u|$. Every finite diagram in the replacement with parameters only from $K$ can then be realized in $K$; the remaining parameters can also be released one at a time. The finite extension need not embed in the original upper. The hypotheses concern a particular class of retained fields and witnesses.

## Constructing the new fields and transferring all the tests

Put $L=K(A,\mathbf u)$. The tuple $(\bar A,\bar{\mathbf u})$ is independent since $\bar A=g(\bar x,\bar{\mathbf u})$ is a nonconstant polynomial in the independent $\bar x$. Thus $wL=wK$ and $Lw=k(\bar A,\bar{\mathbf u})$ by taking the Gauss value of polynomials. Choose tuples $\boldsymbol\ell_n\in\mathbb F_p(t)^{|\mathbf y|}$ whose coarse residues approach $\bar{\mathbf y}$ in the ordinary $\tau$-adic valuation. Choose each nonzero with its prescribed residue by the lower copy of $t$.

Over $L$ adjoin a root $r_n$ of $F(X,\boldsymbol\ell_n,\mathbf u)-A$. The reduction $g(X,\bar{\mathbf u})-\bar A$ is irreducible of degree $D$ over $Lw$: over $k(\bar{\mathbf u})$ the polynomial $g(X,\bar{\mathbf u})-Z$ is prime in the two-variable polynomial ring, remains irreducible over the rational function field in $Z$ by Gauss's lemma, and $Z$ here is transcendental. This includes inseparable polynomials. For any prolongation of $w$, $r_n$ is integral, its residue has degree $D$, and the fundamental inequality gives unchanged coarse value group and exactly that residue extension. Identify its residue with $\bar x$ and compose $w$ with the given Laurent valuation on $k(\bar x,\bar{\mathbf u})$. This extends the original fine valuation on $L$ and is fine-immediate, since both residual fine groups are $\mathbb Z$ and both terminal residue fields are $\mathbb F_p$. Fine henselization gives
$$
 H_n=L(r_n)^h=K(r_n,\mathbf u)^h=H(r_n),\qquad [H_n:H]\le D .
$$
Here we identify henselizations by their valued universal property. The first rational field identity uses $A=F(r_n,\boldsymbol\ell_n,\mathbf u)$. For the last equality use that $H(r_n)$ is algebraic over a henselian field, hence henselian. These fields may be taken in different ambient extensions.

For any nonzero polynomial over $K$ on $(x,\mathbf y,\mathbf u)$, divide by a lower coefficient of least coarse value. The resulting residual polynomial is nonzero at the original independent tuple. At $(\bar x,\bar{\boldsymbol\ell}_n,\bar{\mathbf u})$ its value eventually has the same nonzero Laurent leading term by continuity. This preserves both the coarse value and the finer valuation after normalization. The assertion holds simultaneously for any finite list of numerators and denominators. Consequently a nonprincipal ultraproduct of the $H_n$ receives a valued embedding of $K(x,\mathbf y,\mathbf u)$ by $x\mapsto[r_n],\mathbf y\mapsto[\boldsymbol\ell_n],\mathbf u\mapsto[\mathbf u]$. It fixes $L$ diagonally **exactly**, by the defining equation for $r_n$. The embedding extends to $M$ and agrees with the diagonal on $H$ by uniqueness of henselization. Łoś's theorem now gives one $H_n$ satisfying the entire chosen finite diagram over $H$. The ultraproduct is a proof of finite satisfiability; no single $n$ is asserted to realize all diagrams.

For the second step, $K(r_n,\mathbf u)$ has full coarse residue transcendence degree with independent coordinates $(\bar x,\bar{\mathbf u})$. To remove $r_n$ while keeping $\mathbf u$, repeat the residual polynomial approximation with lower Laurent rational functions approaching $\bar x$. A valued embedding into an ultrapower of $K(\mathbf u)^h$ extends over henselization and fixes $K(\mathbf u)^h$. Therefore any specified finite diagram can be realized in the latter field. Repeating this for the coordinates of $\mathbf u$ ends in $K$. At this stage the requirement to fix $A$ is released; it can still be tracked as a variable for any original tests over $K$. This argument does not require an intermediate field to have the singleton $p$-basis of the lower field. Treating such a field as a model of all the standing lower axioms would require a different argument.

## A quadratic choice for the septic, and why it must vary

In the septic example specialize the theorem to $F=X^2+tS^2Y^2$, $x=\xi$, $Y=\eta$, and $\mathbf u=(\phi)$. Keeping $A,\phi$ is equivalent to keeping $U,V$. The upper includes the septic witness because its positive-intercept Hensel root is already in $M$. For each lower Laurent unit $l$ the candidate is
$$
                         r_l^2=A-tS^2l^2 .
$$
Its degree over $H$ is exactly two by the missing coarse residue $\bar\xi$. Any two distinct choices are incompatible in a common fine-immediate extension over $H$: $(r_l-r_{l'})/(S(l-l'))$ would square to $t$. The same obstruction to amalgamation with the original upper follows using $\xi,\eta$. This explains why one must carry a finite diagram across the step rather than retain the entire old upper field.

No finite menu of these quadratic fields handles all later tests at this **same** point, even if each is allowed to choose its own new septic solution. Given labels $l_1,\ldots,l_j$, pick $l_*\in\mathbb F_2(t)$ closer in the Laurent valuation to $\bar\eta$ than any listed residue. Use their lifts in $K$. The original point with $R=\xi$ satisfies the additional lower tests
$$
    v\big((A-R^2)/S^2-tl_*^2\big)>v\big(t(l_i-l_*)^2\big) \qquad(1\le i\le j).
$$
In $H(r_{l_i})$ the left expression is $((r_{l_i}-R)/S)^2+t(l_i-l_*)^2$. The first summand, if nonzero, has even fine value and the second has odd fine value. Their sum cannot have value greater than the latter. These tests defeat all listed fields while keeping the coefficients. The monic theorem still gives another quadratic field for the enlarged diagram and permits the next descent. No computable choice of the relevant field from symbolic input, and no coverage when the discarded variables remain visible in the reduced polynomial, follows from this theorem.

In fact **no finite list of algebraic fine-immediate extensions of $H$, even infinite-degree ones, covers all these diagrams**. For each candidate $I$ its coarse residue embeds canonically into $\mathbb F_2((\tau))$ over $Hw$: its induced value group is the standard $\mathbb Z$, residue field $\mathbb F_2$ and $\tau$ has value one, so standard digits give the embedding. The field $Iw$ is algebraic over $Hw$. Discard any $I$ with no solution of the [quadratic guard](SEPTIC_COMPATIBLE_DIMENSION_OBSTRUCTION.md#the-point-and-the-test), $v(A-R^2)\ge 2v(S)$. For every remaining $I$ choose one $R_0$ satisfying that guard. For any other such $R$, the element $(R-R_0)/S$ is fine-integral. Thus $((A-R^2)/S^2)w$ differs from the corresponding residue for $R_0$ by a square. Its odd Cartier component $\epsilon_I$ in the common Laurent residue field is independent of the choice of $R$. It is algebraic over the full component field of $k(\bar\xi,\bar\phi)$: the residue from which it is extracted is algebraic over $k(\bar\xi^2,\bar\phi)$, and the separability argument in the [dimension lower bound](SEPTIC_COMPATIBLE_DIMENSION_OBSTRUCTION.md#the-lower-bound-for-every-slope) applies. In particular $\epsilon_I\ne\bar\eta$.

For any finite list choose a standard integer $n\ge0$ at least the largest $v_\tau(\bar\eta-\epsilon_I)$. Choose a lower Laurent unit $l_*$ approximating $\bar\eta$ beyond $n$. The original point satisfies $v((A-R^2)/S^2-tl_*^2)>1+2n$. In any listed field the odd component of the residual difference is $\epsilon_I-\bar l_*$ of induced value at most $n$, so some odd digit at exponent at most $1+2n$ survives. The new test fails. Thus one can transfer each finite diagram through a quadratic field, while even an arbitrarily large single algebraic immediate field chosen in advance may be defeated by a single further test.

For the explicit quadratic family this gives an exact coverage criterion. A set of lower Laurent-unit labels covers all finite diagrams if and only if its residues have $\bar\eta$ in their $\tau$-adic closure. Sufficiency is the specialization proof along a sequence from that set. For necessity, the odd component in the field labeled $l$ is $\bar l$; if a ball about $\bar\eta$ misses every label, the same one precision test excludes them all at once.

The earlier [full coarse rank theorem](RESIDUE_CRITERION_FOR_FIXED_COORDINATES.md) already provides unanchored transfer when the visible independent residues give the full dimension in this setting. What is added here is preservation of the prescribed coefficients through a bounded-degree, test-dependent first step, together with a proof that the next step can release them. No result here supplies a coarsening of full residue rank for every witness.

## What changes when a discarded variable survives reduction

On the same independent coarse-unit witnesses, replace $A=x^2+tS^2 y^2$ by $A_0=x^2+t y^2$. Now $\bar A_0=\bar x^2+\tau\bar y^2$ remembers **both** independent components. With $A_0,\mathbf u$ fixed, no algebraic fine-immediate extension of $K(A_0,\mathbf u)^h$ can satisfy even the finite request for integral $X,Y$ with
$$
                           v(A_0-X^2-tY^2)\ge v(S).
$$
Indeed the canonical standard-digit embedding of its coarse residue into $\mathbb F_2((\tau))$ fixes the prescribed residue of $A_0$. The guard forces $\bar X^2+\tau\bar Y^2=\bar A_0$. Uniqueness of the two components gives $\bar X=\bar x,\bar Y=\bar y$. Together with $\bar{\mathbf u}$ these residues exceed the transcendence degree of any field algebraic over the retained field by one. The original point satisfies the equation exactly, and without the demand to retain $A_0$ the underlying lower tests still transfer. This is a fixed-data obstruction even when changing upper fields. It proves the reduction hypothesis of the monic theorem cannot simply be dropped. Other visible reductions can have successful choices of coordinates.

## A necessary and sufficient test for a class of visible reductions

One can let the discarded variables survive reduction and still decide mathematically which of these two outcomes occurs. Keep the monic setup with $q=p^e\ge2$ and degree $q$ in $X$. Suppose the reduced polynomial actually has the form
$$
 g(X,\mathbf Y,\mathbf U)=X^q+\sum_{i=0}^{q-1}\tau^i g_i(\mathbf Y,\mathbf U)^q,\qquad g_i\in k[\mathbf Y,\mathbf U].
$$
The higher-coarse-value perturbation of the polynomial upstairs can still have arbitrary degree in $\mathbf Y,\mathbf U$. For this family the following are equivalent:

1. Every finite diagram of $M$ over $H$ is realizable in some algebraic fine-immediate extension of $H$.
2. Every $g_i$ with $1\le i<q$ is independent of $\mathbf Y$.

When 2 holds, a target of degree at most $q$ suffices in 1. Each such target in the construction admits the same subsequent finite-diagram descent to $K$. There is no restriction on the dependence of $g_0$ on $\mathbf Y$.

**Positive direction.** Use the same lower $\boldsymbol\ell_n$ as before but prescribe the coarse residue of $r_n$ to be
$$
       x_n=\bar x+g_0(\bar{\mathbf y},\bar{\mathbf u})-g_0(\bar{\boldsymbol\ell}_n,\bar{\mathbf u}).
$$
It tends to $\bar x$ in the ordinary Laurent valuation. The identity $g(x_n,\bar{\boldsymbol\ell}_n,\bar{\mathbf u})=\bar A$ is exact by Frobenius and 2. The reduced polynomial $g(X,\bar{\boldsymbol\ell}_n,\bar{\mathbf u})-\bar A$ is monic and irreducible over $k(\bar A,\bar{\mathbf u})$ by the earlier transcendental-parameter argument. This permits the indicated residue identification, gives the full residue degree and unchanged coarse group, and produces $H_n$ as before. Continuity in *both* $x_n$ and $\bar{\boldsymbol\ell}_n$ now preserves the leading terms of every finite list. Since $x_n$ and $\bar{\mathbf u}$ are independent, the subsequent descent works without changing its proof.

**Negative direction.** Put
$$
 r=\operatorname{trdeg}_{k(\bar{\mathbf u})}
          k(\bar{\mathbf u},g_1(\bar{\mathbf y},\bar{\mathbf u}),\ldots,g_{q-1}(\bar{\mathbf y},\bar{\mathbf u})).
$$
If any indicated polynomial depends on $\mathbf Y$, then $r\ge1$ by independence of the residues. In any candidate fine-immediate extension require $X',\mathbf Y'$ coarsely integral and the original equation $F(X',\mathbf Y',\mathbf u)=A$. These are implied by a finite diagram in the fine language: enforce lower fine bounds on the coordinates at their actual fine values, which are standard integers for coarse units. Even a congruence with an error of strictly positive coarse value suffices in place of the exact equation, using a lower scale such as $S$ in this construction.

The canonical standard-digit embedding of the candidate residue into the Laurent field fixes $\bar A,\bar{\mathbf u}$. Uniqueness of its $q$ components in the basis $1,\tau,\ldots,\tau^{q-1}$ forces the residues obtained in the candidate:
$$
   \bar X'+g_0(\bar{\mathbf Y}',\bar{\mathbf u})
       =\bar x+g_0(\bar{\mathbf y},\bar{\mathbf u}),\qquad
   g_i(\bar{\mathbf Y}',\bar{\mathbf u})=g_i(\bar{\mathbf y},\bar{\mathbf u})\quad(i>0).
$$
The first value is transcendental over $k(\bar{\mathbf y},\bar{\mathbf u})$, since $\bar x$ is independent. Along with the other components and $\bar{\mathbf u}$ this forces residue transcendence degree at least $1+|\mathbf u|+r$. The retained field has ordinary transcendence degree only $1+|\mathbf u|$, and algebraic extension cannot increase it. Thus the finite diagram in 1 fails. This lower bound counts how many independent parameters the visible components force. It concerns retaining the specified $A,\mathbf u$; unanchored transfer at this full coarse rank is already available.
