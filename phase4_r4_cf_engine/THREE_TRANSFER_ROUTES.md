# Three transfer problems for Laurent series in positive characteristic

Write \(v(0)=\infty\). The fine fields have characteristic \(p\), value groups that are \(\mathbb Z\)-groups, residue field \(\mathbb F_p\), and common named uniformizer and \(p\)-basis \(t\). For a polynomial \(F\) in \(n\) variables with integral base coefficients, \(\mathrm{UKP}_n\) transfers an integral witness for \(v(F)>m\) to the base field. The threshold \(m\) may be nonstandard. F1, F2 and F4 refer to the [preceding transfer report](../phase2_ukp3/SOLVABILITY_TRANSFER_FOLLOWUP.md).

## 1. Truncation and singular Artin–Schreier witnesses

After translating and rescaling a specified base ball, removing terms of Gauss value \(>m\) preserves \(v(F)>m\) everywhere on the ball. A smooth root of the truncated polynomial suffices for the approximation problem. Lifting it to an exact root of the original polynomial requires an additional argument. In the earlier parity-peeled P18(5) example, truncation at \(m=2N\) does leave the additive polynomial \(Z^2+tY^2+t^{N+1}Y\), so T1 applies.

### A surviving mixed term with failure of strict alignment

In characteristic two put
\[
 H=XY+1,\quad U=(X+Y)^2,\quad N(H,U)=H^2+HU+U^2,\quad
 F=Z^2+\eta H Z+tN(H,U),\qquad 2v(\eta)>m,\quad v(\eta)\ge1.
\]
This is separable in \(Z\) over \(K(X,Y)\), and \(2v_{\rm G}(\eta H)>m\). For \(m\ge2\), one can choose \(v(\eta)=\lfloor m/2\rfloor+1\le m\). Then every monomial on the full integral box survives truncation, including the nonconstant linear-in-\(Z\) coefficient, \(tX^3Y\), and \(tXY^3\). With the alternative choice \(v(\eta)=m+1\), truncation gives the companion polynomial \(G=Z^2+tN(H,U)\). The calculation applies to both choices.

For any \(h,u\), dividing by the square of an argument of smaller value gives \(v(N(h,u))=2\min(vh,vu)\). At equal finite values the residue calculation is \(1+1+1=1\). Hence the finite values of \(Z^2\) and \(tN\) have opposite parity. The inequality \(2v(\eta H)>1+2\min(vH,vU)\) puts \(\eta HZ\) strictly above the smaller value whenever \(H,U\) are not both zero and the relevant terms are nonzero. The zero cases follow by direct substitution. Thus on the entire integral box
\[
 v(F)=v(G)=\min\{2vZ,\ 1+2vH,\ 1+2vU\}.
\]
Both exact integral zero sets consist of \((1,1,0)\). All first partials vanish there. Consequently neither polynomial admits a certificate from F1, one-variable Newton–Hensel, or L4 that produces a smooth integral zero on this box. The separable hypersurface \(F=0\) is geometrically integral as well. Over \(\overline K(X,Y)\) divide by \(\eta^2H^2\), put \(s=\sqrt t/\eta\), and shift the Artin–Schreier variable by \(sU/H\). The new right side is \(s^2+(s^2+s)U/H\). This has a simple pole on the prime divisor \(XY+1=0\): \(U\) is nonzero there generically and \(\eta^2\ne t\) by parity. An Artin–Schreier coboundary cannot have a pole of order one. The companion hypersurface \(G=0\) is geometrically integral since \(tN\) has nonzero \(X\)-derivative \(tYU\) and hence is not a square even over \(\overline K(X,Y)\).

Take an elementary pair over the standard Laurent field with an infinite base value \(m\) and a positive upper value \(\theta\notin\Gamma_1\) with \(1+4\theta<m<1+8\theta\). For existence, the interval between the bounds for \(\theta\) contains infinitely many base values, so each finite set of exclusions is satisfiable and compactness applies. Put \(v(u)=\theta,\ x=1+u,\ y=x^{-1},\ z=0\). Then \(H=0\), \(v(x+y)=2\theta\), and \(v_0=v(F)=1+8\theta>m\).

