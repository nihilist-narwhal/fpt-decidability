# Partial constant readings can suffice for arithmetic

Work in $K=\mathbb F_p((t))$ with $O=\mathbb F_p[[t]]$ and $v(t)=1$. Write $C(r)$ for its constant Laurent coefficient. The graph of $C$ and the nonnegative value monoid are definable in the named valued field. We use the [constant coefficient test](FINITE_VALUATION_REPRESENTATIVES_AND_ARITHMETIC.md). All finite-dimensional linear algebra below is over $\mathbb F_p$. No resolution hypothesis is needed.

The sufficient arithmetic tests below use parameters that can change with the interval and the period. One test uses only positive indices prime to $p$ and compares reciprocals modulo $\wp(K)+O$, where $\wp(z)=z^p-z$. It tolerates disagreement on individual negative and constant coefficients. A definable normalization below shows that existence of such a producer is equivalent to the earlier precise-representative criterion. The per-period universal mark has separate, weaker requirements. We do not know an unconditional construction for either arithmetic test.

## A partially defined divisibility test

Fix a definable family $S(s;h)$ and an optional definable condition on the code $b\in O$ and parameters. At $n>0$, mark $n$ if its fiber is nonempty and **every** reading is $1$. In reciprocal variables this is the first-order bilinear-character test
$$
 \begin{aligned}
 M(n;h,b)\ \Longleftrightarrow\ &
   \exists r\ne0\,[v(r)=-n\ \land\ S(1/r;h)]\\
 &{}\land\forall r\ne0\,[(v(r)=-n\ \land\ S(1/r;h))\ \Longrightarrow\ C(br)=1].
 \end{aligned}
$$
Mark $0$ unconditionally. For $a,d>0$ let $D(a,d)$ mean that there exist admissible $h,b$ marking $d$ such that each positive mark $j\le d$ has a marked predecessor $i$ with $i+a=j$. All level quantifiers range over the interpreted value monoid. Descending in the standard integers proves $D(a,d)\Rightarrow a\mid d$ without hypotheses on the other fibers, the code family, or success at other arguments. When $a\mid d$, acceptance requires precisely the positive multiples of $a$ through $d$ to be marked. No constancy condition is imposed on an unmarked fiber.

It suffices that $D(n,n(n+1))$ and $D(n+1,n(n+1))$ hold for every positive $n$. The least positive $d$ accepted at both periods then equals $n(n+1)$: soundness forces it to be a common multiple and the least one is accepted. Subtracting $n$ defines $n^2$, and polarization defines multiplication. Thus success here would interpret arithmetic and imply undecidability of the full theory. Each application of $D$ can choose its own parameters. The same proof of soundness works with steps of either $a$ or $2a$, a variant used below.

## Exact finite linear algebra

At a fixed endpoint $N$, the pairing $(b,r)\mapsto C(br)$ identifies $J=O/t^{N+1}O$ and $V=t^{-N}O/tO$ as dual spaces. For each nonempty level let $R_n\subseteq V$ be the reciprocal classes, choose $r_n\in R_n$, and put $W_n=\operatorname{span}(R_n-r_n)$. All readings at level $n$ are constant for a code $b$ exactly when $b\perp W_n$.

For a list of nonempty levels $I$, set $W=\sum_{n\in I}W_n$. If allowed codes form a linear subspace $L\subseteq J$, a prescribed vector $(c_n)_{n\in I}$ of stable readings is realizable **if and only if**
$$
 \sum_{n\in I}a_n r_n\in W+L^\perp
       \quad\Longrightarrow\quad \sum_{n\in I}a_n c_n=0
       \qquad(a_n\in\mathbb F_p).
$$
Indeed the eligible codes form $L\cap W^\perp$, dual to $V/(W+L^\perp)$. A prescribed functional on the images of the rows extends exactly when these relations hold. For an arbitrary nonlinear code set, one must also intersect the resulting affine solution space with the actual code set. Its linear span alone need not supply a solution.

When $I=[0,N]$ and $L=J$, the chosen rows form a basis because $r_n$ has leading pole $n$. The rank of the stable reading vectors is then $N+1-\dim W$. Even asking the *same fibers* to encode stable literal $0/1$ multiples masks for every period $1,\ldots,N$ and one period $>N$ forces $W=0$. On the positive levels the divisibility matrix is unit triangular in numerical order, and the last mask supplies the singleton at $0$. This argument concerns literal readings, including $0$ off the mask; it does not apply to the partial marker above.

