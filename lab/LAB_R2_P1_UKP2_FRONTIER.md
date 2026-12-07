# Round 2 Computational Discovery Lab — Front 5: The Last Two $\mathrm{UKP}_2$ Curve Doors

**Script:** [`lab_r2_p1_ukp2_frontier.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r2_p1_ukp2_frontier.py) — 100% exact arithmetic (`int`, `Fraction`, exact $\mathbb{F}_p[[t]]$ and 2-variable curve ring $\mathbb{F}_p[[t]][X]$ with exact $\{t, X\}$-basis $p$-splitting; `ZERO_FLOAT_CHECK: 0 0`, `EXIT=0`).

**Epistemic note:** This is a refereeless computational discovery report. Every finding is tagged strictly as `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`. No formal proofs are claimed from finite experiments.

---

## Executive Verdict

Neither of the last two $\mathrm{UKP}_2$ curve doors hits an intrinsic nonstandard obstruction — **both doors look structurally crackable** via clean finite-pass algebraic mechanisms that extend Round 1's Miracle Identity architecture! However, the lab **falsified naive 1-pass peeling in BOTH doors**, extracted the **exact minimal breakers**, and discovered the **exact structural repairs** required for Round 3 formalization:

1. **Front 5a ($p = 3, d = 9$ multi-monomial O2):**
   - **Universal Lucas $p$-Block Law:** $D_W^{(2)} F(W) = a_8 Y^2 + a_5 Y + a_2$ ($Y = W^3$) is a pure **quadratic in $Y = W^3$** (degree $2$ prime to $3$) with shift-invariant discriminant $\Delta_2 = a_5^2 - a_8 a_2$.
   - **Naive 1-pass AND 2-pass cube-root peeling `[Falsified in lab]`:** When $s_6 V^2$ or $q_{10} V$ dominates alongside active $s_8 U^2 V^2$ at $v(V_2) = 0$, naive cube-root peeling fails (`1,956` polytope counterexamples) and **stalls geometrically** ($x_k = 1 - (2/9)^k (1 - x_0) < 1$); explicit $\mathbb{F}_3[[t]]$ breaker at $M = 161$ (`5a-D1`: Pass 1 gives `150 < 161`, Pass 2 still gives `158 < 161`).
   - **Exact Repair (`[Observed in lab]`):** **2-Stage Additive $L_V$-Peel** (Stage 1: cube-root peel $R_0 = G_0^3 + \dots$ kills $s_6 \Delta V^2 > 9\tau$ unconditionally; Stage 2: additive `(A2)` peel of $L_V(Z) = Z^3 + (q_{10} + s_6 G_0) Z$ kills all of $s_6 V^2 + q_{10} V$ in ONE shot, repairing `5a-D1` to `162 >= 161`).
   - **2-Fold Étale Cover $T^2 = \Delta_2(X)$ (`[Observed in lab]`):** Necessary when $\Delta_2(X) / s_8^2$ is a square in $K_2$ but non-square in $K_1(X)$ (explicit curve breaker `5a-D3` where trace center fails O1 at `82 < 91`, while $T^2 = \Delta_2(X)$ kills $q_{0,2} \equiv 0$ identically); when $\Delta_2/s_8^2$ is non-square in $K_2$, zero cancellation forces $v(q_{0,2}) > 7\tau$ and $v(s_8 V_2^2) > 7\tau$ automatically with **0** polytope failures!
   - **General cubic block $V = W^3 + c_2 W^2 + c_1 W + b_0$ (`[Falsified in lab]` as preferred tool):** Setting $c_1, c_2 \neq 0$ destroys $D_W^{(1)} V = 0$ and $\{t, X\}$-cube peeling; Frobenius block $V = U^3 + b$ + 2-fold cover $T^2 = \Delta_2$ is strictly superior.
   - **Curve Exit B2 ($Z^\circ$, degree $9 \to 3$):** Survives ALL 5 couplings active simultaneously (`5a1`), non-square $\Delta_2$ (`5a2b`), $Q_2$ internal cancellation $v(s_6) < 3\tau$ (`5a-D5`), $Q_2 V^2 + Q_1 V$ cancellation $v(q_{10}) < 6\tau$ (`5a5`), and degenerate $a_8 = 0$ (`5a6`), with bounded Exit B2 multipliers $\le 5$ across all channels.

2. **Front 5b ($p = 2, d = 8$ non-pure octics):**
   - **Exact 3-Level Nested Identity:** After $W = a_6/a_7 + U$ ($v(a_6) \ge v(a_7)$), $b_1 := s_5/a_7$, $V_1 := U^2 + b_1$, $b_{2,\mathrm{raw}} := s_3/a_7$, $b_2 := b_{2,\mathrm{raw}} + b_1^2$, $V_2 := V_1^2 + b_2 = U^4 + b_{2,\mathrm{raw}}$ yields the **exact char-2 identity**
     $$F_1(X, U) \;=\; V_2^2 + a_7 U V_1 V_2 + s_4 V_2 + s_2 V_1 + \widehat{a}_1 U + R_0(X) \qquad (\widehat{a}_1 := s_1 + s_5 s_3/a_7).$$
   - **Pure 3-Level Miracle Identities (`[Observed in lab]`):** Exhaustive polytope check (`1,560` cases at $\tau = 16, M = 128$) shows ALL 4 non-additive margins (`ut7, B0_ut6, C0_ut5, G0_ut3`) are strictly $> 32\tau = 4(8\tau)$ (and we found the exact 1-line linear-combination proof for all 4!).
   - **Genuinely New $d = 8$ Obstruction #1 — Non-$V_2$ Couplings $s_2 V_1$ and $\widehat{a}_1 U$ (`[Falsified in lab]` for 1-pass peel):** Absent at $d = 4$, $s_2 V_1$ and $\widehat{a}_1 U$ do NOT multiply $V_2$ and **strictly break single-pass 3-level peeling** (`192` polytope fails on `C0_ut5`, `75` fails on `B0_ut6`; explicit $\mathbb{F}_2[[t]]$ breakers at $M = 169$: `s2*V1` gives `165 < 169`, `a1_hat*U` gives `168 < 169`). **Exact Repair (`[Observed in lab]`):** **2-pass 3-level peel** absorbing $s_2 C_0 + \widehat{a}_1 B_0$ into $R_0$ drops failures **`192 -> 0`** and **`75 -> 0`** across the entire polytope (repairing both $M = 169$ breakers to `185 >= 169` and `174 >= 169`).
   - **Genuinely New $d = 8$ Obstruction #2 — 3-Level Curve Cross-Coupling $a_7 U G_0 b_1' \Delta x$ on $Z_2^\circ$ (`[Observed in lab]`):**
     - **Level-2 Exit B2 ($\Lambda_{B_2} < \nu_2$):** The smooth curve $Z_2^\circ := \{U^4 + b_{2,\mathrm{raw}}(X^\circ) + G_0(X^\circ) = 0\}$ has exact $X^\circ$-derivative $\widetilde{B}_2'(X^\circ)$ (since $D_X^{(1)}(b_1^2) \equiv 0$ in char 2!) and drops degree **$8 \to 2$ directly** (`5b1`, `5b-E3`, multiplier $\le 14/5 < 3$)! When small $\Lambda_{b_1}$ makes the cross-term $a_7 U G_0 b_1' \Delta x$ beat $2\nu_2$ (`5b2`: linear term `68 < 76`, breaking $Z_2^\circ$), **$x$-NH (`T3`) fires unconditionally** (`5b2`: margin `+18`)! The two conditions ($E > \nu_2 + \Lambda_{B_2}$ vs $E < 4\tau + \Lambda_{B_2}$) **overlap by $4\tau - \nu_2 > 0$ with ZERO dead zone**!
     - **Level-1 Exit B2 ($\Lambda_{B_2} \ge \nu_2, \Lambda_{B_1} < \nu_1$):** $Z_1^\circ := \{\widetilde{U}^2 + \widetilde{B}_1(X^\circ) = 0\}$ drops degree **$8 \to 4$ cleanly** (`5b3`, multiplier $\le 84/13 < 7$), directly feeding Round 1's 100%-proved `Corollary T17-Char2-Quartic-Complete`, with an analogous **zero-dead-zone overlap** ($3\nu_1 + \Lambda_{B_1} < 6\tau + \Lambda_{B_1}$) against $x$-NH (`T3`)!
   - **Degenerate $a_7 = 0$ Strata + Deep Additive `O1-d8`:** Found exact unified 3-level identity for $a_6$-dominant (`5b-E2`, `20/20` checks), exact $a_5 / a_3$ blocks (`Degen_III4`, `5b-E1` Artin–Schreier-coupled $a_5 U^5 + a_3 U^3 + a_1 U$), and confirmed `O1-d8` (deep additive $W^8 + a_4 W^4 + a_2 W^2 + a_1 W - P(V)$) has tiny bounded Case-4 gaps (`max (M-m1e)/delta = 3`, `max (M-m2e)/delta = 6`, `max (M-m3e)/delta = 10` across all $32^3$ grid states, `5b-E5`)!

---

## Section 1: Front 5a — $p = 3, d = 9$ Multi-Monomial O2 Map

### 1.1 Universal Lucas $p$-Block Structure `[Observed in lab]`
For any monic $F(W) = W^9 + \sum_{j=0}^8 a_j(X) W^j$ in characteristic $3$:
- By Lucas's theorem, $D_W^{(6)} F = a_8 W^2 + a_7 W + a_6$. Whenever $a_8 \neq 0$ and $v(a_7) \ge v(a_8)$, shifting $W = a_7/a_8 + U$ kills $a_7 \equiv 0$ identically. (When $v(a_7) < v(a_8)$, zero cancellation in $D^{(7)} F = a_7 + 2 a_8 W$ forces $2\tau < v(a_7) < v(a_8)$, Branch II — **0** polytope failures in `5a-D2`!)
- By Lucas's theorem, $D_U^{(2)} F = s_8 Y^2 + s_5 Y + s_2$ ($Y := U^3$) is a **pure quadratic in $Y = U^3$** with shift-invariant discriminant $\Delta_2 := s_5^2 - s_8 s_2 \pmod 3$. Setting $V := U^3 + b(X)$ gives the exact decomposition
  $$F(X, U) \;=\; V^3 + Q_2(X, U) V^2 + Q_1(X, U) V + q_{0,2}(X) U^2 + q_{0,1}(X) U + R_0(X),$$
  where **$q_{0,2}(X) \equiv D_U^{(2)} F(-b(X))$ identically!**
  - **Case $\Delta_2 / s_8^2$ non-square in $K_2$:** Choose the rational trace center $b = -s_5/s_8$; then $D_U^{(2)} F(u_2) = s_8 V_2^2 - \Delta_2/s_8$ has **zero cancellation**, forcing BOTH $v(q_{0,2}) = v(\Delta_2/s_8) > 7\tau$ and $v(s_8 V_2^2) > 7\tau$ without any cover!
  - **Case $\Delta_2 / s_8^2$ square in $K_2$ (possibly non-square in $K_1(X)$):** Pass to the smooth **2-fold étale cover** $T^2 = \Delta_2(X)$ (degree $2$, prime to $p = 3$!), where the root $-b(T)$ of $D_U^{(2)} F = 0$ is rational and kills **$q_{0,2} \equiv 0$ identically**!

### 1.2 Exact Polytope Results & Minimal Breaker (`[Falsified in lab]` $\to$ `[Observed in lab]` Repair)

Exhaustive exact rational polytope sweep at $\tau = 18, M = 9\tau = 162$ (Part 1 of `lab_r2_p1_ukp2_frontier.py`):

| Dominant Coupling Channel | Single-Pass Fails | Worst Margin ($9\times$ cleared) | Minimal Failing Term & Tuple | Status |
| :--- | :---: | :---: | :--- | :--- |
| `s6*V^2` (with active `s8`) | **1,956** | `-97` | `s8_G02_ut2` at `(s6=109, s8=127, th=18, vV=0, mu=109)` | `[Falsified in lab]` (1-pass & $k$-pass naive!) |
| `q10*V` (with active `s8/s6/q12`) | **1,956** | `-97` | `s8_G02_ut2` at `(q10=109, s8=127, th=18, vV=0, mu=109)` | `[Falsified in lab]` (1-pass & $k$-pass naive!) |
| `q11*U*V` (with active `s8/q12`) | **0** | $> 0$ | none | `[Observed in lab]` |
| `q12*U^2*V` (with active `s8`) | **0** | $> 0$ | none | `[Observed in lab]` |
| `q02*(U - c)^2` (non-sq $\Delta_2$) | **0** | $> 0$ | none | `[Observed in lab]` |
| Branch II $2\tau < v(a_7) < v(a_8)$ | **0** | $> 0$ | none (`5a-D2`) | `[Observed in lab]` |

- **Exact Breakage Mechanism (`5a-D1`, explicit $\mathbb{F}_3[[t]]$ witness at $M = 161, \tau = 161/9$):**
  Take $F(U) = (U^3 + b)^3 + (t^{126} U^2 + t^{108})(U^3 + b)^2 + R_0$ with $u_2 = t^{18}$, $b = 1 - t^{54}$ ($V_2 = 1$).
  - **Pass-1 naive cube-root peel:** $G_0 = -1 - t^{36} \implies v(\widetilde{u}_2) = 12 \implies v(s_8 G_0^2 \widetilde{u}_2^2) = 126 + 24 = \mathbf{150 < 161}$ (**BREAKS**).
  - **Pass-2 naive cube-root peel:** $s_6 G_0 \Delta V = t^{144} \implies v(\widetilde{u}_2^{(2)}) = 16 \implies v(s_8 G_0^2 (\widetilde{u}_2^{(2)})^2) = 126 + 32 = \mathbf{158 < 161}$ (**STILL BREAKS** — geometric stall $x_k = 1 - (2/9)^k (1 - x_0) < 1$!).
  - **Exact Repair (2-Stage Additive $L_V$-Peel):** After Stage 1 ($R_0 = G_0^3 + \dots$, which unconditionally forces $v(s_6 \Delta V_2^2) \ge \frac{1}{3} s_6 + \frac{4}{3}(s_6 + v_V) > 9\tau$), the $V$-only part is **100% additive in $\Delta V$ mod $9\tau$**: $L_V(\Delta V) := \Delta V^3 + (q_{10} + s_6 G_0)\Delta V$. Peeling $\widetilde{R}_0$ against $L_V$ in ONE `(A2)` step gives $v(\widetilde{u}_2) = 18 \implies v(s_8 G_0^2 \widetilde{u}_2^2) = \mathbf{162 \ge 161}$ (**100% REPAIRED!**), reducing the effective coupling floor to $\{s_8 U^2 V^2, q_{12} U^2 V, q_{11} U V, q_{0,2}(U-c)^2\}$ where **0 failures** occur.

### 1.3 True 2-Variable Curve $\mathbb{F}_3[[t]][X][W]$ Witnesses & Exit B2 Multipliers `[Observed in lab]`

Exact Exit B2 curve multiplier $\max (9\tau - 3\nu)/(\nu - \Lambda_B)$ at $\tau = 18, M = 162$:
- `s8*U^2*V^2`: **`3`** (worst `(73, 0, 36, 49, 44)`)
- `s6*V^2`: **`51/11`** ($\lceil \cdot \rceil = 5$, worst `(109, 0, 37, 26)`)
- `q12*U^2*V`: **`3/2`** ($\lceil \cdot \rceil = 2$)
- `q11*U*V`: **`3/2`** ($\lceil \cdot \rceil = 2$)

True 2-variable curve witnesses at $M = 91$ ($\tau = 91/9$, with genuine $\{t, X\}$-basis $\Lambda_B < \nu$):

| Witness | Stress Feature Tested | $\nu$ / $\Lambda_B$ | O1? | $x$-NH (`T3`)? | $Z^\circ$ (deg $9 \to 3$)? |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `5a1` | ALL 5 couplings (`s8, s6, q12, q11, q10`) active + Exit B2 | $28 / 21$ | No (`82/91`) | No (`m=-1`) | **Clean deg 3** (`t1..t3 = [89, 96, 84]`) |
| `5a2` | Non-square $\Delta_2$, active $q_{0,2}(U-X)^2 < M$, Exit B1-a | $30 / \infty$ | **Yes (`92/91`)** | Yes (`m=+9`) | N/A |
| `5a2b` | Non-square $\Delta_2$, active $q_{0,2}(U-X)^2 < M$, Exit B2 | $30 / 24$ | No (`88/91`, `add1=80`) | No (`m=-28`) | **Clean deg 3** (`t1..t4 = [100, 106, 90, 130]`) |
| `5a5` | Multi-layer cancel $Q_2 V^2 + Q_1 V$ with $v(q_{10}) = 56 < 6\tau$ | $27 / 23$ | No (`90/91`) | Yes (`m=+14`) | **Clean deg 3** (`t1..t3 = [83, 90, 81]`) |
| `5a6` | Degenerate $a_8 = 0$, $a_7 U V^2$ + Exit B2 | $29 / 25$ | Yes | No (`m=-4`) | **Clean deg 3** (`t1..t3 = [91, 95, 87]`) |
| `5a-D3` | Non-rational square $\Delta_2(X) = t^{72} X$, $v(q_{0,2}) = 68 < 7\tau$ | trace: $v_{\widetilde{u}}=7$ | **No (`82/91`)** | Yes (linear $X$) | 2-fold cover $T^2=X$ kills $q_{0,2} \equiv 0$, boosts $v(V_2): 21 \to 27$ |
| `5a-D5` | Internal $Q_2$ cancel $v(s_6) = 30 < 3\tau$ + finite $\nu$ + Exit B2 | $29 / 24$ | — | — | **Clean deg 3** (`t1..t3 = [90, 93, 87]`) |

### 1.4 Candidate Architecture & Remaining `[Open]` Subtleties for Front 5a `[Conjecture]` / `[Open]`
- **Candidate Proof Architecture (`[Conjecture]`):** (1) Lucas $D^{(6)}$ linear shift ($v(a_7) \ge v(a_8)$) or Branch II ($2\tau < v(a_7) < v(a_8)$), or degenerate $a_8 = 0$ strata; (2) Lucas $D^{(2)}$ quadratic discriminant split: non-square $\Delta_2/s_8^2$ uses rational trace center $b = -s_5/s_8$ (zero cancellation), square $\Delta_2/s_8^2$ passes to the smooth 2-fold étale cover $T^2 = \Delta_2(X)$ killing $q_{0,2} \equiv 0$; (3) **2-Stage Additive $L_V$-Peel** kills $s_6 V^2 + q_{10} V$ unconditionally; (4) Unified Exit A / B1-a (O1) / B1-b (`T3`) / B2 ($Z^\circ$ degree $9 \to 3$, feeding `T17-AllDeg-BelowP2`!).
- **`[Open]` technical edge cases to check before Round 3 proof:**
  1. Complete degenerate strata classification when $v(a_8), v(a_7), v(a_6)$ are all deep/zero and $a_5 W^5 + a_4 W^4 + a_2 W^2$ interacts with curve Exit B2 (especially non-integral $b = a_2/a_5$ or $v(s_5) < v(s_8)$).
  2. Curve-varying $L_V$-peel compatibility on unit-Jacobian charts (making sure Stage 2's additive $L_V$-peel interacts cleanly with the `T1` additive-$\widetilde{B}$ collapse in Step 2.4 of Round 1).
  3. Internal cancellation across ALL 3 terms of $Q_1(U) = q_{12} U^2 + q_{11} U + q_{10}$ simultaneously with $\Lambda_B < \nu$ and non-unit $q_{0,1}$.

---

## Section 2: Front 5b — $p = 2, d = 8$ Non-Pure Octics Map

### 2.1 Exact 3-Level Nested Identities (Generic $a_7 \neq 0$ & Degenerate $a_6$-Dominant) `[Observed in lab]`
1. **Generic ($a_7 \neq 0$, $v(a_6), v(s_5), v(s_3) \ge v(a_7)$):**
   Shift $W = a_6/a_7 + U$ (kills $a_6 \equiv 0$). From $D_U^{(5)} F_1 = a_7 U^2 + s_5$ and $D_U^{(3)} F_1 = a_7 U^4 + s_3$, put $b_1 := s_5/a_7$, $V_1 := U^2 + b_1$, $b_{2,\mathrm{raw}} := s_3/a_7$, $b_2 := b_{2,\mathrm{raw}} + b_1^2$, $V_2 := V_1^2 + b_2 = U^4 + b_{2,\mathrm{raw}}$. Then **identically in char $2$**:
   $$F_1(X, U) \;=\; V_2^2 + a_7 U V_1 V_2 + s_4 V_2 + s_2 V_1 + \widehat{a}_1 U + R_0(X) \qquad \bigl(\widehat{a}_1 := s_1 + s_5 s_3 / a_7\bigr).$$
2. **Pure 3-Level First Miracle Identities (`[Observed in lab]`, algebraically exact!):**
   Under $2\nu_2 \ge \mu = a_7 + \theta + v_1 + v_2$ and the 7 Outcome-4 inequalities ($a_7 + \theta_S > |S|\tau$), ALL 4 non-additive monomials after 3-level peeling ($v(\widetilde{u}_2) \ge \nu_2 / 4$) satisfy **exact $32\tau = 4(8\tau)$ linear combinations**:
   - `ut7`: $4 a_7 + 7\nu_2 \ge \frac{7}{2}(a_7 + \theta) + \frac{7}{2}(a_7 + v_1 + v_2) + \frac{1}{2} a_7 > 32\tau$ (`min margin +29` across `1,560` grid cases);
   - `B0_ut6`: $4(a_7 + \theta) + 6\nu_2 \ge 3(a_7 + \theta + v_1) + 3(a_7 + \theta + v_2) + (a_7 + \theta) > 32\tau$ (`min +14`);
   - `C0_ut5`: $4(a_7 + v_1) + 5\nu_2 \ge \frac{5}{2}(a_7 + \theta + v_1) + \frac{5}{2}(a_7 + v_1 + v_2) + \frac{3}{2}(a_7 + v_1) > 32\tau$ (`min +15`);
   - `G0_ut3`: $4(a_7 + v_2) + 3\nu_2 \ge \frac{3}{2}(a_7 + \theta + v_2) + \frac{3}{2}(a_7 + v_1 + v_2) + \frac{5}{2}(a_7 + v_2) > 32\tau$ (`min +17`).
3. **Degenerate $a_7 = 0$, $a_6$-dominant (`5b-E2`, `20/20` exact random checks):**
   Put $b_1 := a_4/a_6$, $V_1 := U^2 + b_1$, $b_{2,\mathrm{raw}} := a_2/a_6$, $b_2 := b_{2,\mathrm{raw}} + b_1^2$, $V_2 := V_1^2 + b_2$. Using $a_5 U V_1^2 = a_5 U(V_2 + b_2)$, **identically in char $2$**:
   $$F(X, U) \;=\; V_2^2 + \bigl(a_6 V_1 + a_5 U\bigr) V_2 + a_3 U V_1 + \widehat{a}_1 U + R_0(X).$$
   Same exact 3-level structure! (And for $a_7 = a_6 = 0$, $a_5$-dominant has $D^{(4)} F = a_5 U + a_4$ + Artin–Schreier quadratic $D^{(1)} F = a_5 Y^2 + a_3 Y + a_1$ in $Y = U^2$; $a_3$-only has $D^{(2)} F = a_3 U + a_2$ or 2-pass 8th-root peel — both close `III4`!)

### 2.2 Genuinely New $d = 8$ Obstructions Found & Repaired (`[Falsified in lab]` $\to$ `[Observed in lab]`)

1. **Obstruction 5b-I: Non-$V_2$ Couplings $s_2 V_1$ and $\widehat{a}_1 U$ Break Single-Pass 3-Level Peeling!**
   - **Polytope (`tau = 16, M = 128`):**
     - `s2*V1` dominance: **192** Pass-1 failures (worst `-19/8` on `C0_ut5` at `(s2=97, a7=65, th=0, v1=0, v2=48)`).
     - `a1_hat*U` dominance: **75** Pass-1 failures (worst `-9/4` on `B0_ut6` at `(a1h=113, a7=41, th=0, v1=24, v2=56)`).
   - **Explicit $\mathbb{F}_2[[t]]$ Breakers at $M = 169$ ($\tau = 169/8$):**
     - `s2*V1` (`a7 = t^85, s2 = t^128, u2 = 1 + t^10, V1_2 = 1, V2_2 = t^63`): Pass 1 gives $v(\widetilde{u}_2) = 16$, `nonadd[5] = 165 < 169` (**BREAKS**).
     - `a1_hat*U` (`5b-E4`: `a7 = t^54, a1_hat = t^152, u2 = 1 + t^10, V1_2 = t^32, V2_2 = t^74`): Pass 1 gives $v(\widetilde{u}_2) = 19$, `nonadd[6] = 168 < 169` (**BREAKS**).
   - **Exact Repair (2-Pass 3-Level Peel):** Absorbing $s_2 C_0 + \widehat{a}_1 B_0$ into $R_0$ and re-peeling once drives **BOTH** polytopes from **`192 -> 0`** and **`75 -> 0`** failures, repairing the two $M = 169$ breakers to `min_nonadd = 185 >= 169` and `174 >= 169`!

2. **Obstruction 5b-II: 3-Level Curve $Z_2^\circ$ Cross-Coupling ($a_7 U G_0 b_1' \Delta x$) & Zero-Dead-Zone `T3` Overlap!**
   True 2-variable curve witnesses at $M = 81$ ($\tau = 81/8$) in $\mathbb{F}_2[[t]][X][W]$:

| Witness | 3-Level Curve Regime | $\nu_2/\Lambda_{B_2}$, $\nu_1/\Lambda_{B_1}$ | $x$-NH (`T3`)? | $Z_2^\circ$ (deg $8 \to 2$)? | $Z_1^\circ$ (deg $8 \to 4$)? |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `5b1` | Pure 3-level, Level-2 Exit B2 ($\Lambda_{b_1} = \infty$) | $38/35$, $19/\infty$ | No (`m=-5`) | **Clean deg 2** (`t1..t2 = [81, 76]`) | N/A |
| `5b2` | Level-2 Exit B2 + small $\Lambda_{b_1} = 4$ ($a_7 U G_0 b_1' \Delta x$) | $38/35$, $19/\infty$ | **Yes (`m=+18`)** | **BROKEN** (`t1=68 < 2nu2=76`) | N/A |
| `5b3` | Level-1 Exit B2 ($\Lambda_{B_2} = \infty \ge \nu_2, \Lambda_{B_1} = 18 < 19$) | $38/\infty$, $19/18$ | No | N/A | **Clean deg 4** (`t2=81, t4=76`) |
| `5b-E3` | ALL 4 couplings live + finite $\nu_2 = 39$ + Level-2 Exit B2 | $39/35$, — | — | **Clean deg 2** (`t1..t2 = [81, 78]`) | N/A |
| `5b-E1` | Artin–Schreier degenerate $a_5 U^5 + a_3 U^3 + a_1(X) U$ | $x_2 = t^2 + t^{17}$ | No (`m=-1`) | N/A | **Direct `T3` on $Z_1^\circ$ (`t0=81`)** |

   - **Key structural discovery (`[Observed in lab]` + exact algebra):**
     - **Level-2 ($Z_2^\circ$ deg $8 \to 2$, multiplier $\le 14/5 < 3$):** $Z_2^\circ = \{U^4 + b_{2,\mathrm{raw}}(X^\circ) + G_0(X^\circ) = 0\}$ is smooth in $X^\circ$ with derivative $\widetilde{B}_2'(X^\circ)$ (since $D_X^{(1)}(b_1^2) \equiv 0$ in char 2). Let $E := \Lambda_{H_1}$ be the $x$-slope valuation of the linear $\Delta x$ terms (including $a_7 U G_0 b_1' + s_2 b_1'$). Then $Z_2^\circ$ degree-2 drop holds for $E > \nu_2 + \Lambda_{B_2}$, while $x$-NH (`T3`) holds for $E < 4\tau + \Lambda_{B_2}$ — **overlapping by $4\tau - \nu_2 > 0$ with ZERO dead zone!**
     - **Level-1 ($Z_1^\circ$ deg $8 \to 4$, multiplier $\le 84/13 < 7$):** Since $B_2 = b_{2,\mathrm{raw}} + b_1^2 + G_0$, $b_1$ cancels identically in $B_1 = b_1 + C_0$, and odd $X$-degree in $B_1$ arises from $X^2$-terms of $b_{2,\mathrm{raw}} + G_0$ (`5b3`). $Z_1^\circ$ drops degree $8 \to 4$ (directly feeding Round 1's `Corollary T17-Char2-Quartic-Complete`), and its linear-term condition $\Lambda_{H_1} > 3\nu_1 + \Lambda_{B_1}$ overlaps $x$-NH (`T3` at $k=4$: $\Lambda_{H_1} < 6\tau + \Lambda_{B_1}$, and $k=2$: automatic by $+8\tau$) by **$3(2\tau - \nu_1) > 0$ with ZERO dead zone!**

3. **Door 5b-III: Deep Additive Degree-8 (`O1-d8`) Probe (`5b-E5`, `[Observed in lab]`):**
   Every Exit B1-a collapse at $d = 8$ lands in deep additive $W^8 + a_4 W^4 + a_2 W^2 + a_1 W - C(q) \equiv 0 \pmod{B_M}$ ($v(a_4) > M/2, v(a_2) > 3M/4, v(a_1) > 7M/8$), which is NOT yet covered by Round 1's $e = 2$ O1 or pure-Frobenius O3. Our exact `Fraction` probe over all $32^3 = 32{,}768$ grid states at $M = 64, \delta = 1$ found only **7** Case-4 states with tiny bounded effective gaps:
   $$\max \frac{M - \widetilde{\mu}_1^{\mathrm{eff}}}{\delta} = 3, \qquad \max \frac{M - \widetilde{\mu}_2^{\mathrm{eff}}}{\delta} = 6, \qquad \max \frac{M - \widetilde{\mu}_3^{\mathrm{eff}}}{\delta} = 10,$$
   indicating that at most $K \le 4$ zooms annihilate all $k \ge 2$ terms of all 3 layers and drop straight into `Lemma T17-Flin-DegreeDrop-AllE`!

### 2.3 Candidate Architecture & Remaining `[Open]` Subtleties for Front 5b `[Conjecture]` / `[Open]`
- **Candidate Proof Architecture (`[Conjecture]`):** (1) **O1-d8** (lift Round 1's `Theorem T17-DeepAdd-DegP2-AllCurves` from $e = 2$ to $e = 3$ via 3-level $\widetilde{\mu}_j^{\mathrm{eff}}$ Case-4 zooms + `T17-Flin-DegreeDrop-AllE`); (2) **Non-pure octic O2** via 3-level block ($a_7$-generic, $a_6$-dominant, $a_5 / a_3$-degenerate) + **2-pass 3-level peel** (absorbing $s_2 C_0 + \widehat{a}_1 B_0$) + Level-2 $Z_2^\circ$ (`deg 8 -> 2`) / Level-1 $Z_1^\circ$ (`deg 8 -> 4`, feeding `Corollary T17-Char2-Quartic-Complete`) / $x$-NH (`T3`) overlap dichotomy!
- **`[Open]` technical edge cases to check before Round 3 proof:**
  1. Complete non-integral strata ($v(a_6) < v(a_7)$, $v(s_5) < v(a_7)$, $v(s_3) < v(a_7)$) with simultaneous $a_7, a_6, a_5, a_3$ mid-depth cancellations on curves.
  2. Unit-Jacobian chart Stage II (`T1` additive-$\widetilde{B}$ collapse) at Level 2 and Level 1 simultaneously (ensuring finite Newton-slope termination when both $S_{B_2}$ and $S_{B_1}$ interact with $s_2 V_1 + \widehat{a}_1 U$).
  3. Non-pure integral-$\tau$ residue factorizations at $d = 8$ in $\mathbb{F}_2[U]$ (e.g. $(U^2 + U + 1)^4$ and irreducible quartics squared $(U^4 + U + 1)^2$, generalizing the $(U^2 + U + 1)^2$ weak-boundary check of `Corollary T17-Char2-Quartic-Complete`).

---

## Cross-Pollination Note (Front 3 / Pillar 1)
- In `#29`, `@p1-ukp3-ukpn-scaling` observed that wild char-2 `C23`/`C24` benchmarks reduce cleanly to an ordinary $\mathbb{F}_2$ Artin–Schreier trace defect; similarly in our Front 5b (`5b-E1`), the degenerate $a_7 = a_6 = 0$ octic stratum produces a char-2 Artin–Schreier quadratic $D_U^{(1)} F = a_5 Y^2 + a_3 Y + a_1(X)$ in $Y = U^2$ which still collapses cleanly onto $Z_1^\circ$ (`T3` / deg $8 \to 4$).
- Both Front 5a (`p = 3, d = 9`) and Front 5b (`p = 2, d = 8`) invoke degree-$p$ / degree-$4$ transfers on smooth curves (using base-precision `T17-Monic-DegP` / `Corollary T17-Char2-Quartic-Complete` on unit-Jacobian charts and audited `T17-VarPrec` on non-base annuli), so closing them in Round 3 builds directly on Round 1's already-audited foundation without touching Bottleneck A!
