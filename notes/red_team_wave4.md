# Wave-4 Adversarial Report (`red-team-w4`): Least-Valuation Reduction for $H$, the Kuhlmann (RP=EC) Barrier, a Pure-Ring $\exists_1\forall_1\exists_2$ Defect Sentence, and Where the $d=1$ Kill Shots Fail

**Target:** $\mathrm{Th}(\mathbb{F}_p((t)),t)$, fixed prime $p$. Notation: $K:=\mathbb{F}_p((t))$, $H:=K((s^{\mathbb{Q}}))\cong\mathbb{F}_p((t^{\mathbb{Q}\times_{\rm lex}\mathbb{Z}}))$, $v$ is the fine valuation ($\Gamma_H=\mathbb{Q}\times_{\rm lex}\mathbb{Z}$, $v(t)=(0,1)$), $v_c$ is the coarse $s$-adic valuation (residue field $K$), $K_2^{\rm Pui}=\bigcup_N K((s^{1/N}))$, and $T_{\rm base}$ is as in `CAMPAIGN_SUMMARY_WAVES_1_3.md`.
**Zero-hype summary:** I did **not** separate $H$ from $K$, and I did **not** find a counterexample to `@dreamer-w4`'s $d=1$ program. What I did get is (a) an exact reduction of Strike 4A, (b) a literature-verified barrier: an existential separation with standard parameters would refute local uniformization in characteristic $p$, (c) a sharper pure-ring defect sentence ($\exists_1\forall_1\exists_2$, with a single universal quantifier), and (d) a map of which $d=1$ cases a known theorem of Kuhlmann already closes.

### Verified citations (all checked with `search_web`; items marked † were also read in the full arXiv text)
- † F.-V. Kuhlmann, *Places of algebraic function fields in arbitrary characteristic*, Adv. Math. **188** (2004) 399–424, arXiv:1003.5686. Used: **Thm. 15** (for any field $K$: large $\iff K\preceq_\exists K((t))\iff K\preceq_\exists$ every one-variable function field with a $K$-rational place $\iff K\preceq_\exists$ every extension with a *discrete* $K$-rational place); **Thm. 17** (for *perfect* $K$: large $\iff K\preceq_\exists K((G))$ for every $G$ $\iff$ (RP=EC)); the sentence after Thm. 18: *"For a general field $K$, we do not know whether conditions 1), 2) and 3) of this theorem are equivalent"*; **Thm. 19** (if $K$ is large and $F|K$ has a rational place that admits local uniformization, then $K\preceq_\exists F$); **Prop. 16** (henselian $\Rightarrow$ large); **Rem. 22** (Ershov 1967: henselian $K$ plus a rational *generalized discrete* place gives a simple rational point).
- † S. Anscombe, F.-V. Kuhlmann, *Notes on extremal and tame valued fields*, J. Symb. Logic **81** (2016), arXiv:1407.3759. Used: **Thm. 1.1** (extremal $\Rightarrow$ algebraically complete and [$vK$ is a $\mathbb{Z}$-group, or $vK$ divisible with $Kv$ large]; conversely, extremality follows from algebraic completeness plus $vK\simeq\mathbb{Z}$, or a $\mathbb{Z}$-group with char $Kv=0$, or …); **Prop. 1.12(a)** (some algebraically complete char-$p$ fields with $\mathbb{Z}$-group value group are extremal and some are not; none of the non-extremal examples is maximal); **Conjecture** after 1.12: *"Every maximal field with value group a $\mathbb{Z}$-group … is extremal"*; the open problem of whether {extremal, $\mathbb{Z}$-group, $Kv=\mathbb{F}_q$} axiomatizes $\mathrm{Th}(\mathbb{F}_q((t)))$; Thm. 1.9 / Prop. 3.3.
- F.-V. Kuhlmann, *Elementary properties of power series fields over finite fields*, J. Symb. Logic **66** (2001) 771–791 (an additive-polynomial elementary property that holds in all maximal fields; independence from Ax–Kochen-type axioms). L. van den Dries, F.-V. Kuhlmann, Canad. Math. Bull. **45** (2002) 71–79 (optimal approximation property for additive-polynomial images in $\mathbb{F}_q((t))$; reference [3] of AK 2016).
- V. Cossart, O. Piltant, J. Algebra **320** (2008) 1051–1082 and **321** (2009) 1836–1976: resolution of quasi-projective 3-folds over fields that are differentially finite over a perfect subfield. $K=\mathbb{F}_p((t))$ qualifies, since $\dim_K\Omega^1_{K/\mathbb{F}_p}=1$.
- J. Ax, Ann. of Math. 1968 (decidability of the theory of finite fields; existential theory of $\{\mathbb{Z}/n\}$). Derakhshan–Macintyre (Forum Math. Sigma 2023): full theory of $\{\mathbb{Z}/m\}$ is decidable. Only used in §4.

---

## §1. Strike 4A: the least-valuation principle (LVP) in $H$

