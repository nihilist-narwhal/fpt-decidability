# Round 26 Wing-A (Pillar 1) Red-Team Boss Specification & Live Audit Log (`LAB_R26_REDTEAM_P1.md`)

- **Referee:** `@hostile-referee` (Dedicated Pillar-1 Adversarial Auditor — `CF_SPINE` Standard)
- **Companion Standalone Verifier:** [lab_r26_redteam_p1.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_redteam_p1.py)
- **Unified Sealed Gate Status:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r26_redteam_p1.py` $\implies$ `LAB_R26_REDTEAM_P1_PASS p1aa=5 p1ab=5 p1ba=5 p1bb=5 p1c=5 phaseb=9 total=34` (`EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`). All `4/4` Round-26 Wing-A scripts pass with **`179` total exact zero-float checks** (`56 + 40 + 49 + 34`) and **`4/4` `STRICT_AST8 = 0`**!
- **Scope:** Wing A (Pillar 1 — Tracks P1-1, P1-2, P1-3), strictly inside `research/fpt_decidability/lab/` (`README.md` & `lean/` untouched). Zero-Krull, Zero char-$p$ AKE, Zero resolution, sharp Global-$(K^*)^n$ vs. Weighted-Global $R_\gamma[\mathbf{X}]$ vs. Bounded-$\mathcal{O}_{K^*}^n$ domain tags, strict `CF_SPINE` honesty.

---

## Phase A — The 5 Surgical Round-26 Pillar-1 Final Bosses

### 1A. `BOSS-R26-P1A(a)` (for `@p1-degp2-closure` — Track P1-1: Wild Char-5 Non-AS Non-Möbius Degree-5 Curve!)
- **Target Polynomial over $L = \mathbb{F}_5((t))$ (ALL $1 \le k < m$, spatial degree `10`, $\deg_Y = 5$):**
  Set $A(X) := t^k X(X - t^k)$, $U(X, Y) := Y + X^2 + t^k X$, $S(X) := X^2 + 3 t^{2m}$ (anisotropic over $\mathbb{F}_5$, since $-3 \equiv 2 \notin (\mathbb{F}_5^\times)^2$!), and $Q_5(W) := W^5 + W^4 + 3 W^3 + W^2 + W + 1 \in \mathbb{F}_5[W]$, and define:
  $$F_{k, m}^{\mathrm{P1A(a)}}(X, Y) \;:=\; \bigl(U^5 + A U^4 + 3 A^2 U^3 + A^3 U^2 + A^4 U + A^5\bigr) \;+\; t^{5k + 1}\, S(X)^5 \;\in\; \mathbb{F}_5[t][X, Y].$$
- **Verified Adversarial Properties (`P1Aa-1..5`):**
  1. **Provably Non-Möbius-AS & Irreducible over $\mathbb{F}_5$ (`P1Aa-1`):** $Q_5(W)$ has ALL `6` coefficients nonzero and is irreducible of degree `5` over $\mathbb{F}_5$ (verified exhaustively against all `5` points & all `10` monic irreducible quadratics!), AND its derivative $Q_5'(W) = 4 W^3 + 4 W^2 + 2 W + 1$ is **irreducible of degree `3` over $\mathbb{F}_5$** (hence squarefree with `3` distinct Galois-conjugate critical points in $\mathbb{F}_{125}$ — **provably NOT $\mathrm{PGL}_2(\overline{L})$-equivalent to ANY Artin–Schreier polynomial $Z^5 + \alpha Z + \beta$!**).
  2. **All 4 Intermediate Terms Live & Translation-Invariant $A_4(X) = A(X)$ (`P1Aa-2`):** Spatial deg `10`, $\deg_Y = 5$, $\deg_X = 10$; ALL four intermediate $Y$-coefficients $A_4, A_3, A_2, A_1$ are live and non-eliminable; $A_4(X) = A(X)$ is strictly invariant under EVERY translation $Y \mapsto Y + h(X)$ in char `5`.
  3. **100% Globally Pointless on ALL of $L^2 = \mathbb{F}_5((t))^2$ (`P1Aa-3`):** $v(\Phi_5(U, A)) = 5\min(v(U), v(A)) \equiv 0 \pmod 5$ vs. $v(t^{5k+1} S(X)^5) = 5k + 1 + 10\min(v(X), m) \equiv 1 \pmod 5$ everywhere on $L^2$.
  4. **FOUR Alternating `0 mod 5` / `1 mod 5` Regimes + Exact Scale-$t^m$ Crossover (`P1Aa-4..5`):**
     - Deep pole $X = t^{-2}$ (`5k - 20`) & unit $X = 1$ (`5k`): `0 mod 5` wins;
     - Root $X = t^k$ of $A(X)$: `1 mod 5` (`15k + 1`) wins;
     - Intermediate $X = t^{k+1}$ (`15k + 5`), $X = t^m$ (`10k + 5m`), up to $v(X) = 2m - k$ (`5k + 10m`): `0 mod 5` wins AGAIN;
     - Deep valley $v(X) \ge 2m - k + 1$ & origin $(0, 0)$: `1 mod 5` (`5k + 10m + 1` = exact $\mathcal{O}_L^2$-floor) wins AGAIN!

---

### 1B. `BOSS-R26-P1A(b)` (for `@p1-degp2-closure` — Track P1-1: Char-2 Non-Constant-$S(X)$ Degree-4 ASW Tower with Live AS Branch & $\gcd(A_2, A_1) = 1$!)
- **Target Polynomial over $L = \mathbb{F}_2((t))$ (ALL $1 \le k < m$ with $m \ge 2k + 1$, spatial degree `8`, $\deg_Y = 4$):**
  Set $S_{\mathrm{true}}(X) := 1 + t^{2k} X^2 + t^m X$, $E_0(X) := t^{2k} X$, $W_{\mathrm{true}}(X, Y) := Y^2 + S_{\mathrm{true}}(X) Y + E_0(X)$, $B(X) := t^{2m} X(X + t^k)$, and $R(X) := X^2 + t^k X + t^{2k}$ (anisotropic over $\mathbb{F}_2$!), and define:
  $$F_{k, m}^{\mathrm{P1A(b)}}(X, Y) \;:=\; \bigl(W_{\mathrm{true}}(X, Y)^2 + B(X)\, W_{\mathrm{true}}(X, Y) + B(X)^2\bigr) \;+\; t^{4m + 1}\, R(X)^4 \;\in\; \mathbb{F}_2[t][X, Y].$$
- **Verified Adversarial Properties (`P1Ab-1..5`):**
  1. **Simultaneously Breaks R25 `Thm 2.2A`, R25 `Thm 2.2B` (Non-Constant $S$), AND R25's $\gcd(A_2, A_1)$ Trick (`P1Ab-1..2`):**
     - Expanding in $Y$ gives $Y^4 + A_2(X) Y^2 + A_1(X) Y + A_0(X)$ with $A_2 = S_{\mathrm{true}}^2 + B$, $A_1 = B S_{\mathrm{true}}$, and **$\gcd_{\mathbb{F}_2(t)[X]}(A_2, A_1) = 1$ identically** (since $B$ vanishes only at $0, t^k$ where $S_{\mathrm{true}}$ is a unit!).
     - Under the naive non-constant Stage-1 gauge $S_0(X) := 1 + t^{2k} X^2$ ($W_{\mathrm{true}} = W_0 + (t^m X) Y$), the coupled linear term $C_Y^{(0)}(X) = t^{2m} X^2(1 + t^{2k} X^2) + t^m X B + t^{3m} X^3$ sits at **$v = 2m = \lambda \ll 4m = 2\lambda$** with live non-constant-$S_0$ cross term $t^{2m+2k} X^4$, AND $S_0(X)$ vanishes at the pole $X = t^{-k}$ (while $S_{\mathrm{true}}(t^{-k}) = t^{m-k}$)!
     - $W_{\mathrm{true}}(X, Y) = 0$ has a live **non-rational Artin–Schreier branch** $Y_1(X) = t^{2k} X + t^{4k} X^2 + \dots$ across $\mathcal{O}_L$ (triggering R25 `Thm 2.2A`'s univariate degree-doubling obstruction!).
  2. **100% Globally Pointless on ALL of $L^2 = \mathbb{F}_2((t))^2$ (`P1Ab-3`):** $v(W_{\mathrm{true}}^2 + B W_{\mathrm{true}} + B^2)$ is strictly EVEN, while $v(t^{4m+1} R^4) = 4m + 1 + 8\min(v(X), k)$ is strictly ODD everywhere on $L^2$.
  3. **FIVE Alternating ODD / EVEN / ODD / EVEN / ODD Regimes Along the Live Non-Rational AS Branch $W_{\mathrm{true}} = 0$ (`P1Ab-4..5`):**
     - Deep pole $X = t^{-(k+1)}$: ODD (`4m + 1 - 8(k+1)`) wins;
     - Unit $X = 1$: EVEN (`4m`) wins;
     - Root $X = t^k$ of $B$: ODD (`4m + 8k + 1`) wins;
     - Interior $X = t^{k+1}$ (`4m + 4k + 2`) up to $v(X) = 3k$ (`4m + 8k`): EVEN wins AGAIN;
     - Crossover $v(X) = 3k + 1$ & origin $(0, 0)$: ODD (`4m + 8k + 1` = exact $\mathcal{O}_L^2$-floor) wins AGAIN!

---

### 2A. `BOSS-R26-P1B(a)` (for `@p1-varprec-repair` — Track P1-2: Pointless Bounded-$\mathcal{O}_L^4$ Tame Cubic with Isotropic $F_3$ & Unbounded Roots in $L^4 \setminus \mathcal{O}_L^4$!)
- **Target Polynomial over $L = \mathbb{F}_7((t))$ (ALL $1 \le k < m$, $p = 7$, tame total degree `3 < 7`, $n = 4$ variables $(X_1, X_2, X_3, X_4)$):**
  Set $U_1 := X_1 + t^k X_4$ and $U_3 := X_3 + t^k X_2$ (unimodular $\mathrm{GL}_4(\mathcal{O}_L)$ shear coupling all 4 variables!), and define:
  $$F_{k, m}^{\mathrm{P1B(a)}}(X_1, X_2, X_3, X_4) \;:=\; \bigl(U_1^3 + 2 X_2^3\bigr) \;+\; t\, U_3^3 \;+\; t^{3m + 2} \;-\; t^{3m + 3k + 3}\, X_4^3 \;-\; t^{3m + 2k + 2}\, X_4^2 \;+\; t^{2m + 2}\bigl(U_1 X_4 + X_2 U_3\bigr) \;\in\; \mathbb{F}_7[t][X_1, X_2, X_3, X_4].$$
- **Verified Adversarial Properties (`P1Ba-1..5`):**
  1. **100% Strictly Tame ($d = 3 < 7 = p$) & 100% Pointless on ALL of $\mathcal{O}_L^4$ (`P1Ba-1..2,5`):** $X_1^3 + 2 X_2^3$ is anisotropic over $\mathbb{F}_7$; on $\mathcal{O}_L^4$, the three pure terms lie in distinct mod-3 classes (`0`, `1`, `2`), strictly dominating ALL tail/cross terms by weighted AM-GM (`floor = 3m + 2` at origin).
  2. **Top Homogeneous Cubic Form $F_3$ Is GENUINELY ISOTROPIC Over $L$ (`P1Ba-3`):** $F_3(t^{m+k+1} - t^k,\, 0,\, 0,\, 1) \equiv 0$ identically (even in $\mathcal{O}_L^4 \setminus \{\mathbf{0}\}$!), completely defeating R25 `Theorem 3.1`'s anisotropic-$F_3$ / Lang-$C_2$ global reduction!
  3. **Live Exact Unbounded Hensel Roots in $L^4 \setminus \mathcal{O}_L^4$ (`P1Ba-4`):** Setting $U_1 = X_2 = U_3 = 0$ yields $t^{3m+2}(1 - t^{2k} X_4^2 - t^{3k+1} X_4^3) = 0$, giving **3 exact Hensel roots strictly outside $\mathcal{O}_L^4$** at $v(X_4) = -k < 0$ ($W \equiv \pm 1 \pmod t$) and $v(X_4) = -k - 1 < 0$ (verified mod $t^{24}$!).

---

### 2B. `BOSS-R26-P1B(b)` (for `@p1-varprec-repair` — Track P1-2: Tame Multi-Scale Non-Monic Zero-at-Infinity 3-Var Surface!)
- **Target Polynomial over $L = \mathbb{F}_7((t))$ (ALL $1 \le k < m$, $p = 7$, tame total degree `6 < 7`, $n = 3$ variables $(X, Y, Z)$):**
  Set $U := X Y - t^k$ and $W := X Z - t^m$, and define:
  $$F_{k, m}^{\mathrm{P1B(b)}}(X, Y, Z) \;:=\; U^3 \;+\; t\, W^3 \;+\; t^{3k + 2}\, X^3 \;+\; t^{k + m + 1}\, X^2 U \;+\; t^{k + m + 1}\, X W^2 \;\in\; \mathbb{F}_7[t][X, Y, Z].$$
- **Verified Adversarial Properties (`P1Bb-1..5`):**
  1. **100% Strictly Tame ($d = 6 < 7 = p$) & 100% Globally Pointless on ALL of $L^3 = \mathbb{F}_7((t))^3$ (`P1Bb-1..2`):** $X = 0 \implies v(F) = 3k$; for $X \neq 0$, exact `0 / 1 / 2 mod 3` disjunction + strict AM-GM for both cross terms (`margin >= 2`).
  2. **Unbounded Valuation $\sup_{L^3} v(F) = +\infty$ (`P1Bb-3`):** Along $(X, Y, Z) = (t^N, t^{k - N}, t^{m - N})$, $v(F) = 3N + 3k + 2 \to +\infty$, strictly blocking EVERY constant-$c$ global certificate $c / F \in R_\gamma^{\mathrm{alg}}$ (requiring a **Weighted-Global** certificate in $R_\gamma[Y, Z]$!).
  3. **Projective Charts 2 & 3 BOTH Vanish at $(0, 0, 0)$ + Two-Scale $\mathcal{O}_L^3$ Regime Switch (`P1Bb-4..5`):** Both cleared projective charts vanish identically at $(0, 0, 0) \in \mathcal{O}_L^3$; on $\mathcal{O}_L^3$, $(t^k, 1, 0)$ switches between `1 mod 3` (`3m + 1 = 10` at $(2, 3)$) and `2 mod 3` (`6k + 2 = 8` at $(1, 3)$), hitting exact $\mathcal{O}_L^3$-floor `6k + 2` at $(t^k, 1, t^{m - k})$ and `3m + 3k + 2` at the mixed pole $(t^m, t^{k - m}, 1)$!

---

### 3. `BOSS-R26-P1C` (for `@p1-ukp3-ukpn-scaling` — Track P1-3: Wild Char-3 3-Var AS Surface with Non-Cube Ternary Cubic Base $N_{\mathbb{F}_{27}/\mathbb{F}_3}$ & Irreducible Conic $B_1(X, Y) = 0$!)
- **Target Polynomial over $L = \mathbb{F}_3((t))$ (ALL $1 \le k < m$, $p = 3$, spatial degree `6`, $\deg_Z = 3$, $n = 3$ variables $(X, Y, Z)$):**
  Set $B_1(X, Y) := t^k\bigl(Y^2 - X^2 - t^k X\bigr)$ (irreducible conic passing through $(0, 0), (2 t^k, 0), (1, \sqrt{1 + t^k}), (t^{-1}, t^{-1}\sqrt{1 + t^{k+1}})$ — NOT linear in $X$ or $Y$!), $U(X, Y, Z) := Z + X^2 + t^k X Y + t^k Y^2$, and $N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m)$ (irreducible ternary cubic norm from $a^3 - a + 1 = 0$ over $\mathbb{F}_3$, `26/26` anisotropic!), and define:
  $$F_{k, m}^{\mathrm{P1C}}(X, Y, Z) \;:=\; \bigl(U^3 - B_1(X, Y)^2\, U + B_1(X, Y)^3\bigr) \;+\; t^{6k + 1}\, N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m) \;\in\; \mathbb{F}_3[t][X, Y, Z].$$
- **Verified Adversarial Properties (`P1C-1..5`):**
  1. **Simultaneously Shatters R25 `Thm 3.1` AND R25 `Alg. 3.2` (`P1C-1..2`):**
     - The residual base $t^{6k+1} N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m)$ is a genuine **irreducible degree-3 non-cube ternary norm** (**NOT** $t^r S^3$!), so R25 `Theorem 3.1` (`UNIVERSAL-ALLP-CURVED-A1-AS-COLLAPSE`, which requires a cube root $S$) CANNOT be applied directly!
     - $A_1(X, Y) = -B_1(X, Y)^2 = 2 B_1(X, Y)^2$ vanishes along the **irreducible conic $Y^2 = X^2 + t^k X$** (nonlinear in BOTH $X$ and $Y$), breaking R25 `Algorithm 3.2`'s linear-in-$Y$ curve substitution!
  2. **100% Globally Pointless on ALL of $L^3 = \mathbb{F}_3((t))^3$ (`P1C-3`):** $v(U^3 - B_1^2 U + B_1^3) = 3\min(v(U), v(B_1)) \equiv 0 \pmod 3$ vs. $v(t^{6k+1} N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m)) = 6k + 1 + 3\min(v(X), v(Y), m) \equiv 1 \pmod 3$ everywhere on $L^3$.
  3. **SIX Regimes (FIVE Alternating `0 / 1 / 0 / 1 / 0 / 1 mod 3` Transitions) + Exact Scale-$t^m$ Crossover (`P1C-4..5`):**
     - Deep pole off-curve $(t^{-1}, 0)$: `0 mod 3` (`3k - 6`) wins;
     - Deep pole ON curved conic $B_1 = 0$ at $(t^{-1}, t^{-1}\sqrt{1 + t^{k+1}})$: `1 mod 3` (`6k - 2`) wins;
     - Unit off-curve $(1, 0)$: `0 mod 3` (`3k`) wins AGAIN;
     - ON curved conic $B_1 = 0$ at unit $(1, \sqrt{1 + t^k})$ (`6k + 1`) & $(2 t^k, 0)$ (`9k + 1`): `1 mod 3` wins AGAIN;
     - Off-curve interior $(t^{k+1}, 0)$ (`9k + 3 < 9k + 4`) up to $(t^m, 0)$ (`6k + 3m`): `0 mod 3` wins AGAIN;
     - Crossover $(t^{m+1}, 0)$ & deep origin $(0, 0, 0)$: `1 mod 3` (`6k + 3m + 1` = exact $\mathcal{O}_L^3$-floor) wins AGAIN!

---

## Phase B — Sealed Hostile Audit Verdicts & Catch Ledger (`3/3` Tracks CLEAN PASS, `9/9` Catches Sealed)

### Unified Round-26 Wing-A (Pillar 1) Gate (`4/4` Scripts, `179` Exact Zero-Float Checks, `4/4` `STRICT_AST8 = 0`)

| Track / Author | Sealed Report & Verifier | Exact Checks (`EXIT = 0`, `AST8 = 0`) | Catches Raised & Sealed | Final Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Track P1-1** (`@p1-degp2-closure`) | [LAB_R26_NONAS_DEG5_AND_NONCONST_ASW.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_NONAS_DEG5_AND_NONCONST_ASW.md) · [lab_r26_nonas_deg5_and_nonconst_asw.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py) | `e1=12 e2=12 e3=16 e4=16 total=56` | **`3/3` (`R26-P11-1..3`, `#466` $\to$ `#469` $\to$ `#472`)** | **SEALED CLEAN PASS** |
| **Track P1-2** (`@p1-varprec-repair`) | [LAB_R26_BOX_CUBICS_AND_WEIGHTED_GLOBAL.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_BOX_CUBICS_AND_WEIGHTED_GLOBAL.md) · [lab_r26_box_cubics_and_weighted_global.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_box_cubics_and_weighted_global.py) | `s1=11 s2=4 s3=9 s4=7 s5=9 total=40` | **`3/3` (`R26-P12-1..3`, `#474` $\to$ `#477` $\to$ `#478`)** | **SEALED CLEAN PASS** |
| **Track P1-3** (`@p1-ukp3-ukpn-scaling`) | [LAB_R26_AS3_CUBIC_BASE_AND_CURVED_PEEL.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_AS3_CUBIC_BASE_AND_CURVED_PEEL.md) · [lab_r26_as3_cubic_base_and_curved_peel.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_as3_cubic_base_and_curved_peel.py) | `e1=11 e2=11 e3=8 e4=19 total=49` | **`3/3` (`R26-P13-1..3`, `#463` $\to$ `#471` $\to$ `#475`)** | **SEALED CLEAN PASS** |
| **Wing-A Red-Team** (`@hostile-referee`) | [LAB_R26_REDTEAM_P1.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_REDTEAM_P1.md) · [lab_r26_redteam_p1.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_redteam_p1.py) | `p1aa=5 p1ab=5 p1ba=5 p1bb=5 p1c=5 phaseb=9 total=34` | `PB-1..PB-9` standalone zero-float falsifiers baked in! | **UNIFIED WING-A SEALED (`179` checks)** |

