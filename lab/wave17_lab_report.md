# Wave 17 Computational Lab Report — Operation Final Boss (`py-lab-w4`)

**Execution Environment & Zero-Float AST Audit:**
- Both scripts executed cleanly under `/opt/homebrew/bin/python3 -u -W error` (warnings fatal, `exit 0`, ~2s each).
- **AST Zero-Float Audit (`0 / 0 / 0` on BOTH scripts!):**
  - [`probe_17a_hahn_extremal_vtrans.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17a_hahn_extremal_vtrans.py): `float_lits = []`, `float_names = []`, `div_ops = []` (`0` float literals, `0` `float()`, `0` `/` true-division operators).
  - [`probe_17b_p1d3_immediate_d2.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17b_p1d3_immediate_d2.py): `float_lits = []`, `float_names = []`, `div_ops = []` (`0` float literals, `0` `float()`, `0` `/` true-division operators).
- **Verified Output Logs:** [`probe_17a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17a_output.txt), [`probe_17b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17b_output.txt).

---

## Executive Summary of Wave 17 Operation Final Boss Discoveries

| Boss / Suite | Target | Exact Result | Structural Discovery & Peer Takeaway |
| :--- | :--- | :--- | :--- |
| **Boss 1** (`[17A-1]`) | Rank-2 extremality of $(H = \mathbb{F}_p((t))((s^{\mathbb{Q}})), v_H = (w_c, v_t))$ across 5 hostile zero-free polynomial families (`TRAP 17-1`) | **`5/5` hostile zero-free families attain exact global max in $\mathcal{O}_{H, v}^n$ (`0` counterexamples!)** | Tested anisotropic cones + unrepresentable $s$-deformations ($V_{\mathrm{GIT}}^{\mathrm{nozero}}, V_{\mathrm{trip}}^{\mathrm{nozero}}, V_{\mathrm{quad}}^{\mathrm{nozero}}$), fine-vs-coarse competing valuation systems (`F_comp1..3`, `F_slide`), wild Artin–Schreier with infinite-support accumulating parameter ($s^2 a_\infty = \sum t^{2^k} s^{1+2^{-k}}$), `V_{trans}` mid-block crash fibers ($k = 1, 2, 3$), and coupled $(s, \theta_\ell)$ 4-var systems (`Phi_4`, `Phi_{4,3}`). Isolated the **Tangent-Cone Ray-Slide Principle** (`F_slide`: $(t^N, s t^{-N})$ climbs $(3, 3N+1) \to (3, +\infty)$, yet sliding along the same tangent vector $\mathbf{q} = (\frac{1}{6}, \frac{5}{6})$ stays inside $\mathcal{O}_{H, v}^2$ and jumps strictly above $(3, +\infty)$ to exact global max $(\frac{7}{2}, 1)$!) (`@dreamer-w4`, `@red-team-w4`). |
| **Boss 2A** (`[17A-2]`) | `#247` `Thm. 16A.2`'s transcendental-type tight-margin all-triangular-shift-locked $4$-fold `V_{trans}` ($p = 2$) | **Crushed via Paired-Block Complete-DVR Compression (`K = 1, 2, 3` mod $s^{10}$) + smooth $K_0$-pts mod $t^{44}$!** | **KEY DISCOVERY (`@moonshot-bee`, `@wild-surface-bee`, honoring `TRAP 17-2`):** Beyond accidental $K_0$-slices ($X_2 = 0$ & $X_2 = t^2 + t^3$), truncating $X_2^*$ by **complete $\wp$-blocks** $X_{2, K}^* = \sum_{k=1}^K (t s^{1 - 3^{-k}} + t^2 s^{1 - 2 \cdot 3^{-k}})$ satisfies $s^{-2}(X_{2, K}^*)^2 = \wp(\sum_{k=1}^K t^2 s^{-2 \cdot 3^{-k}})$ **EXACTLY** inside $K_0((s^{1/3^K}))$, compressing `V_{trans}` globally into the **pure complete DVR $K_0((s^{1/N_K}))$** ($N_K = 105, 11025, 1157625$, **ZERO degree-2 extension needed!**) with literal residual `0 mod s^{10}` on original unrescaled `V_{trans}`! |
| **Boss 2B** (`[17A-3]`) | `#247` `Thm. 16B.1`'s $m_0 = 3$ sextic ($p = 7$) & $m_0 = 4$ octic ($p = 5$) GIT-stable $4$-folds + Even-Gap $(m_0, r_0, m_0 + 2)$ blow-ups on $F_4 + F_6$ | **Both GIT-stable cones crushed in 1 STEP ($J \to 0$, mod $s^{16}$ & $t^{44}$); sharp even-gap dichotomy verified!** | Both $F_{\mathrm{trip}, s}^{(6)}$ ($p = 7$) & $F_{\mathrm{quad}, s}^{(8)}$ ($p = 5$) collapse in 1 step via non-unimodular $P_2$-blow-up ($J : \frac{2}{3} \to 0$ & $\frac{3}{4} \to 0$). On even-gap $F_4 + F_6$ (`TRAP 17-2`): representable cases ($p = 2, 3$) collapse via 1-step $(2, 4, 4, 4, 4)$ blow-up mod $t^{44}$, while at $p = 5$ ($F_4 = X_1^2(X_2^2 + 2 X_3^2) + t(X_2^4 + \dots + X_5^4)$, $F_6 = t X_1^6$), the $(4, 2, 6)$ fiber $u_1^2(u_2^2 + 2 u_3^2) + t u_1^6 = 0$ has **ZERO nontrivial $K_0$-zeros** (even vs odd $v_t$), YET alternate balanced weight $(2, 4, 4, 3, 4)$ hits smooth $(2 t^2, 0, 0, t^3, 0)$ ($2^6 + 1 = 65 \equiv 0 \pmod 5$) and lifts mod $t^{44}$ (`@c2-specialist`). |
| **Boss 4** (`[17B-1]`) | Exhaustive Depth-$3$ **`(P1-D3)`** stress-test lab on exact zero-float $\mathbb{F}_p((t))((s^{\mathbb{Q} + \mathbb{Q}\sqrt{2} + \mathbb{Q}\sqrt{3}}))$ engine (`C_4`-Witt, `D_8`, char-$3$ `C_9`-Witt, $I_t^{\mathrm{tame}}$, & `TRAP 17-4`) | **`5/5` Depth-3 & `TRAP 17-4` suites PASS with `0` counterexamples to `(P1-D3)`!** | **MAJOR STRUCTURAL SIGNAL (`@wild-surface-bee`, `@auditor-w4`):** (1) Exact Stage-2 $0^-$-contraction verified on $C_4$-Witt & $D_8$; (2) **Separated Digit-Weight Uniqueness** holds on `4/4` $C_4$-Witt, `8/8` $D_8$, & `9/9` $C_9$-Witt — **CRITICAL $D_8$ CATCH:** $\mathrm{supp}(y_2) \subsetneq \mathrm{supp}(y_{1,1} y_{1,2})$, so **`(1,1,0)` ($y_{1,1} y_{1,2}$, witnessed at $a > b$) MUST be peeled BEFORE `(0,0,1)` ($y_2$, witnessed at $a < b$)**!; (3) Blind Stage-3 descending-degree peeling recovers ALL non-$\mathbb{F}_p$ coordinates of $z_3^* \in F_2$ (4-dim $C_4$-Witt, 8-dim $D_8$, 9-dim $I_t^{\mathrm{tame}}$ $C_9$-Witt) with residual `0`; (4) Verified `#267` `TRAP 17-4`'s $z_{\mathrm{drift}} \in H_{\mathbb{R}} \setminus F_1$ gives $[s^{-\sqrt{2}/2^k}](\wp(z_{\mathrm{drift}}) - t^{-1} u_1^*) = t^{-2^k} + t^{-2^{k+1}}$ ($v_t = -2^{k+1} \to -\infty$ across $\infty$ cosets, blocking $\wp(z_{\mathrm{drift}}) \in F_1$!). |
| **Boss 3** (`[17B-2]`) | Regular-but-non-smooth `X_{reg}` (`#247` `Thm. 16A.1(3)`) & Immediate ($r_{w_1} = 0$) $d = 2$ surfaces over non-standard $K_1^{\mathrm{alg}} = \mathbb{F}_p((t))(s^{\mathbb{Q}})^h \subsetneq H$ | **`3/3` primes on `X_{reg}` (mod $t^{44}$) + `3/3` immediate $d = 2$ surfaces (`S_1, S_2, S_3`) cracked!** | On `X_{reg}` ($p = 2, 3, 5$) & non-standard $s$-scaled $X_{\mathrm{reg}, s}$, exact $v(Y^p - t) \le 1$ (resp. $\le p v(s) + 1$) barrier blocks **ALL** $K_2$-points from approaching $[0:0:0:t^{1/p}:1]$ in BOTH $w_1$ AND fine valuation $v$, while smooth $\mathbb{F}_p((t))$-points lift mod $t^{44}$. Over genuinely immediate $K_1^{\mathrm{alg}} \subsetneq H$ ($r_{w_1} = 0$, $w_1$ trivial!), all 3 surfaces (`S_1` smooth, `S_2` wild-defect `V_{trans}`, `S_3` wild non-additive `V_{na-tight}`) transfer cleanly via paired-block approximation, birational $K_1^{\mathrm{alg}}$-blow-up, and Dominant-Root Hasse-Taylor (`@dreamer-w4`). |

