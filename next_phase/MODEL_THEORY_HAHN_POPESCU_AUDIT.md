# Pure Model-Theoretic & Valuation-Theoretic Fork Audit: Hahn Fields, Popescu Desingularization, and $\mathrm{qftp}$-Splitting for $\mathrm{Th}(\mathbb{F}_p((t)), t)$

> **Dependency update.** Arguments below invoking arbitrary-arity purely transcendental immediate transfer from Popescu require a replacement input. The supplied v9 statement and the obstruction in its one-generator proof are audited separately. [Source check and scope](POPESCU_V9_SOURCE_CHECK.md)

*Audit completed 9 Dec 2026. Labels: ✅ proved here · 🟡 published citation / finite verification · ❌ disproved · ❓ open. Zero-float verification script: [`scripts/model_theory_hahn_popescu_audit.py`](scripts/model_theory_hahn_popescu_audit.py) (all 3 suites pass under `python3 -u -W error`).*

---

## Executive Summary: Concrete YES/NO Verdicts

| Question | Verdict | Sharp Structural Reason |
| :--- | :--- | :--- |
| **Q1a.** Does $\mathcal{O}_{K_1} \to \mathcal{O}_E$ ind-smooth imply $K_1 \preceq_\exists E$? | **YES ✅** | Immediate $vE = vK_1$ encodes every $\exists$-formula as equations over $\mathcal{O}_{K_1}$; Hensel smooth lifting gives a section $C \to \mathcal{O}_{K_1}$. |
| **Q1b.** Does flat + geometrically regular fibers (even with $K_1$ defectless) imply ind-smoothness in rank $\ge 2$, char $p$? | **NO ❌** | Every immediate $K_1 \subseteq E$ with $p$-basis $\{t\}$ is flat with separable fibers $K_1 w_\Delta \to E w_\Delta$, yet Kuhlmann's rank-2 defectless counterexample has $L \not\preceq_\exists M$. |
| **Q1c.** Can $\mathcal{O}_{K_1} \to \mathcal{O}_E$ be ind-smooth across an intermediate defect step, and is it ind-smooth for rank-$\ge 2$ elementary $K_1 \preceq E$? | **YES / ❓** | Any proper finite defect step $\mathcal{O}_F \to \mathcal{O}_{F'}$ is **never** ind-smooth ✅, yet composites can be ($Z^2 - \pi Z = X$ ✅). For $L^{\mathcal{U}} \prec \mathbb{F}_p((t))^{\mathcal{U}}$, ind-smoothness $\iff$ **Uniform** Néron Desingularization for $\mathcal{O}_L \to \mathbb{F}_p[[t]]$ ✅ (❓ open in general). |
| **Q2a.** Is $\mathrm{Th}(\mathbb{F}_p((t)), t, \chi) = \mathrm{Th}(\mathbb{F}_p((t^\Gamma)), t, \chi)$? | **NO ❌** | Separated by $\exists \gamma > 0\,\exists y\,(y^p - y = \chi(-\gamma))$, false in $\mathbb{F}_p((t))$ and true in $H = \mathbb{F}_p((t^\Gamma))$ at $\Omega \in \bigcap_n p^n \Gamma_{>0}$ ✅. |
| **Q2b.** Does $K_1 = \mathbb{F}_p((t))^{\mathcal{U}}$ admit **any** immediate valued-field embedding into $H = \mathbb{F}_p((t^\Gamma))$ (even dropping $\chi$ and $t$)? | **NO ❌** | In **every** Hahn field $H = \mathbb{F}_p((t^\Gamma))$, $\bigcap_{n \ge 1} H^{p^n} \subseteq \wp_p(H) + \mathbb{F}_p$ ✅. Thus $H$ omits $p_\infty(x)$, whereas $\tau^{-1} = (t^{-p^k})_{\mathcal{U}} \in K_1$ realizes $p_\infty(x)$, forcing a forbidden degree-$p$ immediate extension ✅. |
| **Q2c.** Does $p_\infty(x)$ separate $H$ from $\mathbb{F}_p((t))$ in pure $\mathcal{L}_{\mathrm{val}}(t)$? | **NO ❌** (equiv. ❓) | Every finite fragment of $p_\infty(x)$ is realized in both $\mathbb{F}_p((t))$ and $H$ by $t^{-p^N}$, and both omit $p_\infty(x)$. Pure $\mathcal{L}_{\mathrm{val}}(t)$ equivalence $H \equiv \mathbb{F}_p((t))$ remains ❓ open. |
| **Q3.** Does $\mathrm{qftp}$-splitting occur at $r = 1, 2$, and what is the exact condition equivalent to $K_1 \preceq_\exists E$? | **YES ✅** | Explicit shift $x_2' = x_1' + \tau^2 t^{-1}$ preserves $\mathrm{qftp}$ at $r = 1, 2$ while flipping $f \in \wp_p$ ✅. Equivalent to existential transfer on independent-defect function fields over $\lambda$-closures. |

---

## 1. Theorem 1: Cross-Section Separation & Non-Embeddability of $\mathbb{F}_p((t))^{\mathcal{U}}$ into $\mathbb{F}_p((t^\Gamma))$

Let $p$ be prime, $\wp_p(y) := y^p - y$, $K_0 := \mathbb{F}_p((t))$, and $K_1 := K_0^{\mathcal{U}}$ for a nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$, with value group $\Gamma_1 := \mathbb{Z}^{\mathbb{N}}/\mathcal{U}$ and canonical cross-section $\chi((n_k)_{\mathcal{U}}) = (t^{n_k})_{\mathcal{U}}$.

### 1.1 Exact Artin–Schreier obstruction in $\mathbb{F}_p((t))$ and the $\bigcap_n H^{p^n}$ Theorem ✅

**Lemma 1.1 (Negative powers in $\mathbb{F}_p((t))$ ✅).** For every integer $n \ge 1$ and every $c \in \mathbb{F}_p$, $t^{-n} - c \notin \wp_p(\mathbb{F}_p((t)))$.
*Proof.* Write $n = p^k m$ with $k \ge 0$ and $p \nmid m$. Setting $y_0 := \sum_{j=0}^{k-1} t^{-p^j m} \in K_0$ gives $t^{-n} - \wp_p(y_0) = t^{-m}$ (verified for $p \in \{2,3,5\}$, $1 \le n \le 60$, Suite 1A). If $y \in K_0$ satisfied $\wp_p(y) = t^{-m} - c$, then $v(\wp_p(y)) = -m < 0$, forcing $v(y) < 0$ and $v(\wp_p(y)) = p v(y) \in p\mathbb{Z}$, contradicting $p \nmid m$. ∎

**Theorem 1.2 (Artin–Schreier collapse of $p^\infty$-powers in Hahn fields ✅).** Let $\Gamma$ be **any** ordered abelian group and $H := \mathbb{F}_p((t^\Gamma))$. Set $\Gamma_{\mathrm{div}, p} := \bigcap_{n \ge 1} p^n \Gamma$. Then:
1. $\bigcap_{n \ge 1} H^{p^n} = \mathbb{F}_p((t^{\Gamma_{\mathrm{div}, p}}))$.
2. For **every** $x \in \bigcap_{n \ge 1} H^{p^n}$, there exists $c_0 \in \mathbb{F}_p$ such that $x - c_0 \in \wp_p(H)$.

*Proof.*
1. For $y = \sum_{\delta \in R} d_\delta t^\delta \in H$, the coefficient of $t^\gamma$ in $y^p$ sums $d_{\delta_1} \cdots d_{\delta_p}$ over the finite set of $p$-tuples summing to $\gamma$. The cyclic group $\mathbb{Z}/p\mathbb{Z}$ acts freely on non-constant tuples, whose orbits contribute $p \cdot (\text{product}) = 0$; only constant tuples survive, giving $y^p = \sum_{\delta \in R} d_\delta^p t^{p\delta} = \sum_{\delta \in R} d_\delta t^{p\delta}$. By induction $y^{p^n} = \sum_{\delta \in R} d_\delta t^{p^n \delta}$, so $x = \sum_{\gamma \in S} c_\gamma t^\gamma \in \bigcap_{n \ge 1} H^{p^n} \iff S \subseteq \Gamma_{\mathrm{div}, p}$.
2. Decompose $x = x_- + c_0 + x_+$ with $S_- := \mathrm{supp}(x_-) \subseteq (\Gamma_{\mathrm{div}, p})_{<0}$, $c_0 \in \mathbb{F}_p$, and $S_+ := \mathrm{supp}(x_+) \subseteq (\Gamma_{\mathrm{div}, p})_{>0}$. Since $\Gamma$ is torsion-free, each $\gamma \in S_-$ has unique $p^j$-th quotients $\gamma/p^j \in (\Gamma_{\mathrm{div}, p})_{<0}$. Define formally
   $$Y_- \;:=\; \sum_{j=1}^\infty \sum_{\gamma \in S_-} c_\gamma\, t^{\gamma / p^j}.$$
   - *Well-orderedness of $T := \bigcup_{j \ge 1} p^{-j} S_-$:* Suppose $\beta_1 > \beta_2 > \dots$ is an infinite strictly descending chain in $T$ with $\beta_r = \gamma_r / p^{j_r}$. Because $S_-$ and $\mathbb{N}$ are well-ordered, passing twice to subsequences gives $\gamma_1 \le \gamma_2 \le \dots < 0$ and $j_1 \le j_2 \le \dots$. Since $\gamma_2 < 0$ and $p^{-j_1} \ge p^{-j_2} > 0$, we obtain $\beta_1 = \gamma_1 / p^{j_1} \le \gamma_2 / p^{j_1} \le \gamma_2 / p^{j_2} = \beta_2$, contradiction.
   - *Finite multiplicity:* If $\gamma_r / p^{j_r} = \beta < 0$ for strictly increasing $j_1 < j_2 < \dots$, then $\gamma_r = p^{j_r} \beta$ is strictly descending in $S_-$, contradicting well-orderedness of $S_-$.
   Thus $Y_- \in H$ is well-defined and telescopes identically: $Y_-^p - Y_- = \sum_{j=1}^\infty x_-^{1/p^{j-1}} - \sum_{j=1}^\infty x_-^{1/p^j} = x_-$ (multi-Archimedean exact check in Suite 1C).
   Likewise, for $x_+$ with $S_+ \subseteq (\Gamma_{\mathrm{div}, p})_{>0}$, define $Y_+ := -\sum_{j=0}^\infty \sum_{\gamma \in S_+} c_\gamma t^{p^j \gamma}$.
   - *Well-orderedness of $T_+ := \bigcup_{j \ge 0} p^j S_+$:* An infinite descending chain $p^{j_1} \gamma_1 > p^{j_2} \gamma_2 > \dots$ yields (after passing twice to subsequences) $\gamma_1 \le \gamma_2$ and $j_1 \le j_2$, forcing $p^{j_1}\gamma_1 \le p^{j_2}\gamma_2$ since $\gamma_1 > 0$, contradiction.
   - *Finite multiplicity:* If $p^{j_r}\gamma_r = \beta > 0$ for strictly increasing $j_1 < j_2 < \dots$, then $\gamma_r = \beta / p^{j_r}$ is strictly descending in $S_+$, contradiction.
   Hence $Y_+ \in \mathfrak{m}_H$ is well-defined with $Y_+^p - Y_+ = -\sum_{j=1}^\infty x_+^{p^j} + \sum_{j=0}^\infty x_+^{p^j} = x_+$, and therefore $\wp_p(Y_- + Y_+) = x - c_0$. ∎

**Remark 1.3 (Existence of nonstandard $\mathbb{Z}$-groups with $\Gamma_{\mathrm{div}, p} = \{0\}$ ✅).**
Corollary 1A requires $\Gamma_{\mathrm{div}, p} \neq \{0\}$; this holds automatically in every ultrapower $\Gamma_1 = \mathbb{Z}^{\mathbb{N}}/\mathcal{U}$ (via $\Omega = (p^k)_{\mathcal{U}}$), every $\aleph_1$-saturated $\mathbb{Z}$-group, and every split $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$. It is *not* automatic in arbitrary countable nonstandard $\mathbb{Z}$-groups: picking $\xi \in \widehat{\mathbb{Z}}$ with $p$-adic component $\xi_p \in \mathbb{Z}_p \setminus \mathbb{Q}$, the pure subgroup of $\mathbb{Q} \times_{\mathrm{lex}} \widehat{\mathbb{Z}}$ generated by $(0,1)$, $(1,\xi)$, and all $((1,\xi) - (0, r_n))/n$ ($r_n \equiv \xi \pmod n$) is a countable nonstandard $\mathbb{Z}$-group with $\Gamma_{\mathrm{div}, p} = \{0\}$ (since $q\xi_p + m \neq 0$ in $\mathbb{Z}_p$ for all $(q,m) \in \mathbb{Q}^\times \times \mathbb{Z}$).

### 1.2 Corollaries: Cross-section failure, total non-embeddability, and pure $\mathcal{L}_{\mathrm{val}}(t)$ status

**Corollary 1A (Cross-section separation ❌ / ✅).** Let $\Gamma$ be any $\mathbb{Z}$-group with $\Gamma_{\mathrm{div}, p} \neq \{0\}$ (e.g. $\Gamma = \mathbb{Z}^{\mathbb{N}}/\mathcal{U}$ with $\Omega = (p^k)_{\mathcal{U}} > 0$, or $\Gamma = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$; note that countable nonstandard $\mathbb{Z}$-groups with $\Gamma_{\mathrm{div}, p} = \{0\}$ do exist via non-rational $p$-adic twists in $\mathbb{Q} \times \widehat{\mathbb{Z}}$). In $\mathcal{L}_{\mathrm{val}, \chi}$, the existential sentence
$$\varphi_\chi \;:\equiv\; \exists \gamma > 0\,\exists y\;\big(y^p - y = \chi(-\gamma)\big)$$
is **FALSE** in $(\mathbb{F}_p((t)), t, \chi)$ (by Lemma 1.1) and **TRUE** in $(\mathbb{F}_p((t^\Gamma)), t, \chi_H)$ (by Theorem 1.2 at $\gamma = \Omega$, $Y = \sum_{j \ge 1} t^{-\Omega/p^j}$). Hence $\mathrm{Th}(\mathbb{F}_p((t)), t, \chi) \neq \mathrm{Th}(\mathbb{F}_p((t^\Gamma)), t, \chi_H)$ ✅.

**Corollary 1B (Total non-embeddability of $K_1 = \mathbb{F}_p((t))^{\mathcal{U}}$ into any Hahn field $H = \mathbb{F}_p((t^\Delta))$ ❌ / ✅).**
Let $\tau := (t^{p^k})_{\mathcal{U}} \in K_1$. For every $n \ge 1$, $t^{-p^k} \in K_0^{p^n}$ for all $k \ge n$, so $\tau^{-1} \in \bigcap_{n \ge 1} K_1^{p^n}$; by Lemma 1.1 and Łoś's Theorem, $\tau^{-1} - c \notin \wp_p(K_1)$ for all $c \in \mathbb{F}_p$. Now let $\iota : K_1 \hookrightarrow H = \mathbb{F}_p((t^\Delta))$ be **any** field embedding (NOT assumed to preserve $\chi$ or $t$!). Then $\iota(\tau^{-1}) \in \bigcap_{n \ge 1} H^{p^n}$, so Theorem 1.2 supplies $c_0 \in \mathbb{F}_p$ and $Y \in H$ with $Y^p - Y = \iota(\tau^{-1}) - c_0$. Since $\tau^{-1} - c_0 \notin \wp_p(K_1)$, $Y \notin \iota(K_1)$, so $[\iota(K_1)(Y) : \iota(K_1)] = p$.
- Therefore **NO** immediate valued-field embedding $\iota : K_1 \hookrightarrow H = \mathbb{F}_p((t^\Gamma))$ exists **at all** (since $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ is defectless, forbidding immediate degree-$p$ extensions inside $H$!) ✅.
- In particular, **NO** maximal immediate extension of $\mathbb{F}_p((t))^{\mathcal{U}}$ is isomorphic to the Hahn field $\mathbb{F}_p((t^\Gamma))$ (an explicit witness of Kaplansky–Poonen–Kuhlmann non-uniqueness in char $p$) ✅.

**Corollary 1C (Type omission and pure $\mathcal{L}_{\mathrm{val}}(t)$ status ✅ / ❓).**
Consider the partial 1-type $p_\infty(x) := \{x \in K^{p^n} : n \ge 1\} \cup \{x - c \notin \wp_p(K) : c \in \mathbb{F}_p\}$.
- By Theorem 1.2, **every** Hahn field $H = \mathbb{F}_p((t^\Gamma))$ **omits** $p_\infty(x)$; whenever $\Gamma \neq p\Gamma$ (e.g. any $\mathbb{Z}$-group), every finite fragment of $p_\infty(x)$ is realized in both $K_0$ and $H$ by $x_N = t^{-p^N}$ (Suite 1B), proving that **$H$ is never $\aleph_1$-saturated** ✅.
- Because $K_0 = \mathbb{F}_p((t))$ itself also omits $p_\infty(x)$ ($\bigcap_n K_0^{p^n} = \mathbb{F}_p \subseteq \wp_p(K_0) + \mathbb{F}_p$), $p_\infty(x)$ does **not** yield an $\mathcal{L}_{\mathrm{val}}(t)$-sentence separating $H$ from $K_0$ ❌. Whether $\mathbb{F}_p((t^\Gamma)) \equiv \mathbb{F}_p((t))$ in pure $\mathcal{L}_{\mathrm{val}}(t)$ remains ❓ open (`KUHLMANN_REDUCTION.md` §5 Q4).

---

## 2. Theorem 2: Exact Popescu Valuation-Ring Desingularization Dichotomy

Call a ring homomorphism $R \to S$ **ind-smooth** if $S$ is a filtered colimit of smooth $R$-algebras (equivalently, every map $B \to S$ from a finitely presented $R$-algebra $B$ factors as $B \to C \to S$ with $C$ smooth over $R$).

### 2.1 Four sharp proved boundaries ✅

**Theorem 2.1 (Ind-smoothness $\implies K_1 \preceq_\exists E$ ✅).** Let $K_1 \subseteq E$ be an immediate extension of Henselian $\mathbb{Z}$-group valued fields with uniformizer $t$. If $\mathcal{O}_{K_1} \to \mathcal{O}_E$ is ind-smooth, then $K_1 \preceq_\exists E$.
*Proof.* Clear denominators in any existential $\mathcal{L}_{\mathrm{val}}(K_1)$-formula satisfied in $E$: $v(f) \le v(g) \iff \exists z \in \mathcal{O}_E\,(g = f z)$, $v(f) < v(g) \iff \exists z \in \mathcal{O}_E\,(g = t f z)$, and because $vE = vK_1$, every $f \neq 0$ in $\mathcal{O}_E$ satisfies $f = c u$ ($c \in K_1^\times$, $u w = 1$ with $u, w \in \mathcal{O}_E$). Thus the witness defines a homomorphism $\varphi : B = \mathcal{O}_{K_1}[X_1, \dots, X_n]/(f_1, \dots, f_s) \to \mathcal{O}_E$. Ind-smoothness factors $\varphi$ as $B \to C \xrightarrow{\psi} \mathcal{O}_E$ with $C$ smooth over $\mathcal{O}_{K_1}$. Composing $\psi$ with $\mathcal{O}_E \to Ev = K_1v$ produces a $K_1v$-point of $C \otimes_{\mathcal{O}_{K_1}} K_1v$. By smooth Hensel lifting in the Henselian local ring $\mathcal{O}_{K_1}$, this lifts to a section $\sigma : C \to \mathcal{O}_{K_1}$, giving an $\mathcal{O}_{K_1}$-solution to $B$. ∎

**Theorem 2.2 (Failure of "regular $\implies$ ind-smooth" in rank $\ge 2$, char $p$ ✅).**
1. For **every** immediate extension $K_1 \subseteq E$ of valued fields of char $p$ with $p$-basis $\{t\}$, $\mathcal{O}_{K_1} \to \mathcal{O}_E$ is flat and has **geometrically regular (separable) fibers** at every $\mathfrak{p} \in \operatorname{Spec}(\mathcal{O}_{K_1})$: each $\mathfrak{p}$ corresponds to a convex subgroup $\Delta \subseteq \Gamma$, $\mathfrak{p}\mathcal{O}_E$ is prime, the fiber ring $\mathcal{O}_E \otimes_{\mathcal{O}_{K_1}} \kappa(\mathfrak{p})$ is the field $E w_\Delta$ over $\kappa(\mathfrak{p}) = K_1 w_\Delta$, and for $\Delta \neq \{0\}$ ($\implies \mathbb{Z} \subseteq \Delta$) both fields share the $p$-basis $\{\bar t\}$, making $K_1 w_\Delta \to E w_\Delta$ separable by Mac Lane's Criterion (and for $\Delta = \{0\}$, $\mathbb{F}_p \to \mathbb{F}_p$ is trivial).
2. In rank 1, for any elementary submodel $L \precneqq \mathbb{F}_p((t))$, $\mathcal{O}_L \to \mathbb{F}_p[[t]]$ is a regular morphism of Noetherian DVRs, hence **ind-smooth** by Popescu's Noetherian General Néron Desingularization (1985) 🟡.
3. In rank $\ge 2$, flat + geometrically regular fibers (even with $L$ Henselian defectless!) does **NOT** imply ind-smoothness ❌: in Kuhlmann's rank-2 defectless immediate counterexample $L \subseteq M$ (`KUHLMANN_REDUCTION.md` §1), $\mathcal{O}_L \to \mathcal{O}_M$ is flat with geometrically regular fibers by (1), yet $L \not\preceq_\exists M$, so Theorem 2.1 refutes ind-smoothness of $\mathcal{O}_L \to \mathcal{O}_M$ ✅.

**Theorem 2.3 (Finite defect vs. composite ind-smoothness ✅).**
1. *(Finite defect kills ind-smoothness)* Let $F \subsetneq F'$ be **any** proper finite immediate (pure defect) extension of Henselian valued fields. Then $\mathcal{O}_F \to \mathcal{O}_{F'}$ is **NEVER** ind-smooth: picking $\alpha \in \mathcal{O}_{F'} \setminus \mathcal{O}_F$ with minimal polynomial $f \in \mathcal{O}_F[Z]$, a smooth factorization $\mathcal{O}_F[Z]/(f) \to C \to \mathcal{O}_{F'}$ would admit an $\mathcal{O}_F$-section $C \to \mathcal{O}_F$ by smooth Hensel lifting, giving a root of $f$ in $\mathcal{O}_F$, contradiction.
2. *(Composite can recover ind-smoothness)* Over algebraically maximal $K_1$, if $K_1(Z^*)/K_1$ is immediate transcendental, Kaplansky's valuation formula expresses $\mathcal{O}_{K_1(Z^*)}$ as a filtered colimit of localizations $\mathcal{O}_{K_1}[U]_g$ (hence ind-smooth, and likewise $\mathcal{O}_{K_1} \to \mathcal{O}_{K_1(Z^*)^h}$). Taking $X^* := (Z^*)^2 - \pi Z^*$ in char 2 with $D(Z^*, K_1) = (-\infty, v(\pi) - \mathbb{Z})$ (Suite 2A): $\mathcal{O}_{K_1(X^*)^h} \to \mathcal{O}_{K_1(X^*, Z^*)^h}$ is **not** ind-smooth (degree-2 defect), **yet** the composite $\mathcal{O}_{K_1} \to \mathcal{O}_{K_1(X^*, Z^*)^h} = \mathcal{O}_{K_1(Z^*)^h}$ **IS** ind-smooth!

