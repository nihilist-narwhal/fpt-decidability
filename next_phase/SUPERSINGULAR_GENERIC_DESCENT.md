# Period-p descent with supersingular generic fiber

Assume full RoS as in [the project roadmap](ROS_TO_FULL_THEORY.md). Keep the Run 36 hypotheses and notation of the [ordinary proof](ORDINARY_GOOD_REDUCTION_DESCENT.md). In particular the common p-basis is t, the coarsened residue fields embed in F_p((t)) compatibly with t, and k is existentially closed in l. This argument works directly with w, including in arbitrary rank.

## Best additive approximation

For L equal to K or E, uniquely write a = Σ tⁱaᵢᵖ (0 ≤ i < p). Then w(a) = minᵢ p w(aᵢ), with w(0) = ∞. Indeed divide by the pth power of a coefficient of least value. The residue of the resulting sum is nonzero by linear independence of 1,t,…,t^(p−1) over the pth powers in the residue field. This independence follows already in F_p((t)) by separating exponents modulo p.

Consequently a₀ is a best approximation in the precise sense that max over b of w(a−bᵖ) equals min over i>0 of p w(aᵢ), attained at b=a₀. For a in K the coefficients are the same in E by uniqueness. In particular

    K ∩ (S + Eᵖ) = R + Kᵖ.

This equality reflects *integrality* of an additive Kummer class. Injectivity of K/Kᵖ → E/Eᵖ alone only reflects vanishing. Surjectivity of R/Rᵖ → K/Kᵖ would be false for nontrivial w: t cᵖ with w(c)<0 has best remainder of negative value.

## Descent along an additive isogeny

Let φ:A → B be an isogeny of abelian schemes over R with integral kernel α_p. Suppose ξ in H¹(K,A) dies under φ and restricts to zero over E. Lift ξ to c in H¹(K,α_p)=K/Kᵖ by fppf exactness. Its restriction to E is the boundary of a point P in B(E). Properness gives P in B(S); its isogeny fiber gives an integral α_p-class. Over the affine ring S the Frobenius sequence for the additive group gives H¹(S,α_p)=S/Sᵖ. The displayed intersection therefore puts c in the image of H¹(R,α_p). Pushing forward gives an integral A-torsor lifting ξ. The integral torsor transfer lemma in the ordinary proof gives ξ=0.

For an elliptic scheme with supersingular **generic** fiber, both ker F and ker V are α_p over R. Here is the integral justification. Each finite locally free kernel of rank p becomes α_p over K (forms of α_p over a field split, since its automorphism group is G_m). Relative Frobenius on each kernel is zero over K, hence zero over R by flatness. By the height-one group scheme/restricted Lie algebra equivalence, its Lie algebra is a line with p-operation: for ker F it is Lie(A), and for ker V it is Lie(B) since the differential of V vanishes generically and therefore integrally. The p-operation vanishes generically, hence integrally. A line over the local ring R is free, giving α_p. Equivalently, for ker V its inclusion into B[F] follows from the vanishing of relative Frobenius, and the closed immersion between these finite flat rank-p groups is an isomorphism. These arguments use no Noetherian hypothesis (a line with zero p-operation has restricted enveloping algebra R[D]/Dᵖ with primitive D).

Apply the additive lemma to both isogenies. If pξ=0 and ξ_E=0, then Fξ belongs to the V-kernel and vanishes over E; thus Fξ=0 and the F-kernel lemma gives ξ=0. This also gives injectivity on all p-primary torsion by induction on the order of a class, multiplying by p at each step. The same induction applies to the ordinary result.

## Crossroad: ordinary generic fiber specializing to supersingular

The preceding lemma and the ordinary proof leave a genuine gap *within good reduction*. In this transition the generic differential of V is nonzero but its reduction vanishes. Neither the finite étale lifting proof nor the α_p formula applies to V. The rank-p group ker V is Cartier dual to the height-one Frobenius kernel of the dual elliptic scheme. Choosing a generator of its Lie line gives the restricted enveloping algebra with relation Dᵖ=hD and primitive D. Thus ker V has additive equation zᵖ−hz=0, where h is nonzero of positive w-value. The additive exact sequence now represents classes by the cokernel of P_h(z)=zᵖ−hz.

A sufficient target for the V half is K ∩ (S + P_h(E)) = R + P_h(K). Indeed the preceding integral-torsor argument then applies verbatim. To see where the additive proof breaks, remove the pure pth-power component a₀ᵖ using P_h(a₀). The residual gains the term h a₀, of value w(h)+w(a₀), which can still be negative. Even repeated strict improvements in a non-Archimedean ordered group need not reach zero. For instance with w(a₀) in a negative Archimedean class dominating w(h), every fixed finite number of divisions of w(a₀) by p and additions of w(h) still has negative value. This is a failure of a termination estimate, not a counterexample to descent. The dual Frobenius kernel in this transition needs its own integral reflection argument.

One possible route uses defectlessness to control values of P_h by adjoining a root and analyzing approximations to its conjugates. Another uses full RoS to seek a local model of the torsor along the given valuation with a smooth residue point. Resolution gives regularity on its stated bases; this second route still has to produce the smooth point over k for the actual coarsening. Bad reduction is a separate outstanding case. The two good-reduction lemmas by themselves give no decision procedure.

### Defectlessness resolves the displayed V-target

In fact the Run 36 assumptions give the required reflection for P_h. Here is a stronger one-variable lemma. For each nonconstant f in K[X] and b in E there exists c in K with w(f(c)) ≥ w(f(b)). All comparisons below are for the Henselian coarsening; extend it to a common algebraic closure. If b is a root, relative algebraic closure gives b in K.

First, l/k is regular. Relative algebraic closure follows from existential closure. The residue field k has p-basis t: expand any integral lift in the K-basis and use the minimum formula above to see all component coefficients are integral; then reduce. The residue of t stays p-independent over lᵖ, so l/k is separable by the p-basis criterion. Hence every finite residue extension of k is linearly disjoint from l.

Choose a root z of f maximizing w(z−b). Put L=K(z). Since wK is divisible and K is defectless for w, [L:K]=[Lw:k]. Lift a residue basis to units u₁=1,u₂,…,u_d. They form a valuation basis over K, and their residues remain independent over l by regularity, so they remain valuation-independent over E. Expand z=Σ cᵢuᵢ over K. For c=c₁ one gets w(z−c) ≥ w(z−b), directly by taking the minimum over basis coefficients. Thus w(c−b) ≥ w(z−b), and for every other root z' the ultrametric inequality gives w(c−z') ≥ w(b−z'). Multiply the factors, with multiplicities, to obtain the lemma. Apply it to f(X)=a−P_h(X): whenever a in K has an integral remainder over E, it has one over K. This closes the V half for the transition, even for arbitrary-rank w.

### Remaining choice

The unresolved half in this round is integral reflection for the Cartier **dual** of the group zᵖ−hz=0 in the transition. Its generic fiber is multiplicative type and its special fiber is additive. The ordinary proof using units in μ_p and the additive proof using S/Sᵖ each use a single kernel over the entire ring. A promising next test is to split the generic character by a prime-to-p extension, identify the integral dual model, and translate integrality into a multiplicative congruence with a specified valuation threshold. The polynomial lemma above could then control approximation to a pth root. One must justify the integral model, normalization of the approximation, and return from the splitting field. The alternative geometric route would address bad reduction as well, but requires control of smooth residue points after resolution. This is the point at which the two approaches call for different work.
