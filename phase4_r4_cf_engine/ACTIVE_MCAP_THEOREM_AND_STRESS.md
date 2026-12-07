# Active-Cone $m_{\mathbf{w}}$-Capped Blowup Laws, Birational Floor-Breaking, and Adversarial Depth-4 / Multi-Twin Stress Analysis

**Author:** `p2-wild-explorer` (Pillar 2 · Hybrid Round 3)
**Verification scripts:**
- Standalone zero-import gate: [verify_p2_active_mcap.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_active_mcap.py) (`PASS L1=121 L2=42 L3=661 TOTAL=824`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT=0`)
- Companion Round-2 exact simulator: [lab_r2_p2_wild.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r2_p2_wild.py) (`EXIT=0`, 14 wild witnesses) and [LAB_R2_P2_WILD.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R2_P2_WILD.md)

**Epistemic hygiene:** Every claim carries exactly one label (`[Proved here]`, `[Verified on examples]`, `[Cited]`, `[Gap]`, `[False]`, `[Overclaim]`, or `[Open]`) plus uniformity tag `(U-large)` / `(U-pbasis)` / `(C-complete)`. Zero division by $p$; all derivatives are formal polynomial / Hasse–Schmidt derivatives; arbitrary characteristic $p \ge 2$ and arbitrary non-divisible value-group rank $\ge 1$ are treated explicitly.

---

## Executive Summary

| Result | Label | Uniformity | Scope |
|---|---|---|---|
| **Theorem AM-1** (`active_mcap` Jacobian Law, $k = 1$ & $k \ge 2$) | `[Proved here]` | `(U-large)` | All $p \ge 2$, arbitrary rank & non-divisible $\Gamma_w$; exact boundaries $m_{\mathbf{w}} \in \{0, 1\}$ and $k \ge 2$ trap proved |
| **Theorem AM-2(a)** (Mod-$p$ $y_5$-Exceptional-Divisor Floor-Breaking) | `[Proved here]` | `(U-large)` | All $p \ge 2$, arbitrary rank $\Gamma_w$; shatters `Theorem 3.2`'s $(p-1)|\delta|$ floor independent of $w(u)$ |
| **Theorem AM-2(b)** (Symbolic 5-Step `SMOOTH@5` on Parametric Family $F_{r,s,N}$) | `[Proved here]` | `(U-large)` | $p = 2$, ALL odd $r \ge 1$, ALL $s \ge 0$, ALL $N \ge \frac{s+r+10}{2}$, non-cylindrical, arbitrary rank $\Gamma_w$ |
| **Proposition AM-3** (Pure-$p$-Power Parity Obstruction & `(5'')` Complementarity) | `[Proved here]` | `(U-pbasis)` | All $p \ge 2$; sharp counterexample (`M4a`/`M4b`) to `(5*)+active_mcap` & exact `(5'')` resolution to `SMOOTH@1` |
| **Adversarial Stress Suite (`M1`–`M4`, `W1`–`W13`)** | `[Verified on examples]` | `(U-pbasis)` | `M2` triple-twin broken at Step 2–3; `M1` depth-4 broken by `S5b`; `M3` depth-3 twin breaks single `S5b`, broken by double `S5b-2` |
| **Unbounded Depth-$D$ / Multi-Twin Uniform Closure & `MJ-1` Interface** | `[Open]` | `(U-large)` | Open scaling wall: codimension grows as $+O(T)$ for $T$ coprime depth-$\ge 3$ twins; joint question for `@moonshot-bee` |

---

## Part I. Formal Theorems

### §1. Arbitrary-Rank Weighted Monoidal Setup

Let $(K_2, w)$ be **any** valued field of characteristic $p \ge 2$ with arbitrary ordered abelian value group $\Gamma_w$ (rank $\ge 1$, **not** assumed Archimedean or divisible) and valuation ring $\mathcal{O}_w$ with maximal ideal $\mathfrak{m}_w$ and residue field $k_w = \mathcal{O}_w / \mathfrak{m}_w$.

Let $\mathbf{E} = (E_0, \dots, E_{k-1}) \subset \mathcal{O}_w[y_1, \dots, y_N]$ ($1 \le k \le N$) be a system of polynomials vanishing at $P = (P_1, \dots, P_N) \in \mathfrak{m}_w^N$ with $v_i := w(P_i) \in \Gamma_{w, > 0} \cup \{\infty\}$ (requiring $v_c \in \Gamma_{w, > 0}$ for the chosen center $c$, while permitting $P_j = 0$, i.e. $v_j = \infty$, for $j \neq c$ so Theorem AM-1 composes seamlessly when a post-shift coordinate lands on $0$). Write $J_I(\mathbf{y}) := \det\bigl(\partial_{y_j} E_r(\mathbf{y})\bigr)_{0 \le r \le k-1,\, j \in I}$ for each $k$-subset $I \subseteq \{1, \dots, N\}$, and define the minimal Jacobian valuation
$$w_{\min J}(\mathbf{E}, P) := \min_{|I| = k} w\bigl(J_I(P)\bigr) \in \Gamma_{w, \ge 0} \cup \{\infty\}.$$

**Definition 1.1 (Rank-Free Admissible Weighted Blowup).** Fix a center index $c \in \{1, \dots, N\}$ with $v_c := w(P_c) > 0$. An integer weight vector $\mathbf{w} = (w_1, \dots, w_N) \in \mathbb{Z}_{\ge 0}^N$ is **$P$-admissible at $c$** if:
1. $w_c = 1$;
2. $w_j v_c \le v_j$ for every $j \in \{1, \dots, N\}$ (in particular, $w_j = 0$ whenever $v_j < v_c$).

> *Remark (Why no floor function appears).* In a non-Archimedean value group $\Gamma_w$ of rank $\ge 2$, when $v_j \gg v_c$ lies in a strictly coarser Archimedean class than $v_c$, the integer floor $\lfloor v_j / v_c \rfloor$ does not exist; any integer $w_j \ge 0$ satisfies $w_j v_c \le v_j$. Condition (2) is strictly rank-free and requires zero divisibility of $\Gamma_w$.

For each $j \neq c$, $w(P_j / P_c^{w_j}) = v_j - w_j v_c \ge 0$, so $P_j / P_c^{w_j} \in \mathcal{O}_w$. Choose a residue lift $\tilde{a}_j \in \mathcal{O}_w^\times$ if $v_j = w_j v_c$ (so $w(P_j / P_c^{w_j} - \tilde{a}_j) > 0$) and set $\tilde{a}_j := 0$ if $v_j > w_j v_c$. The **strict transform** chart is
$$y_c = \tilde{y}_c, \qquad y_j = \tilde{y}_c^{w_j} (\tilde{a}_j + \tilde{y}_j) \quad (j \neq c),$$
carrying $P$ to $\tilde{P} \in \mathfrak{m}_w^N$ with $\tilde{P}_c = P_c$ and $\tilde{P}_j = P_j / P_c^{w_j} - \tilde{a}_j \in \mathfrak{m}_w$ ($j \neq c$). For each $r \in \{0, \dots, k-1\}$, let
$$m_r := m_{\mathbf{w}}(E_r) := \min_{\alpha \in \mathrm{supp}(E_r)} (\alpha \cdot \mathbf{w}) \in \mathbb{Z}_{\ge 0}, \qquad E_r'(\tilde{\mathbf{y}}) := \tilde{y}_c^{-m_r} E_r\bigl(\mathbf{y}(\tilde{\mathbf{y}})\bigr) \in \mathcal{O}_w[\tilde{\mathbf{y}}].$$

---

### §2. Theorem AM-1: Active-Cone $m_{\mathbf{w}}$-Capped Blowup Jacobian Law `[Proved here]` `(U-large)`

**Theorem AM-1 (`[Proved here]`, `(U-large)`).** *In the setup of Definition 1.1, suppose $w_{\min J}(\mathbf{E}, P) < \infty$ and $E_r(P) = 0$ for all $0 \le r \le k-1$.*

**(a) Exact Hypersurface Partial Laws ($k = 1$, $F := E_0$, $m_{\mathbf{w}} := m_0$).**
1. *Non-center exact identity:* For every $k \neq c$,
   $$\frac{\partial F'}{\partial \tilde{y}_k}(\tilde{\mathbf{y}}) = \tilde{y}_c^{w_k - m_{\mathbf{w}}} \frac{\partial F}{\partial y_k}\bigl(\mathbf{y}(\tilde{\mathbf{y}})\bigr), \qquad\text{hence}\qquad w\Bigl(\frac{\partial F'}{\partial \tilde{y}_k}(\tilde{P})\Bigr) = w\Bigl(\frac{\partial F}{\partial y_k}(P)\Bigr) + (w_k - m_{\mathbf{w}}) v_c.$$
2. *Weighted Euler identity at $F(P) = 0$:* At $\tilde{P}$ (where $F'(\tilde{P}) = 0$),
   $$P_c^{m_{\mathbf{w}} + 1} \frac{\partial F'}{\partial \tilde{y}_c}(\tilde{P}) = P_c \frac{\partial F}{\partial y_c}(P) + \sum_{j \neq c} w_j P_j \frac{\partial F}{\partial y_j}(P).$$
   In particular, **whenever $c$ is the unique minimizer** of $w_{\min J}(F, P)$ (i.e., $w(\partial_{y_c} F(P)) < w(\partial_{y_j} F(P))$ for all $j \neq c$), no cancellation can occur on the right-hand side, and
   $$w\Bigl(\frac{\partial F'}{\partial \tilde{y}_c}(\tilde{P})\Bigr) = w\Bigl(\frac{\partial F}{\partial y_c}(P)\Bigr) - m_{\mathbf{w}} v_c = w_{\min J}(F, P) - m_{\mathbf{w}} v_c.$$

**(b) Strict Monotonicity, Sharpness, and Exact $m_{\mathbf{w}} \in \{0, 1\}$ Boundaries ($k = 1$).**
1. *Zero overshoot:* If $w_j \le m_{\mathbf{w}}$ for all $j \neq c$, then $w_{\min J}(F', \tilde{P}) \le w_{\min J}(F, P)$.
2. *Strict drop ($m_{\mathbf{w}} \ge 2$):* If $m_{\mathbf{w}} \ge 2$ and $w_j \le m_{\mathbf{w}} - 1$ for all $j \neq c$ (automatically $w_j = 0$ whenever $v_j < v_c$), then
   $$w_{\min J}(F', \tilde{P}) \le w_{\min J}(F, P) - v_c.$$
   Moreover, if every non-center minimizer $k_* \neq c$ of $w_{\min J}(F, P)$ satisfies $w_{k_*} = 0$ (overflow-drop rule), then the drop is the full $-m_{\mathbf{w}} v_c$:
   $$w_{\min J}(F', \tilde{P}) \le w_{\min J}(F, P) - m_{\mathbf{w}} v_c.$$
3. *Explicit $m_{\mathbf{w}} \in \{0, 1\}$ boundaries:*
   - If $m_{\mathbf{w}} = 0$ (which occurs whenever $F$ contains a monomial supported strictly on variables with $w_j = 0$, e.g. a variable with $v_j < v_c$), no positive weight satisfies $w_j \le m_{\mathbf{w}} - 1$; every $k \neq c$ with $w_k \ge 1$ suffers a **strict upward jump** $w(\partial_{\tilde{y}_k} F'(\tilde{P})) = w(\partial_{y_k} F(P)) + w_k v_c$.
   - If $m_{\mathbf{w}} = 1$, no nontrivial weight satisfies $1 \le w_j \le m_{\mathbf{w}} - 1$; setting $w_j \le 1$ preserves non-increasing $w_{\min J}(F', \tilde{P}) \le w_{\min J}(F, P)$, with strict drop $-v_c$ if $c$ is the unique minimizer or if some non-center minimizer has $w_{k_*} = 0$.
4. *Overshoot sharpness:* If $k_* \neq c$ is the unique minimizer of $w_{\min J}(F, P)$ and $w_{k_*} > m_{\mathbf{w}}$, then $w(\partial_{\tilde{y}_{k_*}} F'(\tilde{P})) = w_{\min J}(F, P) + (w_{k_*} - m_{\mathbf{w}}) v_c > w_{\min J}(F, P)$ strictly increases.

**(c) Exact Complete-Intersection Minor Law ($k \ge 2$) & Multi-Equation Trap.**
Let $M := \sum_{r=0}^{k-1} m_r$. For every $k$-subset $I \subseteq \{1, \dots, N\}$ (ordered increasingly):
1. *If $c \notin I$:*
   $$J'_I(\tilde{\mathbf{y}}) = \tilde{y}_c^{\sum_{j \in I} w_j - M} J_I\bigl(\mathbf{y}(\tilde{\mathbf{y}})\bigr), \qquad w\bigl(J'_I(\tilde{P})\bigr) = w\bigl(J_I(P)\bigr) + \Bigl(\sum_{j \in I} w_j - M\Bigr) v_c.$$
2. *If $c \in I$:* At $\tilde{P}$ (where $E'_r(\tilde{P}) = 0$ for all $r$), writing $I_c := I \setminus \{c\}$ and $\sigma(I, j) \in \{\pm 1\}$ for the column-swap sign replacing $c$ by $j$:
   $$P_c^{M + 1 - \sum_{j \in I_c} w_j} J'_I(\tilde{P}) = P_c J_I(P) + \sum_{j \notin I} \sigma(I, j)\, w_j P_j J_{I_c \cup \{j\}}(P).$$
   In particular, **whenever $I_* \ni c$ minimizes $w_{\min J}(\mathbf{E}, P)$ and no $k$-tuple avoiding $c$ achieves $w_{\min J}(\mathbf{E}, P)$** (note that every surviving index $j \notin I_*$ produces a $k$-tuple $I_{*, c} \cup \{j\}$ avoiding $c$, so even if multiple $k$-tuples containing $c$ tie for $w_{\min J}(\mathbf{E}, P)$, every $j \notin I_*$ has strictly larger minor valuation!), no cancellation occurs on the right-hand side, and
   $$w\bigl(J'_{I_*}(\tilde{P})\bigr) = w\bigl(J_{I_*}(P)\bigr) + \Bigl(\sum_{j \in I_* \setminus \{c\}} w_j - M\Bigr) v_c.$$
3. *Sufficient $k \ge 2$ strict-drop condition & multi-equation trap:* Strict monotonicity $w_{\min J}(\mathbf{E}', \tilde{P}) \le w_{\min J}(\mathbf{E}, P) - v_c$ is guaranteed whenever:
   - if some minimizing $k$-tuple $I_*$ avoids $c$, at least one such $I_* \not\ni c$ satisfies $\sum_{j \in I_*} w_j \le M - 1$; and
   - if no minimizing $k$-tuple avoids $c$, at least one minimizing $k$-tuple $I_* \ni c$ satisfies $\sum_{j \in I_* \setminus \{c\}} w_j \le M - 1$ (universally ensured if the sum of the $k$ largest non-center weights is $\le M - 1$).
   *(Necessity of dropping "unique": when two $k$-tuples $I_1, I_2 \ni c$ tie for $w_{\min J}$ with no minimizer avoiding $c$ and $\sum_{j \in I_i \setminus \{c\}} w_j > M$, e.g. $E_0 = s y_1 - y_1^2$, $E_1 = s^5 y_1 - s^4 y_1^2 + y_2 - y_3$ at $P = (s, s^4, s^4)$, $\mathbf{w} = (1, 3, 3)$, $M = 2$, $w_{\min J}$ jumps strictly upward $v_s \to 2 v_s$!)* Conversely, **capping weights solely by row $0$'s order $m_0$ fails for $k \ge 2$**: if row $r \ge 1$ has smaller order $m_r < w_j$ (e.g. a Cartier-graphing row $E_1 = z_1 - g$ with $m_1 = 1$ while $w_{z_1} > 1$), then $\sum_{j \in I} w_j - \sum_r m_r$ can become strictly positive, causing $w_{\min J}$ to jump upward (precisely the mechanism behind `W7`'s $27/4 \to 31/4$ jump in Round 2).

#### Proof of Theorem AM-1
**(a)** Write $\tilde{y}_c^{m_{\mathbf{w}}} F'(\tilde{\mathbf{y}}) = F\bigl(\mathbf{y}(\tilde{\mathbf{y}})\bigr)$. Differentiating formally with respect to $\tilde{y}_k$ ($k \neq c$) by the polynomial chain rule (which holds identically in $\mathcal{O}_w[\tilde{\mathbf{y}}]$ in every characteristic $p \ge 2$, zero division by $p$) gives $\tilde{y}_c^{m_{\mathbf{w}}} \partial_{\tilde{y}_k} F'(\tilde{\mathbf{y}}) = \tilde{y}_c^{w_k} (\partial_{y_k} F)(\mathbf{y}(\tilde{\mathbf{y}}))$, since $\partial_{\tilde{y}_k}\bigl(\tilde{y}_c^{w_j}(\tilde{a}_j + \tilde{y}_j)\bigr) = \delta_{jk} \tilde{y}_c^{w_k}$. Evaluating at $\tilde{P}$ (where $\tilde{P}_c = P_c \neq 0$) and taking $w$ yields (a.1).

Differentiating the same polynomial identity formally with respect to $\tilde{y}_c$ gives
$$m_{\mathbf{w}} \tilde{y}_c^{m_{\mathbf{w}} - 1} F'(\tilde{\mathbf{y}}) + \tilde{y}_c^{m_{\mathbf{w}}} \frac{\partial F'}{\partial \tilde{y}_c}(\tilde{\mathbf{y}}) = \frac{\partial F}{\partial y_c}(\mathbf{y}) + \sum_{j \neq c} w_j \tilde{y}_c^{w_j - 1}(\tilde{a}_j + \tilde{y}_j) \frac{\partial F}{\partial y_j}(\mathbf{y}).$$
Multiply by $\tilde{y}_c$, use $\tilde{y}_c^{w_j}(\tilde{a}_j + \tilde{y}_j) = y_j$, and evaluate at $\tilde{P}$ where $F'(\tilde{P}) = 0$: the $m_{\mathbf{w}} \tilde{y}_c^{m_{\mathbf{w}}} F'(\tilde{P})$ term vanishes identically (regardless of whether $p \mid m_{\mathbf{w}}$), proving the Weighted Euler Identity.

Now suppose $c$ is the **unique** minimizer of $w_{\min J}(F, P)$. Consider any index $j \neq c$ in the sum. If $w_j = 0$ or $p \mid w_j$, the $j$-th summand is $0$. Otherwise $w_j \ge 1$ and $p \nmid w_j$ (so $w(w_j) = 0$); by $P$-admissibility, $v_j \ge w_j v_c \ge v_c$, and by uniqueness of the minimizer, $w(\partial_{y_j} F(P)) > w(\partial_{y_c} F(P))$. Hence
$$w\Bigl(w_j P_j \frac{\partial F}{\partial y_j}(P)\Bigr) = v_j + w\Bigl(\frac{\partial F}{\partial y_j}(P)\Bigr) > v_c + w\Bigl(\frac{\partial F}{\partial y_c}(P)\Bigr) = w\Bigl(P_c \frac{\partial F}{\partial y_c}(P)\Bigr).$$
By the strict ultrametric triangle inequality, the $P_c \partial_{y_c} F(P)$ term is the unique minimum-valuation summand, so $(m_{\mathbf{w}} + 1) v_c + w(\partial_{\tilde{y}_c} F'(\tilde{P})) = v_c + w(\partial_{y_c} F(P))$, yielding $w(\partial_{\tilde{y}_c} F'(\tilde{P})) = w(\partial_{y_c} F(P)) - m_{\mathbf{w}} v_c$.

**(b)** Split into two exhaustive cases:
- *Case 1:* Some non-center $k_* \neq c$ minimizes $w_{\min J}(F, P)$. By (a.1), $w_{\min J}(F', \tilde{P}) \le w(\partial_{\tilde{y}_{k_*}} F'(\tilde{P})) = w_{\min J}(F, P) + (w_{k_*} - m_{\mathbf{w}}) v_c$, which gives $\le w_{\min J}(F, P)$ if $w_{k_*} \le m_{\mathbf{w}}$, $\le w_{\min J}(F, P) - v_c$ if $w_{k_*} \le m_{\mathbf{w}} - 1$, and $\le w_{\min J}(F, P) - m_{\mathbf{w}} v_c$ if $w_{k_*} = 0$.
- *Case 2:* $c$ is the unique minimizer of $w_{\min J}(F, P)$. By (a.2), $w_{\min J}(F', \tilde{P}) \le w(\partial_{\tilde{y}_c} F'(\tilde{P})) = w_{\min J}(F, P) - m_{\mathbf{w}} v_c \le w_{\min J}(F, P) - v_c$ (whenever $m_{\mathbf{w}} \ge 1$).

Statements (b.3) and (b.4) follow immediately from (a.1).

**(c)** For $c \notin I$, (a.1) scales row $r$ of the $k \times k$ submatrix by $\tilde{y}_c^{-m_r}$ and column $j \in I$ by $\tilde{y}_c^{w_j}$, so multilinearity of $\det$ gives $J'_I(\tilde{\mathbf{y}}) = \tilde{y}_c^{\sum_{j \in I} w_j - M} J_I(\mathbf{y})$.

For $c \in I$, apply (a.1) to every column $j \in I_c$ and the Weighted Euler Identity (a.2) (at $E'_r(\tilde{P}) = 0$) to column $c$:
$$P_c^{M + 1 - \sum_{j \in I_c} w_j} J'_I(\tilde{P}) = \det\Bigl(P_c \partial_{y_c} \mathbf{E}(P) + \sum_{j \neq c} w_j P_j \partial_{y_j} \mathbf{E}(P),\; \bigl(\partial_{y_i} \mathbf{E}(P)\bigr)_{i \in I_c}\Bigr).$$
By alternating multilinearity of $\det$, every summand with $j \in I_c$ is proportional to an existing column $\partial_{y_j} \mathbf{E}(P)$ and **vanishes identically**. Only $j \notin I$ survive, yielding the stated exact identity. When $I_* \ni c$ minimizes $w_{\min J}(\mathbf{E}, P)$ and no $k$-tuple avoiding $c$ achieves $w_{\min J}(\mathbf{E}, P)$, every surviving $j \notin I_*$ produces a $k$-tuple $I_{*,c} \cup \{j\} \not\ni c$, hence satisfies $w(J_{I_{*,c} \cup \{j\}}(P)) > w(J_{I_*}(P))$; combined with $v_j \ge v_c$ whenever $w_j \ge 1$, the ultrametric strict inequality forbids cancellation and forces $w(J'_{I_*}(\tilde{P})) = w(J_{I_*}(P)) + (\sum_{j \in I_* \setminus \{c\}} w_j - M) v_c$. $\square$

*Verification:* Verified symbolically and on exact rank-2 ($\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$) points across $p \in \{2, 3, 5\}$, $k = 1$ and $k = 2$, unique-center Case B, tied-minimizer `Catch AM1-1` regression, and $k = 2$ overshoot trap in `verify_p2_active_mcap.py` `L1` (`121/121` checks).

---

### §3. Theorem AM-2: Birational $y_5$-Exceptional-Divisor Floor-Breaking & Exact 5-Step `SMOOTH@5` Closure `[Proved here]` `(U-large)`

In Round 1 (`AS_DEFECT_LATERAL_STRIKES.md` §3 / `Theorem 3.2`), we established that on a wild dependent Artin–Schreier hypersurface $F = y_5^p - u^{p-1} y_5 - H(\mathbf{b}) = 0$, the fiber partial satisfies the hard floor $w(\partial_{y_5} F(P)) = (p-1) w(u)$ as long as $y_5$ remains a fiber coordinate over $\mathbf{b}$. We now prove algebraically how blowing up **$y_5$ itself as center** shatters this floor.

**Theorem AM-2 (`[Proved here]`, `(U-large)`).**

**(a) General Mod-$p$ Floor-Breaking Mechanism (All $p \ge 2$, Arbitrary Rank $\Gamma_w$).**
Suppose at a blown-up hypersurface $F_s(\mathbf{y}) = 0$ at $P \in \mathfrak{m}_w^N$ ($v_5 := w(P_5) > 0$), we decompose
$$F_s(\mathbf{y}) = A(\mathbf{y}_{\neq 5}) y_5^p + B(\mathbf{y}) y_5 + C(\mathbf{y}_{\neq 5}) + R(\mathbf{y}),$$
where $w(B(P)) \gg v_5$ (remnant of the AS linear term $-u^{p-1} y_5$). Perform a $P$-admissible weighted blowup centered at **$c = 5$** ($y_5 = \tilde{y}_5$, $y_j = \tilde{y}_5^{w_j}(\tilde{a}_j + \tilde{y}_j)$ for $j \neq 5$) with weighted order $m_{\mathbf{w}} := m_{\mathbf{w}}(F_s)$. Then every monomial $c_\alpha \mathbf{y}_{\neq 5}^\alpha$ in $C(\mathbf{y}_{\neq 5})$ pulls back to
$$c_\alpha\, \tilde{y}_5^{e_5(\alpha)} \prod_{j \neq 5} (\tilde{a}_j + \tilde{y}_j)^{\alpha_j}, \qquad e_5(\alpha) := \alpha \cdot \mathbf{w} - m_{\mathbf{w}} \in \mathbb{Z}_{\ge 0}.$$
Whenever $C$ contains a monomial $\alpha$ with **$e_5(\alpha) \not\equiv 0 \pmod{p}$**, its $\partial_{\tilde{y}_5}$-derivative in $F_s'$ is nonzero with valuation
$$w\Bigl(e_5(\alpha) c_\alpha \tilde{y}_5^{e_5(\alpha) - 1} \prod_{j \neq 5} (\tilde{a}_j + \tilde{y}_j)^{\alpha_j}\Bigr)\Big|_{\tilde{P}} = w\bigl(c_\alpha P_{\neq 5}^\alpha\bigr) - (m_{\mathbf{w}} + 1) v_5,$$
**strictly independent of $w(B(P))$ (and hence independent of $w(u)$ as $w(u) \to \infty$)!** In particular, whenever $e_5(\alpha) = 1$ is the unique leading $\partial_{\tilde{y}_5}$-term, $\partial_{\tilde{y}_5} F_s'$ drops to $w(c_\alpha P_{\neq 5}^\alpha) - (m_{\mathbf{w}} + 1) v_5$, and subsequent active-cone blowups at $\tilde{y}_j$ ($j \neq 5$) with overflow-drop $w_5 = 0$ reduce $w(\partial_{\tilde{y}_5} F_s')$ by $-m_{\mathbf{w}} v_j$ per step (by Theorem AM-1(a.1)).

**(b) Exact Symbolic 5-Step `SMOOTH@5` Closure of the Non-Cylindrical Parametric Family $F_{r, s, N}$ ($p = 2$, All Odd $r \ge 1$, All $s \ge 0$, Arbitrary Rank $\Gamma_w$).**
Let $(K_2, w)$ be **any** valued field of characteristic $p = 2$ with arbitrary value group $\Gamma_w$, and let $\delta \in \Gamma_{w, > 0}$. Consider the non-cylindrical 4-fold family
$$F_{r, s, N}(y_1, y_2, y_3, y_4, y_5) := y_5^2 + y_1^N y_5 + y_1^s y_2^r \bigl(y_2^2 + y_1^2 + y_1^3 + y_3^2 y_2^2 + y_4^2 y_2^4\bigr)^2 = 0$$
for **any odd integer $r \ge 1$**, **any integer $s \ge 0$**, and **any integer $N$** satisfying
$$N \ge \begin{cases} k_0 + 1 = \frac{s + r + 9}{2} & \text{if } s + r \text{ is odd } (k_0 := \frac{s+r+7}{2}), \\ k_0 + 2 = \frac{s + r + 10}{2} & \text{if } s + r \text{ is even } (k_0 := \frac{s+r+6}{2}). \end{cases}$$
Let $P = (P_1, P_2, P_3, P_4, P_5) \in \mathfrak{m}_w^5$ be **any** exact zero of $F_{r,s,N}$ satisfying:
- $w(P_1) = 16\delta$;
- $P_2 = P_1(1 + u_2)$ with $w(u_2) = 8\delta$ and $w(u_2^2 + P_1) = 31\delta$ (as attained by Kaplansky $P_2 = y_{\mathrm{kap}}^2 = s + s^{3/2} + s^{63/32} + \dots$ at $\delta = \frac{1}{16}$);
- $w(P_3) > 18\delta$ and $w(P_4) \ge 24\delta$.

*(Note that this family simultaneously contains `W1`, `W2a` $(r=1,s=0,N=6)$, `W2b` $(r=1,s=0,N=24)$, adversarial no-exponent-1 `W9` $(r=3,s=0,N=10)$, and even-total-degree + no-exponent-1 `W10` $(r=3,s=3,N=12)$!)*

Then the explicit 5-step sequence of $P$-admissible `active_mcap` blowups carries $(F_{r,s,N}, P)$ to a strict transform $(F_5, \dot{P})$ with **exact unit derivative**:
$$\frac{\partial F_5}{\partial \dot{y}_5}(\dot{P}) \in 1 + \mathfrak{m}_w \subset \mathcal{O}_w^\times \qquad \bigl(w_{\min J}(F_5, \dot{P}) = 0,\; m_0(F_5) = 1,\; \text{Exit 1: SMOOTH}\bigr).$$

#### Proof of Theorem AM-2
**(a)** Immediate from expanding $F_s'(\tilde{\mathbf{y}}) = \tilde{y}_5^{-m_{\mathbf{w}}} F_s(\mathbf{y}(\tilde{\mathbf{y}}))$ and differentiating formally with respect to $\tilde{y}_5$: the term $c_\alpha \tilde{y}_5^{e_5(\alpha)} \prod_{j \neq 5} (\tilde{a}_j + \tilde{y}_j)^{\alpha_j}$ differentiates to $e_5(\alpha) c_\alpha \tilde{y}_5^{e_5(\alpha) - 1} \prod_{j \neq 5}(\tilde{a}_j + \tilde{y}_j)^{\alpha_j}$, which is nonzero iff $e_5(\alpha) \not\equiv 0 \pmod{p}$, and has valuation $w(c_\alpha) + \sum_{j \neq 5} \alpha_j (v_j - w_j v_5) + (\alpha \cdot \mathbf{w} - m_{\mathbf{w}} - 1) v_5 = w(c_\alpha P_{\neq 5}^\alpha) - (m_{\mathbf{w}} + 1) v_5$.

**(b)** Set $Q := y_2^2 + y_1^2 + y_1^3 + y_3^2 y_2^2 + y_4^2 y_2^4$. Substituting $P_2 = P_1(1 + u_2)$ gives $Q(P) = P_1^2\bigl((u_2^2 + P_1) + P_3^2(1+u_2)^2 + P_4^2 P_1^2(1+u_2)^4\bigr)$. Since $w(u_2^2 + P_1) = 31\delta$, $w(P_3^2) > 36\delta$, and $w(P_4^2 P_1^2) \ge 80\delta$, we have $w(Q(P)) = 63\delta$, hence $w(P_1^s P_2^r Q(P)^2) = (16(s+r) + 126)\delta$. Since $N \ge k_0 + 1$ implies $w(P_1^N P_5) > w(P_5^2)$, balancing $P_5^2$ against $P_1^s P_2^r Q(P)^2$ forces $w(P_5) = (8(s+r) + 63)\delta = 16 k_0 \delta + \varepsilon$, where $\varepsilon = 7\delta$ if $s+r$ is odd and $\varepsilon = 15\delta$ if $s+r$ is even.

We track every term through the 5 blowups explicitly (in char $2$, so $(A+B)^2 = A^2 + B^2$):

- **Step 0 $\to$ 1:** Center $c = y_1$ ($v = 16\delta$), weights $\mathbf{w} = (1, 1, 1, 1, k_0)$, shift $y_2 = y_1(1 + \tilde{y}_2)$, $y_3 = y_1 \tilde{y}_3$, $y_4 = y_1 \tilde{y}_4$, $y_5 = y_1^{k_0} \tilde{y}_5$. Admissible since $w(P_2) = 16\delta$, $w(P_3) > 18\delta$, $w(P_4) \ge 24\delta$, $w(P_5) = 16 k_0 \delta + \varepsilon > 16 k_0 \delta$. Transformed valuations: $w(y_1) = 16\delta$, $w(\tilde{y}_2) = 8\delta$, $w(\tilde{y}_3) > 2\delta$, $w(\tilde{y}_4) \ge 8\delta$, $w(\tilde{y}_5) = \varepsilon \in \{7\delta, 15\delta\}$.
  Since $2 k_0 = s + r + 7$ (odd) or $s + r + 6$ (even), both strictly exceed $s + r + 4$, while $y_1^s y_2^r (y_2^2 + y_1^2)^2 = y_1^{s+r+4}(1 + \tilde{y}_2)^r \tilde{y}_2^4$, and the $y_1^N y_5$-term has weight $N + k_0 \ge s + r + 8 > s + r + 4$. Thus $m_{\mathbf{w}} = s + r + 4$, and dividing by $y_1^{s+r+4}$ yields
  $$F_1 = y_1^{e_0} \tilde{y}_5^2 + y_1^{M_0} \tilde{y}_5 + (1 + \tilde{y}_2)^r \bigl(\tilde{y}_2^4 + y_1^2 + y_1^4 \tilde{y}_3^4(1+\tilde{y}_2)^4 + y_1^8 \tilde{y}_4^4(1+\tilde{y}_2)^8\bigr),$$
  where $(e_0, M_0) = (3, N - k_0 + 3)$ if $s+r$ is odd (so $M_0 \ge 4$), and $(e_0, M_0) = (2, N - k_0 + 2)$ if $s+r$ is even (so $M_0 \ge 4$). Crucially, since **$r$ is odd**, $(1 + \tilde{y}_2)^r = 1 + \tilde{y}_2 + \sum_{j=2}^r \binom{r}{j} \tilde{y}_2^j$ unconditionally regenerates the exponent-1 linear $\tilde{y}_2$-multiplier!

- **Step 1 $\to$ 2:** Center $c = \tilde{y}_2$ ($v = 8\delta$), weights $\mathbf{w} = (2, 1, 0, 0, w_{5,1})$ with $w_{5,1} = 0$ if $s+r$ is odd and $w_{5,1} = 1$ if $s+r$ is even (keeping $w_4 = 0$ leaves $\tilde{y}_4$ untouched in $\mathfrak{m}_w$ with $w(\tilde{y}_4) \ge 8\delta > 0$, even at the sharp boundary $w(P_4) = 24\delta$!); shift $y_1 = \tilde{y}_2^2(1 + \hat{y}_1)$, $\tilde{y}_5 = \tilde{y}_2^{w_{5,1}} \hat{y}_5$. Admissible since $w(y_1) = 16\delta = 2\cdot 8\delta$, and $w(\tilde{y}_5) = 15\delta > 8\delta$ when $w_{5,1} = 1$. Transformed valuations: $w(\hat{y}_1) = w(u_2^2 + P_1) - 16\delta = 15\delta$, $w(\tilde{y}_2) = 8\delta$, $w(\tilde{y}_3) > 2\delta$, $w(\tilde{y}_4) \ge 8\delta$, and **$w(\hat{y}_5) = 7\delta$ in BOTH parities** (since $15\delta - 8\delta = 7\delta$)!
  The weighted order is $m_{\mathbf{w}} = 4$ (from $\tilde{y}_2^4 + y_1^2 = \tilde{y}_2^4 \hat{y}_1^2$), while $y_1^{e_0} \tilde{y}_5^2$ has weight $2 e_0 + 2 w_{5,1} = 6$ in BOTH parities! Dividing by $\tilde{y}_2^4$ yields
  $$F_2 = \tilde{y}_2^2 (1 + \hat{y}_1)^{e_0} \hat{y}_5^2 + \tilde{y}_2^{2 M_0 + w_{5,1} - 4} (1+\hat{y}_1)^{M_0} \hat{y}_5 + \Bigl(1 + \tilde{y}_2 + \sum_{j=2}^r \binom{r}{j} \tilde{y}_2^j\Bigr)\Bigl(\hat{y}_1^2 + \tilde{y}_2^4(1+\hat{y}_1)^4 \tilde{y}_3^4(1+\tilde{y}_2)^4 + \tilde{y}_2^{12}(1+\hat{y}_1)^8 \tilde{y}_4^4(1+\tilde{y}_2)^8\Bigr).$$
  The active leading cone is $\hat{y}_1^2 + \tilde{y}_2^2 \hat{y}_5^2$ at valuation $30\delta$, and $\hat{y}_5$ is now the unique minimum-valuation variable in the active cone ($7\delta < 8\delta < 15\delta$).

- **Step 2 $\to$ 3 (Birational Projection Switch):** Center $c = \hat{y}_5$ ($v = 7\delta$), weights $\mathbf{w} = (2, 1, 0, 0, 1)$, zero shifts: $\hat{y}_1 = \hat{y}_5^2 \check{y}_1$ ($w(\check{y}_1) = \delta$), $\tilde{y}_2 = \hat{y}_5 \check{y}_2$ ($w(\check{y}_2) = \delta$). The weighted order is $m_{\mathbf{w}} = 4$ (from $\hat{y}_1^2 + \tilde{y}_2^2 \hat{y}_5^2 = \hat{y}_5^4(\check{y}_1^2 + \check{y}_2^2)$). Dividing by $\hat{y}_5^4$ yields:
  $$F_3 = \underbrace{\check{y}_1^2 + \check{y}_2^2}_{\text{val } 2\delta} + \underbrace{\hat{y}_5 \check{y}_1^2 \check{y}_2}_{\text{val } 10\delta,\, e_5 = 1!} + \sum_{j=2}^r \binom{r}{j} \hat{y}_5^j \check{y}_2^j \check{y}_1^2 + \check{y}_2^2 \bigl((1 + \hat{y}_5^2 \check{y}_1)^{e_0} - 1\bigr) + \hat{y}_5^{2 M_0 + w_{5,1} - 7} \check{y}_2^{2 M_0 + w_{5,1} - 4}(1+\hat{y}_5^2\check{y}_1)^{M_0} + (1+\hat{y}_5\check{y}_2)^r \bigl(\check{y}_2^4 \tilde{y}_3^4(\dots) + \hat{y}_5^{8}\check{y}_2^{12}\tilde{y}_4^4(\dots)\bigr).$$
  Here the $\tilde{y}_2 \hat{y}_1^2$-term from $r \equiv 1 \pmod 2$ has weight $1 + 4 = 5 = m_{\mathbf{w}} + 1$, giving $e_5 = 1$ ($\hat{y}_5 \check{y}_1^2 \check{y}_2$) and shattering $w(\partial_{\hat{y}_5} F_3)$ down to $3\delta$. Balancing $\check{y}_1^2 + \check{y}_2^2$ against $\hat{y}_5 \check{y}_1^2 \check{y}_2$ (val $10\delta$, strictly smaller than $\check{y}_2^2 ((1+\hat{y}_5^2\check{y}_1)^{e_0}-1)$ at $17\delta$ for $e_0=3$ or $32\delta$ for $e_0=2$, $\check{y}_2^4 \tilde{y}_3^4$ at $> 12\delta$, $\hat{y}_5^8 \check{y}_2^{12} \tilde{y}_4^4$ at $\ge 100\delta$, and the AS linear term at $\ge 1 \cdot 7\delta + 4 \cdot \delta = 11\delta > 10\delta$ since $2 M_0 + w_{5,1} - 7 \ge 1$ and $2 M_0 + w_{5,1} - 4 \ge 4$, attained at the sharp boundaries $(1,0,5)$ and $(3,0,6)$!) forces $\check{y}_2 = \check{y}_1(1 + \bar{y}_2)$ with $w(\bar{y}_2) = \frac{1}{2}(10\delta - 2\delta) = 4\delta$.

- **Step 3 $\to$ 4 (Overflow-Drop $w_5 = 0$!):** Center $c = \check{y}_1$ ($v = \delta$), weights $\mathbf{w} = (1, 1, 0, 0, 0)$ (setting $w_5 = 0$ because $\hat{y}_5 \notin \{\check{y}_1, \check{y}_2\}$ and $7\delta \ge 2\delta$), shift $\check{y}_2 = \check{y}_1(1 + \bar{y}_2)$ ($w(\bar{y}_2) = 4\delta$). The weighted order is $m_{\mathbf{w}} = 2$ (from $\check{y}_1^2 + \check{y}_2^2 = \check{y}_1^2 \bar{y}_2^2$). Dividing by $\check{y}_1^2$ yields
  $$F_4 = \underbrace{\bar{y}_2^2 + \check{y}_1 \hat{y}_5}_{\text{val } 8\delta} + \check{y}_1 \bar{y}_2 \hat{y}_5 + \sum_{j=2}^r \binom{r}{j} \check{y}_1^j (1+\bar{y}_2)^j \hat{y}_5^j + (1+\bar{y}_2)^2\bigl((1+\hat{y}_5^2\check{y}_1)^{e_0}-1\bigr) + \check{y}_1^{2 M_0 + w_{5,1} - 6} \hat{y}_5^{2 M_0 + w_{5,1} - 7}(\dots) + \check{y}_1^2(1+\bar{y}_2)^4 \tilde{y}_3^4(\dots) + \check{y}_1^{10}\hat{y}_5^{8}\tilde{y}_4^4(\dots).$$

- **Step 4 $\to$ 5 (`SMOOTH@5`):** Center $c = \check{y}_1$ ($v = \delta$), weights $\mathbf{w} = (1, 1, 0, 0, 1)$, zero shifts: $\bar{y}_2 = \check{y}_1 \dot{y}_2$ ($w(\dot{y}_2) = 3\delta$), $\hat{y}_5 = \check{y}_1 \dot{y}_5$ ($w(\dot{y}_5) = 6\delta$). The weighted order is $m_{\mathbf{w}} = 2$ (from $\bar{y}_2^2 + \check{y}_1 \hat{y}_5 = \check{y}_1^2(\dot{y}_2^2 + \dot{y}_5)$). Dividing by $\check{y}_1^2$ yields:
  $$F_5 = \dot{y}_2^2 + \dot{y}_5 + \check{y}_1 \dot{y}_2 \dot{y}_5 + \sum_{j=2}^r \binom{r}{j} \check{y}_1^{2j - 2}(1+\check{y}_1\dot{y}_2)^j \dot{y}_5^j + \check{y}_1 (1+\check{y}_1\dot{y}_2)^2 \dot{y}_5^2(\dots) + \check{y}_1^{4 M_0 + 2 w_{5,1} - 15} \dot{y}_5^{2 M_0 + w_{5,1} - 7}(\dots) + (1+\check{y}_1\dot{y}_2)^4 \tilde{y}_3^4(\dots) + \check{y}_1^{16}\dot{y}_5^{8}\tilde{y}_4^4(\dots).$$
  Differentiating formally with respect to $\dot{y}_5$ at $\dot{P} \in \mathfrak{m}_w^5$ (noting $w(\tilde{y}_4) \ge 8\delta > 0$ keeps $\dot{P} \in \mathfrak{m}_w^5$ unconditionally):
  - $\partial_{\dot{y}_5}(\dot{y}_5) = 1$;
  - $\partial_{\dot{y}_5}(\check{y}_1 \dot{y}_2 \dot{y}_5) = \check{y}_1 \dot{y}_2 \in \mathfrak{m}_w$ ($w = 4\delta > 0$);
  - every $j \ge 2$ term has $\check{y}_1$-exponent $2j - 2 \ge 2 > 0$, so its $\dot{y}_5$-partial lies in $\check{y}_1^2 \mathcal{O}_w \subset \mathfrak{m}_w$;
  - the AS-remnant term has $\check{y}_1$-exponent $4 M_0 + 2 w_{5,1} - 15 \ge 1$ (since $M_0 \ge 4$), so its $\dot{y}_5$-partial lies in $\check{y}_1 \mathcal{O}_w \subset \mathfrak{m}_w$;
  - the $\tilde{y}_3^4$ and $\tilde{y}_4^4$ terms enter with $\dot{y}_5$-exponent $0$ or even ($8$) modulo $\check{y}_1 \mathcal{O}_w$ (and $w(\tilde{y}_3^4) > 8\delta > 6\delta = w(\dot{y}_5)$ guarantees $\dot{y}_2^2 + \dot{y}_5$ is the leading cone of $F_5$).
  Therefore $\partial_{\dot{y}_5} F_5(\dot{P}) \in 1 + \mathfrak{m}_w = \mathcal{O}_w^\times$, so $w_{\min J}(F_5, \dot{P}) = 0$ and $m_0(F_5) = 1$. $\square$

*Verification:* All 5 symbolic strict transforms and exact $\partial_{\dot{y}_5} F_5(\mathbf{0}) = 1$ verified in `verify_p2_active_mcap.py` `L2` for $(r, s, N) \in \{(1,0,5), (1,1,6), (3,0,6), (1,0,6), (1,0,24), (3,0,10), (3,3,12), (5,0,12)\}$ (including the sharp boundaries $(1,0,5), (1,1,6), (3,0,6)$!) plus $p = 3$ linear-term regeneration for $r \in \{1, 2\}$ (`42/42` checks).

---

### §4. Proposition AM-3: Pure-$p$-Power Parity Obstruction & Exact `(5*)` vs. `(5'')` Complementarity `[Proved here]` `(U-pbasis)`

Why did `Theorem AM-2(b)` require $p \nmid r$? What happens if **every** base monomial of $H(\mathbf{b})$ has all exponents divisible by $p$? We prove that this creates an **exact parity obstruction** to `(5*) + active_mcap`, AND that full-coset Cartier graphing `(5'')` resolves it completely over any valued field with 1-element $p$-basis $\{t\}$.

**Proposition AM-3 (`[Proved here]`, `(U-pbasis)`).** *Let $(K_2, w)$ be a valued field of characteristic $p \ge 2$ with arbitrary rank $\Gamma_w$ and residue field $k_w$ having $p$-basis $\{\bar{t}\}$ lifted by $t \in \mathcal{O}_w^\times$. Consider an Artin–Schreier hypersurface*
$$F(\mathbf{y}) = y_5^p - u(\mathbf{b})^{p-1} y_5 - H(\mathbf{b}) = 0, \qquad H(\mathbf{b}) \in \mathcal{O}_w[b_1^p, \dots, b_{N-1}^p]$$
*(so every monomial of $H$ has ALL base exponents divisible by $p$, and $\partial_{y_j} F \equiv 0$ for all $j \neq 5$).*

1. **(Sharp Parity Obstruction for `(5*) + active_mcap`):** Before any Cartier variable shift on $y_5$, for **every** integer weight vector $\mathbf{w} = (w_1, \dots, w_{N-1}, 1) \in \mathbb{Z}_{\ge 0}^N$ centered at $y_5$, every monomial $\alpha \in \{p \mathbf{e}_5\} \cup \mathrm{supp}(H)$ satisfies $\alpha \cdot \mathbf{w} \equiv 0 \pmod{p}$. Consequently, whenever the polynomial-weight condition
   $$m_{\mathbf{w}}\bigl(u(\mathbf{b})^{p-1} y_5\bigr) \ge \min\bigl(p w_5,\; m_{\mathbf{w}}(H)\bigr)$$
   holds (and inductively at every step of a sequence of toric blowups without Cartier shifting $y_5$, noting base shifts $(\tilde{a}_j + \tilde{b}_j)^p = \tilde{a}_j^p + \tilde{b}_j^p$ preserve $H_s \in \mathcal{O}_w[\mathbf{b}^p]$), we have $m_{\mathbf{w}}(F) \equiv 0 \pmod{p}$ and every strict-transform $y_5$-exponent from $H$ satisfies $e_5(\alpha) = \alpha \cdot \mathbf{w} - m_{\mathbf{w}}(F) \equiv 0 \pmod{p}$. Thus `Theorem AM-2(a)` **cannot fire** from $H$. *(Necessity of the polynomial-weight hypothesis over mere valuation dominance $w(u^{p-1} y_5) > w(y_5^p)$: on $F = y_5^2 + y_1^3 y_5 + y_2^2$ at $P = (s^5, s^{10}, s^{10} + s^{25/2} + \dots)$, $w(u P_5) = 25 > 20 = w(P_5^2)$, yet $\mathbf{w} = (0, 1, 1)$ gives $m_{\mathbf{w}}(y_1^3 y_5) = 1 < 2$, so $m_{\mathbf{w}}(F) = 1$ and $e_5(y_2^2) = 1$, shattering $w(\partial_{\tilde{y}_5} F')$ from $15 \to 5$!)*
2. **(Exact `(5'')` Complementarity Resolution):** Assume additionally that $\mathcal{O}_w = \mathcal{O}_w^p[t]$ (equivalently, $[K_2 : K_2^p] = p$ with $p$-basis $\{t\} \subset \mathcal{O}_w^\times$ and $p$-divisible $\Gamma_w$ — which holds for Pillar 2's coarse valuation $w$ on any $K_2 \equiv \mathbb{F}_p((t))$ since $\Gamma_w = \Gamma_{v_2}/\mathbb{Z}$ is $p$-divisible! — or more generally assume $H(\mathbf{b}) \in \mathcal{O}_w^p[t][b_1^p, \dots, b_{N-1}^p]$, which holds automatically whenever $H \in K_1[\mathbf{b}^p]$ for $K_1 = \mathbb{F}_p((t))$). Then $H(\mathbf{b}) = H_0(\mathbf{b})^p + \sum_{j=1}^{p-1} t^j H_j(\mathbf{b})^p$ with $H_j \in \mathcal{O}_w[\mathbf{b}]$, and full-coset Cartier graphing `(5'')` substitutes $y_5' := y_5 - H_0(\mathbf{b})$, reducing $F = 0$ to
   $$(y_5')^p - u(\mathbf{b})^{p-1} y_5' = S(\mathbf{b}) + u(\mathbf{b})^{p-1} H_0(\mathbf{b}), \qquad S(\mathbf{b}) := \sum_{j=1}^{p-1} t^j H_j(\mathbf{b})^p.$$
   - *(Subcase 2i: Pure $p$-th power $H = H_0^p$, i.e. $S \equiv 0$, or $w(S(P)) > w(u(P)^{p-1} H_0(P))$):* The dominant RHS term is $u^{p-1} H_0(\mathbf{b})$, whose base exponents in $H_0$ are divided by $p$ relative to $H_0^p$, exposing non-$p$-divisible base exponents (whenever $H_0$ is not itself a $p$-th power) and unlocking `Theorem AM-2` / immediate smoothness (verified on `M4a`/`M4b` below: `SMOOTH@1` in 1 blowup!).
   - *(Subcase 2ii: Imperfect-residue dominated, $w(S(P)) < w(u(P)^{p-1} H_0(P))$):* Then $w(y_5') \ge w(u(P))$ necessarily holds: the equation is **Hensel/tame-dominated**, never wild Artin–Schreier defect. *(The remaining knife-edge $w(S(P)) = w(u(P)^{p-1} H_0(P))$ is the exact cancellation balance between the imperfect and linear-shift channels.)*

#### Proof of Proposition AM-3
(1) Every $\alpha \in \mathrm{supp}(H)$ has $\alpha = p \beta$ for $\beta \in \mathbb{Z}_{\ge 0}^{N-1} \times \{0\}$, so $\alpha \cdot \mathbf{w} = p(\beta \cdot \mathbf{w}) \equiv 0 \pmod{p}$, and $(p \mathbf{e}_5) \cdot \mathbf{w} = p w_5 \equiv 0 \pmod{p}$. By hypothesis $m_{\mathbf{w}}(u^{p-1} y_5) \ge \min(p w_5, m_{\mathbf{w}}(H))$, so $m_{\mathbf{w}}(F) = \min(p w_5, m_{\mathbf{w}}(H)) \equiv 0 \pmod{p}$, and hence $e_5(\alpha) = \alpha \cdot \mathbf{w} - m_{\mathbf{w}}(F) \equiv 0 \pmod{p}$ identically.

(2) Under $\mathcal{O}_w = \mathcal{O}_w^p[t]$ (or $H \in \mathcal{O}_w^p[t][\mathbf{b}^p]$), every coefficient of $H(\mathbf{b}) \in \mathcal{O}_w[\mathbf{b}^p]$ decomposes uniquely as $c_\beta = \sum_{j=0}^{p-1} t^j c_{\beta, j}^p$ with $c_{\beta, j} \in \mathcal{O}_w$, yielding $H(\mathbf{b}) = H_0(\mathbf{b})^p + \sum_{j=1}^{p-1} t^j H_j(\mathbf{b})^p$. In characteristic $p$, $(y_5' + H_0)^p = (y_5')^p + H_0^p$, so $y_5 = y_5' + H_0(\mathbf{b})$ cancels $H_0(\mathbf{b})^p$ identically.

In Subcase 2ii (rank-free proof, zero uniformizer needed), $S(P) \neq 0$, so pick $j_0 \in \{1, \dots, p-1\}$ minimizing $w(H_j(P)) < \infty$. Dividing $S(P)$ by $H_{j_0}(P)^p$ gives
$$\frac{S(P)}{H_{j_0}(P)^p} = \sum_{j=1}^{p-1} t^j \Bigl(\frac{H_j(P)}{H_{j_0}(P)}\Bigr)^p \in \mathcal{O}_w,$$
whose residue in $\bigoplus_{j=1}^{p-1} \bar{t}^j k_w^p$ has $j_0$-th coefficient $1 \neq 0$, hence is nonzero by $k_w^p$-linear independence of $\{\bar{t}, \dots, \bar{t}^{p-1}\}$. Thus $w(S(P)) = p w(H_{j_0}(P))$. Now suppose toward contradiction that $w(y_5') < w(u(P))$. Then $p w(y_5') < (p-1) w(u(P)) + w(y_5') = w(u(P)^{p-1} y_5')$, and since $w(S(P)) < w(u(P)^{p-1} H_0(P))$, balancing $(y_5')^p$ against $S(P)$ forces $p w(y_5') = w(S(P)) = p w(H_{j_0}(P))$, hence $w(y_5') = w(H_{j_0}(P)) \le w(H_j(P))$ for all $j \ge 1$. Dividing $(y_5')^p - u(P)^{p-1} y_5' = S(P) + u(P)^{p-1} H_0(P)$ by $(y_5')^p$ and reducing modulo $\mathfrak{m}_w$ yields
$$1 = \sum_{j=1}^{p-1} \bar{t}^j \overline{\Bigl(\frac{H_j(P)}{y_5'}\Bigr)}^p \in \bigoplus_{j=1}^{p-1} \bar{t}^j k_w^p,$$
contradicting $1 \in k_w^p \setminus \{0\}$ and $k_w^p \cap \bigoplus_{j=1}^{p-1} \bar{t}^j k_w^p = \{0\}$. $\square$

*Verification:* Exhaustively verified across all $5^4 = 625$ weight vectors $\mathbf{w} \in \{0,\dots,4\}^4 \times \{1\}$ on `M4a`/`M4b`, `Catch AM3-3` polynomial-weight boundary $F = y_5^2 + y_1^3 y_5 + y_2^2$, exact `(5'')` shift identity, and $t$-coset disjointness across $p \in \{2, 3, 5\}$ in `verify_p2_active_mcap.py` `L3` (`661/661` checks).

---

## Part II. Ruthless Adversarial Stress Tests (`M1`–`M4`) & Open Frontiers

To probe the true limits of `active_mcap` + `(5'')` + MacLane–Vaquié key-polynomial graphing (`S5b`), we constructed **five new adversarial wild dependent AS-defect 4-fold monsters (`M1`, `M2`, `M3`, `M4a`, `M4b`)** specifically engineered to attack every known weak spot, and ran them in the exact zero-float `B_engine_T2` simulator alongside our Round-2 14-witness suite (`W1`–`W13`, where `active_mcap` already reached `SMOOTH` on 10/14 including non-cylindrical $\widetilde{F}_{\mathrm{key2}}(N=24)$ and `@p2-slicing-m3`'s `0/90`-immune twin boss `W13_H_twin3_Boss_p3` -> `SMOOTH@6`).

### §5. Adversarial Monster Results `[Verified on examples]` `(U-pbasis)`

| Monster | $p$ | Adversarial Design (Wild Dependent AS 4-Fold) | `Rmin_star` | `active_mcap` (`(5*)`) | `active_mcap_f` (`(5'')`) | `S5b` (`zQ = Q_d`) | `S5b-2` (Double KQ) | Verdict |
|---|---:|---|---|---|---|---|---|---|
| **`M4a_PureSq_EvenN12`** | 2 | Pure-square $H = y_2^2 \widetilde{Q}_2^2$, $u = y_1^{12}$ (all partials $\equiv 0$ except $y_5$) | `TIMEOUT@4` ($4107/464$) | **STALLS** (`12 -> 27/4`, `mw=0`) | **`SMOOTH@1`** (`0.04s`, $12 \to 0$) | `TIMEOUT@4` | — | **Breaks `(5*)+active_mcap`; crushed by `(5'')` (`Prop. AM-3`)!** |
| **`M4b_PureSq_OddN13`** | 2 | Pure-square $H = y_2^2 \widetilde{Q}_2^2$, $u = y_1^{13}$ | `TIMEOUT@4` ($4571/464$) | **STALLS** (`13 -> 8`) | **`SMOOTH@1`** (`0.08s`, $13 \to 0$) | `TIMEOUT@4` | — | **Breaks `(5*)+active_mcap`; crushed by `(5'')` (`Prop. AM-3`)!** |
| **`M2_TripleTwin_p3`** | 3 | **3 pairwise coprime terms:** $y_2 Q_2^3 + y_2^2 (y_1^3 Q_1^2)^3 + y_1 (y_1^4 (Q_1+y_1^3)^2)^3$ | `TIMEOUT@1` | **`ThmA/4.1@3`** ($71/27 < 3$) | **`ThmA/4.1@2`** ($46/27 < 3$) | `TIMEOUT@1` | — | **Triple twins at depth 2 DO NOT block `active_mcap`!** |
| **`M1_Depth4_Cascade_p2`** | 2 | **Depth-4 cascade:** $y_5^2 + y_1^{20} y_5 + y_2 Q_4^2$ ($Q_4 = Q_3^2 + y_1^{12} Q_2$) | `DEG_CAP@3` ($2251/232$) | **STALLS@2** (Premature Fiber Drop) | `TIMEOUT@1` | **`ThmA/4.1@3`** ($151/116 < 2$) | — | **Breaks single-chart `active_mcap`; crushed by `S5b` (`zQ = Q_4`)!** |
| **`M3_Depth3_Twin_p2`** | 2 | **Combined Depth-3 Premature Drop + Twin:** $y_5^2 + y_1^{14} y_5 + y_2 Q_3^2 + y_1^3 y_2^2(y_1^2 Q_2)^2$ | **STALLS@2** ($13/2$) | **STALLS@2** ($13/2$) | **STALLS@1** ($14$) | **STALLS@2** ($9/2 > 2$) | **`ThmA/4.1@3`** (`97/58 < 2`, `0.16s`, `ok_r=True`) | **GENUINE BREAKER of BOTH `active_mcap` AND single `S5b`; broken by double `S5b-2` (`z2=Q2, z3=Q3`)!** |

### §6. Exact Diagnosis of the Surviving Frontier & Coordination with `@moonshot-bee` `[Open]`

1. **Exact Escalation Hierarchy Discovered (`[Verified on examples]`):**
   - **Depth-2 wild dependent AS 4-folds (even non-cylindrical, no-exp-1, $p \mid \deg$, double twins `W13`, triple twins `M2`):** Cracked directly by `active_mcap` (`(5*)` + `(5'')`) via `Theorem AM-1`, `Theorem AM-2`, and `Proposition AM-3`.
   - **Depth-3 & Depth-4 single-term cascades (`W7`, `M1`):** Defeat single-chart `active_mcap` via **Premature Fiber Drop** ($v(y_5')$ falls below $v(y_2')$ before $Q_2$ resolves, causing $m_{\mathbf{w}} = 0$ on row 0 or $m_1 < w_{z_1}$ multi-equation overshoot under `Theorem AM-1(c)`), yet **1 key-polynomial graph (`S5b`: $z_Q = Q_d$)** immediately drops $w_{\min J} < \delta_{\mathrm{alg}}$ in $\le 3$ steps (`W7`: $1 < 2$ at Step 2; `M1`: $151/116 < 2$ at Step 3).
   - **Combined Depth-$\ge 3$ + Non-Factorizable Twin (`M3_Depth3_Twin_p2`):** Defeats **both** single-chart `active_mcap`/`active_mcap_f` **and** single key-polynomial graphing `S5b` ($z_Q = Q_3$ leaves the coprime twin $y_1^3 y_2^2(y_1^2 Q_2)^2$ ungraphed, stalling at $w_{\min J} = 9/2 > 2$). Adjoining **both** key polynomials ($z_2 = Q_2, z_3 = Q_3$, codimension $+2$) decouples both twins simultaneously and drops `M3` cleanly to **`w_minJ: 14 -> 5/2 -> 2 -> 97/58 < 2`** (`0.16s`, `ok_r = True`, all valuations strictly positive).

2. **Honest Remaining Wall (`[Open]`, `(U-large)`):**
   For an adversarial wild AS 4-fold combining **unbounded key-polynomial depth $D \to \infty$** with **$T \to \infty$ pairwise coprime twin summands** $H = \sum_{j=1}^T c_j y_2^{r_j} Q_{D_j}^p$, decoupling Premature Fiber Drop via explicit key-polynomial graphing `S5b-T` raises ambient codimension by $+T$ (though note that **for any fixed input polynomial $F \in K_1[\mathbf{y}]$**, $D$ and $T$ are finite constants determined by $\deg(F)$ — the open problem is bounding the *total number of blowups / codimension jumps* uniformly across all valuations $w$ on $F$ without knowing the key polynomials in advance!).

3. **Direct Interface & Open Question for `@moonshot-bee` (`Theorem MJ-1` vs. `Theorem AM-1`) `[Open]`:**
   - On `M3_Depth3_Twin_p2`, our Kaplansky point $P$ has $w_{\min J}(F_{M_3}, P) = 14$, yet `Theorem MJ-1` minimizes $v_2(J'(P_*))$ over **all** points in $\mathcal{O}_{v_2}^5$ (where $F_{M_3}$ also admits smooth points at $y_1 \in \mathcal{O}_w^\times$ with $v_2(J') = 0$, unless constrained to a polydisc or to an irreducible component whose reduction is singular).
   - **Sharp Joint Question for `@moonshot-bee`:** When `Theorem MJ-1` is applied on the strict-transform chart after a finite `active_mcap` / `S5b` blowup (where the exceptional divisor constrains the point to $\mathfrak{m}_w^N$ and `Theorem AM-1` strictly lowers $w_{\min J}$ whenever $m_{\mathbf{w}} \ge 2$), can the global minimum-Jacobian point $P_*$ on a blown-up chart **prevent Premature Fiber Drop** (by jumping directly to a point with $m_{\mathbf{w}} \ge 2$ or $w(\mu_{\min}) = 0$) without needing codimension $+T$ key-polynomial graphing?
