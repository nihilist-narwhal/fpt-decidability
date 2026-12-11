# Deciding surjectivity of an integral quadratic polynomial

Fix a prime $p$, put $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and normalize $v(t)=1$. Given $G\in\mathbb F_p[t][X_1,\ldots,X_n]$ of total degree at most two, there is an unconditional algorithm to decide $G(O^n)=O$. The number $n$, coefficient heights and reduction rank are unrestricted. The same proof allows integral coefficients in $\mathbb F_p(t)$. All auxiliary rational coefficients, lattices, balls, and additive coordinates below are computable.

The [finite-ring quadratic calculation](ALLDIM_QUAD_AND_R3_PC_CEILING.md) studies one equation at a supplied depth. The [odd-prime Gram criterion](ODD_QUADRATIC_REPRESENTATION_ALL_RANKS.md) and [binary representation theorem](BINARY_QUADRATIC_REPRESENTATION_SUPPORT.md) treat targets of varying rank with unimodularity hypotheses on the source. Here the target is a scalar, the source may be nonunimodular or degenerate, and the algorithm decides coverage at **every depth at once**, including for inhomogeneous input at $p=2$. It gives no uniform running-time estimate.

## Effective compactness and smooth balls

For any integral polynomial, failure of coverage is detected by exhaustive enumeration of $O/t^N O$ for increasing $N$. Indeed its image on the compact domain is closed. For positive searches use the following explicit certification. For integral coefficients, at an integral rational center $x$ with a partial derivative of value $d<\infty$, the ball $G(x)+t^{2d+1}O$ is attained by Hensel in that variable. If the inputs must remain in a smaller box, first parametrize the box integrally, or require a stricter Hensel inequality on the correction. On a bounded box with rational coefficients clear denominators and rescale the target before applying the test. Enumerating rational centers and, when needed, increasingly small input boxes lists image balls covering every target having a regular preimage in the allowed open domain: near that preimage the derivative value is constant, and one can approximate the preimage far enough that the listed image ball contains the target. Finite coverage of a compact ball or compact open annulus by finitely many listed balls is decidable by residue arithmetic.

First solve the affine linear system $\nabla G(x)=0$ in $O^n$ by integral row and column operations over the DVR $\mathbb F_p[t]_{(t)}$. Solubility over $O$ is equivalent to the resulting divisibility conditions in the DVR, and a rational integral solution is obtainable when they hold. If there is no integral critical point, find $N$ such that $\nabla G$ has no zero modulo $t^N$: testing successive depths terminates by compactness. At each integral input some derivative has value at most $N-1$. Thus coverage is equivalent to coverage modulo $t^{2N-1}$ by the preceding Hensel bound. In particular this handles characteristic two whenever the linear term is nonzero on the radical of the polar form: in that direction the derivative remains the same nonzero constant everywhere.

Otherwise translate by an integral critical point. The domain is unchanged and $G(x_0+X)=G(x_0)+Q(X)$ for the homogeneous quadratic part $Q$. The constant term translates $O$ bijectively. A constant polynomial has already an immediate negative answer.

## Scaling and the nonsingular part

For a homogeneous form of degree $d\ge1$, it suffices to cover the compact annulus $0\le v(y)<d$ on integral inputs: multiply an input by $t^k$ for a target of value $dk+r$, and take the zero input for zero. Whenever every attained target on this annulus has a regular integral preimage, one obtains a decision algorithm by the positive smooth-ball search and the negative finite-quotient search. This argument allows $p\mid d$ under the stated regularity condition. If $p\nmid d$, Euler's identity supplies a nonzero derivative at every preimage of a nonzero value. This proves the result for all odd-prime quadratic forms. Equivalently in the prime-to-$p$ case, finitely many unit classes modulo $d$th powers suffice by Hensel on $1+tO$.

Now assume $p=2$. Let $B$ be the polar form of $Q$ and split the integral lattice as $R\oplus U$, where $R=\ker(B_K)\cap O^n$. The intersection is a saturated direct summand, and a DVR basis computation gives such a splitting over the rational coefficient field. There are no mixed terms between $R$ and $U$. Write $Q=Q_R+Q_U$; the polar form of $Q_U$ is nondegenerate over $K$, possibly with nonunit determinant. In coordinates on $R$ its image is

$$A=Q_R(R)=\sum_j a_j O^2,$$

where $O^2=\mathbb F_2[[t^2]]$. We write $K^2$ for the subfield of squares. This module has $K^2$-rank zero, one or two. The rank is computable using the even and odd Cartier coordinates on $K$, which preserve rationality of coefficients.

