# A positive-genus surface test for every prime-field linear projection

Fix a prime p. There is a smooth affine surface over a henselian defectless field K of the project's valued-field type, a fine-immediate elementary extension E/K, and a witness (x,Z,Y) with one visible residue direction. The following finite-test rule fails on it. Retain x, choose any [a:b] in the projective line over the prime field, retain S=aZ+bY, and try to realize the surface equation and the guard v(sᵖZ)≥0 over the fine henselization of K(x,S). **Every one of the p+1 choices fails, even allowing another point on the fixed fiber.** A direction with a coefficient in K outside the prime field succeeds. The construction concerns a rule for lifting an existing witness. Joint specialization still succeeds.

## The curve and its witness

Use E=𝔽ₚ((t))((s^ℚ)) with its Hahn valuation w and its composite fine valuation v. Let K be a countable elementary subfield in the language with v,w,t containing all monomials s^q, q∈ℚ. Then E/K is fine immediate. The coarse valuation is maximal on E, its coarse residue field is complete discrete, and the composite is henselian defectless; its value group is ℚ lex ℤ and its p-basis is t. These are the hypotheses used here. Elementary equivalence of E with the standard Laurent series field is not required. [Hahn field setup](POPESCU_V9_SOURCE_CHECK.md#testing-the-induction-after-starting-from-a-defectless-base)

Choose a constant x∈𝔽ₚ((t)) transcendental over Kw and put H=K(x)ʰ inside E, using the fine henselization. Choose a Hahn series r=Σ εⱼs^(−1/j) with εⱼ∈{0,1}, ε₁=1 and infinitely many nonzero coefficients, such that w(r−u)<0 for every u algebraic over H in a fixed valued algebraic closure. Such a choice exists since there are uncountably many disjoint closed balls of radius in value 0 around these sums, and only countably many algebraic elements. The finite partial sums from K match the coarse leading term of every polynomial in r over H: use a partial sum closer to r than all distances to its finitely many roots. It follows that wH(r)=wH and H(r)w=Hw. For every constant e∈𝔽ₚ+𝔽ₚt, translation r↦r+e preserves the valuation on H(r), by the same factorization since w(e)≥0. The coarse residue extension Hw/Kw has transcendence degree one by Gauss valuation on K(x) and algebraicity of the henselization. [Bounded-cut construction](ONE_MISSING_DIRECTION.md#a-separable-projection-with-genuine-coarse-defect)

Take an integer m>1 prime to p and M>mp². The following additive polynomials have coefficients of coarse value zero wherever nonzero. Put d=1−t^(p−1) and define

    P(R)=Rᵖ−R,                       Q(R)=Rᵖ−t^(p−1)R,
    A(Z)=Zᵖ−(tᵖ−t)^(p−1)Z,           B(J)=Jᵖ−d^(p−1)J,
    U(R)=A(P(R))=B(Q(R)).

Indeed U is the monic polynomial with simple roots V=𝔽ₚ+𝔽ₚt in both factorizations. Also Q(R)=P(R)+dR. The affine surface has free coordinate X and equation

    B(Y/t)=A(Z)+sᴹ A(Z)^m.

Its derivative in Y is nonzero and constant. For the witness take Z=P(r), U=U(r), and Y=t(Q(r)+δ), where B(δ)=sᴹU^m and w(δ)>0. Such a δ exists uniquely in the positive coarse valuation ideal by Hensel, since w(U)=−p² and B'(0) is a unit. In particular, δ belongs to the coarse henselization of H(U).

The smooth projective curve in (Z,Y) has geometric genus p(p−1)(m−1)/2. Over algebraically closed constants, scaling puts the equation in Artin–Schreier form. The right side has degree pm, whose leading term is removed by an Artin–Schreier polynomial of degree pm. The next exponent p(m−1)+1 has nonzero coefficient from the term with a single linear factor in A(Z)^m, and is larger than both m and p. It is prime to p, and the only pole is infinity. The one-pole different formula gives the stated genus and geometric irreducibility. The surface is thus geometrically nonrational: a rational parametrization would give a dominant rational map from the plane onto this positive-genus curve, and restriction to a general line would contradict Lüroth's theorem.

## All p+1 projections have defect

Superscript h below denotes coarse henselization inside E. The full local field is H(Z,Y)ʰ=H(r)ʰ, since U is known from Z, δ lies in H(U)ʰ, and r=(Y/t−δ−Z)/d. Consequently the witness field over K has transcendence degree two and coarse residue transcendence degree one.

Fix (a,b)∈𝔽ₚ² nonzero, and write c=a+bt. Before adding the positive perturbation the projection is

    S₀=aP(r)+btQ(r)=L_c(r),        L_c(R)=cRᵖ−cᵖR.

Its kernel is c𝔽ₚ⊂V. Take e∈V outside this kernel, h=L_c(e), and put D_c(T)=c^(−p)(Tᵖ−h^(p−1)T). This gives U(R)=D_c(L_c(R)) by leading coefficient and roots. All nonzero coefficients of D_c are coarse units. The actual projection is S=aZ+bY=S₀+btδ. The coarse henselizations H(S)ʰ and H(S₀)ʰ agree. One inclusion follows by computing δ from U=D_c(S₀). For the reverse inclusion use

    B(Δ)=sᴹ D_c(S−btΔ)^m.

Here w(S)=−p and w(D_c(S))=−p². Additivity of D_c and M>mp² imply that the entire right side as a polynomial in Δ has coefficients of strictly positive value. Thus there is a unique solution of positive value by Hensel, namely δ. This recovers S₀ from S.

The separable extension H(r)/H(S₀) has degree p. All its translations r↦r+jc, j∈𝔽ₚ, preserve w by the bounded cut. They therefore extend as distinct automorphisms on henselizing; the local degree remains p. Both value groups and both residue fields already agree with those of H, and henselization preserves them. Hence H(Z,Y)ʰ/H(S)ʰ has immediate degree p in every displayed direction.

## One fine guard excludes other points above each fixed projection

Retain x and the witness value of S. Suppose Z',Y' satisfy the equation, aZ'+bY'=S and v(sᵖZ')≥0 in the fine henselization of H(S). The original Z satisfies the guard since sᵖZ has coarse residue 1. The guard gives w(Z')≥−p and w(A(Z'))≥−p², so there is a unique positive δ' with B(δ')=sᴹ A(Z')^m. The fine henselization is also coarse henselian. Set r'=(Y'/t−δ'−Z')/d. The identity

    B(Z'+dR)−A(Z')=dᵖ(P(R)−Z')

implies Z'=P(r') and Y'/t−δ'=Q(r'). Thus S=L_c(r')+btδ'. It follows that δ' solves the preceding Hensel equation for Δ with the same S. Uniqueness gives δ'=δ and L_c(r')=S₀, hence r'−r∈c𝔽ₚ. This would put r in the fine henselization of H(S), an impossibility. Indeed the fine henselization lies inside a compatible coarse strict henselization: the latter is coarse henselian with separably closed residue field, so its composite fine valuation is henselian. Every finite subextension of the coarse strict henselization over H(S)ʰ is unramified and defectless, whereas adjoining r to H(S)ʰ has immediate degree p. Passing from H(S) to K(x,S) in the statement gives the same fine henselization by transitivity.

The test can also prescribe finite precision on coupled coordinates. Given e≥1 choose the visible x in 1+t^e+t^(e+1)𝔽ₚ[[t]], still transcendental over Kw by countability. Choose any n>1 with εₙ=1, let r₀ be the partial sum strictly before n, and form Z₀,Y₀ by the same formulas with r₀. These constants belong to K by coarse Hensel. On the witness all three fine tests hold:

    v(s^(p/n)(Z−Z₀)−1)>e,
    v(s^(1/n)((Y−Y₀)/t−(Z−Z₀))−d)>e,
    v(s^(p/n)(X(Z−Z₀)−(Y−Y₀)/t)−t^e)>e.

Indeed r−r₀ has leading monomial s^(−1/n), while both positive corrections have strictly positive coarse value. The first two normalized residues are 1 and d, respectively; the third is x−1 before the subtraction of t^e. These guards can be adjoined for any finite choice of n, and the single integrality guard already excludes all the fixed prime-field projections.

## A successful mixed coordinate

Set W=Y/t−Z=dr+δ. To recover r over H(W)ʰ, write R=W/d+D and solve

    B(−dD)=sᴹ U(W/d+D)^m.

Here w(W/d)=−1. By additivity of U and M>mp² all the coefficients on the right have positive coarse value. The left has coarse-unit derivative; there is a unique positive root, which is D=−δ/d. Therefore H(W)ʰ=H(Z,Y)ʰ, giving a degree-one chart. In particular the [one-missing-direction criterion](ONE_MISSING_DIRECTION.md#a-sufficient-projection-criterion) applies to arbitrary finite tests. This example establishes a limitation on prime-field directions and fixed fibers; a choice of direction using t overcomes it on the very same witness.

[Exact symbolic checks](scripts/hostile_wild_surface_checks.py) verify the factorizations, recovery identity, kernels in every prime-field direction and the pole-degree calculation for p=2,3,5,7. The valuation and henselization arguments above apply to arbitrary p.

## Any prescribed finite list of K-linear directions can be defeated by rescaling

Let a finite list of directions [α:β] over K be specified before the plane coordinates on the curve are chosen. One change Y=q(Q(r)+δ), with q a power of t, makes **every direction in that list have immediate local degree p**, with the same single guard excluding all fixed-fiber lifts. The equation uses B(Y/q) in place of B(Y/t). The adaptive direction Y/q−Z continues to succeed. Thus the obstruction applies to predetermined finite linear menus with coefficients in K as well.

To choose q, scale each pair by one of its nonzero coefficients so α,β are coarse integral and at least one is a coarse unit. Require both C=α+βq and D=α+βq t^(p−1) to be coarse units. Each pair excludes at most two nonzero residues of q; the residues of the powers of t supply infinitely many choices. Write J(R)=CRᵖ−DR. At the witness S=αZ+βY=J(r)+βqδ. In H(r)ʰ there is a unique element η of positive coarse value or zero with J(η)=βqδ, by Hensel at zero. Then R₀=r+η gives J(R₀)=S. In particular w(R₀)=−1, and R₀ has the same distances to all elements algebraic over H as r.

Conversely, over H(R₀)ʰ solve the system

    J(V)+βqΔ=0,             B(Δ)=sᴹ U(R₀+V)^m

with both unknowns in the maximal ideal. On the right, all coefficients have positive value since w(U(R₀))=−p². The reduction at the origin has triangular Jacobian with diagonal entries −D and −d^(p−1), both units. Multivariate Hensel lifting therefore supplies the unique pair there, and in the ambient field that pair is (r−R₀,δ). This proves H(R₀)ʰ=H(r)ʰ.

Adjoin a constant k with k^(p−1)=D/C, using a compatible valuation, and write H'=H(k). Its coarse value is zero. Over H'(S) the p roots of J(T)=S are R₀+jk, j∈𝔽ₚ. As R₀ is transcendental, H'(R₀)/H'(S) has degree p. Each translation preserves w: for every u algebraic over H' we have w(R₀−u)=w(r−u)<0, and polynomials factor over the algebraic closure. Also the partial sums from K still match coarse leading terms in H'(R₀), by the same distances, so H'(R₀)/H' has trivial coarse value-group and residue extensions. Thus after coarse henselization H'(R₀)ʰ/H'(S)ʰ remains immediate of degree p. Before adjoining k the local degree is at most p, from J, and at least p since it attains p after extending scalars to H'(S)ʰ. Here the compositum with that henselian base gives the indicated henselization by algebraicity and the universal property. This proves the degree claim for the original direction.

Finally take any solution Z',Y' over the fine henselization of H(S) with the same S and v(sᵖZ')≥0. As in the original proof, first recover δ' in the maximal ideal and r' with Z'=P(r'), Y'/q=Q(r')+δ'. Solve J(η')=βqδ' in the maximal ideal there. The resulting R'=r'+η' is a root of J(T)=S. The fine henselization embeds over H(S) in the fine henselization of H'(S) with compatible valuations. This larger field contains k, so the existence of any such root would put R₀ in it as well. But it lies in a coarse strict henselization of H'(S), which excludes the finite immediate extension just established. This rules out every guarded point above every retained scalar in the chosen list.

## Realizing the projection obstruction over a model of the target

The Hahn construction also has a version inside a nonprincipal ultrapower $\mathcal U$ of the actual named Laurent series field. This strengthens the scope of the projection obstruction. It does not assert that the Hahn field is elementarily equivalent to that field.

Let $s=[t^{j!}]$, choose the compatible $s^q$ for all rational q (ignore the finitely many indices where $qj!$ is not integral), and put them and t in a countable elementary submodel $K\prec\mathcal U$. Coarsen by the standard integer subgroup. As in the [ultrapower residue calculation](INSEPARABLE_VISIBLE_PARAMETER_TOWER.md), $\mathcal Uw=\mathbb F_p((t))$. Take any required diagonal visible parameter transcendental over Kw, and let H be the fine henselization of its field over K. The coarse and fine groups of H agree with those of K by the Gauss calculation and fine immediacy of henselization.

For each infinite binary support with first bit 1 form
$$
 r_\epsilon=\left[\sum_{n=1}^{j}\epsilon_n t^{-j!/n}\right].
$$
The value of the difference of two such elements with first differing bit n is exactly $-w(s)/n$. In a common valued algebraic closure use the equivalence relation $z\sim z'$ when $w(z-z')>-w(s)/n$ for **every standard** n. The displayed elements represent uncountably many distinct classes. Countably many classes meet $H^{\rm alg}$. Choose r in one of the others. For each algebraic root h there is now a standard n with $w(r-h)\le-w(s)/n$. A sufficiently late partial sum is strictly closer to r. This stronger cut condition is needed because the rational multiples $-w(s)/n$ need not be cofinal below zero in the full coarse group of the ultrapower.

Every finite list of rational tests on r has its coarse leading terms realized by one partial sum in K. Thus $H(r)w=Hw$ and $wH(r)=wH$; the fine group and residue also agree by composition. The fine henselization of $H(r)$ inside $\mathcal U$ is therefore an actual fine-immediate upper field over K. It contains the needed positive Hensel correction. The degree calculations, translation invariance and the guarded fixed-projection obstruction above use precisely this finite-list property and the indicated rational multiples of $w(s)$. They apply in this fine-immediate field, even though $\mathcal U/K$ itself need not be immediate. The explicit specialization and the positive-branch variant with a varying parameter apply in the same setting. Joint existential transfer of these witnesses is also consistent with $K\prec\mathcal U$. What fails in a genuine target model is the prescribed projection method.