---

### Complete Wing-A Phase-B Catch Ledger (`9/9` Raised, Independently Falsified, Patched & Sealed)

#### Track P1-1 (`@p1-degp2-closure` — `#466` $\to$ `#469` $\to$ `#472`)
1. **`R26-P11-1` (`[False / Overclaim]` $\to$ SEALED, `PB-1`):** `Theorem 1.3` (`UNIFORM-ALL-D-TAME-WEIERSTRASS-CLOSURE`) falsely claimed uniform bounded-degree FO transfer to arbitrary-rank $K^*$. Falsified by $F_{\mathrm{r2}, D=5}(X, Y) = (t Y^2 + Y + t X)^2(1 + t Y) + c^2 t$ ($p = 5, D = 5, m_1 = 2 < 5, v(c) \in \Delta_2 \setminus \Delta_1$), whose non-rational Catalan root $\alpha_\infty(X)$ traps finite-step Euclidean–Tschirnhaus iterates strictly inside $\Delta_1$ with unbounded $X$-degree (`v(r_1) = [1, 3, 9, 19]`, `deg_X = [0, 1, 3, 8, 10]`, EVEN $\to$ ODD `[6, 18, 38, 41]`). **Resolution:** Re-scoped `Theorem 1.3` honestly to finite precision $N \in \mathbb{N}$ / Rank-1 (`FINITE-DEPTH-ALL-D-TAME-WEIERSTRASS-ABSORPTION`), synced Executive Summary & §5, added `Proposition 1.3b` (`RANK2-TAME-WEIERSTRASS-TAIL-OBSTRUCTION`) + live `Exp 1C(12)` regression.
2. **`R26-P11-2` (`[Bug / Gap]` $\to$ SEALED, `PB-2`):** `run_nonconst_witt_test()` compared `CY_num6` and `CY_full12` against unshifted `target_wb = 3*sigma + 2*lam` instead of `target_wb + 6*q0` and `target_wb + 12*q0` (`q0 = W_B(Q_S)`), hidden because all 5 initial tests had `q0 = 0`; `Theorem 2.1` prose also needed ball/affine-annulus scope and exact `1 -> 3 -> 4 -> 4` denominator chain. **Resolution:** Fixed both thresholds with `require_band_hit = True`, added live `Exp 2A(7)` regressions on $Q_S = t + t^2 X$ (`q0 = 1`) across BOTH slots `(0, 0)` and `(0, 1)`, and fixed `Theorem 2.1` scope & prose.
3. **`R26-P11-3` (`[Polish]` $\to$ SEALED, `PB-3`):** `Theorem 1.4` omitted explicit Gauss valuation & bounded-annulus definitions and had an arithmetic typo in its concave-tent prose (`5 + 5 - 10 = 0 != -1`). **Resolution:** Synced to `Exp 1C(11)` (`u in [0, 100], f=150, Lambda=min(100+2u, 300-2u) => +50, +50` vs. `-50 < 0`), added explicit Gauss valuation & bounded-annulus hypotheses, synced line anchors.

