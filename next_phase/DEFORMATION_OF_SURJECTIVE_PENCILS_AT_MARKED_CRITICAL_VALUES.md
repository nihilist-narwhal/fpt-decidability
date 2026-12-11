# Deforming a surjective pencil while its critical values move

Let $k=\mathbb F_p(t)^h\subset K=\mathbb F_p((t))$, let $O=\mathbb F_p[[t]]$, and let $f(c,X)$ be a scalar polynomial family over $k$. Work at an integral parameter $c_*$ where the specialized polynomial has integral coefficients; the same requirement can be imposed near $c_*$. The parameter and the source can have arbitrary finite dimensions. Write $f_*=f(c_*,\cdot)$.

**A transfer test.** Suppose that at every ordinary critical point $P\in O^n$ the first nonconstant homogeneous Taylor term $Q_P$ of $f_*(P+X)$ exists and $\nabla Q_P$ has no zero on the primitive vectors in $O^n$. Then every neighborhood of $c_*$ contains $c'\in k$ (a tuple if necessary) such that a homeomorphism of $O$ carries $f_*(O^n)$ onto $f(c',O^n)$. In particular, a surjective specialization satisfying this hypothesis cannot distinguish $k$ from $K$ by existentially quantifying the winning parameter. Polynomial equations and nonvanishings on $c_*$ can be preserved in choosing $c'$. Under the standing resolution hypothesis the [two-block agreement over $k$](THREE_BLOCK_SENTENCE_COMPLEXITY.md) transfers the winning property for $c'$ to the smaller field itself.

This extends the [single-polynomial tangent calculation](SURJECTIVITY_FROM_HOMOGENEOUS_TANGENT_CONES.md) in a different direction. The coefficients, the marked critical points and their target values may all move. One must preserve exact coincidences among the marked values, since different branches can jointly cover shells at the same target point. The result is density along a marked algebraic incidence condition; it does not assert that every nearby parameter is a winner.

## A version allowing purely inseparable source directions

Here is a broader sufficient hypothesis for the same conclusion. Given $q=p^e$ (allow $q=1$), select source variables which occur in the specialized polynomial only to exponents divisible by $q$. Retain these variables. In every other source variable substitute $W_i=\sum_{j<q}t^j w_{ij}^q$. The resulting polynomial has every variable exponent divisible by $q$, so splitting its coefficients gives a polynomial vector $\widehat f$ defined by
\[
          f(\ldots,W_i,\ldots)=\sum_{j<q}t^j\widehat f_j(w)^q.
\]
The substitution and the target splitting are homeomorphisms on their integral boxes. A source point is **regular after this substitution** if the Jacobian of $\widehat f$ has rank $q$ over $K$ there. For example $\sum_{j<q}t^j X_j^q$ becomes the identity with every source variable retained, despite having zero ordinary differential when $q>1$.

Assume that outside finitely many distinct marked points $P_1,\ldots,P_s$ every integral source point is regular after some such substitution for $f_*$. At each marked $P$ require a first nonconstant homogeneous term $Q_P$ of degree $d\ge1$. Require a choice of $q$ and retained variables valid for the **whole** specialized polynomial such that the Jacobian of $\widehat Q_P$ has rank $q$ throughout the decoded primitive locus. The decoded primitive locus means the inputs whose original source vector has at least one unit coordinate. It is compact and open. Then the same image-deformation and density conclusions hold. No uniform $q$ across these patches is needed. The ordinary test is a special case: near a critical point satisfying it the shell argument below gives nonzero ordinary gradient away from the center. Such points are isolated in the closed ordinary critical set, which is compact and hence finite.

## Uniform image calculations

For a polynomial map from an integral box to $O^q$ having full row rank on a compact open subset $D$ of its source, sufficiently small coefficient perturbations leave its image on $D$ exactly unchanged. Indeed some $q$-column Jacobian minor has determinant of valuation at most a fixed $b$ at each point of $D$, by compactness. Small perturbations retain that minor's value. Holding the other coordinates fixed, multivariate Hensel lifting solves the old target value for the new map at that point, and conversely, if the error is sufficiently small compared with $2b$ and with the radius of a source neighborhood in $D$. This last radius is uniform by compactness. The image on $D$ is compact and open: the same argument admits an open neighborhood of each target value. In a fixed decoding, variations of the original coefficients by $t^m O$ vary all decoded polynomial coefficients by $t^{\lfloor m/q\rfloor}O$. To see this, expand the fixed source substitution integrally before splitting coefficients; every $q$-coordinate of an element of $t^m O$ has at least that valuation. Preserve the chosen retained-variable support exactly.

