# A local test for the geometric route under full RoS

Assume the full resolution results recorded in the project. Let R ⊂ S be the coarsened henselian valuation rings of the Run 36 pair K ⊂ E, with common value group and residue fields k ⊂ l, where k is existentially closed in l. Let C be a smooth proper genus-one torsor. The relevant model is a model of C itself. The reduction type of its Jacobian alone does not specify how a point of C(E) specializes.

## A sufficient local chart

Suppose an S-section of a proper finitely presented R-model of C specializes to a k-rational center P. Suppose there is a pointed étale chart at P over the R-scheme

    X₁^m₁ ··· Xᵣ^mᵣ = d,         d ∈ R ∖ {0},

possibly with free smooth coordinates. Require that the S-section factors through the chart, that the stated rational point on the chart lies over its reduction, and that at least one mⱼ is prime to p. Then C(K) is nonempty. This local condition applies independently of whether the Jacobian has good reduction.

Indeed choose bᵢ ∈ K with w(bᵢ)=w(Xᵢ(P_E)), using equality of value groups. The bᵢ are integral and d/∏bᵢ^mᵢ is a unit. Substitute Xᵢ=bᵢUᵢ. The equation on units now has a residue solution over l. For each original coordinate of value zero, also prescribe the residue of bᵢUᵢ to be its specified value at P. These equations and invertibility conditions descend simultaneously to k by existential closure. Lift all units except Uⱼ arbitrarily. The derivative in Uⱼ is a unit, so henselian lifting supplies the remaining coordinate with the prescribed residue. Lift any free coordinates with their values at P. The pointed étale chart lifts the resulting R-point to the model by henselianity. This gives a generic K-point. Smooth specialization is easier: the smooth locus itself has an l-point, hence a k-point, and smooth lifting applies.

One can drop rationality of the original center if the section lands in an affine étale chart defined over R. Include a variable point Q of the special fiber of that chart in the residue equations above. Require its image coordinates to be zero for positive-value coordinates and to equal the scaled residues for the others. The given section and its reduction solve this finite system over l. Existential closure supplies Q and the units together over k; the same lifting proof then uses Q as the pointed étale lift. This allows the descended point to specialize at a different center on the same chart.

The derivative test stops when every mᵢ is divisible by p. Even a regular total space with a strict normal crossings *support* can have this defect. Over a DVR V=k[[π]] in characteristic p the finite model

    V[x]/(xᵖ + πx − π)

is Eisenstein, regular with parameter x, and generically separable since the derivative is π. The special fiber has multiplicity p at its sole point. The reduced boundary on the regular total space is already a smooth divisor. Its multiplicity still kills the derivative on the special fiber. This is a diagnostic example of the resolution-to-smoothness inference; it is a DVR example, not a Run 36 torsor or a counterexample to transfer.

## Degree control after changing the base

There is also a useful conditional escape for bad reduction. Suppose ξ is the class of C and pʳξ=0. If a finite separable L/K of degree d prime to p supplies a model on which transfer from EL to L is proved, then C(E) nonempty forces C(L) nonempty. Restriction followed by corestriction gives dξ=0, hence ξ=0. One can apply the chart above after any such base change for which its hypotheses hold. For finite étale valuation-ring extensions k'/k with l ⊗ₖ k' a field, existential closure after that scalar extension follows by expanding coordinates in a k-basis of k' (Weil restriction); in the Run 36 pair regularity of l/k ensures this tensor product is a field. Semistable models of the torsor over the original ring already have their own transfer argument in Run 35, including non-split nodes.

## What resolution still has to deliver

The recorded absolute log resolution concerns Noetherian models. It can make a total space regular and the reduced boundary SNC. The local criterion above needs control of the structural map to R, its multiplicities and the section's center. Semistable reduction as recorded over a DVR allows a finite extension of unspecified degree; the coarsening here can have arbitrary rank. Even at rank one a nonzero divisible value group is nondiscrete. Spreading to a Noetherian base requires tracing the valuation and the section back to the actual henselian ring. An alteration of degree divisible by p supplies no coprime annihilator for a period-p class.

The concrete geometric target is either to produce a transferable chart along the section, after a prime-to-p base change if necessary, or to handle a p-multiple chart using the residual unit and its higher terms. In the transition of ordinary generic fiber to supersingular special fiber, working directly with its finite flat kernel avoids having to produce such charts for each torsor. For bad reduction the local test applies whenever one has the model data above; the argument provides no universal production theorem for those data.

[RoS assumptions](ROS_TO_FULL_THEORY.md) · [Semistable theorem and genus-one limitation](ALLGENUS_TAME_SEMISTABLE_AND_WILD_CURVES.md) · [Run 36 pair](ABELIAN_TORSORS_AND_WILD_AS_FRONTIER.md)