More generally, the codes universally marked at a nonempty level $n$ form $H_n=\{b:b\perp W_n,\ C(br_n)=1\}$. Exactly the positive levels $I$ are marked iff the code lies in the intersection of the $H_n$ for $n\in I$ and outside the union of the other $H_n$; set $H_n=\varnothing$ for empty fibers. This is an exact test even for nonlinear sparse code sets. For a linear code space the sizes of all intersections follow from the displayed relations, and inclusion-exclusion tests the final union. The distinction matters over a finite field, where finitely many proper affine subspaces may cover a space.

## How much precision full balls require

Suppose the fibers through $d$ are nonempty full balls $s_n+t^{n+e_n}O$, with $v(s_n)=n$ and integers $e_n\ge1$. Inversion sends such a ball onto $s_n^{-1}+t^{-n+e_n}O$. Thus a code $b\ne0$ yields a constant reading at $n$ exactly if $v(b)>n-e_n$.

For $a\mid d$, with unrestricted integral codes, the single-step marker can encode precisely the positive multiples of $a$ **iff**
$$
 e_n>n-a\qquad\text{at every }n=a,2a,\ldots,d.
$$
The mark at $a$ requires $v(b)\le a$; the constancy condition gives necessity at each marked level. Conversely set the digits below $a$ to zero and choose each successive digit through $d$ so that its center reads $1$ at multiples and $0$ elsewhere. The coefficient on the new digit is nonzero. This triangular choice gives $v(b)=a$, making the reading constant at all required marks. A center reading $0$ suffices on every other fiber. Depths at the other levels impose no conditions. This establishes sharpness for full balls without producing a definable family of them. For a fixed $\eta>0$, allowing only depths $e_d\le(1-\eta)d$ at the endpoint rules out this scheme whenever $d/a\ge1/\eta$.

## A definable sparse code space and an Artin–Schreier criterion

Write $\lambda_0$ for the zeroth $t$-Cartier component, defined by $z=\sum_{i=0}^{p-1}t^i\lambda_i(z)^p$. Consider the definable subspace
$$
 U=\{b\in tO:\lambda_0(b)=b\}.
$$
Its positive digits satisfy $b_{pn}=b_n$ for every $n$, with arbitrary independent $b_e$ for $p\nmid e$. In particular its annihilator under $C(br)$ is **exactly** $\wp(K)+O$. Indeed the positive and constant terms of $r$ never contribute. For each $e>0$ prime to $p$, its negative terms at $-ep^j$ contribute $b_e\sum_{j\ge0}r_{-ep^j}$, a finite sum. Each orbit sum must vanish independently. Conversely, modulo $\wp(K)$ each negative monomial with prime-field coefficient reduces to that same coefficient times $t^{-e}$, so vanishing of all orbit sums puts $r$ in $\wp(K)+O$. Equivalently $C(bx^p)=C(\lambda_0(b)x)$ expresses the annihilation of $\wp(K)$ directly.

Here is a sufficient condition on one fixed formula $S(s;h)$. Suppose arbitrarily large $N$ admit $h$ such that at every positive $n\le N$ prime to $p$ the fiber is nonempty and
$$
 v(s)=v(s')=n,\quad S(s;h),S(s';h)
 \quad\Longrightarrow\quad
 \exists x\in K\ \exists z\in O:\quad 1/s-1/s'=\wp(x)+z .
$$
This certificate is first-order. It imposes no condition at $p$-divisible indices and compares no choices at different indices. The choices on a good interval need not give the monomial classes. For $p\nmid n$, the row of any inverse in that fiber, reduced modulo $\wp(K)+O$, has a nonzero coefficient at the pole $n$ and only smaller prime-to-$p$ poles otherwise. Indeed a larger pole $p^j n$ cannot occur, since the initial pole is $n$. Ordered by the prime-to-$p$ indices, these rows are triangular. Therefore one $b\in U$ can prescribe any finite collection of readings on those levels; the certificate makes the readings independent of the choice within each fiber.

Use the mark $M$ only on positive $n$ prime to $p$, with $b\in U$, and mark $0$ as before. Permit predecessor steps $a$ or $2a$. For $a,d$ prime to $p$ with $a\mid d$, prescribe reading $1$ at the prime-to-$p$ multiples of $a$ through $d$ and $0$ at the other tested indices. No two consecutive positive multiples of $a$ are both divisible by $p$, so every retained mark has a permitted predecessor. Soundness holds even with arbitrary parameters. To recover squares, put $a=pn+1$ and $a'=a+p$. Then $\gcd(a,a')=1$, both are prime to $p$, and $d=aa'$ is also prime to $p$. The least positive $d$ accepted at both periods therefore equals
$$
 (pn+1)(pn+p+1)=p^2n^2+p(p+2)n+(p+1).