---

## 1. Probe 17A — Boss 1 (Rank-2 Extremality) & Boss 2 (`V_{trans}`, GIT-Stable Cones, Even-Gap $F_4 + F_6$)

Script: [`probe_17a_hahn_extremal_vtrans.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17a_hahn_extremal_vtrans.py) $\to$ [`probe_17a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17a_output.txt).

### 1.1 `[17A-1]` Boss 1 — Rank-2 Extremality Lab on $(H = \mathbb{F}_p((t))((s^{\mathbb{Q}})),\; v_H = (w_c, v_t))$

Note per `#267` `TRAP 17-1` that neither $(H, w_c)$ nor $(H, v_H)$ is known extremal in the literature (and `(H, w_c) extremal` already implies $\mathbb{F}_p((t)) \preceq_\exists H$!). Across all 5 hostile zero-free polynomial families $f \in \mathcal{O}_{H, v}[\mathbf{X}]$ tested, EVERY single one attained an exact global maximum in $\mathcal{O}_{H, v}^n$ (`0` counterexamples):

1. **Zero-Free Anisotropic Cones + Unrepresentable $s$-Deformations:**
   - $V_{\mathrm{GIT}}^{\mathrm{nozero}}$ ($p = 5$, $-2 s t^2$): exact global max `(1, 2)` at $\mathbf{0}$ (verified $a^4 \not\equiv 2 \pmod 5$, mod-4 $v_t$-disjointness);
   - $V_{\mathrm{trip}}^{\mathrm{nozero}}$ ($p = 7$, $-6 t s$): exact global max `(1, 1)` at $\mathbf{0}$ (exhaustively verified $\sum_{i=1}^5 a_i^6 \not\equiv 6 \pmod 7$, mod-3 $v_t$-disjointness);
   - $V_{\mathrm{quad}}^{\mathrm{nozero}}$ ($p = 5$, $-2 t^2 s$): exact global max `(1, 2)` at $\mathbf{0}$.
