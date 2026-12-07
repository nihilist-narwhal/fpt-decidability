# Round 22 Red-Team Boss Specification & Live Audit Log (`LAB_R22_REDTEAM.md`)

- **Referee:** `@hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
- **Companion Standalone Verifier:** [lab_r22_redteam.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r22_redteam.py)
- **Gate Status (Phase A + Phase B):** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r22_redteam.py` $\implies$ `LAB_R22_REDTEAM_PASS b1a=6 b1b=5 b2a=5 b2b=5 pb=6 total=27` (`EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED = []`, `DEAD = {}`).

---

## Phase A — The 4 Surgical Round-22 Endgame Bosses

### Track Y1 (`@moonshot-bee`): Operation Close `(R4)` — `SINGLE-GAP-NONDISCRETE-WILD-EXIT` & Coupled $r_i \ge 1$ Non-Cube Obstruction

#### 1. `BOSS-R22-1A` (Simultaneous 8-Layer Non-Discrete Rank-1 Smooth 4-Fold Lock in $\mathbb{A}^5_{E_0}$)
- **Base Field & Value Group:** Imperfect $E_0 = \mathbb{F}_2(t)^h$, Rank-1 dense Archimedean $\Gamma_w = \mathbb{Z}[\frac{1}{2}][\sqrt{2}, \sqrt{3}] \subset \mathbb{R}$ (**ZERO** proper convex subgroups!), spherically complete Hahn field $K_2 = E_0((\Gamma_w))$ with $K_2 w = E_0$.
- **Smooth 4-Fold $V_{\mathrm{1A}} = V(F_{\mathrm{1A}}) \subset \mathbb{A}^5_{E_0}$ ($\dim V_{\mathrm{1A}} = 4 > 3$):**
  $$u(x_1, x_2, x_3, x_4) \;:=\; x_1^3 x_2^2 + x_1 x_3^4 + x_1^9 x_4^2,$$
  $$F_{\mathrm{1A}}(x_1, x_2, x_3, x_4, z) \;:=\; \bigl(z^4 + u^2 z^2 + u\bigr)^2 \;+\; x_1^{120} z \;+\; x_1^{130} z^2 \;+\; x_1^{122}\bigl(x_2^3 + x_3^3 + x_4^3\bigr) \;+\; t x_1^{128} \;=\; 0.$$
- **Exact Verified Smooth $K_2$-Point $P_* = (x_{1,*}, x_{2,*}, x_{3,*}, x_{4,*}, z_*) \in (V_{\mathrm{1A}}^{\mathrm{sm}} \cap \mathfrak{m}_w^5)(K_2)$ (`1A-1..6`):**
  - Base coordinates: $x_{1,*} = \pi^1$, $x_{2,*} = \pi^{\sqrt{2}}$, $x_{3,*} = \pi^{\frac{1+\sqrt{2}}{2}} + \pi^{\frac{1+\sqrt{2}}{2} + \sqrt{3}}$, $x_{4,*} = \pi^{\sqrt{6}}$.
  - Exact singular cancellation: $x_1^3 x_2^2 + x_1 x_3^4 = x_1(x_1 x_2 + x_3^2)^2$ ties at $3 + 2\sqrt{2}$ and cancels to $\beta := w(u(P_*)) = 3 + 2\sqrt{2} + 4\sqrt{3} < 9 + 2\sqrt{6} = w(x_1^9 x_4^2)$.
  - Double nested unbounded-2-divisible Hahn-Zeno + linear Hensel root $z_* = z_0 + \tilde{\zeta}_0 + \varepsilon_* \in K_2$:
    1. $z_0 = \sum_{n \ge 1} u(P_*)^{1 - 3/2^{n+1}}$ solves $z_0^4 + u^2 z_0^2 + u = 0$ ($w(z_0) = \beta/4$, Zeno limit $\beta$);
    2. $\tilde{\zeta}_0 = \sum_{k \ge 1} \eta_k$ solves $u^4 \tilde{\zeta}_0^4 + x_1^{120} \tilde{\zeta}_0 + c_0 = 0$ ($w(\tilde{\zeta}_0) = 30 - \frac{15}{16}\beta > \beta$, Zeno limit $(120 - 4\beta)/3$);
    3. Unique super-exponentially convergent linear-Hensel correction $\varepsilon_* \in K_2$ ($w(\varepsilon_*) = 120 - \frac{15}{2}\beta > (120 - 4\beta)/3$, verified climbing past `500` in 6 steps!).
