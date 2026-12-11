# Joint correction of a perturbed Frobenius packing map

Let $O=\mathbb F_p[[t]]$, $q=p^e\ge2$, and let $r\ge1$. In each of $r$ disjoint blocks of $q$ variables use the same bijection $P(Y)=\sum_{i<q}t^iY_i^q$ from $O^q$ to $O$. Write $P^{(r)}$ for the vector of these maps. For a freely varying $0\ne s\in tO$, put $k=v(s)$ and
$$
 F(Y)=P^{(r)}(Y)+s^{q-1}H(Y),\qquad Y\in O^{rq}.
$$
Here $H$ is any $r$-tuple of integral polynomials in **all** the variables, with integral coefficient parameters. The result holds in every dimension of this format and every polynomial degree. The complete packing block in each output and the scale on the perturbation are hypotheses.

**Uniform omission at the balancing precision.** For every fixed integer $L\ge0$ there is an existential formula with free $s,b$ and coefficients of $H$ for the absence of an integral solution of $F(Y)=b\bmod s^qt^L$. Different row precisions are allowed in the joint range specified below. In fact every $b\in O^r$ is represented modulo $s^q/t$. The precision of this unconditional coverage cannot in general be raised by one digit.

## Producing an approximate center

Give vectors the minimum valuation. If $R=b-F(Y)$ has value $m\ge0$, unpack it exactly, writing $P^{(r)}(D)=R$. Every entry of $D$ has value at least $\lfloor m/q\rfloor$, by the distinct valuation classes within each block. Update $Y$ to $Y+D$. Additivity of packing and integrality of the polynomial coefficients give a new error of value at least
$$
                      (q-1)k+\lfloor m/q\rfloor .
$$
Start at zero and stop once $m\ge qk-1$, including infinite value. Before stopping the positive integer deficit $qk-m$ falls to at most $\lceil(qk-m)/q\rceil$. This is strictly smaller for every deficit greater than one. The update corrects every output together, regardless of coupling in $H$. The number of iterations may grow with $v(s)$.

For sharpness in the scalar-output case take $H(Y)=-Y_{q-1}$ and $s=t^k$. The coefficient in position $qk-1$ of $P(Y)$ is exactly the coefficient in position $k-1$ of $Y_{q-1}$. The perturbation cancels it. Thus this family always misses some targets modulo $s^q$, even though every target passes one digit earlier.

## Turning the iteration into an existential certificate

A fixed formula can name **any** integral $Y_*$ such that $F(Y_*)=b\bmod s^q/t$. The preceding argument guarantees there is one. Suppose two such centers differ by a vector of value $d\le k-2$. In a block containing a coordinate of value $d$, the packing difference has value at most $qd+q-1$. In the same block the perturbation difference has value at least $(q-1)k+d$, strictly larger. The resulting difference cannot have value $qk-1$ or greater. Thus every center lies in $Y_*+(s/t)O^{rq}$, independently of its construction.

Take a finite list of representatives $U$ for $O^{rq}/t^{L+1}O^{rq}$. Test $Y_*+(s/t)U$. These points cover the center ball modulo $st^L$. A change by $st^L O^{rq}$ changes $F$ by a member of $s^qt^L O^r$, since both the pure powers and the perturbation have that precision. All solutions modulo $s^qt^L$ are centers, so requiring failure at every representative gives the desired existential omission certificate. The size of the list is independent of $s$ and the coefficients. Integral coefficients are essential to the difference estimates.

## A growing range of additional precision

In fact omission is existentially certifiable when every row has its own nonzero precision $a_i$ and
$$
 qk-1\le v(a_i)\le(q+1)k+L
$$
for an arbitrary fixed integer $L\ge0$. This gives an additional number of digits growing with $k$. To see this choose a fixed $M$ with $2M\ge L+2$. Partition the center ball into residue boxes of radius $h=(s/t)t^M$, with representatives $y=Y_*+(s/t)U$ for the finitely many $U\bmod t^M$. At $y+hZ$ we have
$$
 F(y+hZ)=F(y)+h^qP^{(r)}(Z)+s^{q-1}h\,DH(y)Z
             \pmod {s^{q-1}h^2 O^r}.
$$
The discarded ideal has valuation $(q+1)k-2+2M$. On each box the displayed map in $Z$ is an affine translate of a simultaneous additive polynomial map on the integral box. The [Cartier dual certificate](../notes/fpt_fusion_cartier_adjoint_duality_wave66.md) applies with all matrix entries and the row tolerances free. Conjoin the absence tests on this finite list and existentially name one approximate center. All witnesses to the original precisions are centers by the common lower bound. If all rows are shallower than $qk-1$, unconditional coverage already applies. Mixed depths straddling the lower bound need a separate argument.