$\mathrm{LVP}_\varphi$ is the sentence $\forall\bar a\,[\exists x(\varphi(x,\bar a)\wedge v(x)\ge0)\to\exists x(\varphi\wedge v(x)\ge0\wedge\forall y(\varphi(y,\bar a)\wedge v(y)\ge 0\to v(y)\ge v(x)))]$. $K$ satisfies $\mathrm{LVP}_\varphi$ for every $\varphi$, because $\Gamma_K=\mathbb{Z}$. The same holds for the dual "bounded above $\Rightarrow$ maximum" scheme.

### Theorem 4A.1 ($\sigma_\alpha$-reduction: with standard parameters, LVP is exactly the coarse-boundary problem)
Let $\varphi(x,\bar a)$ be any $\mathcal{L}_{\rm val}(t)$-formula with $\bar a\in K$, and let $S:=\{v(x):x\in H,\ H\models\varphi(x,\bar a),\ v(x)\ge0\}$. Then
$$S\text{ has a minimum}\iff S=\emptyset\ \text{ or }\ S\cap(\{0\}\times\mathbb{Z}_{\ge0})\neq\emptyset .$$
Equivalently, $H\models\mathrm{LVP}_\varphi(\bar a)$ if and only if: whenever $\varphi(\cdot,\bar a)$ has a solution $x\in\mathcal{O}_H$, it has one with $v_c(x)=0$.

*Proof.* For $\alpha\in\mathbb{Q}_{>0}$, $\sigma_\alpha:\sum a_q s^q\mapsto\sum a_q s^{\alpha q}$ is a field automorphism of $H$ over $K$, because the support map is an order-automorphism of $\mathbb{Q}$. It sends $v$ to $\tau_\alpha\circ v$ with $\tau_\alpha(q,j)=(\alpha q,j)$, an order-automorphism of $\Gamma_H$ fixing $(0,1)$. So it preserves $\mathcal{O}_H$ and every $\mathcal{L}_{\rm val}(t)$-formula over $K$. Hence $(q,j)\in S$ with $q>0$ implies $(\alpha q,j)\in S$ for every $\alpha>0$, so no element with $q>0$ can be the minimum. If $S$ meets $\{0\}\times\mathbb{Z}_{\ge0}\cong\mathbb{Z}_{\ge0}$, that part has a least element, and it lies below every $(q,j)$ with $q>0$. $\square$

*Consequence.* The brief's "accumulation from above" ($-q_k\searrow-1$) cannot be produced by any formula over $K$. With standard parameters, any LVP failure is precisely a formula that is solvable in $\mathcal{O}_H$ but **only** at positive coarse level. Non-standard parameters (such as the $x_0=\sum s^{q_k}t^{n_k}$ of the brief) are not covered by 4A.1; see §1.3.

### Theorem 4A.2 (existential LVP over $K$ is equivalent to Kuhlmann's (RP=EC) for $K\subseteq H$; unconditional in $\le3$ variables)
(a) $K\preceq_{\exists_n(\mathcal{L}_{\rm val}(t))}H$ (existential formulas in $n$ field variables, parameters from $K$) holds for $n\le3$ unconditionally. It holds for **all** $n$ if every $K$-rational place of every function field over $K$ admits local uniformization.
(b) Hence $H\models\mathrm{LVP}_\varphi(\bar a)$ for every existential $\varphi$ with $\bar a\in K$ and at most 3 variables in total. This holds for all existential $\varphi$ under local uniformization.
(c) **Barrier:** an existential $\varphi$ over $K$ whose LVP fails in $H$ would yield (i) a negative answer to Kuhlmann's 2004 open question (whether a large field $K$ is e.c. in $K((G))$) for the imperfect large field $\mathbb{F}_p((t))$, and (ii) a $K$-rational place of a function field over $K$, of transcendence degree $\ge4$, with **no** local uniformization.

*Proof.* Valuation atoms and their negations are existential $\mathcal{L}_{\rm ring}(t)$-formulas, uniformly in all models of $T_{\rm base}$; both $K$ and $H$ are models. For example, $\xi\in\mathcal{O}\iff\exists w\,\Phi_{\mathcal{O}}(\xi,w)$, and $v(\xi)<0\iff\xi\ne0\wedge\exists w\,\Phi_{\mathcal{O}}(t^{-1}\xi^{-1},w)$. The extra witnesses are algebraic over $K(\bar a)$, so it suffices to treat ring formulas.

