# Guarded transfer for the varying quintic in characteristic two

> **Hidden coefficients.** Later work removes the visible-residue condition in several ranges and identifies an open positive-value tie. [Precise hypotheses and branches](TWO_HIDDEN_CHECKPOINT.md)

In the Hahn setting of [the varying quintic](VARYING_QUINTIC_DECREASE.md), every affine witness of
$$
 y^2+y=b\bigl(z+A(U)z^3+z^5\bigr)+c,\qquad
 0\ne A\in\mathbb F_2(t)(X)
$$
admits transfer of every finite quantifier-free valued-field condition over the lower field $K$, **under the project's lower curve-transfer hypothesis**. The coefficient $b$ is a monomial with negative coarse value, $w(c)\ge0$ for $c\in K$, and $w(U)=0$ with $u=\bar U$ transcendental over $Kw$. The upper field is $E=\mathbb F_2((t))((s^{\mathbb Q}))$ with coarse valuation $w(s)=1$ and the composite fine valuation $v$. Use the lower and upper pair of the linked theorem. In particular the lower field contains $t$ and all monomials $s^q$. The proof here uses [clean cubic transfer on a visible coefficient curve](VISIBLE_COEFFICIENT_CURVE.md).

The geometric genus-two curves vary with nonconstant $A$. The following critical-point translation is local to a valued branch. It produces a cubic equation sufficient to transfer that witness. The positive-valuation correction used at the balanced branch depends on its residue.

## Reaching a critical point

For constant $A$, the equation is defined over $K$ with $U$ free, and the earlier constant-curve argument applies. For nonconstant $A$, use steps 1–3 of the [quintic calculation](VARYING_QUINTIC_DECREASE.md) only. All branches already admit transfer except possibly the following case:
$$
 A=J^4,\quad G=J^2,\quad w(z)=0,\quad
 d=1+G(U)z+z^2\ne0,\quad w(d)>0,\quad w(bd^2)<0.
$$
Indeed the equation becomes $y^2+y=bz d^2+c$ when $A=G^2$. On the remaining branch the unit $T=y/(\sqrt b\,d)$ satisfies $\bar T^2=\bar z$. Thus $1+J(u)\bar T+\bar T^2=0$. For readability write $G,J$ for their evaluations at $U$ below.

Set $H=K(U)^{h_v}$ in $E$. The polynomial $B^2+JB+1$ has nonzero coarse residue derivative $J(u)$. Its root $\bar T$ lies in $Hw$ because that field is $t$-adically henselian and dense in $\mathbb F_2((t))$, so it contains each of its separably algebraic elements in the completion. Coarse Hensel gives $\beta\in H$ with $\beta^2+J\beta+1=0$ and $\bar\beta=\bar T$. The element $z_0=\beta^2$ is then an exact root of $z_0^2+Gz_0+1=0$ with the same residue as $z$. Both $z_0$ and $G$ are coarse units. Write $h=z-z_0$. Then
$$
 d=h(G+h),\qquad \delta=w(h)=w(d)>0 .
$$

## Removing the square term

In the characteristic-two expansion of $bz d^2$, the quadratic term at $z_0$ has coefficient $bz_0G^2=(\sqrt b\,G\beta)^2$. Define $Y=y+\sqrt b\,G\beta h$. The exact translated equation is
$$
 Y^2+Y=\sqrt b\,G\beta h+bG^2h^3+bz_0h^4+b h^5+c. \tag{1}
$$
The quartic and quintic have strictly larger coarse value than the cubic since $\delta>0$. Write $\gamma=-w(b)>0$. The linear and cubic terms have values $-\gamma/2+\delta$ and $-\gamma+3\delta$ respectively.

