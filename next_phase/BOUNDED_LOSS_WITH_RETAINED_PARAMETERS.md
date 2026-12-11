# Uniform certificates for bounded loss already contain the omission problem

Fix $K=\mathbb F_p((t))$ and $O=\mathbb F_p[[t]]$. In the [circuit dichotomy](DERIVATIVE_LOSS_CIRCUIT_DICHOTOMY.md), boundedness over a specified existential coefficient family can be decided under resolution. One might try to repeat that decision inside an arbitrary field formula while retaining the original visible input $c$. The negative answer to this uniformity shortcut can be stated as an equivalence: an effective existential formula for the **bounded-loss locus** in every such parametric family would supply effective general existential complementation under resolution. We prove this even with one monic univariate gate of fixed degree at the chosen prime, indexed by integral boxes, every geometric fiber tame.

Use integers $m<q<m^2$ with $q$ a power of $p$ and $p\nmid m$. For example take $(m,q)=(p-1,p)$ for odd $p$, and $(3,4)$ for $p=2$. Choose $k\ge1$ so $a=k(m^2-q)-1>0$. Consider the monic family
$$
 F_b(X)=(X^m+b^{km})^m+b^a X^q,\qquad b\in O .
$$
For $b=0$ this is the tame power $X^{m^2}$. For $b\ne0$ the finite critical points are zero and the roots of $X^m+b^{km}$. Each has local order $m$, because the perturbation has no nonconstant term there of degree below $q$. Infinity has order $m^2$. This also verifies tameness over an algebraic closure at every parameter. We claim that its maximum derivative loss over all integral disks is **exactly $v(b)$ for $b\ne0$, and zero for $b=0$**.

## Exact computation on every disk

For a disk about $c$ with integer radius exponent $r$, let $v_D$ be its polynomial Gauss valuation. Put $\mu_f=v_D(f(X)-f(c))$ for a nonconstant $f$. The loss equals $r+v_D(f')-\mu_f$ with the usual infinite convention. Linear changes of source sending one disk to another, multiplication by a nonzero output scalar and output translation leave the loss on the corresponding disk unchanged.

The power map $X^m$ has zero loss on every disk, including disks outside $O$. If $v(c)<r$ its linear term strictly leads the expansion in $X-c$. If $v(c)>r$ the top term strictly leads. At equality the rescaled initial polynomial is a nonzero scalar times $(z+U)^m-z^m$ for a residue unit $z$; its derivative is nonzero as a polynomial. Zero loss is equivalent to a nonzero derivative of the initial polynomial of the rescaled nonconstant difference. Two such power maps with an intermediate translation therefore still give zero loss on every disk. More explicitly, normalize the inner difference to Gauss value zero, use its Gauss value as the radius exponent in the outer Taylor expansion, and compose the two nonconstant reduced polynomials. Their derivatives multiply with substitution and the result is nonzero. This argument is about polynomial coefficients and does not require that every residue class have a rational simple root.

In particular $G(X)=(X^m+1)^m$ satisfies $\mu_G=r+v_D(G')$. Its derivative is $m^2 X^{m-1}(X^m+1)^{m-1}$. If $r<0$, then $v_D(X)=\min(v(c),r)<0$, so $v_D(G')=(m^2-1)\min(v(c),r)\le(q-1)r$. If $r\ge0$ and $v(c)<0$ the derivative Gauss value is negative. For $r\ge0$ and integral $c$, the roots of $X(X^m+1)$ over the constant algebraic closure have pairwise distinct residues. At most one can have positive distance valuation from $c$ and its Gauss contribution is at most $r$. Hence $v_D(G')\le(m-1)r\le(q-1)r$. These cases show $\mu_G\le qr$ on every disk.

Let $H_b(W)=W^q+bG(W)$ for $b\ne0$. Its derivative contributes $r+v_D(H_b')=v(b)+\mu_G$, while the nonconstant difference has Gauss value at least $\min(qr,v(b)+\mu_G)$. Subtraction gives $\Delta_{H_b}\le v(b)$ for every disk because $b\in O$ and $\mu_G\le qr$. At the integral unit disk about zero the bound is attained: for a nonunit $b$ the degree-$q$ term is a unit and the derivative has Gauss value $v(b)$. For a unit $b$ the bound is zero and loss is always nonnegative. The identity
$$
       F_b(b^k W)=b^{a+kq} H_b(W)
$$
transfers the bound to every integral disk of $F_b$, and the disk $b^k O$ attains it. The $b=0$ claim follows directly from the tame power calculation.

## Encoding a missing integral point in the boundedness locus

Let $A(c,Y)$ be any integral polynomial with free field coefficients or algebraic dependence on visible integral inputs $c$. Index our unary coefficient family at $c$ by *all* $Y\in O^n$ and $Z\in O$, using
$$
                      b=A(c,Y)^p+t Z^p .
$$
This uses only polynomial dependence on $c,Y,Z$ and even allows the full parameter box to be compact. The two finite term valuations are distinct modulo $p$. If $A(c,Y_0)=0$ for some integral $Y_0$, the nonzero choices $Z=t^N$ give losses $1+pN$ tending to infinity. If no such root exists, continuity and compactness give a finite maximum $M=\max_Y v(A(c,Y))$. Every $b$ then has value at most $pM$, and that bound is attained by choosing $Z=0$ at a maximizer. Therefore
$$
    \text{loss bounded at }c\quad\Longleftrightarrow\quad
    \text{$A(c,Y)=0$ has no integral solution.}
$$
This also shows why bounding the degree of the unary polynomial alone is insufficient.

General integral congruences can be expressed as exact integral equations by adding integral slack variables. Pack a finite list of exact equations into one $A=\sum_{j<h}t^j A_j^h$ for a fixed $p$-power $h$ at least the list length, using zeros to pad. Distinct value classes give $A=0$ exactly on their common zero set. Thus an effective parameter-retaining existential formula for boundedness in these particular families would certify arbitrary integral circuit omission, which suffices under the [proper-replacement theorem](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#every-diverging-additive-allowance-for-uniform-omission). Conversely effective complementation would give an existential certificate for boundedness: the unbounded locus has a uniform existential description under resolution by the [normalized-coefficient closure argument](BOUNDED_DERIVATIVE_LOSS_AND_UNARY_IMAGES.md).

This concerns parameterwise existential certificates, a stronger goal than deciding a closed instance. The degree of the parameter polynomial $A$ and the number of its variables can grow. The example does not establish undecidability even for the exhibited families.
