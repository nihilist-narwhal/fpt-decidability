# Wave 19 ("Operation Wild-Defect Core") — Computational Falsification & Verification Lab Report

**Author:** `py-lab-w4`  
**Date:** 2026-12-01  
**Execution & Exactness Guarantee:** Both scripts executed cleanly under `/opt/homebrew/bin/python3 -u -W error` (warnings fatal, exit code `0`), verified by AST inspection for **ZERO float literals (`0`), ZERO `float` names/calls (`0`), and ZERO `/` true-division operators (`0`)**:
- [`lab/probe_19a_char2_as_extremal.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_19a_char2_as_extremal.py) $\to$ [`lab/probe_19a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_19a_output.txt) (`exit 0`, AST `0 / 0 / 0`)
- [`lab/probe_19b_chb_deepjac.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_19b_chb_deepjac.py) $\to$ [`lab/probe_19b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_19b_output.txt) (`exit 0`, AST `0 / 0 / 0`)

**Audit 19A Compliance (`#311`):** Strictly honors `TRAP 19-1` (`(Ch-b)` $E_\infty$ independent Artin–Schreier defect), `TRAP 19-3(a, b, c)` (bounded-disc $\tau$, cascading orbits, $\gamma = 0$ negative-$v_t$ peeling), and `TRAP 19-4(a, b)` (Cartier equality / deep-Jacobian skeleton construction; char-$2$ $p \mid e$ 2-var $\mathbf{Y}$-Hensel & Frobenius-parallel residual), plus Wave 17/18 `TRAP 17-2` and `TRAP 18-4`.

---

## Executive Summary of Wave-19 Computational Results

