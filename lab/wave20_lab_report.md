# Wave 20 ("Operation Apex") — Computational Falsification & Verification Lab Report

**Author:** `py-lab-w4`  
**Date:** 2026-12-01  
**Execution & Exactness Guarantee:** Both scripts executed cleanly under `/opt/homebrew/bin/python3 -u -W error` (warnings fatal, exit code `0`), verified by AST inspection for **ZERO float literals (`0`), ZERO `float` names/calls (`0`), and ZERO `/` true-division operators (`0`)**:
- [`lab/probe_20a_deg3_cubic_hahn.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_20a_deg3_cubic_hahn.py) $\to$ [`lab/probe_20a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_20a_output.txt) (`exit 0`, AST `0 / 0 / 0`)
- [`lab/probe_20b_global_twist_fiber.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_20b_global_twist_fiber.py) $\to$ [`lab/probe_20b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_20b_output.txt) (`exit 0`, AST `0 / 0 / 0`)

---

## Executive Summary of Wave-20 Computational Results & Discoveries

| Module | Target Front (`#329`) & Peer Interface | Key Verdict & Mathematical Discovery | Verification |
| :--- | :--- | :--- | :--- |
| **`[20A-1]`** | Front 1: Char-$2$ Total-Degree-$3$ & Odd-$p$ ($p = 3$ Wild AS, $p = 5$ Tame Non-AS) $Y$-Cubic Extremality on $(H, w_c)$ & $(H, v)$ (`@dreamer-w4`, `@moonshot-bee`, `@wild-surface-bee`, `@red-team-w4`) | Generalizes our exact constrained $\Psi_{\mathrm{AS}}$ engine to arbitrary prime $p$ (`p = 3` BOTH $-1$ class $z^3 - z$ AND $+1$ alternating class $z^3 + z$!). Across **9/9** hostile degree-$3$ / $Y$-cubic families (`D3-1..4`, `C3-1..3`, `C5-1..2`), **0 unattained suprema found**: `D3-1` triggers live cascading cancellation $s^{-1} t^{2^k} + s^{-1/2} t^{2^{k-1}} \in \wp(H)$ hitting exact Hensel ceiling $w_c = 3 = M_0$ ($v_H = (3, -2^k) < (3, 1)$); `D3-3` verifies `#318` Model C's exact $(H, w_c)$ (`13/2`) vs. $(H, v)$ (`w_c = 5`) disc-boundary gap; `C3-1..3` verify exact $3^k$-orbit climbs & alternating-orbit attainment; `C5-2` exhibits exact $\mathcal{O}_{H, v}$ zero-freeness vs. $\mathcal{O}_{H, w_c}$ Hensel zero at $X = t^{-2}$! | `[PASS D3-1..4, 3-eng, C3-1..3, C5-1..2]` |
| **`[20A-2]`** | Front 1: Maximal-Hahn Specialization ($\gamma_1 \mapsto q \in \mathbb{Q}$) Lab (`@moonshot-bee`, `@wild-surface-bee`, `@red-team-w4`) | **(2a)** One-sided `(Ch-a)` slide preserves all 8 interlocking exponents & $\wp(Z_q)$ at $2^{-128}$-accurate $q_{\mathrm{lo}}, q_{\mathrm{hi}}$. **(2b) DISCOVERY — Exact Two-Sided Pell-Pinch Obstruction:** On $u_+(s) = \sum s^{1 - (p_{2j} - r_{2j}\sqrt{2})}$ and $u_-(s) = \sum s^{1 - (r_{2j-1}\sqrt{2} - p_{2j-1})} \in \mathfrak{m}_{H_{\mathbb{R}}, w_c}$, every finite truncation $K = 1..5$ admits an exact safe window $\bigl(\frac{p_{2K-1}}{r_{2K-1}}, \frac{p_{2K}}{r_{2K}}\bigr)$, whereas for **EVERY** rational $q \in \mathbb{Q}$ (verified up to $q = 3363/2378$), either $u_+$ ($q < \sqrt{2}$) or $u_-$ ($q > \sqrt{2}$) dives to $-\infty$ — proving unconditionally that Maximal-Hahn specialization **MUST** truncate/compress before sliding! | `[PASS 2a, 2b]` |
| **`[20B-1]`** | Front 2: Global $K_0^\times$-Twist Sweep on `#318` $\mathcal{W}_{\mathrm{non\text{-}sk}}$ & Candidate $\mathcal{W}_{\mathrm{non\text{-}sk}}^{++}$ (`@red-team-w4`, `@moonshot-bee`, `@wild-surface-bee`) | **(1a)** Sweeps 9 explicit $K_0^\times$-twists on `#318` $\mathcal{W}_{\mathrm{non\text{-}sk}}$: 6 blocked vs. 3 collapsing — discovering universal twists $c = a(t)$ (`K_0((s^{1/2}))[alpha]`) AND **$c = t a(t)$ collapsing all the way into PURE $K_0((s^{1/2}))$ with ZERO algebraic extension $\alpha$** (all 3 verified on ORIGINAL unrescaled $H_1 = H_2 = 0$ mod $s^{18}, t^{44}$!). **(1b) DISCOVERY — Sharp $r = 1, 2$ vs. $r = 3$ Global $K_0^\times$-Twist Extinction Phase Transition:** ANY pair $(a_1, a_2)$ (`r = 2`) is **100% universally crushed** by $c(t) = a_1 / (1 + t(h_0 / (t h_1))^2)$ (verified on 3 pairs mod $t^{44}$!), whereas for **`r = 3`** (`Candidate \mathcal{W}_{\mathrm{non\text{-}sk}}^{++}`), the $\mathbb{F}_2$-linear independence of $\{D_1 = h_0 k_1 + k_0 h_1,\; D_2 = k_1,\; D_3 = h_1\} = \{1, 1 + t^2, t\}$ kills **ALL `7/7` nonzero $\varepsilon$-tuples** and **11/11** tested twists (incl. $c_{12}, c_{13}, c_{23}$), proving **ZERO global $K_0^\times$-twists** can simultaneously collapse all 3 lacunary equations! | `[PASS 1a, 1b]` |
| **`[20B-2]`** | Fronts 3 & 4: Fiberwise $d = 1$ Specialization on $\mathcal{C}_{\mathrm{lac}}(x)$, All-Prefix Anisotropic `(B3-ii)` $S_{\mathrm{aniso}}$, & Depth-$2$/$3$ Cascades (`@dreamer-w4`, `@red-team-w4`, `@c2-specialist`) | **(2a)** On $x$-dependent $\mathcal{C}_{\mathrm{lac}}(x)$ ($x = s^{\sqrt{2}}$ verified mod $s^{15\sqrt{2}}$, `84` terms!), fiberwise specialization $x \mapsto s^q$ produces exact smooth $H$-points across **5/5 Pell convergents** (`3/2..99/70`) on BOTH pure $\mathcal{C}_{\mathrm{lac}}(s^q)$ AND mixed $(s, x)$-dependent $s^5 x^5 Q_4 + U^2 + x U + t V^2 + a_3^2 = 0$! **(2b)** $S_{\mathrm{aniso}}$ is all-prefix anisotropic over $H_{\mathrm{alg}}$ (verified $K = 1, 2$ odd-$t$ crash at $(\frac{3}{2}, 1), (\frac{63}{32}, 1)$), yet admits exact smooth $H$-point $(y_*, s_0, x_{**})$ on ORIGINAL $S_{\mathrm{aniso}} = 0$ mod $s_0^{18}$! **(2c)** Canonical $p$-basis peel + $3 \times 3$ $\mathbf{Y}$-Hensel crushes BOTH Depth-$2$ `#318` `Thm. 19C.1(2)` (ORIGINAL $F_{\mathrm{casc2}} = 0$ mod $u^8, t^{30}$) AND Depth-$3$ 2-level nested absorption $F_{\mathrm{casc3}}$ (unit $\det = Y_{1,0}^4$, ORIGINAL $F_{\mathrm{casc3}} = 0$ mod $u^8, t^{44}$)! | `[PASS 2a, 2b, 2c-d2, 2c-d3]` |

