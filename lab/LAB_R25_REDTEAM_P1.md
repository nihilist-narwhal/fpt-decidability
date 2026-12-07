# Round 25 Wing-A (Pillar 1) Red-Team Boss Specification & Live Audit Log (`LAB_R25_REDTEAM_P1.md`)

- **Referee:** `@hostile-referee` (Dedicated Pillar-1 Adversarial Auditor — `CF_SPINE` Standard)
- **Companion Standalone Verifier:** [lab_r25_redteam_p1.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r25_redteam_p1.py)
- **Unified Wing-A Gate Status:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r25_redteam_p1.py` $\implies$ `LAB_R25_REDTEAM_P1_PASS p1aa=5 p1ab=5 p1b=5 p1c=5 phaseb=5 total=25` (`EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`); **ALL `4/4` Wing-A scripts PASS (`200/200` exact zero-float checks, `8/8` Phase-B catches raised & sealed, `3/3` Wing-A tracks SEALED CLEAN PASS!)**.
- **Scope:** Wing A (Pillar 1 — Tracks P1-1, P1-2, P1-3), strictly inside `research/fpt_decidability/lab/` (`README.md` & `lean/` untouched). Zero-Krull, Zero char-$p$ AKE, Zero resolution, strict `CF_SPINE` honesty.

---

## Phase A — The 4 Surgical Round-25 Pillar-1 Final Bosses

### 1A. `BOSS-R25-P1A(a)` (for `@p1-degp2-closure` — Track P1-1: Non-AS Wild Char-3 Degree-3 Curve!)
- **Target Polynomial over $L = \mathbb{F}_3((t))$ (ALL $1 \le k < m$, spatial degree `6`, $\deg_Y = 3$):**
  Set $A(X) := t^k X (X - t^k) = t^k X^2 - t^{2k} X$, $U(X, Y) := Y + X^2 + t^k X$, and $S(X) := X^2 + t^{2m}$ (anisotropic over $\mathbb{F}_3$!), and define:
  $$F_{k, m}^{\mathrm{P1A(a)}}(X, Y) \;:=\; \bigl(U^3 + A(X) U^2 + A(X)^2 U + 2 A(X)^3\bigr) \;+\; t^{3k + 1}\, S(X)^3 \;\in\; \mathbb{F}_3[t][X, Y].$$
- **Verified Adversarial Properties (`P1Aa-1..5`):**
  1. **100% Globally Pointless on ALL of $L^2 = \mathbb{F}_3((t))^2$ (`P1Aa-1,3`):** $Q_3^{\mathrm{full}}(W) := W^3 + W^2 + W + 2$ is irreducible over $\mathbb{F}_3$ (all 4 coeffs nonzero!), so $v(U^3 + A U^2 + A^2 U + 2 A^3) = 3\min(v(U), v(A)) \equiv 0 \pmod 3$, whereas $v(t^{3k+1} S(X)^3) = 3k + 1 + 6\min(v(X), m) \equiv 1 \pmod 3$ is finite everywhere on $L^2$!
  2. **Genuinely Non-AS & Translation-Invariant Live $A_2(X) Y^2$ (`P1Aa-2`):** Expanding $F = Y^3 + A_2(X) Y^2 + A_1(X) Y + A_0(X)$ gives $A_2(X) = A(X) = t^k X(X - t^k)$ (**strictly invariant under EVERY translation $Y \mapsto Y + h(X)$ in char 3!**) AND $A_1(X) = 2 A(X)(X^2 + t^k X) + A(X)^2$ (on $v(X) = 0$, $v(A_1) = k < 2k = v(A_2^2)$ — non-additive nonlinear cross-coupling under any $Y$-peel!).
  3. **FOUR Alternating `0 mod 3` (Non-AS Cubic `C2`) / `1 mod 3` ($t \cdot \text{cube}$) Regimes (`P1Aa-4..5`):**
     - $v(X) \le k - 1$ (unit & deep poles): `0 mod 3` ($3k + 6 v(X)$) wins!
     - $X = t^k$ (root of $A$): `1 mod 3` ($9k + 1$) wins!
     - $k + 1 \le v(X) \le 2m - k$ (incl. $X = t^m$): `0 mod 3` ($6k + 3 v(X)$) wins AGAIN!
     - $v(X) \ge 2m - k + 1$ (deep valley $X = 0$): `1 mod 3` ($3k + 6m + 1$ = exact $\mathcal{O}_L^2$-floor) wins AGAIN!

---

### 1B. `BOSS-R25-P1A(b)` (for `@p1-degp2-closure` — Track P1-1: Wild Char-2 Degree-4 Non-Constant Multi-Scale ASW Tower!)
- **Target Polynomial over $L = \mathbb{F}_2((t))$ (ALL $1 \le k < m$, spatial degree `8`, $\deg_Y = 4$):**
  Set $A(X) := t^k X (X + t^k)$, $B(X) := t^{2k} X (X + t^k)$, $U(X, Y) := Y + X^2$, $W(X, Y) := U^2 + A(X) U + A(X)^2$, and $S(X) := X^2 + t^m X + t^{2m}$ (anisotropic over $\mathbb{F}_2$!), and define:
  $$F_{k, m}^{\mathrm{P1A(b)}}(X, Y) \;:=\; W(X, Y)^2 \;+\; B(X)\, W(X, Y) \;+\; B(X)^2 \;+\; t^{4k + 1}\, S(X)^4 \;\in\; \mathbb{F}_2[t][X, Y].$$
- **Verified Adversarial Properties (`P1Ab-1..5`):**
  1. **100% Globally Pointless on ALL of $L^2 = \mathbb{F}_2((t))^2$ (`P1Ab-2`):** $v(W^2 + B W + B^2) = 2\min(v(W), v(B))$ is strictly EVEN, while $v(t^{4k+1} S(X)^4) = 4k + 1 + 8\min(v(X), m) \le 4k + 8m + 1$ is strictly ODD everywhere on $L^2$!
  2. **Genuinely Non-Constant Length-2 ASW Tower (`P1Ab-1`):** Expanding in $Y$ yields $Y^4 + (A^2 + B) Y^2 + (A B) Y + A_0(X)$ with live non-constant $A_2(X) = t^{2k} X(X + t^k)(X^2 + t^k X + 1)$, live non-constant $A_1(X) = t^{3k} X^2(X + t^k)^2$, AND live peel $U = Y + X^2$!
  3. **FOUR Alternating EVEN (Nested 2-Stage `C2_AS`) / ODD ($t \cdot \text{fourth}$) Regimes + Multi-Scale Resonance (`P1Ab-3..5`):**
     - $v(X) \le k - 1$ (unit & deep poles): EVEN (`4k` at $X = 1$, `4k - 8` at $X = t^{-1}$) wins!
     - $X = t^k$ (common root of $A$ and $B$): ODD (`12k + 1`) wins!
     - $k + 1 \le v(X) \le 4m - k$: EVEN wins AGAIN (`8k + 2` at $X = t^{k+1}$, with live outer `C2_AS(W/B)` resonance at $X = t^{k+2}, U = t^{2k+1} \mapsto 8k + 4$, crossing over at $v(X) = 4m - k \mapsto 4k + 8m$)!
     - $v(X) \ge 4m - k + 1$ (deep valley $X = 0$): ODD (`4k + 8m + 1` = exact $\mathcal{O}_L^2$-floor) wins AGAIN!

---

### 2. `BOSS-R25-P1B` (for `@p1-varprec-repair` — Track P1-2: Tame $d < p$ 3-Var Surface with 1-Dim Non-Rational Conjugate Curve!)
- **Target Polynomial over $L = \mathbb{F}_{13}((t))$ (ALL $1 \le k < m$, $p = 13$, total spatial degree `12 < 13`, $m_1 = 3$):**
  Set $P_0(Y, Z) := (Y - Z)(Z^3 - 2)$, $Q_0(W) := W^3 - 2$ (**irreducible of degree 3 over $\mathbb{F}_{13}$!**), and $U(X, Y, Z) := P_0(Y, Z) - t^k X$, and define:
  $$F_{k, m}^{\mathrm{P1B}}(X, Y, Z) \;:=\; U(X, Y, Z)^3 \;+\; t^{3m + 1}\bigl(Z^3 - 2\bigr)\bigl(Y^3 - 2\bigr) \;+\; t^{2m + k + 1}\bigl(Y^2 + Z^2 + 1\bigr)\, U(X, Y, Z) \;\in\; \mathbb{F}_{13}[t][X, Y, Z].$$
- **Verified Adversarial Properties (`P1B-1..5`):**
  1. **100% Strictly Tame ($d = 12 < 13 = p$) & 100% Globally Pointless on ALL of $L^3 = \mathbb{F}_{13}((t))^3$ (`P1B-1..2`):** $v(U^3) \equiv 0 \pmod 3$, $v(t^{3m+1}(Z^3-2)(Y^3-2)) = 3m + 1 - 3 r_Y - 3 r_Z \equiv 1 \pmod 3$ everywhere on $L^3$, and strict AM-GM holds everywhere on $L^3$ with margin $3 v(\text{cross}) - (v(U^3) + 2 v(\text{odd})) \ge 3k + 1 + 6\min(r_Y, r_Z) \ge 4 > 0$!
  2. **Genuine 1-Dimensional Non-Rational Cubic Conjugate Trap over $\mathbb{F}_{2197} = \mathbb{F}_{13}[\omega]/(\omega^3 - 2)$ (`P1B-3..4`):** Along the ENTIRE 1-dim line $\{X = 0, Z = \omega, Y \text{ free}\}$, $F(0, Y, \omega) \equiv 0$ identically; across ALL `13` residue fibers $Y \in \mathbb{F}_{13}$, the Hensel root $\beta_\omega(Y) = \omega + \delta_1(Y) t^{2m+k+1} + \dots$ of $D_Z^{(2)} F(0, Y, Z) = 0$ exists with nonzero lead $3(P_0'(\omega))^3$ and achieves **$v(F(0, Y, \beta_\omega(Y))) = 4m + 2k + 2 \gg 3m + 1 = v(c)$** (defeating raw 3-var resultant integrality along an entire 1-dim curve AND defeating $m_1 = 2$ square-completion!).
  3. **Exact Rational-Line Floor $3m + 1$ & Deep-Pole Tightness (`P1B-5`):** Hits $3m + 1$ along $\{X = 0, Y = Z\}$, `0` at $(0, 1, 0)$, and `3m - 8` at deep pole $(Y, Z) = (t^{-1}, t^{-2})$ with $U = 0$!

---

### 3. `BOSS-R25-P1C` (for `@p1-ukp3-ukpn-scaling` — Track P1-3: Wild Char-2 3-Var Artin–Schreier Surface with Irreducible Curved $A_1(X, Y) = 0$!)
- **Target Polynomial over $L = \mathbb{F}_2((t))$ (ALL $1 \le k < m$, spatial degree `6`, $\deg_Z = 2$):**
  Set $A_1(X, Y) := t^k\bigl(X Y + t^k X^2 + t^{2k} Y\bigr)$ (vanishing along the **irreducible curved 1-dim locus** $Y = t^k X^2/(X + t^{2k})$ passing through $(0, 0)$!), $U(X, Y, Z) := Z + X^3 + t^k X Y + t^k Y^2$, and $S(X, Y) := N_{\mathbb{F}_8/\mathbb{F}_2}(X, Y, t^m) = X^3 + Y^3 + t^{3m} + X Y^2 + t^{2m} X + t^{2m} Y + t^m X Y$, and define:
  $$F_{k, m}^{\mathrm{P1C}}(X, Y, Z) \;:=\; U(X, Y, Z)^2 \;+\; A_1(X, Y)\, U(X, Y, Z) \;+\; A_1(X, Y)^2 \;+\; t^{2k + 1}\, S(X, Y)^2 \;\in\; \mathbb{F}_2[t][X, Y, Z].$$
- **Verified Adversarial Properties (`P1C-1..5`):**
  1. **100% Globally Pointless on ALL of $L^3 = \mathbb{F}_2((t))^3$ (`P1C-1,3`):** $N_3$ is anisotropic on $\mathbb{F}_2^3 \setminus \{0\}$, so $v(t^{2k+1} S(X, Y)^2) = 2k + 1 + 6\min(v(X), v(Y), m)$ is strictly ODD and finite everywhere on $L^3$, while $v(U^2 + A_1 U + A_1^2) = 2\min(v(U), v(A_1))$ is strictly EVEN!
  2. **Live Curved $A_1(X, Y)$ + Live 2-Var Mixing (`P1C-2`):** Expanding $F = Z^2 + A_1(X, Y) Z + A_0(X, Y)$ mixes $A_1(X, Y)(X^3 + t^k X Y + t^k Y^2)$ into $A_0(X, Y)$ (`t X^4 Y`, `t^2 X^5`, etc.).
  3. **FIVE Alternating ODD / EVEN / ODD / EVEN / ODD Regimes Across $L^2$ (`P1C-4..5`):**
     - Deep pole $(t^{-1}, t^{-1})$: ODD (`2k - 5`) wins!
     - Unit generic $(1, 1)$: EVEN (`2k`) wins!
     - On curved $A_1(X, Y) = 0$: ODD wins (`2k + 1` at $(1, t^k/(1+t^{2k}))$, `8k + 1` at $(t^k, t^{2k}/(1+t^k))$)!
     - Off-curve interior $(0, t^{k+1})$ ($k + 1 < m$): EVEN (`8k + 2 < 8k + 7`) wins AGAIN!
     - Deep origin valley $(0, 0, 0)$: ODD (`2k + 6m + 1` = exact $\mathcal{O}_L^3$-floor) wins AGAIN!

---

## Phase B — Live Adversarial Audit of Tracks P1-1, P1-2, P1-3 — **ALL `3/3` TRACKS SEALED CLEAN PASS (`8/8` Catches Sealed!)**

All three Wing-A (Pillar 1) tracks were audited line-by-line against `CF_SPINE` epistemic honesty, strict `#151` compliance (**ZERO resolution**, **ZERO Krull's Theorem**, **ZERO char-$p$ AKE**), arbitrary-rank $\mathbb{Z}$-group validity, Global-$(K^*)^n$ vs. Bounded-$\mathcal{O}_{K^*}^n$ precision, and independent execution under `/opt/homebrew/bin/python3 -u -W error` + upgraded AST8 (`imports = floats = binops = bad_calls = unused_defs = dead_locals = 0`). All `5` substantive Phase-B falsifiers are independently verified in `verify_phaseb_catches()` (`PB-1..PB-5`) of [lab_r25_redteam_p1.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r25_redteam_p1.py).

