# Closing the deep tie of the positive quintic

In the monomial Hahn setup of [the hidden quintic](HIDDEN_QUINTIC_UNITS.md), every witness on its remaining deep tie transfers all finite fine-valued tests under the lower curve-transfer hypothesis. This covers the whole interval $0<u<B/48$, including the [example with two finite approximation cuts](POSITIVE_QUINTIC_TIE_WITNESS.md). Together with the earlier deep-interior charts it covers every positive-$u$ point with $w(1+U^8 z+z^2)>16u$. The proof uses no lower approximation to $U$.

## A fiber coordinate that absorbs the quintic term

Write $b=s^{-B}$, $u=w(U)$ and $e=u/2$. At the tie the earlier critical-point translation supplies $\lambda$ with $U=\lambda+1/\lambda$, $\lambda=1+s^e V$ for a unit $V$, and $h=z-\lambda^8$ of value $m=B/4-4u$. Put $l=4u$, $d=20u-B/4$, and $X=b^{1/4} U^4h/\lambda^2$. Thus $X$ is a unit. Substituting in the translated equation gives
$$
 \wp(Y)=A(X^3+X)+L X+D X^5+c,\qquad
 A=s^{-m}V^8\lambda^2,\quad L=s^{-l}\lambda^8 V^{-8},\quad D=s^{-d}\lambda^{30}V^{-40}.
$$
Set
$$
 a=\sqrt{D/A}=s^{(m-d)/2}\lambda^{14}V^{-24},\quad
 g=\sqrt{L/A}=s^{(m-l)/2}\lambda^3 V^{-8},\quad
 \Gamma=s^{(m-l)/4}\lambda V^{-4}.
