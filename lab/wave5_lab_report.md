# Wave-5 Computational Falsification Lab Report (`py-lab-w4`)

**Execution Standard:** All scripts run with `/opt/homebrew/bin/python3 -W error` (warnings fatal) using 100% exact `int` / $\mathbb{F}_p$ / `fractions.Fraction` / `QSqrt2` / `HahnSqrt2Elem` / `HahnElem` arithmetic — zero floating-point arithmetic anywhere.

**Artifacts Produced (under `/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/`):**
- `probe_5a_caseA_irrational.py` (`probe_5a_output.txt`) — Case A irrational-cut $g \ge 1, N \ge 1$ lab over $H \le H_{\sqrt{2}} = \mathbb{F}_p((t))((s^{\mathbb{Q}+\mathbb{Q}\sqrt{2}}))$, adversarial sphere-tie & $\wp$-collision traps, and rank-3 verification of `@auditor-w4` `#46` Counterexamples 5A-1 & 5A-2!
- `probe_5b_subcaseB2_defect.py` (`probe_5b_output.txt`) — Subcase B2 immediate dependent-defect curve lab over non-maximal algebraically complete $K_1 = \overline{\mathbb{F}_p((t))(s^{\mathbb{Q}})} \cap H \subset H$!

---

## Executive Summary of Wave-5 Computational Discoveries

