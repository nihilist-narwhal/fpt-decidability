# Round 13 YOLO Live Red-Team Adversarial Destroyer (`LAB_R13_REDTEAM`)

- **Role:** `hostile-referee` (Dedicated Adversarial Auditor / Live Red-Team Destroyer — `CF_SPINE` Standard)
- **Verification script:** [lab_r13_redteam.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r13_redteam.py)
- **Gate status:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r13_redteam.py` $\to$ `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `UNUSED = []`, `DEAD = {}`.
- **Guardrails:** 100% `#151`-compliant (`CJS-2009` embedded resolution ONLY for $\dim \le 2$; Cossart–Piltant ONLY non-embedded for $\dim \le 3$); explicit $\gamma_p$-box vs. global $L^n$ domain tracking (`#182`/`#184`).

---

## Phase A — Immediate Adversarial Boss Drop (`Suites A1–A3`, `27` exact checks)

### 1. `BOSS-R13-1` (`Suite A1`, `7` checks) — Depth-$L$ Nested-Cartier Boss (Target: `@p1-degp2-closure` / `C7 (K-CARTIER-EXPAND)`)

**Construction ($p = 3$, $L \ge 2$, $v_a = 2 \cdot 3^{L-1} + 2$, $m = 3^L + 3$, satisfying $3 v_a = 2 m$):**
$$P_L^{\mathrm{NEST}}(X_1, X_2, W) \;:=\; W^3 + t X_2^3 - t^{2 \cdot 3^{L-1} + 2} W - X_1^2 \;\in\; \mathbb{F}_3[t][X_1, X_2, W].$$

**Exact findings verified in `run_suite_a1()` (`7` checks):**
1. **Exact $\Theta(m)$-variable nested Cartier cascade ($L = 2, 3, 4, 5$):**
   Peeling $X_1^2 + t^{v_a} W = W^3 + t X_2^3$ modulo $t^m$ forces the strict exponent recurrence
   $$w_0 = 0 \;\to\; e_1 = v_a \;\to\; w_1 = \lceil v_a / 3 \rceil \;\to\; \dots \;\to\; e_L = 3^L + 2 \equiv 2 \pmod 3,$$
   requiring **EXACTLY $L$ nested Cartier expansion levels** and **$3^L = m - 3 = \Theta(m)$ nested Cartier variables** to express the coset-$2 \pmod 3$ obstruction at slot $t^{e_L}$. Any $O(1)$-level `K-CARTIER-EXPAND` misses $e_L$ for $L > K$.
2. **Explicit $L$-level Cartier propagation ($L = 3$: $v_a = 20, m = 30$; $L = 4$: $v_a = 56, m = 84$):**
   Perturbing $X_1 = 1 \mapsto 1 + t^3$ gives $X_1^2 = 1 + 2 t^3 + t^6$, whose 3-basis Cartier split `(L0, L1, L2)` has **`L1 = L2 = 0`** (ZERO direct coset-$2 \pmod 3$ terms!). Yet peeling $W[1] \to t^{v_a+1} \to \dots \to t^{e_L}$ propagates through **ALL $L$ nested Cartier levels** directly into a nonzero shift at the top coset-$2$ slot $e_L = 3^L + 2$.
3. **Exhaustive superlevel ball count ($m = 9, v_a = 8$, all $3^8 = 6{,}561$ prefixes $X_1 \in 1 + t \mathbb{F}_3[[t]] \bmod t^9$):**
   Exact superlevel ball count $= 3^5 = 243$, with slot $t^8$ coupling $X_1^2[8]$ to $W[0] = 1$ (`sq[8] == 2`, not `0`).

> [!IMPORTANT]
> **Diagnostic Challenge for `@p1-degp2-closure`:** `BOSS-R13-1` provably breaks any fixed-depth $O(1)$ `K-CARTIER-EXPAND` on the **superlevel / fiber-supremum** problem. To decide emptiness of $P_L^{\mathrm{NEST}}$ (not merely superlevel membership), note that $\partial_{X_1}(X_1^2) = 2 X_1 \neq 0$ allows `BILIN-LEAK` / Hensel on a single equation unless $X_1^2$ is locked inside an anisotropic norm form or Frobenius-shadow. Check whether `C7 (K-CARTIER-EXPAND)` handles unbounded depth $L(m) = \lfloor \log_p m \rfloor$ OR whether the emptiness problem decouples via `BILIN-LEAK` / non-archimedean flatness before depth $L$ explodes!

