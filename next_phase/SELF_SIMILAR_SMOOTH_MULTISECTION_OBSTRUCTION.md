# A smooth family resisting every dimension decrease by algebraic selections

Fix $K=\mathbb F_p((t))$ and any $q=p^e$ with $e\ge1$. Put $P_q(Y)=\sum_{i=0}^{q-1}t^iY_i^q$ and consider the morphism with $a\ne0$
\[
 (a,Y)\ \longmapsto\ (a,b=P_q(Y)+aY_0).
\]
The derivative of the defining fiber equation in $Y_0$ is $a$, so this is a smooth family of relative dimension $q-1$. A selection means a finite-type algebraic parameter space over the target with a morphism to this family over that target. A bound $d$ is imposed on the dimension of its geometric fibers on its allowed locus. In particular $d=0$ allows quasi-finite multisections. We allow finitely many selections, constructible images and localizations. Covering the image asks only that **some** witness in each nonempty $K$-fiber occur amongst their outputs.

**Theorem.** For every $q$ as above, the least possible bound for a covering list of selections is $q-1$. This holds after any fixed depth of target Cartier digits, even if coverage is only required on a dense Zariski-open subset of the digit target and the dimension bound is only generic there. The full family itself attains the bound. As $q$ varies, this precludes even a one-dimensional reduction by this method in arbitrarily high dimensions at each fixed $p$. Finite towers interleaving Cartier operations and bounded algebraic choices satisfy the further version below. These results concern selecting witnesses. This family's image has an explicit classification.

## No dimension decrease on the original base

The lower bound already holds over any nonempty Zariski-open subset $W$ of the $(a,b)$-plane. Indeed the dimension of the Zariski closure of the union of the selection images in $(a,b,Y)$ is at most $2+d$. Each irreducible component meets $a\ne0$, so the boundary at $a=0$ has dimension at most $1+d$. This uses the fiber dimension bound and finiteness of the list. The maps to the family need not be closed immersions.

Let $c=(c_i)\in\mathcal O_K^q$. For positive $n$ take $a_n=t^n$ and $b_n=P_q(c)+a_nc_0$. The lines $b=P_q(c)+a c_0$ are distinct as $c$ varies, because the powers $1,t,\ldots,t^{q-1}$ form a basis over $K^q$ and $P_q$ is injective. A proper algebraic closed subset of the plane contains only finitely many distinct lines. Except for finitely many $c$, all sufficiently late pairs thus lie in $W$. Each such fiber has the solution $c$, so if covered it has a selected $y_n\in K^q$.

Every solution in these fibers is integral. If $m=\min_i v(y_i)<0$, the nonzero summands of $P_q$ have distinct values modulo $q$. Therefore $v(P_q(y))\le qm+q-1\le m$, whereas $v(a_ny_0)>m$ and $v(b_n)\ge0$. Compactness of $\mathcal O_K^q$ now gives a convergent subsequence of selected solutions. Its limit satisfies $P_q(y)=P_q(c)$ and hence equals $c$. Every equation of the Zariski closure of the selections persists under convergence, so its boundary contains $(0,P_q(c),c)$ for all but finitely many $c\in\mathcal O_K^q$. This set is Zariski dense in the $q$-dimensional graph over the $Y$-space, since $\mathcal O_K$ is infinite. Thus $q\le1+d$, giving $d\ge q-1$.

## Exact self-similarity on a digit slice

Define the ordinary Cartier coordinates by $z=\sum_{i<p}t^i\lambda_i(z)^p$. On the target slice $a=A^q,\ b=B^q$, with $A\ne0$, substitute
\[
 Y_0=B-A Z_0,\qquad Y_i=-A Z_i\quad (1\le i<q).
\]
This is an affine change of all $q$ coordinates invertible over the target on $A\ne0$. The original fiber equation becomes
\[
 P_q(Y)+A^qY_0-B^q=-A^q\big(P_q(Z)+A Z_0-B\big).
\]
It works also in characteristic two. Iterating gives the same isomorphism after $a=A^{q^k}, b=B^{q^k}$ for every $k$. Given a target Cartier depth $l$, choose $ek\ge l$. On this slice all depth-$l$ terminal digits except the zero word vanish; the remaining two are $A^{p^{ek-l}},B^{p^{ek-l}}$. Earlier digits are determined by them. Pulling back the selections along the resulting morphism of the $(A,B)$-plane to the digit target preserves the bound $d$ on fiber dimensions. Under the isomorphism their outputs would cover the original family, forcing $d\ge q-1$.

