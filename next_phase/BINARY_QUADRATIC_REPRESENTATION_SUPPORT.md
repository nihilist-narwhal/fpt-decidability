# Which quadratic forms are represented by a nonsingular binary form?

Let $O=\mathbb F_p[[t]]$, $R_N=O/t^N$, and $r\ge1$. A target is a homogeneous quadratic polynomial $B$ in $r$ indeterminates over $R_N$, with every coefficient retained, including square terms in characteristic two. For a fixed binary source $Q$, ask whether $B(v)=Q(Yv)$ as a polynomial, for some $2\times r$ matrix $Y$ over $R_N$. The answer below includes the zero target, repeated factors, and targets vanishing to any order below $N$.

**Result.** For binary $Q$ whose polar form is nonsingular modulo $t$, there is an explicit formula for the number of distinct represented targets at every $N$ and in every target rank. Both representation and its complement also have effective existential valued-field descriptions with the target coefficients and modulus left free. Consequently, under the project's existential decision input, one can decide whether **every input at every depth** in a fixed polynomial family $B(x)$ is represented. The exact count and support criteria themselves require no resolution assumption. The full isometry group fails to have bounded orbit-count diversity already for the split plane.

**Subsequent all-rank result.** At odd primes a [quadratic-lattice criterion](ODD_QUADRATIC_REPRESENTATION_ALL_RANKS.md) treats every unimodular source rank and every target rank at once.

## Normalization

The two source models are $H(a,b)=ab$ and the norm from $O_E=\mathbb F_{p^2}[[t]]$ to $O$. Over the residue field these are the two nonsingular binary forms up to isometry (a unit scalar is absorbed by rescaling one factor or by a norm). An isometry modulo $t$ lifts one coefficient layer at a time. The derivative of the change of variables at an invertible matrix, in suitable coordinates, is $v\mapsto\operatorname{pol}_Q(v,Mv)$. Because the polar matrix is invertible, the matrix inside the quadratic expression ranges over all matrices; diagonal and upper triangular entries suffice to prescribe every quadratic coefficient, even in characteristic two. Completeness gives the integral isometry. The norm on units is onto: lift a finite-field norm preimage and correct each successive digit by the surjective residue trace. Thus the two model images also apply to integral sources with these two reduction types.

Write $k$ for the least order of a coefficient of a nonzero target, and $L=N-k$. In a product of two linear polynomials, their coefficient orders add until the result vanishes: after removing their contents, the residue polynomial ring is a domain. In the norm case conjugate factors have equal order, so $k$ must be even. Conversely any primitive represented form at depth $L$ can be rescaled to content $k$ at depth $N$ in the split case, and to any even content there in the norm case. The zero form is always represented. Thus classifying the primitive part suffices. Division by $t^k$ here is external bookkeeping for counts. A definable replacement is given below.

## Exact counts of distinct targets

Put $d=r-1$, $P=(p^r-1)/(p-1)$ and $P_E=(p^{2r}-1)/(p^2-1)$. Let $J$ be $\binom{P}{2}$ for $H$, or $(P_E-P)/2$ for the norm. For each primitive residue target the two projective factors are either distinct or repeated over the algebraic closure. Unique factorization over the residue field gives $(p-1)J$ distinct-factor targets and $(p-1)P$ repeated-factor targets: the distinct factors in the norm case are nonrational conjugate lines, and a repeated line is rational.

At depth $L$, put $a_L=p^{d(L-1)}$, $c_L=\lceil L/2\rceil$ and
$$
 D_L=a_L^2,\qquad
 E_L=a_L+\sum_{h=1}^{c_L-1}
 \frac{a_L\big(p^{d(L-h)}-p^{d(L-h-1)}\big)}{2p^{dh}}.
$$
The number of represented primitive forms is
$$
 T_Q(L)=(p-1)p^{L-1}\big(JD_L+P E_L\big).
$$
The full projected count is **one plus the sum of $T_Q(N-k)$** over $0\le k<N$, restricting to even $k$ in the norm case. These finite geometric sums are effective for every $r,p,N$. They also give a rational generating series in depth: split by parity, sum the geometric progressions (for $d=0$ the inner summands vanish), then convolve with the series for all contents or even contents.

**Why the same repeated-factor term occurs in both cases.** For each residue target choose a residue vector $e$ on which it is nonzero and use it as the first basis vector. Such a vector exists even over $\mathbb F_2$: evaluations at basis vectors and their pairwise sums detect all quadratic coefficients. The value at $e$ has $p^{L-1}$ unit lifts and can be divided out. A normalized split form is
$$
 (X_1+U)(X_1+V),
