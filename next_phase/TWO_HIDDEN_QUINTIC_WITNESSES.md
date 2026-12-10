# A guarded critical quintic with two hidden directions

In the characteristic-two Hahn setup there are actual witnesses of

    y²+y = s⁻¹⁶ (z + U¹⁶ z³ + z⁵)

with transcendence degree two over K and coarse residue transcendence degree zero. One quantifier-free guard in the original coordinates prevents retaining the given U and solving in K(U)ʰ. All finite joint diagrams at these witnesses nevertheless transfer. This changes the earlier **visible U** assumption deliberately, keeping the [balanced quintic construction](QUINTIC_EXCEPTIONAL_WITNESS.md).

## Two independent bounded cuts

Let E=F₂((t))((s^ℚ)), w(s)=1, with fine valuation v equal to its composite with the t-adic valuation. Take the documented countable henselian elementary Hahn subfield K with all rational monomials and t. The following argument for these witnesses uses the cuts themselves for transfer. Put ε=1/20, κ=1/200 and m₀=1+t. Choose an infinite binary Hahn tail η₁ supported on the exponents −κ/n, n≥2, with first coefficient 1 and infinitely many nonzero coefficients, satisfying w(η₁−a)<0 for every a algebraic over K. This is possible because there are uncountably many such series with pairwise differences of negative value, and countably many algebraic elements in a common valued closure. Set

    m=m₀+s^κ η₁,       H=K(m)ʰ.

In the same way choose η₂ on exponents −1/n (n≥1) avoiding by negative distance every element algebraic over the countable H. Put h=1+s²η₂. Partial sums over K approximate m with values cofinal *below* κ and h with values cofinal *below* 2, respectively. No algebraic element over K reaches κ for m, and none over H reaches 2 for h. Thus neither parameter is a limit in the rank-one coarse completion of its preceding field. Each is transcendental over that field.

For any finite list of nonzero polynomials, the distances of the new parameter to all their roots over the preceding field are strictly below the cut. A sufficiently late partial sum is strictly closer than all these roots. Every polynomial ratio then agrees in coarse leading term with its value at the partial sum, by factorization; it also agrees in fine value by composition. This gives K(m)w=Kw and H(h)w=Hw. In fact H is inside the rank-one coarse completion of K(m) in E: that completion has residue Kw, henselian for its t-adic valuation, hence is henselian also for the fine composite. This applies again after adjoining h. The two fine henselizations in this construction thus keep coarse residue Kw.

## Exact quintic solution

