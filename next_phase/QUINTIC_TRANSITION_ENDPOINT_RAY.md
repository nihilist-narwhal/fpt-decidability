# The interior of the transition endpoint ray

On the endpoint $x=3/32$ in the [transition rectangle](QUINTIC_TRANSITION_RECTANGLE.md), consider $47/64<k_{\rm old}<73/96$, where $k_{\rm old}$ is the value of its last fiber variable. Every point on this open ray transfers under the same lower-field input. The earlier charts already handle the complementary boundaries of this ray. This proof uses the rational identities of the [small transition chart](QUINTIC_TRANSITION_SMALL_X.md).

## Eliminating the auxiliary equation

In this note measure values in units of $1/64$ of the transition valuation, writing $s^a$ for a lower monomial of value $a$. In the earlier rectangle's notation the competing pure-parameter terms on the open ray are $D^3 X_{\rm old}^{17}$ and $D^{3/2}X_{\rm old}$. Their simple parameter derivative succeeds unless the unit $X=X_{\rm old}/s^6$ has residue one. Put $A=X+1$ of positive value. The definitions $P_0,L,V,J,Z$ are exactly those in the small transition chart. In the present units $L=s^{35}V$, $P_0=s^{20}X^{-2}$, $J=s^{10}X^{-1}Z$, and
$$
                      0<v=w(V)=64k_{\rm old}-47<5/3 .
$$
Indeed the identity for $FL$ in that note has first term strictly lowest in this range. Its auxiliary equation now becomes
$$
 V^2=X+f(X)Z+R_0,\qquad
 f(X)=X^{-7}/(1+s^{30}X^5),\qquad R_0=X(FL+P_0/F).
$$
Here $F=1+s^{-30}X^{-5}$ and $w(R_0)\ge5+v$. The equation solves for $Z$ rationally and shows $\bar Z=1$, so the prescribed normalization really has $w(J)=10$.

After the square shifts in that note, only the following pair can have pole weight exceeding 75:
$$
 s^{-90}X^{-7}(1+s^{30}X^5)(Z^3+Z),\qquad s^{-85}X^{-4}V.       \tag{1}
$$
For explicit bounds the earlier three candidates have weights $90,90,85-v$. The perturbed cubic has weight 70, the two linear shifts at most 50, the residual terms $CLJ,CLJ^2$ at most 75, the other quadratic at most 20, and the constant square shift and the remaining lower terms at most 50. These are uniform bounds after substituting any integral $Z,V$ and unit $X$; denominators other than powers of $X$ were normalized to units.

Replace $Z$ in (1) by $Z_c=X^7(X+V^2)$. The perturbation has value at least $5+v$, and $Z_c+1=A^8+X^7 V^2$ has positive value. Thus in the expansion of $Z^3+Z$ the linear error is multiplied by $(Z_c+1)^2$ and has value strictly above $5+v$. Quadratic and cubic errors also have value strictly above $5+v$. The factor $s^{30}X^5$ costs more than $5+v$. The resulting significant polynomial before AS reduction is
$$
 X^{-7}(Z_c^3+Z_c)=X^{17}+X+X^{16}V^2+X^{15}V^4+X^{14}V^6+V^2 .
$$
Write $X^{17}+X=A^{16}+A^{17}$ and $X^{15}V^4=X^{14}V^4+A X^{14}V^4$. Every term apart from $A^{17}+A X^{14}V^4$ is a square, and its square root after scaling by $s^{-90}$ has pole weight at most 45. Thus the three remaining candidates are
$$
          s^{-90}A^{17},\qquad s^{-90}A X^{14}V^4,\qquad s^{-85} X^{-4}V . \tag{2}
$$
If the last term leads or ties, its normalized $V$-derivative is nonzero and both competitors have zero $V$-derivative. If just one of the first two leads, its normalized $A$-derivative is nonzero. This includes $A=0$ by retaining $A$ and the ordinate. Failure therefore requires $t=w(A)=v/4$, $13t<5$, and $X^3V/A^4$ of residue one, by the tied $A$-derivative. All the estimates used to pass to (2) hold as positive normalized congruences for rational functions in the unit variables; they preserve these reduced derivatives.

