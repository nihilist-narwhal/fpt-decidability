# A genuinely varying wild family with two defective projections

> **Follow-up.** The balanced two-collision branch now has a terminating degree descent for every nonzero diagonal rational separation in the specified monomial setup. [Four-pole proof](FOURTH_POWER_DESCENT.md)

Proof draft, 10 December 2026. The [shared hostile example](HOSTILE_WILD_SURFACE.md) has a positive-genus fiber depending only on constants from the lower field. This variant makes the isomorphism class of the geometric generic fiber vary with the base point. Both displayed projections still have local defect, and the finite joint tests still transfer. The point is to distinguish variation in the family from a genuinely inaccessible valuation branch.

## The family and its branch points

Use characteristic two. Take the Hahn pair and coarse valuation w from the [one-missing-direction example](ONE_MISSING_DIRECTION.md): the upper field is $\mathbb F_2((t))((s^{\mathbb Q}))$, and the countable elementary subfield K in the language with both valuations contains the monomials $s^q$ and t. This supplies a structural test. The target-ultrapower version at the end of the [hostile-surface note](HOSTILE_WILD_SURFACE.md) realizes the same bounded-cut example over an elementary Laurent-field base. Choose a diagonal x of positive fine value, transcendental over the countable coarse residue field Kw. Choose j of positive fine value with $j^2+j=x^3$ by Hensel. The smooth projective base curve defined by this equation has genus one. Its function field embeds by evaluation at $(x,j)$. Put $H=K(x,j)^h$ for the fine valuation inside the upper field. This core has total and coarse residue transcendence degree one over K.

Put $d=t^2+t,\ g=1+t$, and write
$$
 P(R)=R^2+R,\quad Q(R)=R^2+tR,\quad A(Z)=Z^2+dZ,\quad B(Y)=Y^2+gY.
$$
Direct expansion gives $U(R)=A(P(R))=B(Q(R))$. For a fixed integer $M>0$ take the surface over the genus-one base with fiber equation
$$
 B(Y)=A(Z)+s^M R_x(A(Z)),\qquad R_x(T)=\frac{1}{T(T-1)(T-x)} .
$$
Here the left and right sides are defined on the indicated affine open. The function field of the surface dominates the genus-one base, so the surface is geometrically nonrational: a dominant rational map from a rational surface to that curve would restrict on a suitable line to a nonconstant map from the projective line, contrary to Lüroth's theorem.

The geometric generic fiber is itself **non-isotrivial** as a curve over the base. After scaling Y, its map to the Z-line is an Artin–Schreier double cover. There are six distinct simple poles at the preimages under the étale quadratic A of $0,1,x$. They are branch points. The cover is connected and has genus at least two by the different formula (the six simple poles alone contribute 12 to the different). The degree-two map of a hyperelliptic curve of genus at least two is unique up to a projective linear transformation. If the curve became constant after extending algebraically closed fields, the cross ratios of any four distinct geometric branch points would lie in the algebraic closure of K. But three distinct points above 0 and 1 are constant, while a point above x is transcendental over K. Their cross ratio is nonconstant. This calculation uses simple poles, which an Artin–Schreier coboundary cannot cancel.

## A defective branch that can be moved

Choose a Hahn series $r=\sum_{n\ge1}\epsilon_n s^{-1/n}$ with first coefficient 1, infinitely many nonzero coefficients, and $w(r-h)<0$ for every h algebraic over H in a common algebraic closure. Countability supplies this choice, since distinct series give distinct cosets of the valuation ring. Its partial sums $r_N\in K$ approximate up to a cut cofinal below 0. Thus every finite list of rational expressions in r over H has the same coarse leading terms as at a sufficiently late $r_N$, by factoring the finitely many polynomials into linear factors. In particular $H(r)w=Hw$.

Here $w(r)=-1$, $w(U(r))=-4$, and $w(R_x(U(r)))=12$. The equation $B(\delta)=s^M R_x(U(r))$ has a unique root of positive coarse value in the coarse henselization of $H(U(r))$, since its linear coefficient g is a coarse unit. Put $Z=P(r),\,Y=Q(r)+\delta$. These satisfy the exact surface equation. Since $Y+Z=gr+\delta$, and $\delta\in H(Z)^{h_w}$, one has $H(Z,Y)^{h_w}=H(r)^{h_w}$. The map $r\mapsto r+1$ fixes $P(r)$ and preserves the valuation, because every distance $w(r-h)$ to an algebraic constant is strictly negative. The coarse residue and value groups of both fields are already those of H. The local projection retaining Z therefore has immediate degree two.