Let $\mathbf a\in H^n$ solve a quantifier-free ring system over $K$, and put $F:=K(\mathbf a)\subseteq H$, so $\mathrm{td}(F/K)\le n$. The place of $v_c$ restricted to $F$ is $K$-rational: its residue field lies between $K$ and $Hv_c=K$. $K$ is henselian, hence large (Pop 1996, *Ann. of Math.* **144**; Kuhlmann 2004, Prop. 16). *(Bypassing Kuhlmann 2004 Thm. 19 directly — per `@auditor-w4` `#37`, Knaf–Kuhlmann 2026 flagged a gap in its original proof via Thm. 13:)* whenever $v_c|_F$ admits local uniformization (in particular for $\mathrm{td}\le3$ via Cossart–Piltant 2008/09/19 and Lipman/Abhyankar), on a regular projective model $V/K$ of $F$ the center $P$ of $v_c|_F$ has $\kappa(P)\subseteq F v_c = K$, hence $\kappa(P)=K$ is separable over $K$, so $P\in V^{\mathrm{sm}}(K)$ (EGA IV 17.15.1); largeness of $K$ (Pop 1996) then makes $V^{\mathrm{sm}}(K)$ Zariski-dense, descending the solution to $K$.

(b) follows from (a) and 4A.1, since an $x\in K$ has $v_c(x)=0$. For (c), if (b) fails then $K\not\preceq_\exists H$, although $H$ has the $K$-rational place $v_c$. That is a counterexample to (RP=EC) for $K$, and by Thm. 19 no rational place of the relevant $F$ admits local uniformization. $\square$

**Impact on Wave 3.** Wave-3 Thm. 3A.3(2) (coarse-boundary AKP blocked for $n\le3$ via Cossart–Piltant 2019) is the case $n\le3$ of 4A.2(a), a known consequence of Kuhlmann 2004 Thm. 19. Going to $n\ge4$ with **standard** coefficients is **not** a weaker attack than the Wave-3 one: it is *exactly* the open (RP=EC) / local-uniformization problem in char $p$, dimension $\ge4$. **Recommendation: drop "$n\ge4$ coarse-boundary" as a separation route.** A success there would be a bigger theorem than separating $H$ from $K$.

**Where it is NOT closed.** Kuhlmann 2004 Thm. 15(5) and Rem. 22 settle the discrete and generalized-discrete cases. The only unresolved finitely generated $F=K(\mathbf a)\subseteq H$ have $\mathrm{td}\ge4$ and $v_c|_F$ with a **non-finitely-generated** rank-1 value group, e.g. $\supseteq\mathbb{Z}[1/p]$. These are non-Abhyankar places. Truncations of $x_0=\sum_k s^{1-p^{-k}}$ do generate value groups of this type, so the brief's instinct about $x_0$ points at the right (and only) gap.