The parity-peeled presentation of \(G\) is
\[
 B_1=H+U+X+Y,\qquad S=tXY(X^2+Y^2),\qquad G=Z^2+tB_1^2+S .
\]
Both monomials of \(S\) have odd \(X\)- and \(Y\)-exponents. Direct differentiation yields
\[
 \nabla B_1=(Y+1,X+1),\qquad \nabla S=tU(Y,X),\qquad
 J(B_1,S)=t(X+Y)^3.
\]
At this witness \(v(J)=1+6\theta<v_0+\theta\), where \(\theta\) is the smaller value of the two partials of \(B_1\). Here \(v(S(x,y))=1+4\theta<m\), so the witness also reaches the low mixed remainder case. The surviving \(\eta HZ\) contributes nothing to the parity data \(B_1,S\), and strict Jacobian alignment fails for that separable case as well. The qualitative proposal that the witness lies near a critical locus is compatible with this example, since \(x+y\) is small. It needs a specified bound and a transfer theorem on that locus.

In fact \(G\) is functionally nonadditive modulo the threshold on **every base product ball** in the integral box containing this witness. Its base input radii \(\alpha,\beta\) in \(X,Y\) are at most \(\theta\). A base center closer to \(x\) or \(y\) would itself differ from 1 by value \(\theta\notin\Gamma_1\). Choose a base element \(d\) of value \(\delta=\max(1,\alpha,\beta)\le\theta\). Keep \(Z\) fixed and take the four-point mixed difference with increments \(d,d\). Expansion gives
\[
 \Delta_{X,d}\Delta_{Y,d}G
 =td^2\big((x+y)^2+(x+y)d+d^2\big).
\]
Its value is \(1+4\delta<m\). This is also the mixed difference of \(F\) at the chosen \(z=0\), including for the surviving-\(\eta\) choice. Every affine additive polynomial has zero mixed difference, including after independent affine changes of the box coordinates. This rules out T1 by simply discarding terms on any such box. On the boxes centered at \(X=Y=1\), of base radii at most \(\theta\), every nonzero term of the translated \(tN\) also survives coefficientwise. Before rescaling it has coefficient value 1 and total degree at most four. For the companion polynomial, a deeper output ball centered at zero may discard \(Z^2\), in which case \(tN\) alone still has only singular zeros. For the separable choice the no-smooth-lift conclusion is asserted on the full box; partial deletion after a change of ball can change the exact zero set.

### A reduction that works without a smooth lift

For *arbitrary* integral input polynomials \(H,U\), the valuation identity above shows that an approximate witness still works at \(z=0\). Thus this entire three-variable class reduces to \(\mathrm{UKP}_2\). The same reduction holds with any number of input variables.

More generally let \(P(V,A)\) be homogeneous of degree \(Q=p^e\) over the valuation ring and assume its reduction has no zero on \(\mathbb P^1(\mathbb F_p)\). Division by the \(Q\)-th power of an argument of least value gives \(v(P(z,a))=Q\min(vz,va)\). An additive-in-\(V\) example up to its constant term is \(V^Q-A^{Q-1}V+cA^Q\), \(c\in\mathbb F_p^\times\). After adding \(\sum_{r=1}^{Q-1}t^r B_r^Q\), the finite block values are pairwise distinct modulo \(Q\Gamma\). With \(V=Y-D(\mathbf X)\) and \(A,B_r,D\) integral input polynomials, every witness at precision \(m\) still works at \(Y=D(\mathbf X)\). This proves bivariate transfer for this family in every degree \(p^e\) from \(\mathrm{UKP}_1\).

## 2. Arbitrary Frobenius degree and the high-valuation regime

### A singular leading face can have a nonzero derivative polynomial

F1 solves the previous example \(Y^{Q+r}+Y^Q-X\) using the \(X\)-derivative of its initial form. For a different example at every prime take
\[
 P=(Y-X)^{p+1}+X^{p+2},\qquad x=u,\quad y=u+u^2.
\]
At a positive non-base value \(\theta=v(u)\), the least monomials have value \((p+1)\theta\). Their normalized form is \((Y-X)^{p+1}\) at \((1,1)\), up to a nonzero constant. Its gradient vanishes at that point, while its formal \(Y\)-derivative is \((Y-X)^p\ne0\). There is no common monomial factor. The full polynomial has value \((p+2)\theta\). Choose a base threshold \(m\) strictly between these two values by compactness as above. This also yields a cofinal example by applying F4 to the constructed pair: the relevant values are bounded by base values, so the hull coarsening retains them and the witness.

