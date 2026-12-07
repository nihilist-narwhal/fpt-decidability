# Round 33 Division-A "Think Big" Adversarial Red-Team Specification & Verification Harness (`LAB_R33_REDTEAM_BIGA.md`)

- **Referee:** `@ref-big-a` (Division-A Hostile Referee · Round 33 "Think Big" Grand Tracks `G1`, `G2`, `G3`)
- **Companion Standalone Zero-Float Verifier:** [lab_r33_redteam_biga.py](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py) (`1,419` lines, `46` defs, `25/25` Phase-A checks PASS)
- **Exact Machine Gate:** `python3 -u -W error lab/lab_r33_redteam_biga.py` $\implies$ **`LAB_R33_REDTEAM_BIGA_PASS g1=5 g2a=5 g2b=5 g3a=5 g3b=5 total=25`** (`EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD = []`, `UNUSED_DEFS = []`, `DEAD = {}`, `UPARAM = {}`, `BARE_EX = []`, `OR_TRUE = []`, `ASSERT_TRUE = []`).
- **Scope & `#151` Guardrails:** Strictly pure `(A1) + (A2)` $\subseteq T_{\mathrm{imp}}$ (ZERO $T_p$, ZERO Krull's theorem in certificate proofs, ZERO char-$p$ AKE, ZERO resolution of singularities, ZERO `(A5)` in certificates, ZERO `0/0` basepoints). File-disjoint strictly inside `lab/LAB_R33_REDTEAM_BIGA.md` and `lab/lab_r33_redteam_biga.py`.

---

## §0. Grand Track Boss Matrix & Acceptance Criteria

| Track & Builder | Boss ID | Prime / Dim / Deg | Core Structural Wall & Adversarial Trap | Exact Contract Range / Pairs | Anchor |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **`G1` (`@g1-roquette-zr`)** | **`BOSS-R33-G1`** (`G1a` + `G1b`) | `G1a`: $p \in \{2, 3, 5\}$; `G1b`: $p = 5, n = 3, D = 6, m_Z = 5$ | `G1a`: 3-prong phantom-valuation test (pure $\gamma_p$ without `C2`; Abhyankar $[E:E^p] = p^{n+1} > p$; radical-hull wild AS defect $\delta = p$). `G1b`: 3-var blind non-monic curved $H = Y - b X^2$ + AS quintic + `1 + t X Y Z` unbounded trap! | `c = t^3 b^2 d`, `m >= 2k + 3`, `(1, 5), (1, 7), (2, 7), (2, 9)` | [verify_boss_r33_g1](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L555-L776) |
| **`G2` (`@g2-t17-to-phi2`)** | **`BOSS-R33-G2`** (`G2a` + `G2b`) | `G2a`: $p = 5, D = 12, m_1 = 10$; `G2b`: $p = 2, D = 9, m_1 = 8$ | `G2a`: Real-rootless `Q_6` ($v(Q_6) = 5\min(v_X, v_Y)$) + wide-annulus crossover + $\mathbb{F}_{25}$-conjugate `Obs-W2-Ghost` collision ($R_0 = -1$ off $\mathbb{F}_5$). `G2b`: Char-2 `T17` compile test (`GaloisNormCollapse` `(W^2+W+1)^4` + blind peel `Y + t b^2` + all 7 `Lucas`/`O1-d8` powers + `8m+3` fractional floor)! | `c = t^5 b^2 d`, `m >= 2k + 5`, `(1, 7), (1, 9), (2, 9), (2, 11)` | [verify_boss_r33_g2a](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L832-L931), [verify_boss_r33_g2b](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L971-L1059) |
| **`G3` (`@g3-defect-tower`)** | **`BOSS-R33-G3`** (`G3a` + `G3b`) | `G3a`: $p = 3, D = 6, r = 2$; `G3b`: $p = 2, D = 9, m_1 = 8, e = 2, r = 2$ | `G3a`: Strictly $Y$-monic coupled dynamic-$\beta_k$ $K_{\mathrm{surv}} = 2 > 1$ survival + nontrivial $\{v(\Delta) \ge 1\}$ branch locus (`{0, 1} mod 3` vs `2 mod 3`). `G3b`: Genuine `W1(2)` ($e = 2, Q_2^4$) coupled $Q_2^2 + Q_2$ tower splitting to $\mathbb{F}_4$-conjugate `(U_1^2+U_1+1)^2` vs `U_1^2(U_1+1)^2` (`{0, 1} mod 4` vs `3 mod 4`)! | `G3a`: `c = t^{26} b^2 d`, `(1,28),(1,30),(2,30),(2,32)`; `G3b`: `c = t^{11} b^2 d`, `(1,13),(1,15),(2,15),(2,17)` | [verify_boss_r33_g3a](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L1093-L1234), [verify_boss_r33_g3b](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L1281-L1391) |

### Universal Blind-Knockout Audit Contract (Required for ALL 3 Builders)
Every builder's `Suite 4` knockout MUST satisfy ALL six requirements below (failure on any item triggers an automatic Phase-B catch):
1. **100% Blind Recovery:** Reconstruct the shifted tube coordinates, branch/peel shifts, and/or floor parameters dynamically from the **raw expanded polynomial** via Hasse–Schmidt derivatives / resultant / root extraction — ZERO hardcoded shifts or identity shortcuts!
2. **Formal-Rank-3 Zero-Basepoint Certificate:** Assemble the full `rf_eq` (or `frf_eq`) certificate in Formal-Rank-3 polynomial variables (separating $t$, $b$, $d$, and spatial coordinates $\mathbf{X}$) with **100% explicit $\mathcal{O}_{K^*}$-ring remainders $R_i$ on ALL active leaves**, **ZERO empty-leaf cheats** (every claimed empty leaf MUST carry an exact `rf_eq` proof that $W_i \in t R_\gamma$ or $W_i = 0$), and **ZERO `0/0` basepoints** (every primitive denominator explicitly verified nonzero at origin $\mathbf{X} = \mathbf{0}$ AND nonvanishing across all bounded $\mathbb{F}_p$-specializations).
3. **Non-Tautological Live Laurent Verification:** Evaluate the **assembled** rational certificate (not a proxy!) in truncated $\mathbb{F}_p((t))$ across ALL contract `(k, m)` pairs AND non-monic arbitrary-unit specializations (e.g. $b = u_b t^k (1 + \dots), c = u_c t^m (1 + \dots)$), hitting EVERY active leaf non-vacuously.
4. **Live Unbounded Root Witness:** Dynamically Hensel-lift the specified unbounded root in $L^n \setminus \mathcal{O}_L^n$ directly against the raw expanded Boss polynomial, proving `Global-(K^*)^n` is `[False]` and `Bounded-\mathcal{O}_{K^*}^n` is sharp.
5. **Exact `#151` Legality & Epistemic Hygiene:** Zero Krull's theorem in certificate construction, zero $T_p$, zero `(A5)`, zero char-$p$ AKE, zero RoS, and strictly honest `[Proved here]` / `[Obstruction]` / `[Open]` tags.
6. **Zero-Float AST Gate:** Standalone Python 3.12 (`python3 -u -W error`), `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `UNUSED_DEFS = []`, `DEAD = {}`, `UPARAM = {}`, `EXIT = 0`, `100%` valid markdown links.

---

## §1. `BOSS-R33-G1` — Roquette Kochen-Holomorphy Phantom-Valuation Stress Test & 3-Var Blind Boss (`@g1-roquette-zr`)

### §1.1 Part `G1a`: 3-Prong Phantom-Valuation Stress Test (`[Obstruction]` / Required Diagnosis)
To prove a genuine local-to-global Zariski–Riemann / Roquette theorem inside pure `(A1) + (A2)` (without smuggling Krull's theorem or `$T_p$`!), `@g1-roquette-zr` MUST explicitly address and resolve **all three** phantom-valuation obstructions verified in [verify_boss_r33_g1](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L555-L776):

1. **`G1a-1` (Pure $\gamma_p$ Without `C2` Fails $\kappa_w = \mathbb{F}_p$):**
   - At $p = 5$, $F(X) = X^2 - 2$ (`DDF = [2]`) has $\max_{\mathcal{O}_{K^*}} v(F) = 0$; yet on $\kappa_w = \mathbb{F}_{25} = \mathbb{F}_5[U]/(U^2 - 2)$, **all $25/25$ elements** $u \in \mathbb{F}_{25}$ satisfy $q_5(u^5 - u) = (u^5 - u)^2 - 1 \neq 0$, so $\gamma_5(u) \in \mathcal{O}_w$ identically while $w(F(U)) \ge 1 > 0$.
   - Similarly at $p = 2$, $F(X) = X^3 + X + 1$ (`DDF = [3]`) has $\max_{\mathcal{O}_{K^*}} v(F) = 0$; yet on $\kappa_w = \mathbb{F}_8 = \mathbb{F}_2[U]/(U^3 + U + 1)$, **all $8/8$ elements** $u \in \mathbb{F}_8$ satisfy $q_2(u^2 + u) = (u^2 + u)^2 + (u^2 + u) + 1 \neq 0$, so $\gamma_2(u) \in \mathcal{O}_w$ while $w(F(U)) \ge 1 > 0$.
   - *Requirement:* `C2_Q` unit-inversion primitives MUST be included alongside `C4` and $\gamma_p$ to enforce $\kappa_w = \mathbb{F}_p$.
2. **`G1a-2` (Abhyankar $\operatorname{rr} = n$ Excess $p$-Degree $[E : E^p] = p^{n+1} > p$ in $K^*(\mathbf{X})$):**
   - On $K^*(X, Y)$ over $p = 3$ with lexicographic Abhyankar valuation $w(t) = (0, 0, 1), w(X) = (0, 1, 0), w(Y) = (1, 0, 0)$, **every** `C4`, `C2_Q`, and $\gamma_p$ generator stays integral in $\mathcal{O}_w$, YET $E = (K^*(X, Y), w)^h$ violates `(A1)` because $[E : E^p] = p^3 > p$: for every $Y_0, Y_1, Y_2 \in \mathcal{O}_{K^*}[X, Y]$, $X - (Y_0^3 + t Y_1^3 + t^2 Y_2^3)$ retains the uncancelled $(0, 1, 0)$ term so $w \le w(X) < \infty$, whereas in every model of `(A1)` this equation vanishes everywhere.
   - *Requirement:* `@g1-roquette-zr` MUST explain cleanly how Abhyankar valuations $\operatorname{rr} = n$ (despite $[E : E^p] = p^{n+1} > p$) are killed unconditionally on bounded polynomials without invoking `(A1)` on $K^*(\mathbf{X})$.
3. **`G1a-3` (Curing Excess $p$-Degree via $E_{\mathrm{rad}}$ Triggers Wild Artin–Schreier Defect $\delta = p$):**
   - Passing to the $p^\infty$-radical hull $E_{\mathrm{rad}} := \bigcup_{k \ge 1} K^*(s^{1/p^k})$ restores $[E_{\mathrm{rad}} : E_{\mathrm{rad}}^p] = p$ and $\mathbb{Z}$-group divisibility $\Gamma / \mathbb{Z} w(t)$, **YET** creates explicit **immediate wild Artin–Schreier defect $\delta = p$** ($e = 1, f = 1$) for $p \in \{2, 3, 5\}$ on $P_{\mathrm{def}}(Z) = Z^p - s^{p-1} Z - s^{p-1}$ along $Z_k = \sum_{j=1}^k s^{1 - 1/p^j}$, where $P_{\mathrm{def}}(Z_k) = -s^{p - 1/p^k}$ strictly increases in valuation for $k = 1..5$ while $Z_{k+1} \notin E_k$.
   - *Requirement:* Isolate with total honesty the exact residual valuation strata (Abhyankar $\operatorname{rr} = n$ vs. intermediate/immediate $\operatorname{rr} < n$ defectless vs. defective towers) in `(A1) + (A2)`.

### §1.2 Part `G1b`: Verbatim 3-Variable Non-Monic Curved AS-Quintic Boss ($p = 5, n = 3, D = 6, m_Z = 5$)
In variables $(t, X, Y, Z)$ over $\mathbb{F}_5$, with $H(X, Y) := Y - b X^2$ and $S_{\mathrm{curve}}(X) := t b^5 X^{10} (1 + t X)$, define
$$F_{k, m}^{\mathrm{33G1b}}(X, Y, Z) \;:=\; \bigl(1 + t X Y Z\bigr)\Bigl(Z^5 - H(X, Y)^4 Z + 2 H(X, Y)^5 + S_{\mathrm{curve}}(X)\Bigr) \;+\; t^2 b^5 X^9 Y^2 Z^4 \;+\; t^2 c^5,$$
with Formal Rank-3 parameterization $c = t^3 b^2 d$ ($b = \pi_k$, $c = \pi_m$, $k \ge 1$, $m \ge 2k + 3$, contract pairs `(1, 5), (1, 7), (2, 7), (2, 9)`).

- **Sharp Domain & Properties ([build_boss_r33_g1b](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L514-L552)):**
  - Non-monic $\deg_Z = 6$ (`[Z^6] = t X Y`), exact Weierstrass degree $m_Z = 5 = p$ (`[Z^5] = 1`), `[Z^4] != 0`, $\deg_X = 12$, irreducible Artin–Schreier core $W^5 - W + 2$ (`DDF = [5]`).
  - Strictly **`Bounded-\mathcal{O}_{K^*}^3`** (`Global-(K^*)^3` is **`[False]`** via the live unbounded simple Hensel root $(1, 1, -t^{-1} + t^{5k+2} + \dots) \in L^3 \setminus \mathcal{O}_L^3$).
  - Multi-regime staircase across ALL 4 contract pairs: `(1, 1, 1)` $\to 0$, `(1, b, b)` $\to 5k$, `(1, b, 0)` $\to 5k + 1$, `(t, b t^2, 0)` $\to 5k + 11$, `(t^m, b t^{2m}, 0)` $\to 5m + 2$, `(0, 0, 0)` $\to 5m + 2$.
  - Arbitrary-rank pointlessness on $\mathcal{O}_{K^*}^3$: $v(F^{\mathrm{33G1b}}) = \min(5\min(v(Z), v(H)),\; 1 + 5 v(b) + 10 v(X),\; 2 + 5 v(c))$ sits in $\{0, 1\} \pmod 5$ everywhere on the core vs. floor $2 \pmod 5$, with $t^2 b^5 X^9 Y^2 Z^4$ strictly subdominant everywhere on $\mathcal{O}_{K^*}^3$ by AM-GM.

---

## §2. `BOSS-R33-G2` — Compiling `T17` Into Pure `(A1)+(A2)` (`@g2-t17-to-phi2`)

### §2.1 Part `G2a`: Real-Rootless Wide-Annulus Non-Monic `Obs-W2-Ghost` ($p = 5, D = 12, m_1 = 10, e_1 = 2$)
In variables $(t, X, Y)$ over $\mathbb{F}_5$, set:
$$Q_6(X, Y) \;:=\; t^4 Y^6 \;+\; \Bigl((Y - X)^3 + 2 X^2(Y - X) + X^3\Bigr)\Bigl((Y - X)^2 + 3 X^2\Bigr) \;+\; t^6 X^5,$$
$$R_0^{\mathrm{hom}}(X, Y) \;:=\; 3 (Y - X)^4 + 3 X (Y - X)^3 + 4 X^3 (Y - X) + 2 X^4, \qquad S_b(X) \;:=\; b X,$$
$$F_{k, m}^{\mathrm{33G2a}}(X, Y) \;:=\; Q_6(X, Y)^2 \;+\; S_b(X)^2 R_0^{\mathrm{hom}}(X, Y) \;+\; t S_b(X) Y^5 Q_6(X, Y) \;+\; 2 t c^2,$$
with Formal Rank-3 $c = t^5 b^2 d$ ($k \ge 1, m \ge 2k + 5$, contract pairs `(1, 7), (1, 9), (2, 9), (2, 11)`).

- **Adversarial Traps & Sharp Properties ([verify_boss_r33_g2a](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L832-L931)):**
  - Non-monic $\deg_Y = 12$ (`[Y^{12}] = t^8`), exact Weierstrass $m_1 = 10 = 2p$ (`[Y^{10}] = 1 + \dots`), multiplicity $e_1 = 2 < p$.
  - **ZERO real bounded sheets on $Q_6 = 0$:** Since $U^3 + 2 U + 1$ (`DDF = [3]`) and $U^2 + 3$ (`DDF = [2]`) have zero $\mathbb{F}_5$-roots, $v(Q_6(x, y)) = 5\min(v(x), v(y))$ identically on $\mathcal{O}_{K^*}^2$!
  - **Full $\mathbb{P}^1(\mathbb{F}_5)$ Anisotropy + True $\mathbb{F}_{25}$-Conjugate `Obs-W2-Ghost` Collision:** Along $Y = X(1 + U)$, $R_0^{\mathrm{hom}}(1, 1 + U) = 3 U^4 + 3 U^3 + 4 U + 2 \in \{2, 3\} = \mathrm{NS}_5$ on ALL $U \in \mathbb{F}_5$, AND $[Y^4] R_0^{\mathrm{hom}} = 3 \in \mathrm{NS}_5$ protects $v(Y) < v(X)$ (guaranteeing $(P_5(U)^2 + c_{\mathrm{sc}}^2 R_0) \neq 0$ across the wide-annulus crossover $v(Q_6^2) = v(S_b^2 R_0^{\mathrm{hom}}) = 10$ at $k = 2, X = t$ AND $1 + 3 c_{\mathrm{sc}}^2 \neq 0$ at $(t^{2k}, t^k) \to \min(10k, 2m+1)$!), **YET** over $\mathbb{F}_{25} = \mathbb{F}_5[\theta]/(\theta^2 + 3)$, $R_0^{\mathrm{hom}}(1, 1 + \theta) \equiv 4 \equiv -1 \pmod 5$, creating the ghost collision $W^2 - 1 = 0$ **solely on the non-real $\mathbb{F}_{25}$-conjugate bounded sheets**!
  - Strictly **`Bounded-\mathcal{O}_{K^*}^2`** with live unbounded Hensel root $(t^{-(6k+2)}, 4 t^{-(5k+5)} + \dots) \in L^2 \setminus \mathcal{O}_L^2$, multi-regime staircase `0 -> 8/10 -> 2k+12 -> 8k -> min(10k, 2m+1) -> 2m+1`, and arbitrary-rank `EVEN` vs `ODD` (`2m+1`) separation.

### §2.2 Part `G2b`: Char-2 Non-Monic Prime-Power $D = 9, m_1 = 8 = 2^3$ `T17` Pure `(A1)+(A2)` Compiler Stress Test
In variables $(t, X, Y)$ over $\mathbb{F}_2$, set $W_1(Y) := Y + t b^2$ and $P_2(X, Y) := W_1^2 + b X W_1 + b^2 X^2$:
$$F_{k, m}^{\mathrm{33G2b}}(X, Y) \;:=\; \bigl(1 + t X Y\bigr)\Bigl(P_2(X, Y)^4 + t c W_1^7 + t c^2 W_1^6 + t^2 c^3 W_1^5 + t^2 c^4 W_1^4 + t^2 c^5 W_1^3 + t^3 c^6 W_1^2 + t^3 c^7 W_1\Bigr) \;+\; t^3 c^8,$$
with Formal Rank-3 $c = t^5 b^2 d$ ($k \ge 1, m \ge 2k + 5$, contract pairs `(1, 7), (1, 9), (2, 9), (2, 11)`).

- **Adversarial Traps & Sharp Properties ([verify_boss_r33_g2b](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L971-L1059)):**
  - Non-monic $\deg_Y = 9$ (`[Y^9] = t X`), exact Weierstrass $m_1 = 8 = 2^3$ (`[Y^8] = 1 + t^2 c X`), testing `T17`'s `GaloisNormCollapse` (`(W^2 + W + 1)^4` at $X = 1, Y = b W$ hitting $8k$) + **blind peel shift** $W_1 = Y + t b^2$ (note origin `(0, 0)` stalls at `16k + 8`, while `(t^{k+2}, t b^2)` hits `16k + 16`) + **all 7 active `Lucas-Peel` ($J \in \{7, 6, 5, 3\}$) and `O1-d8` ($J \in \{4, 2, 1\}$) terms** strictly below the fractional floor `8m + 3` at `(0, t b^2 + c) -> 8m` before hitting `(0, t b^2) -> 8m + 3`!
  - Strictly **`Bounded-\mathcal{O}_{K^*}^2`** with live unbounded simple Hensel root $(1, t^{-1} + \dots) \in L^2 \setminus \mathcal{O}_L^2$, and arbitrary-rank `0 mod 8` vs floor `3 mod 8` separation.

---

## §3. `BOSS-R33-G3` — Universal `W1(e)` Coupled Feedback Towers (`@g3-defect-tower`)

### §3.1 Part `G3a`: Strictly $Y$-Monic Coupled Dynamic-$\beta_k$ $K_{\mathrm{surv}} = 2 > 1$ Survival + $\{v(\Delta) \ge 1\}$ Branch Locus ($p = 3, D = 6$)
In variables $(t, X, Y)$ over $\mathbb{F}_3$, set $\Delta(X) := X^6 (1 + t^3 X)$, $Q_2(X, Y) := Y^2 - \Delta(X)$, and $S(X) := t^{14} b X^3$:
$$F_{k, m}^{\mathrm{33G3a}}(X, Y) \;:=\; Q_2(X, Y)^3 \;+\; \Bigl(S(X)^3 \Delta(X) + S(X)^2 t^3 \Delta(X)^2 Q_2(X, Y)\Bigr) Y \;+\; t^{3k + 50} X^{15} Y^5 \;+\; t^2 c^3,$$
with Formal Rank-3 $c = t^{26} b^2 d$ ($k \ge 1, m \ge 2k + 26$, contract pairs `(1, 28), (1, 30), (2, 30), (2, 32)`).

- **Adversarial Traps & Sharp Properties ([verify_boss_r33_g3a](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L1093-L1234)):**
  - Strictly $Y$-monic of degree $D = 6 = 2p$ (`[Y^6] = 1`, `[Y^5] != 0`), with nontrivial branch locus $\{v(\Delta(X)) \ge 1\} = \{v(X) \ge 1\}$ breaking naive unit-square $N_F$ (`Delta(0) = 0`).
  - Breaks R32 `Thm M1-2(C)`'s $K_{\mathrm{surv}} \le 1$ bound: at $X = 1$, $N_F$ survives **two** $p$-divisible steps ($N_2/t^6 \equiv (W_1^2 - P^3)^3 \pmod t$) before exiting at Step 3 ($N_3 \equiv -t^2 P^{19}$), giving the live lifted trajectory `0 -> 3*sv -> 3*sv+3 -> 3*sv+4` at $X = 1$ (and `3*sv+18 -> 3*sv+30 -> 3*sv+34` at $X = t$ inside the branch locus!), before hitting `(0, 0) -> 3m + 2`.
  - Exact all-$v_x$ floor-disjoint invariant: the Step-2 gap $3 + 9 v_x$ leaves linear residual $4 + 12 v_x \equiv 1 \pmod 3$ for EVERY $v_x \ge 0$, keeping the core in $\{0, 1\} \pmod 3$ vs. floor $2 \pmod 3$ in arbitrary rank!
  - Strictly **`Bounded-\mathcal{O}_{K^*}^2`** with live unbounded simple Hensel root $(t^{-(k+5)}, 2 t^{-(12k+25)} + \dots) \in L^2 \setminus \mathcal{O}_L^2$.

### §3.2 Part `G3b`: Genuine Higher-Exponent $e = 2, r = 2$ `W1(2)` Coupled $Q_2^4 + Q_2^2 + Q_2$ Tower ($p = 2, D = 9, m_1 = 8$)
In variables $(t, X, Y)$ over $\mathbb{F}_2$, set $P(X) := 1 + t^3 X$, $Q_2(X, Y) := Y^2 + t^2 X Y + X^2 P(X)$, and $S(X) := t^8 b X^2$:
$$F_{k, m}^{\mathrm{33G3b}}(X, Y) \;:=\; \bigl(1 + t X Y\bigr)\Bigl(Q_2^4 \;+\; t^2 S^2 P^2 Q_2^2 \;+\; t^5 S^3 P^3 Q_2 Y \;+\; S^4 P^4 Y^2\Bigr) \;+\; t^3 c^4,$$
with Formal Rank-3 $c = t^{11} b^2 d$ ($k \ge 1, m \ge 2k + 11$, contract pairs `(1, 13), (1, 15), (2, 15), (2, 17)`).

- **Adversarial Traps & Sharp Properties ([verify_boss_r33_g3b](file:///home/antigravity/nihilist-narwhal/fpt-decidability/lab/lab_r33_redteam_biga.py#L1281-L1391)):**
  - Non-monic $\deg_Y = 9$ (`[Y^9] = t X`), exact Weierstrass $m_1 = 8 = 2 \cdot 2^2$ ($e = 2, r = 2$), simultaneously coupling $Q_2^4$, $Q_2^2$, and $Q_2$.
  - **2-Level $e = 2$ Step-1 Branch Splitting:** Setting $Q_2 = S P + t S U_1$ and $Y = 1 + t + t^2 Z_0$ at $X = 1$ yields the exact char-2 identity $W^4 + t^2 W^2 + (1 + t + t^2 Z_0)^2 = t^4(U_1^4 + U_1^2 + Z_0^2)$, which splits into **Sheet 1b** ($Z_0 \equiv 1 \pmod t$, anisotropic $\mathbb{F}_4$-conjugate $(U_1^2 + U_1 + 1)^2 \implies 4k + 36$) and **Sheet 1a** ($Z_0 \equiv 0 \pmod t$, $U_1^2(U_1 + 1)^2$ dropping past $t^4$ to $t^5 P^4 \implies 4k + 37$ on BOTH $U_1 = 0$ and $U_1 = 1$!), while `(0, 0)` attains the exact floor `4m + 3`.
  - Arbitrary-rank $\mathcal{O}_{K^*}^2$ pointlessness (`{0, 1} mod 4` vs. floor `3 mod 4`) and strictly **`Bounded-\mathcal{O}_{K^*}^2`** via the live unbounded simple Hensel root $(1, t^{-1} + \dots) \in L^2 \setminus \mathcal{O}_L^2$.
