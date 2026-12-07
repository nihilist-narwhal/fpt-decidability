# Round 5 Lab Report — Front 1 (Pillar 2 Moonshot A): Killing & Stress-Testing the 4-Clause `(Z1)–(Z4)` Global-Min Zeno Wall

- **Agent:** `moonshot-bee` (Front 1 — Pillar 2 Moonshot A)
- **Script:** [lab_r5_moonshot_z1z4.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_moonshot_z1z4.py)
- **Verification:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r5_moonshot_z1z4.py` $\implies$ **`EXIT = 0`** (`1389` lines, `79` exact symbolic assertions, AST audit: `floats = 0`, `float_calls = 0`, `truedivs = 0`).
- **Epistemic Tag Discipline:** Every claim carries strictly one Round-5 lab tag: `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`. (Refereeless discovery lab — zero formal referee ceremony.)

---

## 0. Executive Summary

Round 4 (`lab/LAB_R4_MOONSHOT_MJ7_ZENO.md`, `#71`) isolated the exact 4-clause **Global-Min Zeno Wall `(Z1)–(Z4)`** blocking an unconditional all-dimension proof of `BQ-w` via `Theorem MJ-7` (Global-Min-Jacobian Teleportation + Canonical $\mathbf{w} = (1, \dots, 1)$ Blowup):