The expansion also yields an exact reduction at deeper precision, without discarding any terms. Put $h=s/t$ and write $Y=Y_*+hZ$. Dividing by $h^q$ reduces the new right-hand side to $(b-F(Y_*))/h^q\in O^r$. The new map is $P^{(r)}(Z)+t^{q-1}H'(Z)$ where
$$
 H'(Z)=[H(Y_*+hZ)-H(Y_*)]/h.
$$
Its coefficients are integral, and its terms of total degree $j$ are divisible by $h^{j-1}$. When $k>1$ this substitution lowers the required precision by $q(k-1)$ and changes the scale to $t$. Repetition at the new scale gives no further numerical decrease.

## Exact solutions with bounded Jacobian loss

Fix $C\ge0$. Having an exact solution at which $DH$ has some full row minor of value at most $C$ is equivalent to having such an approximate solution modulo $s^qt^{2C+1}$. Indeed expand about the approximate solution $y$ with $Y=y+sZ$ and divide the error by $s^q$. All coefficients are integral and the Jacobian at zero is $DH(y)$ because the derivative of packing is zero. Freeze the unselected coordinates and apply multivariate Hensel to the square subsystem with residual value at least $2C+1$. The correction has value greater than the minor's value, preserving its valuation. Thus this test can also be complemented existentially: use the finite residue list from the balancing-precision argument with $L=2C+1$ and check the bounded minor as well. Within each resulting residue class the minor bound is constant by integrality. This decides exact omission whenever every attainable exact target under consideration has such a witness. For a congruence at depth above $qk+2C$, the same argument applies if every successful congruence has a bounded-minor witness, using the common lower bound on all rows.

These arguments certify absence without exhibiting a uniform algebraic way to select the approximate center. The center exists because the joint error strictly decreases before the balancing precision. The [compact selection counterexample](COMPACT_TOTAL_MAPS_AND_ALGEBRAIC_WINNERS.md) uses this same packing geometry. The open step is to handle arbitrary depth after the reduction to scale $t$ when all available full minors have unbounded valuation, or to reduce arbitrary systems to a format admitting a comparable joint correction.

## Why extremality proves Neon's closed sentence even at nonstandard scales

The center argument has a stronger interpretation. Work in any henselian characteristic-$p$ valued field with residue field $\mathbb F_p$, $\mathbb Z$-group value group with $v(t)=1$, $p$-basis $t$, and extremality for polynomials on the integral box. Here extremality means that the set of valuations attained by a polynomial has a maximum, including infinity. This is a stated hypothesis. We do not assume the value group is Archimedean. Packing is still bijective on integral tuples by the basis and the distinct value classes modulo $q$.

Choose $Y$ maximizing $m=\min_j v(b_j-F_j(Y))$. Such a maximizer follows by applying extremality to $\sum_{j=0}^{r-1}t^j (b_j-F_j(Y))^Q$ with $Q=p^a\ge r$. Increasing the minimum would strictly increase the packed valuation. If $m<qk-1$, the correction above strictly increases $m$, also when $k$ and $m$ are nonstandard. Hence the desired center exists. This proof uses no iteration through a nonstandard number of steps.

For a sharper exact coverage result, take
$$
 H(Y)=H_0(Y_{1,0},\ldots,Y_{r,0})+tG(Y)
$$
with arbitrary integral polynomial tuples $H_0,G$. Assume the square Jacobian of $H_0$ is invertible over the residue field at every residue tuple. The tagged maps $F(Y)+s^q\ell$ for $\ell\in\mathbb F_p^r$ together cover the entire integral target. Indeed, when unpacking an error of value $m$, the zero slot in every block has value at least $\lceil m/q\rceil$. Every other correction coordinate has value at least $\lfloor m/q\rfloor$. The displayed shape of $H$ makes the correction error have value at least $(q-1)k+\lceil m/q\rceil$, strictly greater than $m$ whenever $m<qk$. Extremality thus gives a center $y$ at precision $s^q$. Choose $\ell$ equal to the residue of $(b-F(y))/s^q$ componentwise. With $Y=y+sZ$, the remaining equation after division by $s^q$ has integral coefficients, error zero in the residue field at $Z=0$, and an invertible minor in the zero-slot coordinates. Multivariate Hensel solves it exactly. The case $s=0$ is covered directly by packing.

Take $r=1$, $H_0(u)=-u$, $G=0$ and $s=ta$. This proves the compact coverage sentence of [Neon's branch](https://github.com/nihilist-narwhal/fpt-decidability/blob/a6d7c07/next_phase/COMPACT_COVERAGE_SELF_SIMILAR_AND_DEFECT_OBSTRUCTIONS.md) in every such extremal model, without a constant-coefficient functional, a countable iteration or a completeness assumption. Its defect countermodel therefore cannot be extremal. The method also covers arbitrary coupled nonlinear perturbations of the displayed shape. For instance one may choose $H_0(U)=-U+B(U_1^p,\ldots,U_r^p)$ with any integral polynomial tuple $B$ and take arbitrary $G$. This concerns the entire model class and the indicated polynomial families. Completeness of the axioms for all compact coverage sentences remains open.