There is a replacement for the leading-face shortcut. Suppose **all monomials of value at most \(m\)** at a torus witness have exponents on one affine integer line. The approximation transfers under A1 even for wild exponent gaps and arbitrarily high multiplicities. Choose a primitive direction for the line and complete it to a unimodular monomial change \((z,\mathbf w)\) on the torus. The retained sum becomes \(M(z,\mathbf w)g(z)\), for a Laurent monomial \(M\) and a univariate polynomial \(g\), absorbing any Laurent power into \(M\). Discarded-term bounds and integrality of original coordinates become linear inequalities on the new values. The final bound is \(v(M)+v(g(z))>m\).

If \(z\) belongs to the base, fix it, treating \(g(z)=0\) separately, and transfer the free value inequalities by Presburger elimination. Otherwise apply the joint pinning lemma to \(g\) and the identity polynomial \(Z\). Their values equal their Hasse term minima at a common base center \(c\) with \(\rho=v(z-c)\). The root-center proof applies also to unbounded \(z\). If \(\rho\in\Gamma_1\), match the leading residue to find a base \(z'\) with \(v(z'-z)>\rho\). The two polynomial values are preserved, and the free inequalities transfer. If \(\rho\notin\Gamma_1\), purity makes both minima unique. Impose their strict linear comparisons, substitute their linear expressions for \(v(z)\) and \(v(g(z))\), and realize \(\rho\) and the free values in the base by Presburger elimination. Inverting the monomial change gives a witness. Empty or singleton support uses just the linear inequalities, and zero original coordinates can be fixed at zero first. This covers the displayed multiple-root example. Least terms alone need not exhaust the terms through the target precision.

### A finite-depth band at the critical coefficient bound

Put \(L(\mathbf X,Y)=Y^Q+\sum_{i=1}^{Q-1}a_i(\mathbf X)Y^i\), and \(q_i=p^{v_p(i)}\). Suppose for some \(h\in\Gamma_{1,\ge0}\) and **standard** \(k\in\mathbb Z_{\ge0}\) that
\[
 v_{\rm G}(a_i)\ge(Q-q_i)h,\qquad m=Qh+k.
\]
Take \(v(\pi)=h\). For integral \(b\), choose the integral polynomials \(B_r,S\) of F2 with error \(E\) satisfying
\[
 b=L(\mathbf X,B_0)+\sum_{r=1}^{Q-1}t^r B_r^Q+S+E,\qquad v_{\rm G}(E)\ge Qh .
\]
Indeed F2 applies at \(Qh-1\) if \(h>0\), since all coefficient bounds there are strict. At \(h=0\) take zero polynomials and \(E=b\).

Suppose \(v(S(\mathbf x))\ge Qh\) at an integral witness for \(v(L-b)>m\). Then \(v(y-B_0(\mathbf x))\ge h\). Otherwise put \(u=y-B_0(\mathbf x)\). Its monic term has value \(Qv(u)<Qh\). Every lower translated term containing \(u\) has strictly higher value, since it starts at exponent \(q_i\) and \(v(a_i)\ge(Q-q_i)h\). Among \(u^Q\) and the nonzero \(t^r B_r(\mathbf x)^Q\) the least term is unique by its value class. It lies below \(Qh\), contradicting the witness.

Match the first \(k+1\) digits of \(u/\pi\), now with \(u=y-B_0(\mathbf x)\), by \(c\in\mathbb F_p[t]\) of degree at most \(k\). Replacing \(y\) by \(B_0(\mathbf x)+\pi c\) changes it by value at least \(h+k+1\). The change in the \(i\)-th term of \(L\) has value at least \((Q-q_i)h+q_i(h+k+1)\ge Qh+k+1\), and its monic term obeys the same bound. Thus one of the \(p^{k+1}\) base-polynomial slices works. Apply \(\mathrm{UKP}_{n-1}\) to that slice. This includes nonstandard \(h\), equality at the coefficient bounds, mixed powers, and \(S\) at the boundary. A remainder below \(Qh\) by an unbounded gap lies outside this result.

### A necessary valuation bound below the critical band

