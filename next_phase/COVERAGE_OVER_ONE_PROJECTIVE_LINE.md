# The universal input can be one projective line

Put k=F_p(t) and K=F_p((t)). Under the standing resolution input, deciding the universal–existential theory of (K,t) is computably many-one equivalent to deciding whether a projective morphism onto the fixed target P¹ covers all its K-points. The source can be taken regular and projective over k. Its dimension is unrestricted.

## Compactifying the p-basis packing

Start with the [reduction to a smooth projective family](SMOOTH_PROJECTIVE_COVERAGE_REDUCTION.md) X→B over one nonempty principal open B in affine d-space. It tests coverage of B(K). Add dummy affine base parameters, also pulling X back, until the number of base coordinates is q=p^e≥d. One can take e≥1. The new B remains dense open in affine q-space, and B(K) is dense in K^q. The family is smooth over the smooth base and has geometrically integral positive-dimensional fibers. Trivial input cases can be processed separately.

In projective coordinates [T:X_0:…:X_{q−1}], use the rational map
\[
       \rho:\mathbb P^q\dashrightarrow\mathbb P^1,\qquad
       [T:X]\longmapsto [T^q:\sum_{i<q}t^i X_i^q].
\]
It has no K-rational point of indeterminacy. At T=0, vanishing of the other coordinate would contradict linear independence of 1,t,…,t^{q−1} over K^q (here K^q in the field-theoretic phrase denotes the subfield of q-th powers). Every K-point at infinity maps to infinity. On the affine chart the packing (x_i)↦Σ t^i x_i^q is a bijection onto K. It is a homeomorphism, since the valuations of its nonzero summands lie in distinct classes modulo q; its inverse reads the q Cartier coordinates.

Embed the original family as a closed subset of B×P^s. Take the projective closure of its graph under ρ in P^q×P^s×P¹. Over B the graph is the original projective family. Resolve the closure relative to the complement of this smooth open and retain the projective projection to P¹. The standing resolution supplies a **regular** projective source isomorphic over the graph on B. Over the imperfect field k regularity need not imply geometric smoothness. The extension K/k is separable since these fields share p-basis t, hence regularity persists over K, and each K-rational point of the regular base change is smooth over K. The pointwise proof of equivalence below already works before this resolution. Projective graph closure and a resolution are effective under the standing existence hypothesis by finite-presentation search: one can verify the projective modification is an isomorphism over the given dense open and verify regularity over k by the absolute Jacobian criterion using the p-basis t. Equivalently spread the presentation over F_p[t] after clearing denominators and check regularity on the generic t-fiber by restricting to a suitable dense open of the t-line. Regularity at those points is computed on the smooth-ground-field presentation before localization; this does not require geometric smoothness of the k-fiber.

If X(K) covers B(K), the projective image contains ρ(B(K)), dense in P¹(K). The image is closed by compactness, so covers P¹(K). Conversely take any b∈B(K) and the finite target value ρ(b). A K-point of the closed graph above it has a P^q(K)-coordinate satisfying the homogeneous graph identity. Absence of rational indeterminacy forces this coordinate to be affine and equal to b by injectivity of packing. The original witness must then lie in X_b, since X is closed over B. This remains true after any source resolution mapping to the graph. The converse decision reduction expresses coverage of a given projective morphism by a universal block over the target and an existential block over its projective graph.

The map in this proof is generically inseparable: the target coordinate is a sum of q-th powers times fixed constants. Encoding all universal variables over one projective curve is therefore compatible with a large critical locus. Imposing conditions on the geometric generic fiber would be an additional restriction.

## A tame local test, and the scope of critical values

For comparison, consider a proper map from a smooth variety over K to a smooth curve, a rational target point b with parameter a, and a rational point above it. Suppose that in smooth local source coordinates the pullback of a is a unit times a strict normal-crossing monomial \(\epsilon\prod_{j=1}^s u_j^{e_j}\), with the displayed u_j vanishing at the point. Suppose at least one e_j is prime to p. On a sufficiently small coordinate box the ratio of ε to its value c at the center has a unique e_j-th root near 1. Absorb it in that coordinate; the resulting change of variables has invertible derivative at the center. Shrinking around the center gives a box in the new coordinates. Its image on the punctured target near b is precisely the products c∏u_j^{e_j} with u_j in the chosen balls around zero. With g=gcd(e_j) prime to p, unit outputs are the leading unit class of c times (O^×)^g. This follows directly from Bézout on the finite list of exponents, and all principal units are g-th powers. For sufficiently large valuations the reachable ones are precisely v(c) modulo g: after the finite lower cutoffs the numerical semigroup of the e_j contains every sufficiently large multiple of g. Thus each such chart contributes an explicit finite union of valuation and leading-residue classes.

