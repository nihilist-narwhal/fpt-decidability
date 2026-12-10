# Positive parameter values in the rank-zero characteristic-two quintic

> **Later result.** Every witness on the separated positive tie now transfers under the lower curve input. The full calculation also handles the colliding roots below $B/40$. [Current results and remaining cases](QUINTIC_PROGRESS_CHECKPOINT.md)

Use the fine-immediate Hahn hypotheses and conditional two-generator transfer input of [the quintic test](RANK_ZERO_QUINTIC_TWISTS.md). Consider
$$
  \wp(y)=b(z+U^{16}z^3+z^5)+c,\qquad \wp(y)=y^2+y.
$$
Write B=−w(b)>0, w(c)≥0, and u=w(U)>0 finite. Assume compatible monomial roots of b for the indicated normalizations and K-scales at witness values. No transcendental coarse residue of U is assumed. For **u≥B/32** the actual point belongs to the fine henselization of a field on at most two scalars over K. Consequently all its finite coupled valued-field tests transfer under the stated input. At smaller u the calculations below give necessary conditions for surviving the indicated charts.

All shifts below use the exact rule that Y is replaced by Y+Q when Q² on the right is replaced by Q. A coarse-integral remainder R may be replaced by a constant c₀ in F₂[t,t⁻¹] matching its nonpositive t-adic residue digits (take zero if w(R)>0). The unique fine-positive or zero solution of wp(ε)=R−c₀ recovers the shift in the fine henselization once the arguments of R are recovered. In a dominance test, scale each nonzero variable by a K-monomial of its value and the equation by the least term value. A nonzero residue derivative in the unknown gives its actual lift in the fine henselization of the retained variables: the simple residue root is separably algebraic and belongs to their t-adically henselian residue field by density in F₂((t)). If all RHS terms are integral, the same test recovers Y by its monic Artin–Schreier equation.

## First translation

At nonzero w(z) the linear or quintic term uniquely leads inside the parentheses and has odd exponent. At a coarse unit with residue different from 1, the derivative is 1+z̄⁴≠0. In each case retain U,y. At z=0 the constant equation for y suffices. It remains to take h=z+1 with positive value v. If h=0, repeated square removal leaves the term b^(1/16)U+c and the coordinate recovery is immediate. For h≠0, expanding and removing square terms gives exactly

    wp(Y) = b h⁵ + b U¹⁶h³ + (b U¹⁶ + b^(1/2) U⁸ + b^(1/4))h
            + b^(1/16) U + c.                                           (1)

Indeed the starting terms besides h⁵ are h⁴ and U¹⁶(1+h+h²+h³). Peel b h⁴ twice, bU¹⁶h² once, and bU¹⁶ four times.

The cubic h-term is above bU¹⁶h. Among the three linear coefficients, the middle one has value (16u−B)/2 and is above at least one of the others. If u<3B/64 the uniquely lowest coefficient is bU¹⁶; if u>3B/64 it is b^(1/4). At equality these two may cancel. For u≥3B/64 and v<3B/16, h⁵ is strictly lowest in (1), including at equality: its value is below −B/16, the U-only term has value at least −B/64, and 4v<3B/4. Thus h is a simple residual unknown.

For the **closed rectangle** u≥3B/64, v≥3B/16, put

    U=b^(−3/64)X,      h=b^(−3/16)H,       D=b^(1/16).

Both X,H are coarse integral. Equation (1) becomes

    D[H⁵+(1+X¹⁶)H]+D^(1/4)X+c
        +D^(−5)X¹⁶H³ + D^(−1)X⁸H

