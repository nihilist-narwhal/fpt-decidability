# Coverage for families with geometric fiber dimension at most one

Fix $p$ and $K_0=\mathbb F_p((t))$ with the named uniformizer. For a polynomial family of finite type over $\mathbb F_p(t)$, let $R(c)$ assert the existence of a point in the specified locally closed fiber at $c$. Finite unions of charts are allowed. Write $D(c)$ for the condition that the geometric fibers of all these charts are empty or have dimension at most one. There is an effectively obtainable **existential formula** for $D(c)\wedge\neg R(c)$ over $K_0$, conditional on the project's proof draft for the bounded unmarked high-genus curve certificate. Under the standing resolution input, this decides whether all parameters in an existentially given domain satisfying $D$ have a point. The base may be noncompact and of arbitrary dimension. Fibers may be singular, reducible, nonreduced or affine.

There is also an arity version. If $R(c)$ has just two field witnesses in its quantifier-free valued-field presentation, the same argument gives an existential formula for $\neg R(c)$ with no dimension condition. The number of ring variables needed to express additional witnesses or to eliminate auxiliary language symbols must be accounted for when using this version.

## A recursive lower theory

In the one-sorted valued-field language with a valuation-ring predicate and $t$, let $T$ require characteristic $p$, henselianity, defectlessness, residue $\mathbb F_p$, a value group elementarily equivalent to $(\mathbb Z,+,<,0,1)$ with $1=v(t)$, and $p$-basis $\{t\}$. Adjoin the recursively enumerable point-or-exclusion axioms of the unmarked curve proof. These axioms are claimed true in $K_0$ on the strength of the project's geometric proof draft. They are applied to the lower model of any embedding. The stronger witness atlas for pointed curves is unnecessary here. [Bounded lower certificates](UNMARKED_CURVE_CERTIFICATE.md) · [Independent internal audit](UNMARKED_CURVE_SECOND_AUDIT.md)

Here is the effective axiom scheme for defectlessness. For each integer $n$ quantify over multiplication tables for degree-$n$ field extensions $B$ on an $n$-dimensional lower vector space, fixing a basis vector as the unit. Being a field is first-order on the table. The unique extended valuation is comparable on pairs of $B$-elements by the norm determinant on the table. Indeed $v(N_{B/K}u)=n v_B(u)$, with all conjugates carrying the same valuation by henselianity and each counted with its inseparability multiplicity. Require a lower vector-space basis $b_1,\dots,b_n$ with

\[
 v_B\Big(\sum_i a_i b_i\Big)=\min_i v_B(a_i b_i)
 \qquad\text{for all lower scalars }a_i .
\]

This is first-order using the norm comparisons, with zero assigned value infinity. If $n=ef$, a basis is obtained from representatives of the $e$ value cosets and lifts of a basis of the degree-$f$ residue extension. Conversely a valuation-independent family has at most $ef$ members. Group its elements by value coset, use lower scalars to equalize the values in each group, and use residue linear independence after division by a representative for that group. Together with the fundamental inequality this proves equivalence with defectlessness in each degree. The other elementary lower axioms are recursive by the Hensel scheme, Presburger axioms and the finite list of $p$-basis monomials. Value groups and residue fields are interpreted in the stated language.

## Why the complement transfers

The condition $D(c)$ is a geometric constructible predicate on coefficients. It is effective using parametric Gröbner bases and fiber dimension, on affine charts. Inequalities can be replaced by inverse coordinates without changing fiber dimensions. The resulting quantifier-free ring condition is preserved and reflected under field extensions.

Suppose $M\subset N$ are models of $T$, $c\in M$, and an upper tuple $y$ witnesses $R(c)$ when $D(c)$ holds. Then the field $M(y)$ has transcendence degree at most one over $M$. It is separably generated since the $p$-basis $t$ of $M$ stays $p$-independent in $N$. At degree one choose a separating transcendence generator $u$, then a primitive element $v$ of the finite separable remainder. Thus $M(y)=M(u,v)$. At transcendence degree zero a finite subextension is trivial by purity of $vM\subset vN$, equality of residues and defectlessness. In the two-witness version one may directly take $(u,v)$ to be the two witnesses, even when algebraically independent.

Under the lower curve input $M$ is existentially closed in $M(u,v)^h$ for every two upper scalars. Briefly, replace the second scalar for a given finite list of polynomial zero tests and value comparisons over $M(u)^h$ using the unequal-group scalar lemma. The replacement is algebraic over $M(u)^h$ with its group inside $vN$ and residue $\mathbb F_p$. Its transcendence degree over $M$ is at most one. In the immediate case the guarded bivariate theorem descends the finite diagram; in the remaining case the rational value rank and transcendence degree are both one, so existential AKE without transcendence defect applies. Compactness and henselization extend finite diagram descent to the indicated henselization. This is the two-scalar assertion already proved separately. [Two-scalar proof](TWO_CURVES_WITH_VALUE_GROUP_GROWTH.md) · [Immediate degree-one input](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) · [AKE input](KUHLMANN_REDUCTION.md)