Use the explicit second-balance Hensel construction of the [exceptional witness](QUINTIC_EXCEPTIONAL_WITNESS.md#a-point-including-at-the-second-balance) with these m and h. Its equalities hold for arbitrary coarse-unit m with nonzero residue different from 1, and arbitrary coarse-unit h. Diagonality of m in the earlier example served only to provide the visible residue. Here m and all the rational functions required to be units still have unit coarse values, its residue being 1+t. In particular put

    l=m⁴,  U=l+1/l,  J=U⁴,  D₀=J l²,  v₀=U³m²,  V*=v₀+s^ε h².

Use e=s⁴; the earlier calculation produces V with w(V−V*)>2ε by the coarse Hensel inequality. It yields the exact surface coordinates z,y in H(h)ʰ, satisfying

    d=1+U⁸ z+z²,      D=d/e=D₀+sV,      w(V−v₀)=ε.

Both moving scalars are genuinely represented: U is transcendental and m is algebraic over K(U). The retained ratio r* of the earlier calculation is nonconstant rational in h over K(m), and is algebraic over K(U,z,y). Hence h is algebraic over K(U,z,y,m), proving trdeg K(U,z,y)/K=2. All these coordinates lie in H(h)ʰ with coarse residue Kw. This gives exactly zero new residue transcendence. In particular the exhibited upper field E is a structural Hahn test, not an assertion of elementary equivalence of E with the target Laurent field.

## One original-coordinate guard excluding the fixed-U henselization

Let H₀=K(U)ʰ for v and b₁=m². We first bound how well H₀ approximates b₁. For all a algebraic over K,

    w(b₁−a)=2w(m−√a)<2κ.

For g∈K(B), the rational function F(B)=B−g(B²) has derivative 1. Factor it over an algebraic closure. Its logarithmic derivative F'/F is a finite signed sum of integer multiples of 1/(B−a). At B=b₁ each nonzero term has value >−2κ, so w(b₁−g(b₁²))<2κ. This bound holds for every element of K(U) since U=b₁²+b₁⁻². Also K(U)w=Kw by sandwiching inside K(m). Its coarse completion inside E is fine henselian by the same composition argument. Therefore every element of H₀ can be approximated to arbitrary coarse precision by K(U), giving the same strict bound on w(b₁−H₀). For coarse units the inversion identity gives the identical bound for b₁⁻¹. This derivative argument is needed since algebraic avoidance for m over K alone does not control rational expressions involving U.

For either root L of L²+UL+1 put

    V_L=(D−U⁴ L²)/s,            B_L=V_L²−U⁶ L.

The two roots are l and l'=1/l; their coarse residues m₀⁴ and m₀⁻⁴ are distinct and in Kw. Thus both actual roots are in H₀ by coarse Hensel. The expression B_l B_{l'} is a symmetric polynomial in these roots with only constant denominators after substituting D. Its symmetric functions are U and 1, so this is a polynomial in the original coordinates U,z over K. For δ=1/25 (so 4κ<δ<2ε), impose the single fine-valuation guard

    v(s² B_l B_{l'}) > v(s^δ).

Equivalently, put C=D²+U⁸(U²+1) and N=U¹¹+s²U⁶. The quadratic for L gives L⁴=U³L+U²+1, so s²B_L=C+NL. The guard in the original coordinates is exactly

    v(C²+UCN+N²) > v(s^(2+δ)).

D=(1+U⁸z+z²)/e has only the fixed K-denominator e. At the exhibited witness B_l=(V−v₀)² has coarse value 2ε. Since V_l−V_{l'}=U⁶/s, w(B_{l'})=−2, proving the guard. Now keep U fixed but allow z,y to vary over H₀. At least one V_L has value ≤−1, so some B_L has value ≤−2. The fine guard forces the other B_L to have coarse value ≥δ. If it vanishes this still holds. But then V_L/U³ would approximate a square root of L (b₁ or b₁⁻¹) to value ≥δ/2>2κ, contradicting the bound above. This excludes every H₀ realization with this U; the guard even excludes z alone. It does not assert that the unconstrained quintic lacks points over H₀.

## Joint finite transfer

At each bounded-cut step, partial sums realize any finite part of the quantifier-free diagram of the rational parameter field over its predecessor, including denominators and fine valuation comparisons. Compactness gives a valued embedding into a henselian elementary extension of the predecessor; extend it uniquely on the fine henselization. Thus K is existentially closed in H, and H in H(h)ʰ, for the fine valued-field language. Transitivity descends every finite existential test at the exact witness, including the displayed guard. This proof neither uses dense approximation at unbounded coarse precision nor requires a lower curve atlas. Its conclusion is for the constructed tower, leaving other witnesses at the same pair of transcendence ranks open.

## The same witness over a lower model of the target

Use the [Laurent-field ultrapower construction](HOSTILE_WILD_SURFACE.md#realizing-the-projection-obstruction-over-a-model-of-the-target). Take a countable elementary submodel K of a nonprincipal ultrapower of the named F₂((t)) containing t and the compatible s^q, s=[t^{j!}], q rational. Here numerical cut bounds denote multiples of w(s). For each infinite binary tail take its diagonal partial sums, with an increasing cutoff slow enough that the exponents are integral. Two different tails differ at the indicated negative rational multiple at their first differing bit. Exclude the countably many equivalence classes of algebraic constants, where equivalent means that the difference has value greater than every negative radius in the relevant rational sequence. Repeat over the countable first henselization for the second tail. This ensures for each algebraic constant a that *some* partial sum is closer than a; it avoids assuming the standard rational radii are cofinal in the entire nonstandard coarse group. It gives both valued-field specializations and fine immediacy by the same linear-factor calculation. Fine henselization is immediate; coarse residue extensions from it are algebraic, which suffices for the asserted rank zero. The ambient ultrapower itself is not assumed immediate over K.

Here is a rank-independent justification of the fixed-U bound in this version. On K(b₁), the scaled derivation ∂=s^(2κ) d/db₁ has v(∂f)>v(f) whenever ∂f≠0 by the coarse logarithmic-derivative computation for *any* nonzero rational f (all algebraic roots/poles have coarse distance <2κ·w(s)). It sends the fine valuation ring into its maximal ideal. Pass to its henselization: this ring is the fine valuation ring of the henselized field, and is ind-étale over the original valuation ring. The base-change property of differentials for an étale map, followed by a filtered colimit, extends the derivation with values in the maximal ideal of the henselized ring. Extend to its fraction field by the quotient rule. On the subfield K(U)ʰ the derivation vanishes since it kills U and the henselization is separable algebraic. For c∈K(U)ʰ scale b₁−c to a unit by a K-constant (immediacy); applying ∂ gives v(b₁−c)<v(s^(2κ)). This implies the coarse upper bound ≤2κ·w(s), still strictly below δ·w(s)/2, with no use of rank-one completion. All previously used inequations for the Hensel lift concern fixed rational multiples of w(s), so they hold here unchanged. Thus the guarded fixed-U obstruction and joint finite transfer occur over a lower model of the actual Laurent-field theory.

If a common p-basis is desired in a fine-immediate upper field containing the witness, take the diagonal cutoffs slowly enough that for every fixed k the tail exponents at coordinate j are multiples of 2^k for all sufficiently large j. This is possible by diagonalizing the finite denominator conditions against j!. Both tails then have a compatible tower of square roots in the ultrapower. Adjoin those roots to K(η₁,η₂) and take the fine henselization there. This extension is algebraic over K(m,h), so each new value has an integer multiple in vK. The subgroup vK is pure in the ambient value group by elementarity; hence the values still agree, as do the final residues. Before henselization the generators other than K have all their square roots, so t is a p-basis, and separable algebraic henselization preserves it. This construction makes no assertion that the resulting immediate upper field is itself elementary or defectless.