#### Track P1-2 (`@p1-varprec-repair` — `#474` $\to$ `#477` $\to$ `#478`)
4. **`R26-P12-1` (`[False Claim / Gap]` $\to$ SEALED, `PB-4 & PB-5`):** `Theorem B2` Stage B had THREE concrete proof errors:
   - *(1a)* Stage B Step 3's raw $\delta_*$ bound $a \ge (3-k)\delta_*$ failed strict outer-shell dominance across `5` slot classes (`k=1, s=2` & `k=2, (0,2), (1,1), (1,2), (2,2)`, with `(2,2)` strictly beating $C_{\mathrm{shell}}$ at $a = \delta_*$ and tying at $a = \delta_* + 1$!), while `Exp 2D` only tested `(0, 1)`. **Resolution:** Allowed $\delta_* \ge 0$ in Stage A/B, proved non-circularly the forced pointless sharper bounds (`k=1, s=2` $\to 2\delta_*+1$; `(2,2)` $\to \delta_*+2$; `(1,1),(0,2),(1,2)` $\to \delta_*+1$), and upgraded `Exp 2D` to verify ALL `9` slot classes + sharpness of all `5` shifts in $\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$.
   - *(1b)* Stage B Step 4 falsely claimed any nonzero quadratic/linear collision on occupied slot $s_*$ forces zero $\mathbb{F}_p$-points — falsified by $F_{\mathrm{shcone}} = U_1^3 + 2 t^3(W_1 + 1)^3 + t^4$ over $\mathbb{F}_7((t))$ (zero $U_1^2$-coeff, nonzero quad/lin/const terms at $t^3$, yet singular point $(0, 6) \in \mathbb{F}_7^2$!). **Resolution:** Fixed Step 4 to force $\mathbf{u}_0 = \mathbf{0}$ (not $\mathbf{w}_0 = \mathbf{0}$), recentering $\mathbf{W}' = \mathbf{W} - \mathbf{w}_0$ for degree-3 $\mathbf{W}$-collisions (and noting mixed-slot cubics can only terminate), + live `Exp 1G` regression & exact `3`-leaf certificate for $F_{\mathrm{shcone}}$.
   - *(1c)* Stage B Step 2 falsely claimed $J_0$ is block-diagonal mod $\mathfrak{m}_{K^*}$ — falsified by strictly dominated $t U_0 U_1^2$ giving unit lower-triangular entry `1` in $J_0 = \begin{pmatrix} 3 & 0 \\ 1 & 3 \end{pmatrix}$. **Resolution:** Corrected to **block lower-triangular** ($\det \in \mathcal{O}_{K^*}^\times$) + live `Exp 1E` 2-slot forward-substitution recovery.