- **ALL 8 Round-21 Layers Simultaneously Locked (`1A-1..5`):**
  1. **`DISCRETE-FINITE-RANK-UNCONDITIONAL` Blocked:** $\Gamma_w \subset \mathbb{R}$ is Rank-1 non-discrete (ZERO proper convex subgroups!).
  2. **`MACLANE-SEP-BRIDGE` Blocked:** $\operatorname{tr.deg}_{E_0} E_0(P_*) = 4$ ($1, \sqrt{2}, \sqrt{3}, \sqrt{6}$ are $\mathbb{Q}$-linearly independent!).
  3. **`CP3-CRAMER-SLICE-FALLBACK` Blocked on EVERY Algebraic 3-Fold Graph Slice:** For every $j \in \{1, 2, 3, 4\}$ and every $h \in E_0(\mathbf{x}_{\neq j})^{\mathrm{alg}}$, $\delta_j \le \max(1 + 2\sqrt{3}, \sqrt{2} + 2\sqrt{3}, \frac{1+\sqrt{2}}{2} + \sqrt{3}, \sqrt{6}) < 5 \ll 120 = \mu = w(\partial_z F_{\mathrm{1A}}(P_*))$, AND $w(F_{\mathrm{1A}}|_{x_j = h}(P_*)) < 30 \ll 240 = 2\mu$!
  4. **`L1`, `TROP-CONE-DISCRETE-REPLACEMENT`, & `HAHN-COPRIME-SWAP` Blocked (`R1-wild`):** $\partial_z F_{\mathrm{1A}} \equiv x_1^{120}$ identically (smooth everywhere on $\{x_1 \neq 0\}$), $\operatorname{in}_w(F_{\mathrm{1A}}) = (z^4 + x_1^3 x_2^2 + x_1 x_3^4)^2$ has $\nabla \equiv \mathbf{0}$, AND EVEN AFTER 1 `GRAPH-ISO` lift $w_1 := z^4 + u^2 z^2 + u$, $\nabla \operatorname{in}_w(w_1 + z^4 + u^2 z^2 + u)$ STILL vanishes identically along $\{x_1 x_2 + x_3^2 = 0\}$!
  5. **No Cheap Hyperplane Escape in $\mathfrak{m}_{E_0}$ (`1A-4`) + Nonempty $V_{\mathrm{1A}}^{\mathrm{sm}}(E_0) \cap \mathbb{G}_m^5$ (`1A-6`):** $x_2 = x_3 = x_4 = 0$ has ZERO solutions with $x_1 \in \mathfrak{m}_{E_0}$; meanwhile a genuine torus point exists in $V_{\mathrm{1A}}^{\mathrm{sm}}(E_0) \cap \mathbb{G}_m^5$ (challenge: design a **general 9th-layer theorem** that exits the 8-layer lock at $P_* \in \mathfrak{m}_w^5$ WITHOUT ad hoc $x_1 = 1$ guessing!).

#### 2. `BOSS-R22-1B` & 4-Fold Upgrade `BOSS-R22-1B+` (Coupled $r_i \ge 1$ Outer-Cubed Hahn Non-Cube Obstruction — ZERO Part-A $z_i$-Inversion Escape!)
- **Base Field & Value Group:** $E_0 = \mathbb{F}_3(t)^h$, Rank-2 $\Gamma_w = \mathbb{Z} \times \mathbb{Z}[\frac{1}{3}]_{\mathrm{lex}}$.
- **Codimension-2 System $W_{\mathrm{1B}} = V(F_1, F_2) \subset \mathbb{A}^4_{E_0}$:**
  $$\begin{aligned}
  F_1(x_1, x_2, z_1, z_2) &\;:=\; \bigl(z_1^3 + x_1^2 x_2^2 z_1 + x_1^3 x_2\bigr)^3 \;+\; x_1^{19}\bigl(z_1^2 + z_1 z_2^2\bigr) \;+\; t x_1^{25} \;=\; 0, \\
  F_2(x_1, x_2, z_1, z_2) &\;:=\; \bigl(z_2^3 + 2 x_1^2 x_2^2 z_2 + x_1^3 x_2\bigr)^3 \;+\; x_1^{19}\bigl(z_2^2 + 2 z_1^2 z_2\bigr) \;+\; t x_1^{25} \;=\; 0.
  \end{aligned}$$
  - **4-Fold Upgrade `BOSS-R22-1B+` in $\mathbb{A}^6_{E_0}$ ($\dim = 4 > 3$, ZERO linear base variable!):** Replace $x_2$ everywhere by $u = x_2^2 + x_3^2 + x_4^2$!