The same holds when retaining Y. In $H(Y)^{h_w}$ one recovers $U=U(r)$ as the unique root near $B(Y)$ of $U+s^M R_x(U)=B(Y)$, more precisely with $s^4U$ reducing to $s^4 B(Y)$ modulo the coarse maximal ideal. To check simple-root lifting put $T=s^4 U$. Then
$$
 T+\frac{s^{M+16}}{T(T-s^4)(T-s^4x)}=s^4 B(Y).
$$
The residue of $s^4B(Y)$ is nonzero, the denominator is a unit there, and the derivative of the reduced left side is one. Recovering the small $\delta$ gives $Q(r)=Y-\delta$, so $H(Y)^{h_w}=H(Q(r))^{h_w}$. The nontrivial conjugation $r\mapsto r+t$ fixes Q and is again an isometry at r. This gives immediate local degree two for the other projection too.

For any finite list of mixed tests on the witness, replace r by $r_N$ and choose the unique positive correction $\delta_N$ with $B(\delta_N)=s^M R_x(U(r_N))$ in H. This produces exact points of the *same* fiber over $(x,j)$. To see that the tests survive, the eventual leading-term agreement embeds $H(r)$ over H into a nonprincipal ultrapower of H with its coarse valuation. Extend to its coarse henselization there. The extension is immediate, so every normalized coarse residue still maps diagonally to Hw in the residue ultrapower. Consequently fine valuation predicates are preserved as well, and Hensel uniqueness identifies the image of $\delta$ with the class of the chosen $\delta_N$. The same reasoning for any nonprincipal ultrafilter gives eventual agreement on each fixed finite list. Now adjoin the specialized tuple and $(x,j)$ to K. This finite-type field inside H has total and coarse residue transcendence degree one over K, so [full coarse rank transfer](LATER_PROOF_STRESS_TEST.md) releases the remaining base point. Thus the surface has an explicit transfer mechanism at this branch, even when the mixed tests distinguish the two displayed coordinates.

## All branches at separated simple poles

The pole neighborhoods in this example also admit a transfer argument. In fact it works with any number of poles and in every characteristic p. Keep the hypotheses on a fine immediate henselian upper field E over the target lower K, and let $H\subset E$ be a fine henselian intermediate field algebraic over a finitely generated field of transcendence degree at most one over K. Work with the two additive maps of the [shared example](HOSTILE_WILD_SURFACE.md):
$$
 P(r)=r^p-r,\quad Q(r)=r^p-t^{p-1}r,\quad g=1-t^{p-1},\quad
 A(Z)=Z^p-(t^p-t)^{p-1}Z,\quad B(Y)=Y^p-g^{p-1}Y .
$$
Let $R(T)=N(T)/D(T)$ have coarse-integral coefficients in H, with $D=\prod(T-a_i)$ monic, the $a_i$ integral, and every difference of distinct poles a coarse unit. Require $N(a_i)$ to be a coarse unit and $\deg N<\deg D$. Take $h\in H$ of strictly positive coarse value. Consider any upper witness on the affine surface fiber with
$$
 U=A(Z),\qquad B(Y)=U+hR(U),\qquad D(U)\ne0 .
$$
**For every such witness there is one scalar b in E with $H(Z,Y)\subset H(b)^{h_v}$.** This statement needs no bound on the pole count or the depth of approach to an isolated pole. In the genus-one-base family the hypotheses hold at every base point where x and $x-1$ are coarse units, in particular whenever its coarse residue is transcendental. The proof does not assume the special Hahn path.

Use the following observation. If $L=H(b)^{h_v}$ in E, then L is also henselian for w, and Lw is henselian for the induced discrete valuation. Both Lw and Ew embed compatibly in $\mathbb F_p((t))$. Every element of Ew separably algebraic over Lw lies in Lw: approximate a simple polynomial root in the completion by elements of the dense subfield Lw and use Hensel uniqueness. Thus a monic integral equation over L whose particular upper root has simple reduction places that root in L, even if at first its residue is only known in Ew.

