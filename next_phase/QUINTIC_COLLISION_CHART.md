# Two charts near the small positive coefficient of the quintic

Every point on the collision side with 0<u<B/40 transfers its prescribed finite tests under the lower two-scalar hypothesis. The uniform calculation below covers both orderings of the two scales. There are also independent proofs on the [upper collision interval](QUINTIC_COLLISION_ENDPOINT.md) and the [shallow interval](QUINTIC_SHALLOW_COLLISION_LATE.md).

Use the characteristic-two monomial setting and the lower curve hypothesis of the [positive-shell calculation](TWO_HIDDEN_POSITIVE_SHELLS.md). Write B=−w(b)>0, u=w(U), and suppose 0<u<B/40. That calculation recovers the original point by two scalars except possibly at

    z=1+U⁴+U⁶+U⁷(1+R),       w(R)>0,
    D=R²+U(1+R),              M=1+U²+U³(1+R).

Here w(1+U⁸z+z²)=14u+w(D). With a recoverable Artin–Schreier shift of y, the exact equation is

    wp(Y)=bU³⁴D³+√b U¹⁴ M D+c.

The following computations concern the side w(D)≤2u of the collision, including equality. An integral right side always permits recovery of the AS coordinate over the other two scalars. Whenever a normalized equation has simple reduction, its actual root belongs to their fine henselization by the separable-residue observation. These are the two-scalar charts needed for finite tests.

## Reduction over R

Expand the equation in U,R and remove all monomials whose U and R exponents are both even by exact AS shifts. Writing the new left side as wp(W), the right side minus c is

    b   [U³⁵(R⁴+R⁵)+U³⁷(1+R+R²+R³)]
    +√b [U¹⁵(1+R)+U¹⁷(1+R+R²)+U¹⁸R]
    +b^(1/4)[U⁷R+U⁸R+U⁹].

Set ρ=w(R), allowing infinity for R=0. The only candidate least terms are bU³⁵R⁴, bU³⁷ and √b U¹⁵. Indeed u,ρ are positive, and the third bracket lies strictly above √b U¹⁵ since 8u<B/4. All three candidates have odd exponent in U. Hold R,W, scale U by its monomial, and divide the equation by the least monomial scale. Unless the minimal terms cancel in residue, the derivative in normalized U is their nonzero residual sum divided by the unit normalized U. Thus this chart succeeds even in the presence of a value tie whose residues do not cancel.

If 2ρ<u, only the first and third candidates can tie. Failure requires 20u+4ρ=B/2 and R/(b^(−1/8)U^(−5)) of coarse residue one. In particular B/44<u<B/40. If 2ρ>u, failure requires u=B/44 and the residue of U/s^u to satisfy its 22nd power equals one, hence to equal one in the Laurent field over the two-element field. At 2ρ=u and u<B/44, failure requires R²/U of coarse residue one. At 2ρ=u and u>B/44 the third term is strictly lowest. The remaining triple tie has u=B/44.

## Reduction over R with D as variable

Suppose 2ρ≥u. Then δ=w(D)≥u, and on this collision side δ≤2u. Keep R,Y and put D=s^δ V with V a unit. In the initial equation replace U by (s^δ V+R²)/(1+R). Dividing this expression by s^u gives an integral polynomial in V with unit denominator and nonzero value at the actual residue. Also M reduces identically to one. Normalize the displayed cubic by its smaller term scale. The V-derivatives of the even powers U³⁴ and U¹⁴ vanish. For a unique minimum the odd exponent in V gives a simple residual root. At equality the derivative can vanish only when

    b^(1/4) U¹⁰ D has coarse residue one,       δ=B/4−10u.

On this side u≤δ≤2u, so this requires B/48≤u≤B/44. In particular every branch of the collision with 0<u<B/48 is now covered. At u=B/48 a surviving branch needs δ=2u, and at u=B/44 it needs δ=u. In the interior B/48<u<B/44 a surviving branch has 2ρ=u, δ>u, and matching leading residues of R² and U. These are necessary conditions for failure of the two stated charts.

