# A single Frobenius shift can resolve a shared factor

Under the hypotheses of the [toric chart](REPEATED_FACE_TORIC_DECREASE.md), the common factor g=gcd(d,q) can often be removed even if the new outside exponent rg does not divide q/g. The key point is that **one pth root suffices** when the shifted term lies above the competing lower term. In an explicit example the center has a square root but has no fourth root in the retained henselization.

## Partial common factors: no divisibility of the new outside exponent is needed

Write the equation as

    wp(Y)=a Aᵐ[A^(qk)+(1+AᵈW)V^q]^r+bV+c,
    a=s^(−M),    b=s^(−N),    L=M−N>0,    N≥2L.

Here q,r>1 are powers of p, p divides k, p does not divide m, W is a rational unit at A=0 over a perfect coefficient subfield of K, and c is coarse integral. Coordinates have positive coarse values. Suppose 1<g=gcd(d,q)<q and W=W₁^g exactly, with W₁ rational and a unit at zero. Set Q=q/g, D=d/g, P=rg, e=m+QkP and n=e+DP. Thus p divides Q and P, and p does not divide D. Exact Frobenius extraction gives

    wp(Y)=a Aᵐ[A^(Qk)+(1+AᴰW₁)V^Q]^P+bV+c.

The first comparisons of the toric chart apply with Q,P,D. They require only Q,P≥p and the initial units. Briefly, after the possible first failure set G=1+V/A^k. With t=w(A), v=w(G), moving the pure terms to the ordinate side gives a simple G pivot if (e−k)t+(QP−1)v≥L. Otherwise the candidate primary powers in A are e and e+DP, both congruent to m. Their normalized A derivative suffices unless Qv=Dt and the residue of G^Q/A^D is W₁(0). Here kt<L/3, v<L/3, and the removed pth root of −bA^k, of value (−N+kt)/p, lies strictly above −N+kt+v. The zero-coordinate cases recover by the same rational relations as in the original chart.

On the continuing ray choose integers i,j with Qi−Dj=1 and 1≤j<Q. Set

    R=Aⁱ/Gʲ,    S=G^Q/Aᴰ,    A=R^Q Sʲ,    G=Rᴰ Sⁱ,
    B₁=1+AᴰW₁,                Z=−W₁+B₁S.

Here w(R)=t/Q>0, S is a unit, and Z has positive value or vanishes. The equation Z=0 has a root S₀ over the fine henselization of K(R) selected by the residue W₁(0). Its residue derivative in S is one. Moreover **S₀ is a pth power in this henselization**. Take pth roots of the coefficients, replace R^Q by R^(Q/p), and solve the resulting equation for the pth root of S₀ by simple reduction. Coefficient denominators are units at zero. Write S^(jn)=S₀^(jn)+Z J, where J is the quotient of the two divided differences in S for S^(jn) and for Z. Its denominator reduces to one, and its numerator to jn W₁(0)^(jn−1), nonzero because Dj≡−1 modulo p and n≡m.

The upper term a R^(Qn)S^(jn) Z^P therefore splits as

    a R^(Qn) S₀^(jn) Z^P + a R^(Qn) J Z^(P+1).

Replace the first summand by its pth root via an exact AS shift. No further root of S₀ is used. The difference between the weight of the replacement and the weight of the lower mixed term b R^(Qk+D) S^(jk+i) is

    N−M/p + (Qn/p−Qk−D)w(R) + (P/p)w(Z) > 0.

Indeed N−M/p≥(N−L)/2>0 and Qn/p−Qk−D=(Qm/p)+(QP/p−1)(Qk+D)>0. At Z=0 retain R and the ordinate. Otherwise, if the surviving upper term leads or ties, the scaled Z has simple derivative with exponent P+1. If the lower term leads strictly, the scaled R has simple derivative since Qk+D is prime to p. The equations defining S, S₀ and the selected pth root have simple reduction and constant residual roots relative to these normalized inputs. The lower term is independent of normalized Z in reduction. All remaining shifted terms are regular and strictly higher on the relevant normalized chart. Thus the two retained scalars recover the original point in their fine henselization even for P>Q.

## A point where the higher root is actually missing

Take p=2, q=r=4, k=d=2, m=1, W=1, M=300 and N=200. Then Q=2, D=1 and P=8. Choose R,S with w(R)=1, w(S)=0 and S of residue one, and use A=R²S, G=RS, V=A²(G−1). Both initial cancellations are realized when S−1 has strictly positive value; Z=−1+(1+A)S does too. The comparison in the preceding proof is strict since (e−k)t+(QP−1)v=31·2+15=77<100.

The center has the exact equation S₀=1+R²S₀². If R is transcendental over K, differentiation with respect to R extends to the separable algebraic fine henselization of K(R). There S₀'=0 and √S₀=1+R S₀ has derivative S₀≠0. Hence **S₀ is not a fourth power** in this field and in particular is not an eighth power. The successful local calculation genuinely uses less than an eighth root.

