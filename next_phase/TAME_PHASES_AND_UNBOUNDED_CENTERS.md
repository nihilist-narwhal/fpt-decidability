# Phase descriptions of unary polynomial images and their uniform limit

Fix K=F_p((t)), O=F_p[[t]], and v(t)=1. For z≠0 let ac(z) be the coefficient of t^{v(z)}. This leading residue is usable in the named field without a definable cross-section: for p>2 and λ∈F_p^×,
\[
        \operatorname{ac}(z)=\lambda\quad\Longleftrightarrow\quad
        z\in\bigcup_{j=0}^{p-2} t^j\lambda (K^\times)^{p-1}.
\]
Indeed principal units are (p−1)-st powers by Hensel. For p=2 the nonzero leading residue is always 1. Handle zero separately throughout.

Let f∈K[X] have degree d with 1≤d<p. Its coefficients are parameters. Restrict X to O and allow a Boolean guard involving Presburger conditions on valuations, zero tests and leading-residue conditions on fixed univariate polynomials or rational functions of X with parameter coefficients. For each such family there is a computably bounded list of centers, chosen for the coefficients and guard **before seeing the output**, with which f of the guarded domain has an explicit phase description. After centers are fixed the target appears only as a difference y−f(c), measured by its valuation, leading residue or a zero test. An existential certificate that the centers work uniformly for all output values is described below. Consequently both membership and absence have effective existential descriptions in the named field with parameters free. Constants, degree drops, identically zero guard polynomials and denominator domains are treated by finite branches. The center certificate does not assert that the centers themselves are rational expressions in the coefficients.

## Why the derivative works on a whole input phase

Use a valued algebraic closure. For every root α of f' choose a best approximation c_α in O, maximizing v(c_α−α). It exists by compactness of O in the valuation metric (the finite extension containing α suffices). Include 0, and do the same for all roots of nonzero numerator and denominator polynomials in the guard. At most one center per geometric root is needed. An integral root is its own center. This gives a bound 1+deg f' plus the sum of the guard polynomial degrees.

For x∈O outside the centers choose a closest center c, with γ=v(x−c)≥0. For every selected algebraic root α,
\[
         v(x-\alpha)\le v(x-c_\alpha)\le\gamma .
\]
The first inequality follows by the ultrametric inequality and best approximation. Consequently v(x−α)=min(γ,v(c−α)), including the tie case. By factoring any of the guard polynomials, or f', its value at x attains the Gauss valuation on the closed disk v(X−c)≥γ. Here the Gauss valuation of Σ b_i(X−c)^i is min_i(v(b_i)+iγ), and factorization computes it by multiplicativity. Leading residue for a guard polynomial comes from its initial polynomial (including its constant term) evaluated at λ=ac(x−c); no cancellation is possible at this residue if its Gauss value is attained. The same argument for each nonzero numerator and denominator handles rational guards.

Write f(c+Z)−f(c)=Σ_{i≥1}a_i Z^i and set
\[
 \mu=\min_{i:\,a_i\ne0}(v(a_i)+i\gamma),\qquad
 I(T)=\sum_{i:\,v(a_i)+i\gamma=\mu}\operatorname{ac}(a_i)T^i.
\]
Since 1≤i≤d<p, each i is a unit. Thus the Gauss value of f' on this disk is μ−γ and its attainment at x is exactly I'(λ)≠0. On the input phase v(X−c)=γ, ac(X−c)=λ, the **whole image** is the residue ball
\[
             f(c)+t^\mu\{u\in O:\bar u=I(\lambda)\}.
\]
For the proof only, substitute X=c+t^γ V. The polynomial (f(c+t^γ V)−f(c))/t^μ is integral, with reduction I. For each target u in the displayed residue class its difference from this polynomial has a simple root λ modulo t, and Hensel gives a lift. This includes I(λ)=0, when the image consists of f(c) and all y with v(y−f(c))>μ. Thus the vanishing of the initial **value** is allowed; it is the initial **derivative** which must be nonzero.