At a marked $P$ let $b_P=f_*(P)$. For sufficiently large $j$,
\[
 t^{-dj}\big(f_*(P+t^j W)-b_P\big)=Q_P(W)+t^j R_j(W)
\]
with $R_j$ integral. The substitution valid for the whole polynomial remains valid after translation and scaling, since $(P_i+t^j W_i)^q=P_i^q+t^{jq}W_i^q$ in each retained coordinate. The decoded normalized polynomial converges coefficientwise to $\widehat Q_P$ with precision at least $\lfloor j/q\rfloor$. By the compact-open image calculation its image on the primitive locus agrees exactly with $Q_P(\mathrm{primitive})$ in the original scalar coordinates for every large $j$. Thus for a sufficiently large fixed $J$ the image on $P+t^J O^n$ is
\[
       \{b_P\}\ \cup\ \bigcup_{j\ge J}\big(b_P+t^{dj} Q_P(\mathrm{primitive})\big).
\]

This formula holds with the **identical set of normalized primitive values** and the same $J$ at every sufficiently nearby marked tuple $(c',P')$ preserving the chosen support and the vanishing of all nonconstant Taylor coefficients at $P'$ below degree $d$. Indeed its degree-$d$ form varies continuously, all higher coefficients stay integral, and the same compact Jacobian-minor bound gives equality of images with $Q_P$ uniformly for all $j\ge J$. The rank hypothesis ensures the degree-$d$ form itself cannot disappear. This argument excludes perturbations introducing a lower nonzero Taylor term, however small its coefficient.

## Choosing the algebraic parameter

Choose disjoint target balls around the finitely many **distinct** marked values; centers with the same value use one ball. Choose $J$ large enough for disjoint marked source boxes and for each entire marked-box image to lie in its designated target ball. The remaining compact open source set is covered by finitely many compact open sets on each of which one fixed substitution is regular. This follows from the full-rank open condition, a local source ball at each point and compactness. Their union has a compact open image $U$ which stays identical under sufficiently small changes preserving the relevant supports. An empty remaining source set gives $U=\varnothing$. All image calculations use the same original source boxes after sufficiently small movement of the marked centers.

Mark the following polynomial equations over $k$ on the tuple $(c,P_1,\ldots,P_s)$:

* Vanishing of all coefficients of $f(c,X)$ forbidden by any of the finitely many retained-variable choices.
* Vanishing of the Taylor coefficients of degrees $1$ through $d_i-1$ at each $P_i$.
* Equality of $f(c,P_i)$ and $f(c,P_j)$ for every pair sharing an original marked value.

Include any requested parameter equations. All the finite closeness, nonvanishing and box requirements hold in an open neighborhood of the original tuple relative to these equations. There is a $k$-tuple in every such neighborhood. In fact take the Zariski locus of the original tuple over $k$. The extension $K/k$ is separable in the field-extension sense because $t$ is a shared $p$-basis. The finitely generated coordinate field is separably generated, so the given point lies in the smooth locus of its Zariski locus. Local étale coordinates, density of $k$ in $K$, and Hensel lifting over $k$ then give $k$-points arbitrarily close; equivalently one can approximate sufficiently far inside the multivariate simple-root neighborhood. This density argument does not require finding the defining ideal of the Zariski locus algorithmically.

For such a tuple move each distinct old target center to its new value by translation throughout its chosen target ball; fix the complement of these disjoint balls. Choose the displacements small enough to preserve each ball. Further choose them small enough to preserve $U$: a compact open subset of $O$ is a finite union of residue balls at one depth. The piecewise translation is a homeomorphism. The marked-box formulas identify the translated old images with the new ones, and the remaining source image $U$ agrees on both sides. This proves the asserted equality of images up to homeomorphism. With no marked points the image is already locally constant on the support condition.

The criterion leaves open branches whose leading form has a rank-deficient primitive direction in every allowed substitution, and pencils whose singular behavior cannot be covered by finitely many such centers and regular charts. It gives a sufficient transfer theorem, not a test deciding the full three-block fragment.
