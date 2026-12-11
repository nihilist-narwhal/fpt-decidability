# Smooth empty hypersurfaces of index one at the \(C_2\) bound

Let \(K=\mathbb F_p((t))\), \(O=\mathbb F_p[[t]]\), and \(K_e=\mathbb F_{p^e}((t))\). For every positive multiple \(d\) of six there is a smooth degree-\(d\) hypersurface in exactly \(d^2\) variables with no projective \(K\)-point but with points over both \(K_2\) and \(K_3\). A second construction gives the same conclusion for every \(d\ge p+10\), with no divisibility condition. These results use no resolution hypothesis.

Both types of examples are Fano and have index one. The index is the greatest common divisor of the degrees of the closed points. A zero-cycle of degree one can use negative coefficients. An effective zero-cycle of degree one would be a rational point. A third construction below defeats all extension-point tests up to any prescribed degree bound, including ramified extensions.

## Preserving selected points while smoothing a norm form

Choose an \(\mathbb F_p\)-basis of \(\mathbb F_{p^d}\), and let \(N_d\) be its degree-\(d\) norm in those \(d\) coordinates. With \(d\) blocks \(Z_j\) of \(d\) variables, start with

\[
                   G_0=\sum_{j=0}^{d-1} t^j N_d(Z_j).
\]

For a nonzero block over \(K\), \(v(N_d(Z_j))=d\min_i v(Z_{ji})\): normalize by its smallest coordinate valuation and take the residue norm of a nonzero vector. The nonzero summands have distinct values modulo \(d\). On every normalized integral projective input the value of \(G_0\) belongs to \([0,d-1]\), because at least one block contains a unit. Adding any form with coefficients in \(t^dO\) preserves emptiness.

For \(e=2,3\) dividing \(d\), the algebra \(\mathbb F_{p^d}\otimes_{\mathbb F_p}\mathbb F_{p^e}\) is a product of \(e\) fields, cyclically permuted by the constant Galois action. Put a primitive idempotent into the first block and zero into all other blocks. Its norm vanishes. Its geometric projective orbit has length \(e\), since different primitive idempotents are not proportional. This gives two distinct separable closed points with five geometric points altogether. Denote this reduced union by \(Z\); it is defined over \(\mathbb F_p\).

Consider the degree-\(d\) forms vanishing on \(Z\). Over an algebraic closure they separate first jets off the five points. At any other point choose one hyperplane through each prescribed point missing the test point. Their product is a unit there, and forms of remaining degree \(d-5\ge1\) span first jets there. At a prescribed point, do this for the other four points and multiply by a linear form vanishing at the chosen point, then by powers of a linear form nonzero there. This spans the possible first derivatives subject to the fixed zero. In projective ambient dimension \(s=d^2-1\), singularity at a free point imposes \(s+1\) independent linear conditions on the space of forms, and varying that point uses only \(s\) dimensions. Singularity at each fixed point imposes \(s\) independent conditions. The incidence of singular forms has proper closed image, by properness of projective space. Thus smooth members form a nonempty open set, also when \(p\mid d\).

The form \(G_0\) belongs to this linear system. In a basis over \(\mathbb F_p\), perturb it by \(t^d\) times any tuple from \(O\). Such tuples are Zariski dense, so some perturbation is smooth. This is also an effective selection over \(\mathbb F_p(t)\): enumerate polynomial coefficients in that tuple and check geometric smoothness until success. The two constant points are retained exactly.

## Every sufficiently large degree at fixed \(p\)

Write \(b_1,\ldots,b_d\) for the residue basis and \(g(T)=N_d(b_1T+b_2)\) for its binary restriction in affine coordinates (here \(N_d\) acts on the displayed field element). Its leading coefficient \(c=N_d(b_1)\) is nonzero. Select monic irreducibles \(q_2,q_3\in\mathbb F_p[T]\) of degrees two and three. Let

\[
                    D=(T^p-T)q_2^2q_3^2 .
\]

By the Chinese remainder theorem choose \(h_0\) of degree \(<p+10\) equal to \(g\) modulo \(T^p-T\), to \(q_2\) modulo \(q_2^2\), and to \(q_3\) modulo \(q_3^2\). Put \(h=h_0+cD T^{d-(p+10)}\). Let \(H(X,Y)\) be its degree-\(d\) homogenization. The form \(H\) agrees with the binary norm at every \(\mathbb F_p\)-rational vector, including at infinity by the leading coefficient. It has a simple zero at a root of each \(q_e\) in the chart \(Y=1\).

