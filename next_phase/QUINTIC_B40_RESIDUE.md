# The quintic at the endpoint \(u=B/40\)

Use the hypotheses and monomial normalization of the [transition rectangle](QUINTIC_TRANSITION_RECTANGLE.md). Set \(D=b^{1/40}\), normalize the coarse valuation by \(\nu(D)=-1\), and write \(X=DU\). At \(u=w(U)=B/40\), X is a unit. **Every point with \(\bar X\ne1\) transfers, as does every point with \(\nu(X-1)\ge1/2\).** For smaller positive values of \(\nu(X-1)\) the calculation below restricts possible stalls to two sloping lines and part of a vertical line. The [lower-ray proof](QUINTIC_B40_LOWER_RAY.md) and [upper-ray and junction proof](QUINTIC_B40_UPPER_RAYS.md) settle all of these loci, completing the endpoint under the stated lower two-scalar transfer theorem. The residues involved can be algebraic over Kw.

The positive-shell proof first gives a chart or its equation (4) with \(\nu(T)\ge7\), also at this endpoint. Thus \(H=D^7T\) is integral. Use the translation \(H=J+X^7+X^2\) and its J-column in the transition rectangle. Move constants in K to the known side as needed. If J=0, the whole point is already recovered from X and the shifted ordinate. If X=1, use J and the ordinate instead. Below \(k=\nu(J)\ge0\) is finite. A simple residue root over a retained field is recovered by residual t-adic Hensel followed by coarse Hensel, as in the previous charts.

For \(k<1/2\), among X-dependent terms \(D^5 X^7J^4\) uniquely leads and has a nonzero X-derivative. At \(k>1/2\) the leading group in X is the pure \(D^3 X^7(1+X^{10})^3\); its derivative is nonzero unless \(\bar X=1\). Indeed every element of \(\mathbb F_2((t))\) algebraic over \(\mathbb F_2\) belongs to \(\mathbb F_2\), since any finite constant field injects on t-adic reduction into \(\mathbb F_2\). At \(k=1/2\) put \(A=D^{1/2}J\), a unit. The additional term in the leading group is \(D^3X^7 A^4\). Thus a stall requires
$$
  \bar A^2=(1+\bar X^5)^3 .
$$
This is impossible for \(\bar X=1\).

## Resolving the remaining nonconstant residue

Suppose the last equality holds. Put \(\xi=\bar X\ne0,1\) and \(M=1+\xi^5\ne0\). As \((\bar A/M)^2=M\), the expression \(\theta=(1+\bar A/M)/\xi^2\) squares to \(\xi\). Then \((1+\theta^5)^3=\bar A\) by squaring. The derivative in \(\theta\) is nonzero. Hence there is an exact unit P in \(K(A)^{h_v}\) at residue \(\theta\) satisfying
$$
 A=(1+P^5)^3,\qquad X=P^2+R,\qquad \nu(R)>0 .
$$
The zero R case retains P and the ordinate. Every nonzero rational function in P over \(\mathbb F_2\) is a coarse unit because \(\theta\) is transcendental over \(\mathbb F_2\).

Write \(L=1+P^5,\ N=1+P^{15}+P^{20}\). Substitute \(J=D^{-1/2}L^3,\ X=P^2+R\). Expand and replace a square monomial by its square root using an exact Artin–Schreier shift until at least one variable exponent is odd. Writing terms as \(D^a C(P)R^j\), the complete list with \(a-j/2\ge1\) is below.

| a | j | C(P) |
|---|---|---|
| 3 | 3 | \(P^{28}L^8\) |
| 5/2 | 2 | \(P^{21}L^{10}\) |
| 2 | 1 | \(P^{14}L^4 N^2\) |
| 3/2 | 0 | \(P^7 L^6 N^2\) |
| 3/2 | 1 | \(L^5\) |

All terms have \(a\le3\), and terms of scale \(a>3/2\) have \(j\ge2a-3\). The table results by expanding each original term as \(D^{a-j/2}(P^2+R)^i(1+P^5)^{3j}\). [Exact support and envelope checks](scripts/quintic_b40_endpoint.py)

