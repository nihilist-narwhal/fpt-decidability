# A separated balance for the thirty-second-power quintic

Consider the characteristic-two equation
\[
 \wp(y)=s^{-B}(z+U^{32}z^3+z^5)+c,\qquad w(c)\ge0 .
\]
Use the monomial and henselian hypotheses and the conditional two-scalar transfer theorem of the [separated quintic calculation](QUINTIC_SEPARATED_POSITIVE_TIE.md). The parameter recovered below is the actual \(U\), including when its normalized residue is algebraic over the lower residue field.

The test chosen before comparing proposed chart-selection rules was \(B=128,\ w(U)=1\) at the separated critical balance. More generally let \(u=w(U)\), \(0<u<B/96\), and consider the outer balance
\[
 w(z^2+U^{16}z+1)=B/4+8u .
\]
This exceeds \(32u\), the value separating the two roots. For \(B/160<u<B/96\) the quintic tail at the first normalized balance has negative value. In the full stated interval the following charts recover every witness except for one specified inner equality of values **and** residues. The equality is attainable. A further expansion below resolves it when \(B=128u\), including the independently chosen test. Thus every witness on the separated outer balance on this slope transfers.

## Pull back the exact polynomial, keeping the original parameter

Apply the coordinate identities of the [sixteenth-power calculation](QUINTIC_SEPARATED_POSITIVE_TIE.md) with source parameter \(U'=U^2\), so \(w(U')=2u\). Write \(\lambda'+1/\lambda'=U^2\) for the root selected there by the separated critical point. It has the actual square root \(\lambda=(\lambda'+1)/U\), with \(\lambda+1/\lambda=U\). Take
\[
 V=(\lambda+1)/s^{u/2},\qquad p=B/16-2u>4u,qquad t_0=-p+u .
\]
The normalized parameter of the sixteenth-power calculation is exactly \(V^2\). Every earlier simple-fiber exit there retains this parameter and an ordinate, so retaining \(V\) and that ordinate recovers \(U\) as well. It remains to consider the final polynomial chart before its last projection. Its fiber variable \(T\) is integral. Written without discarding any tails, the equation is
\[
 \wp(Y)=c+a_0+a_1 T+a_2T^2+a_3T^3+a_4T^4+a_5T^5 .
\]
The final displayed equation (4) in the linked calculation, including its coefficientwise remainder bounds, gives
\[
 a_0\sim s^{t_0}V^6,\qquad a_1\sim s^{t_0}V^6,\qquad
 a_3\sim s^{-p}V^4,\qquad
 w(a_2),w(a_4),w(a_5)>t_0 .
\]
Here \(a\sim b\) means their ratio has residue one. All five-degree polynomial substitutions are translations or scalings. Their coefficients are regular functions on the normalized unit charts, with any selected auxiliary root adjoined by a simple equation. In particular the error bounds remain valid when the recovery variable is \(V\).

Each \(a_i\) has an exact square root in the fine henselization over \(K(V)\). To see this without requiring a square root of a general element of \(K\), exclude \(c\) as above. All explicit coefficient expressions of the source chart then use only characteristic-two arithmetic, the specified base monomials, \(V^2\), and its displayed auxiliary root \(r\) with \(r+1=\alpha^2r^2\). Pulling back the expressions for the coefficients, including all already performed square shifts, amounts to applying Frobenius to the same expressions with monomial exponents halved and argument \(V\). The auxiliary equation in this copy has the same simple normalized derivative; its selected root squares to the selected source root by uniqueness. This also supplies regular normalized expressions for the new square roots. The construction never takes a square root of the ordinate or the fiber variable.

## Remove the constant and locate the exact derivative root

Shift the ordinate by \(\sqrt{a_0}\). The constant of the new equation is \(c+\sqrt{a_0}\) with leading term \(s^{t_0/2}V^3\). For nonzero \(T\) put \(e=w(T)\). When \(e<u/2\) the cubic is the unique leading term. When \(u/2<e<(p-u)/2\) the linear term leads. At \(e=(p-u)/2\) the linear term and constant tie, and the linear derivative in normalized \(T\) is a unit. For \(e>(p-u)/2\), including \(T=0\), the constant leads with nonzero \(V\)-derivative. These inequalities follow by comparing \(-p+3e,\ t_0+e,\ t_0/2\); the bounds on the other coefficients are strict. Thus each branch is recovered by one simple projection.

At \(e=u/2\) set \(T=s^{u/2}W\). The initial form in \(W\) is \(V^4W^3+V^6W\). Unless \(\bar W=\bar V\) its \(W\)-derivative is nonzero. Otherwise lift the exact center \(q\) solving
\[
 \sqrt{a_1}+\sqrt{a_3}\,q+\sqrt{a_5}\,q^2=0,\qquad q\sim s^{u/2}V .
\]
Indeed after scaling \(q=s^{u/2}Q\), the residual equation is \(\bar V^3+\bar V^2\bar Q=0\). The squared equation implies that \(q\) kills the entire derivative and the entire odd part of the quintic, since the odd part equals the variable times the derivative.

Write \(H=T-q\), with \(h=w(H)>u/2\) or \(H=0\). Shift the ordinate again by \(\sqrt{a_2}q+\sqrt{a_4}q^2\). The exact result is
\[
 \wp(Y_*)=c+g+(a_2+a_3q)H^2+a_3H^3+(a_4+a_5q)H^4+a_5H^5,
 \qquad g=\sqrt{a_0}+\sqrt{a_2}q+\sqrt{a_4}q^2 .
\]
The last two summands of \(g\) have value strictly above \(t_0/2\). The quadratic coefficient has leading term \(s^{-p+u/2}V^5\). For \(h>u/2\) the cubic is strictly above the quadratic. The fourth and fifth terms are higher still than the quadratic by the coefficient bounds. The only leading comparison is consequently
\[
 -p+u/2+2h\quad\text{versus}\quad(-p+u)/2 .
\]
On either strict side retain \(H,Y_*\). On the first side the normalized \(V\)-derivative is \(\bar V^4\overline{(H/s^h)}^2\ne0\); on the second it is \(\bar V^2\ne0\). The second side also includes \(H=0\). At \(h=p/4\) the initial form is
\[
 \bar V^3(1+\bar V\bar J)^2,\qquad J=H/s^{p/4}.
\]
Its \(V\)-derivative is \(\bar V^2(1+\bar V\bar J)^2\). Hence the only exception is **\(h=p/4\) with \(\bar V\bar J=1\)**. Both initial partial derivatives vanish there. For the originally chosen test these conditions are \(w(T)=1/2\), \(w(T-q)=3/2\) and \(\bar V\overline{(T-q)/s^{3/2}}=1\).

For reverse recovery, append the normalized auxiliary equations for the square-root copy and for \(Q\) to the equation for \(V\). Their simple diagonal in the auxiliary variables identifies the tangent direction with differentiation along the displayed residue functions of \(V\). The nonzero derivatives above therefore give invertible joint Jacobians. The standard coarse residue and fine Hensel argument from the linked proof selects the actual roots. All changes then invert to \(U,z,y\); applying the two-scalar input preserves finite guards involving the original \(U\).

## Attainment and comparison of the chart rules, December 10, 2026

The final equality occurs at an actual point in the project's Hahn model. Use \(B=128,u=1,V=1\), so \(\lambda=1+s^{1/2}\), \(U=\lambda+1/\lambda\). Form all algebraic coefficients and \(q\) in \(\mathbb F_2((s^{\mathbb Q}))\) by the stated simple lifts. Choose \(T=q+s^{3/2}\). The inverse fiber translations produce the required separated point in the original \(z\)-chart: at each previous critical balance the inverse changes add a positive displacement to its specified unit center. The last normalized coordinate before translation is \(1+T+H_{\rm src}\) with \(w(H_{\rm src})>0\), hence is a unit with the required residue. To obtain an ordinate, choose \(c\in\mathbb F_2\) to cancel the constant Hahn coefficient of \(s^{-128}(z+U^{32}z^3+z^5)\). Any negative part \(f_-\) has Artin–Schreier primitive \(\sum_{n\ge1} f_-^{1/2^n}\) in this perfect-coefficient Hahn field: below any fixed negative value only finitely many summands can contribute, and their supports are well ordered. The positive part has a root by Hensel. The witness also lies in the ambient \(\mathbb F_2((t))((s^{\mathbb Q}))\). This construction tests the local chart and makes no transcendence-degree claim.

The independently selected negative-tail test and the proposed dyadic chart rule agree on the appearance of a square of a mixed expression. At the last face the expression is explicitly \(V^3(1+VJ)^2\). The full centered equation has a residual cubic in \(H\), and its linear coefficient is identically zero. The initial face therefore supplies no nonzero odd linear term for a further application of the proposed rule in these coordinates. The next calculation supplies the additional coefficient information on the slope chosen for the test. The existence of a witness confirms that the remaining equality cannot be removed by a strict valuation inequality.

The [narrow verifier](scripts/quintic_32_independent_checks.py) checks the centered identity, the two reduced derivatives and the edge inequalities. Its input coefficient bounds are those of the [separated-chart verifier](scripts/quintic_separated_checks.py).

## Closing the final equality on the full slope \(B=128u\)

Use \(s^u\) as the monomial coordinate throughout this section and write it as \(s\); equivalently normalize \(u=1\). Then \(p=6\). Put \(v=V^2\) and \(\ell=1+sv\). Congruences modulo integral terms here mean **coefficientwise** modulo coarse-integral regular functions on the normalized unit chart, including the simple-root auxiliaries. Thus the integral error remains zero on reduction whenever the equation is divided by a monomial of negative value. These congruences hold with \(V\) as recovery variable.

In the notation of the [source chart checker](scripts/quintic_separated_checks.py), the source has \(a=g=s\), auxiliary \(j\) a unit, \(\alpha=s^4\ell^7/v^{12}\), and its last translation has size \(O(s^6)\). The terms involving the original cubic and linear fiber coefficients have scale \(s^{-6}\). We may therefore replace their last translated argument by \(1+T\) modulo integral terms. The old quintic and quadratic tail terms have scales \(s^{22}\) and \(s^8\), respectively. The constant \(s^{-4}\ell^4/v^4\) is removed by its displayed square shift; its residual linear half remains. Of the remaining shifts only the one with summand \(s^{-3}vT\) contributes negative coefficients. Consequently
\[
 \sum a_i T^i\equiv
 s^{-6}v^2\big[\ell^2(1+T)^3+\ell(1+T)+T^2\big]
       +s^{-3}vT+s^{-2}\ell^2 v^{-2}.
\]
This gives the complete negative coefficients below; a blank denotes an integral coefficient.

| Coefficient | Negative part modulo integral regular functions |
|---|---|
| \(a_0\) | \(s^{-5}V^6+s^{-4}V^8+s^{-2}V^{-4}\) |
| \(a_1\) | \(s^{-5}V^6+s^{-4}V^8+s^{-3}V^2\) |
| \(a_2\) | \(s^{-4}V^8\) |
| \(a_3\) | \(s^{-6}V^4+s^{-4}V^8\) |
| \(a_4,a_5\) | |

Taking square roots preserves the integral remainder because every coefficient is the Frobenius pullback described above. In the center equation, \(\sqrt{a_5}q^2\) is integral, while \(w(\sqrt{a_3})=-3\). Thus, modulo \(s^3\),
\[
 q=s^{1/2}V+sV^2+s^{3/2}(V^{-1}+V^3)+s^2V^4
       +s^{5/2}(V+V^5)+O(s^3).
\]
This follows by multiplying the displayed approximation by \(\sqrt{a_3}\) and comparing its negative coefficients with \(\sqrt{a_1}\). The inverse of the normalized \(\sqrt{a_3}\) is regular at the unit \(V\), so the error estimate is uniform with \(V\) variable.

At the last equality write \(H=s^{3/2}V^{-1}(1+R)\) with \(w(R)>0\), allowing \(R=0\). Substitute the expansions into the exact centered equation. An \(O(s^3)\) error in \(q\) is enough: its most negative prefactor is \(a_3H^2\) of value \(-3\). The coefficients in the following table are the entire negative part of the equation before further shifts.

| Power of \(s\) | Coefficient |
|---|---|
| \(-5/2\) | \(V^3 R^2\) |
| \(-2\) | \(V^4 R^2\) |
| \(-3/2\) | \(V(R+R^3)+V^5R^2\) |
| \(-1\) | \(V^{-2}+V^6\) |
| \(-1/2\) | \(V^3R^2+V^7\) |

Shift by \(s^{-1}V^2R+s^{-1/2}(V^{-1}+V^3)\) to remove the square layers at weights \(-2\) and \(-1\). This leaves three candidate weights for \(e=w(R)>0\):
\[
 -5/2+2e,\qquad -3/2+e,\qquad -1/2 .
\]
The coefficient function of the last one is \(C(V)=V^7+V^3+V^{-1}\). Both \(C(V)\) and its derivative have unit residue. Indeed \(C(V)=(V^2+V+1)^4/V\) and \(C'(V)=(V^2+V+1)^4/V^2\), and \(X^2+X+1\) has no root in the ambient coarse residue field \(\mathbb F_2((t))\): a root would have \(t\)-value zero and reduce to a root in \(\mathbb F_2\).

* If \(0<e<1\), the first weight leads and its coefficient \(V^3\) has a nonzero \(V\)-derivative. Retain \(R\) and the shifted ordinate.
* If \(e=1\), all three weights coincide. With \(R=sS\), the initial form is \(V^3S^2+VS+C(V)\), whose \(S\)-derivative is \(V\). Retain \(V\) and the shifted ordinate.
* If \(e>1\) or \(R=0\), the last weight leads with nonzero \(V\)-derivative. Retain \(R\) and the shifted ordinate.

All leading weights used for recovery are at most \(-1/2\), strictly below the discarded integral regular terms. The joint Hensel recovery of the earlier auxiliaries therefore applies to these derivatives. This closes the whole separated outer balance for \(B=128u\), including the realized equality. On this slope the odd linear term from the proposed selector appears one layer below the initial face. It comes from translating the residual cubic, and the last transverse derivative uses the residue-field exclusion of a primitive cube root of unity.
