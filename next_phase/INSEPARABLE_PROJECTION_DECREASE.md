# A dimension decrease for inseparable projections

**Outcome.** For an arbitrary existential ring predicate Φ(c,x) over the named Laurent field, the condition that its x-fiber contains some open ball has an effective existential description with c still free. Under the standing resolution hypothesis the corresponding sentence is decidable. A determinant on finitely many sampled points certifies the answer, at digit depth depending only on the witness count and p. A separate descent gives a finite decomposition into relatively open smooth images. Prescribing the center of the ball already encodes the full universal-existential coverage question. The proofs and this distinction appear below.

Fix a field k of characteristic p with p-basis {t}. Examples are k = F_p(t) and K = F_p((t)). Evaluate all point predicates in K, with the displayed embedding of k and the same p-basis. Write L(a) for the unique p-tuple satisfying
\[
                  a=\sum_{i=0}^{p-1}t^i L_i(a)^p.
\]
On K this coordinate change is a homeomorphism onto the Cartesian power: the summands have distinct valuations modulo p. The construction below works in every dimension and degree. It measures a change in an algebraic projection. It does not measure the complexity of a valued-field embedding.

## The construction on a dense chart

Let X be a smooth integral k-variety of dimension n, and f:X → A^m a dominant morphism. Write r for the rank of its differential at the generic point. Assume r<m. Renumber the coordinates so that z=(f_1,...,f_r) have independent differentials. Shrink X to a dense open U on which z:U → A^r is smooth.

In F=k(X), the elements t,z_1,...,z_r extend to a p-basis. This follows from smoothness over k and independence of the dz_i over k. Differentiating the unique expansion in p-basis monomials shows that an element with differential over k in the span of the dz_i belongs to F^p(t,z). In particular, for each j>r there are rational functions h with
\[
 f_j=\sum_{0\le a,\alpha_i<p}t^a z^\alpha h_{ja\alpha}^p .
\]
Shrink U to remove their poles. These are identities in a function field. With inputs over F_p(t) their certificates can also be sought by enumerating rational functions and checking identities.

Replace U by the fiber product U' over A^r along the map from A^{pr} which packs each block s_i into \(\sum_k t^k s_{ik}^p\). The projection U'(K) → U(K) is bijective. The scheme U' is smooth over A^{pr}, of dimension n+(p−1)r. It is integral on the generic chart: adjoining the (p−1)r free entries s_{ik} for k>0 gives independent transcendentals, and the r remaining p-th roots have independent radicands, as witnessed by their dz_i components. Equivalently the fibers of U' → U are geometrically irreducible, and U' is smooth over k.