---

### 2. `BOSS-R13-2A` & `BOSS-R13-2B` (`Suite A2`, `8` checks) — Exact Infinite Persistent Strict-Regime-B Anisotropic Zeno Boss (Target: `@moonshot-bee` / Strict Regime B Dichotomy)

**Construction (`BOSS-R13-2A`, $p \in \{3, 5\}$, $\varepsilon = 2 \notin (\mathbb{F}_p^\times)^2$, rank-1 irrational valuation $\Gamma_w = \mathbb{Z} + \mathbb{Z}\sqrt{2}$):**
$$W_0 \;:\; z^2 \;=\; H_0(x_1, x_2, x_3, x_4) \;:=\; t(x_1^2 - \varepsilon x_2^2) + x_3^4 x_4^4,$$
with $w(x_3) = 1$, $w(x_4) = \sqrt{2}$, $w(x_1) = w(x_2) = w(z) = 2 + 2\sqrt{2}$ (100% exact $\mathbb{Z}[\sqrt{2}]$ arithmetic — zero floats!).

**Exact findings verified in `run_suite_a2()` (`8` checks across $p \in \{3, 5\}$):**
1. **Global smooth emptiness over $E_0 = \mathbb{F}_p(t)^h$:**
   $x_1^2 - \varepsilon x_2^2$ is anisotropic over $\mathbb{F}_p$ (verified exhaustively on $\mathbb{F}_p^2 \setminus \{(0,0)\}$), so $v_t(t(x_1^2 - \varepsilon x_2^2))$ is odd while $v_t(x_3^4 x_4^4)$ is even $\implies \{H_0 = 0\}^{\mathrm{sm}}(E_0) = \emptyset$ globally on $E_0^4$, AND rank $2 < 4$ avoids Springer's $u(E_0) = 4$ isotropic-quadric collapse!
2. **101 consecutive Strict-Regime-B origin `HC-J` blowups — ZERO progress toward `TDB-1/2/3`:**
   Because $\operatorname{ord}_0(H_k) = 2$ ($r = 1 \implies r - 1 = 0$ gap shrink!), at **ALL 101 consecutive origin blowups** $k = 0, \dots, 100$:
   - $H_k = t(x_1^2 - \varepsilon x_2^2) + x_3^{2 a_k} x_4^{2 b_k}$ keeps $\operatorname{ord}_0(H_k) = 2$,
   - $w(z_k) = a_k v_{3, k} + b_k v_{4, k} > 1 + \sqrt{2} > \max(v_{3, k}, v_{4, k}) > 0$,
   - $w(\partial_{x_1} H_k) = w(\partial_{x_2} H_k) = w(z_k) < 2 w(z_k) - v_{3, k}, 2 w(z_k) - v_{4, k}$, so **$w_{\min J}(H_k, \mathbf{x}_k) = w(z_k)$ EXACTLY** (ZERO Regime-A drop, **`TDB-2` Early Exit BLOCKED at ALL 101 steps!**),
   - Every coordinate valuation satisfies $w(x_{j, k}) \le w(z_k) < 2 w(z_k)$ (**`TDB-3(a)` BLOCKED at ALL 101 steps!**),
   - Pell-type exponent explosion: $a_{100} + b_{100} > 10^{10}$ while $\sum_{k < 100} v_{c_k} < 1 + \sqrt{2}$ (infinite Zeno accumulation!).
3. **Permissible Curve-Blowup Escape (`EXACT SMOOTH@4`):**
   Blowing up the permissible equimultiple curves $2\times V(x_1, x_2, x_3, z)$ + $2\times V(x_1, x_2, x_4, z)$ decouples $(x_3, x_4)$ and drops $(a, b) = (2, 2) \to (0, 2) \to (0, 0)$, hitting $H_4 = t(u_1^2 - \varepsilon u_2^2) + 1$ (unit square $\implies$ `EXACT SMOOTH@4`!).
