# A conic forces exponentially many lattice charts for a smooth empty quartic

Let $K=\mathbb F_p((t))$, $\mathcal O=\mathbb F_p[[t]]$, and $v(t)=1$. For every prime $p$ and integer $N\ge1$ there is a geometrically smooth quartic $F_N$ in $\mathbb P^{15}$ over $\mathbb F_p(t)$ with no $K$-point. Put $d=4N+1$. If a list of lattices makes the normalized value of $F_N$ at most $C$ in at least one lattice at **each** point of $\mathbb P^{15}(K)$, then for every integer $0\le C<d$ the list has size at least
\[
                 p^{\,\lceil(d-C)/4\rceil}.
\]
The bound holds even when arbitrary lattices over $K$ may be chosen after seeing $F_N$. It is attained on the explicit conic parameter set used to prove it. There is no upper bound asserted here for the rest of projective space. The [single-lattice obstruction](NO_UNIFORM_LATTICE_PRECISION.md) used a binary restriction; retaining a ternary one gives a comparison between the sets handled by several lattices.

## Normalization and restriction

For a rank-$m$ lattice $\Lambda=g\mathcal O^m$ and a nonzero vector $x\in K^m$, define $A_\Lambda(x)=\min_i v((g^{-1}x)_i)$. Write $v_G$ for the least valuation of a nonzero coefficient of a polynomial. The normalized value of a homogeneous quartic is
\[
 D_\Lambda(F,[x])=v(F(x))-4A_\Lambda(x)-v_G(F\circ g).
\]
Indeed $t^{-A_\Lambda(x)}g^{-1}x$ is primitive. The expression is independent of the representative of $[x]$, of the basis of $\Lambda$, and of rescaling $F$. An integral change of basis and its integral inverse preserve Gauss valuation.

Let $S\subset K^m$ be a linear subspace on which $F$ does not vanish identically. Its intersection with $\Lambda$ is a saturated lattice of full rank in $S$ and is a direct summand of $\Lambda$ over the discrete valuation ring $\mathcal O$. In an adapted basis the ambient Gauss valuation is at most the Gauss valuation of the restricted polynomial; also $A_\Lambda(x)=A_{\Lambda\cap S}(x)$ for $x\in S$. Thus
\[
 D_\Lambda(F,[x])\ \ge\ D_{\Lambda\cap S}(F|_S,[x]).
\]
A lattice that is shallow at an ambient point of $S$ must therefore be shallow on that point of the restriction.

## Two shallow points must have close parameters

Use the quadratic norm $H(X_1,X_2)$ of the unramified constant extension of degree two in a constant basis starting with $1$. Write $P(z)=H(1,z)=1+bz+cz^2$, where $c\in\mathbb F_p^\times$. For $z\in\mathcal O$, $P(z)$ is a unit, since its reduction is the norm of a nonzero residue vector. In the three variables $X_1,X_2,Y$ put
\[
 Q=H(X_1,X_2)-X_1Y,\qquad f_N=Q^2+t^dY^4,\qquad x(z)=(1,z,P(z)).
\]
Then $Q(x(z))=0$ and $v(f_N(x(z)))=d$. The polar form $B_Q(x,y)=Q(x+y)-Q(x)-Q(y)$ satisfies the exact identity
\[
                B_Q(x(z),x(u))=-c(z-u)^2 .
\]
It follows by expanding $2+b(z+u)+2czu-P(z)-P(u)$, which is valid in characteristic two as well.

Fix any rank-three lattice with basis $g$. Put $\mu=v_G(Q\circ g)$ and $A_z=A_\Lambda(x(z))$. Gauss valuation is multiplicative, by reduction of normalized polynomials to the residue domain. The valuations of $(Q\circ g)^2$ and $t^d(Y\circ g)^4$ are even and odd, respectively. Hence $v_G(f_N\circ g)\le2\mu$. If $D_\Lambda(f_N,[x(z)])\le C$, this forces
\[
                      4A_z+2\mu\ \ge\ d-C .
\]
Each coefficient of the polar form of $Q\circ g$ has valuation at least $\mu$. Consequently two shallow parameters satisfy
\[
 2v(z-u)=v(B_Q(x(z),x(u)))\ \ge\ \mu+A_z+A_u\ \ge\ (d-C)/2 .
\]
In particular they agree modulo $t^k$, with $k=\lceil(d-C)/4\rceil$. Each lattice can handle points from at most one of the $p^k$ classes of $\mathcal O/t^k\mathcal O$. This proves the claimed lower bound whenever $F_N$ has the displayed ternary restriction.

