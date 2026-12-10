# Two hidden directions and a descent at unbounded degree

Research proof drafts, 10 December 2026. The decision project assumes full resolution of singularities. The finite-test conclusions here also use its lower curve-transfer input and the specified immediate henselian monomial setting. A finite test may constrain all original coordinates together. The algebraic descent below works over a field and does not require the transfer input.

## What changed for the quintic

The previous round produced a point at which freezing the coefficient and lifting the multiple residual root both failed. Its particular construction admitted another parametrization. We now have two proofs covering **every witness on that deep balance**, independently of whether it admits the old parametrization. The first changes the center by a simple quadratic equation. The last comparison is between a cubic in the displaced fiber and a cubic in the normalized coefficient. At least one has a simple derivative at the actual witness. An independent calculation absorbs the quintic into a different fiber coordinate and reaches the same conclusion. [First proof and symbolic check](QUINTIC_SEPARATED_POSITIVE_TIE.md) · [Independent proof](QUINTIC_INTERMEDIATE_TIE.md)

Write $B=-w(b)>0$ and $u=w(U)$ for the equation $y^2+y=b(z+U^{16}z^3+z^5)+c$ in characteristic two.

| Part of the parameter range | Coverage |
|---|---|
| $U=0$ or $u\le0$ | All points, by the fixed curve or the earlier separated-root proof. [Nonpositive values at every exponent](HIDDEN_QUINTIC_ALL_FROBENIUS_POWERS.md) |
| $0<u<B/40$ | All points. The separated-root proof covers $w(1+U^8z+z^2)>16u$. The collision calculation covers the other side, including equality. [Collision proof](QUINTIC_COLLISION_CHART.md) · [Independent checks on the middle](QUINTIC_COLLISION_ENDPOINT.md) and [upper](QUINTIC_SHALLOW_COLLISION_LATE.md) portions |
| $u>7B/256$ | All points. A change of the two parameters followed by a simple-root lift handles the previous upper transition. [Transition proof and equality conditions](QUINTIC_TRANSITION_RECTANGLE.md) |
| $B/40<u<7B/256$ | All points. A square approximation to an auxiliary coefficient resolves the last double root throughout this open interval. [Lower transition proof](QUINTIC_TRANSITION_SMALL_X.md) |
| $u=B/40$ or $u=7B/256$ | Only these two slopes still need a complete proof. At the second slope the remaining candidates lie on an explicitly bounded segment. [Exact remaining faces](QUINTIC_TRANSITION_RECTANGLE.md) |

There is now a stronger test of the role of approximation. A new point on the old deep balance stays below coarse precision 24 from **every** lower-field translate of an eighth power. It still transfers. In addition to the uniform chart above it has its own proof by specializing an imperfect component along a bounded sequence. [Witness and precision bound](QUINTIC_IMPERFECT_PERTURBATION.md)

## What persists as degree grows

For every prime $p$, fix $q=p^k>1$ and $N=p^m$. In the equation

$$
 Y^p-Y=aH^{q+1}+bW^NH+CW+d
$$

one reversible step divides $N$ by $q^2$ whenever $N\ge q^2$. At smaller $N$ a coordinate enters linearly, with an explicit treatment of the zero coefficient. Thus $q$ and $N$ can grow independently. The calculation also works with an arbitrary additive constant. The hypotheses on roots of the nonconstant coefficients appear in the proof. In the varying family $y^p-y=b(z^{q+1}-z+U^Ng(z))+c$, the same reduction gives actual transfer on a positive-valuation range. The polynomial $g$ can have mixed exponents, and the bound depends on the order of its first term beyond the linear term at $1$. Additional parameters in the integral error give a one-scalar reduction in any dimension. Turning that relative reduction into transfer still requires the lower-arity input. [All-prime descent, polynomial perturbations and dimension count](POWER_PLUS_ONE_SURFACES.md)

For the characteristic-two quintic there is a stronger exact reduction retaining two successive Frobenius powers in its linear coefficient. This gives a positive-value theorem simultaneously for **every** $N=2^m$, even if neither witness direction appears in the coarse residue. [Two-coefficient proof and bound](QUINTIC_TWO_COEFFICIENT_DESCENT.md)

The two questions now differ. For this single quintic the target is the transition in the table. For the decision problem it is a termination argument that still applies when several interacting terms have negative value and several parameters are hidden. The exponent decrease is proved once the displayed algebraic form is reached. There is no proof that an arbitrary variety reaches that form, or that an arbitrary succession of changes of center must stop. [Previous checkpoint and standing hypotheses](TWO_HIDDEN_CHECKPOINT.md)
