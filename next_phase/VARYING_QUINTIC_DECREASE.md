# Testing the descent on quintics with varying geometric moduli

> **Resolved follow-up.** The sixteenth-power exception in the tests below occurs. An exact local translation to a cubic settles it and every remaining coefficient under the same hypotheses. [Witness](QUINTIC_EXCEPTIONAL_WITNESS.md) · [Proof](QUINTIC_CRITICAL_TRANSLATION.md)

In the characteristic-two setup of the [prime-power descent](PRIME_POWER_DESCENT.md), consider
$$
 y^2+y=b\bigl(z+A(U)z^3+z^5\bigr)+c,\qquad
 A\in\mathbb F_2(t)(X)^\times .
$$
Take the same visible residue $u=\bar U$, monomial b of negative coarse value, and integral constant c. **Every affine branch transfers under the lower curve hypothesis when A is not a sixteenth power in the rational function field.** This covers nonconstant coefficients of arbitrarily large degree, including every monomial $A=X^n$ with $16$ not dividing $n$. The proof also applies to every branch for which one of the following tests terminates, whatever A is.

1. At z zero retain U,y. At nonzero positive or negative value scale z to a unit. The linear term or the quintic term, respectively, uniquely dominates and has nonzero derivative. Retain U,y to recover z by the simple coarse root. For unit z the derivative in z is $1+A(u)\bar z^2+\bar z^4$. If nonzero use the same argument. If $A'(u)\ne0$ retain z,y to solve for U. The normalized target $(y^2+y-c)/b$ is integral in the two unit cases.
2. Otherwise $A'=0$ as a rational identity and $A(u)=(\bar z+1/\bar z)^2$. By the diagonal p-basis argument A is an exact square, say $A=G^2$. Put $d=1+G(U)z+z^2$. The equation is now exactly
$$
 y^2+y=bz d^2+c,\qquad \bar d=0.
$$
If $d=0$ or $w(bd^2)\ge0$, the equation recovers y over U,z by a simple root. Otherwise retain y,d to recover $z=(y^2+y-c)/(bd^2)$. The equation $G(U)=(d-1-z^2)/z$ recovers U whenever $G'(u)\ne0$.
3. On a surviving branch $G'=0$ and $w(bd^2)<0$. The unit $T=y/(\sqrt b\,d)$ satisfies $\bar T^2=\bar z$. Consequently $G(u)=\bar z+1/\bar z$ is a square. The same p-basis argument forces $G=J^2$ in the rational function field. Thus a branch surviving these tests requires **$A=J^4$**. Extracting these two roots divides the degree by four, but the final equation still contains the quintic term. The next mixed coordinate supplies one further forced square.

## A mixed coordinate beyond the fourth power

Suppose $A=J^4$ and $w(bd^2)<0$, with $G=J^2$ as above. Put
$$
 a=1/(\sqrt b\,d),\quad T=ay,\qquad W=T^2+J(U)T+1 .
$$
Here $w(a)>0$, T is a unit, $z=T^2+aT+ca^2$, and $W$ reduces to zero since $\bar z=\bar T^2$ and $0=1+J(u)^2\bar z+\bar z^2$. In particular $J(u)=\bar T+1/\bar T\ne0$. Direct squaring gives
$$
 W^2=d+J(U)^2 aT+a^2\bigl(T^2+J(U)^2c\bigr)+c^2a^4. \tag{*}
$$
Write $\delta=w(d)>0$, $\eta=w(a)>0$, $e=s^\delta$ and $V=d/e$. Retaining U,W first recovers the actual T by the simple equation defining W, with derivative $J(U)$. For $\delta\ne\eta$, divide (*) by the smaller-value monomial of $e$ and $1/(\sqrt b\,e)$. After $d=eV$, the residual equation has one nonconstant term, a unit times V or $1/V$. It has a simple root, so d, z and y are recovered. This does not use the derivative of J.

At equality the monomial choices give $\sqrt b\,e^2=1$ and $a=e/V$. After division by e the reduced right side of (*) is
$$
 \bar V+J(u)^2\bar T/\bar V.
$$
If it has nonzero V-derivative, the same chart works. In the remaining case $\bar V^2=J(u)^2\bar T$, so $\bar T$ is square, and $J(u)=\bar T+1/\bar T$ is square as well.

There is a second chart at equality. Retain W,V, substitute $J(U)=(W-1-T^2)/T$ in (*), and again divide by e. Now its reduced right side is $\bar V+(\bar T^3+1/\bar T)/\bar V$. Its T-derivative is $(\bar T^2+1/\bar T^2)/\bar V$, nonzero because $\bar T=1$ would give $J(u)=0$. Recover T, then $J(U)$, and hence U if $J'(u)\ne0$. All divisions here are by units in the normalized variable or by retained nonzero constants. Even when both leading terms cancel, $W^2/e$ remains integral by (*). If this last recovery stalls, $J'=0$ as a rational identity. Its square residue established above now forces J to be a square over $\mathbb F_2(t)(X)$. Hence a surviving coefficient must be an exact **eighth power**.

## The eighth-power coefficient

In the exceptional equality case write $D=V=d/e$, so $a=e/D$ and $\bar D^2=J(u)^2\bar T$. Now let $J=S^2$. Put $H=K(U)^{h_v}$ inside the upper field. Since $\bar T$ is square, its square root satisfies $L^2+S(u)L+1=0$, whose derivative $S(u)$ is a unit. The separable-residue observation and coarse Hensel give $\Lambda\in H$ with $\Lambda^2+S(U)\Lambda+1=0$ and $\bar\Lambda^2=\bar T$. Set
$$
 T_0=\Lambda^2,\quad D_0=J\Lambda,\quad D_1=D-D_0,\quad \theta=T-T_0 .