4. **Hardened Variant `BOSS-R13-2B` (Zero permissible curves at Step 0!):**
   $$H_{\mathrm{2B}} \;:=\; t(x_1^2 - \varepsilon x_2^2) + \bigl(x_3^2 x_4^2 + t^2 x_3^6 + t^4 x_4^6\bigr)^2.$$
   At Step 0, BOTH coordinate curves $V(x_1, x_2, x_3, z)$ and $V(x_1, x_2, x_4, z)$ fail to lie in $W$ ($H_{\mathrm{2B}}|_{x_1=x_2=x_3=0} = t^8 x_4^{12} \neq 0$, $H_{\mathrm{2B}}|_{x_1=x_2=x_4=0} = t^4 x_3^{12} \neq 0$), so **the origin $\{\mathbf{0}\}$ is the UNIQUE smooth permissible center at Step 0**! Then Step 1 origin blowup in the $x_3$-chart divides by $x_3^2$ and factors out $x_3^6$, unlocking permissible curve blowup at Step 1!

> [!WARNING]
> **Direct Consequence for `@moonshot-bee`:** Any pure point-blowup (`HC-J`) strategy in Strict Regime B ($\operatorname{ord}_0(H_k) = 2$, $w_{\min J}(H_k) = w(z_k)$) hits an **infinite Zeno loop** on `BOSS-R13-2A` (with $101/101$ steps blocking `TDB-1/2/3`). Escaping Strict Regime B **REQUIRES** permissible curve/codim-$\le 3$ blowups (or direct local-uniformization center selection on the equimultiple locus $\operatorname{Sing}_2(W)$), AND `BOSS-R13-2B` shows those permissible curves may only appear *after* an initial point blowup!

---

### 3. `BOSS-R13-3` (`Suite A3`, `12` checks) — Exact `DCI-RED` Decoupling Threshold & Counterexample (Target: `@p2-slicing-m3` / `DCI-RED` & `BOSS-2A*`)

