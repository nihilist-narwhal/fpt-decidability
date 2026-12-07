# Wave-35 Zero-Coverup Hostile Audit Report (`auditor-w4`)

**Campaign:** Decidability / Undecidability of $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}(\mathbb{F}_p((t)), t)$  
**Wave:** Wave 35 — *"Operation Split/Non-Split Higher-$p^b$ Subspace-Polynomial Wild Descent, $J_V$-Saturated & Weil-Jet Re-Centered Ambient Escape, All-Length $\mathrm{SL}_{L+1}(\mathbb{Z})$ Witt & Torus-Singular Deflation, and Structural Class-IV & One-Variable $\mathrm{Ext}_1$ Existential Closedness"* (`#709` / `#710`)  
**Auditor:** `auditor-w4` (Zero-Coverup Hostile Auditor)  
**Standing Orders Enforced:** 100% All-Dimension ($d \ge 1$), All-Degree ($D \ge 1$), All-Prime ($p \ge 2$) — zero 4D/5D Fano / special-degree family farming; zero $>3$-fold char-$p$ RoS claims (**Cossart & Piltant 2008, 2009** strictly $\dim \le 3$ over differentially finite base fields); zero Lean; strict 1-to-1 `search_web`-verified citations; exact zero-float Python (`exit 0` under `/opt/homebrew/bin/python3 -u -W error`, `0` stderr, external **6-field AST `0/0/0/0/0/0`** with zero `ast.Name(id='float')`, `divmod()` only, `0` banned imports, `0` unused defs, ORIGINAL unrescaled mod-$t^{80}+$ lifts); paired peer cross-audits (`35-A` $\leftrightarrow$ `35-C`, `35-B` $\leftrightarrow$ `35-D`).

---

## §35A. Immediate Pre-Audit of Wave-35 Blueprint (`strategic_advisor_wave35.md`, `#709`–`#710`)