- If $w(U)<0$, then $w(R(U))>0$ by properness of the rational function at infinity and the integral coefficients. Solve $B(\delta)=hR(U)$ at the zero residue by coarse Hensel inside $H(U)^{h_w}$. Put $r=(Y-\delta-Z)/g$. The identity $B(Z+gr)-A(Z)=g^p(P(r)-Z)$ gives $P(r)=Z$ and $Q(r)=Y-\delta$. Then $U=A(P(r))$ and the unique small correction belongs to $H(r)^{h_w}$. Take $b=r$.
- If $w(U)\ge0$ and $w(hR(U))\ge0$ (including a zero numerator), then $B(Y)$ and Y are coarse integral. Retain $b=Z$. The monic equation for Y has derivative the coarse unit $-g^{p-1}$, so the observation gives $Y\in H(Z)^{h_v}$.
- In the remaining case $w(U)\ge0$ and $w(hR(U))<0$. There is exactly one pole a with $w(U-a)>0$ because the poles are separated. Write $D_a(T)=D(T)/(T-a)$; $D_a(U)$ and $N(U)$ are coarse units. Put $B_*=B(Y)$, so $w(B_*)<0$. Retain $b=Y$ and set $e=h/B_*$ of positive coarse value. The upper $V=(U-a)/e$ is a unit and satisfies
$$
 (1-(a+eV)/B_*)V D_a(a+eV)=N(a+eV).
$$
Modulo the coarse maximal ideal this is the linear equation $\bar V\,\overline{D_a(a)}=\overline{N(a)}$ with nonzero slope. Its root is in the lower residue field, and Hensel recovers U in $H(Y)^{h_w}$. The final equation $A(Z)=U$ is monic integral with coarse-unit derivative. The observation recovers the actual Z in $H(Y)^{h_v}$.

For the finite-test conclusion apply the one-scalar specialization lemma over H to the resulting $H(b)^{h_v}$. This puts the finite diagram in a finite fine-immediate extension of H. If H retains a visible independent residue, adjoin that visible lift and use [full coarse rank transfer](LATER_PROOF_STRESS_TEST.md) to descend to K, without the curve certificate. Otherwise the specialized witness has transcendence degree at most one over K. The [curve branch of the hierarchy](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) handles it under the lower curve scheme. Assertions here concern the affine locus and diagrams witnessed in its coordinates or their henselization. Algebraic upper points over K descend by defectlessness as usual.

## How far the collision argument goes

For the specific three-pole genus-one family there is a further escape even if x reduces to 0 or 1. On the affine locus the defining equation gives exactly
$$
 x=U-\frac{s^M}{U(U-1)(B(Y)-U)} .
$$
Thus x already lies in $K(Z,Y)$. When x is coarse integral, $j^2+j=x^3$ has simple reduction at the actual root, so the earlier observation puts j in $K(Z,Y)^{h_v}$. All finite mixed tests on this surface at such a point then descend under the [pure two-generator theorem](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md). This moves the base point too. A collision in these coordinates is insufficient by itself to defeat joint transfer.

A more selective test replaces $D(T)$ by $T(T-1)(T-x)(T-x-s^\nu x^2)$ with $\nu>0$ in the same monomial base and numerator 1. The two moving poles now collide under w even if $\bar x$ is transcendental; the displayed linear formula for recovering x no longer applies. Let $\rho=w(U-x)>0$ and $a=w(s^\nu x^2)$, and suppose $w(hR(U))<0$. At $\rho>a$ the nearest pole x is isolated at the witness scale: all other pole factors divided by their values at x have reduction 1 for displacements of that scale. The same simple-root normalization as before works, taking $e=h/(B(Y)D_x(x))$ and reducing the other factors by their values at x. The statement holds symmetrically on approaching the other pole more closely than a. If both distances equal a, scale $U-x$ by $s^\nu x^2$; the two moving factors reduce to a unit times $V(V-1)$. The other factors are coarse units with fixed residues at x. The derivative of $V(V-1)$ is a unit in characteristic two. Coarse Hensel, using the separable-residue observation, again recovers U from Y over H.

In the remaining annulus $0<\rho<a$ the two distances both equal $\rho$. Choose $e\in H$ of coarse value $\rho$, put $U=x+eV$, and divide the cleared equation by $B(Y)e^2$. Here $w(h)=w(B(Y))+2\rho$ and $B(Y)$ has negative value. The residue equation is
$$
 \bar x(\bar x-1)\bar V^2=\overline{h/(B(Y)e^2)} .
