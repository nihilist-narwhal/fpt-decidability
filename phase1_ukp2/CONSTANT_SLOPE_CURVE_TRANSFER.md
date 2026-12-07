# The constant-slope degree-p row over a smooth center curve

Let \(K_1\subseteq K_2\) be launchpad models. Use the fine valuation, integral ring \(\mathcal O\), common \(p\)-basis \(t\), and \(B_M=\{u:v(u)\ge M\}\). Suppose \(P(X,Y)\) is an integral-coefficient polynomial defining a geometrically integral plane curve over \(K_1\). At the integral upper witness \(q_2=(x_2,y_2)\) require \(P(q_2)=0\) and \(v(P_X(q_2))=0\). Let \(C=N/D\) with integral base polynomials and \(v(D(q_2))=0\). Take a base constant \(c\in\mathcal O_1\) and positive base precision \(M\). Then
\[
 v(w_2^p-cw_2-C(q_2))\ge M,\qquad w_2\in\mathcal O_2
\]
transfers to an integral base witness on the same unit-derivative and unit-denominator locus. This proof uses A1, fine-box A2, the one-variable joint center lemma L2/L3, smooth curve transfer T3 and monic bivariate degree-\(p\) transfer T15 as stated in the launchpad. It also works with the coordinates interchanged. No assertion about arbitrary varying \(c(q)\) or other powers of \(w\) is needed.

If \(c\ne0\) and \(pv(c)<(p-1)M\), ordinary Newton–Hensel lifts in \(w\) to a smooth exact point of a finite étale cover of the unit chart; apply T3. Henceforth \(pv(c)\ge(p-1)M\), including \(c=0\).

## 1. A finite integral space for symbolic peeling

Write \(Z=DP_X\), \(H=NP_X\). Use numerator polynomials \(E\) of total degree at most \(d=\max(\deg H,\deg D+\deg P,0)\), increasing \(d\) if necessary for a zero polynomial. In the ambient ring split the coefficients and the exponents of \(E(DP)^{p-1}\) in the \(p\)-basis \(t,X,Y\). Denote by \(T_{rs}(E)\) the root polynomial of its slot \(t^r X^{p-1}Y^s\), \(0\le r,s<p\). Its integral coefficients follow from the \(t\)-slot valuation identity. Its total degree is at most \(\lfloor(d+(p-1)(\deg D+\deg P))/p\rfloor\le d\). On the unit chart,
\[
 \frac{E}{Z}=\sum_{r,s<p}t^rY^s\left(\frac{T_{rs}(E)}{Z}\right)^p .
\]
Indeed, the Hasse derivative in \(X\) of order \(p-1\), reduced modulo \(P\), gives \(E D^{p-1}P_X^{p-1}\) on the left before division by \(Z^p\). On the right only the \(X^{p-1}\) slots contribute. This computes in ordinary polynomial coordinates, without a basis choice for a quotient module.

There exists an integral numerator \(b\) of degree at most \(d\) such that
\[
             p\,v_{\rm G}\big(b-T_{00}(H+c b)\big)\ge M .
\]
To see why A2 applies, present each coefficient \(b_i\) as \(\sum t^j z_{ij}^p\) with independent integral \(z_{ij}\). The map \(b\mapsto T_{00}(H+cb)\) is affine-linear in these coordinates: expand on monomials and use additivity and \(T_{00}(z^p E)=zT_{00}(E)\) for field scalars. Thus every residual coefficient is polynomial in the \(z_{ij}\). Maximize their minimum valuation in \(K_1\) by packing them as \(\sum t^i e_i^h\) with \(h\) at least the number of coefficients and \(0\le i<h\). Increasing the minimum strictly increases the packed value, by discreteness and distinct congruence classes. If the maximizer has finite residual order \(g\) with \(pg<M\), replace \(b\) by \(b'=T_{00}(H+cb)\). The zeroth \(t\)-slot gives
\[
 p\,v_{\rm G}\big(b'-T_{00}(H+cb')\big)\ge v(c)+g>pg .
\]
Here \(D,P\) are integral and the zeroth slot has no loss of a valuation digit. This contradicts maximality. A2 is used once on a finite box whose coordinates are indexed by degree, independently of \(M\).

