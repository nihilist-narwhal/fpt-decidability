# The quintic with two hidden parameters

In characteristic two let K⊂E be a fine henselian immediate pair with the project's defectless lower base, and w its nontrivial canonical coarsening. Take b=B²∈K of negative coarse value and c∈K of nonnegative coarse value. For the iterated power statements assume the required further roots of b belong to K. Consider affine witnesses of

    y²+y = b(z+U^(2^m) z³+z⁵)+c,       m≥1.

Here U can have nonzero coarse value, and the whole witness can have coarse residue transcendence degree zero over Kw. The nonconstant visible-parameter hypothesis of the [critical translation theorem](QUINTIC_CRITICAL_TRANSLATION.md) does not apply in this situation.

## The square coefficient already encodes arbitrary two-scalar tests

At m=1 put W=B(1+z²+zU). The equation is y²+y+c=zW². On the open zW≠0 it has two rational coordinates

    X=y/W,       H=1/W.

The inverse is defined whenever H≠0 and N=X²+XH+cH²≠0. It is

    z=N,       y=X/H,       U=(1/(BH)+1+z²)/z.

Substitution verifies both compositions over K. Thus the function field of the total surface is rational even if the genus-two fibers over U vary. At z=0 one merely has y²+y=c, and at W=0 with z≠0 one has U=z+1/z and the same equation for y. The element y on these exceptional loci is in K since defectlessness forbids a proper algebraic fine immediate extension of K inside E. One scalar suffices for the remaining coordinates.

In particular these assertions are equivalent for the fixed immediate pair:

1. All finite quantifier-free fine-valued conditions over K on any two scalars X,H in E with trdeg(K(X,H)w/Kw)=0 transfer to K.
2. All such conditions on rank-zero affine points of this m=1 surface transfer to K.
3. They transfer on its rank-zero chart with zW≠0, w(z)>0, and w(U)<0.

For 1⇒2 use the rational formulas, guarding every denominator; the exceptional cases follow by one-scalar transfer, also implied by 1. Assertion 2 implies 3 by restriction. For 3⇒1 translate the given input pair by K-constants to make H and N nonzero. This is possible even for dependent tuples: H can first be made nonzero, and the norm polynomial in X has degree two. Scale both translated coordinates by a common λ∈K of sufficiently large positive w-value. This scales N by λ². In the expression for U the term 1/(BλH) then has strictly smaller coarse value than 1 and (λ²N)², and U has strictly negative coarse value. The two input scalars and the resulting surface point generate the same field over K. Their rational inverses carry the original finite tests, including identities and nonvanishing, to guarded tests of that precise chart. These rational substitutions also work without the rank-zero restriction, if the same enlarged scope is used on both sides.

Consequently a proof of unrestricted finite-test transfer even for this one hidden branch would prove the corresponding general bivariate transfer statement. Rationality gives a genuine dimension drop via specialization of one scalar, but the remaining witness may be a curve point invisible to w on both parameters. The project's curve-transfer hypothesis supplies the usual bivariate theorem. Birationality does not remove that hypothesis from this route. [Bivariate hierarchy and one-scalar diagram argument](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md)

There is also a fixed-z explanation in this case. The projective conic y²+yT+cT²=zW² is smooth for z≠0. Over H₀=K(z)ʰᵛ the algebra defined by α²+α=c splits or is unramified for w, since c is coarse integral and the derivative is one. It remains nonsplit after passage to E if its residue is nonsplit over H₀w: a separable algebraic residue root in Ew⊂𝔽₂((t)) would already lie in the dense t-adically henselian H₀w. In the nonsplit case an upper conic point represents z as a norm in E(α) (divide y+αT by W, which cannot vanish). Choose an H₀-scale of the coarse norm witness's value using fine immediacy and absence of a coarse value extension for this unramified algebra. After dividing z by the scale squared, its nonzero residue is a norm over Ew. The residual norm equation is smooth at that point, since the quadratic field extension is separable and the norm is nonzero. Approximate its coordinates t-adically in H₀w and apply Hensel at a nonzero derivative. The resulting residue point lifts by coarse Hensel to a norm witness over H₀. In the split case a projective conic point exists directly at W=0. Thus the conic is H₀-rational and an upper point lies in a one-generator field over H₀. This supplies a first specialization at fixed z but leaves the same bivariate obstruction for all guards over K.

## What an exact Frobenius lift requires

Suppose m≥2 and z=r² is an exact square in the given upper field. Let J=U^(2^(m−1)), F=r+Jr³+r⁵, and choose B²=b. Then

    Y=y+BF,       Y²+Y=B(r+Jr³+r⁵)+c,       z=r²,       y=Y²+c.