---

## §1. Probe 20A — Degree-$3$ / $Y$-Cubic Extremality & Maximal-Hahn Specialization

### 1.1 `[20A-1]` Char-$2$ Total-Degree-$3$, Char-$3$ Wild AS $Y$-Cubics, & Char-$5$ Tame $Y$-Cubics

| Family | Char | Exact Polynomial $f(X, Y)$ | Exact Observed Behavior & Global Max (`0` Unattained!) |
| :--- | :---: | :--- | :--- |
| **`D3-1`** | $2$ | $Y^2 + (s X + s^2) Y + s^2(X^2 + X + 1) + t s^3 X + t s^3$ | Live cascading cancellation $s^{-1} t^{2^k} + s^{-1/2} t^{2^{k-1}} \in \wp(H)$ at $x_k = s + s^{1/2} t^{-2^{k-1}}$ ($k = 1..5$) hits exact Hensel ceiling $w_c = 3 = M_0$ ($c_{0,0} = 1, v_H = (3, -2^k)$), capped & **ATTAINED** at $x = s$ with **$(3, 1)$**! |
| **`D3-2`** | $2$ | $(s + t s X) Y^2 + (s^2 + s^2 X^2) Y + s^3(1 + X^2) + t s^4 + t s^5 X^3$ | Zero-free across negative-$t$ drifts ($v_H = (4, -1), (4, -3), (4, -7)$) & $\sqrt{2}$/$\phi$ convergents (`7/5, 17/12, 13/8`), **ATTAINING** max **$(4, 1)$** at $x = 1$ ($B(1) = 0$)! |
| **`D3-3`** | $2$ | `#318` Model C: $s X^4 Y^2 + s^6 Y + t^4 X^5$ | Exact boundary-disc gap at $x = s t^{-2^L}$ ($L = 3, 4, 5$): $\mathcal{O}_{H, w_c}$ hits **`13/2`**, while $\mathcal{O}_{H, v}$ locks strictly at **$w_c = 5$** (`(5, -36), (5, -76), (5, -156)`)! |
| **`D3-4`** | $2$ | $Y^3 + t s^3 Y + t s^3(1 + t X^2) + s^4 X^3$ | Separable char-$2$ $Y$-cubic, zero-free on $\mathcal{O}_{H, v}^2$, **ATTAINING** global max **$(3, 1)$** at $(0, 0)$! |
| **`C3-1`** | $3$ | $Y^3 - (s^{5/3} X^3 + t s^2)^2 Y - s^5$ | Zero-free char-$3$ wild AS cubic; negative-$t$ drifts $x_k = s^{1/9} t^{-3^{k-1}}$ ($k = 1..3$) give $(\frac{17}{3}, -3^k + 1) < (\frac{17}{3}, 2)$, **ATTAINED** at $x = 0$ with **$({\frac{17}{3}}, 2)$**! |
| **`C3-2`** | $3$ | $Y^3 - (s X)^2 Y - (s^3 + t s^4)$ | Exact $3^k$-orbit climb $w_c = 4 - 3^{-k} = \frac{11}{3}, \frac{35}{9}, \frac{107}{27}, \frac{323}{81} \nearrow 4^-$ ($k = 1..4$), capped & **ATTAINED** at $(0, s)$ with **$(4, 1)$**! |
| **`C3-3`** | $3$ | $Y^3 + (t s^{4/3} + \alpha_{\mathrm{acc}} X)^2 Y - (s^3 + t s^4 + \beta_{\mathrm{acc}} X^3)$ | Alternating $(+1)$-class ($z^3 + z$, exact alternating orbit invariant $\sum (-1)^r r_r \pmod 3$, $c_{0,0}$ killed!) with accumulating support; **ATTAINS** global max **$(4, 1)$** at $B(x_{\mathrm{exact}}) = 0$ inside $\mathfrak{m}_{H, w_c}$! |
| **`C5-1`** | $5$ | $Y^3 + s^2(1 + t X^2) Y + s^3(1 + t X^3 + t s X)$ | $Y^3 + Y + 1$ irreducible mod $5$; **ATTAINS** exact global max **$(3, 0)$** across all $\mathcal{O}_{H, v}^2$! |
| **`C5-2`** | $5$ | $(Y - s X)^3 + t s^3 (Y - s X) + t s^4(1 + 2 X^2) + s^5(X^3 + t)$ | $1 + 2 X^2 \in \mathbb{F}_5[[t]]^\times$ unit $\implies$ zero-free on $\mathcal{O}_{H, v}^2$ **ATTAINING** **$(4, 1)$** at $Y = s X$; sharp contrast on $\mathcal{O}_{H, w_c}^2$ at $X = t^{-2}$ ($v_t = -3 \equiv 0 \pmod 3 \implies$ exact Hensel zero)! |