Translate \(w\) by \(b/Z\). The \((0,0)\) residual now vanishes to precision \(M\) everywhere on the unit chart. The exact remaining predicate is
\[
 v\left(w^p-cw-\sum_{r=1}^{p-1}t^r B_r(q)^p-S(q)\right)\ge M,
 \qquad S=\sum_{s=1}^{p-1}Y^s\sum_{r=0}^{p-1}t^r H_{rs}(q)^p .
\]
Here \(B_r,H_{rs}\) are the other slots of \(H+cb\) divided by \(Z\); \(w\) now denotes the translated variable. All are integral on the chart. We never identify the symbolic \(Y\)-slots with field Cartier coordinates after evaluation.

Put \(\Lambda=\min(v(S(q_2)),M)\). Every finite principal value \(p v(w_2)\) and \(r+p v(B_r(q_2))\) is at least \(\Lambda\). Otherwise the smallest is unique by its class modulo \(p\Gamma_2\); call it \(\gamma<\Lambda\). We have \(p(v(c)+v(w_2))\ge(p-1)M+\gamma>p\gamma\), which makes cancellation impossible. If \(\Lambda=M\), take \(w=0\) and use T3 on the center curve with these rational valuation guards. In the rest of the argument \(G=M-\Lambda>0\).

## 2. Joint pinning for the selected sheet

For \(g=S,B_r,S'\), where the prime denotes the tangent derivative with respect to \(Y\) along the curve, choose an integral polynomial numerator and integral denominator that is a unit on the chart. For \(S'\) differentiate the displayed peeled formula: only the factors \(Y^s\) contribute. Omit identically zero functions. Each resultant \(R_g(Y)=\operatorname{Res}_X(P,\mathrm{num}(g))\) is a nonzero base polynomial. Use the joint center lemma on all these polynomials and \(Y^p-Y\). If \(y_2\) is algebraic over the base, it and \(x_2\) are in the base by relative algebraic closure (the unit derivative precludes an identically zero specialized polynomial at the witness). Then one-variable transfer in \(w\) suffices.

For the exact joint pin one can use L2(1) directly. For each root \(\xi_i\) of the product choose its valuation-independent base approximant \(c_i\), so \(v(z-\xi_i)=\min(v(z-c_i),e_i)\) at every upper-field \(z\). Pick \(u=c_i\) maximizing \(\delta=v(y_2-c_i)\). Then \(\min(\delta,v(u-c_i))=v(y_2-c_i)\) for every \(i\), and consequently \(\min(\delta,v(u-\xi_i))=v(y_2-\xi_i)\). Multiply the linear factors to obtain the joint Gauss equality. The roots of \(Y^p-Y\) include the base digit matching \(y_2\), so \(u\) is integral and \(\delta\ge1\). This works also for \(\delta\notin\Gamma_1\).

Thus we get an integral base center \(u\), with \(\delta=v(y_2-u)\ge1\), at which every listed polynomial has its Taylor Gauss value at radius \(\delta\) equal to its evaluated value at \(y_2\). Inclusion of \(Y^p-Y\) ensures radius at least one since \(y_2\) shares a residue with one of its roots. Hensel at the common residue of \(x_2\) gives \(x_u\in K_1\) over \(u\). The formal branch \(X(u+T)\) with \(X(u)=x_u\) has integral coefficients by the implicit recursion. The denominators and \(P_X\) stay units throughout the residue tube. For \(g\) write this formal expansion as \(\sum g_i T^i\).

Here are the analytic facts used, with their arbitrary-rank justification. Write \(d_g=\deg R_g\). Bézout in \(X\) over \(\mathcal O[Y]\), evaluated on the selected sheet, gives \(R_g(u+T)=g(T)H_g(T)\) with \(H_g\) integral formal. This uses the polynomial numerator resultant even if another sheet has a pole of \(g\). In a complete algebraically closed rank-one field the weighted Gauss valuation on the disk of positive radius parameter \(\delta\) is multiplicative. Since \(R_g\) attains this value at the witness, both factors attain theirs there. In particular:
1. \(v(g(q_2))=\min_{i\le d_g}(v(g_i)+i\delta)\). For any real weight \(\epsilon>0\), last minimizing indices add under multiplication (the two last minimizing terms give a unique contribution there). The last for \(g\) is at most \(d_g\). Letting \(\epsilon\) decrease to zero gives \(v(g_i)\ge a_g:=\min_{i\le d_g}v(g_i)\) for every \(i\).
2. On the same disk centered at \(y_2\), every coefficient of order \(j\) of the branch expansion of \(g\) has value at least \(v(g(q_2))-j\delta\), by translation inside the disk.
3. On any smaller or larger disk with *positive* base radius parameter \(\beta\), the error after degree \(L\ge d_g\) has value at least \(a_g+(L+1)\beta\).

