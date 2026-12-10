# Closing the lower open boundary of the transition rectangle

Use the [transition rectangle](QUINTIC_TRANSITION_RECTANGLE.md) with $0<x<3/32$. Every surviving point on its lower boundary transfers under the same two-scalar hypothesis. Use the normalized valuation of that note and write $s^a$ for a base monomial of normalized value $a$, with $b=s^{-40}$. Write $U=s^{1+x}X$ with $X$ a unit; the previous note's variable named $X$ is $X_0=s^xX$ here. Put
$$
 k=b^{-1/8}U^{-5},\quad F=1+k,\quad P=(R+k)/F .
$$
The variable $R$ is defined by $z=1+U^4+U^6+U^7(1+R)$; it need not have positive value in this calculation. The rational identities in the [shallow collision chart](QUINTIC_SHALLOW_COLLISION_LATE.md) hold without that sign restriction. In particular $F\ne0$ since $w(k)=-5x<0$. For its variable $T$ one has
$$
 P^2=UF(1+P)+k^2T/F,\qquad
 \wp(Y)=b^{1/4}U^4 F T^3+
    [b^{1/8}U^2 F(1+P)+U^{-2}/F]T+U^{-1}(1+P)+c .
$$

## The incoming residue

Denote the final fiber variable of the transition rectangle by $L_{\rm old}$. Undoing its translations gives
$$
 R=k+(s^{1/2}+L_{\rm old})X_0^{-7}.
$$
On the only unresolved lower boundary its two lowest terms in the parameter projection are $s^{-5}X_0^7 L_{\rm old}^4$ and $s^{-3}X_0^{17}$. Cancellation of the normalized derivative requires $L_{\rm old}^2/(s X_0^5)$ to reduce to one. In particular $w(L_{\rm old})=1/2+5x/2$. Put $P_0=b^{-1/16}U^{-2}=s^{1/2}X_0^{-2}$ and $L=P+P_0$. Then $FL=L_{\rm old}X_0^{-7}+s^{1/2}X_0^{-2}$. The first term strictly leads. Since $F/k$ reduces to one this proves $w(L)=\alpha=(1+x)/2$ and $L^2/U$ reduces to one. Set $L=s^\alpha V$, so $V$ is a unit and $\bar X=\bar V^2$.

Write $T=T_0(1+J)$ with $T_0=b^{-1/16}U^{-1}$ and $C=b^{1/16}UF$. Directly from the two identities above,
$$
\begin{split}
 L^2&=U(1+FL+P_0/F)+(k/F)^2 UF P_0J,\\
 \wp(Y)&=C[J^3+J^2+(P_0+L)(1+J)] + (U^{-2}T_0/F)(1+J)
                  +U^{-1}(1+P_0+L)+c .
\end{split} \tag{1}
$$
For the first identity use $T_0=U P_0$ and $P_0^2=Uk$; the constant terms simplify as written. Since $w(FL)=\alpha-5x>0$ and $w(P_0/F)>0$, the incoming residue implies $w(J)>5x-w(P_0)=7x-1/2$, including infinity. Consequently the first equation of (1) divided by $s^{1+x}$ gives the regular residue equation $\bar X=\bar V^2$ with identity $X$-derivative in every chart below.

## Three candidate terms

Let $p=1/2-2x=w(P_0)$, $h=3/2+4x=-w(C)$, $r=w(J)$ and $c_*=h-\alpha=1+7x/2$. Set $C_0=b^{-1/16}U^{-4}$, so $C=C_0+b^{1/16}U$. Remove the square parts of $C J^2$ by shifting the ordinate by $(\sqrt{C_0}+b^{1/32}L)J$. The remaining quadratic expression is $b^{1/16}(U-L^2)J^2$. Also $CP_0+U^{-1}=U^{-1}k=b^{-1/8}U^{-6}$ is a square; remove it by another shift. The three possible leading terms are
$$
  C J^3,\qquad C P_0 J,\qquad C L
$$
of respective pole weights $h-3r$, $h-p-r$, and $c_*$. Here and below a pole weight is minus the value. For verification:

- The residual quadratic contributes $C L J^2$, $(b^{1/16}U P_0/F)J^2$, and $C(k/F)^2P_0 J^3$ by (1). The last is below the cubic, and the coefficient in the second has weight $1-4x<c_*$. For $r>0$ the two quadratics are below $c_*$; for $r\le0$ both are below the cubic. The same comparison applies to the extra term $C L J$.
- Both linear shifts are below $C P_0J$: their coefficient weights are $h/2$ and $5/4-\alpha$, both strictly below $h-p$. The factor $U^{-2}T_0/F$ has weight $p<c_*,h-p$. The square constant shift has weight $1/2+3x<c_*$; $U^{-1}P_0$ and $U^{-1}L$ are below $c_*$ as well.

At $J=0$ the pure term applies directly. Otherwise if the cubic or linear term uniquely leads, its normalized derivative in $J$ is nonzero. When the pure term leads or ties, its normalized reduction is $\bar X^{-4}\bar V=\bar V^{-7}$. All competing fiber terms have leading coefficients in $\bar X$, whose derivative in $\bar V$ vanishes upon using $\bar X=\bar V^2$. Thus retaining $J$ and the shifted ordinate recovers $V,X$. Only a cubic/linear tie strictly above the pure term can remain. It requires $r=r_*=p/2=1/4-x$, with common pole weight $M=h-3r_*=3/4+7x$ and
$$
                \Delta=M-c_*=7x/2-1/4>0 .
$$

## Resolving the last double root

Put $J=s^{r_*}X^{-1}Z$. The cubic and linear pair is exactly
$$
 s^{-M}X^{-7}(1+s^{5x}X^5)(Z^3+Z).
$$
Only $Z$ of residue one can have zero normalized fiber derivative. Write $Z=1+E$ of positive $w(E)$ (zero $E$ is allowed). At this stage all the discarded terms above are strictly below $c_*$, not just below $M$: for the perturbed cubic the gap to $M$ is $p>\Delta$, and for the two linear shifts it follows from $h/2-r_*,5/4-\alpha-r_*<c_*$. The other comparisons follow directly at $r=r_*>0$.

Set $\beta=3/4-8x>0$. Dividing (1)'s first equation by $s^{1+x}$ now gives
$$
 V^2=X+s^\beta f(X)Z+R_0,\qquad f(X)=X^{-7}/(1+s^{5x}X^5),
$$
where $R_0=X(FL+P_0/F)$ has weight strictly above $\Delta$ as a valuation, since $\alpha-5x=\Delta+\beta$ and $p+5x>\Delta$. Let $X_*$ be the unit root with residue $\bar V^2$ of $X_*+s^\beta f(X_*)=V^2$. It is a square in the fine henselization of $K(V)$: its square root solves the simple residue equation obtained by taking square roots of all base monomials and replacing $V^2$ by $V$, with the same Laurent powers of the unknown. Its residue is $\bar V$.

Subtracting the auxiliary equations gives
$$
 X-X_*=\frac{s^\beta f(X)E+R_0}{1+s^\beta f[X,X_*]},
$$
where the divided difference of $f$ is regular on this unit chart, including at equal arguments. Thus replacing $X^{-7}$ by $X_*^{-7}$ in the coefficient of $E^2$ gives errors of valuation at least $-M+\beta+3w(E)$ or strictly above $-M+\Delta+2w(E)$. The separate factor $s^{5x}X^5$ contributes only terms above $-M+\Delta$ because $5x>\Delta$. Shift the square $s^{-M}X_*^{-7}E^2$ to its square root, of pole weight at most $M/2<c_*$. This leaves just the cubic in $E$ and the pure $CL$ as possible leaders. At fixed $V$ the cubic has an odd normalized exponent; at fixed $E$ the pure term reduces to $\bar V^{-7}$. If tied, the cubic derivative in the fiber is already nonzero. The two auxiliary equations for $X$ and $\sqrt{X_*}$ have identity residue pivots. The divided-difference identity ensures the errors vanish as functions on the normalized unit charts, also when recovering $V$.

Reversing the coordinate changes and AS shifts puts every original coordinate in the fine henselization of two retained scalars, giving the claimed transfer. The [exact checker](scripts/quintic_small_x_checks.py) verifies both auxiliary identities, the ordinate corrections and the divided-difference bounds.
