# A hidden witness on the balanced sixteenth-power quintic

Use the notation of [the varying quintic](VARYING_QUINTIC_DECREASE.md), with A=U¹⁶. There are actual points on its balanced shallow branch, even with two independent field parameters but only one visible in coarse residue. We first record a further projection test, then realize the equality left by that test as well.

## One further ratio test

In the notation of equation (2) there put q=√e, r=θ/(q D₁), D=D₀+D₁ and T=T₀+qD₁r. On the surviving branch D₁≠0, γ=w(D₁)>0, β=w(q)>γ, and r is a unit. Division of (2) by eD₁² gives exactly

    D (J+qD₁r)² r² + (q/D₁)J²r = 1 + (q²/D₁²) C(T,D).

Retain U,r. The fine henselization of their field contains the specified Λ,T₀,D₀ by the simple-root argument of the earlier note. Choose a base monomial k of value γ and set D₁=kV. Beyond the constant D₀J²r²+1 the only terms of candidate least value are J²r² kV and (q/k)J²r/V. All others have value strictly greater than min(γ,β−γ) on the unit chart, including the error C multiplied by (q/k)². The constant has at least that minimum value since the equation holds. After division by a monomial of the minimum value, the reduction for γ≠β/2 has only one variable term, a nonzero multiple of V or 1/V. The actual simple residue lies in the projected residue field by henselian density, and Hensel recovers the actual D₁ after clearing unit denominators. This puts the point in the henselization over two generators.

At equality take k=√q. The two variable terms both appear. Their combined derivative can vanish only if V̄²=1/r̄. The following witness realizes this equality.

## A point, including at the second balance

Work in the [countable Hahn example](POPESCU_V9_SOURCE_CHECK.md) E=F₂((t))((s^ℚ)), with countable K containing all monomials s^a and having the same fine value group and residue. Normalize w(s)=1. Choose a unit m in the diagonal coefficient field, transcendental over Kw, different from 1. All occurrences of m and the functions of m below are diagonal unless a power of s occurs. Set

    l=m⁴,   U=u=l+1/l,   J=u⁴,   Λ=l²,
    T₀=Λ²,   D₀=JΛ,   r₀=1/(J√D₀),   v₀=u³m².

These are coarse units. They satisfy Λ²+u²Λ+1=0, D₀²=J²T₀, D₀J²r₀²=1 and v₀²=1/r₀. The constants √D₀=u²l and √v₀ are in F₂(m), since u is a fourth power. Take

    c=0,   e=s⁴,   q=s²,   b=s^(−16),   D₁=sV.

Let h be any coarse unit, ε=1/20, and put

    V* = v₀+s^ε h²,
    r* = r₀ + (√s r₀/√D₀)(V*−v₀)/√V*.

Here √V*=√v₀+s^(ε/2)h. We shall retain r=r* while correcting V. The square in r₀'s normalization and the definition of r* give the exact cancellation

    D₀J²(r*−r₀)²/s + J²(r₀²V*+r₀/V*)=0.

Indeed r₀²V*+r₀/V*=r₀²(V*−v₀)²/V*. Divide the ratio equation, with its constant moved to the left, by s. As a rational equation in V it has the form

    (D₀J²r²+1)/s + J²(r² V+r/V)
       + (D₀+sV)s⁵ V²r⁴
       + s T²/(V²(D₀+sV)) = 0,          T=T₀+s³Vr.

All denominators are units at V*. Replacing r by r₀ only in the middle term makes its sum with the first term vanish there by the displayed cancellation. Since w(r−r₀)=1/2+ε, the actual error has value at least 1/2. The derivative of the middle term has value exactly 2ε: J²(r₀²+r₀/V*²) has that value because V*−v₀ has value ε, and replacing r₀ by r changes it by value at least 1/2+ε. The other derivative terms have value at least 1. Clearing unit denominators preserves the derivative value (the error has greater value). Since 1/2>4ε, the strong henselian inequality gives a root V in K(m,h)ʰ inside E with w(V−V*)>2ε, or use V* if the error vanishes.

