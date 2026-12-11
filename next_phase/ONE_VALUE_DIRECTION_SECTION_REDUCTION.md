# Adding one rational value direction at a time

> **Subsequent result.** The one-direction intermediate field can fail two-variable extremality in a nonconvex elementary Laurent pair. The algebraic Hahn intermediate field over the standard constants also fails it. [Counterexample](ONE_VALUE_DIRECTION_EXTREMALITY_COUNTEREXAMPLE.md) · [Review and scope](ONE_DIRECTION_COUNTEREXAMPLE_REVIEW.md)


The [nonconvex embedding problem](IMMEDIATE_TRANSFER_ENDGAME.md) asks how to use an immediate-transfer theorem when the upper field introduces values between lower ones. The intermediate-field strategy requires an intermediate field with the full upper value group that still satisfies the lower hypotheses of that theorem. We reduce **preservation of the lower hypotheses** to a single rational value direction, for defectlessness, extremality, and more generally the axioms specified below. The one-direction preservation assertion itself remains open.

Work with a henselian defectless lower field $K$ inside a henselian upper field $E$ in characteristic $p$, with common residue $\mathbb F_p$, common $p$-basis $t$, and fine value groups that are $\mathbb Z$-groups with the same least positive value $v(t)=1$. Retain any additional ambient hypotheses of the particular immediate-transfer theorem. We may pass to a countably saturated elementary extension of the pair when testing a first-order counterexample. The construction needs no global multiplicative section.

## The intermediate fields

Write $V=vE/vK$ as an **abelian group**. It is a rational vector space. The inclusion of the two value groups is pure by division with standard remainder, and every value equals $n\delta+j$ with $0\le j<n$, which gives divisibility of the quotient. Choose a basis of $V$, with representatives $\gamma_i$ in $vE$.

For each $i$ choose $u_i$ of value $\gamma_i$ together with $z_{i,n}$ satisfying
$$
 u_i=t^{j_{i,n}}z_{i,n}^{n!},\qquad
 z_{i,n}=t^{(j_{i,n+1}-j_{i,n})/n!}z_{i,n+1}^{n+1},
$$
where $j_{i,n}$ is the standard remainder of $\gamma_i$ modulo $n!$. Every finite part is solved by taking an element of value $(\gamma_i-j_{i,N})/N!$ at its largest level (enlarge $N$ as necessary) and working backwards. Saturation realizes the countable system for each $i$ separately. Different indices have no compatibility conditions.

For a set $S$ of indices put $K_S$ equal to the relative algebraic closure of $K(u_i:i\in S)$ inside $E$. Then:

1. $K_\varnothing=K$. Indeed any finite algebraic subextension of $E/K$ has trivial residue and value indices by residue equality and group purity, so defectlessness of $K$ forces degree one.
2. $vK_S$ is **exactly** the inverse image of $\operatorname{span}_{\mathbb Q}(\gamma_i+vK:i\in S)$ in $vE$. In the rational function field the terms of any polynomial in the $u_i$ have distinct values, hence its value group is $vK+\sum_{i\in S}\mathbb Z\gamma_i$. Algebraic extension adds only torsion modulo this group. For the converse write $N!\delta=\alpha+\sum m_i\gamma_i$ with $\alpha\in vK$ and finite support in $S$. Then $\delta-\sum m_i v(z_{i,N})=(\alpha+\sum m_i j_{i,N})/N!$ belongs to $vK$ by purity, and all the $z_{i,N}$ belong to $K_S$. In particular each $vK_S$ is a $\mathbb Z$-group, and $vK_T/vK_S$ is torsion-free for $S\subset T$.
3. Every $K_S$ is henselian, has residue $\mathbb F_p$ and has $p$-basis $t$. Henselianity follows by relative algebraic closure in $E$. For the last assertion first take $C=K(z_{i,n}:i\in S,n\ge1)$. We have $C=C^p(t)$: each generator $z_{i,n}$ is a power of $t$ times a $p$-th power from a sufficiently late factorial level. The valuation of $t$ ensures $t\notin E^p$. Hence $C^{1/p}=C(t^{1/p})$ is linearly disjoint from $E$ over $C$, so $K_S/C$ is separable algebraic and retains the same $p$-basis.
4. The fields form a directed union over their finite subsets, because any algebraic equation uses finitely many coefficients. At a successor, $K_{S\cup\{i\}}$ is precisely the relative algebraic closure of $K_S(u_i)$ inside the **same** $E$. At the full union $M$ the extension $E/M$ is immediate.