In block zero replace the norm by

\[
 N_d\!\left(\sum_i b_i X_i\right)+H(X_1,X_2)-N_d(b_1X_1+b_2X_2).
\]

On every residue vector this takes the original norm value. Consequently the valuation argument over \(K\) still applies. Over \(\mathbb F_{p^e}\) the simple binary zero in block zero survives after setting the other coordinates to zero. Its nonzero \(X_1\)-derivative remains a unit over \(O_{K_e}\). Even after an arbitrary perturbation with coefficients in \(t^dO\), Hensel's lemma supplies a \(K_e\)-point by varying only \(X_1\). Smooth forms form a nonempty Zariski open in the unrestricted coefficient space (the first-jet argument above with no fixed points applies). Choose a sufficiently small smooth perturbation there. The empty example therefore exists for all \(d\ge p+10\).

More generally, for any finite list of distinct integers \(e\ge2\), replace \(q_2^2q_3^2\) by the product of one \(q_e^2\) per degree. The same proof gives an empty smooth equality-case hypersurface with a point in every listed \(K_e\), for every \(d\ge p+2\sum e\). Retaining the first two variables and deleting any of the other variables preserves the residue obstruction and the displayed simple zeros. Smoothing in the resulting coefficient space gives the same conclusion below \(d^2\) variables, including the Fano range \(d<n\le d^2\).

## All extension degrees up to a prescribed bound

**Theorem.** For every \(B\ge3\) there are arbitrarily large squarefree \(d\) with the following property. For every \(n\) with \(d<n\le d^2\), there is a smooth degree-\(d\) hypersurface \(X\subset\mathbb P_K^{n-1}\) with no \(K\)-point and with \(X(L)\ne\varnothing\) for **every** finite extension \(L/K\) of degree \(2\le[L:K]\le B\). This includes wildly ramified and purely inseparable extensions. In fact the conclusion holds for every finite extension whose degree has a prime divisor at most \(B\).

Let \(P\) be the finite set of primes at most \(B\). Take \(d\) the product of those primes and one further prime, large enough that \(d>2\sum_{\ell\in P}\ell^2\). Use the cyclic algebra

\[
       D=\bigoplus_{0\le j<d}K_d z^j,\qquad
       za=\sigma(a)z,\quad z^d=t,
\]

where \(\sigma\) acts by \(p\)-power Frobenius on the constants and fixes \(t\). This central simple algebra of degree \(d\) is division: the minimum of \(v(a_j)+j/d\) is unique and is additive under multiplication of nonzero elements, by multiplying the unique leading terms. Its reduced norm is a form of degree \(d\) on \(d^2\) variables, vanishing only at zero over \(K\).

For each \(\ell\in P\) let \(D_\ell\) be the subalgebra generated by \(K_\ell\) and \(z_\ell=z^{d/\ell}\). It is the degree-\(\ell\) cyclic algebra with \(z_\ell^\ell=t\) and generator \(\sigma^{d/\ell}|_{K_\ell}\), since \(d\) is squarefree. Two of these vector subspaces intersect in \(K\): their nonzero exponents \(i d/\ell\), \(0<i<\ell\), are disjoint, and their constant extensions meet just in \(K\). Choose an \(n\)-dimensional \(K\)-subspace \(V\subset D\) containing all the \(D_\ell\), possible by the bound on \(d\). In \(\mathbb P(V)\) keep the closed subsets

\[
          Z_\ell=\{\operatorname{Nrd}_{D_\ell}=0\}
                    \ \subset\ \mathbb P(D_\ell).
\]

They have geometric dimension \(\ell^2-2\), as becomes evident from the matrix determinant over an algebraic closure. They are disjoint: the only projective intersection of two ambient linear subspaces is the scalar identity point, which is invertible. The reduced norm of \(D\) restricts to the \(d/\ell\)-th power of the reduced norm of \(D_\ell\). Over a splitting algebraic closure this is the determinant on \(d/\ell\) copies of the standard module for the matrix algebra of size \(\ell\). Thus all \(Z_\ell\) lie on the initial form \(G=\operatorname{Nrd}_D|_V\).