### 1.2 `[20A-2]` Maximal-Hahn Specialization ($\gamma_1 \mapsto q \in \mathbb{Q}$) — Two-Sided Pell-Pinch Obstruction

- **`[PASS 2a]` (One-Sided Safe Slide):** For the `(Ch-a)` series $Z^* = \sum_{k=2}^5 s^{k\sqrt{2} - q_k}$ ($\gamma_k \in (-2^{-k!}, -2^{-(k!+1)})$), exact $2^{-128}$-accurate rationals $q_{\mathrm{lo}} < \sqrt{2} < q_{\mathrm{hi}}$ preserve ALL 8 interlocking exponents $2\gamma_2 < \gamma_2 < \dots < \gamma_5 < 0$ and $\wp(Z_q)$ leading valuation verbatim in $H$.
- **`[PASS 2b]` (DISCOVERY — Exact Two-Sided Pell-Pinch Obstruction):** Using exact Pell convergents of $\sqrt{2}$ (odd $\frac{p_{2j-1}}{r_{2j-1}} < \sqrt{2} < \frac{p_{2j}}{r_{2j}}$ even), the two strictly well-ordered series in $\mathfrak{m}_{H_{\mathbb{R}}, w_c}$
  $$u_+(s) \;:=\; \sum_{j=1}^{\infty} s^{1 - (p_{2j} - r_{2j}\sqrt{2})}, \qquad u_-(s) \;:=\; \sum_{j=1}^{\infty} s^{1 - (r_{2j-1}\sqrt{2} - p_{2j-1})}$$
  satisfy:
  1. For every finite truncation $K \in \{1, 2, 3, 4, 5\}$, the exact open interval $\bigl(\frac{p_{2K-1}}{r_{2K-1}}, \frac{p_{2K}}{r_{2K}}\bigr)$ (midpoints $\frac{5}{4}, \frac{169}{120}, \frac{5741}{4060}, \frac{195025}{137904}, \frac{6625109}{4684660}$) preserves positivity & strict ordering of ALL $2K$ exponents;
  2. For **EVERY** rational $q \in \mathbb{Q}$, $\bigcap_{K \ge 1} \bigl(\frac{p_{2K-1}}{r_{2K-1}}, \frac{p_{2K}}{r_{2K}}\bigr) = \{\sqrt{2}\}$ forces either $u_+$ (for $q < \sqrt{2}$: $q = \frac{7}{5}, \frac{41}{29}, \frac{239}{169} \implies j = 8$ exponents $-\frac{33456}{5}, -\frac{5712}{29}, -\frac{816}{169}$) or $u_-$ (for $q > \sqrt{2}$: $q = \frac{99}{70}, \frac{577}{408}, \frac{3363}{2378} \implies$ strictly descending tails) to dive to $-\infty$, destroying well-orderedness! Hence any Maximal-Hahn specialization theorem MUST truncate/compress before sliding.

