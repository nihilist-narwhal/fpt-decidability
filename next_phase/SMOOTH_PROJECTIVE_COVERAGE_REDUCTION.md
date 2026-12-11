# Smooth projective complete intersections can carry the entire coverage problem

Put $k=\mathbb F_p(t)$, $K=\mathbb F_p((t))$ and $\mathcal O=\mathbb F_p[[t]]$. Under the standing resolution input and the [field-to-truncation reduction](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md), the following problems are computably many-one equivalent.

1. Decide $\forall^*\exists^*$ ring sentences of $K$ with named $t$.
2. Given a smooth projective family $X\subset B\times\mathbb P^s$ over an explicitly presented smooth affine $k$-variety $B$, decide if $X(K)\to B(K)$ is onto. It suffices to allow **smooth geometrically integral complete intersections of quadrics everywhere**, of positive relative dimension. The base can be a single principal open in affine space. The number of quadrics and the relative dimension are unbounded. One may additionally require all the fibers to be Fano.

There is also a uniform statement addressing higher quantifiers. An algorithm producing existential **absence formulas with parameters free** for all the families in 2 would yield such formulas for every existential field predicate. Together with the standing existential decision theorem it would decide the full first-order theory. The argument for this stronger implication uses the parameterwise proper replacement under resolution. A decision oracle for the sentences in 2 alone gives the two-block oracle in 1.

## One fixed precision, one smooth proper fiber

Consider simultaneous congruences $F_i(x,Y)\in A\mathcal O$ for $1\le i\le m$. All input and witness coordinates and the evaluated polynomial coefficients are integral, and $0\ne A\in t\mathcal O$. Write $n$ for the number of variables in $Y$. Add a free dummy variable if needed so $n\ge1$, and a zero row if needed so $m\ge1$. Rewrite the $F_i$ by finite arithmetic circuits in the quotient $\mathcal O/A\mathcal O$. At each gate introduce an integral wire variable and impose the matching addition or multiplication congruence. Final outputs are required to vanish modulo $A$. Every old solution gives integral lifts of all wires, and the residue class of each wire is forced in circuit order. Thus the new congruence rows have degree at most two in the witness variables. Reuse $m,n,F_i,Y$ for the new list. Introduce slack variables $S_i$, put $V=(Y,S)$, and take one guard variable $Z_j$ for each $V_j$. In the affine chart $T=1$ take

\[
       F_i(x,Y)-A S_i=0,\qquad Z_j^2-Z_j=tV_j^2 .
\]

Homogenize every row to degree exactly two in $(T,V,Z)$, including rows of degree zero or one. For the guards this gives $Z_j^2-TZ_j-tV_j^2$. Perturb **every homogeneous coefficient independently** by $A^{2m+2}\delta$, where $\delta\in\mathcal O$. At fixed $(x,A)$ the following are equivalent:

* the original congruences have an integral solution;
* the perturbed projective system has a $K$-point for one such choice of coefficients;
* it has a $K$-point for every such choice.

Given an original solution, the exact slacks are integral and Hensel at $0$ gives guard roots reducing to zero; their derivatives $2Z_j-1$ are units also in characteristic two. Freeze $Y$. The square subsystem in $(S,Z)$ has a triangular block Jacobian with determinant $(-A)^m$ times a unit. At the old point, the perturbed errors have valuation greater than $2m v(A)$ and the determinant retains valuation $m v(A)$. Multivariable Hensel gives a perturbed solution. This threshold is independent of the chosen original point.

Conversely, normalize the coordinates of any perturbed projective solution to minimum value zero. If $T$ is a nonunit and some $V_j$ is a unit, the right-hand side $tV_j^2$ of the guard has value exactly one, unchanged by the coefficient errors. If $Z_j$ is a unit the left side $Z_j^2-TZ_j$ has value zero; otherwise both its terms have value at least two. If $T$ and all $V_j$ are nonunits, the guard forces all $Z_j$ to be nonunits as well. Thus $T$ is a unit. In the chart $T=1$ the slack rows give the required congruences. This uses the existing [homogeneous integrality guards](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md). The unrestricted slack rows make the Hensel threshold uniform in the old witness.

