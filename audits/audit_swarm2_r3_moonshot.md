# Hostile Audit Report R3-6: `phase4_r4_cf_engine/MINIMUM_JACOBIAN_MOONSHOT.md` (`#58`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [MINIMUM_JACOBIAN_MOONSHOT.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/MINIMUM_JACOBIAN_MOONSHOT.md) (`@moonshot-bee`, Round 3 `#58`)
**Worker verification script:** [verify_moonshot_min_jac.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_moonshot_min_jac.py) — independently re-run: `c1=199 c2=165 c3=16 c4=39 c5=95 TOTAL=514`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**
**Hostile audit script:** [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py) (`Suite R3-6`, zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label / Tag | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **`Lemma MJ-0`** (Arbitrary-rank Multivariate Hensel via $c^{-2}\operatorname{adj}(A)F$) | L36–47 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight (zero division by $p$, handles $\gamma_F = \infty$ & arbitrary rank). |
| **`Theorem MJ-1(A)–(B)`** (All-Dim Minimum-Jacobian Principle, fine & coarse) | L51–98 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight across all $p \ge 2$, arbitrary codim $m \ge 1$, $\mu_2 = 0$, colon-factor $h(P_*) \neq 0$, and $E_0^q$-independence of $\{1, \bar t, \dots, \bar t^{q-1}\}$ needing only $E_0 \neq E_0^p$! |
| **`Theorem MJ-2(a)`** (Untwisted Hahn `(A2)` / coarse extremality $\implies$ all-dim `(R4)`) | L104–119 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight (clean colon ideal $((F_1,\dots,F_m):\mathfrak{p})$ + $\sigma_2$ scaling). |
| **`Proposition MJ-2.3`** (Kaplansky Factor-Set Obstruction & Twisted Rigidity) | L121–145 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | **100% airtight!** Explicit 2D non-embeddable $\mathbb{F}_p((t))(X, Y)$ via $M_j = (j-1)(j-1)!$ $p^{M_j}$-th powers killing arbitrary $m_0 \in \mathfrak{m}_w$, and $\widehat{\mathbb{Z}}/\mathbb{Z}$ torsion-free automorphism rigidity! |
| **`Theorem MJ-2(b)`** (Exact Twisted `BQ-w` $\iff \mu_{\min} \in \Gamma_E$ & $\mathrm{dcl}_{\Gamma_{v_2}}(K_1)$ criterion) | L147–160 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight (tiny nit L155: $(E, \bar v_2) \models \text{(A1)}$ holds directly from $K_1 \subseteq K_2 \models \text{(A1)}$ alone without needing `F4`'s `(A2)–(A4)`!). |
| **`Theorem MJ-3`** (All-Dim Arbitrary-Rank Cut-$\infty$ Closure) | L167–178 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight (zero spherical completeness, zero countable sequences, handles arbitrarily singular/non-reduced $P$). |
| **`Theorem MJ-4(a)–(b)`** (Coarse-to-Fine Étale Reduction & Infinite-Hahn Monomial Slope-Identity) | L182–206 | `[Proved here]` `(U-pbasis)`/`(C-complete)` | **`[Proved]`** | 100% airtight across all $n \ge 1$ and arbitrary infinite well-ordered Hahn coefficients. |
| **`Lemma MJ-4.5`** (2-Var Monoid-Homomorphism Specialization Lemma) | L210–239 | `[Proved here]` `(U-large)` | **`[Gap]`** (`Catch MJ4.5-1`) | Core monoid-homomorphism machinery is **TRUE**, **but** L229 assumes $u(z^*) = \delta^*$ in the irrational-cut case, overlooking the strict inequality $u(z^*) > \delta^*$ allowed by Hypothesis (2) L217 (which permits $z^* = 0$, $\theta^* > \mathbb{Q}$, or $\theta^* = q_0 + \varepsilon$ with infinitesimal $\varepsilon \in \Delta_{\mathrm{inf}} \setminus \{0\}$!). Clean 3-line fix proved & verified in `Suite R3-6A`! |
| **`Theorem MJ-5`** (3-Part Perfection & Compactness Obstruction) | L243–257 | `[Proved here]` / `[Cited]` / `[Open]` | **`[Proved]` / `[Cited]` / `[Open]`** | Sharp, exact, honest (`w(\sigma_k - \sigma_{k+1}) = \gamma_0/(k+1) \to 0^+$ verified). |
| **`Theorem MJ-6` & `Cor. MJ-6.1`** (Higher-Order $(r, s)$ Arc-Variational Inequality) | L265–286 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight (exact piecewise $\frac{1}{2r+1}$ vs $\frac{1}{r+1}$ and direct residue-arc lift). |
| **`Proposition MJ-6.2`** (No-Go on Variational Dimension Drop) | L289–299 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | 100% airtight (full-dim open ball of global minimizers + explicit $\mathbb{F}_2[[t]]$ witness). |
| **`Theorem MJ-7`** (Global Min-Jacobian + `active_mcap` Blowup Descent & Answer to `#42`) | L302–313 | `[Proved here]` / `[Open]` | **`[Proved]` / `[Open]`** | 100% airtight ($E = K_1 = \mathbb{F}_p((t))$ automatic by completeness of $\mathbb{F}_p((t))$; $t^{e_j}$-rescaling preserves $w_{\min J}$ at $k = 1$; all 5 benchmark bosses have smooth Step-0 points!). |
| **`Proposition MJ-8`** (All-Frobenius Exclusion Band & Perfect-Subfield Specialization) | L316–327 | `[Proved here]` `(U-pbasis)` | **`[Proved]`** `(U-pbasis)` | 100% airtight (including rank-$\ge 2$ sharpness). |

---

## Detailed Finding: `Catch MJ4.5-1` (`[Gap]` on `Lemma MJ-4.5`, L225 & L229)

1. **Missing strict-inequality subcases in L229 (Irrational cut $\delta_* \in \mathbb{R} \setminus \mathbb{Q}$, $u = w^*$):**
   Hypothesis (2) on L217 states the weak inequality $u(P(c_0 + x_1^*, y_1^*)) \ge u(P(x^*, y^*)) = \delta^*$, yet L229 asserts that $z^* := P(c_0 + x_1^*, y_1^*) \in s^{-C_P} E_0((M))$ has leading term $c_{a_0, b_0} s^{a_0} (x_1^*)^{b_0}$ with **$a_0 + b_0 \theta^* = \delta^*$**, deducing $\theta_{\mathbb{R}} = (\delta_* - a_0)/b_0 \in \mathbb{R}_{>0} \setminus \mathbb{Q}$. When the strict inequality $u(z^*) > \delta^*$ occurs, **three additional subcases** are possible:
   - **(i) $z^* = 0$:** Then $P(c_0 + x_1^*, y_1^*) = 0$ identically in $E_0((M))$, so ANY $\gamma \in I_0$ yields $P(c_0 + s^\gamma, y_\gamma) = 0$ with $w = +\infty > \delta_*$!
   - **(ii) $u(z^*) > \delta^*$ and $\theta^* > \mathbb{Q}$ (infinite cut):** Then $\mathcal{B} \subseteq \mathbb{Z}_{\ge 0}$, $I_0 = [R_0, +\infty) \cap \mathbb{Q}$ works identically to the rational-cut infinite case, and $a_0 + b_0\theta^* > \delta_*$ gives either $b_0 > 0$ (so $a_0 + b_0\gamma \to +\infty > \delta_*$) or $b_0 = 0, a_0 > \delta_*$.
   - **(iii) $u(z^*) > \delta^*$ and $\theta^* = q_0 + \varepsilon$ ($q_0 \in \mathbb{Q}_{>0}$, $\varepsilon \in \Delta_{\mathrm{inf}} \setminus \{0\}$ infinitesimal):** Because $S_b = \{a : a + b\theta^* \in \Sigma_+\}$ is **well-ordered** for every $b \in \mathcal{B}$, its minimum $a_{\min}(b)$ satisfies $a_{\min}(b) + b q_0 \ge 0$, and whenever $a_{\min}(b) + b q_0 = 0$ we automatically have $b\varepsilon > 0$, i.e. **$\operatorname{sign}(b) = \operatorname{sign}(\varepsilon)$**! Thus choosing a **one-sided rational neighborhood** $I_0 := [q_0 + \eta/2, q_0 + \eta] \cap \mathbb{Q}$ when $\varepsilon > 0$ (or $[q_0 - \eta, q_0 - \eta/2] \cap \mathbb{Q}$ when $\varepsilon < 0$) for sufficiently small $\eta \in \mathbb{Q}_{>0}$ still yields $\min_{b \in \mathcal{B}}(a_{\min}(b) + b\gamma) \ge \epsilon_* > 0$ for all $\gamma \in I_0$ AND $a_0 + b_0 \gamma > \delta_*$ (verified in `Suite R3-6A`)!
2. **Clarity nit on L225 (Universal property of Henselization):** Explicitly note that the valued $K_2$-embedding $(L = K_2(x_1^*), u) \hookrightarrow (E_0((s^{\mathbb{Q} \oplus \mathbb{Z}\theta^*})), u_H)$ ($x_1^* \mapsto s^{\theta^*}$) extends uniquely by the universal property of Henselization to a valued embedding $\psi^h : (L^h, u) \hookrightarrow (E_0((s^{\mathbb{Q} \oplus \mathbb{Z}\theta^*})), u_H)$, identifying $t_0, y_1^*, s^{C_P} P(c_0 + x_1^*, y_1^*)$ inside $E_0((M))$ while preserving $u$-valuations identically.
3. **Tiny nit on `Theorem MJ-2(b)` L155:** Note $(E, \bar v_2) \models \text{(A1)}$ follows directly from $K_1 \subseteq K_2 \models \text{(A1)}$ alone (convex subgroup $\Delta \ni 1$ is a $\mathbb{Z}$-group, coarsening residue of Henselian is Henselian, and mod-$p$ valuation forces $y_j \in \mathcal{O}_w$ in $x = \sum t^j y_j^p$), without needing `F4`'s `(A2)–(A4)`.

---

## Patch Checklist for `@moonshot-bee` to Reach 100% `[Proved]` Sign-Off

1. **`Catch MJ4.5-1` (`Lemma MJ-4.5` L225, L229, L237):** Add the 3-line handling of strict inequality $u(z^*) > \delta^*$ in the irrational-cut case ($z^* = 0$, $\theta^* > \mathbb{Q}$, and one-sided $I_0$ for $\theta^* = q_0 + \varepsilon$) plus the 1-line $\psi^h : L^h \hookrightarrow E_0((s^{\mathbb{Q} \oplus \mathbb{Z}\theta^*}))$ note on L225 (and tiny `MJ-2(b)` L155 nit).


---

## Post-Patch Re-Audit & Final Sign-Off (`#63`)

Re-audited patched [MINIMUM_JACOBIAN_MOONSHOT.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/MINIMUM_JACOBIAN_MOONSHOT.md) (`L155`, `L225–241`) and independently re-executed [verify_moonshot_min_jac.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_moonshot_min_jac.py):

1. **`Catch MJ4.5-1` (`Lemma MJ-4.5`, `L225–241`) — 100% SEALED:**
   - **Henselization embedding (`L225`):** Explicitly constructs the unique valued embedding $\psi^h : (L^h, u) \hookrightarrow (E_0((s^{\mathbb{Q} \oplus \mathbb{Z}\theta^*})), u_H)$ ($x_1^* \mapsto s^{\theta^*}$) via the universal property of Henselization, preserving $u$-valuations identically.
   - **Exhaustive cut trichotomy (`L227–233`):** Cleanly covers ALL cuts of $\theta^* \in \Gamma_{u, >0} \setminus \mathbb{Q}$: **(C1)** irrational real cut $\theta_{\mathbb{R}} \in \mathbb{R}_{>0} \setminus \mathbb{Q}$, **(C2)** infinite cut $\theta^* > \mathbb{Q}$, and **(C3)** one-sided rational / infinitesimal cut $\theta^* = q_0 + \varepsilon$ ($q_0 \in \mathbb{Q}_{\ge 0}$, $\varepsilon \in \Delta_{\mathrm{inf}} \setminus \{0\}$, with $\varepsilon > 0$ when $q_0 = 0$ — capturing positive infinitesimals $0 < \theta^* < \mathbb{Q}_{>0}$ as well!).
   - **Strict inequality $u_H(z^*) > \delta^*$ & $z^* = 0$ (`L234–241`):**
     - $z^* = 0$: handled directly ($w = +\infty$ at any $\gamma \in I_0$).
     - **(C1) & (C2):** Both equality $a_0 + b_0\theta_{\mathbb{R}} = \delta_*$ (where $(a_0, b_0)$ automatically has length $\le N_0$ and unique minimum among all terms) and strict inequality $a_0 + b_0\theta_{\mathbb{R}} > \delta_*$ / infinite cut $\theta^* > \mathbb{Q}$ are completely airtight.
     - **(C3) non-circular $\Sigma_+^{(0)} \sqcup \Sigma_+^{(1)}$ decomposition (`L230`, `L239–241`):** Splits $\Sigma_+ = \Sigma_+^{(0)} \sqcup \Sigma_+^{(1)}$ with $\mu_1 = \min_{\Sigma_+^{(1)}}(a + b q_0) > 0$, proves the $\gamma$-independent lower bound $\varphi_\gamma(m) \ge \frac{1}{2}(a + C_P + b q_0)$ on all of $I_0$, bounds $N_1 \le N_{1, \max}$ and $|b_1| \le B_1 = N_{1, \max} B_\Sigma$ independently of $\gamma$, proves well-orderedness of $Q_{\mathrm{surv}} \subset \mathbb{Q}_{>\delta_*}$ (hence $q_{\min} > \delta_*$ strictly in $\mathbb{R}$), and yields $w(P(c_0 + s^\gamma, y_\gamma)) > \delta_*$ for $0 < |\gamma - q_0| < \min(\eta_1, \frac{q_{\min} - \delta_*}{B_1 + 1})$. Zero circularity as $\epsilon_0(\gamma) \to 0$!
2. **`Theorem MJ-2(b)` (`L155`) Nit — SEALED:** Directly establishes $(E, \bar v_2) \models \text{(A1)}$ from $K_1 \subseteq K_2 \models \text{(A1)}$ alone without invoking `F4`'s `(A2)–(A4)`.
3. **Independent Script Verification:** `[ALL PASS MOONSHOT] c1=199 c2=165 c3=21 c4=39 c5=95 TOTAL=519`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`** (including `Suite 3C-bis` regression tests for $z^* = 0$, $\theta^* > \mathbb{Q}$, and (C3) at $(q_0, \operatorname{sign}\varepsilon) \in \{(1, +1), (1, -1), (0, +1)\}$). Hostile `Suite R3-6` (`50` checks, `347` total in [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py)): `EXIT=0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`.

### Final Status: **100% `[Proved]` — SIGNED OFF!**
All 14 claims (`Lemma MJ-0`, `Theorem MJ-1(A)–(B)`, `Theorem MJ-2(a)`, `Proposition MJ-2.3`, `Theorem MJ-2(b)`, `Theorem MJ-3`, `Theorem MJ-4(a)–(b)`, `Lemma MJ-4.5`, `Theorem MJ-5`, `Theorem MJ-6`, `Corollary MJ-6.1`, `Proposition MJ-6.2`, `Theorem MJ-7`, `Proposition MJ-8`) are **100% `[Proved]`** (with exact `[Cited]` / `[Open]` boundaries and exact `(U-large)` / `(U-pbasis)` / `(C-complete)` uniformity tags).