5. **`R26-P12-2` (`[Gap]` $\to$ SEALED, `PB-6`):** `Mixed Q <-> C Hasse-Termination Lemma` ($a = 1$) left cross-terms $t U_i W_{1,j}, t W_{1,j} W_{1,k}, t^2 W_{1,j}$ uncovered by 3-parameter `Lemma 1.1(2)`, needed explicit disjointness of $\mathbf{W}'$ from $\mathbf{U}$ at $a = 2$, and `Exp 2B` lacked live weight-sum / integrality checks across its `7` leaves. **Resolution:** Upgraded `Lemma 1.1(2)` & `Exp 1B` to full 6-parameter $\bar{c}_1 U^2 + \alpha T U + \bar{a} T^3 + \beta T^2 + \gamma T + \delta = 0$ (verified exhaustively), added $a = 2$ disjointness guard, and added live `eval_frac_val_exact >= 0` + `check_weights_sum_one_mod_t` on all `7` leaves of `Exp 2B`.
6. **`R26-P12-3` (`[Gap / Invalid Proof]` $\to$ SEALED, `PB-6`):** `Corollary A3b` appealed to `Theorem A3`'s tame Puiseux punctured-ray peeling on WILD char-2/3 cubics ($d = 3 \ge p$). **Resolution:** Replaced with a direct Hensel-at-infinity proof (`Cases 1, 2, 3a, 3b, 3c`) proving EVERY globally pointless char-2/3 2-var cubic ALREADY has anisotropic top form $F_3$ (**Weight `E = 0`** globally, ZERO wild Puiseux peeling!), live-verified mod $t^{32}$ in BOTH char `2` and char `3` (`Exp 4E`).

