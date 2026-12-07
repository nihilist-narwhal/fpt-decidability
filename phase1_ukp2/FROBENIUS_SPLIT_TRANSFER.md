# Transfer after splitting the two highest Frobenius powers

Let \(K_1\subseteq K_2\) be as in the launchpad. Use the fine valuation, residue field \(\mathbb F_p\), common uniformizer and \(p\)-basis \(t\), and \(v(0)=\infty\). Write \(B_d=\{u:v(u)\ge d\}\). All thresholds are field-group values, possibly nonstandard. T15 below means the specific single-equation transfer assertion for \(Y^p+a(X)Y-b(X)\) with integral polynomial coefficients and a fixed base threshold. This note uses T15 as an input from the launchpad. The other lemmas have their own proofs here. No saturation hypothesis enters the transfer.

**Main result.** For every \(e\ge1\), put \(q=p^{e-1}\). T15 implies \(\mathrm{UKP}_2\) for every
\[
 F(X,Y)=Y^{pq}+a(X^q)Y^q-b(X^q),\qquad a,b\in\mathcal O_1[X].
\]
The degrees in \(X\), the coefficient valuations and the target precision are unrestricted. The result also holds for simultaneous equations of this shape with different exponents \(e\) and different precisions, together with arbitrary affine-linear-in-\(Y\) bounds. The reduction uses two field variables throughout. There is no high-remainder assumption and no iteration indexed by the precision.

## 1. The image of a ball under an additive polynomial of degree \(p\)

In any henselian field of characteristic \(p\), let \(L(U)=U^p+aU\), and set \(\sigma(d)=\min(pd,v(a)+d)\). For finite group values \(d,N\) one has
\[
 L(B_d)+B_N=(L(K)+B_N)\cap B_{\min(N,\sigma(d))}.
\]
The forward inclusion is the ultrametric inequality. For the reverse, take \(b\) on the right. If \(N\le\sigma(d)\), \(0\) is a witness. Otherwise choose \(u\) with \(v(L(u)-b)\ge N\), so \(v(L(u))\ge\sigma(d)\). If \(v(u)\ge d\), use \(u\). If \(v(u)=\lambda<d\), then the smaller of \(p\lambda\) and \(v(a)+\lambda\) is strictly below \(\sigma(d)\). Thus the two values must tie and their leading residues must cancel. In particular \(a\ne0,\ v(a)=(p-1)\lambda\), and \(-a/u^{p-1}\) is a principal unit. Hensel gives a principal unit \(z\) with \(z^{p-1}=-a/u^{p-1}\), also when \(p=2\). Now \(k=uz\) lies in the exact kernel of \(L\) and \(v(u-k)>\lambda\). Unless \(u=k\), the linear term dominates at \(u-k\), giving \(v(L(u))=v(a)+v(u-k)\). Since \(\sigma(d)=v(a)+d\), it follows that \(v(u-k)\ge d\). Subtracting this kernel element preserves the full error. When \(a=0\), the nonintegral-to-the-ball case is impossible directly by \(v(u^p)=pv(u)\).

For a moving ball \(c+B_d\), apply the formula to \(b-L(c)\). Global approximate solvability of \(L(Y)=b\) is invariant under translating \(Y\) by \(c\). The only extra test for a solution in the ball is
\[
 v(L(c)-b)\ge \min(N,pd,v(a)+d).
\]
This is why simply trying \(Y=c\) demands too much.

## 2. Preserving univariate valuation conditions

The following local parameterization makes it possible to apply an unguarded bivariate transfer theorem to a problem with conditions on its first variable. Assume A1. Fix an integral \(x\in K_2\) and finitely many univariate polynomials over \(K_1\), with linear comparisons on their finite valuations and base constants. Rational function conditions are allowed after listing nonzero numerators and denominators. If the inclusion of value groups is cofinal, there is a polynomial \(\phi\in\mathcal O_1[V]\) with \(x\in\phi(\mathcal O_2)\) such that these comparisons and required nonvanishings hold for every \(\phi(V)\), \(V\in\mathcal O_1\), when they hold at \(x\). The construction preserves the selected branches of finite disjunctions as well. The cofinality assumption can be replaced by the boundedness of the pinning radius from above by some base value.

