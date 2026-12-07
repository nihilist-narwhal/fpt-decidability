# Quadratic cancellation on a unit-Jacobian curve at non-base valuation

This supplies Branch 3 of the launchpad's odd-characteristic quadratic reduction, under its selected-sheet lemma, disk bounds, T17-Purity and deep higher-term theorem. The rank-one analytic input is one-variable Weierstrass preparation and division. The construction uses one divisor of degree bounded by a polynomial resultant and one translation, regardless of the value group or requested precision.

## Choose the disk

Use the launchpad notation \(F=W^p-2bW-aW^2-C\), \(Z=aW+b\), \(D=b^p-a^{p-1}b^2+a^p C\), \(d=v(a(q_2))\notin\Gamma_1\), \(v(b(q_2))\ge d\), \(\zeta=v(Z_2)\). In Branch 3,
\[
(p-1)M\le p\zeta<M+pd.
\]
Hence \(pd>(p-2)M\) and \(p((p-1)d-(p-2)\zeta)>pd-(p-2)M>0\). In the identity \(a^pF=Z^p-a^{p-1}Z^2-D\) this forces \(v(D(q_2))=p\zeta\).

Jointly pin the original functions as in the [selected-sheet lemma, §2](CONSTANT_SLOPE_CURVE_TRANSFER.md). In the local parameter \(T=Y-u\), write \(\delta=v(T_2)\). The finite Taylor head of \(a\) has bound \(n\) given by its numerator resultant degree, and all Taylor coefficients have value at least \(A=\min_{i\le n}v(a_i)\). Since \(d\) is non-base, \(\delta\) is non-base and there is a unique active index \(1\le r\le n\). Two distinct minimizing indices would put a nonzero integer multiple of \(\delta\) in the pure base group. Set \(\gamma=v(a_r)\). Choose a positive base radius \(\beta<\delta\) strictly above zero, \((\gamma-A)/(n+1-r)\), and all \((\gamma-v(a_i))/(i-r)\) for nonzero head terms \(i>r\). These bounds are strictly below \(\delta\) by the head inequalities (for the tail use an index realizing \(A\)) and the base ceiling lemma applies. Smaller indices stay strictly above the active term as one decreases the radius from \(\delta\) to \(\beta\).

Write \(T=\pi_\beta S\) and scale the other plane coordinate around the exact base center by the same factor. The new plane equation \(P(V,S)\) has linear reduction \(c(V-L(S))\), \(c\ne0\), with \(L\) affine linear over the residue field. Put \(k=a_r\pi_\beta^r\), \(m=v(k)\), \(\sigma=v(S_2)=\delta-\beta\). On the selected geometric unit disk the branch expansion of \(a/k\) reduces to \(S^r\). In particular \(d=m+r\sigma\). The original unit denominators have constant nonzero reduction on this rescaled disk.

## Prepare the divisor with the correct residue branch

Write \(a=N/D_a\) on the chart. Seek a monic \(I=S^r+\sum_{i<r}e_i S^i\) and a polynomial \(J\) of degree below \(r\). Impose the two polynomial remainder equations
\[
 P(J,S)\equiv N(J,S)\equiv0\pmod I,\qquad
 \bar I=S^r,\qquad \bar J=L(S)\bmod S^r .
\]
Thus on \(P=V-S\), for instance, \(J\) reduces to \(S\) for every \(r\ge2\). All equations use the unscaled polynomial numerator, even when division of its ambient coefficients by \(k\) would leave the valuation ring.