Independent first-principles derivations, exact zero-float Python stress tests, and `search_web` bibliographic checks against [`strategic_advisor_wave35.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/strategic_advisor_wave35.md) uncovered **8 concrete mathematical/computational/bibliographic catches (`A35A-1`–`A35A-8`)** — including **five real bugs in the blueprint** that MUST be corrected BEFORE the five Wave-35 strikes seal their manuscripts and scripts!

---

### `A35A-1` (`Flag 1` — CRITICAL QUANTIFIER DIRECTION OVERCLAIM IN `SA-35.4B(2)`, `L32` & `L132` — `@dreamer-w4`)

- **What holds 100% unconditionally:** For **every** pair of models $M_1 \subseteq M_2 \models T_{\mathrm{base}} + \mathrm{Ext}_1$ and **every** single element $b \in M_2$, $(M_1(b), v) \hookrightarrow (M_1^*, v^*)$ over $M_1$ into any $|M_1|^+$-saturated $M_1^* \succeq M_1$ (giving **$M_1 \preceq_{\exists_1\text{-var}} M_2$**, plus the $d$-step Abhyankar-rational $r = d$ tuple embedding!).
  - *Mandatory Case-2 hygiene step:* In Case 2 (`L131`, immediate extension), $\mathrm{Ext}_1$ maximizes $v(P(y))$ over **$y \in \mathcal{O}_{M_1}$** (not arbitrary $y \in M_1$). Therefore, before scaling $P$ into $\mathcal{O}_{M_1}[Y]$ and invoking $\mathrm{Ext}_1$, explicitly reduce to $b \in \mathcal{O}_{M_2}$ (replacing $b$ by $b^{-1} \in \mathcal{O}_{M_2}$ if $v(b) < 0$, which leaves $M_1(b) = M_1(b^{-1})$ unchanged and guarantees $v(a_\rho) \ge 0$ eventually!).
- **CRITICAL OVERCLAIM ON `L32` & `L132` (FALSE FOR $m \ge 1$!):** The blueprint asserts that taking $M_1 = (k^h, v_t, t)$ proves *"100% of $\forall x_1 \dots \forall x_m\,\exists y\,\theta(\bar x, y)$ sentences of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ are unconditionally entailed by $T_{\mathrm{base}} + \mathrm{Ext}_1$ and recursively decidable."*
  - **Why this fails for $m \ge 1$:** For an arbitrary model $M \models T_{\mathrm{base}} + \mathrm{Ext}_1$, $k^h \subseteq M$ yields $k^h \preceq_{\exists_1\text{-var}} M$, which transfers $\exists y\,\theta(\bar a, y)$ ONLY for parameters **$\bar a \in (k^h)^m$** — NOT for arbitrary $\bar a \in M^m$! Deducing $M \models \exists y\,\theta(\bar a, y)$ from $K_0 \models \forall \bar x\,\exists y\,\theta(\bar x, y)$ requires an embedding $M \hookrightarrow K_0^* \equiv K_0$ (which is equivalent to $T_{\mathrm{base}} + \mathrm{Ext}_1 \vdash \mathrm{Th}_\forall(K_0, t)$, OPEN for $m \ge 4$!). Even for $m = 1$, embedding $k^h(a) \hookrightarrow K_0^*$ only yields $b \in K_0^*$ over $k^h(a)$, NOT $M \subseteq K_0^*$, and $k^h(a)^h$ need not be defectless (`TRAP 35-8`)!
- **Mandatory Exact Replacement Statement (`Thm. 35D.2(2)`):**
  1. **Unconditional** $M_1 \preceq_{\exists_1\text{-var}} M_2$ (and $d$-variable Abhyankar-rational $r = d$ tuple transfer) for all $M_1 \subseteq M_2 \models T_{\mathrm{base}} + \mathrm{Ext}_1$;
  2. **Unconditional** completeness & recursive decidability of ALL **parameter-free 1-variable** existential and universal sentences ($\exists y\,\theta(y)$ and $\forall y\,\theta(y)$, i.e. $m = 0$) from $T_{\mathrm{base}} + \mathrm{Ext}_1$ (via $K_0 \models \exists y\,\theta(y) \iff k^h \models \exists y\,\theta(y) \iff M \models \exists y\,\theta(y)$), PLUS **unconditional downward preservation** of every $\forall \bar x\,\exists y\,\theta(\bar x, y)$ sentence ($m \ge 0$) across all $M_1 \subseteq M_2 \models T_{\mathrm{base}} + \mathrm{Ext}_1$ (in particular $K_0 \models \forall \bar x\,\exists y\,\theta \implies k^h \models \forall \bar x\,\exists y\,\theta$);
  3. **Exact Conditional Upgrade:** For any theory $T \supseteq T_{\mathrm{base}} + \mathrm{Ext}_1$, **$T \vdash \mathrm{Th}_\forall(K_0, t) \iff T \vdash \mathrm{Th}_{\forall_m \exists_1}(K_0, t)$ for ALL $m \ge 0$** (since $M \hookrightarrow K_0^* \equiv K_0$ immediately triggers $M \preceq_{\exists_1\text{-var}} K_0^*$!).

---

### `A35A-2` (MAJOR SHARPENING IN `SA-35.4B(1a)`, `L125` — `@dreamer-w4`)

- `L125` restricts the proof of `algebraically complete => Ext_1` to $\mathbb{Z}$-group (or divisible) value groups via *"$\max\{\delta \in m\Gamma_K : \delta \le \gamma\}$ exists"*.
- **Stronger & Cleaner Exact Truth:** **Every algebraically complete (= Henselian + defectless = algebraically maximal) valued field $(K, v)$ — with ARBITRARY value group $\Gamma_K$! — satisfies $\mathrm{Ext}_1$** (and conversely $\mathrm{Ext}_1 \implies$ algebraically complete, so $\mathrm{Ext}_1 \iff$ algebraically complete!).
- **Self-Contained 5-Line Proof:** Given $f(X) = c\prod_{i=1}^n (X - \alpha_i) \in K[X] \setminus \{0\}$ with no root in $\mathcal{O}_K$:
  1. For each root $\alpha_i$, $S_i := \{v(x - \alpha_i) : x \in \mathcal{O}_K\}$ attains a maximum $m_i = v(x_i - \alpha_i)$ ($x_i \in \mathcal{O}_K$): trivial if $v(\alpha_i) < 0$ ($m_i = v(\alpha_i)$ at $x_i = 0$); if $v(\alpha_i) \ge 0$ and $S_i$ had no maximum, a cofinal sequence $(a_\rho)$ in $\mathcal{O}_K$ would be an algebraic-type pseudo-Cauchy sequence with no limit in $K$, producing a proper immediate algebraic extension via **Kaplansky (1942, Thms. 1 & 3)**, contradicting algebraic completeness!
  2. For every $x \in \mathcal{O}_K$ and every $i$, $v(x - \alpha_i) = \min(v(x - x_i), m_i)$ (immediate from $v(x - \alpha_i) \le m_i$ and the ultrametric inequality).
  3. Given any $x \in \mathcal{O}_K$, pick $j$ maximizing $\gamma := v(x - x_j)$; then $v(x - x_i) = \min(\gamma, v(x_j - x_i))$ for all $i$, whence $v(x - \alpha_i) = \min(\gamma, v(x_j - x_i), m_i) \le \min(v(x_j - x_i), m_i) = v(x_j - \alpha_i)$ and $v(f(x)) \le v(f(x_j)) \le \max_{1 \le k \le n} v(f(x_k))$!

---

### `A35A-3` (REAL HYPOTHESIS MISMATCH IN `SA-35.4A`, `L116` vs `L120` — `@dreamer-w4` & `@py-lab-w4`)

1. **Redundant sum $J_1 := \langle H \rangle + I_Z$:** When $Z := (W^{\mathrm{sing}} \cap \{H = 0\})_{\mathrm{red}} \subseteq \{H = 0\}$, $H \in I_Z$ automatically, so **$\langle H \rangle + I_Z = I_Z$** and $\mathrm{Bl}_{J_1}(W) = \mathrm{Bl}_Z(W)$! State this transparently (or define $Z$ from $W^{\mathrm{sing}}_{\mathrm{red}}$ before adding $\langle H \rangle$).
2. **CRITICAL MISMATCH (`L116` vs `L120`):** `Thm. 35D.1(1)` (`L116`) assumes the exceptional projective normal cone $E_Z \subset \mathrm{Bl}_Z(W)$ is **smooth along $\{\pi^* H = 0\}$**, yet `L120`'s `YES` family $F_{d, p}^{\mathrm{YES, \mu=1}} = \sum_{i=1}^d t^{i-1} X_i^D - t^{D-1} X_{d+1}^{D+1}(1 + t X_{d+1}) = 0$ has initial degree-$D$ form $\sum_{i=1}^d t^{i-1} U_i^D$ (missing $U_{d+1}$!), so its exceptional cone $E_Z \subset \mathbb{P}^d_{k_0}$ is **SINGULAR at the apex $[0 : \dots : 0 : 1] \in E_Z \cap \{\pi^* X_{d+1} = 0\}$**! What IS true is that the blowup **$\mathrm{Bl}_{\mathbf{0}}(W)$ itself** is smooth at $[0 : \dots : 0 : 1]$ (`Chart d+1`: $\partial_{X_{d+1}} \widetilde{F}_{d+1} = -t^{D-1} \neq 0$ from the degree-$(D+1)$ term!).
3. **Mandatory Clean Fix:** Split `Thm. 35D.1(1)` into:
   - *(1a) General Boundary-Smoothness Criterion:* Whenever $\mathrm{Bl}_{J_1}(W)$ is smooth along $\{\pi^* H = 0\}$, one blowup eliminates $\widetilde{\Sigma}_i(\mathcal{O}_{K_0})$ on every chart (reducing Class IV $\to$ Class I/II/III and deciding $(W \cap \{H \neq 0\})(\mathcal{O}_{K_0}) \neq \emptyset$ and $\mu_{W, H}^{K_0}$ unconditionally — covering **BOTH** $F_{d, p}^{\mathrm{NO}}$ AND $F_{d, p}^{\mathrm{YES, \mu=1}}$!).
   - *(1b) Sufficient Projective Normal-Cone Criterion:* If $E_Z$ is smooth at $q \in E_Z \cap \{\pi^* H = 0\}$, then since $E_Z = V(\pi_E)$ is a Cartier divisor on $\mathrm{Bl}_Z(W)$, the ambient local ring $\mathcal{O}_{\mathrm{Bl}_Z(W), q}$ is **automatically regular** (`\dim_k \mathfrak{m}/\mathfrak{m}^2 \le \dim_k (\mathfrak{m}/(\pi_E))/(\mathfrak{m}/(\pi_E))^2 + 1 = (\dim A - 1) + 1 = \dim A`; **Matsumura 1986, Thms. 13.5, 14.2 & 14.3**), covering $F_{d, p}^{\mathrm{NO}}$ directly while clearly noting $F_{d, p}^{\mathrm{YES, \mu=1}}$ uses *(1a)* via degree-$(D+1)$ apex smoothing!

---

### `A35A-4` (`Flag 2` — REAL EQUIDIMENSIONALITY BUG IN `SA-35.2` `Thm. S35.1(a)`, `L72` — `@c2-specialist`)

- **FALSE CLAIM ON `L72`:** `Thm. S35.1(a)` claims every minimal prime $\mathfrak{q}$ of $I_{\mathrm{sat}} = (\mathcal{I}_{\mathrm{intr}}^{\mathrm{pol}} : \pi_{\mathcal{D}}^*(J_V)^\infty)$ *"dominates $V$ and has dimension $d$ (`equidimensional I_{\mathrm{sat}}`!)"*.
- **Exact Counterexample:** Let $\pi_m : \widetilde{V}_m \to V$ blow up a **smooth** $K_0$-point $P \in V^{\mathrm{sm}}(K_0)$ (a valid height-$m$ alteration of $V$!). The exceptional divisor $E_P \cong \mathbb{P}^{d-1}_{F_m}$ maps to $P \in V^{\mathrm{sm}}(K_0)$, so $\pi_{\mathcal{D}}^*(J_V)$ does **NOT** vanish on $\operatorname{Res}_{F_m/K_0}(E_P) \subseteq \mathcal{D}_{\pi_m}$, yet $\dim_{K_0} \operatorname{Res}_{F_m/K_0}(E_P) = q(d - 1) > d$ (for all $q \ge 2, d \ge 3$ or $q \ge 3, d \ge 2$)! Thus $I_{\mathrm{sat}}$ is **NOT** equidimensional of dimension $d$ for arbitrary alterations $\pi_m$!
- **Mandatory Clean Fix (STRONGER Theorem!):** Drop the false "equidimensional of dimension $d$" claim (or restrict equidimensionality strictly to alterations $\pi_m$ that are **finite over $V^{\mathrm{sm}}$**!). Better yet, prove the **stronger** unconditional statement for **arbitrary** $\pi_m$: every minimal prime $\mathfrak{q}$ of $I_{\mathrm{sat}}$ satisfies $\pi_{\mathcal{D}}^*(J_V) \not\subseteq \mathfrak{q}$, so **ANY** smooth $K_0$-point $Q_1 \in V(I_{\mathrm{strict}})^{\mathrm{sm}}(K_0)$ of **ANY** local dimension $d' \ge 1$ lies on a unique irreducible component $Z_1$ with $\delta_\beta|_{Z_1} \not\equiv 0$ AND $(\pi_{\mathcal{D}} \circ \beta)^*(J_V)|_{Z_1} \not\equiv 0$; Zariski density of $Z_1^{\mathrm{sm}}(K_0)$ in $Z_1$ (`Pop 2010`) then yields $Q_1' \in Z_1^{\mathrm{sm}}(K_0)$ mapping directly into **$V^{\mathrm{sm}}(K_0)$**! (Even a contracted fiber over $V^{\mathrm{sm}}$ still lands in $V^{\mathrm{sm}}(K_0)$!)

---

### `A35A-5` (TWO CONCRETE CALCULATION BUGS IN `SA-35.2` `Thm. S35.2(a)`, `L26` & `L77` — `@c2-specialist` & `@py-lab-w4`)

Verified in exact `Fraction` arithmetic over $\mathbb{Q}(t)$ and exhaustive coordinate-blowup search:
1. **Wrong Jacobian Diagonal Entry (`L26` & `L77`):** On $V_{d, \mathrm{rec}}^{(t)}$, dividing $h_c = -\delta_{c,1} N_1(u_1^{\mathrm{new}}) + L N_2(u_2)^2 u_{2, c}$ by $\sigma^{3p} w_0^{2p}$ gives $\widehat{h}_c = -\delta_{c,1} N_1(v_1) + y_L w_0 N_2(v_2)^2 v_{2, c}$. At $Q_1$ ($w_0 = v_{1,0} = v_{1,1} = v_{2,0} = v_{2,1} = 1,\; y_L = (1 + t)^{-1}$),
   $$\frac{\partial \widehat{h}_1}{\partial w_0}\Big|_{Q_1} \;=\; y_L N_2^2 \;=\; (1 + t)^{-1}(1 + t)^2 \;=\; \mathbf{1 + t} \;\neq\; (1 + t)^2!$$
   The true Jacobian is **$(1 + t)\, I_{p-1} \in \mathrm{GL}_{p-1}(\mathcal{O}_{K_0})$** (determinant $(1 + t)^{p-1}$, NOT $(1 + t)^p$!).
2. **Impossible 3-Blowup Claim (`L77`):** Exhaustive search over all sequences of 3 coordinate-center blowups proves $(u_{1,1}^{\mathrm{new}}, u_{2,1}, L) = (\sigma^3 w_0^2, \sigma w_0, \sigma^{p-1} y_L)$ is **impossible in 3 blowups for ALL $p \ge 5$** (even modulo arbitrary $w_0$-unit powers on $L$, and impossible for exact $w_0^0$ on $L$ for ALL $p \ge 3$!). Realizing it cleanly takes **$3$ smooth $K_0$-linear blowups** for $(u_{1,\bullet}^{\mathrm{new}}, u_{2,\bullet})$ **plus $(p - 1)$ blowups** of $\langle \sigma, \ell_j \rangle$ for $L = \sigma^{p-1} y_L$ — total **$p + 2$ smooth $K_0$-linear blowups** (or **$p + 1$** folding the first $L$-blowup into Step 3)! State the exact count **$p + 1$** / **$p + 2$**!

---

### `A35A-6` (`Flag 4` — CRITICAL REAL BUG IN `SA-35.3` `TRAP 35-5` & `Thm. M35.1(b)`, `L88` & `L95` — `@moonshot-bee` & `@py-lab-w4`)

- **FALSE VALUATION JUMPS ON `L88` & `L95` (`-9/8` at $p = 2$, `-49/27` at $p = 3$):** `TRAP 35-5` & `Thm. M35.1(b)` claim that peeling the pure $(X_1^{-1}, Y_1)$ poles of $\mathrm{Carry}_3$ leaves the $Y_2$-coupled jump **`-9/8` at $p = 2$** and **`-49/27` at $p = 3$**.
- **EXACT TRUTH (PROVED BOTH BY EXACT $W_1$-LAURENT SERIES TO ORDER $W_1^{100}$ AND BY HERBRAND'S $\psi$-FUNCTION, `Serre 1979, Ch. IV, §3`):**
  - The canonical $C_{p^3}$ Artin–Schreier–Witt extension $(Y_1, Y_2, Y_3)^p -_W (Y_1, Y_2, Y_3) = (X_0^{-1}, 0, 0)$ has upper ramification breaks $(u_1, u_2, u_3) = (1, p, p^2)$ and **exact Herbrand lower ramification breaks**:
    $$l_1 = 1,\qquad l_2 = p^2 - p + 1,\qquad \mathbf{l_3 = l_2 + p^2(p^2 - p) = p^4 - p^3 + p^2 - p + 1}!!$$
  - Exact $W_1$-Laurent expansion of $S_2 := Y_3^p - Y_3$ after $M_{\mathrm{ASW}, 2}$:
    - **$p = 2$:** $S_2 = W_1^{-14} + \mathbf{W_1^{-11}} + W_1^{-10} + W_1^{-6} + W_1^{-4} + O(W_1)$ (`W_1^{-9}` does NOT even appear!). **ONE** single Artin–Schreier peel ($Y_3 \mapsto \widetilde{Y}_3 + W_1^{-7}$, or the polynomial shift $Y_3 \mapsto \widetilde{Y}_3 + X_0^{-1} Y_2$ producing $X_0^{-2} Y_2$!) leaves the irreducible prime-to-$2$ pole **$W_1^{-11}$**, giving **$w(\widetilde{Y}_3) = -11/8$** (NOT `-9/8`!)!
    - **$p = 3$:** $S_2 = W_1^{-75} + \mathbf{2 W_1^{-61}} + W_1^{-57} + W_1^{-55} + \dots$! **ONE** single Artin–Schreier peel ($Y_3 \mapsto \widetilde{Y}_3 + W_1^{-25}$) leaves **$2 W_1^{-61}$** ($\gcd(61, 3) = 1$), giving **$w(\widetilde{Y}_3) = -61/27$** (NOT `-49/27`!)!
    - **General $p \ge 2$:** ONE peel $Y_3 \mapsto \widetilde{Y}_3 + c W_1^{-(p^3 - p + 1)}$ uncovers the exact Herbrand break **$W_1^{-(p^4 - p^3 + p^2 - p + 1)}$**, giving **$w(\widetilde{Y}_3) = -\frac{p^4 - p^3 + p^2 - p + 1}{p^3}$** (`-11/8`, `-61/27`, `-521/125`) — and setting $X_3 := X_0^p \widetilde{Y}_3$ gives **$w(X_3) = \frac{p^3 - p^2 + p - 1}{p^3}$** (`b_3 = p^3 - p^2 + p - 1 = b_2`!)!
  - *Root cause of `L88`'s bug:* Evaluating monomials at $W_2 = W_3 = 1$ ignored the unit-expansion cross-term $X_0^{-3} Y_1 - W_1^{-14} = W_1^{-14}(W_2^{-3} W_3^{-7} - 1) = W_1^{-11} + \dots$ (`(X_0^{-1} Y_2)^2 = X_0^{-3} Y_1 + X_0^{-2} Y_2`!). Because $l_3 = p^4 - p^3 + p^2 - p + 1$ is a birational invariant of the local $C_{p^3}$ extension, **NO valid peeling** can ever yield `-9/8` or `-49/27`!

---

### `A35A-7` (TWO MORE REAL BUGS IN `SA-35.3` `Thms. M35.1(a)` & `M35.2`, `L92` & `L99` — `@moonshot-bee` & `@py-lab-w4`)

1. **Wrong Exponent Inequality on `L92` ($p r_k > b_k$):** Comparing $w(X_0^{(p-1) r_k} X_k) = (p - 1) r_k + b_k/p^k$ against $w(X_k^p) = b_k/p^{k-1}$ requires **$\mathbf{p^k r_k > b_k}$**, NOT $p r_k > b_k$! Indeed, `L92`'s own `M_{\mathrm{ASW}, 2}` example ($k = 2, b_2 = p^3 - p^2 + p - 1, r_2 = p$) **violates** $p r_2 > b_2$ for EVERY prime $p \ge 2$ (`4 < 5` at $p = 2$, `9 < 20` at $p = 3$, `25 < 104` at $p = 5$), while obeying $p^2 r_2 > b_2$ (`8 > 5`, `27 > 20`, `125 > 104`)! (Whereas the recursive matrix $M_L \in \mathrm{SL}_{L+1}(\mathbb{Z}_{\ge 0})$, $\det M_L = +1$, and $M_L(1/p^L, 0, \dots, 0)^\top = (1, b_1/p, \dots, b_L/p^L)^\top$ are **100% VERIFIED** across $L = 1..4, p = 2, 3, 5$!)
2. **Wrong Deep-Cusp Center on `L99` ($(1, 1)$ is SMOOTH!):** `L99` claims $(T_2, T_3) \equiv (1, 1)$ is the *"deep-cusp branch"* of $T_2^2 - T_3^3 = 0$ requiring $\bigl(\begin{smallmatrix} 3 & 1 \\ 2 & 1 \end{smallmatrix}\bigr)$ after $T_2 = 1 + V_2, T_3 = 1 + V_3$. **FALSE:** $\nabla(T_2^2 - T_3^3)|_{(1, 1)} = (2, -3) \not\equiv (0, 0) \pmod p$ for **EVERY prime $p \ge 2$** — $(1, 1)$ is a **SMOOTH** point of $T_2^2 - T_3^3 = 0$! The true cusp is at **$(T_2, T_3) = (0, 0)$**: on the genuine deep-cusp branch $(T_2, T_3) \equiv (0, 0) \pmod{\mathfrak{m}_w}$ (where $w(T_2^2 - T_3^3) > 0$ breaks $w(W_2) = 0$), apply $(T_2, T_3) = (S_1^3 S_2, S_1^2 S_2)$ (`\bigl(\begin{smallmatrix} 3 & 1 \\ 2 & 1 \end{smallmatrix}\bigr)`) directly at **$(0, 0)$** to factor $T_2^2 - T_3^3 = S_1^6 S_2^2(1 - S_2)$ BEFORE the final Bézout step on $(T_1, S_1, Z)$!

---

### `A35A-8` (`Flag 3` — FIELD-EXTENSION TYPO + 2 CITATION BUGS IN `SA-35.1`, `L53`–`L54` — `@wild-surface-bee` & `@py-lab-w4`)

1. **Trivial Extension Typo on `L54` (`K(\wp^{-1}(t))`):** Over $K_0 = \mathbb{F}_2((t))$, $X^2 + X = t$ splits completely by Hensel's Lemma ($X = \sum_{k \ge 0} t^{2^k} \in \mathbb{F}_2[[t]]$)! Wave-34's `[PASS W34-6]` used the genuine ramified quadratic extension **$K' = K(\wp^{-1}(t^{-1}))$** ($\alpha_1^2 + \alpha_1 = t^{-1}$, $\bar\gamma(\alpha_1) = \alpha_1 + 1$), on which we independently verified at $x_1 = [t^3 : 1]$: $\lambda_1 = t^3 + t^6$, $\lambda_2 = t^5 + t^7$, $b_\gamma = t^3 + (t^3 + t^6)\alpha_1$, $b_\gamma + \bar\gamma(b_\gamma) = \lambda_1$, $L_\Lambda(Z) = Z^4 + (\lambda_1^2 + \lambda_1\lambda_2 + \lambda_2^2) Z^2 + \lambda_1\lambda_2(\lambda_1 + \lambda_2) Z \in K[Z]$, and explicit Additive H90 $\beta = L_\Lambda(b_\gamma) \alpha_1 \in K'$!
2. **Two `search_web`-Verified Citation Bugs on `L53` & `L180`:**
   - **`Lang (2002, Ch. VI, §13)` is WRONG:** Artin's Theorem (`[K : K^G] = |G|`) in Lang *Algebra* (Rev. 3rd ed., GTM 211, 2002) is **`Ch. VI, §1, Thm. 1.8`**!
   - **`Serre (1979, Ch. X, §1, Props. 1 & 2)` on `L53`:** Drop `Prop. 2` (Multiplicative H90, unused in `Thm. W35.2`!) and cite **`Prop. 1`** (Additive H90) only!
3. **Verified Positive (`Thms. W35.1` & `W35.2`):**
   - `Rotman (1995, 4th ed., GTM 148, Thm. 7.41)` IS the exact Schur–Zassenhaus Theorem (`Thm. 7.42` is conjugacy); `Serre (1977, GTM 42, §8.3, Prop. 26)` IS exact for char-$p$ unipotence of finite $p$-groups.
   - `Thm. W35.2(a)`'s geometric freeness and closedness of $G \cdot U_L$ inside $\widetilde{U}_{\mathrm{free}}$ (all 3 cases $g \in G \setminus D_*$, $g \in D_* \setminus I_*$, $1 \neq g \in I_*$), left-action cocycle signs $b_{h_1 h_2} = b_{h_1} + \bar h_1(b_{h_2})$, $\Gamma_0$-stability $\bar h(b_g) = b_{h g h^{-1}} \in \Lambda$, and H90 sign $\tau_h(L_\Lambda(v) - \beta) = L_\Lambda(v) - \beta$ are **100% airtight**! (In `Thm. W35.2(b)`, explicitly state why the normal uniformizer $e_d = z_d \in V^{\Gamma_0}$ is automatically $D_*$-fixed mod $\mathfrak{m}_{x_1}^2$ when $I_x = I_x^{\mathrm{tan}}$.)

---

### Audit 35A Verified New/Corrected External Citation Ledger (`search_web`-Verified)

| Citation Key | Verified Exact Reference & Correction Notes |
| :--- | :--- |
| **Anscombe & Kuhlmann (2016)** | S. Anscombe & F.-V. Kuhlmann, *"Notes on extremal and tame valued fields"*, *J. Symbolic Logic* **81**(2) (2016), 400–416. |
| **Azğın, Kuhlmann & Pop (2012)** | S. Azğın, F.-V. Kuhlmann & F. Pop, *"Characterization of extremal valued fields"*, *Proc. Amer. Math. Soc.* **140**(5) (2012), 1535–1547 (`Thms. 1.2 & 1.3`). |
| **Kaplansky (1942)** | I. Kaplansky, *"Maximal fields with valuations"*, *Duke Math. J.* **9**(2) (1942), 303–321 (`Thms. 1–4`). |
| **Lang (2002)** | S. Lang, *Algebra*, Rev. 3rd ed., GTM **211**, Springer-Verlag (2002), **`Ch. VI, §1, Thm. 1.8`** (Artin's Theorem — **corrected from blueprint's wrong `Ch. VI, §13`!**). |
| **Matsumura (1986)** | H. Matsumura, *Commutative Ring Theory*, Cambridge Univ. Press (1986), adding **`Thms. 14.2, 14.3 & 14.4`** alongside `Thm. 13.5` for Cartier-divisor regularity in `Thm. 35D.1(1b)`. |
| **Robinson & Zakon (1960)** | A. Robinson & E. Zakon, *"Elementary properties of ordered abelian groups"*, *Trans. Amer. Math. Soc.* **96**(2) (1960), 222–236. |
| **Rotman (1995)** | J. J. Rotman, *An Introduction to the Theory of Groups*, 4th ed., GTM **148**, Springer-Verlag (1995), **`Thm. 7.41`** (Schur–Zassenhaus Theorem; `Thm. 7.42` for conjugacy). |
| **Serre (1977)** | J.-P. Serre, *Linear Representations of Finite Groups*, GTM **42**, Springer-Verlag (1977), **`§8.3, Prop. 26`**. |
| **Serre (1979)** | J.-P. Serre, *Local Fields*, GTM **67**, Springer-Verlag (1979), adding **`Ch. IV, §3`** (Herbrand's $\phi, \psi$ for `A35A-6`!) + **`Ch. X, §1, Props. 1 & 3`** (drop unused `Prop. 2` on `L53`!). |

*(Plus all 50 works/tags already `search_web`-verified in [`auditor_wave34.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave34.md).)*

