# Transfer by a rational section of the center curve

Use the launchpad's fine valuation, integral base polynomials and curve transfer T3 with finite open valuation conditions. Let \(M>0\) be a base precision. Put \(q=(x,y)\), \(P(q)=0\), and \(F(q,w)=w^p-c(q)w-C(q)\). The upper witness is integral and satisfies \(v(F)\ge M\). The tangent minors below are polynomials over the base:
\[
 A=P_X c_Y-P_Y c_X,\quad B=P_X C_Y-P_Y C_X,\quad G=A w+B.
\]

**Proposition.** This witness transfers if \(A(q)\ne0\) and
\[
                 2p\,v(A(q))\le(p-2)M .
\]
There is no restriction on the genus or the degree. For \(p=2\) the hypothesis is that \(A(q)\) is a unit. For odd \(p\) it also permits positive valuation of both partial derivatives of \(P\).

**Proof.** If \(p v(c)<(p-1)M\), Hensel in \(w\) lifts to an exact smooth point of \(P=F=0\): \(A\ne0\) ensures \(P\) is smooth there, and \(F_w=-c\ne0\). Otherwise keep \(p v(c)\ge(p-1)M\). If \(2v(G)<M\), hold \(w\) fixed and apply the two-equation Hensel criterion to \(P,F\) in \(x,y\). Their Jacobian determinant is \(-G\); their errors are zero and of value at least \(M\). The correction preserves integrality and the nonzero minor. Both exact lifts yield points on a smooth curve in the three original coordinates. Use T3 on the smooth locus of the component through the point. The model embedding is regular, so this component is geometrically integral (an algebraic witness is already over the base).

If \(2v(G)\ge M\), define \(w_*=-B/A\). Since \(w-w_*=G/A\), the two bounds imply \(p v(w-w_*)\ge M\). Thus \(w_*\) is integral and \(F(q,w_*)-F(q,w)=(w_*-w)^p-c(q)(w_*-w)\) has value at least \(M\). Now only the center point varies. On the smooth open of \(P=0\) where \(A\ne0\), both the integrality of \(w_*\) and the required residual bound are open rational valuation conditions over the base. For example the latter is
\[
 v\big((-B)^p+c B A^{p-1}-C A^p\big)\ge M+p v(A).
\]
T3 gives a base point satisfying these conditions. Evaluating the same section there reconstructs \(w\). This also works if the upper precision is nonstandard. No simultaneous truncation of the coefficient functions is involved.

**Sharper local test.** In the last branch the exact sufficient bounds are \(p v(G/A)\ge M\) and \(v(c)+v(G/A)\ge M\). This allows some witnesses beyond the uniform bound on \(v(A)\). At \(p=2,M=6\), take \(P=X+X^2-Y\), \(c=tX+t^4\), \(C=t^4+t^6\), and \(q=(0,0),w=t^2\). Then \(F=0,\ A=t,\ B=0,\ v(G)=3\), while \(F(q,-B/A)\) has value 4. This obstructs the proposed substitution at that witness. It leaves transfer itself intact.

**Higher terms.** For an arbitrary polynomial row \(F(q,w)\), form \(G=P_X F_Y-P_Y F_X\) with \(w\) fixed. The case \(2v(G)<M\) still lifts as above. Otherwise, if \(G_w\ne0\) and \(v(G)>2v(G_w)\), Hensel in \(w\) gives a root \(w_*\) of \(G\) differing from the witness by value at least \(h=v(G)-v(G_w)\). If \(G=0\) already, take \(w_*=w\). For finite \(h\), require \(v(D_w^{(j)}F)+jh\ge M\) for every \(j\ge1\) at the witness. Then \(F(q,w_*)\) retains the precision. Provided \(q\) is smooth on \(P=0\), the equations \(P=G=0\) are smooth of dimension one at the corrected point because \(G_w\ne0\) persists. T3 transfers the remaining open residual condition there. This criterion uses the actual higher-term variations. Singular roots of \(G\) still require separate analysis.

[Finite section check](../notes/verify_curve_critical_section.py). Over the three tested rings the check enumerated all displacements from the section, with deep linear slopes. The section worked in all 506 cases in its guaranteed branch; outside the uniform bound there were 8,118 cases where the substitution changed the output at the requested precision. The exact lifts and arbitrary-rank conclusions follow from the proof.