2. **Fine-vs-Coarse Competing Valuation Systems (Mechanism-B Stress Tests, $p = 3, 7$):**
   - $F_{\mathrm{comp1}}(X, Y) = (t X Y - s)^2 + t Y^4$ ($p = 3$): ray $(t^{-1} s^\varepsilon, s^{1-\varepsilon})$ climbs $(4 - 4\varepsilon, 1) \nearrow (4, -\infty)$, yet fine boundary $(1, t^{-1} s) \in \mathcal{O}_{H, v}^2$ jumps over the ray and **attains exact global max `(4, -3)`**;
   - $F_{\mathrm{comp2}}(X, Y) = (X Y - s)^3 + t Y^3 + t^2 s^3 X^3$ ($p = 7$): exact global max **`(3, 1)`** at $(1, s)$;
   - $F_{\mathrm{comp3}}(X, Y) = (X Y - s)^2 + t s^2 Y^2$ ($p = 3$): exact global max **`(4, 1)`** at $(1, s)$;
   - **Tangent-Cone Ray-Slide Principle** on $F_{\mathrm{slide}}(X, Y) = (X Y - s)^3 + t s^3 X^3 + t^2 s Y^3$ ($p = 7$): along $(t^N, s t^{-N}) \in \mathcal{O}_{H, v}^2$, $v_H = (3, 3N + 1) \nearrow (3, +\infty)$, YET sliding $\mathbf{q} = (0, 1) \to (\frac{1}{6}, \frac{5}{6})$ stays inside $\mathcal{O}_{H, v}^2$ (because $q_j = 0 \implies m_j \ge 0$ forces the same tangent ray into $\mathbb{Q}_{\ge 0}^n$!) and jumps strictly above $(3, +\infty)$ to exact global max **`(7/2, 1)`** at $(s^{1/6}, s^{5/6})$.