on the right. The last two terms are coarse positive. After their correction, set V=1+X and T=H+V⁴. Then H⁵+V¹⁶H=T⁵+V⁴T⁴. Peel DV⁴T⁴ twice to obtain exactly

    wp(Y')=D T⁵+D^(1/4)(T+1)V+D^(1/4)+c.

When T≠1, retain T,Y' and solve linearly for V. At T=1, Y' satisfies a constant equation over K, and only V is free. Recover X,H and undo the preceding shifts. These identities include both valuation boundaries of the rectangle and impose no noncancellation condition on their leading coefficients.

For 0<u<3B/64 the only unhandled possibility from (1) has v=4u and residue h/U⁴ equal to 1. Indeed competition between the quintic and the lowest linear term requires 4v=16u. Their normalized h-derivative vanishes only when (h/U⁴)⁴ reduces to 1. Whenever the U-only term is minimal, its normalized U-derivative is nonzero, since the other potentially minimal terms have even U-exponents.

## Second translation and rectangle

Put S=h+U⁴ on that remaining branch, so w(S)>4u. Expansion of (1) and square removal give exactly

    wp(Y₁)=bS⁵+bU¹⁶S³+[bU²⁴+sqrt(b)(U¹⁰+U⁸)+b^(1/4)(U+1)]S
            +b^(1/4)U⁷+b^(1/8)U³+c.                                  (2)

In B/32≤u<3B/64, if w(S)<3B/16 the quintic is strictly lowest. The linear coefficients have value at least −B/4, the two U-only terms have value at least −B/32, and 2w(S)<16u excludes the cubic. Recover S by its odd exponent. In the complementary **closed rectangle** u≥B/32 and w(S)≥3B/16 (including S=0), put

    U=b^(−1/32)X,      S=b^(−3/16)H,       D=b^(1/16).

This time the exact right side of (2) is

    D[H⁵+(1+X⁸+X²⁴)H]+sqrt(D)(XH+X⁷+X³)+c
        +D^(−1)X¹⁶H³ + X¹⁰H.

Remove the last two terms by the digit correction, allowing a new c' in K integral for w. Define V=1+X²+X⁶=(1+X+X³)² and T=H+V. Since X V+X⁷+X³=X, two square removals (first DV T⁴, then sqrt(D)T²) give

    wp(Y₂)=D T⁵ + D^(1/4) T + sqrt(D) X(1+T+T²+X²T²)+c'.             (3)

When T is a unit, D T⁵ is uniquely dominant, with simple residue derivative in T. Retain X,Y₂. When T has positive value or is zero, retain T,Y₂, subtract the two pure T terms and c', and divide by sqrt(D). The result equals X(1+T+T²+X²T²), whose X-derivative reduces to 1. Recover X regardless of cancellation in the original equation. Since T is integral these cases exhaust the rectangle and prove the stated u≥B/32 result.

## Smaller parameters

For 0<u<B/32, the lowest linear coefficient in (2) is b U²⁴, the cubic is above that linear term since w(S)>4u, and the lower U-only term is b^(1/4)U⁷. A minimal U-only term gives a simple U-derivative. Otherwise a surviving point requires w(S)=6u and residue S/U⁶ equal to 1 by comparing the quintic and linear terms and their S-derivatives. Put T=S+U⁶. Exact expansion and square removal now give

    wp(Y₃)= bT⁵ + bU¹⁶T³ + sqrt(b) U³T²
            + [bU²⁸+sqrt(b)(U¹¹+U¹⁰+U⁸)+b^(1/4)(U+1)]T
            + sqrt(b) U¹⁷ + b^(1/4)U⁷ + b^(1/32)U+c.                 (4)

For 0<u<B/40 the linear and constant minima are bU²⁸T and sqrt(b)U¹⁷ in their respective groups. Both bU¹⁶T³ and sqrt(b)U³T² are above the lowest linear term (use w(T)>6u and u<B/40). When the constant is minimal its odd U-exponent gives a simple derivative. Otherwise surviving (4) requires w(T)=7u and residue T/U⁷ equal to 1. For B/40≤u<B/32 the weaker necessary restriction w(T)≥7B/40 follows because below that bound bT⁵ is strictly lowest: the linear coefficients have value at least −3B/10, the constants at least −3B/40, and the cubic and quadratic terms exceed the quintic using u≥B/40. The equations also handle zero values of S or T by their surviving constant terms when the relevant minimum is unique.

For reference, in the deeper case put z=1+U⁴+U⁶+U⁷(1+R), so w(R)>0. With D₀=R²+U(1+R) and M=1+U²+U³(1+R), direct expansion gives 1+U⁸z+z²=U¹⁴D₀ and z=M²+U⁶D₀. One Artin–Schreier shift therefore rewrites the original equation as

    wp(Y₄)= bU³⁴ D₀³ + sqrt(b) M U¹⁴D₀+c,       U=(D₀+R²)/(1+R).

The new cubic still carries the quadratic relation between its arguments. Transfer for every point in the remaining smaller-parameter cases is open in this calculation. The necessary equalities describe failures of the displayed leading-derivative tests and supply no counterexample to joint transfer.