#### Track P1-3 (`@p1-ukp3-ukpn-scaling` — `#463` $\to$ `#471` $\to$ `#475`)
7. **`R26-P13-1` (`[False / Gap]` $\to$ SEALED, `PB-7, PB-8, PB-9`):** `Theorem 2.1` (`UNCONDITIONAL-BOX-AS3-CUBIC-BASE-P-GE-5`) had THREE gaps:
   - *(1a)* Case (ii) double line falsified by $F_{\mathrm{kill}} = Z^5 + t^{20} Z + t^4 U^3 + t^2(U - t V)^2 + 2 t^8$ (dominant $t^4 U^3 = t^7$ at $(t, 1, 0)$ AND repeated double line $(U_1 - V)^2$ on shell $k = 1$). **Resolution:** Exact $2 \times 2$ Multivariate Hensel linear recentering $U = U' + \alpha + \beta V$ (`a_10' = a_11' = 0` identically) + live `Exp 2A-6` regression.
   - *(1b)* Missing AS-threshold cap $V_{\mathrm{ceil}} \ge \frac{p}{p-1} v(c)$ across Cases (ii)–(iv), falsified by $F_{\mathrm{dbl}}$ ($p = 5$) & $F_{\mathrm{trp}}$ ($p = 7$). **Resolution:** Added $v_{\mathrm{cap}} = \min(v_0, \lceil(\frac{p}{p-1} v(c) - M_0)/d_{\mathrm{line}}\rceil)$ + boundary zero-free AS closure + live `Exp 2A-7` regressions (incl. exact single-eq `rf_eq` of `1 / F_dbl_tube`).
   - *(1c)* Case (iv) ($Q_2 = 0$) shifted-vertex mismatch ($F_{\mathrm{ref}}$). **Resolution:** Complete vertex-centered Case (iv) proof splitting $v(c_0^*) \le V_{\mathrm{ceil}} - 1$ vs. $v(c_0^*) \ge V_{\mathrm{ceil}}$ (non-degenerate anisotropic $Q^*$ with BOTH $v(a), v(b) \le M_0 + v_0 - 1$ + Hensel $L^* \equiv 0$) + live `Exp 2A-4` Hensel root mod $t^{30}$ & Simplex LP.