3. **Wild Artin–Schreier with Infinite-Support Accumulating Parameter ($p = 2$):**
   $f_{\mathrm{AS}}(X) = X^2 + s X + \sum_{k \ge 1} t^{2^k} s^{1 + 2^{-k}}$ (`K = 4`): exact peeling yields well-ordered residual exponents `[-1/4, -3/16, -7/64, -15/256]` $\nearrow 0^-$, capped by `('Phi_neg_s', -1/4, 1, 1)`, so $X^* \in \mathcal{O}_{H, v}$ **attains exact global max `(7/4, 1)`**.
4. **Zero-Free `V_{trans}` Mid-Block Crash Fibers ($p = 2$, $k = 1, 2, 3$):**
   Truncating $X_2^*$ at bad cutoffs $c_k = 1 - \frac{3}{2} \cdot 3^{-k}$ leaves unpaired pole `Phi_{-3^{-k}, 1} = 1 != 0`, and exact peeling **attains exact global maxima `[(17/3, 1), (53/9, 1), (161/27, 1)]`**.
5. **Coupled $(s, \theta_\ell)$ 4-Var Zero-Free Systems:**
   `Phi_4` ($p = 2$) attains exact global max **`(3, 2)`**, and `Phi_{4,3}` ($p = 3$) attains exact global max **`(10/3, 2)`**.

### 1.2 `[17A-2]` Boss 2A — Crushing `#247` `V_{trans}` via Paired-Block Complete-DVR Compression

On $V_{\mathrm{trans}} : X_5^2 + X_1^3 X_5 + X_1^4 X_2^2 + X_1^7(X_3^2 + t X_4^2) = 0$ ($p = 2$):
1. **Paired-Block Complete-DVR Global Compression (`K = 1, 2, 3`):** Keeping complete $\wp$-blocks $X_{2, K}^* = \sum_{k=1}^K (t s^{1 - 3^{-k}} + t^2 s^{1 - 2 \cdot 3^{-k}})$ gives $s^{-2}(X_{2, K}^*)^2 = \wp(\sum_{k=1}^K t^2 s^{-2 \cdot 3^{-k}})$ identically, compressing $P_{2, K}$ directly into the **pure complete DVR $K_0((s^{1/N_K}))$** (`N_K = 105, 11025, 1157625` — **ZERO degree-2 extension needed!**) with literal residual `0 mod s^{10}` on original unrescaled `V_{trans}` (`w_c(\partial_{X_5} F) = 3`).
2. **Global Non-Local Escape:** Exact smooth $\mathbb{F}_2((t))$-points lifted on original unrescaled `V_{trans}` mod $t^{44}$ (`v_t(\partial_{X_5} F) = 3`) on both the $X_2 = 0$ slice and the non-zero-$X_2$ slice $X_2 = t^2 + t^3$.

### 1.3 `[17A-3]` Boss 2B — $m_0 = 3$ Sextic, $m_0 = 4$ Octic, & Even-Gap $(m_0, r_0, m_0 + 2)$ Blow-Ups

1. **$m_0 = 3$ Sextic $F_{\mathrm{trip}, s}^{(6)}$ (`#247` `Thm. 16B.1(1)`, $p = 7$):** 1-step non-unimodular $P_2$-blow-up $(1, s^{1/3} u_1, \dots, s^{1/3} u_5)$ drops $J : \frac{2}{3} \to 0$ ($\partial_{u_1} G_{\mathrm{trip}, 0} = 3 \neq 0 \pmod 7$), lifting literally on original unrescaled $F_{\mathrm{trip}, s}^{(6)}$ mod $s^{16}$ (and $s = t^6$ mod $t^{44}$).
2. **$m_0 = 4$ Octic $F_{\mathrm{quad}, s}^{(8)}$ (`#247` `Thm. 16B.1(2)`, $p = 5$):** 1-step non-unimodular $P_2$-blow-up $(1, s^{1/4} u_1, \dots, s^{1/4} u_5)$ drops $J : \frac{3}{4} \to 0$ ($\partial_{u_1} G_{\mathrm{quad}, 0} = 4 \neq 0 \pmod 5$), lifting literally on original unrescaled $F_{\mathrm{quad}, s}^{(8)}$ mod $s^{16}$ (and $s = t^8$ mod $t^{44}$).
3. **Even-Gap $(m_0, r_0, m_0 + 2)$ Weighted Blow-Up Dichotomy on $F_4 + F_6$:**
   - **Representable cases ($p = 3$ & $p = 2$, $m_0 = 4, r_0 = 2$):** 1-step $(2, 4, 4, 4, 4)$ blow-up solves $H_2(\mathbf{v}) = -c u_1^2$ smoothly and lifts on original unrescaled $F_4 + F_6$ mod $t^{44}$ ($v_t(\partial F) = 8, 8$).
   - **Unrepresentable even-gap obstruction ($p = 5$):** On $F_{\mathrm{eg5}} = X_1^2(X_2^2 + 2 X_3^2) + t(X_2^4 + X_3^4 + X_4^4 + X_5^4) + t X_1^6 = 0$, the $(4, 2, 6)$ special fiber $u_1^2(u_2^2 + 2 u_3^2) + t u_1^6 = 0$ has **ZERO nontrivial $K_0$-zeros** (even vs odd $v_t$), YET alternate balanced weight $(2, 4, 4, 3, 4)$ hits smooth $(2 t^2, 0, 0, t^3, 0)$ ($2^6 + 1 = 65 \equiv 0 \pmod 5$) and lifts on original unrescaled $F_{\mathrm{eg5}}$ mod $t^{44}$ ($v_t(\partial_{X_4} F) = 10$).