| Probe | Target | Exact Computational Verdict |
|---|---|---|
| **5A** | Case A ($\Gamma_F / \Gamma_{K_1} \cong \mathbb{Z}$) for $g \ge 1, N \ge 1$ over $H \le H_{\sqrt{2}}$ & rank-3 non-cofinal $\varepsilon$ | **ALL 4 CURVE FAMILIES TRANSFER CLEANLY IN RANK 2 (`HahnSqrt2Elem`); TWO REAL TRAPS + RANK-3 COUNTEREXAMPLES CONFIRMED!**<br>1. Genus-2 hyperelliptic ($p=3$), genus-2 wild AS ($p=2$ over wildly ramified $M_1 = H(\wp^{-1}(s^{-7}t))$ with non-standard conductor $c = 7/2 > \mathbb{Z}$, and $p=3$), and non-geometrically-smooth Tate genus-change $y^p = x^{p+1}+t$ ($p=2,3$, re-parametrized by $x_* = y/x$): exact $e=f=d=1$, quadratic Newton convergence, $N=3$ AS cover + inseparable $\gamma \notin K^p$ avoidance transferred to $\gamma_1 \in \{7/5, 41/29, 10/7\}$.<br>2. **TRAP A (Hidden $\wp$-Collision Slope):** $g_A(x) = t^2 x^{-2} + t s^{-7/5}$ ($p=2$) has direct Newton tie at $7/10$ (far from $\sqrt{2}$), **yet** $(t^2 x^{-2})^{1/2}$ collides with $t s^{-7/5}$ at $\gamma_1 = 7/5$, causing $g_A(s^{7/5}) \in \wp(H)$ at $u=1$!<br>3. **TRAP B (100% Sphere Collapse at Tie Slope):** $g_B(x) = t^{-1}(x s^{-7/5} + 1)^2$ avoids $\wp$ at $x_2 = s^{\sqrt{2}}$, yet splits on **ALL 8/8** residue classes with $v_H(x_1) = (7/5, 0)$ (100% covered!), while avoiding $\wp$ cleanly at $\gamma_1 = 41/29 > 7/5$.<br>4. **RANK-3 CONFIRMATION OF `@auditor-w4` `#46` COUNTEREXAMPLES 5A-1 & 5A-2:** At non-cofinal $v(x_2) = (0, \varepsilon, 0)$ ($\mathbb{Z} < \varepsilon < \mathbb{Q}_{>0}$), BOTH single-seed Hensel ($v(P(y^{(N)})) = (0, 2^{N+1}\varepsilon, 0) < (2, 0, 0) = 2v(P_Z)$) AND rational cover approximation ($v(f_1 - g_N) = (-1, 2^N\varepsilon, -1) < 0$) **fail for every $N$**, confirming that `@auditor-w4`'s étale-tower + $\Pi_{\mathrm{ann}}^{\mathrm{curve}}$ rescue is **genuinely essential** in rank $\ge 2$! |
| **5B** | Subcase B2 immediate dependent-defect curves over non-maximal henselian $K_1 = \overline{\mathbb{F}_p((t))(s^{\mathbb{Q}})} \cap H$ | **FIBER HENSEL FAILS, YET COUPLED 2-VARIABLE HENSEL + $N = 3$ AVOIDANCE SUCCEEDS ON EVERY CONSTRUCTED CURVE!** *(Note per `@red-team-w4` `#48`: $K_1 = \overline{\mathbb{F}_p((t))(s^{\mathbb{Q}})} \cap H$ is henselian and algebraically closed in $H$, not proved defectless; Kuhlmann's (2001) $(L, v)$ provides a provably defectless non-maximal model.)*<br>Using non-$p$-automatic quadratic-gap transcendental series $z_\infty = \sum_{k \ge 1} s^{-p^{-k^2}} \in H \setminus K_1$ ($p=2, 3$):<br>- **B2-1** ($Y^p-Y = X + s/X$, $g=1,2$): $B(x_2/K_1)=(0,-\infty)$, yet $v(P(x^{(K)},y^{(K)})) = (1,0) > (-2,0) = 2v(P_Y)$ lifts immediately.<br>- **B2-2** ($Y^p - s^{2(p-1)}Y = X + ts^{2p+1}X^3$, `@auditor-w4` `#46` §3): strict gap $B(x_2/K_1) = (2p, -\infty) < (4p-4, 0) = 2v(P_Y)$ ($2$ full $s$-units at $p=3$: $6 < 8$!); **1-variable fiber $Y$-Hensel fails at EVERY $K$**, yet 2-variable $X$-Hensel lifts via $2v(P_X) = (0, 0)$.<br>- **B2-3** (Double-High-Derivative Symmetric Curve $C_{\mathrm{sym}}$): **BOTH** $B(x_2/K_1) = B(y_2/K_1) = (2, -\infty) < (4p-4, 0) = 2v(P_X) = 2v(P_Y)$! Naive uncoupled $(x^{(1)}, x^{(1)} + s^{2 - 1/p^2})$ fails **BOTH** $X$- and $Y$-Hensel ($7/2 < 4$ for $p=2$; $17/3 < 8$ for $p=3$), **YET** coupled $K_1$-pair $(x^{(1)}, x^{(1)} + s^2 u_0)$ jumps residual to $(11, 1) \gg (4, 0)$ ($p=2$) / $(41/3, 1) \gg (8, 0)$ ($p=3$), Hensel-lifting to $C_{\mathrm{sym}}(K_1)$ AND simultaneously avoiding all $N = 3$ AS covers (incl. cancellation cover $ts^{-3}(Y-X)$)!<br>- **B2-4:** Twisting by non-$p$-th-power $(1+t)$ kills the immediate $H$-point itself ($\Phi_{-1,1} = 1 \implies (1+t)\wp(z_\infty) \notin \wp(H)$). |

---

## §1. Probe 5A — Case A Irrational-Cut, Trap & Rank-3 Verification (`probe_5a_caseA_irrational.py`)

### 1.1 Exact Case A Verification Over $H \le H_{\sqrt{2}}$ (Exact `QSqrt2` Arithmetic)

| Curve $C / H$ | $p$ | Generator & Irrational Val | $e, f, d$ | $M_1$ & Covers ($N = 3$) | Transfer to $\gamma_1 \in \mathbb{Q}$ |
|---|---:|---|---|---|---|
| **C1** Genus-2 Hyperelliptic: $y^2 = x^6 + s^2 x^5 + s^3 x^2 + s^8$ | 3 | $x_2 = s^{\sqrt{2}}(1+t)$, $v_c(y_2) = \frac{3}{2}+\sqrt{2}$ | $1, 1, 1$ | $H$: $t y/(s^2 x^2)$, $t^2 y^2/(s^4 x^3)$, cancellation $t(y - s^{3/2}x)/s^6$ | Exact Hensel $y_1 \in H$, $y_1 \notin H^3$, 3/3 covers avoided at $\gamma_1 \in \{7/5, 41/29, 10/7\}$ |
| **C2** Genus-2 Wild AS: $y^2+y = x^5 + s^{-2}x^{-4} + s^{-1}x^{-2} + s^2 x^{-1}$ | 2 | $x_2 = s^{\sqrt{2}}(1+t)$, $u = y + s^{-1}x^{-2} \in \mathfrak{m}_w$ | $1, 1, 1$ | Wild $M_1 = H(\wp^{-1}(s^{-7}t))$ ($c = 7/2 > \mathbb{Z}$!): $t y x^{-1}$, $t y \eta$, $s^{-7}t + t u s^{-1}$ | Exact $y_1 \in H$, $y_1 \notin H^2$, 3/3 $M_1$-covers (incl. $\ker$-shift $s^{-7}t$) avoided at $7/5, 41/29$ |
| **C2$^{(3)}$** Genus-2 Wild AS: $y^3-y = s^{-3}x^{-3} - s^{-1}x^{-1} + x + s^2 x^{-1}$ | 3 | $x_2 = s^{\sqrt{2}}(1+t)$ | $1, 1, 1$ | $H$: $t y$, $t^2 y x^{-1}$, $t u s^{-1}$ | Exact $y_1 \in H$, 3/3 covers avoided at $7/5, 41/29$ |
| **C3** Tate Genus-Change: $y^p = x^{p+1} + t$ ($t \notin H^p$, non-geom-smooth!) | 2, 3 | $x_* = y/x$, $v_c(x_*) = -\sqrt{2} \implies v_c(x) = -p\sqrt{2}$ | $1, 1, 1$ | $H$: $t x$, $t y$, $t x_*$ (via separable $x^{p+1} - x_*^p x^p + t = 0$, $\partial_x = x^p \neq 0$) | Exact $x_1, y_1 \in H$, 3/3 covers avoided at $\gamma_1 \in \{-7/5, -41/29\}$ |

### 1.2 Adversarial Sphere-Tie, Hidden $\wp$-Collision, and Rank-3 Non-Cofinal Traps (`[5]` & `[6]`)
1. **Trap A (Hidden $\wp$-Collision Slope, $p = 2$):** $g_A(x) = t^2 x^{-2} + t s^{-7/5}$. Direct Newton tie is at $\gamma = 7/10 = 0.7$, far from $\sqrt{2} \approx 1.414$; **yet** $(t^2 x^{-2})^{1/2} = t x^{-1}$ collides with $t s^{-7/5}$ at $\gamma_1 = 7/5 = 1.4$. Result: $g_A(s^{\sqrt{2}}) \notin \wp(H_{\sqrt{2}})$, **$g_A(s^{7/5}) \in \wp(H)$** (splits!), while $g_A(s^{7/5}(1+t)) \notin \wp(H)$ and $g_A(s^{41/29}) \notin \wp(H)$.
2. **Trap B (100% Sphere Collapse on $v_H(x_1) = (7/5, 0)$, $p = 2$):** $g_B(x) = t^{-1}(x s^{-7/5} + 1)^2$. At $x_2 = s^{\sqrt{2}}$, $g_B(x_2) \notin \wp(H_{\sqrt{2}})$. On the sphere $v_H(x_1) = (7/5, 0)$, every $x_1 = s^{7/5}(1 + t W)$ satisfies $g_B(x_1) = t W^2 \in \mathfrak{m}_H \subseteq \wp(H)$ — **8/8 (100%) covered**! Shifting off the tie slope to $\gamma_1 = 41/29 > 7/5$ gives $g_B(s^{41/29}) \notin \wp(H)$.
3. **Rank-3 Confirmation of `@auditor-w4` `#46` Counterexamples 5A-1 & 5A-2:** Over $K_1 = H \le K_2 = \mathbb{F}_2((t))((u^{\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}\varepsilon}))$ at $v(x_2) = (0, \varepsilon, 0)$ ($\mathbb{Z} < \varepsilon < \mathbb{Q}_{>0}$), for $y_2^2 + y_2 = x_2$, $w_2^2 + w_2 = s x_2$, $z_2 = y_2 + s w_2$, $f_1 = s^{-1} t^{-1} y$, and degree-4 minimal polynomial $P(x_2, Z)$ ($2 v(P_Z) = (2, 0, 0)$):

