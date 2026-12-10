# Descent with coupled conditions on height-one additive surfaces

Proof draft. In characteristic three consider a surface

    Z³−Z = aX³ + bY³ + dX + eY + c.

Let K ⊂ E be a fine immediate pair in the project. Assume the lower field is henselian and defectless, has p-basis t, value group a Z-group with v(t)=1, residue field F_p, and satisfies fine extremality (A2). For the conclusion about additional conditions assume the [two-generator transfer input](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md#a-consequence-for-surfaces-and-the-generator-ordering-gap), provided by the stated lower projective curve certificate. No restriction on the depth or separation of the additional tests is needed. We show that an E-point can be replaced by a K-point satisfying any given finite quantifier-free valued-field conditions over K that held at that point. The high-rank case left by the [direction test](AS_SURFACE_COORDINATE_TESTS.md) is included.

## Reflecting the existence of a translating point

Here is an all-characteristic lemma for unrestricted point existence. Let P(V)=Q(V)+L(V) with Q(V)=Σ Aᵢ Vᵢ^p and L linear over K. Then P(Eⁿ)∩K=P(Kⁿ) under the fine immediate and lower extremality assumptions. If the direction kernel of Q over K contains a vector on which L is nonzero, the assertion follows by varying that coordinate. Otherwise discard the directions killed by both. The remaining leading coefficients are independent over K^p. If L=0, membership is already linear algebra after expanding coefficients in the p-basis of K, which stays independent over E^p.

Choose coordinates so the nonzero leading coefficients have values αᵢ distinct modulo pΓ. To see this, express their span over K^p in the basis 1,t,…,t^(p−1) of K. In any row the component of least value is unique because the t-weights are distinct modulo pΓ. Pick such a pivot and clear that position from all later rows over K^p. Repeat on the remaining rows. The resulting basis elements have leading components in distinct positions. These changes over K^p are pth powers of invertible coordinate changes over K. Write the resulting linear part Σ bᵢVᵢ. Put τ=min_{bᵢ≠0}(p v(bᵢ)−αᵢ)/(p−1) in the divisible hull of Γ.

Given c∈P(Eⁿ), fix an upper solution. The case c=0 is immediate. Work on a lower-field box with a common lower coordinate-value bound below zero, all values of the nonzero upper coordinates, and v(c)−v(bᵢ) for every bᵢ≠0. The common group supplies such a scale. By (A2) applied after scaling the box, v(c−P(A)) has an attained maximum. Suppose the maximum γ is finite. It is at least v(c). For γ>τ take a minimizing index j and add (c−P(A))/bⱼ in coordinate j. Its pth-power term has strictly higher value than γ and the linear term matches the error. This correction stays inside the box.

For γ≤τ write Δ for the upper solution minus A, so P(Δ)=c−P(A). Set m=minᵢ(αᵢ+p v(Δᵢ)). If m<τ, every linear term has value strictly larger than m, since v(bᵢ)+v(Δᵢ)≥(m+(p−1)τ)/p. The minimum among the leading terms is unique, so γ=m. If m≥τ, every individual term has value at least τ. In either case **every term at Δ has value at least γ**. By immediacy choose a K-coordinate for each nonzero Δᵢ with the same leading term (use zero for a zero coordinate). The resulting tuple lies in the box and its image agrees with P(Δ) to strictly greater value than γ. Adding it to A contradicts maximality. Thus a K-point exists. The use of a maximum is over one fixed box; a sequence of strict improvements alone would not justify the conclusion.

For intuition, the normalized full-rank map in any characteristic is P_h=Σ_{j=0}^{p−1}t^j Vⱼ^p−h V₀, h≠0. It is surjective over the lower extremal field if h is not a (p−1)st power. Below the critical error value τ=p v(h)/(p−1) every residue sector is available: given γ=j+pβ<τ use the jth p-power term with value γ and matching leading residue. For j=0 the linear term then has strictly higher value. Above τ use the linear correction as in the proof. At γ=τ with γ in Γ, v(h)=(p−1)β and γ=pβ for some β∈Γ by the Z-group division property. Scale V₀ by an element of value β. The nonzero leading coefficient of h after scaling cannot equal 1 in F_p, since a principal unit is a (p−1)st power by Hensel. The reduced map is u↦u^p−h̄u=(1−h̄)u, hence surjective. The bounded box for this argument is chosen also below the finitely many bounds (v(c)−j)/p so every correction fits. Surjectivity is extra; the main surface result only requires reflection.

## The irreducible cubic extension supplies coordinates

Translate the original surface by the K-point just obtained. Rank ≤2 for Q gives the earlier plane or curve-with-free-coordinate argument. At rank three set M=K[r], r³=t, a purely inseparable field extension of degree three. Taking cube roots of the three independent leading coefficients identifies K³ linearly with M so that the principal form becomes A↦A³. Write the homogeneous equation as A³=ℓ(A), with ℓ≠0. Let ct denote the coefficient of 1 in the basis 1,r,r². The pairing ct(ηA) is nondegenerate (multiply any nonzero η by its inverse), so ℓ(A)=ct(ηA) for a unique η∈M×. With V=ηA and h=η³∈K× the equation becomes

    V³ = h ct(V).

All operations are performed in a three-dimensional K-algebra and give K-rational coordinate formulas. For an upper field F under consideration t is still not a cube and F[r] remains a field. Write D=r∂/∂r on F[r], holding F fixed.

If h=q² with q∈K×, put u=V/q. Then u³=ct(u). The logarithmic derivative Dv/v parametrizes every such u. Indeed for u=z+xr+yr² the matrix of D−multiplication by u, in the indicated basis, is

    [ −z    −ty    −tx   ]
    [ −x    1−z    −ty   ]
    [ −y    −x     −1−z  ].

Its determinant is z−z³−tx³−t²y³=ct(u)−u³. A zero determinant supplies a nonzero v, which is invertible in F[r], with Dv/v=u. Conversely every resulting u satisfies the equation. Two representatives differ by a scalar since ker D=F. Normalize one nonzero coefficient of v to 1. Thus the original three coordinates are rational in at most two scalars over K. In particular this resolves the example wp(Z)+tX³+t²Y³=c, with requirements on X,Y,Z themselves.

## The nonsquare twist also takes two parameters

Suppose h is nonsquare. It remains nonsquare in E since K is relatively algebraically closed there by defectlessness and fine immediacy. For any upper point work first over F'=E(q), q²=h, with involution σ. The purely inseparable cubic stays a field over this separable extension. As above u=V/q=Dv/v. Since σu=−u, the product κ=vσv lies in E×. Replace v by w=v/(v³/κ). The denominator lies in F'×, and its norm to E is κ; hence D w/w=u and wσw=1. If w=1 then V=0. Otherwise write

    w=(z+q)/(z−q),     z=q(w+1)/(w−1)∈E[r].

Multiplying w by (k+q)/(k−q) for k∈E leaves its logarithmic derivative unchanged. The resulting z is (kz+h)/(z+k)=k+(h−k²)/(z+k) when z+k≠0. Write z=z₀+z₁r+z₂r². If z₂≠0 choose k=z₁²/z₂−z₀. Indeed (z+k)^(−1)=(z+k)²/(z+k)³, with denominator in E×, and the coefficient of r² in its numerator is z₁²−(z₀+k)z₂=0. Here z+k is nonzero because z₂≠0. If z₂=0 no change is needed. We have therefore reached z=A+B r with A,B∈E and the same u. Logarithmic differentiation in characteristic three gives the explicit formula

    V = h B r / ((A+B r)²−h).

The denominator cannot vanish: a purely inseparable cubic extension of E cannot contain a separable quadratic root of h. Taking B=0 includes the zero point. Expanding in 1,r,r² recovers all coordinates by rational functions over K in A,B. This two-parameter description works on every upper point and avoids an assumption that arbitrary constraints descend through a quadratic field extension.

## Which assertions descend

After reapplying the K-linear changes and the K-translation, the original upper tuple lies in a field K(A,B). If the parameters are independent, its finite valued-field tests descend by the two-generator result. If they are dependent, the resulting witness has transcendence degree at most one and descends by the lower curve input and the project's two-variable precision argument. This includes arbitrary mixed tests on the original coordinates, with rational expressions restricted to their domains. It establishes the characteristic-three result for additive cubic principal part and linear remainder. A genuine mixed cubic term gives a different surface. The next projection argument handles some such surfaces without a rational formula. The bare image lemma holds in any characteristic, while the two-parameter nonsquare formula uses degree three.

## Projecting from any base point: a shorter route to guarded transfer

Let S⊂P³ be a nonzero projective hypersurface over K of degree at most p. Given **any** K-point P on S, every finite collection of valued-field tests on the affine coordinates of an E-point B of S descends to K under the same fine immediate and lower curve hypotheses. The base point can be at infinity and need not meet the tests. This separates the existence of a single projective point from requirements on the final solution. It also gives a short alternative proof for the additive cubics above once unrestricted additive-image reflection supplies P.

For B≠P, use a projective change over K sending P to [1:0:0:0]. Pick a nonzero one of the last three coordinates at B and normalize it to 1. Write B=[s:d₁:d₂:d₃] in that chart and H=K(d₁,d₂,d₃)ʰ inside E. Only two direction coordinates vary. The defining homogeneous polynomial F(S,d₁,d₂,d₃) in S has degree at most p−1 because its top-degree coefficient is F(P)=0 (for degree <p use its actual degree). If this polynomial is nonzero, H(s)/H is finite immediate of degree ≤p−1, hence trivial by the henselian defect formula. Thus B is defined over the henselization of a field on at most two parameters. For independent parameters apply the two-generator theorem. For dependent ones use transcendence-degree-one descent. Carry the original affine chart and its denominators along as conditions.

If the polynomial vanishes identically at the chosen direction, the entire line is contained in the surface. At least one of its coefficient polynomials on that direction chart is not identically zero since F≠0. Its vanishing gives transcendence degree at most one for the direction field. The position s on the line is a free scalar over H, so the [one-parameter fiber argument](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md#a-surface-fiber-with-a-smooth-or-split-nodal-chart) again transfers all conditions. If H is algebraic over K, then H=K and ordinary one-generator transfer suffices. For a cubic, even a point over a separable quadratic extension of K suffices: its line with its conjugate is K-defined if they are distinct, and either the line is contained in the cubic or the residual intersection of degree one is K-rational. A conjugation-fixed point already lies over K. This classical secant argument reduces the search for a projecting center further. In particular, for degree-three surfaces at p=3, the difficult part of a general theorem on this immediate pair is obtaining **one projective K-point** whenever there is an upper point. For the additive family this observation avoids any need to prove rationality of the twisted surface. The explicit charts above additionally describe each representative.

## A genuinely mixed cubic

Take wp(Z)=t X³+t²Y³+λ X²Y+c in characteristic three with λ≠0. Write v(t)=1. The following two cases cover arbitrary finite additional tests with the hypotheses above.

1. If v(λ)≤1, the projective cubic has a base point at infinity. Set X=1, Z=0 there. For Y=−(t/λ)U the required equation becomes 1−U−(t⁴/λ³)U³=0. Its coefficient t⁴/λ³ has positive value and the derivative is −1; Hensel lifts U=1 in the residue field. Projection now handles every c.
2. Suppose v(λ)≥2 and either c=0 or v(c)+v(λ)≥2. For any tuple let m be the minimum of 3v(Z), 1+3v(X), 2+3v(Y), with a zero tuple handled directly. The finite minimum is unique modulo 3Γ. The mixed term has value at least m+v(λ)−4/3, computed in the divisible hull from the X,Y bounds. Hence its value strictly exceeds m. At an affine solution, if m<0, the linear Z also has value greater than m, forcing m=v(c). If m≥0, all three coordinates are integral. In both cases the stated constant bound implies v(λX²Y)>0. Thus Hensel solves wp(ε)=λX²Y in the upper field and Z−ε yields a solution of the additive equation with the same c. Bare additive-image reflection supplies a K-solution of the additive equation (X,Y,Z may all change). The same minimum estimate, now omitting the mixed term, gives positive value of λX²Y at this K-solution as well. Solve wp(ε)=λX²Y over K and add ε to Z to obtain a base point on the mixed surface. Projection then restores all original tests. It is unnecessary to assert that either Hensel correction separately kept the original tests.

At v(λ)≥2 the homogeneous part at infinity is anisotropic over K and E by that same unique-minimum estimate. Thus in the remaining range c≠0, v(c)+v(λ)≤1, a projective base point must be affine and smallness of the mixed term no longer follows from the bound. The failure of the fixed-coordinate correction here is real. Set λ=t², X=Y=t⁻¹, Z=0 and c=−(t⁻²+2t⁻¹). This is an exact base solution of the mixed equation. Removing the mixed term while retaining X,Y would require a root of wp(ε)=t⁻¹. A negative Artin–Schreier value is three times the value of its argument, so such a root is impossible in the common Z-group. An argument valid throughout this range must allow a change of representatives or another way of obtaining a projecting point. This example supplies no failure of joint transfer.

[Symbolic identity checks](scripts/height_one_cubic_checks.py) · [Previous degree-p test](AS_SURFACE_COORDINATE_TESTS.md)
