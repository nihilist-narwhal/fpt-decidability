# Solvability transfer audit and additive polynomial peeling

The launchpad's proposed proof stops at two distinct issues. The bounded equation transfer proved conditionally in P18(4) needs a separate argument for unbounded existential witnesses. The lifting dichotomy P18(5) is false even over the standard field. The algebraic results below establish arbitrary-rank \(\mathrm{UKP}_1\) and prove the peeling and invariant steps for all additive degrees \(p^e\). The general bivariate and higher-dimensional transfer assertions remain open here.

## 1. A4 and the reciprocity normalization

Write \(B_k\) for a family satisfying the displayed properties of A4. Multiplying every \(B_k\) by \(-1\) preserves first-order definability, bilinearity, \(\wp_W\)-invariance, compatibility with Verschiebung and restriction, and the exact norm kernel. Over \(F=\mathbb F_p((t))\), take the first argument to be the Witt-ring unit \(\mathbf 1_k=(1,0,\ldots,0)\) and the second to be \(t\). The equation \(F_W(\xi)-\xi=\mathbf 1_k\) has a solution over the algebraic closure of the constant field by successive Artin–Schreier equations. Then \(F_W^j(\xi)=\xi+j\mathbf 1_k\). The order of \(\mathbf 1_k\) in \(W_k(\mathbb F_p)\) is \(p^k\), so the extension is unramified of degree \(p^k\). Its norms have values divisible by \(p^k\). More generally, \(t^j\) lies in the norm group exactly when \(p^k\mid j\), since \(N(t)=t^{p^k}\). Thus \(B_k(\mathbf 1_k,t)\) has order \(p^k\). When \(p^k>2\) it differs from its negative. This applies at \(k=1\) for odd \(p\) and at \(k=2\) for \(p=2\).

The literal uniqueness claim in the supplied A4 therefore fails. A normalization can be specified explicitly by \(B_k(\mathbf 1_k,t)=1\), using the arithmetic Frobenius convention. For a formulation in the original first-order language, let \(N_k(\mathbf a,c)\) be the norm predicate for the rank-\(p^k\) Artin–Schreier–Witt algebra. Its matrix of multiplication in the triangular monomial basis gives a polynomial determinant in finitely many coordinates. Invertibility is equivalent to nonzero determinant. Let \(r,s\in\mathbb Z/p^k\mathbb Z\) be characterized by
\[
N_k(\mathbf a-r\mathbf 1_k,t),\qquad
N_k(\mathbf 1_k,c t^{-s}).
\]
For representatives \(r,s,z\) in \(\{0,\ldots,p^k-1\}\), define \(B_k(\mathbf a,c)=z\) by the disjunction over \(r,s\) of these tests together with
\[
N_k\!\left(\mathbf a+(1-r)\mathbf 1_k,\ c t^{-s} t^{-(z-rs)}\right).
\]
Indeed, under any normalized bilinear symbol, \(r=B_k(\mathbf a,t)\) and \(s=B_k(\mathbf 1_k,c)\). The modified first argument pairs with \(t\) to give \(1\), and the modified pair with \(ct^{-s}\) gives \(B_k(\mathbf a,c)-rs\). This proves uniqueness and supplies uniform graph formulas. Functionality, normalization, bilinearity, invariance, compatibility and the norm criterion for these formulas form an r.e. scheme.