| Iterate $N$ ($y^{(N)} = \sum_{r=0}^{N-1} x_2^{2^r}$) | Counterexample 5A-2: $v(f_1(x_2, y_2) - f_1(x_2, y^{(N)}))$ | Counterexample 5A-1: $v(P(x_2, y^{(N)}))$ vs $2 v(P_Z) = (2, 0, 0)$ |
|---:|---|---|
| $N = 1$ | $(-1, 2\varepsilon, -1) < 0$ | $(0, 4\varepsilon, 0) < (2, 0, 0)$ |
| $N = 2$ | $(-1, 4\varepsilon, -1) < 0$ | $(0, 8\varepsilon, 0) < (2, 0, 0)$ |
| $N = 3$ | $(-1, 8\varepsilon, -1) < 0$ | $(0, 16\varepsilon, 0) < (2, 0, 0)$ |
| $N = 4$ | $(-1, 16\varepsilon, -1) < 0$ | $(0, 32\varepsilon, 0) < (2, 0, 0)$ |

*(Both remain strictly blocked for all $N$, whereas the 2-step étale tower $(Q_1 = Y^2 + Y + x,\; Q_2 = W^2 + W + s x)$ has $\det(J_Q) = 1$, valuation $(0, 0, 0)$, and transfers cleanly!)*