Now D=D₀+sV, d=eD, a=e/D, θ=s³Vr and T=T₀+θ. Set z=T²+aT, y=T/a. Equation (2) was obtained by substitutions and multiplication by units or nonzero scalars; expanding backwards gives d=1+J²z+z² and y²+y=bz d². Thus these coordinates lie on the original exact surface. They have w(d)=w(a)=4, w(D₁)=1, w(θ)=3 and 2w(D₁)<w(e). Their leading data satisfy D̄²=J²T̄, and at the next balance V̄²=1/r̄. In particular the equality in the ratio test is attainable at a transcendental visible residue.

To supply a hidden parameter, choose a Hahn series η with first exponent −1 and subsequent support among the −1/n increasing to zero such that w(η−c)<0 for every c algebraic over the countable K(m)ʰ (in a common valued overfield). Distinct binary tails are separated by negative coarse value so each c forbids at most one tail. The partial sums belong to K. Comparing a polynomial with its finitely many linear factors shows that sufficiently late partial sums match its coarse leading term at η, so adjoining η leaves the coarse residue of K(m)ʰ unchanged. Set h=1+s²η. Fine henselization does not add residue transcendence: it is algebraic, and all residue extensions here are algebraic over the preceding coarse residue fields. The witness thus has coarse residue transcendence degree exactly one over Kw, since u is transcendental. Its actual field has transcendence degree two: m is algebraic over U, and r* is nonconstant rational in h over K(m) (write (V*−v₀)/√V*=W−v₀/W, W=√V*). Conversely r*=θ/(qD₁) is algebraic over K(U,z,y) by the definitions of d,T,T₀,D,D₀. The witness lies inside K(m,h)ʰ, giving the upper bound and a successful two-parameter description for this constructed point.

This realizes successive failures of the specified leading-derivative tests; other charts or specialization can succeed. The next section handles this equality by moving the base scalar.

## Releasing the base at the second balance

In fact another chart solves the just-constructed witness and all other branches with A=U¹⁶ under the original hypotheses. More generally write A=R¹⁶ for a nonconstant rational function R of U over F₂(t). Now S=R² and J=R⁴. On the surviving branch Λ has square residue by equation (2). The square root of its residue is a simple root of X²+R(u)X+1 over K(U)ʰw (the residue field of the fine henselization for w). The residue-density argument and Hensel give l∈K(U)ʰ with l+1/l=R(U) and l²=Λ; the latter follows by simple-root uniqueness for the equation of Λ. Set

    D₀=R⁴l²,   r₀=1/(R⁶l),   τ=r−r₀.

The ratio equation shows r̄=r̄₀, since D₀J²r̄²=1 in residue notation. At the remaining tied scale put k=√q and D₁=kV. Then θ=k³Vr and D=D₀+kV. Divide that equation by k after removal of the constant. One obtains

    D₀J² τ²/k + J²(r²V+r/V) + k⁵ D V²r⁴ + k C(T,D)/V² = 0.

Suppose the chart in V stalls, so V̄²=1/r̄₀; otherwise its nonzero derivative already recovers V. The two terms in the middle then cancel on reduction. Since all other errors have positive value, w(τ²/k)>0, allowing τ=0. Retain τ and V. In the displayed equation use l as variable, replacing R(U) everywhere by l+1/l and r by r₀(l)+τ. The true residue is away from all denominators; clear them after these substitutions, combining τ²/k as a single coarse-integral coefficient. The residual equation is

    J² (r₀(l)² V̄+r₀(l)/V̄)=0.

At the actual root its derivative is J² r₀'(l)/V̄, nonzero because r₀(l)=1/((l+1/l)⁶ l) and R(u)≠0. Hence the actual residue is separable over the projected coarse residue field, belongs there by henselian density, and Hensel gives the actual l in K(τ,V)ʰ. This recovers R(U) and all normalized coordinates. If R'(u)≠0, the implicit equation for U is simple and recovers U too. In particular the displayed A=U¹⁶ example always transfers. If R'=0, the same balance V̄²=1/r̄₀ forces l̄ square since 1/r̄₀=R(u)⁶ l̄. Thus R(u)=l̄+1/l̄ is square. The diagonal p-basis argument of the earlier note now gives R∈F₂(t)(X)². A surviving nonconstant coefficient must be at least a thirty-second power. The direct ratio calculation ends here. The [critical translation to a cubic](QUINTIC_CRITICAL_TRANSLATION.md) settles the higher powers as well under the standing hypotheses.