$$
Subtracting the fixed linear terms and dividing by the fixed integer $p^2$ defines $n^2$ in the additive monoid. This proves the arithmetic implication under this certificate.

Reciprocal classes in this criterion really can be much rougher. For a prime-to-$p$ pole $n>p$, start with $t^{-n}$ and add $\wp(t^{-\lfloor n/p\rfloor})$. The pole stays $n$ but the change in the reciprocal has negative value $-p\lfloor n/p\rfloor$. All $U$-readings agree. This illustrates the precision saving; the proof does not give a fixed formula naming these classes uniformly for unbounded $n$.

**Definable normalization recovers precise representatives.** Put $W'=\sum_{i=1}^{p-1}t^iK^p$. Every class of $K/(\wp(K)+O)$ has a representative in $W'$ by the finite negative-monomial reduction above. If two such representatives differ, their difference lies in $W'\cap(\wp(K)+O)\subset tO$. Indeed every negative leading value in $W'$ is prime to $p$, whereas any element of $\wp(K)+O$ with negative value has value divisible by $p$. The constant coefficient in $W'$ is zero as well. Reduction to $W'$ preserves a prime-to-$p$ leading pole $n$, by the triangular calculation above.

Thus from each occupied prime-to-$p$ level one can take **all** $r\in W'$ congruent to a reciprocal in that fiber modulo $\wp(K)+O$, and use their inverses $s'=1/r$. This is a definable relation. Any two outputs at a common level $k$ differ by an element of value $>2k$. Restrict to $k=pn+1$. The output Cartier component $\lambda_1(s')$ has value $n$ since its term alone has the least value at $s'$. For two different $s',s''$ at this same level, every nonzero component of their difference has value at least $v(s'-s'')>2(pn+1)$. In particular
$$
 1+p\,v(\lambda_1(s')-\lambda_1(s''))>2(pn+1)
 \quad\Longrightarrow\quad v(\lambda_1(s')-\lambda_1(s''))\ge 2n+1
$$
when that difference is nonzero. This also works for $p=2$ and $n=0$. The procedure produces the original precise representatives on an interval of length growing with $N$. Conversely the original criterion implies the Artin–Schreier criterion by restriction and $\mathfrak m\subseteq\wp(K)+O$. Thus allowing rough representatives modulo this **whole** sparse code space gives an equivalent producer-existence criterion. The argument uses constancy at *each* prime-to-$p$ level for *all* $b\in U$ and does not normalize a family on which just one selected code is constant at selected marks.

For comparison, the simpler sparse code class $b=t^i c^q$ with $c\in O$, fixed $q=p^e$ and $0\le i<q$, recovers the earlier precision problem on its own residue class. In the $q$-Cartier expansion $1/s=\sum_{j<q}t^j r_j^q$, put $R_0=r_0$ and $R_i=t r_{q-i}$ for $i>0$. Then $C(b/s)=C(c R_i)$. At $v(s)=qk+i$, the term with index $-i\bmod q$ has least value, giving $v(R_i)=-k$. Constancy for every $c\in O$ is equivalent to the projected $R_i$ agreeing modulo $tO$. Their inverses form definable representatives at level $k$ agreeing beyond $2k$. The subspace $U$ instead ties together unbounded Frobenius orbits.

## Quantifier-free fibers cannot supply these partial markers

Let $S(s;h)$ be quantifier-free in polynomial equality and valuation comparisons. Let $D$ bound the sum of the degrees in $s$ of all polynomials in its atoms, including differences for equalities. For any fixed parameters, outside at most $D$ nonzero-root valuations in a valued algebraic closure, each fiber is empty or the whole shell. This follows from factoring and the ultrametric inequality; identically zero specialized polynomials do not enter the count.

For $0\ne b\in O$ set $k=v(b)$. A whole shell of value $n<k$ reads $0$. For $n>k$ the readings range over $\mathbb F_p$: in $1/s=t^{-n}(c_0+c_1t+\cdots)$ keep $c_0\ne0$ fixed and vary $c_{n-k}$, whose coefficient in the reading is nonzero. Hence at most one whole shell, $n=k$, can be universally marked $1$. The zero code marks no positive level. For all parameters there are at most $D+1$ positive universal marks, even with arbitrary definable restrictions on the codes. A single-step chain then forces $d/a\le D+1$, and even the two-step version forces $d/a\le2(D+1)$. Neither can supply the required products for unbounded $n$.

This exclusion does not cover quantified field projections or show that any definable family supplies the Artin–Schreier classes. A new positive construction for those classes would imply undecidability; the duality and full-ball bounds alone do not decide the Laurent theory.