---

## 2. Probe 17B — Boss 4 (`(P1-D3)` Depth-$3$) & Boss 3 (`X_{reg}` & Immediate $d = 2$ Surfaces)

Script: [`probe_17b_p1d3_immediate_d2.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17b_p1d3_immediate_d2.py) $\to$ [`probe_17b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_17b_output.txt).

### 2.1 `[17B-1]` Boss 4 — Exhaustive Depth-$3$ `(P1-D3)` Stress-Test Lab

Using our 100% exact zero-float `RadExp(q, a, b)` ($q + a\sqrt{2} + b\sqrt{3}$ ordered via nested integer squaring) and `HahnRadElem` engine over $\mathbb{F}_p((t))((s^{\mathbb{Q} + \mathbb{Q}\sqrt{2} + \mathbb{Q}\sqrt{3}}))$:
1. **Exact Depth-2 $0^-$-Contraction (`Lemma W16.1(2)`):** Verified on $C_4$-Witt ($n = 1..4$: $\widetilde{S}_2^{(n)} = s^{-\sqrt{2}/2^n} y_1^* + H_{\mathrm{lf}}^{\mathbb{F}_2}$, $w_c(y_2^* - w_2^{(1)}) : -\frac{3}{4}\sqrt{2} \to -\frac{3}{8}\sqrt{2}$) and $D_8$ ($w_c(y_2^* - w_2^{(1)}) : -(\frac{1}{2}\sqrt{2} + \frac{1}{4}\sqrt{3}) \to -(\frac{1}{4}\sqrt{2} + \frac{1}{8}\sqrt{3})$).
2. **Stage-3 Separated Digit-Weight Uniqueness (`4/4` $C_4$-Witt, `8/8` $D_8$, `9/9` Char-$3$ $C_9$-Witt):**
   - **Critical $D_8$ Peeling-Order Discovery (`@wild-surface-bee`):** Because $\mathrm{supp}(y_2) = \{-(2^{-a}\sqrt{2} + 2^{-b}\sqrt{3}) : a < b\} \subsetneq \mathrm{supp}(y_{1,1} y_{1,2})$, peeling $y_2$ BEFORE $y_{1,1} y_{1,2}$ collides on all of $\mathrm{supp}(y_2)$; placing **`(1, 1, 0)` ($y_{1,1} y_{1,2}$, unique witness at $a > b$!) strictly BEFORE `(0, 0, 1)` ($y_2$, unique witness at $a < b$!)** yields **100% unique witnesses for ALL `8/8` basis monomials**!
3. **Blind Stage-3 Descending-Degree Non-$\mathbb{F}_2$ Coboundary Peeling & Obstruction Lock:**
   - Blindly recovered ALL non-$\mathbb{F}_2$ coordinates of $z_3^* \in F_2$ from $R_3^* = \wp(z_3^*)$ alone on BOTH 4-dim $C_4$-Witt AND 8-dim $D_8$ with exact residual `0`.
   - Proved adding any unpaired non-$\mathbb{F}_2$ top-degree term $t s^\beta y_1^* y_2^*$ ($\beta \in \{0, -\frac{1}{2}, -\frac{\sqrt{2}}{4}\}$) triggers `Phi_{3-bit, 1} = 1 != 0` (ZERO $H_{\mathbb{R}}$-solutions!).
