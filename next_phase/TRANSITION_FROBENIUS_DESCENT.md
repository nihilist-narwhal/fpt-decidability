# Ordinary generic fiber and supersingular reduction

Under the standing hypotheses of [Run 36](ABELIAN_TORSORS_AND_WILD_AS_FRONTIER.md), restriction on the p-primary part of H¹(K,J) is injective for every elliptic curve J with good reduction at w. Assume full RoS as in the project roadmap. The good-reduction argument uses defectlessness, residue-field transfer and the elliptic scheme itself. This is a proof draft.

## The transition Frobenius kernel

Use R,S for the henselian coarsened valuation rings of K,E and k,l for their residue fields. In the remaining case the restricted p-operation on a generator D of the Lie line of ker F is D^[p]=hD for nonzero h in the maximal ideal. The generic fiber is ordinary and the special fiber is supersingular. Divisibility of wK gives d with (p−1)w(d)=w(h). Adjoining a (p−1)st root of the unit h/d^(p−1) gives a connected finite étale splitting cover R'/R: take the local factor for a chosen root. Its fraction field K' is Galois of degree dividing p−1 since F_p contains all the requisite roots of unity. Thus there is λ in R' with λ^(p−1)=h. Write S' for the valuation ring of E'=EK'. Its residue is lk' for k'=R'/m: the finite étale base change is connected because l/k is regular. Its value group is unchanged.

Over R' let Hλ have coordinate x, with 1+λx inverted, and group law x+y+λxy. Its generic coordinate 1+λx identifies it with the multiplicative group; its special fiber is the additive group. Frobenius Hλ → H_{λᵖ} sends x to xᵖ in point coordinates. It is finite faithfully flat: its coordinate algebra is free over the target with basis 1,x,…,x^(p−1), since (1+λx)ᵖ=1+λᵖxᵖ. Its kernel has xᵖ=0. The invariant derivation (1+λx)∂/∂x has pth iterate λ^(p−1) times itself (evaluate on x; the pth iterate is again a derivation). The height-one classification, or the dual restricted enveloping algebra on this generator, therefore identifies the kernel with ker F of the elliptic scheme over R'.

## Integral reflection

For T=R' or S', H¹(T,Hλ)=0. A torsor is smooth affine by descent; on the special fiber it is an additive torsor over a field and has a point. Henselian lifting gives a T-point. The Frobenius sequence now identifies the generic images of integral kernel classes in the multiplicative Kummer quotient: they are represented by 1+λᵖu with u in T. Indeed every such expression is a unit and is the generic multiplicative coordinate of a target T-point.

Let a class over K' become integral over S'. Represent it by a unit a, using divisibility of the value group to remove a pth power. Thus a=bᵖ(1+λᵖu) with b an E'-unit. Equivalently w(a−bᵖ)≥p w(λ). Expand a=Σtⁱaᵢᵖ over K'. The common p-basis persists under the finite separable extensions K'/K and E'/E; likewise the residue of t remains p-independent in lk' because lk'/l is separable. Thus the [minimum formula](SUPERSINGULAR_GENERIC_DESCENT.md#best-additive-approximation) gives w(a−a₀ᵖ)≥w(a−bᵖ). Set c=a₀. Since a is a unit, c is a unit. Consequently a/cᵖ is in 1+λᵖR'. This proves integral reflection over the splitting cover.

For a ker F class over K becoming integral over S, restrict to K', lift integrally as above, and corestrict along the finite étale cover. Restriction followed by corestriction multiplies by [K':K]; inverting that degree modulo p recovers an integral lift over R. All transfers here are for commutative groups and commute with generic fiber.

## From integral reflection to torsors

If ξ is killed by F and vanishes over E, a ker F lift of ξ over K becomes the boundary of a point of the target elliptic curve over E. Properness extends that point over S, hence its boundary is integral. Integral reflection and pushout give an integral elliptic torsor lifting ξ. Its E-point extends over S and reduces to an l-point; residue existential closure and smooth henselian lifting then give an R-point as in the [ordinary proof](ORDINARY_GOOD_REDUCTION_DESCENT.md). Thus ξ=0.

For a p-torsion class trivial over E, first apply the [Verschiebung result](SUPERSINGULAR_GENERIC_DESCENT.md#defectlessness-resolves-the-displayed-v-target) to Fξ and then the Frobenius result to ξ. Induction by multiplication by p gives all p-primary orders. The ordinary-special-fiber and supersingular-generic-fiber arguments in the linked notes cover the other good-reduction cases. Bad reduction requires a separate argument.
