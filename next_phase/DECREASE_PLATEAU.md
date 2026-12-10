# A fixed equation with a Newton plateau under every primitive-element change

A multiplicity argument for specializing one missing direction can stall even when the curve, the fixed projection, and the one valuation guard are held constant. On the [wild surface](HOSTILE_WILD_SURFACE.md), one can improve a Newton approximation indefinitely. The normalized polynomial always has a single residue root of multiplicity p. This remains true after changing the generator of the finite extension, adapting the center and scale to it, and passing to any finite defectless extension of the retained parameter field. The normalized discriminant can decrease to zero without attaining zero.

## Fixing the input

Use the notation of the linked surface. Fix the retained values x and Z, set H=K(x) with its fine henselization understood, and write L=H(Z)ʰ for coarse henselization. The curve equation for y=Y/t is

    B(y)=A(Z)+sᴹ A(Z)^m,             B(y)=yᵖ−d^(p−1)y,       d=1−t^(p−1).

Here m>1 is prime to p and M>mp². For instance one can take p=2, m=3 and M=13 throughout. The field T=L(y) is cyclic, immediate of degree p for the coarse valuation w, with roots y+jd, j∈𝔽ₚ. The additional guard v(sᵖZ)≥0 already suffices in the earlier fixed-fiber test.

There are explicit centers cₙ∈K. In the construction y=Q(r)+δ, Q(R)=Rᵖ−t^(p−1)R and w(δ)>0. Just before the nth nonzero monomial at exponent −1/jₙ in r, take the partial sum r₀ and set cₙ=Q(r₀). Then

    qₙ=w(y−cₙ)=−p/jₙ < 0,            qₙ ↑ 0.

Let πₙ=s^(−p/jₙ). Upon writing y=cₙ+πₙV and making the polynomial monic, the new polynomial reduces to (V−1)ᵖ. Its normalized discriminant has value p(p−1)(−qₙ)=p²(p−1)/jₙ. Every fixed positive threshold for that value is eventually crossed while the root multiplicity stays p and the extension still has degree p.

## Every choice of generator, center and scale

More generally suppose T/L is an immediate cyclic valued extension of degree p, both fields henselian. Write σ for a generator of its Galois group. Every a∈T outside L generates T. All nonidentity conjugates of a have the same distance to a, with common value κ=w(σa−a). Indeed σ preserves w, so telescoping σʲa−a as a sum of translates of σa−a gives one inequality. Using σʲ as the generator gives the reverse inequality.

For **every** c∈L put η=w(a−c). The ultrametric inequality gives η≤κ. Equality is impossible: immediacy allows one first to match the value and then the leading residue of a−c by an element of L, yielding a center c' with w(a−c')>κ. Choose π∈L of value η. The p conjugates of (a−c)/π are units with the same residue u∈Lw, since all pairwise differences have strictly positive value after division by π. The monic minimal polynomial therefore has integral coefficients and reduction (V−u)ᵖ. Its discriminant is the product of the squared pairwise differences, with value

    p(p−1)(κ−η)>0.

A different normalization with the root of positive value gives the repeated zero residue root. Achieving a simple residue root in any integral presentation of the same finite algebra with a unique Hensel lift to the base would put a in L. The multiple-root calculation covers arbitrary primitive elements, including rational expressions in the original generator.

## Every generator admits arbitrarily small normalized discriminants here

For the specific extension above, write a=f(y) where f∈L[T] has degree between 1 and p−1. Let fᵢ(y) denote the coefficient of Xⁱ in f(y+X). Put β=min_{i≥1} w(fᵢ(y)), ignoring zero coefficients. Choose b∈L with w(b)=β. The reductions of the coefficients of

    (f(y+X)−f(y))/b

give a nonzero polynomial of degree at most p−1 over Lw with zero constant coefficient. If κ>β, it would vanish at all p distinct residues of jd, j∈𝔽ₚ: the values for nonzero j have valuation κ−β, and the value at zero is zero. This is impossible by the degree bound. Evaluation at d already gives κ≥β, so κ=β.