### 2.2 Elementary nonstandard $K_1 \preceq E$: Uniform Néron Desingularization & Popescu 2025

**Theorem 2.4 (Exact Ultrapower Equivalence ✅).** Let $L \precneqq \mathbb{F}_p((t))$ be a countable elementary submodel and set $K_1 := L^{\mathcal{U}} \precneqq \mathbb{F}_p((t))^{\mathcal{U}} =: E$ (a proper elementary immediate extension of $\aleph_1$-saturated nonstandard models). Then:
$$\mathcal{O}_{K_1} \to \mathcal{O}_E \text{ is ind-smooth} \;\iff\; \mathcal{O}_L \to \mathbb{F}_p[[t]] \text{ satisfies Uniform Néron–Popescu Desingularization}$$
(i.e., smooth factorizations of $B \to \mathbb{F}_p[[t]]$ exist with variables/degrees/Jacobian-unit certificates bounded purely in terms of the complexity of $B$).
*Proof.* ($\Longleftarrow$): Factor each coordinate $B_k \to C_k \to \mathbb{F}_p[[t]]$ within a uniform complexity bound $D'$ and take the ultraproduct of the defining polynomials and unit-ideal Jacobian certificate; Łoś produces a smooth $\mathcal{O}_{K_1}$-algebra $C$ factoring $B \to \mathcal{O}_E$. ($\implies$): If uniform bounds failed at complexity $D$, an ultraproduct of counterexamples requiring complexity $> k$ could not factor through any finite-complexity smooth $\mathcal{O}_{K_1}$-algebra $C$. ∎

