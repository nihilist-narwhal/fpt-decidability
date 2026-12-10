# Two remaining rays of the critical residue at B/40

Use the characteristic-two setup at u=B/40 in the [residue calculation](QUINTIC_B40_RESIDUE.md), with D=b^(1/40) of normalized value −1. Write A=X−1, r=ν(A), k=ν(J) in the translated J-column. Suppose X has residue one. The following branches transfer all finite mixed tests under the lower two-scalar hypothesis:

* 1/4<r<1/2 and k=3/4+r/2.
* r=1/4 and 7/8≤k≤13/12.

Only these rays are discussed here. We use the reduced monomial support in A,J, allowing all pure lower-field constants to move to the side of the known ordinate. Replacing a square monomial by its square root there corresponds to an invertible Artin–Schreier shift. Coordinates becoming exactly zero during a birational change give a point field of transcendence degree at most one, handled by the same lower input. [Exact support and inequality checks](scripts/quintic_b40_upper_rays.py)

## A critical center with an exact square root

Take 1/4≤r<1/2, k=3/4+r/2. Put L=D^(3/4)J and f=ν(L)=r/2. In the A,J support group all pure powers of A with the row D⁵ A(1+A)⁶J⁴. Their sum is exactly D² A I(A,L)², where

    I(A,L)=L²(1+A)³ + Σ D^(a/2−1) A^((i−1)/2).

The sum runs over the pure monomials D^a A^i. Every such i is odd. On the open ray their unique leading monomial is D²A³. At f=1/8, D³A⁷ also attains that minimum. The function I is polynomial in A and L².

Let π=s^r be the base monomial of value r. If f>1/8, the reduction of I/π on the scaled chart is A/π+L²/π, with the terms read in residue. At f=1/8 take π=D^(−1/4), S=A/π and V=L/√π. Its reduction is S+S³+V². The grouped sum is strictly below the rest in either case. If its normalized value is nonzero, the scaled A-derivative of that sum is nonzero by the odd outside factor A. Retain L and the ordinate.

It remains to handle ν(I)>r. For f>1/8 the normalized A-derivative of I is one in residue. At f=1/8 the residue relation V̄²=S̄+S̄³ forces S̄≠1 because V is a unit. Thus the derivative 1+S̄² is nonzero. There is a root A₀ of I(A₀,L)=0 in the fine henselization over K(L), of the actual normalized residue of A. Moreover its square root belongs to the same field. Indeed, substituting A₀=πZ² in I(A₀,L)/π gives a square polynomial in Z over K(L), term by term. Its square root has simple reduction at the square root of the normalized residue. Such a residue exists: for f>1/8 it is the residue of L/√π; at f=1/8 use V̄/(1+S̄). The simple-residue lifting observation recovers the actual root. This argument also shows that A is obtained over K(L,I) by a simple normalized equation.

Write I for the actual value. The reciprocal divided difference

    E=1 / ((I(A,L)−I(A₀,L))/(A−A₀))

is a unit. The quotient in the denominator is evaluated as a polynomial, including at A=A₀. Replacing D²A₀I² by its square root through an ordinate shift leaves D² E I³+D√A₀ I. The second term has value −1+f+ν(I)>−3/4+f. Among the ungrouped terms on 1/8<f<1/4, D^(3/4)L has unique least value −3/4+f. At f=1/8 four terms share that value; after common scaling their sum reduces to

    V̄[S̄⁶+1+V̄⁴+S̄²]=V̄,

using S̄+S̄³=V̄². These finite support comparisons follow by checking both endpoints of the interval in f, since all weights are affine.

If the cubic leads or ties this linear residual function, retain L and the new ordinate and recover scaled I by its nonzero cubic derivative. Its unit coefficient E has reduction independent of scaled I because ν(I)>r. If the linear function leads strictly, retain I and the new ordinate and recover scaled L. At the endpoint the derivative of the displayed residual function in V on its coefficient curve is one: the defining equation has nonzero S-pivot and zero V-derivative. Both the A-equation and the square-root equation for A₀ can be imposed in this lift with their simple pivots. The term containing √A₀ has strictly higher value, and the divided difference is regular with unit denominator. This recovers all original scalars in a two-generator fine henselization.

## The vertical branch after another translation

For r=1/4 and 7/8<k≤13/12 put t=D^(1/8), with values in this paragraph normalized so ν(t)=−1. Define

    A=t⁻²(1+x),       J=t⁻⁷H.

The earlier minimal A-derivative test at this part of the vertical ray forces the residue of 1+x to be one, so ν(x)>0. Explicitly, the two old candidates D³ A⁷ and D² A³ have cancelling leading derivatives only when the fourth power of D^(1/4)A has residue one. We have 0<ν(H)≤5/3. For nonzero x and H write e=ν(x), h=ν(H). After substitution and square removal the only possible least monomials are

    t¹⁰ x H⁴,     t¹⁰ x⁵,     t⁵ H.

When the third term is among the leaders it gives a simple H-derivative. A single leader among the other two gives a simple x-derivative. Failure requires h=e<5/4 and H/x of residue one. Put T=H+x+t^(−5/4); then ν(T)>e. The next exact support has only these possible least monomials throughout this range:

    t¹⁰ x T⁴,     t¹⁰ x⁷,     t⁵ T.

The same derivative argument leaves only ν(T)=3e/2 and T²/x³ of residue one, with e≤10/11 by comparison to t⁵T. Introduce W=T/x and K₁=x+W². This birational change has inverse x=K₁+W² and T=xW. Now 0<ν(W)=e/2≤5/11, and ν(K₁)>2ν(W). After square removal exactly two monomials can lead anywhere in this cone:

    t¹⁰ W⁸ K₁³,       t⁵ W³.

Retain W and the ordinate when the first leads or ties; the K₁-derivative is simple. When the second leads strictly retain K₁ and the ordinate and use the W-derivative. Thus no point of this vertical interval remains.

The three support assertions are exact for the indicated open or closed faces. The [checker](scripts/quintic_b40_upper_rays.py) expands the substitutions in characteristic two with square removal after each step. For each possible leader, it imposes the inequalities defining its chamber. For every omitted monomial it verifies by rational elimination of two linear inequalities variables that this monomial cannot reach the chamber minimum. The strict inequalities in this argument allow arbitrarily small positive valuations of x and of the final displacement.
