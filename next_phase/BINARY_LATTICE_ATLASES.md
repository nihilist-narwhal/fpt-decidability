# Binary lattice atlases and the distance between root clusters

Let $K=\mathbb F_p((t))$, with $v(t)=1$. Fix an integer cutoff $B\ge1$. For a nonzero homogeneous binary form $F$ of degree $D\ge1$ write $v_G(F)$ for the least coefficient valuation. In a chart $g\in\mathrm{GL}_2(K)$ represent $x\in\mathbb P^1(K)$ by $g u$, where $u\in\mathcal O^2$ is primitive. The chart *excludes* $x$ as a root at depth $B$ if
\[
             E_g(x)=v(F(gu))-v_G(F\circ g)<B.
\]
This integer is independent of the chosen primitive representative, and is nonnegative or infinite. A scalar multiple of $F$, a scalar multiple of $g$, or a right basis change in $\mathrm{GL}_2(\mathcal O)$ leaves it unchanged. Write $M_B(F)$ for the least number of charts excluding all rational projective points, with value infinity when no finite list works.

**Classification.** Every binary form without a $K$-rational root has a finite atlas at depth one. For a family of such forms of fixed degree, $M_B(F)$ is uniformly bounded if and only if the convex hulls of the projected geometric roots defined below have uniformly bounded diameter. Every irreducible binary form of degree at least two takes at most two charts at depth one. Degree four is the first degree for which empty forms can require arbitrarily many charts at a fixed depth.

## The projected roots

Use the geometric realization $T_K$ of the lattice tree. Its vertices are homothety classes of rank-two $\mathcal O$-lattices. Adjacent classes admit representatives $tL\subsetneq L'\subsetneq L$. Edges have length one. Each vertex has $p+1$ incident edges and the ends are $\mathbb P^1(K)$. An integral basis determines the same vertex after any integral invertible change of basis.

Choose a finite splitting field $L/K$ of $F$, allowing inseparable extensions, and extend $v$ with $v(t)=1$. Extension of lattices embeds $T_K$ as a closed convex subtree of $T_L$, whose edges are given length $1/e(L/K)$. Indeed elementary divisors compute the same distances after extension, and extending each edge by the connecting path gives an isometric embedding of metric trees. The complete subtree is closed. A rational end $x$ of $T_K$ embeds as that same end of $T_L$.

Suppose $F$ has no rational root. For each geometric root $\alpha$, the ray from a vertex of $T_K$ to $\alpha$ follows $T_K$ until a unique last point $s_\alpha$ and then leaves. If it stayed in $T_K$ forever it would define a $K$-end, contradicting $\alpha\notin\mathbb P^1(K)$. Convexity and uniqueness of paths in a tree show that the last point is independent of the starting vertex in $T_K$. It can be inside a $K$-edge. Further extension of the splitting field preserves the point, by the same distance computation. Let $S$ be the closed convex hull of these finitely many points, and $L_S$ its diameter. Multiplicities do not change the hull.

For a chart vertex $v$ and a rational end $x$ there is an exact formula
\[
              E_v(x)=\sum_{\alpha}
                    \operatorname{length}([v,x)\cap[v,s_\alpha]),
\]
where the sum uses geometric multiplicities. To verify it, first take the standard vertex and use primitive coordinates over $L$ for $x$ and $\alpha$. The valuation of their two-by-two determinant is the length their rays travel together. In integral affine coordinates this is the valuation of their coordinate difference when they share the residue chart. Distinct residue directions give length zero. Equivalently, congruence of normalized projective coordinates through level $j$ of $L$ means their rays agree for $j$ edges of length $1/e(L/K)$. The primitive linear factor defined by $\alpha$ has Gauss valuation zero and evaluates to precisely this determinant up to a unit. Factor $F$ over $L$ and apply multiplicativity of the Gauss valuation, which follows by multiplying nonzero reductions after normalization. Changing coordinates gives the assertion at every vertex. The rational ray remains in $T_K$, so the segment beyond $s_\alpha$ contributes nothing. This calculation applies to repeated roots as well.

## Bounds in both directions

An end $x$ has a unique exit point $z$ from the finite subtree $S$: a ray towards $x$ starting anywhere in $S$ last meets $S$ at $z$. When $z$ is a $K$-vertex, the chart there has $E_z(x)=0$, because the outward ray shares no positive length with a segment to any $s_\alpha$. When $z$ is strictly inside a $K$-edge, it must be a leaf or $S$ must consist of this point. Take the adjacent $K$-vertex on that edge in the direction of $x$. Its ray to $x$ and its paths to $S$ immediately separate, again giving gap zero. Singletons inside an edge may require both adjacent vertices.

Thus all $K$-vertices in $S$, together with the outward adjacent endpoints at fractional leaves, suffice at $B=1$. The hull is covered by at most $D$ segments from a fixed anchor to all anchors, each of length at most $L_S$. Each segment contains at most $\lfloor L_S\rfloor+1$ distinct $K$-vertices. Allowing at most two extra vertices per leaf gives the coarse bound
\[
                          M_B(F)\le D(\lfloor L_S\rfloor+3).
\]

For the other direction take a diameter segment of $S$. There are at least $L_S-1$ ordinary $K$-vertices strictly inside it. Discard branch points of $S$, of which there are at most $\max(D-2,0)$ because every leaf of a nonsingleton hull is an anchor. At each remaining vertex $z$ choose a rational end $x_z$ leaving along an edge outside $S$. Such an edge exists since the path uses just two directions and the ambient valency is at least three.