* **Rank zero.** Ignore $R$. If $U$ is zero the image is zero. Otherwise the only critical point of $Q_U$ is zero, so the scaling and smooth-ball test applies even in characteristic two.
* **Rank two.** The module $A$ contains a computable $t^{2M}O$ for some $M$. Indeed identify $O$ with the free rank-two module over $O^2$ with basis $1,t$. Two independent columns of coefficients span a lattice containing their determinant times both basis directions, by the adjugate identity. The determinant lies in $O^2$, hence its unit part is a unit of $O^2$. The entire image $Q_U(U)+A$ is a union of cosets of $t^{2M}O$. A single finite quotient test suffices (if $M=0$, coverage already holds).
* **Rank one.** Choose a nonzero $a_j$ of smallest value and call it $a$. All the $a_j/a$ are integral squares because they are in $K^2$ and integral. Thus $A=aO^2$. If $U$ is zero, this is a proper subset of $O$ by the missing value parity. For positive $\dim U$, the following elimination handles precisely this remaining case.

## One square direction at characteristic two

Write uniquely $y/a=b_0^2+t b_1^2$. As $y$ ranges over $O$, the pair ranges over the product $B_0\times B_1$ with

$$B_i=t^{\lceil(-v(a)-i)/2\rceil}O\quad(i=0,1).$$

This follows because the valuations of the two slots are incongruent modulo two. For every coordinate of $u\in U$, write $u_j=z_{j0}^2+t z_{j1}^2$, with the $z_{ji}$ ranging freely over $O$. Decompose

$$Q_U(u)/a=C_0(z)^2+t C_1(z)^2.$$

Both $C_i$ are homogeneous quadratic polynomials with computable rational coefficients. This follows by expanding the substitution and splitting each coefficient in the basis $1,t$ over $K^2$. Recovering an input in $R$ is then equivalent to just $b_0-C_0(z)\in O$, while the other condition is the exact equation $C_1(z)=b_1$.

The polar form of $H=C_1$ on the doubled coordinate space is nondegenerate over $K$. For nonzero $z$, its decoded $u$ is nonzero. As $z'$ ranges over $K^{2\dim U}$ the corresponding $u'$ ranges over $K^{\dim U}$. Nondegeneracy on $U$ makes $B_U(u,u')/a$ range over all of $K$. Its second Cartier coordinate therefore takes nonzero values. That coordinate is exactly the polar form $H(z+z')-H(z)-H(z')$. This proves nondegeneracy without a good-reduction hypothesis.

The integral class of $b_0$ has only finitely many possibilities in $B_0/O$, since $v(a)\ge0$. For each class $j$ put

$$D_j=\{z\in O^{2\dim U}: C_0(z)\equiv j\pmod O\}.$$

These are effectively computable compact open sets. For example, choose $M\ge1$ with $t^M C_0$ integral. The residue of $t^M C_0$ modulo $t^M$ depends only on the coordinates modulo $t^M$. Each $D_j$ is a finite union of such input boxes. Our test is now exactly $B_1\subseteq H(D_j)$ for **each** of these classes.

For $j\ne0$, all points of $D_j$ are regular for $H$, since the only critical point is zero and $0\notin D_j$. Enumerate Hensel image balls from this clopen domain until they cover $B_1$. This is a complete positive search by compactness, including when zero has a noncritical preimage.

For $j=0$, $D_0$ contains a computable box $t^M O^{2\dim U}$ around zero. If coverage holds then $H(K^{2\dim U})=K$: any nonzero $b$ can be multiplied by a large even power of $t$ into $B_1$, then its representing vector can be divided by the corresponding power of $t$. Consequently the fundamental target annulus $0\le v(b)\le1$ has a finite cover by Hensel image balls from $K^{2\dim U}$. Every preimage of a nonzero value is regular. Enumerate bounded rational input boxes, allowing denominators, and their Hensel image balls until a finite cover of this annulus is found. Track an integer $J\ge0$ so that each boxed witness in this finite certificate belongs to $t^{-J}O^{2\dim U}$. Homogeneity now guarantees that the **entire** ball $t^{2(M+J)}O$ is in $H(D_0)$, including zero. For a nonzero target of value $2k+r$ there, $r\in\{0,1\}$ and $k\ge M+J$, so scale a certified representing vector of the normalized target by $t^k$. The remainder of $B_1$ outside the certified ball is compact and consists of nonzero targets. Cover it by ordinary Hensel image balls from $D_0$. This completes the positive search. If the original polynomial fails coverage, the simultaneous finite-quotient negative search terminates independently of the progress of any positive search.

## Degree and quantifier scope

The [two-block reduction to a single output](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md) permits the total degree to grow. Its Frobenius encoding of arbitrarily many equation slots and target coordinates uses increasing powers. Arbitrary systems of simultaneous quadrics can also enforce circuit multiplication, while a scalar quadratic polynomial is covered by the algorithm here. These facts neither exhibit a fixed degree $d\ge3$ with the full two-block difficulty nor prove that every fixed-degree class is decidable. A reduction to scalar degree at most two, if found, would decide the entire equivalent two-block fragment by composition with this algorithm. Nothing in this proof assumes undecidability of that fragment.