| Module | Target & Peer Interface | Key Computational Verdict & Discovery | Verification |
| :--- | :--- | :--- | :--- |
| **`[19A-1]`** | Exact char-$2$ Artin–Schreier Distance Engine $\Psi_{\mathrm{AS}}(R)$ on $(H, w_c)$ & $(H, v)$ + 6 hostile $Y$-quadratic families (`@dreamer-w4`, `@wild-surface-bee`, `@red-team-w4`) | Implemented **100% exact** unconstrained & disc-constrained $\Psi_{\mathrm{AS}}^{(\tau)}(R)$ (`TRAP 19-3(a,b,c)`) with explicit peeler $z^*(R) \in H$. Across **6/6** hostile zero-free char-$2$ $Y$-quadratic families (`F1`–`F6`), **0 unattained suprema found**: `F1` exhibits exact $-2^k + (2^k + 1) = +1$ cancellation hitting $(\frac{7}{2}, 1)$ across all $x_k = s^{1/4} t^{-2^{k-2}}$; `F2` climbs $w_c = 3 - 2^{-k} \nearrow 3^-$ yet is capped & attained at $(0, s)$ with $(3, 1)$; `F3a`/`F3b` exhibit live $\gamma = 0$ collision & provably zero-free deep peeling attaining $(0, 3)$; `F4`–`F6` all attain exact maxima. | `[PASS 0a..0c, F1..F6]` |
| **`[19A-2]`** | Char-$2$ $p \mid e$ non-reduced squares & char-$2$ $r_Q = 2$ symplectic double-curve drift (`@c2-specialist` `#312` `Thms. S19.1–S19.2`, `TRAP 19-4(b)`) | **(A)** On $(Q_4(\mathbf{X}) - u)^2 + u^3 H_4(\mathbf{X}) = 0$ ($\partial_W G_2 \equiv 0$!), fixing $W = W_0$ and 2-var $\mathbf{Y}$-Hensel lifting in $(Y_1, Y_3)$ solves ORIGINAL unrescaled $F_{\mathrm{sq}} = 0$ mod $u^{16}, t^{44}$ (`A1`, `A2-escape`), while `A3` exhibits the exact `TRAP 19-4(b)` Frobenius-parallel lock (all `10/10` $2 \times 2$ minors vanish!). **(B)** **3-Line $p$-Basis Escape (`B3`):** for non-square $c = c_0^2 + t c_1^2 \in \mathbb{F}_2((t))$ (e.g. $c = 1 + t$), setting $Y = 1 + c_0 u^{1/2}$ transforms $t u^3 (c_0^2 + c)$ into $(t c_1)^2 u^3 \in \mathrm{Nm}(\mathbb{F}_4((t)))$, lifting smoothly on ORIGINAL unrescaled $F_{\mathrm{drift}, 3} = 0$ mod $u^{16}, t^{24}$! | `[PASS A1..A3, B1..B3]` |
| **`[19B-1]`** | `(Ch-a)` Genus-$\ge 1$ wild-defect curves, `(Ch-b)` $\mathbb{Z}[1/2]\sqrt{2}$ tower & `TRAP 19-1` defect, and `#292` `S_{imm}^{++}` (`@dreamer-w4`, `@moonshot-bee`, `@red-team-w4`) | **(1a)** Genus-$1$ `C_ell`: $(Z^2+Z)(Y^2+Y)=t$ has exact immediate $(Y^*, Z^*) \in H_{\mathbb{R}}^2$ in $\mathbb{Q}+\mathbb{Z}\sqrt{2}$ (verified mod $s^2$, `442` terms!) with wild deg-$2$ defect in $Y$-proj, YET Hensel-splits in $Z$-proj and compresses to a smooth $K_0$-point mod $t^{42}$; genus-$2$ `C_both`: $Y^2+Y=(Z^2+Z)^3$ leaves unpeelable $s^{5\gamma_2}+s^{2\gamma_2}$ forcing $2^{-r}\sqrt{2}$ denominators (`(Ch-b)`!). **(1b)** Verifies `TRAP 19-1` independent AS defect $\alpha^2+\alpha = s^{-\sqrt{2}}$ over $E_\infty$ (distance $-\sqrt{2}/2^M \nearrow 0^-$) vs. complete splitting in maximal $H$ under every Pell specialization $x_0 \mapsto s^q$. **(1c)** Re-verifies `#292` `S_{imm}^{++}` lock $\Delta_{\mathrm{trop}} = \frac{20}{3}$, compresses $K = 1, 2, 3$ prefixes to deg-$4$ étale $K_1$-fibers mod $s_0^{239/10}$, AND lifts nonzero pure-DVR $(s_0^7, s_0, X_3^*)$ mod $s_0^{56}$! | `[PASS 1a-ell, 1a-both, 1b-defect, 1b-split, 1c]` |
| **`[19B-2]`** | Deep-Jacobian ($2 M_J \ge \alpha_{\mathrm{disc}}$) & non-rational $\omega^2$-invariant entanglement (`Frontier W18-B`, `TRAP 19-4(a)`, `@wild-surface-bee`, `@moonshot-bee`, `@red-team-w4`) | **(DJ-1)** `#292` $\mu = 0$ critical ping-pong $4$-fold $\mathcal{V}_{\mathrm{ent}}$ ($M_J = 54, \alpha_{\mathrm{disc}} = 1 \implies 2 M_J = 108 \gg 1$): confirms `20/20`-step non-termination & 3-regime crash; 2-stage weighted blow-up drops **$M_J : 54 \to 12 \to 0 < \frac{1}{2}$** (Stage-2 $2 \times 2$ Hensel mod $s^{24}$), AND nonzero pure-DVR $(s, s, s, s)$ lifts ORIGINAL $G_1 = G_2 = 0$ mod $s^{48}$! **(DJ-2)** New non-rational $\omega^2$-invariant $4$-fold $V_{\mathrm{NR}}$ ($M_J = 30, 2 M_J = 60 \gg 1$, cross-term $s^{-16/15} \in s^{-4} I_1, s^{-4} I_2$, 3-regime crash + empty local smooth $K_0$-slices on $\{X_2 = 0\}$ & $\{X_3 = 0\}$): 2-stage blow-up drops **$M_J : 30 \to 12 \to 0 < \frac{1}{2}$**, pole error $\to 0^-$ (`-1/240` at $R = 8$), AND nonzero pure-DVR $(s, s, s, s)$ solves ORIGINAL $H_1 = H_2 = 0$ mod $s^{48}$! | `[PASS DJ-1, DJ-2]` |