There is a further exact simplification available at a tie. From U(1+R)=D+R² one obtains M=1+U²(1+R)²+U²D. Removing the square term √b U¹⁶D² gives

    wp(Y')=D N²+c,
    N=√b U¹⁷D+b^(1/4)U⁷(1+D+R²)+b^(1/8)U⁴.

Thus N=0 or w(DN²)≥0 also terminates, by the simple AS equation over U,R. The displayed necessary ties alone do not imply failure of joint specialization.

## Uniform normalization of the surviving ties

**All the remaining collision branches with 0<u<B/40 transfer.** This extends the [endpoint calculation](QUINTIC_COLLISION_ENDPOINT.md) to both sides of δ=u. Together with the [separated calculation](QUINTIC_SEPARATED_POSITIVE_TIE.md) and the [positive shells](TWO_HIDDEN_POSITIVE_SHELLS.md) it covers every affine point in this open range.

In all surviving cases Q=b^(1/4)U¹⁰D has residue one, including the case 2ρ<u by its first residue condition. Thus δ=B/4−10u. Introduce monomials and coordinates

    a=s^(u/2),    ε=s^(δ−u),    γ=a√ε,    r=w(a),    g=w(γ).
    U=a²X,    R=aV+γX⁻⁵,    Q=1+q,    J=X(1+R).

Here X is a unit, 0<g≤2r, w(q)>0 (or q=0), and ε can have negative value. The coefficient relation and the equation become

    X(1+aV)+γX⁻⁴=J=V²+ε q X⁻¹⁰,
    F₀=κX⁴(Q³+M Q),        κ=a⁻¹⁴ε⁻¹,
    M=1+a⁴X²(1+R)²+a⁶ε Q/X⁸,       wp(Y)=F₀+c.

We may assume V integral. For δ≥u this follows since R/a and √ε are both integral (2ρ≥u). For δ<u the old tie has B/44<u<B/40 and ρ=B/8−5u<u/2. Put R'=R+b^(−1/8)U⁻⁵=aV. The residue condition gives w(R')>ρ. If w(R')<u/2, translate R by b^(−1/8)U⁻⁵ in the three-bracket expansion above and remove all square monomials. The unique least remaining monomial is bU³⁵(R')⁴. It recovers normalized U with R' and the new ordinate retained. For an exact verification, the difference between each other monomial's weight and this one's is affine in u/B,w(R')/B. The [checker](scripts/quintic_collision_checks.py) verifies it is nonnegative at all three vertices (1/44,1/88), (1/40,0), (1/40,1/80) and strictly positive at their barycenter. This proves strict positivity on the open triangle in question.

With V integral, εq is integral by the coefficient relation. That equation has unit X-derivative and zero V-derivative in reduction after scaling q to its value. When w(εq)>0 it reduces to X̄=V̄², so V is then a unit. These observations also apply after the following substitutions: when q=a²(J+l), the coefficient εa²=γ² has positive value.

## Two translations at the cubic ties

Throughout, pure lower-field constants c remain on the right. All powers of the monomials below exist in the given Hahn setup. Put h₁=κ^(1/4)a. After changing the ordinate, the new right side minus c is

    F₂=κX⁴q³+[κa⁴X⁶(1+R)²+√κ X²+a⁻⁴X⁻²+√κ a²ε X⁻⁸]q
        +h₁XV+a⁻²X⁻¹.