These uses also hold for arbitrary-rank valuations. For fixed polynomial formats, finite coefficient indices and truncation degree, the coefficient comparisons and the evaluated remainder bound are first-order in valued fields. Formal coefficients to any fixed order are obtained by the finite unit-derivative recursion. The selected sheet at an evaluation is specified by \(P=0\) and equality of the \(X\)-residue with \(x_u\). Radius parameters are represented by field elements (e.g. \(y_2-u\)). The numerator pinning condition is a finite Gauss comparison on each resultant. These statements hold in a complete algebraically closed rank-one field of characteristic \(p\), hence in all nontrivially valued algebraically closed fields of equal characteristic \(p\), by completeness of \(\mathrm{ACVF}_{p,p}\). Apply them in a valued algebraic closure of the field in question. This step concerns finite algebraic formulas, and makes no convergence assumption in the original arbitrary-rank field. The same principle for the single algebraic lifting assertion below avoids using an infinite list of jet bounds as a first-order premise. [Completeness of ACVF in fixed characteristics](https://www.math.ens.psl.eu/~rideau/teaching/val/vf.pdf#page=22)

## 3. Obtaining a radius from the equation

Write the Hasse derivatives in the formal étale parameter \(Y\) as \(D^{(j)}\). Since \(S\) is a sum of \(Y^s\) times \(p\)-th-power functions with constant field multipliers, one has the exact identity
\[
 S=\sum_{j=1}^{p-1}\frac{(-1)^{j+1}}{j}\,Y^j D^{(j-1)} S'.
\]
For \(Y^s\) the multiplier sums to \(\sum_{j=1}^s(-1)^{j+1}\binom{s}{j}=1\); the derivatives here never differentiate the \(p\)-th powers. Consequently \(S'\) is nonzero. It is nonzero at the transcendental witness as well. Pinning \(S'\) in §2 and using integrality of \(Y\) gives
\[
                   d'=v(S'(q_2))\le\Lambda+(p-2)\delta .
\]

If \(2p\delta\le G\), hold \(w=w_2\) fixed and let \(f\) be the peeled residual along the sheet as a function of \(Y\). If the residual is already zero, \(S'\ne0\) gives a smooth point. Otherwise set \(v_0=v(f(q_2))\ge M\). Its derivative has value \(d'\). All higher Taylor coefficients \(f_j\) satisfy \(v(f_j)+j\delta\ge\Lambda\). This follows by §2 for \(S\) and for each \(B_r\) with weight \(r+p v(B_r(q_2))\ge\Lambda\). Hence for \(j\ge2\)
\[
 (j-1)v_0-jd'+v(f_j)\ \ge\ (j-1)G-j(p-1)\delta>0 .
\]
Also \(v_0-d'>\delta\). In the complete rank-one algebraically closed case, normalize the expansion about \(y_2\) on the disk of radius parameter \(v_0-d'\) by the old residual. Its linear coefficient is a unit, every higher coefficient has positive valuation, and the scaled higher coefficients tend to zero. Hensel (or the strict contraction on this disk) gives a unique zero there with nonzero derivative. Uniqueness includes the condition that \(X\) has the chosen residue. This exact lifting conclusion itself is a first-order assertion about the original polynomial data, the finitely many numerator pins, the evaluated principal bounds, the Euler-form data, and \(2p\delta\le G\). It therefore holds in the valued algebraic closure in arbitrary rank as in §2. With \(w_2\) fixed, this zero is isolated and separable over \(K_2\) by its nonzero Jacobian in \(X,Y\). Henselianity makes every automorphism over \(K_2\) valuation preserving, so uniqueness on the specified disk puts the zero in \(K_2\). In transferring, allow \(w\) to vary again: the two base equations \(P=0,\ f=0\) in three coordinates are smooth of dimension one there. Apply T3 with the integral and unit guards. The common \(p\)-basis and relative algebraic closure ensure a geometrically integral component through the smooth upper point.

## 4. Truncating only to the precision each term needs

