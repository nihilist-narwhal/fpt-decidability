# Thin valuation representatives under additive quantification

Let $K=\mathbb F_p((t))$, with $v(t)=1$. A fiber $S\subseteq K$ is **good through $N$** if it meets every shell of value $0,\ldots,N$, and two representatives of the same value $n$ in that interval always differ by an element of value strictly greater than $2n$. One fixed field formula with fibers good through unbounded $N$ would define multiplication on the natural numbers. [Arithmetic criterion](FINITE_VALUATION_REPRESENTATIVES_AND_ARITHMETIC.md)

## Uniform bound with arbitrary quantifier alternation

Fix a formula in which, after the external parameters are specialized, every atomic locus in the tuple of **all remaining field variables** is an affine coset of an additive subgroup, or is empty. Permit finitely many Boolean operations and arbitrary alternations of field quantifiers. There is a computable bound on the good endpoints of its unary fibers, depending only on the syntax. The subgroups, their indices, their centers, and the dimensions of intermediate projections can all vary across instances. The argument works for any fixed number of variables. It requires no resolution assumption.

Examples include affine equations in additive polynomials with parameter coefficients, coupled Frobenius and Cartier operators, and membership of additive expressions in balls whose radii depend on the external parameters. The constant-coefficient functional on Laurent series is additive and may also occur. One may specify a bounded Boolean combination of affine cosets per atom by expanding it first. The hypothesis tests joint additivity in the free **and bound** variables. In particular, an atom involving the product of two varying field elements can fall outside it.

### 1. Eliminating a projection

In a finite product of elementary abelian $p$-groups, let $\pi$ be a coordinate projection. A Boolean combination of $m$ cosets splits into at most $2^m$ cells, each of the form
$$
P\setminus\bigcup_{j=1}^r C_j,\qquad r\le m,
$$
where $P$ is the intersection of the positive cosets (the whole space if there are none). Discard empty cells and empty excluded cosets. For $x\in\pi P$, the fiber $P_x$ is a translate of $H=\operatorname{dir}(P)\cap\ker\pi$. Its intersection with $C_j$, when nonempty, is a translate of $H_j=H\cap\operatorname{dir}(C_j)$. Here $\operatorname{dir}(P)=P-P$ for nonempty $P$.

Write $J=\{j:[H:H_j]<\infty\}$ and $H_0=\bigcap_{j\in J}H_j$, with the empty intersection interpreted as $H$. The finite-index exclusions remove whole $H_0$-cosets. If they leave one such coset, the other exclusions cannot cover it. Indeed for each $j\notin J$, the image of $H_0$ in $H/H_j$ has infinite dimension over $\mathbb F_p$. Choose $d$ with $p^d>r$. Inside $H_0$ take the finite-dimensional span $W$ of $d$ independent lifts modulo each of these $H_j$. On a translate of $W$ inside the surviving coset each remaining exclusion removes at most $|W|/p^d$ points. Their union leaves a witness. If there are no remaining exclusions the witness exists immediately.

It remains to check coverage by the finite-index exclusions. For $I\subseteq J$ let $H_I=\bigcap_{j\in I} H_j$, with $H_\varnothing=H$, and let
$$
Q_I=\pi\bigl(P\cap\bigcap_{j\in I} C_j\bigr).
$$
Each $Q_I$ is an affine coset or empty. For $x\in\pi P$, inclusion-exclusion counts the surviving $H_0$-cosets exactly:
$$
\sum_{I\subseteq J}(-1)^{|I|}\mathbf 1_{Q_I}(x)[H_I:H_0].
$$
The truth of “this sum is positive” depends only on the membership bits in at most $2^r$ cosets, with $Q_\varnothing=\pi P$ also enforcing the domain. The indices may depend on the instance, but the **number of bits** has a syntactic bound. In fact every $Q_I$ comes from projecting an intersection of a subset of the same original $m$ cosets. Across all cells the resulting Boolean function uses at most $2^m$ cosets, including the empty intersection. Empty input cosets can also be retained in this fixed list. Universal quantification follows by complement and existential projection. Recursing gives an integer $M$ bounding the number of unary cosets needed in any specialized fiber. For example one can start with one per atom, sum at binary Boolean connectives, preserve the count at complement, and apply $m\mapsto2^m$ at each projection. This computes a bound without having to decide any subgroup index. The projection argument is an elementary version of the coset elimination familiar from the model theory of modules.

### 2. A Boolean combination of $M$ unary cosets cannot be a long section

Suppose $N\ge1$. From each shell indexed by $\lfloor N/2\rfloor<i\le N$ choose $r_i\in S$ of value $i$. If there are more than $2^M(3^M+1)$ indices, more than $3^M+1$ of the representatives have the same membership pattern in all $M$ cosets. Let $i$ be the least of these indices.

