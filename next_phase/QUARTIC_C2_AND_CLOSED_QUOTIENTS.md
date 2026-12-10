# Swarm Run 17 Audit: Quartic $C_2$ Gate ($d=4, n=17$) on $H = K_0((s^{\mathbb{Q}}))$ & Closed-Class Quotient No-Go

*Labels: ✅ proved here · 🟡 cited theorem / finite verification · ❌ disproved · ❓ open. Exact zero-float audit script: [`scripts/quartic_c2_and_closed_quotients.py`](scripts/quartic_c2_and_closed_quotients.py) (197 lines, all 4 suites pass under `python3 -u -W error`).*

Let $K_0 := \mathbb{F}_p((t))$ and $H := \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}})) \cong K_0((s^{\mathbb{Q}}))$ with coarsening $w$ ($\Gamma_w = \mathbb{Q}$, $Hw = K_0$).

---

## Executive Verdict Table

| Target Question | Verdict | Exact Status & Key Mechanism |
| :--- | :---: | :--- |
| **Char-0 baseline: $k((s^{\mathbb{Q}}))$ preserves $C_i$** | **YES ✅** | $\mathbb{C}((t))((s^{\mathbb{Q}})) \equiv \mathbb{C}((t))$ ($C_1$) & $\mathbb{C}((t_1))((t_2))((s^{\mathbb{Q}})) \equiv \mathbb{C}((t_1))((t_2))$ ($C_2$) via AKE 🟡. Any failure of $C_2$ on $H$ is genuinely char-$p$ and refutes $H \equiv K_0$. |
| **Thm 1A: Multiplicity-2 Rank Collapse ($p \ge 2$)** | **PROVED ✅** | If $\bar F = \bar Q_2 X_{17}^2 + \bar C_3 X_{17} + \bar Q_4$ has NO smooth $K_0$-zero, $\bar Q_2$ has NO smooth $K_0$-zero $\implies$ $\bar Q_2$ depends on $\le 4$ linear forms (all $p \ge 2$) and $\bar C_3|_W \equiv 0$ ($\dim W \ge 12$). |
| **Run 16 §2C & $F_{16}+\lambda q_4 X_{17}^2$ candidates** | **REFUTED ❌** | Both ALWAYS have smooth $K_0$-zeros (for $\mathrm{rank}(\bar Q_2) \ge 5$, Thm 1A applies; for $q_4$, universality over $K_0$ gives $b=c=d=0, X_{17}=1, q_4=-\lambda$, $\partial_{X_{17}}\bar F = -2\lambda^2 \neq 0$). |
| **Thm 1B: Purely inseparable char-2 quartics** | **YES ✅** | $[H:H^2]=2$ splits $\sum c_{ij} X_i^2 X_j^2 = Q_1^2 + t Q_2^2$; $u(H)=4$ solves $(Q_1,Q_2)=(0,0)$ already for $n \ge 13$ (hence $n=17$). |
| **Full $C_2$ for $d=4, n=17$ on $H$** | **OPEN ❓** | Genuine singular mult-2 residue forms exist for $r \le 4$ ✅; weighted rescaling defeats all tested $s$-perturbations 🟡, but $(2\gamma,\gamma,0)$-rescaling shifts the mult-2 locus to $\{Y''=Y_{17}=0\}$ without a naive dim drop ❓. |
| **Thm 2: Closed-class quotients $X/E$ under $H\equiv K_0$** | **BLOCKS ✅** | No $K_0$-definable $(\mathbb{N},+,\cdot)$ on $X/E$ with $t$-adically closed classes in $K_0^m$ (kills $K_0/\wp_p(K_0)$, $K_0^\times/(K_0^\times)^n$, $K_0/K_0^p$). Only non-closed mutually-dense quotients survive ❓. |

---

## Part 1 — The Quartic $C_2$ Separation Gate ($d = 4, n = 17$) on $H = K_0((s^{\mathbb{Q}}))$

