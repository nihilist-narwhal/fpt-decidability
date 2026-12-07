# Pure-Codimension-1 Hironaka–Cossart Jacobian Contraction, Finite-Rank Reduction, and the $S_0 / S_+$ Structure of `Conjecture SZ-4`

**Program:** Pillar 2 — Uniform Local Uniformization `(R4)` / `BQ-w` in Dimension 4 over Imperfect Characteristic $p \ge 2$  
**Author:** `@moonshot-bee` (Round 11 Formal Harvest — consolidating audited Rounds 8–10)  
**Companion Verifier:** [`verify_p2_hcj_sz4.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_hcj_sz4.py)  
**Verification Gate:** `/opt/homebrew/bin/python3 -u -W error notes/verify_p2_hcj_sz4.py` $\implies$ `EXIT = 0`, **`7/7` suites PASS, `117` exact checks** (`S1=23, S2=9, S3=19, S4=18, S5=22, S6=14, S7=12`), **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`.

---

## 1. Standing Hypotheses, Epistemic Convention, and `#151` Citation Guardrail

### 1.1 Standing Setup and Notation

Throughout this document, let $p \ge 2$ be an arbitrary prime, let $E_0$ be a field of characteristic $p$ (not assumed perfect, not assumed complete; e.g., the incomplete Henselian field $\mathbb{F}_p(t)^h$), and let $(K_2, w) \supseteq E_0$ be a valued field with $w|_{E_0} = 0$, value group $\Gamma_w$ (arbitrary rank unless explicitly restricted to rank 1), valuation ring $(\mathcal{O}_w, \mathfrak{m}_w)$, and residue field $K_2 w$.

Given an affine smooth ambient space $\mathbb{A}^{d+1}_{E'}$ over an intermediate subfield $E' \subseteq \mathcal{O}_w$ ($E' \supseteq E_0$) with regular local ring $R = \mathcal{O}_{\mathbb{A}^{d+1}_{E'}, P_k}$ dominated by $(\mathcal{O}_w, \mathfrak{m}_w)$, and a hypersurface $F \in R$ vanishing at the valuation-centered point $P_k \in \mathcal{O}_w^{d+1}$ ($F(P_k) = 0$), define the **minimal Jacobian valuation**
$$w_{\min J}(F, P_k) \;:=\; \min_{\partial \in \operatorname{Der}_{E'}(R, R)} w\big((\partial F)(P_k)\big) \;=\; \min_{1 \le i \le d+1} w\big((\partial_{x_i} F)(P_k)\big) \;\in\; \Gamma_{w, \ge 0} \cup \{\infty\},$$
where $\mathbf{x} = (x_1, \dots, x_{d+1})$ is any regular system of parameters of $R$ over $E'$ (since any change of regular parameters has transition matrix in $\mathrm{GL}_{d+1}(R) \subseteq \mathrm{GL}_{d+1}(\mathcal{O}_w)$, $w_{\min J}(F, P_k)$ is **coordinate-independent**). All derivatives are first Hasse–Schmidt / Kähler derivations; we **never divide by $p$**.

### 1.2 Epistemic Labels and Uniformity Tags

Every claim carries exactly one `CF_SPINE` epistemic label: `[Proved here]`, `[Verified on examples]`, `[Cited]`, `[Gap]`, `[False]`, `[Overclaim]`, or `[Open]`. Every Pillar-2 result carries an explicit uniformity tag:
- **`(U-large)`:** Uniform over arbitrary large fields $E_0$ of char $p \ge 2$ (no completeness, no finite $p$-basis / $[E_0 : E_0^p] = p$ assumption, invariant under arbitrary non-split $\mathbb{Z}_p$-cocycles $K_{\mathrm{tw}, p}$ and arbitrary separable residue degree $[F_1 : F_1^p] = p^b$).
- **`(U-pbasis)`:** Uses a finite $p$-basis (e.g., $[E_0 : E_0^p] = p$).
- **`(C-complete)`:** Uses completeness or spherical completeness.

### 1.3 Strict `#151` Citation Guardrail

We strictly observe the classical characteristic-$p$ boundary in birational geometry:
- **Legal (`[Cited]`):** (i) Zariski (1939) / Abhyankar (1956) embedded resolution of curves in $\mathbb{A}^2$ and 2D monomialization along any valuation; (ii) **Cossart–Jannsen–Saito (2009, `arXiv:0905.2191`)** canonical embedded resolution of arbitrary excellent **2-dimensional schemes** (curves and surfaces) in any smooth ambient scheme (in particular, surfaces in $\mathbb{A}^3$) in all characteristics over arbitrary imperfect fields; (iii) **Cossart–Piltant (2008/2009/2019)** *non-embedded* resolution of 3-folds; (iv) **Spivakovsky (1983)** winning strategy for Hironaka's easy polyhedra game in all dimensions $d \ge 1$.
- **Forbidden as black box (`[Open]`):** Embedded resolution of a singular **3-fold** inside smooth $\mathbb{A}^4$ or $\mathbb{A}^5$ in char $p > 0$, and principalization of a 2-generator ideal $(P_*, Q_*)$ on smooth $\mathbb{A}^4$ along a non-Abhyankar valuation.

---

## 2. Pure-Codimension-1 Universal Jacobian Contraction (`Theorem HC-J` & `Theorem HC-J-GEN`)

### Theorem HC-J-GEN (Arbitrary Regular-Center Jacobian Contraction) `[Proved here]` `(U-large)`

Let $R$ be a regular local ring of dimension $d + 1$ smooth over a subfield $E' \subseteq \mathcal{O}_w$, dominated by an arbitrary-rank valuation ring $(\mathcal{O}_w, \mathfrak{m}_w)$ at a smooth point $P_k$ of a hypersurface $F \in R$ (meaning $F(P_k) = 0$ and $w_{\min J}(F, P_k) < \infty$). Let $C = (h_1, \dots, h_r) \subset R$ ($1 \le r \le d + 1$) be **any** regular center (coordinate or curved) extendable to a regular system of parameters $\mathbf{h} = (h_1, \dots, h_r, u_{r+1}, \dots, u_{d+1})$ of $R$, such that:
1. $m := \operatorname{ord}_C(F) \ge 1$ (so $F \in C^m \setminus C^{m+1}$);
2. $P_k \notin C$, i.e., $\min_{1 \le j \le r} w(h_j(P_k)) < \infty$ (automatic whenever $m \ge 2$, since $P_k \in C$ with $m \ge 2$ implies $\nabla F(P_k) = \mathbf{0}$, contradicting $w_{\min J}(F, P_k) < \infty$).

Reindex $h_1, \dots, h_r$ so that $w(h_1(P_k)) = \min_{1 \le j \le r} w(h_j(P_k)) > 0$, let $X' = \operatorname{Bl}_C(\operatorname{Spec} R)$ on the affine $h_1$-chart $R_{\mathrm{aff}}' := R[\tilde{h}_2, \dots, \tilde{h}_r]$ ($\tilde{h}_j := h_j / h_1 \in \mathcal{O}_w$), and let $F' := h_1^{-m} F \in R_{\mathrm{aff}}'$ be the strict transform evaluated at the lifted point $P_{k+1}$ ($h_1(P_{k+1}) = h_1(P_k)$, $\tilde{h}_j(P_{k+1}) = h_j(P_k)/h_1(P_k) \in \mathcal{O}_w$, $u_l(P_{k+1}) = u_l(P_k)$). Then:
$$w_{\min J}(F', P_{k+1}) \;\le\; w_{\min J}(F, P_k) \;-\; (m - 1)\, w(h_1(P_k)).$$

**Proof.** Since $\mathbf{h} = (h_1, \dots, h_r, u_{r+1}, \dots, u_{d+1})$ is a regular system of parameters of $R$ over $E'$, the transition matrix from any prior regular system of parameters lies in $\mathrm{GL}_{d+1}(R) \subseteq \mathrm{GL}_{d+1}(\mathcal{O}_w)$, hence
$$w_{\min J}(F, P_k) \;=\; \min\Big(\min_{1 \le j \le r} w\big((\partial_{h_j} F)(P_k)\big),\; \min_{r+1 \le l \le d+1} w\big((\partial_{u_l} F)(P_k)\big)\Big).$$
On the affine chart $R_{\mathrm{aff}}' = R[\tilde{h}_2, \dots, \tilde{h}_r]$, the $E'$-derivations $\partial_{h_1}, \partial_{\tilde{h}_2}, \dots, \partial_{\tilde{h}_r}, \partial_{u_{r+1}}, \dots, \partial_{u_{d+1}}$ freely generate $\operatorname{Der}_{E'}(R_{\mathrm{aff}}')$; thus the contraction bound holds directly at $\mathfrak{p}_{k+1} = \mathfrak{m}_w \cap R_{\mathrm{aff}}'$ **without requiring any residue shift $\alpha_j \in E'$** (and if one shifts $\tilde{h}_j \mapsto \tilde{h}_j - \alpha_j$ for $\alpha_j \in F_1 \setminus E'$, one first extends scalars $E' \to E'(\alpha_j) \hookrightarrow \mathcal{O}_w$ via `Theorem AFR-1(b)`, after which $d(\tilde{h}_j - \alpha_j) = d\tilde{h}_j$). From the polynomial identity
$$h_1^m F'(h_1, \tilde{h}_2, \dots, \tilde{h}_r, \mathbf{u}) \;=\; F(h_1, h_1 \tilde{h}_2, \dots, h_1 \tilde{h}_r, \mathbf{u}),$$
applying the Leibniz rule (valid in all characteristics $p \ge 2$, zero division by $p$) gives:
1. For $r + 1 \le l \le d + 1$: $h_1^m \partial_{u_l} F' = \partial_{u_l} F \implies (\partial_{u_l} F')(P_{k+1}) = h_1(P_k)^{-m} (\partial_{u_l} F)(P_k)$.
2. For $2 \le j \le r$: $h_1^m \partial_{\tilde{h}_j} F' = h_1 \partial_{h_j} F \implies (\partial_{\tilde{h}_j} F')(P_{k+1}) = h_1(P_k)^{-(m-1)} (\partial_{h_j} F)(P_k)$.
3. For $h_1$: $m h_1^{m-1} F' + h_1^m \partial_{h_1} F' = \partial_{h_1} F + \sum_{j=2}^r \tilde{h}_j \partial_{h_j} F$. Evaluating at $P_{k+1}$, we have $F'(P_{k+1}) = h_1(P_k)^{-m} F(P_k) = 0$ because $F(P_k) = 0$ and $h_1(P_k) \neq 0$. Thus $m h_1^{m-1} F'(P_{k+1}) = 0$ identically (whether $p \mid m$ or $p \nmid m$!), yielding
   $$(\partial_{h_1} F')(P_{k+1}) \;=\; h_1(P_k)^{-m} \Big((\partial_{h_1} F)(P_k) + \sum_{j=2}^r \tilde{h}_j(P_{k+1})\, (\partial_{h_j} F)(P_k)\Big).$$

Now inspect which partial attains $w_{\min J}(F, P_k)$:
- **Case A:** Some $u_l$ ($l \ge r + 1$) attains $w_{\min J}(F, P_k)$. By (1), $w((\partial_{u_l} F')(P_{k+1})) = w_{\min J}(F, P_k) - m w(h_1(P_k)) \le w_{\min J}(F, P_k) - (m - 1) w(h_1(P_k))$.
- **Case B:** Some $h_j$ ($2 \le j \le r$) attains $w_{\min J}(F, P_k)$ (including any tie with $h_1$). By (2), $w((\partial_{\tilde{h}_j} F')(P_{k+1})) = w_{\min J}(F, P_k) - (m - 1) w(h_1(P_k))$.
- **Case C:** $h_1$ is the **strict unique** minimizer among $h_1, \dots, h_r$ (so $w((\partial_{h_1} F)(P_k)) < w((\partial_{h_j} F)(P_k))$ for all $2 \le j \le r$). Since $w(\tilde{h}_j(P_{k+1})) \ge 0$, every term $\tilde{h}_j(P_{k+1}) (\partial_{h_j} F)(P_k)$ has strictly larger valuation than $(\partial_{h_1} F)(P_k)$; by the strict ultrametric triangle inequality, no cancellation occurs in (3), giving $w((\partial_{h_1} F')(P_{k+1})) = w_{\min J}(F, P_k) - m w(h_1(P_k)) \le w_{\min J}(F, P_k) - (m - 1) w(h_1(P_k))$.

In all three exhaustive cases, $w_{\min J}(F', P_{k+1}) \le w_{\min J}(F, P_k) - (m - 1) w(h_1(P_k))$. $\square$

### Corollary HC-J (Pure-Codimension-1 Permissible Contraction & Moh/Hauser Kangaroo Immunity) `[Proved here]` `(U-large)`

Whenever $C \subset \operatorname{Sing}_n(F)$ is a **permissible** regular center ($m = n = \operatorname{ord}_{P_k}(F) \ge 2$), blowing up $C$ stays strictly in **codimension 1**, preserves $\operatorname{ord}_{P_{k+1}}(F') \le n$, and strictly contracts the minimal Jacobian valuation by
$$w_{\min J}(F', P_{k+1}) \;\le\; w_{\min J}(F, P_k) \;-\; (n - 1)\, w(h_1(P_k)) \;<\; w_{\min J}(F, P_k).$$
In particular, **`Theorem HC-J` is completely immune to Moh/Hauser Kangaroo jumps** in Hironaka's characteristic-polyhedron invariant $\delta(\Delta(F; \mathbf{u}; z))$: even on steps where $\delta(\Delta)$ strictly increases, $w_{\min J}$ strictly drops by $\ge (n - 1) w(h_1(P_k))$.

*Witness (`[Verified on examples]`, `verify_p2_hcj_sz4.py` Suite 1A–1D):* On `#121 KANG-BOSS-4D` ($p = 2$, $F_{\mathrm{K2}} = z^2 + x_1(x_1^2 + x_2 x_3)^4 + x_1^2 x_4^{11} + x_1^{20} z = 0$), blowing up the origin on chart $x_1$ ($w(x_1) = 2$) triggers an exact $+22\%$ Moh/Hauser Kangaroo jump $\delta(\Delta): \frac{9}{2} \to \frac{11}{2}$, while $w_{\min J}$ strictly drops $18 \to 14$ ($4 \ge (2-1)\cdot 2$). Curved smooth AS centers (`Suite 1B`, $p = 2, 3$: $p^2 \to 0$ in 1 step), Rank-3 $\mathbb{Q}^3_{\mathrm{lex}}$ (`Suite 1D`: $(4,0,0) \to (0,0,0)$), and non-split $\mathbb{Z}_p$-cocycles $K_{\mathrm{tw}, 2}, K_{\mathrm{tw}, 3}, K_{\mathrm{tw}, 5}$ are certified identically.

### Proposition HC-J-SHARP (Exact Sharp Boundaries of `Theorem HC-J-GEN`) `[Proved here]` / `[False]` `(U-large)`

Neither hypothesis ($m = n$ for $\operatorname{ord}_0$-monotonicity, nor $m \ge 1$ for $w_{\min J}$-monotonicity) can be weakened:
1. **(`ord_0`-monotonicity is `[False]` for non-permissible $1 \le m < n$):** Across all $p \in \{2, 3, 5\}$, on $F = z^2 - u_1 u_3^5 - u_2^4$ at $P = (s^5 - s^7, s^3, s, s^5)$, the non-permissible center $C = V(u_1, u_2, z)$ has $m = 1 < 2 = n$; blowing up on chart $u_2$ satisfies `Theorem HC-J-GEN` ($w_{\min J}$ does not increase) yet **strictly increases $\operatorname{ord}_0: 2 \to 3$** (`Suite 1C`).
2. **($w_{\min J}$-monotonicity is `[False]` at $m = 0$):** Across all $p \in \{2, 3, 5\}$, on $F = z^p - u_2 u_3^p - u_1^{2p}$ at $P = (s^3, s^{4p} - s^{5p}, s, s^5)$, the unique nonzero partial is $\partial_{u_2} F = -u_3^p$ (valuation $p$); blowing up the pure-base center $C = V(u_1, u_2)$ ($m = 0$) on chart $u_1$ ($w(u_1) = 3$) **strictly increases $w_{\min J}$ by $+w(u_1) = +3$** ($p \to p + 3$), while leaving $\partial_z F$ and $\partial_{u_3} F$ identically invariant (`Suite 1C`).

---

## 3. Rank-1 Finiteness of Monomial Vertex Preparation (`Theorem VP-FIN` & `Theorem VP-CAP`)

### Theorem VP-FIN (No Bounded Infinite Monomial Vertex-Prep Climbs in Rank 1) `[Proved here]` `(U-large)`

Let $(K_2, w)$ be a **rank-1** valued field ($\Gamma_w \hookrightarrow (\mathbb{R}, +)$) and let $(y_1^{(0)}, \dots, y_N^{(0)}) \in \mathfrak{m}_w^N$ have strictly positive valuations $v_i^{(0)} := w(y_i^{(0)}) > 0$. Consider any infinite sequence of **monomial valuation-increasing shifts**
$$y_k^{(r+1)} \;=\; y_k^{(r)} + c_r \prod_{j \neq k} \big(y_j^{(r)}\big)^{a_{r, j}} \qquad \big(w(c_r) = 0,\; a_{r, j} \in \mathbb{Z}_{\ge 0},\; \sum_{j \neq k} a_{r, j} \ge 1,\; w(y_k^{(r+1)}) > w(y_k^{(r)})\big),$$
leaving $y_i^{(r+1)} = y_i^{(r)}$ for $i \neq k$. Then **no variable can shift infinitely often while remaining bounded above** in $\Gamma_w$ (eliminating dense Zeno climbs $1 - 2^{-r} \nearrow 1$ in $\mathbb{Q}$ or $\mathbb{R}$, sealing `#128`).

**Proof.** Suppose for contradiction that the set $I_{\mathrm{fin}} := \{i \in \{1, \dots, N\} : y_i \text{ shifts infinitely often and } \sup_r v_i^{(r)} < \infty\}$ is nonempty. Partition $\{1, \dots, N\} = I_{\mathrm{const}} \sqcup I_{\mathrm{fin}} \sqcup I_\infty$, where $I_{\mathrm{const}}$ shifts finitely often (stabilizing at $v_j^{(r)} = L_j$ for all $r \ge R_0$) and $I_\infty$ satisfies $v_j^{(r)} \to +\infty$. For $i \in I_{\mathrm{fin}}$, $v_i^{(r)}$ is non-decreasing and increases strictly infinitely often, so $v_i^{(r)} \nearrow L_i < \infty$ with $v_i^{(r)} < L_i$ for all $r \ge 0$.

Set $L_* := \min_{i \in I_{\mathrm{fin}}} L_i$, $S_* := \{i \in I_{\mathrm{fin}} : L_i = L_*\} \neq \emptyset$, and $\delta_0 := \min_{1 \le j \le N} v_j^{(0)} > 0$. Since $\Gamma_w \hookrightarrow (\mathbb{R}, +)$ is **Archimedean (rank 1)** and $L_j \ge \delta_0 > 0$ for all $j \in I_{\mathrm{const}}$, every exponent in $\sum_{j \in I_{\mathrm{const}}} a_j L_j < L_*$ satisfies $a_j < L_* / \delta_0$; hence the set
$$\mathcal{C}_{< L_*} \;:=\; \Big\{ \sum_{j \in I_{\mathrm{const}}} a_j L_j < L_* \;:\; a_j \in \mathbb{Z}_{\ge 0} \Big\}$$
is **finite**, so $C_{\max} := \max(\mathcal{C}_{< L_*} \cup \{0\}) < L_*$. Define
$$\varepsilon \;:=\; \min\!\Big(\frac{\delta_0}{2},\;\; L_* - C_{\max},\;\; \frac{1}{2}\min\big(\{L_i - L_* : i \in I_{\mathrm{fin}} \setminus S_*\} \cup \{L_*\}\big)\Big) \;>\; 0.$$
Choose $R_1 \ge R_0$ large enough that for all $r \ge R_1$: (i) $v_j^{(r)} = L_j$ for all $j \in I_{\mathrm{const}}$; (ii) $v_j^{(r)} > L_*$ for all $j \in (I_{\mathrm{fin}} \setminus S_*) \cup I_\infty$; and (iii) $L_* - \varepsilon < v_i^{(r)} < L_*$ for all $i \in S_*$.

Consider any shift of $k \in S_*$ at step $r \ge R_1$. Because $w(y_k^{(r+1)}) > w(y_k^{(r)})$ and $w(c_r) = 0$, the ultrametric triangle inequality forces $\sum_{j \neq k} a_{r, j} v_j^{(r)} = v_k^{(r)} < L_*$. Therefore:
- No $j \in (I_{\mathrm{fin}} \setminus S_*) \cup I_\infty$ can have $a_{r, j} \ge 1$ (since $v_j^{(r)} > L_* > v_k^{(r)}$).
- Not all nonzero $a_{r, j}$ can lie in $I_{\mathrm{const}}$ (else $\sum a_{r, j} L_j \in \mathcal{C}_{< L_*}$, so $\sum a_{r, j} L_j \le C_{\max} \le L_* - \varepsilon < v_k^{(r)}$).
- Hence some $j_1 \in S_* \setminus \{k\}$ has $a_{r, j_1} \ge 1$. Moreover, $\sum_{j \neq k} a_{r, j} = 1$: if $\sum_{j \neq k} a_{r, j} \ge 2$, then $\sum_{j \neq k} a_{r, j} v_j^{(r)} \ge v_{j_1}^{(r)} + \delta_0 > (L_* - \varepsilon) + \delta_0 \ge L_* + \delta_0 / 2 > L_* > v_k^{(r)}$, impossible.

Thus every shift of any $k \in S_*$ for $r \ge R_1$ is a **pure linear shift** $y_k^{(r+1)} = y_k^{(r)} + c_r y_{j_1}^{(r)}$ with $j_1 \in S_* \setminus \{k\}$ and $v_{j_1}^{(r)} = v_k^{(r)}$. For $r \ge R_1$, let $m(r) := \min_{i \in S_*} v_i^{(r)}$ and $M(r) := \{i \in S_* : v_i^{(r)} = m(r)\}$. Since every $i \in M(R_1) \subseteq S_*$ must shift infinitely often, let $r \ge R_1$ be any step where some $k \in M(r)$ shifts: such a shift requires a partner $j_1 \in M(r) \setminus \{k\}$, so necessarily $|M(r)| \ge 2$, and after $k$ shifts strictly upward, $m(r + 1) = m(r)$ while $|M(r + 1)| = |M(r)| - 1$. After at most $|M(R_1)| - 1$ shifts inside $M$, we reach a step $r_*$ with $|M(r_*)| = 1$, say $M(r_*) = \{k_0\}$. Since valuations are non-decreasing, $v_{k_0}^{(r)} = m(r_*) < v_j^{(r)}$ for all $j \in S_* \setminus \{k_0\}$ and all $r \ge r_*$, so $k_0$ can **never** shift again — contradicting $k_0 \in S_* \subseteq I_{\mathrm{fin}}$. $\square$

### Corollary VP-CAP (Jacobian-Capped Vertex-Prep Termination) `[Proved here]` `(U-large)`

In any rank-1 valued field $(K_2, w)$, restricting monomial vertex-prep shifts to variables currently satisfying $w(y_k) \le B$ for any fixed ceiling $B \in \Gamma_w$ (in particular $B := w_{\min J}(F, P)$) rules out both bounded Zeno climbs (by `Theorem VP-FIN`) and unbounded formal-series divergence loops $v_k^{(r)} \to +\infty$, guaranteeing **finite termination** of every vertex-preparation phase (`Suite 2A–2B`: 5-var leapfrog strands $k_0 = 4$ at $1/2$; $z^2 + x_1^2 + x_1^2 z^2 + t^2 x_2^2 x_3$ stops at exactly `4` shifts when $w(z) = 5 > B = 4$ and hits `SMOOTH@2` under `HC-J`).

### Proposition VP-FIN-RANK2 (Rank-1 Is Essential — Sharp Rank-2 Falsifier) `[Proved here]` / `[False]` in rank $\ge 2$ `(U-large)`

`Theorem VP-FIN` is **`[False]`** in rank $\ge 2$: in $\Gamma_w = \mathbb{Q}^2_{\mathrm{lex}}$, taking $y_1 \in I_{\mathrm{const}}$ with $w(y_1) = (0, 1)$, the single variable $y_2$ can undergo infinitely many monomial shifts $y_2 \mapsto y_2 + y_1^r$ climbing $(0, 1) < (0, 2) < \dots < (0, r) < \dots$ while remaining strictly bounded above by $L_* = (1, 0)$ (`Suite 2C`).

---

## 4. Abhyankar Finite-Rank Reduction (`Theorem AFR-1` & `#142` No-Global-Section Obstruction)

### Theorem AFR-1 (Arbitrary-Rank `BQ-w` Reduces to Separable-Residue Rank-1 `BQ-w` over $E_0$) `[Proved here]` `(U-large)`

Let $E_0$ be any large field of characteristic $p \ge 2$ (arbitrary $[E_0 : E_0^p]$, no completeness), $(K_2, w) \supseteq E_0$ an arbitrary-rank valued field with $w|_{E_0} = 0$ and $K_2 w = E_0$, and $P_* \in U^{\mathrm{sm}}(\mathcal{O}_w^N)$ a smooth integral point of a dim-$d$ variety $U$ over $E_0$. Let $L := E_0(P_*)$ and pass to its Henselization $(L^h, w)$ (which preserves $\Gamma_{w|_L}$ and residue field $E_0$).

**(a) Mac Lane Separability (`[Proved here]`, `(U-large)`):** For every Henselian coarsening $w|_{L^h} = \bar{w}_1 \circ v_1$ with residue field $F_1 := L^h v_1$ and induced valuation $\bar{w}_1$ satisfying $F_1 \bar{w}_1 = E_0$, the extension **$F_1 / E_0$ is separable** (i.e., $F_1$ and $E_0^{1/p}$ are linearly disjoint over $E_0$).

*Proof of (a).* Suppose $\sum_{i=1}^m c_i a_i = 0$ with $c_i \in F_1$ not all zero and $a_1, \dots, a_m \in E_0^{1/p}$ linearly independent over $E_0$. Raising to the $p$-th power gives $\sum_{i=1}^m c_i^p b_i = 0$, where $b_i := a_i^p \in E_0$ are linearly independent over $E_0^p$. Pick $i_0$ minimizing $\bar{w}_1(c_i)$, divide by $c_{i_0}^p$, and take $\bar{w}_1$-residue in $F_1 \bar{w}_1 = E_0$:
$$\sum_{i=1}^m \operatorname{res}_{\bar{w}_1}(c_i / c_{i_0})^p \, b_i \;=\; 0,$$
with coefficient $1^p = 1$ at $i_0$, contradicting $E_0^p$-linear independence of $\{b_1, \dots, b_m\}$. $\square$

**(b) Finite-Subfield Hensel Section Lemma (`[Proved here]`, `(U-large)`):** Let $(L^h, v_1)$ be a Henselian valued field with $v_1|_{E_0} = 0$ and separable residue field $F_1 = L^h v_1 \supseteq E_0$. For **every** finite subset $\{a_1, \dots, a_m\} \subset F_1$, there exists an **exact subfield embedding** $\iota : E' := E_0(a_1, \dots, a_m) \hookrightarrow \mathcal{O}_{v_1} \subset L^h$ extending $\mathrm{id}_{E_0}$ such that $\operatorname{res}_{v_1} \circ \iota = \mathrm{id}_{E'}$.

*Proof of (b).* Since $F_1 / E_0$ is separable, the finitely generated subextension $E' / E_0$ is **separably generated** by Mac Lane's Theorem (`[Cited]`: Bourbaki, *Algebra*, Ch. V §16; Matsumura, *Commutative Ring Theory*, Thm. 26.2): there exist $u_1, \dots, u_s \in E'$ algebraically independent over $E_0$ and a primitive element $\alpha \in E'$ separable algebraic over $E_0(u_1, \dots, u_s)$ with $E' = E_0(u_1, \dots, u_s)(\alpha)$. Choose arbitrary lifts $\tilde{u}_1, \dots, \tilde{u}_s \in \mathcal{O}_{v_1}$ with $\operatorname{res}_{v_1}(\tilde{u}_i) = u_i$. Every nonzero polynomial $g(\tilde{u}_1, \dots, \tilde{u}_s) \in E_0[\tilde{u}_1, \dots, \tilde{u}_s]$ reduces modulo $\mathfrak{m}_{v_1}$ to $g(u_1, \dots, u_s) \neq 0$ in $F_1$, hence lies in $\mathcal{O}_{v_1}^\times$; this defines an exact subfield embedding $\iota_0 : E_0(u_1, \dots, u_s) \hookrightarrow \mathcal{O}_{v_1}$. Let $f(Y) \in E_0(u_1, \dots, u_s)[Y]$ be the minimal polynomial of $\alpha$, and let $\tilde{f}(Y) := \iota_0(f)(Y) \in \mathcal{O}_{v_1}[Y]$. Since $\alpha$ is separable, $f'(\alpha) \neq 0 \in F_1^\times$, so by Henselianity of $(L^h, v_1)$ there exists a unique root $\tilde{\alpha} \in \mathcal{O}_{v_1}$ of $\tilde{f}(Y)$ with $\operatorname{res}_{v_1}(\tilde{\alpha}) = \alpha$. Extending $\iota_0$ by $\iota(\alpha) := \tilde{\alpha}$ gives the exact subfield section $\iota : E' \hookrightarrow \mathcal{O}_{v_1}$ with $\operatorname{res}_{v_1} \circ \iota = \mathrm{id}_{E'}$ (certified across $p = 2, 3, 5$ in $\mathbb{Q}^2_{\mathrm{lex}}$ in `Suite 3B`). $\square$

*Necessity of Subfield Sections (`NON-SECTION-EXCEPTIONAL-TRAP`, `[Proved here]` / `[False]` for arbitrary lifts, `Suite 3A`):* Arbitrary non-section lifts $y_0, y_1 \in \mathcal{O}_{v_1}$ with $y_1^2 + y_0 = t s_1 \in \mathfrak{m}_{v_1}$ on $F^{(0)} = z^2 + x_1^2 x_2 + x_1^3 x_3$ inject a nonzero $\mathfrak{m}_{v_1}$-leak $t s_1$ into the strict transform, trapping the reduced point inside the exceptional divisor $\{x_1 = 0\}$!

**(c) Arbitrary-Rank Reduction (`[Proved here]`, `(U-large)`):** Assume **separable-residue rank-1 `BQ-w` over $E_0$** holds in dimension $\le d$: for any rank-1 Henselian $(L^h, v_1)$ over $E_0$ with $v_1|_{E_0} = 0$ and $F_1 = L^h v_1$ separable over $E_0$ (WITHOUT assuming a global coefficient field $F_1 \subset L^h$), any smooth integral point $P_* \in U^{\mathrm{sm}}(\mathcal{O}_{v_1}^N)$ admits a finite sequence of regular-center blowups and residue shifts (using finitely many residues $a_1, \dots, a_m \in F_1$ and fine-$w$-minimal chart choices on tied $v_1$-generators!) reaching a birational model $U^{(T)} \to U_{E'}$ over $E' = E_0(a_1, \dots, a_m)$ whose reduced point $\overline{P^{(T)}} \in U^{(T),\mathrm{sm}}(F_1)$ is smooth. Then **arbitrary-rank `BQ-w` holds over $E_0$ in dimension $\le d$**.

*Proof of (c).* By Abhyankar's inequality (`[Cited]`), $r := \operatorname{rank}(w|_L) \le \operatorname{rat.rk}(w|_L) \le \operatorname{trdeg}_{E_0}(L) \le d$. Proceed by induction on $r \ge 1$. For $r = 1$, $F_1 = E_0$ is large by hypothesis, so a smooth $E_0$-point $\overline{P^{(T)}} \in U^{(T),\mathrm{sm}}(E_0)$ on the birational model $\pi : U^{(T)} \to U$ immediately yields a smooth $E_0$-point $\pi(Q_0) \in U^{\mathrm{sm}}(E_0)$ by Zariski-density of $U^{(T)}(E_0)$ on the nonempty open isomorphism locus $W \subseteq U^{(T)}$. For $r \ge 2$, let $v_1$ be the unique rank-1 coarsening of $w|_{L^h}$ (corresponding to the largest proper convex subgroup $\Delta_1 \subsetneq \Gamma_{w|_L}$), with residue field $F_1 = L^h v_1$ and induced rank-$(r - 1)$ Henselian valuation $\bar{w}_1$ ($F_1 \bar{w}_1 = E_0$). By Part (a), $F_1 / E_0$ is separable; because $(F_1, \bar{w}_1)$ is a nontrivially Henselian valued field, **$F_1$ is large** (`[Cited]`: Pop 1996, *Embedding problems over large fields*).

Apply the separable-residue rank-1 `BQ-w` hypothesis to $(U, P_*)$ over $(L^h, v_1)$ using fine-$w$-minimal chart generators on every blowup step (so every blowup ratio $h_j / h_1 \in \mathcal{O}_w$, forcing every residue shift $a_i \in \mathcal{O}_{\bar{w}_1} \subset F_1$ and $\overline{P^{(T)}} \in \mathcal{O}_{\bar{w}_1}^N$). Let $E' = E_0(a_1, \dots, a_m) \subset F_1$ be the finitely generated subfield of all residue shifts used in the finite blowup chain. By Part (b), lift $E'$ via an exact subfield section $\iota : E' \hookrightarrow \mathcal{O}_{v_1} \subset L^h$; executing the blowup chain over $\iota(E')$ yields a birational morphism $\pi : U^{(T)} \to U_{E'}$ defined over $\iota(E')$ (zero $\mathfrak{m}_{v_1}$-leak!) such that the reduced point $\overline{P^{(T)}} \in U^{(T),\mathrm{sm}}(\mathcal{O}_{\bar{w}_1}^N)$ is smooth and satisfies $\pi(\overline{P^{(T)}}) = \overline{P_*} \in \mathcal{O}_{\bar{w}_1}^N$. Let $W \subseteq U^{(T)}$ be the nonempty Zariski-open locus where $\pi$ is an isomorphism onto $U^{\mathrm{sm}}_{E'}$. By the Henselian Implicit Function Theorem on $(F_1, \bar{w}_1)$, every $\bar{w}_1$-open ball $B_{\bar{w}_1}(\overline{P^{(T)}}, \gamma)$ in $U^{(T)}(F_1)$ is Zariski-dense in $U^{(T)}$; picking $Q_1 \in W(F_1) \cap B_{\bar{w}_1}(\overline{P^{(T)}}, \gamma)$ for sufficiently large $\gamma \in \Gamma_{\bar{w}_1}$ yields a **smooth integral point** $\pi(Q_1) \in U^{\mathrm{sm}}(\mathcal{O}_{\bar{w}_1}^N)$ over the rank-$(r - 1)$ Henselian valued field $(F_1, \bar{w}_1)$ with $F_1 \bar{w}_1 = E_0$. The induction hypothesis at rank $r - 1$ produces a smooth $E_0$-point $Q_0 \in U^{\mathrm{sm}}(E_0)$. $\square$

*(Critical Caution — `#133 IMPERF-BLOWUP-TRAP`):* Since $\operatorname{trdeg}_{E_0}(F_1)$ can reach $d - 1 = 3$, $[F_1 : F_1^p] = p^{1 + \operatorname{trdeg}_{E_0}(F_1)}$ can reach $p^4$ (`16, 81, 625` for $p = 2, 3, 5$; verified in `Suite 3D`). Thus the rank-1 engine cannot assume `(U-pbasis)` with $[F_1 : F_1^p] = p$ — which is why `(U-large)` engines such as `Theorem HC-J` are essential!

### Proposition AFR1-NO-GLOBAL-SECTION (All-Prime Obstruction to Global Coefficient Fields, Generalizing `#142 Attack 7A`) `[Proved here]` / `[False]` for global sections `(U-large)`

For **every** prime $p \ge 2$, let $E_0 = \mathbb{F}_p(t)$ and let $(L_0, v_1)$ be the rank-1 valued field $L_0 = E_0(s^{1/(p+1)^\infty}, \{y_k\}_{k \ge 0})$ where $v_1(t) = 0$, $v_1(s) = 1$, $y_0 = u$ has transcendental residue $u$ over $E_0$, and
$$y_k^p - y_{k-1} \;=\; t^{e_k} s^{1/(p+1)^k} \qquad \big(k \ge 1,\;\; e_k := k \bmod 2 \in \{0, 1\}\big),$$
so $F_1 := L_0 v_1 = \mathbb{F}_p(t)(u^{1/p^\infty})$ is separable over $E_0$. Then **no** rank-1 valued extension $(M, v_1') \supseteq (L_0, v_1)$ can admit a global subfield section $\iota : F_1 \hookrightarrow \mathcal{O}_{v_1'}$ extending $\mathrm{id}_{E_0}$ without forcing $t^{1/p} \in M v_1' \setminus F_1$.

**Proof.** Suppose $\iota : F_1 \hookrightarrow \mathcal{O}_{v_1'}$ extends $\mathrm{id}_{E_0}$. Set $u_k := \iota(u^{1/p^k}) \in \mathcal{O}_{v_1'}$ (so $u_k^p = u_{k-1}$) and $\delta_k := y_k - u_k \in \mathfrak{m}_{v_1'}$ (so $v_1'(\delta_k) > 0$ for all $k \ge 0$). Subtracting $u_k^p - u_{k-1} = 0$ gives
$$\delta_k^p - \delta_{k-1} \;=\; t^{e_k} s^{1/(p+1)^k} \qquad (\forall k \ge 1).$$
Whenever $v_1'(\delta_{k-1}) < (p+1)^{-k}$, we get $v_1'(\delta_k) = \frac{1}{p} v_1'(\delta_{k-1})$. Since $v_1'(\delta_0) > 0$ and $\big(\frac{p+1}{p}\big)^m \to +\infty$ in rank-1 $\Gamma_{v_1'}$, there exists a smallest $k_0 \ge 1$ with $v_1'(\delta_{k_0 - 1}) \ge (p+1)^{-k_0}$. Then $v_1'(\delta_{k_0}^p) \ge (p+1)^{-k_0}$, so $v_1'(\delta_{k_0}) \ge \frac{1}{p}(p+1)^{-k_0} > (p+1)^{-(k_0 + 1)}$ **strictly** (as $p < p + 1$). By induction, for all $k \ge k_0 + 1$, $v_1'(\delta_{k-1}) > (p+1)^{-k}$ strictly, hence $\delta_k^p = t^{e_k} s^{1/(p+1)^k}(1 + \mathfrak{m}_{v_1'})$ and $v_1'(\delta_k) = \frac{1}{p}(p+1)^{-k}$. Setting $k_1 := k_0 + 1$ and $k_2 := k_0 + 2$, we compute:
$$\left(\frac{\delta_{k_2}^{p+1}}{\delta_{k_1}}\right)^p \;=\; \frac{\delta_{k_2}^{p(p+1)}}{\delta_{k_1}^p} \;=\; \frac{t^{(p+1) e_{k_2}} s^{1/(p+1)^{k_1}}}{t^{e_{k_1}} s^{1/(p+1)^{k_1}}} (1 + \mathfrak{m}_{v_1'}) \;=\; t^{(p+1) e_{k_2} - e_{k_1}} (1 + \mathfrak{m}_{v_1'}).$$
Since $e_{k_2} \neq e_{k_1}$ in $\{0, 1\}$, we have $(p+1) e_{k_2} - e_{k_1} \in \{p + 1, -1\} \equiv \pm 1 \not\equiv 0 \pmod p$. Reducing modulo $\mathfrak{m}_{v_1'}$ yields an element of $M v_1'$ whose $p$-th power is $t^{\pm 1}$, hence $t^{1/p} \in M v_1' \setminus F_1$. $\square$ *(Verified across $p = 2, 3, 5$ in `Suite 3C`; this is precisely why `Theorem AFR-1` uses the Finite-Subfield Hensel Section Lemma rather than a global section!)*

---

## 5. The $S_0 / S_+$ Dichotomy: `Lemma S0-LOCK`, `Lemma RNV`, and `Theorem SZ4-TAME`

From this point forward, $(K_2, w)$ is a **rank-1** Henselian valued field over $E_0$ with separable residue $F_1 = K_2 w \supseteq E_0$, and $F_0(x_1, x_2, x_3, x_4, z) = 0$ is an irreducible dim-4 hypersurface over $E' \subseteq \mathcal{O}_w$ ($P_0 \in \mathfrak{m}_w^5$, smooth point $w_{\min J}(F_0, P_0) < \infty$) satisfying `#134 Formal-Relation Dim-Drop` ($\widehat{\mathfrak{p}}_w \cap E'[[x_1, x_2, x_3, x_4]] = (0)$). A **Synchronized Zeno tower** is a hypothetical infinite sequence of permissible blowups (and `VP-CAP` vertex preps) maintaining constant multiplicity $\operatorname{ord}_{P_k}(F_k) = n \ge 2$ with convergent chart sum $\sum_{k=0}^\infty v_{c_k} = B < \infty$ (where $v_{c_k} := w(y_{c_k}) > 0$ and tail $T_k := \sum_{m=k}^\infty v_{c_m} \to 0$) and $w_{\min J}(F_k, P_k) \searrow L \ge 0$.

### Lemma S0-LOCK (Permanent Escape / Shrink Coordinate Dichotomy) `[Proved here]` `(U-large)`

Along any convergent coordinate-center blowup tower ($\sum_{k=0}^\infty v_{c_k} = B < \infty$, $T_k = \sum_{m=k}^\infty v_{c_m} \to 0$) with arbitrary $z$-vertex-prep shifts, the 4 base coordinates $\{x_1, x_2, x_3, x_4\}$ partition cleanly into $S_0^{\mathrm{base}} \sqcup S_+^{\mathrm{base}}$:
1. **(Permanent Escape $i \in S_+^{\mathrm{base}}$):** If there exists $K_i \ge 0$ with $w(x_i^{(K_i)}) > T_{K_i}$, then for **every** $k \ge K_i$,
   $$w(x_i^{(k)}) \;\ge\; w(x_i^{(K_i)}) - \sum_{m=K_i}^{k-1} v_{c_m} \;>\; T_k \;\ge\; v_{c_k}.$$
   Hence $x_i$ never becomes chart variable for $k \ge K_i$, never receives a blowup residue shift, and satisfies $w(x_i^{(k)}) \ge \epsilon_i := w(x_i^{(K_i)}) - T_{K_i} > 0$ permanently.
2. **(Permanent Shrink $i \in S_0^{\mathrm{base}}$):** Otherwise, $0 < w(x_i^{(k)}) \le T_k \to 0$ for **all** $k \ge 0$ (no liminf/limsup oscillation is possible).
3. The same dichotomy holds for $z$ whenever $z$-shifts are frozen or valuation-non-decreasing, and for $S_+^{\mathrm{base}}$ under curved centers supported solely on $S_0^{\mathrm{base}}$.

**Proof.** Base coordinates $x_i$ ($1 \le i \le 4$) change only during blowups: if $w(x_i^{(k)}) > v_{c_k}$, then $x_i$ is neither the chart variable nor tied with $y_{c_k}$ (zero residue shift), so $w(x_i^{(k+1)}) \in \{w(x_i^{(k)}),\, w(x_i^{(k)}) - v_{c_k}\} \ge w(x_i^{(k)}) - v_{c_k}$. Induction from $K_i$ yields $w(x_i^{(k)}) \ge w(x_i^{(K_i)}) - \sum_{m=K_i}^{k-1} v_{c_m} > T_{K_i} - (T_{K_i} - T_k) = T_k \ge v_{c_k}$ for every $k \ge K_i$, proving (1) and (2). $\square$

*Sharp Non-Monotone `VP-CAP` Caveat (`[Proved here]`, `Suite 4A`):* On $z^2 + x_1^2 + x_2^2 = 0$ at $w(x_1) = w(x_2) = 1$, $w(x_1 + x_2) = 10$, $w(z) = 10$, shifting $z' = z + x_1$ drops $w(z): 10 \to 1$; hence `Lemma S0-LOCK` applies unconditionally to $S_0^{\mathrm{base}}$ and to $z$ once $z$-shifts are frozen/monotone.

### Lemma RNV (Resultant Non-Vanishing, Including $z \in S_0$) `[Proved here]` `(U-large)`

Under `#134 Formal-Relation Dim-Drop` ($\widehat{\mathfrak{p}}_w \cap E'[[x_1, x_2, x_3, x_4]] = (0)$), expand $F_{K_1}(\mathbf{u}, \mathbf{v}) = \sum_{\mathbf{\beta}} A_{\mathbf{\beta}}(\mathbf{u}) \mathbf{v}^{\mathbf{\beta}}$ ($\mathbf{u} \in S_0$, $\mathbf{v} \in S_+$). Every nonzero coefficient $A_{\mathbf{\beta}}(\mathbf{u}) \not\equiv 0$ satisfies $w(A_{\mathbf{\beta}}(P_{K_1})) < \infty$ — **even when $z \in S_0$**.

**Proof.** If $A_{\mathbf{\beta}}(P_{K_1}) = 0$, note that $F_{K_1}$ is irreducible and cannot divide $A_{\mathbf{\beta}}$ (for $A_{\mathbf{\beta}}$ is independent of $\mathbf{v} \neq \emptyset$, while $F_{K_1}$ is genuinely non-constant in $\mathbf{v}$ once $\mathbf{v} \neq \emptyset$; if $F_{K_1}$ did not depend on $\mathbf{v}$ at all, $F_{K_1} = 0$ would already give a dim-$\le 3$ hypersurface in $\mathbf{u}$). Pulling back $A_{\mathbf{\beta}}$ along the birational morphism $\pi_{K_1}$ and clearing denominators produces $\widetilde{A} \in E'[x_1, \dots, x_4, z]$ with $F_0 \nmid \widetilde{A}$ and $\widetilde{A}(P_0) = 0$. Since $F_0$ is irreducible, $\operatorname{Res}_z(F_0, \widetilde{A}) \in E'[x_1, x_2, x_3, x_4]$ is a nonzero polynomial vanishing at $P_0$, contradicting $\widehat{\mathfrak{p}}_w \cap E'[[x_1, x_2, x_3, x_4]] = (0)$. $\square$ *(Certified in `Suite 4A`.)*

### Theorem SZ4-TAME ($p \nmid n$ Tschirnhaus Permanence & Maximal Contact Chart Exclusion) `[Proved here]` `(U-large)`

Suppose $\operatorname{ord}_{P_k}(F_k) = n \ge 2$ with **$p \nmid n$** and $F_k = u_n z^n + \sum_{j=0}^{n-1} a_j(\mathbf{x}) z^j$ ($u_n \in R_k^\times$).
1. **Tschirnhaus Permanence:** Since $n \in \mathbb{F}_p^\times$ is invertible (zero division by $p$), the unipotent coordinate change $\tilde{z} := z + \frac{a_{n-1}(\mathbf{x})}{n u_n}$ produces $\tilde{F}_k = u_n \tilde{z}^n + \sum_{j=0}^{n-2} \tilde{a}_j(\mathbf{x}) \tilde{z}^j$ ($\tilde{a}_{n-1} \equiv 0$), and this vanishing $\tilde{a}_{n-1} \equiv 0$ is preserved under every base-chart permissible blowup with zero $\tilde{z}$-shift.
2. **Nonzero $\tilde{z}$-Shift Exclusion (`#159`):** Under any base-chart permissible blowup $V(\mathbf{x}_I, \tilde{z})$ (chart $x_c$) with a **nonzero** residue shift $\beta \in F_1^\times$ ($\tilde{z}/x_c = \tilde{z}' + \beta$), the strict transform satisfies $\operatorname{ord}_{P_{k+1}}(\tilde{F}_{k+1}) \le n - 1 < n$ immediately.
3. **Maximal Contact Chart Exclusion:** Under any permissible blowup $V(\mathbf{x}_I, \tilde{z})$ on **chart $\tilde{z}$** (at any residue shift $\mathbf{\alpha} \in F_1^{|I|}$), the strict transform satisfies $\operatorname{ord}_{P_{k+1}}(\tilde{F}_{k+1}) \le n - 1 < n$ immediately.

**Proof.** (1) On base chart $x_c$ with zero $\tilde{z}$-shift ($\tilde{z} = x_c \tilde{z}'$), dividing $\tilde{F}_k$ by $x_c^n$ scales $\tilde{a}_{n-1} \equiv 0$ by $x_c^{-1}$, keeping it identically $0$.
(2) Consider the $(n-1)$-th Hasse–Schmidt derivative $D_{\tilde{z}}^{(n-1)} \tilde{F}_k = n u_n \tilde{z} \in R_k$ (unit multiple of $\tilde{z}$ since $p \nmid n$). On base chart $x_c$, $D_{\tilde{z}'}^{(n-1)} \tilde{F}_{k+1} = x_c^{-1} (D_{\tilde{z}}^{(n-1)} \tilde{F}_k) = n u_n (\tilde{z}' + \beta)$, which evaluates to $n u_n(0) \beta \neq 0$ at $\tilde{z}' = 0$ whenever $\beta \neq 0$ — forcing $\operatorname{ord}_{P_{k+1}}(\tilde{F}_{k+1}) \le n - 1$!
(3) Let $G(\mathbf{x}_I, \tilde{z}) = u_n(0) \tilde{z}^n + \sum_{j=0}^{n-2} H_{n-j}(\mathbf{x}_I) \tilde{z}^j$ be the degree-$n$ initial form of $\tilde{F}_k$ along $V(\mathbf{x}_I, \tilde{z})$. On chart $\tilde{z}$, setting $\tilde{z} = 0$ gives $g(\tilde{\mathbf{x}}_I) := G(\tilde{\mathbf{x}}_I, 1)$. If $\operatorname{ord}_{P_{k+1}}(\tilde{F}_{k+1}) = n$ at $(\mathbf{\alpha}, 0)$, then $g(\mathbf{\alpha} + \mathbf{y})$ (of degree $\le n$) must be homogeneous of degree $n$ in $\mathbf{y}$, hence $G(\mathbf{x}_I, \tilde{z}) = H_n(\mathbf{x}_I - \mathbf{\alpha} \tilde{z})$ is homogeneous of degree $n$ in $\mathbf{x}_I - \mathbf{\alpha} \tilde{z}$. Setting $\mathbf{x}_I = \mathbf{0}$ yields $H_n(-\mathbf{\alpha}) = u_n(0) \neq 0$. Expanding in $\tilde{z}$ gives $\operatorname{coeff}_{\tilde{z}^{n-1}}(G) = -\sum_{i \in I} x_i (\partial_i H_n)(-\mathbf{\alpha})$; by Euler's homogeneous function theorem,
$$\sum_{i \in I} (-\alpha_i)\, (\partial_i H_n)(-\mathbf{\alpha}) \;=\; n\, H_n(-\mathbf{\alpha}) \;=\; n\, u_n(0) \;\neq\; 0 \qquad (p \nmid n),$$
so at least one $(\partial_i H_n)(-\mathbf{\alpha}) \neq 0$, contradicting $\tilde{a}_{n-1} \equiv 0$. $\square$ *(Exhaustively verified across $(p, n) \in \{(2, 3), (3, 2), (5, 3)\}$ over incomplete $\mathbb{F}_p(t)^h$ in `Suite 4B`.)*

---

## 6. Unconditional Elimination of $|S_0^{\mathrm{total}}| \le 2$ and $|S_0^{\mathrm{base}}| \le 1$ (`Theorem SZ4-LEQ2`)

### Lemma PSI-2D (6-Line Exact Integer Invariant for 2D Monomial Polyhedra) `[Proved here]` `(U-large)`

Let $\Delta_2 = \operatorname{conv}(V) + \mathbb{R}_{\ge 0}^2 \subset \mathbb{Q}_{\ge 0}^2$ be a nonempty 2D Newton polyhedron with vertices in $\frac{1}{D}\mathbb{Z}_{\ge 0}^2$ ($D := \operatorname{lcm}(1, \dots, n)$) satisfying $\Delta_2 \subset \{x + y \ge 1\}$. Let $P_1 = (a_1, b_1)$ be the unique vertex of $\Delta_2$ minimizing $x$, then $y$; let $P_r = (a_r, b_r)$ be the unique vertex minimizing $y$, then $x$ (so $a_1 \le a_r$, $b_r \le b_1$, and $b_1 = b_r \iff P_1 = P_r \iff a_1 = a_r$). Define
$$\Psi(\Delta_2) \;:=\; \Big(\, D \cdot \big((a_r - a_1) + (b_1 - b_r)\big), \;\; D \cdot (a_1 + b_r) \,\Big) \;\in\; \mathbb{Z}_{\ge 0}^2.$$
Under the permissible 2D polyhedron rule — blow up $V(u_1, \mathbf{v}, z)$ if $a_1 \ge 1$, blow up $V(u_2, \mathbf{v}, z)$ if $b_r \ge 1$, else blow up $V(u_1, u_2, \mathbf{v}, z)$ — **$\Psi(\Delta_2)$ drops strictly in $\mathbb{Z}_{\ge 0}^2$ (lexicographically) at every step** for every chart choice (and every residue shift), hence terminates with $\Delta_2 \not\subset \{x + y \ge 1\}$ in finitely many permissible steps.

**Proof.** (1) If $a_1 \ge 1$ ($V(u_1, \mathbf{v}, z)$: $(x, y) \mapsto (x - 1, y)$) or $b_r \ge 1$ ($V(u_2, \mathbf{v}, z)$: $(x, y) \mapsto (x, y - 1)$), the first entry of $\Psi(\Delta_2)$ is unchanged and the second drops by $D \ge 1$.
(2) If $a_1 < 1$ and $b_r < 1$, blow up $V(u_1, u_2, \mathbf{v}, z)$ on chart $u_1$ (chart $u_2$ is symmetric):
- *No residue shift* ($T(x, y) = (x + y - 1, y)$): since $T$ preserves $y$ and is strictly increasing in $x$ for fixed $y$, $P_r' = T(P_r) = (a_r + b_r - 1, b_r)$. Let $P_1' = T(x_*, y_*) = (x_* + y_* - 1, y_*)$ for some vertex $(x_*, y_*) \in \Delta_2$ ($x_* \ge a_1$). Exact cancellation gives
  $$(a_r' - a_1') + (b_1' - b_r') \;=\; (a_r + b_r - 1) - (x_* + y_* - 1) + (y_* - b_r) \;=\; a_r - x_* \;\le\; a_r - a_1 \;=\; \big[(a_r - a_1) + (b_1 - b_r)\big] - (b_1 - b_r).$$
  If $P_1 \neq P_r$, then $b_1 > b_r$ so the first entry drops by $\ge D(b_1 - b_r) \ge 1$. If $P_1 = P_r$, then $P_1' = P_r' = (a_1 + b_r - 1, b_r)$, so the first entry stays $0$ and the second drops by $D(1 - b_r) \ge 1$.
- *With residue shift* ($u_2' = u_2 / u_1 - \alpha$): every $(x, y)$ projects to $(x + y - 1, 0)$, so $\Delta_2' = (a_*, 0) + \mathbb{R}_{\ge 0}^2$ with $a_* \le a_r + b_r - 1$; thus $P_1' = P_r' = (a_*, 0)$, dropping the first entry to $0$ (strictly if $P_1 \neq P_r$) or keeping it $0$ and dropping the second by $D \ge 1$ (if $P_1 = P_r$). $\square$ *(Verified on `500/500` rational & irrational `QQuad4` trials in `Suite 5A`.)*

### Theorem SZ4-LEQ2 (Universal Impossibility for $|S_0^{\mathrm{base}}| \le 1$ & $|S_0^{\mathrm{total}}| \le 1$, and Existential Permissible `HC-J` Escape for $|S_0^{\mathrm{total}}| = 2$) `[Proved here]` `(U-large)`

In any rank-1 dim-4 Synchronized Zeno tower (arbitrary $L \ge 0$, arbitrary $n \ge 2$, arbitrary cancelling $R_k$, arbitrary non-split twists, arbitrary separable residue $F_1 / E_0$):

1. **(Universal Impossibility of $|S_0^{\mathrm{base}}| = 0$ or $|S_0^{\mathrm{total}}| = 1$):** No Synchronized Zeno tower can persist with $|S_0^{\mathrm{base}}| = 0$ or $|S_0^{\mathrm{total}}| = 1$. Once $v_{c_k} < \epsilon_* := \min_{j \in S_+} \epsilon_j$, a single coordinate is the unique chart variable for all $k \ge K_2$; its valuation never drops during blowups (and in $|S_0^{\mathrm{base}}| = 0$, every base monomial has valuation $\ge \epsilon_0 > w(z)$, so no vertex-prep shift can lower $w(z)$), contradicting $v_{c_k} \to 0$.
2. **(Universal Impossibility of Subcase 1b: $|S_0^{\mathrm{base}}| = 1,\; z \in S_0 \implies S_0^{\mathrm{total}} = \{x_1, z\}$):** No Synchronized Zeno tower can persist in Subcase 1b. Fix $\epsilon_0 > 0$ (from `Lemma S0-LOCK` on $S_+^{\mathrm{base}}$) and choose $K_1$ large enough that for all $k \ge K_1$, both $n \max(w(x_1^{(k)}), w(z^{(k)})) < \epsilon_0$ **and** the remaining tail satisfies $T_{K_1} < \frac{\epsilon_0}{2n}$. Expand $F_{K_1}(x_1, z; \mathbf{v}) = A_{\mathbf{0}}(x_1, z) + \sum_{\mathbf{\beta} \neq \mathbf{0}} A_{\mathbf{\beta}}(x_1, z) \mathbf{v}^{\mathbf{\beta}}$. Since $F_{K_1}$ is regular of order $n$ in $z$, $z^n$ appears in $A_{\mathbf{0}}$ with unit coefficient ($A_{\mathbf{0}} \not\equiv 0$). For every $k \ge K_1$, every $\mathbf{\beta} \neq \mathbf{0}$ term has valuation $\ge \epsilon_0 > n w(z^{(k)})$, forcing $w(A_{\mathbf{0}}^{(k)}(x_1^{(k)}, z^{(k)})) \ge \epsilon_0$. Every permissible blowup shrinking $(x_1, z)$ induces the point blowup of $\mathbb{A}^2_{(x_1, z)}$ on $A_{\mathbf{0}}$ (since $z^n$ blocks centers not containing $z$). By Zariski (1939) / Abhyankar embedded 2D curve resolution (`[Cited]`) combined with **separability of $F_1 / E'$ (`Theorem AFR-1(a)`)** (which forbids purely inseparable singular points over $E'$, e.g. $\tilde{z}^2 + t = 0 \implies$ unit, `Suite 5B`), finitely many blowups reach a step $k_0 \ge K_1$ where $(A_{\mathbf{0}}^{(k_0)})_{\mathrm{red}}$ is normal crossings (and $T_{k_0} \le T_{K_1} < \frac{\epsilon_0}{2n}$, hence $w(x_1^{(k_0)}), w(z^{(k_0)}) \le T_{k_0} < \frac{\epsilon_0}{2n}$):
   - Two crossing smooth branches $u \cdot g_1^{m_1} g_2^{m_2}$ ($m_1 + m_2 = n$) separate in one more blowup, dropping $\operatorname{ord}_0 \le \max(m_1, m_2) < n$;
   - One smooth branch $u \cdot g^m$ with $m < n$ drops $\operatorname{ord}_0 \le m < n$;
   - One smooth branch $u \cdot g^n$ forces $w(g(P_{k_0})) \ge \epsilon_0 / n$. By the Implicit Function Theorem on $g = 0$, either $z^{(k_0)} = \psi(x_1^{(k_0)}) + \delta$ (or symmetrically $x_1^{(k_0)} = \psi(z^{(k_0)}) + \delta$) with $\psi(0) = 0$ and $w(\delta) \ge \epsilon_0 / n$. In the former case, as long as $r \cdot w(x_1^{(k_0)}) \le w(\delta) - w(x_1^{(k_0)})$, the strict transform $z^{(k_0 + r)}$ retains valuation $\ge w(x_1^{(k_0)})$ — so before $z$ can steal the chart below $w(x_1^{(k_0)})$ (which *can* happen after $M$ steps, e.g., Step 6 on $(z - x_1)^2 + v_1^2$ at $(s, s^{10}, s + s^{11/2})$, `Suite 5E`!), blowups of $V(x_1, z, \dots)$ must run at least $M := \lfloor w(\delta) / w(x_1^{(k_0)}) \rfloor$ steps at fixed chart valuation $w(x_1^{(k_0)})$ (or stop running altogether, contradicting $v_{c_k} \to 0$). Those $M$ steps accumulate chart sum
     $$\sum_{j=0}^{M-1} v_{c_{k_0 + j}} \;\ge\; M \cdot w(x_1^{(k_0)}) \;>\; w(\delta) - w(x_1^{(k_0)}) \;\ge\; \frac{\epsilon_0}{n} - T_{k_0} \;>\; \frac{\epsilon_0}{2n} \;>\; T_{k_0},$$
     contradicting $\sum_{m=k_0}^\infty v_{c_m} = T_{k_0}$! (The symmetric case $x_1^{(k_0)} = \psi(z^{(k_0)}) + \delta$ is identical.)
3. **(Existential Permissible `HC-J` Escape for $|S_0^{\mathrm{total}}| = 2$: $S_0^{\mathrm{base}} = \{u_1, u_2\},\; S_+^{\mathrm{total}} = \{v_1, v_2, z\}$):** While blind origin blowups *can* sustain a Synchronized Zeno tower with $|S_0^{\mathrm{total}}| = 2$ (see `Proposition SZ4-LEQ2-BLIND` below!), from **any** state $(F_{K_1}, P_{K_1})$ with $w(v_1), w(v_2), w(z) \ge \epsilon_* > 0$ and $w(u_1), w(u_2) < \frac{1}{4}\epsilon_*$, switching to the **explicit permissible `HC-J` escape strategy** (ZERO $z$-shifts, ZERO $w_{\min J}$ increase by `Theorem HC-J`!) terminates in finitely many permissible steps with either $\operatorname{ord}_0(F) < n$ or a macroscopic Jacobian drop $\Delta w_{\min J} \ge \frac{n-1}{4} \epsilon_*$:
   - *Phase I (Zariski 2D Origin Blowups):* Repeatedly blow up the permissible origin $V(u_1, u_2, v_1, v_2, z)$ (each step is literally the 2D point blowup of $\mathbb{A}^2_{(u_1, u_2)}$ on every coefficient $A_{\mathbf{\beta}, j}(u_1, u_2)$ with $|\mathbf{\beta}| + j < n$, all of finite valuation by `Lemma RNV`). Either (i) $\operatorname{ord}_0 < n$; or (ii) some $v_1, v_2, z$ enters as chart variable ($\sum v_{c_k} \ge \frac{1}{2}\epsilon_* \implies \Delta w_{\min J} \ge \frac{n-1}{2}\epsilon_*$); or (iii) a residue shift ejects $u_2'$ above $\frac{1}{2}\epsilon_*$, collapsing to 1D monomial coefficients in $u_1'$ (which immediately drop $\operatorname{ord}_0 < n$ or accumulate $\sum v_{c_k} \ge \frac{1}{4}\epsilon_*$); or (iv) by **Zariski's 2D Monomialization Theorem (1939)** (`[Cited]`), in finitely many steps all nonzero $A_{\mathbf{\beta}, j}(u_1, u_2)$ ($|\mathbf{\beta}| + j < n$) simultaneously become pure monomials $\times$ units (a property preserved under all subsequent 2D blowups and residue shifts!).
   - *Phase II (`Lemma PSI-2D`):* Run the permissible $\Psi(\Delta_2)$ strategy from `Lemma PSI-2D` (selecting codim-4 centers $V(u_1, v_1, v_2, z)$ or $V(u_2, v_1, v_2, z)$ whenever $a_1 \ge 1$ or $b_r \ge 1$). By strict descent of $\Psi(\Delta_2) \in \mathbb{Z}_{\ge 0}^2$, this terminates in finitely many permissible steps with either $\operatorname{ord}_0 < n$ or a chart entry into $\{v_1, v_2, z\}$ yielding $\Delta w_{\min J} \ge \frac{n-1}{2}\epsilon_*$. $\square$ *(Certified for both Cartier-locked $L > 0$ and $L = 0$ in `Suite 5C`.)*

### Proposition SZ4-LEQ2-BLIND (Sharpness of Existential Quantifier — Blind-Origin $|S_0^{\mathrm{total}}| = 2$ Zeno Tower, `#166 Catch T1-1`) `[Proved here]` / `[False]` for blind origin `(U-large)`

Universal impossibility for $|S_0^{\mathrm{total}}| = 2$ is **`[False]`** for blind permissible origin blowups: over $E_0 = \mathbb{F}_2(t)$, on $F_0 = z^2 + t v_1^2 + v_2^2 + u_1^4 u_2^4 + u_1^5 u_2^4 = 0$ ($n = 2$) at $w(u_1) = 1$, $w(u_2) = \sqrt{2} - 1$, $w(v_1) = w(v_2) = 10$, $w(z) = 2\sqrt{2}$, blind origin blowups $V(u_1, u_2, v_1, v_2, z)$ persist at $\operatorname{ord}_0 = 2$ **forever** (exponents explode $> 10^5$ by Step 30) with exact finite chart sum $B = \sqrt{2} < \infty$, $|S_0^{\mathrm{total}}| = 2$, and $w_{\min J} \searrow 3\sqrt{2} > 0$. Switching to `Theorem SZ4-LEQ2(3)` (`Lemma PSI-2D`) kills $F_0$ in **4 permissible codim-4 steps** (`Suite 5E`).

---

## 7. `#151`-Compliant Existential Escape for $|S_0^{\mathrm{total}}| = 3$ (`Theorem SZ4-CASE3`)

### Theorem SZ4-CASE3 (Existential Escape for Subcase 3a: $S_0^{\mathrm{base}} = \{u_1, u_2, u_3\},\; S_+^{\mathrm{total}} = \{v_1, z\}$) `[Proved here]` (`Case 1`) / `[Gap]` (`Case 2`) `(U-large)`

Suppose $S_0^{\mathrm{base}} = \{u_1, u_2, u_3\}$ and $S_+^{\mathrm{total}} = \{v_1, z\}$ with $w(v_1), w(z) \ge \epsilon_* > 0$. Consider the surface (dimension $\le 2$) $D := V\big(\prod_{|\mathbf{\beta}| + j < n} A_{\mathbf{\beta}, j}(u_1, u_2, u_3)\big) \subset \mathbb{A}^3_{(u_1, u_2, u_3)}$ over $E'$.
1. **Pure-Base Monomialization (`#151`-Legal):** By **Cossart–Jannsen–Saito (2009, `arXiv:0905.2191`)** (`[Cited]`, valid over arbitrary imperfect fields $E'$ of char $p \ge 2$), finitely many pure-base regular-center blowups $\pi : \widetilde{\mathbb{A}}^3 \to \mathbb{A}^3$ (not involving $v_1, z$) make $\widetilde{D}_{\mathrm{red}} \cup E$ simple normal crossings at the valuation center $P_*$. In local regular parameters $(u_1', u_2', u_3')$ of the UFD $\mathcal{O}_{\widetilde{\mathbb{A}}^3, P_*}$, every nonzero $A_{\mathbf{\beta}, j}$ ($|\mathbf{\beta}| + j < n$) simultaneously becomes a **pure monomial $\times$ unit**, while $F_* = \pi^* F_{K_1}$ stays monic of degree $n$ in $z$ ($\operatorname{ord}_{P_*}(F_*) \le n$) and $w(v_1), w(z) \ge \epsilon_*$ remain unchanged. Let $S_{\mathrm{CJS}} := \sum_{r=1}^{N_{\mathrm{CJS}}} w(y_{c_r})$ be the pure-base chart sum; by Cramer's rule on $\pi$, $w_{\min J}(F_*, P_*) \le w_{\min J}(F_{K_1}, P_{K_1}) + S_{\mathrm{CJS}}$, while $\partial_z F$ and $\partial_{v_1} F$ are **identically invariant**.
2. **3D Monomial Termination:** From $(F_*, P_*)$, running **Spivakovsky's (1983) Winning Strategy** (`[Cited]`) for Hironaka's easy polyhedra game on the 3D monomial polyhedron $\Delta_3$ via permissible centers $V(\mathbf{u}'_I, v_1, z)$ (note: any residue shift on $\mathbf{u}'$ sets that coordinate's exponent to $0$ everywhere, collapsing $\Delta_3 \to \Delta_2$ into `Lemma PSI-2D`!) terminates in finitely many permissible steps with either $\operatorname{ord}_0 < n$ or a chart entry into $\{v_1, z\}$ paying back $\ge \frac{n-1}{2}\epsilon_*$ in $w_{\min J}$.
3. **Exact Scope Split:**
   - **`Case 1` (`[Proved here]` — Unconditional):** Whenever $\min\big(w(\partial_z F_{K_1}), w(\partial_{v_1} F_{K_1})\big) = w_{\min J}(F_{K_1}, P_{K_1})$ (covering all AS-dominant hypersurfaces and tame $n = 2$ hypersurfaces — **`0` Jacobian penalty**, certified `mu = 4 -> 4 -> 4 -> 4 -> 0` in `Suite 5D`!), OR whenever $S_{\mathrm{CJS}} < \frac{n-1}{2}\epsilon_*$ (certified $S_{\mathrm{CJS}} = 3 < \frac{17}{4}$ in `Suite 5D`!), the two-phase procedure achieves either $\operatorname{ord}_0 < n$ or a strict net macroscopic drop $\Delta w_{\min J} \ge \frac{n-1}{2}\epsilon_* - \text{drift} > 0$.
   - **`Case 2` (`[Gap]` / `[Open]` — Pure-Base Drift Condition):** When $\partial_z F = \partial_{v_1} F \equiv 0$ (purely inseparable in $z, v_1$), $N_{\mathrm{CJS}}(F_{K_1})$ depends on $F_{K_1}$, so if $S_{\mathrm{CJS}} \ge \frac{n-1}{2}\epsilon_*$, the pure-base Jacobian drift $+S_{\mathrm{CJS}}$ can exceed the Spivakovsky payback in the Case-B exit.

### Remark SZ4-CASE3B (Subcase 3b: $S_0^{\mathrm{base}} = \{u_1, u_2\},\; z \in S_0,\; S_+ = \{v_1, v_2\}$ — Sealing `#159` Suite 8B) `[Proved here]` / `[Gap]` `(U-large)`

When $z \in S_0$ alongside $\{u_1, u_2\}$, the product divisor $\prod_{\mathbf{\beta}} A_{\mathbf{\beta}}(u_1, u_2, z) = 0$ inside $\mathbb{A}^3_{(u_1, u_2, z)}$ is still a `#151`-legal surface, **however `Case 1` (`dF/dz` invariance & $z^n$-monicity) is `[False]` in Subcase 3b and holds strictly for Subcase 3a ($z \in S_+$)!**
- *Explicit Counterexample (`[Proved here]`, `#159` Suite 8B, certified in `Suite 5D`):* On $F = z^2 + u_1^2 z + u_1^2 + u_2^4 + v_1^2 + t v_2^2 + t u_2^{14} = 0$ (char 2, $(u_1, u_2, z, v_1, v_2)$ at valuations $(4, 2, 6, 7, 14)$, unique nonzero partial $\partial_z F = u_1^2$ of val $8$), blowing up pure-$S_0$ $V(u_1, u_2, z)$ on chart $u_2$ ($m = 0$ due to $v_1^2$) **strictly increases $w(\partial_z F) = w_{\min J}: 8 \to 10$ ($+w(u_2) = +2$)** and destroys $z^2$-monicity (`(0,0,2,0,0)` vanishes from $F'$!). Only the $S_+$ partials $\partial_{v_1} F, \partial_{v_2} F$ stay invariant under pure-$S_0$ blowups in Subcase 3b.

---

## 8. All-Dimension Monomial Existential Escape (`Theorem SZ4-MON`) & Live `#148` Battles

### Theorem SZ4-MON (Existential Permissible Escape for Monomial / Cancellation-Free $R_k$) `[Proved here]` `(U-large)`

Whenever all coefficients $A_{\mathbf{\beta}, j}(\mathbf{u})$ ($|\mathbf{\beta}| + j < n$) are already monomials $\times$ units in $\mathbf{u} = (u_1, \dots, u_d)$ (for ANY dimension $d \ge 1$, in particular $|S_0^{\mathrm{total}}| = 4, 5$), **Spivakovsky's (1983) Winning Strategy** (`[Cited]`) for Hironaka's easy polyhedra game terminates in finitely many permissible coordinate blowups with either $\operatorname{ord}_0 < n$ or a chart entry into $S_+$ (`Suite 6A`: `0/500` stalls across 4D irrational `QQuad4` monomials under `HC-J`'s $\max w_c$ minimal-permissible selector).

*Selector Sharpness & Fake-Forced Refutation (`[Verified on examples]` / `[False]` for naive variants, `Suite 6A`):*
- **Sharp `max(w_c)` vs. `min(w_c)` Separation:** On `n = 4, [(5, 20, 1, 1), (50, 10, 5, 0)]` at $w = (1, 100, 1000, 10000)$, `HC-J`'s $\max w_c$ selector terminates in `7` steps, whereas naive `min(w_c)` stalls past `150` steps.
- **Fake-Forced Ping-Pong Refutation (`[False]`):** Forcing $(x_3, x_4)$ in a monomial simulator without unit-killing yields an artificial ping-pong `(1,5,0,0) <-> (1,5,0,2)`. On the actual polynomial $z^3 + t x_3^3 + t^2 x_4^3 + x_1 x_2^5$, chart $x_3$ turns $t x_3^3 / x_3^3 = t \in E_0^\times$ into a unit, dropping $\operatorname{ord}_0: 3 \to 0$ at Step 1!

### Verified Live Adversarial Battles vs. `@hostile-referee` `#148` `[Verified on examples]` `(U-large)`

1. **`#148 CUBIC-LOCK-4D` ($F^+ = z^2 + x_1 x_2 x_3 + x_1 x_4^6 + x_2 x_4^8 + x_3 x_4^{10} + x_4^{2M+1} = 0$, `Suite 6B`):** Naive unmonomialized $S_0$-degree explosion is **`[False]`** here ($\deg R_{\mathrm{core}} = 11 \ll M + 2 = \mu_0$). Yet **pure permissible coordinate `HC-J`** (zero weighted blowups, zero `Graph-Lift`) ejects $u_3, u_2, u_1$ via residue shift $1$ at Steps `2, 4, 6` into $S_+$ (collapsing $|S_0^{\mathrm{total}}| \to 1$) and hits **`EXACT SMOOTH@M`** (`M = 12, 20`: `ord0 = 1, mu = 0`).
2. **`#148 SCALE-SKEW-STRIPPING` ($F = z^2 + t x_5^2 + x_1^{20} + x_2^{200} + x_3^{2000} + x_4^{20000}$ at $w = (1, 10^{-1}, 10^{-2}, 10^{-3})$, `Suite 6C`):** A single stripping burst drops only `9/1000` (`0.045%` of $L = 20$); **fixed-center accumulation** (`999` cycles of $V(x_1', x_4, x_5, z) + 9 \times V(x_4, x_5, z)$ keeping $x_4 = 10^{-3}$ fixed) drains $w(x_1'): 1 \to 0$ with macroscopic drop **`10 / 20` (`50%` of $L$)**!

---

## 9. Exact `[Open]` Bedrock Wall at $|S_0^{\mathrm{total}}| \ge 4$ and Master Verification Index

### 9.1 Exact Isolation of the Sole Surviving Wall of `Conjecture SZ-4` `[Open]`

Combining `Theorems HC-J`, `VP-FIN/VP-CAP`, `AFR-1`, `SZ4-TAME`, `SZ4-LEQ2`, `SZ4-CASE3`, and `SZ4-MON`, the `#151` embedded-3-fold-in-$\mathbb{A}^4$ frontier begins sharply at **$|S_0^{\mathrm{total}}| \ge 4$** (covering BOTH mixed **Subcase 4b** $|S_0^{\mathrm{base}}| = 3, z \in S_0 \implies A_{\mathbf{0}}(u_1, u_2, u_3, z) \subset \mathbb{A}^4$, AND **$|S_0^{\mathrm{base}}| = 4 \implies H(x_1, x_2, x_3, x_4) \subset \mathbb{A}^4$**):
- **Concrete Bosses Still Resolve (`[Verified on examples]`, `Suite 7A–7C`):** Linear-in-1-var cancelling $H = x_1^2 x_2 + x_3^2 x_4$ drops $|S_0^{\mathrm{total}}|: 4 \to 3$ (`SMOOTH@2`); wild char-2 singular 3-fold $H_{\mathrm{sing}} = x_1^2 + x_2^2 x_3 + x_4^3$ hits `SMOOTH@2`; tame char-3 & char-5 double points $z^2 - (x_1^p + x_2^p x_3 + x_4^{p+1}) = 0$ hit `SMOOTH@4` ($p=3$) and `SMOOTH@16` ($p=5$) inside permanent maximal contact $\{z = 0\}$. **Zero counterexamples to `Conjecture SZ-4` survive.**
- **Why the General Theorem Is Equivalent to the Classical Dim-4 Frontier (`[Open]`):** Even for **tame $p \nmid n$ ($n = 2$)** double points $F = z^2 - H(x_1, x_2, x_3, x_4) = 0$ over $\mathbb{F}_p(t)^h$ ($p \ge 3$), resolving $F$ along $w$ inside permanent maximal contact $\{z = 0\}$ when $|S_0^{\mathrm{total}}| \ge 4$ **is** embedded local monomialization (up to squares / $\operatorname{ord} \le 1$) of a general 3-fold $\{H = 0\} \subset \mathbb{A}^4$ along a rank-1 valuation $w$ in char $p > 0$ — matching 1-to-1 with `#151` and `#146 Theorem KDE-1` (2-generator ideal principalization $(P_*, Q_*)$ on smooth $\mathbb{A}^4$!).

### 9.2 Master Claim & Verification Ledger (`notes/verify_p2_hcj_sz4.py` — `117` Exact Checks, `STRICT_AST8 = 0/0/0/0/0/0/0/0`)

| Formal Result | Section | `CF_SPINE` Label | Uniformity Tag | Verifier Suite (`Checks`) |
| :--- | :---: | :---: | :---: | :---: |
| **`Theorem HC-J` & `HC-J-GEN`** (+ Kangaroo immunity, curved centers, Rank-3, $K_{\mathrm{tw},p}$) | §2 | `[Proved here]` | `(U-large)` | `Suite 1` (`23`) |
| **`Prop. HC-J-SHARP`** ($m = 1 < 2$ $\operatorname{ord}_0$-bump & $m = 0$ $w_{\min J}$-bump) | §2 | `[Proved here]` / `[False]` | `(U-large)` | `Suite 1C` |
| **`Theorem VP-FIN` & `VP-CAP`** (+ Rank-2 $\mathbb{Q}^2_{\mathrm{lex}}$ falsifier) | §3 | `[Proved here]` / `[False]` | `(U-large)` | `Suite 2` (`9`) |
| **`Theorem AFR-1` (a)–(c)** (Mac Lane + Finite-Subfield Hensel Section + Rank Induction) | §4 | `[Proved here]` | `(U-large)` | `Suite 3` (`19`) |
| **`Prop. AFR1-NO-GLOBAL-SECTION`** (All-prime $p \ge 2$ + `NON-SECTION-EXCEPTIONAL-TRAP`) | §4 | `[Proved here]` / `[False]` | `(U-large)` | `Suite 3A, 3C` |
| **`Lemma S0-LOCK`, `Lemma RNV`, & `Theorem SZ4-TAME`** (+ `#159` $\beta \neq 0$) | §5 | `[Proved here]` | `(U-large)` | `Suite 4` (`18`) |
| **`Lemma PSI-2D` & `Theorem SZ4-LEQ2` (1)–(3) & `Prop. SZ4-LEQ2-BLIND`** (Universal for $\|S_0^{\mathrm{base}}\|\le 1$, Existential Escape for $\|S_0^{\mathrm{total}}\|=2$, `#166` T1-1/T1-2 sealed!) | §6 | `[Proved here]` / `[False]` (blind) | `(U-large)` | `Suite 5A–5C, 5E` (`13`) |
| **`Theorem SZ4-CASE3`** (`#151`-legal Existential Escape 3a `Case 1`, exact `Case 2` & `#159` 3b caveats) | §7 | `[Proved here]` / `[Gap]` | `(U-large)` | `Suite 5D` (`9`) |
| **`Theorem SZ4-MON`** (Existential Escape) + `#148 CUBIC-LOCK-4D` & `SCALE-SKEW-STRIPPING` | §8 | `[Proved here]` / `[Verified on examples]` | `(U-large)` | `Suite 6` (`14`) |
| **$\|S_0^{\mathrm{total}}\| \ge 4$ Embedded-3-Fold-in-$\mathbb{A}^4$ Bedrock** ($H_{\mathrm{sing}}$, tame $p=3,5$) | §9 | `[Open]` / `[Verified on examples]` | `(U-large)` | `Suite 7` (`12`) |
