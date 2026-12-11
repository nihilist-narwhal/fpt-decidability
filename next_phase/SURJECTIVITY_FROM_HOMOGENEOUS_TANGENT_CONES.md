# Exact local images from the first homogeneous term

Let $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, with $v(t)=1$, and let $G\in\mathbb F_p[t][X_1,\ldots,X_n]$ be nonconstant. At each integral critical point $P$, put $c=G(P)$ and let $Q_P$ be the first nonzero homogeneous part of $G(P+X)-c$, of degree $d_P\ge2$. Call $w\in O^n$ primitive if at least one coordinate is a unit.

**Theorem.** Suppose that at every integral critical point, $\nabla Q_P(w)\ne0$ for every primitive $w\in O^n$. It is decidable whether $G(O^n)=O$. The input need not include the critical points, their target values, a precision bound, or a resolution. There is no restriction on the number of variables or the degrees, and $p$ may divide $d_P$. A nondegenerate quadratic leading part at a critical point always qualifies, including a nondegenerate polar form in characteristic two. The hypothesis tests primitive zeros of $Q_P$ too. Nonvanishing of the derivative only on nonzero target levels does not supply the uniform source estimate below.

## Equality of the two images on each sufficiently small shell

Fix such a $P$ for the moment, write $d=d_P$ and $Q=Q_P$. Compactness of the primitive vectors supplies $D\ge0$ such that some partial derivative of $Q$ at every primitive vector has value $\le D$. For given effective algebraic coefficients this has a finite test: examine primitive input residues modulo $t^{D+1}$ and check that the gradient never vanishes at that level. Enumerating $D$ finds a bound. The Taylor coefficients are integral.

For $j\ge 2D+1$ the integral polynomial

$$F_j(W)=t^{-dj}\bigl(G(P+t^jW)-c\bigr)$$