- **Verified Adversarial Properties (`1B-1..5`):**
  1. **Smooth with Exact $K_2$-Point $P_* \in (W_{\mathrm{1B}}^{\mathrm{sm}} \cap \mathfrak{m}_w^4)(K_2)$:** $\det \frac{\partial(F_1, F_2)}{\partial(z_1, z_2)} = x_1^{38}(z_1 z_2 + \dots) \neq 0$ (val $(40, 2/3)$); cube root $w(R_i^{1/3}) = (7, 2/9) > (4, 4) = 2 w(\partial_{z_i} \tilde{G}_i)$ gives a strictly contracting Hensel fixed point $P_* \in K_2^4$ (and $(7, 4/9) > (4, 8)$ for `1B+`!).
  2. **Part-A Linear $z_i$-Inversion 100% KILLED:** $E_{\mathrm{new}, i} = w_i^3 + x_1^{19}(z_i^2 \pm z_i z_j^2) + t x_1^{25}$ has $J_{(z_1, z_2)}(0, 0) \equiv \mathbf{0}$ (quadratic + coupled cubic + non-cube imperfect tail $t x_1^{25}$).
  3. **Exact `#332 R21-T1-3` Part-B Non-Cube Obstruction Verified Live mod $\tau^{45}$:** Along the 1D Dedekind normalization $(x_2(\tau), S_1(\tau), S_2(\tau)) \in \mathbb{F}_3[[\tau]]^3$ of $C_\Delta$,
     $$\left(\frac{w_2}{w_1}\right)^3 \;=\; \left(\frac{S_2(\tau)}{S_1(\tau)}\right)^2 \cdot (1 + O(x_1)) \;=\; 1 + 2\tau^4 + O(\tau^5) \;\notin\; \bigl(E_0((\tau))^\times\bigr)^3 \qquad (4 \not\equiv 0 \pmod 3)!$$
  - **Target:** Crack BOTH `BOSS-R22-1B` (0 blowups or `#151`-legal dim-2 `CJS-2009`) AND `BOSS-R22-1B+` ($\dim = 4$, 0 ambient blowups!) with an exact $E_0[[t]]$-point verifying BOTH verbatim equations and live non-cube $t x_1^{25}$!

---

### Track Y2 (`@p1-degp2-closure`): Pillar-1 Moonshot — Uniform Singular-Point Zoom Depth & Non-Decouplable $n = 3$ Surfaces

#### 3. `BOSS-R22-2A` (Wild Char-2 $p \mid d$ Non-Constant-Coeff Artin–Schreier Multi-Scale Nested-Zoom $n = 2$ Curve, ALL $1 \le k < m$)
- **Explicit Polynomial over $L = \mathbb{F}_2((t))$:**
  Set $s := X + t^k$, $c_1(X) := t^k s$, $c_0(X) := c_1^2(1 + c_1^2)$, and define:
  $$\begin{aligned}
  P(X, Y) &\;:=\; Y^2 \;+\; (1 + t^{2m+1}) c_0 \;+\; t^{2m+1} c_1^4 \;+\; t^{3m+1} c_1^2 \;+\; t^{4m+1}, \\
  Q(X) &\;:=\; (1 + t^{2m+1}) c_1 \;+\; t^{3m+1}, \\
  H_{k, m}^{\mathrm{AS\text{-}zoom}}(X, Y) &\;:=\; P(X, Y)^2 \;+\; c_1(X)\, P(X, Y)\, Q(X) \;+\; c_0(X)\, Q(X)^2 \;\in\; \mathbb{F}_2[t][X, Y].
  \end{aligned}$$
  Equivalently, $H_{k, m}^{\mathrm{AS\text{-}zoom}} = \operatorname{Norm}_{\alpha \in \operatorname{Roots}(Y^2 + c_1 Y + c_0)}\!\bigl((Y + \alpha)^2 + t^{2m+1}((\alpha + c_1^2)^2 + t^m(\alpha + c_1^2) + t^{2m})\bigr)$.
