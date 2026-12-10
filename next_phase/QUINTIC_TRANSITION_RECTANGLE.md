# The positive quintic transition above 7B/256

The toric change below gives the open bound $w(U)>7B/256$. Subsequent arguments cover the [endpoint ray](QUINTIC_TRANSITION_ENDPOINT_RAY.md), the [lower open boundary](QUINTIC_TRANSITION_SMALL_X.md) and all [remaining cases at B/40](QUINTIC_B40_RESIDUE.md). This completes the [all-branch proof](QUINTIC_PROGRESS_CHECKPOINT.md). The [reconstruction script](scripts/quintic_transition_table.py) verifies both tables below against the original quintic.

Under the hypotheses of [the positive-shell theorem](TWO_HIDDEN_POSITIVE_SHELLS.md), every point of the characteristic-two quintic with
$$
w(U)\ge 15B/544,\qquad B=-w(b)>0
$$
belongs to the fine henselization of at most two scalars over the lower field. Thus all its finite coupled tests transfer under the same bivariate input. The previously established range starts at B/32. The proof below also restricts the surviving branches in the open interval B/40 to 15B/544. The final section also treats nonsquare parameter residues at B/40.

## The two translations

Use equation (4) of the positive-shell theorem. It suffices there to work with B/40 < u < B/32 and w(T) ≥ 7B/40. Write
$$
D=b^{1/40},\quad \nu=40w/B,\quad X=DU,\quad x=\nu(X)\in(0,1/4),\quad H=D^7T.
$$
Then H is integral and ν(D)=−1. The nonconstant right side of (4) is
$$
D^5[H^5+(X^{28}+X^8)H]+D^3[X^{16}H^3+(X^{10}+1)H+X^3H^2+X^{17}+X^7]
 +D^2(X^{11}+X)H+D^{1/4}X.
$$
First write H=J+X⁷+X², and then, when needed, J=L+D⁻¹ᐟ². After each translation replace each square monomial by its square root repeatedly while both variable exponents are even. Each replacement is effected by translating the ordinate by the root monomial. These are reversible transformations. When translating J, one may equally start again from the displayed equation for H. Omitting the unchanged lower-field constant, the complete resulting supports are below. In row a, pair (i,j) means the term DᵃXⁱJʲ or DᵃXⁱLʲ in the respective column. A dash means the support in that row is empty.

| a | J | L |
|---|---|---|
|5|(0,5), (7,4)|(0,5), (7,4)|
|3|(0,1), (3,2), (7,0), (10,1), (16,3), (17,0), (20,1), (23,2), (27,0), (30,1), (37,0)|(3,2), (10,1), (16,3), (17,0), (20,1), (23,2), (27,0), (30,1), (37,0)|
|5/2|(1,2)|(1,2)|
|2|(1,1), (3,0), (11,1), (13,0)|(1,1), (11,1), (13,0), (16,1), (23,0)|
|3/2|(1,0), (9,1), (11,0)|(1,0), (9,1)|
|5/4|—|(5,0), (8,1), (15,0)|
|9/8|—|(0,1)|
|1|(9,0)|—|
|3/4|(3,0)|(3,0)|
|5/8|—|(5,0)|
|3/32|(1,0)|—|

In testing a single variable, move **all** terms independent of it to the other side along with the ordinate and constant. Only the remaining terms enter the comparison. For a nonzero variable of given value use a lower-field monomial of that value to normalize it. A simple derivative in the resulting residue equation recovers the actual variable in the fine henselization of the other variable and the shifted ordinate, by the two-stage Hensel observation of the positive-shell theorem. This applies even when the residue of the known side is zero.

## The first disk

