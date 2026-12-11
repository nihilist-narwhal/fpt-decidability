# Two homogeneous outputs of degree prime to the characteristic

Fix $p$, the Laurent field $K=\mathbb F_p((t))$ and its ring of integers $O$. An input polynomial is presented over $\mathbb F_p[t]$. There are effective reductions from deciding $g(O^n)=O$ for an arbitrary polynomial $g$ to each of these problems:

1. Do **two homogeneous forms of the same degree prime to $p$** take every value in $O^2$ together?
2. Does **one homogeneous form of degree divisible by $p$ exactly once** take every value in $O$?

The converse reductions to the common two-block theory of the finite truncations use compactness for integral polynomial maps. Thus each problem carries the full field two-block decision difficulty under the project's resolution assumption. The individual degrees and the number of input variables grow. For comparison, the coverage problem for one homogeneous form of degree prime to $p$ is decidable, without resolution, by [homogeneous scaling and Hensel lifting](SURJECTIVITY_OF_QUADRATIC_POLYNOMIALS.md). Passing to two outputs retains the dependence on the same input.

## A scalar test with stable missing values tending to zero

For the input $g$, take the integral polynomial
$$
 E(v,u,w,h)=(v g(w)-u)(v-t u h).
$$
If $g$ covers $O$, every pair $v,u\in O$ admits a zero. For $v\ne0$ and $u/v\in O$ solve the first factor. For $u\ne0$ with $v\in tuO$ solve the second. This covers $v=0$ too, and $(v,u)=(0,0)$ is immediate. Conversely at $v=1$ the second factor cannot vanish, so the tests for all $u$ require $g$ to cover $O$.

Use the integral norm polynomial $P_\ell(e,s)$ of the [scalar reduction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md), for $\ell>1$ coprime to $p(p-1)$. It has $P_\ell(0,O^\ell)=O$ and satisfies
$$
                      v(P_\ell(e,s))\le \ell v(e)\quad(e\ne0)
$$
since the norm term has value at most $\ell v(e)$ and no other nonzero term has its valuation class. Choose a power $q$ of $p$ at least three, independently of $g$. Form one polynomial $S$ by applying the digit packing $\sum_{j<q}t^j x_j^q$ to the list $(v,u,P_\ell(E,s))$ with independent variables in any remaining slots. If $g$ covers $O$, so does $S$.

If $a\in O\setminus g(O^n)$, put $\alpha_k=t^{qk}(1+t a^q)$. Fix an integer $C>2\ell$. For all sufficiently large $k$, the entire ball $\alpha_k+t^{Cqk}O$ is missed by $S$. To see this suppose there are inputs giving the specified accuracy for unbounded $k$. The valuations in different slots are distinct modulo $q$, so each of $v-t^k$, $u-t^k a$, and $P_\ell(E,s)$ has valuation at least $Ck$ (in this paragraph $v$ in $v-t^k$ denotes the first input coordinate). The norm inequality forces $E/t^{2k}$ to tend to zero. But the first coordinate divided by $t^k$ tends to $1$ and the second to $a$. Pass to a convergent subsequence of the integral $w,h$. The resulting limit of $E/t^{2k}$ is
$$
                         (g(w_*)-a)(1-t a h_*),
$$
which is nonzero. This establishes the asserted finite precision of the missing targets.

## A projective direction with primitive coordinate representatives

From $S$ form the projective pair $[S:1-S^L d]$ with a new $d\in O$ and $L+1>C$. Its entries are integral and at least one is a unit at each input. Use the first entry divided by the second as affine coordinate. When $S$ covers $O$, taking $d=0$ gives every integral target, and taking $S=1$, $d=1-1/y$ gives each nonintegral target and infinity (with $1/\infty=0$). On a negative input this pair misses $\alpha_k$ for all sufficiently large $k$. Indeed a unit $S$ gives a target of nonpositive valuation or infinity. Otherwise the denominator is a unit and a preimage of $\alpha_k$ would give $v(S)=qk$ and $v(S-\alpha_k)\ge (L+1)qk$.

For the conversion to homogeneous polynomials it matters that these representatives remain primitive. Use a monic irreducible $B(X)\in\mathbb F_p[X]$ of degree $e\ge2p$, and let $A(X)$ be the remainder of $XB(X)$ on division by $(X^p-X)^2$. Homogenize $A,B$ to the same degree $e$. At every primitive integral pair $(X,Z)$ the denominator $B(X,Z)$ is a unit: in the finite residue chart its reduction has no root, and at infinity the leading coefficient is one. The ratio is therefore integral. It takes every integral value on primitive pairs. At each finite residue $c\in\mathbb F_p$, the rational function agrees with $X$ through first order at $c$, so Hensel solves $A(X,1)/B(X,1)=y$ in that residue ball for every $y\equiv c\bmod t$.

Substitute independent copies of $A/B$ for **all** integral inputs of $[S:1-S^L d]$. Clear the denominators of both expressions together using each input's maximum degree across the two entries. This gives two polynomials $J_0,J_1$ multihomogeneous of the same degree in each pair, hence of the same total degree $D$. Omit unused pairs. At primitive pairs the denominator product is a unit, so every output pair is primitive and its projective directions are exactly the ones proved above. At arbitrary integral pairs, a zero input pair makes both outputs zero. Otherwise normalizing each pair multiplies both outputs by the same nonzero scalar, preserving direction. In particular no new nonzero direction can arise this way.