$$
where $U,V$ are linear forms in the other $d$ coordinates. In the norm case $V=\bar U$ over $O_E/t^L$. Fix the order of distinct residue factors. These give $D_L$ normalized lifts: the split slopes have independent lifts, or the single extension-field slope has $p^{2d(L-1)}$ lifts. Uniqueness in this count follows from the distance test below with $h=0$ and the prescribed orientation.

For equal residue factors put $h=\nu(U-V)$, where $\nu$ is the least order of a coefficient, capped at $L$. Holding the sum fixed, a new ordered pair is $(U+A,V-A)$. It gives the same polynomial exactly when
$$
 \nu(A)+\nu(U-V+A)\ge L.
$$
This follows by multiplying the two linear polynomials over the residue domain after removing their contents. For $h<c_L$ the permissible $A$ lie in two disjoint balls of radius in valuation $L-h$, centered at $0$ and $V-U$. For $h\ge c_L$ they form one ball of radius $c_L$. Indeed if one distance is less than $h$ the other equals it; if a distance exceeds $h$ the other equals $h$. In the close case the same ultrametric comparison with $c_L$ suffices. Each alternative pair is in the same separated or close class, with the same $h$ when separated.

For the split source, the number of ordered lifts at $1\le h<c_L$ is $a_L(p^{d(L-h)}-p^{d(L-h-1)})$. For the norm source write $U=A_0+\theta B_0$ in a constant unramified basis: $A_0$ lifts the given rational slope and $B_0$ has zero residue. Since $\theta-\bar\theta$ is a unit, $h=\nu(B_0)$ and the same numerator results. In computing the norm fiber, the shifts must have trace zero. The integral trace-zero module is free of rank one over $O$, generated by a unit (in characteristic two it is $O$ itself), so its two balls have the same sizes as in the split calculation. The fiber size at $h<c_L$ is $2p^{dh}$. For the close class the number of ordered lifts is $a_Lp^{d(L-c_L)}$ and its single ball has size $p^{d(L-c_L)}$. Division gives $E_L$ as displayed. This accounts for all singular collisions without choosing representatives of large orbit sets.

## A free-parameter criterion and one further quantifier

Represent the depth by any nonzero $z\in tO$. Lift the target coefficients integrally. Check first whether they all belong to $zO$. Otherwise select $e$ from the fixed basis vectors and pairwise sums such that $\rho=B(e)$ has minimum coefficient order $k<v(z)$. After a fixed invertible residue change of variables and division by $\rho$, work modulo $w=z/\rho$. Write the normalized form as
$$ X_1^2+bX_1+c $$
with $b$ linear and $c$ quadratic in the remaining indeterminates. The factorization argument above proves equivalence with this normalized test. In the norm case $\rho$ is a norm exactly when $k$ is even, because all units are norms. This applies to arbitrary integral lifts of the target and does not require naming $t^k$ in the formula.

* For odd $p$, put $D=b^2-4c$ and choose a fixed nonsquare $\epsilon\in\mathbb F_p^\times$. Test whether $D$ (split), or $D/\epsilon$ (norm), is the square of a linear form modulo $w$. This is necessary and sufficient by taking the half-sum and half-difference of the two monic factors; in the norm case the difference is $\sqrt\epsilon$ times a rational linear form. For the square test let $M$ be the coefficient matrix of the quadratic, halving the off-diagonal coefficients. A matrix zero modulo $w$ passes. Otherwise require a diagonal pivot $m=M_{jj}$ of minimum entry order $s<v(w)$, a square in $K=\mathbb F_p((t))$, and for all $i,l$ require
$$ v(mM_{il}-M_{ij}M_{lj})\ge v(w)+s. $$
If $M=ff^t\bmod w$, choose $j$ minimizing the order of $f_j$. Its square has order $s$ and $m$ differs by higher relative order, so $m$ is a square by Hensel. Expanding each minor gives the displayed bound. Conversely take $f_i=\sqrt m\,M_{ij}/m$; the ratios are integral and the minor inequalities prove the required congruences. Both square and nonsquare are existential tests, by the four square classes with representatives $1,\epsilon,t,\epsilon t$. A finite disjunction over pivots handles failure as well as success.
* For $p=2$, put $\delta=0$ for the split plane and $\delta=1$ for the norm, using $\theta^2+\theta+1=0$. The test is existence of a linear form $U$ with
$$ U^2+bU+\delta b^2=c\pmod w. $$
For the norm the two factors have slopes $U+\theta b$ and $U+(\theta+1)b$. Equating coefficients gives simultaneous additive polynomial congruences in the entries of $U$, including the mixed coefficient conditions on pairs of entries. Their coefficients may depend on the input $b$. The [finite additive dual certificate](PRIOR_WORK_ON_EMPTY_FIBERS_AND_DECIDABILITY.md) expresses failure existentially at this precision, and direct witnesses express success.