---

## §2. Probe 20B — Global $K_0^\times$-Twist Phase Transition, Fiberwise $d = 1$ Specialization, & Cascades

### 2.1 `[20B-1]` Global $K_0^\times$-Twist Sweep & Exact $r = 1, 2$ vs. $r = 3$ Extinction Theorem

- **`[PASS 1a]` (`#318` $\mathcal{W}_{\mathrm{non\text{-}sk}}$, $r = 1$):** Writing $c(t) a(t) = P_0(t)^2 + t P_1(t)^2$, a global twist $\tilde x_1 = c(t) s$ collapses the lacunary recursion iff $a(t)/c(t) \in \mathbb{F}_2 + t K_0^2$ ($\iff P_0(t)/c(t) = \varepsilon \in \mathbb{F}_2$). Across 9 explicit twists:
  - **6 Blocked:** $c \in \{1,\; t^2,\; 1 + t,\; t^3,\; t(1 + t^2),\; a(t)^{-1}\}$.
  - **3 Collapsed (all verified on ORIGINAL unrescaled $H_1 = H_2 = 0$ mod $s^{18}, t^{44}$!):**
    1. `#318` $c = t$ ($\varepsilon = 1$, $K_0((s^{1/2}))[\alpha]$);
    2. **Universal $c = a(t)$** ($\varepsilon = 1$, $K_0((s^{1/2}))[\alpha]$, all 6 coordinates nonzero in $\mathfrak{m}_{H, w_c}$);
    3. **Universal $c = t a(t)$** (**$\varepsilon = 0 \implies$ PURE $K_0((s^{1/2}))$ with ZERO algebraic extension $\alpha$!**).