If all rational points of the compact fiber over b have such tame charts, finitely many suffice. Off their union compactness excludes further rational witnesses in a sufficiently small target neighborhood. Hence coverage near b has a finite test there. This is a criterion with local monomial and tame hypotheses. If one also has a supplied finite list of exceptional target values and smooth rational neighborhoods everywhere else on the compact target, compactness and Hensel give the finite open-cover test on the remainder. Critical values of the rational points, critical values over the algebraic closure, and the values at which **every** witness is critical are three different conditions.

Even a generically submersive map from smooth affine space can have a critical locus dominating a curve in characteristic p. For instance
\[
           f(x_0,\ldots,x_{p-1},y)=\sum_{i<p}t^i x_i^p+y^{p+1}
\]
has all derivatives zero when y=0, and every element of K occurs there. Every value also has a smooth K-witness at y=1. Closing its graph projectively and resolving relative to the affine source preserves these examples. Thus generic differential rank at the generic point of the source does not supply a finite set of exceptional values. In the radial deformation of packing a finite set of *rational* critical values can suffice to encode the two-block problem. The obstruction is then concentrated at the wild fiber; tame normal-crossing analysis does not apply just from finiteness of rational critical values.

## Stronger normalization with smooth geometric fibers away from finitely many values

Under the same hypothesis the full two-block problem reduces to coverage by a regular projective k-variety over the fixed target P¹ with the following additional properties.

* The map is smooth over the complement of an effectively specified **geometrically finite** set. There its fibers are smooth geometrically integral complete intersections of quadrics of positive dimension.
* Every finite K-rational base value lies in that good open. Infinity is the only possible K-rational exceptional value.

Here is the construction. By the [compact polynomial image reduction](WILD_GERMS_ENCODE_COMPACT_POLYNOMIAL_IMAGES.md) take finitely many integral polynomial maps G_j with images in O^{q−1}, q=p^e, whose joint coverage of that box is equivalent to the initial sentence. Dummy output and input coordinates pad to q−1. For a scalar z with 0≠z∈tO test the following disjunction, with all witnesses s,w integral:
\[
 z\equiv t^r s^q\left(1+\sum_{l=1}^{q-1}t^lG_{j,l}(w)^q\right)
                                      \pmod {z^2 O},
       \qquad 0\le r<q .
\]
If horizontal coverage holds then there is an exact solution for each z. Choose r=v(z) mod q and unpack z/t^r=Σ t^l d_l^q. The minimum valuation is in class zero, so s=d_0≠0 and each d_l/s is integral. Choose j,w realizing that vector.

If a∈O^{q−1} is omitted, use
\[
            z_k=t^{qk}(1+\sum_{l=1}^{q-1}t^l a_l^q),\qquad k\ge1 .
\]
These fail the disjunction for all sufficiently large k. Otherwise fix j,r on an infinite subsequence of successes. The factor multiplying t^r s^q is a unit and the error has value ≥2qk, so r=0 and s=t^k h_k for a unit h_k. Divide by t^{qk} and take a convergent subsequence of the h_k and w_k. The normalized errors tend to zero. The distinct digit classes of the limiting equation force h=1 and G_j(w)=a. This is a contradiction. This argument supplies arbitrarily small rejecting z without a computable bound on the first rejection.

Use integral idempotent selectors in the local quotient O/z²O to encode the finite disjunction by simultaneous polynomial congruences. Apply the [smooth quadric construction](SMOOTH_PROJECTIVE_COVERAGE_REDUCTION.md) with parameter z and precision A=z². All coefficients of the input congruences are integral for z∈tO. It gives homogeneous quadrics perturbed by independent coefficients A^{2m+2}δ in each slot, where m is the number of rows after introducing the circuit wires. For each such z the equivalence of K-point existence with the original congruences holds for **every** integral perturbation. This holds even before imposing geometric smoothness. The equivalence uses the integrality guards at infinity and the slack-variable Jacobian estimate in the cited note.

Fix a nonzero discriminant polynomial whose nonvanishing in the full coefficient space gives smooth complete intersections of the specified positive dimension. At z=t the scale A^{2m+2} is nonzero and perturbations in (k∩O)^L are Zariski dense. Search these tuples for one giving a nonzero discriminant at t and fix it for the entire family. The resulting discriminant D(z) is a nonzero polynomial over k (clear any harmless coefficient denominators). Consequently the projective family over the open z≠0, D(z)≠0 already has smooth geometrically integral fibers there, including over the geometric generic point. This is a discriminant computation on a **single scalar**; generic smoothness of the total-space projection by itself would not establish this conclusion.