It remains that \(2p\delta>G\). For each nonzero function \(g=S,B_r\) let \(L_g=d_g+2p\). Since \(a_g+d_g\delta\ge v(g(q_2))\), we obtain simultaneously
\[
 a_S+L_S\delta\ge M,\qquad
 r+p(a_{B_r}+L_{B_r}\delta)\ge M .
\]
The second inequality uses \(r+p v(B_r(q_2))\ge\Lambda\). The constants \(a_g\) are finite base values. Take the least base \(\beta\ge1\) satisfying the displayed finite linear inequalities with \(\beta\) in place of \(\delta\). Division with remainder in the base value group computes these ceilings; the same ceilings apply in the extension. Thus \(\beta\le\delta\), including when \(\delta\) is outside the base group. Every branch value on the whole \(u+B_\beta\) disk can now be replaced by its Taylor polynomial to degree \(L_g\), with error at least \(M\) for \(S\) and error of weighted value at least \(M\) in \(t^r B_r^p\). This uses the *unweighted* head minimum from §2 and works even if the disk was enlarged in rounding.

Choose a base scale of value \(\beta\) and substitute \(Y=u+\pi_\beta V\). The peeled predicate is now a single monic bivariate row with constant linear coefficient \(c\) and integral polynomial target. It has the original upper witness. T15 transfers it. For the transferred base \(Y\), Hensel recovers \(X\) with the chosen residue; the denominator is a unit. Undo the initial translation in \(w\). This proves the assertion.

## Scope and remaining questions