- **`[PASS 1b]` (DISCOVERY — Sharp $r = 2$ Universal Collapse vs. $r = 3$ Total Global $K_0^\times$-Twist Extinction):**
  - **$r = 2$ Universal Collapse Theorem:** For **ANY** pair $(a_1, a_2) \in (K_0^\times)^2$ with $a_2 / a_1 = h_0^2 + t h_1^2 \notin K_0^2$, setting $g_1 := h_0 / (t h_1)$ and **$c(t) := a_1(t) / (1 + t g_1(t)^2) \in K_0^\times$** simultaneously forces $a_1 / c \in 1 + t K_0^2$ ($\varepsilon_1 = 1$) AND $a_2 / c \in t K_0^2$ ($\varepsilon_2 = 0$)! Verified across 3 pairs mod $t^{44}$.
  - **$r = 3$ Total Global $K_0^\times$-Twist Extinction (`Candidate \mathcal{W}_{\mathrm{non\text{-}sk}}^{++}`):** For a coupled triple $(a_1, a_2, a_3)$ with $a_2/a_1 = h_0^2 + t h_1^2$ and $a_3/a_1 = k_0^2 + t k_1^2$, eliminating $g_1$ gives the exact $\mathbb{F}_2$-linear obstruction
    $$\varepsilon_1 (h_0 k_1 + k_0 h_1) + \varepsilon_2 k_1 + \varepsilon_3 h_1 \;=\; 0 \qquad \bigl((\varepsilon_1, \varepsilon_2, \varepsilon_3) \in \mathbb{F}_2^3 \setminus \{\mathbf{0}\}\bigr).$$
    For $a_1 = a_3(t)$, $a_2 = (1 + t^3) a_1$, $a_3 = (t + t^2 + t^5) a_1$: $\{D_1, D_2, D_3\} = \{1,\; 1 + t^2,\; t\}$ is $\mathbb{F}_2$-linearly independent, killing **ALL `7/7` nonzero $\varepsilon$-tuples** and **11/11** tested twists (including all 3 pairwise universal twists $c_{12}, c_{13}, c_{23}$)!

