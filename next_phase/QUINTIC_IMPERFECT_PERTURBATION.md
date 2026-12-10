# Finite tests at the positive tie with imperfect coefficients

Work in the characteristic-two Hahn setup of the [positive tie witness](POSITIVE_QUINTIC_TIE_WITNESS.md), with E=𝔽₂((t))((s^ℚ)), canonical coarsening w, and the fine valuation v. We use the structural assumptions on K and the project's lower curve-transfer hypothesis. Write F(U,Z)=Z+U¹⁶Z³+Z⁵. All assertions concern fine-valued finite tests over K, even where coarse values are used to construct a chart.

## A finite-test version of approximation by powers

Suppose U,z are independent over K and y²+y=bF(U,z)+c. If there are points (U,zᵢ,yᵢ) whose finite diagrams transfer, and zᵢ tends to z at cofinally high coarse precision, it suffices that yᵢ be the branch at y. More explicitly, once w(b(F(U,zᵢ)−F(U,z)))>0 there is a unique ordinate with yᵢ−y coarse-small, obtained by Hensel. It tends to y as well. Every nonzero polynomial value in the tuple then has its fine value preserved eventually by continuity. All its polynomial identities persist because the defining Artin–Schreier polynomial is irreducible over K(U,z): a putative rational Artin–Schreier difference cannot have its odd pole order five at z=∞. Division by the monic defining relation leaves a remainder of degree at most one in y; any identity at the independent generic point has zero remainder identically. Thus every finite test of the original point transfers. By compactness the embedding of its valued point field into an elementary extension of K extends to the fine henselization. If U,z are dependent, the point field has transcendence degree at most one and the lower curve theorem already provides this conclusion through its guarded bivariate consequence.