These tests use only finitely many coefficient evaluations, rational operations on their stated domains, and congruences in the named field for each fixed $r$. The zero cases, even or odd valuation, and each valuation comparison have existential descriptions with existential complements. Thus for any prescribed polynomial coefficient map $x\mapsto B(x)$ over $\mathbb F_p[t]$, a bad input at any depth is expressed by a single existential field sentence: choose $z\ne0$ in $tO$, integral $x$, and the failure certificate. One can include a quantifier-free ring guard on $x$ interpreted modulo $z$. Deciding this sentence under full resolution decides the guarded all-depth $\forall x\exists Y$ test. The source coefficients may also be polynomial in $x$ on a guard requiring nonsingular polar reduction. Its reduction type is a finite residue test, and the lifting argument in the normalization section applies separately at each input. This uses the input-specific test; the total count of freely varying targets alone would not give the same conclusion for $B(x)$.

A concrete failure of coarser data occurs at $p=2$. For $0<2j<N$, the targets $t^{2j}X_1X_2$ and $t^{2j}(X_1^2+X_1X_2+X_2^2)$ have identical polar forms, identical content, and zero reduction. Only the first is represented by the split plane, since after removing content the residue of the second is irreducible. The normalized test retains exactly the square coefficients lost on taking the polar form.

## What happened to the proposed symmetry?

For the split plane its full isometry group over $R_N$ consists of reciprocal unit scalings of the two factors and their interchange. Indeed preservation of $ab$ forces the two diagonal quadratic coefficients to vanish and the mixed coefficient to be one. One of the two cross products of matrix entries must then be a unit in the local ring, forcing the other two entries to vanish.

For $r\ge2$ take $B_k=t^kX_1X_2$, $0\le k<N$. Let $i$ be the content order of the first factor; that of the second is $k-i$. After removing contents at depth $L=N-k$, the factors are a unit multiple of $X_1$ and its reciprocal times $X_2$, in either orientation, by the distinct-factor calculation. Lifting their $r$ coefficients back contributes $p^{rk}$ choices. Thus the number of witnesses is
$$2(k+1)(p-1)p^{N-1+(r-1)k}.$$
On the fixed-content stratum the scaling stabilizer has $p^{\min(i,k-i)}$ elements. Interchange identifies the two orientations freely on scaling orbits. The full orbit count is consequently
$$p^{(r-1)k}\sum_{i=0}^k p^{\min(i,k-i)}.$$
Both numbers increase strictly with $k$. At a single large depth the diversities of positive witness counts and positive orbit counts are therefore unbounded as depth varies. The [generic orbit criterion](COUNTING_PROJECTED_INPUTS.md) alone cannot certify this class through its bounded-diversity hypothesis. Computing the collisions of factor presentations does.

**Verification and scope.** The [exhaustive checker](../lab/check_binary_form_projection.py) enumerates coefficient tuples of both source models independently of the formula, checks distinct-target counts, tests the support rule on every binary target in the listed binary-target cases, tests the support criteria for all normalized monic ternary targets in the listed ternary cases, and checks selected witness counts and full-group orbits. This round settles the nonsingular binary source class. Common factors shared among three or more interacting source coordinates and binary sources with bad reduction require additional analysis. The result supplies a quantified fragment, leaving the full decidability problem open.

**Literature boundary.** Classical local representation densities, for example T. Yang, *An explicit formula for local densities of quadratic forms*, concern counts of representations for a prescribed target. The observable here counts each distinct target once at finite depth, including singular targets, and asks for a uniform description of omitted targets. The repository search located the [quadratic refutation bounds](ALLDIM_QUAD_AND_R3_PC_CEILING.md) and the [prior-work audit](PRIOR_WORK_ON_EMPTY_FIBERS_AND_DECIDABILITY.md). The external bibliography and full-text lookups were blocked in this environment. Priority and possible derivations from existing finite-ring representation formulas remain unchecked.