### Unified Wing-A Master Verdict Table (`200` Total Zero-Float Checks Across `4` Scripts)

| Track / Harness | Worker | Deliverables | Final Gate (`EXIT = 0`, `STRICT_AST8 = 0`) | Boss Outcome | Catches Raised & Sealed | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Wing-A Red-Team Harness** | `@hostile-referee` | [LAB_R25_REDTEAM_P1.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_REDTEAM_P1.md) + [lab_r25_redteam_p1.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r25_redteam_p1.py) | `p1aa=5 p1ab=5 p1b=5 p1c=5 phaseb=5 total=25` | `4` surgical Bosses + `5` Phase-B falsifiers (`PB-1..PB-5`) | Self-caught Regime-4 $k=1$ tie in Phase A | **`[Proved here]`** |
| **Track P1-1** (Wild $\Phi(2)$ Closure) | `@p1-degp2-closure` | [LAB_R25_CLOSE_100PCT_PHI2.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_CLOSE_100PCT_PHI2.md) + [lab_r25_close_100pct_phi2.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r25_close_100pct_phi2.py) | `e1=13 e2=13 e3=16 e4=16 total=58` | **BOTH** `BOSS-R25-P1A(a)` & `P1A(b)` crushed verbatim globally on $L^2$ (`5` gens, `3/0` leaves, algorithmic peel, exact `rf_eq`) | **`2/2`** (`R25-P11-1..2`) | **SEALED CLEAN PASS** |
| **Track P1-2** (Tame All-$n$ $\Phi(n, d, p)$) | `@p1-varprec-repair` | [LAB_R25_TAME_ALLN_UNIFORM_PHIN.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_TAME_ALLN_UNIFORM_PHIN.md) + [lab_r25_tame_alln_uniform_phin.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r25_tame_alln_uniform_phin.py) | `e1=11 e2=10 e3=16 e4=10 e5=14 total=61` | `BOSS-R25-P1B` crushed verbatim globally on $L^3$ (`8` flat gens, `8/0` leaves, deg `3` only, ZERO Frob `13`, exact `rf_eq`) | **`3/3`** (`R25-P12-1..3`) | **SEALED CLEAN PASS** |
| **Track P1-3** (Wild 3-Var AS $\Phi_{\mathrm{AS}}(3)$) | `@p1-ukp3-ukpn-scaling` | [LAB_R25_WILD_AS_3VAR_UNIFORM.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_WILD_AS_3VAR_UNIFORM.md) + [lab_r25_wild_as_3var_uniform.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r25_wild_as_3var_uniform.py) | `e1=15 e2=13 e3=10 e4=18 total=56` | `BOSS-R25-P1C` crushed verbatim globally on $L^3$ (`12` gens, `3+5/0` leaves, algorithmic peel, ALL 5 regimes, non-hardcoded Simplex LP) | **`3/3`** (`R25-P13-1..3`) | **SEALED CLEAN PASS** |