The argument supplies all the radius and finite-space steps for the constant-\(c\) row on the specified unit chart. The polynomial degree bound depends on formats and genus through the resultants, and is independent of the requested precision. For nonconstant \(c(q)\), differentiation adds a \(c'(q)w\) term and the crucial identification \(f'=-S'\) can fail. With higher powers of \(w\), shifting \(w\) can introduce further moving coefficients. The proof does not give the full T17-Curve claim for those rows or all of UKP2.

## 5. Variable linear coefficient on the same good-reduction chart

The following extension handles a pointwise-deep rational coefficient \(c(q)\). It retains the hypotheses on \(P,C\) and allows \(c=A/D\), using a common integral denominator with \(v(D(q_2))=0\). The numerator is integral and can have Gauss value zero even when \(c(q_2)\) has very high valuation. The shallow branch lifts in \(w\) on the open \(c\ne0\) just as before. For the deep branch set \(d_0=\lceil (p-1)M/p\rceil\). A nonzero rational \(c\) cannot vanish at a transcendental center point. The algebraic center and identically zero cases were covered above.

**First pin only the slope.** Apply §2 to its numerator resultant and \(Y^p-Y\), obtaining \(u,x_u,\delta_0\). Use its Taylor head up to \(d_c\) to choose a base \(1\le\beta_0\le\delta_0\) such that \(v(c_i)+i\beta_0\ge d_0\) for every head coefficient and \(a_c+d_c\beta_0\ge d_0\). These finitely many weak inequalities hold at \(\delta_0\), so their rounded base lower bounds work. Write \(Y=u+bT,\ X=x_u+bV,\ v(b)=\beta_0\), and replace \(P\) by \(P(x_u+bV,u+bT)/b\). The polynomial is integral and its reduction is linear with a unit \(V\)-coefficient. All integral base or upper points in this chart lie on the selected sheet; conversely the original point lies here since the implicit branch changes by value at least \(v(Y-u)\). The denominators stay units. For every integral \(T\) the equation has a unique integral \(V\), by simple Hensel and its linear reduction. Use \(P,X,Y\) below for the new equation and coordinates \(V,T\) when no confusion is possible.

**The valuation on this disk.** Embed the curve function field in the Laurent series field in the *formal* parameter \(T\) by its smooth branch at zero. For a polynomial restriction, define \(\nu\) as the minimum coefficient valuation of its expansion on this rescaled disk. This minimum is attained at a finite index. Moreover only finitely many indices attain it: apply the head and tail estimates of §2 to the expansion in the **original** coordinate at \(u\), with the positive weight \(\beta_0\). A polynomial in the new coordinates is a polynomial in the original ones with base coefficients, allowing scalar denominators. Clear those scalars before applying the estimates. A polynomial whose restriction is zero has value infinity. For a nonzero polynomial restriction, normalize by a base element of its value. The reduction is a nonzero polynomial in a formal indeterminate \(\bar T\). These reductions multiply since each coefficient of a formal product is a finite sum. Thus \(\nu\) extends by quotients to a valuation on the curve function field, with value group exactly \(\Gamma_1\) and residue field exactly \(\mathbb F_p(\bar T)\). In particular \(\nu(c)\ge d_0\) by the first pin. The valuation is an auxiliary way of measuring analytic functions on this disk. Every call to A2 below is over the original fine field \(K_1\).

For functions \(h\) with only unit chart denominators (up to base scalars), every evaluation on the disk has value at least \(\nu(h)\). More generally the Taylor coefficients on any contained positive-radius disk, weighted by its radius, have minimum at least \(\nu(h)\). In rank one these are the restriction and translation inequalities for the Gauss norm. For arbitrary rank, for each required coefficient or evaluation these are finite first-order comparisons: use the head characterization of \(\nu\) for the numerator and denominator in original coordinates, and clear base scalars. Transfer the comparisons as in §2. This avoids evaluating an infinite formal sum after a translation by a unit in the new coordinate.

**Peeling in a finite space with this valuation.** Take the finite-dimensional \(K_1\)-space \(V_d\) of restrictions of \(b/Z\) for all numerator polynomials \(b\) of total degree at most \(d\), with \(Z=DP_X\) in the new coordinates. Choose \(d\) large enough to contain \(C\) and to contain every \(t,Y\)-Cartier slot of \(C+c f\) for \(f\in V_d\). Here \(Y=T\) is the rescaled parameter. For the explicit bound, the ambient extractor of §1 takes the \((r,p-1,s)\)-slot of
\[
 H(DP)^{p-1}+A b D^{p-2}P^{p-1}.
\]
Both terms are polynomials even at \(p=2\). Their extracted degrees are bounded by the maximum of \((\deg H+(p-1)\deg(DP))/p\) and \((d+\deg A+(p-2)\deg D+(p-1)\deg P)/p\). Choose any standard \(d\) bounding both and \(\deg H\). This is an algebraic stability assertion over \(K_1\); it makes no claim of coefficientwise depth for \(A\).

The unit ball \(L=\{f\in V_d:\nu(f)\ge0\}\) has an isometric integral basis. Indeed \(\nu(f)\) is the minimum valuation of a uniformly finite list of base-linear jet coordinates on \(V_d\): the resultant degree of the numerator in the original variables is bounded in terms of \(d,P\), and the fixed denominator has a unit expansion and value zero. One may use the numerator jet itself, modulo numerators restricting to zero, or the jet of \(f\) after multiplying by the fixed denominator. For an explicit linear embedding on the quotient, use the jets of the **restricted** numerator. A zero restriction then has zero jet. The resulting vector subspace of \(K_1^n\) has a basis with integral entries and identity pivot rows: choose a nonzero vector, divide it by an entry of least value, eliminate that pivot in the subspace, and proceed on the zero-pivot subspace. Eliminate later pivot entries of earlier vectors using the integral later vectors. In this basis the norm is the minimum of coefficient valuations. All these operations are finite.

For the unique symbolic decomposition \(h=\sum t^r T^s h_{rs}^p\), one has
\[
 \nu(h)=\min_{r,s}\{r+p\nu(h_{rs})\}.
\]
Different \(r\) have distinct value classes. Among tied terms at fixed \(r\), scale their roots by a single base element of their common least value. Their residues give a nonzero combination of \(1,\bar T,\ldots,\bar T^{p-1}\) over \(\mathbb F_p(\bar T)^p\). This proves the identity and uniqueness for the slots produced by §1. In particular the zeroth slot of \(C+c f\) maps \(L\) into \(L\), and the difference on inputs \(f,f'\) has value at least \((d_0+\nu(f-f'))/p\). The other slots of an integral function are integral by discreteness of the base value group.

Use A2 on the finite coordinates of \(L\) exactly as in §1. If \(e_i\) is the chosen basis, write \(f=\sum_{ij}t^j z_{ij}^p e_i\); the zeroth slot of \(C+cf\) is its constant part plus \(\sum z_{ij}\lambda_{00}(ct^j e_i)\). Stability gives base coordinates for these fixed functions. Consequently the packed residual is a polynomial on a fine integral box. One improvement at a maximizer gives \(p\nu(f-\lambda_{00}(C+cf))\ge M\). After translating \(w\) all other slots and their residual function \(S\) have nonnegative disk valuation. The resulting equation agrees with the original at precision \(M\) on the entire selected disk.