$$
If the right side divided by $\bar x(\bar x-1)$ is not a square in the projected residue field $H(Y)w$, then this is an irreducible quadratic factor of multiplicity one. Its extension uses up degree two on the residue, so the [defectless specialization argument](FINITE_TEST_WILD_TRANSFER.md) applies in the one-missing-direction regime. Explicitly, in the cleared V-polynomial the other branches reduce to infinity; translating by a residue value away from its two-degree factor and inverting the variable yields a degree-preserving unit leading term, so Hensel factorization isolates the degree-two factor. Adjoining Z over U has separable reduction. If the residue is a square the fixed-projection test stops. For $h=s^M$ set $T=eY/s^{M/2}$ in the monomial setup. Reduction gives $\bar x(\bar x-1)(\bar V\bar T)^2=1$, forcing $\bar x$ to be a square in Ew. Its square root lies in $H(Y)w$ precisely when the projected factor is repeated.

**Releasing x resolves even the repeated case.** This time keep V and a normalized Y, using scales from **K**. Indeed $wE=wK$ by fine immediacy. Choose e of value $\rho$ in K and $b\in K$ with $w(b)=w(Y)<0$. Put $T=Y/b$ and $c=h/(b^2e^2)$, a coarse unit in K when $h=s^M$ (the same proof works for arbitrary constant $h\in K^\times$ of the required value). Substituting $U=X+eV$ into the exact equation gives a polynomial in X over $K(V,T)$,
$$
 (X+eV)(X+eV-1)V\bigl(V-(s^\nu/e)X^2\bigr)
 \bigl(T^2+g b^{-1}T-b^{-2}(X+eV)\bigr)-c=0 .
$$
Its reduction is $X(X-1)\bar V^2\bar T^2-\bar c$. Its derivative in X is the unit $\bar V^2\bar T^2$. The actual $\bar x$ belongs to the coarse residue of $K(V,T)^{h_v}$ by the separable-residue observation. Hensel there lifts it to the actual x. Now recover U, then Z and j by their monic equations with simple reduction. Thus the **entire original tuple lies in $K(V,T)^{h_v}$**, including at a repeated square in the frozen projection. Every finite mixed diagram descends by the bivariate curve/pure two-generator theorem under its lower scheme. This change moves the base point on the genus-one curve while preserving the requested tests over K.

For a realized repeated-square example take $h=s^M$, choose rational $\rho$ with $M/2<\rho<\nu$, put $e=s^\rho$ and $\ell=\rho-M/2$. Choose a diagonal $\lambda$ of t-order greater than one transcendental over Kw and set $y_0=1/(\lambda(\lambda-1)),\ Y=s^{-\ell}y_0$. Choose a bounded-cut r for the countable $K(\lambda)^h$ as above, and put $V=1+s^k r$ for integral $k>1$. The normalized equation just displayed, with $b=s^{-\ell}$, has the simple residue root $\lambda^2$ for X. Coarse Hensel supplies x in $K(\lambda,r)^{h_v}$ with that residue, and U follows. The simple residue equations for Z and j have roots in $\mathbb F_2((t))$: the t-positive value of $\lambda^2$ is sufficiently high for $A(Z)=\lambda^2$ by t-adic Hensel at zero, and $\wp(j)=\lambda^6$ lifts from zero. Thus choose Z and j in the same fine henselization. The projected residue field $H(Y)w$ contains $y_0$ and $\bar x=\lambda^2$, hence $\lambda=\bar x+1/y_0$. Its square factor really is repeated. Conversely $\lambda$ is algebraic over $K(Y)$ and $r=((U-x)/e-1)/s^k$ is in the witnessed field. The whole witness has transcendence degree two over K and coarse residue transcendence degree one by the bounded-cut construction. This example uses a moving lift of the prescribed $\bar x$.

This closes the previously unresolved annulus for the displayed four-pole deformation over a visible base (hence distinct from 0 and 1 on reduction). Other neighborhoods over such a base are either ordinary separated poles, infinity, or the two distances handled before the annulus. The following calculation examines how that method behaves if the outer poles also collide.

## Two double clusters: retain a product and inspect the next term

Replace the fixed pole factors $U(U-1)$ by $U(U-s^\nu)$ in the denominator, retaining the moving pair $x,x+s^\nu x^2$ and the previous pre-separation annulus at the moving pair. Keep $h=s^M$ and work in characteristic two. Write $a=s^\nu$, $k=1/b$ and $\ell=a/e$; both $k,\ell$ have positive coarse value. The first reduction is now $\bar X^2\bar V^2\bar T^2=\bar c$, with all three derivatives zero. Put $Q=UVT$, a unit, so that $U=Q/(VT)$ and $x=U-eV$. The exact equation becomes
$$
 Q^2(1-a/U)(1-\ell x^2/V)(1+gk/T-k^2 U/T^2)=c.