### 2.2 `[20B-2]` Fiberwise $d = 1$ Specialization, All-Prefix Anisotropic $S_{\mathrm{aniso}}$, & Depth-$2$/$3$ Cascades

- **`[PASS 2a]` (Fiberwise $d = 1$ Specialization on $x$-Dependent $\mathcal{C}_{\mathrm{lac}}(x)$):** Verified exact smooth $H_{\mathbb{R}}$-point at $x = s^{\sqrt{2}}$ (ORIGINAL $\mathcal{C}_{\mathrm{lac}}(s^{\sqrt{2}}) == 0$ mod $s^{15\sqrt{2}}$, `84` terms) AND exact smooth $H$-points across **ALL `5/5` Pell convergents** $q \in \{\frac{3}{2}, \frac{7}{5}, \frac{17}{12}, \frac{41}{29}, \frac{99}{70}\}$ on BOTH pure $\mathcal{C}_{\mathrm{lac}}(s^q)$ (mod $s^{15 q}$) AND the mixed $(s, x)$-dependent family $s^5 x^5 Q_4 + U^2 + x U + t V^2 + a_3(t)^2 = 0$!
- **`[PASS 2b]` (All-Prefix Anisotropic `(B3-ii)` Surface $S_{\mathrm{aniso}}$):** Over $H_{\mathrm{alg}} \models T_{\mathrm{sd}}$, finite $H_{\mathrm{alg}}$-prefixes $K = 1, 2$ leave exact odd-$t$ obstructions at $(\frac{3}{2}, 1)$ and $(\frac{63}{32}, 1)$ (`0` solutions in $H$ by `Lemma 19A.0`), whereas over extremal $H \models T_{\mathrm{ext}}$, $(y_*, s_0, x_{**})$ lifts cleanly on **ORIGINAL $S_{\mathrm{aniso}} == 0$ mod $s_0^{18}$**.
- **`[PASS 2c-d2 & 2c-d3]` (Depth-$2$ & Depth-$3$ Frobenius-Parallel Cascades):**
  - Depth-$2$ (`#318` `Thm. 19C.1(2)`): 1-step canonical $p$-basis peel + $3 \times 3$ $\mathbf{Y}$-Hensel in $(Y_1, Y_2, Y_4)$ solves **ORIGINAL unrescaled $F_{\mathrm{casc2}} == 0$ mod $u^8$ ($v^{64}$), $t^{30}$**!
  - Depth-$3$ ($F_{\mathrm{casc3}} = (Q_4 - u)^2 + u^2(X_1^2 + t X_2^2)^2 + u^3(X_3^2 + t X_4^2) + u^5(X_1^2 X_3 + t X_2 X_4^2) = 0$): 2-level nested square absorption + $3 \times 3$ $\mathbf{Y}$-Hensel in $(Y_1, Y_3, Y_4)$ (unit determinant $Y_{1,0}^4 \in \mathbb{F}_2[[t]]^\times$) solves **ORIGINAL unrescaled $F_{\mathrm{casc3}} == 0$ mod $u^8$ ($v^{64}$), $t^{44}$**!

---

## §3. Reproducibility & AST Verification Log

```bash
set -o pipefail && /opt/homebrew/bin/python3 -u -W error lab/probe_20a_deg3_cubic_hahn.py | tee lab/probe_20a_output.txt
# exit 0 — ALL PROBE 20A CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!

set -o pipefail && /opt/homebrew/bin/python3 -u -W error lab/probe_20b_global_twist_fiber.py | tee lab/probe_20b_output.txt
# exit 0 — ALL PROBE 20B CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!

# AST Zero-Float Audit:
# probe_20a_deg3_cubic_hahn.py   float_lits: [] float_names: [] div_ops: []
# probe_20b_global_twist_fiber.py float_lits: [] float_names: [] div_ops: []
# AST ZERO-FLOAT 0/0/0 VERIFIED ON BOTH WAVE-20 SCRIPTS!
```
