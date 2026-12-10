# Terminating degree descent in a moving wild four-pole family

> **Generalization.** The clean-equation descent extends to every prime and every exponent $p^r+1$. The reduction of the four-pole collision to this form below is specific to characteristic two. [All-prime proof](PRIME_POWER_DESCENT.md)

Research proof draft, 10 December 2026. In the characteristic-two moving four-pole family, the repeated-square calculation admits an exact change of variables. If the elementary lifting tests both stall, the nonconstant rational coefficient D is a fourth power. One can then replace it by its fourth root **in an equation of the same form**. Its rational degree is divided by four. This includes the formerly exceptional reciprocal separation $f(X)=1/((1+t)X)$.

## Scope

Use the monomial setup of the [two-collision note](DECREASE_COLLISION.md): a henselian lower field K and a henselian fine-immediate upper E, coarse residue fields inside $\mathbb F_2((t))$, coefficient field $\mathbb F_2(t)$ with trivial coarse valuation w, scales $s^\rho\in K$ for the rational values used in the charts, and $g=1+t$. In particular the relevant monomial constants have all iterated fourth roots in K. In the stated Hahn realization the coarse group is $\mathbb Q$. The argument also applies to an individual branch for which these scale choices and the stated hypotheses hold. Write $u=\bar U$ at the moving pair and assume the base residue $\bar x=u$ is transcendental over $Kw$. The fiber equation there comes from
$$
 j^2+j=x^3,\quad U=A(Z),\quad
 (B_0(Y)-U)\,U(U-a)(U-x)(U-x-af(x))=s^M,
$$
where $A(Z)=Z^2+(t^2+t)Z$, $B_0(Y)=Y^2+gY$, $a=s^\nu$, $\nu,M>0$, and now **every** nonzero $f\in\mathbb F_2(t)(X)$ is allowed. All points in this note belong to the affine locus of definition. The final transfer over K uses the project's unmarked lower curve scheme; the algebraic degree descent itself does not. The conclusion handles all affine branches over such a visible base, with arbitrary finite mixed tests.

The [previous calculations](DECREASE_COLLISION.md) give the simple-lift or joint-parameter charts away from the balanced moving annulus: at infinity, for coarse-integral target $B_0(Y)$, at isolated poles, at their splitting radius, near the outer pair, and when the two correction scales differ. Those steps hold already for general f as above. Here is the remaining step, independently organized around its degree invariant.

## Removing the integral error

In the balanced annulus let $V=(U-x)/e$, $T=kY$, $Q=UVT$, $q=Q-1$, with $e=s^\rho,\ k=e/s^{M/2}=a/e$. The values of $U,V,T,Q$ are zero, and $w(k)>0$, $w(e)>w(k)$. The exact equation derived in the linked note is
$$
 q^2+gkUVq=k\{f(U)/V+gUV\}+k^2 C(U,V),
$$
where C is rational with integral coefficients and denominators units on this chart. This uses $a=ek\in k^2\mathcal O_{K,w}$ and $f(U-eV)\equiv f(U)\pmod e$. Divide by $(gkUV)^2$. Put
$$
 y_0=q/(gkUV),\quad z=1/(gUV),\quad b=1/k,\quad D(X)=gXf(X).
$$
The resulting equation is $y_0^2+y_0=b(z+D(U)z^3)+C_0(U,V)$ with $C_0=C/(g^2U^2V^2)$ coarse integral. Choose $c\in\mathbb F_2[t,t^{-1}]\subset K$ to approximate its coarse residue to positive t-adic precision (use zero for positive coarse value). Then $v(C_0-c)>0$ for the fine valuation v, with zero error also allowed. The unique fine-small solution of $\eta^2+\eta=C_0-c$ belongs to $K(U,z)^{h_v}$ since $V=1/(gUz)$. Taking $y=y_0+\eta$ gives the **clean equation**
$$
 y^2+y=b\bigl(z+D(U)z^3\bigr)+c,\qquad w(b)<0,\quad w(c)\ge0. \tag{1}
$$
Once $U,z,y$ are recovered inside a fine henselian field, the same simple lift recovers the actual $\eta,y_0$ there. The displayed formulas recover $V,Q,T,x,Y$; $Z,j$ are recovered by their monic equations with simple coarse reduction and the actual residue roots. Thus the clean equation keeps the original witness, including exact equations. The scalar c may depend on that witness.