Over a complete algebraically closed rank-one field the linear reduction of \(P\) gives an integral analytic branch \(V=f(S)\) on the closed unit disk. Indeed, after lifting the residue coefficients, the equation is linear in \(V\) plus a polynomial with all coefficients of norm strictly below one, giving a contraction in the integral Tate algebra. Weierstrass preparation of \(a(f,S)/k\) yields a monic \(I\) of degree \(r\) with reduction \(S^r\) and a unit with reduction 1. Take \(J=f\bmod I\) by monic division. Its reduction is \(L\bmod S^r\). Conversely any solution in the prescribed residue classes has \(I\mid f-J\) in the Tate algebra: the divided difference of \(P\) between \(f\) and \(J\) has constant unit reduction. Thus \(I\mid N(f,S)\), and the uniqueness of the prepared polynomial and of the remainder forces this same pair. [Weierstrass preparation and division in the Tate algebra](https://par.nsf.gov/servlets/purl/10519575#page=6)

For descent, check separability even for inseparable or repeated roots of \(I\). In the finite algebra \(B=K[S]/I\) write \(R_P=P(J,S)/I\), \(R_N=N(J,S)/I\). A tangent vector \((E,H)=(\Delta I,\Delta J)\) in the kernel satisfies
\[
 P_V H-R_P E=0,\qquad N_V H-R_N E=0\quad\text{in }B .
\]
Here \(P_V(J,S)\) is invertible. Modulo \(I\), expansion at \(J\) gives \((f-J)/I=-R_P/P_V\), so \(R_N-N_V R_P/P_V\) is the image of \(N(f,S)/I\). The latter is \(k\) times an analytic unit since \(D_a(f,S)\) is a unit. Its image is invertible in \(B\) over the field. Therefore \(E=H=0\). This proves the required nonzero determinant without an integral determinant normalization.

Here is the finite statement used to pass to arbitrary rank. Fix the polynomial formats and \(r\). State linear reduction of \(P\), the chart-unit condition, and \(v(a/k-S^r)>0\) for every integral geometric pair with \(P=0\). In complete algebraically closed rank one this last condition implies the claimed analytic reduction by the Gauss norm and the infinite residue field. The conclusion specifies the two remainders, the two residue classes, uniqueness, and a nonzero Jacobian. It also specifies the unit value of the outer quotient as follows. With \(H_P=(P(V,S)-P(J,S))/(V-J)\) and \(H_N\) defined likewise, on the curve
\[
 a/I=(R_N H_P-H_N R_P)/(D_a H_P).
\]
Thus \(v((a/I)/k-1)>0\) everywhere on the geometric disk is a finite valued-field condition using the right side, including where \(I=0\). It holds by preparation in rank one. These assertions transfer by completeness of equal-characteristic ACVF as in the [selected-sheet lemma](CONSTANT_SLOPE_CURVE_TRANSFER.md). Apply them in the valued algebraic closure of the base. The nonzero Jacobian makes the solution separable over the base. Henselianity makes its valuation invariant under base automorphisms, so uniqueness in the prescribed residue classes puts every coefficient of \(I,J\) in the base. Write \(a=k I U\). The quotient formula gives \(U\) a base-rational presentation with scalar and chart-unit denominators and geometric disk reduction 1.

## One translation at the original precision

Reduce \(b(J,S)\) modulo \(I\) to its unique remainder \(R\) of degree below \(r\). For rational \(b\), its denominator is invertible in \(\mathcal O_1[S]/I\): multiplication by it has invertible reduction modulo the maximal ideal, hence unit determinant. The resulting remainder is integral. Put \(q=(b-R)/I\). Applying the same divided-difference formula to the integral numerator of \(b-R\) supplies an integral numerator and chart-unit denominator for \(q\).

At \(S_2\) a nonzero regular function on this disk with only scalar and constant-reduction unit denominators has value \(g+i\sigma\), \(g\in\Gamma_1, i\ge0\). Indeed clear scalars, apply the finite-head lemma to the polynomial numerator at the original disk origin, and use the constant denominator value. The numerator resultant has Gauss equality there at \(\sigma\): its finite monomials have distinct weights by purity. This gives the selected-sheet head equality even for a numerator introduced after the first pin. The same reasoning applies to a normalized chart-unit denominator with constant geometric reduction. Different integer slopes cannot have equal values at this witness.

Now \(v(I(S_2))=r\sigma\). In \(b=R+I q\), the slope of a nonzero \(R\) is less than \(r\) and that of a nonzero \(I q\) is at least \(r\). Hence \(v(b(q_2))\ge d\) forces \(v(q(q_2))\ge m\), including the zero cases. The base-rational function \(Q=-q/(kU)\) is analytic up to a base scalar on the original disk and integral at the witness. Pin \(q\) at the fixed base threshold \(m\) as in §5 of the selected-sheet lemma. On this subdisk \(Q\) has nonnegative disk valuation and its denominator is a constant-reduction unit up to a base scalar. All subsequent transfers stay on the subdisk.

With \(W=Q+W_1\) the new half-linear coefficient is exactly \(R=b+aQ\), and the new constant is \(C_1=C+2bQ+aQ^2-Q^p\). The invariant satisfies \(D=R^p-a^{p-1}R^2+a^p C_1\) at every point. To compare slopes use the **original** rescaled disk where \(Q,C_1\) are regular up to scalars. Suppose \(v(R(S_2))=x<\zeta\). The strict Branch 3 margin \((p-1)d>(p-2)\zeta\) implies \((p-1)d+2x>px\). Thus the mixed term is already strictly above \(R^p\). A nonzero \(R\) has active slope \(s<r\), whereas nonzero \(a^p C_1\) has slope \(pr+i\) with \(i\ge0\). Its value cannot equal that of \(R^p\), of slope \(ps\). The invariant would give \(v(D)\le px<p\zeta\), a contradiction. It follows that \(v(R)\ge\zeta\), and \(aW_{1,2}=Z_2-R\) also has valuation at least \(\zeta\).

Write \(d_*=\lceil(p-1)M/p\rceil\), \(\theta=v(W_{1,2})\). We have \(v(2R)\ge d_*\) and \(d+\theta\ge d_*\). If \(p\theta\ge M\), both perturbation terms have value at least \(d_*+\theta\ge M\), so \(v(C_1)\ge M\) and T3 transfers the zero section on this disk. Otherwise \(p\theta<M\) and T17-Purity gives a base \(0\le h\le\theta\) with \(d+h\ge d_*\). For this application scalar denominators shift the head intercepts by base values, and constant-reduction units have fixed value on the disk. Pin the scaled coefficients and target at their base bounds, as in the [tame rescaling proof](CURVE_RESIDUE_DEGREE.md). Substituting \(W_1=\pi_h U_1\) gives positive base precision \(M-ph\) and both perturbations satisfy the deep threshold there. The [higher-term theorem and its rational disk hypotheses](DEEP_HIGHER_TERMS_ON_CURVES.md) transfer this row. Undo the scaling and the translation on the same disk. The recovered integral \(W\) satisfies the original inequality at \(M\).