If $\delta\ne\gamma/4$, the minimum between the linear and cubic terms is unique. When it is nonnegative the entire right side is coarse integral, so the simple equation for $Y$ recovers the actual root in $K(U,h)^{h_v}$. When it is negative, retain $U,Y$ and put $h=s^\delta Z$, with $Z$ a unit. Divide (1) by the monomial attaining that minimum, using $\sqrt b\,s^\delta$ for the linear case or $b s^{3\delta}$ for the cubic case. The constant $(Y^2+Y-c)$ divided by this monomial is integral in the retained field. The residual right side is either $\overline{G\beta}\,\bar Z$ or $\overline{G^2}\,\bar Z^3$. Its $Z$-derivative is nonzero at the actual unit. The separable-residue observation and Hensel therefore give $Z$ in $K(U,Y)^{h_v}$. In both cases $\beta\in H$ and the inverse formulas for $z,y$ place the original tuple in the recovered two-scalar henselization, so the project's [two-generator transfer](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) applies, with the transcendence-degree-one case covered by the same lower curve input.

## The balance gives a clean cubic

At $\delta=\gamma/4$ take $B=b^{1/4}$ and $Z=B h$, a coarse unit. Formula (1) becomes
$$
 Y^2+Y=B\bigl(G\beta Z+G^2 Z^3\bigr)+z_0 Z^4+B^{-1}Z^5+c. \tag{2}
$$
The quartic summand is integral and the quintic has positive coarse value. Put $R=z_0Z^4+B^{-1}Z^5$. Choose $c_0\in\mathbb F_2[t,t^{-1}]\subset K$ with $v(R-c_0)>0$. This is possible by matching the finitely many nonpositive $t$-digits of the coarse residue of $R$. If $w(R)>0$, take $c_0=0$. The fine henselization of $K(U,\beta,Z)$ contains the unique $\epsilon$ of positive fine value satisfying $\epsilon^2+\epsilon=R-c_0$. With $Y_1=Y+\epsilon$, $Z_1=G\beta Z$, and $c_1=c+c_0\in K$, (2) gives
$$
 Y_1^2+Y_1=B\bigl(Z_1+D Z_1^3\bigr)+c_1,\qquad
 D=\frac{1}{G\beta^3}=\frac{1}{\beta(\beta+1)^4}.
$$
Here $w(B)<0$, $w(c_1)\ge0$, and $\beta+1\ne0$ because $J\ne0$. The last expression uses $J=\beta+1/\beta$ and $G=J^2$.

The coefficient curve has function field $F=\mathbb F_2(t)(U,\beta)$, finite separable over $\mathbb F_2(t)(U)$. The coarse residue embeds $F$ into $Ew$. Indeed evaluation $U\mapsto u$ identifies rational function fields over $\mathbb F_2(t)$. If $B_0^2+JB_0+1$ is irreducible over the first field, its image is irreducible over the second. If it splits, the chosen root is already rational in $U$. Hence nonzero elements of $F$ have coarse value zero, its residue is an isomorphic function field, and $u$ supplies its visible direction. These are exactly the coefficient-curve hypotheses for the [clean cubic theorem](VISIBLE_COEFFICIENT_CURVE.md).

Apply that theorem with the coefficient-curve generators $U,\beta$ included in the witness. The original coordinates are recovered in the fine henselization of $K(U,\beta,Z_1,Y_1)$ using the inverse expressions below.
$$
 Z=Z_1/(G\beta),\qquad h=Z/B,\qquad z=z_0+h,\qquad
 y=Y_1+\epsilon+\sqrt b\,G\beta h .
$$
The correction $\epsilon$ is the unique positive root specified above once $U,\beta,Z$ are known. Finite-diagram transfer for the clean tuple extends to its fine henselization because the diagram embeds its generated valued field over $K$ into a henselian elementary extension of $K$ by compactness, and that embedding extends to the henselization. This preserves the full original finite list of mixed guards, including guards on the base parameter. There is no need to fix $U$ in the final lower-field tuple.

This handles every branch left by the earlier fourth-power test, including the previously undecided sixteenth powers. The conclusion concerns this quintic equation with one visible coefficient parameter and the stated fine-immediate Hahn pair.
