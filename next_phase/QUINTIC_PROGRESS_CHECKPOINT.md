# Every branch of the two-hidden quintic transfers

Research proof drafts, 10 December 2026. The decision project assumes full resolution of singularities. The finite-test conclusions here also use its lower curve-transfer input and the specified immediate henselian monomial setting. A finite test may constrain all original coordinates together. The algebraic descent below works over a field and does not require the transfer input.

**Conditional theorem.** Let $K\subset E$ be the project's characteristic-two fine-immediate henselian pair, with defectless lower field, compatible embeddings of the coarse residue fields in $\mathbb F_2((t))$, and the indicated lower monomial representatives and roots. Let $w$ be the coarse valuation, $b$ a lower monomial of negative coarse value, and $c\in K$ coarse integral. For every affine witness in $E$ of

$$
                         y^2+y=b(z+U^{16}z^3+z^5)+c ,
$$

the original tuple is contained in the fine henselization of a field generated over $K$ by at most two scalars of $E$. Under the [lower curve-transfer hypothesis](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) every finite set of jointly satisfied valued-field tests on $U,z,y$ has a solution in $K$ on the same equation. This includes witnesses of transcendence degree two whose coarse residues reveal neither parameter. The choice of the two scalars may depend on the point.

## What changed for the quintic

The previous round produced a point at which freezing the coefficient and lifting the multiple residual root both failed. Its particular construction admitted another parametrization. We now have two proofs covering **every witness on that deep balance**, independently of whether it admits the old parametrization. The first changes the center by a simple quadratic equation. The last comparison is between a cubic in the displaced fiber and a cubic in the normalized coefficient. At least one has a simple derivative at the actual witness. An independent calculation absorbs the quintic into a different fiber coordinate and reaches the same conclusion. [First proof and symbolic check](QUINTIC_SEPARATED_POSITIVE_TIE.md) · [Independent proof](QUINTIC_INTERMEDIATE_TIE.md)

Write $B=-w(b)>0$ and $u=w(U)$ for the equation $y^2+y=b(z+U^{16}z^3+z^5)+c$ in characteristic two.

| Part of the parameter range | Coverage |
|---|---|
| $U=0$ or $u\le0$ | All points, by the fixed curve or the earlier separated-root proof. [Nonpositive values at every exponent](HIDDEN_QUINTIC_ALL_FROBENIUS_POWERS.md) |
| $0<u<B/40$ | All points. The separated-root proof covers $w(1+U^8z+z^2)>16u$. The collision calculation covers the other side, including equality. [Collision proof](QUINTIC_COLLISION_CHART.md) · [Independent checks on the middle](QUINTIC_COLLISION_ENDPOINT.md) and [upper](QUINTIC_SHALLOW_COLLISION_LATE.md) portions |
| $u>7B/256$ | All points. A change of the two parameters followed by a simple-root lift handles the previous upper transition. [Transition proof and equality conditions](QUINTIC_TRANSITION_RECTANGLE.md) |
| $B/40<u<7B/256$ | All points. A square approximation to an auxiliary coefficient resolves the last double root throughout this open interval. [Lower transition proof](QUINTIC_TRANSITION_SMALL_X.md) |
| $u=7B/256$ | The open segment left between the earlier boundary charts transfers after two changes of variables. The exact verification bounds the error terms uniformly, including where leading residues cancel. [Endpoint proof](QUINTIC_TRANSITION_ENDPOINT_RAY.md) |
| $u=B/40$ | The normalized coefficient first splits by its residue. At residue one the only remaining cases are two sloping rays and the segment joining them. All three transfer. [Residue split](QUINTIC_B40_RESIDUE.md) · [Lower ray](QUINTIC_B40_LOWER_RAY.md) · [Upper ray and joining segment](QUINTIC_B40_UPPER_RAYS.md) |