- **Verified Adversarial Properties (`2A-1..5`):**
  1. **100% Globally Pointless on ALL of $L^2 = \mathbb{F}_2((t))^2$** for EVERY $1 \le k < m$:
     - At $s = 0$ ($X = t^k$): $H = (Y^2 + t^{4m+1})^2 \neq 0$;
     - When $M = Y^2 + c_1 Y + c_0$ splits over $L$: $D(\alpha) = t^{2m+1}(Z^2 + t^m Z + t^{2m})$ has strictly ODD finite valuation vs. EVEN $(Y + \alpha)^2$;
     - When $M$ is irreducible over $L$: proportionality of $A(\alpha) = 0$ and $M(\alpha) = 0$ forces $c_1 = t^{3m+1}/(1 + t^{2m+1})$ (val $3m+1$), reducing the constant-term equation to $Y^2 = t^{4m+1} + O(t^{6m+2})$ (EVEN vs. ODD — impossible!).
  2. **Wild $p \mid d$ ($\partial_Y H \equiv 0$, $\deg_Y = 4$) with TWO Nested Singular-Point Zooms:** Deep inseparable zoom at $(X, Y) = (t^k, 0)$ (depth $k$, val $8m + 2$ EVEN!) AND a second nested zoom at $Q(X) = 0$ ($s = t^{3m+1-k}/(1 + t^{2m+1})$, depth $3m + 1 - k$, val $8m + 2$ EVEN!).
  3. **Separated-Depth Wild Char-2 AS Branches & NO Parity Shortcut:** On the split annulus $c_1 = 1 + t^r$ ($1 \le r \le m$), $v(D(\alpha_+)) = 2m + 1$ vs. $v(D(\alpha_-)) = 2m + 1 + 2r$ (unbounded depth gap $2r$ up to $2m \to \infty$!), and $v(H(X, \alpha_+)) = 2m + 1$ (**ODD**) vs. $8m + 2$ (**EVEN** at $X = t^k$) — NOT covered by $p \neq 2$ `CONJUGATE-TRACE-NORM-SPLIT`, and ZERO global parity shortcut!

#### 4. `BOSS-R22-2B` (Non-Decouplable Coupled $n = 3$ Surface over $L^3 = \mathbb{F}_3((t))^3$, ALL $1 \le k < m$)
- **Explicit Polynomial over $L = \mathbb{F}_3((t))$:**
  Set $u(X, Y) := (1 + t^2 X^2)(1 + t^{2k+2} Y^2) + t^{2k+3} X Y$ and $w(X, Y) := 1 + t X + t^{k+1} Y$:
  $$H_{k, m}^{\mathrm{surf3}}(X, Y, Z) \;:=\; \Bigl(Z^2 + t^{2k} u(1 + t^{2m+1}) + t^{4m+1} + t^{2m+1} t^{2k} w^2\Bigr)^2 \;-\; t^{2k} u \Bigl(Z + t^{2m+1} t^k w\Bigr)^2 \;\in\; \mathbb{F}_3[t][X, Y, Z].$$
- **Verified Adversarial Properties (`2B-1..5`):**
  1. **100% Globally Pointless on ALL of $L^3 = \mathbb{F}_3((t))^3$** for EVERY $1 \le k < m$: For all $(a, b) = (v(tX), v(t^{k+1}Y)) \in \mathbb{Z}^2$, $v(t^{2k+3} X Y) = k + 1 + a + b > 2\min(0, a) + 2\min(0, b) = v((1 + t^2 X^2)(1 + t^{2k+2} Y^2))$, so $v(u(X, Y))$ is ALWAYS finite and EVEN. On split $(X, Y)$, both factors $(Z \mp t^k \sigma)^2 + t^{2m+1}(t^{2m} + (\pm t^k \sigma - t^k w)^2)$ are EVEN + strictly ODD; on inert $(X, Y)$, $Q = 0 \implies P = (\text{EVEN}) + (\text{ODD}) \neq 0$!
  2. **Irreducible Non-Decouplable $u(X, Y)$ & 2D Split/Inert/Split Checkerboard:** $Y$-discriminant $\Delta_Y(X) = t^{2k+2}(t^{2k+4} X^2 + 2(1 + t^2 X^2)^2)$ is NOT a square in $L[X]$ ($\Delta_Y(0)/t^{2k+2} = 2$ non-square!). Across $(v(tX), v(t^{k+1}Y))$, $u$ is a square at $(0, 0)$ (flipping back from $2 \cdot 2 \equiv 1 \pmod 3$!) AND $(\neq 0, \neq 0)$, inert on the two axes!
  3. **Coupled Diagonal Deep-Floor Curve, Separated Depths, & NO Parity Shortcut:** Deep floor $4m + 2k + 1$ (ODD) persists along the coupled curve $X + t^k Y = 0$ AND reappears on the $(v(tX) = 0, v(t^{k+1}Y) = 0)$ torus corner ($tX = 1, t^{k+1}Y = -1$), vs. shallow branch $2m + 4k + 1$ (gap $2(m - k) \to \infty$!) and $v(H(0, 0, 0)) = 4k$ (**EVEN**)!
  - **Target:** Certify BOTH `BOSS-R22-2A` (Global-$L^2$) and `BOSS-R22-2B` (Global-$L^3$) in Zero-Krull $R_\gamma^{\mathrm{alg}}$ with strictly **$O(1)$** switches, Frobenius power, and Chvátal rank independent of $(k, m) \to 1000$!