The full coefficient space of the $m+(m+n)$ quadrics in $\mathbb P^{2(m+n)}$ has a nonempty open of smooth complete intersections of dimension $n\ge1$. General quadrics give such intersections by Bertini since the degree-two Veronese is very ample, also in characteristic two. Smooth projective complete intersections of positive dimension are geometrically integral here, by geometric connectedness. Compute a nonzero polynomial $D$ in the coefficient variables whose principal nonvanishing locus is contained in this good open. For example eliminate the projective incidence of a common zero with deficient homogeneous Jacobian rank; its projection is closed by properness and omits the good tuples. The number of hypersurfaces is smaller than the ambient dimension, so the common zero set is nonempty over an algebraic closure. The resulting universal family on $D\ne0$ is projective and smooth by the relative Jacobian criterion. At each $(x,A)$, the integral perturbations are Zariski dense in the full coefficient space, since $\mathcal O$ is infinite and the perturbation scale is nonzero. The same three equivalences therefore hold with perturbations restricted to $D\ne0$.

## A Fano version

One may impose positivity of the anticanonical class on every fiber. Fix the anisotropic binary quadratic norm $N_2$ of $\mathbb F_{p^2}/\mathbb F_p$ in a basis, also in characteristic two. Partition the $n+m$ entries of $V$ into $g=\lceil(n+m)/2\rceil$ pairs, padding the last pair with zero if necessary. Use one guard per pair,
\[
                      Z_j^2-TZ_j=t N_2(V_{2j-1},V_{2j}).
\]
If a pair has an integral unit coordinate, its norm is a unit by anisotropy of the residue form. The normalization argument therefore still forces $T$ to be a unit. At $T=1$ Hensel again gives a root reducing to zero on every integral input pair. The determinant bound for the square subsystem of slacks and guards remains $m v(A)$. Generic perturbation produces $m+g$ quadrics in $\mathbb P^{n+m+g}$ with smooth geometrically integral fibers of dimension $n$. By adjunction the anticanonical line bundle on each geometric fiber is $\mathcal O(n-m-g+1)$. Add sufficiently many dummy witness variables before taking the pairs to make this a positive exponent of any prescribed size, without changing $m$ or the original predicate. Thus one can require every fiber to be Fano even in arbitrarily large relative dimension.

## Arbitrary two-block matrices

Apply the field-to-truncation result to reduce to truth of a two-block sentence in every $\mathcal O/t^N$. Let $a$ range over $t\mathcal O\setminus\{0\}$ and take $A=ta$, so $\mathcal O/a\mathcal O$ ranges over all positive depths. Lift the universal variables $x$ and existential variables to integral coordinates. For a polynomial difference $f$, equality in the quotient is $t f\in A\mathcal O$. Inequality is equivalent to

\[
               \exists u\in\mathcal O\quad a-t f u\in A\mathcal O .
\]

Indeed the latter forces $v(tf)\le v(a)$ and thus $v(f)<v(a)$; the converse uses $u=a/(tf)$. Use independent integral witnesses for these inequalities. Put the matrix in disjunctive normal form. To encode finitely many disjuncts by a single congruence list, use integral selectors $e_j$ satisfying $e_j^2=e_j$, $e_i e_j=0$ for $i\ne j$, and $\sum e_j=1$ modulo $A$. In the local quotient $\mathcal O/A\mathcal O$ exactly one selector is $1$. Multiply each literal's congruence row by its selector. Active rows give exactly the selected disjunct. The identically false or true matrices may instead be handled directly. This yields the format of the preceding section, with $a$ and $x$ as integral parameters.