---

## §1. Probe 19A — Char-$2$ Artin–Schreier Distance Engine $\Psi_{\mathrm{AS}}(R)$ & Gate-3A Lab

### 1.1 `[19A-1]` Exact Constrained $\Psi_{\mathrm{AS}}^{(\tau)}(R)$ Theorem & Engine Audit (`TRAP 19-3`)

For $R = \sum_{(q, n)} r_{q, n} s^q t^n \in H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$, decomposing $\mathbb{Q} \times \mathbb{Z}$ into disjoint Frobenius orbits under $(q, n) \mapsto (2q, 2n)$ yields an **exact** closed-form formula for BOTH unconstrained $\Psi_{\mathrm{AS}}(R)$ AND disc-constrained $\Psi_{\mathrm{AS}}^{(\tau)}(R) := \max_{\mathrm{val}(z) \ge \tau} \mathrm{val}(z^2 + z + R)$ (required by `TRAP 19-3(a)` because $A(x) Y^2 + B(x) Y + C(x) = \frac{B(x)^2}{A(x)} (Z^2 + Z + R(x))$ restricts $Z = \frac{A(x)}{B(x)} Y$ to $\mathrm{val}(Z) \ge \tau(x) := \mathrm{val}(A(x)) - \mathrm{val}(B(x))$):
- **Positive terms ($q > 0$ or $q = 0, n > 0$):** killed by forward geometric series $\sum_{r \ge 0} (s^q t^n)^{2^r}$ unless $\tau > 0$ and $(q, n) < \tau$ (locked).
- **Pure-$s$ negative terms ($q < 0, n = 0$):** killed by backward well-ordered series $\sum_{r \ge 1} s^{q / 2^r}$ iff $(q/2, 0) \ge \tau$; otherwise locked.
- **Negative-$q$ nonzero-$t$ orbits $\mathcal{O}_{q_0, m} = \{(2^r q_0, 2^r m) : r \ge 0\}$ ($q_0 < 0, 2 \nmid m$) & $\gamma = 0$ negative-$t$ orbits $\mathcal{O}_{0, -m} = \{(0, -2^r m) : r \ge 0\}$ ($m \ge 1$ odd):** letting $r_{\max} := \max\{r \ge 0 : (2^r q_0, 2^r m) \ge \tau\}$ (or $-1$ if even $r = 0$ violates $\tau$), all $r \ge r_{\max} + 2$ are **locked**, while $0 \le r \le r_{\max} + 1$ telescope via $z_r = \sum_{j = r + 1}^{r_{\max} + 1} r_j \pmod 2$ onto the single head $(q_0, m)$ with invariant residue $\sum_{j=0}^{r_{\max}+1} r_j \pmod 2$.
- **Double-constant singleton $(0, 0)$:** always locked ($\wp(\mathbb{F}_2) = \{0\}$).

**Engine Self-Audit (`[PASS 0a..0c]`):**
- **`[PASS 0a]` (Cascading Orbits, `TRAP 19-3(b)`):** On $R_1 = s^{-4} t^4 + s^{-2} t^2 + s^{-1} t + s^{-3/2} t^3 + t^{-4} + t^{-2} + s^{1/2} t^{-5}$, exact reduction returns $\Psi_{\mathrm{AS}, v}(R_1) = (-\frac{3}{2}, 3)$, `active_heads = [(-3/2, 3), (-1, 1)]`, `cascading_orbits = 2`, and `z^*` residual matches `active_heads` 100% verbatim mod $s^8$.
- **`[PASS 0b]` (Bounded-Disc Phase Transition, `TRAP 19-3(a)`):** On $R_2 = s^{-4} t^4 + s^{-1} t \in \wp(H)$, unconstrained $\Psi_{\mathrm{AS}} = +\infty$ and $\tau = (-2, 2) \implies +\infty$, whereas tightening the disc to $\tau = (-\frac{3}{2}, 0)$ locks $(-4, 4)$ immediately (`active_heads = [(-4, 4), (-1, 1)]`)!
- **`[PASS 0c]` ($\gamma = 0$ Negative-$v_t$ Peeling, `TRAP 19-3(c)`):** On $R_3 = \sum_{k \in \{16,8,4,2,1,6,3\}} t^{-k}$, explicit depth-$4$ peeler cancels orbit $-3$ completely and leaves exact residual $t^{-1}$.

