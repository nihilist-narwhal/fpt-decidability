# Keeping the witness on a curve, with an application to products

Proof draft, 10 December 2026. A lower axiom asserting “a base point or an obstruction” suffices for a bare curve point. That disjunction alone does not locate a *particular* upper point subject to mixed conditions with another coordinate. Here is a strengthening of the lower scheme available from the [unmarked model construction](UNMARKED_CURVE_CERTIFICATE.md), with a different consequence.

## An atlas for pointed and pointless curves alike

Work first over the standard DVR. For every fixed projective presentation of a smooth projective geometrically integral curve of genus at least two, take the bounded partial contraction constructed in the earlier note, even when the curve has a rational point. Use a bounded graph of a **generic-fiber isomorphism** with the input, so that a point on that fiber can be read in either set of coordinates. The graph has bounded degree and genus, hence a bounded equation presentation. An alternative explicit encoding requires a smooth geometrically integral generic target and rational maps in both directions whose compositions agree generically with the identities. Degree bounds for both maps follow from the homogeneous-form argument of the [second audit](UNMARKED_CURVE_SECOND_AUDIT.md), using each source Hilbert polynomial in turn. Generic identities and the nonvanishing domains are algebraic tests. A birational map of these smooth proper curves extends to an isomorphism. Birational maps with controlled inverses on a common open would already suffice for a generic upper witness.

For every rational reduction center q on a chosen affine chart one of the following bounded statements holds.

- No section modulo $t^2$ reduces to q.
- Some $n-1$ model equations in n affine coordinates have independent gradients at q.
- There are $n-2$ selected equations G, one further equation F, a critical lift c reducing to q, and multipliers $\lambda$ as in the node calculation. The quadratic Taylor term of $F-\sum\lambda_jG_j$ at c restricts to a nonsingular binary quadratic form on the common residue tangent plane to G. Here nonsingularity requires nondegenerate polar form, including in characteristic two.

Indeed a regular total center is either relatively smooth or excluded modulo $t^2$. A multiple contracted chain is also excluded modulo $t^2$. A contracted chain of multiplicity one has ordinary nodal reduction. The critical lift and multipliers exist regardless of solubility, or whether the node is split. Thus the same degree bounds give an enumerable lower scheme true in the standard field, requiring these charts **also for pointed curves**. It can be adjoined to the lower theory. The point-or-exclusion scheme on its own need not imply the strengthened axioms. All deductions below using this atlas have the same geometric proof-draft status as the construction.

## One scalar describes the original upper point

Let the lower field K satisfy the atlas, with the henselian defectless, residue-field, value-group and p-basis hypotheses of the project. Let E/K be any henselian fine immediate extension. Let P be a point of one of the curves over E. Its K-locus has dimension zero or one. In the first case $P\in C(K)$ by defectlessness. In the second let $q'$ denote its affine integral coordinates on the model after projective normalization, and q their common reduction. The first chart alternative is impossible. On a smooth chart, fix the one free coordinate r at its actual value in E. The other coordinates belong to $K(r)^h$ inside E by multivariable Hensel uniqueness with the specified residue.