The verification uses F²=z+U^(2^m)z³+z⁵ and the original equation. Thus this point lifts to the same family at exponent m−1 with scalar b replaced by B. The inverse formulas recover the original point and its finite tests from the lifted witness. Iterating when z has a 2^(m−1)-th root in E reaches the rational m=1 surface. The additional roots lie in finite purely inseparable extensions of the original point field inside E, so the coarse residue transcendence degree stays zero. This gives a bivariate reduction for these higher twists. Applying it to an arbitrary point would require the appropriate roots in an upper field that remains fine immediate over K; adjoining them to an algebraic closure need not preserve this.

There is a useful extension to a perturbation that can be recovered from the two new parameters. Write $q=2^{m-1}$ and $F(U,z)=z+U^{2^m}z^3+z^5$. Suppose there is $r\in E$ with $z\in K(U,r)^{h_v}$ and $w(b(F(U,z)-F(U,r^q)))\ge0$. The point with the original z then transfers under the lower curve hypothesis. Indeed choose $c_0\in\mathbb F_2[t,t^{-1}]$ matching the nonpositive t-digits of the integral error, and remove the fine-small Artin–Schreier error in $K(U,r)^{h_v}$. The corrected ordinate solves the same equation with $z_0=r^q$ and constant $c+c_0\in K$. The exact Frobenius reductions above yield the rational surface with coefficient $U^2$. Its two-scalar charts recover U, r and the corrected ordinate. Their fine henselization contains the original z by assumption and recovers the fine-small correction. Thus *all* coupled tests on the original tuple descend, even when z is a nonsquare in E. A fixed K-translation $z=r^q+a$ is one case. Mere proximity to the power locus without the recovery of z would not establish this assertion.