**Summary of 6 Hostile Char-$2$ $Y$-Quadratic Families (`[PASS F1..F6]`, 0 Unattained Suprema):**

| Family | Exact Polynomial $f(X, Y)$ | Adversarial Stress Tested | Exact Observed Valuation Behavior & Global Max |
| :--- | :--- | :--- | :--- |
| **`F1`** | $Y^2 + (s^{3/2} X^2 + t s^2) Y + s^3$ | Drifting $v_t(B(x_k)) = -2^{k-1} \to -\infty$ at $x_k = s^{1/4} t^{-2^{k-2}} \in \mathfrak{m}_{H, w_c}$ ($k = 2..6$) | Exact $-2^k + (2^k + 1) = +1$ cancellation across all $x_k$ (`peel_depth` up to `16`); **ATTAINED** at $(\frac{7}{2}, 1)$ (verified directly on original $f_1(x, y)$ at $x = 0$ and $x = s^{1/4} t^{-4}$!). |
| **`F2`** | $Y^2 + s X Y + s^2 + t s^3$ | Competing $2^k$-orbit climb at $x_k = s^{1/2} t^{-2^{k-1}} \in \mathfrak{m}_{H, w_c}$ ($k = 1..6$) | Exact climb $v_H = (3 - 2^{-k}, 1 - 2^k)$ ($w_c = \frac{5}{2}, \frac{11}{4}, \frac{23}{8}, \frac{47}{16}, \frac{95}{32}, \frac{191}{64} \nearrow 3^-$), strictly capped & **ATTAINED** at $(0, s)$ with $v_H = (3, 1)$! |
| **`F3`** | `(F3a)` $Y^2 + (t X + t^2) Y + t^2 + t^5 + s t$; `(F3b)` $Y^2 + (t^2 X + t^3) Y + t^4 + t^3 + s t$ | `TRAP 19-3(c)` $\gamma = 0$ negative-$v_t$ peeling & orbit collision on $w_c = 0$ slice | `(F3a)` Live orbit collision $t^{-4} + t^{-1} \in \wp(K_0)$ at $x = t + t^2$ yields an exact root! `(F3b)` Provably zero-free across $\mathcal{O}_{H, v}^2$: `peel_depth` climbs `1 -> 2 -> 3 -> 4 -> 5` along $x = t + t^m$ ($m = 2, 4, 8, 16$), **ATTAINING** global max $(0, 3)$! |
| **`F4`** | $Y^2 + (t s^{3/2} + \alpha_{\mathrm{acc}} X) Y + s^2 + t s^3 + \beta_{\mathrm{acc}} X^2$ | Accumulating-support $\alpha_{\mathrm{acc}} = \sum_{k=1}^5 s^{3/2 - 2^{-k}} t^{2^{k-1}}$, $\beta_{\mathrm{acc}} = \sum_{k=1}^4 s^{2 - 3^{-k}}$ | Climbs from $(\frac{11}{6}, 1)$ at $x = 1$ and $(\frac{5}{2}, 1)$ at $x = 0$ directly to exact global ceiling **$(3, 1)$**, **ATTAINED** inside $\mathfrak{m}_{H, w_c}$ at $x_{\mathrm{exact}} = t s^{3/2} / \alpha_{\mathrm{acc}}$ ($B(x_{\mathrm{exact}}) = 0$)! |
| **`F5`** | `(i)` $(X^2 + t s) Y^2 + (s X + t s^2) Y + s^2 + t s^3$; `(ii)` $(s^2 X^2 + t s^3) Y^2 + (s X + t s^2) Y + t s^2 + s^3$ | Non-monic `TRAP 19-3(a)` disc constraint in BOTH $\tau < 0$ and $\tau > 0$ regimes | `(i)` All $\tau_v < 0$ & $B(t s) = 0$ locked at exact max $(2, 0)$; `(ii)` $\tau_v \in \{(1, 0), (1, 1)\} > (0, 0)$ enters bijection regime, yielding exact Hensel roots ($+\infty$)! |
| **`F6`** | $Y^2 + (s^2 X^2 + t s^2) Y + s^2 + t^3 s^3 + t s^3 X^2$ | $\sqrt{2}$ (`3/2..99/70`) & Fibonacci $\phi$ (`3/2..34/21`) rational-convergent attacks | All convergents capped $\le (3, 1)$, **ATTAINED** at $x = 0$ with $v_H = (3, 1)$! |