For completeness, an input phase with c closest is admitted precisely when it contains no point closer than γ to a different center. For a center c' with v(c'−c)=γ, rule out λ=ac(c'−c). A center strictly closer to c than this radius in the topological sense (v(c'−c)>γ) causes no exclusion. Every γ≥0 and remaining λ gives a nonempty integral phase. The guard is constant on the entire phase, computed from the initial polynomials as above. Add the individually tested images of the finitely many centers. These formulas use μ, valuations and leading residues only; the proof's t^γ and t^μ do not occur as field terms in the output test.

## Uniform certificates and higher degrees

To certify a proposed bounded list one does not need to certify factorization or optimality. Include 0 and check every center separately. For each center and nonempty nearest phase require the two following properties.

1. For each nonzero guard polynomial its initial polynomial at that center and scale, including the constant term, does not vanish at λ.
2. For the output the initial polynomial I of the nonconstant terms satisfies I'(λ)≠0.

Both are finite Boolean combinations of Presburger conditions on γ and coefficient valuations, together with finite residue tests. Expand each polynomial in X−c, split on its zero coefficients and on the minimum-weight index sets, and enumerate λ∈F_p^×. The universal test over γ eliminates in Presburger arithmetic. The same elimination applies to the existence of an admitted phase with its displayed output ball containing a given y, or to the negation of that condition. All remaining valuation and residue tests, including their negations, have existential representations over K with named t. Thus one can existentially guess **one list certifiably valid for all outputs** and check either membership or omission. For d<p existence was proved by the root construction.

The same certificate is sound in any degree. A sufficient condition using the derivative-root centers when f'≠0 is that on every admitted nearest shell at least one nonconstant minimal-weight term has exponent prime to p. Then the Gauss value of f' is μ−γ, and the derivative-root argument gives I'(λ)≠0 on the allowed phases. For example this handles X^m on O with p∤m in any degree. For a specified larger degree or a particular presentation, soundness of the phase certificate does not ensure one of a fixed size always exists. Also, several output polynomials on the *same input* need not simultaneously fill the product of their individual output balls.

## A uniformly tame cover can require arbitrarily many centers

For odd p put (m,q)=(p−1,p), and for p=2 put (m,q)=(3,4). In both cases q is a power of p, p∤m and m<q<m². For integers N=qk with k≥1 consider
\[
                      f_N(X)=X^q+t^N(X^m+1)^m .
\]
These fixed-degree polynomials define geometrically tame finite separable covers P¹→P¹. Their derivative is m²t^N X^{m−1}(X^m+1)^{m−1}. At 0 the first nonconstant term of f_N has degree m and nonzero coefficient. At a root α of X^m+1 the same holds for f_N(α+Z)−f_N(α): the contribution from X^q is Z^q of strictly higher degree, while X^m+1 has a simple zero. The local degree at infinity is m². Every ramification index is therefore prime to p, and the derivative is nonzero elsewhere. This statement is about geometric ramification of the maps over K, and makes no assertion of tame integral reduction uniformly in N.

Modulo t^N the image on O is exactly the q-th-power image. Its elements use only exponents divisible by q, so there are p^k distinct residues. Already modulo t^{N−1} these occupy p^k distinct parent balls, since the last allowed exponent is q(k−1)<N−1. Inside each such parent ball choose an actual value y=f_N(x), and change its coefficient at exponent N−1. The resulting y' is outside the image, because that exponent is forbidden modulo t^N. In a parent ball containing no output center, every difference from any center has constant valuation and leading residue. An exact Boolean description in these affine target tests therefore needs at least p^k output centers. Choices of centers may depend arbitrarily on N and the coefficients. They must be fixed before the target y is tested.