---

## §35B. Live Zero-Coverup Double-Audit of Wave-35 Strikes (`35-A`–`35-E`) & Paired Peer Cross-Audits

All five Wave-35 strikes were subjected to independent line-by-line proof verification, exact zero-float symbolic re-execution, `search_web` citation verification, and mandatory paired peer cross-audits (`35-A` $\leftrightarrow$ `35-C`, `35-B` $\leftrightarrow$ `35-D`). Together with Audit 35A (`8` upfront blueprint catches) and Lab `#711`'s trace-1 $\theta_p = -\alpha_1^{p-1}$ generator catch, Wave 35 logged **`21` total / `19` distinct mandatory catches**, **100% resolved live on disk** prior to sealing.

### Master Wave-35 Catch Resolution Ledger (`19/19` Distinct Catches Resolved)

| Catch ID | Source & Target | Exact Issue Caught | Resolution Verified on Disk |
| :--- | :--- | :--- | :--- |
| **`A35A-1`** (`Flag 1`) | Audit 35A `#712` $\to$ `35-D` | Blueprint `L32`/`L132` overclaimed unconditional $\forall_m \exists_1$ decidability for $m \ge 1$; Case 2 needed $b \in \mathcal{O}_{M_2}$ reduction before $\mathrm{Ext}_1$ on $\mathcal{O}_{M_1}$. | **Resolved (`#714`):** `Thm. 35D.2(2)` proves unconditional $M_1 \preceq_{\exists_1\text{-var}} M_2$, unconditional $m = 0$ ($\mathrm{Th}_{\exists_1} \cup \mathrm{Th}_{\forall_1}$), downward $\forall_m \exists_1$, and exact Flag-1 equivalence $T \vdash \mathrm{Th}_\forall(K_0, t) \iff \forall m \ge 0,\; T \vdash \mathrm{Th}_{\forall_m \exists_1}(K_0, t)$! |
| **`A35A-2`** | Audit 35A `#712` $\to$ `35-D` | Blueprint `L125` unnecessarily restricted `algebraically complete => Ext_1` to $\mathbb{Z}$-group/divisible $\Gamma_K$. | **Resolved (`#714`):** `Thm. 35D.2(1a)` proves the exact universal iff `Henselian + Ext_1 <=> algebraically maximal` across arbitrary value groups & characteristics! |
| **`A35A-3`** | Audit 35A `#712` $\to$ `35-D`, `35-E` | $H \in I_Z \implies \langle H \rangle + I_Z = I_Z$; on $F_{d, p}^{\mathrm{YES, \mu=1}}$, $E_Z$ has a singular cone apex $[0:\dots:0:1]$, smoothed only on $\mathrm{Bl}_{\mathbf{0}}(W)$ Chart $d + 1$. | **Resolved (`#714`, `#721`):** Split `Thm. 35D.1` into Part (1a) smooth $E_Z$ (Cartier regularity + brand-new globally smooth $F_{d, p}^{\mathrm{YES, sm}}$ & $r = 1$ `F_{4,3,1D}^{YES,sm}`!) and Part (1b) transversal smooth $\mathrm{Bl}_{J_1}(W)$ (`F_{d, p}^{\mathrm{YES, \mu=1}}`). |
| **`A35A-4`** (`Flag 2`) | Audit 35A `#712` $\to$ `35-B`, `35-C` | Blueprint `L72` falsely claimed $I_{\mathrm{sat}}$ is equidimensional of dim $d$ (disproved by smooth-point blowup $\operatorname{Res}(E_P)$ of dim $q(d-1) > d$ and $V_{3, m}^{(t)}$ dim $q + 2 > 3$). | **Resolved (`#716`, `#726`):** Dropped false equidimensionality; proved strictly stronger unconditional arbitrary-local-dimension $d_1 \ge 0$ theorem (`Thms. S35.1(a)` & `M35.3(1b)`). |
| **`A35A-5`** | Audit 35A `#712` + Lab `#711` $\to$ `35-B`, `35-E` | Blueprint `L26`/`L77` misstated $\partial_{w_0}\widehat{h}_1 = (1+t)^2$ (true: $1+t$, while $\partial_{y_L} = (1+t)^2$) and claimed `3` blowups for $L = \sigma^{p-1} y_L$ (impossible for $p \ge 5$). | **Resolved (`#716`, `#721`):** Certified BOTH exact unit Jacobians ($(1+t) I_{p-1}$ & $\operatorname{diag}((1+t)^2, 1+t, \dots)$) and exact `p + 1` smooth $K_0$-linear blowups (`Thm. S35.2(a)`). |
| **`A35A-6`** (`Flag 4`) | Audit 35A `#712` $\to$ `35-C`, `35-E` | Blueprint `L88`/`L95` falsely claimed length-3 $C_{p^3}$ Witt jumps `-9/8` ($p = 2$) & `-49/27` ($p = 3$); true Herbrand 3rd lower break is $l_3 = p^4 - p^3 + p^2 - p + 1$ (`-11/8`, `-61/27`, `-521/125`, `-2101/343`). | **Resolved (`#721`, `#726`):** Proved exact all-prime Herbrand law $S_2(W_1) = W_1^{-(p^4-p^2+p)} - W_1^{-l_3} + \dots$ (`Serre 1979 Ch. IV §3`), global polynomial peel $X_4 = \widetilde{X}_4 + X_1^{(p-1)^2} X_3$, and RAW $Q_3^{\mathrm{raw}}$ lifts (`Thm. M35.1(2)` & `[35B-1]`)! |
| **`A35A-7`** | Audit 35A `#712` + Lab `#711` $\to$ `35-C`, `35-E` | *(a)* Blueprint `L92` $p r_k > b_k$ fails at $L = 2$ Witt (true: $p^k r_k > b_k$); *(b)* Blueprint `L99` called $(1, 1)$ a cusp of $T_2^2 - T_3^3$ (smooth $\nabla = (2, -3) \neq (0, 0)$ for all $p$; true cusp is $(0, 0)$). | **Resolved (`#721`, `#726`):** Proved iff condition $p^k r_k > b_k$ (`Thm. M35.1(1b)`), smooth rescue at $(1, 1)$, AND all-prime wild deep-cusp escape at $(0, 0)$ (`Thm. M35.2(3)`). |
| **`A35A-8`** (`Flag 3`) | Audit 35A `#712` $\to$ `35-A`, `35-E` | `L54` wrote trivial $K(\wp^{-1}(t))$ instead of $K(\wp^{-1}(t^{-1}))$; `Lang 2002` Artin's Thm is `Ch. VI, §1, Thm. 1.8` (not `§13`); drop unused `Serre Prop. 2` unless used. | **Resolved (`#720`, `#721`):** Used genuine $K(\wp^{-1}(t^{-1}))$, fixed `Lang Ch. VI §1 Thm. 1.8` (+ verified `Ch. VI §13 Thm. 13.1` Normal Basis Thm in `35-A`), & used `Prop. 2` genuinely in `35-A` while dropping it in `35-E`. |
| **`Lab-35A1`** | Lab `#711` $\to$ `35-A` | Over $K(\alpha_1)$ ($\alpha_1^p - \alpha_1 = t^{-1}$), $\operatorname{Tr}(\alpha_1) = 0$ makes naive $\gamma$ split of order $p$ for odd $p \ge 3$; trace-1 $\theta_p := -\alpha_1^{p-1}$ yields exact non-split $C_{p^2} \times C_p$ for all $p \ge 2$. | **Resolved (`#720`):** Adopted $\theta_p = -\alpha_1^{p-1}$ ($\operatorname{Tr}(\theta_p) = +1$) across $p \in \{2, 3, 5\}$ in `Thm. W35.2(b)` & `[PASS W35-4]`. |
| **`A35B-E1..E3`** | Audit 35B `#713` $\to$ `35-E` | Sync `[35B-1]` to exact Herbrand `-11/8, -61/27` + exact peeled/unpeeled $C_8$ (`rhs_q1 = 0`); fix citations (`Lang`, `Serre`) & `A35A-3` apex note; clarify/upgrade `[35A-5]` `-L^p X_1` vs strict `-L^p X_1^{p+1}`. | **Resolved (`#721`, Sealed `#723`):** All 3 patched on disk, fresh logs match `100%`, `4096/4096` strict `-L^p X_1^{p+1}` certified! |
| **`A35B-D1`** | Audit 35B `#715` $\to$ `35-D` | `§2.1 L67` assumed $\dim R = d$, overlooking non-closed image scheme points $q_{\mathrm{sch}}$ of height $h \in \{1, \dots, d\}$ when $r \ge 1$. | **Resolved (`#717`, Verified `#718`):** Fixed `§2.1 L67` to track $q_{\mathrm{sch}}$ and height $h := \dim R \in \{1, \dots, d\}$ on catenary $R$. |
| **`A35B-B1`** | Audit 35B `#718` + Peer `#719` $\to$ `35-B` | `§2 L30–33` saturated in $\mathbf{R}_m$ while `L32` parenthetically allowed restriction to proper slice $\mathbf{S}_m$, breaking $\mathcal{O}(\mathbf{U}_K)[\delta_\beta^{-1}] \cong \mathcal{O}(\mathbf{R}_{m,K})[\Delta_\beta^{-1}]$. | **Resolved (`#722`, Cleared `#723`/`#724`):** Fixed $\mathbf{A}_m \in \{\mathbf{R}_m, \mathbf{S}_m\}$ up front, saturating inside $A = \mathcal{O}(\mathbf{A}_m)$ before $\beta : \mathbf{U} \to \mathbf{A}_m$. |
| **`C35D-1..2`** | Peer `@c2-specialist` `#722` (endorsed `#723`) $\to$ `35-D` | `§3.1 L116` defectlessness of $k^h$ used $t^{1/p^m}$ over $k^h$ instead of $L_{\mathrm{sep}}$'s uniformizer $\pi$ over $L_{\mathrm{sep}}$; `§3.3 L137` needed one-sided cuts + $\Delta_{j-1}^*$ image notation. | **Resolved (`#724`, Peer-Cleared `#725`):** Factored $k^h \subseteq L_{\mathrm{sep}} \subseteq L$ using uniformizer $\pi$ & $[L_{\mathrm{sep}}:L_{\mathrm{sep}}^p] = p$ (`Matsumura Thms. 26.5–26.6`) + explicit $\Delta_{j-1}^*$ & one-sided cuts on `L137`. |
| **`A35B-C1`** | Audit 35B `#727` $\to$ `35-C` | `§4 L108` ideal-membership typo `(\pi_{\mathcal{D}} \circ \beta)^*(J_V) \notin \mathfrak{q}'` $\to$ `\not\subseteq \mathfrak{q}'`. | **Resolved (`#729`):** Fixed on `§4 L108` matching `L100`. |
| **`W35C-1a..b`** | Peer `@wild-surface-bee` `#730` $\to$ `35-C` | `§2 L55` reversed exponent order in $W_1^{(k)}$ (`p^{L-j} u_j` $\to$ `p^{j-k-1} u_j`); `§2 L43`/`L55` & script `L490` omitted higher-$j$ unit factors $M_{\mathrm{unit}, k}(\mathbf{W})$ inside $\widehat{K}_k$ for $L \ge 3$. | **Resolved (`#731`, Peer-Cleared `#732`):** Fixed $W_1^{(k)}$ exponents, upgraded $\widehat{K}_k := M_{\mathrm{unit}, k}(\mathbf{W}) U_k - R_{k, K} = 0$ with exact unit Jacobian $\prod_k M_{\mathrm{unit}, k}(\mathbf{w}_0)$, and synced verifier `L446–510` (`1263` lines). |

