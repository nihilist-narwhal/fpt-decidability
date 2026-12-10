# Where the dimension argument can break

> **Follow-up.** The unmarked certificate and the one-missing-direction surface criterion now have dedicated proof drafts. [Unmarked curves](UNMARKED_CURVE_CERTIFICATE.md) · [Coarse defectless projections](ONE_MISSING_DIRECTION.md) · [Infinite residue tower](INSEPARABLE_VISIBLE_PARAMETER_TOWER.md)

Research checkpoint, 10 December 2026. Assume full resolution of singularities as in the project. The examples below concern steps proposed *after* that input. Write K₀ = F_p((t)). An immediate extension preserves the value group and residue field. The fine valuation has v(t)=1.

| Question tested | Outcome |
|---|---|
| Can we freeze a parameter and solve its curve in an algebraic immediate extension of the intermediate field? | False, even for a smooth conic in characteristic two. The total space in the example is rational. |
| Does the lower curve-certificate proof already have the bounds it uses? | Its genus-one multiplicity bound is false. The bivariate reduction can bypass low genus. Effective certificates for the remaining curves still need proof. |
| Can a bad projection conceal a transfer failure when all independent parameters survive in the coarse residue field? | No under the target base hypotheses. Coarsened existential transfer handles this case in every dimension and degree (§4). |
| Can a fixed projection of a pointed surface always remove a coordinate just above the known degree bound? | False at degree p+1. A second center works for the same witness. |
| Must a useful certificate record the whole resolved fiber or a fixed number of coefficient digits? | Neither requirement works in general. A single equation or an existential witness can encode unbounded depth. |
| Would a solution for immediate surfaces finish the decision argument? | It would yield three-variable congruence transfer under the lower hypotheses. Arbitrary dimensions, other embeddings and effectiveness would still require proofs. |

## 1. An insoluble fiber on a rational total space

Take a nonprincipal ultrapower U of K₀ over the natural numbers. Coarsen its fine valuation by the convex subgroup of standard integers and call this valuation w. The induced discrete valuation on Uw has uniformizer t and residue F_p. Its expansion into t-digits embeds Uw into K₀ and carries every diagonal Laurent series to itself, so Uw = K₀. Choose a countable elementary submodel K of U containing t and s = [tⁿ]. Then w(s)>0 and k = Kw is countable. Pick diagonal fine units u,v with coarse residues λ,μ algebraically independent over k. Such units exist by uncountability, since a field of finite transcendence degree over a countable field is countable.

K(u,v)/K is fine immediate. For each polynomial in u,v, dividing by a coefficient of least coarse value leaves a nonzero residue polynomial at (λ,μ). This gives precisely the coarse values of K, including for quotients. At coarse value zero, the induced fine value is an ordinary integer, already supplied by powers of t, and the terminal residue is F_p. Let E = K(u,v)ʰ inside U, with henselization for the fine valuation. Define

$$
x=u^p+t v^p+s u(v^{p-1}+1),\qquad a=λ^p+tμ^p,\qquad H=K(x)^h.
$$

Here and below t also denotes its coarse residue. Since a is transcendental over k, K(x)w = k(a) by the same coefficient argument. The intermediate H is henselian, and E/H is fine immediate.

Over H consider the projective plane curve

$$
 A^p+tB^p+sA(B^{p-1}+T^{p-1})-xT^p=0.
$$

It has the E-point [u:v:1]. Its partial derivatives are s(B^{p−1}+T^{p−1}), −sAB^{p−2}, −sAT^{p−2}. At a geometric singularity B and T would both be nonzero (the simultaneous zero is excluded by the equation). Thus A=0, (B/T)^{p−1}=−1, and x=t(B/T)^p. This contradicts transcendence of x over K. A smooth plane curve of this degree is geometrically integral.

