# Primary-source check: the purely transcendental input

Source: D. Popescu, *Pure transcendental, immediate valuation ring extensions as limits of smooth algebras*, uploaded arXiv:2206.00472v9, LaTeX source psrf.tex. This note checks the version supplied in this conversation. It makes no assertion about a later correction or another version. [arXiv v9](https://arxiv.org/html/2206.00472v9)

## What the text says

Theorem 4 (source label T3) assumes an immediate extension V ⊂ V' of valuation rings containing a field, with fraction field K'=K(x) for an algebraically independent system x over K. It states that V' is a filtered union of smooth V-subalgebras. The hypotheses allow one generator, arbitrary characteristic, and a base which has defect. The proof in the finite-tuple case iterates the one-generator theorem (label key) over the intermediate valuation rings V' ∩ K(x₁,…,xᵢ). The later corollary with label C2 expressly claims polynomial solution descent over a henselian base. Theorem 6 (label T4) allows arbitrary immediate extensions, but concludes a union of complete-intersection subalgebras. Smooth lifting at a residue point does not follow from that conclusion.

Thus the project had read the **statement** of Theorem 4 in the right generality. The [independent-witness reduction](PURE_TRANSCENDENTAL_INPUT_SCOPE.md) explains its strength. The following test finds a conflict with the statement as written and with an explicit intermediate assertion. It should receive independent mathematical review before attribution outside this project.

## Counterexample to the unrestricted smoothness statement

Fix a prime p, let Γ=Z[1/p], and work in the Hahn field H=F_p((s^Γ)) with v(s)=1. The union D of F_p((s^(1/pⁿ))) for standard n≥0 is henselian: any simple-root lifting problem with finitely many inputs is contained in one of the henselian stages. Inside D take K to be a henselization of the countable field ∪ₙ F_p(s^(1/pⁿ)) with the indicated valuation. It is countable (algebraic over a countable field), henselian, has value group Γ and residue F_p. Every element of K has its Hahn support on a single bounded-denominator grid, since K ⊂ D.

The Hahn series z=Σ_{i≥1}s^(−1/pⁱ) exists: its support is well ordered. Frobenius gives zᵖ−z=s⁻¹. Every root is z+j with j∈F_p, and none belongs to D because the negative exponents have unbounded denominators. Choose η in s F_p[[s]] transcendental over K, possible by uncountability. Set b=z+η. This b is transcendental over K since z is algebraic over K. The valued extension K ⊂ K(b) is immediate: both are subfields of H and K already has H's full value group and residue field. Write V,V' for their valuation rings.

Consider the single affine equation over V

    Uᵖ − s^(p−1)U − s^(p−1) = s^(p+1) W.

It has a V'-point: take U=sb (integral since v(b)=−1/p) and W=(bᵖ−b−s⁻¹)/s. This W belongs to K(b) by the formula, and is integral since the numerator equals ηᵖ−η, of value at least 1.

Suppose it had a V-point. For b₀=U/s∈K we would have b₀ᵖ−b₀−s⁻¹=sW in the maximal ideal. The equation dᵖ−d=−sW has a simple zero on reduction, so henselianity gives d∈V and b₀+d is a root of Xᵖ−X=s⁻¹ in K. This contradicts the supports above.

If V' were a filtered union of smooth V-subalgebras, one smooth subalgebra would contain both coordinates of the V'-point. Reduction gives it an F_p-point since the extension is immediate, and smooth henselian lifting gives it a V-point. Evaluating U,W there contradicts the preceding paragraph. If smooth localizations are understood essentially locally, one can work in a smooth neighborhood of the residue point; elements outside its residue prime map to units on a lift. The same counterexample directly contradicts the solution-descent corollary C2.

## Check against a concrete step of the proof

The corollary labeled co is used in the lemma labeled 1. Its input is a pseudo-convergent sequence in V without a pseudo-limit in K, a pseudo-limit y outside K, and a polynomial g∈V[Y]. After replacing Y with a normalized variable Yⱼ=(Y−vⱼ)/(vⱼ₊₁−vⱼ), it requires eventually a nonzero linear coefficient with every higher coefficient in that linear coefficient times the maximal ideal, for either g or Yg.

Take zⱼ=Σ_{i=1}ʲs^(−1/pⁱ), vⱼ=1+s zⱼ, y=1+s b, and dⱼ=vⱼ₊₁−vⱼ. These are the required integral centers and y is a transcendental unit of V'. The values v(y−vⱼ)=v(dⱼ)=1−1/p^(j+1) strictly increase. A pseudo-limit in K would agree with 1+sz at all exponents 1−1/pⁱ, contradicting membership in a single bounded-denominator grid. More explicitly, disagreement at any such exponent (or earlier) forces v(c−vⱼ) below v(dⱼ) for all sufficiently large j.

Set g(Y)=(Y−1)ᵖ−s^(p−1)(Y−1)−s^(p−1). Then g(vⱼ)=−s^(p−1/pʲ) and exactly

    g(vⱼ+dⱼT) = g(vⱼ) − s^(p−1)dⱼ T + dⱼᵖ Tᵖ.

The coefficient of Tᵖ has value p−1/pʲ, strictly **below** the linear value p−1/p^(j+1), for every j≥1. Multiplying by vⱼ+dⱼT does not help: the linear coefficient has the same value since vⱼ is a unit and v(g(vⱼ))>p−1. For p>2 the degree-p coefficient is vⱼdⱼᵖ, of the same smaller value; for p=2 it is dⱼ²(vⱼ−s), again with unit multiplier. As yⱼ is transcendental, equality of polynomial evaluations at yⱼ forces polynomial identity. No alternative polynomial with the claimed coefficient dominance exists. The example tests both branches of the corollary with the variables and normalizations of the supplied text.

## Relevance to the decision problem

K(z)/K above is a proper finite immediate Artin–Schreier extension, so this base is **not defectless**, and Γ has no least positive element. The example does not refute transfer for the project's fields. It does prevent us from invoking this unrestricted theorem as a proof for them. One-generator transfer over an algebraically maximal immediate base has a separate approximation argument. An iteration would require new control of the intermediate fields: [they need not inherit defectlessness](NONSTANDARD_PRECISION_AND_BILINEAR_TRANSFER.md#checking-whether-the-intermediate-field-could-inherit-defectlessness). A proof tailored to defectless initial bases in the project's elementary class, for arbitrary independent tuples, would close the immediate step by [the congruence perturbation argument](PURE_TRANSCENDENTAL_INPUT_SCOPE.md). No such proof follows here from Theorem 6 or from full absolute RoS.

[Exact coefficient checks](scripts/popescu_v9_coefficients.py)

## Testing the induction after starting from a defectless base

The one-generator counterexample above starts with a defective field. Here is a distinct test inside precisely the sort of **tower** used in the proof of Theorem 4. Write v for the fine valuation and w for its Z-coarsening. In a Run 36 pair with two algebraically independent coarsened residues λ,μ in l over k and nontrivial w, choose fine-unit lifts u,v₀ of these residues, after multiplying λ,μ by integral powers of t to make their residual t-adic values zero. Fix s in K with w(s)>0. Put

    x = uᵖ + s v₀,       F₀ = K(x),       F₁=F₀(u).

Then K ⊂ F₀ ⊂ F₁ consists of purely transcendental one-generator extensions, and both steps are immediate for the fine valuation. Indeed u,v₀ are algebraically independent by residue independence and v₀=(x−uᵖ)/s. But F₀w=k(λᵖ): the residue of x is transcendental, so coefficientwise Gauss valuation computes the residue of every rational function in x.

Over the fine valuation ring of F₀ consider Uᵖ−x=sW. The fine valuation ring of F₁ has the solution (u,−v₀). There is no solution in the fine henselization of F₀. To check this last point, first henselize F₀ for w (an immediate extension) and pass to its strict henselization for w, with separably closed residue k(λᵖ)^sep. Extend the induced residue valuation to this field. The composite valuation is henselian since both component valuations are henselian, so this field contains a valued copy of the fine henselization of F₀. Any fine-integral solution in that henselization would reduce at w to a pth root of λᵖ in k(λᵖ)^sep, impossible because λ is transcendental over k and λ∉k(λᵖ). This proves that the *second map of valuation rings* cannot be ind-smooth: a smooth factor through the larger ring would have the common fine-residue point, hence a lift over the smaller henselization. It does not establish failure of ind-smoothness of the composite map from K.

One can also see the exact coefficient issue directly in this tower. Take successive nonzero t-digit prefixes cⱼ of λ as centers for u; choose the prefixes to include the constant digit. Their fine errors δⱼ=v(u−cⱼ)=v(cⱼ₊₁−cⱼ) are positive standard integers tending to infinity. A pseudo-limit in F₀ would have w-residue λ, which is impossible. For g(Y)=Yᵖ−x one has v(g(cⱼ))=pδⱼ since w(sv₀)>0. In the normalized variable g has no linear term at all. For Yg the linear coefficient has value (p+1)δⱼ and the degree-p coefficient has value pδⱼ (cⱼ is a unit). Hence neither alternative of corollary co holds in this intermediate step.

For a concrete existence check permitting even an **elementary initial pair**, take the Hahn field E=F_p((t))((s^Q)), with its series valuation w and its composite with the t-adic valuation on the coefficients. The fine value group is Q lex Z and the fine residue field is F_p. The full Hahn field is maximally complete for w, hence henselian defectless; the discrete complete residue field is defectless, so their composite is defectless as well. The p-basis is t by splitting coefficients and dividing exponents in Q by p. In the language naming v,w and t choose a countable elementary subfield K containing representatives of every value in the countable fine group. The pair is fine-immediate, and Kw is countable while Ew=F_p((t)) has uncountable transcendence degree over Kw. Thus λ,μ as above exist. This example tests the proof of smoothness in intermediate fields even when K≺E guarantees solution descent at the original base. No elementary equivalence of this Hahn field with the project's target is being assumed.

The missing ingredient for the target is therefore a genuinely **composite** transfer argument, or a choice of witnesses with controlled intermediate extensions. Merely imposing defectlessness at the initial base while repeating the paper's one-generator argument at the intermediate base does not repair the proof.

## A replacement criterion and a successful change of generators

Let K be henselian, K(b)/K immediate and b transcendental. Use an extension of the valuation to an algebraic closure. The following root-distance criterion characterizes the one-generator situation:

    For each z algebraic over K, some c∈K satisfies v(b−c)>v(b−z).

If it holds, choose one c that works simultaneously for all roots of all numerators and denominators of any finite set of nonzero integral fractions P(b)/Q(b), and choose d∈K with v(d)=v(b−c). With U=(b−c)/d, each Q(c+dU)/Q(c) is 1 plus a polynomial with coefficients in the maximal ideal and zero constant term: factor over the splitting field and use v(d)>v(c−z) for each root. The same holds for each P. Every P(c)/Q(c) is integral because its value equals the original value. Localizing V[U] at the product of the finitely many normalized denominators gives a smooth V-subalgebra of V' containing all the chosen fractions. U is transcendental and the inverted elements evaluate to units. Taking finite lists of generators also gives filteredness. This proves the smooth-union and henselian descent conclusions in this case.

Conversely, suppose the criterion fails for z. Because K(b)/K is immediate and b∉K, the approximation values v(b−c) have no maximum. Thus v(b−z) strictly exceeds every such value. For c∈K and every conjugate z' of z over K, henselianity gives v(c−z')=v(c−z)=v(c−b). Now choose a closer c'∈K. The triangle inequality through c' gives v(b−z')≥v(b−c')>v(b−c). Multiplying over the conjugates with multiplicities yields v(g(b))>v(g(c)) for every c∈K, where g is the monic minimal polynomial of z. Immediacy supplies a K-scalar of value v(g(b)). The divisibility inequality testing that value has a witness at b and none in K. Scaling b to be integral and clearing coefficient denominators gives a polynomial equation in integral unknowns as in the counterexample above. A smooth union would transfer this equation over the henselian base, a contradiction. This proves necessity. Algebraic maximality of K suffices for the criterion by the minimal-degree immediate-extension argument in the [precision note](NONSTANDARD_PRECISION_AND_BILINEAR_TRANSFER.md#locating-an-obstruction-in-the-intermediate-field).

This also gives a conditional repair by a *good choice of generators*: use successive henselizations inside E and require the criterion at each new transcendental generator. Each step embeds as a valued field over its base in an elementary extension of that base (finite parts of its quantifier-free diagram specialize by the same one-variable calculation). Henselianity extends that embedding to its henselization. Consequently each step, and then the composite, gives existential transfer. A bad ordered basis can fail the criterion even when another works.

For the tower example the alternate basis u,v₀ actually works. At the first step ū=λ is transcendental over k; at the second step μ is transcendental even over the algebraic closure of k(λ). Any algebraic root over the relevant intermediate henselian field has, when integral for w, residue algebraic over the preceding residue field up to algebraic extension. It cannot share the new transcendental residue. Thus the fine distances from the new generator to such a root are either negative on the coarse scale or bounded by some standard integer on the t-adic scale (finite algebraic extensions only introduce finite denominators there). The t-digit prefixes in K approximate that generator beyond every standard integer bound. This verifies the criterion for each root. The same reasoning works for an arbitrary finite list of fine units with algebraically independent w-residues. It supplies no such ordering when there are more transcendental directions than independent residues and the remaining generator has an algebraic approximation type. Finding a good presentation or a substitute for it in that last case is the unresolved step, even with full RoS assumed.