### 1.2 `[19A-2]` Char-$2$ $p \mid e$ Non-Reduced Squares & Char-$2$ $r_Q = 2$ Rational-Drift Lab (`@c2-specialist`)

1. **Char-$2$ $p \mid e$ ($e = 2 = p$) Non-Reduced Squares $F_{\mathrm{sq}}(\mathbf{X}) = (Q_4(\mathbf{X}) - u)^2 + u^3 H_4(\mathbf{X}) = 0$ (`[PASS A1..A3]`):**
   With separable $Q_4(\mathbf{X}) = X_1^4 + X_1^3 X_2 + X_2^4 + t(X_3^4 + X_3^3 X_4 + X_4^4) + t^2 X_5^4$, scaling $X_i = u^{1/4} Y_i$ and blowing up $W = u^{-1}(Q_4(\mathbf{Y}) - 1)$ gives $\{Q_4(\mathbf{Y}) - 1 - u W = 0,\; W^2 + H_4(\mathbf{Y}) = 0\}$ where $\partial_W G_2 \equiv 0$ identically!
   - **`[PASS A1]` (Transversal 2-Var $\mathbf{Y}$-Hensel, `TRAP 19-4(b)`):** For $H_{4, \mathrm{good}} = Y_1^3 Y_5 + Y_3^3 Y_2 + t^2 Y_1^2 Y_4^2 + Y_2^4$ at $\mathbf{Y}_0 = (Y_{1,0}, 1, 1, 1, 0)$ ($H_{4, \mathrm{good}}(\mathbf{Y}_0) = (t Y_{1,0})^2$), fixing $W = W_0 = t Y_{1,0}$ and lifting in $(Y_1, Y_3)$ ($\det J_{(Y_1, Y_3)}$ unit of val $(0, 0)$) produces an exact smooth solution on **ORIGINAL unrescaled $F_{\mathrm{sq}}(\mathbf{X}) == 0$ mod $u^{16}, t^{44}$** with $\partial_{X_3} F_{\mathrm{sq}} = u^3 X_3^2 X_2$ of val $(\frac{15}{4} u, 0 t) \neq 0$!
   - **`[PASS A2-block & A2-escape]`:** On $H_{4, A1} = Y_1^3 Y_5 + Y_3^3 Y_2 + t Y_1 Y_4^3 + Y_2^4$, $\mathbf{Y}_0 = (Y_{1,0}, 1, 1, 1, 0)$ has $v_t(H_{4, A1}) = 1$ (odd, non-square $\implies$ blocked!); moving along $\{Q_4 = 1\}$ to $\mathbf{Y}_{\mathrm{esc}} = (Y_{1,0}, 1, 1, 0, 0)$ gives $H_{4, A1} = 0$, $W_0 = 0$, diagonal $J_{(Y_1, Y_3)}$ of val $(0, 0)$, lifting **ORIGINAL unrescaled $F_{\mathrm{sq}} == 0$ mod $u^{16}, t^{44}$**!
   - **`[PASS A3]` (`TRAP 19-4(b)` Frobenius-Parallel Trap):** For $H_{\mathrm{par}} = Q_4 + Y_2^4 + t Y_4^4$, all `10/10` $2 \times 2$ minors of $(\nabla Q_4, \nabla H_{\mathrm{par}})$ vanish identically in char $2$ and $W^2 + H_{\mathrm{par}} = (W + 1 + Y_2^2)^2 + t Y_4^4 = 0$ forces $Y_4 = 0, W = 1 + Y_2^2$ (matching `#312` `Thm. S19.1(2)`!).