For the specific approximants zᵢ=rᵢ⁸+aᵢ with aᵢ∈K, the transfer of their diagrams is a separate condition. Mere proximity says nothing about the Artin–Schreier class of b(F(U,rᵢ⁸+aᵢ)−F(U,rᵢ⁸)). An integral representative of that class with its shift in K(U,rᵢ)ʰᵛ suffices. Choose a lower constant matching the finitely many nonpositive t-digits of that representative, and use Hensel for the remaining fine-small error. The corrected exact equation at rᵢ⁸ reduces to the m=1 rational surface by three Frobenius lifts. The ordinate at rᵢ⁸+aᵢ and its finite tests are recovered because aᵢ and the shift are available. [Rational endpoint and perturbation criterion](RANK_ZERO_QUINTIC_TWISTS.md#what-an-exact-frobenius-lift-requires)

Here is a check for cofinal proximity itself. Write the unique t-basis expansion z=Σ_{j=0}⁷ tʲ zⱼ⁸ in E. The set E⁸+K approximates z to arbitrarily high w-value precisely when z₁,…,z₇ belong to the w-closure of K in E. Indeed each a∈K has the same expansion with all coordinates in K. For any such expansion the coarse value of the sum is the minimum coarse value of the terms: after scaling all roots by one of minimum value, the leading residues cannot cancel because 1,t,…,t⁷ are independent over the eighth powers of Ew. Necessity follows component by component. Conversely approximate the seven coordinates independently in K and take r=z₀. In particular, suppose there is a fixed precision beyond which all these approximants with this r have a recoverable integral representative as above. Cofinal approximation of the seven coordinates then suffices, without z itself being recoverable from U,r.

## An exact shift improves the precision margin

Let Z=r⁸, h=z−Z. The following identity holds without value assumptions. Write G=U⁸, d₀=1+GZ+Z², and

    g = √(bU¹⁶Z) h + √(bZ) h² + (bZ)^(1/4) h,
    A = b d₀² + √(bU¹⁶Z) + (bZ)^(1/4).

With the stated monomial roots of b these expressions are in K(U,r,h). Expanding the odd monomials yields

    b(F(U,Z+h)−F(U,Z)) − (g²+g) = A h + bU¹⁶h³ + b h⁵.

Indeed the quadratic and quartic coefficients before the shift are bU¹⁶Z and bZ, respectively. Thus it is sufficient for the three terms on the right to be integral, even if the unshifted difference has negative value.

At the specific tie take b=s⁻⁶⁴, w(U)=1 and let Z be the exact eighth-power pivot z₀′=λ⁸+s¹²V₀ of the linked construction. Its d₀=s¹²V₀(U⁸+s¹²V₀) has value 20. The first and second summands defining A have value −24 and the same leading coefficient 1. The last summand has value −16. Therefore w(A)>−24, including the possibility A=0. Any h of value strictly greater than max(−w(A),16,64/5) gives a positive-value shifted error. This condition allows some perturbations of value strictly less than 24. In this interval the original quadratic term has value −48+2w(h)<0 and is the unique least term: the original linear term has value −24+w(h), the cubic and quintic have positive value, and the quartic has positive value. Thus this gain uses the equation modulo Artin–Schreier differences.

For example one can choose w(h) in this interval and h=t s^α ξ⁸ with α=w(h) and ξ a unit in the coarse completion of K. Approximate ξ by K-units of sufficiently high precision. The resulting aᵢ=t s^α ξᵢ⁸ all have the same value α and satisfy the shifted criterion. The finite-test approximation argument applies at this pivot even if ξ is transcendental over K and the original perturbation was not known to be recoverable from U,r. Both choices of ordinate differ by a lower constant and transfer.

## A bounded-cut point outside the cofinal approximation criterion

The same margin produces a rank-zero point where no translate a+r′⁸, even allowing arbitrary a∈K and arbitrary r′∈E, lies within coarse precision 24 of z. Nonetheless every finite diagram descends by specialization along a bounded cut.

Use the countable lower K and the exact pivot Z, U, r and c of the preceding witness. Choose its ordinate y₀ with y₀²+y₀=bF(U,Z)+c, and put L=K(U,r,y₀)ʰᵛ within E. This is countable. Every finite diagram in L already transfers under the lower curve hypothesis: the exact Frobenius lifts include r in the final m=1 point field, which is rational on its main chart and has at most one free scalar on the exceptional loci. Also L has residue transcendence degree zero over Kw. The construction of the pivot gives this for K(U,Z); r and y₀ are algebraic over that field.

Choose a rational α with max(−w(A),16,64/5)<α<24, and a rational C₀ with 0<C₀<(24−α)/8. In the perfect Hahn subfield 𝔽₂((s^ℚ)) choose a unit χ of leading coefficient 1, with positive binary exponents strictly increasing to C₀, such that

    w(χ−d)<C₀  for every d algebraic over L in a common valued closure.

There are uncountably many infinite choices on a fixed increasing sequence, pairwise separated below C₀. Each algebraic d rules out at most one choice and there are only countably many. The finite prefixes χₙ belong to K. They eventually approach χ more closely than every member of any finite set of roots algebraic over L.

Set h=t s^α χ⁸ and z=Z+h. The shifted error has positive coarse value, so Hensel gives a coarse-small η with η²+η=A h+bU¹⁶h³+b h⁵. Put y=y₀+g+η. Then the original quintic holds exactly and all coordinates are in L(χ)ʰᵛ. The deep positive tie and its failed derivative persist because α>16>12, so the leading V₀ in (z−λ⁸)/s¹² is unchanged. The two original coordinates U,z are algebraically independent: U was transcendental and χ is transcendental over L containing U,Z. The residue rank stays zero: factoring over the algebraic closure shows that substituting a sufficiently late χₙ matches the coarse leading terms of any finite list of nonzero rational functions over L at χ. Thus L(χ)w=Lw, and henselization changes residue transcendence degree by zero.

For every a∈K and r′∈E the t-basis component with index 1 gives the bound

    w(z−a−r′⁸) ≤ α+8w(χ−a₁/s^(α/8)) < α+8 C₀ <24,

where a₁∈K is the root coefficient of t in a. This obstructs cofinal approximation by *any* translates in this metric. It makes no assertion that a quantifier-free guard over K logically excludes every moving-parameter solution on such a chart.

Finite tests of this very point still transfer. The substitutions χ↦χₙ match the coarse leading terms just proved, and hence preserve the fine values as well. They give a valued embedding of L(χ) over L into an ultrapower of L. Henselianity extends it to L(χ)ʰᵛ. Łoś gives each finite diagram in L, where the pivot already transfers. This last argument requires neither cofinal approximation to χ nor recovering z from U,r. The countable root-avoidance choice is the positive hypothesis that makes specialization in L possible. An arbitrary bounded cut over an intermediate henselization can be of algebraic type and is outside this proof.