For the centers f(cₙ)∈L, expand at y with X=cₙ−y of value qₙ. For all large n the unique least term is the largest index i attaining β. All higher-value coefficients stay separated as qₙ tends to zero in the rank-one group, and equal-value coefficients are distinguished by the negative value of qₙ. Thus

    w(a−f(cₙ))=κ+i qₙ ↑ κ.

The normalized discriminant can therefore approach zero from above for *every* primitive element. The residue multiplicity stays p at every step along every such sequence. Rounding the positive discriminant value up to an integer gives 1 eventually on these normalizations.

## How far this persists under adaptive moves

* **Finite defectless base changes.** If L'/L is a finite defectless extension in a common valued algebraic closure, TL'/L' is again cyclic immediate of degree p. To see this, choose a valuation basis of L'/L consisting of products of representatives of distinct value cosets and units lifting a residue basis. This remains a valuation basis after extension of scalars to T, because wT=wL and Tw=Lw. Thus [TL':T]=[L':L], while the values and residue degrees already contributed by L' attain this common degree. This gives w(TL')=wL' and (TL')w=L'w, and [TL':L']=p. The same centers cₙ and translations of y remain available. The preceding proof works over L' for every generator of TL'/L'. This includes finite towers of adaptively chosen defectless steps.
* **Discarding part of the retained parameter.** If one instead uses a smaller henselian field L₀⊂L with [L:L₀] finite, the defect of T/L₀ is p times the defect of L/L₀ by multiplicativity. This asserts persistence of a defect factor; the extension over L₀ need no longer be cyclic of degree p.
* **Changing the projection.** The [finite-menu result](HOSTILE_WILD_SURFACE.md#any-prescribed-finite-list-of-k-linear-directions-can-be-defeated-by-rescaling) excludes any preassigned finite list of linear projections after a suitable presentation of the curve. It does not exclude an input-dependent choice. For the displayed equation W=Y/t−Z generates the whole local field after coarse henselization. Retaining W therefore gives local degree one immediately. [Joint truncation](JOINT_WILD_SPECIALIZATION.md) also specializes the whole witness without solving above the retained Z.

These statements rule out an argument that requires root multiplicity or an integer rounding of normalized discriminant to decrease at each recentering, or that relies on reselecting the primitive element or a finite defectless base change to make the reduction simple. They do not rule out an integer invariant of genuinely different projections or an induction that transfers a finite set of tests without resolving the defective fiber.

## An open class of successful adaptive projections

In the rescaled surface write Y=q(Q(r)+δ) and let S=αZ+βY with α,β coarse integral. Put C=α+βq and D=α+βq t^(p−1). Suppose w(D)=0 and w(C)>0, allowing C=0. Thus the leading coefficients of the nonlinear terms cancel modulo the coarse maximal ideal. This entire class of directions has local degree one. Exact cancellation of C in the field is unnecessary.

Use J(R)=CRᵖ−DR. Since D is a unit, produce R₀=r+η with η in the maximal ideal and J(R₀)=S by solving J(η)=βqδ. The same two-variable Hensel system as in the [finite-menu proof](HOSTILE_WILD_SURFACE.md#any-prescribed-finite-list-of-k-linear-directions-can-be-defeated-by-rescaling) recovers r and δ over H(R₀)ʰ. Its Jacobian only needs D to be a unit and C to be integral. If C=0 then R₀=−S/D. Otherwise take a partial sum r₀∈K just before exponent −1/j with εⱼ=1 so large that λ=−1/j>−w(C)/(p−1). Put π=s^λ. Then w(R₀−r₀)=λ, and substituting R₀=r₀+πV in J(R₀)=S gives the integral equation

    (Cπ^(p−1)/D)Vᵖ−V+(J(r₀)−S)/(Dπ)=0.

The leading coefficient has positive value, and the constant term is integral since the exhibited V is a unit. Reduction gives a linear polynomial. Hensel produces the unique integral root, so R₀ already belongs to H(S)ʰ. This proves the degree-one claim. On this example the bounded cut thus becomes an asset once the projection cancels the leading nonlinear coefficient: even a small positive value of C eventually allows a partial sum to cross the required threshold.