**There is no point over any algebraic fine immediate extension L/H**, including extensions outside E. Coarsen by the same convex subgroup. Lw is algebraic over k(a) because L/K(x) is algebraic. Its induced valuation again has group ℤ, uniformizer t, and residue F_p, so the t-digit embedding into K₀ agrees with the given embedding on k(a). Normalize prospective projective coordinates to have least w-value zero. They would give a nonzero reduced tuple with

$$
 \bar A^p+t\bar B^p=a\bar T^p.
$$

Since t is p-independent in K₀, the last coordinate is nonzero. Uniqueness of the t-basis expansion over K₀ᵖ then forces the ratios to be λ and μ. They cannot both be algebraic over k(a), which has transcendence degree one over k.

At p=2 this is a smooth conic, and at p=3 it is a smooth plane cubic. If x can move, the affine equation simply gives x as a polynomial in A and B. Thus the example defeats induction with x fixed while allowing joint specialization. K itself is an elementary model of the target. The intermediate H and the upper E are only asserted to be henselian immediate extensions of K. This distinction matters when testing the target theory.

## 2. A false multiplicity bound and a bypass for bivariate transfer

The Wave 46 proof uses a genus-only bound of six on the special-fiber multiplicities of a minimal regular genus-one model and proposes adding rational markings. Take k = F₂₉, the elliptic curve D given by y²=x³+x+7, its point P=(0,6) of order seven, and ζ=7 of order seven in k×. Over t=u⁷ let the cyclic group of order seven act on D × Spec k[[u]] by (Q,u) ↦ (Q+P,ζu). This free action has a finite étale quotient map to a regular proper model over k[[t]] (the source is projective and the constant group acts freely). The generic fiber becomes D after the cyclic field extension, hence is a smooth genus-one curve. Its special fiber is seven times the smooth curve D/⟨P⟩, as can be checked on the étale cover. The model is relatively minimal. A section would intersect the total special fiber with multiplicity one, impossible here. This disproves the bound and the general availability of auxiliary rational points. A bound that depends on the input polarization or markings is a different claim.

**The curve input needed by the bivariate reduction is narrower.** Let s≥1 be the number of congruences and n=2 the number of scalar coordinates (pad a shorter list if necessary). After the closed-ball step the transcendence degree is zero or one. In the first case defectlessness gives a base solution. In the second the construction in the linked proof produces a smooth complete-intersection curve in projective N-space, with N−1 equations of degrees dᵢ≥1. At least 2+s of these are integrality guards, each of degree ℓ≥2. Adjunction gives

$$
 2g-2=\left(\sum_i(d_i-1)-2\right)\prod_i d_i>0 .
$$

The case of an empty list of tests needs no transfer. Consequently, point transfer for these **unmarked complete-intersection curves of genus at least two**, from every relevant henselian immediate upper field over the fixed base, suffices for *all* bivariate congruences. The reverse implication in the hierarchy then recovers ordinary projective curve transfer, including low genus. This bypasses a faulty numerical input. It leaves the high-genus hypothesis conditional. [Construction and quantifiers](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md)

Even at fixed genus two, raw numerical types of minimal regular models are unbounded. Over F₅((t)) take n≥2 and

$$
 y^2=(x^2-t^n)(x^3+1).
$$

The generic quintic is separable. Its special fiber has one split node at the origin, elliptic normalization, and smooth infinity (use the odd-degree hyperelliptic chart). Formally divide y by the unit square root of 1+x³. The difference and sum with x give coordinates U,V and UV=−tⁿ. The minimal resolution inserts n−1 rational (−2)-curves and leaves no (−1)-curve. The contracted equation records the entire chain using one scalar. This family has a point at infinity. It tests the model bound alone.

The numerical argument for genus ≥2 also uses a fork ratio of at most one on a D-type tree. On D₅ give the trivalent vertex weight 6, its two short ends weights 3 and 5, and its long arm weights 4 and 2 in order from the fork. Twice the weight equals the sum of neighbors except at the end of weight 5, where the difference is 4. The internal maximum exceeds the only boundary weight. This invalidates that intermediate graph estimate without deciding the proposed global bound.