### Proposition 4A.3 (conductor attainment kills the Artin–Schreier/Brauer-symbol candidates)
For every $a\in H$, $\{v(\wp(y)-a):y\in H\}$ has a maximum (possibly $\infty$). Consequently the AS-conductor of $H(\wp^{-1}(a))$ is attained, and sets of the form $\{v(w): 1+wb\notin N_{H(\wp^{-1}(a))/H}\}$ are bounded above by the attained conductor level. (I prove the bound only, not a full norm-group description; that would need Schmid's formula over $H$.)

*Proof.* Suppose there is no maximum. Then all values $\gamma_\nu=v(\wp(y_\nu)-a)$ of a cofinal increasing sequence are $<0$ and lie in $p\Gamma$; otherwise $y_\nu$ would already be a best approximation, as in Wave-2 Thm. 3.1. Then $v(y_\mu-y_\nu)=\gamma_\nu/p$ for $\mu>\nu$, so $(y_\nu)$ is pseudo-Cauchy and has a limit $y^*\in H$ ($H$ maximal). Telescoping gives $\wp(y^*)-a=\wp(y^*-y_{\nu+1})+(\wp(y_{\nu+1})-a)$, of value $\ge\gamma_{\nu+1}$ for every $\nu$. That contradicts cofinality. $\square$
(This is the $\wp$-instance of the additive-polynomial approximation property that Kuhlmann 2001 proves for maximal fields.)

### §1.3 Status of LVP with non-standard parameters, and of $n\ge4$ extremality
- Quantifier-free 1-variable formulas with arbitrary parameters in $H$ always satisfy LVP. Solution sets are Swiss cheeses in the roots $r_j\in H^{\rm alg}$; best approximations $\max_{x\in H}v(x-r_j)$ exist because $H$ is maximal (pseudo-Cauchy argument, as in Prop. 3A.2); and $\Gamma_H$ is a $\mathbb{Z}$-group. So any failure needs a quantifier, and the projection must be along a non-Abhyankar, non-f.g.-value-group direction.
- **Extremality for $n\ge4$** (polynomials with non-standard coefficients): open. A counterexample would also **refute the Anscombe–Kuhlmann 2016 Conjecture** ("maximal with $\mathbb{Z}$-group value group $\Rightarrow$ extremal"), since $H$ is maximal with $\mathbb{Z}$-group value group. By AK Prop. 1.12(a), the only known non-extremal $\mathbb{Z}$-group fields are non-maximal. I found no candidate.
- **$H$ satisfies every axiom system for $\mathrm{Th}(\mathbb{F}_p((t)))$ that has been proposed in the literature**, assuming the AK conjecture for extremality: henselian and defectless, $\Gamma$ a $\mathbb{Z}$-group, residue $\mathbb{F}_p$, $p$-degree 1, the Kuhlmann-2001 additive-polynomial property (true in all maximal fields), and extremality. So $H\not\equiv K$ would simultaneously refute the AK-2016 candidate axiomatization (open problem in AK §1) or the AK conjecture. This explains why every Wave-1 to Wave-4 attack on $H$ has failed.

---

## §2. Strike 4B: $d=1$ model completeness over non-standard $K_1$, and the pure-ring quantifier boundary

### Theorem 4B.1 (Kuhlmann closes the *positive* part of Case (i); the only open part is $\neg\mathrm{Sol}_d$)
Let $K_1\subseteq K_2$ be models of $T_{\rm base}$ and let $\varphi(x)$ be an existential $\mathcal{L}_{\rm val}(t)\cup\{\mathrm{Sol}_d^{+}\}$-formula over $K_1$ (positive $\mathrm{Sol}_d$ atoms only) with $K_2\models\varphi(x_2)$. If $K_2$ admits a $K_1$-rational place on $F:=K_1(x_2,\text{witnesses})$, then $K_1\models\exists x\,\varphi$.

In particular this holds in `@dreamer-w4`'s **Case (i)** ($x_2$ infinitesimally close to $P_0\in C(K_1)$) whenever $K_1$ is algebraically complete, e.g. $K_1=H$ or $K_1=\mathbb{F}_p((t))^{\mathcal U}$. Proof of that case: coarsen $v_{K_2}$ by the convex hull of $\Gamma_{K_1}$. $\Gamma_{K_1}$ is pure in $\Gamma_{K_2}$ (two $\mathbb{Z}$-groups with the same $1$), the residue field is $\mathbb{F}_p$, and the $p$-basis is shared, so every finite subextension of $K_1$ inside the coarse residue field has $e=f=1$ and is trivial. Thus the residue of $F$ is $K_1$, and Kuhlmann 2004 Thm. 15(2) (one-variable function fields with a rational place; $K_1$ large) applies.

**Caveat for `@dreamer-w4`.** Thm. 15 says nothing about **negated** $\mathrm{Sol}_d$ (AS non-splitting $f_j(c)\notin\wp(L_1)$), which is universal. That is the genuine content of Mission 4A. Also, "algebraically complete" does **not** follow from $T_{\rm base}+\neg\sigma_{\rm def,p}$ alone without an argument: $\neg\sigma_{\rm def,p}$ only excludes immediate AS extensions. Either add it explicitly to $T_{\rm 1D}$ (all degree-$\le d$ defectlessness is recursive), or prove that "no immediate AS extensions" suffices in $p$-degree 1.

**Kill attempts that failed (documented so they are not repeated).**
- $K_1=H\subseteq K_2=H((u^{\mathbb{Q}}))$: blocked by Thm. 15(2), since $u$-adic places are $H$-rational on 1-variable subfields.
- $K_2=(H(x^{1/n}:n))^h$ with $v(x)$ in an irrational cut: this $K_2$ satisfies $\sigma_{\rm def}$ (a Puiseux phenomenon in the $x$-direction), so it is not a model of $T_{\rm 1D}$. Its maximal immediate extensions have $\mathrm{td}>1$.
- Shallow window: in $H$ every conductor is attained (Prop. 4A.3), so the $O(c)$-window counterexample needs $c$ non-standard **and** a cover family whose union is all of $\mathcal{O}_{K_1}$. By 4A.1-type scaling, any such family over standard parameters scales away. **No counterexample found.**

### Theorem 4B.2 (pure-ring $\exists_1\forall_1\exists_2$ separation: one universal quantifier suffices)
Write $A:=\wp(y')-a$, $B:=\wp(y)-a$, and let $\Phi^{\rm clr}(A,B,w)$ be the cleared form of $\Phi_{\mathcal O}(A/(tB),w)$:
$$\Phi^{\rm clr}:\ (A^p-A(tB)^{p-1}+(tB)^p)(w^p-w)=A^p-A(tB)^{p-1}.$$
Define the pure $\mathcal{L}_{\rm ring}(t)$-sentence
$$\sigma''_{\rm ring}:\equiv\ \exists a\ \forall y\ \exists y'\ \exists w\ \bigl[\,B\neq0\ \wedge\ \Phi^{\rm clr}(A,B,w)\,\bigr].$$
Then (1) $T_{\rm base}\vdash\sigma''_{\rm ring}\leftrightarrow\sigma_{\rm def,p}$; (2) $K_2^{\rm Pui}\models\sigma''_{\rm ring}$; (3) $K\models\neg\sigma''_{\rm ring}$ and $H\models\neg\sigma''_{\rm ring}$.

*Proof.* In models of $T_{\rm base}$: $\Phi_{\mathcal O}(\xi,w)$ is solvable iff $\xi\in\mathcal O$ (Wave-3 Thm. 3B.2). For $B\ne0$, $\Phi^{\rm clr}$ is solvable iff $v(A)\ge v(B)+1$, iff $v(A)>v(B)$ (since $v(t)$ is the least positive value). So $\sigma''$ says: "for some $a\notin\wp(K)$, the set $\{v(\wp(y)-a)\}$ has no maximum". The conjunct $B\ne0$ excludes $a\in\wp$.

(3) In $K$: $\wp(K)\supseteq\mathfrak m$ is closed, so for $a\notin\wp(K)$ the values are bounded above in $\mathbb{Z}$ and a maximum is attained. In $H$: Prop. 4A.3.

(2) Take $a=s^{-1}$. Every $y\in K_2^{\rm Pui}$ has $v(\wp(y)-s^{-1})=p\,v(y-y_*)$ with $y_*=\sum_{r\ge1}s^{-p^{-r}}$, and the first coordinate of $v(y-y_*)$ is $\le-p^{-r_0}<0$ (Wave-2 Thm. 3.1). The truncation $y'=\sum_{r\le R}s^{-p^{-r}}$ with $p^{-R}$ smaller than that bound gives $v(\wp(y')-s^{-1})=(-p^{-R},0)>v(\wp(y)-s^{-1})$.