The witness therefore descends to $M$. Equivalently $D(c)\wedge\neg R(c)$ is preserved under embeddings between all models of $T$. The relative Łoś–Tarski theorem gives an existential equivalent modulo $T$, with $c$ free. Enumerate existential formulas and proofs in $T$ of their universal equivalence with this particular input. Some proof appears. This needs no test for truth of arbitrary sentences of $K_0$. The two-witness claim uses precisely the same preservation argument with the dimension test omitted.

Existential valued-field formulas in this language translate into existential ring formulas on $K_0$ with $t$. For $\ell=2$ if $p$ is odd and $\ell=3$ otherwise, use $\exists z\ (z^\ell=1+tx^\ell)$ for $x\in\mathcal O$. At negative valuation the right-hand side has valuation $1+\ell v(x)$ outside $\ell\Gamma$, and at integral $x$ Hensel lifts the root $1$. For $v(x)<0$ assert $x y=1$ and $y/t\in\mathcal O$. For an existentially specified base domain $B$, failure of coverage over $B\cap D$ is now the existential sentence guessing $c$ with $B(c)$ and the guarded absence certificate. Apply the standing existential decision theorem. [Existential decision input and previously established bounded-variable results](../core_spine/LAUNCHPAD_AUDIT.md)

## An explicit high-genus cover for each smooth projective curve

There is a direct alternative to the proof search for smooth geometrically integral projective fibers of *any* genus. One high-genus cover of the input curve suffices simultaneously for all its rational points. In particular this addresses genus-one inputs independently of the withdrawn multiplicity estimate for genus-one models.

Fix a monic irreducible $h\in\mathbb F_p[w]$ of degree $d=4$, which is separable. For $s\in t\mathcal O_{K_0}\setminus\{0\}$ consider the cyclic cover of $\mathbb P^1$ with affine equation

\[
                         U^\ell=h(w)^\ell+s .
\]

For every finite $w\in K_0$ one has $v(h(w))\le0$. At integral $w$, the residue polynomial has no root in $\mathbb F_p$. At negative value its monic leading term dominates. Hence $1+s/h(w)^\ell$ has an $\ell$th root by Hensel. At infinity use $w^{-d}U$, whose reduced equation at infinity has root $1$. The cover surjects on all $\mathbb P^1(K_0)$.

Let $C\subset\mathbb P^n$ be smooth projective geometrically integral of degree $a$, genus $g$. Choose two linear forms $A,B$ giving a basepoint-free separating pencil $f=[A:B]$ of degree $a$. Such choices form a nonempty open in the space of pencils: a general codimension-two center misses the curve, and linear projections with nonzero differential exist at a geometric smooth point since the embedding separates tangents. The lower field is infinite. Choose $s$ avoiding the values $-h(\beta)^\ell$ at finite branch values $\beta$ of $f$ and at zeros of $h'$. This is a finite exclusion. All $\ell d$ zeros of $h(w)^\ell+s$ are then simple and have unramified fibers under $f$.

The pullback $C'$ has an explicit bounded projective presentation. In the coordinates of the degree-$d$ Veronese embedding of $C$, take its projective cone with one added coordinate $U$. Write $H_h(A,B)=B^dh(A/B)$, a linear form in those Veronese coordinates. Impose the one additional homogeneous equation

\[
                   U^\ell=H_h(A,B)^\ell+s(B^d)^\ell .
\]

The cone vertex is excluded by that equation. This gives a finite degree-$\ell$ cover of $C$. Its $\ell d a$ geometric branch points are simple zeros, each totally tamely ramified. Elsewhere it is étale, including above $B=0$. Thus $C'$ is smooth. A simple zero gives geometric irreducibility by Eisenstein in the function field of the geometric curve. Its projective degree is $\ell d a$ and tame Riemann–Hurwitz gives

\[
                    2g(C')-2=\ell(2g-2)+(\ell-1)\ell d a>0 .
\]

Every $C(K_0)$-point lifts to $C'(K_0)$, by the explicit $\mathbb P^1$-cover above. The projection gives the converse. For fixed input format the Veronese presentation, degree, ambient dimension and genus are effectively bounded. Thus existence of suitable $A,B,s$ and the bounded high-genus absence certificate of $C'$ is an existential test for absence on $C$. Basepoint-freeness and the required geometric smoothness, dimension and geometric integrality of the indicated cover can be checked through constructible conditions; the covering property on rational points already follows from $v(s)>0$ and the fixed $h$. This argument is specific to smooth projective curve inputs. The transfer proof gives the broader guarded fiber theorem above.

## Scope

The decision claim uses full resolution for the final existential decision procedure and the project's bounded curve proof draft for the lower theory. The earlier [finite-fiber certificate](FINITE_FIBER_ROOT_CERTIFICATES.md) gives a direct algebraic construction in relative dimension zero. The published bounded-variable existential decision results summarized in the [literature audit](../core_spine/LAUNCHPAD_AUDIT.md) concern existential sentences. Here a parameter block of arbitrary size ranges universally over a specified domain. No publication priority claim is made.

In relative dimension two a general separably generated witness field may require a separating pair **and** a primitive element. The two-scalar proof does not cover an arbitrary such extension. Resolution of one standard fiber by itself gives no uniform empty-fiber certificate across that frontier.
