# A degree decrease at two colliding pairs of poles

> **Subsequent result.** The final section records the earlier necessary power tests. A later exact change of variables settles the balanced branch for every nonzero rational f in the stated coefficient field, including the reciprocal example. [Terminating proof](FOURTH_POWER_DESCENT.md)

In the characteristic-two Hahn setup of [the varying wild family](VARYING_WILD_AS_FIBERS.md), replace the separation of the moving pair by $a f(x)$. There is a class of unbounded rational degree for which **every affine branch over a visible base** admits the project's guarded transfer. Namely, one may take
$$
 f(X)=g f_0(X),\qquad 0\ne f_0\in\mathbb F_2(X),\qquad g=1+t .
$$
The difficult branch has two repeated residual factors in succession. If it occurs, the first forces a rational square and reduces the degree to inspect by approximately half. The next step either recovers a coordinate by a simple residue equation or rules out the putative branch by the nonsquare $1+t$. Termination for general wild surfaces remains open.

## Hypotheses and exact equation

Use $E=\mathbb F_2((t))((s^{\mathbb Q}))$, the coarse valuation $w(s)=1$, and the fine valuation obtained by composing with the $t$-adic valuation. Take the fine-immediate lower $K$ from the linked construction containing all $s^q$, $q\in\mathbb Q$, and $t$. Put $a=s^\nu$, $h=s^M$ with $\nu,M>0$. Use $A(Z)=Z^2+(t^2+t)Z$, $B(Y)=Y^2+gY$. The affine witness satisfies
$$
 j^2+j=x^3,\qquad U=A(Z),\qquad
 (B(Y)-U)\,U(U-a)(U-x)(U-x-a f(x))=h .
$$
Assume $w(x)=0$ and $u=\bar x$ is transcendental over $Kw$. In the computations for a general $f$, take $f$ rational over the diagonal coefficient field $\mathbb F_2(t)$, with nonzero numerator. Thus $f(x)$ is a coarse unit, and its denominators are units at $x$ and at coarse units of the same residue. Write $H=K(x,j)^{h_v}$ inside $E$. A unit derivative in one variable over a retained field gives the **actual** upper root in the fine henselization of that field. Indeed the residue of the upper root is separably algebraic over the lower coarse residue. That residue field is henselian $t$-adically and dense in $\mathbb F_2((t))$, hence contains this separable algebraic root by approximation and Hensel uniqueness. Apply coarse Hensel to the simple root, clearing denominators which are units at it.

The cases away from the double annuli use the local argument in the [preceding note](VARYING_WILD_AS_FIBERS.md). At infinity the proper fraction is small, giving the joint additive parameter from that note. At finite $U$ with $w(h/D(U))\ge0$, retaining $Z$ suffices, by the simple equation for $Y$. Here $D$ denotes the four-factor pole denominator. When $w(h/D(U))<0$, the witness is close to a pole. If its distance in value to one pole exceeds $\nu$, that pole is isolated at the witness scale. If the distances to both members of a pair equal $\nu$, scaling by their separation gives a simple residual equation in $V(V-1)$, with the other pair contributing a unit. Work over $H$ in these cases. It remains to examine the two annuli at distance $0<\rho<\nu$ from their pair. All claims below concern existing affine points in those annuli with $w(h/D(U))<0$.

Take $e=s^\rho$, $k=e/s^{M/2}$ and $\ell=a/e$. The normalization forces $w(k)>0$ since $w(Y)=M/2-\rho<0$. We also have $w(\ell)>0$, $w(e)>w(k)$, and $T=kY$ is a unit. Equal values $w(k)=w(\ell)$ give $k=\ell$ for these monomial choices.

## Moving pair and the first correction

Set $V=(U-x)/e$ and $Q=UVT$. These are units, $\bar U=u$, and the exact equation is
$$
 Q^2(1-a/U)(1-\ell f(U-eV)/V)(1+gk/T-k^2 U/T^2)=1.
$$
In particular $\bar Q=1$. In unequal scales put $\sigma$ equal to whichever of $k,\ell$ has smaller value. Subtract 1 from the product of the three parenthesized factors and divide by $\sigma$. The integral right-hand side is $(1/Q^2-1)/\sigma$ and involves only $Q$ and constants. When $w(k)<w(\ell)$ the remaining function on reduction is $g/\bar T$, with nonzero $T$-derivative. Otherwise it is $f(\bar Q/(\bar V\bar T))/\bar V$. Its $V$- and $T$-derivatives cannot both vanish. With $u=\bar Q/(\bar V\bar T)$ the corresponding numerators, up to nonzero factors, are $uf'(u)+f(u)$ and $uf'(u)$, and $f(u)\ne0$. Retain $Q$ and whichever other coordinate permits the simple recovery of the third. These arguments apply to every $f$ in the stated general coefficient field.