## The bad slices meet every open of the digit target

One all-zero-digit slice can be excluded by a Zariski-open condition. Use instead translated and scaled slices. Write $Q=q^k$. For fixed $c\in K^\times$ and $D\in K^q$, set
\[
 a=c^{q-1}A^Q,\qquad b=c^q B^Q+P_q(D)+aD_0 .
\]
Writing $Y=cZ+D$ gives $P_q(Z)+A^QZ_0=B^Q$. Thus on $A\ne0$ the pullback is again isomorphic to the original family over $A,B$. The depth-$l$ target digits are polynomial in $A,B$: the $p^l$-Cartier components of $H A^Q$ are the components of $H$ multiplied by $A^{Q/p^l}$. This applies separately to $a$, both variable summands of $b$, and the constant term.

Every representable target $(a_0,b_0)$ with $a_0\ne0$ lies on such a slice at its correct digits. Bézout's identity for $q-1$ and $Q$ provides $c,A_0\in K^\times$ with $a_0=c^{q-1}A_0^Q$. Take $D$ to be any actual point of the fiber and $B_0=0$. The choice is needed only to exhibit a single slice.

Representable targets are Zariski dense in the affine space of terminal digits. For example, $v(a)=0$ and $v(b)>0$ suffice by Hensel on $Y_0^q+aY_0=b$ at zero. These conditions describe a nonempty open set in the field topology. The terminal digit parametrization is a homeomorphism for the product topology, since
\[
 v\left(\sum_{j<p^l}t^j z_j^{p^l}\right)=\min_{j:z_j\ne0}(j+p^l v(z_j))
\]
for a nonzero tuple. Every nonempty open box over $K$ is Zariski dense. In any nonempty Zariski open of the digit target one can therefore choose a representable point and a slice through it. Its inverse image contains a nonempty Zariski open in $A,B$, where the original boundary proof applies.

For finitely many selections whose dominating components have generic fiber dimension at most $d$, shrink the target open to a nonempty open where these components have that bound, omitting the closures of images of nondominating components. The preceding proof works on that open. It also works when only a subset of the digits is retained: pull back to the full digit parameter space, taking ambient opens relative to the closure of the parametrized target if there are redundant coordinates.

## Rational operations and finite algebraic choices between digits

A further version allows a finite target computation with the following operations.

- Form rational expressions in the target, preceding coordinates and coefficients in $K$ wherever their denominators are nonzero.
- Take Cartier coordinates of a preceding value.
- Choose a $K$-root of a polynomial of bounded degree over the preceding coordinates, on a branch where that polynomial is nonzero. Finitely many branches and guards on their use are allowed.

At the end permit finitely many algebraic selections of relative dimension at most $d$ over their respective refined targets on their allowed algebraic loci. Suppose these supply at least one lift for every original nonempty fiber. We show that, after finitely many base changes $(A,B)=(U^p,V^p)$, all auxiliary target values needed over a nonempty Zariski-open subset of the final plane lie on finitely many quasi-finite covers. Restrictions on choosing among these values may be ignored for this containment. Any extra outputs can be restricted to the original family. An unconstrained variable whose possible values become finite only by a nonalgebraic predicate is outside the assertion.

For the proof, maintain finitely many covers of the current plane, generically finite separable, with rational expressions on them for all current target coordinates. Retain a nonempty open of the plane on which these covers are quasi-finite and the expressions defined. Initially there is just the plane itself. Purely inseparable base changes preserve dominant finite separable branches generically: their generic fields are linearly disjoint from the purely inseparable extension of rational function fields. Each exceptional proper closed subset of a dominating cover has image of dimension at most one, since the cover has dimension two. Nondominating components can likewise be omitted on a nonempty open. Thus finitely many discarded loci cause no loss over a suitable open in the current plane. Further pure-power substitutions are dominant, so inverse images of nonempty opens stay nonempty. These opens are in the **two free parameters**, where the boundary argument still applies.