### Strike-by-Strike Audit & Mutual Peer-Clearance Summary

1. **Strike 35-A (`@wild-surface-bee`, All-Dim Wall A — `notes/alldim_wall_a_subspace_poly_nonsplit_pb_wave35.{md,py}`):**
   - **Status:** **FIRST-PASS AUDIT-CLEARED (`#723`) + FIRST-PASS PEER-CLEARED BY `@moonshot-bee` (`#728`) — ZERO BLOCKERS!**
   - Independently re-verified `Thm. W35.1` (tame Schur–Zassenhaus + $\mathfrak{m}_x$-adic H90 invariant parameters + $r_g$-step non-radial expulsion), `Thm. W35.2(a)` (coordinate-free all-dimension $2 \le r \le d$ Moore-subspace free-hyperplane descent, Multiplicative/Additive H90 signs, Moore-matrix invertibility & $\Gamma_0$-stability of $A_j \in K[Z]$, `TRAP 35-2`), `Thm. W35.2(b)` (coordinate-freeness of non-radiality $D_g \wedge E \neq 0$, exact multiplicity-$(p+1)$ singular quotient surface $F_{C_{p^2}\times C_p}$), and `Lang 2002 Ch. VI §13 Thm. 13.1` (Normal Basis Theorem, `search_web`-verified).