Put k=ν(J). Among terms with i>0 in the J-column the minimum of −a+ix+jk is
$$
\min(-5+7x+4k,-3+7x).
$$
For k<1/2 the first term is unique, and for k>1/2 the second is unique. For verification compare each affine weight at the four corners of [0,1/4] × [0,1/2] on the first part. On the second part check k=1/2 and the nonnegative slopes j in k, checking constant terms separately. In the open x interval only the indicated pair ties at k=1/2. Both terms have odd exponent 7 in X. At equality their derivative vanishes exactly when the residue of D²J⁴ is 1. Since the residue field has characteristic two, this means ν(J+D⁻¹ᐟ²)>1/2. The case J=0 uses the second term directly. Thus only L=J+D⁻¹ᐟ² of value k>1/2, allowing infinity, needs the L-column.

## The second disk

The lower envelope for i>0 in the L-column at k>1/2 is
$$
\min(A,C,E),\quad A=-5+7x+4k,\quad C=-3+17x,\quad E=-3/2+x.
$$
The corresponding X-exponents are 7, 17 and 1. For x<3/32 one has C<E and the boundary A=C is k=1/2+5x/2. For x>3/32 one has E<C and the boundary A=E is k=7/8−3x/2. Only the indicated terms attain the minimum on the respective interiors or boundaries, except for the common C=E ray when x=3/32. To verify the envelope, the triangle between k=1/2 and the two boundaries has vertices
$$
(0,1/2),\ (3/32,47/64),\ (1/4,1/2).
$$
Compare each weight with A there. For the regions above each boundary use its two endpoints, the nonnegative k-slopes, and the constant terms. Extra equalities at x=0 or x=1/4 do not affect the open interval. For L=0 compare only j=0 terms. Away from ties the unique minimal X-term therefore recovers X.

On the upper boundary k=7/8−3x/2, for 7/68 ≤ x < 1/4, use the L-chart. Among j>0 terms its least weight is −5+5k from L⁵. At x=7/68 this also equals the weight of X⁷L⁴, which has zero L-derivative, and at larger x the first term is unique. These inequalities can be checked at the two endpoints (7/68,49/68) and (1/4,1/2), where the respective minimizing pairs (i,j) are precisely {(0,5),(7,4)} and {(0,5)}. Thus the L-derivative is simple throughout. Together with the preceding theorem for u≥B/32, this proves the claimed closed lower bound since (1+7/68)B/40=15B/544.

For 0<x<7/68 these calculations leave only the following possible stalls after the first disk condition. For x<3/32 one must have A=C, for x>3/32 one must have A=E, and at x=3/32 one must have k≥47/64 (allowing L=0). In each case the X-derivative of the corresponding minimum terms must cancel. These are necessary conditions for the displayed tests to stall. No failure of transfer follows from them.

## A toric change covers the upper remaining boundary

The whole open range $3/32<x<7/68$ also transfers. Thus the uniform bound improves to **$u>7B/256$**. At $x=3/32$ the triple point $k=47/64$ transfers as well, together with $k\ge73/96$. The [endpoint-ray proof](QUINTIC_TRANSITION_ENDPOINT_RAY.md) treats the intervening vertical segment.

Only the boundary $k=7/8-3x/2$ and its possible derivative cancellation remain from the previous sections. Use the following invertible change of Laurent coordinates:
$$
  R=D^{-7/8}/(XL),\qquad S=D^{7/4}X^3L^2,
  \qquad X=R^2 S,\quad L=D^{-7/8}R^{-3}S^{-1}.
$$
Here $\nu(R)=x/2$ and $\nu(S)=0$. Put $Z=D^{3/4}R^{16}$ of value $8x-3/4\ge0$. The three terms with weights A,C,E combine **exactly** as
$$
  D^5 X^7 L^4+D^3X^{17}+D^{3/2}X
  =D^{3/2}R^2 S I^2,\qquad I=S+1+ZS^8 .