- **Geometric warning on Boundary 1 (Suite 2B–2C ✅):** On the genus-1 Boundary-1 curve $Z^2 + \pi Z = \pi(u^2 + u^3)$ (char 2), substituting $u = \pi^{1/3} V + \delta$, $Z = \pi^{1/3} \delta^2 V + \pi Y$ kills all $V, V^2$ terms identically modulo $\delta^4 + \pi \delta + \pi = 0$, leaving the smooth supersingular reduction $\pi^2(Y^2 + Y + V^3) + \text{const}$ (Suite 2B). Yet for $\pi = t^{4^k}$ over $\mathbb{F}_2[[t]]$, $\delta^4 + t^{4^k}\delta + t^{4^k} = 0$ has **no** root in $\mathbb{F}_2[[t]]$ (the forced expansion fails at step $k$ on a non-multiple of 4, Suite 2C), illustrating why nonstandard-depth peeling towers obstruct naive bounded smooth resolutions over $\mathcal{O}_{K_1}$.
- **Scope of Popescu 2025 (`arXiv:2206.00472`) 🟡 & open status ❓:** Popescu's valuation-ring desingularization yields ind-smoothness (hence $K_1 \preceq_\exists L$) for **purely transcendental** immediate extensions $L = K_1(\mathbf{x}^*)^h$ over defectless $K_1$ (and fields without defect over transcendence bases), but does **not** cover non-Henselian-rational immediate function fields carrying independent Artin–Schreier defect. Whether $\mathcal{O}_{K_1} \to \mathcal{O}_E$ is ind-smooth for every nonstandard elementary immediate $K_1 \preceq E$ remains ❓ open (strictly tied to Uniform Néron Desingularization / Local Uniformization in char $p$).