**Remaining certificate question.** For a fixed guarded input family, can one effectively bound a projective model receiving a map from the curve, together with local identities excluding an upper point at each rational reduction center, whenever the curve has no base point? A base point itself is the certificate in the other case. Properness sends any upper point to one of the centers. For a smooth projective curve a generic birational map to a proper target extends everywhere. This formulation requires no approximation of a prescribed point or marked divisor.

One local degree issue has a conditional repair. On a bounded flat affine model with equations Fᵢ, suppose a bounded polynomial P is t times a unit in the local ring at q. In the special fiber choose a polynomial H nonzero at q and Jᵢ with H̄P̄=Σ J̄ᵢF̄ᵢ, by membership in the localized ideal. Under uniform bounds on the presentation and P, there are only finitely many such input reductions over F_p, and polynomial search finds the witnesses for the soluble membership tests (or use effective ideal computations). Lift the coefficients and take C=(HP−ΣJᵢFᵢ)/t coefficientwise. In the flat local ring C is a unit, since C=H(P/t). This supplies tC=HP on the model with bounded degrees. Constructing the required models and local generators P uniformly is still an independent obligation. [Original certificate argument and correction](T3_AUDIT_AND_D2_FRONTIER.md)

## 3. The fixed-center projection bound breaks one degree later

Keep K,s,u,v,λ,μ from §1. In coordinates [Z:X:Y:T] take the degree-(p+1) surface

$$
 s^p X Z^p-s^p Z T^p-YT^p+s T X^p+sY^{p+1}=0.
$$

Its gradient is $( -s^pT^p,s^pZ^p,-T^p+sY^p,sX^p )$, so it is smooth. At T=1 put Z=u/s and X=v. Choose Y by solving

$$
 Y-sY^{p+1}=vu^p-s^{p-1}u+sv^p .
$$

At the right-hand side as trial root the derivative is a fine unit and the error has positive coarse value. Hensel gives the root in E with coarse residue μλᵖ (the correction has positive coarse value).

From P=[1:0:0:0] the projection retains v,Y. Their coarse residues μ and μλᵖ are independent over k, so the residue field of K(v,Y) for w is k(μ,λᵖ). Its **fine** henselization H has w-residue separable algebraic over that field. Indeed take a strict henselization for w inside a compatible algebraic closure, and extend the induced residue valuation. Its residue field for w is separably closed, hence henselian for the induced valuation. The composite is henselian and contains the fine henselization by its universal property.

Writing W=sZ, the equation over H is

$$
 vW^p-s^{p-1}W-Y+sv^p+sY^{p+1}=0.
$$

Every root has coarse value zero by comparing the terms of least value. Its residue must satisfy $\bar W^p=\lambda^p$, whose unique root is purely inseparable of degree p over k(μ,λᵖ). Hence the original W is outside H. It lies in the immediate extension E, and its degree over henselian H is a power of p by the defect formula. The polynomial bounds that degree by p. This gives local degree exactly p, despite a rational center and a smooth surface.

From Q=[0:1:0:0] retain u,Y. For X the equation is now

$$
 sX^p+u^pX-Y-s^{p-1}u+sY^{p+1}=0.
$$

The trial value Y/uᵖ has positive-coarse-value error and derivative uᵖ a fine unit. Its difference from the original v also has positive coarse value. Hensel uniqueness thus gives v in K(u,Y)ʰ. **One center fails and a second works at exactly the same point.** The [degree-at-most-p argument](HEIGHT_ONE_ADDITIVE_SURFACES.md) cannot simply be applied at degree p+1 with an arbitrary center. A counterexample to the adaptive strategy would have to survive changes of coordinates or center and, for a counterexample to existential transfer, also exclude alternative base witnesses.

## 4. A positive result in every dimension when the coarse residue sees all parameters