To obtain a principal open base in affine space, use the regular function
\[
                 q(s)=s/(s^2-t),\qquad s\in\mathbb A^1\setminus V(s^2-t).
\]
Its image on $K$-points is exactly $\mathcal O$. The denominator is nonzero since $v(t)=1$. For $s\ne0$ the unequal values $2v(s)$ and $1$ give $v(q(s))\ge0$. Conversely for integral $w\ne0$ take a solution $z$ of $z^2-z=tw^2$ by Hensel at $0$. Then $s=z/w$ satisfies $s^2-t=z/w^2$ and $q(s)=w$; $w=0$ is attained at $s=0$. This works in every characteristic. Use independent copies of this parameter for $a/t$, each $x_i$ and each perturbation coordinate $\delta$. Exclude the vanishing of the denominators, of $a$ and of $D$ of the perturbed coefficients. After clearing denominators these exclusions specify one principal open in affine space. For every old $(a,x)$ an admissible $(a,x,\delta)$ is reached from its $K$-points, by the density argument and surjectivity of $q$ onto $\mathcal O$. Pull the universal smooth complete intersection of quadrics back to this base.

A good fiber over any such lift has a $K$-point precisely when the required disjunction is soluble for that $(a,x)$. Surjectivity on $K$-points of this single family is exactly the original common-truncation sentence. Conversely coverage of a projective family on an explicitly presented affine base is expressed by universally quantifying the base coordinates and existentially asking for nonzero homogeneous solution coordinates. This proves the stated many-one equivalence.

## What uniform absence certificates would buy

Take an arbitrary existential ring formula $\Phi(c)$ with free parameters. Under the stated projective resolution hypothesis, use the finite guarded replacement of [the parameterwise properification theorem](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md). Its guards use finitely many $p$-coordinate functions, whose unique graphs are polynomial. On each guard the predicate is a finite disjunction of projective point predicates with coefficients given by specified rational functions in the unfolded parameters. Each guard and its needed negations can be imposed existentially by guessing the unique coordinate tuples and checking its quantifier-free conditions.

For one projective alternative, homogeneous coordinates may be normalized to a unit coordinate and all others integral. Use its finite standard affine charts, setting each candidate unit coordinate to $1$ in turn. Solubility is equivalent to exact solvability of one resulting polynomial system over $\mathcal O$. Clear all coefficient valuations by a common nonzero multiplier; one can existentially guess this multiplier and the resulting integral coefficient tuple. Multiplication leaves the exact zero set unchanged. For a fixed chart, the locus of integral solutions to congruences at a given depth is compact and closed in $\mathcal O^n$. These loci decrease with depth. Thus the exact chart is empty precisely when **some principal precision** already has empty solution set.

Treat all scaled coefficient entries as independent integral input parameters when building the smooth family above, so its base construction is independent of the original guard. Use $A\in t\mathcal O\setminus\{0\}$ and a good integral perturbation. That projective fiber is empty exactly when the chosen precision has no solution. If there is a uniform effective existential test for emptiness of fibers of smooth families as in 2, we can now guess all multipliers, coefficient coordinates, precision, perturbations and their lifts to the smooth affine base and apply this test. Existence of these data with an empty smooth fiber is equivalent to emptiness of the original proper chart. Ask for such certificates for every chart of every alternative on the chosen guard. This gives an effective existential formula for $\neg\Phi(c)$ over $K$. Integral and negative-valuation conditions have existential ring expressions with $t$.

Complements of arbitrary existential predicates suffice to eliminate quantifier alternation by induction on formulas, using conjunction, disjunction and projection for positive operations. Decision of the resulting existential sentences follows from the standing existential decision input. The converse for **uniform existential complementation** is immediate because projective point predicates on these families are existential. Thus this formulation of the full proof obligation can be restricted to smooth projective families of geometrically integral complete intersections of quadrics over principal opens in affine space. Resolving an individual fiber does not provide the required information about which parameters lack a point.