Put \(h=\nu(R)>0\). At \(h<1/2\) the cubic term has the lowest weight, with nonzero residual R-derivative. Compare the weights at both endpoints \(h=0,1/2\): only this term attains the minimum at both endpoints. At \(h>1/2\) the pure term \(D^{3/2}P^7L^6N^2\) uniquely leads, with nonzero P-derivative. At \(h=1/2\) put \(Z=D^{1/2}R\). The four terms of scale \(D^{3/2}\) factor as
$$
 P^7 L^4(P^7 Z+L^2)(P^7L^2 Z+N)^2.
$$
The Z-derivative is nonzero except when \(\bar Z\) is the residue of \(N/(P^7L^2)\). The only term at the next scale D is \(D L^5 Z\). All remaining scales are strictly smaller than D and remain so under bounded translations of Z.

Put \(Z=N/(P^7L^2)+Q\) on that final branch, so \(\nu(Q)>0\), allowing zero. The top scale now has coefficients \(P^{28}L^8\) at \(Q^3\) and \(P^{36}L^6\) at \(Q^2\), by \(N+L^4=P^{15}\). Remove the square \(D^{3/2}P^{36}L^6Q^2\) by a shift of scale \(D^{3/4}\). At scale D the coefficient is \(L^5Q+L^3N/P^7\). Its constant-in-Q part has derivative \(L^2/P^8\ne0\), since \(N+L P^{15}=1\). For \(0<\nu(Q)\le1/6\), the top cubic's scaled Q-derivative is simple, including its tie with the pure term. For \(\nu(Q)>1/6\) or Q=0, the pure term leads and has simple P-derivative. These two-scalar charts recover the original variables by the displayed formulas and inverse ordinate shifts.

## The smaller closed-residue cases

It remains to consider \(\bar X=1,\ k>1/2\). Put \(R=X-1,\ r=\nu(R)>0\) (this R belongs to this chart). Expand the J-column and peel all square monomials. The minimum among R-dependent terms is
$$
 \min(-5+r+4k,\ -3+7r,\ -2+3r,\ -1/2+r),
$$
with respective R-exponents 1,7,3,1. The minimum among J-dependent terms is
$$
 \min(-5+r+4k,\ -5+5k,\ -3+6r+k,\ -3/2+k).
$$
One additional term of weight \(-2+2r+k\) also attains the J minimum when \(r=1/4\) and both of the last two linear terms attain it. There are no unlisted minimizing terms for \(r>0,\ k>1/2\). To verify these claims write the weight as \((j/2-a)+ir+j(k-1/2)\). Discard triples \((j/2-a,i,j)\) strictly dominated coordinatewise. For each remaining nonvertex, the linked script certifies a coordinatewise lower convex combination of the four indicated vertices. The only non-strict combination is the extra linear term.

For \(r\ge1/2\) use the R-chart if its \(J^4R\) term strictly precedes the other three. Otherwise \(k\ge\min(3/4+r/2,9/8)\) and the J-chart has simple linear derivative from its last term. Indeed \(k\ge1\) and \(r+3k\ge7/2\), with equality possible at \((r,k)=(1/2,1)\). There a quartic term ties the linear term but has zero derivative. The other two J weights strictly exceed the last one. This proves the second claimed transfer range.

For \(0<r<1/2\), strict minima in the R chart also transfer. If \(r<1/4\), a remaining tie requires \(k=1/2+3r/2\). If \(1/4<r<1/2\), it requires \(k=3/4+r/2\). If \(r=1/4\), the R chart gives \(k\ge7/8\). For \(k\ge13/12\) at this last r the J-derivative is the normalized sum of the three linear coefficients, \(\bar V^6+\bar V^2+1\) for \(V=D^{1/4}R\). This is nonzero since \(V^3+V+1\) has no root in \(\mathbb F_2((t))\). The possible tied quartic at equality has zero derivative. Consequently the remaining vertical segment lies in \(7/8\le k<13/12\). A stall additionally requires cancellation of the leading derivative on the indicated locus. These are restrictions on the specified projected charts.