Let (K,v) be henselian defectless of characteristic p, with p-basis t, residue F_p, and a ℤ-group of values with least positive element v(t)=1. Let E/K be fine immediate and let w be the coarsening by the convex subgroup ℤ. For a finite witness tuple b put F=K(b). Suppose

$$
 \operatorname{trdeg}(Fw/Kw)=\operatorname{trdeg}(F/K).
$$

**Every existential condition over K whose quantifier-free matrix is witnessed by b in the one-sorted valued-field language already has a witness in K.** There is no dimension or degree bound, and this case needs no curve certificates. This applies the no-transcendence-defect AKE theorem to the *coarser* valuation. The passage back to the fine language is important for coupled congruences. [AKE theorem and source reference](KUHLMANN_REDUCTION.md) · [Earlier curve case](PURE_A1A2_CURVES_AND_M_EXTREMALITY.md)

1. Coarsening preserves henselianity and defectlessness of K. Indeed on each finite extension the fine ramification index is the product of the coarse and induced indices. Combining fine defectlessness with the fundamental inequalities for these two valuations forces equality for each. The induced valuation on k=Kw is henselian discrete with uniformizer t and residue F_p. Its completion is F_p((t)). The induced residues of every fine immediate extension embed compatibly in this same completion by their t-expansions.
2. The field k has p-basis t. For a coarse unit B write $B=\sum_{i=0}^{p-1}t^i B_i^p$ in K. Divide by the pth power of a coefficient of least coarse value. The surviving residue terms cannot cancel, since t is p-independent in F_p((t)). Thus the least coarse value of the coefficients is zero, and reduction supplies the expansion in k. Independence follows in the same completion.
3. The pure field k is existentially closed in every intermediate field of its completion. To see the assertion here, each finitely generated subfield of the completion over k is separably generated, by the p-basis criterion from step 2. Choose a separating basis and a finite separable primitive element. Present the latter by a simple polynomial root after clearing denominators. Approximate the basis and the root by elements of k, which is dense. The derivative and any finitely many required denominators or nonvanishing tests remain nonzero. Approximation can make the residual error arbitrarily small, so Hensel corrects the root in k while keeping those tests nonzero. Rational expressions in this presentation specialize a witness for any original existential ring condition. In transcendence degree zero the same simple-root argument applies directly.
4. Pass to the fine henselization of E if necessary. In a henselian field with this value group choose ℓ=2 for odd p and ℓ=3 for p=2. The fine integrality predicate on z is equivalent to the existential ring condition $Y^\ell=1+tz^\ell$. Integral z gives a root near 1. For negative value the right side has value $1+\ell v(z)$, outside $\ell vE$. Nonintegrality is expressed by $z\ne0$ and integrality of $1/(tz)$. Thus for the finitely many tests at b one can append finitely many algebraic guard roots, obtaining F′/F finite in the fine immediate upper field. All true literals in a satisfied disjunct of the original formula now have an existential ring witness. This translation applies to divisibility tests by splitting off zero denominators.
5. The value groups of (F′,w) and (K,w) agree, and F′w/Fw is algebraic. Hence the displayed equality is precisely absence of transcendence defect for this finitely generated coarsened extension. The residue-field existential condition follows from step 3, and the value-group condition follows from equality. Kuhlmann's AKE existential theorem for extensions without transcendence defect of henselian defectless bases gives $(K,w)\preceq_\exists(F',w)$. Apply it to the ring witness of step 4. The same guard equivalences decode the fine valuation tests in K.

In §3 the witness field is generated by u,v and an algebraic Y over K(u,v). The residues λ,μ are algebraically independent. Thus **the entire witness, with any finite set of fine-valuation conditions over K, transfers** despite the defective projection. The same applies to the total affine witness in §1 when x is allowed to vary. On a surface with a transcendence-degree-two witness, an obstruction to fine immediate transfer must therefore have coarse residue transcendence degree **zero or one**. In the zero case Fw=k, since k is relatively algebraically closed in its completion by steps 2–3. In the rank-one case one independent residue survives and one dimension disappears. For other dimensions the surviving test is the same strict dimension drop. Having fewer independent residues is a necessary condition for failure in this setting; it does not produce a failure.