Together the rows cover every coarse value, including both transition endpoints. The [table reconstruction](scripts/quintic_transition_table.py) expands the original quintic to regenerate the monomials used by the transition proofs. The linked proofs give the value comparisons and justify recovery of the actual point by simple-root lifting. The scripts check algebraic identities and finite valuation bounds. The proofs and their standing assumptions have not been formalized in a proof assistant.

There is now a stronger test of the role of approximation. A new point on the old deep balance stays below coarse precision 24 from **every** lower-field translate of an eighth power. It still transfers. In addition to the uniform chart above it has its own proof by specializing an imperfect component along a bounded sequence. [Witness and precision bound](QUINTIC_IMPERFECT_PERTURBATION.md)

## What persists as degree grows

For every prime $p$, fix $q=p^k>1$ and $N=p^m$. In the equation

$$
 Y^p-Y=aH^{q+1}+bW^NH+CW+d
$$

one reversible step divides $N$ by $q^2$ whenever $N\ge q^2$. At smaller $N$ a coordinate enters linearly, with an explicit treatment of the zero coefficient. Thus $q$ and $N$ can grow independently. The calculation also works with an arbitrary additive constant. The hypotheses on roots of the nonconstant coefficients appear in the proof. In the varying family $y^p-y=b(z^{q+1}-z+U^Ng(z))+c$, the same reduction gives actual transfer on a positive-valuation range. The polynomial $g$ can have mixed exponents, and the bound depends on the order of its first term beyond the linear term at $1$. Additional parameters in the integral error give a one-scalar reduction in any dimension. Turning that relative reduction into transfer still requires the lower-arity input. [All-prime descent, polynomial perturbations and dimension count](POWER_PLUS_ONE_SURFACES.md)

For the characteristic-two quintic there is a stronger exact reduction retaining two successive Frobenius powers in its linear coefficient. This gives a positive-value theorem simultaneously for **every** $N=2^m$, even if neither witness direction appears in the coarse residue. [Two-coefficient proof and bound](QUINTIC_TWO_COEFFICIENT_DESCENT.md)

## A coefficient change and the next obstruction

The quintic conclusion transports to some visibly different equations by invertible changes over $K$. For example take

$$
 \wp(y)=a_5 z^5+a_4z^4+(a_3 U^{16}+d_3)z^3+a_2 z^2+a_1 z+c ,
$$

with $a_3 a_5\ne0$. Set $e=a_1+a_4^{1/4}+a_2^{1/2}\ne0$, $\kappa^4=e/a_5$, $\eta^{16}=a_3/(a_5\kappa^2)$, and $\xi^{16}=d_3/a_3$. Suppose these roots belong to $K$, $a_5\kappa^5$ is an allowed negative monomial and $c$ satisfies the same hypothesis. Peeling the fourth- and second-power terms and writing $z=\kappa Z$, $V=\eta(U+\xi)$ yields exactly the proved equation with scale $a_5\kappa^5$. The substitutions recover $U,z,y$ and preserve coupled tests.

Doubling the exponent of $U$ is a different question. In the exponent-32 family set $V=U^2$. The theorem applies to $V,z,y$. For any algebraically independent $U,z$, the element $U$ has purely inseparable degree two over $K(V,z)$. The ordinate $y$ is separable over this field, and its fine henselization after adjoining $y$ is still separable algebraic over $K(V,z)$. It cannot contain $U$. Thus undoing the substitution by a henselian lift cannot transfer arbitrary tests on the original $U$. This is a precise obstruction to that shortcut, including at generic points; it supplies no counterexample to joint transfer by different coordinates.

For exponent 32 the existing proofs cover $w(U)\le0$, $32w(U)\ge4B/7$, and $32w(U)+3w(z+1)\ge B$. A next test is to control the remaining positive values by an invariant that works as the exponent grows. For full decidability one also needs a termination argument when several interacting terms have negative value and several parameters are hidden. The exponent decrease is proved once its algebraic form is reached. There is no proof that an arbitrary variety reaches that form, or that an arbitrary succession of changes of center must stop. [Previous checkpoint and standing hypotheses](TWO_HIDDEN_CHECKPOINT.md)