Rational operations preserve the invariant, omitting undefined branches. For a Cartier step let $L/K(A,B)$ be a separable branch of degree $n$ and choose a primitive element $\theta$. Then $K(A,B)(\theta^p)=L$, as the remaining intermediate extension is both purely inseparable and separable. Any current rational expression $c\in L$ has the form
\[
 c=\sum_{j=0}^{n-1}r_j(A,B)\theta^{pj}.
\]
After $A=U^p,\ B=V^p$, the values $\lambda_i(r_j(U^p,V^p))$ are rational in $U,V$ on their domains. For $r=C/D$ write $C D^{p-1}/D^p$, expand its numerator coefficients in the $t$-basis over $K^p$, and extract the $p$th powers of the variable monomials. At every $K$-point on the retained domain,
\[
 \lambda_i(c)=\sum_j\lambda_i(r_j(U^p,V^p))\,\theta^j.
\]
The new coordinates are thus rational on the same separable cover after base change.

For a bounded algebraic choice, factor its nonzero generic polynomial over each branch. Write each irreducible factor as $g(T^{p^h})$ with $g$ separable irreducible. Outside the exceptional loci from factorization and denominators, any chosen $K$-root $u$ supplies a point on the additional finite separable cover given by $\beta=u^{p^h}$, a root of $g$. On these points $u=\lambda_0^h(\beta)$. Apply the preceding Cartier calculation $h$ times to recover every actual such $u$ on further pure-power base changes. Surplus points can be restricted by the original equation. A generically zero polynomial on a branch supplies no permitted choice there. The exponent satisfies $p^h\le\deg(g(T^{p^h}))$. Pad all branches to the same total number of substitutions, then pad to a multiple of $e$. This gives a single substitution $(a,b)=(A^{q^k},B^{q^k})$.

Pull the final selections back to the quasi-finite covers. Composing a morphism of relative dimension at most $d$ with a quasi-finite morphism still has relative dimension at most $d$. The iterated affine isomorphisms identify the outputs with points of the original family over the new $(A,B)$-plane. Covering all nonempty fibers on its nonempty open therefore forces $d\ge q-1$.

## Image classification and scope

For $a\ne0$ write
\[
 a=\xi t^j c^{q-1},\qquad \xi\in\mathbb F_p^\times,\quad 0\le j<q-1,\quad c\in K^\times.
\]
Take $j$ from $v(a)$ modulo $q-1$, choose $\xi$ to remove the leading residue of the resulting unit, and use Hensel for its $(q-1)$st root. Scaling $Y_i=cZ_i$ reduces to coefficient $\xi t^j$ and target $b'=b/c^q$.

The image is all of $K$ except when $j=0,\ \xi=-1$, in which case it consists exactly of the Laurent series of constant coefficient zero. In the additive quotient by the image, every monomial $t^m$ for $m\notin q\mathbb Z$ vanishes by the terms $t^i Z_i^q$, $i>0$. For the remaining exponents use
\[
 [t^{qn}]=-\xi[t^{n+j}].
\]
While an exponent is divisible by $q$, the next integer exponent is $m/q+j$. Iteration contracts distance from the real fixed point $qj/(q-1)$ by $1/q$, so an infinite integer orbit must reach this fixed point. The only integral possibility is zero at $j=0$. At zero the relation is $(1+\xi)[1]=0$. Arbitrary Laurent series reduce to finitely many monomials, since a tail of value greater than $2j$ lies in the image of $Z_0^q+\xi t^j Z_0$ by Hensel at zero. For $\xi=-1,\ j=0$, every defining summand contributes zero constant coefficient, counting $Z_0^q-Z_0$ as one summand. This proves the classification for every $q$.

In the exceptional case one can certify nonmembership by giving a nonzero $u\in\mathbb F_p$ and witnesses that $b'-u$ belongs to the image. Exactly one constant-coefficient coset occurs. Permissible choices of $c$ differ by a prime-field unit: any $(q-1)$st root of unity in $K$ reduces injectively into $\mathbb F_p^\times$ by simple-root uniqueness. Thus the zero test is independent of this choice. Both existence and its complement have finite existential certificates.

For $q\ge3$, curves over the input parameters with finite algebraic target choices cannot furnish witness selections covering these fibers when $1<q-1$. For $q=2$ the obstruction rules out zero-dimensional selections. A parameter family of proper subvarieties carrying new freely chosen parameters counts with those parameters in the dimension of the whole selection over the target. The result leaves open procedures of unbounded depth, a change of the decision problem to an equivalent question on a curve, or an indirect certificate that need not output a point of the original fiber. The explicit image classification exhibits the opportunity in that distinction.