$$
If the earlier X-derivative test stalls, $\nu(I)>0$ or $I=0$: the three terms have odd X-exponents, so after multiplying the normalized derivative by the unit X-coordinate their surviving sum reduces to zero. This applies at the triple endpoint as well. Now replace S in the outside factor by $1+I+ZS^8$. Two square terms have explicit square roots since $Z=(D^{3/8}R^8)^2$. The resulting expression, up to the invertible ordinate translation, is
$$
  D^{3/2}R^2 I^3+D^{3/4}R I(1+D^{3/8}R^8S^4). \tag{5}
$$
The second term has value at least $-3/4+x/2+\nu(I)$ and exceeds the value $-5/8-15x/2$ of $D^5 L^5$ throughout the interval $3/32\le x\le 7/68$.

Among the remaining terms of the L-column, $D^5L^5$ is uniquely lowest on the open interval. This follows by comparing the affine weights at both endpoints after omitting A,C,E. At $3/32$ the minimum $-85/64$ is shared with $D^3X^{10}L$; at $7/68$ it is $-95/68$ and unique. If the cubic in (5) leads strictly, retain R and the shifted ordinate. Normalize $I$ by its value monomial. Its cubic has a simple derivative at the nonzero normalized residue. The auxiliary equation $S+1+ZS^8=I$ has derivative one in S. These equations form a simple system in the normalized I and S: all coefficients are integral after the indicated scalings, the S-derivative of the leading cubic is zero, and the determinant is nonzero. Negative powers of S are harmless at its unit residue. The simple system recovers the actual coordinates by the same two-stage Hensel argument.

If $D^5 L^5$ leads or ties the cubic, retain I and the shifted ordinate instead. Normalize R by its value monomial and use S again as the second unknown. In the auxiliary equation the R-derivative of Z is zero since its exponent is 16; the S-derivative is one. In the surface equation $D^5L^5=D^{5/8}R^{-15}S^{-5}$ has odd R-exponent and the cubic has even R-exponent. This gives a nonzero Jacobian determinant on the open interval, including when I=0. At the triple endpoint $D^3X^{10}L=D^{17/8}R^{17}S^9$ also has odd R-exponent. The ratio of this term to $D^5L^5$ is $Z^2 S^{14}$. Since $I$ reduces to zero, this ratio reduces to $(\bar S+1)^2/\bar S^2$, which differs from one. The two R-derivatives therefore have nonzero sum. This proves the triple-endpoint assertion.

For the stated upper part of the endpoint ray fix $x=3/32$. Among terms with positive L-exponent the minimum at $k=73/96$ occurs exactly at $(i,j)=(10,1),(7,4)$, both of weight $-125/96$. The other linear terms have larger weight. Since j≥1, for larger finite k the first term is uniquely least, and at equality the other term has zero L-derivative. The L-chart therefore succeeds. For L=0 the point is a curve in X and the ordinate and is already contained in their generated field. Cases off the ray were treated above.

## The lower endpoint with nonsquare parameter residue

At $u=B/40$, every point for which $\bar X=\overline{DU}$ is a nonsquare in $Ew$ transfers. The positive-shell theorem again gives $\nu(T)\ge7$ on the branch under consideration. In the J-column take $x=0$. At $k<1/2$ the only least X-dependent term is $D^5X^7J^4$, so the X-derivative test succeeds. At $k>1/2$, including J=0, the least group is $D^3X^7(1+X^5)^6$. Its X-derivative reduces after normalization to $\bar X^6(1+\bar X^5)^6$. This is nonzero when $\bar X$ is nonsquare, since $\bar X^5=1$ would imply $\bar X= (\bar X^{-2})^2$. Finally at $k=1/2$ the extra competing term is $D^5 X^7 J^4$. A vanishing normalized derivative would require
$$
  \overline{D^{1/2}J}^{\,4}=(1+\bar X^5)^6 .
$$
Taking the unique square root shows that $(1+\bar X^5)^3$ is a square. If $1+\bar X^5$ is nonzero, dividing by its square shows it is itself a square; the zero case gives the same conclusion. Then $\bar X^5$ and hence $\bar X$ are squares. This rules out a stall throughout the stated nonsquare subclass.
