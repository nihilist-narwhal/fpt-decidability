# The two FamB escapes and the Case 2-Sub benchmark

This note uses the fine valuation and the named \(p\)-basis \(t\) of A1. Thresholds may lie in any \(\mathbb Z\)-group. Write \(B_s=\{x:v(x)\ge s\}\), including \(v(0)=\infty\). T15 denotes the launchpad's single-equation bivariate Artin–Schreier transfer result. The ternary results below apply on the specified charts. The two replayed examples have \(a_0=0\), precision \(m=80\), and an independently adjustable square \(Z^2\).

## 1. Recovering the two finite escapes

Expand the **combined** polynomial \(G=tB_1^2+S\) in the sheared, rescaled \(U\) coordinate about the trial point, holding \(Y\) fixed. Translate \(U=u_2+t^rW\), and write \(G=\sum C_j W^j\). For \(C_2=c_0^2+t c_1^2\), replace \(Z\) by \(Z+c_0 W\). This absorbs the square part of \(C_2W^2\). The effective quadratic channel starts at \(\lambda=1+2v(c_1)\), the first **odd** degree of \(C_2\). A low even term in \(C_2\) cannot be used to measure this channel.

| FamB trial | \(r\) | \(\lambda\) | \(v(C_1)\) | Cubic through \(m\) | \(v(C_4)\) | Odd digit directions attained | Total image rank |
|---|---:|---:|---:|---|---:|---|---:|
| 42 | 3 | 71 | \(\ge81\) | zero | 79 | 71, 73, 75, 77, 79 | 46 |
| 78 | 2 | 69 | 78 | zero | 79 | 69, 71, 73, 75, 77, 79 | 47 |

Higher terms vanish modulo \(t^{81}\). In both rows \(2v(C_1)>80+\lambda\) and \(v(C_4)>\lambda\). These are exactly the separated perturbation bounds, now with the recomputed channel. Each image of the *increments* consists of all 41 even digit directions and exactly the indicated odd directions. Gaussian elimination on the binary coefficient matrix tested membership of each of the 81 digit vectors and calculated its rank. Both trial constants belong to the corresponding image. The frozen odd anchor was planted in the original experiment. Computing the whole image establishes more than recovering that one target. The previously reported derivative values, for example \(v(B_{1,U})=28\) and \(33\), also illustrate why residual vanishing at the trial precision needs a specified modulus before one can infer a geometric codimension.

There is a separate base-field slice for both examples. Let \(D_p(c)=\max_{h\in K}v(c-h^p)\), computed by the nonzero-index \(t\)-basis channels. For the **unscaled Taylor coefficients** \(g_j\) at the trial center one has
\[
 \begin{cases}
 v(g_j)+8j\ge81 & j\ \text{odd},\\
 D_2(g_j)+8j\ge81 & j>0\ \text{even}.
 \end{cases}
\]
In each case the first odd digit of \(g_2\) is at degree 65. Taking the low eight digits of \(u_2\), encoded as 0x38 in trial 42 and 0xe3 in trial 78, preserves the odd part of the target modulo \(t^{81}\). A change in \(Z\) absorbs its even part. This replaces \(U\) by a polynomial in \(t\) with base coefficients and leaves just \(Y,Z\). For the finite samples the input variables and shear already have standard finite representatives. The point of the eight-digit test is that it has the following rank-independent version.

