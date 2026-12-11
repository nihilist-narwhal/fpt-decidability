# Homogeneous scalar surjectivity and the two-block problem

Fix $p$, $K=\mathbb F_p((t))$, and $O=\mathbb F_p[[t]]$. Given a homogeneous $H\in\mathbb F_p[t][X_1,\ldots,X_n]$, consider the question $H(O^n)=O$.

* On forms of positive degree prime to $p$ there is a decision algorithm, with no bound on degree or arity and no resolution input.
* On forms of **pure $p$-power degree**, surjectivity already has the full difficulty of the common universal–existential theory of the truncations $\mathbb F_p[t]/(t^N)$. The reduction in both directions is effective and unconditional. Under the standing resolution hypothesis the [field equivalence](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md) gives the same decision degree as the universal–existential theory of the named Laurent field.
* A variant of the construction below keeps $v_p(\deg H)$ equal to one at odd primes and two at $p=2$. These are reductions with a fixed amount of $p$-divisibility but **unbounded total degree**. A separate projective construction also reaches one factor of two in characteristic two. Neither assertion claims hardness at any single fixed total degree.

## Degree prime to the characteristic

If $D=\deg H$ is prime to $p$, all of $1+tO$ consists of $D$th powers by Hensel. Homogeneity reduces coverage to testing $t^j a$ for $0\le j<D$ and finitely many unit representatives $a\in\mathbb F_p^\times$ modulo $D$th powers. Zero is attained at the origin. Each such nonzero target is decidable without resolution: a missed target is detected at some finite quotient by compactness. At every successful preimage at least one partial derivative is nonzero by $\sum X_i\partial_iH=DH$, so a sufficiently close rational approximation and ordinary Hensel inequalities certify the root. These searches terminate in the two respective cases. This is also a special case of the [compact annulus argument](SURJECTIVITY_OF_QUADRATIC_POLYNOMIALS.md#scaling-and-the-nonsingular-part).

## Making homogenization exact on the protected chart

Start with an arbitrary integral polynomial $g$ from the [scalar two-block equivalence](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md). Put $d=\max(1,\deg g)$, taking $d=1$ also for the zero polynomial, and $g^h(Y,h)=h^d g(Y/h)$ viewed as a homogeneous polynomial (also defined at $h=0$). For any integer $A\ge d+1$ use the homogeneous degree-$A$ error

$$ B(h,u,Y,W)=h^{A-d-1}\big(g^h(Y,h)-u h^{d-1}\big)(tW-h). $$

If $g(O^n)=O$, every integral $(h,u)$ admits integral witnesses with $B=0$. For $h$ a unit choose $y$ with $g(y)=u/h$ and put $Y=hy$. For $h\in tO$ take $W=h/t$. Conversely, at a unit $h$ the last factor is always a unit, so $B=0$ gives exactly $g(Y/h)=u/h$.

Two base outputs of any common degree $M\ge1$ suffice to retain this ratio:

$$ \Phi=h V^{M-1},\qquad \Psi=u V^{M-1}. $$

All integral pairs are reached by setting $V=1$. At any point reaching $(\Phi,\Psi)=(1,b)$, both $h,V$ are units and $u/h=b$. This avoids replacing an integral assertion by an assertion about values at infinity.

## Packing the implication without changing homogeneity

First choose $A$ a $p$-power at least $d+1$. There is an explicit homogeneous surjection of degree $A$,

$$ U_A(Z)=\sum_{i=0}^{A-1} t^i Z_i^A. $$

In fact the map is bijective on integral tuples by taking all residue classes of exponents modulo $A$. In the finite field extension $\mathbb F_{p^p}/\mathbb F_p$ choose $\beta$ independent of $1$ over $\mathbb F_p$. With the norm on that constant extension put

$$ P(e,s)=N(s_0+\beta e)+\sum_{j=1}^{p-1}t^j s_j^p. $$

For integral $e,s_0$ not both zero the norm term has value $p\min(v(s_0),v(e))$. Its leading residue is the norm of a nonzero combination of $1,\beta$. All other surviving summands have distinct nonzero value classes modulo $p$. Thus $P(e,s)=0$ forces $e=0$ and all $s_j=0$. Also $P(0,s)=\sum_{j<p}t^j s_j^p$ is onto $O$. The degree-$p$ norm here is separable as a constant field extension even though $p$ divides its degree.

Replace each $s_j$ by its own copy of $U_A$ and substitute $B$ for $e$. The resulting $F$ has degree $M=pA$. Then

$$ g(O^n)=O\quad\Longleftrightarrow\quad (\Phi,\Psi,F)\text{ covers }O^3. $$

For the forward implication choose $V=1$, impose $B=0$ for the requested first two coordinates, and use surjectivity of $U_A$ and $P(0,-)$ for the third. Conversely target $(1,b,0)$ for each $b\in O$. The norm criterion forces $B=0$, and the protected chart gives $g(Y/h)=b$.

Let $q$ be the smallest $p$-power at least three. Append $q-3$ independent copies of the homogeneous surjection $U_M$ to the three outputs, all now of degree $M$. Apply $(z_i)_{i<q}\mapsto\sum_{i<q}t^i z_i^q$. This is a bijection $O^q\to O$. The resulting scalar polynomial has pure $p$-power degree $q p A$ and is onto exactly in the original case. All substitutions are effective. The converse reduction uses $\forall b\,\exists X\ H(X)=b$ in every finite quotient and compactness, exactly as for the unrestricted scalar problem.

## Keeping the number of factors of $p$ bounded

Instead choose $A\ge d+1$ and $\ell>1$ coprime to $p(p-1)$, for instance by choosing integers congruent to one modulo $p(p-1)$. For any such degree $m$ the form $U_m=\sum_{i<m} t^i Z_i^m$ is onto $O$: choose the slot given by the target valuation modulo $m$ and solve for the unit part by Hensel and the bijection of $\mathbb F_p^\times$ under the $m$th power map. Replace the degree-$p$ norm above by $N_{\mathbb F_{p^\ell}/\mathbb F_p}$ and the remaining slots by $t^j s_j^\ell$, $1\le j<\ell$. The zero criterion is the same, and at $e=0$ this gives $U_\ell$. Setting $M=\ell A$, the output and padding argument is unchanged. Now $p\nmid M$, so $v_p(qM)=v_p(q)$, which is one at an odd prime and two at $p=2$.

## A separable homogeneous refinement

The final Cartier sum above becomes a pure power over a perfect overfield. A further homogeneous construction gives the same surjectivity decision problem for forms with nonzero differential. For any $e\ge1$ an everywhere integral homogeneous surjection of degree $e$ is

$$V_e=\sum_{r=0}^{e-1}t^r N_{\mathbb F_{p^e}/\mathbb F_p}(Z_r),$$

with independent blocks of $e$ coordinates. The constant extension norm realizes all units of $O$. Its residue norm is onto $\mathbb F_p^\times$, and at a nonzero residue input its differential is the norm value times the nonzero linear functional $v\mapsto\operatorname{Tr}(z^{-1}v)$, since finite fields are separable. Hensel therefore lifts every unit. Choose one slot and rescale its input by a power of $t$ to obtain any prescribed finite value and unit part.

For any integral homogeneous $G$ of degree $M\ge2$, form the homogeneous polynomial of degree $pM$

$$G'=G(X)^p+N_{\mathbb F_{p^p}/\mathbb F_p}(B)\sum_{i=1}^{p-1}t^i V_{M-1}(Z_i)^p.$$

If both factors in the added term are nonzero, its value lies in a nonzero class modulo $p$: the norm has value $p\min_k v(B_k)$ and the second factor has a unique least slot. Hence representing $b^p$ forces the added term to vanish and $G(X)=b$. Conversely, if $G$ is onto, fix the norm equal to one and use surjectivity in all the Cartier coordinates to obtain every target. This proves $G'(O^n\times O^{\mathrm{aux}})=O$ if and only if $G(O^n)=O$. At every integral preimage of an output outside $O^p$ both factors are nonzero, and the partial differential in the norm variables is nonzero by the trace formula over $K$. In particular $G'$ defines a generically smooth scalar map, and the full two-block reduction persists at pure $p$-power degree even with this requirement. The argument does not assert smoothness of a particular projective zero fiber.