---

### Complete Phase-B Catch Ledger (`8/8` Real Catches Raised, Falsified, Patched & Sealed)

1. **`R25-P11-1` (`[Overclaim]` $\to$ SEALED, verified in `PB-1` & `Exp 1C (12)`):**
   - *Falsifier:* The non-monic cubics $F_{\mathrm{inf}}^{(2)} = (X Y + 1)^3 + t X^2(X Y + 1) + t X^3$ (char 2) and $F_{\mathrm{inf}}^{(3)} = (X Y - 1)^3 + t X^2(X Y - 1) + t X^3$ (char 3) are 100% globally pointless on $L^2$, yet $v(F_{\mathrm{inf}}(t^N, \mp t^{-N})) = 3N + 1 \to +\infty$ (forbidding any constant-$c$ global certificate $c/F \in R_\gamma^{\mathrm{alg}}$!), projective Chart 2 vanishes at $(0, 0) \in \mathcal{O}_L^2$, and rescaling $\tilde{Y} = X Y$ gives a triple root at $(0, 1)$ with $Q(0) = 0$.
   - *Resolution (`#444`):* Dropped all projective charts; kept Bounded-$\mathcal{O}_{K^*}^2$ closure unconditional for ALL char-3 cubics (`Thm 1.1(1)`) and ALL odd-$p$ cubics (`Thm 1.2(2)`); scoped Constant-$c$ Global-$(K^*)^2$ closure strictly to ALL $Y$-monic ($A_3 \in K^\times$) cubics across ALL $p \ge 2$ (`Thm 1.1(2)` + `Thm 1.2(1)`), proved via the exact **Outer-Ray Empty-Leaf Cardano–Möbius Identity** ($W_3^{\mathrm{out}} = t^2(A_2^6/B_0) H_{1,+} B_{1,+}^2 B_{2,-}^3 \in t^2 R_\gamma(R_{\mathrm{pole}}')$, `Exp 1A (4b)`); documented `Proposition 1.3` (`ZERO-AT-INFINITY-OBSTRUCTION`) with live exact weighted-global `rf_eq` $t / F_{\mathrm{inf}}^{(2)} \in R_\gamma[Y]$ (`Exp 1C (12)`).
2. **`R25-P11-2` (`[Gap/Polish]` $\to$ SEALED):**
   - *Catch:* Undefined $a_1, a_2$ before $a_2^{-2} H_{2,-} = B_{2,+}$ (`Thm 1.1`) and fractional $\frac{1}{2}\lambda$ in arbitrary-rank $\mathbb{Z}$-group (`Thm 2.2B(2)`).
   - *Resolution (`#444`):* Explicitly defined $a_1, a_2$ (`L61`) and replaced with fraction-free $2 W_B(G_{\mathrm{tot}}) \ge 2\sigma + \lambda$ + explicit $k \ge 1$ bound (`L131–L136`).
3. **`R25-P12-1` (`[False/Boundary]` $\to$ SEALED, verified in `PB-2` & `Exp 1D`):**
   - *Falsifier:* `Theorem 1.2` Parts 2–3 claimed tame $d = p - 1$ for $p \ge 5$, but at $p = 5$ half-index $e = (p-1)/2 = 2 < 3 = \deg(W^2 Y)$ and $\deg(F_4) = 6 > 5 = p$!
   - *Resolution (`#433`):* Scoped `Theorem 1.2` Parts 2–3 accurately to **all $p \ge 7$** (synced in Executive Summary), added $p = 5, n = 5, d = 4 < 5$ wild 3-var AS quartic to Part 1 + `Exp 1D`, and added bounded $\mathbf{P}(\mathbf{X}) \in \mathcal{O}_{K^*}[\mathbf{X}]^r$ hypothesis in `Lemma 1.1`.
4. **`R25-P12-2` (`[Gap]` $\to$ SEALED, verified in `PB-3` & `Exp 3E`):**
   - *Falsifier:* `Theorem 3.1` assumed uniform $q_k = 0$ on $\mu_k t^{q_k} U_k^3$, missing non-zero $q_k \in \{1, 2\}$ (witnessed by globally pointless $F_{\mathrm{mq}} = X_2^3 + t X_1 X_2 + t^2 X_1^3 + t$ over $\mathbb{F}_5((t))$ where $q_1 = 2 > r_0 = 1$ and $e_{2, 1} = 2 > 1 = e_{0, 1}$).
   - *Resolution (`#433`):* Full multi-$q_k \in \{0, 1, 2\}$ generalization of `Lemma 3.2` & `Theorem 3.1` with **(B4)**, $e_{q_k, r_\ell} = \lceil(2 r_\ell + q_k)/3\rceil$, Cases I–III, plus live `Exp 3E` verifying all `9/9` $(q, r)$ margins and exact Global-$L^2$ `rf_eq` on $F_{\mathrm{mq}}$.
5. **`R25-P12-3` (`[Polish]` $\to$ SEALED):**
   - *Catch:* Explicit $\gamma_p(W_k)$ + $H_-(W_k)$ in `Theorem 3.1` Case III `shell`, and explicit $c / (t^{r_\sigma} S_\sigma^{m_1}) \in R_\gamma(\sigma)$ in `Theorem 4.3`.
   - *Resolution (`#433`):* Both made completely explicit in §3–§4.
6. **`R25-P13-1` (`[Overclaim]` $\to$ SEALED across `#439` + `#441`, verified in `PB-4` & `Exp 1C (5)`):**
   - *Falsifier:* L47's naive 3-chart projective reduction fails for BOTH non-constant $A_1$ with zeros at infinity ($F_{\mathrm{inf3}} = (Z^2 + t X^2 Z + t^2 X^4) + t((X Y + 1)^2 + t X^2)^2$, where $v(F_{\mathrm{inf3}}(t^N, t^{-N}, 0)) = 4N + 2 \to +\infty$ and Chart 3 vanishes at $(0, 0, 0)$) AND constant-$A_1$ surfaces when $p m_{\mathrm{pole}} > \deg A_0$ or top form is degenerate ($Q_{\mathrm{quat}}$ with $m_{\mathrm{pole}} = 2$, and $Z^2 + Z + 1 + t X^2$ on Chart 3).
   - *Resolution (`#439`, `#441`):* Used exact $m_{\mathrm{pole}} = \max(\lceil \deg A_0 / p \rceil, \lceil \deg A_1 / (p-1) \rceil)$, scoped non-punctured Charts 2–3 strictly to **weighted-projectively pointless at infinity** surfaces, kept general affine-pointless surfaces on punctured bases, plus live `Exp 1C (5)` regression on $F_{\mathrm{inf3}}$.
7. **`R25-P13-2` (`[False/Step]` $\to$ SEALED, verified in `PB-5` & `Exp 2B (5)`):**
   - *Falsifier:* `Theorem 2.1B` Step 3 claimed isotropic $a U^2 + b V^2$ forces $\min(v(a), v(b)) > v(c_0^*)$, falsified by $F_{\mathrm{iso}} = Z^3 + t^{10} Z + t U^2 - t^5 V^2 + t^2$ (100% pointless on $\mathcal{O}_L^3$, isotropic $t U^2 - t^5 V^2$, yet $\min(1, 5) = 1 < 2 = v(c_0^*)$!); Step 2 also needed universal $(\widetilde{Y}, Z) \in \mathcal{O}_{K^*}^2$ quantification.
   - *Resolution (`#439`):* Fixed Step 2 to quantify over ALL $(\widetilde{Y}, Z) \in \mathcal{O}_{K^*}^2$, proved exact isotropic $v(b) > v(c_0^*)$ collapse ($v(a) \le v(b)$) dropping $b V^2$ into $t R_\gamma$ onto 2-var R24 `Theorem 2.3`, plus live `Exp 2B (5)` `1`-switch `rf_eq` on $F_{\mathrm{iso}}$ & $v(b) < v(c_0^*)$ Hensel root mod $t^{24}$.
8. **`R25-P13-3` (`[Polish]` $\to$ SEALED):**
   - *Catch:* 1-line $\dim\operatorname{rad}(B_{\widetilde{F}}) = 2 \implies L^2 a_2 \oplus L^2 a_3 = L$ isotropy step in `Theorem 2.1A(2)` Case (b), and explicit base-cell Zero-Krull certificates $A_1 / (t G^{p-1}), A_1 G / B_0 \in R_\gamma(U)$ in `Theorem 1.2(3)`.
   - *Resolution (`#439`):* Both added verbatim.

---

### Major Cross-Track Structural Discovery (Round 25 Pillar 1)
- **Zero-at-Infinity Constant-$c$ Global Obstruction (`R25-P11-1` & `R25-P13-1`):** Globally pointless affine polynomials with zeros at infinity achieving $\sup_{(K^*)^n} v(F) = +\infty$ (witnessed in both dim `2` by $F_{\mathrm{inf}}^{(2)}, F_{\mathrm{inf}}^{(3)}$ and dim `3` by $F_{\mathrm{inf3}}$) **strictly forbid** constant-$c$ global certificates $c / F \in R_\gamma^{\mathrm{alg}}(K^*(\mathbf{X}))_{\mathrm{loc}}$ AND break naive non-punctured projective chart clearing. Constant-$c$ global certificates hold unconditionally for $Y$-monic cubics (P1-1 `Thms 1.1(2), 1.2(1)`), global degree-3 anisotropic-top forms (P1-2 `Thm 3.1`), and weighted-projective-pointless surfaces (P1-3), whereas non-monic affine-global curves with zeros at infinity require **weighted-global** certificates $c / F \in R_\gamma^{\mathrm{alg}}(K^*(\mathbf{X}))_{\mathrm{loc}}[\mathbf{X}]$ (proved live for $F_{\mathrm{inf}}^{(2)}$ in `Exp 1C (12)`!).