**Slice lemma.** Let \(Z^p+G(U,V)\) have an integral upper witness at threshold \(m\), with \(G\) integral over the base. In its expansion in \(U\) about the witness let \(g_j\) be the evaluated Hasse coefficients. Suppose that a base integral polynomial \(C(V)\) satisfies \(v(C(v)-u)\ge h\ge0\). Suppose also that
\[
 v(g_j)+jh>m\quad(p\nmid j),\qquad D_p(g_j)+jh>m\quad(p\mid j,\ j>0).
\]
Then the slice \(U=C(V)\) still has an upper witness after adjusting \(Z\). Indeed, when \(p\mid j\), write \(g_j=d_j^p+e_j\) with \(v(e_j)=D_p(g_j)\). Its increment term differs from \((d_j(C(v)-u)^{j/p})^p\) by value \(>m\). The other increment terms already exceed \(m\). Subtract the sum of the indicated roots from \(Z\). These roots are integral by the basis decomposition. The remaining equation has base coefficients and transfers by T15 with zero linear coefficient, if T15 is assumed. If \(h\) is a standard integer, the low \(h\) digits of \(u\) supply a constant \(C\). The conclusion also works for nonstandard \(h\) whenever a suitable base slice is available. For \(Z^p-a_0 Z\) the same proof applies if \(a_0\) times the root adjustment has valuation \(>m\). A frozen transverse coordinate alone does not supply a base slice at arbitrary depth.

## 2. An extremality proof for separated channels, including mixed perturbations

Fix \(p\) integral input coordinates \(u_0,\ldots,u_{p-1}\). Put \(b_0=1\), take \(b_r\ne0\) integral, put \(\lambda_r=r+p v(b_r)\), and set
\[
 H(\mathbf u)=\sum_{r=0}^{p-1} t^r b_r^p u_r^p-a_0u_0+R(\mathbf u),\qquad
 D=1+\max_{0\le r<p}(\lambda_r-p).
\]
In particular \(D\ge0\). Coefficients may be evaluated at a fixed additional parameter. For each nonconstant monomial \(C\prod u_i^{e_i}\) of \(R\) and **each** \(i\) with \(e_i>0\), require
\[
 \begin{cases}
 p v(C)>(p-1)m+\lambda_i & p\nmid e_i,\\
 v(C)>\lambda_i & p\mid e_i.
 \end{cases}
\]
Assume \(pv(a_0)>(p-1)m\). A constant of \(R\) can be included in the target \(P\). Then in an A1+A2 field
\[
 (\exists\mathbf u\in\mathcal O^p)\ v(H(\mathbf u)-P)>m
 \ \Longleftrightarrow\
 (\exists\mathbf u\in\mathcal O^p)\ v(H(\mathbf u)-P)>\min(m,D-1).
\]

For the reverse implication take an A2 maximizer of the polynomial residual on the fine integral box. If its finite value \(\gamma\) is at most \(m\), the initial solution ensures \(\gamma\ge D\). Decompose the discrepancy \(P-H(\mathbf u)=\sum t^r h_r^p\). Use increments \(\delta_r=h_r/b_r\). Each channel has value \(\lambda_r+p v(\delta_r)\ge\gamma\). All increments are integral: a channel of class \(r\) below \(\lambda_r\) is at most \(\lambda_r-p<D\). The principal block corrects the whole discrepancy exactly. For a monomial perturbation telescope the product one coordinate at a time. In coordinate \(i\), the first possible increment exponent is \(q_i=p^{v_p(e_i)}\). The other factors are integral. If \(q_i\ge p\), the change has value at least \(v(C)+q_i v(\delta_i)>\lambda_i+p v(\delta_i)\ge\gamma\). If \(q_i=1\), then
\[
 p(v(C)+v(\delta_i))>(p-1)m+\lambda_i+p v(\delta_i)\ge p\gamma .
\]
The same calculation applies to \(-a_0u_0\). All errors have strictly larger valuation than the old discrepancy, contradicting maximality. This is one improvement at a maximizer, so nonstandard precision causes no termination issue.

For the launchpad's balanced nonzero channels put \(L=\min_{r>0}\lambda_r\); balance gives \(D\le L\). If the perturbations involve at least one nonzero-index input per monomial, setting those inputs to zero removes them. Conversely all such perturbations and the corresponding principal channels exceed \(\min(m,L-1)\) on the box, by the bounds above. It follows that the entire system at \(m\) is equivalent to the single row \(u_0^p-a_0u_0-P\) at \(\min(m,L-1)\). This recovers the displayed T18-Sep-Add equivalence and permits mixed nonlinear terms that can survive at precision \(m\). If the depths and effective precision are fixed over a base-defined one-parameter chart, with polynomial base target, T15 transfers the remaining bivariate row. Without balance the first equivalence still applies with \(D\). For the unperturbed principal block the uniform conductor \(D\) is sharp when \(D>0\), since the digit of value \(D-1\) in the last-starting channel is inaccessible.