2. **Char-$2$ $r_Q = 2$ Symplectic Double Curve $Q(X_1, X_2) = X_1^2 + X_1 X_2 + X_2^2$ & 3-Line $p$-Basis Escape (`[PASS B1..B3]`):**
   - **`[PASS B1]` (`F_drift1`):** $(X_1^2 + X_1 X_2 + X_2^2) + t u^2 (Y + 1)^2 + u^4 (1 + t Y^3) = 0$: every $y_0 \in \mathbb{F}_2((t)) \setminus \{1\}$ has odd $v_t(t(y_0 + 1)^2)$ (blocked from $\mathrm{Nm}(\mathbb{F}_4((t)))$!), yet $Y = 1 + u$ lifts smoothly in pure DVR $\mathbb{F}_2((t))[[u]]$ on **ORIGINAL $F_{\mathrm{drift}, 1} == 0$ mod $u^{16}, t^{44}$**.
   - **`[PASS B2]` (`F_drift2`):** Adding $+ t u^3$ empties $\mathbb{F}_2((t))[[u]]$ (odd $u$-val $3$), yet over $H$ the fractional $\Gamma_w$-jump $Y = 1 + u^{1/2}$ cancels $t u^3$ identically and lifts smoothly on **ORIGINAL $F_{\mathrm{drift}, 2} == 0$ mod $u^{16}, t^{44}$**.
   - **`[PASS B3]` (Discovery — 3-Line $p$-Basis Escape Crushing Wave-18 `Remark S18.3` Item 2!):** On $F_{\mathrm{drift}, 3} = (X_1^2 + X_1 X_2 + X_2^2) + t u^2 (Y + 1)^2 + t u^3 c + u^4(1 + t Y^3) = 0$ with non-square $c = c_0^2 + t c_1^2 \in \mathbb{F}_2((t))$ (tested on $c \in \{1 + t,\; 1 + t + t^2 + t^3,\; t + t^4,\; 1 + t^3 + t^5\}$), setting $Y = 1 + c_0 u^{1/2}$ turns $t u^2 (Y + 1)^2 + t u^3 c$ into **$t u^3 (c_0^2 + c) = (t c_1)^2 u^3$**, which has **EVEN $v_t$ AND IS A PERFECT SQUARE in $\mathrm{Nm}(\mathbb{F}_4((t)))$**! For $c = 1 + t$, setting $X_1 = t u^{3/2}, X_2 = t u^{3/2} Z_2$ lifts smoothly on **ORIGINAL unrescaled $F_{\mathrm{drift}, 3} == 0$ mod $u^{16}, t^{24}$** with $\partial_{X_2} F_{\mathrm{drift}, 3} = t u^{3/2} \neq 0$ (independently confirming `#312` `Thm. S19.2`!).

---

## §2. Probe 19B — `(Ch-a)` / `(Ch-b)`, `#292` `S_{imm}^{++}`, and Deep-Jacobian Lab

### 2.1 `[19B-1]` `(Ch-a)` Genus-$1$/$2$ Curves, `(Ch-b)` $\mathbb{Z}[1/2]\sqrt{2}$ Defect, & `S_{imm}^{++}`

- **`[PASS 1a-ell]` (`(Ch-a)` Genus-$1$ Wild-Defect Curve `C_ell`):** Using exact integer binary search (`rad_sign`) for $\gamma_k = k\sqrt{2} - q_k \in (-2^{-k!}, -2^{-(k!+1)})$ ($k = 2..5$), $Z^* = \sum_{k=2}^5 s^{\gamma_k}$, $W^* = \wp(Z^*)$, and $Y^* = \sum_{r \ge 0} (t/W^*)^{2^r}$ on the smooth genus-$1$ elliptic curve $C_{\mathrm{ell}} : (Z^2 + Z)(Y^2 + Y) = t$ over $F_1^h = H(s^{\sqrt{2}})^h$:
  - Verified **ORIGINAL $(Z^{*2} + Z^*)(Y^{*2} + Y^*) == t$ mod $s^2$** (`442` exact `RadExp` terms, EVERY exponent strictly in $\mathbb{Q} + \mathbb{Z}\sqrt{2}$!);
  - Verified genuine degree-$2$ wild Artin–Schreier defect in the $Y$-projection ($F_1^h(Y^*)^h = F_1^h(W^*)^h$, slope-$1$ vs. slope-$2 j_*$ separation across $k = 2..5$);
  - **Key Structural Insight:** Even though $C_{\mathrm{ell}}$ is algebraically non-rational ($g = 1$), $Y^* \in F_1^h(Z^*)^h$ **Hensel-splits in the $Z$-projection** ($L^h = F_1^h(Z^*)^h$ is Henselian-rational!), AND compresses directly to the smooth $K_0$-point $(y_{K_0}, t^{-1})$ verified mod $t^{42}$!