## 5. Alternative ways to recognize an empty variety

Over K₀ in characteristic two consider $C_a:X^2+XY+aY^2=tZ^2$. Every point has Y nonzero by the parity of v(t). Dividing by Y² shows that the curve has a point exactly when $a$ belongs to $\wp(K₀)+tK₀^2$, where $\wp(b)=b^2+b$. This additive group consists of Laurent series with zero constant coefficient. Negative even leading terms are removed by an Artin–Schreier subtraction, and odd terms by a square times t. After finitely many negative terms, Hensel solves the positive part. Conversely both summands have zero constant term. So **emptiness itself** has the bounded existential certificate $a+1=b^2+b+tc^2$. For $a=(t^{-2}+t^{-1})^{2^m}$ and $a+1$ the outcomes differ for every m, even though their leading terms coincide arbitrarily far below valuation zero.

Even uniform truncation of *integral* coefficients can fail. Let N(X,Y)=X²+XY+Y², the unramified quadratic norm. The conics N(X,Y)=$t^{2m}Z^2$ and N(X,Y)=$t^{2m+1}Z^2$ have coefficients equal modulo any preassigned power of t once m is large enough. The first has a point and the second is empty, since every nonzero norm has even value. Unbounded depth by itself therefore gives a poor test for failure of an existential approach.

A single nonsplit Brauer class also has a limitation. Over F₂ take the smooth projective normalization of

$$
 y^2+y=1+\frac{x^2+x}{(x^2+x+1)^3}.
$$

The two geometric poles of order three give a geometrically integral Artin–Schreier cover of genus three by the different formula. Above each rational x=0,1,∞ the right side is 1 and no F₂-point exists. The constant lift to F₂((t)) has no rational point by proper reduction. Yet it has points over both constant extensions of degrees two and three. For degree two take x=0; for degree three take x=α, y=α² where α³=α+1. Any base Brauer class that vanished at both extensions would be killed by both 2 and 3 by restriction–corestriction and would be zero. This rules out a universal obstruction by mapping every empty variety to a nonsplit Brauer–Severi variety. Here reduction itself certifies emptiness.

## 6. What would change the outlook

1. **Secure the base.** Prove effective point-or-exclusion certificates for the specific complete intersections of §2, or exhibit one fixed guarded family defeating the proposed contracted models. The examples above eliminate the need to fix genus one for this application and eliminate raw model size as a reliable test.
2. **Attack joint specialization on a wild surface.** Restrict the search to witnesses with coarse residue transcendence degree zero or one. Seek a witness for which every permissible two-parameter projection has a nontrivial immediate extension. Alternatively, find an invariant that decreases under a change of parameters until a henselian chart works. Either outcome would distinguish the surviving strategy from the fixed-fiber argument refuted in §1. The example in §3 is a calibration case for any proposed invariant. Even failure of all projections would leave open other ways of finding a base point.
3. **Preserve the quantifiers through the endgame.** The [projective hierarchy](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) relates n-variable congruences to point transfer through dimension n−1 **for every relevant immediate upper field over the fixed base**. It supplies no induction from dimension d to d+1. The decision route must also cover non-immediate model embeddings, including noncofinal value groups. Finally, a true recursively enumerable model-complete subtheory, together with the existential decision result under RoS, would give an algorithm: search for a provably equivalent existential sentence and apply that decision result. A semantic transfer assertion by itself supplies no such proof search. A bad intermediate field, a failure of a proposed axiom system, and a failure of model-completeness for actual models of the target have different consequences. Even the last would leave the possibility of a different decision procedure.

The [exact arithmetic checks](scripts/later_proof_stress_checks.py) cover the finite identities and example data. The arguments about valuations, quotients, resolution and effective uniformity stand or fall on their proofs.