At equal scales write $q=Q-1$ and substitute $T=Q/(UV)$. Clearing this denominator gives
$$
 q^2+gkUVq=kS(U,V)+k^2C(U,V),\qquad S(U,V)=f(U)/V+gUV. \tag{1}
$$
Here $C$ is an integral rational function on the unit chart, with denominators units at the witness. In detail put $A_*=(1-a/U)(1-k f(U-eV)/V)$. The right-hand side before expansion is $1/A_*-1+gkUV+k^2U^3V^2$. We have $a=ek\in k^2\mathcal O_{K,w}$ and $f(U-eV)-f(U)\in e\mathcal O_{K,w}[U,V]$ after localizing at the denominators of both functions. Expansion of $1/A_*$ to first order gives (1). In characteristic two the signs agree.

The upper $q$ has positive value or is zero. Equation (1) shows $q^2/k$ is integral. Retain $q$ and one of $U,V$ and use (1) divided by $k$. The term $gUVq$ has zero reduction, so either nonzero derivative of $S$ provides recovery of the remaining coordinate. Both derivatives vanish only if
$$
 \bar V^2=f(u)/(gu),\qquad u f'(u)=f(u). \tag{2}
$$
Transcendence of $u$ turns the second condition into the rational identity $(f(X)/X)'=0$.

## Extracting a square reduces the degree

For $f=g f_0$ with coefficients of $f_0$ in $\mathbb F_2$, the kernel of $d/dX$ on $\mathbb F_2(X)$ is $\mathbb F_2(X^2)=\mathbb F_2(X)^2$. Thus (2) forces
$$
 f_0(X)=X F(X)^2,\qquad F\in\mathbb F_2(X),\qquad \bar V=F(u).
$$
If $n$ is the maximum of the numerator and denominator degrees of $f_0$ in reduced form, the corresponding degree of $F$ is at most $(n+1)/2$. Indeed multiplication by $1/X$ increases degree by at most one and taking a rational square doubles degree. For $n>1$ the resulting degree is strictly smaller.

Set $D_1=V-F(U)$, which has positive value or vanishes identically. The identity $S=gU D_1^2/V$ is exact. Hence (1) becomes
$$
 q^2+gkUVq=gkU D_1^2/V+k^2 C(U,V). \tag{3}
$$
If $2w(D_1)\ge w(k)$, including $D_1=0$, (3) forces $w(q)\ge w(k)$: a smaller value would give the left side value $2w(q)<2w(k)$. Retain $U,V$ and divide by $k^2$. The integral equation in $q/k$ has unit derivative $gUV$, giving the actual $Q$.

If $2w(D_1)<w(k)$, the term involving $D_1^2$ uniquely leads on the right. Consequently $2w(q)=w(k)+2w(D_1)$ and $w(q)>2w(D_1)$. Retain $q,D_1$, substitute $V=F(U)+D_1$, and divide (3) by $kD_1^2$. The term with coefficient $q/D_1^2$ and the error with coefficient $k/D_1^2$ vanish on reduction. The residue of the integral constant $q^2/(kD_1^2)$ must equal $gu/F(u)$. If $(X/F(X))'\ne0$, transcendence of $u$ ensures that the derivative at $u$ is nonzero and we recover $U$.

Otherwise $X/F(X)=G(X)^2$ for a nonzero $G\in\mathbb F_2(X)$. This shallow branch cannot occur: $q^2/(kD_1^2)$ is the square of a unit because $\sqrt{k}$ is a monomial in $K$. Its residue would be $gG(u)^2$. The coefficient $g=1+t$ is not a square in $\mathbb F_2((t))$, as its term of odd exponent witnesses. This contradiction finishes the parameterized class for every rational degree.

## The outer pair

If the witness is in the pre-separation annulus around $0,a$, put $V=U/e$, $W=U-x$ and $Q=WVT$. Now $W$ is a unit with residue $u$ and the corresponding exact equation is
$$
 Q^2(1-\ell/V)(1-a f(eV-W)/W)(1+gk/T-k^2eV/T^2)=1 .
$$
For unequal scales the leading correction is $1/\bar V$ or $g/\bar T$, with a unit derivative. At equal scales the correction is $1/\bar V+g/\bar T$. Retaining $Q,V$ leaves a unit $T$-derivative, since this formula has no $T$-dependence in its first term. The term involving $f$ has value at least $w(a)>w(\ell)$, even when $f'$ vanishes. Thus every $f$ in the larger coefficient field works at the outer pair.

