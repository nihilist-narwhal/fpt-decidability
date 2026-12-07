# Pure Constant-Codimension ($k = 1$) `mw >= 2`-Guarded `active_mcap`, Non-Split Kaplansky Invariance & Arbitrary-Rank Jacobian Descent

- **Date:** 2026-12-05 (Hybrid Round 6 Formalization — Track 3, `p2-wild-explorer`)
- **Depends on (read-only):** [`phase4_r4_cf_engine/ACTIVE_MCAP_THEOREM_AND_STRESS.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/ACTIVE_MCAP_THEOREM_AND_STRESS.md) (`Theorem AM-1`, `Theorem AM-2`, `Proposition AM-3`), [`lab/LAB_R4_P2_SCALE_FREE.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R4_P2_SCALE_FREE.md), [`lab/LAB_R5_P2_BREAK_MACT.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R5_P2_BREAK_MACT.md).
- **Standalone exact zero-import verification script:** [`notes/verify_p2_pure_k1_alldim.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_pure_k1_alldim.py) (`PASS S1=304 S2=442 S3=8 S4=12 TOTAL=766`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT=0` under `/opt/homebrew/bin/python3 -u -W error`).
- **Epistemic hygiene:** Every claim carries an explicit `CF_SPINE` label (`[Proved here]`, `[Verified on examples]`, `[Cited]`, `[False]`, `[Open]`) and Pillar-2 uniformity tag `(U-large)` / `(U-pbasis)` / `(C-complete)`. Zero division by $p$; all derivatives are formal polynomial derivatives; $p = 2$, rank $\ge 2$ non-divisible $\Gamma_w$, and non-split twisted factor sets are handled explicitly.

---

## Summary Ledger

| Result | Statement Summary | Status | Uniformity | Verification |
| :--- | :--- | :--- | :--- | :--- |
| **`Theorem AM-4(a)`** | Origin-Shift Singular Multiplicity Lemma over $E = K_2 w$ ($0 < w_{\min J} < \infty \implies \operatorname{ord}_{\mathbf{0}}(F^{\mathrm{tr}}) \ge 2$ and $v_{\min}(P^{\mathrm{tr}}) \in \Gamma_{w,>0}$ finite, handling $z_j = 0$) | `[Proved here]` | `(U-large)` / `(U-pbasis)` | `S1A`, `S1C` |
| **`Theorem AM-4(b)`** | No-Anisotropic-Cone Lemma ($F_{m_0}$ anisotropic over $E = K_2 w \implies F^{\mathrm{tr}}$ has no root in $\mathfrak{m}_w^N \setminus \{\mathbf{0}\}$; hence $C(E) \neq \emptyset$) | `[Proved here]` | `(U-large)` | `S1B` (`289` checks) |
| **`Theorem AM-4(c)`** | Pure $k = 1$ `mw >= 2` Canonical-Fallback `active_mcap`: unconditional strict drop $w_{\min J}(F', P') \le w_{\min J}(F, P) - v_c$ in ALL dims $d \ge 1$, ALL $p \ge 2$, arbitrary rank $\Gamma_w$ (no $\lfloor v_j / v_c \rfloor$ needed!) | `[Proved here]` | `(U-large)` | `S1C` ($\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$, $p=2,3,5$) |
| **`Theorem AM-4(d)`** | Arbitrary-rank $\operatorname{Aut}(\Gamma_w)$-covariance of $(w_{\min J}, w_{\min J} < \delta_{\mathrm{alg}})$ + rank-1 scale-free strict monotonicity of $\kappa_{\mathrm{alg}} = w_{\min J} / \delta_{\mathrm{alg}}$ | `[Proved here]` | `(U-large)` | `S1C` + `lab_r4` |
| **`Theorem AM-5(a)`** | Exact Non-Split Kaplansky Factor-Set Invariance of pure $k = 1$ `mw >= 2`-guarded `active_mcap`, explicit cocycle-shift residue formula $\bar{u}_j = \alpha_j \alpha_c^{-w_j} \lambda_c(v_c, w_j)^{-1}$, & $p \nmid r$ `(5'')` coset-shift dichotomy | `[Proved here]` | `(U-pbasis)` | `S2B` |
| **`Theorem AM-5(b)`** | Non-triviality in $H^2(\mathbb{Z}[1/2], \mathbb{F}_2((t))^\times)$ of $c_\alpha(x, y) = t^{\kappa_\alpha(x,y)}$ for all $\alpha \in \mathbb{Z}_2 \setminus \mathbb{Z}$ (Class-2 periodic $\alpha = -1/3$ & Class-3 rigid $\alpha_{\mathrm{rig}} = \sum 2^{m!-1}$) + self-audit coboundary proof for Round-4 $C$ | `[Proved here]` | `(U-pbasis)` | `S2A` (`413` checks) |
| **`Theorem AM-5(c)`** | Exact 1-step symbolic `SMOOTH@1` resolution of `Zeno73_Benchmark16` ($F_{\mathrm{Zeno16}} = Z^2 + t W^2 + X^5 Y U$) at pure $k = 1$ (arbitrary $\Gamma_w$, arbitrary twist) | `[Proved here]` | `(U-pbasis)` | `S2C` |
| **`Proposition AM-6(a)-(b)`** | Audited Falsification Ledger: `m_act` monotonicity `[False]` (`B1–B5`, incl. global-min unweighted `B2` $2 \to 6$ while $m_0 = 2 \to 2$); Round-4 `mw > 0` guard `[False]` (`B6–B7` mod-$p$ Euler flat stalls $11 \to 11, 21 \to 21$, sealed by `mw >= 2`) | `[Proved here]` | `(U-large)` / `(U-pbasis)` | `S3A–S3D` (`8` checks) |
| **`Proposition AM-6(c)`** | Pure $k = 1$ certifications of `F_{R3wall}` (`SMOOTH@5`, exact $\mathbb{Q}(\sqrt{2})$ & $\mathbb{F}_2(t)$) and Dim-5 non-cylindrical wild AS 5-folds (`D5_W1` exact symbolic `SMOOTH@5` in 6 vars; `D5_W2`, `D5_W3` `EXIT2@3`) | `[Verified on examples]` | `(U-pbasis)` | `S4A–S4B` (`12` checks) + `lab_r5` |
| **Residual Termination Wall** | Ruling out valuation-locked $m_{\mathbf{w}} = 2$ Zeno cascades ($\sum v_{c_n} < \infty$) on arbitrary twisted `(A1)+(A2)` models without `MJ-7` / `(R4)` | `[Open]` | — | Matches `#71`/`#81` `(Z1)–(Z4)` |

---

## 1. `Theorem AM-4`: Pure $k = 1$ `mw >= 2` Canonical-Fallback `active_mcap` & Arbitrary-Rank Monotone Jacobian Descent

### Setup (`(U-large)` / `(U-pbasis)`)
Let $p \ge 2$ be any prime, let $K_1$ be any field of characteristic $p$, and let $(K_2, w)$ be any valued field extension of $K_1$ on which $w|_{K_1} = 0$, with valuation ring $\mathcal{O}_w$, maximal ideal $\mathfrak{m}_w$, value group $\Gamma_w$ (**arbitrary rank**, not assumed Archimedean or divisible), and residue field $E := K_2 w \supseteq K_1$. We assume $E$ embeds as a coefficient subfield $E \hookrightarrow \mathcal{O}_w$ lifting the residue map $\mathcal{O}_w \twoheadrightarrow E$ (so **$E \cap \mathfrak{m}_w = \{0\}$**; this holds **automatically** when $E = K_1$ by $w|_{K_1} = 0$ [`(U-large)`] and for complete/Hahn valued extensions [`(C-complete)`], and serves as an explicit coefficient-field hypothesis when $E \supsetneq K_1$ in non-complete Henselian `(U-pbasis)` models).

Let $N = d + 1 \ge 2$, let $F \in K_1[y_1, \dots, y_N] \setminus \{0\}$ (more generally $F \in E[y_1, \dots, y_N] \setminus \{0\}$), and let $P = (a_1, \dots, a_N) \in \mathcal{O}_w^N$ satisfy $F(P) = 0$. Define the minimal Jacobian valuation
$$w_{\min J}(F, P) \;:=\; \min_{1 \le j \le N} w\bigl(\partial_{y_j} F(P)\bigr) \;\in\; \Gamma_{w, \ge 0} \cup \{+\infty\},$$
where $\partial_{y_j} F$ denotes the formal polynomial derivative (valid in every characteristic $p \ge 2$).

---

### `Theorem AM-4` (`[Proved here]`, `(U-large)` for $E = K_1$; `(C-complete)` or `(U-pbasis)` with coefficient subfield $E \hookrightarrow \mathcal{O}_w$ when $E \supsetneq K_1$)

#### (a) Origin-Shift Singular Multiplicity Lemma (`[Proved here]`)
Let $\bar{P} = (\bar{a}_1, \dots, \bar{a}_N) \in E^N$ be the unique residue tuple ($a_j - \bar{a}_j \in \mathfrak{m}_w$), and set $F^{\mathrm{tr}}(\mathbf{z}) := F(\bar{P} + \mathbf{z}) \in E[z_1, \dots, z_N]$ and $P^{\mathrm{tr}} := P - \bar{P} \in \mathfrak{m}_w^N$. (When $E = K_1$, $F^{\mathrm{tr}} \in K_1[z_1, \dots, z_N]$ preserves $K_1$-rationality.) Then:
1. $w_{\min J}(F^{\mathrm{tr}}, P^{\mathrm{tr}}) = w_{\min J}(F, P)$ and $F^{\mathrm{tr}}(\mathbf{0}) = 0$.
2. If $w_{\min J}(F, P) > 0$, then **$m_0 := \operatorname{ord}_{\mathbf{0}}(F^{\mathrm{tr}}) \ge 2$ unconditionally**.
3. If in addition $w_{\min J}(F, P) < +\infty$, then $P^{\mathrm{tr}} \neq \mathbf{0}$, so
   $$v_{\min}(P^{\mathrm{tr}}) \;:=\; \min_{1 \le j \le N} w\bigl(z_j(P^{\mathrm{tr}})\bigr) \;\in\; \Gamma_{w, > 0}$$
   is **strictly positive and finite** (even if some proper subset of coordinates satisfies $z_j(P^{\mathrm{tr}}) = 0$, i.e., $w(z_j) = +\infty$).

**Proof.**
1. By the formal chain rule for $\mathbf{y} = \bar{P} + \mathbf{z}$, $\partial_{z_j} F^{\mathrm{tr}}(\mathbf{z}) = (\partial_{y_j} F)(\bar{P} + \mathbf{z})$, so evaluating at $P^{\mathrm{tr}}$ gives $\partial_{z_j} F^{\mathrm{tr}}(P^{\mathrm{tr}}) = \partial_{y_j} F(P)$ for every $j$, hence $w_{\min J}(F^{\mathrm{tr}}, P^{\mathrm{tr}}) = w_{\min J}(F, P)$. Since $P^{\mathrm{tr}} \in \mathfrak{m}_w^N$, $F^{\mathrm{tr}}(\mathbf{0}) \equiv F^{\mathrm{tr}}(P^{\mathrm{tr}}) = F(P) = 0 \pmod{\mathfrak{m}_w}$; since $F^{\mathrm{tr}}(\mathbf{0}) \in E$ and $E \cap \mathfrak{m}_w = \{0\}$, $F^{\mathrm{tr}}(\mathbf{0}) = 0$.
2. Suppose $w_{\min J}(F, P) > 0$. For every $j \in \{1, \dots, N\}$, $\partial_{z_j} F^{\mathrm{tr}}(\mathbf{0}) \in E$ satisfies $\partial_{z_j} F^{\mathrm{tr}}(\mathbf{0}) \equiv \partial_{z_j} F^{\mathrm{tr}}(P^{\mathrm{tr}}) \equiv 0 \pmod{\mathfrak{m}_w}$. Hence $\partial_{z_j} F^{\mathrm{tr}}(\mathbf{0}) \in E \cap \mathfrak{m}_w = \{0\}$ for all $j$. Every constant and degree-$1$ coefficient of $F^{\mathrm{tr}}$ vanishes, so $m_0 = \operatorname{ord}_{\mathbf{0}}(F^{\mathrm{tr}}) \ge 2$.
3. If $P^{\mathrm{tr}} = \mathbf{0}$, then $\partial_{z_j} F^{\mathrm{tr}}(P^{\mathrm{tr}}) = \partial_{z_j} F^{\mathrm{tr}}(\mathbf{0}) = 0$ for all $j$ by (2), contradicting $w_{\min J}(F, P) < +\infty$. Hence some $z_j(P^{\mathrm{tr}}) \in \mathfrak{m}_w \setminus \{0\}$ has finite valuation $0 < w(z_j) < +\infty$, making $v_{\min}(P^{\mathrm{tr}}) \in \Gamma_{w, > 0}$ finite. $\blacksquare$

---

#### (b) No-Anisotropic-Cone Lemma (`[Proved here]`, `(U-large)`)
Let $F^{\mathrm{tr}} \in E[z_1, \dots, z_N] \setminus \{0\}$ have homogeneous leading form $F_{m_0}$ of degree $m_0 = \operatorname{ord}_{\mathbf{0}}(F^{\mathrm{tr}}) \ge 1$. If $F_{m_0}$ is **anisotropic over $E$** ($F_{m_0}(\mathbf{u}) = 0$ for $\mathbf{u} \in E^N \implies \mathbf{u} = \mathbf{0}$), then $F^{\mathrm{tr}}$ admits **no nonzero solution $P^{\mathrm{tr}} \in \mathfrak{m}_w^N \setminus \{\mathbf{0}\}$** in any valued extension $(K_2, w)$ with $K_2 w = E$.

In particular, whenever $0 < w_{\min J}(F, P) < +\infty$, the projective tangent cone $C := \{F_{m_0} = 0\} \subset \mathbb{P}^{N-1}_E$ is necessarily nonempty over $E$: **$C(E) \neq \emptyset$**.

**Proof.**
Suppose $P^{\mathrm{tr}} = (z_1, \dots, z_N) \in \mathfrak{m}_w^N \setminus \{\mathbf{0}\}$ satisfies $F^{\mathrm{tr}}(P^{\mathrm{tr}}) = 0$. Pick $c \in \{1, \dots, N\}$ attaining $v_c := \min_j w(z_j) \in \Gamma_{w, > 0}$ (finite since $P^{\mathrm{tr}} \neq \mathbf{0}$). Set $u_j := z_j / z_c \in \mathcal{O}_w$ for all $j$ (so $u_c = 1$ and $u_j = 0$ if $z_j = 0$). Writing $F^{\mathrm{tr}} = F_{m_0} + \sum_{r > m_0} F_r$ and dividing $F^{\mathrm{tr}}(P^{\mathrm{tr}}) = 0$ by $z_c^{m_0} \neq 0$ gives
$$F_{m_0}(u_1, \dots, u_N) + \sum_{r > m_0} z_c^{r - m_0} F_r(u_1, \dots, u_N) \;=\; 0.$$
Reducing modulo $\mathfrak{m}_w$ yields $F_{m_0}(\bar{u}_1, \dots, \bar{u}_N) = 0$ in $E$ with $\bar{u}_c = 1 \neq 0$, contradicting anisotropy of $F_{m_0}$ over $E$. Combining with Part (a.3) gives $C(E) \neq \emptyset$ whenever $0 < w_{\min J}(F, P) < +\infty$. $\blacksquare$

---

#### (c) Pure $k = 1$ `mw >= 2` Canonical-Fallback `active_mcap` & Unconditional Strict Drop (`[Proved here]`, `(U-large)`)
Assume $0 < w_{\min J}(F, P) < +\infty$, and replace $(F, P)$ by $(F^{\mathrm{tr}}, P^{\mathrm{tr}})$ from Part (a) (so $P^{\mathrm{tr}} \in \mathfrak{m}_w^N \setminus \{\mathbf{0}\}$ and $m_0 = \operatorname{ord}_{\mathbf{0}}(F^{\mathrm{tr}}) \ge 2$). Call a pair $(c, \mathbf{w}) \in \{1, \dots, N\} \times \mathbb{Z}_{\ge 0}^N$ **admissible at $P^{\mathrm{tr}}$** if:
1. $w_c = 1$ and $v_c := w(z_c(P^{\mathrm{tr}})) \in \Gamma_{w, > 0}$ is finite;
2. $w_j v_c \le w(z_j(P^{\mathrm{tr}}))$ in $\Gamma_w \cup \{+\infty\}$ for every $j \in \{1, \dots, N\}$ (using the convention $w_j v_c < +\infty$ whenever $z_j(P^{\mathrm{tr}}) = 0$).

*(Notice: Condition (2) never invokes a floor function $\lfloor v_j / v_c \rfloor$, so it is well-defined in **arbitrary-rank** non-Archimedean value groups $\Gamma_w$ where $\lfloor v_j / v_c \rfloor$ does not exist!)*

Define the **Pure $k = 1$ `mw >= 2` Canonical-Fallback `active_mcap` Step**:
- **Primary (`active_mcap`) candidate:** Attempt an admissible pair $(c, \mathbf{w})$ centered in the valuation-leading active cone $\mathrm{act}(F^{\mathrm{tr}}, P^{\mathrm{tr}})$ (with $v_c = \min_{i \in \mathrm{act}} v_i$) satisfying the `Theorem AM-1(b)` weight cap:
  $$m_{\mathbf{w}}(F^{\mathrm{tr}}) \;\ge\; 2 \qquad \text{and} \qquad 0 \;\le\; w_j \;\le\; m_{\mathbf{w}}(F^{\mathrm{tr}}) - 1 \quad \forall j \neq c.$$
  (Note that `op5` Cartier graphing is **disabled** outside the pure-$p$-power `Prop. AM-3` boundary, keeping codimension strictly **$k = 1$**.)
- **`mw >= 2` Canonical-Fallback Guard:** Whenever the primary candidate fails to satisfy $m_{\mathbf{w}}(F^{\mathrm{tr}}) \ge 2$ (covering both $m_{\mathbf{w}} = 0$ when an inactive coordinate has $v_j < v_c$, and $m_{\mathbf{w}} = 1$ mod-$p$ Euler flat stalls `B6`–`B7`) or violates $w_j \le m_{\mathbf{w}} - 1$, fall back to the **canonical global-min unweighted blowup**:
  $$c_{\mathrm{can}} \;\in\; \operatorname{argmin}_{1 \le j \le N} w\bigl(z_j(P^{\mathrm{tr}})\bigr), \qquad \mathbf{w}_{\mathrm{can}} \;=\; (1, 1, \dots, 1).$$

**Conclusion (`[Proved here]`):**
1. The canonical fallback $(c_{\mathrm{can}}, \mathbf{w}_{\mathrm{can}})$ is **always admissible** (since $v_{c_{\mathrm{can}}} = v_{\min}(P^{\mathrm{tr}}) \in \Gamma_{w, > 0}$ is finite by Part (a.3) and $1 \cdot v_{c_{\mathrm{can}}} \le w(z_j)$ for all $j$, including $z_j = 0$) and satisfies $m_{\mathbf{w}_{\mathrm{can}}}(F^{\mathrm{tr}}) = m_0 \ge 2$ and $1 \le m_0 - 1$.
2. Letting $z_j = z_c^{w_j}(\bar{u}_j + z_j')$ ($j \neq c$, with $\bar{u}_j = \overline{z_j / z_c^{w_j}} \in E$ and $z_j' \in \mathfrak{m}_w$; if $z_j = 0$ then $\bar{u}_j = 0, z_j' = 0$) and $F' := z_c^{-m_{\mathbf{w}}} F^{\mathrm{tr}}(\dots) \in E[z_1', \dots, z_N']$ at constant codimension **$k = 1$**, we have $F'(P') = 0$ and **unconditionally** (for ALL $d \ge 1$, ALL $p \ge 2$, and ALL value groups $\Gamma_w$):
   $$w_{\min J}(F', P') \;\le\; w_{\min J}(F, P) - \bigl(m_{\mathbf{w}} - \max_{j \neq c} w_j\bigr) v_c \;\le\; w_{\min J}(F, P) - v_c \;<\; w_{\min J}(F, P).$$
   In the canonical fallback branch, the drop sharpens to $w_{\min J}(F', P') \le w_{\min J}(F, P) - (m_0 - 1) v_{c_{\mathrm{can}}}$.

**Proof.**
By Part (a.1), $w_{\min J}(F^{\mathrm{tr}}, P^{\mathrm{tr}}) = w_{\min J}(F, P)$. In both the primary branch and the canonical fallback branch, the selected admissible tuple $(c, \mathbf{w})$ satisfies $m_{\mathbf{w}} := m_{\mathbf{w}}(F^{\mathrm{tr}}) \ge 2$ and $0 \le w_j \le m_{\mathbf{w}} - 1$ for all $j \neq c$. Since $P^{\mathrm{tr}}$ is an exact zero of $F^{\mathrm{tr}}$ with $z_c(P^{\mathrm{tr}}) \neq 0$, $F'(P') = z_c^{-m_{\mathbf{w}}} F^{\mathrm{tr}}(P^{\mathrm{tr}}) = 0$. Applying `Theorem AM-1(b)` (`ACTIVE_MCAP_THEOREM_AND_STRESS.md`, `[Proved here]` for all $p \ge 2$, all $N \ge 2$, all ordered abelian groups $\Gamma_w$, via the exact non-center chain rule and weighted Euler identity at $F^{\mathrm{tr}}(P^{\mathrm{tr}}) = 0$ — which holds verbatim even when some $z_j(P^{\mathrm{tr}}) = 0$) yields
$$w_{\min J}(F', P') \;\le\; w_{\min J}(F^{\mathrm{tr}}, P^{\mathrm{tr}}) - \bigl(m_{\mathbf{w}} - \max_{j \neq c} w_j\bigr) v_c \;\le\; w_{\min J}(F, P) - v_c,$$
and since $v_c \in \Gamma_{w, > 0}$, $w_{\min J}(F', P') < w_{\min J}(F, P)$ strictly in $\Gamma_w$. For $\mathbf{w}_{\mathrm{can}} = (1, \dots, 1)$, $m_{\mathbf{w}_{\mathrm{can}}} = m_0$ and $\max_{j \neq c} w_j = 1$, giving $-(m_0 - 1) v_{c_{\mathrm{can}}}$. $\blacksquare$