For a coset $a+H$ missed by $r_i$, the quotient element $\delta=a-r_i+H$ is nonzero. Color $K/H$ with at most three colors so that two elements differing by $\delta$ always have different colors. This is possible by coloring each orbit of translation by $\delta$, a cycle of length $p$. Use the joint colors from all missed cosets on the later representatives. Two of them, $r_j,r_k$ with $i<j<k$, have the same joint color. Then $r_i+r_j-r_k$ misses every coset missed by $r_i$. It belongs to every coset containing $r_i$, because $r_j,r_k$ belong to those same cosets. It is thus another member of $S$, of value $i$. Its displacement from $r_i$ has value $j\le N\le2i$, contradicting goodness. We obtain the convenient uniform bound
$$
N\le 2^{M+1}(3^M+1).
$$
A smaller bound follows by separating each forbidden quotient element from zero by one linear functional and taking linear combinations of later differences with distinct output valuations. [Dimension bound and its limits](PROJECTED_MOVING_FILTRATION_BOUND.md)

The bound is deliberately loose. Neither this argument nor the projection argument requires the predicates to be given by a fixed list of univariate field polynomials.

## Thresholds that move with the level being tested

The preceding proof also handles formulas with thresholds that depend on the output itself. Write $n=v(s)$ for the nonzero output, and hold $n$ fixed while eliminating all auxiliary field variables. For each atom suppose the corresponding set of full tuples, with the level supplied externally, is an affine coset $C_n$ or empty. Suppose its nonempty cosets shrink as $n$ grows, meaning $C_j\subseteq C_i$ whenever $j>i$ and both are nonempty. No assumption on the set of levels where an atom is empty is necessary. For example, the test
$$
v(L(s,w)-a)\ge c+d\,v(s)
$$
has this property for an additive map $L$, an externally fixed center $a$, and a nonnegative slope $d$. Strict inequalities, Boolean combinations, and unrestricted alternation of the auxiliary quantifiers are allowed. The cosets concern all tuples at an externally supplied level. The condition that $s$ itself has that level is imposed only at evaluation.

Under projection, the preceding elimination used only intersections and coordinate projections of the original cosets. Making the full list of these operations in advance works for every level. Intersection and projection preserve shrinking among nonempty sets. The resulting Boolean function of the final unary bits is allowed to depend on $n$, because the finite-index choices or their indices can change. In the coloring proof, choose representatives with the same bit pattern measured at their *own* levels. If a bit is true at $i$, the representatives at $j,k$ belong to the earlier coset by shrinking. If it is false, use the quotient coloring for that frozen coset at $i$, ignoring empty cosets. The perturbed representative has the same level and the same bits as $r_i$, so it is evaluated using the same Boolean function. The very same bound follows.

### Thresholds that can move in either direction

There is a version for homogeneous rows with bounded rate of change. Give each field coordinate $x_l$ a fixed integer weight $u_l$, with $u_s>0$. Let $D_E$ multiply coordinate $l$ by $t^{u_l E}$. Suppose each additive row $L_b$ scales by $L_b(D_E x)=t^{W_b E}L_b(x)$, with positive integer $W_b$. Allow an externally fixed affine center $a_b$ per row. For an inequality row use $v(L_b(x)-a_b)\ge\theta_b(n)$, where
$$
\theta_b(j)\ge\theta_b(i)-A(j-i)\quad(j>i)
$$
for a common fixed nonnegative integer $A$. Exact affine equalities can be included without any threshold condition. Strict inequalities between integer values can be treated by raising their threshold by one.

As before, let $M$ bound the number of terminal unary cosets, and put $B=2^M(3^M+2)$. Choose the last $B$ consecutive levels ending at $N$, and set $E=AB$. On this block every atomic family has the following property for $i<j<k$: whenever $C_i$ is nonempty and $z_j\in C_j,z_k\in C_k$,
$$
D_E(z_j-z_k)\in\operatorname{dir}(C_i).
$$
Indeed the centers cancel, and scaling raises the value of the row difference by $W_bE$, enough to meet the earlier threshold. For an exact equation the difference maps to zero. This property survives intersections by intersecting direction spaces, and survives coordinate projections by lifting the two later points separately and using that $D_E$ acts coordinatewise. Thus it holds for every generated terminal unary coset family. In particular we do not require nestedness for these thresholds.

Apply the coloring proof on this block, coloring the later points $t^{u_s E}r_j$ in the earlier negative quotients. The direction property handles all the positive cosets. The perturbation has value $j+u_s E>i$ and at most $2i$ as soon as $N\ge (2+u_s A)B$. Such an endpoint is impossible. This is a bound for each fixed syntax and fixed rate bound, at every auxiliary quantifier depth. Uniform weights across the jointly observed rows and a uniform lower bound on the rate of change are genuine hypotheses in this argument.

## Consequence for the full theory

A construction of arithmetic by this representative criterion would have to leave the fragment above. The theorem controls the length of runs of representatives. It supplies neither truth values for arbitrary field sentences nor the truth values of the instance-dependent subgroup index conditions that appeared during projection. The distinction matters even if much stronger bounds can eventually be proved.