For the first shift use √κ X²q+√κ a²X³(1+R)+a⁻⁴X⁻²Q. In the remaining pure term use J=V²+εqX⁻¹⁰, and shift by h₁XV+a⁻²X⁻¹. The new bracket has a unique lowest coefficient, the first one, of value −8r−2g. The cubic coefficient has value −12r−2g. At fiber weight w(q)<2r the cubic alone leads and recovers scaled q along with X, retaining V and the ordinate. This works even if εq is a unit, since X⁴ has zero derivative. At w(q)>2r, including q=0, the other candidate terms are the linear term and h₁XV, of pure weight −2r−g/2. Here X̄=V̄². A linear minimum, also at equality with the pure term, recovers q. A unique pure minimum recovers V from the derivative of V̄³ with q retained. The same simultaneous coefficient equation recovers X. These conclusions about a unique pure minimum use its normalized residual polynomial as a function of the unknown coordinates.

At w(q)=2r the derivative is simple unless q/a² has residue X̄. Write q=a²(J+l) at the remaining root, so l is in the maximal ideal. Define

    T₀=1+γX⁻⁵,    C=V/T₀,    k₀=γX⁻⁵/T₀,    P=κa⁶,    β=√κ a².
    J=C²+k₀² l.

The last identity follows by solving J=V²+γ²X⁻¹⁰(J+l). The new right side after shifting the ordinate again is

    F₄=(P X⁴/T₀²)l³+[βX²+√P X²C+a⁻²X⁻²]l
        +a⁻¹V/X+a⁻¹ᐟ²ε¹ᐟ⁴X⁻³.

Indeed the previous leading pair contributes PX⁴(l³+J l²). Use the coefficient relation in βX²J and shift by h₁XV. The remaining pure term at that stage is a⁻²X⁻²J+a⁻²X⁻¹=a⁻¹V/X+a⁻¹√ε X⁻⁶. Substitute the identity for J in the leading pair and shift by √P X²C l+a⁻¹ᐟ²ε¹ᐟ⁴X⁻³. Removing the latter square is important when ε has negative value.

Here w(P)=−6r−2g and w(β)=−4r−g; the other two linear coefficients are strictly higher. The pure term a⁻¹V/X, of value −r, lies strictly below the other pure term of value −r+g/2. Its residual function is 1/V̄. As above a uniquely lowest cubic, a minimal linear term without the cubic, and a uniquely lowest pure term give simple recoveries. The only remaining possibility has l/σ of residue 1/X̄, with σ=a^(3/2)ε^(1/4) of value r+g/2. The higher terms cannot be minimal at this cubic/linear tie.

## Last change of coordinate

Write l=σ(Z+T₀/X), so Z lies in the maximal ideal. Set N=Pσ³ and E₁=√Pσ=aN. The former cubic and first linear term together become

    N X⁴/T₀² [Z³+(T₀/X)Z²].

The next linear term becomes E₁X²C(Z+T₀/X), with pure part exactly E₁XV. The identity XT₀=J+aXV gives

    XT₀−C²=aXV+k₀²l.

The right side has value at least r because w(k₀)=g>0 and w(l)=r+g/2. This is a uniform integral identity after division by a on the normalized chart, also as a function of the unit unknowns. Consequently T₀/X differs from (T₀/C)² by value at least r. Shift the ordinate by √N X²Z/C. The leftover quadratic has value at least w(N)+r+2w(Z)>w(E₁), with zero terms omitted. Every other term apart from the following pair also lies strictly above w(E₁)=−2r−g/2: the linear term E₁X²CZ and the square-removal shift, the term a⁻²X⁻²σ(Z+T₀/X), and the two old pure terms. For example the shift has value at least w(N)/2> w(E₁).

The two possible leading terms are now N X⁴Z³/T₀² and E₁XV. If 3w(Z)≤r the scaled Z-derivative of the cubic recovers Z, including at equality. If 3w(Z)>r (or Z=0), retain Z and the new ordinate and recover V from the derivative of V̄³. In either case the reduced coefficient relation still has X-pivot one, X̄=V̄², and vanishing derivatives in the other unknowns. All denominators in this chart are units. The recovered scalars determine U,R,D and the original z,y by the displayed inverse substitutions and shifts. Thus arbitrary finite fine-valued tests transfer under the lower two-scalar hypothesis, including when the two witness parameters contribute no new coarse residue transcendence.