If \(\ell\mid[L:K]\), then \(Z_\ell(L)\ne\varnothing\). Indeed, write \([L:K]=ef\) for the ramification index and residue degree; the equality holds for finite extensions of a complete local field with finite residue field, including inseparable extensions. If \(\ell\mid f\), then \(L\) contains the constant extension \(K_\ell\), and \(K_\ell\otimes_K L\) supplies a nontrivial idempotent in \(D_\ell\otimes_K L\). It is nonzero and noninvertible. If \(\ell\nmid f\), then \(\ell\mid e\) and \(E=LK_\ell/L\) is unramified of degree \(\ell\). The norm from \(E\) onto the units of \(L\) is surjective: first use the multiplicative norm on finite residue fields, then the surjective residue trace on each successive quotient of principal units, and take the limit by completeness. A uniformizer of \(L\) has norm its \(\ell\)-th power. Thus \(t\), of normalized \(L\)-value \(e\), equals \(N_{E/L}(a)\) for some \(a\in E\). In \(D_\ell\otimes_K L\), \(w=a^{-1}z_\ell\) satisfies \(w^\ell=1\). Both factors in \((w-1)(1+w+\cdots+w^{\ell-1})=0\) are nonzero by the cyclic algebra basis. This gives a noninvertible nonzero element even when \(\ell=p\).

It remains to retain those entire subvarieties on a smooth hypersurface. In the degree-\(d\) linear system vanishing on their union, first jets span off the union. For a point outside \(Z_\ell\), a form of degree at most \(\ell\) vanishing on \(Z_\ell\) is nonzero at that point: take a linear form if outside its linear space, or extend the norm polynomial off that linear space otherwise. Multiply one such factor for each \(\ell\). Enough degree remains to prescribe the first jet of the product by varying its final factor. At a point of \(Z_\ell\), combine the nonvanishing factors for the other \(Z_j\) with arbitrary linear forms cutting out \(\mathbb P(D_\ell)\), and pad the degree with a power of a linear form nonzero at the point. Possible derivatives span at least the \(n-\ell^2\) normal directions, strictly more than \(\dim Z_\ell\). Thus the incidences of singular forms, both off the prescribed union and along each \(Z_\ell\), have dimension strictly below the dimension of the system. This uses no smoothness of the determinantal subvarieties. Properness of \(\mathbb P(V)\) makes the total singular incidence image closed.

Finally \(G\) is bounded away from zero on the normalized integral input tuples by compactness. All sufficiently small coefficient perturbations in this linear system stay empty over \(K\). Such perturbations are Zariski dense, so a smooth one exists. Retaining \(Z_\ell\) preserves all the indicated extension points at once.

## Which point tests fail

For the examples with \(e=2,3\), each point over \(K_e\) has degree exactly \(e\) because \(e\) is prime and there is no \(K\)-point. Their degree difference is one, so the index is one. For any smooth degree-\(d\) hypersurface in \(n>d\) variables, adjunction gives \(-K_X=\mathcal O_X(n-d)\), and the projective hypersurface sequence gives \(\chi(\mathcal O_X)=1\). These invariants also occur for smooth degree-\(d\) hypersurfaces with a \(K\)-point (use the same first-jet construction through a rational point).

Moreover, if a constant Brauer class \(\alpha\in\operatorname{Br}(K)\) vanishes in \(\operatorname{Br}(K(X))\), its restriction to the regular integral \(X\) vanishes by the injection of the Brauer group of a regular integral variety into the Brauer group of its function field. Evaluating at the two points and applying restriction–corestriction gives \(2\alpha=3\alpha=0\), hence \(\alpha=0\).

In fact the same constant-kernel obstruction is unavailable for *any* smooth projective hypersurface of dimension at least three in projective space, independently of its index. The Grothendieck–Lefschetz theorem for the Picard group of a smooth projective complete intersection gives \(\operatorname{Pic}(X_{K^{\rm sep}})=\mathbb Z[\mathcal O_X(1)]\); in this dimension the restriction from the ambient projective space is an isomorphism. The generator is defined over \(K\). Hence the invariant Picard group is already the image of \(\operatorname{Pic}(X)\), and the Picard–Brauer exact sequence gives an injection \(\operatorname{Br}(K)\to\operatorname{Br}(X)\). Composing with the function-field injection gives the assertion. The elementary two-point proof above suffices for the constructed examples. Other Brauer or unramified invariants remain separate questions.

For any absolute bound \(B\), the negative examples in the theorem answer *yes* for every nontrivial extension of degree at most \(B\), while a smooth rationally pointed hypersurface of identical degree and ambient dimension answers *yes* to exactly the same list. Degree-two and degree-three points already provide a short zero-cycle certificate. The comparison concerns the profile of extension-point answers. It does not bound the power of tests that use the equations, or rule out extension degrees growing with the input.
