# A decreasing pole count for moving ternary clusters

Work in characteristic two under the fine immediate henselian hypotheses and lower curve atlas of the [witness-chart theorem](CURVE_WITNESS_CHARTS_AND_PRODUCTS.md). Let w be the coarsening by ℤ, with coarsened residue fields inside F₂((t)). Take a point P on a smooth projective K-curve and the intermediate H=K(P)ʰ inside the upper field E. Coefficients and pole centers may vary with P. Use the additive maps A,B of the [varying-family note](VARYING_WILD_AS_FIBERS.md) and the equations

    U=A(Z),   B(Y)=U+h N(U)/D(U),    D(T)=∏(T−aᵢ),

on the open D(U)≠0. Assume 0≠h∈H has w(h)>0, the distinct poles aᵢ∈H and numerator coefficients are coarse integral, deg N<deg D, and N(aᵢ) is a coarse unit for each i. A pole cluster below always refers to these split H-rational poles.

## A terminating class

Partition the poles by coarse residue. In each residue class form the following tree. For a set C with at least two poles, put d=min w(aᵢ−aⱼ) for distinct members. Choose a center a in C and a scale e∈H with w(e)=d. The distinct residues of (aᵢ−a)/e give the child sets. Require exactly three distinct residues, affinely equivalent to {0,1,t} over Hw. Impose the same condition at each child with at least two members. Singletons are leaves. There is no bound on the value d, the successive depth gaps or the total number of poles. Every vertex has odd size, by induction from the leaves.

**Claim.** For every original witness there is b∈E such that H(Y,Z)⊂H(b)ʰ inside E. Consequently any finite mixed valued-field test on that witness and the base point transfers to K under the stated lower atlas and bivariate theorem. This includes nonstandard fine precisions.

For w(U)<0 use the small additive correction and the joint scalar r of the varying-family note: properness at infinity makes hN(U)/D(U) coarse positive. For w(U)≥0 and w(hN(U)/D(U))≥0 retain Z: the integral equation for Y has unit derivative and its particular simple residue lifts. The following deals with the remaining negative branch without deforming the witness.

Write B*=B(Y); it has negative w-value. At least one pole has the residue of U. Let ρ=max w(U−aᵢ)>0 (finite on our open), choose a closest pole a, and choose e∈H with w(e)=ρ, possible because K⊂H⊂E is fine immediate. Put V=(U−a)/e. Starting at the residue class of a, at each vertex with split depth d:

* If ρ>d, pass to the child containing a. All other children have distance d from a.
* If ρ=d, stop at this branch.
* If ρ<d, or if the vertex is a singleton, stop on the segment before its next split.

Each move to a child removes at least two poles. For n poles in the starting class at most (n−1)/2 such moves occur. Each comparison uses one group value regardless of its depth. At termination the retained set C is precisely the poles satisfying w(a−aᵢ)≥ρ (include a itself). For all of them w(U−aᵢ)=ρ by closestness; hence the actual residue of V avoids all the normalized child centers.

Set m=|C| and Δ=e^m ∏_{aᵢ outside C}(a−aᵢ). In L=H(Y)ʰ form the equation in V obtained by dividing by B*Δ:

    (1−(a+eV)/B*) D(a+eV)/Δ − (h/(B*Δ))N(a+eV)=0.

Every factor of the normalized denominator is integral as a polynomial. The outside factors have reduction 1 after the indicated division. The evaluation D(U)/Δ is a unit. N(U) is a unit since U reduces to a and N(a) is a unit. Thus h/(B*Δ) is a unit by the witnessed equation. Reduction is G(V)−c, c≠0 constant, as the numerator reduces to a constant polynomial and w(1/B*)>0.

On a segment, G(V)=V^m and m is odd, so its derivative at the actual nonzero residue is nonzero. At a split, up to an affine change and unit constant,

    G(V)=V^i (V−1)^j (V−t)^k

with i,j,k the odd child counts. Off its zeros, G'/G equals Q'/Q for Q=V(V−1)(V−t). In characteristic two Q'=V²+t. This has no root in Ew, since Ew⊂F₂((t)) and the t-adic order of t is odd. In either stopping case the particular residual root is simple.

For clarity, L is coarse henselian; its residue Lw is henselian for the induced t-adic valuation. It contains F₂(t), and Ew is contained in its t-adic completion F₂((t)). An element of this completion separably algebraic over Lw belongs to Lw by simple-root approximation and Hensel uniqueness. Thus the actual simple residual root lies in Lw; Hensel uniqueness again puts the original V in L. Recover U=a+eV and Z from the monic integral equation A(Z)=U with unit derivative by the same argument. This proves the claim on the negative branch with b=Y. Finally P is describable in the henselization over one scalar by its curve chart, so the whole tuple is in the henselization over at most two K-scalars; use the product note's bivariate argument.