**Second pin and small radius.** Repeat §2 on the rescaled curve for \(S,S',B_r\) **and \(c\)**, clearing numerator scalars and using the polynomial numerator resultants. This supplies a new base center and a positive radius \(\delta\); \(\delta\) now refers to the rescaled parameter. The principal weights again give \(p v(w_2)\ge\Lambda\) and \(r+p v(B_r(q_2))\ge\Lambda\). If \(\Lambda=M\), the zero section gives the T3 exit as before. Otherwise Euler gives \(v(S')\le\Lambda+(p-2)\delta\). If \(2p\delta\le M-\Lambda=G\), the slope derivative satisfies
\[
 v(c'w_2)\ \ge\ ((p-1)M+\Lambda)/p-\delta
     =\Lambda+(p-1)G/p-\delta>\Lambda+(p-2)\delta .
\]
Thus the derivative of the row with \(w_2\) frozen still has exactly the value of \(S'\). Every Taylor coefficient of \(c w_2\) also has weight at least \(\Lambda\). The Newton and T3 argument of §3 applies.

**Large radius, including the return to the base.** For \(2p\delta>G\) use the old lower bounds for the output tails of \(S,B_r\). For \(s\ge1\) let
\[
 \Lambda_s=\min\big(M,\ w_s(S),\ \min_{r>0}(r+p w_s(B_r))\big)
\]
in the second disk coordinate. Each function norm \(w_s\) is the minimum of its finite Taylor head on this disk. Thus \(\Lambda_s\) is a minimum of finitely many affine expressions with base coefficients. At \(\delta\) it equals \(\Lambda\). Add the weak inequality
\[
              p(a_c+L_c s)+\Lambda_s\ge pM,\qquad L_c=d_c+2p ,
\]
where the head minimum and resultant degree now refer to the **second** pin. At \(\delta\) this follows from \(a_c+d_c\delta\ge v(c(q_2))\ge d_0\) and \(2p\delta>G\). After expanding the finite minimum, all its inequalities have nonnegative slopes in \(s\). Choose the least base \(\beta\ge1\) satisfying these and the output-tail bounds as before. It is at most \(\delta\).

Truncate \(c,S,B_r\) to their degrees \(L_g\) on this disk. Their rescaled polynomial coefficients are integral; the slope's rescaled coefficients have value at least \(d_0\), by restriction of the first disk norm. Every retained and original principal target has weight at least \(\Lambda_\beta\). For any integral witness of **either** the truncated or the original row we must have \(p v(w)\ge\Lambda_\beta\): otherwise the monic term is strictly smaller than all principal targets and than the deep linear term. The slope truncation error times \(w\) therefore has value at least \(M\). Thus the two rows are equivalent on the whole integral box for the approximation predicate. Apply T15 to the monic bivariate polynomial with its variable polynomial slope, lift the center coordinate by Hensel and undo both chart changes and the translation. This establishes transfer for a **single arbitrary integral rational linear coefficient on the unit chart**. It does not remove higher powers of \(w\) after a translation.

## Reproduction and a failed shortcut

The variable-slope and higher-term extensions use the geometric disk valuation and the second pin. Inferring a Gauss bound just from rational point values would be invalid. On the unpinned unit disk \(t^{s-1}(T^p-T)\) has value at least \(s\) on every integral input over residue field \(\mathbb F_p\), but its Gauss value is \(s-1\). A residue pin repairs this example. On the sheet \(X+t^s X^2=T\), \(X-T\) has disk value \(s\) although the ambient numerator has coefficient minimum zero. Both cases are exercised in the [integral peeling and disk-norm verifier](../notes/verify_curve_integral_peel.py). The [radius verifier](../notes/verify_curve_radius.py) tests the Euler bound, separate numerator norms, and varying-slope truncations, including tails that vanish at the required precision only after multiplication by a guarded \(w\).

For the boundary of the deep regime one may instead shift the target by a finite base offset. At \(\alpha=v(c)\) with \(p\alpha-(p-1)M\) bounded by a standard integer, finitely many base digits raise the residual above the vertical Newton threshold, giving an exact finite étale cover of the center. The [finite-offset verifier](../notes/verify_curve_finite_offsets.py) includes examples where the unshifted exact equation fails. Iterating the evaluated zeroth Cartier slot of \(C+cw\) is a different proposed shortcut. A standard finite number of iterations need not reach the cutoff when the precision is nonstandard, and a field slot after evaluation need not be a rational function on the center curve. Section 1 achieves its fixed point by a single fine-box extremum on *symbolic* data. [Freezing and boundary tests](../notes/verify_frobenius_freezing.py)