$$
Both differences reduce to zero. The identities $T_0^2+J T_0+1=0$ and $D_0^2=J^2 T_0$ turn (*) into
$$
 D(J+\theta)^2\theta^2+eJ^2\theta
 = eD_1^2+e^2 C(T,D),\qquad
 C(T,D)=\frac{T^2+J^2c}{D}+\frac{c^2e^2}{D^3}. \tag{2}
$$
The rational error is integral on this unit chart.

- If $2w(D_1)\ge w(e)$, including $D_1=0$, then $w(\theta)\ge w(e)$. Otherwise the quadratic term on the left would have unique value $2w(\theta)<2w(e)$ while the right side has value at least $2w(e)$. Retain $U,D$, which gives $H$, $T_0$ and $D_1$ in the fine henselization. Insert $\theta=eL$ and $T=T_0+eL$ in (2), then divide by $e^2$. The residual equation in $L$ has unit derivative $J(u)^2$, since the dependence of the error on $L$ disappears upon reduction. Recover $\theta$ and the original coordinates.
- If $2w(D_1)<w(e)$, the unique leading term on the right has value $w(e)+2w(D_1)<2w(e)$. It follows that $2w(\theta)=w(e)+2w(D_1)$ and $w(\theta)>2w(D_1)$. Dividing (2) by $e D_1^2$ gives on reduction
  $$
  \overline{\theta^2/(eD_1^2)}\,\bar D_0 J(u)^2=1 .
  $$
  The first factor is the residue of a unit square, because $\sqrt e$ is a base monomial. Thus $\bar D_0 J(u)^2=J(u)^3\bar\Lambda=S(u)^6\bar\Lambda$ is a square. In particular $\bar\Lambda$ and $S(u)=\bar\Lambda+1/\bar\Lambda$ are squares. To recover coordinates when $S'(u)\ne0$, retain $\theta,D_1$. In the divided equation (2) express $S=\Lambda+1/\Lambda$, $J=S^2$, $D=J\Lambda+D_1$, and $T=\Lambda^2+\theta$. All denominators are units as functions of $\Lambda$ at its actual residue; the coefficients $\theta/D_1^2$ and $e/D_1^2$ have positive value. The residual coefficient function $S^6\Lambda=(\Lambda+1/\Lambda)^6\Lambda$ has derivative $S^6\ne0$. The retained constant factor $\theta^2/(eD_1^2)$ is a unit, so Hensel recovers $\Lambda$. Then recover $S(U)$ and $U$ when $S'(u)\ne0$. If $S'=0$ and $S(u)$ is square, the diagonal $p$-basis argument makes $S$ a rational square. Since $A=J^4=S^8$, this is the asserted sixteenth-power requirement.

For clarity, the $p$-basis check uses both conditions. A rational $R\in\mathbb F_2(t)(X)$ with $R'=0$ lies in $\mathbb F_2(t)(X^2)$. Write it there as $R_0(X)^2+tR_1(X)^2$. If $R(u)$ is square in $\mathbb F_2((t))$, nonsquareness of $t$ implies $R_1(u)=0$, and transcendence of $u$ implies $R_1=0$.

For each terminal recovery the two retained scalars have the whole point in their fine henselization, so the [bivariate argument](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) preserves finite mixed tests under its lower curve hypothesis. Constant $A$ also follows from the constant-curve argument. The remaining nonconstant sixteenth powers occur as *possible* exceptions only on the specified balanced, shallow branch. These necessary conditions do not establish that any such branch defeats transfer. No iterative invariant for these varying genus-two fibers has been proved.

## Why the extra cubic coefficient matters

For nonconstant A the genus-two geometric fibers vary in moduli. Each member is an Artin–Schreier double cover of the z-line with a single branch point at infinity of pole order five. The genus-two hyperelliptic map is unique. An equivalence over the algebraic closure with a fixed member would therefore induce an affine change of z, and a change of y by addition of a rational function of z (the unique nontrivial deck transformation adds one to y). The added function has no finite poles, and its degree is at most two by comparing pole orders in its Artin–Schreier difference. It cannot change the cubic coefficient. Under $z\mapsto az+v$, the quintic contributes no cubic term in characteristic two. Comparing leading coefficients between two members with the same b gives $a^5=1$, and comparing cubic coefficients then fixes A up to one of the finitely many factors $a^3$. In particular the geometric generic member is not equivalent to a fixed member at a constant coefficient. The same comparison with any constant Artin–Schreier equation of pole order five in reduced form fixes a to finitely many constants.

**Obstruction to the same reset.** Suppose $A=J(U)^4$ with J nonconstant. A birational change fixing U from this generic curve to a member with coefficient J and any new nonzero constant $b'$ would give an isomorphism over the algebraic closure of the base function field. In one direction coefficient comparison gives $b a^5=b'$ and $bJ(U)^4 a^3=b'J(U)$. Thus a is algebraic over the constant field and $J(U)^3=a^2$, impossible. This rules out the exact birational reset fixing U that worked for the clean family. A different parameter projection, a map that only lifts at the valued branch, or specialization of a finite list of tests is still possible. The first remaining monomial test is $A=U^{16}$ on the specified balanced branch with $2w(D_1)<w(e)$. There is no proof here that such a test defeats transfer.

[Exact identity checks](scripts/proof_decrease_checks.py)
