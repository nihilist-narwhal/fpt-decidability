# The separated critical-point balance with two hidden directions

Use the hypotheses and notation of [the hidden quintic](HIDDEN_QUINTIC_UNITS.md). Thus $\wp(y)=b(z+U^{16}z^3+z^5)+c$ in characteristic two, $b=s^{-B}$ with $B>0$, and $w(c)\ge0$. All scales below are base monomials $s^r$ of the required coarse values, with their indicated roots in $K$. The conditional transfer input is the two-scalar theorem. Neither coordinate requires a transcendental coarse residue.

Put $u=w(U)>0$ and $d_0=z^2+U^8z+1$. In the region $w(d_0)>16u$, the preceding note leaves only the balance
$$
 0<u<B/48,\qquad w(d_0)=B/4+4u .
$$
**Every witness at this balance transfers.** In particular $B=64,u=1,w(d_0)=20$ transfers, irrespective of the remaining residue choices. Combined with the preceding note this handles every witness in the separated region $w(d_0)>16u$. The argument does not address a witness at $w(d_0)=16u$.

## The two lower terms at the first balance

There is an actual $\lambda\in E$ with $U=\lambda+1/\lambda$, $z_0=\lambda^8$, $w(\lambda+1)=u/2$ and $h=z-z_0$ of value $B/4-4u$. Subsequent charts may retain $\lambda$ by retaining its normalized displacement. Write
$$
 \rho=u/2,\quad \lambda=1+s^\rho V,\quad
 M=B/4-4u,\quad L=4u,\quad N=20u-B/4 .
$$
The unit $V$ may vary with the witness, and $N$ may be negative. Put
$$
 \gamma=(M-N)/4=M/2-L=B/8-6u>0,\qquad p_0=M/4=4\rho+\gamma/2.
$$
Here $p_0$ is a coarse value. Set $h=s^M\lambda^6V^{-8}X$, so $X$ is a unit. The full Artin–Schreier shift of [the critical-point equation](HIDDEN_QUINTIC_UNITS.md) gives exactly
$$
 \wp(Y)=P(X+X^3)+QX^5+R X+c,\qquad
 P=s^{-M}V^8\lambda^2,\quad Q=s^{-N}\lambda^{30}V^{-40},\quad R=s^{-L}\lambda^8 V^{-8}. \tag{1}
$$
For example the two lower terms before this substitution are $b^{1/4}\lambda^2h$ and $bh^5$. Thus (1) keeps both even when both have negative value. At $\bar X\ne1$ the reduced $X$-derivative after division by $s^{-M}$ is nonzero. Retain $V,Y$ and recover $X$.

## Recenter before comparing scales

Let $\alpha=s^\gamma\lambda^7 V^{-12}$. The identities $Q/P=\alpha^4$ and $R/\sqrt P=\alpha$ use the specified monomials. Coarse Hensel in $K(V)^{h_v}$ gives the unit $r$ with
$$
 r+1=\alpha^2 r^2,\qquad \bar r=1 .
$$
The residual derivative is one. Moreover $r=r_1^2$ for $r_1=1+\alpha r$. The identity $P(1+r^2)+Qr^4=0$ shows that $r$ simultaneously kills the value and the derivative of $P(X+X^3)+QX^5$. This step works even when two of the lower scales coincide.

On $\bar X=1$ put $a=X-r$. For $a=0$ retain $V,Y$. Otherwise $w(a)>0$. Expand (1) about $r$ and remove the squares $Qr a^4$, $Pr a^2$ and $Rr$ by one Artin–Schreier shift each. All three square roots lie in the retained coefficient field with $a$ adjoined. This gives
$$
 \wp(Y_1)=P a^3+Q a^5+\sqrt{Qr}\,a^2+(\sqrt{Pr}+R)a+\sqrt{Rr}+c. \tag{2}
$$
The linear coefficient is exactly $\sqrt P(r_1+\alpha)=\sqrt P(1+\alpha^3 r^2)$. Its parenthesis is a unit. The quintic is strictly above the cubic since $N<M$, and the quadratic is strictly above the linear term since $N<M$ and $w(a)>0$. Having retained $V,Y_1$, subtract the known constant $\sqrt{Rr}+c$. The only tie between leading terms in $a$ is $w(a)=M/4=p_0$. At any other value scale $a$ to a unit. The resulting equation has a simple root with surviving exponent one or three.

## Normal form at the last balance

Put $a=s^{p_0}V^{-2}W$ with $W$ a unit, and define
$$
 H=s^{3\gamma/2}\lambda^{11}V^{-18}r,\qquad t_*=-p_0+\rho=-3\rho-\gamma/2.
$$
In (2) the cubic and linear terms together, and the final nonconstant term, are exactly
$$
 s^{-p_0}V^2(\lambda^2W^3+\lambda W+H^2W)
       +s^{-4\rho}\lambda^4 V^{-4}r_1. \tag{3}
