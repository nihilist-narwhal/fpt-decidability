# Uniform omission for finitely many polynomial constant coefficients

Let $K=\mathbb F_p((t))$, $O=\mathbb F_p[[t]]$ and $\operatorname{ct}(a)=[t^0]a$. For any fixed tuple of polynomial supports and any fixed number $m$, the test
\[
       \exists X\in O^n\quad \operatorname{ct}(f_i(X))=c_i
                              \quad(1\le i\le m)
\]
has an effective existential **complement**, with all Laurent coefficients of the $f_i$ and all $c_i\in\mathbb F_p$ free. There is no restriction on the pole orders, number of source variables or degrees beyond the finite input syntax. The construction eliminates the source tuple by finitely many valuation, Cartier-coordinate, and constant-coefficient tests on the retained parameters. Finite Boolean conditions on the resulting residues follow by enumerating the admitted target tuples. This gives a uniform omission predicate in the named ring language without a resolution assumption.

## Reducing a phase and bounding the integral

Write $a=\sum_{j<p}t^j\lambda_j(a)^p$. Each coordinate is uniquely specified by this polynomial packing identity. As $\operatorname{ct}(a)=\operatorname{ct}(\lambda_0(a))$,
\[
            \operatorname{ct}(a X^{p\alpha})
                  =\operatorname{ct}(\lambda_0(a) X^\alpha).
\]
For each nonconstant monomial divide its whole exponent vector by $p$ as often as possible, applying $\lambda_0$ to its coefficient at each division. Collect equal terms. The resulting polynomial $g$ has the same constant-coefficient function, and every nonconstant exponent vector has some component prime to $p$. Keep the ordinary constant term separately. This reduction is additive over $\mathbb F_p$.

Fix the resulting possible nonconstant support $S$ and let $M=p^m-1$ for $m\ge1$. There is an effectively calculable integer $B\ge1$ such that every polynomial $F=\sum_{\alpha\in S}u_\alpha X^\alpha$, with integral coefficients and at least one unit coefficient, satisfies
\[
  \mu\{x\in O^n:\partial_j F(x)\in t^BO\text{ for every }j\}<1/M,
\]
where $\mu$ is normalized Haar measure. If the support is empty the assertion is vacuous. The coefficient tuples under consideration form a compact set. Every such $F$ has a nonzero partial derivative: take a unit monomial and differentiate a component of its exponent prime to $p$. Distinct monomials in a given partial derivative cannot cancel. The zero set of a nonzero polynomial over $K$ has Haar measure zero in $O^n$: induction on $n$ and Fubini reduce this to finiteness of univariate roots, with the exceptional leading-coefficient zero set supplied by the induction. The derivative sublevel sets shrink to a null set for each $F$. The bound is uniform: if it failed at arbitrarily large depths, take a convergent sequence of offending coefficient tuples. At each fixed depth the derivatives eventually agree modulo that depth with those of the limit, so the limit's common derivative zero set would have measure at least $1/M$. To compute $B$, enumerate depths and check the displayed strict inequality by exhaustive enumeration of coefficient and source residues modulo $t^B$. Compactness proves termination. This search depends solely on the syntax.

Let $g$ now be any reduced polynomial of this support whose minimum nonconstant coefficient value is $-N$ with $N>2B$. Take $F=t^N(g-g(0))$. For $\psi(z)=\exp(2\pi i\operatorname{ct}(z)/p)$,
\[
                    \left|\int_{O^n}\psi(g(x))\,d\mu(x)\right|<1/M .
\]
Indeed on a residue box modulo $t^B$ outside the derivative sublevel set, choose $j$ with $e=v(\partial_j F)<B$. The value $e$ and the nonzero leading coefficient of the derivative are constant on that box. Translation of $x_j$ by $t^{N-e}$ preserves it. After division by $t^N$, the linear Taylor term has that nonzero constant coefficient, and all higher terms have positive value since $2(N-e)>N$. Thus translation multiplies the integrand on the whole box by a fixed nontrivial $p$th root of unity, forcing its integral to vanish. The remaining boxes have total measure $<1/M$. This argument uses the ordinary integer exponent $N$ only to prove the estimate; the resulting definition does not form $t^{v(a)}$ for a parameter $a$.

## A character of low conductor removes one constraint

For each $0\ne\lambda\in\mathbb F_p^m$ reduce $\sum_i\lambda_i f_i$ as above to $g_\lambda$, using one common support bound for the finite list. Say the combination has low conductor if **all nonconstant** coefficients of its reduction have valuation at least $-2B$. The all-zero nonconstant part meets this condition, regardless of the constant term.

If no nonzero combination has low conductor, every target $c\in\mathbb F_p^m$ is attained. Indeed the probability of its fiber is $p^{-m}$ times $1$ plus the sum of the $M$ nontrivial character integrals, each multiplied by a unit complex scalar depending on $c$. Equivalently the bracket after factoring out $p^{-m}$ is $1+\sum_{\lambda\ne0}\exp(-2\pi i\lambda\cdot c/p)\int\psi(g_\lambda)$. The sum of the absolute values in this bracket is strictly less than one for the nontrivial terms. The fiber probability is therefore positive.

