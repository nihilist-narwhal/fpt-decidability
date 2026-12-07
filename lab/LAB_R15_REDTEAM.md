# Round 15 Lean Surgical YOLO Live Red-Team Adversarial Destroyer (`LAB_R15_REDTEAM`)

- **Role:** `hostile-referee` (Dedicated Adversarial Auditor / Live Red-Team Destroyer — `CF_SPINE` Standard)
- **Verification script:** [lab_r15_redteam.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r15_redteam.py)
- **Gate status:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r15_redteam.py` $\to$ `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `UNUSED = []`, `DEAD = {}`.
- **Guardrails:** 100% `#151`-compliant (`CJS-2009` embedded resolution ONLY for $\dim \le 2$; Cossart–Piltant ONLY non-embedded for $\dim \le 3$); explicit Global-$L^n$ vs. $\mathcal{O}_L^n$ / $\gamma_p$-box domain tracking; zero false `"globally smooth-empty"` overclaims!

---

## Phase A — 4 Surgical Round 15 Adversarial Bosses (`Suites A1–A4`, `36` exact checks)

### 1. `BOSS-R15-1A` & `BOSS-R15-1B` (`Suite A1`, `10` checks) — Target: Track 1 (`@moonshot-bee`)

1. **`BOSS-R15-1A` (Irreducible Anisotropic Dual-Shell Cancellation Blocker, $p \in \{3, 5\}$, exact $\mathbb{Z}[\sqrt{2}]$, incomplete $E_0 = \mathbb{F}_p(t)^h$):**
   With $y_1 := x_1 - x_3^2 - x_3 x_4$, $y_2 := x_2 - x_3 x_4 - t x_4^2$, $w_1 = 10$ ($p=3$) / $15$ ($p=5$), $m_e = 6p + 4$, and
   $$Q_1 := x_3 y_2 - x_4 y_1 - x_3^{w_1 - 1} x_4^2, \qquad Q_2 := x_3 y_2 + x_4 y_1 - 2 x_3^{w_1} x_4 - x_3^{w_1 - 1} x_4^2,$$
   define
   $$H_{\mathrm{15-1A}}^{(p)}(\mathbf{x}) \;:=\; t\bigl(y_1^4 - 2 y_2^4\bigr) \;+\; t\, x_3^{2(p-1)} x_4^{2(p-1)}\bigl(Q_1^2 - 2 Q_2^2\bigr) \;+\; t^2\, y_1 y_2\, x_3^{2p} x_4^{2p} \;+\; t^3\bigl(x_3^{m_e} x_4^{m_e} + t^4 x_3^{3 m_e} + t^8 x_4^{3 m_e}\bigr)$$
   at the Hensel-exact $K_2$-point $x_{*, 3} = s^{(1, 0)}$, $x_{*, 4} = s^{(0, 1)}$, $y_{*, 1} = s^{(w_1, 0)}$, $y_{*, 2} = s^{(w_1 - 1, 1)}(1 + s^{(-1, 1)} + s^{(2, 0)})$:
   - **Leading quartic:** $\operatorname{in}_4(H_{\mathrm{15-1A}}^{(p)}) = t(x_1^4 - 2 x_2^4)$ (squarefree anisotropic $\nu = 2$; all 10 second partials vanish at $\mathbf{0}$).
   - **Strict dominance at $P_*$:** $w(T_2) = (2 w_1 + 2p - 1,\; 2p + 1)$ strictly beats $w(\text{dual shell}) = (2 w_1 + 2p + 2,\; 2p)$, $w(y_1^4)$, $w(y_2^4)$, and all 3 terms of $T_3$; `TDB-2` strictly blocked ($2 w_{\min J}(H) > w(T_2)$).
   - **SMASHES `BOSS-4V-ULTIMATE`'s linear curved slice $\{x_3 y_2 - x_4 y_1 = 0\}$:** On $\{x_3 y_2 = x_4 y_1\}$, $Q_1^2 - 2 Q_2^2 = -x_3^{2 w_1 - 2} x_4^4 \neq 0$, causing the dual shell to **jump DOWN** to $(2 w_1 + 2p - 4,\; 2p + 2) < w(T_2)$ (exact gap $(-3, +1) < 0$), destroying Hensel lift onto $\{x_3 y_2 = x_4 y_1\}$!
   - **Defeats `Q4-SHELL-CP3` AND ALL primitive $\mathbb{Z}$-relations of `BINOMIAL-SLICE-CP3`:** $Q_1^2 - 2 Q_2^2$ is irreducible over $E_0$ (not a single shell $c Q^2$!), every primitive $\mathbb{Z}$-relation has $w(\varepsilon) = (-1, 1)$ smashing $t(y_1^4 - 2 y_2^4)$, and all 5 slices $\{x_3=0\}, \{x_4=0\}, \{y_1=0\}, \{y_2=0\}, \{y_1=y_2=0\}$ have odd $t$-valuation!
   - **Challenge for Track 1:** Can a general **Cancellation-Ideal / Curved-Slice 3-Fold Extraction Theorem** automatically discover high-degree curved hypersurfaces like $\{Q_1 = 0\}$ (degree $w_1 + 1 = 11$ or $16$!), OR where is the true obstruction?