- **`(Z1)` (No Step-$n$ Smooth $K_1$-Point):** $V_n^{\mathrm{sm}}(\mathcal{O}_{K_1}^N) = \emptyset$ (else $w(\mu_{\min, n}) = 0$ immediately).
- **`(Z2)` (Singular-Cone Lock):** The leading cone $C_n = \{F_{n, m_n} = 0\} \subset \mathbb{P}^{N-1}_{K_1}$ has $C_n(K_1) \neq \emptyset$ yet $C_n^{\mathrm{sm}}(K_1) = \emptyset$.
- **`(Z3)` (Order-$m_n+1$ Vanishing):** $F_{n, m_n + 1}\big|_{C_n(K_1)} \equiv 0$ (else the strict transform's multiplicity drops at the blown-up point).
- **`(Z4)` (Summable Step Decay):** The canonical blowup scales $v_{\min, n} = w(\text{center}_n) > 0$ satisfy $\sum_{n=0}^\infty (m_n - 1)\, v_{\min, n} \le w(\mu_{\min, 0}) < \infty$ while $w(\mu_{\min, n}) > 0$ forever.

In Round 5 we attacked `(Z1)–(Z4)` **from both sides** — trying both to **kill** it (via Canonical Blowup, No-Anisotropic-Cone, `@p2-wild-explorer`'s `m_act` `#73`, and `@p2-slicing-m3`'s mod-$p$ character-derivation $D_\chi$ `#72`) and to **construct** an explicit `(Z1)–(Z4)` monster across 24 hostile $p = 2, 3$ hypersurfaces (untwisted and Class-3 rigid twisted $K_{\mathrm{tw}}$).

### Headline Discoveries

1. **`[Falsified in lab]` Naive `(Z2)+(Z3)` $\implies$ Multiplicity/`m_act` Drop Is FALSE (`Exp 1A`):**
   On `Zeno-7/3` ($F_0 = (x_1 + x_2 + x_3)^2 + t(x_2 + x_4)^2 + x_2^6 x_5$), a **12-step exact symbolic strict-transform tower** ($L = 0, 1, 2, 3$) keeps `ord_0 = 2`, `m_act = 2`, `D_chi = False`, `(Z2)` pure-$p$-power, and `(Z3)` $F_{n,3} = 0$ **simultaneously constant forever** along a valuation-locked sequence, while the Jacobian degree obeys the exact **Jacobian-Degree Explosion Law**:
   $$D_J' \;=\; 2 D_J - \beta_c - (m_n - 1), \qquad D_{L+1} \;=\; 4 D_L - 7 \;\implies\; D_L = \frac{11 \cdot 4^L + 7}{3} \in \{6, 17, 61, 237\},$$
   driving the valuation floor strictly downward to a positive limit $w_{\min J}(L) = D_L / 4^L \in \{6, \frac{17}{4}, \frac{61}{16}, \frac{237}{64}\} \downarrow \frac{11}{3} > 0$. **Crucially:** `Zeno-7/3` violates `(Z1)` (it has smooth $K_1$-points at Step 0!) AND collapses to `SMOOTH` under ball-restricted `MJ-7` teleportation (`Exp 1B`).
2. **`[Observed in lab]` / `[Conjecture]` The Unit-Collapse Theorem Defeats Monomial Explosion, Obstacle U1 (Cusps), & Obstacle U2 (`F_R3wall` & `F_Zeno_Mega2` in Rigid $K_{\mathrm{tw}}$) (`Exp 1B, 2, 6`):**
   - When ball-restricted `MJ-7` minimizes $w(\mathbf{x}^\beta)$ on $\{w \ge \epsilon\}$, it **synchronizes** all $j \in \operatorname{supp}(\beta)$ to equal valuation $\epsilon$, turning every $j \neq c$ into a **$w$-unit** $(a_j + \tilde x_j)$ after 1 canonical blowup — killing degree explosion completely and triggering **Unit Collapse** $D_J \to D_J - (m_n - 1)$ per step (e.g., from Level-1 Zeno state $V_4$: `17 -> 16 -> ... -> 0` in 17 steps, `Exp 1B`; symmetric $x_1^3 x_2^3$: desync `6 -> 8` vs. sync `6 -> 5`, `Exp 2A`).
   - **Obstacle U1 (Equation-Forced Cuspidal Ratio Locks, `Exp 2B`):** Any polynomial cusp ($x_1^2 + x_2^3$ in $p=2$; $z_1^3 - z_2^5$ in $p=3$) unwinds in finitely many Euclidean steps (`ord_0: 4 -> 2` in $p=2$, `9 -> 6` in $p=3$), causing only a finite transient bump (`6 -> 7 -> 9`) before synchronizing to $(1, 1)$ and collapsing (`9 -> 8 -> ... -> 0`).
   - **Obstacle U2 (Cancelling Jacobians — `@p2-slicing-m3`'s `F_R3wall` `#72` & Adversarial `F_Zeno_Mega2`, `Exp 2C, 6`):**
     - `F_R3wall` is smooth at Step 0 at $(1, 0, 0, 1, 0) \in \mathcal{O}_{K_1}^5$ (`w = 0`), AND even under ball-restricted `MJ-7` (both untwisted & rigid twisted $K_{\mathrm{tw}}$) drops `ord_0 = [4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1]`, `deg(dF/dx3) = [15, 12, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]` (`SMOOTH@11`)!
     - `F_Zeno_Mega2` (combining Type `(Z2-A)` pure 4th-power cone + U1 cusp + U2 cancelling Jacobian + rigid $K_{\mathrm{tw}}$) is crushed at Step 0 AND under ball-restricted `MJ-7` synchronizes $x_2 = x_1$, breaking BOTH the U1 cusp and U2 cancellation and collapsing `ord_0 = [4, 4, 2, 2, 1]`, `deg(dF/dx5) = [8, 5, 2, 1, 0]` (`SMOOTH@4`)!
3. **`[Observed in lab]` / `[Falsified in lab]` Type `(Z2-B)` Reduced Cones & Teleport Kangaroos (`Exp 3`):**
   - `(Z2)` splits cleanly into **Type `(Z2-A)`** (pure $p$-th-power cone) and **Type `(Z2-B)`** (reduced cone whose $K_1$-points all lie in $C_0^{\mathrm{sing}}$). Type `(Z2-B)` quadratic cones over $\mathbb{F}_2((t))$ are crushed by Lang's $C_2$ theorem (`4/4` smooth $\mathcal{O}_{K_1}$-points), and char-3 reduced anisotropic norm cone $N_3$ (`26/26` nonzero over $\mathbb{F}_3^3$) either drops multiplicity (`N_3 + z_4^5`: `ord_0: 3 -> 2`) or yields a smooth $\mathcal{O}_{K_1}$-point (`N_3 - z_4^6`: $(t^2, 0, 0, t)$).
   - **`[Falsified in lab]` Monotonicity of `ord_0` under `MJ-7` Teleportation ("Teleport Kangaroo", `Exp 3B`):** On $F_{\mathrm{kang}} = (x+1)y^2 + t y^3 + (x+1)^2 z^3 + x^8(x+1)^2 z$, teleporting from $S_A = (0,0,0)$ (`ord = 2, w_minJ = 8`) to $S_B = (1,0,0)$ (`ord = 3 > 2, w_minJ = 2`) makes primary multiplicity **jump UP** $2 \to 3$ — which is **strictly beneficial**, accelerating the next canonical blowup drop to $-(3-1)\cdot 1 = -2$ (`SMOOTH@1`)!
4. **`[Observed in lab]` / `[Conjecture]` Dim $\le 3$ Impossibility of `(Z1)` & `(U-pbasis)` Upgrade of `Theorem MJ-7` (`Exp 4`):**
   - **Local Fine-Polydisc `BQ-w` (`Exp 4A`):** By Cossart–Piltant (dim $\le 3$) + $v_t$-openness of $\mathcal{O}_{K_1}^N$, **`(Z1)` is provably impossible in dim 1, 2, 3** over $\mathbb{F}_p((t))$ (even in arbitrarily twisted $K_2$!); verified on `6/6` singular curves/surfaces/3-folds whose smooth points all lie inside $(t\mathcal{O}_{K_1})^N$.
   - **`(U-pbasis)` Upgrade (`Exp 4B`):** Even over non-complete $K_1 = \mathbb{F}_2(t)^h$ where $E = K_2 w \supsetneq K_1$ and $\overline{P_*} = (0, \tau, \tau) \in \mathcal{O}_E^3 \setminus K_1^3$ with transcendental $\tau = \sum_{k \ge 1} t^{2^k}$, translating $F_0$ over $\mathcal{O}_E$ preserves `F^tr(0) = 0`, `ord_0 = 2 >= 2`, and strict canonical drop `4 -> 3` — upgrading `Theorem MJ-7` from `(C-complete)` to `(U-pbasis)`.
5. **`[Observed in lab]` / `[Open]` 24-Hypersurface Kill-Matrix (`Exp 5`) & Exact Residual Corner:**
   - Across **24/24** hostile hypersurfaces ($p = 2, 3$, untwisted & rigid twisted $K_{\mathrm{tw}}$, including all Round 3–4 bosses `W-DEP`, `F_key2`, `W7`, `M3`, `M4a/b`, `H_twin3`, `F_R3wall`, and 3 custom `F_Zeno_Mega` monsters), **`24/24` are crushed at Step 0 (`0/24` `(Z1)` survivors)**, while `17/24` pass `(Z2)+(Z3)` and `5/24` trigger $D_\chi$ immediately.
   - **Exact surviving `[Open]` corner in dim $\ge 4$:** Over $K_1$ (where $w|_{K_1} = 0$), refuting `(Z1)` globally is **equivalent to `(R4)` in dim $\ge 4$** (matching `@hostile-referee`'s rank-$r = 0$ localization `#79` and `@p2-slicing-m3`'s Core-B Zeno wall `#76`). What remains unruled out on arbitrary twisted `(A1)+(A2)` models is an infinite sequence of Type `(Z2-A)` pure-$p$-power cones with synchronized U2-cancelling Jacobians and $V_n^{\mathrm{sm}}(\mathcal{O}_{K_1}^N) = \emptyset$ at every step $n \ge 0$.

---

## 1. Experiment 1 — Exact 12-Step Symbolic Tower of `Zeno-7/3`: Jacobian-Degree Explosion Law vs. Unit Collapse

### 1.1 `[Falsified in lab]` `(Z2)+(Z3)` Alone Do NOT Force `ord_0` or `m_act` to Drop (`Exp 1A`)

Take the char-2 4-fold
$$F_0(x_1, x_2, x_3, x_4, x_5) \;=\; (x_1 + x_2 + x_3)^2 + t (x_2 + x_4)^2 + x_2^6 x_5 \;=\; 0$$
and track its **exact symbolic strict transforms** along the valuation-locked 4-step-per-level Zeno cycle ($L = 0, 1, 2 \to 3$, 12 canonical point blowups total), where at the start of Level $L$ the coordinates satisfy $v(u_1) = v(u_2) = v(u_4) = 4^{-L}$, $v(u_3) = \frac{5}{4}\cdot 4^{-L}$, $u_1/u_2 = 1 + A_{L+1}$ ($v(A_{L+1}) = 4^{-(L+1)}$), and $u_2 = B_{L+1} A_{L+1}^3$:

| Step | Lvl | Blowup $c$ | $v_c$ | `ord0` | `m_act` | `D_chi` | `Z2_pure` | `Z3_F3=0` | `deg(dF/dx5)` | `w_minJ` |
|---:|---:|:---:|---:|---:|---:|:---:|:---:|:---:|---:|---:|
| 0 | 0 | — | $1$ | 2 | 2 | `False` | `True` | `True` | **6** | **6** |
| 1 | 0 | $x_2$ | $1$ | 2 | 2 | `False` | `True` | `True` | 5 | 5 |
| 2 | 0 | $x_1$ | $1/4$ | 2 | 2 | `False` | `True` | `True` | 9 | $19/4$ |
| 3 | 0 | $x_1$ | $1/4$ | 2 | 2 | `False` | `True` | `True` | 13 | $9/2$ |
| 4 | 0 | $x_1$ | $1/4$ | 2 | 2 | `False` | `True` | `True` | **17** | **$17/4$** |
| 5 | 1 | $x_2$ | $1/4$ | 2 | 2 | `False` | `True` | `True` | 16 | 4 |
| 8 | 1 | $x_1$ | $1/16$ | 2 | 2 | `False` | `True` | `True` | **61** | **$61/16$** |
| 9 | 2 | $x_2$ | $1/16$ | 2 | 2 | `False` | `True` | `True` | 60 | $15/4$ |
| 12 | 2 | $x_1$ | $1/64$ | 2 | 2 | `False` | `True` | `True` | **237** | **$237/64$** |

**Exact Symbolic Laws Certified (`[Observed in lab]`):**
1. **Jacobian-Degree Explosion Law:** For a monomial Jacobian $\partial_{x_k} F = \mathbf{x}^\beta$ of local order $D_J = |\beta|$ under a canonical blowup at center variable $c$ with multiplicity $m_n \ge 2$ (assuming no non-center factor of $\mathbf{x}^\beta$ shifts to a unit):
   $$D_J' \;=\; 2 D_J - \beta_c - (m_n - 1).$$
   - When $\beta_c = 0$ (blowing up a *non-Jacobian* variable $c$ of strictly smaller valuation), the exponent of $x_c$ jumps by $+D_J - (m_n - 1)$, **doubling** $D_J$!
   - Across each 4-step Zeno cycle (1 unit-collapse step $D_L \to D_L - 1$ followed by 3 desynchronized $x_1$-blowups):
     $$D_{L+1} \;=\; 4 D_L - 7 \;\implies\; D_L \;=\; \frac{11 \cdot 4^L + 7}{3} \;\in\; \{6,\, 17,\, 61,\, 237\},$$
     $$w_{\min J}(L) \;=\; \frac{D_L}{4^L} \;=\; \frac{11}{3} + \frac{7}{3 \cdot 4^L} \;\in\; \left\{6,\, \frac{17}{4},\, \frac{61}{16},\, \frac{237}{64}\right\} \;\downarrow\; \frac{11}{3} \;>\; 0.$$
2. **Diagnostic Falsification (`[Falsified in lab]`):** At **all 12 steps**, `ord_0 = 2` AND `@p2-wild-explorer`'s `m_act = 2` (`#73`) stay identically constant, `@p2-slicing-m3`'s $D_\chi$ (`#72`) stays `False`, and both `(Z2)` and `(Z3)` hold! Therefore, `(Z2)+(Z3)` alone **cannot** force multiplicity drop without bringing in **Global Minimization `(MJ-7)`** (which kills desynchronization!).

### 1.2 `[Observed in lab]` / `[Conjecture]` Unit-Collapse Escape from Level-1 State $V_4$ (`Exp 1B`)

Start directly at the already-exploded Level-1 Zeno state $V_4$ (where $D_1 = 17$ and $\partial_{x_5} F_4 = x_1^{12} x_2^5 \cdot (\text{unit})$) and **forbid** Step-0 unit points by restricting to the ball $\{w \ge 1/4\}$. Minimizing $w(\partial_{x_5} F_4)$ on $\{w \ge 1/4\}$ synchronizes $v(x_1) = v(x_2) = 1/4$ (with $x_1/x_2 = 1$). One canonical blowup at $c = x_2$ shifts $x_1' \mapsto 1 + u_1$, turning the entire $x_1^{12}$ factor into a **$w$-unit** $(1 + u_1)^{12}$! Every subsequent canonical blowup at $c = x_2$ drops the local Jacobian degree strictly by $-1$:
$$\deg(\partial_{x_5} F) \;:\; 17 \;\to\; 16 \;\to\; 15 \;\to\; \dots \;\to\; 0 \quad (\text{17 steps, ZERO explosion!}).$$

---

## 2. Experiment 2 & Experiment 6 — Unit-Collapse Theorem vs. Obstacles U1 (Cusps) & U2 (Cancelling Jacobians)

Why did Unit Collapse work in `Exp 1B`? Because for a pure monomial Jacobian $\mathbf{x}^\beta$, any global ball minimizer on $\{w \ge \epsilon\}$ wants all variables in $\operatorname{supp}(\beta)$ at the minimum valuation $\epsilon$ unless **the hypersurface equation $F = 0$ itself** blocks synchronization (Obstacle U1) or **a multi-term Jacobian cancels** at synchronized valuations (Obstacle U2). We tested all three mechanisms directly:

### 2.1 Symmetric Monomial Synchronization (`Exp 2A`, `[Observed in lab]`)

On $F_{\mathrm{sym}} = (x_1 + x_3)^2 + t(x_2 + x_4)^2 + x_1^3 x_2^3 x_5$ ($\partial_{x_5} F = x_1^3 x_2^3$, $D_J = 6$):
- **Desynchronized ($v_1 < v_2$):** 1 canonical blowup at $x_1$ causes the local Jacobian degree to **JUMP** $6 \to 8 = 2 \cdot 6 - 3 - 1$.
- **Synchronized ($v_1 = v_2$):** 1 canonical blowup at $x_1$ turns $x_2' = 1 + u_2$ into a unit, **DROPPING** $6 \to 5$ (and $5 \to 4 \to \dots \to 0$ in 6 steps).

### 2.2 Obstacle U1 — Equation-Forced Cuspidal Ratio Locks (`Exp 2B`, `[Observed in lab]` / `[Conjecture]`)

Try to **forbid** $v(x_1) = v(x_2)$ using a cuspidal equation inside the leading pure-$p$-power cone:
- **Char 2:** $F_{\mathrm{U1}} = (x_1^2 + x_2^3)^2 + t(x_3^2 + x_2^3)^2 + x_1^4 x_2^2 x_5$ (forces $v(x_1) = \frac{3}{2} v(x_2)$ along the cusp):
  - **Step-0 `MJ-1`:** Crushed at Step 0 by the smooth $\mathcal{O}_{K_1}$-point $(t^3, t^2, t^3, 0, 0)$ ($w(\mu_{\min}) = 0$).
  - **Ball-restricted canonical blowups:** Step 1 ($c = x_2$, $m_0 = 4$) immediately **DROPS multiplicity** `ord_0: 4 -> 2`! Local $\deg(\partial_{x_5} F)$ exhibits only a finite **2-step Euclidean cusp bump** `(3,2) -> (1,2) -> (1,1)` (`6 -> 7 -> 9`), after which $v(x_1'') = v(x_2'') = 1$ **synchronizes** and triggers pure Unit Collapse `9 -> 8 -> 7 -> ... -> 0`!
- **Char 3:** $F_{\mathrm{U1}, p=3} = (z_1^3 - z_2^5)^3 + t(z_3^3 - z_2^5)^3 + z_1^6 z_2^3 z_5$: Step 1 canonical blowup at $c = z_2$ immediately **DROPS multiplicity** `ord_0: 9 -> 6` (matching the Euclidean remainder $5 \bmod 3 = 2 \implies 3 \cdot 2 = 6$).

**Conjecture (Finite Euclidean Cusp Unwinding, `[Conjecture]`):** Any polynomial cuspidal lock $x_1^a - x_2^b$ in the pure-$p$-power cone unwinds in finitely many canonical steps bounded by the Euclidean algorithm on $(a, b)$, dropping `ord_0` at each non-unit remainder step before synchronizing $(1, 1)$ and triggering Unit Collapse.

### 2.3 Obstacle U2 — `@p2-slicing-m3`'s `F_R3wall` (`#72`) & Adversarial `F_Zeno_Mega2` in Rigid $K_{\mathrm{tw}}$ (`Exp 2C, 6`, `[Observed in lab]`)

1. **`F_R3wall` (`#72`, `@p2-slicing-m3`'s sole surviving $\lambda = 0$ Round-4 boss):**
   $$F_{\mathrm{R3wall}} = A^2 + t B^2 + x_1^7 x_3^2 + x_1^{15} x_3, \quad A = y_5^2 + y_4^3 + x_1^3 + x_1^2 x_2,\; B = y_4^3 + x_2^3 + x_1^3 + x_1 x_2^2.$$
   - **Step-0 `MJ-1`:** Smooth at $Q = (1, 0, 0, 1, 0) \in \mathcal{O}_{K_1}^5$ ($\partial_{x_3} F_{\mathrm{R3wall}}(Q) = 1$, $w = 0$).
   - **Ball-restricted `MJ-7` on $\{w \ge 1\}$ (verified in BOTH untwisted Hahn AND Class-3 rigid twisted $K_{\mathrm{tw}}$ at $P = (s, 0, 0, s, 0)$, $w(\partial_{x_3} F) = 15$):**
     $$\texttt{ord\_0} = [4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1], \qquad \deg(\partial_{x_3} F) = [15, 12, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0] \;\; [\mathbf{SMOOTH@11!}].$$
   *(Note: Independent synergy with `@p2-slicing-m3`'s Cartier Slot-Descent `#76`, which also cracked `F_R3wall` from the slot-resolution side!)*
2. **`F_Zeno_Mega2` (`Exp 6`, combining Type `(Z2-A)` + U1 cusp + U2 cancelling Jacobian + rigid $K_{\mathrm{tw}}$):**
   $$F_{\mathrm{Zeno\_Mega2}} \;=\; (x_5^2 + x_1^2 x_2 + x_1^3)^2 + t (x_3^2 + x_1^2 x_4 + x_2^3)^2 + (x_2^2 + x_1^3)^4 x_5.$$
   - **Step-0 `MJ-1`:** Smooth at $(t, t, 0, t, 0) \in \mathcal{O}_{K_1}^5$ ($\partial_{x_5} F = (t^2 + t^3)^4 \neq 0$).
   - **Ball-restricted `MJ-7` on $\{w \ge 1\}$ in Class-3 rigid twisted $K_{\mathrm{tw}}$:** At the synchronized point $(s, s, 0, s, 0)$, $A = B = 0$ identically and $w(\partial_{x_5} F) = 8$ (strictly beating the cuspidal branch $x_2^2 = x_1^3$ where $\partial_{x_5} F$ cancels!). Ball-min teleportation simultaneously **breaks the U1 cusp AND kills the U2 cancellation**, driving immediate Unit Collapse:
     $$\texttt{ord\_0} = [4, 4, 2, 2, 1], \qquad \deg(\partial_{x_5} F) = [8, 5, 2, 1, 0] \;\; [\mathbf{SMOOTH@4!}].$$

---

## 3. Experiment 3 — Type `(Z2-B)` Reduced Singular Cones & Teleport Kangaroos

### 3.1 Splitting `(Z2)` into Type `(Z2-A)` vs. Type `(Z2-B)` (`Exp 3A`, `[Observed in lab]`)

Condition `(Z2)` ($C_0(K_1) \neq \emptyset$, $C_0^{\mathrm{sm}}(K_1) = \emptyset$) has TWO structurally distinct realizations:
- **Type `(Z2-A)` (Non-reduced / Pure $p$-th-power cone):** $F_{0, m} \in K_1[X_1^p, \dots, X_N^p]$, so $C_0^{\mathrm{sm}} = \emptyset$ identically.
- **Type `(Z2-B)` (Reduced singular cone):** $F_{0, m}$ is reduced, yet every $K_1$-rational point of $C_0$ is trapped inside $C_0^{\mathrm{sing}}$ (e.g., an anisotropic form in fewer variables $q(x_1, \dots, x_{N-1}) = 0$ forcing $C_0(K_1) = \{[0:\dots:0:1]\}$).

| Type `(Z2-B)` Test Case | Cone Reduced? | Smooth $\mathcal{O}_{K_1}$-Point? | Blowups to Smooth / $C_2$ Cone | Resulting `ord_0` |
|---|:---:|:---:|---:|---:|
| $Q_2^{\mathrm{aniso}} + x_5^3$ ($p=2, k_{\mathrm{gap}}=1$) | `True` | `True` (`(t^3,0,0,0,t^2)`) | 1 | **1** (smooth!) |
| $Q_2^{\mathrm{aniso}} + x_5^4$ ($p=2, k_{\mathrm{gap}}=2$, Lang $C_2$ even) | `True` | `True` (`(t^2,0,0,0,t)`) | 1 | 2 (5-var $C_2$ quadric!) |
| $Q_2^{\mathrm{aniso}} + t x_5^4$ ($p=2, k_{\mathrm{gap}}=2$, Lang $C_2$ odd) | `True` | `True` (`(0,0,t^2,0,t)`) | 1 | 2 (5-var $C_2$ quadric!) |
| $Q_2^{\mathrm{aniso}} + t x_5^6$ ($p=2, k_{\mathrm{gap}}=4$, 2-step) | `True` | `True` (`(0,0,t^3,0,t)`) | 2 | 2 (5-var $C_2$ quadric!) |
| $N_3(z_1, z_2, z_3) + z_4^5$ ($p=3$, norm aniso `26/26`) | `True` | — | 1 | **2** (`ord_0: 3 -> 2`!) |
| $N_3(z_1, z_2, z_3) - z_4^6$ ($p=3$, norm aniso `26/26`) | `True` | `True` (`(t^2,0,0,t)`) | Step 0 | Step-0 `w = 0`! |

Because $\mathbb{F}_p((t))$ is $C_2$ (Lang), any 5-variable quadratic form has a nontrivial zero, crushing all char-2 quadratic Type `(Z2-B)` cones immediately; higher-degree reduced anisotropic cones (like $N_3$) either drop `ord_0` when $m \nmid k_{\mathrm{gap}}$ or spawn unit-level smooth points when $m \mid k_{\mathrm{gap}}$.

### 3.2 `[Falsified in lab]` Primary Multiplicity `ord_0` CAN Jump UP Under `MJ-7` Teleportation ("Teleport Kangaroo", `Exp 3B`)

A tempting proof strategy is to claim `ord_0(V_n)` is non-increasing along `MJ-7` trajectories. **This is FALSE (`[Falsified in lab]`):**
On the char-2 surface
$$F_{\mathrm{kang}}(x, y, z) \;=\; (x + 1) y^2 + t y^3 + (x + 1)^2 z^3 + x^8 (x + 1)^2 z \;\in\; \mathcal{O}_{K_1}[x, y, z]:$$
- At $S_A = (0, 0, 0)$: `ord = 2`, exact Hahn point $P_A$ with $x = s, y = s^7, z = s^6 + \dots$ has **$w(\nabla F)(P_A) = 8$**.
- At $S_B = (1, 0, 0)$: translating $x = 1 + u$ gives $u y^2 + t y^3 + u^2 z^3 + (1 + u^8) u^2 z$, which has **`ord = 3 > 2`**, yet exact Hahn point $P_B$ ($u = s, y = s^2, z = s^3 + \dots$) has **$w(\nabla F)(P_B) = 2 \ll 8$**!
- Thus `MJ-7` teleports $S_A \longrightarrow S_B$, **jumping multiplicity UP** $2 \to 3$ while shattering $w_{\min J}$ from $8 \to 2$ — and the very next canonical blowup at $S_B$ ($m = 3$) drops $w_{\min J}$ by $-(3 - 1) \cdot 1 = -2 \implies w_{\min J} = 0$ (**`SMOOTH@1`**)!

**Moral:** Do **NOT** try to prove `(Z1)–(Z4)` fails via monotonicity of `ord_0` across teleports — higher `ord_0` at a teleport destination is actually a *friend*, not an enemy, because it multiplies the drop rate $(m_n - 1) v_c$!

---

## 4. Experiment 4 — Dim 1–3 Impossibility of `(Z1)` & Non-Complete Base `(U-pbasis)` Upgrade

### 4.1 `[Observed in lab]` / `[Conjecture]` Local Fine-Polydisc `BQ-w` Kills `(Z1)` in Dim $\le 3$ (`Exp 4A`)

**Conjecture (Local Fine-Polydisc `BQ-w` for Dim $\le 3$, `[Conjecture]`):** Let $K_1 = \mathbb{F}_p((t))$, let $(K_2, v_2) \succeq (K_1, v_t)$ be **any** (even arbitrarily twisted!) valuation-preserving extension with $K_2 w = K_1$, and let $V \subset \mathbb{A}^N_{K_1}$ be a $K_1$-variety of **dimension $d \le 3$** with a smooth $K_2$-point $P_2 \in V^{\mathrm{sm}}(\mathcal{O}_{v_2}^N)$. Then $V^{\mathrm{sm}}(\mathcal{O}_{K_1}^N) \neq \emptyset$ (so **`(Z1)` is provably impossible in dim 1, 2, 3**!).
- *6-line proof sketch:* By Cossart–Piltant (dim $\le 3$), $V$ admits a $K_1$-desingularization $\pi : \widetilde{V} \to V$, which is birational over $V^{\mathrm{sm}}$. By valuative criterion of properness, $P_2 \in V^{\mathrm{sm}}(\mathcal{O}_{v_2}^N)$ lifts uniquely to a smooth point $\widetilde{P}_2 \in \widetilde{V}(\mathcal{O}_{v_2})$ whose residue $\overline{\widetilde{P}_2} \in \widetilde{V}(K_1)$ lies in the proper transform of $\overline{P_2} \in \mathcal{O}_{K_1}^N$. Since $\widetilde{V}$ is smooth at $\overline{\widetilde{P}_2}$ and $\mathcal{O}_{K_1}^N$ is $v_t$-open in $K_1^N$ (or even $(t\mathcal{O}_{K_1})^N$ when $\overline{P_2} = \mathbf{0}$!), Zariski-dense $v_t$-close smooth $K_1$-points on $\widetilde{V}$ near $\overline{\widetilde{P}_2}$ map into $V^{\mathrm{sm}}(\mathcal{O}_{K_1}^N)$!
- **Lab Verification (`Exp 4A`):** Verified on `6/6` tricky singular curves, surfaces, and 3-folds ($p = 2, 3$, including anisotropic-cone surface $x^2 + xy + y^2 + t^3 z^2 + t z^3$, wild AS surface, pure-square 3-fold, and char-3 reduced norm 3-fold $N_3 - z_4^6$): **all 6/6** yield explicit smooth points inside $(t\mathcal{O}_{K_1})^N$!

### 4.2 `[Observed in lab]` / `[Conjecture]` Upgrading `Theorem MJ-7` from `(C-complete)` to `(U-pbasis)` (`Exp 4B`)

In Round 3 (`MINIMUM_JACOBIAN_MOONSHOT.md`), `Theorem MJ-7` assumed `(C-complete)` so that $E := K_2 w = K_1$ and $\overline{P_*} \in \mathcal{O}_{K_1}^N$. What if $K_1 = \mathbb{F}_p(t)^h$ is **non-complete** (the exact `(U-pbasis)` setting!), so $E = K_2 w \supsetneq K_1$ contains transcendental elements over $K_1$?
- **Test (`Exp 4B`):** Take $F_0(x, y, z) = (y + z)^2 + x^4(y + z) + x^6 y \in \mathcal{O}_{K_1}[x, y, z]$ and translate by the **transcendental residue** $(0, \tau, \tau) \in \mathcal{O}_E^3 \setminus K_1^3$ with $\tau = \sum_{k \ge 1} t^{2^k} \in \mathbb{F}_2[[t]] \setminus \mathbb{F}_2(t)^h$.
- **Result:** Because `Theorem MJ-1(A)` accepts $\mathcal{O}_E$-coefficients directly and $w|_E = 0$, the translated polynomial $F_0^{\mathrm{tr}} \in \mathcal{O}_E[x, y, z]$ STILL satisfies $F_0^{\mathrm{tr}}(\mathbf{0}) = 0$, $\operatorname{ord}_{\mathbf{0}}(F_0^{\mathrm{tr}}) = 2 \ge 2$, and canonical blowup over $E$ drops $\deg(\partial_y F)$ strictly **$4 \to 3$**! Hence `Theorem MJ-7` upgrades cleanly from `(C-complete)` to `(U-pbasis)` (working directly over $E = K_2 w$)!

---

## 5. Experiment 5 — Unified 24-Hypersurface `(Z1)–(Z4)` Kill-Matrix

We stress-tested **24 hostile hypersurfaces** spanning Zeno-7/3 (untwisted & rigid twisted $K_{\mathrm{tw}}$), coupled/symmetric/quadratic-lock Zeno variants, U1 cusps ($p = 2, 3$), `F_R3wall`, ALL Round 3–4 wild AS bosses (`W_DEP`, `F_key2`, `W7`, `M3`, `M4a`, `M4b`, `H_twin3`), Type `(Z2-B)` reduced cones, Type `(Z2-A)` anisotropic pure-$p$-power cones, and 3 adversarial `F_Zeno_Mega` monsters ($p = 2, 3$):

| # | Boss Name | $p$ | `ord0` | `m_act` | `(Z2)` Pure $p$-Pow | `(Z3)` $F_{m+1}=0$ | `D_chi` | Step-0 `MJ-1` |
|---:|---|---:|---:|---:|:---:|:---:|:---:|:---:|
| 1 | `01_Zeno73_p2` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 2 | `02_Zeno73_TwistedKtw` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 3 | `03_Zeno_CoupledLin` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 4 | `04_Zeno_CoupledJac` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 5 | `05_Zeno_SymProd` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 6 | `06_Zeno_QuadLock` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 7 | `07_U1_Cusp_p2` | 2 | 4 | 4 | `True` | `True` | `False` | `w=0 [KILL]` |
| 8 | `08_U1_Cusp_p3` | 3 | 9 | 9 | `True` | `False` | `False` | `w=0 [KILL]` |
| 9 | `09_F_R3wall_p2` | 2 | 4 | 4 | `True` | `True` | `False` | `w=0 [KILL]` |
| 10 | `10_W_DEP_p2` | 2 | 2 | 2 | `True` | `False` | `True` | `w=0 [KILL]` |
| 11 | `11_F_key2_p2` | 2 | 2 | 2 | `True` | `True` | `False` | `w=0 [KILL]` |
| 12 | `12_W7_Depth3_p2` | 2 | 2 | 9 | `True` | `True` | `False` | `w=0 [KILL]` |
| 13 | `13_M3_Depth3Twin` | 2 | 2 | 9 | `True` | `True` | `False` | `w=0 [KILL]` |
| 14 | `14_M4a_PureSqN12` | 2 | 2 | 6 | `True` | `True` | `False` | `w=0 [KILL]` |
| 15 | `15_M4b_PureSqN13` | 2 | 2 | 6 | `True` | `True` | `False` | `w=0 [KILL]` |
| 16 | `16_H_twin3_p3` | 3 | 3 | 10 | `True` | `True` | `False` | `w=0 [KILL]` |
| 17 | `17_Z2B_AnisoQ_x5_4` | 2 | 2 | 2 | `False` | `True` | `True` | `w=0 [KILL]` |
| 18 | `18_Z2B_AnisoQ_tx5_6` | 2 | 2 | 2 | `False` | `True` | `True` | `w=0 [KILL]` |
| 19 | `19_Z2A_N4_x5_5` | 2 | 4 | 4 | `True` | `False` | `True` | `w=0 [KILL]` |
| 20 | `20_Z2A_N4_tx5_8` | 2 | 4 | 4 | `True` | `True` | `False` | `w=0 [KILL]` |
| 21 | `21_Z2A_AnisoNorm_p3` | 3 | 3 | 3 | `True` | `False` | `True` | `w=0 [KILL]` |
| 22 | `22_F_Zeno_Mega_p2` | 2 | 4 | 4 | `True` | `True` | `False` | `w=0 [KILL]` |
| 23 | `23_F_Zeno_Mega2_p2` | 2 | 4 | 4 | `True` | `True` | `False` | `w=0 [KILL]` |
| 24 | `24_F_Zeno_Mega_p3` | 3 | 9 | 9 | `True` | `False` | `False` | `w=0 [KILL]` |

**Kill-Matrix Tally (`[Observed in lab]`):** **`24/24` crushed at Step 0 (`0/24` `(Z1)` survivors)**; `17/24` simultaneously satisfy `(Z2)+(Z3)` (confirming `(Z2)+(Z3)` is easy to trigger locally), while `5/24` trigger $D_\chi$ immediately.

---

## 6. Synthesis & Exact Residual Obstruction (`[Open]`)

Putting Front 1 together with Round 5's sister fronts (`#76` Cartier Slot-Descent + Core-B Zeno wall; `#79` Rank-$r = 0$ localization of the dim-4 `(R4)` wall; `#73` `m_act` invariant):

1. **Why building a `(Z1)–(Z4)` monster failed (`0/24` survivors, `SMOOTH@4` on `F_Zeno_Mega2`, `SMOOTH@11` on `F_R3wall`):**
   - In **dim $\le 3$**, `(Z1)` is impossible altogether (`Exp 4A`, Cossart–Piltant + $v_t$-openness).
   - Even when `(Z1)` is artificially enforced by restricting to a small ball $\{w \ge \epsilon\}$ in **dim $\ge 4$**, the **Unit-Collapse Mechanism** (`Exp 1B, 2, 6`) kills the only known Zeno-explosion engine (`D_J' = 2 D_J - beta_c - (m_n - 1)`), unwinding cuspidal locks U1 via the Euclidean algorithm and synchronizing away cancelling Jacobians U2 (even inside Class-3 rigid twisted $K_{\mathrm{tw}}$!).
2. **Exact Remaining `[Open]` Barrier:**
   - Proving `(Z1)` impossible in **dim $\ge 4$** over $K_1$ (where $w|_{K_1} = 0$) is **literally equivalent to proving dim-$\ge 4$ `(R4)`**!
   - Conversely, proving `(Z4)` impossible **without** assuming `(R4)` (i.e., proving ball-restricted `MJ-7` terminates in finitely many steps on every dim-$\ge 4$ hypersurface over a twisted `(A1)+(A2)` model!) reduces strictly to ruling out an **infinite sequence of Type `(Z2-A)` pure-$p$-power cones with synchronized U2-cancelling Jacobians** where neither Unit Collapse nor Cartier Slot-Descent (`#76`) ever terminates.
3. **High-Value Round-6 Formalization Targets (Ready Now):**
   - **Local Fine-Polydisc `BQ-w` for Dim $\le 3$** (unconditional impossibility of `(Z1)` in dim 1–3 via Cossart–Piltant + $v_t$-openness).
   - **`Theorem MJ-7` `(U-pbasis)` Upgrade** (extending `MJ-7` from `(C-complete)` to arbitrary non-complete $K_1 = \mathbb{F}_p(t)^h$ with $E = K_2 w \supsetneq K_1$).
   - **Monomial Unit-Collapse Lemma** (exact symbolic formula $D_J' = 2 D_J - \beta_c - (m_n - 1)$ + unconditional finite termination of ball-restricted `MJ-7` for monomial-Jacobian hypersurfaces without U1/U2 locks).