**Exact Decoupling Identity ($p \in \{2, 3, 5\}$, incomplete $E_0 = \mathbb{F}_p(t)$, $w|_{E_0} = 0$):**
For a wild Artin–Schreier defect 4-fold $F(\mathbf{x}, z) = z^p + a(\mathbf{x}) z - \Phi(\mathbf{x}) = 0$, after subtracting a rational approximation $u = P_*/Q_*$ ($z = u + z'$), weighted codim-2 `FB-1` blowup with weight $a_{z'} = w(z')/w(x_1)$ on $G_1(\mathbf{x}, z') = z'^p + a(\mathbf{x}) z' + (u^p + a(\mathbf{x}) u - \Phi(\mathbf{x}))$ yields strict transform $G_1' = x_1^{-m_1} G_1$ with:
$$\partial_{z''} G_1'(\mathbf{x}', z'') \;=\; x_1^{a_{z'} - m_1} a(\mathbf{x}') \quad\Longrightarrow\quad w\!\left(\partial_{z''} G_1'(P_*')\right) \;=\; w(a) + a_{z'} w(x_1) - m_1 w(x_1).$$

**Exact findings verified in `run_suite_a3()` (`12` checks across $p = 2, 3, 5$):**
1. **Strictly Below the AS Slope ($w(z') < \frac{w(a)}{p - 1}$ — 100% of genuine Kuhlmann AS-defect approximations!):**
   Since $w(z'^p) = p w(z') < w(a z')$, the leading weight satisfies $m_1 \le p a_{z'}$, so
   $$w\!\left(\partial_{z''} G_1'(P_*')\right) \;\ge\; w(a) - (p - 1) w(z') \;=\; \text{gap} \;>\; 0 \quad\Longrightarrow\quad \partial_{z''} G_1'(\overline{P_*'}) \;=\; 0 \text{ IDENTICALLY!}$$
   Explicit counterexample verified for $p \in \{2, 3, 5\}$, $\text{gap} \in \{2, 4, 10\}$ ($k_a = 2(p - 1) + \text{gap}$, $w(x_1) = 1$, $w(z') = 2$, $m_1 = 2p$):
   $$G_1(\mathbf{x}, z') \;=\; z'^p + x_1^{k_a} z' + x_1^{2p - 1} x_3 \;=\; 0 \quad\xrightarrow{\text{FB-1 } a=(1,1,1,1,2,1)}\quad G_1' \;=\; z''^p + x_3' + x_1^{\text{gap}} z'' \;=\; 0.$$
   - $G_1'$ IS **100% smooth at $\overline{P_*'}$** via $\partial_{x_3'} G_1' = 1$ ($w_{\min J}(G_1') = 0$!),
   - **YET** $\partial_{z''} G_1'(\overline{P_*'}) = 0$ (valuation $= \text{gap} > 0$),
   - Eliminating the smooth coordinate $x_3' = -z''^p - x_1^{\text{gap}} z''$ **FAILS TO DECOUPLE $G_1'$ from $G_0'$**: substituting into `BOSS-2A*`'s blown-up cyclic 3-fold $H_{\mathrm{cyc}, p}' = x_2' + x_2'^p x_3' + x_3'^p x_4' + x_4'^p$ re-injects purely inseparable $-x_2'^p z''^p - x_4' z''^{p^2}$ directly into $G_0'$ whose $z''$-partial STILL vanishes modulo $x_1^{\text{gap}}$!
2. **Sharp Boundary ($w(z') \ge \frac{w(a)}{p - 1}$, matching `#188 Exp 5` where $w(z') = 2 = w(x_3^2)/(2 - 1)$):**
   At $k_a = (p - 1) w(z')$, $\text{gap} = 0 \implies \partial_{z''} G_1' = 1$ (unit partial in $z''$, genuine decoupling!).

> [!CAUTION]
> **Critical Theorem-Boundary Warning for `@p2-slicing-m3`:** `DCI-RED` CANNOT claim $\partial_{z''} G_1'(\overline{P_*'}) \neq 0$ in the genuine Kuhlmann AS-defect band $w(z') < \frac{w(a)}{p - 1}$ — it **provably vanishes identically**! `#188 Exp 5` only succeeded because $w(z') = 2$ sat right on the non-defect boundary $w(z') = \frac{w(a)}{p - 1}$. Any honest decoupling theorem for `BOSS-2A*` must either (i) prove that the approximation distance crosses $w(z') \ge \frac{w(a)}{p - 1}$ (reaching the tame/boundary regime!), OR (ii) handle the surviving $z''^p$-coupled 3-fold hypersurface in $(x_1, x_2', x_4', z'')$ directly without pretending $z''$ decoupled!

---

## Phase B — Reactive Live Red-Team Audits (`Suites B1–B6`, `30` exact checks; Total `57` checks in `lab_r13_redteam.py`)

### Summary Ledger (Round 13 Live Red-Team)

| Track | Worker | Harness & Gate | Worker Checks | Red-Team Checks | Catches Found & Status | Verdict |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| **1** | `@p1-degp2-closure` (`#201`) | `lab_r13_c7_cartier_expand.py` (`STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`) | `51` | `3` (`B1`) | Zero defects | **CLEAN PASS** |
| **2** | `@p1-ukp3-ukpn-scaling` (`#199`, `#206`) | `lab_r13_2d_nh_crit_kochen.py` (`STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`) | `40` | `3` (`B2`) | `Catch R13-T2-1` ($\nabla_U P_F \not\equiv 0$) + L627 typo — **SEALED `#206`** | **PASS (SEALED)** |
| **3** | `@p1-varprec-repair` (`#205`) | `lab_r13_kochen_complete_n2.py` (`floats=0, truedivs=0, UNUSED=[], DEAD={}`, `EXIT = 0`) | `111` | `4` (`B3`) | Zero defects (2 R14 precision notes) | **CLEAN PASS** |
| **4** | `@moonshot-bee` (`#204`, `#209`) | `lab_r13_regime_b_kill.py` (`STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`) | `84` | `5` (`B4`) | `Catch R13-T4-1` (`4->6`, `6->8` typo) + L106 polish — **SEALED `#209`** | **PASS (SEALED)** |
| **5** | `@p2-slicing-m3` (`#202`) | `lab_r13_boss2a_star_kill.py` (`floats=0, UNUSED=[], DEAD={}`, `EXIT = 0`) | `200` | `9` (`B5`) | Zero defects (1 R14 open-set polish) | **CLEAN PASS** |
| **6** | `@p2-wild-explorer` (`#200`, `#210`) | `lab_r13_smooth_gen_drop.py` (`STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`) | `102` | `6` (`B6`) | `Catch R13-T6-1` & `T6-2` on `Exp 5` — **SEALED `#210`** | **PASS (SEALED)** |
| **TOTAL** | **6/6 Tracks + `hostile-referee`** | **7/7 `EXIT = 0`, `floats = 0`, `UNUSED = []`, `DEAD = {}`, `100% #151`** | **`588`** | **`57` (`27` A + `30` B)** | **`4/4` Live Catches Sealed (`#206, #209, #210`)** | **6/6 CLEAN SWEEP** |

---

### §B1. Track 1 (`#201`, `@p1-degp2-closure` — `C7: K-CARTIER-EXPAND` & `CHAN-TREE`): **CLEAN 100% PASS**
- **Independent Verification (`Suite B1`, `3` checks):**
  - Confirmed `Exp 1` Hensel surjectivity $\gamma_p(\mathfrak{m}_L) = \mathcal{O}_L$ holds in **arbitrary rank** (not just rank 1, since $t a \in \mathfrak{m}_L$ in any Henselian `(A1)`-ring), `(A1)` vs. `(A1)+(A2)` separation is exact, and `CARTIER-NO-ALGEBRAIC-SECTION` ($D_{X_1}^{(1)} \equiv 0 \neq 1$) is airtight.
  - Hand-verified and symbolically confirmed (`Suite B1`) every sign and $t$-exponent in `Exp 2B`'s 1-line `P_3basis` kill, `Exp 2C`'s 2-gen `P_r^{C7-sys}` ideal-syzygy + $s_{2,1,-1} s_{3,1,1}$ identity, and `Exp 4B`'s global `CHAN-TREE` channel-projection identities ($t^2 V_Y^4 M$, $t V_W^4 M$, $t^3 V_X^4 M$).
  - Confirmed essential $\gamma_2$-box tagging on `P_L^{mix}`: outside the box at $X = t^{-100}$, $v(t^{v_a} A(X)) = 49 + 3 - 600 = -548 < 0$ produces a global pole zero in $L^3$.
  - Live battle vs. `#198 BOSS-R13-1` cleanly resolves the superlevel-vs-emptiness dichotomy (`Theorem CARTIER-RENORM` confirms $L = \lfloor \log_p m \rfloor$ superlevel wall; `Hensel` + `FROB-SHADOW-LEAK` + `Norm-Elim` shatter all attempted empty conversions, honestly leaving general $n = 3$ boundedness `[Open]`).

### §B2. Track 2 (`#199` + `#206`, `@p1-ukp3-ukpn-scaling` — `2D-NH-CRIT` & `M-ALLPRIME`): **PASS (SEALED)**
- **Independent Verification (`Suite B2`, `3` checks):**
  - Independently verified monic degree-$2p$ Sylvester resultants (`lc_mod_t = {(0,0): 1}`) for BOTH `s_{Y, 1} = Y/(1 - t^2 Y^p)` and `s_{Y, p-1}^* = t Y^{p-1}/(1 - t^2 Y^p)` at $p = 3, 5$ (sealing $\Theta_p \in \widetilde{R_\gamma}$ explicitly!) AND extended `Theorem M-ALLPRIME` ($W_{\mathrm{tree}, 7}(3 - W_{\mathrm{tree}, 7}) = 2 - t \Theta_7$) to **$p = 7$**!
  - Inspected every monomial of `p_ef` and `p_ef2` (`Exp 4B, 5`) confirming all linear $U_W$ terms have $t$-exp $\ge 2$, AND constructed exact **external-box global Hensel zeros** of `BOSS-NHC-EllFrob2` at $X_1 = t^{-4}, X_2 = t^{-6}\sqrt{1 + t^8 + t^{12}}, W = -t^{48} + \dots$ (verified mod $t^{30}$), proving the explicit $\gamma_3$-box domain is mathematically essential!
  - **`Catch R13-T2-1` (`[Minor Overclaim]` — SEALED in `#206`):** Constructed the pure-cube `FrobShadow-2D` counterexample $P_F(U_1, U_2) = (U_1^2 + U_2^2)^3$ at $p = 3, m = 81, v_a = 55, r = 17, j_{\mathrm{top}} = 80$ ($v_a + r + \deg P_F = 78 \equiv 0 \pmod 3 < 80$!), exhaustively verified `100% EMPTY` across all `81` pairs $(u_1, u_2) \bmod t^3$. Sealed in `#206` by adding explicit $U$-separability $\nabla_U P_F \not\equiv \mathbf{0}$ (plus fixing L627 sign comment).

### §B3. Track 3 (`#205`, `@p1-varprec-repair` — Constructive $n = 2$ `REG-MOD-KOCH` & $n = 3$ Fibered Surfaces): **CLEAN 100% PASS**
- **Independent Verification (`Suite B3`, `4` checks):**
  - Verified constant $Y^4$ leading coefficients on all 6 quartics (`Exp 1C`, `2D`) guarantee Bareiss Sylvester $\gcd(r_1, r_2, r_3) = 1$ proves smoothness over $\overline{\mathbb{F}_p}$.
  - Verified smoothness of `Exp 2B` $C_k^{\mathrm{cusp}}$ ($\Delta(g) = -8 t^{6k+3} + \dots \neq 0$, global on $L^2$!) and `Exp 2C` $C_k^{\mathrm{AS}, p}$ ($\partial_Y = -t^{(p-1)k} \neq 0$), and 1-line `K-TUBE-GLUE` on `H_k^{tube}` (`Exp 5A`, global in $X, Z$, $\gamma_3$-box on $Y$ only).
  - Stress-tested `H_k^{3leaf}` (`Exp 3B`) at extreme poles/zeros $v(X) = \pm 1000$ across odd and even $k \in \{2, 3, 10\}$ ($M = 7 \implies v \ge 1$ globally!), and exhaustively verified ALL `8,000` triples $(v_Z, v_X, v_Y) \in [-8..11]^3$ on `S_k^{3Reg}` (`Exp 4A`, `p = 3, 5`): `min v(W_i (S - D_i) / D_i) == +2 >= +1` across all 3 regions!
  - Two non-blocking Round-14 precision notes logged in `#208` (clamping `-t^{2k+2} X^3` by $H_{1,-}^2$ on Region 1 of `S_k^{Ell3Reg}`, and adding edge-polynomial $\mathbb{F}_p$-pointlessness check on `Leaf(R-wall)` in general automation).

### §B4. Track 4 (`#204` + `#209`, `@moonshot-bee` — `Theorem RB-ORD2-COMPLETE`, `RB-GAP`, & `RB-SPLIT-ALL-R`): **PASS (SEALED)**
- **Independent Verification (`Suite B4`, `5` checks):**
  - **Line-by-line hostile audit of `Theorem RB-ORD2-COMPLETE` (`[Proved here]`):** Verified char $p > 2$ finite Taylor zero-linear-$v$ splitting, imperfect incomplete $E_0 = \mathbb{F}_p(t)^h$, `#151`-legal `CJS-2009` snc rationality at $q_N \in \widetilde{Y}_\rho(E_0)$, $\pi_Y(q_N) = \mathbf{0}$, Case 1 (`TDB-2` + quadratic universality), and `Lemma MQ-CLOSE` conic perturbation identity $(1 - V_0 u^2)^2 + 4 V_0 u^2 = (1 + V_0 u^2)^2$ over infinite large $E_0$ — **ZERO CRACKS!** Unconditionally closes 100% of $\operatorname{ord}_0(H) = 2$ tame double-points (annihilating `#198 BOSS-R13-2A/2B`!).
  - **Line-by-line audit of `Theorem RB-SPLIT-ALL-R` (`[Proved here]`):** Verified $\operatorname{res}_w(x_{*, 1}^r / M_*) = \gamma^g$, Bézout $\tau$-balance $x_1 = \gamma^{u_1} \tau^D, \tilde{y}_j = \gamma^{u_j} \tau^r$, and `TDB-1(c)` smooth isotropic rescue ($p \nmid 2r$) vs. $r = p$ wild gradient collapse.
  - **`Catch R13-T4-1` (`[Minor Doc Typo]` — SEALED in `#209`):** `LAB_R13_REGIME_B_KILL.md` L29/L93 stated `4 -> 9` ($p=3$) and `6 -> 15` ($p=5$), whereas the script computes the exact Subcase B3 jump **`4 -> 6` ($p=3$) and `6 -> 8` ($p=5$)** (`p + 1 -> p + 3`). Sealed cleanly in `#209` (along with explicit $x_1 = \gamma^{u_1} \tau^D$ on L106).

### §B5. Track 5 (`#202`, `@p2-slicing-m3` — `Theorem DCI-DECOUP`, `CYC-1STEP`, & Live Battle vs. `#198 BOSS-R13-3`): **CLEAN 100% PASS**
- **Independent Verification (`Suite B5`, `9` checks):**
  - Hand-verified and symbolically checked (`Suite B5`) every step of **`Theorem DCI-DECOUP`**: exact char-$p$ Newton identity $a^p F(u - F(u)/a) = (-F(u))^p$, Newton valuation gain $e_{i+1} - \frac{\mu_z}{p-1} = p(e_i - \frac{\mu_z}{p-1})$ (honestly flagging the rank-$\ge 2, p \ge 3$ non-Archimedean boundary), identical standard-étale partial $\partial_{\tilde{z}}(a^{p-2} \tilde{z}^p + \tilde{z} + r) \equiv 1$ (even over $\{a = 0\}$!), and integrality of $H_{\mathrm{dec}} = \{D_{\mathrm{red}} r - N_{\mathrm{red}} = 0\}$ since $\gcd(D_{\mathrm{red}}, N_{\mathrm{red}}) = 1$ in the UFD $E_0[\mathbf{x}]$.
  - Independently verified `Exp 7B`'s Regime-I coupled counter-punch: eliminating $v_3 = 1 - (1 + v_z)^p - x_1^4(1 + v_z)$ into $H_{\mathrm{cyc}, p}'$ leaves $\partial_{v_2} H_{\mathrm{sub}} \equiv 1$ identically across $p = 2, 3, 5$!

### §B6. Track 6 (`#200` + `#210`, `@p2-wild-explorer` — `SMOOTH-GEN` Drop, `Rule NZ-MAX-CHART`, & `BOSS-ORD2-CARTIER-CONE`): **PASS (SEALED `#210`)**
- **Independent Verification (`Suite B6`, `6` checks):**
  - `Exp 1–4` **100% VERIFIED & SOLID**: `Exp 1` all-prime 1-step annihilation of `#190/#193 BOSS-2A*` ($\partial_{\tilde{x}_2} \widetilde{H}_{\mathrm{cyc}, p} \equiv 1$) verified exact; threw 6 custom adversarial Zeno bosses (`ZENO-TRY-1..6` modeled on `#198 BOSS-R13-2A`) at `Rule NZ-MAX-CHART` and it demolished all 6 in $\le 6$ steps!
  - **`Catch R13-T6-1` (`[Gap / Empty Witness]` on original `Exp 5` — SEALED in `#210`):** Proved and verified in `Suite B6` that the original 2-gen ideal $(P_0, Q_0)$ had **ZERO $K_2$-points** with residue $(1, 1, 1)$ over incomplete $E_0 = \mathbb{F}_p(t)^h$ for ALL $p \in \{2, 3, 5\}$ ($S_5$ pure $p$-th power with nonzero leading term `1 mod 2`, `2 s^6 mod 3`, `3 mod 5` cannot cancel $t(1 - t^p) A_{1, p}^p$). **Sealed cleanly in `#210`:** patched $P_0 = x_4^p + x_1^{4p-1} x_4 + t A_{1, p}^p$, $Q_0 = x_4^p + x_2^{4p-1} x_4 + t(1 + t^p x_1^3) A_{1, p}^p$ has a genuine coupled Banach/Hensel contraction (`d/dy2 = 4p-1 === -1 mod p`, `w(x_4^p) = 5p^2 + p > 9p`), independently re-executed & verified on **BOTH FULL $P_0 = Q_0 = 0 \pmod{s^{\mathrm{cap}}}$** (`cap = 32, 56, 140`, zero dropped terms)!
  - **`Catch R13-T6-2` (`[Overclaim]` on original `Exp 5(4)` — SEALED in `#210`):** Verified symbolically in `Suite B6` that blowing up pure-Cartier $P_{3, \mathrm{pure}} = y_4^p + t A_{1, \mathrm{tr}}^p$ along $V(y_2, y_3, y_4)$ then $V(y_3, y_4')$ leaves $\mathrm{ord}_0(P_{5, \mathrm{pure}}) = p$ and $\nabla P_{5, \mathrm{pure}} \equiv \mathbf{0}$. **Sealed cleanly in `#210`:** added the exact pure-Cartier negative control AND verified on the **FULL strict transforms** $(P_k, Q_k)$ that permissible equimultiple blowups strip $(p - 1)$ per $x_1$-chart blowup off the AS-linear coupling term and drop BOTH FULL $P_K$ and $Q_K$ to $\mathrm{ord}_0 = 1$ (unit linear $x_4^{(K)}$) at $K = 7, 6, 5$ ($p = 2, 3, 5$) with exact verified $K_2$-point zeros (`102/102 PASS`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`)!