More generally a fixed list of rational functions of the target of bounded total numerator and denominator degrees cannot evade this bound by using nonlinear expressions. Ignore identically zero polynomials. For each geometric root of their numerators and denominators choose a best integral approximation. In any of the above parent balls containing none of these approximants, every root has distance valuation <N−1 from every element of the ball. Replacing y by y' in that ball changes each linear factor by a principal-unit ratio in the valued algebraic closure. Thus the entire rational function retains its valuation and its leading residue in K; it has no zero or pole there. At least p^k total root degree is required. The obstruction concerns coefficient-uniform bounded tests **without additional witnesses depending on the output**. It does not imply that polynomial image membership is undecidable. Even at degree precisely p, X^p+t^N X gives the same obstruction with q=p and is finite étale on the affine line; its geometric ramification at infinity is wild.

## Exact existence criterion for a fixed polynomial on the integral disk

For a fixed nonconstant f∈K[X] of any degree, write m(c) for the order of the first nonzero term in f(c+Z)−f(c) at c∈O. There is a finite list of centers giving good output phases on the **entire source O** if and only if p does not divide m(c) for every c∈O. In particular there can be a finite cover for each individual polynomial in the geometrically tame counterexample above, with no bound on its size as the coefficients vary. A constant polynomial has singleton image and is handled separately.

For sufficiency, the hypothesis implies f' is not the zero polynomial. There are only finitely many integral points with f'(c)=0. Around each, choose a sufficiently small, pairwise disjoint closed disk centered at c. Throughout the punctured disk the term a_m Z^m with m=m(c) uniquely leads as a function of v(Z) in the expansion about c. At every nonzero phase its initial derivative is nonzero, since m is prime to p. On the compact complement the derivative is nowhere zero. At each point c there a sufficiently small closed disk about c has its linear term strictly leading at that radius and every smaller radius, by finiteness of the Taylor expansion and f'(c)≠0. Choose such disks contained in the complement and take a finite subcover. Passing to the maximal members gives a disjoint cover there by finitely many chosen disks. The critical centers and the centers of these complementary disks give the claimed list. A nearest center to a point in one of these disks lies in that disk. In this disjoint construction its prescribed center is already available.

The good-phase property persists on adjoining any finite collection of centers. Fix x outside the enlarged list and choose a good nearest center from the old list. A nearest center in the enlarged list determines a parent disk of the same radius or a strictly smaller one. In the former case the disks coincide. Their Gauss valuation for f' and the quantity μ for the nonconstant part of f are invariant under translation of the center inside the disk: in scaled disk coordinates the monomial coefficients change by an integral invertible translation; equivalently a nonconstant reduction stays nonconstant after translation and subtraction of any constant. The normalized derivative at x remains nonzero. In the latter case the new disk is entirely in the old good residue phase. At its center the linear coefficient has valuation μ−γ_old, and the higher coefficients still satisfy the old bounds v(a_i)+iγ_old≥μ. Shrinking to γ_new>γ_old makes the linear coefficient strictly leading. This proves the refinement assertion. In particular one may append the best approximants to all roots of guard polynomials and use the preceding guard tests.

Conversely suppose a point c∈O has p dividing m(c). A finite good-phase cover must list c itself, since otherwise its phase at c would imply f'(c)≠0. With c in the list, all sufficiently deep punctured shells about c have c as unique nearest center after duplicate centers are removed. Their sole initial monomial has degree m(c) divisible by p. Its initial derivative vanishes, contradicting goodness.

There is also an obstruction to describing the image after restricting the source to one small disk about this c. Choose R so large that on h∈t^R O with h≠0,
\[
                    f(c+h)-f(c)=a_m h^m (1+e(h)),
                    \qquad v(e(h))\ge2 .
\]
For all sufficiently large k≥R compare y_k=f(c+t^k) with y'_k=y_k+a_m t^{mk+1}. If y'_k=f(c+h) on that disk, then v(h)=k. After dividing the difference from f(c) by a_m t^{mk}, its value modulo t² would be the m-th power of a unit modulo t². Because p divides m this has zero t-coefficient. The corresponding normalized y'_k equals 1+t modulo t², a contradiction. Thus y_k belongs and y'_k does not. Both tend to f(c) and have the same leading residue and valuation of their difference from f(c). Against every other fixed target center their differences eventually also have the same valuation and leading residue. No finite description by these affine target measurements works for this restricted image. Other branches may cover these omitted points in the full unguarded image; the conclusion about the guarded image keeps the source disk fixed.