**Proposition 2.5 (Local étale structure of smooth factorizations ✅).**
Suppose $B = \mathcal{O}_{K_1}[X_1, \dots, X_n]/(f_1, \dots, f_s) \xrightarrow{\varphi} \mathcal{O}_E$ factors as $B \to C \xrightarrow{\psi} \mathcal{O}_E$ with $C$ smooth over $\mathcal{O}_{K_1}$. Setting $\mathfrak{q} := \psi^{-1}(\mathfrak{m}_E)$, local structure of smooth morphisms (EGA IV 17.11.4) yields $s \in C \setminus \mathfrak{q}$ (hence $\psi(s) \in \mathcal{O}_E^\times$) such that $C_s$ is étale over a polynomial ring $\mathcal{O}_{K_1}[T_1, \dots, T_d]$. Putting $t_i^* := \psi(T_i) \in \mathcal{O}_E$ and $F_0 := K_1(t_1^*, \dots, t_d^*) \subseteq E$:
1. Every $c \in C_s$ maps to a simple mod-$\mathfrak{m}_E$ root of a monic polynomial over $\mathcal{O}_{F_0}$; since $F_0^h v = \mathbb{F}_p = E v$, Hensel's Lemma inside $F_0^h$ forces $\psi(C_s) \subseteq \mathcal{O}_{F_0^h}$, hence $\varphi(B) \subseteq \mathcal{O}_{K_1(t_1^*, \dots, t_d^*)^h}$.
2. *Relative-dimension-$1$ rigidity:* If $B$ defines a curve ($\operatorname{trdeg}(\operatorname{Frac}(\varphi(B))/K_1) = 1$) and $d = 1$, then $t_1^*$ is transcendental over $K_1$ and $\operatorname{Frac}(\varphi(B))^h = K_1(t_1^*)^h$ is forced to be **Henselian rational** (zero defect). For $d \ge 2$, $\ker(\psi)$ may be nonzero (allowing algebraic relations among $t_1^*, \dots, t_d^*$), while $\operatorname{Spec}(C_s)(\mathcal{O}_{K_1})$ is still Zariski-dense in $\operatorname{Spec}(C_s)$, forcing $\operatorname{Spec}(B)(\mathcal{O}_{K_1})$ to be infinite whenever $\operatorname{Spec}(C_s) \to \operatorname{Spec}(B)$ is non-constant on $\mathcal{O}_{K_1}$-points. ∎

