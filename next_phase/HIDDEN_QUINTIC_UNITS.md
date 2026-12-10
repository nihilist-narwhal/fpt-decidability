# The quintic at a hidden unit or a parameter of negative value

> **Later result.** Every witness on the separated positive tie now transfers under the lower curve input. The full calculation also handles the colliding roots below $B/40$. [Current results and remaining cases](QUINTIC_PROGRESS_CHECKPOINT.md)

In characteristic two let
$$
 y^2+y=b(z+U^{16}z^3+z^5)+c,
$$
in the same fine-immediate Hahn setup as [the varying quintic](QUINTIC_CRITICAL_TRANSLATION.md). The lower field $K$ contains the value monomials with rational exponents, $B=-w(b)>0$, and $w(c)\ge0$. **Every affine branch with $U\ne0$ and $w(U)\le0$ transfers its finite fine-valued tests over $K$, conditional on the lower curve-transfer hypothesis.** There is no coarse visibility hypothesis on either parameter. For $U=0$ the equation is a curve over $K$. The final section proves an additional range for $w(U)>0$ and locates an unresolved balance.

We repeatedly use the simple-root observation. A simple algebraic residue root in $Ew\subseteq\mathbb F_2((t))$ lies in the residue of the retained fine henselization, by density and Hensel's lemma for its induced $t$-adic valuation. Coarse Hensel then recovers the actual root there. All normalized units and value monomials in the argument are relative to $w$. At any successful chart the witness lies in the fine henselization of at most two retained scalars, or in a curve field and one free scalar. The [finite-test and lower-curve argument](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) applies to arbitrary mixed guards.

## Exact translation at a critical point

Write $G=U^8$, $d=z^2+Gz+1$. The right side is $bz d^2+c$. Suppose for now that a root $z_0$ of $z_0^2+G z_0+1=0$ is available in the upper field. It is exactly $\lambda^8$, where $\lambda^2+U\lambda+1=0$ and $U=\lambda+1/\lambda$. Indeed first $(z_0+1)/U^4$ squares to $z_0$; applying the same formula with denominators $U^2$ and then $U$ gives the next two roots. This requires only $U\ne0$. Write $h=z-z_0$. At $h=0$ the equation for $y$ is constant, and $z,U$ are rational in $\lambda$.

For nonzero $h$, $d=h(G+h)$ and the expansion of $bz d^2$ has terms of degrees $2,3,4,5$ in $h$. An exact Artin–Schreier shift removes the even degrees. More precisely set
$$
 Y=y+\sqrt b\,\lambda^4 h^2+(\sqrt b\,G\lambda^4+b^{1/4}\lambda^2)h .
$$
Then
$$
 Y^2+Y=bG^2h^3+bh^5+\sqrt b\,G\lambda^4h+b^{1/4}\lambda^2h+c. \tag{1}
$$
All changes are invertible over $K(\lambda)$. If the right side apart from $c$ is integral, retain $\lambda,h$ and recover $Y$ by the simple equation. If its unique term of smallest value is linear or cubic of negative value, retain $\lambda,Y$. Normalize $h$ by its base monomial and divide (1) by the monomial of that smallest value. The normalized polynomial has simple reduction at the actual unit root, since the leading exponent is odd. This procedure requires no transcendence of any residue.

## Locating the unit and negative-value branches

At $z=0$ the equation is constant in $y$. Otherwise let $u=w(U)$ and $x=w(z)$. The original three term values before the common factor $b$ are $x,16u+3x,5x$. At a unique minimum their odd exponents give a simple normalized equation for $z$ over $K(U,y)^{h_v}$. At a tied minimum the same holds if the normalized derivative is nonzero.

If $u=0$, the only tie has $x=0$. A vanishing derivative means $w(d)>0$ or $d=0$. The polynomial for $z_0$ has coarse-unit derivative $G$, so the root at $\bar z$ lifts, and $h=0$ or $n=w(h)>0$. Here $w(\lambda)=w(\lambda+1)=0$ by $\lambda^2+U\lambda+1=0$. In (1) the cubic is strictly below the quintic and the first linear term is strictly below the second. Apart from the previously covered cases, their competing values $-B+3n$ and $-B/2+n$ coincide exactly when $n=B/4$.

If $u<0$, there are two ties, at $x=8u$ and $x=-8u$. The two roots of $\lambda^2+U\lambda+1=0$ are available already in $K(U)^{h_v}$. For the large root scale $\lambda=U L$ and lift the simple residue root $L=1$ of $L^2+L+U^{-2}=0$; the other root is its reciprocal. Write $l=w(\lambda)=u$ or $-u$. At the tie $x=8l$, a vanishing normalized derivative implies that $z$ has the same leading term as $z_0=\lambda^8$. At $x=8u$ the derivative condition gives $\overline{z/U^8}=1$; at $x=-8u$ it gives $\overline{zU^8}=1$. Thus $h=0$ or $n=w(h)>8l\ge8u$.