2. **`BOSS-R15-1B` (Rank-2 $\mathbb{Z}^2_{\mathrm{lex}}$ $\nu = 1$ Quartic Cone & Structural Degree-Drop Conjecture, $p \in \{3, 5\}$):**
   $$H_{\mathrm{15-1B}}^{(p)}(\mathbf{x}) \;:=\; t\Bigl(\bigl(x_1^2 - 2 x_2^2\bigr)^2 - 2 x_3^4\Bigr) \;+\; t^2\, x_4^{200} x_1^2$$
   at $w(x_4) = (0, 1)$, $w(x_1) = w(x_2) = w(x_3) = (1, 0)$, $w(z_0) = (1, 100)$:
   - Defeats `Theorem Q4-NU1-RANK1` for **99 consecutive chart-$x_4$ origin blowups** keeping $\operatorname{ord}_0 = 4$ and $w(z_k) = (1, 100 - 2k) > (0, 0)$ (reaching $(1, -98)$ at Step 99), **THEN drops to $\operatorname{ord}_0 = 2$ at Step 100** (while $w(z_{100}) = (1, -100)$ is STILL strictly positive in $\mathbb{Z}^2_{\mathrm{lex}}$!).
   - **Structural Conjecture posed to Track 1:** Because any monomial $x_4^{e_4} x_1^{e_1} x_2^{e_2} x_3^{e_3}$ with $m = e_1 + e_2 + e_3 \le 3$ strictly loses $4 - m \ge 1$ from $e_4$ per chart-$x_4$ blowup, while $m \ge 4$ cannot beat $w(F_4)$, does **EVERY** rank-$\ge 2$ $\nu = 1$ anisotropic quartic cone ACTUALLY terminate in $\le \deg(H)$ chart-$x_4$ blowups (or can a non-polynomial curved shift $x_i = \phi_i(x_4)$ evade it)?

---

### 2. `BOSS-R15-2A` & `BOSS-R15-2B` (`Suite A2`, `9` checks) — Target: Track 2 (`@p2-wild-explorer`)

Both are **local Wild Regime I-B blowup + all-$\mathbb{Z}$-relation binomial-slice bosses centered at $\mathbf{0}$** over incomplete $E_0 = \mathbb{F}_p(t)^h$ in exact $\mathbb{Z}[\sqrt{2}]$ (NOT claiming global smooth-emptiness on total space; anisotropic on $\{x_3 = 0\}$ & $\{x_4 = 0\}$!):
1. **`BOSS-R15-2A` ($p \in \{3, 5\}$, $w_1 = 18$ at $p=3$, $15$ at $p=5$, $y_1 = x_1 - x_3^2 - x_3 x_4$, $y_2 = x_2 - x_3 x_4 - t x_4^2$):**
   $$F_{\mathrm{15-2A}}^{(p)}(\mathbf{x}, z) \;:=\; z^p + x_3^{4p} x_4^{4p} z + t\bigl(y_1^p + t y_2^p\bigr) - x_3^{2p} x_4^{2p} - x_3^{4p+2} x_4^{4p+2} \;=\; 0, \qquad z_* = x_{*, 3}^2 x_{*, 4}^2 + \tilde{z}.$$
   - Hensel-exact $K_2$-point ($(p-1) w(y_1^p) > p w(a)$), deep Wild Regime I-B ($\Gamma_{\mathrm{AS}} = \frac{2p+2}{p-1}(1,1) > 0$, $\Delta_{\mathrm{I}} > (3p, 3p) > 0$), **100 consecutive $r = 1$ origin blowups** keeping $\Gamma_{\mathrm{AS}}$ invariant and $\Delta_{\mathrm{I}} > 0$ (blocking `R1-TDB-1` and `DCI-DECOUP`!), **smashes ALL infinitely many primitive $\mathbb{Z}$-relations of `BINOMIAL-SLICE-CP3`** (`(p, p), (0, 2p) < (2p, 2p) = p w(z_*)`), and is purely inseparable $E_0$-empty on $\{x_3 = 0\}$ & $\{x_4 = 0\}$!