Under the strict F2 bounds \(v_{\rm G}(a_i)>(1-q_i/Q)m\), take any integral witness and write \(s=Qv(y)<m\). Then
\[
 v(b(\mathbf x)-y^Q)>\frac{(p-1)m+s}{p}.
\]
Indeed \(i\ge q_i\) and \(q_i\le Q/p\). Every lower term has value strictly greater than \((1-q_i/Q)m+(q_i/Q)s\ge ((p-1)m+s)/p\); the witness residual has value \(>m\). In particular \(v(b(\mathbf x))=s\). Write its **field value** as \(\sum_{r<Q}t^r d_r^Q\). Distinct value classes then give
\[
 Qv(y-d_0)>\frac{(p-1)m+s}{p},\qquad
 r+Qv(d_r)>\frac{(p-1)m+s}{p}\quad(0<r<Q).
\]
The same conclusion applies after a base-polynomial translation in an additive-in-\(Y\) equation, since its \(Y\)-coefficients are unchanged. This gives an explicit target for a critical-locus argument in the low-remainder branch: one off-zero field coordinate at or below that bound rules out the proposed value \(s\). A well-defined \(d_0\) at the upper witness need not be the value of a base polynomial in \(\mathbf x\), and repeated improvement by a factor of \(p\) need not reach a nonstandard threshold in finitely many standard steps.

### Variable-coefficient Hasse invariants

