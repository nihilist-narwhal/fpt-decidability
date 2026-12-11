# A surjective compact family with no finite algebraic choice after Cartier charts

Fix $K=\mathbb F_p((t))$ and $O=\mathbb F_p[[t]]$. There is a fixed polynomial zero locus in an integral box whose projection onto the first integral coordinate $x$ is surjective, but for every finite Cartier height the graph of **every choice** of one specified witness coordinate is Zariski dense together with the input coordinates. Thus even a finite menu of separably algebraic correspondences on an arbitrary partition of the input disk cannot supply a witness everywhere. All coefficients of the equations lie in $\mathbb F_p[t]$.

For a precise meaning, at height $h$ write $Q=p^h$ and $x=\sum_{i<Q} t^i X_i^Q$. As $x$ ranges over $O$, its unique vector $X$ ranges over $O^Q$. The obstruction allows arbitrary polynomials with coefficients in $K$ and arbitrary choices of branches: there is no nonzero $P(X,Z)$ such that every $x$ has a successful witness with $P(X,Z)=0$. A finite list of nonzero relations would give one by taking their product. Scalar charts of different finite heights pull back to a common height by the Cartier expansion; substitution into the larger collection of algebraically independent coordinate indeterminates preserves nonzero polynomial identities. Rational formulas restrict to their nonvanishing denominators and can be cleared there. Branches on lower-dimensional algebraic strata are also covered by this formulation.

## A reduced Artin–Schreier remainder as an integral witness

Use integral coordinates $x,Y,Z,W_0,C_1,\ldots,C_{p-1}$ and impose the two polynomial equations
$$
 x^{p-1}=Y^p-x^{p-1}Y+x^{p-1} Z,\qquad
 x^{p-1}Z=x^p W_0^p+\sum_{i=1}^{p-1}t^i C_i^p.
$$
For $x\ne0$, put $y=Y/x$, $z=Z/x$. The first row says $x^{-1}=y^p-y+z$. By uniqueness of Cartier components the second requires the component $\lambda_0(z)$ to be integral; the components of positive index are $C_i/x$. In ordinary Laurent coefficients this says that $z$ has no negative exponent divisible by $p$.

Such a remainder always exists. In the finite negative Laurent polynomial of $x^{-1}$ replace each term $a t^{-pm}$ with $a t^{-m}$ modulo the image of $y\mapsto y^p-y$, using $a\in\mathbb F_p$. Repeating from the lowest exponent terminates. If $n=v(x)\ge0$, the resulting correction $y$ has $v(y)\ge -n/p$, and $v(z)\ge -n$. Hence $Y,Z\in O$. The negative terms of each $\lambda_i(z)$ have exponents at least $-n$: if $i+p j\ge -n$ and $0\le i<p$, then $j\ge -n$ for $n\ge1$; when $n=0$ all components are integral. Thus $W_0=\lambda_0(z)$ and $C_i=x\lambda_i(z)$ are allowed. At $x=0$ take all coordinates zero. The polynomial locus is closed in a compact integral box.

The source can also be taken geometrically integral and rational. On $x\ne0$ write $u_i=C_i/x$. The open variety is isomorphic to the open affine chart in the independent coordinates $y,W_0,u_1,\ldots,u_{p-1}$ where
$$
     x^{-1}=y^p-y+W_0^p+\sum_{i=1}^{p-1}t^i u_i^p\ne0 .
$$
The remaining coordinates are recovered from these. Take the reduced Zariski closure of this chart in the original affine space. It retains all the witnesses above $x\ne0$. Its integral points over $x=0$ include $(Y,Z,W_0,C_1,\ldots,C_{p-1})=(0,1,0,0,\ldots,0)$: take $n=pm-1$, $x=t^n$, $Y=W_0=0$, $Z=1$, $C_1=t^{(p-1)m-1}$, with other $C_i=0$, and let $m$ tend to infinity. These chart points converge to the stated point in the closed locus.

