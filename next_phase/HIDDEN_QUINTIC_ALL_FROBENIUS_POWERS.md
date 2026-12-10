# Hidden parameters at separated critical points, uniformly in the Frobenius power

In characteristic two consider $y^2+y=b(z+U^{2^m}z^3+z^5)+c$ for an integer $m\ge0$, with $b$ a monomial of negative coarse value, $w(c)\ge0$, and the monomial, henselian fine-immediate and lower curve-transfer assumptions of the [quintic proof](QUINTIC_CRITICAL_TRANSLATION.md). **Every affine witness with $w(U)\le0$ transfers, even if neither U nor the fiber adds any coarse residue transcendence.** This extends the [sixteenth-power calculation](HIDDEN_QUINTIC_UNITS.md) uniformly to all m. If $U=0$ the equation is a fixed curve over K.

For $m=0$ and $z\ne0$ one recovers U rationally from z,y. For $m=1$ a rational chart works for all U. Put $W=\sqrt b(1+Uz+z^2)$, so $y^2+y+c=zW^2$. On $zW\ne0$, retain $Y=y/W, H=1/W$. Then $z=Y^2+YH+cH^2$, after which U and y are rationally recovered. At $W=0$ and $z\ne0$ one recovers U from z and y solves a fixed constant equation. At $z=0$ retain U,y. This applies the lower two-scalar theorem to arbitrary fine-valued tests in the recovered henselization.

The case $z=0$ always gives the fixed equation $\wp(y)=c$, so retain U,y there. Now $m\ge2$. Write $d=2^{m-1}$, $G=U^d$, and $f=z(z^2+Gz+1)^2$. Our task is to recover the original coordinates over at most two scalars of the upper field. We use simple root lifting first on the induced t-adic residue valuation and then for the coarse valuation, as in the linked notes.

## Selecting the center

For $w(U)=0$ and $w(z)\ne0$, the linear or quintic monomial in f dominates. Retaining U,y recovers the normalized z by its simple root. For unit z a noncritical residue gives the same conclusion from the derivative $(z^2+Gz+1)^2$. At a critical residue select $\lambda$ in $K(U)^{h_v}$ with
$$
 \lambda+1/\lambda=U,\qquad \overline{\lambda^d}=\bar z .
$$
Indeed the unique dth root of $\bar z$ in an algebraic closure is a root of the separable quadratic $T^2+\bar U T+1$ and is purely inseparable over $Ew$. Thus it belongs to $Ew$, and the two simple lifts give the specified $\lambda$. Both $\lambda$ and $\lambda+1$ are units.

For $w(U)=u<0$, the two roots of the same quadratic lie in $K(U)^{h_v}$, one with value u and its reciprocal with value $-u$. For the first root divide by a monomial of value u and use the nonzero simple residual root in the normalized equation. The three monomials in f have values $w(z), 2du+3w(z), 5w(z)$. Except at $w(z)=du$ or $-du$ the least is unique and its exponent in z is odd. The resulting simple root recovers z over U,y. At a tie either the same normalized derivative is a unit, or the leading part of z matches that of the dth power of the root $\lambda$ of corresponding value. To check this last assertion, the two exact roots of $Z^2+GZ+1$ are the two dth powers and their values differ. Only the root at the value of z can cancel at the witnessed scale.

In either critical case use $z_0=\lambda^d$, $x=(z-z_0)/z_0$, and $k_0=z_0/G$. Then $w(x)>0$ and $k_0$ is coarse integral. If $x=0$ the claimed chart is immediate. Otherwise
$$
 \wp(y)=\Gamma x^2(1+x)(1+k_0 x)^2+c,\qquad
 \Gamma=b z_0^3 G^2 ,
$$
by factoring the polynomial at $z_0$. This expansion stays valid regardless of any algebraic relations among the coarse residues over Kw.

## An exact root in the clean cubic

If $w(\Gamma)\ge0$, recover y by its simple monic equation over U,x. Otherwise choose the monomials $m_\lambda,m_U$ at the values of $\lambda,U$, respectively, and put
$$
 M=b m_\lambda^{3d}m_U^{2d},\quad L=\lambda/m_\lambda,\quad V=U/m_U,\quad
 C=\Gamma/M=(L^3 V^2)^d.
$$
Thus $C,L,V$ are units and $M$ is a negative-value monomial. Shift $Y=y+\sqrt\Gamma\,x$. The equation now has linear term $\sqrt\Gamma\,x$, cubic term $\Gamma x^3$, and quartic and quintic terms $\Gamma k_0^2(x^4+x^5)$. The latter two have strictly higher value than the cubic. Away from $w(x)=-w(M)/4$ the two leading candidates have different values. Either the entire right side is integral or its normalized term of exponent one or three recovers x by a simple root over U,Y. All charts retaining U also have the selected $\lambda$ in their fine henselization.

At equality put $Z=M^{1/4}x$. The quartic is integral and the quintic is coarse positive. Choose a Laurent polynomial $c_0\in\mathbb F_2[t,t^{-1}]$ matching the nonpositive t-adic digits of their total coarse residue. Subtract its fine-small Artin–Schreier correction from Y and replace c by $c+c_0$. This correction is recoverable over U,Z. Writing $Z_1=\sqrt C\,Z$ gives exactly
$$
 \wp(Y_1)=M^{1/4}(Z_1+D Z_1^3)+(c+c_0),\qquad
 D=C^{-1/2}=J^{2^{m-2}},\quad J=L^{-3}V^{-2}.
$$
The coefficient extraction here is an exact identity at the actual point. No inference from genericity of a residue function is required.

Recovering J recovers $\lambda$ in any fine henselian retained field containing K. In fact $V=(m_\lambda L+(m_\lambda L)^{-1})/m_U$ has coarse-integral Laurent coefficients. If $u<0$ their values are zero and positive in one order or the other, and if $u=0$ both are zero and V is a unit at the chosen root. The equation $J L^3 V(L)^2=1$ therefore has a simple residue root at L, since its L-derivative is $J L^2 V(L)^2$, a unit. Once L is known, U follows from $\lambda+1/\lambda$.

Apply the [exact cubic reset](FOURTH_POWER_DESCENT.md) directly whenever D is displayed as a fourth power, irrespective of the value of the transformed fiber coordinate. The reset is a rational change with a rational inverse over the field of $\lambda$, preserving the additive constant. Each reset decreases the exponent of J by a factor four. After $\lfloor(m-2)/2\rfloor$ resets the coefficient is J or $J^2$ and the monomial scale $b_*$ still has negative value. In the first case a nonzero fiber coordinate $Z_*$ and the ordinate $Y_*$ determine J rationally. At $Z_*=0$ retain $\lambda,Y_*$. The same $Z_*=0$ exit applies when the coefficient is $J^2$. For that coefficient put $D_*=1+JZ_*$. At $D_*Z_*\ne0$, retaining $D_*,Y_*$ gives
$$
 Z_*=(\wp(Y_*)-c-c_0)/(b_*D_*^2),\qquad J=(D_*-1)/Z_* .
$$
At $D_*=0$ the ordinate satisfies the constant equation and $Z_*=1/J$. These charts recover the actual original point by the inverse shifts and the fine-small correction. The dimension-two finite-test theorem applies even when every residue computed along the way belongs to the lower coarse residue field.

This argument uses separation of the two critical roots at the scale of the chosen unit chart. When $w(U)>0$ their residues coincide at one, and $k_0$ can have negative value. The particular balance and tail estimate above then need a different argument. [Positive-value results for the sixteenth power](TWO_HIDDEN_POSITIVE_SHELLS.md)