For an explicit polynomial over F_p(t), the standing existential decision theorem determines whether the criterion applies. For each positive multiple m of p up to the degree, the existence of c∈O at which the first m−1 nonconstant Taylor coefficients vanish and the m-th does not is an existential test on Hasse coefficients, including in small characteristic. On the positive side search bounds B for a certifiably good list of ≤B centers for f on O. The earlier Presburger phase checks give an existential sentence for each B, and the preceding compactness proof guarantees termination. This computes a bound B_f for the fixed coefficients. Any additional varying guards need only add at most their total numerator and denominator degrees in centers. This use of resolution is for the indicated decision procedure; the equivalence and the obstruction are valuation arguments.

## A monic family tame even at the special parameter

The obstruction can occur with constant degree and tame geometric ramification at **every** coefficient parameter, including zero. For all p take m=p+1, q=p², D=m²−q=2p+1, and define
\[
                 F_b(X)=(X^m+b^{m+1})^m+bX^q\in\mathbb F_p[b][X].
\]
This family is monic of degree m². At b=0 it is X^{m²}, with indices prime to p. At every nonzero geometric b its derivative is m²X^{m−1}(X^m+b^{m+1})^{m−1}. At 0 the nonconstant part has order m; at every root of the parenthesis its order is again m, as this root is simple and q>m. At infinity the index is m². These account for all ramification, including in characteristic two, where m=3 and q=4.

For nonzero b the following identity is exact:
\[
       b^{-(q+1)}F_b(bW)=W^q+b^{D-1}(W^m+b)^m.
\]
In particular at any prescribed integral precision aO, substituting b=a≠0 makes the normalized operation congruent to Frobenius power q throughout O. The two scaling operations depend only on the visible coefficient. Though the output scaling uses a negative exponent of b, its intermediate input is always divisible by b^{q+1} and its resulting value is integral. The identity explains how the [read-once circuit reduction](READ_ONCE_ARITHMETIC_AND_A_TAME_POWER.md) can implement a Frobenius gate using a family with no nontame geometric parameter specialization.

Even the **unguarded** images on O require unboundedly many target centers. Set b=t^β where q divides β, D does not divide β, and β>0. There are arbitrarily large such β since gcd(D,q)=1. If v(x)<β, then m v(x)<(m+1)β and the two summands of F_b(x) have values m²v(x) and β+qv(x). They cannot tie because a tie would give Dv(x)=β. Their minimum is below (q+1)β, so
\[
                   F_b(O)\cap b^{q+1}O=F_b(bO).
\]
At N=(D−1)β, divisible by q, the normalized image in this deep target ball, reduced modulo t^N, is exactly the set of q-th powers. Each of p^{N/q} parent balls at depth N−1 has both a represented point and an omitted point. Scaling back the target preserves their distinctness. Thus the full image of this single monic family admits no coefficient-uniform bound on the number of affine target centers or on the bounded-degree target tests described above.

For odd p a smaller-degree alternative has simple finite ramification for b≠0:
\[
              P_b(X)=X^{p+1}+bX^p+b^{2p-2}X^2 .
\]
Its derivative X^p+2b^{2p−2}X has only simple roots at b≠0; the second derivative is the nonzero constant 2b^{2p−2}. Consequently every finite critical point has local index two and infinity has index p+1. At b=0 its only ramified points have index p+1. Exactly
\[
                 b^{-(1+2p)}P_b(b^2W)=W^p+b(W^{p+1}+W^2).
\]
Both examples distinguish parameter-uniform control on integral disks from geometric ramification over a fixed parameter.
