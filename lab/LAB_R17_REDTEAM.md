# Round 17 Strategic Hybrid Live Red-Team Adversarial Destroyer (`LAB_R17_REDTEAM`)

- **Role:** `hostile-referee` (Dedicated Adversarial Auditor / Live Red-Team Destroyer — `CF_SPINE` Standard)
- **Verification script:** [lab_r17_redteam.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r17_redteam.py)
- **Gate status:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r17_redteam.py` $\to$ `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `UNUSED = []`, `DEAD = {}`.
- **Guardrails:** 100% `#151`-compliant (`CJS-2009` embedded resolution ONLY for $\dim \le 2$; Cossart–Piltant ONLY non-embedded for $\dim \le 3$; Lipman 1978 ONLY for $\dim = 2$); explicit Global-$L^n$ vs. $\mathcal{O}_L^n$ / $\gamma_p$-box domain tracking!

---

## Phase A — 3 Surgical Round 17 Adversarial Boss Pairs (`Suites A1–A3`, `21` exact checks)

### 1. `BOSS-R17-1A` & `BOSS-R17-1B` (`Suite A1`, `6` checks) — Target: Track Y1 (`@moonshot-bee`)

1. **`BOSS-R17-1A` (Embedded Wild Regime I-B Cancellation $F_i = U_i^p + A_i U_i + R_i$ with $R_i \notin K_2^p$, $p \in \{3, 5\}$, exact $\mathbb{Z}[\sqrt{2}]$, incomplete $E_0 = \mathbb{F}_p(t)^h$):**
   With coupled non-automorphism pair $U_1 := x_1^2 - 2 x_2^2 - x_3^2$, $U_2 := 2 x_1 x_2 - x_3 x_4 - t x_4^2$ ($\det J_{(x_1, x_2)}(U_1, U_2) = 4(x_1^2 + 2 x_2^2)$), set
   $$F_1 := U_1^p + x_3^{2p} x_4^{2p} U_1 - x_3^{p+1} x_4^p - x_3^{p+2} x_4^p, \qquad F_2 := U_2^p + x_3^{2p} x_4^{2p} U_2 - t^2 x_3^p x_4^{p+1} - x_3^p x_4^{p+2},$$
   $$H_{\mathrm{17-1A}}^{(p)}(\mathbf{x}) \;:=\; t\bigl(F_1^4 - 2 F_2^4\bigr) \;+\; t^2\, F_1 F_2\, x_3^{2p} x_4^{2p} \;+\; t^3\bigl(x_3^{6p} x_4^{6p} + t^4 x_3^{18p} + t^8 x_4^{18p}\bigr).$$
   - **Exact $K_2$-point ($K_2 w = E_0$):** At $x_{*, 3} = s^{(1, 0)}, x_{*, 4} = s^{(0, 1)}$, adjoining $\eta_1^p = x_3^{p+1} x_4^p$ and $\eta_2^p = t^2 x_3^p x_4^{p+1}$ is **totally ramified** ($e = p^2, f = 1 \implies K_2 w = E_0$!). Solving $U_1(\mathbf{x}_*) = \eta_1, U_2(\mathbf{x}_*) = \eta_2$ via $2 \times 2$ Hensel gives $w(F_1) = (p + 2, p)$, $w(F_2) = (p, p + 2)$, and $w(T_2) = (4p + 2, 4p + 2)$ (strictly dominant, **EVEN** in $\mathbb{Z}[\sqrt{2}]$, leading coeff $t^2 \in (E_0^\times)^2$!).
   - **SHATTERS `P-POWER-RADICAL-SURFACE-2D` (R16's `BOSS-R16-1A` killer!):** Slicing onto $S_U = \{U_1 = U_2 = 0\}$ drops $H|_{S_U}$ to **ODD valuation $(4p + 1, 4p + 1) < (4p + 2, 4p + 2) = 2 w(z_*)$** (violating the fiber bound AND leaving $S_U$ locally empty on that ray!).
   - **SHATTERS `ETALE-CURVED-BINOMIAL-CP3`, `SING-JAC-SHARP-NEWTON-2D`, AS-Hensel (deep Regime I-B!), and direct `TROP-SMOOTH-CI-ALLDIM`** — directly testing Track Y1's auxiliary-variable lift $w_i = U_i$!
2. **`BOSS-R17-1B` (Degenerate Char-2 $\beta = 0$ Diagonal Frobenius Wall, $p = 2$, exact $\mathbb{Z}[\sqrt{2}]$, $E_0 = \mathbb{F}_2(t)^h$):**
   With $y_1 = x_1 - x_3^2 - x_3 x_4$, $y_2 = x_2 - x_3 x_4 - t x_4^2$:
   $$F_{\mathrm{17-1B}}(\mathbf{x}, z) \;:=\; z^2 + x_3^{20} x_4^{20}\, z + \bigl(t y_1^2 + t^3 y_2^2\bigr) + x_3^4 x_4^4 + (1 + t + t^3)\, x_3^{22} x_4^{22} + t\, x_3^{42} x_4^{42} \;=\; 0.$$
   - **ALL FOUR base partial derivatives vanish IDENTICALLY in char $2$:** $\partial_{x_1} F \equiv \partial_{x_2} F \equiv \partial_{x_3} F \equiv \partial_{x_4} F \equiv 0$, leaving ONLY $\partial_z F = x_3^{20} x_4^{20} \neq 0$!
   - **Hensel-exact smooth $K_2$-point** ($y_{*, 1} = y_{*, 2} = x_3^{11} x_4^{11}, z_* = x_3^2 x_4^2 + \tilde{z}$ with $w(t x_3^{42} x_4^{42}) = (42, 42) > (40, 40) = 2 w(a)$) that **SHATTERS `CHAR2-AS-WINDOW-COMPLETE` ($\beta = 0 \implies \nabla G^* \equiv \mathbf{0}$!), `CHAR2-AS-VERTEX-SLICE` ($w(Q) = (22, 22) \ll (40, 40)$), AND `TROP-SMOOTH-CI-ALLDIM` ($\nabla \operatorname{in}_w \equiv \mathbf{0}$ in ALL 5 vars!)**!

---

### 2. `BOSS-R17-2A` & `BOSS-R17-2B` (`Suite A2`, `6` checks) — Target: Track Y2 (`@p1-degp2-closure`)

1. **`BOSS-R17-2A` (Multidimensional Gomory–Chvátal Integer-Empty, Real-Feasible Tropical Lattice Slivers):**
   - **(i) 2D mod-2 parity sliver:** $\{v_1 + v_2 = 1,\; v_1 - v_2 = 0\}$ (real-feasible at $(\frac{1}{2}, \frac{1}{2})$, $\mathbb{Z}^2$-empty);
   - **(ii) 3D mod-3 cyclic sliver:** $\{v_1 + v_2 + v_3 = 1,\; v_1 - v_2 = 0,\; v_2 - v_3 = 0\}$ (real-feasible at $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$, $\mathbb{Z}^3$-empty);
   - **(iii) 2D FULL-DIMENSIONAL (area $= \frac{2}{9} > 0$!) integer-empty diamond:**
     $$\mathcal{D}_{2\mathrm{D}} \;:=\; \bigl\{(v_1, v_2) \in \mathbb{R}^2 \;:\; 3 v_1 + 3 v_2 \le 4,\;\; -3 v_1 - 3 v_2 \le -2,\;\; 3 v_1 - 3 v_2 \le 1,\;\; -3 v_1 + 3 v_2 \le 1\bigr\}$$
     (contains a genuine open 2D interior around $(\frac{1}{2}, \frac{1}{2})$ yet ZERO points of $\mathbb{Z}^2$!).
2. **`BOSS-R17-2B` (Pure-Power $t$-Layer Coupled Anisotropic 2-Tube Surface — DEFEATING `FIB-PBASIS-WALL-v3`!, $p = 3$, ALL $1 \le k_1 < k_2 \le m$, 100% GLOBAL on ALL of $L^3$):**
   With $U_1 := X^3 + t Y^3 - Z^2$, $U_2 := Y^3 + t Z^3 - X^2$:
   $$S_{k_1, k_2, m}^{\mathrm{AnisoQuad}}(X, Y, Z) \;:=\; \bigl(U_1^4 + U_2^4\bigr) \;+\; t^{2 k_1 + 1} U_1^2 \;+\; t^{2 k_2 + 1} U_2^2 \;+\; t^{4 m + 2} \;=\; 0.$$
   - **100% globally empty on ALL of $L^3 = \mathbb{F}_3((t))^3$** (zero even-odd-floor ties anywhere!), with **genuine dominant ties on BOTH the even wall $v(U_1) = v(U_2)$ ($U_1^4 + U_2^4$) AND the odd wall $v(U_1) + k_1 = v(U_2) + k_2$ ($t((t^{k_1} U_1)^2 + (t^{k_2} U_2)^2)$)**!
   - **DEFEATS `FIB-PBASIS-WALL-v3`:** Its minimal $t^0$-layer $S_0 = (X^3 - Z^2)^4 + (Y^3 - X^2)^4$ is **NOT** a $p$-th power and **NOT** an $r$-th power ($S_0|_{X=0} = Z^8 + Y^{12}$ is squarefree in $Z$ and $3 \nmid 8$)! *(Also test pure sum-of-squares $U_1^2 + U_2^2 + t^{2m+1}$!)*

---

### 3. `BOSS-R17-3A` & `BOSS-R17-3B` (`Suite A3`, `9` checks) — Target: Track Y3 (`@p1-ukp3-ukpn-scaling`)

1. **`BOSS-R17-3A` (Non-Abelian Degree-5 `2 + 3` Split Colliding-Base Curve, $p = 3, d = 5$, ALL $k \ge 1$, 100% GLOBAL on ALL of $L^2$):**
   $$F_k^{\mathrm{Deg5\text{-}(2+3)}}(X, Y) \;:=\; Y^5 + A(X)^2 Y^4 + 2 A(X)^6 Y^2 + 2 t^{10 k} A(X)^{10} + t^{30 k + 1} + t^{30 k + 2} X \;=\; 0, \qquad A(X) := X(X - t^k).$$
   - **100% globally empty on ALL of $L^2 = \mathbb{F}_3((t))^2$** (verified exhaustively across all $(v_X, w_A, v_Y)$ for $k \in \{1, 2, 3\}$!).
   - **Genuine `2 + 3` multi-segment split:** Outer non-abelian $S_3$ cubic ($U^3 + U^2 + 2 \neq 0$ on $\mathbb{F}_3$) at slope $2 w_A$, inner irreducible quadratic ($U^2 + 1 \neq 0$ on $\mathbb{F}_3$) at slope $5k + 2 w_A$, separable in $Y$, and **3-regime colliding-base transition** ($w_A \le 2k$, $2k+1 \le w_A \le 3k$, $w_A \ge 3k+1$)!
2. **`BOSS-R17-3B` (Depth-2 Nested MacLane–Vaquié Key-Polynomial Quartic Curve, $p = 2, d = 4$, ALL $k \ge 1$, 100% GLOBAL on ALL of $L^2$):**
   $$\phi_1(X, Y) := Y^2 + A(X) Y + t A(X)^2, \qquad F_k^{\mathrm{MV2}}(X, Y) \;:=\; \phi_1(X, Y)^2 + t^{2k} A(X)^2 \phi_1(X, Y) + t^{4k} A(X)^4 + t^{12 k + 1} \;=\; 0.$$
   - **100% globally empty on ALL of $L^2 = \mathbb{F}_2((t))^2$** ($v(\phi_2) = 2 \min(v(\phi_1), 2k + 2 w_A)$ is ALWAYS EVEN $\neq 12 k + 1$ ODD!).
   - **Genuine depth-2 MacLane–Vaquié key-polynomial chain $\phi_0 = Y \to \phi_1 \to \phi_2$:** $\phi_1 = Y^2 + A Y + t A^2$ **GENUINELY SPLITS OVER $L$** (verified Hensel roots $u_1 = t + t^2 + \dots, u_2 = 1 + t + t^2 + \dots$ mod $t^{24}$!), so $v(\phi_1)$ goes arbitrarily deep and the naive $Y$-Newton polygon misses the inner irreducible shell $\phi_2 = \phi_1^2 + t^{2k} A^2 \phi_1 + t^{4k} A^4$! Separable ($\partial_Y F_k^{\mathrm{MV2}} = t^{2k} A^3 \neq 0$) with colliding centers $X = 0, t^k$!

---

## Phase B — Live Red-Team Audits of Round 17 Tracks Y1–Y3 (`Suites B1–B3`, `18` exact checks — ALL 3 TRACKS SEALED CLEAN PASS!)

Total `lab_r17_redteam.py` verification gate:
`/opt/homebrew/bin/python3 -u -W error lab/lab_r17_redteam.py` $\implies$ **`LAB_R17_REDTEAM_PASS a1=6 a2=6 a3=9 b1=6 b2=6 b3=6 total=39`**, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`UNUSED = []`**, **`DEAD = {}`**.

| Track | Worker & Files | Boss Pair Outcome | Live Catches Raised & Patched | Independent Stress-Test (`B1–B3`) | Final Verdict |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **Y1** | `@moonshot-bee` (`lab_r17_wild_cancel_and_trop_sing.py` `48/48`, `LAB_R17_WILD_CANCEL_AND_TROP_SING.md`) | **VERBATIM 0-BLOWUP DOUBLE KNOCKOUT (ZERO resolution!)** of `BOSS-R17-1A` ($p=3,5$ mod $t^{318}/t^{1426}$ + `1A+`) & `BOSS-R17-1B` ($p=2$ mod $t^{180}$ + nonzero $\tilde{u}_1$ + `1B+`) | **`R17-Y1-1`** (inverted Case I elimination subst in `FROB-DIAG-AS-UNIVERSAL` L121), **`R17-Y1-2`** ($+\beta_k \tilde{a} \tilde{\mathbf{x}}'^{\mathbf{f}_k}$ sign & rescaled $\tilde{\mathbf{x}}'$ in Case II L126–136), **`R17-Y1-3`** (paired row elim $E_{2,2}^{\mathrm{new}} = E_{2,2} - \alpha^p E_{2,1}$ in L93) — **ALL 3/3 PATCHED (`#279`)** | **`Suite B1` (`6` checks):** Verified `R17-Y1-1` falsifier vs. fix in $\mathbb{F}_2[t, u_1, u_2]$, unseen $p = 7, m = 3$ isotropic $z^7$-annihilation, unseen $p = 7$ paired row elim, & unseen $s = 4, r_{\mathrm{eff}} = 2, p = 5$ `AUX-LIFT-RANK-CAP` (rank $2 < 4$) | **SEALED CLEAN PASS** |
| **Y2** | `@p1-degp2-closure` (`lab_r17_gc_slivers_and_tube_extract.py` `66/66`, `LAB_R17_GC_SLIVERS_AND_TUBE_EXTRACT.md`) | **VERBATIM FIRST-SHOT DOUBLE KNOCKOUT** of `BOSS-R17-2A` (ALL 3 slivers + bonus strict Chvátal-Rank-2 diamond $D_{\mathrm{CR2}}$ & $P_{\mathrm{realneg}}$) & `BOSS-R17-2B` (Global $L^3$ `[10,10,10,10]`, `[12,12,12,12]`, `[4,4,4,4]` up to $m=300$ + `PureSOS` + blind $\mathbb{F}_{p^2}$ coupled-norm extractor `FIB-PBASIS-WALL-v4`!) | **ZERO blocking catches!** (`R17-Y2-1`: minor non-blocking display typo L70 `4(\mu_0+\mu_3)` $\to$ `\ge 4|\mu_0-\mu_3|` & script comment `Phi^4` $\to$ `Phi^5`; sealed `#270`) | **`Suite B2` (`6` checks):** Independent `rf_eq` of `Lemma GC-CUT-ZERO-KRULL` at unseen $(p, q, r) = (7, 3, 2)$ & $(5, 4, 3)$, independent proof that $D_{\mathrm{CR2}}$ has strict Chvátal rank $2$ ($\mathbb{Z}^2$-empty, Round-1 feasible at $(\frac{1}{2}, \frac{1}{2})$, Round-2 empty), & `C2-ALLDEG` on $W^4 + 1$ mod $3$ | **SEALED CLEAN PASS** |
| **Y3** | `@p1-ukp3-ukpn-scaling` (`lab_r17_general_n2_maclane_koch.py` `73/73`, `LAB_R17_GENERAL_N2_MACLANE_KOCH.md`) | **VERBATIM GLOBAL-$L^2$ ZERO-CLAMPING DOUBLE KNOCKOUT** of `BOSS-R17-3A` ($p=3, d=5$, 4 patches, 23 `rf_eq`s for $k=1,2$) & `BOSS-R17-3B` ($p=2, d=4$, 3 gens, single-eq `rf_eq`!) + exact all-$k$ $S_4$/$S_5$ Dedekind proofs + executable MacLane–Vaquié compiler `9/9` + `6/6` traps | **`R17-Y3-1`** (off-by-1 depth bound $\lfloor v(\Delta_Y)/2 \rfloor \to \lceil v(\Delta_Y)/2 \rceil$ via $H_k = (Y - \sum_{i<k} t^i)^2 + t^{2k-1}$ in char $3$ + Benchmark #9 added!), **`R17-Y3-2`** ($Q_{\alpha_i,-} B_{\alpha_i,-}^{e_i}$ notation L47), **`R17-Y3-3`** (`BOSS-R17-3A` switch count `9 -> 10` synced) — **ALL 3/3 PATCHED (`#281`)** | **`Suite B3` (`6` checks):** Verified `R17-Y3-1` exact discriminant $\Delta_Y = 2 t^{2k-1}$ at $k = 1, 2, 3$, independent `rf_eq` of `KEY-POLY-GLOBAL-SHELL` at unseen $(p, d, s) = (5, 3, 2)$, & independent `rf_eq` of `SUBINT-COLLAPSE` on unseen 3-segment $(p, d, r) = (5, 7, 4)$ | **SEALED CLEAN PASS** |

*(For the Formal Referee Audits of Tracks H1 & H2 for `README.md` banking, see [`notes/audit_swarm2_r17_p2_alldim_trop.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r17_p2_alldim_trop.md), [`notes/audit_swarm2_r17_p1_tropical_nonhyp.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r17_p1_tropical_nonhyp.md), and [`notes/audit_swarm2_r17_checks.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r17_checks.py) — BOTH **100% SEALED & APPROVED FOR `README.md` BANKING**!)*
