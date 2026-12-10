# Ordinary good reduction and period-p transfer

## Result and hypotheses

Write K ⊂ E for the Run 36 pair, R ⊂ S for its coarsened henselian valuation rings, and k ⊂ l for their residue fields. Use the standing assumptions that wK is divisible, K is relatively algebraically closed in E, and k is existentially closed in l. For the Verschiebung argument use also the Run 36 embeddings of k and l as dense henselian valued subfields of their common t-adic completion F_p((t)). Suppose J extends to an elliptic scheme A/R with **ordinary special fiber**. Then restriction on H¹(K,J)[p] is injective. Cohomology below is fppf. This is a proof under the indicated hypotheses; the case of supersingular special fiber remains open here.

## Integral torsors transfer

A torsor under A over R is smooth and proper by faithfully flat descent (one may work with algebraic spaces). An E-point extends over S by properness. Its reduction is an l-point of the special fiber, hence that fiber has a k-point by existential closure. Here the special fiber is a torsor under an elliptic curve over a field, hence a scheme: a degree divisor from a finite separable splitting field gives an ample line bundle by summing conjugates. Smooth henselian lifting gives an R-point (equivalently use an étale scheme neighborhood with unchanged residue field). Thus any generic torsor class coming from H¹(R,A) descends in this sense.

Factor [p] as V ∘ F, with F:A → B the relative Frobenius and B the Frobenius twist. Let G = ker F. In the split case G = μ_p over R. Every class in K×/K×ᵖ has a unit representative: choose b with w(b)=w(a)/p and use a/bᵖ. Kummer theory over the local ring R therefore gives surjectivity H¹(R,G) → H¹(K,G). Every class killed by F on H¹(K,J) comes from H¹(K,G), so is integral and transfers by the preceding paragraph.

The same surjectivity holds for the ordinary twisted G. Its Cartier dual is finite étale of rank p (ordinarity throughout follows from the open ordinary locus containing the closed point). The character giving its forms takes values in the constant group of order p−1. Its image defines a connected finite étale Galois splitting cover R'/R of degree d dividing p−1. R' is a henselian valuation ring, with unchanged value group (unramified extension). Restrict a generic G-class to its fraction field, extend there by the unit argument, then corestrict over R. Explicitly the transfer for a finite étale cover and commutative group is given by summing the conjugate torsors by contracted product and descending the canonical permutation datum. It commutes with generic fiber and its composite with restriction is multiplication by d. Multiplying by an inverse of d modulo p gives the required integral lift.

## The étale factor and the composite

V:B → A is finite étale over R because its kernel is the Cartier dual of ker F for the dual elliptic scheme. For T = R or S, properness identifies integral and field points. Smoothness lifts all residue points. Every point of A(T) reducing to zero lifts through V with reduction zero, by henselian lifting in its finite étale fiber. Consequently A(T)/VB(T) identifies with the corresponding residue quotient.

The map A(k)/VB(k) → A(l)/VB(l) here uses the special fibers. It is surjective: k-points of the smooth special fiber are dense in its completion-valued points, by étale coordinates and henselian approximation (approximate a simple root and its parameters, then apply Hensel over k). The image of V over the completion contains a neighborhood of zero by étaleness. Approximate an l-point by a k-point in this coset. Their difference has a V-preimage over the completion, and this finite étale fiber has an l-point by henselianity and density of l (equivalently by Run 36's existential-closure assumption in the completion).

For any isogeny φ:D → D', the restriction on H¹(K,ker φ) is injective: an E-point of a finite torsor has residue field finite over K inside E. In the Kummer sequence this says transfer on ker(H¹(K,D) → H¹(K,D')) is equivalent to the following condition: every E-point Kummer class coming by restriction from H¹(K,ker φ) is represented by a K-point of D'. Surjectivity of the point quotient just proved gives this condition for V. The integral argument gives it for F. Now if pξ=0 and ξ restricts to zero, Fξ lies in the V-kernel and restricts to zero, hence Fξ=0. Transfer for the F-kernel gives ξ=0. This proves the stated result without requiring surjectivity on point quotients for F.

## A smooth characteristic-two test family

Take the constant elliptic curve y²+xy=x³+1. The discriminant is 1 and (0,1) is a nonidentity geometric point of order two, so the reduction is ordinary. Put z=y+x². The equation becomes z²+xz=x⁴+1. Simultaneous scaling of x,z by λ with λ²=1 preserves it. This action is translation by ker F: it extends to the smooth completion (use coordinates 1/x,z/x² at infinity); its induced map μ₂ → Aut(J)/J is constant since the origin-preserving automorphism group is étale. It acts nontrivially, hence identifies μ₂ with the connected order-two translation subgroup.

For a nonzero parameter a the twist is the smooth proper descended torsor, with affine chart
        a(W²+UW) = a²U⁴+1.
Over r²=a the trivialization is x=rU, z=rW. The Frobenius map on this chart sends (U,W) to (aU²,aW²) on the twist J^(2) of the original elliptic curve. On the open x-coordinate ≠0 there, the fiber is obtained by adjoining its square root (the ratio z/x is recovered by the original equation and the squared coordinates). Thus its connecting class is the square class of the x-coordinate. Taking a=t exercises a nonsquare unit parameter. This family supplies genuine smooth torsors by descent, including possibly trivial classes in H¹(K,J). Its transfer follows even when the square-root cover has no K-section.

## Genus correction for Run 36

For q=X²+t and Y²+Y=1/(s q³)+c₀, the prime q has degree 2. Z=q²Y satisfies Z²+q²Z=q/s+c₀q⁴, Eisenstein at q. The resulting DVR has uniformizer Z, residue degree 2 over K, and different exponent 4 by the derivative q². The cover is étale elsewhere, including infinity. Riemann–Hurwitz gives 2g−2=−4+2·4=4.

Independently compute the direct image of the structure sheaf for the regular proper double cover of the X-line. Off q its basis is 1,Y. At q its basis is 1,q²Y by the Eisenstein calculation. The basis change is diagonal, so the direct image is O ⊕ O(−2[q]) = O ⊕ O(−4) up to isomorphism. Thus h¹=3. Over an algebraic closure the reduced pole has order 3 after the Artin–Schreier shift and the geometric normalization has genus 1. Hence this curve tests wild point transfer on a regular genus-3 model over K. Its geometric normalization alone supplies no elliptic torsor over K.

[Run 36 hypotheses and examples](ABELIAN_TORSORS_AND_WILD_AS_FRONTIER.md)

[Continuation for supersingular and changing reduction type](SUPERSINGULAR_GENERIC_DESCENT.md)