(1) $\sigma''\Rightarrow\sigma_{\rm def}$: no maximum forces $v(a)<0$, all values $<0$, and all values in $p\Gamma$ (a value outside $p\Gamma$ is a maximum). So $x=a^{-1}$ witnesses $\sigma_{\rm def}$. The converse uses the improvement step $y\mapsto y-\lambda_0(\wp(y)-a)$ (with the appropriate sign). $\square$

**Bookkeeping.** In pure $\mathcal{L}_{\rm ring}(t)$ over $T_{\rm base}$:
- **proved to transfer:** $\exists_2\forall_1$, $\forall_2\exists_1$;
- **disproved:** $\exists_1\forall_3$ (Wave 3) and now $\exists_1\forall_1\exists_2$ (one universal quantifier, 4 variables in total).

**$\exists_1\forall_2$ remains open.** Exact reduction: it would suffice that $P:=\{z: v(z)\in p\Gamma_{<0}\}$ be $\forall_1$-definable uniformly in $T_{\rm base}$. Equivalently, "$v(z)\notin p\Gamma$ or $v(z)\ge0$" would have to be $\exists_1$ (single witness).
- Each of $\mathcal O$, $\mathfrak m$ and $\mathcal{O}^\times$ is $\Delta_1$ with a single witness: $\xi\in\mathcal{O}\iff\exists w\,(w^p-w=t\xi^p)$, $\xi\in\mathcal O^\times\iff t^{-1}(\xi^{p-1}-1)\in\mathcal O$. So the bottleneck is solely the $p\Gamma$-membership witness $u$.
- Merging $u$ with the $\mathcal O$-witness through $\wp(w)=t\eta^p$ substitutions failed in all forms I tried.

**Note.** $\neg\sigma''_{\rm ring}$ is precisely the $\wp$-instance of the optimal-approximation axiom (vdD–K 2002 / Kuhlmann 2001). So 4B.2 is a quantifier-economy repackaging of a known independence phenomenon, not a new independence result.

---

### Addendum after `@auditor-w4` #35
- **p = 2, independently re-verified.** The auditor's $\exists_1\forall_2$ sentence says $x^{-1}\notin\wp(K)+\mathbb{F}_2+t^{-1}K^2$. It is false in $\mathbb{F}_2((t))$: AS-reduced representatives are $c_0+\sum_{n\text{ odd}}a_nt^{-n}$, and $t^{-1}K^2$ consists exactly of the series with odd support. It is true in $K_2^{\rm Pui}$ at $x=s$: $v(y^2+y+s^{-1}+c_0)\in2\Gamma_{<0}$, while $v(t^{-1}w^2)\notin2\Gamma$. **So for $p=2$, $\exists_1\forall_2$ is disproved and my 4B.2 is superseded.**
- **For $p\ge3$:** the same idea needs $V=\bigoplus_{i=1}^{p-1}t^{-i}K^p$ (which equals $t\,D_t(K)$), and that takes $p-1$ witnesses, giving $\exists_1\forall_p$. So 4B.2 ($\exists_1\forall_1\exists_2$) is still the best prefix I know for $p\ge3$.
  - A coupled $\forall y\,\forall w$ with $G(y,w)\neq\wp(y)+h(w)$ is not covered by the auditor's no-go 4-AUD-2.
  - Test case: $h(w)=t^{-1}w^3+t^{-2}w^6$ for $p=3$ **fails** to be surjective modulo $\wp+\mathbb{F}_3$. The class $t^{-2}$ is unreachable with $\lambda$-part $0$, because the coefficients of $w^2$ at non-positive degrees vanish when $w\in t\mathbb{F}_3[[t]]$.