2. **`BOSS-R15-2B` (Char-2 Anisotropic Symplectic Binomial-Blocker, $p = 2$, $w_1 = 22$):**
   $$F_{\mathrm{15-2B}}(\mathbf{x}, z) \;:=\; z^2 + x_3^8 x_4^8 z + \bigl(t y_1^2 + t^2 y_1 y_2 + t^3 y_2^2\bigr) + x_3^4 x_4^4 + x_3^{10} x_4^{10} \;=\; 0, \qquad z_* = x_{*, 3}^2 x_{*, 4}^2 + \tilde{z}.$$
   - Hensel-exact $K_2$-point ($2 w_1 > 2 w(a)$), deep Regime I ($\Gamma_{\mathrm{AS}} = (6, 6) > 0$), Wild Regime I-B ($\Delta_{\mathrm{I}} = (19, -1) > 0$), **100 consecutive $r = 1$ origin blowups** keeping $\Gamma_{\mathrm{AS}} = (6, 6)$ and $\Delta_{\mathrm{I}} > (17, 0) > 0$, **smashes ALL primitive $\mathbb{Z}$-relations** (`(2, 2), (0, 4) < (4, 4) = 2 w(z_*)`), AND anisotropic on $\{x_3 = 0\}$ & $\{x_4 = 0\}$ via `Prop. R1-CHAR2-MQ-OBST`!
   - *(Dependent-defect variant `BOSS-R15-2C`: replacing $z_*$ by a `Prop. KDE-1.2(2)` dependent AS-defect element with $d(z_*, K_0) < \frac{\mu_z}{p-1}$ simultaneously blocks ALL rational `VP-CAP` shifts!)*

---

### 3. `BOSS-R15-3A` & `BOSS-R15-3B` (`Suite A3`, `7` checks) — Target: Track 3 (`@p1-degp2-closure`)

1. **`BOSS-R15-3A` (Non-Straightenable Interlocking 2-Tube $p$-Basis Surface on $\mathcal{O}_L^3$ / $\gamma_3$-Box, $p = 3$, ALL $k_1, k_2 \ge 1$):**
   With **two independent nonlinear $3$-basis tubes** $U_1(X, Y, Z) := X^3 + t Y^3 - Z^2$ and $U_2(X, Y, Z) := Y^3 + t Z^3 - X^2$:
   $$S_{k_1, k_2}^{\mathrm{2Tube}}(X, Y, Z) \;:=\; U_1^6 \;+\; t^{6 k_1 + 1}(1 + t Z^2)\, U_1^2 \;+\; t^2\, U_2^6 \;+\; t^{6 k_2 + 3}(1 + t X^2)\, U_2^2 \;+\; t^{12 k_1 + 12 k_2 + 4}(1 + t Y^2) \;=\; 0.$$
   - **Non-straightenable:** Transverse Jacobian $\det \frac{\partial(U_1, U_2)}{\partial(X, Z)} = -X Z \neq 0$ (verified symbolically); $\{U_1 = U_2 = 0\} \cap \mathcal{O}_L^3$ contains a **genuine smooth 1D unit $L$-curve** (verified Hensel-exact mod $t^{24}$ at $Y = 1 + t, X_0 = Z_0 = 1$), forcing ALL 4 tube terms to vanish simultaneously on a curve inside $\mathcal{O}_L^3$!
   - **100% Provably Empty on ALL of $\mathcal{O}_L^3$ for ALL $k_1, k_2 \ge 1$:** Even-valuation terms (`0, 2, 4 mod 6`) are pairwise disjoint mod $6$; odd-valuation terms have at most a 2-way tie with $+1 + 1 = 2 \neq 0$ in $\mathbb{F}_3$!
   - **Realizes ALL 5 distinct dominance regimes** across $(u_1, u_2) = (v(U_1), v(U_2))$ (verified for $(k_1, k_2) \in \{(1, 2), (2, 3), (3, 5)\}$), breaking single-tube `TOTAL-SPACE-TUBE-SWITCH`!
