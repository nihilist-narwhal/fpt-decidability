# Recovering an independent coefficient in arbitrary dimension

Let K be the project's fine henselian defectless base in characteristic p, with p-basis t, terminal residue field 𝔽ₚ and a ℤ-group of values with v(t)=1. Let E/K be fine immediate and fine henselian, and w the coarsening by ℤ. Its induced residue valuation embeds the coarse residues compatibly in 𝔽ₚ((t)). Write k=𝔽ₚ(t), with trivial w. Let P=(U₁,…,Uᵣ) be coarse units with residues algebraically independent over Kw, allowing r=0. Let C/k(P) be finite separable and embedded over k(P) in E, with trivial w on C. Let V be a coarse unit whose residue is transcendental over M=(Kw)(P̄). Write

    yᵖ−y = b(F₀(z)+V zʲ)+c,       F₀ ∈ C[Z,Z⁻¹],       j ∈ ℤ

The constants belong to K with w(b)<0 and w(c)≥0. The conclusions concern finite fine-valued tests over K witnessed in K(C,V,z,y)ʰᵛ. In particular the coefficient coordinates can occur in the tests. Independent visible coefficients other than V may all occur in F₀, including through a finite separable system of algebraic relations over the independent parameters P.

Every unit-z branch transfers. For nonunit nonzero z a sufficient test is that, after setting aside the constant term, the extremal exponent in the direction of w(z) be prime to p. These two statements need no monomial roots for b and no separate curve-certificate hypothesis. Further tests below cover certain extremal exponents divisible by p. For two nonconstant terms, one with the independent coefficient, all nonzero exponents on the other term are covered without any restriction modulo p when the indicated monomial roots are available.

## One free scalar over a field of full coarse residue rank

