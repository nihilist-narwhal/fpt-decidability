# When a higher term removes every point from a prescribed ball

Two tests distinguish existence of a guarded witness from transfer of an existing witness. In the first, two characteristic-three polynomials have the same first contact order, the same next exponent and the same balance. A higher term changes whether *any* point lies in the selected ball. The second test lies inside the proposed characteristic-two packet family and gives a sharp strict inequality for discarding one perturbation.

Use the Hahn field E=𝔽ₚ((t))((s^ℚ)), with outer valuation w(s)=1 and fine valuation v obtained by composing w with the t-adic valuation. Take the elementary lower field K containing t and the rational powers of s as in the [Hahn construction](HOSTILE_WILD_SURFACE.md#the-curve-and-its-witness). Write k₀=𝔽ₚ((t)) and wp(Y)=Yᵖ−Y. Membership in the fine valuation ring is an allowed guard; all guards below are finite and use constants in K.

## Frozen test in characteristic three

The family and the following ball were chosen before the proposed rule was shared. Take C in 𝔽₃(t) and the surface

    wp(y)=s^(−27)(−U²⁷ h⁶+h¹¹+C h¹²).

Put T=h/s² and require v(T)=0 and v((T−U)/s^(1/3))≥0. The comparison is C=0 against C=t. The order-six term has a cube coefficient, the next exponent is eleven, and the same first change of chart works algebraically for both. With A=−U⁹ and Y=y−s^(−9)A h² it gives

    wp(Y)=s^(−5) T²(T−U)⁹+s^(−3) C T¹².                         (1)

After multiplication by s⁵ both right sides have the same reduced polynomial T²(T−U)⁹ on the unit chart. At T̄=Ū it vanishes to order nine. The term C s²T¹² disappears in that first reduction but reappears when the prescribed displacement is taken into account. Thus the first residual polynomial agrees; the higher-precision residual equations need not.

**The guarded surface has a point in K if and only if it has a point in E, and this holds if and only if C is a cube in 𝔽₃(t).**

Indeed the first summand in (1) has coarse value at least −2, while for nonzero C the second has value −3. In this nonzero case a solution would have w(Y)=−1. Taking residues after multiplication by s³ gives (the residue of sY)³=C T̄¹². As T is a coarse unit and 12 is divisible by 3, C would be a cube in k₀. A rational function of t with derivative nonzero cannot be a cube in k₀, by formal differentiation. The kernel of differentiation on 𝔽₃(t) is 𝔽₃(t³), which proves necessity.

For sufficiency write C=c³, allowing c=0. Subtract the further AS shift s^(−1)cT⁴ from Y, write T−U=s^(1/3)D, and prescribe the shifted ordinate s^(−2/3)λ². The remaining equation is

    D⁹ T²+s c T⁴=λ⁶−s^(4/3)λ².                                 (2)

Take D=λ=1. Coarse Hensel lifts the simple residue root T̄=1 in K. This gives both fine guards, the original exact equation and all inverse coordinate changes. One can also take two independent hidden parameters: set D=1+s²r₁ and λ=1+s²r₂, choosing independent bounded-cut series of value −1 successively over the preceding fine henselizations as in the linked construction. The field K(D,λ) then has transcendence degree two and coarse residue transcendence degree zero. Equation (2) gives a witness in its fine henselization. Conversely the witness recovers D and λ², so its actual transcendence degree is two, and its residue still contributes no transcendence degree.

For C=t the obstruction holds throughout the larger region w(T−U)>2/9, since then −5+9w(T−U)>−3. The boundary is attained in K. Prescribe T−U=s^(2/9) and Y=s^(−1) in (1). The required T satisfies T²+tT¹²=1−s². The residual equation has a root in Kw of t-adic residue one: the induced valuation on Kw is henselian, and the derivative at 1 is 2. Then coarse Hensel gives the actual T in K. Thus the higher term forces movement away from the selected ball even though another branch has a lower-field point.

The same comparison holds at **fixed total degree** already, since the common monomial U²⁷h⁶ has total degree 33. To fix the fiber degree as well, add h¹⁴ inside both parentheses. In the unit-T chart this adds sT¹⁴ of positive value. Its unique AS preimage of positive value gives a bijection over the same (h,U). More generally terms s^(−27)hʲ with j≥14 and integral coefficients have positive value throughout this chart. The bijection preserves all guards in h,U. Ordinate guards transport by the displayed shift and its unique Hensel correction; using an identical guard on the unshifted ordinate is a different assertion.

**Arbitrarily long agreement.** Even the number of matching coefficients after the second displayed exponent can be prescribed. Take d≥1 congruent to 1 modulo 3 and a power ℓ of 3 with ℓ>5+2d. Replace the parentheses in the original equation by −U^(3ℓ)h⁶+h^(ℓ+2)+C h^(ℓ+2+d), and the outside scale by s^(−3ℓ). With h=s²T the same shift, now by −s^(−ℓ)U^ℓh², gives

    wp(Y)=s^(4−ℓ)T²(T−U)^ℓ + C s^(4−ℓ+2d)T^(ℓ+2+d).

Impose v(T)=0 and v((T−U)/s^((2d+1)/ℓ))≥0. For C=t the last exponent in T is divisible by 3. Its normalized leading residue is not a cube, its value is negative, and the first term has strictly greater value. For C=0 put T−U=s^((2d+1)/ℓ), j=ℓ−5−2d>0, and Y=s^(−j/3). The required unit solves T²=1−s^(2j/3) by coarse Hensel at 1 in K. Thus the two polynomials agree through all exponents strictly below ℓ+2+d, with the first exponent fixed at six, yet differ on existence in the indicated ball. The quantitative bounds and the ball vary with d.

## A characteristic-two test inside the proposed packet family

Take q=r=k=2, m=1, M=27, N=18, and H(A)=1 in the [two-chart rule](QUINTIC_CHART_SELECTION.md). Thus M−N=9 and N=2(M−N); the coefficients below belong to the perfect field 𝔽₂. The equation is

    wp(y)=s^(−27) A[A⁴+(1+A)V²]²+s^(−18) C(A)V.

Choose C(A)=1 or C_d(A)=1+Aᵈ, for positive integers d. Impose v((A−s)/s²⁸)≥0 and v((V−s²)/s²⁸)≥0. In particular A/s and V/s² both have coarse residue one. At A=s, V=s² the bracket is s⁴+(1+s)s⁴=s⁵, and the two summands with C=1 are s^(−16), so their sum is zero. On the entire ball their sum has positive coarse value: changing either variable from the center by an element of coarse value at least 28 changes each integral polynomial by value at least 28 before applying its scale.

The change produced by C_d is s^(−18)AᵈV. It differs from s^(d−16) by positive coarse value everywhere in the ball. Thus the AS class of the entire right-hand side on the ball is exactly the class of this one constant.

| d | Points on the guarded surface |
|---|---|
| 1≤d<16 | Every permitted pair has an ordinate in its own field K or E. In the Hahn field the AS preimage of s^(d−16) is the well-ordered sum of monomials s^((d−16)/2ⁱ) over i≥1. It lies in K as well, by elementarity or because it is algebraic in the immediate extension of the henselian defectless K. A positive correction lifts by Hensel. |
| d=16 | None in E. A putative integral ordinate would give an AS preimage of 1 in k₀. A t-integral AS image has constant digit zero, and a negative t-value would give an image of negative t-value. |
| d≥17 | Every permitted pair has an ordinate in its own field by coarse Hensel at zero. Adding the unique positive AS correction to any old ordinate gives a bijection on its fiber. |

For C=1 the lower point (s,s²,0) is explicit. Every example also has the unguarded lower point (0,0,0). In particular increasing d from 15 to 16 removes the entire guarded fiber, and increasing it to 17 restores it. This is sensitivity of guarded existence inside the specified family. The implications from upper-field witnesses to lower-field witnesses remain true in all three cases.

For these same exponents treat the change alternatively as a remainder on top of C=1. At w(A)=1 and w(V)=2 its value is d−16, uniformly in the normalized units. The first comparison minimum of the selector is −18. After V=A²(1+G), both coefficients of the remainder s^(−18)A^(d+2)(1+G) have value d−16. The second published threshold is −N+(k+1)w(A)=−15. Thus d=15,16,17 all satisfy both strict comparison tests. The comparison terms and their derivative charts can be preserved even when the existence of a witness in this particular ball changes. A simple-root procedure applied to an actual point never has to lift a root in the empty case.

There is also an exact perturbation bound before substituting numerical exponents. On a fixed region with w(A)=α>0 and w(V)=β, perturb H by ΔH and C by ΔC. Frobenius additivity writes the change in the packet sum as

    s^(−M) Aᵐ (1+A)ʳ V^(qr) (ΔH)^(qr) + s^(−N) V ΔC.

If both term values are strictly positive, their sum has a unique positive AS preimage. This transfers the equation between old and perturbed fibers with the input coordinates fixed and the ordinate translated. In the numerical family, d=16 shows why value zero cannot replace strict positivity for a fiberwise bijection without a residue test. This tests sensitivity to perturbations within the stated family. It does not test or refute a termination theorem that uses the actual coefficient functions, all its margins and the existence of an upper witness.

[Exact arithmetic checks](scripts/polynomial_family_chart_test.py)

## Post-test extension: the transverse packet in every characteristic

The following uses the exact transverse factor 1+A. It was derived *after* seeing the proposed rule. It is separate from the frozen test and does not claim that the displayed surface of characteristic three belongs to this packet family.

Let p be any prime, q,r powers of p greater than one with r dividing q, k≥1 divisible by p, and m≥1 congruent to one modulo r. Let b=s^(−N), a=s^(−M), M=N+L and N≥2L>0. Take H,C rational over a perfect coefficient field of trivial w-value, regular and nonzero at A=0. Let c∈K be coarse integral. On w(A)=t₀>0 and w(V)=v₀>0 consider

    wp(Y)=a Aᵐ [A^(qk)+(1+A)(H(A)V)^q]^r + b C(A)V+c+R.

Write d=m+qkr. Assume R=0 or is a lower-field rational function of the two input coordinates satisfying both regular error tests below in every chart used. At the start R has value strictly above the minimum of −M+dt₀, −M+mt₀+qr v₀, and −N+v₀, as an integral congruence after normalization. After the first change V=A^k(G−1)/H, every coefficient of R as a polynomial in G has value strictly above −N+(k+1)t₀ on the normalized A-chart. Unit denominators in normalized A are permitted. The comparisons are uniform as regular functions near the tested residue, so the terms and their residual derivatives vanish after the indicated scaling. Under the same henselian and lower two-scalar hypotheses as the selector, every witness of this shape transfers its finite mixed tests.

If either input coordinate is zero, its point field has transcendence degree at most one over K and the lower curve input applies directly where the equation is defined. For nonzero coordinates, initially a lower linear term leading or tying gives the V-derivative, while a unique upper leader gives the A-derivative because both m and d are 1 modulo p. Failure requires v₀=kt₀, (d−k)t₀<L, and H(A)V/A^k of residue −1; Frobenius is injective on the residue field. Put G=1+H(A)V/A^k, so now g=w(G)>0. The main term is exactly

    a A^d [−A+(1+A)G^q]^r.

At G=0 the relation determines V over A. Otherwise write h=C/H=Σ Aⁱ hᵢ(A)ᵖ for 0≤i<p. The hᵢ are rational functions over the perfect coefficient field. They are regular at zero because the summands have distinct orders modulo p, so a pole could not cancel. The constant h₀(0) is nonzero. The lower term is b A^k h(G−1). Its pure summand −b A^k h₀ᵖ is a pth power and can be replaced by its pth root via an AS shift. The other pure summands have value at least −N+(k+1)t₀. All peeled roots lie strictly above this same bound: (d−k)t₀<L and d−k≥1+3k imply (k+1)t₀<L/2≤(N−L)/2, whence −M/2>−N+(k+1)t₀. A peeled pth or rth root with integral unscaled factors has value at least −M/2. Replacing a higher p-power by its ultimate root is an exact telescoping AS shift.

For qg<t₀, the candidates are the two terms aA^d(1+A)^r G^(qr) and bA^k hG. The former has simple scaled A-derivative, and if the latter leads or ties it gives the simple G-derivative. For qg>t₀, if (d−k)t₀+(qr−1)g≥L, retain A and move all terms independent of G to the known side. The linear term leads or ties all remaining terms, giving the G-derivative. Every G-dependent remainder monomial has its extra factor G in this comparison. If the inequality fails, then (d−k+r−1)t₀<L. The pure upper term (−1)^r aA^(d+r) is strictly below the pure lower terms and the G^(qr) term. Either this upper term or the lower linear term leads, and d+r is prime to p. If they tie use the G-derivative.

At qg=t₀ put D=−A+(1+A)G^q. Its value is at least t₀ and A=(G^q−D)/(1−G^q). When D=0 this recovers A from G. Otherwise the main term splits exactly into

    a A^(d−1) G^q D^r/(1−G^q) − a A^(d−1) D^(r+1)/(1−G^q).

The first summand is an rth power since r divides d−1 and q; the denominator is also an rth power. Peel it by an AS shift. The resulting term lies above −N+(k+1)t₀, while the lower linear term lies strictly below that bound since g=t₀/q<t₀. In the second summand the scaled D-derivative comes from the exponent r+1, since the other D-dependent exponent is d−1 divisible by p. The lower term bA^k hG has zero scaled D-derivative in reduction because p divides k and the normalized unit h reduces to h(0). This proves the D-pivot when the second summand leads or ties. If the lower term leads strictly, retain D; the expression for A has zero G-derivative and the factor G gives a simple G-pivot. The substitution for A divided by its monomial scale is integral and a unit at the actual point, so the stated remainder condition carries through.

Each terminal branch recovers the actual coordinates from the retained pair inside its fine henselization. The algebraic reason the second change succeeds in arbitrary characteristic is the linear term −A in its bracket, together with the two divisibilities needed to peel the rth power. The characteristic-three contact counterexample earlier in this note concerns weaker information about an equation.