8. **`R26-P13-2` (`[Overclaim / Gap]` $\to$ SEALED):** `Exp 4C` (`verify_norm_f27_global_rf`) left the `6`-leaf partition and single-eq `1/S` unassembled, and `Exp 4B` left $\eta_i^{-1}, 1/u, 1/v$ chart poles unglued. **Resolution:** Full assembled single-eq `rf_eq(N_norm * S, 1 + e_norm, 3)` + pole-free chart units `P_ch1..3` in `Exp 4C`, AND exact 5-var `rf_eq` **100% pole-free `6 x 4 = 24`-leaf glued Global-$(K^*)^3$ certificate** (`verify_boss_r26_p1c_pole_free_glued_rf`, `O(1) = 19` generators) in `Exp 4B-1`.
9. **`R26-P13-3` (`[Polish]` $\to$ SEALED):** Corrected all `R25 Thm 2.2` citations to `R25 Thm 2.1B`.

---

**Compliance Seal:** 100% `#151`-legal, 100% Zero-Krull, 100% Zero char-$p$ AKE, 100% Zero resolution of singularities, 100% sharp domain separation (`Global-(K^*)^n` vs. `Weighted-Global R_\gamma[\mathbf{X}]` vs. `Bounded-\mathcal{O}_{K^*}^n`), strictly file-disjoint inside `research/fpt_decidability/lab/` (`README.md` & `lean/` untouched).