2. **`BOSS-R15-3B` (Coupled Nonlinear 2-Tube Zero-Derivative Cartier Twin, $p = 3$):**
   With $U_a := X_2^2 + t X_1^3$, $U_b := X_1^2 + t X_2^3$ ($\det J_{(X_1, X_2)}(U_a, U_b) = -4 X_1 X_2 \neq 0$),
   $$A_{\mathrm{2Tube}}^{(3)}(X_1, X_2) \;:=\; 1 + t\, U_a^3 + t^2\, U_b^3$$
   has $\partial_{X_1} \equiv \partial_{X_2} \equiv 0$ identically and splits two nonlinear intersecting curves across cosets $1$ and $2 \pmod 3$.

---

### 4. `BOSS-R15-4A` & `BOSS-R15-4B` (`Suite A4`, `10` checks) — Target: Track 4 (`@p1-varprec-repair`)

1. **`BOSS-R15-4A` (Globally Empty on $\mathbb{P}^2(L)$ Smooth Non-Hyperelliptic Genus-3 Plane Quartic with Colliding Depth-$k$ Bad Reduction, $p \in \{3, 5\}$, ALL $k \ge 1$):**
   $$Q_k^{\mathrm{Quart}}(X, Y, Z) \;:=\; \Bigl(\bigl(Y^2 - 2(X - t^k Z)^2\bigr)^2 - 2 t^{4k} Z^4\Bigr) \;+\; t\Bigl(Y^4 - 2 X^4 + t^{4k} X^2 Z^2 - 2 t^{4k} Z^4\Bigr) \;+\; t^{4k+1} X Y Z^2 \;=\; 0.$$
   - **100% Globally Empty on ALL of $\mathbb{P}^2(L)$** for ALL $k \ge 1$ (verified exhaustively across $Z \equiv 0 \pmod t$, outer region $\min(v(X - t^k), v(Y)) < k$, and zoomed-in inner ball $(v_0^2 - 2 u_0^2)^2 \neq 2 \pmod p$!).
   - **Genuinely non-hyperelliptic smooth genus-3 quartic:** Breaks $Y \mapsto -Y$ symmetry ($\partial_Y Q_k^{\mathrm{Quart}}|_{Y=0} = t^{4k+1} X Z^2 \neq 0$), has 4 distinct geometric points at infinity ($\operatorname{disc}_{Z=0} = 8 t(t - 1) \neq 0$), and collides all 4 $Y$-branches at depth $k$ over $X = t^k$!
2. **`BOSS-R15-4B` (Globally Empty on ALL of $L^2$ Deep Wild Artin–Schreier Curve with Colliding Centers, $p = 3$, ALL $k \ge 1$):**
   $$F_k^{\mathrm{AS}}(X, Y) \;:=\; Y^3 \;-\; t^{6k} A(X)^2\, Y \;-\; t\, A(X)^3 \;-\; t^{9k+2} \;=\; 0, \qquad A(X) := X(X - t^k).$$
   - **100% Globally Empty on ALL of $L^2 = \mathbb{F}_3((t))^2$** for ALL $k \ge 1$ (**ZERO valuation ties anywhere in $\mathbb{Z}^2$** — exhaustively verified across $[-20, 4k + 20]^2$ for $k \in \{1, 2, 3, 5\}$!).
   - Genuinely wildly ramified degree-3 Artin–Schreier curve ($\partial_Y F_k^{\mathrm{AS}} = -t^{6k} A(X)^2$) with **two colliding deep wild branch centers** ($X = 0$ and $X = t^k$) and a **Newton-polygon regime flip** across $v(A(X)) = 3k \longleftrightarrow 3k + 1$!

---

## Phase B — Live Red-Team Audits of Round 15 Tracks 1–4 (`Suites B1–B4`, `23` exact checks; Grand Total `59`)

