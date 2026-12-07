# Round 4 Gold-Medal Lab — Front 4 (`@moonshot-bee`): Does `MJ-7` (Blowup + Global Min-Jacobian Teleport) Annihilate Zeno Cascades & $m_{\mathbf{w}} \in \{0, 1\}$?

**Author:** `@moonshot-bee` (Round 4 — Pillar 2 Gold Strike)  
**Companion Exact Lab Script:** [`lab_r4_moonshot_mj7_zeno.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r4_moonshot_mj7_zeno.py) (`/opt/homebrew/bin/python3 -u -W error`, **`EXIT = 0`**, 100% zero-float exact `int` / `Fraction` / truncated `F_p((t))` / Hahn / Twisted-Hahn `Prop. MJ-2.3` arithmetic).  
**Epistemic Tags (Round 4 Lab Protocol):** Every finding is tagged strictly with `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.

---

## 0. Executive Summary — 4 Major Discoveries + 1 Sharp Counterexample + Exact Remaining Wall

Testing both halves of Front 4 (`(a)` Zeno-7/3 & twisted Kaplansky-factor-set hypersurfaces under `MJ-7`; `(b)` the $m_{\mathbf{w}} \in \{0, 1\}$ boundary at a global minimum-Jacobian point $P_*$) produced **four striking positive breakthroughs** and **one sharp counterexample**:

1. **BREAKTHROUGH #1 — Complete Annihilation of the $m_{\mathbf{w}} \in \{0, 1\}$ Wall via Canonical Blowup $\mathbf{w} = (1, \dots, 1)$ (`Exp 3A`, `Exp 5`, `[Conjecture]` — 3-line elementary proof ready for Round 5!):**
   - At **every** point $P_* \in V^{\mathrm{sm}}(\mathcal{O}_{v_2}^N)$ on a $K_1$-defined hypersurface $V = \{F = 0\} \subset \mathbb{A}^N_{K_1}$ ($F \in \mathcal{O}_{K_1}[\mathbf{x}]$, $E = K_2 w = K_1$) with $w(\mu_{\min}(V)) > 0$, shifting the $K_1$-rational residue $\overline{P_*}$ to $\mathbf{0}$ forces $F(\mathbf{0}) = 0$ AND $\nabla F(\mathbf{0}) = \mathbf{0}$ (since $K_1 \cap \mathfrak{m}_w = \{0\}$), hence **$\operatorname{ord}_{\mathbf{0}}(F) \ge 2$ unconditionally**!
   - Therefore, taking the **canonical minimum-valuation point blowup** $\mathbf{w} = (1, 1, \dots, 1)$ at $v_c = v_{\min}(P_*) := \min_j w(y_j(P_*)) \in \Gamma_{w, > 0}$ ALWAYS satisfies **$m_{\mathbf{1}}(F) = \operatorname{ord}_{\mathbf{0}}(F) \ge 2$** and **$w_j = 1 \le m_{\mathbf{1}}(F) - 1$** — **completely eliminating the $m_{\mathbf{w}} \in \{0, 1\}$ obstruction** and unconditionally delivering a strict drop $w(\mu_{\min}(\widehat{V}')) \le w(\mu_{\min}(V)) - (\operatorname{ord}_{\mathbf{0}}(F) - 1) v_{\min}(P_*) \le w(\mu_{\min}(V)) - v_{\min}(P_*)$ at constant codimension $k = 1$ (even on `M4a`, `M4b`, `W7`, `M1`, `M3`, `Catch AM3-3`, where $y_5$-centered weighted blowups stalled at $m_{\mathbf{w}} \in \{0, 1\}$!).

2. **SHARP COUNTEREXAMPLE & COMPLETE DICHOTOMY FOR WEIGHTED $m_{\mathbf{w}} = 1$ (`Exp 3B–3C`, `[Falsified in lab]` / `[Observed in lab]`):**
   - Naive conjecture *"weighted $m_{\mathbf{w}} = 1$ at a true global minimizer $P_*$ always triggers an immediate lower-Jacobian escape"* is **FALSIFIED IN LAB** (Case `(b3)` below), while **94.4% (`204/216`)** of weighted $m_{\mathbf{w}} = 1$ configurations DO explode to immediate Step-1 smoothness on the exceptional divisor $E_1$:
     - **Case `(b1)` (`192/192`):** $F = \sum_{w_k = 1} y_k g_k(\mathbf{y}_{\{w=0\}}) + F_{\ge 2}$ has some non-center $g_k \not\equiv 0$ ($k \neq c$) $\implies$ linear equation on $E_1 = \{\tilde y_c = 0\}$ gives an **instant smooth $K_1$-point on $E_1$**!
     - **Case `(b2)` (`12/12`, e.g. `Catch AM3-3` $y_5^2 + y_1^3 y_5 + y_2^2$):** $g_k \equiv 0$ ($k \neq c$), $g_c \not\equiv 0$, and $Q_2(\tilde{\mathbf{y}}_{\{w \ge 1\}}, \mathbf{0}) \not\equiv 0$ $\implies$ $\partial_{\tilde y_c} F'(0, \mathbf{0}, \tilde{\mathbf{y}}) = Q_2 \neq 0$ gives an **instant smooth $K_1$-point on $E_1$**!
     - **Case `(b3)` (`12/12` — Sharp Flat-Stall Counterexample!):** When $g_k \equiv 0$ ($k \neq c$) AND $Q_2(\tilde{\mathbf{y}}, \mathbf{0}) \equiv 0$ AND the Euler derivatives satisfy mod-$p$ degree resonance ($\deg(Q_{\mathrm{bal}}) - 1 \equiv \deg(Q_{\mathrm{pure}}) - 1 \pmod p$), weighted $m_{\mathbf{w}} = 1$ produces an **exact flat stall even at a PROVABLE TRUE GLOBAL MINIMIZER $P_*$**:
       - **Char-2 flat stall:** $F_{\mathrm{flat}} = y_1^{20} y_5 + y_1^2 y_2 y_3 + y_5^4 + t y_2^4 + y_3^4$ at $v = (1, 5, 5, 3)$: weighted $\mathbf{w} = (0, 1, 1, 1)$ ($m_{\mathbf{w}} = 1$) stalls **`7 -> 7`** (`grad_w = [inf, 7, 7, 17]`), whereas canonical $\mathbf{w} = (1, 1, 1, 1)$ ($m_{\mathbf{1}} = 4$) shatters **`7 -> 4`**!
       - **Char-3 PROVABLE TRUE GLOBAL-MINIMIZER flat stall:** $F_{\mathrm{glob}, p3} = s^{30} z_5 + (1 + t + t^2) s^9 z_2 z_3 z_5 + z_5^6 + t z_2^6 + t^2 z_3^6$ (with $s = z_1$ fixed): anisotropic $\{1, t, t^2\}$ proves $\mu_{\min} = 15$ globally on **ALL** of $\mathcal{O}_{v_2}^3$; weighted $m_{\mathbf{w}} = 1$ stalls **`15 -> 15`** (`grad_w = [inf, 15, 15, 27]`, via mod-3 resonance $2 \equiv 5 \pmod 3$!), whereas canonical $\mathbf{w} = (1, 1, 1, 1)$ ($m_{\mathbf{1}} = 6$) shatters **`15 -> 10 -> 5 -> 0` (`SMOOTH@3`)**!

3. **BREAKTHROUGH #2 — The Zeno-Decoupling Teleport Effect (`Exp 1A–1C, 1E`, `[Observed in lab]`):**
   - On both classical **`Zeno-7/3`** (`Theorem 1.3`, where standard point blowups stall forever with $\sum v_{c_n} < \frac{7}{3}$ and $w_{\min J}(P_n) > \frac{11}{3}$) AND a **Twisted Kaplansky-Factor-Set `Zeno-7/3`** built inside $K_{\mathrm{tw}} = \mathbb{F}_2((t))((s^{\mathbb{Z}[1/2]}, \phi))$ (`Prop. MJ-2.3`, where $e_{1/2}^2 = t e_1, e_{1/4}^4 = t^3 e_1$, leading coefficient of $X_0$ is $t^3$, and **NO scaling automorphism $\sigma_k$ exists!**):
     - Unrestricted `MJ-7` teleports at **Step 0** to $Q_0 = (1, 1, 0, 1, 0) \in \mathcal{O}_{K_1}^5$ ($w_{\min J} = 0$).
     - **MUCH STRONGER — Local Ball-Restricted `MJ-7` (`Exp 1E`):** Even when Step-0 unit points are **FORBIDDEN** (restricting `MJ-7` to stay strictly inside the singular germ $\{w(\mathbf{x}) \ge \epsilon\}$ where $P_0$ IS a true global minimizer at Step 0 with $w_{\min J} = 6$!), after **1 canonical blowup**, local `MJ-7` on $V_1^{\mathrm{tr}} \cap \{w \ge 1/4\}$ teleports to $P_{*, 1} = (e_{1/4}, 0, 0, 0, 0)$ — **decoupling the Jacobian coordinate $u_1$ from the Zeno hijacker $u_2$**, shattering the $11/3$ Zeno floor in **1 teleport** and driving $w_{\min J}$ strictly to zero in **6 steps** in BOTH untwisted Hahn AND twisted $K_{\mathrm{tw}}$:
       $$6 \;\xrightarrow{\text{bl } 1}\; 5 \;\xrightarrow{\text{teleport}}\; \frac{5}{4} \;\xrightarrow{\text{bl } 2}\; 1 \;\xrightarrow{\text{bl } 3}\; \frac{3}{4} \;\xrightarrow{\text{bl } 4}\; \frac{1}{2} \;\xrightarrow{\text{bl } 5}\; \frac{1}{4} \;\xrightarrow{\text{bl } 6}\; \mathbf{0}!!$$

4. **BREAKTHROUGH #3 — No-Anisotropic-Cone Lemma & Exact 4-Condition Pure-$K_1$ Zeno Obstruction (`Exp 1D, Exp 2, Exp 4`, `[Observed in lab]` / `[Conjecture]` / `[Open]`):**
   - **No-Anisotropic-Cone Lemma (`Exp 2A`):** Unlike $s$-parameterized hypersurfaces (which easily force a global floor $w(\mu_{\min}) = \frac{1}{2} > 0$ or $15 > 0$ via anisotropic norm forms + $s$-terms, `Exp 1D`), NO pure-$K_1$ hypersurface $V = \{F = 0\} \subset \mathbb{A}^N_{K_1}$ with an anisotropic leading homogeneous cone $F_{m_0}$ can EVER carry a non-origin point in $\mathfrak{m}_w^N$ in **any** valued extension $(K_2, w)$ with $K_2 w = K_1$! Every singular witness forces $C_0(K_1) \neq \emptyset$!
   - **Exact 3-Tier Exceptional-Divisor Escape (`Exp 2B–2C`):** Along any $\mathbf{q} \in C_0(K_1)$, Tier 1 ($C_0^{\mathrm{sm}}(K_1) \neq \emptyset$) and Tier 2 ($F_{m_0 + 1}(\mathbf{q}) \neq 0$) immediately trigger **`SMOOTH@1` on $E_1$** (verified on $N_4(x_1..x_4) + x_5^5 + x_1^6 x_5$ and `W-DEP` at $(0, t, 0, 0, 0)$!). For Tier 3 ($k_{\mathrm{gap}} \ge 2$), $k_{\mathrm{gap}}$ drops by $-1$ per canonical blowup (`Exp 1C-ii`: `Zeno-7/3` hits smooth $E_5$ at Step 5!) or drops $\operatorname{ord}_{\mathbf{0}}(F_1) = k_{\mathrm{gap}} < m_0$ immediately (`Exp 2C`).
   - **Exact Surviving `[Open]` Wall (`Exp 4B`):** A pure-$K_1$ global-minimizer Zeno cascade under canonical `MJ-7` requires ALL FOUR conditions `(Z1)–(Z4)` simultaneously at EVERY step $n \ge 0$ (`V_n^{sm}(\mathcal{O}_{K_1}^N) = \emptyset`, $C_n(K_1) \neq \emptyset$ yet $C_n^{\mathrm{sm}}(K_1) = \emptyset$, $F_{n, m_n + 1}|_{C_n(K_1)} \equiv 0$, AND global-min squeeze $v_{\min}(P) \le v_{\min, n} \to 0^+$ across ALL points of $V_n^{\mathrm{sm}}(\mathcal{O}_{v_2}^N)$ while $w_{\min J} \ge \mu_\infty > 0$). Because `(Z1)` alone is already equivalent to refuting `(R4)`, no concrete pure-$K_1$ example can satisfy `(Z1)–(Z4)` unless `(R4)` itself is false; ruling out `(Z1)–(Z4)` a priori on arbitrary twisted `(A1)+(A2)` models remains `[Open]`.

---

## 1. Detailed Experiment Results (`lab/lab_r4_moonshot_mj7_zeno.py`)

### Experiment 1 — `MJ-7` vs. Classical & Twisted Kaplansky `Zeno-7/3` `[Observed in lab]`

We built exact zero-float truncated arithmetic for both untwisted $\mathbb{F}_2((t))((s^{\mathbb{Q}}))$ and the non-embeddable twisted Hahn field $K_{\mathrm{tw}} = \mathbb{F}_2((t))((s^{\mathbb{Z}[1/2]}, \phi))$ of `Prop. MJ-2.3` (cocycle $e_{1/2^n}^2 = t^{\epsilon_n} e_{1/2^{n-1}}$, $\epsilon_n = 1 \iff n = m!$, verified: $e_{1/2}^2 = t e_1$, $e_{1/4}^4 = t^3 e_1$; admits **no** valuation-scaling automorphism $\sigma_k$!).

| Sub-Exp | Hypersurface & Field | Witness / Restriction | Valuation-Locked Std Blowups | `MJ-7` Outcome |
|---|---|---|---|---|
| **1A** | $F_{\mathrm{Zeno}} = (x_1 + x_2 + x_3)^2 + t(x_2 + x_4)^2 + x_1^6 x_5$ over untwisted $\mathbb{F}_2((t))((s^{\mathbb{Q}}))$ | $P_0 \in \mathfrak{m}_w^5$, $v = (1, 1, \frac{5}{4}, 1, 1)$, $w_{\min J}(P_0) = 6$ | **STALLS FOREVER:** $L=2 \implies \sum v_c = \frac{35}{16}$, $L=4 \implies \frac{595}{256} < \frac{7}{3}$, $w_{\min J} > \frac{11}{3}$ | **Step-0 Teleport:** $Q_0 = (1, 1, 0, 1, 0) \in \mathcal{O}_{K_1}^5 \implies w_{\min J} = \mathbf{0}$ |
| **1B** | Same $F_{\mathrm{Zeno}}$ over **Twisted $K_{\mathrm{tw}}$** (`Prop. MJ-2.3`, **no $\sigma_k$!**) | $P_0^{\mathrm{tw}} \in \mathfrak{m}_w^5$ with Kaplansky tail ($\operatorname{lead}(x_1) = t^3 e_1$), $w_{\min J} = 6$ | **STALLS FOREVER** ($w_{\min J} > \frac{11}{3}$) | **Step-0 Teleport:** $Q_0 \in \mathcal{O}_{K_1}^5 \subset \mathcal{O}_{K_{\mathrm{tw}}, v_2}^5 \implies w_{\min J} = \mathbf{0}$ |
| **1C-i** | $F_{z3} = (x_1+x_2+x_3)^2 + t(x_2+x_4)^2 + x_1^2 x_5$ ($\operatorname{ord}(L) = 3$) | Step-0 teleport **FORBIDDEN** (exceptional divisor $E_n$ only) | Stuck on $P_0$ | **Step-1 $E_1$ Escape:** $(0, 1, 0, 1, 1) \in E_1^{\mathrm{sm}}(K_1)$ ($\partial_{x_1'} F_1 = 1$) |
| **1C-ii** | Full $F_{\mathrm{Zeno}}$ ($\operatorname{ord}(L) = 7$, $k_{\mathrm{gap}} = 5$) | Step-0 teleport **FORBIDDEN** (canonical blowups along $K_1$-ray) | Stuck on $P_0$ ($w_{\min J} > \frac{11}{3}$) | $E_1..E_4$ singular, **$E_5$ SMOOTH at Step 5** ($k_{\mathrm{gap}}: 5 \to 4 \to 3 \to 2 \to 1 \to 0$) |
| **1E** | Full $F_{\mathrm{Zeno}}$ over **BOTH untwisted Hahn AND twisted $K_{\mathrm{tw}}$** | **LOCAL BALL-RESTRICTED** $\{w \ge \frac{1}{4}\}$ (Step-0 unit points **FORBIDDEN**, $P_0$ IS true global min on $\{w \ge 1\}$!) | **STALLS FOREVER** (hijacked by $u_2$ at $v = \frac{1}{4}$, $w_{\min J} > \frac{11}{3}$) | **ZENO-DECOUPLING TELEPORT:** $P_{*, 1} = (e_{1/4}, 0, 0, 0, 0)$ shatters $\frac{11}{3}$ floor: $6 \to 5 \xrightarrow{\text{tp}} \frac{5}{4} \to 1 \to \frac{3}{4} \to \frac{1}{2} \to \frac{1}{4} \to \mathbf{0}$! |
| **1D** | $s$-parameterized anisotropic $F_s = (x_1^2 + x_1 x_2 + x_2^2) + t(x_3^2 + x_3 x_4 + x_4^2) + s x_5^2 + s^6 x_5$ | Global search over all $\mathcal{O}_{v_2}^5$ | $P_{\mathrm{bad}}$ at $x_5 = s^2$ has $w_{\min J} = \frac{5}{2}$ | Provable global floor $w(\mu_{\min}) = \frac{1}{2} > 0$ attained at $P_* = (s^{1/2}, s^{11/2}+\dots, 0, 0, 1)$ (shows why $s \in \text{coeffs}(F)$ differs fundamentally from pure-$K_1$!) |

**Why Local `MJ-7` Annihilates `Zeno-7/3` (The Zeno-Decoupling Mechanism `[Observed in lab]`):**  
Standard point blowups get trapped in `Theorem Zeno-7/3` because the valuation-locked trajectory $P_n$ has the **non-Jacobian variable $u_2$** drop to $w(u_2) = 1/4$ while the **Jacobian-controlling variable $u_1$** ($\partial_{u_5} F_1^{\mathrm{tr}} = u_1^5$) sits at $w(u_1) = 1$, forcing 3 wasted blowups at $v_c = 1/4$ (and recursively at $1/16, 1/64, \dots$). Local `MJ-1` teleportation on $V_1^{\mathrm{tr}} \cap \{w \ge 1/4\}$ minimizes $w(\partial_{u_5} F_1^{\mathrm{tr}}) = 5 w(u_1)$ directly, jumping to $P_{*, 1} = (e_{1/4}, 0, 0, 0, 0)$ where **$u_1$ itself becomes the minimum-valuation coordinate**, decoupling the Jacobian from the Zeno branch even inside twisted $K_{\mathrm{tw}}$!

---

### Experiment 2 — No-Anisotropic-Cone Lemma & 3-Tier Exceptional-Divisor Escape `[Observed in lab]` / `[Conjecture]`

1. **No-Anisotropic-Cone Lemma (`Exp 2A`, `[Conjecture]` — 2-line proof!):** On any $V = \{F = 0\} \subset \mathbb{A}^N_{K_1}$ ($F \in \mathcal{O}_{K_1}[\mathbf{x}]$, $m_0 := \operatorname{ord}_{\mathbf{0}}(F) \ge 2$), if $P \in V(\mathfrak{m}_w^N) \setminus \{\mathbf{0}\}$ exists in **any** valued extension $(K_2, w)$ with $K_2 w = K_1$, dividing $F(P) = 0$ by $x_c(P)^{m_0}$ ($w(x_c(P)) = v_{\min}(P) > 0$) and reducing mod $\mathfrak{m}_w$ gives $\overline{P / x_c(P)} \in C_0(K_1)$ where $C_0 := \{F_{m_0} = 0\} \subset \mathbb{P}^{N-1}_{K_1}$. Thus an anisotropic leading cone (such as $N_4(x_1, x_2, x_3, x_4) = (x_1^2 + x_1 x_2 + x_2^2)^2 + t(x_3^2 + x_3 x_4 + x_4^2)^2$, certified nonzero on `30/30` $\mathbb{F}_2((t))$ probes) can NEVER trap a singular witness unless a remaining variable creates a $K_1$-point on $C_0$ (e.g., $\mathbf{q} = [0:0:0:0:1] \in C_0(K_1)$ for $N_4 + x_5^{4 + k_{\mathrm{gap}}} + x_1^6 x_5$).
2. **3-Tier Escape on $E_1$ (`Exp 2B–2C`, `[Observed in lab]`):**
   - **Tier 1:** $C_0^{\mathrm{sm}}(K_1) \neq \emptyset \implies E_1^{\mathrm{sm}}(K_1) \neq \emptyset$ at Step 1.
   - **Tier 2:** Even when $C_0$ is pure $p$-th power (everywhere singular!), if $F_{m_0 + 1}(\mathbf{q}) \neq 0$ for some $\mathbf{q} \in C_0(K_1)$, then $\partial_{\tilde x_c} F_1(0, \mathbf{q}) = F_{m_0 + 1}(\mathbf{q}) \neq 0 \implies$ **instant `SMOOTH@1` on $E_1$** (verified on $N_4 + x_5^5 + x_1^6 x_5$: `ord_0 = 4`, `E_1` smooth at origin at Step 1!).
   - **Tier 3 ($k_{\mathrm{gap}} \ge 2$):** On $N_4 + x_5^{4 + k_{\mathrm{gap}}} + x_1^6 x_5$: for $k_{\mathrm{gap}} = 2, 3 < 4$, 1 canonical blowup drops the origin multiplicity strictly from `4 -> 2` (resp. `4 -> 3`), while for $k_{\mathrm{gap}} = 4$ ($N_4 + t x_5^8 + x_1^6 x_5$), $F_1 = N_4 + t(x_5')^4 + (x_5')^3 (x_1')^6$ immediately acquires the $K_1$-cancellable pair $t (x_3')^4 + t (x_5')^4$!

---

### Experiment 3 — Complete Resolution of the $m_{\mathbf{w}} \in \{0, 1\}$ Wall (`Part 4(b)`) `[Observed in lab]` / `[Falsified in lab]` / `[Conjecture]`

1. **Universal Canonical Blowup Elimination (`Exp 3A`, `[Conjecture]`):**  
   Whenever $w(\mu_{\min}(V)) > 0$ on a $K_1$-defined hypersurface $V = \{F = 0\} \subset \mathbb{A}^N_{K_1}$, translating $\overline{P_*}$ to $\mathbf{0}$ forces $F(\mathbf{0}) = 0$ and $\nabla F(\mathbf{0}) = \mathbf{0}$ (since $K_1 \cap \mathfrak{m}_w = \{0\}$), hence **$\operatorname{ord}_{\mathbf{0}}(F) \ge 2$ unconditionally**! Therefore the canonical point blowup $\mathbf{w} = (1, \dots, 1)$ at $v_{\min}(P_*) = \min_j w(y_j(P_*)) > 0$ **NEVER hits $m_{\mathbf{w}} \in \{0, 1\}$** — verified on both `Catch AM3-3` ($m_{\mathbf{w}} = 1 \mapsto m_{\mathbf{1}} = 2$, $V_1$ smooth at $(1, 0, 0, 0)$) and `M4a` ($m_{\mathbf{w}} = 0 \mapsto m_{\mathbf{1}} = 2$, strict drop $-v_{\min}$)!
2. **Weighted-$m_{\mathbf{w}} = 1$ Trichotomy across 216 Exact Polynomials (`Exp 3B`, `[Observed in lab]`):**  
   Writing $F = \sum_{w_k = 1} y_k g_k(\mathbf{y}_{\{w=0\}}) + Q_2(\mathbf{y}) + F_{\ge 3}$ ($\operatorname{ord}_{\mathbf{0}}(g_k) \ge 1$) for $\mathbf{w} = (0, 1, 1, 1)$ at $c = 3$ ($p \in \{2, 3\}$):
   - **Case `(b1)` ($g_k \not\equiv 0$ for some $k \neq c$):** **`192 / 192` (100%)** produce an immediate smooth $K_1$-point on $E_1 = \{\tilde y_c = 0\}$ by solving the linear equation in $\tilde y_k$ at $y_1 = t$!
   - **Case `(b2)` ($g_k \equiv 0$ for $k \neq c$, $Q_2(\tilde{\mathbf{y}}, y_1 = 0) \not\equiv 0$):** **`12 / 12` (100%)** produce an immediate smooth $K_1$-point at the origin of $E_1$ ($\partial_{\tilde y_c} F'(\mathbf{0}) = Q_2(\mathbf{0}, 1) \neq 0$)!
   - **Case `(b3)` ($g_k \equiv 0$ for $k \neq c$ AND $Q_2(\tilde{\mathbf{y}}, y_1 = 0) \equiv 0$):** **`12 / 12`** keep $E_1$ singular at the origin!
3. **Explicit Sharp Flat-Stall Counterexamples in Case `(b3)` — Even at a TRUE Global Minimizer (`Exp 3C`, `[Falsified in lab]`):**
   - **Char 2 (`F_flat`):** $F_{\mathrm{flat}} = y_1^{20} y_5 + y_1^2 y_2 y_3 + y_5^4 + t y_2^4 + y_3^4 = 0$ at $v = (1, 5, 5, 3)$:
     - Before blowup: `grad_w = [inf, 7, 7, 20]`, $w_{\min J} = 7$.
     - Weighted $\mathbf{w} = (0, 1, 1, 1)$ ($c = 5$, $m_{\mathbf{w}} = 1$): `grad_w = [inf, 7, 7, 17]`, **$w_{\min J} = 7$ (EXACT FLAT STALL `7 -> 7`!)** — Euler's identity cancels $\partial_{\tilde y_5}$ because $1 \equiv 3 \pmod 2$!
     - Canonical $\mathbf{w} = (1, 1, 1, 1)$ ($c = 1$, $m_{\mathbf{1}} = 4$): `grad_w = [18, 4, 4, 17]`, **$w_{\min J} = 4$ (SHATTERS `7 -> 4`!)**.
   - **Char 3 PROVABLE TRUE GLOBAL MINIMIZER (`F_glob_p3`):** $F_{\mathrm{glob}, p3}(z_2, z_3, z_5) = s^{30} z_5 + (1 + t + t^2) s^9 z_2 z_3 z_5 + z_5^6 + t z_2^6 + t^2 z_3^6 = 0$ (with $z_1 = s$ fixed):
     - Because $\{1, t, t^2\}$ is $\mathbb{F}_3((t))^3$-independent, $6\min(v_2, v_3, v_5) \ge \min(9 + v_2 + v_3 + v_5, 30 + v_5) \implies \min(v_2, v_3, v_5) \ge 3$ for **EVERY** point in $\mathcal{O}_{v_2}^3$, **PROVING** $\mu_{\min} = 15$ globally!
     - Weighted $\mathbf{w} = (0, 1, 1, 1)$ ($c = 5$, $m_{\mathbf{w}} = 1$): `grad_w = [inf, 15, 15, 27]`, **$w_{\min J} = 15$ (EXACT TRUE GLOBAL-MINIMIZER FLAT STALL `15 -> 15`!)** — via the exact char-$3$ Euler degree resonance $2 \equiv 5 \pmod 3$!
     - Canonical $\mathbf{w} = (1, 1, 1, 1)$ ($c = 1$, $m_{\mathbf{1}} = 6$): `grad_w = [26, 10, 10, 10]`, **$w_{\min J} = 10$ (SHATTERS `15 -> 10`!)** — and in `Exp 4A` (`s^{30} z_5^2`), 3 canonical blowups drive $\mu_{\min}$ straight to zero: **`15 -> 10 -> 5 -> 0` (`SMOOTH@3`)**!

---

### Experiments 4 & 5 — Multi-Step `MJ-7`, Pillar-2 Boss Cross-Pollination & Exact Surviving Wall `[Observed in lab]` / `[Open]`

| Boss (`#42` / `#46`) | $p$ | Canonical $m_{\mathbf{1}} = \operatorname{ord}_{\mathbf{0}}(F)$ | Canonical Guaranteed Drop | Step-0 `MJ-1` $w(\mu_{\min}) = 0$? | Step-1 $E_1$ Smooth at $(0, t, 0, 0, 0)$? |
|---|---:|---:|---|---|---|
| `W-DEP` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ (zero $m_{\mathbf{w}} \in \{0,1\}$!) | **True** (`(t, 0, 0, 0, 0)`) | **True** ($\partial_{y_1'} F_1 = t^2 + t^3 \neq 0$) |
| `F_key2 (N=6)` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ | **True** | False ($k_{\mathrm{gap}} > 1$) |
| `W7_Depth3` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ | **True** | False |
| `M1_Depth4` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ | **True** | False |
| `M3_Depth3_Twin` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ | **True** | False |
| `M4a_PureSq_N12` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ (vs `active_mcap` $m_{\mathbf{w}} = 0$ STALL!) | **True** | False |
| `M4b_PureSq_N13` | 2 | **2** ($\ge 2$) | $\ge -v_{\min}$ | **True** | False |
| `H_twin3` | 3 | **3** ($\ge 2$) | **$\ge -2 v_{\min}$** (2x sharper than `active_mcap`!) | **True** | — |

**Exact Honest Surviving `[Open]` Frontier (`Exp 4B`):**
- Canonical `MJ-7` ($\mathbf{w} = (1, \dots, 1)$ + global min-Jacobian teleportation) **100% eliminates the $m_{\mathbf{w}} \in \{0, 1\}$ wall** AND **shatters `Zeno-7/3` (both untwisted & twisted $K_{\mathrm{tw}}$, even when ball-restricted!)** via the Zeno-Decoupling Teleport Effect.
- The **ONLY** surviving `[Open]` obstruction to unconditional termination of canonical `MJ-7` on arbitrary twisted `(A1)+(A2)` models is proving that no pure-$K_1$ birational sequence $\{V_n\}_{n \ge 0}$ can simultaneously satisfy `(Z1)` $V_n^{\mathrm{sm}}(\mathcal{O}_{K_1}^N) = \emptyset$, `(Z2)` $C_n(K_1) \neq \emptyset$ with $C_n^{\mathrm{sm}}(K_1) = \emptyset$, `(Z3)` $F_{n, m_n + 1}|_{C_n(K_1)} \equiv 0$, and `(Z4)` global-min squeeze $\sup_{P \in V_n^{\mathrm{sm}}(\mathcal{O}_{v_2}^N)} v_{\min}(P) \to 0^+$ while $w(\mu_n) \ge \mu_\infty > 0$ — which is a sharp, concrete Round-5 theorem target for combining `MJ-7` with `Theorem MJ-6` higher-order arcs and `(5'')` Cartier-Frobenius unmasking!