The normalized local symbol satisfies the scheme by local reciprocity. The henselization \(H=\mathbb F_p(t)^h\) inherits all the norm tests. To see this, for any finite étale \(H\)-algebra \(A\) and \(u\) with \(N(u)=c\ne 0\), the derivative of the norm at \(u\) in direction \(d\) is \(N(u)\operatorname{Tr}(u^{-1}d)\). The trace of a finite étale algebra is a nonzero linear functional, also when its degree is divisible by \(p\), by nondegeneracy of separable trace on each factor. A solution over \(F\) therefore has a nonzero partial derivative. Approximate its coordinates by elements of \(H\) and apply one-variable Hensel in that coordinate. This gives an \(H\)-solution. Each graph formula consequently restricts to the normalized local graph, which supplies the scheme in \(H\). [Kosters and Wan, Section 3](https://arxiv.org/abs/1607.00523)

### A1–A3 in the two proposed base fields

The valuation rings of \(F\) and \(H\) are excellent henselian DVRs, respectively a complete DVR and the henselization of \(\mathbb F_p[t]_{(t)}\). For a finite extension their integral closure is finite, has a single maximal ideal by henselianity, and is a DVR. As a module over the base DVR it is free of rank the field degree. Reduction modulo the base uniformizer and filtration by powers of the extension uniformizer compute the dimension of this reduction as \(ef\). This gives defectlessness. Both fields have \(p\)-basis \(t\), by coefficient splitting in \(F\) and by separable algebraicity over \(\mathbb F_p(t)\) in \(H\).

The inclusion \(H\subset F\) is dense and separable, the latter by preservation of the \(p\)-basis. For a finite tuple from \(F\), the field generated over \(H\) is finitely generated and separably generated. Its locus over \(H\) is smooth at its generic point. An affine smooth open containing that point admits local étale coordinates, so density and henselianity give \(H\)-points arbitrarily close to the tuple. In coordinates, take a standard smooth presentation, approximate the point using \(H\), keep the parameters fixed, and solve the equations in the coordinates of a nonsingular Jacobian minor by Hensel. A sufficiently close point preserves each of the finitely many nonvanishing and fine valuation conditions, since in the rank-one topology \(\mathcal O\) and its complement are open. This proves existential closure of that inclusion in the valued-field language. For A2, compactness gives a maximizing point in \(F\). If its value is finite, approximate it by an \(H\)-point of that same value. If it is a zero, existential closure gives an integral zero in \(H\).

For A3 in \(F\), the sum of the image of the additive box and the product of the tolerance balls is a closed \(\mathbb F_p\)-subspace of \(F^m\) in the stated cases. With finite tolerances it is open and closed. With finite box bounds the image is compact and the tolerance product is closed. For one output coordinate the unbounded-coordinate image is closed by the optimal approximation theorem for additive polynomials and the remaining image is compact. A target outside this subspace is separated by a continuous \(\mathbb F_p\)-linear functional, obtained by passing to a discrete quotient by a small open subspace and extending a linear functional there. Each coordinate functional is \(h\mapsto\operatorname{res}(gh\,dt)\): its values on \(t^i\) are the coefficients \(g_{-1-i}\), and continuity makes them zero for sufficiently large \(i\). Annihilating each input box or output tolerance ball gives exactly the corresponding bounds on the adjoints or the \(g_i\). At the target the residue is nonzero. Subtracting \((C-\mathrm{id})(f)\) clears the finitely many terms below exponent \(-1\), one leading term at a time, since \(v(C(t^j))>j\) for \(j<-1\). This gives the required value \(-1\). The primal and dual witness conditions are existential, so existential closure of \(H\subset F\) transfers A3 to \(H\), including the admitted exact equations. [Van den Dries and Kuhlmann, Theorem 1](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/images-of-additive-polynomials-in-q-t-have-the-optimal-approximation-property/DE80706A64D91C7A6F28B436B6009199)

In arbitrary rank the valuation bound \(p\,v(C(f))\ge v(f)-(p-1)\) shows \(v(C(f))>v(f)\) if \(v(f)<-1\) and \(C(f)\) integral if \(f\) is integral. At \(v(f)=-1\) only the \(t^{p-1}\) coordinate contributes to \(\overline{tf}\), and \(\overline{tf}=\overline{tC(f)}^p=\overline{tC(f)}\) since the residue field is \(\mathbb F_p\). Consequently no element of \(\mathcal O+(C-\mathrm{id})(K)\) has value \(-1\). Choose an \(\mathbb F_p\)-linear functional killing that subspace and sending \(t^{-1}\) to \(1\). It takes the value \(\overline{th}\ne0\) on each \(h\) of value \(-1\). The identity \(C^k(x^{p^k}h)=xC^k(h)\) follows by iterating \(p\)-basis extraction. Applied in the upper field, the functional therefore sends a base A3 certificate to a nonzero value at the target, and to zero at any upper-field primal solution via the adjoints and box bounds. This verifies T1 for the admitted A3 systems.

## 2. Coarse residue and one-variable transfer

The coarse residue identification in the standing notation needs an extra hypothesis. In \(H\), \(\Gamma=\Delta_0=\mathbb Z\), so the coarse valuation is trivial and its residue is \(H\), a countable field. The coarse residue of \(F\) is \(F\). In general the induced rank-one residue valuation on \(Kv^{\mathrm c}\) has value group \(\mathbb Z\) and residue field \(\mathbb F_p\). Its completion is \(\mathbb F_p((t))\) by successive extraction of \(\mathbb F_p\)-digits. Equal completions alone give no common coarse residue field.

L2(1) can give a fractional fine value. If \(\xi^p=t\), then \(v(\xi)=1/p\) and \(v(x-\xi)=\min(v(x),1/p)\) for \(x\in F\). The maximum over \(F\) is \(1/p\). The following corrected argument preserves the pinning needed by the subsequent proofs.

Let \(K_1\subseteq K_2\) satisfy A1 and extend the fine valuation to an algebraic closure of \(K_2\). The valuation is preserved by an embedding fixing \(t\): for any fixed positive integer \(\ell\ge2\) prime to \(p\), \(v(x)\ge0\) is equivalent to \(1+t x^\ell\) being an \(\ell\)-th power. Hensel proves this for integral \(x\), and for negative \(v(x)\) the value is \(1+\ell v(x)\notin\ell\Gamma\). Also \(\Gamma_1\) is pure in \(\Gamma_2\). Write any \(\gamma\in\Gamma_1\) uniquely as \(q\eta+r\) for \(0\le r<q\), with \(r\) an integer multiple of \(v(t)\). If \(\gamma\in q\Gamma_2\), the same division in \(\Gamma_2\) forces \(r=0\).

For any finite \(L/K_1\) in that algebraic closure, use defectlessness to build a \(K_1\)-basis of \(L\) from products of value-coset representatives and lifts of a residue basis. Include \(1\) in both choices. Distinct value cosets of \(\Gamma_L/\Gamma_1\) remain distinct modulo \(\Gamma_2\). If their difference lies in \(\Gamma_2\), a positive integer multiple lies in \(\Gamma_1\), and purity and torsion-freeness put the difference in \(\Gamma_1\). Residue lifts remain independent over \(k_{K_2}=k_{K_1}\). In any linear combination with coefficients in \(K_2\), distinct value cosets prevent cross-coset cancellation. Within one coset, divide by a coefficient of least value and use residue independence. Thus the value of a combination is the minimum of its term values. In particular, if \(c_\xi\) is the coefficient of \(1\) for \(\xi\in L\), and \(\delta_\xi=v(\xi-c_\xi)\), then
\[
v(x-\xi)=\min\{v(x-c_\xi),\delta_\xi\}\qquad (x\in K_2).
\]
For roots in \(K_1\) take \(c_\xi=\xi,\ \delta_\xi=\infty\). This gives the best approximation bound in \(\Gamma_L\cup\{\infty\}\).

Given finitely many polynomials, include the root \(0\) and choose \(c\) among their root centers maximizing \(\theta=v(x_2-c)\). Then \(c\in\mathcal O_1\) since \(\theta\ge v(x_2)\). For a root \(\xi\) with \(v(x_2-c_\xi)<\theta\), one has \(v(c-c_\xi)=v(x_2-c_\xi)\). For a root with \(v(x_2-c_\xi)=\theta\), one has \(v(c-c_\xi)\ge\theta\). The preceding minimum formula gives \(v(x_2-\xi)=\min\{\theta,v(c-\xi)\}\) in both cases. By multiplicativity of the Gauss valuation applied to the linear factors, this is joint zero-cancellation:
\[
v(P(x_2))=\min_j\bigl(v(D^{(j)}P(c))+j\theta\bigr).
\]
If \(x_2=c\), transfer holds using that point. Otherwise the coefficient inequalities for \(v(P(x_2))>\gamma\) reduce for \(j>0\) to finitely many \(\theta>(\gamma-v(D^{(j)}P(c)))/j\). Every such rational threshold has an integer ceiling in \(\Gamma_1\), taking the least element *strictly* above the threshold. Indeed, division with remainder in the \(\mathbb Z\)-group expresses it as an element of \(\Gamma_1\) plus a rational in \([0,1)\), and \(\Gamma_2\) has no element strictly between consecutive elements of \(\Gamma_1\). Take the maximum of these ceilings and \(0\) as \(\alpha\). It satisfies \(\alpha\le\theta\) and gives the claimed Gauss bound on \(c+\pi_\alpha\mathcal O\). For \(\theta=\infty\) choose a finite \(\alpha\) satisfying the same inequalities. Constant and zero polynomials transfer directly. This proves \(\mathrm{UKP}_1\) under A1 and gives a corrected proof of L2(2) and the joint center in L3(3).

## 3. Arbitrary additive degree Farkas peeling

**Theorem.** Fix \(Q=p^e\), \(e\ge1\), \(m\in\Gamma_{\ge0}\), and \(L(\mathbf X,Y)=Y^Q+\sum_{i=0}^{e-1}a_i(\mathbf X)Y^{p^i}\) over a model of A1 and A3, with integral coefficients. Assume
\[
v_{\mathrm G}(a_i)>(1-p^i/Q)m\qquad(0\le i<e).
\]
For any integral \(b(\mathbf X)\) choose an integer \(D\ge1\) with \(\deg b\le QD\) and \(\deg a_i\le (Q-p^i)D\). There are integral polynomials \(B_0,\ldots,B_{Q-1}\) of total degree at most \(D\) and an integral \(S\) of total degree at most \(QD\), supported on exponents outside \(Q\mathbb Z_{\ge0}^{\,n-1}\), with the coefficientwise congruence
\[
b(\mathbf X)\equiv L(\mathbf X,B_0(\mathbf X))+\sum_{r=1}^{Q-1}t^r B_r(\mathbf X)^Q+S(\mathbf X)
\pmod{\{c:v(c)\ge m+1\}} .
\]
This is a single application of A3 over the fine valuation in every dimension. The variables in that application are the scalar coefficients of the \(B_r\) and \(S\), initially unrestricted. The equations require the coefficient discrepancies to have value at least \(m+1\).

**Proof.** The iterated Cartier operator \(C^i\) extracts the \(t^{p^i-1}\) coordinate of the \(p^i\)-basis decomposition. This follows from the radix-\(p\) expansion of the basis index and successive extraction of its least significant digit. In particular \(p^i v(C^i(f))\ge v(f)-(p^i-1)\). Apply A3 to the finite system if the congruence is insoluble. Index the resulting \(g_{\mathbf k}\) by the output monomials. The \(S\) coordinates force \(g_{\mathbf k}=0\) outside the \(Q\)-multiple indices. At \(\mathbf k=Q\mathbf j\), the \(B_r\) coordinates with \(1\le r<Q\) force \(C^e(t^r g_{\mathbf k})=0\). Multiplication by \(t^r\) shifts the basis indices mod \(Q\), with a possible factor \(t\) in the extracted coordinate. Therefore only the \(t^{Q-1}\) coordinate can remain, and \(g_{Q\mathbf j}=t^{Q-1}h_{\mathbf j}^{Q}\).

A nonzero dual tuple gives a finite \(\mu=\min_\mathbf j v(h_\mathbf j)\). The bound on the \(g\)'s gives \(Q(\mu+1)\ge-m\). For a \(B_0\) coordinate indexed by \(\mathbf j\), its adjoint equation reads \(h_{\mathbf j}\) plus a sum of terms
\[
C^i\bigl(a_{i,\mathbf k}\,t^{Q-1}h_{(p^i\mathbf j+\mathbf k)/Q}^{Q}\bigr)=0,
\]
where only indices with \(p^i\mathbf j+\mathbf k\) divisible componentwise by \(Q\) contribute. Every summand has value strictly greater than \(\mu\). Its value multiplied by \(p^i\), minus \(p^i\mu\), is at least
\[
v(a_{i,\mathbf k})+(Q-p^i)(\mu+1)>0.
\]
At a coordinate of value \(\mu\) this yields a contradiction. The zero dual tuple also fails the certificate because \(C(f)-f\) has no value \(-1\) by L1. Thus a solution exists.

If some \(B_r\) has a nonintegral coefficient, the \(Q\)-power block has a negative least coefficient value \(\nu\), uniquely attained among the channels at the chosen monomial by orthogonality modulo \(Q\Gamma\). If \(v_{\mathrm G}(B_0)=\nu_0<0\), then \(\nu\le Q\nu_0\) and every lower \(Y\)-power contribution has coefficient value at least \(v_{\mathrm G}(a_i)+p^i\nu_0>Q\nu_0\). If \(B_0\) is integral the same contributions are integral. No term of \(S\) appears at the chosen \(Q\)-multiple index. This contradicts congruence with \(b\). Hence the \(B_r\) are integral, and the congruence at the remaining indices forces \(S\) integral too.

**Transfer consequence.** Suppose an integral upper-field witness \((\mathbf x_2,y_2)\) for \(v(L-b)>m\) has \(v(S(\mathbf x_2))>m\). Put \(u_2=y_2-B_0(\mathbf x_2)\). If \(Qv(u_2)\le m\), the lower powers of \(u_2\) have values strictly above \(Qv(u_2)\). The distinct \(Q\Gamma\)-cosets of the other \(Q\)-power channels forbid cancellation at the least value. Thus \(Qv(u_2)>m\), the lower powers have values \(>m\) too, and the peeled polynomial still has value \(>m\) at \((\mathbf x_2,0)\). Applying \(\mathrm{UKP}_{n-1}\) to this slice and undoing the shift gives the transfer. For \(n=2\), Section 2 supplies that implication under A1. This leaves the case of a low-value mixed remainder and the regimes outside the displayed coefficient bounds.

## 4. Hasse invariants for constant additive coefficients

Let \(L(Y)=Y^{p^e}+\sum_{i<e}a_iY^{p^i}\) have constant coefficients. Set \(a_e=1\), fix \(s\ge e\), and take a multi-index \(\mathbf r\) with a coordinate prime to \(p\). For each \(h\in\{0,\ldots,e-1\}\) start with \(W_j=\mathbf 1_{j=h}\) for \(0\le j<e\), then set
\[
W_{j+e}=-\sum_{i=0}^{e-1} W_{j+i} a_i^{p^{s-j-i}}\qquad(0\le j\le s-e).
\]
For these \(e\) weight sequences,
\[
I_{\mathbf r,h}(b)=\sum_{j=0}^{s}W_j\bigl(D^{(p^j\mathbf r)}b\bigr)^{p^{s-j}}
\]
is unchanged under \(b\mapsto b+L(B)\) whenever \(\deg B<p^{s-e+1}|\mathbf r|\). Indeed \(D^{(p^j\mathbf r)}(B^{p^i})=0\) for \(i>j\) and otherwise equals \((D^{(p^{j-i}\mathbf r)}B)^{p^i}\), by substituting \(\mathbf X+\mathbf U\) and taking a \(p^i\)-th power. In the difference of invariants, the coefficient of \((D^{(p^j\mathbf r)}B)^{p^{s-j}}\) for \(j\le s-e\) is zero by the recurrence. For larger \(j\) that derivative vanishes by the total degree bound. The minus sign is needed at odd primes.

If \(m\ge0\) and \(v(a_i)\ge(1-p^{i-e})m\), the recurrence also gives \(v(W_j)\ge(p^{s-h}-p^{s-j})m\). For each summand of \(W_{j+e}\) the induction bound plus \(p^{s-j-i}v(a_i)\) is at least \((p^{s-h}-p^{s-j-e})m\). The initial entries satisfy the bound, including the zero entries. If all coefficients of an error \(E\) have value \(>m\), Hasse differentiation preserves that bound and every term of \(I_{\mathbf r,h}(E)\) has coefficient value \(>p^{s-h}m\). These are algebraic identities and inequalities for arbitrary \(e\), every prime, and any number of base variables. The recurrence does not provide a descent for the remaining mixed monomials or for nonconstant \(a_i\).

### Degree drop after a sufficiently close peel

Let \(Q=p^e\), \(1\le r<Q\) with \(p\nmid r\), and \(F(X,Y)=Y^{Q+r}+Y^Q+b(X)\). Suppose \((x,u)\) is integral with finite \(v_0=v(F(x,u))>m\), \(u\ne0\), and that the \(j=Q\) Newton–Hensel inequality fails. The linear coefficient has value \((Q+r-1)v(u)\). The \(Q\)-th Hasse coefficient is \(1+u^r\), by the Frobenius expansion of \((u+V)^{Q+r}\), and has nonnegative value. Failure gives
\[
Q(Q+r-1)v(u)\ \ge\ (Q-1)v_0.
\]
Assume an integral polynomial peel \(B(X)\) over the base is available with \(Qv(u-B(x))\ge(Q+r)v(u)\). Define \(\eta\) as the ceiling in \(\Gamma_1\) of \((Q-1)(m+1)/(Q(Q+r-1))\), and \(\nu\) as the ceiling of \((Q+r)\eta/Q\). Here ceilings are the least elements at or above the threshold. Then \(v(B(x))=v(u)\ge\eta>0\) and \(v(u-B(x))\ge\nu\). Section 2 pins \(X\) to an integral base ball on which \(v(B(X))\ge\eta\). Rescale the translated \(Y\)-coordinate \(V=Y-B(X)\) by \(\pi_\nu\).

On this box, every term of \(V\)-degree above \(Q\) in the transformed polynomial is a multiple of \(B^{r-j}V^{Q+j}\) for \(1\le j\le r\). Its coefficient value after rescaling is at least
\[
(r-j)\eta+(Q+j)\nu
\ \ge\ (Q+2r+jr/Q)\eta
\ >\ m .
\]
For the strict comparison, \((Q-1)(Q+2r+r/Q)-Q(Q+r-1)=r(Q-2)+r(Q-1)/Q>0\). Thus all those terms disappear at the required precision on the entire box. Transfer for the resulting degree-\(\le Q\) polynomial would transfer the original witness. This strengthens the estimate in P17(2), which addresses only the top power at the witness. The needed integral polynomial peel is an explicit hypothesis here.

## 5. Critical factors and the lifting dichotomy

### P18(3) requires the parity decomposition

In characteristic \(2\), take \(S=Y^2+(1+Y)X^3\) and \(R=X\). The derivatives are \(X^2(1+Y)\) and \(X^3\), while \(S(0,Y)=Y^2\). This refutes P18(3) in the launchpad for general \(S\). The addendum includes the requisite condition that \(S\) has no even-even part.

For the precise form, write \(S=E+XA+YB+XYC\) with \(E,A,B,C\in K[X^2,Y^2]\). Let \(R\) be an irreducible common divisor of the partials. If \(R_X\ne0\), \(R\mid S_X=A+YC\) and \((S_X)_X=0\) imply \(R^2\mid S_X\) by differentiating a factorization by \(R\). Differentiate \(S_X\) in \(Y\) to get \(R^2\mid C\), then \(R^2\mid A\). Since \(R\mid S_Y=B+XC\), it divides \(B\). Differentiating \(B\) in \(X\) upgrades this to \(R^2\mid B\). When \(R_Y\ne0\) the argument interchanges \(X,Y\). Hence in the non-even case \(R^2\mid S-E\), with \(E\) absorbable as \(E_0^2+t E_1^2\) by the coefficient \(2\)-basis. If \(R_X=R_Y=0\), then \(R=G_0^2+tG_1^2\); a common nonconstant factor of \(G_0,G_1\) would give a square factor of \(R\). The \(G_i\) are nonzero by irreducibility, and coprimality gives both claimed nonzero resultants over the univariate fraction fields.

### P18(5) fails with nonconstant a and nonadditive S

In characteristic \(2\), let \(N\ge1\) and take
\[
B_1=t^{N+1}X,\qquad a=t^{2N+2}X,\qquad
S=tY^2+t^{N+1}Y+t^{2N+1}+t^{2N+2}Y^3.
\]
For \(F=Z^2+aZ+tB_1^2+S\), the origin is an approximate integral solution at threshold \(m_*=2N\), of value \(v_0=2N+1\). There is no integral root. If \(v(Y)<N\), the \(tY^2\) term has odd value below \(2N+1\), below every term other than \(Z^2\). The even value of \(Z^2\) cannot cancel it. If \(v(Y)\ge N\), write \(Y=t^N y\). Then \(tY^2+t^{N+1}Y+t^{2N+1}=t^{2N+1}(y^2+y+1)\), of odd value \(2N+1\) over residue field \(\mathbb F_2\). The other terms besides \(Z^2\) again lie strictly above it. This argument uses the fine valuation and works in any A1 field of characteristic \(2\).

At the origin \(v(J(B_1,S))=2N+2\) while \(v_0+\min(v(B_{1,X}),v(B_{1,Y}))=3N+2\). The strict alignment inequality fails, with \(\rho_V=N\). Nevertheless neither one-variable Newton–Hensel nor L4 with any integral corrections can produce an integral root. For the latter assertion the identity, for arbitrary corrections, is
\[
F(x_2+U,y_2+V,z_2+\phi_0)=G_2^*+t(G_1^*)^2 .
\]
Thus the displayed equality used for smoothness in the launchpad holds on \(G_1^*=0\), and the gradients agree everywhere. The conditional L4 lifting argument survives. Failure of its hypotheses cannot be reduced to the proposed alignment condition.

The same obstruction persists with the parity restriction from P18(3). Set
\[
\widehat B_1=t^{N+1}X+Y+t^N,\qquad
\widehat S=t^{N+1}Y+t^{2N+2}Y^3+t^{2N+1}(X^3+X).
\]
This absorbs the even-even terms of \(S\) and adds only a term of value \(>2N+1\) at every integral point, since \(X^3+X\) vanishes over the residue field. The nonexistence proof still applies. At the origin \(v(J(\widehat B_1,\widehat S))=2N+1\), and \(\min(v(\widehat B_{1,X}),v(\widehat B_{1,Y}))=0\). Thus the strict alignment inequality fails at equality also under the parity restriction.

The even-\(\Lambda\) role swap in P17(1) also needs further restrictions. Take \(u_0=1,\ u_1=0,\ a_1=a_2=0,\ B_2(W)=W\), and the other \(B_r=0\). The quartic \(F=Y^4+W^2+t^2W^4\) becomes \(U^2+t^2 U^4+t^2Y^8\) under \(W=Y^2+U\). Take \(Y=1\) and solve \(W+tW^2=1\) by Hensel. At this exact integral witness \(\Lambda=0\) and \(v(U)=1\). With \(m_*=6\), any rescaling \(U=\pi_\gamma\widetilde U\) keeping the witness integral has \(\gamma\le1\), so the \(U^4\)-coefficient survives modulo \(t^{m_*+1}\). The claimed cancellation is exact, but the specified substitution and rescaling do not yield a quadratic.

## 6. What the model-completeness bridge yields

Uniform \(\mathrm{UKP}_n\) and A2 give transfer of exact polynomial equations on \(\mathcal O^n\). If the maximum in the base is finite, it is nonnegative for integral coefficients, and using that value as \(m_*\) contradicts transfer of an upper-field zero. Multiply by a scalar to handle nonintegral coefficients. A finite system can be packed by \(\sum_{i=0}^{d-1}t^i P_i^d=0\), since the nonzero summands have values in distinct cosets modulo \(d\Gamma\). This works also when \(p\mid d\).

Conversely, transfer of exact equations on \(\mathcal O^{n+1}\) gives \(\mathrm{UKP}_n\) by adjoining \(P(\mathbf X)-t\pi_* Z=0\) with \(Z\in\mathcal O\) and \(v(\pi_*)=m_*\). Thus all-dimensional \(\mathrm{UKP}\) is equivalent, under A2, to transfer of polynomial equations on integral tuples in all dimensions.

The assertion in P18(4) that Rabinowitsch and packing give a general bounded reduction is unjustified. In \(F\) with its standard topology, every parameter locus on \(\mathcal O\) of the form \(\exists\mathbf x\in\mathcal O^n\ P(a,\mathbf x)=0\) is closed, by compactness of \(\mathcal O^{n+1}\). Finite unions of such loci are closed. The basic Rabinowitsch formula \(\exists y\ (ay=1)\) defines \(\mathcal O\setminus\{0\}\) on that parameter domain, which is not closed. Inverting nonintegral coordinates or homogenizing also introduces a denominator inequation, and witnesses in an extension can have values beyond every base bound. The closed-locus example refutes a uniform, parameter-preserving reduction to bounded equations. It leaves open possible bridge arguments with additional input.

One sufficient upgrade is cofinality of the base value group in the extension's value group. For this case start with any existential ring formula, choose a true disjunct at the witness, add Rabinowitsch inverse coordinates, and use cofinality to choose a single nonzero base scalar so every scaled coordinate is integral. Substitute and clear denominators, and then apply bounded equation transfer. This gives existential closure for the original formula. Cofinality was not assumed by the launchpad and fails in nonstandard elementary extensions of a standard rank-one model.

For unrestricted embeddings a specific outstanding requirement is transfer of bounded polynomial systems **with a nonvanishing condition**. To see its sufficiency even for unbounded ring formulas, represent all witness coordinates as \(u_i/d\) with \(u_i,d\) integral and one common \(d\ne0\). After Rabinowitsch, homogenize each equation in the common denominator without dividing by any variables in the equations. Exact solutions with \(d\ne0\) give the original witnesses. This identifies the missing transfer step in the bridge. It does not exhibit a countermodel satisfying all the repaired axioms. The inference \(\mathrm{UKP}_{n-1}\Rightarrow\) exact transfer of all \(n\)-coordinate hypersurfaces also does not follow from P18(4), whose bounded implication uses \(\mathrm{UKP}_n\) for \(n\) integral coordinates.

At any standard \(m\ge0\), extract the first \(m+1\) digits of each upper-field integral coordinate using \(t\) and the common residue field. Their polynomial representatives lie in the base, and integral polynomial evaluation preserves the congruence. This proves transfer at standard thresholds in every rank and dimension. For a base with value group \(\mathbb Z\) these are all thresholds, so A2 gives exact transfer on integral tuples from any extension of the kind considered. In particular the \(H\)-based integral equation problem over \(\mathbb F_p(t)\) is decidable by running two searches. Enumerate exact \(H\)-solutions using its effective algebraic presentation, and enumerate residue rings for a level with no solution. Existential closure of \(H\subset F\) and compactness of \(\mathcal O_F^n\) guarantee termination of one search. This is the bounded polynomial equation problem treated by Greenberg approximation. [Anscombe, Dittmann and Fehm, Section 3](https://arxiv.org/abs/2205.05438)

## 7. Verification and scope

The standalone exact-integer verifier checks the counterexamples, polynomial telescoping, valuation margins, and residue obstructions on explicit finite ranges. The proofs above supply the arbitrary-rank and unbounded degree statements. [Verifier](../notes/verify_launchpad_audit.py)

Phase 1 has all-prime high-valuation peeling, the constant-coefficient invariants, and a collapse criterion. The \(Q+r\) degree drop holds on a full box when the stated polynomial peel exists. The general degree reduction and quartic regimes remain unresolved. Phase 2's proposed dichotomy is false and the replacement requires an additional case analysis. Phase 3 still needs a usable dimension-reduction theorem and Phase 4 needs the unbounded transfer step as well as full \(\mathrm{UKP}_n\). Whether the corrected axioms imply model-completeness remains open here.

The primary literature proves unconditional existential decidability without a named uniformizer and, with the name, for at most three existential variables in the valued-field language and four in the ring language. The full first-order theory remains open in the literature checked. [Anscombe and Fehm, Corollary 7.7](https://arxiv.org/abs/1501.04522), [Anscombe and Fehm, Corollary 7.5](https://arxiv.org/abs/2601.17395), [Anscombe, Dittmann and Fehm, Section 3](https://arxiv.org/abs/2205.05438)

For the full first-order theories, the named and pure decidability questions are equivalent. The valuation ring of \(F\) is parameter-free ring definable, and hence so is being a uniformizer. Every uniformizer \(u\) is the image of \(t\) under the substitution automorphism of the complete Laurent series field, using unique series expansion in \(u\). Replace a sentence \(\theta(t)\) by the pure ring sentence asserting \(\theta(u)\) for some uniformizer \(u\). The reverse reduction is inclusion of languages. [Anscombe and Koenigsmann, Theorem 1.1](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/an-existential-definition-of-fq-t-in-fq-left-t-right/17DCA24F5D1B095446CAFCFB7BCC963B)