agrees with $Q$ modulo $t^j$, as do all its partial derivatives with the corresponding derivatives of $Q$. At each primitive $w$, choose a derivative of $Q$ of value $e\le D$. The corresponding derivative of $F_j$ has the same value. To represent $Q(w)$ by $F_j$, keep the other coordinates fixed and solve $F_j(w')=Q(w)$ by Hensel at $w$. The error has value at least $2D+1>2e$, and the correction has positive value, preserving primitivity. Interchanging the polynomials gives the opposite inclusion. Consequently

$$G(P+t^j w)\ (w\ \mathrm{primitive})\quad\text{has image exactly}\quad c+t^{dj} Q(\{w\ \mathrm{primitive}\}).$$

Adding $P$ and taking the union over $j\ge j_0=2D+1$ yields the explicit box identity

$$G(P+t^{j_0}O^n)=c+Q(t^{j_0}O^n).$$

There are no other critical points in this source box. Indeed a suitable partial of $F_j$ at primitive $w$ is nonzero, and the chain rule transfers this to a nonzero partial of $G$ at $P+t^jw$. All critical points in the compact integral box are therefore isolated under the promise, and the closed critical locus there is finite.

## Why algebraic centers can be enumerated

Write $k_0=\mathbb F_p(t)$ and $k=k_0^h\subset K$ for the henselization in the given valuation. Every isolated integral $K$-point of a closed algebraic set defined over $k_0$ has its coordinates in $k$. Here is the argument in this setting. The extension $K/k_0$ is separable in the field-extension sense: the $p$-basis $t$ remains independent, so $K$ is linearly disjoint from $k_0^{1/p}$. Every finitely generated subextension is separably generated. If the coordinates of an isolated point $P$ had positive transcendence degree, its $k_0$-locus would be smooth of positive dimension at this generic point. On an affine neighborhood an étale map to affine space of that dimension supplies local analytic parameters by Hensel. Varying a parameter by an arbitrarily small nonzero element of $K$ gives distinct $K$-points still in the closed algebraic set, in the integral box and arbitrarily near $P$. This contradicts isolation. Thus its coordinates are algebraic and separable over $k_0$. A separable algebraic element of the completion already belongs to $k_0^h$: approximate it by $k_0$ beyond the derivative Hensel bound and the distances to its distinct conjugates, and take the unique nearby root in $k$. Equivalently this is Krasner's lemma. Apply this argument to the closed equations for the partial derivatives.

The field $k$ is effectively enumerable with algebraic names. Enumerate separable rational polynomials and rational centers/radii certifying simple-root Hensel branches. Exact algebraic arithmetic, equality and valuations use minimal polynomials, isolation by the branch, and finite coefficient arithmetic. A name for a sum or product can equivalently be obtained by elimination followed by further approximation to isolate the correct conjugate. In particular whether two algebraic critical values coincide is decidable. Enumerating tuples of such names, testing their critical equations and integrality, and trying $D$ as above enumerates every critical center needed for the theorem. One never has to recognize that all critical points have appeared.

## Certifying neighborhoods of critical values

Enumerate finite nonempty lists of certified centers $P_i$ with the same target value $c$. Write $Q_i,d_i,j_i$ for their leading forms, degrees and source-box exponents. Let $L=\operatorname{lcm}_i d_i$. Search for a finite cover of the compact annulus $0\le v(y)<L$ by Hensel image balls of the $Q_i$ on bounded inputs in $K^n$. All nonzero targets attained by a $Q_i$ are attained regularly: rescale a nonzero vector to a primitive one and apply homogeneity of its gradient. Thus this search succeeds if the union of the field images indeed contains the annulus. It is enough to enumerate rational centers and rational input boxes with bounded denominators, rescaling them into integral Hensel calculations. Record a common denominator bound $J\ge0$ for the vectors in the resulting certificate.

Choose $H\ge0$ so that $(L/d_i)H\ge J+j_i$ for every $i$. Then $c+t^{LH}O$ is covered by $G$. For a nonzero difference $y-c$ of value $Lh+r$ with $h\ge H$, $0\le r<L$, choose a certified representation of $t^{-Lh}(y-c)$ by some $Q_i(w)$, with $w\in t^{-J}O^n$. Multiplying $w$ by $t^{Lh/d_i}$ puts it in $t^{j_i}O^n$, where the exact box identity supplies a $G$-preimage of $y$. The centers themselves cover $c$.

Run this enumeration alongside the ordinary Hensel image-ball search at regular points of $G$. A finite cover of $O$ by the resulting balls proves coverage and can be detected effectively. Independently enumerate the finite quotient tests for a missed residue as in the [scalar surjectivity reduction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md).

To verify positive termination, suppose $G$ is onto. Every value with a regular preimage has an enumerated ordinary ball containing it. Fix any remaining $c$. Its entire nonempty fiber consists of finitely many critical centers. The union of their small boxes contains the fiber. The complement in $O^n$ is compact and its image misses $c$, hence misses a whole target ball about $c$. It follows that every sufficiently close target is attained in those critical boxes. For any $y$ of value $0,\ldots,L-1$, represent $c+t^{Lh}y$ there for large $h$. The exact local image identity, followed by division on the representing vector by the appropriate power $t^{Lh/d_i}$, puts $y$ in $\bigcup_i Q_i(K^n)$. Thus that list of centers has a successful annular test and the algorithm lists a ball covering $c$. Compactness of $O$ now gives a finite positive certificate. Every negative answer is found at finite precision since $G(O^n)$ is closed.

This criterion handles isolated critical points with the stated primitive gradient property. The hard construction at [one wild value](WILD_FIBER_CHECKPOINT.md) permits critical strata of positive dimension and leading forms with an entire radical. Absolute resolution and regularity of the source alone do not impose the hypothesis here. The [quadratic algorithm](SURJECTIVITY_OF_QUADRATIC_POLYNOMIALS.md) treats a different surviving case in characteristic two by eliminating a square direction before using compactness.