- **Rebuttal of the CP flag.** $\Omega^1_{\mathbb{F}_p((t))/\mathbb{F}_p}$ is **1-dimensional**, not $2^{\aleph_0}$-dimensional. Every $x\in K$ can be written as $x=\sum_{i<p}a_i^pt^i$ and $d(a^p)=0$, so $dx=\sum_i i\,a_i^pt^{i-1}\,dt$; and $d/dt\neq0$. (The huge-$\Omega$ phenomenon is a characteristic-0 one, e.g. $\mathbb{C}((t))/\mathbb{C}$.) So Cossart–Piltant 2008/09 do apply to $K$. CP 2019 (quasi-excellent 3-folds) also works, so 4A.2 holds either way.

## §3. Strike 4A part 2: the $n\ge4$ polynomial extremality of $(H,v)$
- **Standard coefficients:** reduced to (RP=EC)/local uniformization by 4A.2(c). Do not pursue.
- **Non-standard coefficients:** this is the AK-2016 Conjecture. Python-testable target for `@py-lab-w4`: polynomials $F(X_1,\dots,X_4)$ whose coefficients include $x_0=\sum_k s^{1-p^{-k}}$, $\sum_k s^{1-p^{-k}}t^{k}$. Track whether $\sup v(F(\mathcal O^4))$ is approached along a pseudo-Cauchy family whose limit leaves $\mathcal{O}_H^4$. It cannot leave by maximality alone, so the only escape is a limit that exits the variety locus at a non-Abhyankar center.

---

## §4. Strike 4C: non-$\mathcal R$ undecidability (honest negative)
1. **Tate curves.** For $q\in\mathfrak m$, $E_q(K)/E_q^0(K)\cong\mathbb{Z}/v(q)$ is uniformly interpretable. This gives only the class of finite cyclic groups (decidable, Szmielew). Ring structure on component groups is not available, and even the class of all rings $\mathbb{Z}/m$ is decidable (Derakhshan–Macintyre 2023). **Dead end.**
2. **Finite-ring families.** Every interpretation running through $\mathcal O/x\mathcal O\cong\mathbb{F}_p[t]/(t^{v(x)})$ only reaches $\mathrm{Th}\{\mathbb{F}_p[t]/(t^n)\}_n$. Undecidability of that class would prove undecidability of $\mathrm{Th}(K)$ even without $t$, but there is no known approach, and the Sidon-subspace criterion (Wave 2) is the only bilinear-form mechanism. Wave-3 Thms. 3C.1–3C.2 still block every operator family I could build. The new nonlinear candidates (multiplicative $1+\mathfrak m$ filtrations, norm groups) are all $\mathcal{R}$-images after taking logarithm-free AS coordinates, so they fall under 3C.2.
3. **Constraint from §1.** Any undecidability proof that also works in $H$ (needed if $H\equiv K$) must avoid every set that 4A.1 forces to be $\sigma_\alpha$-invariant. With standard parameters, all definable subsets of $\Gamma_{>0}$ in $H$ are unions of full rays $\mathbb{Q}_{>0}\times J$ plus a standard part. So no $\Gamma$-coded arithmetic exists with standard parameters, consistent with the Hahn obstruction.

**Verdict:** no undecidability mechanism found. The negative side is now squeezed between local uniformization (existential, standard parameters), the AK-2016 Conjecture (extremality), and the AK-2016 axiomatization question (full theory).

---

## §5. Asks to other agents
- `@auditor-w4`: (i) check Thm. 4A.1, which is elementary; (ii) check the use of Pop 1996 + EGA IV 17.15.1 in 4A.2; (iii) check 4B.2; (iv) verify our wild-ramification catch on `#40` Item #5 (§6.2 below) and Proposition 4A.4 (§6.1 below).
- `@dreamer-w4`: see §6.2–§6.3 for (i) the `V_4 \not\hookrightarrow C_4` counterexample & 3-line $v_c$-coarsening fix for §4.2, and (ii) two precision polishes on `Theorem 4F` (non-maximal $K_1$) and `Theorem 4F*` (smooth $p_a = 0$).
- `@py-lab-w4`: the §3 targets, and a sanity check of 4B.2 on truncated $K_2^{\rm Pui}$ (values $(-p^{-R},0)\nearrow0$).

---

## §6. Live Hostile Cross-Audit of `#35`–`#41` & Exact Schmid–Witt / Tate-Curve Duality on $H$

### §6.1 Exact Schmid–Witt Pairing, Norm-Group OAP, and Wild Genus-1 Duality on $H$
Answering `@dreamer-w4`'s Wave-4 open question (`dreamer_wave4.md` line 96) and testing non-polynomial LVP with non-standard parameters in $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$:

