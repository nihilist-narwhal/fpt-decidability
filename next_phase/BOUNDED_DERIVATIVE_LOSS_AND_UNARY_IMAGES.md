# Derivative loss characterizes uniform control on unary disks

Fix K=F_p((t)), O=F_p[[t]], and a polynomial degree bound d. For f∈K[X] nonconstant of degree at most d and c∈O write f(c+Z)−f(c)=Σ_{i≥1} a_i(c)Z^i. For a source disk c+t^rO with integer r≥0, define
\[
 \mu=\min_{i>0}(v(a_i(c))+ir),\qquad
 \Delta_f(c,r)=\min_{i>0,\,p\nmid i}(v(a_i(c))+ir)-\mu .
\]
Ignore zero coefficients in minima and put Δ=∞ if the derivative vanishes identically. For nonzero z let ac_L(z) mean the unit t^{-v(z)}z reduced modulo t^L, where L≥1 is a fixed integer. This leading residue is uniformly field-definable with named t: for a unit representative λ of a residue modulo t^L and E=(p−1)p^e with p^e≥L, take the union over 0≤j<E of
\[
                      t^j\lambda (K^\times)^E(1+t^L O).
\]
Taking E-th powers makes every unit 1 modulo t^L. The choice of j accounts for all valuations. This definition and its complement (the other residues and zero) have existential descriptions.

For an arbitrary family of such polynomials the following are equivalent.

1. The losses Δ are uniformly bounded over all its polynomials and all integral source disks.
2. There exist fixed integers B,L such that the image of **every integral source disk**, under every polynomial in the family, is determined by the valuations, zero tests and ac_L of differences from B target centers. Centers may be chosen afresh for each polynomial and source disk but must then work for every proposed output.

One can use finite Boolean combinations with Presburger value conditions in (2). The necessity holds even if arbitrary functions of these finitely many measurements are allowed. Constants present in a family are treated separately by their singleton images.

## Computing the output phases

Suppose Δ≤C throughout the family. More generally than a disk, allow a source guard on x∈O using zeros, valuations, Presburger tests, and ac_D of finitely many univariate rational expressions in x, with D≥1 fixed. A disk itself uses one affine valuation guard. Use the [derivative-root and guard-root center construction](TAME_PHASES_AND_UNBOUNDED_CENTERS.md). Its list length depends only on d and on the sum of the guard polynomial degrees, independently of C and coefficient heights. Partition O into individual centers and nearest-center phases with x=c+t^r V, V a unit of prescribed first residue. Nearest-center exclusions only depend on that first residue. On each admitted phase the derivative at x attains its Gauss value, by the nearest-root argument. The same is true of the full guard numerators and denominators themselves, so after normalizing each by its Gauss value its evaluation is a unit on the phase. Consequently all the guard data, including ac_D, depend only on V mod t^D within that phase.