If \(x\) is in the base take a constant chart. Otherwise it is transcendental by relative algebraic closure. Take the joint root center \(c\) of the listed polynomials and \(X\), as in the [pinning proof](../core_spine/LAUNCHPAD_AUDIT.md). It is integral, \(\rho=v(x-c)\ge0\), and all the polynomial values at \(x\) equal the minima of their Taylor term values at radius \(\rho\). If \(\rho\in\Gamma_1\), match the leading residue of \(x-c\) to choose \(c'\in K_1\) with \(v(x-c')\ge\rho+1\). Every element of \(c'+B_{\rho+1}\) has the same polynomial values as \(x\), since the changes in Taylor terms are strictly above their old minima. Parameterize this ball by an affine polynomial.

Otherwise each Taylor minimum is unique. A tie would put a positive multiple of \(\rho\) in the pure subgroup \(\Gamma_1\). The strict comparisons selecting the minima and all the given valuation conditions now reduce to linear comparisons in one group variable. An equality with nonzero slope cannot hold at \(\rho\). Division with remainder in the base \(\mathbb Z\)-group rounds the finitely many rational lower and upper endpoints. Choose base \(\alpha,\beta\) so that \(0\le\alpha<\rho<\beta\) and all these comparisons hold on \([\alpha,\beta]\). Use any base upper bound above \(\rho\) when there is no upper constraint. Each of the gaps to \(\rho\) exceeds every standard integer, by discreteness and \(\rho\notin\Gamma_1\).

Fix a standard \(l\ge2\) prime to \(p\). Choose \(A\in K_1^\times\) with \(v(A)\in[\alpha,\alpha+l-1]\) and \(\rho-v(A)\in l\Gamma_2\), using division with remainder. Choose \(D\in\mathcal O_1\) with \(\rho<v(A)+v(D)\le\beta\) and \(v(D)\notin l\Gamma_1\), possible by changing the upper endpoint by at most \(l\) standard units. For every integral \(V\), the value of \(A(V^l+D)\) is \(v(A)+\min(lv(V),v(D))\), between \(\alpha\) and \(\beta\). The distinct classes also stay distinct in the upper field. We can multiply \(A\) by a nonzero residue scalar so that \(x=c+A(V^l+D)\) has an integral upper-field solution. Indeed take \(w\) of value \((\rho-v(A))/l\), match the residue of \((x-c)/(Aw^l)\) to 1, and observe that \(D/w^l\) has positive value. The difference is a principal unit with an \(l\)-th root by Hensel. This proves the parameterization with \(\phi(V)=c+A(V^l+D)\).

For the bounded polynomial systems below, cofinality is **unnecessary**. In the only leftover case \(\rho\) exceeds every base value. Replacing \(x\) by \(c\) preserves the entire original system at the given integral \(y\): the difference in each integral polynomial evaluation has value at least \(\rho\), higher than every required finite base threshold. At \(c\), transfer simultaneous one-variable bounds on \(y\) by the joint pinning lemma (or the one-variable packed bound). This argument is for the original finite-precision predicates. Arbitrary auxiliary nonvanishings at \(x\) need not survive specialization to \(c\).

## 3. From one monic degree-\(p\) row to a system

Consider a main row and any number of linear rows on integral \(X,Y\),
\[
 v(Y^p+a(X)Y-b(X))\ge N,\qquad
 v(A_i(X)Y-B_i(X))\ge N_i ,
\]
with integral polynomials and nonnegative base precisions. Include the row \(v(Y)\ge0\). At an upper-field witness, each nonzero slope gives a ball with center \(c_i=B_i/A_i\) and radius \(d_i=N_i-v(A_i)\). A vanishing slope gives only \(v(B_i)\ge N_i\). Pick a tightest nonzero slope \(r\), with \(d=d_r=\max_i d_i\ge0\), and put \(c=c_r\). Since there is a witness, \(c\) is integral and lies in every other row ball. Thus the linear constraints together are exactly \(Y\in c+B_d\).

Keep the conditions on \(x\) that give this description: nonzero pivot, the slope branches, maximality of \(d_r\), the constraints at \(c\), and the one extra inequality from section 1 for \(L(Y)=Y^p+a(x)Y\). These are finitely many univariate valuation comparisons. For example, if \(s=v(A_r)\), the last inequality can be written
\[
 v\!\left(B_r^p+a B_r A_r^{p-1}-b A_r^p\right)
 \ge \min\big(N+ps,\ pN_r,\ v(a)+(p-1)s+N_r\big).
\]
Zero polynomials are treated directly. Vanishing at an algebraic input reduces to the base-input case. If the joint pin radius is above the entire base group, section 2 specializes the original system immediately. Otherwise parameterize \(X=\phi(V)\) by section 2. The upper witness satisfies the **single monic** main row in \(V,Y\). Its coefficients are integral base polynomials and its precision is still \(N\). Invoke T15 (precision zero is automatic). At the transferred \(x_1=\phi(v_1)\), the retained univariate comparisons hold and the main row has an approximate solution. Section 1 gives a solution in \(c(x_1)+B_{d(x_1)}\), satisfying every linear constraint and integrality. No bound on \(N-d\) or on the valuation of a pivot denominator was used.

Several monic degree-\(p\) rows are allowed. Keep one with the largest precision. Subtract it from each remaining row. The \(Y^p\) terms cancel and the differences become linear at the respective remaining precisions. Nonnegative precisions suffice for integral rows.

## 4. Applying this to arbitrary \(e\)

Expand the coefficients uniquely in the \(q\)-basis and use the input exponents to take roots of the monomials:
\[
 a(X^q)=\sum_{r<q}t^r A_r(X)^q,\qquad
 b(X^q)=\sum_{r<q}t^r B_r(X)^q .
\]
The new polynomials are integral by the distinct value classes and fine discreteness. With
\[
 G_0=Y^p+A_0(X)Y-B_0(X),\qquad
 G_r=A_r(X)Y-B_r(X)\quad(0<r<q)
\]
one has the polynomial identity \(F=\sum_{r<q}t^r G_r^q\). Thus \(v(F)>m\) is exactly \(v(G_r)\ge N_r\) for all \(r\), where \(N_r=\lceil(m+1-r)/q\rceil\). All \(N_r\) are base values and are nonnegative for \(m\ge0\). This is section 3. Multiple original equations give multiple monic main rows and finitely many linear rows. Inputs already in the base, the zero polynomial rows, and \(q=1\) are included.

This includes genuinely low mixed terms relative to \(Q=pq\). An input term \(X^q\) lies outside the \(Q\)-multiple exponent class and has valuation zero at a unit witness, yet it becomes linear in \(X\) in the new main row. For instance \(F=Y^{pq}+t a(X^q)Y^q-X^q-t b(X^q)\) is covered for arbitrary integral \(a,b\). One can require \(x\) and \(y\) to be units on cofinal pairs: use the chart for the input condition, and after selecting the nonzero residue of \(y\) at the upper witness, add its affine-linear ball constraint at depth 1. For the displayed example the hypotheses need only hold at an actual witness.

More generally, retain any auxiliary bounds \(v(C_i(X)Y-D_i(X))\ge M_i\) when splitting. Their coefficients may have **unrestricted input exponents**. The case of different \(q\)'s is legitimate because each split leaves exactly the same unknowns \(X,Y\) and gives monic \(Y^p\) rows. This also proves a witness-wise criterion for perturbations: if \(F_{\rm full}=F_{\rm split}+C(X)Y-D(X)\) and the perturbation itself has value \(>m\) at the upper witness, transfer \(F_{\rm split}\) while retaining that linear bound. It gives a witness for \(F_{\rm full}\), even when the two terms of the perturbation are individually shallow. More such errors can be retained, including integral polynomial multiples of the controlled linear expressions.

There is also a witness-wise extension to unrestricted \(a(X),b(X)\) in the same two-power output polynomial. It suffices that there be \(C,S\in\mathcal O_1\), \(V\in\mathcal O_2\), with \(v(x-C-SV^q)>m\). Replacing \(x\) by \(C+SV^q\) preserves the predicate. The new coefficients are polynomials in \(V^q\), so the theorem applies and the substitution can be undone in the base. This is a sufficient chart condition. A common \(p\)-basis alone does not supply this particular approximation.

## 5. Why the degree-\(p\) ball formula needs new information at degree \(p^2\)

Even a composition of two degree-\(p\) additive polynomials can fail the formula. Over \(\kappa((t))\), with any characteristic-\(p\) residue field, take
\[
 P(Y)=Y^p-t^{p+1}Y,\qquad L(Y)=P(Y)^p-P(Y).
\]
On \(B_1\), the minimum of the coefficient-plus-exponent bounds for \(L\) is \(p\). At precision \(N=p+2\), \(L(1)\equiv t^{p+1}\pmod{t^{p+2}}\). But \(L(tz)\equiv -t^p z^p\pmod{t^{p+2}}\), whose coefficient of degree \(p+1\) always vanishes. Thus \(L(1)\) belongs to the unrestricted image and meets the valuation bound, while its congruence class is inaccessible from \(B_1\).

A description of the missing information works at all additive degrees. Let \(L\) be a nonzero additive polynomial over a henselian field and \(\sigma(d)=\min_i(v(a_i)+p^i d)\). For \(v(L(u))\ge\sigma(d)\), some root of \(L\) in the algebraic closure is within valuation distance at least \(d\) of \(u\). Otherwise take a nearest root \(\alpha\), of distance \(\rho<d\). For each root \(\beta\), maximality gives \(v(u-\beta)=\min(\rho,v(\alpha-\beta))\). Multiplying the factors with multiplicities gives \(v(L(u))\) equal to the Gauss value of \(L(\alpha+T)=L(T)\) at radius \(\rho\), namely \(\sigma(\rho)<\sigma(d)\). This is a contradiction. Conversely \(u\) within \(B_d\) of any root has \(v(L(u))\ge\sigma(d)\). It follows that
\[
 \{u\in K:v(L(u))\ge\sigma(d)\}/B_d
\]
has at most the number of distinct roots of \(L\) elements. Each coset corresponds to a ball of radius \(d\) about a root that meets \(K\). If \(L\) is separable and its splitting extension has degree prime to \(p\), every such ball contains a rational kernel element: average the conjugates of the root about the fixed rational \(u\), dividing by a prime-to-\(p\) orbit size. The average belongs to the additive kernel and stays in the ball. The degree-\(p\) image formula then holds verbatim for this \(L\). General splittings can leave exceptional cosets, as in the example. A bounded number of cosets is not yet a uniform base-field test for choosing the right one when the coefficients vary with \(X\).

In the strict high-coefficient regime there is a different simplification. If \(F=Y^Q+\sum_{0<i<Q}a_i(X)Y^i-b(X)\), \(q_i=p^{v_p(i)}\), and \(v_{\rm G}(a_i)>(1-q_i/Q)m\), then for integral \(y,y'\)
\[
 \min\big(v(F(x,y)-F(x,y')),m+1\big)=\min\big(Qv(y-y'),m+1\big).
\]
Indeed each lower-power difference starts at exponent \(q_i\) in the increment. If \(Qv(y-y')\le m\), every lower term is strictly above the monic increment. Otherwise every term is above \(m\). Thus an unbounded precision gap in this regime does not itself obstruct adding a ball condition: given an unrestricted integral approximate solution and an integral center \(c\), radius \(d\ge0\), the additional condition is exactly \(v(F(x,c))\ge\min(m+1,Qd)\). If \(Qd\ge m+1\), \(c\) itself works. Otherwise the identity forces the unrestricted solution into the ball. What remains difficult is obtaining the unrestricted solution when the low mixed input term is general.

## 6. A calculation for one mixed term

For \(Q=p^e\) define \(D_Q(x)=\max_{v\in K}v(x-v^Q)\). In the \(t\)-basis expansion \(x=\sum_{r<Q}t^r x_r^Q\), this is the least value among the nonzero summands with \(r>0\), or infinity when there are none. The zeroth projection \(x_0^Q\) attains the maximum. All of this works in arbitrary rank.

Suppose \(xA(x)\ne0\), \(p\nmid j\), and \(c\in K^Q\). Then
\[
 D_Q(c+x^j A(x)^Q)=Qv(A(x))+(j-1)v(x)+D_Q(x).
\]
Addition of a \(Q\)-th power translates the approximation problem and multiplication by one rescales it. If \(v(x)\notin Q\Gamma\), \(jv(x)\notin Q\Gamma\) since \(j\) is prime to \(Q\), giving the assertion for \(x^j\) directly. Otherwise, unless \(x\) is already a \(Q\)-th power, write \(x=x_0^Q+r\) with \(v(r)=D_Q(x)>v(x)\). In the expansion of \(x^j-(x_0^Q)^j\) the first increment term has coefficient \(j\ne0\), strictly lower value than all higher increments, and value outside \(Q\Gamma\). This is exactly the best approximation depth, since the leading term cannot be canceled by a \(Q\)-th power. If \(j=p^h j_0,\ p\nmid j_0,\ h<e\), apply the same formula with \(Q'=p^{e-h}\) to \(x^{j_0}\) and multiply its depth by \(p^h\), then add \(Qv(A(x))\). For \(h\ge e\) the whole expression is a \(Q\)-th power. At a mixed constant of equal obstruction depth, leading errors can cancel, so the formula cannot simply be applied term by term to a sum.

## Reproduction and status

Both standalone scripts run with Python's unbuffered mode and warnings promoted to errors. The split-row verifier compares 55,872 systems with brute force, including 53,552 compatible systems, 1,353 separate exhaustive ball-image identities over \(p=2,3,5\), and the degree-\(p^2\) obstructions. The low-remainder verifier tests 36,954 single-term cases, 1,920 exponent-height cases, 1,344 mixed-constant cases and 55,664 annulus-chart inputs. The finite tests exercise local algebra. The arbitrary-rank reductions and the use of T15 are proved or specified above.

[Split-row verifier](../notes/verify_split_linear_rows.py) · [Mixed-term and chart verifier](../notes/verify_low_mixed_probe.py)

The remaining bivariate problems include lower output powers that survive splitting, unrestricted mixed input supports and general variable-coefficient kernel cosets. The new family and the separate non-cofinal bridge do not yet yield full decidability.