We use two residue facts throughout. First, a particular root with simple coarse reduction over $L=K(\text{retained scalars})^{h_v}$ lies in L if its residue is separably algebraic there and lies in Ew. Indeed Lw is henselian t-adically and contains the dense subfield $\mathbb F_2(t)$ of $\mathbb F_2((t))$. Approximating a simple algebraic root and applying t-adic Hensel puts it in Lw, and then coarse Hensel recovers the original root. Second, if a diagonal rational function $R\in\mathbb F_2(t)(X)$ has $R'=0$ and $R(u)$ is a square in Ew, then R is a square *in the rational function field*. The derivative condition puts it in $\mathbb F_2(t)(X^2)$, where it has the form $P(X)^2+tS(X)^2$ with $P,S\in\mathbb F_2(t)(X)$. Since t is nonsquare in $\mathbb F_2((t))$, evaluation forces $S(u)=0$. Transcendence gives $S=0$. The same statement applies to the inverse of a nonzero rational function.

## Either recover a coordinate or take a fourth root

The next argument applies to (1) for **arbitrary z**, which is important after a change of variables. U remains a coarse unit of the same transcendental residue throughout.

1. If z is zero, its value is already specified. If $w(z)\ne0$, retain U,y and normalize z by a K-scale of its value. On the right the dominant term is linear for $w(z)>0$ and cubic for $w(z)<0$; normalize the equation by the value of that term including b. The reduction has nonzero derivative at the normalized unit (three is odd). Thus the actual z is recovered. If $w(z)=0$ but $1+D(u)\bar z^2\ne0$, retaining U,y again gives a simple root. If $D'(u)\ne0$, retaining z,y gives a simple root in U. The normalization in the unit cases uses $(y^2+y-c)/b$, integral by (1).
2. A remaining branch therefore has $D'(u)=0$ and $D(u)\bar z^2=1$. Transcendence implies $D'=0$ identically. The square criterion gives $D=G^2$ exactly. Write $d=1+G(U)z$, so $w(d)>0$ or $d=0$. Then $z+D(U)z^3=(1+d)d^2/G(U)$. If $bd^2$ is integral, (1) is a monic equation in y with simple reduction; the actual y lies in $K(U,z)^{h_v}$.
3. Otherwise $w(bd^2)<0$. Then $2w(y)=w(bd^2)$ and $T_1=y/(\sqrt b\,d)$ is a unit. Dividing (1) gives
$$
 T_1^2+\frac{T_1}{\sqrt b\,d}
       =\frac{1+d}{G(U)}+\frac{c}{bd^2}.
$$
In reduction $\bar T_1^2=1/G(u)$. If $G'(u)\ne0$, retain $T_1,d$ and recover U by its simple root, then z and y. Otherwise the same square criterion proves $G=J^2$ exactly. A continuing nonterminal branch has forced **$D=J^4$**.

In each coordinate recovery, the normalized integral polynomial has unit denominators at the actual residue and a simple root after clearing them. The scale in step 1 need only match a single coarse value in the immediate base. No repeated approximation to a cut is involved.

## Exact reset and a well-founded integer

With $D=J^4$, set
$$
 v_1=J(U)z+1/J(U),\qquad z'=b^{1/4}v_1,\qquad y'=y+\sqrt b\,v_1 .
$$
U is unchanged and $J(U)$ is a unit. In characteristic two the identities are
$$
 z+J(U)^4z^3=J(U)v_1^3+v_1^2,\qquad
 y'^2+y'=b^{1/4}\bigl(z'+J(U)z'^3\bigr)+c. \tag{2}
$$
The change and its inverse are rational over $K(U)$. Equation (2) is exactly (1), with $b'=b^{1/4}$, still of negative coarse value, and $D'=J$ (here the prime denotes the new coefficient). The monomial root hypothesis persists. There is no error term to accumulate from one reset to the next.

For a nonconstant D let $n=\max(\deg P,\deg S)$ for its coprime numerator and denominator. A continuing reset replaces n by **exactly $n/4$**. There can be at most $\lfloor\log_4 n\rfloor$ such resets. If n is not divisible by four and a continuation is proposed, at least one of the preceding terminal tests must apply. If D is constant from the outset, (1) is a curve equation over K in z,y independent of U. Put $H_0=K(z,y)^{h_v}$, of transcendence degree at most one. Its one-scalar extension $H_0(U)^{h_v}$ contains the full witness. The [one-scalar specialization and lower curve result](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) descend its finite diagrams, just as the two-generator theorem does in the nonconstant terminal cases. This in particular handles $D=1$ for the reciprocal separation.

This proves termination and conditional guarded transfer for the indicated family, of unbounded rational degree. The invariant is applied to the actual coefficient of a fixed normal form. A general wild surface need not have cubic Artin–Schreier form, a single visible residue U, diagonal coefficients, or scales with iterated fourth roots in K. The argument gives no method for reaching this form from every input, and does not address nonconvex embeddings.