---

## Phase B — Complete Round-22 Adversarial Audit Ledger (`4/4` Tracks SEALED — CLEAN PASS!)

All **4** Round-22 tracks (`H1`, `H2`, `Y1`, `Y2`) and all **4** Phase-A Bosses (`BOSS-R22-1A / 1A+`, `BOSS-R22-1B / 1B+`, `BOSS-R22-2A`, `BOSS-R22-2B`) underwent full adversarial verification with exact zero-float falsifiers (`PB-1..6` in [lab_r22_redteam.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r22_redteam.py), plus Track H1–H2 formal reports in [audit_swarm2_r22_p2_discrete_r4.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r22_p2_discrete_r4.md), [audit_swarm2_r22_p1_coarsening_conj.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r22_p1_coarsening_conj.md), and [audit_swarm2_r22_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r22_checks.py)). **8/8 catches (`2` on H1, `0` on H2, `3` on Y1, `3` on Y2) were raised, patched, independently re-verified, and SEALED.**

| Track / Agent | Audited Deliverables | Catches Raised & Resolved | Boss Knockout Verdict | Final Audit Verdict |
| :--- | :--- | :---: | :--- | :---: |
| **H1 (`@p2-slicing-m3`)** | [DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md) + [verify_p2_discrete_r4_hahn.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_discrete_r4_hahn.py) (`60/60`) | **`2/2` SEALED** (`R22-H1-1`: negative-$M$ remark falsifier & fix + `Suite 2D` regression; `R22-H1-2`: explicit Hahn product $\mathbf{H}_{i \in I} \mathbb{Z}$ wording) | Hardening track (no Boss) | **SEALED CLEAN PASS** (`#350`) |
| **H2 (`@p1-varprec-repair`)** | [ZERO_AKE_COARSENING_AND_CONJUGATE_SPLIT.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/ZERO_AKE_COARSENING_AND_CONJUGATE_SPLIT.md) + [verify_p1_coarsening_conj_split.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_coarsening_conj_split.py) (`92/92`) | **`0/0` SEALED** (clean pass on first audit!) | Hardening track (no Boss) | **SEALED CLEAN PASS** (`#346`) |
| **Y1 (`@moonshot-bee`)** | [LAB_R22_CLOSE_R4_NONDISCRETE_WILD.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R22_CLOSE_R4_NONDISCRETE_WILD.md) + [lab_r22_close_r4_nondiscrete_wild.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r22_close_r4_nondiscrete_wild.py) (`38/38`) | **`3/3` SEALED** (`R22-Y1-1a/1b`: `L9-C` tied-$k_*$ cancellation & sole-pivot slicing falsifiers + $d = 4$ vs $d \ge 5$ scope + `Exp 2C` regressions; `R22-Y1-2`: `COUPLED-HAHN-NONLINEAR-DIFF-SHIFT` $k \ge 3$ scope fix; `R22-Y1-3`: removed hidden char-$p$ AKE `$E_0 \equiv \mathbb{F}_p((t))$` in `ZGROUP-COARSENING-DIVISIBLE` + `L9-B/D` guards) | **`BOSS-R22-1A` (`L9-B` + `L9-D` mod $t^{290}$) + `1A+`, `BOSS-R22-1B` (mod $t^{360}$), 4-fold `BOSS-R22-1B+` (mod $t^{465}$)** — ALL **100% VERIFIED GENUINE** in `0` blowups! | **SEALED CLEAN PASS** (`#356`) |
| **Y2 (`@p1-degp2-closure`)** | [LAB_R22_UNIFORM_PHI2_AND_WILD_AS_LOOPS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R22_UNIFORM_PHI2_AND_WILD_AS_LOOPS.md) + [lab_r22_uniform_phi2_and_wild_as_loops.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r22_uniform_phi2_and_wild_as_loops.py) (`58/58`) | **`3/3` SEALED** (`R22-Y2-1` **CRITICAL**: `BOSS-R22-2A` Region II `P7/P8` deep-pole failure at $v(c_1) \in \{-8,-10,-12\}$ cured via direct pole-invariant $M_{\mathrm{pole}} = M + t^{2m+1} c_1^2(1+c_1)$ shift + live deep-pole regressions + explicit `E2` & `18`-gen tally; `R22-Y2-2`: §2.2 overclaim fixed to exact $(K^*)^2$-square peeling normal form without false $t \cdot \text{square}$ removal or $t^{-3} \to t^{-1}$ telescoping; `R22-Y2-3`: 4 proof/syntactic fixes in §1.1, §1.2, §2.1, §3) | **`BOSS-R22-2A`** (`18` gens, `15/0` patches, Global-$L^2$, pole-invariant via `M_pole`) & **`BOSS-R22-2B`** (`29` gens, `41/0` leaves, 9-cell 2D checkerboard, Global-$L^3$, stress-tested at deep poles $v = -20$) — BOTH **100% VERIFIED GENUINE**! | **SEALED CLEAN PASS** (`#359`) |