## A second two-term balance

Let $G=1+X^3 V/A^4$ of positive value $g$, allowing zero $G$. The sum of the first two terms of (2) is exactly
$$
             s^{-90}A^{17}(A+XG^2)^2
                =s^{-90}(A^{19}+A^{17}X^2G^4).
$$
The last term becomes $s^{-85}A^4X^{-8}(1+A)(1+G)$. Remove its constant square part $s^{-85}A^4X^{-8}$ by an AS shift. The remaining equation has right side
$$
 s^{-90}(A^{19}+A^{17}X^2G^4)+s^{-85}A^4X^{-8}(A+XG)+\mathcal E. \tag{3}
$$
Every coefficient of $\mathcal E$ as a polynomial in $G$ has value strictly above $-85+5t$, uniformly after normalizing $A$ at $t$. To see this stronger estimate, $X=1+A$ is independent of $G$. The coefficients in $V=A^4 X^{-3}(1+G)$ have value at least $4t$ and those in $Z_c+1=A^8(A+XG^2)$ at least $8t$. Coefficients of $Z-Z_c$ have value at least $5+4t$ by the explicit equation. Hence the cubic's linear errors have weight as valuations at least $-90+5+20t$, and the squared errors at least $-90+10+8t$. All exceed $-85+5t$ since $0<t<5/13$. Terms previously bounded by pole weight 75 obey the same coefficient bound upon these substitutions. The square roots removed have pole weight at most 45. These estimates hold as regular expressions in normalized $A$ and integral $G$, which also permits the final change of variables.

If $G=0$ the coordinates are rational in $A$ and the current ordinate. Otherwise:

- If $g<t/2$, only the terms of exponents $(17,4)$ and $(4,1)$ in $(A,G)$ can lead. The former has simple normalized $A$-derivative and the latter simple normalized $G$-derivative. At a tie the former has zero $G$-derivative.
- If $g>t/2$ and $13t+3g\ge5$, fix $A$ and move *all* $G$-independent terms to the known side. The linear $G$ term of (3) leads or ties the quartic. Every $G$-dependent error is strictly above this linear term by the coefficient bound. Its derivative is simple, even at equality. If $13t+3g<5$, then $14t<5$. Therefore the pure $A^{19}$ term is strictly below the pure $A^5$ term and the quartic. Only $A^{19}$ and the term with $A^4G$ can lead, and again the corresponding normalized derivative is simple.

## At $g=t/2$

Put $D_1=A+XG^2$, so $w(D_1)\ge t$ and
$$
 A=(D_1+G^2)/(1+G^2).
$$
Use this rational inverse and remove a square from the main term in (3). The exact two replacements for $s^{-90}A^{17}D_1^2$ are
$$
 s^{-90} A^{16} D_1^3/(1+G^2),\qquad s^{-45} A^8 D_1 G/(1+G).
$$
Indeed $G^2/(1+G^2)$ is a square. The second replacement has pole weight at most 45. Among the lower terms the one linear in $G$ has valuation $-85+4t+g=-85+9t/2$, strictly below the $A^5$ term and every error. Thus only the cubic in $D_1$ and the term $s^{-85}A^4X^{-7}G$ can lead.

When the cubic leads or ties, fix $G$ and the shifted ordinate. The normalized cubic has simple $D_1$-derivative; $A^{16}$ has derivative zero, and $A/s^t$ is a unit at the chosen root even if $w(D_1)=t$. The lower term's leading coefficient uses $\bar X=1$ and its remaining fourth power has zero derivative. When the lower term strictly leads, fix $D_1$ instead. The rational function $A$ has zero $G$-derivative, so the normalized derivative from its factor $G$ is nonzero. All previous errors still disappear on reduction because $D_1/s^t$ and $G/s^{t/2}$ are integral and $1+G^2$ is a unit. At $D_1=0$ one may simply retain $G$ and the shifted ordinate. Reversing the coordinate changes and shifts gives the original point in the fine henselization of the two retained scalars.

The [independent sparse-polynomial checker](scripts/quintic_transition_endpoint_ray.py) reconstructs both effective equations and verifies the coefficient inequalities on the full ray.
