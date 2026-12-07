# Two reductions on a polynomial fiber

Use the launchpad's standing embedding of models of \(T_{\rm imp}\), a positive base precision \(M\), and integral witnesses. The results below are conditional on the project transfer theorems specified for each. The first applies to arbitrary bivariate polynomials. The second applies to a polynomial over a unit-Jacobian center curve.

## A trace center at the required precision

Let \(f(W)=F(x_2,W)\in K_2[W]\) at an upper witness \(w\), and let \(a\) be its actual leading coefficient after specialization. The zero or constant fiber transfers via the corresponding coefficient guards in the single parameter. For a nonconstant fiber list its algebraic roots \(\eta_i\) with multiplicity and put \(s_i=v(w-\eta_i)\), using the unique extension of the Henselian valuation. For a root \(\xi\) put \(h=v(w-\xi)\). Test
\[
                         v(a)+\sum_i\min(s_i,h)\ \ge M.                 \tag{1}
\]
Every closest root passes (1), since the product formula then gives exactly \(v(f(w))\). A more distant root can also pass when the witness has spare precision.

**Criterion.** If some root passing (1) generates a finite separable extension \(L/K_2\) of ramification index prime to \(p\), T3 transfers the original row. In particular this holds for every polynomial of degree less than \(p\) in either variable, with arbitrary degree in the other variable, arbitrary coefficients and arbitrary rank. The criterion at higher degree explicitly depends on a root passing (1).

**Proof.** If \(w\) is already a root, it is algebraic over \(K_1(x_2)\) and the dimension argument below applies to \(w\) itself. If \(h\le0\), replacing \(w\) by zero costs at most the truncation in (1), since \(w\) is integral. Now take finite \(h>0\). For degree prime to \(p\) one can use the ordinary mean of the conjugates of \(\xi\). Here is a weighted mean which also handles unramified degree divisible by \(p\).

Write \(f_0=[Lv:K_2v]\) and \(e=e(L/K_2)\). The residue field is finite and the field is defectless by A1, so \([L:K_2]=ef_0\). The roots of \(T^{p^{f_0}}-T\) lift all residue constants by simple Hensel. They give a copy of \(\mathbb F_{p^{f_0}}\) in \(L\), generating over \(K_2\) an unramified subextension of degree \(f_0\) (a primitive constant has irreducible residue polynomial of that degree). Take a finite-field constant \(u\) of trace \(1/e\) to \(\mathbb F_p\). Such an element exists by separability of finite fields, including when \(p\mid f_0\). Trace transitivity gives \(\operatorname{Tr}_{L/K_2}(u)=1\). Put
\[
                         w'=\operatorname{Tr}_{L/K_2}(u\xi).
\]
Each conjugate of \(u(\xi-w)\) has value at least \(h\), hence \(v(w'-w)\ge h\). Thus \(w'\) is integral, and \(v(w'-\eta_i)\ge\min(s_i,h)\) for every root. Equation (1) gives \(v(f(w'))\ge M\). Every summand defining \(w'\) is algebraic over \(K_1(x_2)\): its constant is algebraic over the prime field and its root satisfies the specialized polynomial. In particular the replacement lies in \(K_2\) and is algebraic over the original one-parameter field.

If \(x_2\) is algebraic over the base, relative algebraic closure (L3) puts both coordinates in the base. Otherwise the locus of \((x_2,w')\) over \(K_1\) is an integral curve. Its function field is regular over \(K_1\) by the standing separability of \(K_2/K_1\) and relative algebraic closure. The upper tuple lies on its smooth open since it is its generic point over the base. Apply T3 to that open with the original integrality and precision guards. This avoids any need to transfer auxiliary roots, their distances, or a factorization to the base. For degree below \(p\) every closest root has degree below \(p\), hence is separable with ramification index prime to \(p\). The same argument applies if only the *specialized* fiber degree is below \(p\).

At the first boundary, if the specialized fiber has degree exactly \(p\) and is reducible over \(K_2\), every irreducible factor has degree below \(p\). This includes a power of a linear factor. The trace criterion therefore settles the entire reducible fiber. If the degree-\(p\) fiber is separable irreducible but unramified, the weighted mean still applies. The remaining degree-\(p\) fibers for this argument are the irreducible totally ramified separable ones and the irreducible purely inseparable ones. This is a statement about the actual specialization over the upper field.

## Residue factorization without a monic leading coefficient

Let \(F(q,X)\) have fixed degree bound \(N\), with integral regular coefficients on a unit-Jacobian center curve. Suppose its specialized residue polynomial at the upper point is nonzero. For a positive-precision witness \(x\) of residue \(r\), let \(G_0=(X-r)^m\) be its full root factor and \(H_0=\bar F/G_0\). More generally one can take any monic residue factor containing the witness root with coprime complementary factor. Seek a monic \(G\) of degree \(m\) and integral \(H\) of degree at most \(N-m\) with \(GH=F\). Keep the zero leading slots of \(H_0\) as unknowns.

The \(N+1\) coefficient equations have differential \((U,V)\mapsto UH_0+G_0 V\), with \(\deg U<m\) and \(\deg V\le N-m\). A kernel vector has \(G_0\mid U\) by coprimality, hence \(U=V=0\). Equal dimensions give a unit Jacobian. Multivariate Hensel yields the factors at the upper point. Adjoin their coefficients to the center with these equations and the unit-minor guard. This is again a one-dimensional unit-Jacobian chart by the [multi-equation chart argument](CURVE_RESIDUE_DEGREE.md). Since \(H(x)\) is a unit, \(G(x)\) has the original precision. Any integral transferred factorization and witness to \(v(G(x))\ge M\) reconstruct the original row at \(M\). No division by the original leading coefficient occurs.

In characteristic two, multiplicity one gives a linear row and multiplicity two gives exactly the variable monic degree-two row of T17-Curve. Thus both transfer, at arbitrary total degree. In particular every upper witness for
\[
                    F(W,X)=X^2+D(W)+\sum_{j>2}c_j(W)X^j
\]
is covered when the higher coefficients have positive valuation at that witness. An arbitrary integral linear term in \(X\) is also allowed. This includes arbitrary integral \(D(W)\) with a surviving lower \(W\)-power. In Lab 4 the residue polynomial in \(X\) is \(X^2+\overline{D(w)}\) and \(c_3=t^{14}\). All 22 reported witnesses therefore fall under this theorem, at their original precision. No Cartier splitting or coupled lift is required for this family. For the specific benchmark, the earlier single-tame-monomial reduction with \(p=2,j=3\) already applies after exchanging the variables. The new factorization also permits many simultaneous higher terms.

The two reductions leave distinct tasks. A residual polynomial which vanishes identically gives no finite residue multiplicity. For the trace criterion a residual obstruction requires every root inside the precision bound to generate an inseparable or wildly ramified extension. One still needs a method for such roots in general.

The [exact regression check](../notes/verify_nonmonic_residue_transfer.py) verifies the coefficient identities of 192 non-monic factorizations and the corrected square example from the launchpad.