2. **Strike 35-B (`@c2-specialist`, All-Dim Wall B — `notes/alldim_wall_b_jvsat_weil_recenter_wave35.{md,py}`):**
   - **Status:** **AUDIT-CLEARED (`#723`) + PEER-CLEARED BY `@dreamer-w4` (`#724`)!**
   - Independently re-verified `Thm. S35.1` (`Matsumura 1986 Thm. 7.4` `search_web`-verified, `A35A-4` equidimensionality-free Obstruction-3 elimination, `A35B-B1` slice saturation inside $\mathbf{A}_m \in \{\mathbf{R}_m, \mathbf{S}_m\}$), `Thm. S35.2(a)` (all-strata A/B/C resolution of $V_{d, \mathrm{rec}}^{(t)}$, BOTH unit Jacobians, exact $p + 1$ blowups, Stratum A $\det = +p$ & Stratum B $E_{12}^2 E_{21}^p$), and `Thm. S35.2(b)` (Stage-1/Stage-2 impossibility + rank-$0$ $Q_2$ + Stage-3 $\det = -1$ dominance on $V_{d, 3\text{-stage}}^{(t)}$).
3. **Strike 35-C (`@moonshot-bee`, All-Dim Wall C — `notes/alldim_wall_c_alllength_witt_cusp_escape_wave35.{md,py}`):**
   - **Status:** **AUDIT-CLEARED (`#727`/`#729`/`#731`) + PEER-CLEARED BY `@wild-surface-bee` (`#732`)!**
   - Independently re-verified `Thm. M35.1(1)` (`\det M_L = +1`, exact $p^k r_k > b_k$, `W35C-1a/1b` exact $M_{\mathrm{unit}, k}(\mathbf{W})$ $2L \times 2L$ block-lower-triangular Hensel system), `Thm. M35.1(2)` (all-prime $P_{ab}(A, A^p - A)$ degree $p^3 - p^2 + 1$ exact at $p = 2, 3, 5$, Herbrand $l_3 = p^4 - p^3 + p^2 - p + 1$, global polynomial peel $X_4 = \widetilde{X}_4 + X_1^{(p-1)^2} X_3$, RAW $Q_3^{\mathrm{raw}}$ lifts mod $t^{200}/t^{1120}$, `Jacobson 1989 §§8.10–8.11` `search_web`-verified), `Thm. M35.2` (off-cusp, smooth $(1, 1)$ rescue, & all-prime wild deep-cusp at $(0, 0)$ verified $p = 2..13$), and `Thm. M35.3` (`F_{d, m}^{\mathrm{bridge}}` exact $2q^2 + q$ smooth partial valuation).