For the negative-value case the two linear coefficients of (1) have values $-B/2+8u+4l$ and $-B/4+2l$. The first is strictly smaller since $-B/4+8u+2l<0$ for both $l=u$ and $l=-u$. The cubic term is strictly below the quintic since $n>8u$. The only new balance is therefore
$$
 n=B/4-4u+2l .
$$
If this value is incompatible with $n>8l$, there is no such branch.

## Resolving the balance in both cases

At the unit balance $u=l=0$ the quintic of (1) has positive value and the second linear term is integral. At the negative-value balance their values are respectively
$$
 B/4-20u+10l>0,\qquad 4(l-u)\ge0 .
$$
Their sum $R$ thus has nonnegative coarse value in both cases. Choose $c_0\in\mathbb F_2[t,t^{-1}]$ matching the nonpositive $t$-digits of its coarse residue; $v(R-c_0)>0$ or the difference is zero. The unique positive fine solution of $\epsilon^2+\epsilon=R-c_0$ is in $K(\lambda,h)^{h_v}$, with $\epsilon=0$ permitted. Set
$$
 X=b^{1/4}G\lambda^4h,\qquad Y_1=Y+\epsilon,\qquad H=\frac1{\lambda(\lambda+1)^4}.
$$
Formula (1) gives
$$
 Y_1^2+Y_1=b^{1/4}(X+H^4 X^3)+c+c_0 .
$$
Here $G=(\lambda+1)^{16}/\lambda^8$, which verifies the displayed coefficient. The exact $q=2$ [prime-power reset](PRIME_POWER_DESCENT.md) applies algebraically, without assumptions on the valuations of $X,H$ or visibility. For clarity let $b_0=b^{1/4}$ and $V=HX+1/H$. Then $X+H^4X^3=HV^3+V^2$. Put $X'=b_0^{1/4}V$, $Y'=Y_1+\sqrt{b_0} V$ and $b'=b_0^{1/4}$. The new equation is
$$
 Y'^2+Y'=b'(X'+H X'^3)+c+c_0 .
$$

When $X'\ne0$, retaining $X',Y'$ recovers the actual value of $H$ rationally. In the unit case the derivative of $H(\lambda)$ is $1/[\lambda^2(\lambda+1)^4]$, a coarse unit, so Hensel recovers $\lambda$. In the negative-$u$ case $w(\lambda)=l\ne0$. The leading exponent of $H(\lambda)$ is $-1$ at zero and $-5$ at infinity. After scaling $\lambda$ by a base monomial, the normalized equation for $H(\lambda)$ has a simple root at the actual unit, again recovering $\lambda$. The expressions above recover $U,h,z,\epsilon,y$. When $X'=0$, retain $\lambda,Y'$ and invert the same transformations. This proves the claimed ranges.

## A positive-value interior

Suppose $u=w(U)>0$ and $w(d)>16u$, with the convention that this includes $d=0$. If $d=0$ take $z_0=z$. Otherwise the inequality is $w(d)>2w(G)$. Hensel at the approximate root $z$ gives an exact root $z_0\in K(U,z)^{h_v}\subset E$ with $n=w(z-z_0)=w(d)-8u>8u$. Explicitly lift the zero residue root of $D^2+D=d/G^2$ and set $z_0=z+GD$. Its associated $\lambda$ is a coarse unit with $w(\lambda+1)=u/2$ because $(\lambda+1)^2=U\lambda$. Its presence suffices: successful charts may retain $\lambda$ and release the original $U$.

If $u\ge B/32$, all terms of (1) are integral since $n>8u$, including when the two linear coefficients have equal value. If $0<u<B/32$, the first linear coefficient has strictly smaller value than the second. The cubic is strictly below the quintic. Thus all such branches transfer except possibly at $n=B/4-4u$. Because $n>8u$, an unresolved balance requires
$$
 0<u<B/48,\qquad w(d)=B/4+4u.
$$
In particular **every point in this deep interior transfers for $u\ge B/48$**. At a smaller $u$ satisfying the displayed balance the second linear term has value $-4u$, and the quintic has value $B/4-20u$. The removal of both terms used above no longer follows. This identifies a remaining branch of the argument, not a transfer counterexample.

There is also an escape when $U$ has a sufficiently close lower approximation. If $U_0\in K$ satisfies $w(b)+16w(U-U_0)+3w(z)\ge0$, use the same fine Artin–Schreier correction to remove $b(U-U_0)^{16}z^3$ up to a lower constant. The resulting equation in $z,y'$ is a curve over $K$, with $U$ a single free scalar. The original $y$ is recovered in its fine henselization. This criterion applies independently of the residue rank.
