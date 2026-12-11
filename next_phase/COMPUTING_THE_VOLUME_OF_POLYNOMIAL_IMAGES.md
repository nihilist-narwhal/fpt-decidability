# Computing the Haar volume of a compact polynomial image

Fix $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$, and normalize additive Haar measure on $O^d$ to one. Given a tuple of polynomials $g\in\mathbb F_p[t][X_1,\ldots,X_n]^d$ and a positive rational tolerance, one can compute a rational interval of smaller width containing
\[
                         \mu\big(g(O^n)\big).
\]
No resolution hypothesis or decision procedure for universal-existential sentences is used. The polynomial coefficients are given by finite expressions. The distinction from arbitrary coefficient digit oracles is demonstrated below.

## Upper bounds from finite images

Write $S=g(O^n)$, a compact set, and $R_N=O/t^N O$. The inverse image in $O^d$ of $g(R_N^n)$ has explicitly computable measure $|g(R_N^n)|/p^{Nd}$. These compact open sets decrease to $S$: if $z$ belongs to all of them, the closed nonempty sets of $x\in O^n$ with $g(x)\equiv z\bmod t^N$ are nested, hence have a common point. Continuity of measure from above now gives upper bounds decreasing to the desired volume.

## Which lower neighborhoods suffice

Use the [inseparable projection decomposition](INSEPARABLE_PROJECTION_DECREASE.md) over $k=\mathbb F_p(t)$ on the morphism $g:\mathbb A^n\to\mathbb A^d$. In its ambient-target construction, a source stratum either supplies a smooth chart over the current target at its point, or has its image confined to a proper polynomial zero set in some iteratively unpacked target. In deficient generic rank, one unpacks the target $p$-coordinates and only the independent output coordinates on the source. Source dimension minus target dimension strictly decreases along continued branches. There are finitely many exceptional strata. Restrict to witnesses whose *original* source tuple lies in $O^n$. This is an open restriction in the field topology, so a neighborhood of each retained smooth witness can still be taken inside it.

Each exceptional set is Haar-null. A nonzero polynomial has a null zero set in a compact box by induction using its coefficient polynomials and Fubini, with a finite root set in each nonexceptional one-variable fiber. The packing map at depth $e$, writing $q=p^e$,
\[
  \pi_e:O^{qd}\longrightarrow O^d,\qquad
  (z_{ij})\longmapsto \left(\sum_{0\le j<q} t^j z_{ij}^{q}\right)_{i=1}^d,
\]
is an additive topological group isomorphism and preserves normalized Haar measure. Thus packed zero sets are null as well. It remains to enumerate boxes inside $S$ covering the image of every retained smooth-chart point. Merely finding a dense collection of points in an open image would not prove the measure assertion.

## Enumerating verified boxes

One may enumerate Hensel certificates directly, without first computing the whole stratification or a bound on the time of its construction. Here are their data and checks over $k$.

- At any unpacking depth use target variables $Z$ of length $qd$ and auxiliary variables $V$. Enumerate a square list $G(Z,V)$ with as many rows as there are $V$-variables, a polynomial $D$, and witness functions $X_i=A_i/D^{m_i}$ on $D\ne0$, $m_i\ge0$. The displayed polynomials may have coefficients integral at $t$ in $k$. Enumerate polynomial identities certifying $g(X)=\pi_e(Z)$ on $G=0,\ D\ne0$. Concretely, clear denominators in each difference and require that after multiplying by some power of $D$ its numerator be a displayed polynomial combination of the rows of $G$. All these checks are polynomial arithmetic over $k$.
- Enumerate integral rational centers $(\alpha,\beta)$ for $(Z,V)$. Require $D(\alpha,\beta)\ne0$ and $\det G_V(\alpha,\beta)\ne0$, and let $d_0,k_0$ be their respective valuations. Require $v(A_i(\alpha,\beta))\ge m_i d_0$. Choose an integer $L>\max(0,k_0,d_0,\max_i m_i d_0)$ and put $h=k_0+L$. Check $v(G_j(\alpha,\beta))\ge h$ for every row. A square system with no auxiliary variables has determinant one and no row-error conditions.
- Record the box $\pi_e(\alpha)+t^{qh}O^d$. Indeed, for any $Z\in\alpha+t^hO^{qd}$ the row errors at $\beta$ still have value at least $h$ and the determinant still has value $k_0$. Multivariate Hensel gives an exact $V'$ congruent to $\beta$ modulo $t^{h-k_0}=t^L$. Integrality of the polynomials makes their evaluation $1$-Lipschitz on these boxes. Thus $v(D(Z,V'))=d_0$, every numerator still has value at least $m_i d_0$, and the recovered $X$ is integral. The verified identities give an original witness. Additivity and bijectivity of packing show that the box recorded is precisely the image of the entire unpacked box.