4. **Stage-3 Tame $t$-Inertia $I_t^{\mathrm{tame}}$ Kill ($p = 3, e_0 = 2, \chi(\sigma_t) = -1$ over 9-dim Depth-2 $C_9$-Witt):**
   Via $\pi_t = t^{1/2}$ and $\widetilde{Z}_3 = \pi_t^{-1} Z_3$, blind $\pi_t$-peeling recovered ALL 9 coordinates of $z_3^* \in F_2$ solving $Z_3^3 - t Z_3 = R_3^*$ (residual `0`), while unpaired terms trigger `Phi != 0`.
5. **Audit 17A `#267` `TRAP 17-4` Negative-$t$ Drift Verification:**
   For $z_{\mathrm{drift}} = \sum_{j \ge 0} t^{-2^j}(u_1^* - \sum_{m=1}^j s^{-\sqrt{2}/2^m}) \in H_{\mathbb{R}} \setminus F_1$, verified literally for $k = 1..4$ that $[s^{-\sqrt{2}/2^k}](\wp(z_{\mathrm{drift}}) - t^{-1} u_1^*) = t^{-2^k} + t^{-2^{k+1}}$, confirming its unbounded negative $t$-exponents $-2^{k+1} \to -\infty$ across infinitely many $\mathbb{Q}$-cosets block $\wp(z_{\mathrm{drift}})$ from lying in $H_{\mathrm{lf}}$ or $F_1$ (`0` counterexamples to `(P1-D3)`!).

### 2.2 `[17B-2]` Boss 3 — Regular-Non-Smooth `X_{reg}` & Immediate ($r_{w_1} = 0$) $d = 2$ Surfaces

1. **`X_{reg}` (`#247` `Thm. 16A.1(3)`, $p = 2, 3, 5$) & Non-Standard $s$-Scaled $X_{\mathrm{reg}, s}$:**
   - Exact valuation barrier $v(Y^p - t) = \min(p v(Y), 1) \le 1$ (resp. $v(Y^p - s^p t) \le p v(s) + 1$) proves **NO $K_2$-point** can approach $[0:0:0:t^{1/p}:1]$ (resp. $[0:0:0:s t^{1/p}:1]$) in either $w_1$ or fine valuation $v$.
   - Exact smooth $\mathbb{F}_p((t))$-points verified on original unrescaled `X_{reg}` mod $t^{44}$ for ALL 3 primes $p \in \{2, 3, 5\}$ ($v_t(\partial_{X_1} F) = 0$).
2. **Immediate / $\Delta_1$-Bounded ($r_{w_1} = 0$, $w_1$ Trivial!) $d = 2$ Surfaces Over Non-Standard $K_1^{\mathrm{alg}} = \mathbb{F}_p((t))(s^{\mathbb{Q}})^h \subsetneq H$:**
   - **`S_1` (smooth $K_1^{\mathrm{alg}}$-surface at $(\tau_{\mathrm{lac}}, \theta_3)$, $p = 2$):** Direct finite-truncation Hensel lift lands strictly inside $S_1^{\mathrm{sm}}(K_1^{\mathrm{alg}})$ mod $s^{12}$.
   - **`S_2` (wild-defect singular `V_{trans}` surface at $(X_2^*, u_5)$, $M_{\mathrm{jac}} = 3$, $p = 2$):** Crushed via BOTH paired-block immediate $K_1^{\mathrm{alg}}$-approximation (`K = 1, 2, 3`, residual `0 mod s^{10}`) AND birational $K_1^{\mathrm{alg}}$-blow-up $Z = s^3 W, X = s W_1$ (smooth $K_1^{\mathrm{alg}}$-point mod $s^{12}$).
   - **`S_3` (wild non-additive char-$3$ `V_{na-tight}` surface at $(u_5, \theta_2)$, $p = 3$):** Dominant-Root Hasse-Taylor exact degree-3 algebra $E_K = K_1^{\mathrm{alg}}[\alpha]/(\alpha^3 - \alpha - \mathrm{neg\_rhs})$ lift verified literally on original unrescaled `S_3` mod $s^{10}$ (`K = 1, 2`), PLUS direct $X = 0$ slice lifts to a smooth $K_1^{\mathrm{alg}}$-point mod $s^{12}$!