In characteristic two at fixed transverse \(v\), this argument applies to the combined \(C_2\) of section 1 after removing its square part. For a term \(C_jW^j\) with even \(j\), one can remove its square part too if \(a_0=0\). With \(a_0\ne0\), shifting \(Z\) by \(dW^{j/2}\) also contributes a lower term from \(-a_0Z\). It must be retained or bounded. Applying a parameterwise theorem requires a separate argument to recover base coefficients and a fixed transfer threshold when the parameter varies.

**Eliminating a varying channel depth over the base.** A useful case does not require the effective threshold to be constant. Suppose \(a_0=0\), the principal coefficients have the form \(t^r b_r(V)^p\) with base integral polynomials \(b_r\), and the target is
\[
 P(V)=\sum_{r=0}^{p-1}t^r P_r(V)^p
\]
with base integral polynomials \(P_r\). This last hypothesis includes every integral target polynomial in \(V^p\). The perturbation coefficients can be arbitrary integral polynomials in \(V\). In addition to the displayed increment inequalities, require each perturbation coefficient at the witness to have value at least \(\min(D,m+1)\). At this lower precision the perturbed and principal rows agree everywhere on the input box. Section 2, applied separately to both rows, makes their feasibility at full precision equivalent. Pure principal feasibility at a given \(V\) is exactly
\[
 r+p v(P_r(V))\ \ge\ \min(m+1,\ r+p v(b_r(V)))\qquad(1\le r<p).
\]
Indeed a deficient target slot cannot be canceled by other residue classes, while a sufficiently divisible slot can be matched by setting \(u_r=P_r/b_r\), or by zero if it already vanishes through \(m\). The zeroth coordinate is free. Preserve the nonzero slopes and all the hypotheses above as univariate valuation comparisons on the base polynomials. Their conjunction transfers by joint one-variable pinning over A1: at a non-base pin radius the Taylor minima are unique and their finitely many linear comparisons transfer by Presburger elimination; at a base radius one matches the leading residue. Zero polynomials and base input points are handled directly. This proves transfer for the indicated problem with a varying cutoff, including unbalanced channels. A2 is invoked only on the fine box. [Earlier joint pinning proof](../core_spine/LAUNCHPAD_AUDIT.md)

For the characteristic-two charts in particular, it suffices for the combined quadratic coefficient and the constant target to be polynomials in \(V^2\) (or to have explicit base-polynomial decompositions into square and \(t\)-square slots). Absorb the quadratic coefficient's square slot by shifting \(Z\) by that slot's root times \(W\). For the single remaining odd channel, \(D=\lambda-1\) when \(\lambda\ge1\); the strict perturbation bounds already imply the extra low-precision condition. Thus variable \(\lambda(V)\) is allowed here without T15. The two finite-fiber computations alone place no such polynomial support restriction on a general transverse parameter.

## 3. The implicit-Hensel bounds need an endpoint check

The updated verifier's 957-case corollary calculation assumes the quadratic obstruction to one-variable Newton–Hensel comes from \(t(B_{1,Y})^2\). The actual quadratic Hasse coefficient also includes \(D_Y^{(2)}S\). This changes the claimed strict linear bound even with \(B_1\) exactly linear and no higher powers of the moving variable.

Take \(n\ge2\), \(m=4n+1\), and in characteristic two set
\[
 a_0=0,\quad B_1=Y+1+t^n,\quad S=X(Y+1)^2+t^{2n+1}Y,\quad
 (x,y,z)=(1,1,t^{2n+1}).
\]
The support of \(S\) has no even-even exponent pair. Its value has \(\Lambda=2n+1\), so \(\nu_B=n\), and \(B_{1,Y}=1\). The residual of \(Z^2+tB_1^2+S\) has value \(4n+2\). In the \(Y\)-direction the first two Taylor coefficients are \(t^{2n+1}\) and \(1+t\), so the strict Newton test at \(j=2\) fails at equality. The first derivatives in the \(X,Z\) directions vanish. The exact implicit chart is \(Y=1+t^n+t^nW\). Its linear coefficient coming from \(S\) is \(t^{3n+1}\). Therefore
\[
 2v(c_1)=6n+2=m+1+2\nu_B .
\]
This refutes the automatic **strict** bound in the stated corollary. The separated theorem with its explicit strict hypotheses survives.