## Sharpness on this parameter set

Fix one representative $z_0\in\mathcal O$ of a residue class and the following integral basis:
\[
 e_0=x(z_0),\qquad e_1=(0,1,P'(z_0)),\qquad e_2=(0,0,c).
\]
At $R e_0+T e_1+U e_2$, one has $Q=c(T^2-RU)$ and $Y=P(z_0)R+P'(z_0)T+cU$. Take the lattice with basis $e_0,t^ke_1,t^{2k}e_2$. The Gauss valuations of $Q$ and $Y$ in this basis are $2k$ and $0$, so the Gauss valuation of $f_N$ is $\min(4k,d)$. For $z=z_0+h$ with $v(h)\ge k$, the vector $x(z)=e_0+h e_1+h^2 e_2$ is primitive in this lattice. Its normalized value is $d-\min(4k,d)\le C$. Taking one lattice per class attains the lower bound on these projective points. For an ambient quartic with this restriction, extend each basis by a complementary basis multiplied by $t^M$. For sufficiently large $M$ all terms using a complementary coordinate have valuation larger than the ternary Gauss valuation, so the same sharpness on these points holds in the ambient space.

## Smooth empty quartics preserving the ternary restriction

Use three four-coordinate tuples $X,U,W$, one coordinate $Y$, and a three-coordinate tuple $V$. Write $N_j$ for the unramified constant norm of degree $j$ in a residue basis beginning with $1$, with $N_2=H$. Thus $v(N_j(u))=j\min_i v(u_i)$ on nonzero tuples. Put
\[
 J(X)=H(X_1,X_2)+tH(X_3,X_4),\qquad P_*=J(X)-X_1Y,
\]
\[
 G_N=N_2(P_*,J(U))+t^d N_4(Y,V_1,V_2,V_3)+t^3 N_4(W).
\]
On the $X_1,X_2,Y$ subspace this is $f_N$. The three summands, when nonzero, have respectively even valuation, valuation $1$ modulo $4$, and valuation $3$ modulo $4$, so their minimum cannot cancel.

Every primitive integral ambient vector satisfies $v(G_N)\le d$. If $Y$ or an entry of $V$ is a unit, the middle term has value $d$. If $W$ is primitive, the last term has value three. If $U$ is primitive, $v(J(U))\le1$ and the first term has value at most two. Otherwise $X$ must be primitive and $Y$ a nonunit. A unit among $X_1,X_2$ makes $P_*$ a unit; if the first pair has only nonunits, $v(J(X))=1$ and $v(X_1Y)\ge2$, giving $v(P_*)=1$. Thus $G_N$ has no projective $K$-point, and the same holds under all coefficient perturbations of value at least $d+1$.

Restrict those perturbations to the space of quartics vanishing on the entire projective plane $\Pi$ with coordinates $X_1,X_2,Y$. Over an algebraic closure there is a nonempty Zariski-open set of smooth members of the resulting affine family. Off $\Pi$, choose a linear form vanishing on $\Pi$ and nonzero at the point. Its products with arbitrary cubics give all first jets there, since cubics span value and first derivatives on an affine chart. Singularity at a fixed such point has codimension 16 in the coefficient space (value and 15 local derivatives), while these points have dimension 15. On $\Pi$ only points of the fixed plane quartic $f_N=0$ can be singular. Their underlying closed set has dimension one, even if the restriction is nonreduced. At each such point the 13 normal derivatives can vary independently by the 13 normal coordinates times a cubic nonvanishing there. This gives codimension at least 13 for singularity at that point. The incidence over either locus has dimension smaller than the coefficient space. The full projective singular incidence has closed image, proving the open assertion. The first-jet argument uses local affine derivatives and variation in normal directions, so it applies also in characteristic two where the plane quartic has vanishing tangential derivatives.

The permissible perturbation coefficients in $t^{d+1}\mathbb F_p[t]$ form an infinite set independently for each allowed monomial. Their product is Zariski dense, and some smooth perturbation $F_N$ is therefore defined over $\mathbb F_p(t)$. It keeps both the ternary restriction and emptiness. A smooth hypersurface of this dimension is geometrically integral (distinct geometric hypersurface components would intersect).

This proves that a format-dependent bound on both the number of linear lattices and the normalized precision fails even for smooth quartics in exactly $4^2$ variables. The arithmetic decomposition gives a direct emptiness proof here. The calculation leaves open certificates using nonlinear coordinates, multiple polynomial conditions, or precision that grows with the input.