For an explicit failure of that requirement, take the [countable Hahn setup](ONE_MISSING_DIRECTION.md#a-separable-projection-with-genuine-coarse-defect), E=𝔽₂((t))((s^ℚ)), w(s)=1, with t and all monomials in countable K. Use b=s⁻² and c=0. The w-closure of K in E is its rank-one completion, immediate over K for w and uncountable by binary series in s. Choose two algebraically independent coarse units h₁,h₂ there over K, scaling by K-elements if necessary. Set U=s h₁, y=t+s h₂. The polynomial in z given by

    z+U^(2^m)z³+z⁵ = s²(y²+y)

has a simple coarse root at residue zero. Its small root in the completion satisfies w(z)=2 and overline(z/s²)=t²+t. This last residue has odd t-adic value, so z is not a square in E. In fact any square root would enlarge the fine value group, because v(z) differs from 2v(s) by the least positive value. No fine immediate upper field over the witness field contains this root. Nevertheless the total point has transcendence degree two and coarse residue transcendence degree zero: it is algebraic over K(U,y) in the completion, which contains the whole point. The same construction works for every m. This particular point is already a simple z-chart; the example refutes automatic lifting to the Frobenius cover, not transfer on the surface.

## A simple branch at every exponent already contains every bivariate guard

There is a stronger obstruction for unrestricted *guarded* transfer, even if the Frobenius cover is not used. It concerns an actual local branch at every exponent, still with w(U)<0<w(z). Fix any allowed c and signed b, and write γ=−w(b)>0 and q=2^m. Choose y₀∈K coarse integral such that a=(y₀²+y₀+c)/b has w(a)=γ. This is possible since Kw contains the infinite field 𝔽₂(t), and the reduced numerator has at most two roots. Choose U₀∈K with −2γ<q w(U₀)<0, using divisibility of wK. At z=aZ the equation for z at U₀,y₀ is

    Z + U₀^q a² Z³ + a⁴ Z⁵ = 1.

The two higher coefficients are coarse-small. Hensel at Z̄=1 gives a base point z₀ of coarse value γ. Around this K-point take two coarse balls in the U and z coordinates small enough that w(U)=w(U₀), w(z)=γ, and

    w(b[(z+U^q z³+z⁵)−(z₀+U₀^q z₀³+z₀⁵)])>0.

One can use strict value inequalities relative to fixed K-scales for these balls. For every upper pair U,z in them, Hensel supplies an actual y in the fine henselization of K(U,z), uniquely characterized by w(y−y₀)>0. The derivation uses the coarse valuation only to construct this branch; the finite diagrams can use the original fine valuation.

For the fixed extension E/K, arbitrary bivariate rank-zero finite-test transfer is equivalent to transfer of all fine-valued diagrams of rank-zero points **on this one branch**, with K-solutions permitted anywhere satisfying the supplied tests. For the hard direction take any two upper scalars X,H of coarse residue transcendence degree zero. Contract them into the two chosen balls by

    U=U₀+λ X,       z=z₀+λ H

for some nonzero λ∈K of sufficiently large coarse value. This is possible by immediacy, even for nonstandard test values. The affine change preserves the generated field, and adjoining the henselian y adds no residue transcendence. Substitute the inverse affine expressions into every original test. A K-solution satisfying these finitely many tests yields the original bivariate solution directly. No demand for the assigned numerical U or z to remain fixed arises. In the other direction, for any given contracted or uncontracted upper branch point, bivariate transfer realizes every finite diagram of its two affine coordinates over K. By compactness their field embeds over K in a henselian elementary extension of K, and this embedding extends to its fine henselization, containing the actual y. Therefore arbitrary finite diagrams of this full point transfer under the bivariate assumption.

The argument works in any dimension d on a K-chart which permits all tuples in a product of d valuation balls to lift into the henselization of their generated field, with a rational projection back to those d parameters. Smooth K-points with a local étale coordinate presentation supply such charts by the multivariable Hensel lemma. Affine contraction preserves the ordinary and coarse residue transcendence degrees of the input field; the henselian lift changes neither. Thus proving all mixed tests even on one such branch would solve arbitrary d-variable finite-test transfer of the corresponding rank. This applies to open neighborhoods of points. A theorem asking only for the existence of an unguarded K-point has a different conclusion.

## Recovering the entire lower curve obligation

Over a fixed structural K with nontrivial w, now quantify the rank-zero branch assertion over **every henselian fine immediate upper field**. Then it implies point transfer for all smooth projective geometrically integral K-curves in those upper fields. For a given point let F be the field over K generated by its coordinates in an affine projective chart. Its transcendence degree is at most one. An algebraic point is already rational over K by defectlessness. At transcendence degree one, if Fw has positive transcendence degree over Kw, this is full coarse rank and the established theorem applies. Otherwise Fw/Kw has transcendence degree zero. The p-basis element t remains p-independent by its least positive fine value, so F/K is separably generated. Write F=K(T,Y) with a separating parameter T and a primitive element of its finite separable extension, allowing a dummy Y in the rational case. The affine coordinates of the original point are rational expressions in T,Y. Nonzero denominators and the curve equations give a finite fine-valued diagram of this rank-zero pair. Bivariate transfer on the preceding single branch therefore gives a K-point.

Conversely the lower projective curve theorem for every henselian immediate upper over K gives unrestricted bivariate congruence transfer by the [projective hierarchy](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md#what-this-closes-in-the-immediate-case). It also gives arbitrary finite bivariate diagrams. For two algebraically independent scalars, there are no nontrivial exact polynomial identities and one can prescribe values of nonzero polynomials by matching their leading terms to K-constants with congruences. At transcendence degree at most one, the guarded diagram can first be expressed with algebraic integrality roots in the fine henselian upper. Its resulting witness field still has transcendence degree at most one. The separating-hypersurface presentation and bounded-error Hensel correction in the same hierarchy specialize its ring conditions by bivariate congruences. Rescaling the coordinates makes the tested expressions integral. This proves the reverse implication for the restricted branch as well.

Thus universal guarded transfer on this single rank-zero simple branch at any one exponent is equivalent to the entire lower smooth projective curve transfer statement, under the structural hypotheses. The equivalence uses quantification over all immediate uppers over the fixed base when passing from curves to congruences, since the algebraic ball replacement can change the upper field. It neither supplies effective curve certificates nor identifies a failure of the lower theorem.

The same count has a higher-dimensional form. Fix n≥2 and all henselian immediate uppers of K. It suffices to transfer arbitrary n-scalar diagrams of coarse residue transcendence degree **at most n−2** to get *all* n-variable congruence transfer. For a projective point field F of ordinary transcendence degree d≤n−1, either it has full coarse rank or its coarse residue transcendence degree is at most d−1≤n−2. In the latter case a separating basis and one primitive element generate F with at most d+1≤n scalars. Specialize their finite diagram of the projective point as above. The hierarchy then supplies n-variable congruences. Conversely n-variable congruences give arbitrary n-scalar diagrams: at transcendence degree n protect the nonzero polynomial values directly, and at smaller transcendence degree the guarded hypersurface presentation has at most n coordinates. For any d-dimensional version of the smooth chart above with d=n, these restricted test tuples can all be contracted into the chart. For n>2 this criterion still includes positive residue ranks and thus does not assert that rank zero alone suffices.
