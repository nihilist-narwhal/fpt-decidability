# Two quantifier blocks and surjectivity of one integral polynomial

Fix a prime $p$, put $O=\mathbb F_p[[t]]$ and $R_n=\mathbb F_p[t]/(t^n)$ for $n\ge1$, and name $t$. Consider the question, given one polynomial $g\in\mathbb F_p[t][Z_1,\dots,Z_b]$, whether $g(O^b)=O$. The number of inputs $b$ is unrestricted; the output is one scalar.

**Theorem.** This question and the common universal-existential theory of the $R_n$ admit effective many-one reductions in both directions, without using resolution. Combined with the [field and truncation equivalence](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md), it is also equivalent under the standing resolution hypothesis to deciding universal-existential sentences of the named Laurent field. The construction gives explicit polynomials over $\mathbb F_p[t]$.

## From quotient formulas to a compact zero test

Start with a common-theory sentence $\forall x\,\exists y\,\phi(x,y)$ over the $R_n$. Put its quantifier-free matrix in disjunctive normal form using equalities and inequalities of polynomial expressions. Let $w\in O$ and put $a=tw$. For $w\ne0$ the ideals $aO$ run over precisely the positive-depth ideals $t^nO$, including $n=1$. Use integral lifts for the quantified tuples. At a fixed nonzero scale the following tests are exact:
\[
 f=0\bmod a\quad\Longleftrightarrow\quad tf\in taO,
 \qquad
 f\ne0\bmod a\quad\Longleftrightarrow\quad
 \exists h\in O\ (a-tfh\in taO).
\]
For the second test the congruence gives $tfh=a(1-tz)$ with $z\in O$, so $tfh$ has the value of $a$. Conversely $v(f)<v(a)$ permits $h=a/(tf)\in O$. The extra factor $t$ raises the precision for the check to $ta=t^2w$ while the original quotient still has scale $a$.

Introduce an integral slack for every ideal-membership test, replacing $F\in taO$ by $F-taS=0$. There are finitely many conjunctions of polynomial equations in the universal tuple $u=(w,x)$ and integral existential variables. Encode one conjunction $H_0=\cdots=H_{r-1}=0$ by the single equation $\sum_{i<r}t^i H_i^{p^k}=0$ with $p^k\ge r$. The finite valuations of the nonzero summands have distinct residues modulo $p^k$, so they cannot cancel. The empty conjunction is encoded by zero. Encode the disjunction by taking the product of the resulting polynomials, using independent existential tuples for different branches. Over the domain $O$ the product vanishes precisely when one branch vanishes. An empty disjunction may use the constant $1$. This yields one polynomial $E(u,Y)$.

At nonzero $w$ these constructions give the original common-quotient semantics. Including $w=0$ in the resulting universal zero test does not change its truth. If the test holds for all $w\ne0$, fix $x\in O^{|x|}$ and take $w=t^n$ tending to zero. The complete witness tuple, including all slacks and branch variables, ranges over a fixed compact integral box. A convergent subsequence supplies a solution of $E(0,x,Y)=0$ by continuity. The converse is immediate by restriction. Thus the initial sentence is true at all depths exactly when
\[
                  \forall u\in O^a\ \exists Y\in O^b:\ E(u,Y)=0
\]
holds, where $a,b$ here denote tuple lengths.

## From a zero in every fiber to coverage of a scalar output

Choose an integer $\ell>1$ coprime to $p(p-1)$, for instance $\ell=p(p-1)+1$. In the constant extension $\mathbb F_{p^\ell}$ choose an $\mathbb F_p$-basis beginning with $1,\beta$. Denote its norm form by $N_\ell$. Its coefficients are computable over $\mathbb F_p$, for example by the determinant of multiplication on this basis after finding an irreducible polynomial of degree $\ell$. For $e\in O$ and $s=(s_0,\ldots,s_{\ell-1})\in O^\ell$ define
\[
 P(e,s)=N_\ell(s_0,e,0,\dots,0)+\sum_{j=1}^{\ell-1}t^j s_j^\ell .
\]
If $(s_0,e)\ne(0,0)$, the norm term has valuation $\ell\min(v(s_0),v(e))$. After division by the appropriate power of $t$, its residue is the norm of a nonzero linear combination of $1,\beta$ over $\mathbb F_p$. The other nonzero terms have valuations $j\bmod\ell$, so all nonzero terms have different valuation classes. In particular
\[
 P(e,s)=0\quad\Longleftrightarrow\quad e=0,\ s=0 .
\]
At $e=0$ the first term becomes $s_0^\ell$. Every unit of $O$ is an $\ell$th power: the $\ell$th power map permutes $\mathbb F_p^\times$ and the derivative at a nonzero residue root is a unit. For any nonzero target $z\in O$, write $v(z)=\ell m+j$ with $0\le j<\ell$ and take only $s_j$ nonzero, of value $m$, with the required unit part. Zero is attained as well. Hence $P(0,O^\ell)=O$, including for $p=2$.