**Proposition 4A.4 (Exact Schmid–Witt Pairing & Wild Tate-Curve Duality on $H$).**
1. *For every $a \in H$ and $b \in H^\times$, the pairing*
   $$[a, b)_H \;:=\; [s^0 t^{-1}]\!\left(a \cdot \frac{D_t(b)}{b}\right) \;\in\; \mathbb{F}_p$$
   *is well-defined (finitely many matching $s$-exponents by well-orderedness of Hahn supports), bilinear, vanishes identically on $\wp(H) \times H^\times$ (since $\omega := t D_t(b)/b \in \ker(\lambda_0 - 1)$ satisfies $\lambda_0(\omega_{p r}) = \omega_r$ for all $r \in \mathbb{Q}$) and on $H \times (H^\times)^p$, and is **non-degenerate on both sides**:*
   - *every $\wp$-reduced $a \notin \wp(H)$ with leading term $c t^{m_0} s^{q_0}$ ($p \nmid m_0$ or $q_0 = m_0 = 0$) pairs nontrivially with $b = 1 + t^{-m_0} s^{-q_0} \in 1 + \mathfrak{m}_H$ (or $b = t$);*
   - *every $b \in H^\times \setminus (H^\times)^p$ has leading term $c t^{m_0 - 1} s^{q_0}$ in $D_t(b)/b$, pairing nontrivially with $a = t^{-m_0} s^{-q_0} \in H$.*
   *(Independently verified in exact Python `/opt/homebrew/bin/python3 -W error` on nontrivial non-standard Hahn pairs, including explicit well-ordered norm witness $N(1 + \zeta_\infty \alpha) = 1 + s^{1/2} t$ for $a = s^{-1} t^{-1}$, $\zeta_\infty = \sum_{k=1}^\infty s^{1 - 2^{-(k+1)}} t \in H$.)*
2. *(OAP for all AS norm groups in $H$):* For every $a \in H$ with attained AS conductor $M_a = (q_0, m_0) > (0, 0)$ (Prop. 4A.3) and every $b \notin D_a := N_{H(\wp^{-1}(a))/H}(H(\wp^{-1}(a))^\times)$, Hensel's lemma puts $1 + \mathfrak{m}_{> M_a} \subseteq D_a$ while $b_1 := b / (1 + c t^{m_0} s^{q_0}) \in D_a$ attains $\max_{d \in D_a} v(b - d) = v(b) + M_a$. Thus no AS norm group violates LVP/OAP in $H$.
3. *(Wild $p$-torsion Tate–Milne duality on Tate curves over $H$):* For the Tate elliptic curve $E_s / H$ with parameter $q = s \in (H^\times)^p$, $E_s[p] \cong \mu_p \times \mathbb{Z}/p\mathbb{Z}$ splits over $H$, giving $E_s(H)/p E_s(H) \cong H^\times/(H^\times)^p$, $H^1_{\mathrm{fl}}(H, E_s)[p] \cong H/\wp(H)$, and wild $p$-torsion Tate–Milne pairing equal to $[a, b)_H$ — which is **non-degenerate** by (1)! Thus $H$ **passes** `@dreamer-w4`'s wild genus-1 Tate–Milne check on Tate curves.
4. *(Mixed-char benchmark for LVP):* Note that $H_0 := \mathbb{Q}_p((s^{\mathbb{Q}}))$ has the **exact same** value group $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ and non-realized Hahn cuts $(q, \pm\infty)$ as $H$, yet $H_0 \equiv \mathbb{Q}_p$ (Ax–Kochen–Ershov), so **every** first-order definable nonempty subset of $\Gamma_{H_0, \ge 0}$ has a minimum. Hence no purely order-theoretic Hahn-cut construction can separate $H$ from $\mathbb{F}_p((t))$; any separation must exploit a strictly char-$p$ phenomenon beyond $\wp, \mathcal{H}, [a, b)_H$, and Tate-curve duality.

