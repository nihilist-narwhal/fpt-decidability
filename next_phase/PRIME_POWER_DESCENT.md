# A terminating degree descent in every characteristic

> **Subsequent extension.** The prime-power proof now supplies the equal-order case of an induction for arbitrary zero and pole multiplicities, including coefficients varying in higher dimension. [Proof and scope](ARTIN_SCHREIER_DIMENSION_CHECKPOINT.md)

Let p be any prime and let $q=p^r$, $r\ge1$. Consider the following affine equation in three scalars:
$$
 y^p-y=b\bigl(z+D(U)z^{q+1}\bigr)+c. \tag{1}
$$
Here $D\ne0$ is rational in U over the embedded coefficient field $k=\mathbb F_p(t)$, and c belongs to the lower field K with $w(c)\ge0$. Work in the fine-immediate henselian setup of the [four-pole proof](FOURTH_POWER_DESCENT.md), in characteristic p. The coarse residue fields embed compatibly in $\mathbb F_p((t))$, w is trivial on k, and $u=\bar U$ is transcendental over Kw. Assume monomial representatives $s^\gamma\in K$ for the coarse values used, with divisible exponent group and compatible roots. Take b a monomial of negative coarse value, possibly with sign. Rational powers with p-power denominator of a signed monomial are read using the unique such roots. These hypotheses in particular hold in the indicated rational-exponent Hahn setup. Write v for the fine valuation.

**Claim.** For every such witness, either one obtains a terminal chart, or an invertible rational change of variables over $K(U)$ returns exactly (1) with the degree of nonconstant D divided by $q^2$. Thus every branch terminates, for every r. In the nonconstant terminal cases two scalars over K suffice to contain the original point in their fine henselization. The constant case uses a curve and one further scalar. Under the lower curve-transfer hypothesis used by the project, all finite mixed valued-field tests of the original point consequently transfer. The algebraic changes and their termination do not require this last hypothesis.

## Two lifting observations

* A simple coarse root at the actual residue recovers the original coordinate in the fine henselization of the field of retained scalars. Its residue field is henselian for the induced t-adic valuation and dense in $\mathbb F_p((t))$. By t-adic approximation and Hensel uniqueness it contains every separable algebraic root in that completion. Coarse Hensel then gives the specified original root. It suffices for a normalized equation to have integral coefficients after clearing denominators which are units at that residue.
* Suppose $G\in k(X)$, its X-derivative vanishes, and G(u) is a pth power in the upper coarse residue field. Then $G\in k(X)^p$. Indeed $G\in k(X^p)$ and has a unique expression $\sum_{j=0}^{p-1}t^j P_j(X)^p$ with $P_j\in k(X)$. The powers $1,t,\ldots,t^{p-1}$ are independent over the pth powers of $\mathbb F_p((t))$ by their t-adic values modulo p. Evaluation shows $P_j(u)=0$ for $j>0$, and transcendence gives the rational identities $P_j=0$.

## First group of r root extractions

If D is constant, the curve in y,z is defined over K, and its point field has transcendence degree at most one. Use the terminal argument below. Otherwise D(U) and every nonzero diagonal rational function used below are coarse units.

If $z=0$, retain U,y. If $w(z)\ne0$, retain U,y and write z as a K-scale times a unit. Divide the equation $z+D(U)z^{q+1}=(y^p-y-c)/b$ by its dominant monomial scale. For $w(z)>0$ the linear term survives, and for $w(z)<0$ the term of degree $q+1$ survives. Both have nonzero derivative at the unit root. If z is a unit and $1+D(u)\bar z^q\ne0$, the derivative in z again supplies the root. These tests apply afresh after each reset.

For the remaining unit branch write $D=G^m$, initially $m=1$, and suppose $m=p^i\mid q$. Put
$$
 h=q/m,\qquad d=1+G(U)z^h.
$$
Then $1+D(U)z^q=d^m$, so $\bar d=0$. If $d=0$ then $y^p-y=c$ recovers y by a simple root over U,z. Otherwise (1) gives
$$
 z=(y^p-y-c)/(b d^m).
$$
Thus when $G'(u)\ne0$, retaining y,d recovers z rationally and then U by the simple equation $G(U)=(d-1)/z^h$. If $m<q$, h is divisible by p and $G(u)=-1/\bar z^h$ is a pth power. When the derivative vanishes, transcendence gives $G'=0$ identically, and the lifting observation gives an exact rational pth root for G. Replace m by pm. The same zero-residue condition holds for the new d since its pth power is the old d. In at most r extractions one either terminates or has $D=G^q$.

## Second group of r root extractions

Fix this G and set $d=1+G(U)z$. Handle $d=0$ as before. Now $w(d)>0$ and the right side of (1) is $(b/G)(d^{q+1}-d^q)+c$, writing $G=G(U)$ in evaluated expressions. At stage $m=p^i$ we have a rational function J with $G=J^m$ (initially $m=1, J=G$) and a shifted variable $y_i$ satisfying
$$
 y_i^p-y_i=(b/G)d^{q+1}-(b/G)^{1/m}d^{q/m}+c. \tag{2}