In all annular simple-recovery cases the resulting field is a fine henselization on at most two scalars over $K$. It contains $U,x,Y$ by the displayed identities, and then $Z,j$ by their monic equations with simple reduction at the actual integral roots. For arbitrary finite conditions over $K$, apply the project's [two-generator theorem](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) under its lower curve-transfer hypothesis. The cases carried out over $H$ use the same note's one-scalar specialization and retain the visible base residue. This proves all-branch transfer for the displayed parameterized class under the stated lower hypothesis.

## What a more general coefficient must do to survive

For arbitrary diagonal $f\in\mathbb F_2(t)(X)^\times$, (2) in fact still implies an **exact** representation $f=gX F^2$ with $F\in\mathbb F_2(t)(X)$. Indeed $f/(gX)\in\mathbb F_2(t)(X^2)$ by its zero $X$-derivative. In this last field write it as $A(X)^2+tB(X)^2$ using $[\mathbb F_2(t):\mathbb F_2(t)^2]=2$. Its actual value at $u$ is a square by (2). Since $t$ remains nonsquare in $Ew$, this forces $B(u)=0$, hence $B=0$ by transcendence. The same argument applies on the shallow branch if $(X/F)'=0$: the residue of $q^2/(kD_1^2)$ is square, so $gX/F=G^2$ over $\mathbb F_2(t)(X)$. A surviving coefficient therefore necessarily has the much more restricted form
$$
 f(X)=g^3X^3/G(X)^4 .
$$
This condition leaves examples such as $g^3X^3$, outside the nonsquare exclusion for coefficients in $g\mathbb F_2(X)$. It identifies a subsequent check without presupposing that any such coefficient actually gives a defective branch.

### A third test for the surviving quartic powers

Assume the exceptional shape $F=gU/G(U)^2$ just derived. On the shallow branch $0<d_1=w(D_1)<w(k)/2$ put
$$
 L=\sqrt{k}/D_1,\qquad W=q/(\sqrt{k}D_1)-G(U).
$$
Here $w(L)=w(k)/2-d_1>0$. The equality of residues forces $w(W)>0$ or $W=0$. Divide (3) by $kD_1^2$ and translate by $G(U)$. Since $gU=G(U)^2F(U)$ and $V=F(U)+D_1$, this gives the exact rational equation
$$
 W^2+gLUV W=G(U)^2D_1/V+gLUVG(U)+L^2C(U,V). \tag{4}
$$
Write $e_1=s^{d_1}$, $A_1=D_1/e_1$, and $l_1=\sqrt{k}/e_1$, so $L=l_1/A_1$ with $A_1$ a unit. Divide (4) by whichever of $e_1,l_1$ has smaller value. The integral right side on reduction is a sum of the following terms, keeping exactly those at the minimum,
$$
 c(u)\bar A_1,\qquad d(u)/\bar A_1,\qquad
 c(X)=G(X)^2/F(X),\qquad d(X)=gX F(X)G(X).
$$
The term having $W$ as a factor on the left and the error term on the right disappear. The normalized square on the left uses the chosen monomial in $K$, so the normalization takes place in the retained field.

If $d_1\ne w(k)/4$, the surviving term has unit derivative in $A_1$. Retaining $W,U$ recovers $A_1$, then $V,q$ and the original tuple. At equality the monomial choices give $e_1=l_1$. If either derivative of $c(u)\bar A_1+d(u)/\bar A_1$ in $u,A_1$ is nonzero, retain $W$ and one of $U,A_1$ and solve for the other. For both to vanish one must have $\bar A_1^2=d(u)/c(u)$ and $(d/c)'(u)=0$. The rational-square test of the preceding paragraph gives
$$
 d(X)/c(X)=g^3 X^3/G(X)^5\in\mathbb F_2(t)(X)^2 .
$$
In particular $G=gX J^2$ for some rational $J$ over that field: in the multiplicative group modulo squares the last condition reads $[G]=[gX]$. Substituting back shows that the coefficient must now satisfy
$$
 gX f(X)\in\mathbb F_2(t)(X)^8 .
$$
For example $f=g^3X^3$ has $G=1$, so the derivative obstruction at this third test cannot occur. Its moving-pair annulus also transfers for every branch. We have not established an unrestricted induction from the successive square, fourth-power, and eighth-power requirements. Even indefinitely extending these *necessary* congruences would leave coefficients such as $f=1/(gX)$ for separate analysis.