For a chart vertex $v$ let $w$ be its nearest point in $S$. If $w\ne z$, a diameter endpoint on the other side of $z$ from $w$ is an anchor $s_\alpha$. The paths from $v$ to $x_z$ and $s_\alpha$ both traverse $[w,z]$. This is also true when $w$ lies off the diameter: since $z$ is not a branch point of $S$, the path from $w$ reaches one of its two sides. The gap is therefore at least $d(w,z)$, with the same inequality immediate when $w=z$. All sampled $z$ excluded by the chart lie within distance $B$ of $w$. Their positions on the diameter segment are at least one apart, so at most $2B+1$ are excluded. Consequently
\[
                 L_S\le (2B+1) M_B(F)+1+\max(D-2,0).
\]
The inequality is immediate for a singleton. These two bounds prove the uniform classification.

For an irreducible form all its distinct geometric roots are conjugate, including when they have a common inseparable multiplicity. The conjugations fix $T_K$ pointwise, so all $s_\alpha$ coincide. The preceding singleton construction needs at most two charts. Choosing just one nearest $K$-vertex instead gives $E_v(x)\le D/2$ at every rational end, since every segment in the formula then has length at most $1/2$. An empty binary form of degree two or three must be irreducible, as a proper factorization would include a linear factor. A nonzero linear form already has a rational projective zero.

## The quartic with two clusters

For the [quartic lattice obstruction](NO_UNIFORM_LATTICE_PRECISION.md) put
\[
             f_N(X,Y)=(X(X-Y))^2+t^{4N+1}Y^4\qquad(N\ge1).
\]
Opposite valuation parity and the value at infinity exclude rational roots. Modulo $t$ the monic polynomial $f_N(X,1)$ has coprime factors $X^2$ and $(X-1)^2$. Hensel factorization therefore gives two quadratic factors over $K$, each irreducible by the absence of rational roots. This works also in characteristic two.

There is an explicit near-optimal chart count. Put $R=\lceil B/2\rceil-1$. Then
\[
 \left\lceil \frac{2\max(2N-R,0)}{2R+1}\right\rceil
       \ \,\le M_B(f_N)\le\,
              3+2\left\lceil\frac{2N}{2R+1}\right\rceil .
\]
In particular the leading term for fixed $B$ is $4N/(2R+1)$.

For a lower bound use the ends $x_k=[t^k:1]$, $1\le k\le2N$, at which the affine evaluation has valuation $2k$. For any $g$ put
\[
 a=v_G(X\circ g),\quad b=v_G(Y\circ g),\quad
 a_1=v_G((X-Y)\circ g),\quad D_g=v(\det g),\quad G=v_G(f_N\circ g).
\]
Let $c_k=v_G((X-t^kY)\circ g)$. The coordinates of $g^{-1}(t^k,1)$ have minimum valuation $c_k-D_g$ by the two-by-two inverse formula. Thus
\[
                       E_g(x_k)=2k+4(D_g-c_k)-G.
\]
For $k\ne a-b$ one has $c_k=\min(a,b+k)$, giving
\[
             E_g(x_k)=2|k-(a-b)|+4D_g-2(a+b)-G.
\]
The constant is nonnegative: determinants give $D_g\ge a+b$ and $D_g\ge a+a_1$, and the two terms of $f_N\circ g$ have Gauss valuations of opposite parity, so $G\le2(a+a_1)$. It follows that $E_g(x_k)\ge2|k-(a-b)|$ for every $k$, including the omitted tie where the right side is zero. By the symmetry $X\mapsto Y-X$, the same bound for the second cluster uses the center $a_1-b$ and the ends $[1-t^k:1]$. Both centers cannot be positive, since $Y=X-(X-Y)$. For $k>R$ only a positive center can exclude a tested point. It can exclude at most $2R+1$ values of $k$ across the two branches. This proves the lower bound.

For an upper bound use the standard chart for points outside the two residue neighborhoods of $0$ and $1$, including infinity. In the neighborhood of $c\in\{0,1\}$ take charts $z=c+t^j h$ in affine coordinates. For $1\le j,k=v(z-c)\le2N$ the gap is exactly $2|j-k|$. Indeed the unnormalized affine valuation is $2k$, the transformed Gauss valuation is $2j$, and making the coordinates primitive adds $4\max(j-k,0)$ to the evaluation. Cover $1,\ldots,2N$ by integer intervals of radius $R$ with centers in that range. The extra chart $j=2N+1$ in each neighborhood gives gap zero for all $k\ge2N+1$, including $z=c$. This proves the upper bound.

The same lower bound applies to the smooth quartics in sixteen variables constructed with this binary restriction. Each ambient lattice induces a lattice on the binary subspace. A primitive vector there stays primitive in the ambient lattice because the intersection is saturated over the DVR. In an adapted basis the ambient Gauss valuation is at most the restricted Gauss valuation. A chart that excludes a point of the line must therefore also exclude that point in its induced binary chart.

This locates the first binary obstruction to a bounded list of linear charts at fixed depth. Two quadratic clusters already generate a segment of unbounded length. For these quartics the nonlinear function $P=X(X-Y)$ records both clusters at once: the two terms $P^2$ and $t^{4N+1}Y^4$ have opposite valuation parity whenever both are nonzero. That arithmetic certificate has fixed size. The tree obstruction concerns linear charts with bounded number and precision. It neither excludes other certificate formats nor decides how to find them for general higher-dimensional fibers.