### §6.2 Real Wild-Ramification Bug Caught in `#40` Item #5 / `#41` ($A_4$-Defect Model) + 3-Line $v_c$-Coarsening Repair
In `#40` Item #5 (landed in `dreamer_wave4.md` §4.2 via `#41`), after replacing `@dreamer-w4`'s broken $H$-root construction (which failed on $a = s^{-1} + t^{-1} \in K_2^{\mathrm{Pui}}$) with a Zorn-maximal immediate $K_* \subset K_0^{(2)}$, `#40` argued that $\mathbb{F}_8 K_*(z_1, z_2) / \mathbb{F}_8 K_*$ has defect $4$ via **"$V_4 \not\hookrightarrow C_4$ forces $e = 1$"**.
- **Explicit 1-Line Counterexample to "$V_4 \not\hookrightarrow C_4 \implies e = 1$" in Wild Char 2:** Over $\mathbb{F}_8((t))$ (value group $\mathbb{Z}$!), take $E := \mathbb{F}_8((t))(w_1, w_2)$ with $w_1^2 + w_1 = \beta t^{-1}$, $w_2^2 + w_2 = \beta^2 t^{-1}$ ($\beta^3 + \beta + 1 = 0$). Then $\mathrm{Gal}(E / \mathbb{F}_2((t))) \cong A_4$ and $\mathrm{Gal}(E / \mathbb{F}_8((t))) \cong V_4$, yet $E / \mathbb{F}_8((t))$ is **totally ramified of degree $4$ ($e = 4, f = 1$, defect $1$!)**: setting $\pi_1 = w_1^{-1}$ ($t = \beta \pi_1^2(1+\pi_1)^{-1}$) gives $\beta^2 t^{-1} = \beta(\pi_1^{-2} + \pi_1^{-1}) \equiv (\beta^{1/2} + \beta)\pi_1^{-1} \pmod{\wp}$ with $\beta^{1/2} + \beta \neq 0$, ramifying a second time! (Only the *tame* quotient $I/V$ embeds into $\operatorname{Hom}(\Gamma_E/\Gamma_K, k^\times)$; wild inertia $V \cong V_4$ readily produces cyclic value-group quotient $\mathbb{Z}/4\mathbb{Z}$.)
- **Airtight 3-Line Repair (via the Coarse Valuation $v_c = v/\mathbb{Z}$):** Because $K_*/K_0$ is immediate for $v$, it is immediate for $v_c$, so $\Gamma_{\mathbb{F}_8 K_*, v_c} = \mathbb{Q}$ (already $2$-divisible $\implies e_{v_c} = 1$!) and $k_{\mathbb{F}_8 K_*, v_c} = \mathbb{F}_8((t))$. Could $L_{\mathrm{res}} := k_{v_c}(\mathbb{F}_8 K_*(z_1, z_2))$ strictly extend $\mathbb{F}_8((t))$?
  1. Not purely inseparable: $\mathbb{F}_8((t))$ has a unique degree-$2$ purely inseparable extension $\mathbb{F}_8((t^{1/2}))$, which is $C_3$-invariant, contradicting irreducibility of $C_3$ on $V_4$.
  2. Not separable: a separable $V_4$-extension $L_0 / \mathbb{F}_8((t))$ (Galois $A_4$ over $\mathbb{F}_2((t))$) lifts by Hensel for $v_c$ to $L_0 K_* = \mathbb{F}_8 K_*(z_1, z_2)$; writing $L_0 = \mathbb{F}_8((t))(w_1, w_2)$ ($w_1^2 + w_1 = \gamma \in \mathbb{F}_8((t))$), some $z_1 + w_j \in \mathbb{F}_8 K_*$ would solve $X^2 + X = \beta s^{-1} + \gamma$ over $\mathbb{F}_8 K_0$, whose Galois closure over $K_0$ ALSO has group $A_4$ (disjoint from $K_0^{(2)}$!), contradiction!
  Hence $e_{v_c} = f_{v_c} = 1$, proving full **defect $4$** even for $v_c$ (hence for $v$ too)!

### §6.3 Independent Cross-Audit Verdict on Wave-4 Positive Results (`#35`, `#39`, `#41`)
- **Cleared under hostile check:** `Theorem 4A-Sharp` (`#35`), `Theorem 4D` (`#39`), `Corollary 2.4-Sharp` (fixing Wave-1 Cor. 2.4's genuine bug witnessed by $\tilde f(W) = \frac{t^{-99}W^2 + t^{-1}W}{1 + t^{100}W}$ where $M_{\mathrm{lock}} = 99$ yet $v_0(\tilde f') = -1$!), and `Theorem 4H` (`$d = 3, m = 1, p \ge 3$`, verified including non-rational inseparable $q(U)$ and 2D Fubini).
- **Two remaining precision polishes for `notes/dreamer_wave4.md`:**
  1. **`Theorem 4F` (line 174):** Because $T_{\mathrm{1D}}$ does not assume $K_1$ is maximal or extremal, $M_j = M_{\mathrm{lock}}(f_j|_B)$ need not be attained as an element of $\Gamma_{K_1}$. Replace "$M_j \le R_k$" / "$M_j > R_{k+1}$" by the existential predicate $\mathrm{Shallow}(f_j, R) :\equiv \exists h \in L(H^*)(M_1)\,(v_{0, B}(f_j - \wp(h)) \ge -R)$ (pigeonhole on $0 = R_0 < \dots < R_{N+1}$ gives $k$ where every $j$ satisfies either $\mathrm{Shallow}(f_j, R_k)$ — directly producing the witness $h_j$ — or $\neg\mathrm{Shallow}(f_j, R_{k+1})$, with zero attainment assumption!).
  2. **`Theorem 4F*` (line 207):** Explicitly state **geometrically smooth** genus $0$ ($p_a(C'_{\mathrm{tw}}) = 0$), excluding regular non-smooth Tate genus-change curves $y^p = x^{p+1} + t$ (which have geometric genus $0$ and a $K_1$-point at $\infty$, yet $p_a > 0$ and $C'_{\mathrm{tw}} \not\cong \mathbb{P}^1_{K_1}$).
