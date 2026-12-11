# One possible missing residue at an everywhere smooth map

Put $O=\mathbb F_p[[t]]$. Given any list of integral polynomial congruences $f_i(X)=0\bmod aO$ ($0\le i<d$, $d\ge1$, $a\in tO\setminus\{0\}$), construct one scalar polynomial on an integral box. If the congruences have a solution its image is $O$. Otherwise its image is exactly $O\setminus tA^hO$ for an explicit nonzero $A$ below and fixed $h$. Its differential is constant and nonzero throughout the box. All nonconstant Hasse derivatives through any specified finite order other than that linear term can be required to vanish. Coefficient parameters and $a$ stay free.

## Placing the decision at a known depth

Choose a $p$-power $Q>d$ also greater than the specified jet order. Write $\pi=a/t$, $A=t^d\pi^Q$ and $M=v(A)$. Put $u(T)=T+1-T^{p-1}$. On integral inputs $u$ is a unit whose residue takes every nonzero residue value. Define
$$
 E=A[u(T)(1-z)]^Q+\sum_{i<d}t^i[zf_i(X)]^Q .
$$
At $z=T=0$ its value is $A$. Its summands have distinct value classes modulo $Q$. To achieve $v(E)>M$, one must have $z=1\bmod t$ and $v(f_i)>v(\pi)$ for every $i$, since $0<d-i<Q$. These requirements are sufficient as well, with $z=1$. Thus one extra digit for this polynomial already tests joint congruence feasibility.

## Making the hole the only possible failure

Use the [norm construction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md) with $h>1$ coprime to $p(p-1)$. Choose $\beta\in\mathbb F_{p^h}\setminus\mathbb F_p$ and set
$$
 N(E,S)=\operatorname{Norm}_{\mathbb F_{p^h}/\mathbb F_p}(S_0+\beta E)
                         +\sum_{j=1}^{h-1}t^j S_j^h .
$$
The norm denotes its polynomial with coefficients in $\mathbb F_p$. Its value has order $h\min(v(E),v(S_0))$ if either input is nonzero, by independence of $1,\beta$ in the residue extension. No summand of a different valuation class modulo $h$ cancels it. In particular $v(N)\le h v(E)$ for $E\ne0$.

For fixed $E$, every integral target of value $hn+j<h v(E)$ is attained. If $j>0$, set $S_0=0$ and subtract the higher-order constant norm term from the target. The required remaining unit has an $h$th root by Hensel after removing $t^{hn+j}$. If $j=0$, put $S_0=t^n Z$, all other coordinates zero. Modulo $t$ the scaled norm polynomial is $Z^h$, and its unit roots for the given residue target are simple, so again Hensel applies. This includes $E=0$, for which zero itself is attained as well.

Replace each $S_j$ by an independent packing $\sum_{i<Q}t^i W_{ji}^Q$, surjective on $O$. The final polynomial is this $N(E,S)$ plus $tA^hV$ for one free integral $V$. In the soluble case choose $E$ of value greater than $M$. All targets of value at most $hM$ are already covered. Setting $S=0$ puts $N$ in $tA^hO$, so the last term covers that entire ball. In the insoluble case $v(E)\le M$ at every input, so the ball is missed. Values below $hM$ occur already at $E=A$. At value exactly $hM$, set $z=S=0$. Then $N=\operatorname{Norm}(\beta)A^h u(T)^{Qh}$ gives every nonzero leading residue relative to $A^h$, since $Qh$ is coprime to $p-1$. The final variable supplies every tail.

Apart from $tA^hV$ the polynomial uses only $Q$th powers of the hidden variables, so its asserted derivatives are independent of all source polynomials and all choices of witnesses. Both possibilities cover all residues to depth $hM$; the first discrepancy is a single missing residue at depth $hM+1$. A known seed $z=T=S=V=0$ has value $\operatorname{Norm}(\beta)A^h$. Deciding if an improvement to its approximation of zero exists is exactly the original varying-precision problem. This is a parameter-preserving reduction and does not give hardness of any fixed finite quotient. The derivative has unbounded valuation as $v(a)$ grows. A useful best-approximation rule would need information beyond these jets or a way to use the structure of the source equations.