In each expression for f_j, substitute the packed z_i. Collect terms whose t-exponents agree modulo p and absorb p-th powers into the coefficients. This gives regular functions H_{jk} on U' satisfying
\[
                     f_j=\sum_{k=0}^{p-1}t^k H_{jk}^p .
\]
The new map g:U' → A^{pm} has coordinates (s,H). Exactly on K-points,
\[
                           g(U'(K))=L(f(U(K)))
\]
with L applied to each target coordinate. Consequently a test involving several outputs continues to use the same witness.

Against the displayed ambient target, source dimension minus target dimension drops from n−m to
\[
                 n-m-(p-1)(m-r).
\]
This decrease applies equally when g fails to dominate its new target.

## Finite descent for open images and thin exceptions

At a nondominant component, retain the image predicate together with its containment in a proper closed algebraic subset of the current target. Such a subset has empty interior over K. After undoing the coordinate changes it is still closed and nowhere dense, with membership in the containing subset expressed by polynomial equations in iterated L-coordinates.

At a dominant full-rank component, the smooth locus of the map is open dense in the source. Its image on K-points is open by the henselian implicit function theorem. Process the lower-dimensional complement over the same target. At a dominant deficient-rank component use the construction above, processing its discarded lower-dimensional source separately over the original target. On each edge that has to be continued, source dimension minus ambient target dimension drops. At dominant nodes this integer is nonnegative, so the finitely branching tree terminates.

For a singular source component, first pass to its smooth open and handle its complement. If an integral component is everywhere geometrically nonreduced generically, its K-points lie in a proper algebraic subset. Indeed there is a nilpotent equation modulo the ideal after extending scalars by k^{1/p}. Expanding that equation in the basis of k^{1/p} over k gives equations vanishing on all K-points, by the shared p-basis. At least one is new. This reduces dimension. The argument also follows geometrically by taking the Zariski closure of its K-points over K, which is geometrically reduced. These reductions only discard open sets disjoint from the tested K-points.

Thus an existential polynomial image over K is a finite union of open images from smooth charts and images confined to explicitly described thin sets in unpacked coordinates. Inequations in existential input can be encoded by inverse variables. Recognizing a point outside a smooth open image, or describing the actual support inside a thin containing set, can still involve the original quantifier difficulty. A union of open images on a noncompact domain need not have a finite subcover.

## A second decrease along the generic branch

It can be useful to continue a single dominant branch *inside* its new image closure W, even if W is a proper subset of A^{pm}. For example, for f(y)=y^{p^h}, the closure is again a line and the geometric generic fiber dimension stays zero. Its multiplicity drops by p.

Here is the general valuation-free statement. Allow a smooth integral target Y of dimension m, use étale coordinates on a dense chart Y → A^m, and retain the old point of Y in the unpacked target \(Y\times_{A^m} A^{pm}\). Such coordinates preserve differential rank. For the construction above, let d=n−m and M be the maximum length of the local ring at a generic component of the geometric generic fiber. For g to the reduced closure W of its image define d' and M' in the same way. Then
\[
 d'\le d,\qquad d'=d\quad\Longrightarrow\quad p^{m-r}M'\le M.
\]

Indeed, the function field of W contains the old target field and the (p−1)r free s-coordinates algebraically independent even over k(X). Hence dim W ≥ m+(p−1)r. This proves the dimension bound. The image closure is generically smooth over k: its function field is a subfield of the separably generated k(U'), and is separable over k (linear disjointness from k^{1/p} is inherited by subfields). Thus one can again choose étale coordinates on a dense open of W.

Suppose d'=d. At a geometric generic point b' of W, the coordinates s are fixed. Its image b is a geometric generic point of Y in the same algebraically closed overfield. Restrict to the smooth z-fiber in U. Locally, the old fiber over b is defined there by m−r equations
\[
 \ell_j^p=0,\qquad
 \ell_j=\sum_k t^{k/p}\big(H_{jk}-H_{jk}(b')\big),
 \quad j>r,
\]
where H_{jk}(b') denotes the corresponding target coordinate. Fixing the étale target coordinates selects b locally. The new fiber is a closed subscheme of the old one and its ideal contains all the ℓ_j. Both geometric generic fibers are pure of dimension d, as follows by extending their respective function fields to algebraic closures. Thus every generic component of the new fiber is a generic component of the old fiber in this chart. The local ring R of the smooth z-fiber at that point is regular of dimension m−r. The ℓ_j form a parameter sequence. In this Cohen–Macaulay ring,
\[
 \operatorname{length} R/(\ell_1^p,\ldots,\ell_{m-r}^p)
  =p^{m-r}\operatorname{length}R/(\ell_1,\ldots,\ell_{m-r})
  \ge p^{m-r}\operatorname{length}R/I_{\rm new}.
\]
Extending an algebraically closed geometric generic ground field preserves component lengths. This proves the claim. Reindexing the ℓ here only changes their labels.

The pair (d,M) therefore strictly decreases lexicographically under the deficient-rank move on the dominating generic component even after replacing the target by W. This proves termination of that generic chain. Restrictions to an exceptional source followed by changing the target to its image closure have different generic fibers. The generic pair alone gives no common decrease for those restrictions; the final section introduces maxima over all fibers. Also, a generically smooth map may have empty K-fibers over an open set. A terminating generic chain alone gives no test for membership in its image.

## Comparison and a local test at ramified values

P-basis differentiation, Weil restriction, étale coordinates, parameter-ideal multiplicities and the henselian open mapping theorem are classical. The repository already uses coordinate unpacking and finite-depth lambda strata. The result recorded here is the projection construction and its dimension and multiplicity accounting; no priority claim is made. Compare [Weil–Frobenius restriction](../phase4_r4_cf_engine/AS_DEFECT_LATERAL_STRIKES.md), [earlier fiber stratification](TRACK3A_ALLDIM_FORALL_EXISTS.md) and [the sentence-level bottleneck](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md).

For comparison, take finitely many separable rational maps P¹ → P¹ and a K-rational branch value b. In local parameters at each K-rational preimage the map is x=c u^e h(u), where h(0)=1 and the power series converges. On a small enough ball, for p prime to e, taking the e-th root of h and changing parameter to u h(u)^{1/e} shows that the punctured image is exactly the coset c(K^×)^e near b. For p dividing e, on the source shell v(u)=k the normalized unit is an e-th power times a factor congruent to 1 modulo t^{k−C} for some fixed C. Among units modulo t^{k−C} the p-th powers occupy a fraction tending to zero. A missing tame valuation class and leading unit therefore cannot be filled by finitely many wild branches: it gives a fixed positive fraction on arbitrarily deep shells. Compactness of P¹(K) excludes other preimages sufficiently close to b. This gives an exact local coverage test by the tame cosets (and b itself). It illustrates which information the open-mapping argument loses at a boundary. In higher relative dimension, the single map \(x=\sum_{j<p}t^j y_j^p\) is surjective although its entire differential vanishes. The dimension-changing construction handles precisely this example by unpacking x.

## Deciding whether a family has interior

For an existential ring formula Φ(c,x), in the standard Laurent field the following conditions on a fixed c are equivalent.

1. The solution set in K^m has positive additive Haar measure, allowing infinite measure.
2. It contains an open ball.
3. One of the full-rank smooth charts in the ambient-target tree at c has a K-point.

Indeed, images of nonempty smooth charts are open. Every other leaf lies in a polynomial zero set after iterated coordinate unpacking. Such a zero set is Haar-null, by induction on the number of variables and Fubini on compact boxes. The unpacking map is a locally compact additive group isomorphism. It transports Haar measure up to a positive scalar, so these leaves have outer measure zero. In particular the whole existential set is measurable for completed Haar measure. The multiplicity comparison is unnecessary. For coefficients in F_p(t), the finite chart construction and the standing existential decision theorem already decide these conditions.

There is also a uniform version with c free. Work in the recursively axiomatized theory T of henselian, nontrivially valued fields of characteristic p with named p-basis {t} and v(t) nonzero in Γ/pΓ. These conditions ensure that the packing homeomorphism and all finite open/nowhere-dense arguments used above hold in every T-model. Express the interior assertion as a valued-field formula I(c) saying that some ball is contained in Φ(c,K^m). Then one can effectively find an existential formula equivalent to I(c) modulo T.

To see uniformity, put Φ in existential polynomial-system form, allowing a finite disjunction and encoding inequations by inverse variables. Enumerate the following certificate shapes for a disjunct F(c,x,y)=0. Fix an unpacking depth e, let Z denote p^e m free target coordinates, and let P(Z) denote their iterated packing. Use a finite number of auxiliary variables V and the same number of equations G(Z,V)=0, together with a polynomial D defining a principal open D≠0. Specify a point (Z₀,V₀) with G=0, D≠0 and det(∂G/∂V)≠0. Specify witness regular functions Y in the localized coordinate ring, allowing denominators powers of D. Certify the identity F(c,P(Z),Y)=0 in that coordinate ring by numerator identities: after clearing and multiplying by a further power of D, each numerator must equal a displayed polynomial combination of the G. For fixed numbers of variables, polynomial degrees and denominator exponents, existence of all coefficients, point coordinates and multipliers is existential in c. The possible shapes are effectively enumerable.

Each certificate implies I(c) by multivariable Hensel at the specified point with Z varying and continuity of the packing homeomorphism. Conversely apply the ambient-target tree over the model itself. If the fiber has interior, a smooth full-rank leaf has a rational point, since finitely many closed nowhere dense sets cannot contain a ball. Its chart maps to the original polynomial system and the original x is the iterated packing of its target. At the rational point, a smooth morphism admits a local étale presentation over the target with extra relative affine coordinates. Freeze those extra coordinates at their point values. A standard local Jacobian presentation of the resulting étale chart, localization and the original witness coordinate functions supply exactly a certificate of the form above. Polynomial identities persist under localization and the base change which freezes the extra coordinates. This reasoning uses the same model for the geometry and the witnesses, so the fixed parameter tuple may be arbitrary.

The theory T together with I(c) and the negation of every certificate is inconsistent. Compactness gives a finite list of shapes whose disjunction is equivalent to I modulo T. Dovetail formal T-proofs of such equivalences to compute one. The output is existential in the field language with t; the valuation is used in T and the input interior assertion. This gives a decision procedure for the parameter-free question under the standing existential decision theorem, and a uniform formula for the family. It tests a specific pattern with a freely chosen ball and universal test points inside it. It gives no bound on the first ball in terms of an input precision.

For compact projected relations with closed image in a smooth target such as K^m, full coverage is equivalent to density of the union of the open leaves: a missing nonempty open subset has positive measure, and a covered open subset cannot lie in the finite thin remainder. The interior procedure decides existence of an open image, and does not decide density. In particular the argument does not handle complements of general existential images. Earlier [fiber-size moments](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md) decide a different test about all inputs at every finite quotient under a bounded-diversity hypothesis. Earlier [perfect-field interior results](../notes/moonshot_wave13.md) concern the perfect hull or tilt. None of these comparisons establishes publication priority.

## Quasi-finite maps

For a quasi-finite original map there is a stronger termination statement. Use L equal to the maximum local length over *all geometric fibers*, finite for any fixed finite-type quasi-finite map by its local factorization into an open immersion and a finite map (or finite affine covers and degree bounds). Restricting the source to an open or a reduced locally closed subvariety cannot increase L. Factoring through the reduced closure of the target image preserves the fibers over that closure.

When the map is dominant and quasi-finite into a smooth target of dimension m, the smooth source has n=m. On the z-smooth chart considered above, take any geometric point in a new fiber and the corresponding old fiber point. The old fiber is zero dimensional. In the smooth z-fiber local ring of dimension m−r its local ideal is again the parameter sequence of p-th powers displayed above. The new ideal contains the corresponding linear combinations ℓ_j. The same local length computation proves that every new local length is at most L/p^{m−r}; the new map remains quasi-finite since each new fiber is a closed subscheme of the corresponding old fiber. This holds over exceptional target points as well as the generic one.

For this class one may restrict every target to the true reduced image closure and build the entire tree. Pass to a dense smooth locus of the target and source before applying the construction; the exceptions have lower source dimension. A smooth full-rank leaf is open relative to its current target. On restrictions L does not rise and source dimension strictly decreases after passing to the genuine exceptional source. On deficient-rank transformed branches L strictly decreases, even if source dimension grows. Thus the pair (L, source dimension) proves termination of this true-image recursion for quasi-finite maps. On lower-dimensional target closures an open image is only relatively open. Its complement and boundaries still need analysis to decide full coverage by several such images. For positive-dimensional fibers the all-points finite length L used here is unavailable. The final section replaces it by a maximum over components of maximal fiber dimension.

The uniform interior conclusion also follows directly from the relative Łoś–Tarski preservation theorem. Suppose K₁ embeds in K₂ as models of T and I(c) holds in K₁. Use the geometry over k=K₁. A smooth full-rank chart has a K₁-point and polynomial identities mapping its points to Φ. Base change to K₂ retains the smooth point and identities. Its image contains a ball in unpacked coordinates over K₂, hence contains a ball in the original coordinates after packing. Thus I(c) is preserved by these embeddings. The relative existential preservation theorem applied to this formula with constants for c gives an existential equivalent modulo T, and proof enumeration is effective. This shorter proof gives an existential formula in the valued-field language. The explicit certificates above give the ring-language version when the input is an existential ring formula. In the standard Laurent field the valuation-ring test also has the existential definition
\[
       x\in O\quad\Longleftrightarrow\quad \exists z\ (z^p-z=t x^p);
\]
the right side follows by Hensel for integral x, and for v(x)<0 the negative valuation 1+p v(x) is not divisible by p. The complement is expressed by existence of u∈O with txu=1. This handles negated valuation-ring atoms in the usual existential decision reduction for the standard field. The displayed ring definition uses v(t)=1 and discretely ordered values, additional hypotheses beyond T.

## Termination after restricting to true image closures in all dimensions

There is a stronger accounting than the generic pair or the quasi-finite case above. For each nonempty finite-type map to its reduced image closure, define D to be the **maximum dimension of all geometric fibers**, L to be the **maximum local length at generic points of dimension-D components among all geometric fibers**, and n to be the source dimension. The two maxima depend on the whole map, including exceptional fibers. To see that L is finite, use finitely many fixed affine presentations over target charts. The specialized affine ideals have bounded generator degrees in a fixed number of variables. The standard uniform degree bound for Gröbner bases, with one total-degree-compatible term order, bounds the degrees of generators of their initial ideals over every geometric target point. There are only finitely many such monomial ideals. The filtered Hilbert functions of all fibers on these charts therefore range over a finite list. In dimension D their degrees bound each top-component local length by the associativity formula for multiplicities: degree is the sum of the generic lengths times the component degrees. Every generic point being tested lies on one of the affine charts, where its component still has dimension D. The proof below needs finiteness, with no numerical estimate as algorithm input.

Restricting the source to a reduced locally closed proper exceptional subset cannot increase D. If D stays the same, any dimension-D component of a new fiber coincides generically with a dimension-D component of the old fiber. Taking a quotient of the old Artinian local ring cannot increase its length. Replacing the target by the reduced closure of the image preserves the fibers over image points, including after extension to algebraically closed fields. Thus the genuine lower-dimensional source exceptions decrease (D,L,n) lexicographically. Reducing or decomposing a component at the start can be treated as ordinary finite preliminary bookkeeping before applying these moves.

Before the rank-deficient move, keep a dense smooth chart of both spaces and shrink over the dense target open on which geometric fibers have dimension d=n−m. Such an open exists for a dominant map, by generic flatness and the fiber dimension theorem. Process the exceptional source independently by the restriction just described. On the good chart each new geometric fiber is a closed subscheme of the corresponding old geometric fiber, since its target point fixes s and imposes the new H values. Thus D_new ≤ d ≤ D. If D_new=D, pick any dimension-D component of any such new fiber. It is a generic component of the old fiber of dimension d=D. In the smooth z-fiber its regular local ring has dimension (n−r)−d=m−r. The identical parameter-power calculation gives local length at most L/p^{m−r}. Consequently a rank-deficient transformed branch strictly lowers (D,L,n) even after replacing its target by the true closure W. Over a dominant full-rank piece, keep the relatively open smooth image and process the source complement. A restriction to the dense open chart of a target is handled together with its lower-dimensional exceptional preimage; dominant generic images ensure that this preimage is proper. The recursion terminates on each branch.

Topologically, the K-points of an étale target-coordinate chart Y after unpacking are identified homeomorphically with those before unpacking, since the fiber product retains y and its uniquely determined coordinates. Closing up the image in the unpacked target and then taking a relatively open chart therefore yields a locally closed subset of the preceding target. Local closedness is transitive along a finite tower of these charts. Each terminal smooth image is relatively open in its current target. It follows that every existential ring-definable subset of K^m is a finite union of locally closed sets in its valuation topology, with the leaf predicates represented by smooth images over their current targets. These relative target charts may contain difficult support predicates. Neither the description nor the descent decides effective complementation of the open images. In particular the argument does not eliminate unrestricted alternation or transfer an arbitrary mixed valued-field witness.

## Why prescribing the center of the ball changes the question

For any existential predicate Φ(c,w) with w an m-tuple, introduce one new scalar v and a new m-tuple u. Form the existential predicate
\[
 H(c,u,v)\quad\Longleftrightarrow\quad
 v=0\ \lor\ \exists w\,(u=vw\ \land\ \Phi(c,w)).
\]
The origin is an interior point of H(c,−,−) if and only if Φ(c,w) holds for every w. Indeed if Φ fails at w, every ball around the origin contains (vw,v) for some sufficiently small nonzero v, and this point fails H. If Φ holds everywhere, H is the entire space.

Thus even a single prescribed center already encodes unrestricted universal quantification over an existential test. The uniform result above concerns existence of some ball. A *uniform existential description* of prescribed-center interior would be stronger still: applying the construction to the quantifier-free negation of an existential matrix would give existential descriptions of complements of existential formulas. Iterating those descriptions handles all quantifier depths. This last implication requires uniform formula translation in the target theory, beyond decision of isolated sentences.

## A fixed-depth polynomial test and a finite witness for interior

Suppose Φ(c,x) has h existential field variables and a quantifier-free ring matrix, with m≥1 free x-coordinates. Use its constructible presentation directly: each conjunction gives a locally closed subspace in the original m+h variables by imposing polynomial equalities and restricting to the principal open where the required inequations hold. Hence the starting source dimension minus target dimension is at most h, without introducing an extra dimension for inverse variables. On each ambient-target branch a digit-unpacking move costs at least p−1 in this integer. Only a dominant node, with nonnegative value, can make such a move. The last move may take the integer below zero. Thus a common sufficient digit depth for all leaves is
\[
                      E=1+\lfloor h/(p-1)\rfloor .
\]

For S=Φ(c,K^m), empty interior is equivalent to the existence of a nonzero polynomial P over K vanishing on all of L^E(S). Indeed when S has empty interior the full-rank leaves have no K-points. The finitely many remaining leaves each satisfy a nonzero polynomial at some depth ≤E. Pull that polynomial up to level E by the required block packings. It is still nonzero, since the polynomial packing map is dominant (for instance specialize all but the first entry of each block to zero and use injectivity of exponent multiplication in a polynomial ring). Multiply the finitely many resulting polynomials. For an empty union take P=1. Conversely a nonzero polynomial cannot vanish on any open ball over an infinite valued field, and L^E is a homeomorphism. This statement applies over every model of T, taking geometry over that model.

One can therefore use particularly simple existential certificates for nonempty interior, uniformly in c. For D≥0 let V_D consist of the monomials in p^E m variables of total degree ≤D and let q=|V_D|. The formula F_D(c) asks for q points of S with a nonzero determinant of their V_D-evaluation matrix after unpacking each point to depth E. Unpacking is expressed by the unique polynomial packing identities, so F_D is existential. By linear algebra F_D says exactly that L^E(S) satisfies no nonzero polynomial identity of degree ≤D. The previous paragraph proves in every T-model
\[
                       I(c)\quad\Longleftrightarrow\quad
                       \bigwedge_{D\ge0} F_D(c).
\]
The theory T plus a named c, ¬I(c), and every F_D(c) is inconsistent. Compactness gives a finite bound D_Φ, because F_D strengthens as D increases. Since T is recursively enumerable one may search proofs over D to compute a bound with T proving \(\forall c\,[I(c)\leftrightarrow F_D(c)]\). This proof uses neither resolution nor a prior decision procedure for sentences with alternating quantifiers. Resolution enters when applying the existential decision procedure to the resulting sentence over the standard field. The bound on digit depth is explicit; the proof search for the degree bound supplies no practical running-time estimate.

Accordingly the relative preservation argument above does not presuppose a model-complete T. One first establishes upward preservation along embeddings of T-models using the smooth-chart witness. The usual relative preservation theorem, with c named by constant symbols in both models, then gives existential equivalence. The independent determinant argument provides a direct compactness proof without invoking the preservation theorem.