Otherwise choose a nonzero low-conductor $\lambda$ and an index $j$ with $\lambda_j\ne0$. On each residue box $X=r+t^{2B+1}Y$, $Y\in O^n$, the function $\operatorname{ct}(g_\lambda(X))$ is identically $\operatorname{ct}(g_\lambda(r))$. Every monomial difference on this box is divisible by $t^{2B+1}$ and every nonconstant coefficient has at most the allowed pole. Enumerate the finitely many polynomial representatives $r$. A box attaining the wrong value of $\lambda\cdot c$ contributes no solutions. On every remaining box the $j$th constraint follows from the other $m-1$. Substitute this box into the other polynomials and recurse. The number of constraints decreases; supports in each recursive call are bounded by the input degree. Zero constraints always have a witness. Constant rows or a missing source tuple follow the same rule or can be evaluated directly.

Explicitly, absence is a disjunction over nonzero low-conductor $\lambda$ of the following finite conjunction over boxes: either its character value is wrong, or the recursively reduced system is absent on that box. When all conductors are high the disjunction is false, as proved by Fourier inversion. Every low-conductor choice computes the same correct answer. All tests can thus be formed before the free coefficients are supplied. This uses Fourier analysis to justify a finite stopping rule, rather than computing exponentially many terms indexed by the parameter's pole order.

## Field-language tests and scope

The graph of $\operatorname{ct}$ itself has an existential definition in $K$. The image of $\sum_{j<p}t^j Z_j^p-Z_0$ on field variables is exactly its kernel. Containment follows by taking constant coefficients. For the reverse direction the part in $tO$ is an Artin–Schreier value by Hensel. For the negative Laurent polynomial part $w$, set $Z_0=\sum_{h\ge1}\lambda_0^h(w)$, a finite sum since the nonzero negative exponents shrink at each surviving division by $p$. Then $\lambda_0(w+Z_0)=Z_0$. Use the other Cartier coordinates of $w+Z_0$ for the other $Z_j$. Add the two solutions by additivity. Thus equality or inequality to an element of $\mathbb F_p$ has an existential definition by finite residue choices. Cartier coordinates are unique, and the valuation bounds and their complements use the standard existential integrality tests with $t$ named. Combining these facts with the recursion supplies the announced ring formulas. [Related constant-coefficient image calculation](REVIEW_OF_NEON_COMPACT_COVERAGE_BRANCH.md)

Arbitrarily many digit constraints can be supplied as finite input syntax; the rule and its computational bound depend on their number. It does not turn a parameter-dependent unbounded list of demanded coefficients into one fixed finite probe. Likewise it concerns the constant coefficients of polynomial values on integral boxes. Applying a Laurent-valued projection or a valuation condition to the hidden tuple in addition would require a further argument.

## A polynomial image against an additive target of bounded codimension

Let $P:O^n\to O^r$ be polynomial, let $b\in O^r$, and let the additive subgroup $H=T(O^l)+sO^r\subseteq O^r$ have $\mathbb F_p$-codimension at most a fixed $h$. Here $T$ is an additive polynomial map with integral image and $0\ne s\in O$. Then absence of $P(x)\in b+H$ has an effective existential definition on this domain. The source degree and the pole orders of the characters used below can grow independently of $h$.

Guess at most $h$ vectors $d_k\in K^r$ (pad with zeros) and put $L_k(y)=\operatorname{ct}(\sum_j d_{kj}y_j)$. Verify that each $L_k$ annihilates $H$. For the $sO^r$ part this is $v(s d_{kj})\ge1$ for every $j$, since $\operatorname{ct}(aO)=\{0\}$ exactly when $a\in tO$. For $T(O^l)$ certify absence of each of the $p-1$ nonzero constant-coefficient values of $\sum_jd_{kj}T_j$ by the theorem. Finally certify absence of a common zero of the $h$ probes $L_k(P(x)-b)$ by the same theorem. Every successful list proves the desired omission, whether or not the characters are independent or span the annihilator: the common kernel contains $H$.

Conversely suppose the target is missed. The finite-dimensional $\mathbb F_p$-quotient $O^r/H$ has a dual basis of at most $h$ elements. These linear functionals factor through $O^r/sO^r$ and all have the displayed form: the digit functional $[t^a]y_j$ on the latter quotient is represented by $d_{kj}=t^{-a}$ in coordinate $j$ for $0\le a<v(s)$. Pull back the dual basis and pad to length $h$. Its common kernel is exactly $H$, so this list supplies all certificates. For $h=0$ the promise gives $H=O^r$ directly. This proof uses the codimension bound for completeness alone. A version with a closed additive polynomial image and no tolerance follows when its finite quotient has continuous character representatives; positive tolerance ensures that here without further assumptions.