Equality can remove a real image digit. With the same \(m\), consider \(Z^2+t^{2n+1}W^2+t^{3n+1}W\) and target \(t^m\). The scalar lower-precision condition holds with \(Z=0\). If \(v(W)<n\), the quadratic term has strictly smaller odd value than \(m\) and the linear term. If \(v(W)>n\), both terms exceed \(m\). At \(v(W)=n\), their top residues cancel since \(\bar w^2+\bar w=0\) in \(\mathbb F_2\). In every case a free square cannot supply the missing odd digit. This example concerns the weakened separated criterion, not failure of existential transfer.

**An exact replacement at this endpoint.** In a characteristic-two A1+A2 field take the additive separated map
\[
 H(z,w)=z^2-a_0z+t b^2w^2+cw+\sum_{k\ge2}d_k w^{2^k}
\]
with a finite sum, \(\lambda=1+2v(b)\le m\), \(2v(c)=m+\lambda\), \(2v(a_0)>m\), and \(v(d_k)>\lambda\). Then \(m\) is odd and \(h=(m-\lambda)/2\) lies in the fine group. For any target admitted by the scalar test at cutoff \(\lambda-1\), section 2 at cutoff \(m-1\) supplies a lift with discrepancy in \(B_m\). Its discrepancy in \(B_m/B_{m+1}\) is **independent of the lift**. It is the single additional bit to test.

Indeed for an increment \((z,w)\) write \(\theta=\min(2v(z),\lambda+2v(w))\). Below \(m\) the leading value is exactly \(\theta\) by distinct parity: \(2v(cw)=m+\lambda+2v(w)\ge m+\theta>2\theta\); the \(a_0\) and higher terms are also strictly above \(\theta\). Thus an increment with output in \(B_m\) must have \(\theta\ge m\). Now \(2v(z)>m\) and \(v(w)\ge h\). At \(v(w)=h\), the two terms of value \(m\) cancel over \(\mathbb F_2\). All other terms exceed \(m\). Therefore \(H(\mathcal O^2)\cap B_m\subseteq B_{m+1}\), proving the assertion by additivity. For \(m=\lambda\), the initial approximation uses the lower scalar test directly. This classifies the endpoint even at nonstandard precision. Transferring the resulting bit as a function of a free input is a separate question.

## 4. Exact solution of the launchpad's Case 2-Sub benchmark

The question is **which input \(V\)** admits a \(Y\), including any prescribed valuation class. Existence of the all-zero witness alone gives no information about this question. The following family includes the stated benchmark with \(\pi=t^{15}\).

Let \(K\) satisfy A1 in characteristic two. Take \(\pi\in K\) of value \(s\ge7\), put \(N=6s+11\), \(H=s+5\), \(L=\lceil(N-2)/4\rceil\), and \(n_0=\lceil H/5\rceil\). Use
\[
 V=E^2+tO^2,\quad E=E_0^2+tE_1^2,\quad O=O_0^2+tO_1^2.
\]
For integral \(V\), there exists integral \(Y\) with
\[
 v\big(Y^4+(V+V^3)^2+\pi^4(V^3+tV^5)\big)\ge N
\]
if and only if
\[
 v(E)\ge n_0,\qquad (1+E^2)O\equiv\pi EE_1\pmod{B_L}.
\]