For \(L(X,Y)=\sum_{i=0}^{e}a_i(X)Y^{p^i}\), \(a_e=1\), fix a degree bound \(D\) for the polynomial peel \(B(X)\). Choose nonnegative \(M,J\) and use the observations \((D^{(k)}b)^{p^j}\) for \(0\le k\le M,\ 0\le j\le J\), where \(D^{(k)}\) denotes the Hasse derivative in \(X\). Use columns indexed by \(0\le\ell\le D,\ 0\le h'\le e+J\). Form a matrix over \(K_1(X)\) with entry
\[
 A_{(k,j),(\ell,h')}=(D^{(k-p^i\ell)}a_i)^{p^j}
 \quad\text{when }i=h'-j\in[0,e]\text{ and }p^i\ell\le k,
\]
and zero otherwise. Expansion of \(a_i(X+T)B(X+T)^{p^i}\) shows that the observed jet of \(L(X,B)\) equals this matrix times the vector of \((D^{(\ell)}B)^{p^{h'}}\). Every left null vector gives an exact additive invariant under \(b\mapsto b+L(X,B)\). The space of relations has dimension at least \((M+1)(J+1)-(D+1)(e+J+1)\). In particular \(M=QD,\ D\ge1\) and sufficiently large \(J\) give a positive bound. This count is on formal observations. Some observations vanish on targets of low degree.

For stability use the critical scale above and replace \(a_i\) by \(a_i\pi^{p^i-Q}\) and \(b\) by \(b/\pi^Q\). The matrix has integral Gauss coefficients, and polynomial peels rescale by \(1/\pi\). Clear denominators in each null vector and divide the resulting polynomials by one coefficient of least valuation. The weights are now integral polynomials, at least one with a Gauss-unit coefficient. A coefficient error of value \(>Qh\) changes the normalized input by positive Gauss value, so its derivatives, their Frobenius powers and the weighted sum also retain positive Gauss value. These syzygies include the terms from differentiating variable coefficients. A unit coefficient can still evaluate to zero at a particular residue point. Moreover a value congruence at one witness does not give congruences on its higher jets. A quantitative critical-locus descent for low \(S\) is still required. Substituting \(p\)-basis coordinates for one unknown can introduce \(p\) simultaneous unknowns, so the exponent change alone does not prove a bivariate induction.

A defect-tower approach also needs a descent argument from the auxiliary fields in the tower. Even separable degree \(p\) alone does not make a layer Artin–Schreier over the given base. For instance \(Z^3-tZ-t\) over \(\mathbb F_3((t))\) is Eisenstein and separable. The difference between two distinct roots has square \(t\), so the degree-three root field cannot contain a second root. This elementary example is totally ramified and has no defect. It illustrates the base-field issue, without contradicting any classification of defect extensions. Proving transfer after a tame base change, and then descending it to the original coefficients, is an additional task. [Kuhlmann, classification of Artin–Schreier defect extensions](https://arxiv.org/abs/1003.5639)

## 3. Specialization to the coarsened residue field

For the convex-hull coarsening \(w\), write \(E=K_2w\). F4 and all \(\mathrm{UKP}_n\) with A2 imply \(K_1\preceq_\exists E\) with base parameters, by cofinality. Thus BQ-w for smooth geometrically integral \(K_1\)-varieties suffices for full existential transfer. The algebraic locus of a witness is geometrically integral by regularity of \(K_2/K_1\): the common \(p\)-basis gives separability and A1 gives relative algebraic closure. Its generic witness lies in the smooth locus and the required open conditions. Conversely full existential transfer for the pair implies BQ-w through \(K_1\subset E\).

If a smooth geometrically integral \(W\) admits a proper regular birational model \(V\), BQ-w holds without \(\mathrm{UKP}\). Largeness of \(K_2\) gives a point in the birational open if \(W(K_2)\ne\varnothing\). Properness specializes the resulting \(V(K_2)\)-point to \(V(E)\). The separable extension \(E/K_1\) preserves regularity under base change, and a regular \(E\)-rational point is smooth over \(E\). Largeness of \(E\) gives points in the birational open. This includes dimension at most three by compactification and resolution, working with an affine open if needed. Any inference from a *single* \(\mathrm{UKP}_n\) needs separate control of the number of coordinates. [Anscombe–Fehm, Theorem 7.1 and Lemma 7.2](https://arxiv.org/pdf/2601.17395)

**What the existential AKE theorem gives with base parameters.** In the nontrivial \(w\) case take \(C=K_1,\ F=E\) in Anscombe–Fehm, Corollary 5.6. Both \((K_2,w)\) and \((E((s)),v_s)\) have trivial valuation on \(C\), the identical named residue inclusion, and \(E/C\) is separable. Apply the corollary to the existential sentence defining an affine point with a witness. It gives a point over \(E((s))^{1/p^n}=E^{1/p^n}((s^{1/p^n}))\) for some finite \(n\). The field \(E^{1/p^n}\) is large since it is abstractly isomorphic to \(E\), and hence is existentially closed in its Laurent series field. Thus \(W(E^{1/p^n})\ne\varnothing\). Frobenius raises the named coefficients as well, including \(t\), which prevents the parameter-free argument of Lemma 6.1 from giving height zero. If \(w\) is trivial the conclusion of BQ-w is immediate. [Anscombe–Fehm, Corollary 5.6](https://arxiv.org/pdf/1501.04522) [Knaf–Kuhlmann, Theorem 6](https://arxiv.org/html/2606.01310v1)

For an affine point problem \(W\), including inverses for nonzero coordinates, form \(W_r\) by replacing each \(x\) by \(\sum_{j<p^r}t^j z_j^{p^r}\). The common \(p\)-basis makes \(W_r(K_2)\ne\varnothing\) whenever \(W(K_2)\ne\varnothing\). Inside \(E^{1/p^d}\) the image of this substitution is exactly \(E^{1/p^{\max(d-r,0)}}\). For \(d\ge r\), the zeroth summand already ranges over the latter field, and all summands lie in it. For \(d<r\) the summands span \(E\) over \(E^{p^{r-d}}\) by the \(t\)-basis. Consequently, if the least height for \(W\) is \(\mu>0\), the least height for \(W_r\) is exactly \(r+\mu\). This is conditional on existence of such a \(W\). Finiteness separately for each \(r\) cannot force height zero in this argument.

### A sufficient condition in twisted Hahn fields

Suppose the coarse field is a commutative twisted Hahn field with coefficient field \(E\), and the given embedding of \(K_1\) agrees with its embedding as constants in \(E\). Write \(u_g u_h=c(g,h)u_{g+h}\), \(c(g,h)\in E^\times\). If some smooth point has chart coordinates in the valuation-topological closure of the fraction field of the finite-support twisted group algebra, then the variety has an \(E\)-point, in every dimension.

Choose a standard smooth affine chart at that point, with equations and a nonzero square Jacobian minor. Add an inverse to the chart's open denominator and its defining equation. Rescale variables and equations by monomials to make the witness and coefficients integral, retaining a nonzero minor including the inverse equation. Approximate the coordinates by fractions of finite-support elements until they are integral, the chosen determinant \(D_0\) retains its finite value, and every equation error has value \(>2w(D_0)\). Continuity and the closure hypothesis permit this. The finitely many exponents involved generate a free abelian group \(H_0\). A choice of basis monomial lifts and their products splits the twist on \(H_0\), so all the expressions become fractions of Laurent polynomials over \(E\).

Specialize the basis monomials to integer powers of \(s\) in \(E((s))\). Choose the integer exponents to preserve the signs of the finitely many strictly positive differences needed for all leading-term comparisons, integrality and the Hensel bounds. For the latter include differences of the actual leading exponents of the fractions; exact identities of exponents are automatically preserved. An integer linear functional positive on any finite set of positive elements of \(H_0\) exists. In a lattice basis no nonzero nonnegative rational combination of them is zero by the group order. The rational theorem of alternatives gives a strictly positive rational functional, which can be scaled to integers. Thus the required comparisons hold after specialization and denominators stay nonzero. Exact zero expressions remain zero. Multivariate Hensel over \(E((s))\), freezing the coordinates outside the chosen minor, gives an exact point. Largeness descends it to \(E\).

**A nonsplit fourfold test.** Take \(E=\mathbb F_2((t))\), group \(\mathbb Q\), and let \(a(g)\in[0,1)\cap\mathbb Q\) represent the 2-primary part of \(g+\mathbb Z\) in \(\mathbb Q/\mathbb Z\). Use \(c(g,h)=t^{a(g)+a(h)-a(g+h)}\). Its exponent is integral and the cocycle identity telescopes. A multiplicative section by monomials would, on taking the \(t\)-valuation of the factors, give an additive lift of \(g\mapsto a(g)\bmod\mathbb Z\) to \(\mathbb Q\). Such a map is multiplication by a rational \(\lambda\). Evaluation at \(1/2^k\) forces \(\lambda=1\), and evaluation at \(1/3^k\) forces \(\lambda=0\). Leading coefficients give the same obstruction to a section by general series. The residue field is \(E\), and \(t\) is still a \(p\)-basis: divide each coefficient at \(g\) by the scalar in \(u_{g/p}^p/u_g\), decompose in the basis of \(E\), and rescale supports by \(1/p\); uniqueness follows coefficientwise. This test uses the coefficient embedding and does not certify the full fine axiom scheme for the Hahn field.

On \((1/6)\mathbb Z\), the local splitting gives \(u_{k/6}\mapsto t^{-\lfloor k/2\rfloor}s^k\). The smooth fourfold \(Z^2+Z=X_1X_2+X_3X_4\) admits a series witness with \(X_i=u_{k_i/6}\) for \(k_i=1,3,2,4\). Its right side maps to \(f=t^{-1}s^4+t^{-3}s^6\), and \(Z=\sum_{j\ge0}f^{2^j}\) works in this chart. The computation checked the twist products and the exact residual after each of twelve partial sums. The fourfold has obvious constant points too. The test exercises the specialization mechanism on a genuinely nonsplit twist.

The closure hypothesis is substantive. In the untwisted \(\mathbb Q\)-Hahn field, \(\sum_{j\ge1}u_{-1/p^j}\) solves \(Z^p-Z=u_{-1}\) and cannot be approximated to value zero by any fraction of finite-support series. Such a fraction is supported in a single cyclic subgroup of \(\mathbb Q\), while the series has unbounded denominators below zero. The coefficient \(u_{-1}\) is nonconstant, so this only obstructs the approximation method. [Poonen, Mal’cev–Neumann fields](https://math.mit.edu/~poonen/papers/amsval.pdf)

## Exact computations and remaining gaps

The [standalone Python verifier](../notes/verify_three_transfer_routes.py) uses exact finite rings. It checked the original audit truncation in 2,048 cases and the norm minimum on all 37,440 triples over \(\mathbb F_2[t]/(t^n)\) for \(2\le n\le5\), with 8, 32, 128 and 512 solutions respectively. It checked 204 correlated-box mixed differences, 18,576 critical-band comparisons, 910 specialized variable-coefficient jet identities, 625 twist products and twelve fourfold jets. In exhaustive binary homogeneous-form searches at \((1,1)\), 109 of 120 singular forms through degree 7 at \(p=2\), 114 of 116 through degree 5 at \(p=3\), and 152 of 152 through degree 4 at \(p=5\) were not polynomial \(p\)-th powers. The counts use formal partials and include forms with a common monomial factor.

The outstanding steps are a quantitative critical-locus descent for general surviving ternary terms, transfer for unrestricted bivariate supports and low mixed remainders, and height-zero specialization for arbitrary smooth witnesses in BQ-w. The nonstandard conclusions above come from the proofs. No finite enumeration can establish them.