On a nodal chart the displacement from c can have nonstandard value. If $q'=c$ there is nothing to lift. Otherwise choose $e\in K$ with $v(e)=\min_i v(q'_i-c_i)>0$, using immediacy, and put $D=(q'-c)/e$. Its reduction is a **nonzero** vector in the tangent plane. At D consider the system
$$
 e^{-1}G(c+eD)=0,\qquad
 e^{-2}\bigl((F-\lambda G)(c+eD)-(F-\lambda G)(c)\bigr)=-F(c)/e^2.
$$
The displayed polynomials are integral by $G(c)=0$ and cancellation of the linear term at c. The constant on the right is integral because an upper solution exists. Modulo the maximal ideal the first equations give the tangent linear constraints, and the last has quadratic part Q restricted to their kernel. Its derivative at the nonzero residue vector is a nonzero functional on that kernel by nondegeneracy of the polar form. This holds for an isotropic vector too. Fix one coordinate $r=D_j$ complementary to an invertible Jacobian minor. Multivariable Hensel at the actual residue over $K(r)^h$ produces the other coordinates, and uniqueness in that residue class identifies them with the original upper coordinates. The isomorphism on the generic fiber then gives
$$
 K(P)\ \subseteq\ K(r)^h \ \subseteq\ E.
$$
In these charts $K(r)=K(q'_j)$. Neither the valuation of e nor the coordinate choice has to be bounded uniformly in P. Only the lower **equations and the list of chart types** have bounded format.

## Extending to low genus without rational markings

Let C be any smooth projective geometrically integral K-curve and let P be a generic E-point. Pick a separating function $f:C\to\mathbb P^1$ over K, finite and generically étale. Choose $\ell=2$ if $p\ne2$ and $\ell=3$ if $p=2$. Choose a positive $N\ge6$ coprime to $p\ell$ and choose $s\in K^\times$ with $v(sf(P)^N)>0$. There are infinitely many choices in the required ball. Avoid the finitely many s for which a zero of $1+sT^N$ is a branch value of f. The tame Kummer cover with equation
$$
 z^\ell=1+s f^N
$$
has an E-point above P by Hensel at 1. Its smooth projective model is geometrically integral and has genus at least two. Over an algebraic closure the defining function has at least N simple zeros, each totally ramified of tame index $\ell$. A simple zero prevents an $\ell$th power, and tame Riemann–Hurwitz gives $2g'-2\ge-2\ell+N(\ell-1)>0$. For smoothness over the possibly imperfect K at the poles one must choose f with **geometrically simple poles**: apply a fractional linear transformation to any separating function so that its pole fiber is a K-rational value outside the finite branch locus. All the zeros and poles are then separable points. Away from them the cover is étale, and at them the usual tame local equation normalizes smoothly (after an étale extension extracting the unit and using a uniformizer; N is prime to $\ell$). The upper lift is over the étale locus because P is generic. Applying the atlas to this covering curve and projecting back gives the same scalar description for P. The scalar may now live in the witnessed finite cover. No assertion is made for a regular projective curve which fails to be smooth over K.

## Two consequences for surfaces

1. Suppose a finite diagram in a henselian fine immediate field is witnessed by points on **two smooth projective K-curves** and by elements of the fine henselization of the field they generate. All these data lie in $K(r_1,r_2)^h$ inside that upper field. The bivariate/pure two-generator deduction in the [projective hierarchy](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) transfers its finite existential assertions over K, under the associated lower curve scheme. To apply it when the two scalars are dependent, their generated field has transcendence degree at most one and the curve branch of the hierarchy applies directly. This includes arbitrary mixed polynomial tests on a product of two such curves, regardless of the genera and the canonical coarse residue ranks. In particular the rationality of the surface over K is unnecessary.
2. In any dimension retain m lifts a with independent coarse residues, and add one point P of a fixed smooth projective **K-curve**, together with data in $K(a,P)^h$. With $H=K(a)^h$ these data lie in $H(r)^h$. The one-scalar closed-ball/ultraproduct argument specializes the finite diagram into a finite fine-immediate extension of H. Keeping a gives equal total and residue transcendence degree m in the specialized field over K. The [full coarse rank theorem](LATER_PROOF_STRESS_TEST.md) then releases a and transfers the original diagram. The same proof works when a specific family fiber over H already has such charts over H.

These results explain a limitation of tests built by taking a wild curve and adjoining an independent parameter. A nonrational product may defeat a prescribed collection of projections while the two curve atlases still handle every finite joint condition. For a genuinely varying curve over $K(a)^h$, the lower axioms at K do not supply an atlas at that new parameter. Obtaining suitable charts or a joint replacement in that case remains open.