**Two basis splittings.** The target for \(Y^4\) is \(M^2+tT^2\), with
\[
 M=V+V^3+\pi^2(VE+tV^2O),\qquad T=\pi^2 V(O+VE).
\]
Expanding recovers the target exactly. Its odd-coordinate condition is \(v(V)+v(O+VE)\ge H\). Its second coordinate condition is \(v(\lambda_1(M))\ge L\), since the off-square contribution in \(M^2\) has value \(2+4v(\lambda_1(M))\). Here
\[
 \lambda_1(M)=(1+V)O+\pi(EE_1+OE_0+VO_0).
\]
When both conditions hold one may take \(Y=\lambda_0(M)\).

**Units and low values.** A unit \(V\) forces \(E\) to be a unit. The first condition forces \(O\) to be a unit as well. Since \(L\ge s\), the second condition would force \(v(1+V)\ge s\). But \(1+V=(1+E)^2+tO^2\) has value 1 when \(E\) has residue 1. Thus units are impossible. For nonunit \(V\), the second condition first forces \(v(O)\ge s\), since \(1+V\) is a unit. If \(0<v(E)=n<n_0\), then \(3n<s\), \(v(V)=2n\), and \(v(O+VE)=3n\). The first condition would give \(5n\ge H\), a contradiction. Indeed \(5n<s+5\) and \(s\ge7\) imply \(3n<s\) by discrete rounding (at \(s=7\), \(n\le2\)). This reasoning includes arbitrary-rank \(\mathbb Z\)-groups.

**Solving the remaining conditions.** With \(v(E)\ge n_0\) and \(v(O)\ge s\), one has \(v(V)\ge2n_0\). Both \(2n_0+s\ge H\) and \(5n_0\ge H\), so the first condition is automatic. In the second, replace \(V\) by \(E^2+tO^2\). The terms \(tO^3,\ \pi OE_0,\ \pi VO_0\) have values at least \(1+3s,\ 2s,\ s+2n_0+\lceil s/2\rceil\). These all exceed or equal \(L\) for \(s\ge7\), using \(v(O_0)\ge\lceil s/2\rceil\). This leaves the displayed linear congruence in \(O\). Conversely the displayed congruence forces \(v(O)\ge s\), so all these estimates apply. Since \(1+E^2\) is a unit, it gives the parametrization
\[
 O=\frac{\pi EE_1}{1+E^2}+\epsilon,\qquad v(\epsilon)\ge L .
\]

The finite attainable orders are exactly \(2n\) for \(n\ge n_0\) and \(1+2h\) for \(h\ge L\). For an even order choose \(v(E)=n\) and the displayed \(\epsilon=0\), so \(v(O)>n\). For an odd order choose \(E=0\). Conversely an odd value requires \(v(O)<v(E)\), in which case the congruence forces \(v(O)\ge L\). For \(s=15\) these give even orders starting at **8** and odd orders starting at **51**. This settles the named benchmark, and permits \(\pi\) of nonstandard value in the family. It does not settle Case 2-Sub for arbitrary input polynomials.

## Evidence and scope

The two launchpad verifiers were rerun unchanged and passed 12,077 and 2,576 checks respectively. The implicit corollary's verifier input and the counterexample above explain why those counts coexist. The new checks are independently reproducible with unbuffered Python and warnings as errors.

- [Frozen-fiber replay and base slices](../notes/verify_escape_replay.py) covers both extracted trials, both image matrices and both eight-digit slices.
- [Mixed-channel image and endpoint verifier](../notes/verify_separated_extremality.py) checks entire truncated images at \(p=2,3,5\), including unbalanced channels, seven explicit endpoint obstructions, 24 endpoint image calculations and 7,936 varying-cutoff targets.
- [Case 2-Sub chart verifier](../notes/verify_case2sub_charts.py) compares the chart against 102,834 direct fourth-power tests, including 17,087 benchmark pairs. These are specified finite tests, not counts of all infinite-series inputs.

The extremality argument is a deduction from the launchpad's fine-box axiom. Published background on extremality and the known existential fragments is in [Anscombe–Kuhlmann](https://arxiv.org/abs/1407.3759) and [Anscombe–Fehm](https://arxiv.org/abs/2601.17395). The full first-order decidability problem remains open here.