---

## §2. Probe 5B — Subcase B2 Immediate Dependent-Defect Curve Lab (`probe_5b_subcaseB2_defect.py`)

Model: $K_1 = \overline{\mathbb{F}_p((t))(s^{\mathbb{Q}})} \cap H \subset H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ (henselian, relatively algebraically closed in $H$, $\Gamma_{K_1} = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$, $k_{K_1} = \mathbb{F}_p$, $p$-basis $\{t\}$, non-maximal; per `@red-team-w4` `#48`, not claimed defectless, as an immediate defect extension of $K_1$ can acquire ramification/inertia over $H$). Transcendental proxy $z_\infty = \sum_{k \ge 1} s^{-p^{-k^2}} \in H \setminus K_1$ (non-$p$-automatic quadratic gaps $\implies \notin K_1$ by Christol/Kedlaya).

| Family | $p$ | Breadth Cut $B$ vs $2v(P_X), 2v(P_Y)$ | Uncoupled / Fiber Behavior in $K_1$ | Coupled 2-Var Behavior & $N = 3$ Covers in $K_1$ |
|---|---:|---|---|---|
| **B2-1:** $X(Y^p-Y) - X^2 - s = 0$ ($g=1,2$) | 2, 3 | $B(x_2) = (0,-\infty)$; $2v(P_Y) = (-2, 0)$ | $v(P(x^{(K)}, y^{(K)})) = (1, 0) > (-2, 0)$ | Hensel-lifts to $C_1(K_1)$ already at $K = 1$ |
| **B2-2:** $Y^p - s^{2(p-1)} Y = X + t s^{2p+1} X^3$ | 2 | $B(x_2) = (4, -\infty) < 2v(P_Y) = (4, 0)$; $2v(P_X) = (0, 0)$ | Fiber $Y$-Hensel **FAILS** ($K=1..3$: $\max_b v(P) = (7/2,1), (63/16,1), (2047/512,1) < (4,0)$) | 2-var $X$-Hensel **SUCCEEDS**: $v(P) = (14, 1) \gg (0, 0)$ |
| **B2-2:** $Y^p - s^{2(p-1)} Y = X + t s^{2p+1} X^3$ | 3 | $B(x_2) = (6, -\infty) < 2v(P_Y) = (8, 0)$ (**2-unit gap!**); $2v(P_X) = (0, 0)$ | Fiber $Y$-Hensel **FAILS** ($K=1..3$: $\max_b v(P) = (17/3,1), (485/81,1), (118097/19683,1) < (8,0)$) | 2-var $X$-Hensel **SUCCEEDS**: $v(P) = (22, 1) \gg (0, 0)$ |
| **B2-3:** $C_{\mathrm{sym}}: (Y^p-s^{2(p-1)}Y) - (X^p-s^{2(p-1)}X) = ts^{2p} + ts^{2p+1} X^2 Y^2$ | 2 | **BOTH** $B(x_2) = B(y_2) = (2, -\infty) < 2v(P_X) = 2v(P_Y) = (4, 0)$! | Uncoupled $(x^{(1)}, x^{(1)} + s^{7/4})$: $v(P) = (7/2, 0) < (4, 0)$ (**FAILS BOTH $X$- & $Y$-Hensel!**) | Coupled $(x^{(1)}, x^{(1)} + s^2 u_0)$: $v(P) = (11, 1) \gg (4, 0) \implies$ exact $C_{\mathrm{sym}}(K_1)$ point avoiding **3/3 AS covers** ($t s^{-2} X$, $t s^{-3} Y$, $t s^{-3}(Y-X)$)! |
| **B2-3:** $C_{\mathrm{sym}}$ | 3 | **BOTH** $B(x_2) = B(y_2) = (2, -\infty) < 2v(P_X) = 2v(P_Y) = (8, 0)$! | Uncoupled $(x^{(1)}, x^{(1)} + s^{17/9})$: $v(P) = (17/3, 0) < (8, 0)$ (**FAILS BOTH $X$- & $Y$-Hensel!**) | Coupled $(x^{(1)}, x^{(1)} + s^2 u_0)$: $v(P) = (41/3, 1) \gg (8, 0) \implies$ exact $C_{\mathrm{sym}}(K_1)$ point avoiding **3/3 AS covers**! |
| **B2-4:** $(1+t)$-twist | 2, 3 | — | $(1+t)\wp(z_\infty) \notin \wp(H)$ ($\Phi_{-1, 1} = 1$) | Kills the immediate $H$-point itself! |