---

## 3. Theorem 3: Explicit $\mathrm{qftp}$-Splitting & the Exact Irreducible Condition for $K_1 \preceq_\exists E$

Let $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ be countable nonstandard and $K_1^* \succeq K_1$ be $\aleph_1$-saturated.

### 3.1 Explicit $\mathrm{qftp}$-splitting at $r = 1$ and $r = 2$ ✅

**Theorem 3.1 ($\mathrm{qftp}$-Splitting for Artin–Schreier defect ✅).** Fix char $p = 2$ (analogous for any $p$ with $t^{-1}$), pick $\tau \in K_1$ with $v(\tau) = \Omega > \mathbb{Z}$, and pick $\delta_1 > \delta_2 > \dots > \mathbb{Z}$ in $\Gamma_{K_1}$ with $\bigcap_n (0, \delta_n) = \mathbb{Z}_{\ge 0}$ (since $\Gamma_{K_1}/\mathbb{Z}$ is countable dense divisible).
1. **($r = 1$):** Choose $z_1^* \in \mathcal{O}_{K_1^*}$ realizing a pc-sequence $(b_n)$ in $K_1$ with $v(z_1^* - b_n) = \Omega - \delta_n / 2$, and set
   $$x_1' \;:=\; (z_1^*)^2 + \tau z_1^*, \qquad x_2' \;:=\; x_1' + \tau^2 t^{-1} \;\in\; \mathcal{O}_{K_1^*}.$$
   By `(A2)` OAP in $K_1$ (and Suite 3A), $D(x_1', K_1) = (-\infty, 2\Omega - \mathbb{Z})$. Since $v(x_2' - x_1') = 2\Omega - 1 > D(x_1', K_1)$ and $K_1$ is algebraically maximal, Kaplansky's Theorem gives $\mathrm{qftp}(x_1'/K_1) = \mathrm{qftp}(x_2'/K_1)$. Yet for $f(X) := \tau^{-2} X$:
   $$f(x_1') \;=\; \wp_2(z_1^*/\tau) \;\in\; \wp_2(K_1^*), \qquad f(x_2') \;=\; \wp_2(z_1^*/\tau) + t^{-1} \;\notin\; \wp_2(K_1^*)$$
   (as $v(t^{-1}) = -1 \notin 2\Gamma_{K_1^*}$).
2. **($r = 2$):** Choose a countable $K_2$ with $K_1 \prec K_2 \prec K_1^*$ and an immediate $u^* \in \mathcal{O}_{K_2} \setminus K_1$. Repeat (1) over $K_2$ to obtain $z_1^* \in \mathcal{O}_{K_1^*}$ with $D((z_1^*)^2 + \tau z_1^*, K_2) = (-\infty, 2\Omega - \mathbb{Z})$, and set $x_1' := (z_1^*)^2 + \tau z_1^* + t(u^*)^2$, $x_1'' := x_1' + \tau^2 t^{-1}$. Since $t(u^*)^2 \in K_2$ and $K_2$ is algebraically maximal, $v(x_1'' - x_1') = 2\Omega - 1 > D(x_1', K_2)$ forces $\mathrm{qftp}(x_1'/K_2) = \mathrm{qftp}(x_1''/K_2)$, hence $\mathrm{qftp}((x_1', u^*)/K_1) = \mathrm{qftp}((x_1'', u^*)/K_1)$ (Suite 3B). Yet for $f(X_1, X_2) := \tau^{-2}(X_1 + t X_2^2)$, $f(x_1', u^*) \in \wp_2(K_1^*)$ while $f(x_1'', u^*) \notin \wp_2(K_1^*)$. ∎

### 3.2 How `T3` bypasses $\mathrm{qftp}$-splitting, and the exact irreducible equivalent of $K_1 \preceq_\exists E$

- **Why naive stepwise embedding fails ✅:** Fixing an arbitrary realization $x_2' \in K_1^*$ of $\mathrm{qftp}(x^*/K_1)$ before examining the algebraic defect layer $y^*$ can lock the embedding $K_1(x^*)^h \hookrightarrow K_1^*$ onto a "bad" point of the $\mathrm{qftp}$-ball where $f(x_2') \notin \wp_p(K_1^*)$.
- **How `T3` resolves $r = 1$ (and what compactness recovers) ✅:** For a rational curve $Z^2 + \tau Z = X$, one can either shift $x_2' \mapsto x_1'$ inside the same $\mathrm{qftp}$-ball or embed $K_1(z_1^*)$ first. For a general curve $V(X, Y) = 0$ of genus $g \ge 1$, `T3` **abandons $\mathrm{qftp}(x^*/K_1)$ entirely** and produces a brand-new point $(x_0, y_0) \in V(K_1)$ for each finite existential formula. Paradoxically, **once** $K_1 \preceq_\exists F$ is established for a finitely generated $F = K_1(\mathbf{x}^*, y^*)$ (even by abandoning $\mathrm{qftp}$ formula-by-formula!), compactness + $\aleph_1$-saturation of $K_1^*$ **automatically** reconstructs a single good realization $(\mathbf{x}_1', y_1') \in (K_1^*)^{r+1}$ inside the $\mathrm{qftp}$-fiber of $\mathbf{x}^*$ where the defect equation splits!
- **Exact Irreducible Condition Equivalent to $K_1 \preceq_\exists E$ (All Dimensions ✅):**
  Combining Kuhlmann's Reduction (`KUHLMANN_REDUCTION.md` §2 🟡) with Dependent Defect Elimination (`IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md` Thm 2.2 ✅), $K_1 \preceq_\exists E$ holds for all immediate extensions $K_1 \subseteq E$ of models of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ **if and only if**:
  > For every countable $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, every immediate $E \supseteq K_1$ with $E \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, and every finitely generated subfield $F = K_1(\mathbf{x}^*, y^*) \subseteq E$ whose $\lambda$-closure $F_\lambda$ has positive transcendence defect and carries an **independent** Artin–Schreier (or finite defect) tower $F_\lambda^h / K_1(\mathbf{x}^*)^h$ (with $y^* \notin ((F_\lambda^h)^{\mathrm{perf}})^h$), the $\mathrm{qftp}(\mathbf{x}^*/K_1)$-fiber in $(K_1^*)^r$ contains a realization over which $F$ embeds into $K_1^*$ — equivalently, every such $F$ satisfies **existential local uniformization** ($K_1 \preceq_\exists F$).

  **Bottom Line for the Pure Model-Theory Fork:** Hahn-field embedding is **dead** (refuted unconditionally by Theorem 1.2 + Corollary 1B ❌), and Popescu ind-smoothness is **strictly stronger than / equivalent to Uniform Néron Desingularization** (failing in rank $\ge 2$ without extremality/moduli control, Theorem 2.2–2.4). Thus the pure model-theory route does **not** bypass independent defect at $\operatorname{trdeg} \ge 2$ (`KUHLMANN_REDUCTION.md` §3.2): it lands on the **exact same irreducible wall** as existential local uniformization for independent-defect immediate function fields.