Such points exist with both transcendence directions hidden. Work in the countable elementary Hahn setup and choose two independent [bounded-cut series](HOSTILE_WILD_SURFACE.md#the-curve-and-its-witness) r₁,r₂ of value −1 in E₀=𝔽₂((s^ℚ)), successively over K and the fine henselization of K(r₁). Take R=s(1+s²r₁) and S=1+s(1+s²r₂). These choices give K(R,S) transcendence degree two and coarse residue transcendence degree zero over K by the partial-sum argument. The RHS without c is in E₀. Choose c∈𝔽₂ cancelling its coefficient at s⁰. For the negative part an AS preimage is the sum of its successive inverse Frobenius powers; for the positive part sum its successive forward Frobenius iterates starting with the positive part itself. These Hahn sums are defined because below any fixed negative threshold only finitely many scaled negative supports occur, and similarly below any fixed positive upper bound for the positive supports. This supplies an actual Y in E₀. The rational coordinate changes recover R,S from A,V; adjoining the algebraic Y leaves the stated transcendence degrees unchanged.

## When all of q divides d

Let g=q, P=rq, D=d/q, W=W₁^q, B₁=1+AᴰW₁, ℓ=k+D, and n=m+ℓP. The extracted inside exponent is now one. Away from the continuing tie the original first comparisons still work with the extracted exponents 1 and P: their product is P=rq≥4, e−k=m+(P−1)k≥1+3k, and the normalized A exponents are prime to p. On the remaining tie G/Aᴰ is a unit and

    Z=−W₁+B₁G/Aᴰ

has positive value. When Z=0 the defining relations give V over A. For Z≠0 one has the exact model

    wp(Y)=aAⁿZ^P + b A^ℓ Z/B₁ + b A^ℓ W₁/B₁ − b A^k +c.           (1)

1. **D divisible by p, W₁ a pth-power rational function.** Both pure lower terms in (1) are exact pth powers up to sign. If the linear term leads or ties among the Z-dependent terms, retain A and recover Z. Otherwise, putting z=w(Z), one has (n−ℓ)t+(P−1)z<L and therefore ℓt+z<L/(P−1)≤L/3. The pth roots of both pure terms have value at least −N/p, strictly above the linear term. After these two AS shifts the upper term leads uniquely and recovers normalized A by n≡m modulo p. In particular (1) closes when p=q=r=k=2, d=8 and W=1, even though Q=1 and the new outside exponent is four.
2. **D and m different and nonzero modulo p.** Here p≥3, W₁ may be any rational unit. Peel −bA^k as before. Its replacement is above bA^ℓ on this continuing ray by the first comparison with v=Dt. The linear term in Z is above the pure bA^ℓW₁/B₁. A unique upper or pure minimum gives a simple A-derivative. At their tie, over the fine henselization of the field generated by Z and the shifted Y, the residual equation for normalized A has the form uXⁿ+vX^ℓ−c₀, with u,v nonzero. At a nonzero critical root its derivative has a simple zero since n, ℓ and n−ℓ are all prime to p. Thus the root has multiplicity two, strictly below p. The actual residue belongs to the residue field of the fine henselization by the simple-root observation applied to the derivative. Isolating this residual factor bounds the local extension degree by two. For a nonmonic polynomial after clearing unit denominators, invert the difference of X from a residue scalar at which the reduction is nonzero; the inverted polynomial then has unit leading coefficient. Hensel factorization gives the same bound. Any finite extension generated inside E over the fine henselian retained field is fine immediate and has p-power degree, so the degree is one.
3. **D≡m modulo p.** At a stalled tie in the preceding test, the constant c₀ in that residual equation vanishes. The nonzero root multiplicity is exactly h=p^ord_p(n−ℓ). Its hth power is separably algebraic in the coarse residue and therefore is in the residue field of the retained fine henselization. Hensel factorization of the block X^h−α at that hth power α bounds the local degree by h. In particular h<P when ord_p(m−ℓ)<ord_p(P), with ord_p(0)=∞. This bound alone can still allow a nontrivial immediate extension of degree p. It gives neither a further chart nor a failure of guarded transfer.

## A second center on part of the saturated tie

In case 3 suppose W₁=1 and h<P. Set B=(n−ℓ)/h, C=P/h. Thus B is prime to p, C is divisible by p, and ℓ is prime to p. Let

    U = 1 + (a/b)^(1/h) A^B Z^C.

The stalled tie forces w(U)>0 or U=0. Indeed the two leading coefficients then sum to zero and (U−1)^h is their ratio before reduction. Write t=w(A), z=w(Z). Their tie gives (n−ℓ)t+Pz=L, hence ℓt+z<L/(P−1). The earlier replacement for −bA^k still lies strictly above the mixed lower term bA^ℓ Z/(1+Aᴰ).

There is a root A₀ selected by the actual normalized residue of A of

    A₀^B = −(b/a)^(1/h) Z^(−C)

in the fine henselization of K(Z). Its normalized equation is separable with unit derivative, so the project's separable-residue observation and Hensel lifting apply. Moreover A₀ is a pth power there: its Bth power is a pth power and B is coprime to p, so Bézout's identity supplies the root. If U=0 this already recovers A. Otherwise put u=w(U), and let H=A/A₀. It is the unique root reducing to one of H^B=1−U. Thus H^ℓ=1+UJ with J a unit reducing to −ℓ/B. Set F(A)=A^(ℓ+D)/(1+Aᴰ). Exact substitution into (1) gives

    wp(Y)=b A^ℓ U^h + b A^ℓ Z/(1+Aᴰ) − b F(A) − b A^k + c.

Split its first summand at A₀ and subtract the center from F. The terms bA₀^ℓ U^h, −bF(A₀) and −bA^k are pth powers. After AS shifts each has replacement weight at least −N/p, strictly higher than −N+ℓt+z by the tie bound. The remaining terms are

    b A₀^ℓ J U^(h+1),       b A^ℓ Z/(1+Aᴰ),       −b [F(A)−F(A₀)].

The last difference is A₀^(ℓ+D) U times an integral rational function of H,A₀,J and the unit inverse denominators; its normalized coefficient reduces to −(ℓ+D)/B, possibly zero. This follows by dividing the exact difference in H by H−1, using (H−1)/U of residue −1/B.

**This closes every such point with z≤Dt+u.** The last term has weight at least that of the mixed term. If the first leads strictly, its normalized U derivative is simple since h+1 is prime to p. Otherwise the mixed term is minimal. Hold U and the shifted ordinate and vary normalized Z. The normalized A₀ equation has zero Z derivative because p divides C. The residue of H is one, and the leading coefficients of the two divided differences above are constants. Consequently only the mixed term contributes a Z derivative, including at equality with either other term. These simple systems recover the full tuple. For W₁=1 and h<P the remaining sector of this test is therefore z>Dt+u. General rational W₁ has additional coefficient terms; no conclusion for that larger sector or the case h≥P follows from this calculation.

Both sides of this last inequality contain actual hidden points of the **same equation** in characteristic two. Take q=r=k=d=2, m=1, W=1, L=26, N=52, M=78 and c=0. Thus D=1, P=4, ℓ=3, n=13, h=2, B=5 and C=2. In the Hahn construction above take j=1 or 2 and put

    A=s(1+s⁸r₁),       Z=s⁴(1+sʲ+s⁸r₂)+εs⁴⁹,
    G=A(Z+1)/(1+A),    V=A²(G−1).

Then t=1, z=4 and U=1+s⁻¹³A⁵Z² has leading term s^(2j). The first comparison is strict, 7t+3w(G)=10<26, and the two leading saturated terms have the same value with zero residual sum. For j=2 the new pivot applies; for j=1 the inequality it uses fails. Choose ε∈𝔽₂ to make the constant coefficient of (1) zero: adding s⁴⁹ to Z adds a term of value zero and residue one from bA³Z/(1+A), and a term of strictly positive value from aA¹³Z⁴. The Hahn AS construction now supplies Y with c=0 in both cases. The two independent bounded-cut directions stay hidden by the invertible changes from A,Z to A,V. The second point only tests the stated coordinate rule.

## Coefficients and guard scope

The first theorem and case 1 also permit several retained coefficient parameters. For example take W₁=F(A,P₁ᵖ,…,Pⱼᵖ) in the first theorem, or W₁=F(Aᵖ,P₁ᵖ,…,Pⱼᵖ) in case 1. Assume integral Pᵢ and a rational presentation regular with unit numerator and denominator at the chosen residual coefficient point. The pth-root equation for the first theorem is then defined over the retained parameters, including when none contributes residue transcendence. Case 1 has the displayed exact power. These conclusions reduce by one scalar, and imply transfer at the higher arity only given the corresponding lower-arity input.

A different exit releases a coefficient variable. More generally let W=W₁^h for an exact common p-power divisor h of d and q, allowing h=1. Use the full extracted bracket

    T=A^((q/h)k)+(1+A^(d/h) W₁) V^(q/h).

Keep T,A,Y and all coefficient variables except Pᵢ. The original equation gives V=(wp(Y)−c−aAᵐT^(rh))/b. At A,V≠0 the bracket then determines W₁ exactly. If the actual Pᵢ is a simple normalized residue root of its defining rational equation for W₁, henselian lifting recovers it. This includes non-power coefficients such as W₁=1+P₁ᵖ+P₂(1+P₃)+A with all Pᵢ of positive coarse value, solving for P₂. This example allows three varying coefficient directions without extracting their roots. At zero input coordinates the vanishing equation gives the usual one-coordinate reduction.

One can also replace an exact W₁^g by W₁^g+ΔW where the resulting difference in the RHS, aA^(m+dr)(ΔW)^r V^(qr), has positive coarse value on the given region. It has a unique positive AS preimage in the fine henselization of the full input field. Translation by that element identifies the two equations at the same inputs and recovers the original tuple once those inputs are recovered. Without an exact power, a sufficiently small perturbation, or a separable coefficient exit, the common factor of the initial exponents alone does not provide these lifts. The local-degree bound in case 3 isolates one surviving question even for exact power coefficients.

[Exact characteristic-p algebra checks](scripts/toric_shared_factor_checks.py)