### Key Phase-B Catch Regressions Independently Verified (`PB-1..6` in `lab_r22_redteam.py`)
1. **`PB-1` (`R22-Y1-1a`):** $F(x_1, x_2, z) = x_1^2(x_1 - x_2) + z^3$ over $\mathbb{F}_3((t))$ at $P_* = (t, t + t^4, t^2)$ exhibits exact chain-rule cancellation $x_1 \partial_{x_1} F + x_2 \partial_{x_2} F \equiv 0$, raising $\mu' = 0 > -1 = \mu - m v_c$ unless $k_* = c$ is the strict minimizer.
2. **`PB-2` (`R22-Y1-1b`):** $F' = t x_4 + z^2 + t^{100} z + t^3(1 + x_1 + x_2 + x_3)$ over $\mathbb{F}_2((t))$ has $\mu' = w(\partial_{x_4} F') = 1 < 2 = \delta_{\mathrm{br}}(x_4)$, yet slicing $x_4 = 0$ leaves $z^2 + t^{100} z + t^3(1 + O(t)) = 0$ with unique minimum valuation for every $v(z) \in [-20, 120]$ (zero roots in $\mathbb{F}_2((t))$), confirming slice-avoiding pivot disjointness $\mu'_{\neq j} < \delta_{\mathrm{br}}(x_j')$.
3. **`PB-3` (`R22-Y1-2`):** Dimension/rank check confirming $k + 2 = 4 = 2k$ at $k = 2$ vs. $k + 2 = 5 < 6 = 2k$ at $k = 3$ in Regime II and rank $\le 5 < 6$ in multi-row $w_1$-swap.
4. **`PB-4` (`R22-Y2-1` CRITICAL):** Exact $\mathbb{F}_2((t))$ Laurent verification of ALL 3 deep-pole falsifiers on unpatched `BOSS-R22-2A` Region II (`(t^{-10}, t^{-15})`: `P7` vanishes mod $t^5$; `(t^{-8}, t^{-12}+t^{-10})`: `P7` pole order 2; `(t^{-12}, t^{-18}+t^{-15})`: `P8` pole order 7) AND exact unit-perturbation verification (`v(H/D) = 0`, `v(H/D - 1) >= 1`) after the $M_{\mathrm{pole}} = M + t^{2m+1} c_1^2(1 + c_1)$ shift.
5. **`PB-5` (`R22-Y2-2`):** Exact valuation-parity verification that $t^{-3} + t^{-1} \notin \wp(\mathbb{F}_2((t)))$ and $t X^{2k}$ cannot be peeled by $g^2 + g$ over imperfect $K^*$.
6. **`PB-6` (`R22-Y2-3c`):** Exact evaluation of `C4(u)` generator $B_-(u) = u/(t + u^2)$ at $u = 1$ gives $1/(1+t) \equiv 1 \pmod t$ (`v = 0`), proving explicit $t R_\gamma$ perturbations on both branches require the square-root scale switch $Y_e / s_e(X_e)$.