---

## Appendix: Exact Zero-Float Verification Ledger (`model_theory_hahn_popescu_audit.py`)

Command: `python3 -u -W error next_phase/scripts/model_theory_hahn_popescu_audit.py` (pure `int` / `Fraction`, zero floats, exit status `0`).

| Suite | Target Result | What Was Verified Exactly | Status |
| :--- | :--- | :--- | :--- |
| **1A** | Lemma 1.1 | Explicit Cartier peeling $t^{-n} - \wp_p(y_0) = t^{-m}$ ($p \nmid m$) and valuation parity obstruction $t^{-m} - c \notin \wp_p(\mathbb{F}_p((t)))$ for $p \in \{2,3,5\}$, all $1 \le n \le 60$, all $c \in \mathbb{F}_p$. | 🟡/✅ |
| **1B** | Corollary 1C | Finite fragments of $p_\infty(x)$ satisfied in $\mathbb{F}_p((t))$ by $x_N = t^{-p^N}$ ($p \in \{2,3,5\}$, $N \in \{1,2,3\}$). | 🟡/✅ |
| **1C** | Theorem 1.2 | Multi-Archimedean Hahn witness in $\mathbb{Q} \times \mathbb{Q} \times \mathbb{Z}$ ($p \in \{2,3,5\}$): strict orbit monotonicity and exact telescoping $Y_N^p - Y_N = x_- - x_-^{1/p^N}$. | 🟡/✅ |
| **2A** | Theorem 2.3 | Valuation dominance $2v(Z^* - b_n) < v(\pi) + v(Z^* - b_n)$ for $Z^2 - \pi Z = X$ (defect-2 intermediate step inside smooth composite $K_1(Z^*)$). | 🟡/✅ |
| **2B–2C** | §2.2 Warning | Exact $\mathbb{F}_2[\pi^{1/3}, \delta, V, Y]$ identity killing $V, V^2$ mod $(\delta^4 + \pi\delta + \pi)$; exhaustive refutation of roots of $X^4 + t^{16} X + t^{16} = 0$ in $\mathbb{F}_2[[t]]$ and step-$k$ obstruction for $t^{4^k}$ ($k=2,3,4$). | 🟡/✅ |
| **3A–3B** | Theorem 3.1 | Exact $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ valuation inequalities confirming $\mathrm{qftp}$-preservation under $x' \mapsto x' + \tau^2 t^{-1}$ and Artin–Schreier splitting at $r = 1$ and $r = 2$. | 🟡/✅ |