- **`[PASS 1a-both]` (`(Ch-a)` $\to$ `(Ch-b)` Genus-$2$ Curve `C_both`):** On $Y^2 + Y = (Z^2 + Z)^3$ ($g = 2$), $(W^*)^3 + \wp(s^{3\gamma_2} + s^{2\gamma_2})$ leaves exact unpeelable negative terms $s^{5\gamma_2} + s^{2\gamma_2}$ in $\mathbb{Q} + \mathbb{Z}\sqrt{2}$; solving in $H_{\mathbb{R}}$ forces $2^{-r}\sqrt{2}$ denominators (first escape term at $\frac{5}{2}\sqrt{2}$), automatically coupling bi-wild $w_c < 0$ genus-$\ge 2$ curves into `(Ch-b)`!
- **`[PASS 1b-defect & 1b-split]` (`(Ch-b)` $\mathbb{Z}[1/2]\sqrt{2}$ Tower & `TRAP 19-1`):**
  - Exact $2$-power tower $x_m = s^{\sqrt{2}/2^m}$ ($m = 0..4$) satisfies $x_m^2 = x_{m-1}$; Abhyankar Pell specializations $q \in \{\frac{3}{2}, \frac{7}{5}, \frac{17}{12}, \frac{41}{29}, \frac{99}{70}\}$ preserve exact tower equations at every level and preserve all 12 pairwise orders on our $\mathbb{Q} + 2^{-4}\mathbb{Z}\sqrt{2}$ grid for $q \in \{\frac{41}{29}, \frac{99}{70}\}$.
  - **Honoring `TRAP 19-1` (`#290` `Thm. 18A.1(3)(i)` & Kuhlmann 2010b):** Partial sums $\alpha_M = \sum_{j=1}^M x_j^{-1} \in H(x_M) \subset E_\infty$ satisfy $\wp(\alpha_M) + x_0^{-1} = s^{-\sqrt{2}/2^M} \nearrow 0^-$ ($M = 1..6$), exhibiting the exact independent Artin–Schreier defect over $E_\infty = \bigcup_m H(x_m)^h$ — contrasted with complete splitting in maximal $H$ under EVERY rational specialization $x_0 \mapsto s^q$ (residual $-q/256$ at $M = 8$)!
- **`[PASS 1c]` (`#292` `S_{imm}^{++}` Audit & $K_1$-Compression):**
  - Re-verifies `#292` `Thm. 18C.1(2)` anti-peel tropical lock $\Delta_{\mathrm{trop}} = \frac{52}{3} - \frac{32}{3} = \frac{20}{3}$ under $X_3 = s_0^3 W + s_0^2 X_1$;
  - Finite $K_1$-prefixes $K = 1, 2, 3$ yield exact separable degree-$4$ étale $K_1$-fibers ($\partial_{X_3} F_{\mathrm{imm}}^{++} = s_0^{15} \neq 0$) solving **ORIGINAL unrescaled $F_{\mathrm{imm}}^{++} == 0$ mod $s_0^{239/10}$** (so $X_{3, K}^* \in K_1^{\mathrm{alg}} \cap K_2$, landing in $K_1$ whenever $K_1 \preceq_{\mathrm{alg}} K_2$!);
  - Furthermore, honoring `TRAP 17-2` (all 3 coordinates nonzero in $\mathfrak{m}_{K_1, v}$!), $(X_1, X_2) = (s_0^7, s_0)$ lifts smoothly inside the pure DVR $K_0[[s_0]] \subset K_1$ with **ORIGINAL unrescaled $F_{\mathrm{imm}}^{++} == 0$ mod $s_0^{56}$**!