## The open vertical segment closes

On \(r=1/4,\ 7/8<k<13/12\), the pure R-derivative above forces \(\overline{D^{1/4}R}=1\). The [upper-ray proof](QUINTIC_B40_UPPER_RAYS.md) gives the subsequent vertical changes. The independent support calculation below checks them directly from the original J-column. Put \(x=D^{1/4}R+1,\ H=D^{7/8}J,\ \gamma=D^{-5/32}\). Write \(q=\nu(x)>0,\ h=\nu(H)\in(0,5/24)\). If an intermediate coordinate below is exactly zero, the defining substitutions express the original pair rationally in the remaining scalar, and retaining it and the ordinate suffices.

For each chart, expand the original J-column over \(\mathbb F_2\) in its two new coordinates, peel square monomials and set aside terms in K. Record a monomial \(D^a V^i W^j\) by the triple \((-a,i,j)\). With both coordinates of strictly positive value, any coordinatewise dominated triple has strictly greater value than a dominating one. Listed below are **all coordinatewise minimal monomials**, before any branch-specific comparisons. The first chart uses \(X=1+D^{-1/4}(1+x),\ J=D^{-7/8}H\). The next two use the indicated substitutions in those expressions. [Exact chart checks](scripts/quintic_b40_upper_rays.py)

| Scalar coordinates | Coordinatewise minimal monomials |
|---|---|
| \(x,H\) | \(D^{5/4}xH^4,\ D^{5/4}x^5,\ D^{5/8}H,\ D^{5/8}x^3,\ D^{5/16}x\) |
| \(x,T\), where \(H=x+T+\gamma\) | \(D^{5/4}xT^4,\ D^{5/4}x^7,\ D^{5/8}T,\ D^{5/8}x^3,\ D^{1/4}x\) |
| \(W,K_1\), where \(T=xW,\ x=W^2+K_1\) | \(D^{5/4}K_1^7,\ D^{5/4}W^8 K_1^3,\ D^{5/8}K_1^3,\ D^{5/8}WK_1,\ D^{5/8}W^3,\ D^{1/4}K_1,\ D^{1/8}W\) |

In the first row neither of the last two terms is minimal. For \(q\le5/24\), compare them to \(D^{5/4}x^5\); for \(q>5/24\), compare them to \(D^{5/8}H\). Whenever \(D^{5/8}H\) attains the minimum its H-derivative works, since the other potentially minimal H-exponents are zero and four. Otherwise a stall requires equality of the first two weights and cancellation of their x-derivatives. Thus \(q=h<5/32\) and \(\overline{H/x}=1\). The strict inequality follows from comparison with \(D^{5/8}H\) at \(q=h\).

In the second chart \(\nu(T)>q\). In its row the last two terms are strictly above \(D^{5/4}x^7\) because \(q<5/32\). If \(D^{5/8}T\) attains the minimum the T-derivative works. Otherwise a stall again requires equality of the first two weights and cancellation of their x-derivatives. Thus \(\nu(T)=3q/2\) and \(T^4/x^6\) has residue one. Put \(W=T/x\). Then \(\nu(W)=q/2<5/64\) and \(\nu(K_1)>2\nu(W)\), since \(T^2/x^3\) also has residue one.

In the last row \(D^{5/4}K_1^7\) strictly exceeds \(D^{5/4}W^8K_1^3\) in value because \(\nu(K_1)>2\nu(W)\). Every term of scale at most \(D^{5/8}\) other than \(D^{5/8}W^3\) strictly exceeds that term, using both of the last bounds. Whenever the cubic in \(K_1\) attains the minimum its \(K_1\)-derivative works, including the tie. Otherwise the pure cubic in W has simple derivative. This proves transfer throughout the stated open vertical. The junction \(k=7/8\) is a separate case.