## Which properties pass through the union

Whenever $K_S$ is defectless it is existentially closed as a valued field in every $K_T$ above it, including the full union. To see this, enlarge any given finite tuple from $K_T$ by the finitely many $u_j$ from $T\setminus S$ needed to make it algebraic over $K_S(u_j:j\in J)$. The enlarged generated field has transcendence degree $|J|$, exactly accounted for by independent new values. Its residue is unchanged. The value group of $K_S$ is existentially closed in its intermediate value group because $vK_S\preceq vE$ by Presburger quantifier elimination. Apply [existential AKE without transcendence defect](KUHLMANN_REDUCTION.md) over the henselian defectless base $K_S$. In particular $K\preceq_\exists M$ **without** any preservation hypothesis. This argument applies to a finite test on the intermediate field. A general upper witness may be transcendental over it.

Suppose every finite stage is defectless. Then $M$ is defectless. For a finite extension $L/M$ fix a basis including $1$ and descend its multiplication table to a finite stage $B$. The $B$-span of that basis is a field $L_B$ of the same degree $d$: it is a finite dimensional subalgebra of a field and has no zero divisors. For a prolongation of the valuation, $vL_B/vB$ injects into $vL/vM$ because $vM/vB$ is torsion-free. Its residue degree is also retained since $Bv=Mv$. Thus $d=e_B f_B\le ef\le d$ by the fundamental inequality. This step uses purity of the stages; an arbitrary union of defectless fields can fail it.

Suppose in addition each finite stage satisfies a lower axiom of form $\forall a\,\exists b\,\forall d\,\theta(a,b,d)$ with quantifier-free matrix in the valued-field language. Then $M$ satisfies it. Given $a$, choose a stage $B$ containing it and take its witness $b$ there. A violation at $(a,b)$ in $M$ would reflect to $B$ by the existential closure just proved. Fine extremality on integral boxes has this form: $b$ is a maximizing tuple and $d$ ranges over competing tuples. The same argument works for schemes, one instance at a time. For stronger lower axioms their preservation requires its own proof; model completeness of the field theory cannot be assumed at this step.

## Consequence and outstanding test

For a lower class given by the structural hypotheses above, defectlessness and such a scheme, it suffices to prove this successor statement:

> Let $B$ in that class be relatively algebraically closed in the admissible ambient $E$. Take a new value rationally independent over $vB$ and a representative $u$ admitting the coherent roots after multiplication by powers of $t$ described above. The relative algebraic closure of $B(u)$ inside $E$ again belongs to the lower class.

Induction on **finite** subsets gives the lower class at every finite stage. The union argument gives it on $M$. If a separate immediate-transfer theorem is available for that lower class and the ambient upper hypotheses, it gives $M\preceq_\exists E$; composition with $K\preceq_\exists M$ gives the desired transfer over $K$. Conversely, if preservation of this class fails at the full union in this construction, some finite stage fails, and a smallest failing finite stage has a successful predecessor one direction below. This is a localization of a failure of **this intermediate-field strategy**. It does not localize an arbitrary counterexample to decidability or bound the ranks of the original ambient pair.

A nonconvex cut is already allowed for this single added direction. The immediate data in $E$ over the intermediate field can still be arbitrarily complicated. Taking the relative closure **inside that actual upper field** and retaining the coherent roots matters; defectlessness of a rational henselization or of each finite root level alone does not prove the successor assertion. The [earlier audit](Q2B_M_DEFECTLESSNESS_AUDIT.md) treats special Hahn cases. A remaining concrete question is whether the one-direction field in the displayed statement can fail fine extremality, even when $B$ and $E$ have it.