## Moving example and boundary of the criterion

Over the genus-one base j²+j=x³ take poles 0,1 and the moving poles

    x + Σ_{i=1}^n eᵢ dᵢ,        dᵢ∈{0,1,t},

where eᵢ∈K have strictly increasing positive coarse values and x is integral with coarse residue distinct from 0,1. Take N=1. Each moving packet splits into three equal odd-sized packets at the next indicated scale. Its diameter and the nonstandard fine sizes of its gaps can be arbitrarily large. There are 3^n moving poles. Two constant preimages under A of 0 and one of 1, together with a preimage of x, have varying cross ratio at the generic base point. Thus the hyperelliptic branch-divisor argument of the varying-family note applies to these genuinely varying fibers.

Odd sizes by themselves are insufficient for the derivative proof. With three centers {0,1,t²} the derivative is V²+t² and vanishes at the actual residue-field element V=t, away from all three poles. The nonzero critical target Q(t) gives a repeated residual root. This refutes an unconditional simple-root inference for odd ternary trees; it supplies no failure of joint transfer. In particular the decreasing count tracks passage to a strict child, and gives no progress invariant for repeated residual equations at an intervening branch or for an even cluster on a segment.

## Binary trees in odd characteristic, including a critical residue

There is a companion all-branch class for every odd p. Use the maps A,B for that p in the varying-family note. Keep the same assumptions on H, K, E, h, N and the poles, replacing F₂((t)) by F_p((t)). Require each vertex of each positive-depth collision tree to be a leaf or to have exactly two children; require every vertex cardinality to be prime to p. A complete depth-n binary tree with 2ⁿ leaves satisfies this at every vertex. Its split residues may be *any* two distinct values. Then the same conclusion H(Y,Z)⊂H(b)ʰ holds for the original witness and finite mixed tests transfer. The branch-count descent is bounded by n₀−1 steps from a packet of size n₀.

Indeed the segment residual equation has simple root because its multiplicity m is invertible. At a split the residual polynomial G is, up to units and affine change, Vⁱ(V−1)ʲ, with i,j,i+j nonzero in the residue field. Its logarithmic derivative away from the poles is ((i+j)V−i)/(V(V−1)). The numerator has one simple zero distinct from the poles. Since 2 is invertible, at that zero the ordinary second derivative of G is nonzero: G''/G=(G'/G)' when G'=0. Hence each root of the actual residual equation G−c encountered away from the poles has **geometric multiplicity e equal to 1 or 2**, always strictly less than p. This also proves the residue is separably algebraic over Lw (an inseparable minimal polynomial would contribute multiplicity at least p). The henselian dense residue argument places it in Lw.

For e=2 simple-root lifting alone would be insufficient. Let F(V) be the coarse-integral normalized polynomial above. Pick a coarse-integral b₀∈L with residue avoiding the finitely many roots of its nonzero reduction, possible since Lw contains F_p(t). Set n=deg F and take W=1/(V−b₀). The reversal WⁿF(b₀+1/W)/F(b₀) is monic integral, and the residue of the actual W is a nonzero root of multiplicity e (the inversion is étale there). Hensel factorization isolates that linear residue factor to its full multiplicity, giving a monic factor over L of degree e containing W. Every finite intermediate field between L and E is immediate for the fine valuation. The henselian degree formula makes the degree of any such finite extension a power of p. Since [L(W):L]≤e<p, W and V belong to L. This works for e=1 as well and gives a general stopping criterion at any split whose actual residual fiber has geometric multiplicity <p. The rest of the preceding proof applies.

**Arity bound.** More generally, allow any number k of children between 2 and p, still requiring all vertex cardinalities prime to p. At a split the logarithmic derivative is Σ mⱼ/(V−cⱼ). It is nonzero because each residue mⱼ is nonzero, and its numerator has degree ≤k−1≤p−1. At a nonpole, multiplicity e≥p of G−c would force its derivative to vanish to order ≥p: for e>p this follows from e−1≥p, and for e=p the leading pth power disappears under differentiation. This contradicts the numerator degree bound. Thus e<p, so the Hensel-factor argument settles every branch. Arity p+1 is the first one at which this derivative degree estimate allows a wild repeated root. For p=2 the three-center calculation above shows exactly why their positions then matter.