Now consider the polynomial map
\[
       (u,Y,s)\ \longmapsto\ (u,P(E(u,Y),s)).
\]
If every $u$ has a zero of $E$, choose such a $Y$ and the last coordinate ranges over all of $O$. Conversely coverage includes the target $(u,0)$ and the zero criterion forces $E(u,Y)=0$. This is an equivalence about each individual fiber.

Choose $Q=p^m\ge a+1$ and append $Q-a-1$ independent identity coordinates to the output and domain. Apply the scalar polynomial
\[
        (z_0,\ldots,z_{Q-1})\ \longmapsto\
                         \sum_{i=0}^{Q-1}t^i z_i^Q .
\]
It is a bijection $O^Q\to O$: the series in each slot gives the digits at exponents congruent to its index modulo $Q$, and every series has a unique such grouping. The composition is one integral polynomial $g$ in all domain variables. Its surjectivity is equivalent to coverage before packing, hence to the original sentence.

## A polynomial linear in one input

The packing step can yield a polynomial with every derivative zero. There is a uniform refinement of the output format. For any scalar $g$ as above, take new variables $Z_1,\ldots,Z_{p-1},W$, and put
\[
 S(Z)=\sum_{i=1}^{p-1}t^i Z_i^p,\qquad
 H(X,Z,W)=g(X)^p+(1+tW)S(Z).
\]
If $g(O^b)=O$, take $W=0$ and use the $p$-digit decomposition of any target to obtain a preimage under $H$. Conversely, if $b^p\in O^p$ is an output of $H$, the difference $(b-g(X))^p$ equals $(1+tW)S(Z)$. For integral $W$ the multiplier is a unit. For integral $Z$ with any nonzero coordinate, $v(S(Z))$ lies in one of the nonzero residue classes modulo $p$. Equality is therefore impossible unless $Z=0$ and $g(X)=b$. It follows that $H$ covers $O$ if and only if $g$ does, and it even suffices that its image contain $O^p$.

The derivative in $W$ is $tS(Z)$, so $H$ is linear in $W$ and defines a smooth morphism on the dense open $S\ne0$. In fact one can recover $W$ there from the output and the other coordinates by division by $tS$. On integral $K$-points the critical locus is exactly $Z=0$. A nonempty fiber over $O\setminus O^p$ thus has a smooth witness; the encoding of the original question survives in the fibers over $p$th powers. The statement is smoothness on an open of the source. It allows singular points in the fibers.

## Reverse reduction

Given any such $g$, use the finite-ring sentence $\forall z\,\exists Z_1,\ldots,Z_b\ (g(Z)=z)$. Surjectivity on $O$ gives surjectivity on every quotient by lifting targets. Conversely fix $z\in O$. Quotient surjectivity at all depths gives nested nonempty closed subsets of $O^b$ defined by $g(Z)\equiv z\bmod t^n$. Compactness gives a common point and separatedness gives exact equality. This proves the reverse implication with no bound on the first failing depth. The equivalence does not decide the surjectivity problem or address longer quantifier alternations.

## Limits on extending additive separation by bounded-degree digit tests

The same polynomial $P$ tests how far one could extend linear separation of additive images. Keep its format fixed and specialize $e=t^N$, $N\ge1$. Its image misses zero and contains every $y\in O$ with $v(y)<\ell N$. In fact the norm term always has value at most $\ell N$ and its valuation class is distinct from that of every other nonzero summand, so the image misses the entire ball $t^{\ell N+1}O$.

To see the inclusion, if $v(y)\equiv j\pmod\ell$ with $1\le j<\ell$, set $s_0=0$. The fixed norm term then has value $\ell N$. The difference has the original value class $j$ and is attainable with the one slot $t^j s_j^\ell$. If $v(y)=\ell k<\ell N$, take the other slots zero and put $s_0=t^k u$. The equation for $u$ reduces to
$$
               N_\ell(u,t^{N-k},0,\ldots)=y/t^{\ell k}.
$$
Its reduction is an $\ell$th-power equation on residue units with nonzero derivative. Hensel supplies the required unit.

In particular on the $D=\ell N$ dimensional $\mathbb F_p$-space of polynomials of degree less than $D$ in $t$, the image contains every nonzero element and misses the origin. Any bounded list of $\mathbb F_p$-linear observations separating zero from this image must have rank at least $D$, even if the observations depend on $N$ and the final test is an arbitrary function of them. Otherwise a nonzero kernel vector gives identical observations. If a polynomial in any number of scalar linear observations vanishes on the image and is nonzero at zero, its total degree must be at least $(p-1)D$. Indeed restrict to this subspace, substitute ordinary digit coordinates and reduce each exponent using $x_i^p=x_i$. Reduction cannot increase total degree, and the unique polynomial with each variable degree below $p$ representing this restricted function is a nonzero multiple of $\prod_{i=1}^D(1-x_i^{p-1})$. Uniqueness follows variable by variable over $\mathbb F_p$.

This lower bound includes constant-coefficient readings of $hy$ with arbitrary field weights $h$. The original anisotropic norm and valuation classes still certify the omitted zero in fixed format. The argument restricts an extension of additive duality by bounded collections of linear readings or bounded ordinary digit-polynomial degree. It gives no bound for certificates using valuations or nonlinear field operations.