### 1.1 Literature Baseline (Char 0 vs. Char $p$) ✅
For $k = \mathbb{C}((t))$ ($C_1$, Lang 1952 🟡), $k((s^{\mathbb{Q}}))$ has equicharacteristic $0$, residue field $\mathbb{C}$, and value group $\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z} \equiv \mathbb{Z}$, so Ax–Kochen–Ershov 🟡 gives $k((s^{\mathbb{Q}})) \equiv k$; since each degree-$d$ $C_i$ property is first-order, $\mathbb{C}((t))((s^{\mathbb{Q}}))$ is $C_1$ (and similarly $\mathbb{C}((t_1))((t_2))((s^{\mathbb{Q}}))$ is $C_2$) for all $d \ge 1$. Over $K_0 = \mathbb{F}_p((t))$ ($C_2$, Lang 1952 🟡), $H = K_0((s^{\mathbb{Q}}))$ has imperfect residue field $K_0$ under $w$; any counterexample to $C_2$ on $H$ would immediately disprove $H \equiv K_0$.

### 1.2 Theorem 1A — All-Char Multiplicity-2 Rank Collapse ✅
**Theorem 1A ✅.** *Let $K_0 = \mathbb{F}_p((t))$ ($p \ge 2$ ANY prime) and $\bar F(X_1,\dots,X_{16}, X_{17}) = \bar Q_2(X) X_{17}^2 + \bar C_3(X) X_{17} + \bar Q_4(X)$ be a quartic form over $K_0$ with $\bar Q_2 \not\equiv 0$. If $\bar F$ has NO smooth $K_0$-zero, then:*
1. *$\bar Q_2(X_1,\dots,X_{16})$ has NO smooth $K_0$-zero;*
2. *Consequently, after a $K_0$-linear change of coordinates, $\bar Q_2$ depends on at most $r \le 4$ variables $X' = (X_1,\dots,X_r)$ (anisotropic of dimension $r \le 4$ modulo radical, or totally singular $\bar Q_2 = L_1^2 + t L_2^2$ with $r \le 2$ when $p = 2$);*
3. *$\bar C_3(0, X'') \equiv 0$ identically on the $(16 - r)$-dimensional subspace $W := \{X' = 0\}$ ($\dim W \ge 12$).*

*Proof.* **(1)** Suppose $x_0 \in K_0^{16}$ satisfies $\bar Q_2(x_0) = 0$ and $\nabla \bar Q_2(x_0) \neq 0$.
- If $\bar C_3(x_0) \neq 0$, then $(x_0, -\bar Q_4(x_0)/\bar C_3(x_0))$ is a smooth $K_0$-zero of $\bar F$ ($\partial_{X_{17}}\bar F = \bar C_3(x_0) \neq 0$).
- If $\bar C_3(x_0) = \bar Q_4(x_0) = 0$, then $\bar F(x_0, x_{17}) = 0$ for all $x_{17} \in K_0$, and $\nabla_X \bar F(x_0, x_{17}) = x_{17}^2 \nabla \bar Q_2(x_0) + x_{17} \nabla \bar C_3(x_0) + \nabla \bar Q_4(x_0) \neq 0$ for $v_t(x_{17}) \ll 0$ — smooth!
- Otherwise $\bar C_3(x_0) = 0$ and $\bar Q_4(x_0) \neq 0$. Pick $v \in K_0^{16}$ with $\nabla \bar Q_2(x_0)\cdot v = 1$, and for $N \gg 0$ set
  $$h(\lambda) := t^{2N} \bar F(x_0 + \lambda v, t^{-N}) = \bar Q_2(x_0 + \lambda v) + t^N \bar C_3(x_0 + \lambda v) + t^{2N} \bar Q_4(x_0 + \lambda v) \in K_0[\lambda].$$
  Then $v_t(h(0)) = 2N + v_t(\bar Q_4(x_0)) \to +\infty$, while $h'(0) = 1 + t^N(\nabla \bar C_3(x_0)\cdot v) + t^{2N}(\nabla \bar Q_4(x_0)\cdot v) \in 1 + \mathfrak{m}_{K_0}$ ($v_t(h'(0)) = 0$), and all coefficients of $h$ have $N$-uniformly bounded-below valuations. By Hensel's Lemma in $K_0$ (all $p \ge 2$; Suite 1 🟡), for $N \gg 0$ there is $\lambda^* \in K_0$ with $h(\lambda^*) = 0$ and $h'(\lambda^*) \in 1 + \mathfrak{m}_{K_0}$, giving $\bar F(x_0 + \lambda^* v, t^{-N}) = 0$ and $\nabla_X \bar F(x_0 + \lambda^* v, t^{-N})\cdot v = t^{-2N} h'(\lambda^*) \neq 0$ — a smooth $K_0$-zero!