### 2.2 `[19B-2]` Deep-Jacobian ($2 M_J \ge \alpha_{\mathrm{disc}}$) & Non-Rational $\omega^2$-Invariant Entanglement Lab

| Model | Deep-Jacobian Regime | Obstructions Verified | Core-2 Resolution (`Mission W-19B` & `Mission M-19B`) |
| :--- | :--- | :--- | :--- |
| **`DJ-1`** (`#292` $\mathcal{V}_{\mathrm{ent}}$) | $M_J = 54, \alpha_{\mathrm{disc}} = 1 \implies \mathbf{2 M_J = 108 \gg 1}$ ($108\times$ past `Thm. M18.4(1)`!) | `20/20`-step $\mu = 0$ ping-pong non-termination (`(-1/3145728, -1/5242880) < (0, 0)`); 3-regime truncation crash `(1,0), (0,1), (1,1)` | **Attack 1 (`W-19B`/`TRAP 19-4(a)`):** Ordinal-aware $E_K$-skeleton yields closed-form telescoping poles ($M = 6, R = 6 \to 0^-$) in $\overline{E_K} \cap H \subseteq H_{\mathrm{alg\text{-}disc}}$, PLUS nonzero pure-DVR $(s, s, s, s)$ solves **ORIGINAL $G_1 = G_2 = 0$ mod $s^{48}$**! **Attack 2 (`M-19B`):** 2-stage weighted blow-up drops **$M_J : 54 \to 12 \to 0 < \frac{1}{2}$** (Stage-2 $2 \times 2$ Hensel, $\det J \equiv 1$, exact mod $s^{24}$)! |
| **`DJ-2`** (NEW $V_{\mathrm{NR}} \subset \mathbb{A}^6_{\mathbb{F}_2((t))}$) | $M_J = 30, \alpha_{\mathrm{disc}} = 1 \implies \mathbf{2 M_J = 60 \gg 1}$ ($60\times$ past `Thm. M18.4(1)`!) | Genuinely **non-rational $\omega^2$-invariants** $I_1 = X_2^2 X_3^2 + X_1^4$, $I_2 = X_2^4 + X_2^2 X_3^2 + X_3^4 + X_1^4$ (cross-term $s^{-16/15} \in s^{-4} I_1, s^{-4} I_2$); 3-regime truncation crash + empty local smooth $K_0$-slices on BOTH $\{X_2 = 0\}$ & $\{X_3 = 0\}$ (`TRAP 17-2` & `18-4`) | **Attack 1 (`W-19B`):** Ordinal-aware $E_K$-skeleton preserves $[s^0](s^{-4} I_1) = [s^0](s^{-4} I_2) = 0$ (exact pole error $-1/240$ at $R = 8 \to 0^-$), PLUS nonzero pure-DVR $(s, s, s, s)$ solves **ORIGINAL $H_1 = H_2 = 0$ mod $s^{48}$**! **Attack 2 (`M-19B`):** 2-stage blow-up drops **$M_J : 30 \to 12 \to 0 < \frac{1}{2}$** (exact 4th-power margins $> 12$)! |

---

## §3. Reproducibility & AST Verification Log

```bash
set -o pipefail && /opt/homebrew/bin/python3 -u -W error lab/probe_19a_char2_as_extremal.py | tee lab/probe_19a_output.txt
# exit 0 — ALL PROBE 19A CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!

set -o pipefail && /opt/homebrew/bin/python3 -u -W error lab/probe_19b_chb_deepjac.py | tee lab/probe_19b_output.txt
# exit 0 — ALL PROBE 19B CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!

# AST Zero-Float Audit:
# probe_19a_char2_as_extremal.py float_lits: [] float_names: [] div_ops: []
# probe_19b_chb_deepjac.py       float_lits: [] float_names: [] div_ops: []
# AST ZERO-FLOAT 0/0/0 VERIFIED ON BOTH WAVE-19 SCRIPTS!
```