$$
Indeed $\lambda\alpha^3 r^2=H^2$. The other variable terms $Qa^5$ and $\sqrt{Qr}\,a^2$ have values $5M/4-N>0$ and $(M-N)/2>0$. They remain in the equation and are above $t_*$.

Below, saying a remainder is above $t_*$ means it is a sum of base monomials of value strictly greater than $t_*$ times integral rational expressions regular on the unit chart. Thus scaling the equation by any value at most $t_*$ also kills the derivatives of these terms on reduction. Square removal always means an exact shift, replacing $K_1^2$ by $K_1$ on the right and adding $K_1$ to the $Y$-coordinate.

1. For the last term of (3), substitute $r_1=1+\alpha r$. The first summand $s^{-4\rho}\lambda^4V^{-4}$ is a square with root of value $-2\rho>t_*$. The other is $s^{-4\rho+\gamma}\lambda^{11}V^{-16}r$. Use $\lambda^{11}=\lambda^{10}(1+s^\rho V)$ and $r=r_1^2$. Its square part has root of value $-2\rho+\gamma/2>t_*$. The remaining part has value $-3\rho+\gamma>t_*$. This disposes of the constant term even when $\gamma$ is arbitrarily small and positive.
2. Set $Z=W-1$, which is integral. Expand $\lambda^2 W^3+\lambda W$ as
   $$
   Z^2+Z^3+s^\rho V(1+Z)+s^{2\rho}V^2(1+Z)^3.
   $$
   The last term with prefactor $s^{-p_0}V^2$ is above $t_*$. Remove the square $s^{-p_0}V^2Z^2$, whose root has value at least $-p_0/2>t_*$. Similarly remove the constant square $s^{-p_0}V^2H^2$ coming from $H^2W$; its root has even larger value. The terms left to inspect in (3) are
   $$
       s^{-p_0}V^2(Z^3+H^2Z)+s^{-p_0+\rho}V^3(1+Z).
   $$
3. Put $T=Z+H$, integral since $w(H)=3\gamma/2>0$. Then $Z^3+H^2Z=T^3+HT^2$. Again use $\lambda^{11}=\lambda^{10}(1+s^\rho V)$ and $r=r_1^2$ in $H$. The square part of $s^{-p_0}V^2HT^2$ has root of value at least $-p_0/2+3\gamma/4>t_*$. Its remaining part has value at least $-p_0+3\gamma/2+\rho>t_*$. Since the $H$ part of $1+Z=1+T+H$ is also above threshold, the final shifted equation has the form
   $$
        \wp(Y_*)=s^{-p_0}V^2T^3+s^{-p_0+\rho}V^3(1+T)
                      +\text{terms above }t_* . \tag{4}
   $$
   The constant $c$ belongs to the remainder since $t_*<0$.

If $0\le w(T)<\rho/3$, the cubic in $T$ uniquely leads. Retain $V,Y_*$ and recover $T$ using its simple normalized derivative. At $w(T)=\rho/3$ the same derivative is nonzero; the other leading term is constant in the normalized $T$ on reduction. If $w(T)>\rho/3$, including $T=0$, retain $T,Y_*$. Then the reduced right side at value $t_*$ is $\bar V^3$, with derivative $\bar V^2\ne0$. In this last chart $r$ is an algebraic function of $V$. Recover $V,r$ simultaneously by adjoining $r+1=\alpha^2r^2$ to the normalized equation. Its reduction is $\bar r+1=0$ with unit $r$-derivative. Since all remainders in (4) vanish on reduction, this joint system has invertible reduced Jacobian. The actual separable residue tuple lies in the retained residue field by the completion observation; coarse Hensel recovers its actual lift.

All the shifts and substitutions invert over the recovered coordinates, giving $\lambda,U,h,z,y$ in the fine henselization of the two retained scalars. The [two-scalar transfer theorem](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) therefore preserves every finite mixed guard under the stated lower curve hypothesis. For $B=64,u=1$ one has $\rho=1/2$, $M=12$, $L=N=4$, $\gamma=2$ and $p_0=3$. The last split is at $w(T)=1/6$.


The [independent proof of this same tie](QUINTIC_INTERMEDIATE_TIE.md) uses a different final factorization. The [symbolic checker](scripts/quintic_separated_checks.py) verifies the monomial scaling, both center identities, the successive Artin–Schreier shifts, and the strict excess weights of all 199 monomials in the final remainder.

No assertion $Fw=Kw$ is used in the separated calculation. If a witness field $F$ has coarse residue transcendence degree zero, $Fw/Kw$ is algebraic by definition. Under the project's additional hypotheses it is trivial: $Kw$ is henselian and dense in its $t$-adic completion $\mathbb F_2((t))$, and its $p$-basis $t$ remains independent in that completion. Thus the completion is separable over $Kw$, and Hensel approximation of any simple algebraic root there places it in $Kw$. This also holds for $Fw\subseteq Ew\subseteq\mathbb F_2((t))$. [Coarse residue argument, §4](LATER_PROOF_STRESS_TEST.md#4-a-positive-result-in-every-dimension-when-the-coarse-residue-sees-all-parameters)