$$
All indicated roots are exact in $K(U)$. Suppose $m<q$, so $h=q/m$ is divisible by p. Write $d=eV$ for a K-monomial e of its coarse value. Then V is a unit. The high and low exponent terms on the right have respective monomial scales
$$
 H=b e^{q+1},\qquad L=b^{1/m}e^h.
$$
Their coefficients after removing these scales are $V^{q+1}/G$ and $-V^h/J$, both units at the witness.

1. If both scales are integral, (2) recovers the actual $y_i$ over U,d by its monic equation with derivative $-1$.
2. If $w(H)\le w(L)$ and $w(H)<0$, retain U,$y_i$ and divide by H. On reduction the derivative in V of the high term is nonzero, and that of the low term vanishes, including at a tie. The constant $(y_i^p-y_i-c)/H$ is integral by (2), even if the terms cancel. Recover V and d.
3. If $w(L)<w(H)$ and $w(L)<0$, retain d,$y_i$ if the derivative $J'(u)$ is nonzero. Dividing by L gives a residual equation in U with right side $-\bar V^h/J(u)$ and nonzero derivative, so U is recovered. Otherwise $J'=0$. The negative low term dominates uniquely, so $p w(y_i)=w(L)$. The pth root of L is in K. On reducing (2) divided by L we obtain
$$
 \overline{(y_i/L^{1/p})}^{\,p}=-\bar V^h/J(u).
$$
Thus J(u) is a pth power, and the lifting observation forces J itself to be a rational pth power. We may replace m by pm. Set $y_{i+1}=y_i+(b/G)^{1/(pm)}d^{q/(pm)}$. Its Artin–Schreier difference cancels the old low term and gives exactly (2) at the new stage.

Each terminal chart reconstructs $z=(d-1)/G$ and the original y by undoing the shifts. This group also takes at most r extractions. A branch that survives has $m=q$, $G=J^q$, and **$D=J^{q^2}$** over the original coefficient field.

## Returning to the identical equation

In (2) at $m=q$ put
$$
 a=b^{(q-1)/q^2},\qquad z'=a d/J(U),\qquad y'=y_r,\qquad
 b'=-b^{1/q^2},\qquad D'=-J.
$$
Then $b'a=-b^{1/q}$ and $b'(-1)a^{q+1}=b$. Consequently
$$
 y'^p-y'=b'\bigl(z'+D'(U)z'^{q+1}\bigr)+c .
$$
U and c stay fixed, the new b is still a signed monomial of negative value, and the new D belongs to k(X). The inverse recovers $d=Jz'/a$, then z, then y by subtracting the displayed shifts. All transformations can therefore carry the original coordinates and exact equations as well as side conditions.

For $n=\max(\deg\operatorname{num}D,\deg\operatorname{den}D)>0$ in lowest terms, taking a $q^2$th root gives exactly $n/q^2$. At most $\lfloor \log_{q^2}n\rfloor$ resets can occur. Between resets the two groups of r tests have a fixed finite bound. A nonconstant surviving coefficient would have degree at least $q^2$, so the process terminates. For constant D take $H_0=K(z,y)^{h_v}$, of transcendence degree at most one. One-scalar specialization over $H_0$ followed by the lower curve theorem transfers the finite tests in $H_0(U)^{h_v}$. For the nonconstant terminal charts use the two-generator conclusion of the same [finite-test argument](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md).

For fixed U and nonzero bD(U), the smooth projective Artin–Schreier fiber has genus $(p-1)q/2$ by the single-pole genus formula (the pole has order $q+1$, prime to p). Thus the clean family has unbounded fiber genus even for one fixed prime. It still has only the two indicated powers of z, a constant c, one visible coefficient parameter, and specified scales. The reduction from moving pole collisions to this clean form is proved for the [characteristic-two four-pole surface](FOURTH_POWER_DESCENT.md). No analogous reduction for arbitrary surfaces is assumed here.

In fact the clean curves are geometrically isotrivial. Over an algebraic closure write their right side as $A z^{q+1}+Bz+c$, with $A\ne0$. Translate z by a root $v$ of $A^q v^{q^2}+Av+B^q=0$. Modulo expressions $h^p-h$, the term $Avz^q$ becomes $(Av)^{1/q}z$. The resulting linear coefficient $Av^q+B+(Av)^{1/q}$ vanishes by the equation for v. Remove the constant by an Artin–Schreier shift and rescale z. All the resulting geometric curves have equation $y^p-y=z^{q+1}$ for fixed p,q. The descent above works over the original valued fields, where these geometric changes need not be available. A next test in characteristic two is to keep a further independent cubic coefficient alongside the quintic and ask whether a stalled branch forces both coefficients to simplify.
