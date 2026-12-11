# Uniform omission for a single quadratic at every prime

Fix $K=\mathbb F_p((t))$ with $v(t)=1$ and $O=\mathbb F_p[[t]]$. For every fixed number of variables there is an effective existential formula, with the coefficients, target and modulus free, for **failure** of a scalar quadratic congruence on $O^n$. This includes characteristic two, nonunimodular and degenerate forms, arbitrary linear and constant terms, and exact equations. No resolution is needed for the definition. The coefficients can be arbitrary field parameters. The proof also treats the more general predicate

$$ \exists x\in O^n:\quad v(F(x))\ge \min_{i} v(D_i(x)), \tag{1} $$

where $F$ has total degree at most two and the $D_i$ are affine-linear. Take a constant divisor for the original congruence and absorb the target into $F$. Use $v(0)=\infty$ and the minimum of the empty list equal to infinity. In particular a zero ideal requests an exact zero, and an identically zero numerator always satisfies (1).

The [odd-prime coefficient criterion](ODD_INHOMOGENEOUS_QUADRATIC_IMAGE.md) gives a finer, quantifier-free description with square-class predicates. The [all-prime scalar surjectivity algorithm](SURJECTIVITY_OF_QUADRATIC_POLYNOMIALS.md) takes fixed coefficients and decides whether all targets are hit. Here the result furnishes a formula for an omitted target while all parameters vary. The proof handles the order of an arbitrary binary norm cross term without a separate ramified norm classification.

## One affine coordinate disappears

Suppose that the quadratic part of $F$ has a nonzero isotropic direction. Normalize it to a primitive integral vector, extend it to an $O$-basis, and use the corresponding invertible integral linear change. In the new coordinates $(y,z)$ the $z^2$ coefficient vanishes. Write

$$ F=B(y)+A(y)z,\qquad D_i=d_i(y)+c_i z, $$

where $A,d_i$ are affine-linear, $B$ is quadratic, and $c_i$ are scalars. For each fixed integral $y$, there is an admissible $z\in O$ exactly when

$$ v(B(y))\ge\min\bigl(v(A(y)),\ \min_i v(d_i(y)),\ \min_i v(c_i)\bigr). \tag{2} $$

If $B(y)=0$ take $z=0$. If $A(y)\ne0$ and $v(B(y))\ge v(A(y))$, take the integral zero $z=-B(y)/A(y)$. Otherwise $v(B(y))<v(A(y))$ and the numerator has constant value $v(B(y))$ for every integral $z$. The least attainable value among the divisors is precisely the least of the displayed $d_i,c_i$ values. It is attained at $z=0$ if a constant term attains the minimum, and at $z=1$ if only a slope does. The empty list was covered by the exact-root cases. This proves the equivalence. In particular (2) has one quadratic numerator, affine-linear divisors and one fewer variable. As a finite arithmetic check, the identity for a single divisor holds by exhaustive enumeration for all $4096$ coefficient quadruples in $\mathbb F_2[t]/(t^3)$ and all $6561$ in $\mathbb F_3[t]/(t^2)$ with truncated valuations. The proof applies at all depths.

## A projective zero outside the integral box also gives a pivot

Let $q(X,Z)=Z^2F(X/Z)$ be the degree-two homogenization with its polynomial interpretation at $Z=0$, even if $F$ has smaller degree. A nonzero zero with $Z=0$ supplies the preceding direction immediately. A zero with $Z\ne0$ supplies an affine root $r$. If $r$ is integral, (1) is true for every divisor list. Otherwise choose a coordinate $j$ with $v(r_j)<0$ and put $c=1/r_j\in tO$. Replace the projective normalizing coordinate by $Z'=Z-cX_j$, leaving $X$ unchanged. The new affine cube is in bijection with the old one:

$$x'=\frac{x}{1-cx_j},\qquad x=\frac{x'}{1+c x'_j}.$$

Both denominators are units throughout their cubes. In the new chart the numerator is $q(x',1+c x'_j)$ and each divisor is its degree-one homogenization evaluated at $(x',1+c x'_j)$. Their old values are multiplied by a unit squared and by a unit, respectively, so (1) is equivalent. The transformed zero $(r,0)$ lies at infinity. In particular the new quadratic part vanishes in direction $r$ and (2) now applies. This is an affine chart chosen relative to the given integral cube, so no new solutions at projective infinity enter the question.

## Verifying the anisotropic alternative by a finite calculation

Suppose now that $q$ has no nonzero zero over $K$. Put $b(x,y)=q(x+y)-q(x)-q(y)$. For arbitrary vectors,

$$2v(b(x,y))\ge v(q(x))+v(q(y))$$

when both $x,y$ are nonzero. If the inequality failed, the two vectors would be independent (for dependent vectors use $b(x,sx)=2s q(x)$). The equation $T^2+T+q(x)q(y)/b(x,y)^2=0$ would have a root by Hensel at $0$. Substituting $(b(x,y)/q(x))T$ for the coefficient of $x$ in $q(sx+y)$ would give a nonzero isotropic vector. This argument includes characteristic two. Consequently $w(x)=v(q(x))/2$ is a nonarchimedean vector valuation with $w(sx)=v(s)+w(x)$ and $w(x+y)\ge\min(w(x),w(y))$. Its finite values lie in $\frac12\mathbb Z$.

There exists a basis $e_i$ with $w(\sum y_i e_i)=\min_i(v(y_i)+w(e_i))$. To see this, the ordinary primitive sphere is compact and $q$ has no zero there, so $w$ is bounded above and below on that sphere. Hence its topology is the usual vector topology and every vector subspace is closed. Given a vector $x$ outside the span $T$ of a partially constructed basis, $w(x-y)$ for $y\in T$ is bounded above by closedness and has a maximum by discreteness. Adjoin $x-y_0$ at a maximum. Cancellation in a tied linear combination with $T$ would improve the maximum. This gives the claimed basis by induction.

The existential certificate below guarantees the basis formula without assuming anisotropy of an input or trusting an unverified optimal basis. Guess a basis $e_1,\ldots,e_{n+1}$ and normalize its vectors by scalars so $r_i=v(q(e_i))$ is zero or one. This normalization is possible for the preceding basis. Verify the determinant is nonzero and the following tests hold:

1. $2v(b(e_i,e_j))\ge r_i+r_j$ for every distinct pair.
2. For each $r=0,1$ and every nonzero vector $(\alpha_i)$ over $\mathbb F_p$ supported on indices with $r_i=r$, require $v(q(\sum_i\alpha_i e_i))=r$.

Both tests hold for the constructed basis. Conversely, take a nonzero vector with coordinate tuple $y_i$ in any basis passing the tests. Put $s=\min_i(2v(y_i)+r_i)$. All minimal indices have the same parity class $r$ and their coordinate values have the same value $(s-r)/2$. Terms involving an index of greater weight have value strictly greater than $s$, including polar cross terms by test 1. Divide the minimal coordinates by an element of common value $(s-r)/2$ and reduce them to their residues. Replacing by these residues changes the quadratic output, after scaling back, only above $s$, again by test 1 and homogeneity. Test 2 gives exact value $s$. Thus the formula

$$ v\left(q\left(\sum y_i e_i\right)\right)=\min_i\{2v(y_i)+r_i\} $$

holds for all vectors, including zero. In particular, a false anisotropic certificate on an isotropic form cannot pass.

Take $(y_i)$ to be the linear basis coordinates of $(x,1)$. For this basis (1) and its failure involve only integral variables and Presburger comparisons among valuations of affine-linear functions of them. Eliminate the variables by the [valued linear elimination](PROJECTED_LINEAR_VALUATION_COMPARISONS.md), including the integrality tests. It gives a finite test in the basis and the original parameters for failure of (1). Group congruences by fixed integers, valuation comparisons, their negations, and domain conditions admit existential field expressions with named $t$ after splitting infinite values. Rational basis entries and inverses can be represented with denominator guards.

## Constructing the omission formula

For $n=0$, simply negate the displayed comparison. For $n>0$ take a disjunction of these existential certificates:

* Witness the preceding basis, all its finite checks, and the linear-elimination test that no integral point works.
* Witness a nonzero zero of $q$ at infinity, an integral invertible change with first basis direction along that zero, and the recursively constructed omission formula for (2).
* Witness an affine zero of $F$ outside the cube, its coordinate of negative value, the indicated projective change, the integral invertible basis change along the new zero at infinity, and the same recursive omission formula.

An integral invertible change is tested by integral entries and unit determinant. A primitive vector always extends to such a basis over the DVR. Every branch proves genuine nonexistence; no branch assumes that the remaining parameter choices are exhaustive in order to be sound. Conversely, on an omitted input there is no integral affine zero. The homogenization is either anisotropic, isotropic at infinity, or has a nonintegral affine zero, and the respective certificate exists. The recursion depth is at most $n$. All branches and residue tests can be issued from the formula size and $p$ before the parameters are set. No bound on coefficient valuations occurs.

## One downstream congruence at precision $3(n-b)+C$

Use the [simple-root head test](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md) with head modulus $a$, $n=v(a)>2b$, $b=v(\det J_H)$, and any fixed integer $C\ge0$. Permit one downstream scalar test $F(c,X)\in sO$, with arbitrary integral polynomial $F$ in the head coordinates and nonzero integral precision parameter $s$ satisfying $v(s)\le3(n-b)+C$. There is no extra free hidden scalar. Then failure of the combined test has an effective existential formula with the parameters free at every prime.

Use the finite certified list of simple roots from the linked head theorem. At an eligible root $R$ set $\delta=a/\det J_H(R)$, so $v(\delta)=n-b$. Split the normalized displacement into residues modulo $t^h$ for $h=\lceil C/3\rceil$, writing $X=X^*+\delta t^h V$ with $X^*=R+\delta w^*$, $V\in O^d$. On this box the head congruences are affine-linear modulo $a$, since $2(n-b)>n$. Recheck all of them. Their integral solution set is empty or a computable affine lattice in $V$. Uniformly one can use Smith reduction of the linear congruences, with valuation-guarded rational operations and finitely many pivot branches at each fixed matrix size. For example, after a common denominator and modulus, diagonalize the integral coefficient matrix by integral row and column operations. Each nonzero pivot imposes an affine congruence on one coordinate, giving an explicit integral ball or an inconsistent condition. Zero rows are tests on the translated constants. Thus each consistent branch has a parametrization $V=V_0+M W$ with independent integral $W$. Equivalently the transformation and its pivot data can be existentially certified.

Every downstream term of degree at least three in the displacement vanishes modulo $s$, since $3(n-b+h)\ge v(s)$. After the affine lattice substitution this leaves **one** quadratic congruence in $W$. Apply (1) to certify its omission. Taking the conjunction over all eligible roots and the fixed finite residue lists gives the asserted formula, including branches with no feasible head. Additional downstream equations on the same variables would require simultaneous representation. An additional scalar entering the quadratic coefficients nonlinearly cannot in general be eliminated by merely quantifying this omission certificate.

## The anisotropic terminal calculation also works for cubics

Let $q$ instead be a homogeneous cubic over $K$ with no nonzero zero. Then $w(x)=v(q(x))/3$ is a vector valuation. For linearly independent $x,y$, the cubic $q(x+Ty)$ has nonzero leading coefficient and no root in $K$, hence is irreducible. In an algebraic closure all its roots, counted with multiplicity, have the same value by henselianity; this includes inseparable cubics in characteristic three. Factoring and evaluating at $T=1$ gives $v(q(x+y))\ge\min(v(q(x)),v(q(y)))$: for a common root value $\lambda$, each factor has value at least $\min(0,\lambda)$ and $v(q(x))=v(q(y))+3\lambda$. For dependent vectors the inequality follows by homogeneity. The compact-sphere and best-approximation proof above supplies a splitting basis, whose vectors can be scaled to have output orders $r_i\in\{0,1,2\}$.

Here is a uniform finite certificate which avoids assumptions about recovering mixed coefficients from their values over a small residue field. In a proposed normalized basis the desired identity is $v(q(\sum y_i e_i))=\min_i(3v(y_i)+r_i)$. For a correct basis its left hand polynomial is integral-valued on the whole integral cube. Choose four fixed distinct integral nodes, for example $1,t,t^2,t^3$. Tensor-product interpolation on this grid in the given dimension gives a computable integer $C\ge0$ such that every coefficient of any integral-valued polynomial of coordinatewise degree at most three has value at least $-C$: one can read $C$ from the minimum entry value of the inverse interpolation matrix. Require this coefficient bound in the proposed basis. Test each primitive residue tuple modulo $t^{C+3}$, requiring the value to equal the least $r_i$ among its unit coordinates. The coefficient bound makes the polynomial constant modulo $t^3$ on each tested residue box, enough since the prescribed values are $0,1,2$. Homogeneity gives the identity on all vectors, and a correct basis always passes. Thus if the degree-three homogenization of the numerator of (1) is anisotropic, omission has the same existential certificate via valued linear elimination. A simple isotropic zero of a cubic generally leaves a quadratic term in the pivot variable; the one-coordinate recursion proved above is for quadratics.

In degree four, anisotropy alone does not imply the vector-valuation identity. Let $N$ be the unramified quadratic norm on two coordinates in a constant residue basis. The anisotropic quartic $q(X,Y)=N(X,Y)N(X,t^2Y)$ satisfies $v(q(t,0))=v(q(0,1))=4$ but $v(q(t,1))=2$, since each norm has value twice the lesser of its input values. Hence $v(q)/4$ fails the ultrametric inequality over $\mathbb F_p((t))$ for every prime. This rules out this basis argument for arbitrary anisotropic quartics; it does not assert failure of every omission test.
