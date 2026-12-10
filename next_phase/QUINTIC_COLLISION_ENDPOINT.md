# Transfer on the positive collision interval from B/48 through B/44

Use the characteristic-two Hahn hypotheses of the [collision chart](QUINTIC_COLLISION_CHART.md), including the lower two-scalar transfer input. Let $B=-w(b)>0$ and $u=w(U)$. **Every quintic witness on the collision side with $B/48\le u\le B/44$ transfers its finite mixed tests.** The [separated chart](QUINTIC_SEPARATED_POSITIVE_TIE.md) handles the other side. In particular the endpoint $u=B/48$ requires no exact lift of a root of $z_0^2+U^8z_0+1$. The two normalized translations below use $R,D$ on the original surface.

## Normalization and coefficient recovery

By the earlier [positive-shell calculation](TWO_HIDDEN_POSITIVE_SHELLS.md) and collision tests, the remaining equation is
$$
 \wp(Y)=bU^{34}D^3+\sqrt b\,U^{14}M D+c,qquad
 D=R^2+U(1+R),\quad M=1+U^2(1+R)^2+U^2D .
$$
Here $2w(R)\ge u$ (possibly $R=0$), $\delta=w(D)=B/4-10u$, and $u\le\delta\le 2u$. The other collision-chart obstruction with $2w(R)<u$ occurs only for $B/44<u<B/40$. Use the base monomials
$$
 \tau=s^{u/2},\qquad \mu=s^{\delta-u},\qquad
 R=\tau V,\quad U=\tau^2 X,\quad D=\tau^2\mu T,\quad Q=X^{10}T .
$$
The coordinates $X,Q$ are units and $V$ is integral. Write $q=Q+1$, and put $\beta=w(\mu)/w(\tau)\in[0,2]$. The endpoint $u=B/48$ gives $\mu=\tau^2$, and $u=B/44$ gives $\mu=1$. Numerical weights below are multiples of $w(\tau)$.

The coefficient equation and the original right-hand side minus $c$ are
$$
 J=X(1+\tau V)=V^2+\mu Q/X^{10},\qquad
 F_0=\tau^{-14}\mu^{-1}X^4(Q^3+M Q),\qquad
 M=1+\tau^4 X^2(1+\tau V)^2+\tau^6\mu Q/X^8 . \tag{1}
$$
If $\bar Q\ne1$, recover $Q,X$ over $V,Y$ by (1). The derivative of the reduced normalized right side in $Q$ is $\bar X^4(\bar Q^2+1)\ne0$, and its $X$-derivative vanishes. The coefficient equation has $X$-derivative one. Otherwise $w(q)>0$, allowing $q=0$.

In the following steps $Q$ is replaced by $1$ plus a positive monomial times the variable being recovered, or $q$ is retained. The reduced coefficient equation then has $X$-derivative one and zero derivative in $V$ and in any such normalized fiber variable. In particular $\bar X$ need not equal $\bar V^2$ at $\mu=1$. Its derivative in $V$ along this residue equation is still zero.

## The first translation

After exact Artin–Schreier shifts the equation is $\wp(Y_2)=F_2+c$, where
$$
\begin{aligned}
 F_2={}&\tau^{-14}\mu^{-1}X^4q^3+
 \left[\tau^{-10}\mu^{-1}X^6(1+\tau V)^2+\tau^{-7}\mu^{-1/2}X^2
       +\tau^{-4}X^{-2}+\tau^{-5}\mu^{1/2}X^{-8}\right]q\\
 &+\tau^{-5/2}\mu^{-1/4}\bigl(XV+\sqrt\mu X^{-4}\bigr)+\tau^{-2}X^{-1}. \tag{2}
\end{aligned}
$$
For example, take the roots of the three squares at $q^2$, the constant part of $\tau^{-10}\mu^{-1}X^6(1+\tau V)^2Q$, and $\tau^{-8}X^{-4}Q^2$ in (1). Use $X^3(1+\tau V)=X^2V^2+\mu Q X^{-8}$ and peel the remaining constant squares. Every ordinate shift is specified in the [symbolic check](scripts/quintic_collision_endpoint.py).

For nonzero $q$ of weight $k$, three possible leading weights in (2) are $-14-\beta+3k$, $-10-\beta+k$, and $-5/2-\beta/4$. The last includes both displayed terms in its parentheses at $\beta=0$. If just one fiber term leads, retain $V,Y_2$ and recover scaled $q$ by its odd exponent. If only the pure term leads, retain $q,Y_2$ and recover $V,X$. Its derivative in $V$ is $\bar X\ne0$, also at $\mu=1$, by the last paragraph following (1). At the linear/pure tie the scaled $q$-derivative still works. The pure case includes $q=0$. All comparisons follow by dividing by the indicated monomial, so cancellation of a leading sum does not invalidate a simple derivative. The only cubic/linear tie has $k=2$, strictly below the pure term in equation weight. The derivative in scaled $q$ is nonzero unless $\overline{q/\tau^2}=\bar X$.