Suppose B is a tuple of s coarse units with algebraically independent residues over Kw and the witness is in H(x)ʰᵛ, with H=K(B)ʰᵛ and one scalar x. Every finite fine-valued diagram witnessed there descends to K. For transcendental x match the leading terms of each finite list of nonzero univariate polynomials by H-elements using fine immediacy. Lower bounds on their differences preserve the selected leading terms. The closed-ball lemma places these tests in a finite fine-immediate algebraic extension of H. Over all finite lists the resulting ultraproduct embedding of H(x) extends to its fine henselization, so any finite witness there is realized in one such finite H-extension. For algebraic x that extension is already available. Adjoin B and the specialized finite witness to K. Ordinary and coarse residue transcendence degrees are both s, the lower bound supplied by the retained B and the upper bound by algebraicity. The full coarse rank theorem releases B and transfers the tests to K. The intermediate algebraic replacement can lie outside E. [One-scalar specialization](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md#a-surface-fiber-with-a-smooth-or-split-nodal-chart) · [Full rank theorem](LATER_PROOF_STRESS_TEST.md#4-a-positive-result-in-every-dimension-when-the-coarse-residue-sees-all-parameters)

Whenever P is retained, all of C belongs to the retained fine henselization. Take a primitive element over k(P). Its separable minimal equation and nonzero derivative at the actual root keep their residues under the w-trivial embedding. The residue of the root is separably algebraic over the retained coarse residue and is in 𝔽ₚ((t)). That residue field is t-adically henselian and dense there, so contains the root by approximation with Hensel's lemma. Coarse Hensel now gives the specified original root. This argument works for a tuple of separating parameters as well as on a curve. [Coefficient recovery on a visible curve](VISIBLE_COEFFICIENT_CURVE.md)

## The two unit charts

For z≠0 one can always recover

    V = (((yᵖ−y−c)/b)−F₀(z))/zʲ.

If z is a unit and z̄ is transcendental over M, take B=(P,z) and free scalar y. If z̄ is algebraic over M, the residues of C and z̄ are all algebraic over M, whereas V̄ is transcendental over their compositum. Thus the residue of F₀(z)+Vzʲ is transcendental over M, since z̄ʲ≠0. This sum is a unit. The equation forces y to have negative coarse value and p w(y)=w(b). Choose h∈K with w(h)=w(y) by immediacy, and put Y=y/h. Its residue satisfies

    Ȳᵖ = overline(b/hᵖ) (overline(F₀(z))+V̄ z̄ʲ).

The factor from K is a nonzero residue. Therefore Ȳ is transcendental over M, giving B=(P,Y) and free scalar z. The rational expression for V recovers the actual point in both charts. Its transcendence over M is the feature that prevents a cancellation between the independent coefficient and every other unit term.

## Nonunit z and the exposed exponent

Combine like powers in F₀(Z)+VZʲ. Every nonzero resulting coefficient is a coarse unit: in particular V cannot cancel an element of C upon reduction. For z≠0 choose a∈K with w(a)=w(z) and set Z=z/a. If Z̄ is transcendental over M, the first chart already works with B=(P,Z), also for this nonunit z. Thus assume Z̄ algebraic over M.

For the simple-root test retain P,V,y. Subtract the whole constant term of F₀(z)+Vzʲ, if present, from (yᵖ−y−c)/b. If any nonconstant term remains, let n be the unique exponent of smallest n w(z), and divide the resulting equation by aⁿ. All coefficients are integral in the normalized Laurent equation in Z. Its sole surviving nonconstant term on reduction is a nonzero coefficient times Z̄ⁿ, so its derivative is nonzero if p does not divide n. The complete right-hand target after subtraction and division is integral by the equation. Negative exponents pose no difficulty on the unit chart; clearing the denominator multiplies the derivative at the root by a unit. As in the preceding coefficient recovery, residual and coarse Hensel recover the actual Z. Now B=(P,V) and y is the free scalar. If only the constant term was present, y is algebraic over K(C,V). Taking its finite extension inside the given upper field leaves both ordinary and residue transcendence degrees r+1. Equivalently use B=(P,V), note that y lies in some finite immediate extension of its henselization, and append the free z using one-scalar specialization over that extension, retaining B at final descent.

At z=0 a Laurent expression is evaluated only if its reduced function is regular there. In that case its value is the constant term or zero and y is algebraic over K(C,V). The original point field already has full coarse rank by retaining P,V. This covers polynomial branches with z=0 as well as terms cancelled identically in the Laurent polynomial.

For two independent varying quintic coefficients, for example, take p=2 and F₀(Z)=Z+U₁ Z⁵, j=3. Both nonzero exposed exponents 1 and 5 are odd. Thus the *entire* affine family y²−y=b(z+Vz³+U₁z⁵)+c transfers at points with the stipulated residue independence. The same argument allows arbitrarily many visible coefficients, arbitrary interior exponents, or Laurent supports of any size with the two extremal nonzero exponents prime to p. Dependence such as V=U₁¹⁶ violates the residue-independence hypothesis.

## Additional nonunit charts when the exposed exponent is divisible by p

In this paragraph use the actual least-value term, *including* any constant term in the comparison, and write its exponent as n and coefficient as A. If the least product scale b aⁿ is integral, every term is integral and y is recovered by its simple monic equation over P,V,z. Here B=(P,V) and z is free. Suppose that scale is negative. At a nonzero nonunit z its least term is unique. If A contains V, it has form A₀+V with A₀∈C, allowing A₀=0. Normalization by h∈K of w(h)=w(y) now gives a transcendental Ȳ as in the unit chart, since (Ā₀+V̄)Z̄ⁿ is transcendental over M. This needs no coprimality of n and includes n=0.

There is a further exchange of visible parameters if A∈C, p divides n and ∂A/∂Uᵢ≠0 for one i. The derivatives on C are the unique extensions of the partial derivatives on k(P) over k. Choose B₀∈K with w(B₀)=w(b)/p. Such a scale exists here since p w(y)=w(b)+n w(z) and p divides n. Set T=y/(B₀ z^(n/p)) and β=b/B₀ᵖ. Then T is a unit and T̄ᵖ=β̄Ā. Write P₋ for P with Uᵢ omitted. The nonzero partial derivative makes C/k(P₋,A) finite separable by the differential criterion. In particular P̄₋,Ā are algebraically independent over Kw: Uᵢ is algebraic over k(P₋,A), and P̄ has the prescribed independence. Since V̄ is independent over the algebraic extension of M containing Ā and T̄, the tuple B=(P₋,T,V) has r+1 independent residues.

Use z as the free scalar, over K(B)ʰᵛ. To recover C, treat A and a primitive element W for C/k(P₋,A) as two unknowns and express the coefficients in their rational functions. All coefficient-field denominators are units at the actual residues. Divide the original equation by bzⁿ. In the right side only A survives, as every other term has larger coarse value; on the left y is already given by B₀ z^(n/p) T. Thus the reduced first equation has unit A-derivative and zero W-derivative. The second equation is the separable minimal relation of W over k(P₋,A), with unit W-derivative. The desired residual A is T̄ᵖ/β̄ and the desired W is separably algebraic over the resulting residue field. The density and residual Hensel argument places both residues in the retained field. The two-variable coarse Hensel lemma with this invertible triangular Jacobian recovers A,W and hence C and all original coordinates. This argument also works at exponent zero where the scale and unique-dominance assumptions hold.

## An unrestricted two-term family

Suppose F₀(Z)=A Zⁿ with A∈C nonzero and n any nonzero integer. Assume b is a signed monomial admitting the required iterated p-power roots in K. Then **every affine branch transfers for every integer j**, including when both exponents are multiples of p. On the torus, the induction allows equations

    yᵖ−y = β A zⁿ + b V zʲ + c

with β an iterated pth root of the original b, initially β=b. The previous zero-branch reasoning applies separately at the original z=0. For z≠0 normalize z=aZ as above, using a=1 for a unit z. If Z̄ is transcendental use it as the last visible scalar and use y as the free one. Otherwise let L=βaⁿ and N=baʲ. Proceed as follows.

- If both scales are integral, retain B=(P,V) and z as free. The monic equation recovers y.
- If w(N)≤w(L) and w(N)<0, divide the right side by N. Its residue is V̄Z̄ʲ plus an element algebraic over M, including at equality. This is transcendental. Normalize y by a lower-field scale to obtain a visible Y as before; the current equation recovers V rationally for any z≠0.
- In the remaining case w(L)<w(N) and w(L)<0. If p does not divide n, division by L gives the simple root in Z for retained P,V,y. If p divides n, then T=y/(β^(1/p)z^(n/p)) is a unit with T̄ᵖ=Ā. If a partial derivative of A is nonzero, the preceding exchange recovers C over B and z. The proof works with β on the A term and b on the V term, since the exact condition needed is w(L)<w(N).
- If all these partial derivatives vanish, t,P form a p-basis of C because C/k(P) is finite separable. Expand A uniquely in their monomials with exponents less than p over Cᵖ. The vanishing of all P-partials leaves only A=Σ tⁱ Aᵢᵖ for 0≤i<p. Since Ā is a pth power and 1,t,…,t^(p−1) are independent over the pth powers of 𝔽ₚ((t)), the residue embedding gives A=A₀ᵖ in C. Set g=β^(1/p)A₀ z^(n/p) and replace y by y−g. Its exact equation is

      (y−g)ᵖ−(y−g) = β^(1/p)A₀ z^(n/p) + b V zʲ + c.

  This change is rationally invertible over K(C,z). Replace n by n/p and repeat. Each such change reduces by one the p-adic order of the nonzero integer |n|. Thus at most ordₚ(|n|) changes are possible, for positive and negative n alike.

The last assertion concerns the independent coefficient V. Coincident scales of two or more other monomials after such changes can have a critical residual polynomial, so the two-term induction alone supplies no comparable all-exponent statement for arbitrary supports.
