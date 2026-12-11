# Full limiting angular coverage can coexist with holes on every small shell

Fix $p$, put $O=\mathbb F_p[[t]]$, and let $v(t)=1$. Consider polynomial maps from a compact box to a single target coordinate. In a factorization $z^p u(z,w)$ with a unit factor, a possible approach is to decide which normalized units occur on setting the normal coordinate $z$ to zero in $u$. Even full coverage of units in this limiting calculation can give a false positive. The following pair agrees to any prescribed finite order along the divisor, with fixed source dimension and increasing polynomial degree. Every map in the pair is smooth off the divisor on the box.

Choose an integer $L\ge1$ and put $M=p(1+pL)$. The domain is $z\in tO$, $w_0,\ldots,w_{p-1},b\in O$ and $\eta_i\in O$ for $2\le i<p$. Define
$$
 A_+(w)=\sum_{j=0}^{p-1} t^j w_j^p,\qquad
 A_-(z,w)=A_+(w)-z^{(p-1)L}w_0,
$$
$$
 F_\pm=z^p\left(1+t A_\pm^p+\sum_{i=2}^{p-1}t^i\eta_i^p\right)+t^2 z^M b .
$$
Both have value $p v(z)$ for $z\ne0$, since the parenthesis is a unit and $M>p$. The derivative in $b$ is $t^2 z^M$. Their difference is divisible by $z^{p+p(p-1)L}$. The coefficient of the leading normal power $z^p$ is identical in both. As $h$ varies through units and the other coordinates through $O$, the corresponding angular outputs
$$
                 h^p\left(1+t A_+(w)^p+\sum_{i=2}^{p-1}t^i\eta_i^p\right)
$$
give every unit of $O$. Indeed the zeroth $p$-basis coordinate of any unit is itself a unit. Divide the remaining coordinates by it, and use surjectivity of $A_+:O^p\to O$ by digit packing. Taking $b=0$ gives all actual targets with positive valuation divisible by $p$ for $F_+$.

For each integer $k\ge1$ put $n=Lk$, $B=k+pn$, and take the positive-valuation target
$$
                        y_k=t^{pk}\left(1+t(t^{pn})^p\right).
$$
Suppose $F_-=y_k$. Valuations force $v(z)=k$. On deleting the $t^2 z^M b$ term the equality still holds modulo $t^{pB+2}$, because $Mk=pB$. Distinct $p$-basis slots contribute valuations in distinct classes modulo $p$, so comparison in slots zero and one gives
$$
                   z\equiv t^k\pmod {t^{B+1}},\qquad
                   z A_-(z,w)\equiv t^B\pmod {t^{B+1}}.
$$
These implications hold also at $p=2$. Hence $A_-(z,w)\equiv t^{pn}\pmod {t^{pn+1}}$. Replacing $z$ by $t^k$ in $A_-$ preserves that congruence, since $B+1>pn$. But the coefficient of $t^{pn}$ in
$$
             \sum_{j=0}^{p-1}t^j w_j^p-t^{(p-1)n}w_0
$$
is always zero. Its first sum contributes exactly the coefficient of $t^n$ in $w_0$ (the coefficient field is $\mathbb F_p$), and the second term subtracts it. This contradiction permits every source coordinate, including $z$, to move. In fact the same argument rules out the entire ball $y_k+t^{pB+2}O$. This yields an exact precision statement. The attained value $t^{pk}$ and the missed value $y_k$ first differ at exponent $pB+1$. Conversely at fixed $v(z)=k$, changing $b$ fills the whole ball modulo $t^{pB+2}$ at any attained value. Thus membership on the valuation-$pk$ shell requires exactly $p^2 Lk+2$ digits after normalization by $t^{pk}$. Taking $L=1$ already gives a single fixed-degree polynomial for which no sublinear precision in $k$ suffices.

One can compare actual neighborhood coverage at zero by adjoining to both maps the same $p-1$ components $t^r F_+$ for $1\le r<p$. They cover all remaining valuation classes sufficiently near zero and none of the omitted targets. The plus family covers a neighborhood of zero and the minus family misses a ball on every sufficiently small shell of valuation divisible by $p$. For any prescribed order $J$, choose $L$ so that the two input families have identical coefficients through $z^J$. Their common limiting angular map is already surjective. This rules out both the leading-term test and any jet cutoff independent of input degree. It leaves open procedures using the degree, the whole polynomial, or successive cancellations. For a separate hardness statement with wild multiplicity fixed and a single rational projective source see the [projective reduction](ONE_WILD_VALUE_ON_A_RATIONAL_PROJECTIVE_SOURCE.md).

## Eliminating the moving normal coordinate exactly

The missed coefficient has a uniform arithmetic test without inspecting a growing list of digits. More generally let $A_1,\ldots,A_{p-1}$ be arbitrary integral polynomials in $z$ and a tuple $w$. Fix integers $a\ge0$ and $M>p$ (also allowing $M=p$ if $a>0$). Allow $z\in tO$ and $w,b$ integral. For the polynomial
$$
 T(z,w,b)=z^p+\sum_{i=1}^{p-1}t^i(z A_i(z,w))^p+t^a z^{M}b