---

#### (d) Arbitrary-Rank $\operatorname{Aut}(\Gamma_w)$-Covariance & Rank-1 Scale-Free Monotonicity of $\kappa_{\mathrm{alg}}$ (`[Proved here]`, `(U-large)`)
Let $\delta_{\mathrm{alg}}(P)$ be any birational invariant of the function field $E(P)$ taking values in $\Gamma_{w, > 0}$ (or a positive Dedekind cut in $\Gamma_w$; concretely, the algebraic-breadth threshold of `Theorem A` / `Theorem 4.1`). Since each blowup $P \mapsto P'$ is a birational change of coordinates over $E$, $E(P') = E(P)$ and therefore **$\delta_{\mathrm{alg}}(P') = \delta_{\mathrm{alg}}(P)$**.
1. **Arbitrary rank $\Gamma_w$ (no division in $\Gamma_w$):** Under every step of Part (c), $w_{\min J}(F', P') \le w_{\min J}(F, P) - v_c < w_{\min J}(F, P)$ in $\Gamma_w$, and both the strict inequality $w_{\min J}' < w_{\min J}$ and the `Exit 2` stopping predicate $w_{\min J}(F, P) < \delta_{\mathrm{alg}}(P)$ are **100% covariant under every order-automorphism $\phi \in \operatorname{Aut}(\Gamma_w, +, <)$**.
2. **Rank 1 (or any Archimedean quotient $\Delta_1 / \Delta_2 \hookrightarrow (\mathbb{R}, +)$ containing $w_{\min J}$ and $\delta_{\mathrm{alg}}(P)$):** The dimensionless ratio
   $$\kappa_{\mathrm{alg}}(F, P) \;:=\; \frac{w_{\min J}(F, P)}{\delta_{\mathrm{alg}}(P)} \;\in\; \mathbb{R}_{\ge 0}$$
   is **100% scale-free** (invariant under every positive rescaling $w \mapsto \lambda w$, $\lambda \in \mathbb{R}_{>0}$), **strictly decreasing** at every step ($\kappa_{\mathrm{alg}}(F', P') \le \kappa_{\mathrm{alg}}(F, P) - v_c / \delta_{\mathrm{alg}}(P) < \kappa_{\mathrm{alg}}(F, P)$), and satisfies $\kappa_{\mathrm{alg}}(F, P) < 1 \iff w_{\min J}(F, P) < \delta_{\mathrm{alg}}(P)$ (`Exit 2`).

**Proof.** Immediate from Part (c) and $\delta_{\mathrm{alg}}(P') = \delta_{\mathrm{alg}}(P)$. $\blacksquare$

---

## 2. `Theorem AM-5`: Exact Non-Split Kaplansky Factor-Set Invariance & Symbolic `Zeno-7/3` `SMOOTH@1`

### Twisted Hahn Field Setup (`(U-pbasis)`)
Let $E_0$ be a field of characteristic $p \ge 2$, let $\Gamma$ be an ordered abelian group, and let $c : \Gamma \times \Gamma \to E_0^\times$ be a symmetric normalized $2$-cocycle:
$$c(\alpha, \beta) = c(\beta, \alpha), \qquad c(0, \alpha) = 1, \qquad c(\alpha, \beta) c(\alpha + \beta, \gamma) = c(\alpha, \beta + \gamma) c(\beta, \gamma).$$
Let $K_c := E_0((s^\Gamma; c))$ be the commutative twisted Hahn field with multiplication $s^\alpha \cdot s^\beta = c(\alpha, \beta) s^{\alpha + \beta}$, canonical valuation $w_c(\sum a_\gamma s^\gamma) = \min\{\gamma : a_\gamma \neq 0\}$, and residue field $K_c w_c = E_0$ (with canonical section $E_0 \hookrightarrow \mathcal{O}_{w_c}$, $E_0 \cap \mathfrak{m}_{w_c} = \{0\}$).

For any $\gamma \in \Gamma$ and integer $w \ge 1$, define the **$w$-th power cocycle factor**
$$\lambda_c(\gamma, w) \;:=\; \prod_{r=1}^{w - 1} c(r \gamma, \gamma) \;\in\; E_0^\times \qquad (\lambda_c(\gamma, 1) := 1),$$
so that $(s^\gamma)^w = \lambda_c(\gamma, w)\, s^{w\gamma}$ in $K_c$.

---

### `Theorem AM-5` (`[Proved here]`, `(U-pbasis)`)

#### (a) Exact Non-Split Kaplansky Factor-Set Invariance & Cocycle-Shift Coset Dichotomy (`[Proved here]`)
Let $F \in E_0[y_1, \dots, y_N] \setminus \{0\}$ and $P \in \mathcal{O}_{w_c}^N$ with $F(P) = 0$ and $0 < w_{\min J}(F, P) < +\infty$. Then:
1. **Zero-Splitting Dependence:** `Theorem AM-4` (Parts (a)–(d)) applies verbatim to $(K_c, w_c)$ **regardless of whether $[c] \in H^2(\Gamma, E_0^\times)$ is trivial or non-split**. Every step of pure $k = 1$ `mw >= 2`-guarded `active_mcap` stays in $E_0[\mathbf{z}']$ and strictly drops $w_{\min J}(F', P') \le w_{\min J}(F, P) - v_c$.
2. **Exact Cocycle-Shift Residue Law:** Write $z_c = \alpha_c s^{v_c}(1 + \varepsilon_c)$ and $z_j = \alpha_j s^{v_j}(1 + \varepsilon_j)$ with $\alpha_c, \alpha_j \in E_0^\times$ and $\varepsilon_c, \varepsilon_j \in \mathfrak{m}_{w_c}$. Whenever $v_j = w_j v_c$ ($w_j \ge 1$), the quotient $z_j / z_c^{w_j} \in \mathcal{O}_{w_c}^\times$ has exact residue in $E_0^\times$ given by
   $$\bar{u}_j \;:=\; \overline{\frac{z_j}{z_c^{w_j}}} \;=\; \frac{\alpha_j}{\alpha_c^{w_j}} \cdot \lambda_c(v_c, w_j)^{-1} \;\in\; E_0^\times,$$
   and $z_j' := z_j / z_c^{w_j} - \bar{u}_j \in \mathfrak{m}_{w_c}$. (When $v_j > w_j v_c$, $\bar{u}_j = 0$.)
3. **Explicit $p \nmid r$ Cocycle-Shift Dichotomy on `(5'')` Cartier Shifts:** Suppose $E_0 = \mathbb{F}_p((t))$ (imperfect $p$-basis $\{t\}$) and a cocycle shift $\bar{u}_j \in E_0^\times$ introduces a factor $t^r$ with $p \nmid r$ onto a $p$-th-power active monomial (e.g. via $c(v_c, v_c) = t$, so $\lambda_c(v_c, 2) = t$ at $p = 2$). Then:
   - In the unique $p$-basis decomposition $F'(\mathbf{z}') = \sum_{s=0}^{p-1} t^s G_s(\mathbf{z}')^p + R(\mathbf{z}')$ over $E_0^p$, multiplying a $p$-th-power term $A(\mathbf{z}')^p$ by $t^r$ moves it **out of the $t^0$-coset into the $t^{r \bmod p}$-coset**.
   - By $E_0^p$-linear independence of $\{1, t, \dots, t^{p-1}\}$, no single-coset polynomial shift $z_k' \mapsto \tilde{z}_k + a(\mathbf{z}')$ ($a \in E_0[\mathbf{z}']$) can cancel a $t^0$-coset $p$-th power against a $t^{r \bmod p}$-coset $p$-th power ($r \not\equiv 0 \pmod p$).
   - Conversely, by the **twisted Slot Lemma** below, whenever the active face $\operatorname{in}_{w_c}(F', P') = \sum_{s=0}^{p-1} t^s G_{s,\mathrm{act}}(\mathbf{z}')^p$ contains no non-$p$-power remainder term from $R$ (so its valuation $V_0$ lies in $p\Gamma$), **each $t^s$-coset must cancel independently at valuation $V_0/p$** ($w_c(G_{s,\mathrm{act}}(P')) > V_0/p$ for every $s = 0, \dots, p-1$). In particular, **no single active $p$-th-power monomial** shifted into the $t^{r \bmod p}$-coset can stand alone in the active face at $P'$: either at least two active monomials inside that **same** $t^{r \bmod p}$-coset cancel each other (restoring an exact same-coset `(5'')` polynomial shift over $E_0$), or a non-$p$-power remainder term from $R$ enters the active face at valuation $V_0$.

**Proof.**
(1) `Theorem AM-4` uses only the axioms of a valued field $(K_2, w)$ with coefficient subfield $E \hookrightarrow \mathcal{O}_w$ satisfying $E \cap \mathfrak{m}_w = \{0\}$, which hold for every commutative twisted Hahn field $(K_c, w_c)$ regardless of $[c] \in H^2(\Gamma, E_0^\times)$.
(2) By induction on $w \ge 1$ using associativity of $K_c$, $(s^{v_c})^w = \bigl(\prod_{r=1}^{w-1} c(r v_c, v_c)\bigr) s^{w v_c} = \lambda_c(v_c, w) s^{w v_c}$. Hence $z_c^{w_j} = \alpha_c^{w_j} \lambda_c(v_c, w_j) s^{w_j v_c} (1 + \tilde{\varepsilon}_c)$ with $\tilde{\varepsilon}_c \in \mathfrak{m}_{w_c}$. Since $v_j = w_j v_c$, multiplying by $(s^{w_j v_c})^{-1}$ cancels $s^{w_j v_c}$ with cocycle ratio $1$ (by $s^{w_j v_c} \cdot (s^{w_j v_c})^{-1} = 1$), leaving residue $\alpha_j \alpha_c^{-w_j} \lambda_c(v_c, w_j)^{-1} \in E_0^\times$ and $z_j' \in \mathfrak{m}_{w_c}$.
(3) The coset shift and non-cancellation across distinct $t^s$-cosets follow immediately from $E_0 = \bigoplus_{s=0}^{p-1} t^s E_0^p$ and $(z_k' + a)^p = z_k'^p + a^p$ in char $p$. For the dichotomy (**twisted Slot Lemma**): let $V_0 \in \Gamma$ be the valuation of $\operatorname{in}_{w_c}(F', P')$. If $\operatorname{in}_{w_c}(F', P') = \sum_{s=0}^{p-1} t^s G_{s,\mathrm{act}}(\mathbf{z}')^p$ contains no term from $R$, then $V_0 \in p\Gamma$; writing $G_{s,\mathrm{act}}(P') = c_s s^{V_0/p} + (\text{val} > V_0/p)$ with $c_s \in E_0$, char-$p$ additivity of the $p$-th power and $F'(P') = 0$ give
$$\operatorname{coeff}_{s^{V_0}}\!\bigl(\operatorname{in}_{w_c}(F', P')(P')\bigr) \;=\; \lambda_c(V_0/p, p) \cdot \sum_{s=0}^{p-1} t^s c_s^p \;=\; 0.$$
Since $\lambda_c(V_0/p, p) \in E_0^\times$ is a **common nonzero unit** independent of $s$ and $\{1, t, \dots, t^{p-1}\}$ are $E_0^p$-linearly independent, **$c_s = 0$ for every $s = 0, \dots, p-1$ separately** (i.e., $w_c(G_{s,\mathrm{act}}(P')) > V_0/p$ for each $s$). In particular, if a single active $p$-th-power monomial were the sole active term in the $t^{r \bmod p}$-coset, its leading coefficient $c_{r \bmod p} \in E_0^\times$ would be nonzero, contradiction; hence either $\ge 2$ terms inside the $t^{r \bmod p}$-coset cancel it, or a remainder term from $R$ enters $\operatorname{in}_{w_c}(F', P')$. $\blacksquare$

---

#### (b) Explicit Provably Non-Split $\mathbb{Z}_2$-Cocycle Construction & Round-4 Coboundary Self-Audit (`[Proved here]`, `(U-pbasis)`)
Let $p = 2$, $E_0 = \mathbb{F}_2((t))$, and $\Gamma = \mathbb{Z}[1/2]$. For any $2$-adic integer $\alpha \in \mathbb{Z}_2$, the map $x \mapsto \alpha x \bmod \mathbb{Z}_2$ defines a group homomorphism $\mathbb{Z}[1/2] \to \mathbb{Q}_2 / \mathbb{Z}_2 \cong \mathbb{Z}[1/2] / \mathbb{Z}$. Let $\rho_\alpha(x) \in [0, 1) \cap \mathbb{Z}[1/2]$ be the unique representative of $\alpha x \bmod \mathbb{Z}$, and define
$$\kappa_\alpha(x, y) \;:=\; \rho_\alpha(x) + \rho_\alpha(y) - \rho_\alpha(x + y) \;\in\; \{0, 1\}, \qquad c_\alpha(x, y) \;:=\; t^{\kappa_\alpha(x, y)} \;\in\; E_0^\times.$$

1. **Exact Non-Split Theorem (`[Proved here]`):** For every $\alpha \in \mathbb{Z}_2$, $c_\alpha$ is a symmetric normalized $2$-cocycle on $\mathbb{Z}[1/2]$, and its cohomology class $[c_\alpha] \in H^2(\mathbb{Z}[1/2], E_0^\times)$ is **strictly non-trivial** (so $\Gamma = \mathbb{Z}[1/2]$ does **not** split into $K_{c_\alpha}^\times$) **if and only if $\alpha \in \mathbb{Z}_2 \setminus \mathbb{Z}$**. In particular, both the Class-2 periodic twist $\alpha_{\mathrm{per}} = -1/3 \in \mathbb{Z}_2 \setminus \mathbb{Z}$ and the Class-3 aperiodic fully rigid twist $\alpha_{\mathrm{rig}} = \sum_{m=1}^\infty 2^{m! - 1} \in \mathbb{Z}_2 \setminus \mathbb{Q}$ yield provably non-split twisted Hahn fields $K_{c_\alpha}$ (with $(s^{1/2})^2 = t s$, $(s^{1/4})^2 = t s^{1/2}$, $(s^{1/8})^2 = s^{1/4}$, $(s^{1/64})^2 = t s^{1/32}$ on $\alpha_{\mathrm{rig}}$).
2. **Self-Audit Correction on Round-4's All-1s Binary-Carry Function (`[Proved here]`):** By contrast, the Round-4 lab's all-1s binary-carry function $C(x, y) := \sum_{k=0}^{\infty} \bigl(\lfloor 2^k(x+y)\rfloor - \lfloor 2^k x\rfloor - \lfloor 2^k y\rfloor\bigr)$ on $\mathbb{Z}[1/2]$ IS a **coboundary**: setting $\mathrm{wt}_2(x) := \lfloor x \rfloor + \operatorname{popcount}(\{x\}) \in \mathbb{Z}$ (the floor plus the number of $1$-bits in the finite binary expansion of the fractional part $\{x\} \in [0, 1) \cap \mathbb{Z}[1/2]$), one has $C(x, y) = \mathrm{wt}_2(x) + \mathrm{wt}_2(y) - \mathrm{wt}_2(x + y)$ identically for all $x, y \in \mathbb{Z}[1/2]$ (verified on `49` pairs in `S2A`), so $[t^C] = 0 \in H^2(\mathbb{Z}[1/2], E_0^\times)$! All formal claims of non-split Kaplansky twisting therefore use the provably non-split cocycle $c_\alpha$ ($\alpha \in \mathbb{Z}_2 \setminus \mathbb{Z}$).

**Proof of (1).**
Symmetry, normalization ($\rho_\alpha(0) = \rho_\alpha(n) = 0$ for $n \in \mathbb{Z}$), and the $2$-cocycle identity hold identically because $\kappa_\alpha$ is the coboundary of $\rho_\alpha$ in $\mathbb{Q}$. Now suppose $c_\alpha(x, y) = \phi(x)\phi(y)/\phi(x+y)$ for some $\phi : \mathbb{Z}[1/2] \to E_0^\times$. Applying the $t$-adic valuation $v_t : E_0^\times \to \mathbb{Z}$ and setting $f(x) := v_t(\phi(x)) \in \mathbb{Z}$ gives
$$f(x) + f(y) - f(x + y) \;=\; \kappa_\alpha(x, y) \;=\; \rho_\alpha(x) + \rho_\alpha(y) - \rho_\alpha(x + y) \qquad \forall x, y \in \mathbb{Z}[1/2].$$
Thus $h(x) := f(x) - \rho_\alpha(x) : \mathbb{Z}[1/2] \to \mathbb{Q}$ is additive, so $h(x) = q \cdot x$ with $q := h(1) = f(1) - \rho_\alpha(1) = f(1) \in \mathbb{Z}$. Evaluating at $x = 2^{-k}$ ($k \ge 1$) yields
$$\rho_\alpha(2^{-k}) \;=\; f(2^{-k}) - q \cdot 2^{-k} \;\equiv\; -q \cdot 2^{-k} \pmod{\mathbb{Z}} \quad \Longrightarrow \quad \alpha \;\equiv\; -q \pmod{2^k} \quad \forall k \ge 1.$$
Hence $\alpha = -q \in \mathbb{Z}$. Conversely, if $\alpha = -q \in \mathbb{Z}$, then $\phi(x) := t^{\rho_\alpha(x) + q x} \in E_0^\times$ satisfies $v_t(\phi(x)) = \rho_\alpha(x) + q x \in \mathbb{Z}$ (since $\rho_\alpha(x) \equiv \alpha x = -q x \pmod{\mathbb{Z}}$) and $c_\alpha = d\phi$. $\blacksquare$

---

#### (c) Exact Symbolic `SMOOTH@1` Proof of `Zeno73_Benchmark16` (`[Proved here]`, `(U-pbasis)`)
Let $p = 2$, $E_0 = \mathbb{F}_2((t))$, and consider $F_{\mathrm{Zeno16}} := Z^2 + t W^2 + X^5 Y U \in E_0[X, Y, Z, W, U]$. Let $(K_2, w)$ be **any** valued field extension with $K_2 w = E_0$ (arbitrary rank, twisted or untwisted), and let $P = (X, Y, Z, W, U) \in \mathfrak{m}_w^5$ be any zero of $F_{\mathrm{Zeno16}}$ with $w(X) = w(Y) = v \in \Gamma_{w, > 0}$, $w(Z) = w(W) = 4 v$, $w(U) = 2 v$, and normalized residues $\overline{Y/X} = \overline{Z/X^4} = \overline{W/X^4} = 1$, $\overline{U/X^2} = 1 + t \in E_0^\times$ (in particular, the exact `Theorem Zeno-7/3` point where standard point blowups stall forever with $\sum v_{c_n} = \frac{7}{3} v < 6 v = w_{\min J}(P)$).

Then **one single step** of pure $k = 1$ `mw >= 2`-guarded `active_mcap` yields **`SMOOTH@1`** ($w_{\min J}(F_1, P_1) = 0$).

**Proof.**
All three monomials of $F_{\mathrm{Zeno16}}$ attain the leading valuation $8 v$, so $\mathrm{act}(F_{\mathrm{Zeno16}}, P) = \{X, Y, Z, W, U\}$ and $c = X$ ($v_c = v$). The admissible weight tuple $\mathbf{w} = (1, 1, 4, 4, 2)$ achieves $m_{\mathbf{w}} = \min(8, 8, 8) = 8 \ge 2$ with every $w_j \le 4 \le m_{\mathbf{w}} - 1 = 7$. Substituting $Y = X(1 + Y')$, $Z = X^4(1 + Z')$, $W = X^4(1 + W')$, $U = X^2(1 + t + U')$ and dividing by $X^8$ produces the exact strict transform in $\mathbb{F}_2[t][X, Y', Z', W', U']$ (verified symbolically in `S2C`):
$$F_1 \;=\; (1 + Z')^2 + t(1 + W')^2 + (1 + Y')(1 + t + U') \;=\; Z'^2 + t W'^2 + U' + (1 + t) Y' + Y' U'.$$
At the origin $\mathbf{0} \in E_0^5$ (the specialization of $P_1 \in \mathfrak{m}_w^5$), $F_1(\mathbf{0}) = 0$, $\partial_{U'} F_1(\mathbf{0}) = 1 \in E_0^\times$, and $\partial_{Y'} F_1(\mathbf{0}) = 1 + t \in E_0^\times$; hence $w_{\min J}(F_1, P_1) = 0$ (`SMOOTH@1`, pure $k = 1$). $\blacksquare$

---

## 3. `Proposition AM-6`: Audited Falsification Ledger & Pure-$k = 1$ Certifications

### `Proposition AM-6`

#### (a) Exact Falsification of Active-Cone Multiplicity `m_act` Monotonicity (`[Proved here]`, `(U-large)` / `(U-pbasis)`)
Define $m_{\mathrm{act}}(F, P) := \min\{\deg(\mathbf{m}) : \mathbf{m} \in \operatorname{in}_w(F, P)\}$. The conjecture that $m_{\mathrm{act}}$ is non-increasing under birational blowups (`Conjecture SF-1` of Round 4) is **`[False]`** across all primes $p \in \{2, 3, 5\}$, under **both** weighted `active_mcap` AND canonical global-min unweighted point blowups $\mathbf{w} = (1, \dots, 1)$, and over non-split twisted Kaplansky fields:
- **`B1` ($p = 2$, `active_mcap`, verified in `S3A`):** On $F = (y_2 + y_1)^2 + y_1^2(y_3^3 + y_4^3) + y_5^2 + y_1^{10} y_5$ with $v(y_1) = v(y_2) = 1$ ($y_2 = y_1 + s^{10}$), $v(y_3) = v(y_4) = 1/2$ ($y_3 - y_4 = s^{5/2}$), $v(y_5) = 11/4$, Step 0 ($c = y_1$, $\mathbf{w} = (1, 1, 0, 0, 1)$, $m_{\mathbf{w}} = 2$) cancels $(y_2 + y_1)^2$ to $y_2'^2$ (val $18$) and exposes $y_3^3 + y_4^3$ (val $3/2$), jumping **$m_{\mathrm{act}}: 2 \to 3$**.
- **`B2` ($p = 2$, global-min unweighted $\mathbf{w} = (1,1,1,1,1)$, verified in `S3A`):** On the same $F$ with $v(y_1) = v(y_2) = 1 < v(y_3) = v(y_4) = 3/2$ ($y_3 - y_4 = s^{7/2}$), canonical unweighted point blowup at $c = y_1$ exposes $y_1^3(y_3'^3 + y_4'^3)$ (val $9/2$, degree $6$) ahead of $y_5'^2$ (val $13/2$) and $y_2'^2$ (val $18$), jumping **$m_{\mathrm{act}}: 2 \to 6$ while classical $m_0$ stays flat $2 \to 2$**.
- **`B3` ($p = 3$, `S3B`) & `B4` ($p = 5$, `S3B`):** On $F_p = (y_2 - y_1)^p + y_1^p(y_3^{p+1} - y_4^{p+1}) + y_5^p - y_1^{u_p} y_5$, Step 0 jumps **$m_{\mathrm{act}}: 3 \to 4$** ($p = 3$) and **$5 \to 6$** ($p = 5$).
- **`B5` (Twisted Kaplansky, `lab_r5_p2_break_mact.py` Exp 1):** Same jump **$2 \to 3$** over twisted $K_2^{\mathrm{tw}}$.

---

#### (b) Exact Falsification of Round-4 `mw > 0` Guard via Mod-$p$ Euler Flat Stalls & `mw >= 2` Seal (`[Proved here]`, `(U-large)`)
Allowing $m_{\mathbf{w}} = 1$ in `active_mcap` (the Round-4 `mw > 0`-only guard) breaks strict monotonicity of $w_{\min J}$ and $\kappa_{\mathrm{alg}}$ whenever a Jacobian-minimizing monomial satisfies $\sum_j w_j e_j \equiv 0 \pmod p$ (killing the center Euler derivative mod $p$); the `mw >= 2` Canonical-Fallback Guard of `Theorem AM-4(c)` seals every such witness:
- **`B6` ($p = 2$, verified in `S3C`):** $F_{\mathrm{B6}} = z_1^{20} z_5 + z_1^8 z_2 z_3 + z_5^4 + z_2^4 + z_3^4$ at $z_1 = s, z_2 = s^3, z_3 = s^3 + s^{7/2}, w(z_5) = 29/8$ has $w_{\min J}(0) = 11$, active cone $z_2^4 + z_3^4$, and $m_{\mathbf{w}} = 1$ at $c = z_2, \mathbf{w} = (0, 1, 1, 1)$. Because $w_2 + w_3 = 2 \equiv 0 \pmod 2$, the `mw > 0` guard stalls flat **`wJ: 11 -> 11`**, whereas `mw >= 2` canonical fallback ($c = z_1, \mathbf{w} = (1, 1, 1, 1), m_{\mathbf{w}} = 4$) strictly drops **`wJ: 11 -> 8`**.
- **`B7` ($p = 3$, verified in `S3D`):** $F_{\mathrm{B7}} = z_1^{30} z_5 + z_1^{15} z_2^2 z_3 + z_5^3 + z_2^3 - z_3^3$ at $z_1 = s, z_2 = s^3, z_3 = s^3 + s^5, w(z_5) = 5$ has $w_{\min J}(0) = 21$ and $m_{\mathbf{w}} = 1$ at $c = z_2, \mathbf{w} = (0, 1, 1, 1)$. Because $2 w_2 + w_3 = 3 \equiv 0 \pmod 3$, the `mw > 0` guard stalls flat **`wJ: 21 -> 21`**, whereas `mw >= 2` canonical fallback ($c = z_1, \mathbf{w} = (1, 1, 1, 1), m_{\mathbf{w}} = 3$) strictly drops **`wJ: 21 -> 19`**.

---

#### (c) Pure $k = 1$ Certifications of `F_{R3wall}`, Depth-3/4 Multi-Twins & Dim-5 Wild AS 5-Folds (`[Verified on examples]`, `(U-pbasis)`)
1. **`F_{R3wall}` (`SMOOTH@5`, pure $k = 1$, verified symbolically in `S4A`):** Over exact $\mathbb{F}_2(t)((s^{\mathbb{Q}(\sqrt{2})}))$ at an exact zero point of $F_{\mathrm{R3wall}} = A^2 + t B^2 + x_1^7 x_3^2 + x_1^{15} x_3$ ($A = y_5^2 + y_4^3 + x_1^3 + x_1^2 x_2 \neq 0$, $B = y_4^3 + x_2^3 + x_1^3 + x_1 x_2^2 \neq 0$, $w(x_1, x_2, x_3, y_4, y_5) = (2, 2, \sqrt{2}/2, 2, 3)$), **4 pure $k = 1$ `mw >= 2`-guarded `active_mcap` blowups** strictly drop $w_{\min J}: 12 + \sqrt{2} \to 4 + \sqrt{2} \to 2 + \sqrt{2} \to \frac{5}{3} + \frac{5}{6}\sqrt{2} \to \frac{4}{3} + \frac{2}{3}\sqrt{2}$ and completely strip $t B^2$ from the active face, leaving the $t$-free pure square $(x_1 + x_2 + x_3 y_5)^2$ at $t = 4$. One automatic unimodular $k = 1$ Cartier shift $x_2 \mapsto x_2 + x_1 + x_3 y_5$ then exposes the odd-exponent active face $x_2^2 + x_1^3 x_3^2 y_5^2 + x_1 x_3^4 y_5^4$ with **`TORUS_EXIT = True` (Generalized Torus-Jacobian `SMOOTH` Exit 1 at $t = 5$, pure $k = 1$)**.
2. **Dim-5 Non-Cylindrical Wild Dependent AS-Defect 5-Folds (`S4B` + `lab_r5_p2_break_mact.py` Exp 4):**
   - `D5_W1_NonCyl_p2` ($6$ vars, $p = 2, N = 14$, $\widetilde{Q}_{2,\mathrm{dim5}}$ coupling all $5$ base coordinates): exact symbolic 5-step pure $k = 1$ **`SMOOTH@5`** chain certified in `S4B` (`m_w = 5, 4, 4, 2, 2`, $\partial_{y_6} F_5(\mathbf{0}) = 1$); exact series run hits `EXIT2@2` (`15/8 < 2`).
   - `D5_W2_Depth3Twin_p2` ($6$ vars, $p = 2$, depth-3 twin + 6-var coupling): pure $k = 1$ **`EXIT2@3`** (`wJ: 14 -> 13/2 -> 7/2 -> 7/4 < 2 -> 1 -> 5/32 -> 3/32`).
   - `D5_W3_Htwin3_p3` ($6$ vars, $p = 3$, non-cylindrical `H_{twin3}`): pure $k = 1$ **`EXIT2@3`** (`wJ: 20 -> 215/27 -> 116/27 -> 80/27 < 3 -> 35/27`).
3. **Depth-3 & Depth-4 4-Fold Wild Suite (`lab_r4_p2_scale_free.py`):** `23/23` pure $k = 1$ exit rate across `W1`–`W13`, `M1`–`M5`, `W7_Twisted`, `M3_Twisted`, and `Zeno73_Benchmark16`, including `M3_Depth3_Twin_p2` **`SMOOTH@7`**, `M5_Depth4_TripleTwin_p2` **`EXIT2@5`**, and pre-exit geometric contraction $\max \eta_n = 119/160 < 3/4$.

---

#### (d) Honest Residual `[Open]` Frontier
While `Theorem AM-4` guarantees unconditional strict decrease $w_{\min J}(F', P') \le w_{\min J}(F, P) - v_c$ at constant codimension $k = 1$ in all dimensions $d \ge 1$, all primes $p \ge 2$, arbitrary rank $\Gamma_w$, and arbitrary non-split Kaplansky twists (`Theorem AM-5`), proving **finite termination** (i.e., ruling out an infinite valuation-locked $m_{\mathbf{w}} = 2$ Zeno sequence with $\sum_{n=0}^{\infty} v_{c_n} < w_{\min J}(F_0, P_0)$ on arbitrary twisted `(A1)+(A2)` models) remains **`[Open]`** — directly matching the `(Z1)–(Z4)` global-min Zeno frontier of Pillar 2.