$$
Both $a,g$ have positive value because $d,l<m$. The substitution $W=X+1+aX^2+g$ gives $\wp(Y)=AXW^2+c$ exactly. It is locally invertible in $X$ since $X=1+W+aX^2+g$ has identity residue derivative. Define $T=1+\sqrt a X+\Gamma$ and $g_1=\Gamma^2 s^e V$. Since $g=\Gamma^2+g_1$, we have $X=W+T^2+g_1$. Shifting the ordinate to $Y'=Y+\sqrt A T W$ yields
$$
                  \wp(Y')=A W^3+ A g_1 W^2+\sqrt A T W+c.                  \tag{1}
$$
Here $T$ has residue one. This construction only uses displayed square roots of Laurent monomials and powers of $\lambda$.

At $W=0$ retain $V,Y'$. Otherwise put $p=w(W)\ge0$ and $j=m/4$. The cubic and linear pole weights in (1) are $m-3p$ and $m/2-p$. The quadratic has weight $(m+l)/2-e-2p$. At $p=j$ this equals $l/2-e<j-e$, because $u<B/48$ implies $l/2<j$. Its slope lies strictly between the other slopes, so it lies below their maximum for every $p$. At a unique positive maximum the odd fiber exponent recovers normalized $W$ by a simple root over $V,Y'$; the auxiliary equation for $X$ has identity derivative and the reduction of $T$ is constant. If all weights are nonpositive retain $V,W$, recover $X$ and then $Y'$ by the integral AS equation. At the tie $p=j$ the derivative vanishes only if $\overline{W/s^j}=\bar V^{-2}$, since the leading equation in that normalized variable has cubic and linear coefficients $\bar V^8$ and $\bar V^4$.

## A center over the parameter field

In the remaining case replace $\lambda$ by $1$ in the expressions for $a,g,\Gamma$, and denote the resulting monomials by $a_0,g_0,\Gamma_0$. They have the same positive values as their originals. Let $X_*$ be the root with residue one of $X_*=1+a_0 X_*^2+g_0$. It is a fourth power in $K(V)^{h_v}$. Indeed the equation
$$
 Q=1+a_0^{1/4}Q^2+g_0^{1/4}
$$
has a simple root with residue one there, and $X_*=Q^4$ by uniqueness. Also $\sqrt{a_0}$ and $\Gamma_0$ are fourth powers: their $V$-exponents are $-12$ and $-4$ and the base monomials have all required roots. Thus
$$
 T_*=1+\sqrt{a_0}X_*+\Gamma_0=P^4,\qquad
 P=1+(\sqrt{a_0})^{1/4}Q+\Gamma_0^{1/4}
$$
has residue one.

We need the uniform estimate $w(T-T_*)>e$ at $w(W)=j$. For any of $a,g,\sqrt a,\Gamma$, removing the positive powers of $\lambda=1+s^e V$ changes it by value strictly greater than $e$. Subtract the equations for $X$ and $X_*$ to get
$$
 X-X_*=W+(a-a_0)X^2+a_0(X-X_*)^2+g-g_0 .
$$
Since $j>e$ and $X-X_*$ is integral, either its value exceeds $e$ or the displayed equality contradicts the strictly larger value of every term on the right. Now $T-T_*=(\sqrt a-\sqrt{a_0})X+\sqrt{a_0}(X-X_*)+\Gamma-\Gamma_0$ gives the estimate. It also holds on the residue chart as a polynomial congruence: use the auxiliary coordinate $N=(X-X_*)/s^e$ and substitute $X=X_*+s^e N$ in the last displayed equation divided by $s^e$. Its reduction is $N=0$ with identity derivative, since $W/s^e$ reduces to zero. In these coordinates $(T-T_*)/s^e$ has zero reduction for every unit $V$. This uniformity permits recovery of $V$ itself at the next step.

## The last translation

Set $W_0=s^j V^{-2} P^2$ and $J=W-W_0$. The residue derivative condition gives $w(J)>j$. At $J=0$ retain $V,Y'$. Otherwise set $k=w(J)$. In (1) replace $T$ by $T_*+(T-T_*)$ and expand the cubic at $W_0$. Shift the new quadratic term $A W_0 J^2$ by adding $\sqrt{A W_0}J$ to the ordinate, obtaining $Y''$. Put $C=j-e>0$. The contributions to its equation are as follows.

- The combined constant $A W_0^3+\sqrt A T_* W_0=s^{-j} V^2 P^6(\lambda^2+\lambda)$ has pole weight $C$ with normalized reduction $\bar V^3$, since $P$ reduces to one. The scalar $c$ is integral.
- The full quadratic $A g_1 W^2$ has weight $l/2-e<C$. The error $\sqrt A(T-T_*)W$ has weight strictly below $C$ by the uniform estimate.
- The combined linear coefficient $A W_0^2+\sqrt A T_*=s^{-m/2} V^4 P^4(\lambda^2+\lambda)$ has weight $m/2-e$. After multiplication by $J$ its weight is strictly below $C$. The additional linear shift $\sqrt{A W_0}J$ has weight $3m/8-k<C$ since $e<m/8$.
- The remaining cubic $A J^3$ has weight $m-3k$ and leading coefficient $\bar V^8$ in the normalized $J$ variable.

If the cubic is strictly above $C$, the normalized equation recovers $J$ by its odd exponent over $V,Y''$. If the constant leads or ties, retain $J,Y''$ and recover $V$. The normalized equation has derivative $\bar V^2\ne0$ in $V$; the cubic coefficient $\bar V^8$ has derivative zero. More explicitly, the auxiliary residue equations are $Q=1,N=0$ with identity derivatives. The residue Jacobian with these two variables and the variable being recovered is invertible. Thus no differentiation of an unspecified henselian function is used. Simple algebraic residue roots lift in the retained fine henselization by the [coarse and fine Hensel argument](HIDDEN_QUINTIC_UNITS.md). Reversing the coordinate and ordinate shifts gives the actual initial witness there. The [two-generator argument](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) transfers its finite coupled conditions.