$$
one can eliminate **both $z$ and $b$** from the image predicate, with all integral coefficient parameters free. Zero is attained. For nonzero $y$ write $y=\sum_{i=0}^{p-1}t^i y_i^p$ in its unique $p$-basis coordinates. First require $v(y)=pk$ with $k\ge1$. Then $v(y_0)=k$ and all $y_i$ have value at least $k$. Put $I=t^a y_0^{M} O$. The exact remaining test is
$$
           \exists w\in O^n:\quad
           t^i (y_i-y_0 A_i(y_0,w))^p\in I
           \quad(1\le i<p).
$$

Indeed the valuation of every nonzero output of $T$ is $p v(z)$. On the shell in question the slack ideals $t^a z^M O$ and $I$ coincide. Set $d=a+Mk$. Congruence modulo this ideal of two $p$-packed sums is equivalent to congruence in slot $i$ to depth $\lceil(d-i)/p\rceil$, by the distinct value classes. At any original preimage the zeroth slot therefore gives $v(z-y_0)\ge\lceil d/p\rceil$. Each polynomial $z A_i(z,w)$ on the integral box changes by at most the same absolute error when $z$ is replaced by $y_0$. That precision suffices simultaneously for every other slot. Conversely, if the displayed tests hold, take $z=y_0$ and solve for $b$ by division by $t^a y_0^M$. This proves the equivalence without choosing a bound on $v(y)$.

If each $A_i$ is an affine additive polynomial in $w$ (sums of scalar multiples of single-variable $p$-powers, with coefficients polynomial in $z$), the remaining conditions are simultaneous additive congruences with a common known ideal. Their nonmembership has a uniform existential formula by the repository's [Cartier-adjoint separation theorem](PRIOR_WORK_ON_EMPTY_FIBERS_AND_DECIDABILITY.md). One can use the rows $t^i(y_i-y_0 A_i(y_0,w))^p$ directly. The valuation-class guard and its complement are existential using the unique $p$-basis coordinates and valuation comparisons. Consequently, with named $t$, the complement of the image of $T$ has a uniform existential formula for this class; under resolution the associated coverage sentences are decidable. This includes the two moving-hole polynomials above by taking $a=2$, $M=p(1+pL)$, and collecting the $\eta$ variables into $w$. It allows arbitrary horizontal dimension, arbitrary additive degrees and arbitrary integral coefficient parameters. For nonlinear $A_i$ the exact substitution still removes the normal variable and the slack, leaving the joint nonlinear horizontal test open.

## The entire negative image and its density on each shell

Let $C(x)$ be the coefficient of $t^0$ in the Laurent series $x$. For any $s\in O\setminus\{0\}$,
\[
 \left\{\sum_{j=0}^{p-1}t^jw_j^p-s^{p-1}w_0 : w_j\in O\right\}
       =\{x\in O:C(x/s^p)=0\}.
\]
To see this, write $n=v(s)$ and divide by $s^p$. The desired map is now $\sum_j t^j v_j^p-v_0$ with each $v_j$ in $s^{-1}O=t^{-n}O$. Its constant coefficient is zero since the coefficient field is $\mathbb F_p$. Conversely take $\beta=\sum_m \beta_m t^m\in t^{-pn}O$ with $\beta_0=0$. Write $c_i$ for the desired coefficients of $v_0$, and set $c_i=0$ for $i<-n$. Matching the coefficients at indices divisible by $p$ requires
\[
                      c_r-c_{pr}=\beta_{pr}.
\]
For $r<-n$ this already holds. For $-n\le r<0$ solve in increasing order, since $pr<r$. Choose $c_0=0$. For $r>0$ choose $c_r=0$ at every index prime to $p$ and solve successively along its chain $r,pr,p^2r,\ldots$. This constructs $v_0\in t^{-n}O$. For $1\le j<p$, take the coefficient of $t^r$ in $v_j$ to be $\beta_{pr+j}+c_{pr+j}$. If $r<-n$ then $pr+j<-pn$, so both terms vanish. Thus all $v_j$ have the required lower bound and every remaining coefficient agrees.

For the displayed $F_-$, write $y=\sum_{i=0}^{p-1}t^i y_i^p$. Zero is attained, and a nonzero $y$ is attained exactly when
\[
                v(y)=pk,\quad k\ge1,\qquad
                C\!\left(\frac{y_1}{y_0^{\,1+pL}}\right)=0 .
\]
Indeed, on this shell $v(y_0)=k$. Pin $z=y_0$ as above. The slack has valuation threshold $p(1+pL)k+2$. The slot with index $1$ therefore requires $A_-(y_0,w)$ to agree with $y_1/y_0$ modulo $t^{pLk+1}O$. Put $s=y_0^L$. This tolerance leaves $C((y_1/y_0)/s^p)$ unchanged. The displayed characterization of the additive image shows that its vanishing even gives an exact representative $A_-(y_0,w)=y_1/y_0$. The other slots are attained exactly by $\eta_i=y_i/y_0$.

In normalized additive Haar measure, $F_-$ accepts **exactly $1/p$ of each shell $v(y)=pk$**, and misses the remaining $(p-1)/p$. Digit packing is an additive topological group isomorphism $O^p\to O$ and transports product Haar probability to Haar probability. Conditioning on the shell is equivalent to $y_0\in t^k O^\times$ and $y_i\in t^kO$ for $i>0$. For fixed such $y_0$ the ratio $y_1/y_0$ is uniform on $O$. The continuous linear functional $x\mapsto C(x/s^p)$ on $O$ is nonzero because it takes $s^p$ to $1$. Its kernel has index $p$, giving the asserted fraction. The limiting angular map covers every unit despite this fixed proportion of actual omissions.