The negative part of $z$ is the same for **every** witness. Two reduced remainders differ by $w^p-w$. If $w$ had a negative leading exponent, the leading exponent of $w^p-w$ would be negative and divisible by $p$, which is impossible for the difference of two reduced remainders. Thus $w\in O$. In particular, whenever $x^{-1}-t^{-n}\in O$ and $v(x)=n>0$, the negative part of $z$ is exactly $t^{-n/p^{\operatorname{ord}_p(n)}}$, and therefore
$$
                     v(Z)=n\bigl(1-p^{-\operatorname{ord}_p(n)}\bigr).
$$

## Why every finite menu fails

Fix $Q=p^h$ and a proposed nonzero relation $P(X,Z)$. Choose $c_0,\ldots,c_{Q-1}\in O$ so the substitution
$$
       X_0=T+c_0T^2,\qquad X_i=c_iT^2\quad (1\le i<Q)
$$
gives a **nonzero** polynomial $F(T,Z)$. With $c_i$ indeterminates the substitution is injective over $K(T)$, being diagonal affine in the $c_i$ with nonzero slope $T^2$. At least one coefficient in $T,Z$ is a nonzero polynomial of the $c_i$, so Zariski density of $O^Q$ supplies the desired constants. This perturbation allows even a proposed relation that vanishes identically on the unperturbed monomial axis.

For every positive multiple $n$ of $Q$, evaluate at $T=t^{n/Q}$. The corresponding input is
$$
             x=t^n+t^{2n}c,\qquad c=\sum_{i<Q}t^i c_i^Q\in O.
$$
Thus $v(x)=n$ and $x^{-1}-t^{-n}\in O$. Suppose a successful witness with $F(t^{n/Q},Z)=0$ existed for every such $n$. For each nonzero coefficient polynomial $a_j(T)$ of $Z^j$ in $F$, for all sufficiently large $n$ its value at $t^{n/Q}$ is nonzero and its valuation is $d_j n/Q+e_j$, where $d_j$ is its lowest $T$-degree and $e_j$ is the valuation of that coefficient. Since $Z\ne0$, any root requires a tie of two of the finitely many valuations $d_j n/Q+e_j+jv(Z)$. Consequently $v(Z)$ must lie on one of finitely many affine functions of $n$. This also rules out a nonzero polynomial independent of $Z$.

For every integer $e\ge h$ there are arbitrarily large multiples $n$ of $Q$ with $\operatorname{ord}_p(n)=e$. On that subsequence the forced valuation is exactly $n(1-p^{-e})$. One of the finite affine functions would have to agree identically with this line. The slopes $1-p^{-e}$ are distinct for infinitely many $e$. This contradiction proves the claim for the chosen height and polynomial, hence for any finite partition using finitely many algebraic relations. The argument selects the test inputs externally. It requires no definable monomial cross-section and does not give a definition of $\operatorname{ord}_p$ on the value group.

## Pointwise algebraic witnesses still exist

For each individual $x\ne0$ the construction chooses $y\in\mathbb F_p[t^{-1}]$ by taking a finite negative principal part, so $Y,Z\in\mathbb F_p(t,x)$. The other coordinates lie in the field obtained by adjoining the first Cartier coordinates of $x$ to $\mathbb F_p(t,x)$. Indeed the Cartier coordinates of a rational expression in $x,t,y$ belong to the field generated by their first coordinates together with $x,t,y$, by expanding the expression in the basis $1,\ldots,t^{p-1}$ over $p$th powers. All Cartier coordinates of $y$ are themselves in $\mathbb F_p(t)$. The polynomial relation used for an individual output may therefore have degree one with coefficients depending on this individual choice of principal part. No finite list works across the disk. The example does not rule out other effective certificates of surjectivity or set-theoretic and semialgebraic choices having Zariski-dense graphs. It distinguishes finite algebraic choice from the repository's [proper-witness reduction on finitely many input guards](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md).