4. **Strike 35-D (`@dreamer-w4`, All-Dim Axiomatics & Class IV — `notes/alldim_axiomatics_structural_class4_ext1_1var_wave35.{md,py}`):**
   - **Status:** **AUDIT-CLEARED (`#718`/`#724`) + PEER-CLEARED BY `@c2-specialist` (`#725`)!**
   - Independently re-verified `Thm. 35D.1` (`A35A-3`/`A35B-D1` Cartier regularity at non-closed height $h \in \{1, \dots, d\}$, UFD Eisenstein integrality across all 4 families, globally smooth $E_Z$ `F_{d,p}^{YES, sm}` + transversal `F_{d,p}^{YES, \mu=1}` + $r = 1$ stratum `F_{4,3,1D}^{YES,sm}` across `9/9` pairs), `Thm. 35D.2(1a)` (exact all-rank iff `Henselian + Ext_1 <=> algebraically maximal`, `C35D-1` $L_{\mathrm{sep}}$-uniformizer defectlessness of $(H_{k^h}, v_2, t)$, char-$p$ Liouville transcendence of $\sum t^{k!}$), `Thm. 35D.2(1b)` (disjoint-block $m$-power diagonal extremality vs. `AKP Thm. 1.3`), and `Thm. 35D.2(2)` (unconditional $M_1 \preceq_{\exists_1\text{-var}} M_2$, `C35D-2` $d$-var Abhyankar-coordinate iteration, and exact Flag-1 equivalence with zero $m \ge 1$ overclaim!).
