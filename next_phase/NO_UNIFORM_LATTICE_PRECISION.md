# No single-lattice precision bound even for smooth quartics in sixteen variables

Let $K=\mathbb F_p((t))$, and write $v_G(P)$ for the least coefficient valuation of a nonzero polynomial. A scalar normalizes an integral homogeneous equation to Gauss valuation zero. A primitive integral vector has at least one unit coordinate.

For every $N\ge1$ there is a smooth empty quartic in $\mathbb P^{15}$ over $\mathbb F_p(t)$ such that **after every projective linear change of coordinates and scalar normalization** it still has a primitive approximate zero through depth $4N+1$. This holds for each fixed prime. Thus a format-dependent depth bound after choosing one lattice cannot certify emptiness even at the equality $16=4^2$ in the [automatic-point bound](SINGLE_HYPERSURFACE_AT_THE_C2_BOUND.md).

## A binary restriction that defeats every basis

Write $P_0=X(X-Y)$. Use the binary quartic
$$
             f_N(X,Y)=P_0^2+t^{4N+1}Y^4 .
$$
For any $g\in\mathrm{GL}_2(K)$ let $r_0=X\circ g$, $r_1=(X-Y)\circ g$ and $r_Y=Y\circ g$. Put $a_j=v_G(r_j)$. Then $D=v(\det g)\ge a_0+a_1$, since the determinant of the first two rows is $\pm\det g$. Choose the smaller $a_j$ and a primitive integral vector $w$ in the kernel of that row, formed using its two coefficients divided by $t^{a_j}$. We have $v(r_Y(w))=D-a_j\ge\max(a_0,a_1)$. By multiplicativity of the Gauss valuation, the two summands of $f_N\circ g$ have respectively even and odd Gauss valuations, so its Gauss valuation is at most $2(a_0+a_1)$. Hence
$$
 v(f_N(gw))-v_G(f_N\circ g)
   \ \ge\ 4N+1+4\max(a_0,a_1)-2(a_0+a_1)
   \ \ge\ 4N+1.
$$
The restriction has no nonzero zero, by parity and $Y=0\Rightarrow P_0=X^2$. Its geometric zero set is finite, including in characteristic two when the binary form need not be separable.

## An empty quartic of maximal variable count

Write $N_j$ for the norm on the unramified constant extension of degree $j$, using a constant residue basis beginning with 1. Primitive inputs have unit norm, so on any nonzero tuple the norm valuation is $j$ times its least coordinate valuation. Set
$$
 Q(X_1,X_2,X_3,X_4)=N_2(X_1,X_2)+t N_2(X_3,X_4).
$$
This form is anisotropic and has valuation at most one on a primitive vector. Use three four-coordinate tuples $X,U,W$, one coordinate $Y$, and three further coordinates $V_1,V_2,V_3$. In these sixteen variables put
$$
 P=Q(X)-X_1Y,\qquad
 G_N=N_2(P,Q(U))+t^{4N+1}N_4(Y,V_1,V_2,V_3)+t^3 N_4(W).
$$
The three nonzero summands have valuation respectively even, $1$ modulo four, and $3$ modulo four. To vanish all must vanish, forcing $W=V=Y=0$, then $U=0$ and $Q(X)=0$, hence $X=0$. There is a quantitative bound at primitive vectors. If $Y$ or a $V_i$ is a unit, the second term has valuation $4N+1$. If $W$ is primitive, the third term has valuation three. If $U$ is primitive, the first term has valuation at most two. In the remaining case $X$ is primitive and $Y$ a nonunit. If its first pair has a unit, $Q(X)$ is a unit and $X_1Y$ is a nonunit. Otherwise $Q(X)$ has valuation one and $v(X_1Y)\ge2$. Thus $v(P)\le1$ and the first term again has valuation at most two. Since the minimum cannot cancel, $v(G_N)\le4N+1$ on all primitive vectors.

The restriction to the plane of $X_1,Y$, with other coordinates zero, is exactly $f_N$. Make arbitrary perturbations divisible by $t^{4N+2}$ in the degree-four coefficients, subject to retaining that binary restriction. These preserve emptiness. There is a smooth choice over $\mathbb F_p(t)$. Off the projective line of the two old variables the allowed variations give all first jets: multiply a linear form vanishing on the line but nonzero at the point by arbitrary cubics. Thus the incidence of singular hypersurfaces off the line cannot dominate the parameter space. On the line only the finitely many geometric zeros of $f_N$ need be checked. At each one there is an allowed variation with nonzero normal derivative, so finitely many proper singularity conditions can be avoided. This gives a nonempty smooth open in the affine coefficient space over an algebraic closure. The small perturbations over $\mathbb F_p(t)$ are Zariski dense there. The resulting positive-dimensional smooth projective hypersurface is geometrically integral and Fano by degree and dimension.

## Why the ambient coordinates cannot help

An ambient lattice intersects the original binary plane in a saturated rank-two lattice, a direct summand over the discrete valuation ring. Choose an adapted integral basis. The ambient Gauss valuation is at most the Gauss valuation of the binary restriction. Changing between bases of the same lattice preserves the Gauss valuation. A primitive vector in the summand stays primitive in the ambient lattice. The binary estimate therefore gives an ambient primitive vector whose value is at least $4N+1$ valuation steps above the ambient Gauss valuation. Taking $N$ arbitrarily large proves the assertion. A single fixed quartic is tested at a fixed $N$ in this construction; the uniform quantifier which fails ranges over all coefficient inputs of this one format.

A subsequent [conic calculation](MULTIPLE_LATTICES_AND_CURVED_APPROXIMATIONS.md) also excludes every uniformly bounded list of linear charts at fixed precision. Certificates using the valuation classes of several terms and parameter-dependent depths remain possible. Indeed the displayed arithmetic decomposition proves that the unperturbed form is empty. The result concerns one proposed way to detect emptiness, and leaves the decidability of the equality case open.