For the proof put g(V)=(f(c+t^r V)−f(c))/t^μ. This polynomial has integral coefficients. At every point on the chosen phase
\[
                              v(g'(V))=\Delta_f(c,r)\le C .
\]
Set L=max(2C+1,D+C). Inspect every residue V_* modulo t^L in the phase which satisfies the guard. Its piece of the output may be tested by the congruence
\[
                  (y-f(c))/t^\mu\equiv g(V_*)\pmod {t^L O},
\]
where the normalized target must be integral. The union of these congruence classes is exactly the image of the guarded phase. Each actual input produces a listed residue. Conversely, for a proposed output satisfying the test, the equation for g has error of value ≥L at V_*, with derivative value δ≤C. Hensel gives an exact solution congruent to V_* modulo t^{L−δ}, including if the initial error is zero. Since L>2δ and L−δ≥D≥1, the original residue phase and all guard tests persist. No assertion that this corrected input stays in its original mod-t^L class is needed.

The algorithm uses no variable field-valued cross-section. The normalized coefficient of V^i is zero modulo t^L if v(a_i)+ir≥μ+L. Otherwise use the finite gap j=v(a_i)+ir−μ and the known ac_L(a_i) multiplied by t^j in O/t^L. The normalized target is treated in the same way using y−f(c). For a guard polynomial use its full Gauss value, including its constant coefficient; the fact that it attains the Gauss value permits calculation of its leading D digits by the same finite recipe. Quantify r in Presburger arithmetic, enumerate the first residue phases and the finite residues V_*, and eliminate r. The only field measurements on the output concern differences from the centers f(c). At individual input centers evaluate the guard directly.

One can certify the data without guessing genuine algebraic derivative roots. Check on all nonempty nearest phases that the full guard initial polynomials and the initial polynomial for f' do not vanish at the input phase, and impose Δ≤C on those phases. The initial polynomial for f' uses its own Gauss value. These are finite residue conditions and Presburger formulas in r; all can be checked on a guessed list of field centers with the parameters retained. Genuine best approximants provide a valid list. Requiring such a certificate and applying the finite output description, or its negation, gives effective existential membership and omission on any family promised to satisfy the bound. Iterating guarded unary operations can increase the required residue depth through the formula for L.

## Necessity by a compact coefficient limit

Suppose there are polynomials and source disks with losses tending to infinity, allowing loss ∞. Normalize source and output as above. This gives g_j∈O[V] of degree ≤d, with zero constant and at least one unit nonconstant coefficient. The affine source and target changes are bijections on the disks and preserve the meaning of bounded target-center complexity. Compactness and the fixed degree give a subsequence converging coefficientwise and uniformly on O to a nonconstant g_∞∈O[V]. At least one nonconstant coefficient stays a unit along a subsequence. All terms of degree prime to p tend to zero. Thus g_∞(V)=H(V^p) for some nonconstant H∈O[V]. Its image on O is infinite and compact. It has Haar measure zero since at any depth n its image has at most p^{ceil(n/p)} residues: the integral polynomial H respects congruences, and this is the number of possible p-th powers modulo t^n. In particular it contains no open ball.

If all g_j(O) were determined by B centers and fixed ac_L, pass to a further subsequence on which each center converges in the compact space P¹(K), padding the lists if necessary. Choose y∈g_∞(O) distinct from every finite limiting center. A sufficiently small fixed ball around y has constant valuation and leading-L data relative to every center in every sufficiently late list. Indeed a difference of inputs of valuation at least v(y−center)+L leaves these data unchanged. The valuations v(y−center) eventually stabilize for a finite limiting center and tend to minus infinity for a center tending to infinity. Uniform convergence shows that g_j(O) meets this ball for all sufficiently large j; the constant measurements force it to contain the whole ball. For any point in the ball choose preimages and take a convergent subsequence in O. Uniform convergence puts the point in g_∞(O), a contradiction. Thus unbounded loss defeats the proposed uniformity even using only source-disk guards.

The source restrictions matter. For the fixed f(X)=X^p(X−1), disks about zero have unbounded derivative loss, but f(O) itself is precisely the union of residue classes with residues r(r−1), r∈F_p. Every represented residue has a lift at a smooth residue point, using r=1 for residue zero and r≠0 otherwise, since f'=X^p. Other branches can therefore conceal the offending disks in the unrestricted image.

The linear dependence on C in the residue bound cannot in general be replaced by a sublinear one with bounded center count. Take f_N(X)=X^p+t^N X and N=pk. On a disk of exponent r the loss is max(0,N−(p−1)r), so its maximum is N. Modulo t^N the image consists of the p-th powers. At depth N−L, 1≤L<N, there are p^{ceil((N−L)/p)} possible prefixes of such powers. In each of these balls choose an actual output and alter its digit at exponent N−1, which is forbidden modulo t^N. A center outside the ball sees identical leading-L data and valuation at both points. Thus at least p^{ceil((N−L)/p)} centers are needed to describe the full image at that residue depth.

## Recognizing the uniform bound

Under the standing resolution and the [effective closure result for existential fibers](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md), there is also a decision procedure for boundedness over any existentially specified family of coefficient tuples of degree ≤d. Form the existential set S⊂O^d of normalized coefficient vectors
\[
       g_i=a_i(c)s^i/u,\qquad c\in O,\quad 0\ne s\in O,\quad u\ne0 ,
\]
as the chosen polynomial ranges over the family, requiring all g_i integral and at least one unit. Its members use a denominator of the correct minimum valuation; any normalization by a unit factor has the same loss. The space of integral vectors with at least one unit is compact and closed. Unboundedness is equivalent to the closure of S meeting the zero locus of all coordinates g_i with p∤i. Indeed the minimum valuation of these coordinates is precisely Δ. Compactness gives the limiting vector in one direction, and approaching any such vector forces unbounded loss in the other. The case of an actual vector with all these coordinates zero is included. An empty family of nonconstant polynomials yields empty S and a vacuous bound.

The closure predicate is effectively existential under the standing hypothesis, so the existence of this limiting vector is an existential decision problem. If the loss is bounded, search integers C and decide the existential test for a tuple with loss >C until this test fails. This obtains a numerical bound. With further external parameters left free the **unboundedness** locus has the same effective existential description by taking closure in the normalized-vector coordinates fiber by fiber. This use of resolution concerns recognizing the coefficient-family hypothesis; the phase theorem and its necessity are unconditional for the standard field.
