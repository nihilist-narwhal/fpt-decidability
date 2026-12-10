# Reconstructing a grid from its boundary at finite precision

Consider unit or integral inputs and common coarse report guards of depth $\gamma>\sigma=w(s)>0$. Write $\delta=\gamma-\sigma$ and $\kappa=\gamma/Q$. Use the shared Cartier basis of the [circulation calculation](GRID_REPORT_CONGRUENCES.md): $Q$ is a power of the characteristic, $1,t,\ldots,t^{Q-1}$ is a basis over $Q$th powers in both $K$ and $E$, all basis elements are coarse units and their residues are independent over $(Ew)^Q$. We use characteristic two for the unsigned grid differences. Let $C(b)$ be the root of the constant component, so $b=\sum_{i<Q}t^i b_i^Q$ with $C(b)=b_0$. Independence in the residue implies
$$
  w(b-z^Q)\ge\eta\quad\Longrightarrow\quad
                w(C(b)-z)\ge\eta/Q .
$$
Indeed the minimum value of the components gives the value of their sum. This projection maps $K$ to $K$.

## The remaining system on a fixed boundary is additive

There is an exact reduction throughout $\sigma<\gamma\le Q\sigma/(Q-1)$, including cuts where the finite iteration below does not reach the required depth. Allow $F_e=L_e^Q+sP_e$ with arbitrary integral polynomial perturbations. For each nonwrapping square take $d_e=C(c_e)\in K$. The original report shows $w(L_e(X)-d_e)\ge\sigma/Q$, since $sP_e(X)$ is integral times $s$. Integrate these lower values with the **actual boundary** to form a board $A$ over $K(B)$. Then $w(X-A)\ge\sigma/Q$ entrywise. If the original inputs are units, so are all points in this box. This first step could also use the finite-extension valuation-basis projection in the [low-precision proof](GRID_PRECISION_AND_FORESTS.md#direct-transfer-at-the-lower-precisions) in place of $C$.

On this box put $Z=Y-A$, with zero boundary. The report inequalities are **equivalent**, entry by entry, to
$$
 w\!\left(L_e(Z)^Q+s\sum_j (\partial_jP_e)(A)Z_j
                 -[c_e-L_e(A)^Q-sP_e(A)]\right)\ge\gamma .
$$
All the omitted Taylor terms have total degree at least two in $Z$, integral coefficients, and value after scaling at least $\sigma+2\sigma/Q\ge Q\sigma/(Q-1)$. This includes equality for $Q=2$. The leading Frobenius term splits exactly. Thus every unit witness can be studied on a box where the interior equations in the $(n-1)^2$ unknowns are additive with fixed coefficients over the boundary field. The original witness is in that box. This equivalence covers the current reports; unrelated nonlinear equalities on the inputs do not disappear. Additive congruences over a retained field can still force immediate algebraic extensions of large degree, as the [fixed-boundary example](GRID_BOUNDARY_ROOT_TOWER.md) demonstrates.

## A finite iteration across the intermediate range

The proof works for reports $F_e=L_e(X)^Q+sP_e(X)$ with **any** polynomials $P_e$ with integral coefficients. On integral arrays these polynomials preserve a common lower bound on the valuations of all coordinate differences. Keep the first row and column, collectively $B$. In the following inequalities rational multiples of values are taken in the divisible hull. Put
$$
               b_m=\frac{\sigma}{Q-1}(1-Q^{-m}),\qquad b_0=0 .
$$
Suppose $\sigma<\gamma<Q\sigma/(Q-1)$ and $\delta\le b_m$ for some ordinary finite $m$.

* If just the boundary entries admit approximations in $K$ to depth $\delta$, all the report inequalities have a simultaneous solution in $K$. The unit conditions of the original point are preserved.
* With arbitrary boundary entries, keeping the actual $B$ gives a realization in the field generated over $K$ by their depth-$(m+1)$ Cartier components. If $B$ varies over a subfield of $E$ containing $K$ and closed under these component extractions, the reconstruction stays in that subfield. There is no general claim that the extracted components are rational or algebraic over $K(B)$.

Choose a boundary $B'$ equal to $B$ or accurate there to $\delta$. Start with any integral array $A_0$ on this boundary, for example the array with zero interior. Given $A_j$, compute for every **nonwrapping** square
$$
                d_e=C(c_e-sP_e(A_j)).
$$
Integrate these $d_e$ with boundary $B'$ to form $A_{j+1}$: recursively solve the four-corner identity for the as yet unknown fourth corner. A finite rectangle sum of errors cannot lose valuation. If $A_j$ approximates the actual $X$ to $\ell\ge0$, then the computed $d_e$ approximate $L_e(X)$ to $\min(\gamma,\sigma+\ell)/Q$ by the displayed projection inequality. Thus the next input accuracy is at least the minimum of that bound and $\delta$ (from the boundary). Since $\delta<\kappa$, induction gives accuracy at least $\min(\delta,b_j)$ at step $j$, using $Qb_{j+1}=\sigma+b_j$.

After step $m$ the product or polynomial errors multiplied by $s$ are already of value at least $\gamma$. Perform one final pass. This gives the nonwrapping rectangle sums to $\kappa$. All wrapping rectangle sums are integral linear combinations of these and so approximate the true ones to $\kappa$ as well. The final inputs remain accurate to $\delta$, since $\delta<\kappa$, and are units if the original ones are. Both terms in every report now match to $\gamma$. No compatibility assumption on the *targets* beyond the existence of the stated original witness was used.

For the field bound, $K(B)$ is contained in $K(B^{[1]})^Q(t)$, where $B^{[1]}$ lists all $Q$ Cartier components (the roots) for each entry. Thus taking any one component of a rational function in $K(B)$ lies in $K(B^{[1]})$, by basis uniqueness. Iterating proves the stated bound, with the earlier boundary recoverable from the later components. The numerical estimate $(2n-1)Q^{m+1}$ can exceed $n^2$; it is linear in side length only for fixed $Q$ and fixed number of precision steps. For a lower boundary the full computation uses just lower-field arithmetic and the stated projections.

All strictly intermediate precisions in a rank-one coarse group meet the finite-$m$ condition. In a general ordered group the gap from the limiting value can be smaller than every $\sigma/Q^m$. A finite iteration at such a cut does not follow from a strict inequality alone. The iteration does not require product ranks, generic fibers, or a bound on the degree of the integral perturbation polynomial.

## Two anchors suffice on the full circulation-rank branch

For the original even cyclic unit-product grid use the assumptions on the scale $s$ from the [Cartier circulation theorem](GRID_REPORT_CONGRUENCES.md). Assume only that on each cycle the $n$ reciprocal product residues are independent over $(Ew)^Q$. For any common $\gamma>\sigma$ that theorem constructs $p_e,d_e\in K$ approximating the products and the four-corner sums to $\delta,\kappa$ respectively. Then **two actual input values** $X_{00},X_{01}$ generate a field over $K$ in which all report guards and unit conditions can be realized. This eliminates the previous additional requirement of a full rank matrix on the parity columns for a two-parameter reduction.

Propagate from these two seeds as in the [rational reconstruction](GRID_RATIONAL_REPLACEMENTS.md#at-common-precision-two-seeds-reconstruct-from-the-rectangle-sums), now using $d_e$ in place of the true rectangle sums. Every anchor and every input can first be approximated to $\lambda=\min(\delta,\kappa)$. If $\delta\le\kappa$, keep the resulting first row and column and integrate $d_e$ on the nonwrapping squares. Inputs retain $\delta$, and all rectangle sums have precision $\kappa$ by their linear relations on the original grid. If $\kappa<\delta$, keep the reconstructed anchor of each cycle at precision $\kappa$ and rebuild the cycle by the $p_e$ along a spanning path. On an even cycle the closing product is a Laurent monomial in the path products alone: the anchor cancels. It too retains precision $\delta$ since all factors are units. The inputs and rectangle sums retain $\kappa$. In both cases the constructed grid is rational over the original two seeds and all reports are accurate to $\gamma$. If retaining the seeds literally, rebuild the first two cycles from those original seeds.

In the project's setup the separate [two-variable congruence theorem](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md#what-this-closes-in-the-immediate-case) would carry these finite report tests down to $K$ under its lower curve hypothesis. Indeed substitute the rational expressions into the finite tests, protect denominators and match nonzero fine leading terms by lower constants. A zero error in a finite lower-bound test only needs to be kept above its required bound. The two seeds are coarse units; rescale them by lower constants to be fine integral if needed, and clear denominators for the lower congruence input. The rational two-parameter result itself uses no curve hypothesis.

There is a quantitative variant when independence fails. Let $r_d$ be the dimension of the span of the reciprocal product residues over $(Ew)^Q$ on each even cycle. Retain the $n-r_d$ nonpivot unknowns in the Cartier circulation system on cycle $d$. The final bound is
$$
                   2+\sum_d(n-r_d)
$$
scalars up to finite algebraic extension inside $E$, for the same finite common report demands. Here is the field bookkeeping. In the notation of the circulation proof, choose an invertible residual $r_d$ by $r_d$ Jacobian minor in the component equations for the constant components $y_e\in E^Q$ of $(s/h)P_e$. Keep the actual $y_e$ outside its pivot columns and select just its pivot rows. The original errors have value at least $\delta$. Unit-Jacobian Hensel in $E^Q$ supplies corrected pivot components to that precision, solving the selected rows exactly. These components are finite separable over $K^Q$ with the nonpivot components adjoined by the zero-dimensional Jacobian criterion. The other rows need only hold to the old accuracy. Thus the $p_e=(h/s)(b_e+y_e^*)$ are available in a finite extension of the field of the nonpivots over $K$. The corresponding rectangle approximants $d_e$ lie in a finite extension too: $d_e^Q$ is the constant component of $c_e-s p_e$, which equals the constant component of $c_e$ minus $h y_e^*$ since $h\in K^Q$ and the constant component of $b_e$ is zero. The roots belong to $E$. The two-seed construction now applies over this data field. When every $r_d=n$, the fine-immediate extension $E^Q/K^Q$ contains no nontrivial finite algebraic extension of the henselian defectless $K^Q$, giving the rational two-parameter result above. The defectlessness assertion is only used over the original lower field.