## The second translation

In the last case put $q=\tau^2(J+a)$, so $w(a)>0$ or $a=0$. Define
$$
 P_0=V+\sqrt\mu X^{-5},\qquad T_0=1+\tau\sqrt\mu X^{-5},\qquad
 C=P_0/T_0,\qquad k_0=\tau\sqrt\mu X^{-5}/T_0 .
$$
These definitions give the exact identity $J=C^2+k_0^2a$. Indeed $J=P_0^2+\mu\tau^2 X^{-10}(J+a)$, and $T_0^2=1+\mu\tau^2X^{-10}$. In particular $P_0$ is a unit at both endpoints because $\bar P_0^2=\bar J=\bar X\ne0$.

Expansion of (2) gives a top pair $\tau^{-8}\mu^{-1}X^4(a^3+Ja^2)$. Use (1) in $\tau^{-5}\mu^{-1/2}X^2 J$, remove its $X^2V^2$ square, and remove the remaining constant square $\tau^{-5}\mu^{1/2}X^{-8}$. The new constant becomes $\tau^{-2}(X^{-2}J+X^{-1})=\tau^{-1}V/X$. Now insert $J=C^2+k_0^2a$ in the top pair and shift the ordinate by $\tau^{-4}\mu^{-1/2}X^2 C a$. This gives $\wp(Y_4)=F_4+c$ with
$$
 F_4=\tau^{-8}\mu^{-1}X^4 T_0^{-2}a^3+
 \left[\tau^{-5}\mu^{-1/2}X^2+\tau^{-4}\mu^{-1/2}X^2C+\tau^{-2}X^{-2}\right]a+
 \tau^{-1} V/X . \tag{3}
$$
For $a$ of positive weight $k$, use the comparison scales $-8-\beta+3k,-5-\beta/2+k,-1$. Even if $\bar V=0$, the normalized pure term $V/X$ has nonzero $V$-derivative $1/\bar X$ on the reduced coefficient equation. Thus the same two projections work, including $a=0$ or a linear/pure tie. The cubic/linear tie occurs exactly at the scale $K_0=\tau^{3/2}\mu^{1/4}$. The only non-simple root there has $\overline{a/K_0}=\bar X^{-1}$.

## The last comparison

Set $a=K_0(H+T_0/X)$ with $w(H)>0$ or $H=0$, and $A=\tau^{-7/2}\mu^{-1/4}$. Substituting into (3) gives
$$
 A\frac{X^4}{T_0^2}\bigl[H^3+(T_0/X)H^2\bigr]
 +A\tau X^2 C(H+T_0/X)+\tau^{-2}K_0X^{-2}(H+T_0/X)+\tau^{-1}V/X .
$$
The pure term in the middle summand is exactly $A\tau XP_0$. The quadratic term admits an exact square approximation through the required precision. In fact
$$
 \frac{T_0}{X}-P_0^{-2}
  =\tau\left[\sqrt\mu X^{-6}+V/P_0^2+
        \mu\tau(J+a)X^{-11}/P_0^2\right]. \tag{4}
$$
This follows from $X(1+\tau V)=P_0^2+\mu q X^{-10}$ and $q=\tau^2(J+a)$. All denominators are units even at $\mu=1$. Shift the ordinate by $\sqrt A X^2H/(T_0P_0)$. The two terms of possible lowest weight are now
$$
 A(X^4/T_0^2)H^3,\qquad A\tau XP_0 . \tag{5}
$$
Every remaining term lies strictly above the weight $-5/2-\beta/4$ of $A\tau$. Formula (4) leaves $A\tau$ times an integral function times $H^2$. The square-root shift itself has weight at least $-7/4-\beta/8$, and $A\tau X^2 C H$ has its positive factor $H$. The other scales are $\tau^{-2}K_0$, $\tau^{-1}$ and the integral $c$. This bound holds as a regular expression in the unknown units once $H$ is retained or replaced by its base monomial times a unit.

If $3w(H)\le w(\tau)$, retain $V$ and the final ordinate and recover scaled $H$ from the cubic in (5). At equality the pure term has zero derivative in scaled $H$. If $3w(H)>w(\tau)$, including $H=0$, retain $H$ and the ordinate. The reduced $V$-derivative of $XP_0=XV+\sqrt\mu X^{-4}$ is $\bar X\ne0$ on the reduced coefficient equation, also when $\mu=1$. In both projections impose (1) with the substitutions for $q,a$. Its $X$-pivot is a unit. The henselian lifting and residue-completion argument in the preceding notes recover the actual roots. Inverting the translations preserves arbitrary finite mixed tests of the original witness under the lower two-scalar hypothesis.

The [exact check](scripts/quintic_collision_endpoint.py) verifies all three ordinate changes and both coefficient identities in characteristic two with independent symbols for $\tau^{1/4},\mu^{1/8},X,V$. The square of the unit $P_0$ in (4) keeps the weight argument valid when $\delta-u$ is arbitrarily small or zero, even if $V$ has positive value.