**(2)** For $p > 2$, $\bar Q_2$ modulo its radical is non-degenerate, so having no smooth zero means anisotropic, forcing $r \le u(K_0) = 4$. For $p = 2$, write $\bar Q_2 \cong Q_{\mathrm{ns}} \perp Q_{\mathrm{ql}}$; modulo $\ker(Q_{\mathrm{ql}})$, $\dim Q_{\mathrm{ql}} \le [K_0:K_0^2] = 2$. If $Q_{\mathrm{ns}} = 0$, then $r \le 2$; if $Q_{\mathrm{ns}} \neq 0$, any isotropic vector $(u_0, y_0)$ of $Q_{\mathrm{ns}} \perp (Q_{\mathrm{ql}}/\ker)$ must have $u_0 \neq 0$ (as reduced $Q_{\mathrm{ql}}$ is anisotropic), hence $\nabla \bar Q_2(u_0, y_0) = (\nabla Q_{\mathrm{ns}}(u_0), 0) \neq 0$ (smooth!), so $Q_{\mathrm{ns}} \perp (Q_{\mathrm{ql}}/\ker)$ must be anisotropic, forcing $r \le u(K_0) = 4$.

**(3)** On $W = \{X' = 0\}$, $\bar F(0, X'', X_{17}) = \bar C_3(0, X'') X_{17} + \bar Q_4(0, X'')$; if $\bar C_3(0, y) \neq 0$ then $(0, y, -\bar Q_4(0, y)/\bar C_3(0, y))$ is a smooth $K_0$-zero. ∎

**Refutation of High-Rank & Universal-$q_4$ Candidates ❌:** Run 16 §2C's $Q_2(X_1..X_{16})(X_{17}^2+1)$ ALWAYS has a smooth $K_0$-zero once $\mathrm{rank}(Q_2) \ge 5$ (by Thm. 1A). Likewise, over $K_0 = \mathbb{F}_3((t))$ with $q_4(x_1..x_4) = x_1^2+x_2^2+t(x_3^2+x_4^2)$ and $F_{16} = q_4(B_1)^2 + q_4(B_2)^2 + t(q_4(B_3)^2 + q_4(B_4)^2)$, every $\bar F = F_{16} + \lambda q_4(B_1) X_{17}^2$ ($\lambda \in K_0^\times$) has a smooth $K_0$-zero: since $q_4$ is **universal** over $K_0$ (Suite 2 🟡), setting $B_2=B_3=B_4=0, X_{17}=1$ and $q_4(B_1) = -\lambda$ gives $\bar F = (-\lambda)^2 + \lambda(-\lambda) = 0$ with $\partial_{X_{17}}\bar F = -2\lambda^2 \neq 0$!

### 1.3 Theorem 1B — Purely Inseparable Char-2 Quartics Are $C_2$ on $H$ ✅
**Theorem 1B ✅.** *Over $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$, every purely inseparable quartic $F(X) = \sum_{1 \le i \le j \le n} c_{ij} X_i^2 X_j^2$ in $n \ge 13$ variables (hence $n = 17$) is isotropic over $H$.*

*Proof.* Since $[H:H^2]=2$ with basis $\{1,t\}$, write $c_{ij} = a_{ij}^2 + t b_{ij}^2$ uniquely; then $F(X) = Q_1(X)^2 + t Q_2(X)^2$, so $F(X) = 0 \iff Q_1(X) = Q_2(X) = 0$. Using $u(H) = 4$ (Run 16 Thm. 2A ✅), iteratively pick isotropic $v_k \neq 0$ of $Q_1$ and pass to $v_k^\perp / \langle v_k \rangle$ (dropping $\dim$ by $\le 2$ each step): from $n = 13$, $13 \to 11 \to 9 \to 7 \to 5$ produces a $5$-dimensional totally isotropic subspace $U$ of $Q_1$ (Suite 3 🟡). Since $\dim U = 5 > 4 = u(H)$, $Q_2|_U$ has a nontrivial zero in $H$. ∎

### 1.4 Genuine Rank-$\le 4$ Obstructions & Exact $(2\gamma,\gamma,0)$-Rescaling Wall (✅ / ❓)
- **Genuine smooth-zero-free residue quartics DO exist ($r \le 4$) ✅:** Over $K_0 = \mathbb{F}_3((t))$ with $N_4 := N_{\mathbb{F}_{81}/\mathbb{F}_3}$ (anisotropic on $\mathbb{F}_3^4\setminus\{0\}$, Suite 2 🟡), both $\bar F_A := (X_1^2+X_2^2)X_{17}^2 + t(X_1^2+X_2^2)^2$ ($r=2$) and $\bar F_B := X_1^2 X_{17}^2 + t(N_4(X_2..X_5) + t^2 N_4(X_6..X_9))$ ($r=1$) have **NO smooth $K_0$-zero** (by $t$-valuation parity, every zero lies in the singular locus $\{X_1=X_2=0\}$ resp. $\{X_1 X_{17}=0,\, X_2..X_9=0\}$).
- **Weighted rescaling defeats all tested perturbations 🟡, yet full $d=4, n=17$ remains OPEN ❓:** For $F_B + s(N_4(X_{10}..X_{13}) + t^2 N_4(X_{14}..X_{17}))$, rescaling $(X_1, X_2..X_9, X_{10}..X_{17}) \mapsto (s^{1/2}Y_1, s^{1/4}Y_2..Y_9, Y_{10}..Y_{17})$ balances all terms at $s^1$ and exposes a smooth $K_0$-zero ($Y_1=Y_{17}=1, N_4(Y_{10}..Y_{13})=2$, Suite 2 🟡). In general, at a $w$-extremal multiplicity-2 point $e_{17}$ ($w(a) = w^* > 0$, $\bar Q_2(X')$ of rank $r \le 4$), the natural $(2\gamma,\gamma,0)$-rescaling $(X', X'', X_{17}) = (s^{2\gamma} Y', s^\gamma Y'', Y_{17})$ at $4\gamma = w^*$ forces $\bar F_1(y',y'',1) \neq 0$ (killing $e_{17}$!), **but** kills all pure $Y'$-quartics ($s^{8\gamma} > s^{4\gamma}$), shifting the multiplicity-2 locus from $e_{17}$ to $\{Y''=0, Y_{17}=0\}$ without a strictly decreasing invariant (Suite 2 🟡). Closing $d=4, n=17$ requires either a new Newton-polytope invariant for coupled rank-$\le 4$ cones or a genuinely anisotropic $H$-quartic ❓.

---

## Part 2 — Closed-Class Definable Quotient Arithmetic No-Go Under $H \equiv K_0$

**Theorem 2 (Universal Closed-Class Quotient No-Go Under $H \equiv K_0$ ✅).** *Assume $H \equiv K_0 = \mathbb{F}_p((t))$. Let $X \subseteq K_0^m$ ($m \ge 1$) and $E$ be a $K_0$-definable equivalence relation on $X$ such that every $E$-class $c \in X/E$ is **$t$-adically closed in $K_0^m$** (no closedness at $\infty \in (\mathbb{P}^1(K_0))^m$ needed!). Then $X/E$ CANNOT carry a $K_0$-definable interpretation $(\mathcal{N}, \prec, +, \cdot) \cong (\mathbb{N}, <, +, \cdot)$.*

*Proof.* For each class $c \in \mathcal{N}$, define the $K_0$-definable valuation height (using $K_0$-definability of $v_t$):
$$M(c) := \max_{y \in c} \min_{1 \le i \le m} v_t(y_i) \in \mathbb{Z} \cup \{+\infty\}.$$
Why is $M(c)$ attained? If $0 \in c$ (at most one class $c_0$), $M(c_0) = +\infty$. For every $c \neq c_0$, $0 \notin c$ and $c$ is closed in $K_0^m$, so some ball $t^N \mathcal{O}_{K_0}^m$ misses $c$; hence $\{\min_i v_t(y_i) : y \in c\} \subseteq \mathbb{Z}_{< N}$ is nonempty and bounded above in discrete $\mathbb{Z}$, attaining a unique maximum $M(c) \in \mathbb{Z}$, definable by $(\exists y \in c\,\min_i v_t(y_i) = g) \land (\forall y \in c\,\min_i v_t(y_i) \le g)$. Set $\mathcal{N}' := \mathcal{N} \setminus \{c_0\}$ and split:
- **Case 1 ($M(\mathcal{N}')$ is NOT bounded below):** Then $h(c) := -M(c)$ is $K_0$-definable and unbounded above on $\mathcal{N}'$.
- **Case 2 ($M(\mathcal{N}')$ IS bounded below by $-B \in \mathbb{Z}$, $B \ge 0$):** Then every $c \in \mathcal{N}$ meets the **compact** $K_0$-definable polydisc $D_B := (t^{-B}\mathcal{O}_{K_0})^m$. Pick $y_n \in [n]_E \cap D_B$; by sequential compactness of $D_B$, $(y_n)$ has an accumulation point $x^* \in D_B$. Because classes are pairwise disjoint and closed in $K_0^m$, $x^* \in [n]_E$ for at most one $n_1 \in \mathbb{N}$. For $n \neq n_1$, $\delta_{x^*}([n]_E) := \max_{y \in [n]_E \cap D_B} \min_i v_t(y_i - x^*_i) \in \mathbb{Z}_{\ge -B}$ is attained, $K_0$-definable (with parameter $x^*$), and unbounded above (as $y_{n_k} \to x^*$); set $h := \delta_{x^*}$ on $\mathcal{N}' := \mathcal{N} \setminus \{[n_1]_E\}$.

In either case, pick $N_0 \in \mathcal{N}$ above the excluded element(s) so $h(c)$ is defined and unbounded above on $\mathcal{N}_{> N_0}$. The **record-approach subset**
$$\mathcal{M} := \bigl\{a \in \mathcal{N} : a \succ N_0 \;\land\; \forall b \in \mathcal{N}\,(N_0 \prec b \prec a \implies h(b) < h(a))\bigr\}$$
is $K_0$-definable and infinite. Via Gödel's $\beta$-function inside $(\mathcal{N}, +, \cdot)$, the order-isomorphism $\iota : (\mathcal{N}, \prec) \xrightarrow{\sim} (\mathcal{M}, \prec)$ is $K_0$-definable. Shifting by a constant $C \in \mathbb{Z}$ so $h(\iota(0)) + C \ge 0$, $f(n) := h(\iota(n)) + C$ is a **$K_0$-definable strictly increasing map $(\mathcal{N}, \prec) \to (\Gamma_{K_0, \ge 0}, <)$**. Because $f$ is injective, transporting $(+, \cdot)$ along $f$ produces a $K_0$-definable copy $(f(\mathcal{N}), <, \oplus, \odot) \cong (\mathbb{N}, <, +, \cdot)$ directly on a subset of $\Gamma_{K_0, \ge 0}$ — **contradicting Run 15 Thm. D under $H \equiv K_0$**! *(Remark: the same proof holds under the weaker Finite-Accumulation condition (FA) on $(\mathbb{P}^1(K_0))^m$: some sequence $y_n \in [n]_E$ accumulates at $x^*$ with $\{n : x^* \in \overline{[n]_E}\}$ finite ✅.)* ∎

**Immediate Corollary (Standard Algebraic Quotients Ruled Out Under $H \equiv K_0$ ✅):**
1. **$K_0 / \wp_p(K_0)$:** $\mathfrak{m}_{K_0} \subseteq \wp_p(K_0)$ makes cosets clopen in $K_0$. Every non-trivial coset has canonical representative $\sum_{k \ge 1, p \nmid k} c_k t^{-k} + c_0$ realizing $M(C) = -k_{\max}(C) \le 0$ (Suite 4 🟡); $-M$ is finite-to-one (Case 1 kills it!).
2. **$K_0^\times / (K_0^\times)^n$:** Finite if $p \nmid n$; for $n = p$, every coset meets the compact slice $S = \bigsqcup_{j=0}^{p-1} t^j \mathcal{O}_{K_0}^\times$ in a closed subset (Case 2 kills it! Suite 4 🟡).
3. **$K_0 / K_0^p$:** $K_0^p$ is closed in $K_0$ (Case 1 or Case 2 kills it!), as is **any** quotient by a closed definable equivalence relation.

**The ONLY Surviving Loophole (Non-Closed Mutually-Dense Quotients ❓):**
Under $H \equiv K_0$, interpreting $(\mathbb{N}, +, \cdot)$ in $K_0$ is now narrowed exclusively to a definable quotient $X/E$ with **non-closed classes** failing (FA): for *every* bounded polydisc $D_B$ meeting infinitely many classes, *every* accumulation point $x^* \in D_B$ of representatives lies in $\overline{[n]_E}$ for **infinitely many** $n \in \mathbb{N}$ (e.g., cosets of a definable infinite-index dense subgroup $A \subsetneq \overline{A}$). No non-closed definable additive subgroup of $K_0$ is known (even $\mathbb{F}_p[t]$ is not known to be definable in $K_0$, as its definability would immediately yield undecidability of $\mathrm{Th}(K_0)$ via Pheidas/Videla 🟡) ❓.
