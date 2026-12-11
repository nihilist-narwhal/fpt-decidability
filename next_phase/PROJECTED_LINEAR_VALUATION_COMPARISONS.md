# Eliminating linear witnesses from comparisons of two moving valuations

Let $K=\mathbb F_p((t))$. Write $s$ for the output field variable, $h$ for the parameters, and $\mathbf w$ for any finite list of quantified field variables. Suppose that every field expression tested for zero or inspected by valuation is of the form

$$L(s,h,\mathbf w)=b(s,h)+\sum_i a_i(s,h)w_i,$$

where the coefficients and constants are rational functions. Guard their domains; piecewise rational coefficients require finitely many branches. Field expressions are affine in the **joint** witness tuple. There is no bound on the degree in $s$ or $h$ apart from the fixed syntax. Allow arbitrary Boolean operations, field quantifier alternation on these witnesses, and Presburger tests and quantifiers on the measured values. In particular $v(L_1)\le v(L_2)$ may depend on every witness on both sides. Interpret infinite values separately.

**Theorem.** The resulting unary family is described using only group tests on the values of a finite, effectively constructible list of rational functions in $(s,h)$ and their zero and domain tests. Consequently it has a computable uniform bound on good-interval length in the [finite valuation representative criterion](FINITE_VALUATION_REPRESENTATIVES_AND_ARITHMETIC.md). The bound is independent of the values and heights of $h$.

## All possible distance lists from one moving point

Eliminate a field quantifier on $w$. For an existential, list the finitely many affine expressions in which $w$ occurs. Split on vanishing or undefined coefficients. A surviving expression $a w+b$ has center $c=-b/a$ and value $v(a)+v(w-c)$, with $c$ affine in the remaining field witnesses. Take the finite list $c_1,\dots,c_l$. With an empty list the nonempty field supplies an arbitrary witness.

The exact possibilities for the distance list $(v(w-c_i))_i$ are as follows.

1. Take $w=c_h$ for one center. Its entire list is then given by pairwise center differences.
2. Choose a center $c_h$ and a finite integer $\gamma$. Prescribe every distance by
   $$v(w-c_i)=\min\{\gamma,v(c_i-c_h)\}.$$
   This list is attainable if and only if the centers in the closed ball $v(c_i-c_h)\ge\gamma$ occupy fewer than $p$ residue subballs at the next level. This condition can be tested without representatives: there must not be $p$ indices in the ball whose pairwise center differences all have value $\gamma$.

Indeed, for a point distinct from all centers choose a closest center and put $\gamma=v(w-c_h)$. At a tie the distance to another center cannot be greater than $\gamma$ by maximality, so the minimum formula follows. In the converse direction, each radius-$\gamma$ closed ball over this field has exactly $p$ subballs given by requiring differences of value $>\gamma$. A point in any unoccupied subball has exactly the prescribed distances. No choice of a field representative for the variable value $\gamma$ occurs in the eliminating formula.

Substitute these finite cases in the original tests, treating infinity and the minimum by finite alternatives. For case 2 quantify a group element $\gamma$. All new field tests use only the original expressions independent of $w$ and differences of affine centers. Their coefficients are rational in $(s,h)$ and independent of the remaining field witnesses. Apply the construction successively from the innermost quantifier, expressing a universal field quantifier by negated existence. Group variables introduced in a previous step enter the group tests only, so they do not interfere with the field elimination even when group quantifiers intervene. The occupied-subball test uses finitely many index subsets depending on the fixed prime $p$. Presburger elimination may also remove the resulting group quantifiers, but shell constancy does not require it.

For fixed parameters ignore identically zero specialized polynomials and keep the zeros of all nonzero numerators and denominators of the final list, including case and domain tests. At any integer $n$ unequal to every nonzero root value, every such rational function has constant value throughout $v(s)=n$ by factorization in a valued algebraic closure. Therefore the formula is constant there. An entire positive shell contains $s,s(1+t)$ at distance $n+1\le2n$. The sum of degrees in $s$ of this finite numerator and denominator list bounds the length of a good interval uniformly. All syntactic branches can be enumerated before specializing $h$.

## Frobenius rows and denominators

The result also applies if each row has the form

$$b(s^Q)+\sum_i a_i(s^Q)w_i^Q,\qquad Q=p^e,$$

with rational functions over $K$ whose coefficients may be specialized parameters. Each row may have its own height $e$, including zero. Express each $a_i(s^Q)$ and $b(s^Q)$ as $\sum_{r<Q}t^r B_r(s)^Q$ with rational $B_r$. For a numerator polynomial take $Q$-Cartier coordinates of the lower coefficients. For a denominator $D(s^Q)$, multiply the numerator by $D(s^Q)^{Q-1}$ and divide each output coordinate by $D(s^Q)$. The full row is then $\sum_{r<Q}t^r L_r(s,\mathbf w)^Q$ with affine-linear $L_r$ in the original witnesses. Nonzero slot values $r+Qv(L_r)$ are all distinct, giving a finite group minimum for the row and reducing its vanishing to simultaneous linear vanishing. The degrees of the resulting rational functions in $s$ are uniform. The finitely many Cartier coordinates of specialized lower coefficients can be treated as extra parameters, or computed in the finite $Q$-basis by its multiplication table from the coordinates of the original parameters. Thus the bound survives both the Frobenius expansion and the quantified projection.

One may also measure rational expressions in the observed rows by their numerator/denominator values, provided the numerator and denominator have the allowed form. Products occurring solely through valuation may be replaced by sums of values on their nonzero domains. This class allows comparisons with nonnested moving thresholds and moving field coefficients. Mixed Frobenius heights within a single row, arbitrary nonlinear witness products within a sum, and coefficients outside the indicated $K(s^Q)$ in a positive-height row need separate arguments. [Moving filtration methods](PROJECTED_MOVING_FILTRATION_BOUND.md) cover several mixed-height additive cases with level-controlled precisions.