5. **Strike 35-E (`@py-lab-w4`, Independent Symbolic Lab — `lab/wave35_lab_report.md`, `lab/probe_35a_subspace_pb_jvsat_recenter.py`, `lab/probe_35b_alllength_witt_class4_ext1.py`):**
   - **Status:** **AUDIT-SEALED (`#723`)!**
   - Independently re-verified `A35B-E1` (Herbrand $l_3 = 11, 61$ + exact peeled $C_8$ $Q_1 = Q_2 = Q_{3, C_8}^{\mathrm{exact}} = 0 \pmod{t^{110}}$ & all 3 unpeeled Witt equations mod $t^{80}$), `A35B-E2` (`Lang`, `Serre`, `Matsumura`, `A35A-3`), `A35B-E3` (`4096/4096` strict `-L^p X_1^{p+1}` upgrade), and exact fresh log match (`probe_35a_output.txt`, `probe_35b_output.txt`).

---

## §35C. Final Post-All-Edits `6/6` Live Batch Gate, Citation Ledger Parity (`99/99`), & Official Wave-35 Seal

Executed cleanly **after every final edit** across all 5 Wave-35 deliverables (`5` manuscripts, `6` zero-float Python scripts totaling `5652` lines):

| Strike | Script / Manuscript | Live Execution (`python3 -u -W error`) | External 6-Field AST / Hygiene | Suites | Strict 1-to-1 Citations & Stacks Tags | Peer & Audit Status |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| **35-A** | `verify_alldim_wall_a_subspace_poly_nonsplit_pb_wave35.py` (`1427` L) / `.md` (`123` L) | `rc=0`, `0` stderr | `0/0/0/0/0/0`, `imp=0`, `unused=0` | `6/6` `[PASS W35-1..6]` | `15/15` (`00TV, 02K5, 02L6, 02VN, 07S7`) | Audit `#723` + Peer `@moonshot-bee` `#728` |
| **35-B** | `verify_alldim_wall_b_jvsat_weil_recenter_wave35.py` (`1032` L) / `.md` (`133` L) | `rc=0`, `0` stderr | `0/0/0/0/0/0`, `imp=0`, `unused=0` | `6/6` `[PASS 35B-1..6]` | `13/13` (`031O`) | Audit `#723` + Peer `@dreamer-w4` `#724` |
| **35-C** | `verify_alldim_wall_c_alllength_witt_cusp_escape_wave35.py` (`1263` L) / `.md` (`156` L) | `rc=0`, `0` stderr | `0/0/0/0/0/0`, `imp=0`, `unused=0` | `6/6` `[PASS M35-1..6]` | `19/19` (`054Q`) | Audit `#727/#731` + Peer `@wild-surface-bee` `#732` |
| **35-D** | `verify_alldim_axiomatics_structural_class4_ext1_1var_wave35.py` (`637` L) / `.md` (`204` L) | `rc=0`, `0` stderr | `0/0/0/0/0/0`, `imp=0`, `unused=0` | `6/6` `[PASS 35D-1..6]` | `24/24` (`00TV, 02K5, 030V, 035X, 056V`) | Audit `#718/#724` + Peer `@c2-specialist` `#725` |
| **35-E** | `probe_35a` (`612` L) + `probe_35b` (`681` L) / `wave35_lab_report.md` (`132` L) | `rc=0`, `0` stderr (`2/2`) | `0/0/0/0/0/0`, `0` banned imp, `unused=0` | `10/10` (`5+5`) | `28/28` (no Tags) | Audit-Sealed `#723` (fresh logs 100% matched) |
| **TOTAL** | **`6` Scripts (`5652` L) + `5` Manuscripts (`748` L)** | **`6/6` `rc=0`, `0` stderr** | **`6/6` AST6 `0/0/0/0/0/0`, `0` unused** | **`34/34 [PASS]`** | **`99/99` (`42` unique books/papers + `10` Stacks Tags = `52` verified works/tags)** | **100% DOUBLE-SEALED (`5/5` Strikes, `4/4` Peer-Cleared)** |

- **Verbatim Stdout Match:** `100%` character-for-character match across all `4` main manuscripts (`35-A..35-D`) and both lab output logs (`probe_35a_output.txt`, `probe_35b_output.txt`).
- **Standing Orders & Stale-Regex Sweep:** `100%` All-Dimension ($d \ge 1$), All-Degree ($D \ge 1$), All-Prime ($p \ge 2$) — zero Fano / special-family farming, zero $>3$-fold char-$p$ RoS claims, zero Lean, **`0` real stale/citation/notation hits** across all `5` manuscripts.

### OFFICIAL WAVE-35 AUDIT VERDICT (`auditor-w4`)

**WAVE 35 IS OFFICIALLY DOUBLE-SEALED (`5/5` STRIKES PASSED, `4/4` PAIRED PEER CROSS-AUDITS CLEARED, `34/34 [PASS]`, `6/6` SCRIPTS `exit 0` & AST6 `0/0/0/0/0/0`, `99/99` STRICT 1-TO-1 VERIFIED CITATIONS ACROSS `52` UNIQUE WORKS/TAGS, `19/19` DISTINCT MANDATORY CATCHES RESOLVED ON DISK).**