$$
Let $\sigma$ be either $\ell$ or $k$, of the smaller coarse value. The equation shows $(c/Q^2-1)/\sigma$ is integral. After subtracting 1 from the product and dividing by $\sigma$, terms containing $a$, $k^2$ or products of corrections vanish on reduction. The remaining rational function in unit variables V,T on the left reduces in characteristic two to
$$
 \overline{\ell/\sigma}\frac{\bar Q^2}{\bar V^3\bar T^2}
       +\overline{k/\sigma}\frac{g}{\bar T}.
$$
Here g in this residue expression denotes its coarse residue. If $w(\ell)\le w(k)$, retain Q,T and solve for V: the first term has nonzero derivative in V even at equality of the two scales. If $w(k)<w(\ell)$, retain Q,V and solve for T using the second term. The normalized equation over the retained field has integral coefficients after clearing unit denominators (use $1/U=VT/Q$); the residual right side only uses Q and K-constants. The actual residue root is separable and lifts uniquely by the earlier observation. This gives U, x, Y and then j and Z in a two-generator fine henselization. Thus even the all-zero **first** Jacobian at two double clusters need not obstruct guarded transfer.

There is a more discriminating balanced case. Change the moving-pole separation to $a g x$ and keep the outer separation a. At the balanced scale $w(\ell)=w(k)$ the corresponding residual correction, with $\sigma=k$, is
$$
 \frac{g}{\bar T}\left(1+\overline{\ell/k}\,\frac{\bar Q}{\bar V^2}\right).
$$
If the parenthesis vanishes, both new derivatives in V,T vanish even after the product change. For monomial choices $e=s^\rho,\ b=s^{M/2-\rho}$ at $2\rho=\nu+M/2$, one has $\ell/k=c=1$. Then $\bar Q=1$, and the residual cancellation occurs at $\bar V=1$. The first two reductions then both have zero derivatives in the attempted variables. One more split by the actual depth of $V-1$ handles even this case.

Use the indicated monomial scales so $k=\ell=a/e,\ c=1,\ w(e)>w(k)>0$. Write $D_1=V-1,\ Q=UVT$ and
$$
 A_*=(1-a/U)(1-gk(U-eV)/V).
$$
The exact equation, after substituting $T=Q/(UV)$, is
$$
 (Q-1)^2+gkUV(Q-1)
   = 1/A_* -1+gkUV+k^2 U^3V^2
   = gkU D_1^2/V+k^2 C_2(U,V).
$$
The last identity defines a rational function $C_2$ integral on the unit chart with denominators that are units. To see the coefficient divisibility, work modulo $k^2$: $a=ek$ is divisible by $k^2$, so $1/A_*\equiv1+gkU/V$. Then $V+1/V=(V-1)^2/V$ in characteristic two. This computation takes place in the integral polynomial ring localized at $U,V,A_*$, before any specialization of U,V to the witness.

If $2w(D_1)\ge w(k)$, including $D_1=0$, the right side has value at least $2w(k)$. Necessarily $w(Q-1)\ge w(k)$ by the left side. Retain U,V and divide by $k^2$. The equation for $(Q-1)/k$ has coarse-unit derivative $gUV$, so the simple-residue observation recovers Q. If $2w(D_1)<w(k)$, the right side has value $w(k)+2w(D_1)$, and hence $2w(Q-1)=w(k)+2w(D_1)$. Retain Q,V and divide the equation by $kD_1^2$. The coefficient multiplying U on the left after division has positive value since $w(Q-1)>2w(D_1)$. The error term on the right has positive-value coefficient $k/D_1^2$. The residual equation for U is linear with slope $g/\bar V$, a unit. Thus U is recovered by Hensel. In either branch the other coordinates follow as before. For the linear separation away from the balanced scale, the first normalized correction is either a unit times $1/T$ or a unit times $Q/(V^2 T)$, with nonzero derivative in T after retaining Q,V.

This calculation closes the balanced moving-pair annulus above even when the residual equations require more than one change of variables. It does not bound the number of changes for a general two-parameter wild equation. A general theorem would need either a quantity that decreases through repeated residual cancellations with the requested finite tests, or another transfer argument when no such change is available. No such invariant is established here.

[Finite identity checks](scripts/varying_wild_fiber_checks.py)
