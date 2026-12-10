# A mixed-exponent branch whose contact order rises from six to nine

In characteristic three, an Artin–Schreier shift followed by rescaling can increase the order of a repeated root when the coefficient immediately after the leading term vanishes. The next expansion in this example has a nonzero adjacent coefficient, so the [prepared-contact theorem](PREPARED_CONTACT_DESCENT.md) transfers the branch.

## The exact change of chart

Use the monomial setup of the prepared-contact theorem, with w(s)=1 and visible unit U whose residue is transcendental over Kw. Write wp(y)=y³−y. Start with

    wp(y)=s^(−27)(−U²⁷ h⁶+h¹¹).

At h=0 the order is six, and the coefficient of h⁷ vanishes. Put A=−U⁹, h=s²T and Y=y−s^(−9)A h². Since A³=−U²⁷, subtracting wp(s^(−9)A h²) gives exactly

    wp(Y)=s^(−27)h¹¹+s^(−9)A h²
         =s^(−5)(T¹¹−U⁹T²)
         =s^(−5)T²(T−U)⁹.

The two terms in the middle expression have equal value when T is a unit. At the unit residue T̄=Ū the balanced polynomial has a root of order **nine**. With Δ=T−U the new equation reads

    wp(Y)=s^(−5) Δ⁹ (U²+2UΔ+Δ²).

Both U² and 2U are units. Thus every branch on this chart with w(Δ)>0 meets the prepared-contact hypotheses at order nine. Its finite mixed tests transfer under the lower curve hypothesis. The changes h=s²T and y=Y+s^(−9)A h² recover the original variables exactly.

## A point with negative value after the cancellation

For an explicit witness work in the [Hahn field setup](HOSTILE_WILD_SURFACE.md#the-curve-and-its-witness) with p=3. Choose a diagonal unit λ transcendental over Kw and a Hahn series r of value −1 with the bounded-cut property there over K(λ) with its fine henselization. Put

    D=1+s²r,       Δ=s^(1/3)D,       Y=s^(−2/3)λ².
    T²=(λ⁶−s^(4/3)λ²)/D⁹,            U=T−Δ.

The equation defining T has the simple residue root λ³, which selects T in E by coarse Hensel. Thus w(T)=w(U)=0, Ū=λ³ is transcendental over Kw, and w(Δ)=1/3. Direct substitution gives

    s^(−5)T²Δ⁹=s^(−2)λ⁶−s^(−2/3)λ²=wp(Y).

In particular the new target still has value −2. Before the shift and rescaling the two original terms had values −15 and −5. This realizes the jump at an actual point on the surface. The witness field contains λ² and r, recovered from Y and Δ. It is algebraic over K(λ²,r) since T satisfies the displayed quadratic. The bounded-cut construction gives transcendence degree two over K and coarse residue transcendence degree one.

## What still needs an argument

For a more general expansion with first exponents n and n+k, suppose an Artin–Schreier shift replaces the leading power by n/q, with q>1 a power of p. On the balanced scale h=eV, w(V)=0, one has w(b e^(n+k))=w(b^(1/q)e^(n/q)), with w(b)<0 and w(e)>0. A further term at exponent n+k+g with a coarse-unit coefficient then has nonnegative value exactly when g(q−1)≥k. Indeed its value after eliminating w(b) is (g−k/(q−1))w(e). For k=1 every further exponent meets this bound. A wide gap can leave several higher terms at negative value, and coefficients carried by different value scales change the test again.

The example rules out a decrease of the raw contact order at every step for arbitrary mixtures. It does not produce a counterexample to transfer. A general proof still needs to control all terms that survive the balancing, or find a different projection or finite-test specialization when these terms prevent a prepared chart.