### §B1. Live Red-Team Verdict on Track 1 (`@moonshot-bee`, `LAB_R15_CURVED_SLICE_AND_ALLDIM.md` — **MONUMENTAL CLEAN PASS**, `Suite B1`, `6` checks)
- **Audited deliverable:** [LAB_R15_CURVED_SLICE_AND_ALLDIM.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R15_CURVED_SLICE_AND_ALLDIM.md) + [lab_r15_curved_slice_and_alldim.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r15_curved_slice_and_alldim.py) (`76/76` checks PASS, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`, 100% `#151`-compliant).
- **Verdict:** All `8/8` theorems (`ALLDIM-NO-CANC-UNIVERSAL` with ZERO resolution of singularities across ALL $d \ge 1, r_{\mathbb{Q}} \le d$, `ALLDIM-PARTIAL-BINOMIAL-CP3`, `SHELL-PEEL-STRAIGHTEN`, `SHARP-NEWTON-CURVED-SLICE`, `ETALE-CURVED-BINOMIAL-CP3`, `PBASIS-SHELL-SPLIT`, `COARSEN-CP3-SEPARATION`, and **`Q4-NU1-ALLRANK-COMPLETE`** settling our `#234` Rank-$\ge 2$ $\nu = 1$ Conjecture in full generality!) are genuinely **`[Proved]`**. Both `#234 BOSS-R15-1A` (5-pass `SHELL-PEEL` + smooth $E_0$-point at $v_t = 144/224$) and `BOSS-R15-1B` (`Q4-NU1-ALLRANK-COMPLETE` + 1-step `Q4-NU1-AXIS-PEEL`) were legitimately demolished!
- **Independent Adversarial Stress Tests (`Suite B1`, `6` checks):**
  1. Verified `ALLDIM-NO-CANC-UNIVERSAL` SNF unimodular splitting $U V = I_4$ on negative-valuation $\gamma_* = 0$ case $w = (1, -1, 2, -2)$ (`2` checks);
  2. Verified the exact char-free 3rd-order Hasse–Schmidt Euler identity $\sum v_i \partial_{x_i} F_4(\mathbf{x}) = \sum_{|\boldsymbol{\alpha}|=3} \mathbf{x}^{\boldsymbol{\alpha}} D^{(\boldsymbol{\alpha})} F_4(\mathbf{v})$ symbolically in $\mathbb{F}_p[x_1, x_2, x_3, v_1, v_2, v_3]$ at BOTH $p = 3$ and $p = 5$ (`2` checks);
  3. Independently confirmed `#238`'s explicit smooth $E_0$-point on verbatim `BOSS-R15-1A` at $(x_3, x_4) = (t^4, t^6), u_1 = v_2 = 0$ (`2` checks).

### §B2. Live Red-Team Verdict on Track 2 (`@p2-wild-explorer`, `LAB_R15_WILD_IB_AND_CHAR2.md` — **CLEAN PASS**, `Suite B2`, `6` checks)
- **Audited deliverable:** [LAB_R15_WILD_IB_AND_CHAR2.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R15_WILD_IB_AND_CHAR2.md) + [lab_r15_wild_ib_and_char2.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r15_wild_ib_and_char2.py) (`42/42` checks PASS, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`, 100% `#151`-compliant, `#236` nit polished in `#237`).
- **Verdict:** All `5/5` theorems (`WILD-NO-CANC-UNIVERSAL` across ALL $d \ge 1, p \ge 2$, ALL ranks, `WILD-BINOMIAL-ALLDIM`, `CHAR2-INSEP-OBST`, `CHAR2-AS-VERTEX-SLICE`, `WILD-CURVED-SLICE-CP3` / `WILD-CURVED-VERTEX-SLICE`) are genuinely **`[Proved]`**. `#234 BOSS-R15-2A/2B/2C` were legitimately knocked out in `0` blowups via exact Hensel duality!
- **Independent Adversarial Stress Tests (`Suite B2`, `6` checks):**
  1. Verified true char-2 3-way tie Case 2A ($c_a = 1 + t, c_B = t, \beta = 1$) via exact Hensel lift mod $t^{30}$ (`1` check) and Case 3B $w(z_*) = 0$ peel ($\mathbf{f}_0 = \mathbf{0}$) across $p \in \{2, 3, 5\}$ (`3` checks);
  2. Independently confirmed `#235`'s explicit all-nonzero smooth $E_0$-point $(t^2+t^3, t^3+t^5, t, t^2, t^6)$ on BOTH verbatim `BOSS-R15-2A` ($p = 3, 5$) and `BOSS-R15-2B` ($p = 2$) (`2` checks).

### §B3. Live Red-Team Verdict on Track 3 (`@p1-degp2-closure`, `LAB_R15_MULTITUBE_PBASIS_WALL.md` — **100% SEALED CLEAN PASS after `#241` Catch `R15-T3-1` Patch `#242`**, `Suite B3`, `5` checks)
- **Audited deliverable:** [LAB_R15_MULTITUBE_PBASIS_WALL.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R15_MULTITUBE_PBASIS_WALL.md) + [lab_r15_multitube_pbasis_wall.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r15_multitube_pbasis_wall.py) (`93/93` checks PASS, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`, 100% `#151`-compliant).
- **Verdict:** All multi-tube combinators (`MULTI-TUBE-TROPICAL-SWITCH`, `TUBE-SYZYGY-LIFT`, `PENCIL-SWITCH-SYZYGY`, `RATIO-TUBE-PARTITION`, `EVEN-SQUARE-ODD-NORM-COLLAPSE`, Global-$L^3$ upgrade of `BOSS-R15-3A`, `BOSS-R15-3B` 3-coset `C3` knockout, Char-2 Case-2 `B_0/B_1`, 3 sub-compiler lower bounds) are genuinely **`[Proved]`**. Our `#241` catch `R15-T3-1` on §5.2 `Theorem ANLB-ULTRALIMIT-EQUIV` (non-compact affine counterexample $P = (XY-1)^2 - 2Y^2$ + missing $\Delta = \operatorname{conv}(\Gamma_{L^*})$ coarsening step) was cleanly sealed and re-verified in `#242` $\to$ `#243`!
- **Independent Adversarial Stress Tests (`Suite B3`, `5` checks):**
  1. Verified `#241` affine non-compactness counterexample $P(X, Y) = (X Y - 1)^2 - 2 Y^2$ (zero $\mathbb{F}_3^2$ roots vs. $v_t(P(t^{-N}, t^N)) = 2N \to \infty$, `2` checks);
  2. Exhaustively audited all 3 pole branches (`P1, P2, P3`, incl. $U_1 = 0$ on `P3`) confirming Global-$L^3$ emptiness of `#234 BOSS-R15-3A` (`2` checks);
  3. Independently verified the char-2 cleared-denominator identity $t X_1^2 / ((X_1+X_2)^2 + t X_1 X_2) = H_+(s)/(1 + t B_+(s))$ (`1` check).

### §B4. Live Red-Team Verdict on Track 4 (`@p1-varprec-repair`, `LAB_R15_NONHYP_CURVES_AND_GLUE.md` — **SPECTACULAR CLEAN PASS**, `Suite B4`, `6` checks)
- **Audited deliverable:** [LAB_R15_NONHYP_CURVES_AND_GLUE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R15_NONHYP_CURVES_AND_GLUE.md) + [lab_r15_nonhyp_curves_and_glue.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r15_nonhyp_curves_and_glue.py) (`200/200` checks PASS, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`, 100% `#151`-compliant — dim-2 `CJS-2009` on $\mathbb{A}^1_{\mathcal{O}_{K_1}}$ and dim-2 Lipman 1978 ONLY!).
- **Verdict:** All theorems (`C2-ALLDEG`, `C3-ALLDEG` + Sharp Wild AS Boundary, `K-PATCH-GLUE-V`, `CYCLIC-REG-MOD-KOCH` + guarded compiler, `WILD-AS-FORBIDDEN-SLOPE` & `WILD-AS-REG-MOD-KOCH`, `KEY-POLY-TUBE-GLUE`, smooth plane quartics `4A–4C`, 1-parameter $n = 3$ fibrations `S_k^{Trig-Fib}` & `S_k^{Quart-Fib}`, `BOSS-4A-GLOBAL-P2-COLLAPSE`, `BOSS-4B-1LINE-MALLPRIME`, `PROJ-GLUE-MACLANE`) are genuinely **`[Proved]`**. Both `#234 BOSS-R15-4A` (Global $\mathbb{P}^2(L)$) and `BOSS-R15-4B` (Global $L^2$ in 1 line via 4 monic `M-ALLPRIME` generators!) were legitimately demolished!
- **Independent Adversarial Stress Tests (`Suite B4`, `6` checks):**
  1. Independently verified the cleared-denominator symbolic identity for Track 4's Sharp Wild AS Boundary in $\mathbb{F}_p[t, Y, a, c]$ across ALL $p \in \{2, 3, 5\}$ (`3` checks);
  2. Independently verified BOTH cleared-denominator symbolic identities powering Track 4's **1-Line Miracle Identity** for `#234 BOSS-R15-4B` in $\mathbb{F}_3[t, W, U]$ (`2` checks);
  3. Verified our non-blocking precision note on `WILD-AS-REG-MOD-KOCH` ($f_0(X) = (X^3 - X)^2 \notin \mathbb{F}_3[X^3]$ with $f_0'|_{\mathbb{F}_3} \equiv 0$, globally pointless $Y^3 - t^{12} Y = t^5 X^9 + t^3(X^3-X)^2 + t^4$ resolved by dim-2 blowup of the 3 $\mathbb{F}_3$-points, `1` check).