## Prescribing the common magnitude and the outer degree

For **any** integer $m\ge1$ there is an integral homogeneous form $U_m$ of degree $m$ mapping its integral cube onto $O$. Use
$$
              U_m=\sum_{j=0}^{m-1}t^j N_m(Z_j)
$$
in separate blocks of $m$ variables, where $N_m$ is the unramified constant extension norm. That norm represents every unit. On residue units it is the surjective finite-field norm, and its differential at a point of nonzero norm is the norm times the trace of the input variation divided by that point. The trace of a finite separable extension is a nonzero linear functional even when $p\mid m$. Thus an appropriate partial derivative is a unit and Hensel gives every lift of the residue target. For any nonzero integral value choose the block with the corresponding valuation modulo $m$, and scale a unit representative there by a suitable power of $t$. Zero is attained at zero.

Choose $m$ to make $p\nmid D+m$ and multiply both $J_i$ by a single $U_m$ in independent variables. Write $M=D+m$. On an affirmative input every nonzero target pair is a scalar in $O$ times one of the primitive output pairs: the matching direction is available, and primitivity gives integrality of the scalar. The common factor attains that scalar. Zero is attained too. On a negative input the missing direction is still missing. This gives the first reduction.

Append $p-2$ independent copies of $U_M$ as further outputs (none at $p=2$). All $p$ outputs $H_i$ are homogeneous of degree $M$. The scalar polynomial
$$
                            \sum_{i=0}^{p-1}t^i H_i^p
$$
has degree $pM$ and maps onto $O$ if and only if the tuple covers $O^p$, by uniqueness and surjectivity of digit packing. Its degree has $p$-adic valuation one at **every** prime. This proves the second reduction. The pure Frobenius outer packing is intentional. Its derivative vanishes and unpacking it restores the joint homogeneous coverage problem. These reductions classify the difficulty of the indicated decision problems and do not give an algorithm for joint coverage.

## The same sharp degree with a nonzero derivative and one linear variable

The negative construction gives a quantitative omission also for the projective ratio $R=S/(1-S^L d)$. For all sufficiently large $k$ no finite such $R$ has $v(R-\alpha_k)\ge Cqk$. Indeed this accuracy would give $v(R)=qk>0$. Then $S$ is a nonunit, the denominator is a unit and $v(S)=qk$. The identity $R-S=R S^L d$ gives $v(R-S)\ge(L+1)qk>Cqk$, contradicting the proved omission for $S$. This holds for the ratio $J_0/J_1$ of every nonzero homogeneous output pair with $J_1\ne0$: every used source pair is nonzero, and normalizing each pair to primitive coordinates leaves the ratio unchanged. The normalized inputs give exactly a ratio of the displayed type with all substituted arguments integral.

Fix an integer $E>pC$. Choose $m$ as before so large that $p\nmid M=D+m$ and $r=pM-ED-1$ is at least the number of scalar source variables occurring in $J_0,J_1$. Let $V_r$ be the constant extension norm of degree $r$ on those source variables padded by zeros to a block of length $r$. This homogeneous polynomial is nonzero at each nonzero source vector over $K$, since it is the norm of a nonzero linear combination of members of a basis of $\mathbb F_{p^r}((t))/K$. Define $H_0=U_m J_0$, $H_1=U_m J_1$ and keep the independent $H_i=U_M$ for $2\le i<p$. With a new integral variable $W$ take

$$ \widetilde H=\sum_{i<p} t^i H_i^p+t^2 J_0^E V_r W . $$

This is homogeneous of degree $pM$, linear in $W$, with nonzero derivative $t^2J_0^E V_r$. On an affirmative input the specialization $W=0$ already covers $O$.

On a negative input consider any representation of $\alpha_k^p+t$, for $k\ge1$. All displayed source values are integral. Modulo $t^2$ the perturbation and the slots $i\ge2$ vanish. Since the target has value one, $H_0$ cannot be a unit. Its $p$th power then vanishes modulo $t^2$ **also at $p=2$**, so $H_1$ must be a unit. Both $U_m$ and $J_1$ are units. Moreover $J_0=0$ is impossible: the perturbation would vanish and the unique zeroth Cartier slot would require $H_0=\alpha_k\ne0$.

Put $n=v(J_0)=v(H_0)>0$. The valuations of the nonzero terms in the packed difference from the target have pairwise distinct classes modulo $p$. That difference equals the negative of the perturbation, of value at least $2+En$ even if it vanishes. Hence

$$
p v(H_0-\alpha_k)\ge2+En,\qquad p v(H_1-1)\ge1+En .
$$

The first bound is strictly greater than $pn$, so $n=v(\alpha_k)=qk$. Both $H_0-\alpha_k$ and $\alpha_k(H_1-1)$ now have value greater than $Cqk$. Since $H_1$ is a unit, the ratio $J_0/J_1=H_0/H_1$ approximates $\alpha_k$ beyond $Cqk$, contradicting the projective omission for all large $k$. Thus the perturbed polynomial covers $O$ exactly on the original affirmative inputs.

The refinement works for every prime and uses the same single factor of $p$ in the degree. Its affine scalar map is generically smooth. At any input with $J_0\ne0$ its partial derivative in $W$ is nonzero; at inputs with $J_0=0$ the zeroth Cartier slot of the output vanishes. Consequently every attained target with nonzero zeroth slot has only regular preimages, even on a negative input.