For the final base change take any integer ℓ>1 prime to p. Choose an integer M≥2 large enough that D(z)≠0 for every nonzero z with v(z)≥M−1. This can be done directly by expanding D(z)=z^a(c_0+c_1 z+...), with c_0≠0, and making v(c_i)+i(M−1)>v(c_0) whenever i>0 and c_i≠0. Set
\[
                         z=\frac{t^M}{u^\ell-t}.
\]
This is a nonconstant rational function on P¹, with its unique zero at infinity. There are no K-rational poles since v(t)=1 is not divisible by ℓ. At finite u∈K we have v(u^ℓ−t)≤1, hence v(z)≥M−1. Thus every finite K-rational u lies in the pullback of the good open. Over the algebraic closure the excluded set is finite, and can be listed as a finite closed subscheme by the polynomial equations for zeros, poles, and D.

The affirmative input covers every finite u, because every one of its test congruences is soluble by the horizontal coverage argument. For a negative input, infinitely many of the rejecting z_k occur in the range of the displayed rational function on K. Choose large k with qk≡M modulo ℓ (possible since q is a power of p). Then t+t^M/z_k has valuation M−qk divisible by ℓ. After removing that power of t its residue is 1. Its unit factor has an ℓ-th root by Hensel, so t+t^M/z_k=u^ℓ for some u∈K. At this finite u the fiber is smooth projective and has no K-point.

Finally close the pulled-back projective family over P¹ and resolve the closure relative to its smooth open. Projective closure and this resolution preserve the displayed smooth fibers over the good open. A nonempty smooth proper family with all geometric fibers integral over the integral good open has an integral total space there; its closure is taken with the reduced structure. In the affirmative case compactness of the projective source image gives coverage at infinity from the dense finite K-values. A rejecting finite u remains rejecting after the closure and resolution, since both preserve the original fiber there. This proves the claimed normalization. It does not impose arithmetic transversality or tame monomial behavior at the exceptional fiber. The number and positions of the other, non-K-rational geometric bad values may depend on the input.

## A strict normal-crossings boundary at the exceptional fiber

The stronger normalization can impose two additional conditions simultaneously. The outer digit exponent in the scalar test may be fixed to q=p, and the projective source may be resolved so that the reduced inverse image of the finite exceptional set is a strict normal-crossings divisor.

For the exponent, use the [single integral polynomial reduction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md). It gives a polynomial g:O^n→O whose surjectivity is equivalent to the original common-quotient test. Use the horizontal map (w,v)↦(g(w),v) with p−2 free scalar identity coordinates, omitting these when p=2. It has p−1 outputs and is onto O^{p−1} exactly when g is onto O. Thus the outer radial test above uses q=p for any size of input. The number of arguments of g, the resulting witness dimension and the number of circuit quadrics are allowed to grow. This does not bound the multiplicities introduced by a subsequent resolution.

For the divisor, let E on P¹ be the finite reduced closed set of excluded base values in the stronger construction, including infinity. On the reduced projective graph closure use the full inverse image of E with its reduced structure as the boundary for strict log resolution. All singular points of this closure are in the boundary: over the complementary open the total space is smooth over the smooth base. The standing resolution theorem supplies a projective modification which is an isomorphism over the complementary open, has regular source, and has strict normal-crossings reduced boundary support. All the fiber and coverage arguments above therefore still hold.

At a K-rational point P over infinity let a be a local parameter of P¹ at infinity, so that a vanishes at infinity. Over k the boundary components and their strict normal-crossing intersections are regular. Since K/k is separable, base change preserves regularity; at a K-rational point each passing intersection is smooth over K, of its expected codimension. In particular the local equations of the passing components are part of a regular system of parameters at P and extend to étale K-coordinates there. All passing components lie over infinity, since E is finite. The regular local ring at P is factorial, so the support and multiplicities of the Cartier divisor defined by a give
\[
                           a\circ f=\epsilon\prod_{j=1}^r u_j^{e_j},
                      \qquad \epsilon(P)\ne0,\quad e_j\ge1.
\]
This statement concerns the support of the boundary and smoothness at its rational points. It imposes neither tameness on the e_j nor a nonzero horizontal derivative of ε on their intersections. If the rational exceptional fiber has no point the assertion about its local charts is vacuous.

Thus a uniform decision procedure for such resolved projective coverage problems would decide the full two-block field fragment. The geometric hypotheses here can be used together: one rational exceptional base value, smooth complete intersections on the good open, strict normal crossings at the boundary of a regular source, and the fixed outer encoding exponent p. This construction makes no claim that the projective source is rational.