For completeness, consider an actual successful smooth leaf and a point over $K$ in it with integral original witness. On a standard smooth chart over $k$, take free fiber coordinates $T$, complementary coordinates $V$, local equations $G(Z,T,V)$ with an invertible minor in $V$ at the point, and a principal open denominator. On the localized chart the rationally recovered original $X$ satisfies the packing identities. These are identities in the coordinate ring, with polynomial multipliers after localization. This is the same algebraic chart used in the [open-image certificate](INSEPARABLE_PROJECTION_DECREASE.md). Change coordinate scales by powers of $t$ where needed so the actual chart point is integral, and rescale equations and rational numerators/denominators so the displayed coefficient lists are integral. Enlarge a common denominator if needed. Its value and the nonzero minor value at the actual point are finite.

Choose the Hensel margin $L$ at this **actual point** before approximating its coordinates. Approximate $T$ by integral rational constants, substitute these constants in the chart and its identities, and approximate the actual $Z,V$ by integral rational $\alpha,\beta$, all to valuation at least $h=k_0+L$ (or larger). Density of $k$ in $K$ provides these choices. The determinant and denominator keep their values, the row errors meet the threshold, and the integral-source numerator bounds persist by continuity with the specified margins. Consequently the enumeration records a box that contains the original target itself. This argument does not need that the chosen rational approximate centers are exact points of the chart.

The union of all recorded boxes is therefore inside $S$ and omits only a Haar-null subset of $S$. Its measure is the limit of the increasing measures of its finite partial unions. Those measures are rational and computable: reduce the centers modulo the largest displayed precision and count the distinct classes covered. Dovetail the enumeration with the finite-image computations, retaining the best lower and upper bounds. They converge to the same number, so their gap eventually falls below any requested positive tolerance. The argument supplies no advance bound on that stage. A zero-dimensional target has volume one and can be handled directly.

## Why an arbitrary digit oracle does not suffice

For $a\in O$ consider the single-output polynomial
\[
       g_a(w)=\sum_{i=0}^{p-1}t^i w_i^p-a^{p-1}w_0 .
\]
At $a=0$ it maps $O^p$ bijectively onto $O$, giving volume one. For $a\ne0$ its image on $O^p$ is exactly
\[
  \{b\in O:\operatorname{ct}(a^{-p}b)=0\},
\]
where $\operatorname{ct}$ denotes the Laurent constant coefficient. To see this over the field, scale $w_i=a z_i$. The resulting additive map after division by $a^p$ is $\sum_i t^i z_i^p-z_0$. Every monomial of exponent outside $p\mathbb Z$ lies in its image, and the quotient relation $[t^{pn}]=[t^n]$ handles every nonzero integer exponent by repeated division. Any positive-valuation tail lies in the image of $z_0^p-z_0$ by Hensel. All outputs have zero constant coefficient. This also follows from the [additive fiber calculation](SELF_SIMILAR_SMOOTH_MULTISECTION_OBSTRUCTION.md).

An integral right side cannot have a nonintegral preimage for $a\in O$. If $m=\min_i v(w_i)<0$, then the packed sum has value at most $pm+p-1\le m$ by distinct valuation classes. If $v(w_0)>m$, the linear term has strictly larger value. If $v(w_0)=m$, the packed value is at most $pm<m$ and again smaller than the linear term. In either case the output has negative value. Thus the field calculation gives the asserted integral image. The map $b\mapsto\operatorname{ct}(a^{-p}b)$ on $O$ is a continuous additive $\mathbb F_p$-linear functional taking value $1$ at $b=a^p$. Its kernel has normalized measure $1/p$.

The image volume therefore jumps from $1/p$ to $1$ at zero even for polynomials of this fixed format. An algorithm using only finitely many coefficient digits to return an interval of width less than $1-1/p$ at $a=0$ would give the same answer for some sufficiently small nonzero $a$, which is impossible. Finite polynomial expressions allow exact algebraic checks that unbounded-precision digit input alone cannot provide. Computing the volume to tolerance also leaves equality with one undecided in general; since $S$ is compact, that exact equality is equivalent to surjectivity.
