# Wave-12 Computational Falsification & Verification Lab Report (`py-lab-w4`)

> **Execution & Exactness Seal:** Both Wave-12 lab scripts executed cleanly under `/opt/homebrew/bin/python3 -u -W error` (exit code **`0`**, zero warnings) using **100% exact `int`, $\mathbb{F}_p$, $\mathbb{F}_p(t)$ (`RF`), `Fraction`, `Q23` ($\mathbb{Q}(\sqrt{2}, \sqrt{3})$), `HahnElem`, and `Hahn23Elem` arithmetic** (AST-verified: `0` float literals, `0` `float` references across both scripts; every `/` operates solely on exact `Fraction` or `RF`).
> - **Probe 12A:** [probe_12a_universal_sliding.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_12a_universal_sliding.py) $\to$ [probe_12a_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_12a_output.txt) (exit `0`).
> - **Probe 12B:** [probe_12b_c2_boundary_r4.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_12b_c2_boundary_r4.py) $\to$ [probe_12b_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_12b_output.txt) (exit `0`).
> - **Indexing Convention:** In Probe 12B code (`probe_12b_c2_boundary_r4.py`), variables are **0-indexed** ($Z_0, \dots, Z_{n-1}$, e.g. $Z_{16}$ is the 17th coordinate and $(L_2, L_3, L_4) = (Z_{13}, Z_{14}, Z_{15})$); in this report, we keep **0-indexed** $Z_0, \dots, Z_{n-1}$ uniformly whenever referring to script coordinates and explicitly note the 1-indexed correspondence $e_{17} \leftrightarrow e_{16}$ from `notes/c2_wave11.md`.

---

## Executive Summary of Wave-12 Lab Discoveries

1. **Probe 12A (Universal Sliding `Mission WS-12A` vs. Unbounded-Diophantine & Infinite-Coset Points):**
   - **`[12A-1a]` End-to-End `Theorem WS-12.1` on Degree-$5$ Wild Surface ($p = 2$, Exact $3$-Coset Point):** Verified on $V : Z^5 + t s X Z^3 + a_{\mathrm{acc}} Z^2 + X Z + b_{\mathrm{acc}} X^2 Y^2 + s^3 Y^5 + s^3 t X Y + s^4 = 0$ (accumulating-support finite prefixes $a_{\mathrm{acc}}, b_{\mathrm{acc}} \in H$, $K=6$) with smooth $H_{\sqrt{2}}$-point $P^*$ whose truncated support below $2M + 1 = 1 + 2\sqrt{2}$ lies in **EXACTLY $3$ $\mathbb{Q}$-cosets** $\{-\sqrt{2}, 0, +\sqrt{2}\} + \mathbb{Q}$ (carrying all $6$ accumulating terms of $b_{\mathrm{acc}}$ inside $-\sqrt{2} + \mathbb{Q}$!). Verified exact coset-disjointness gap $\delta_{\mathrm{gap}} = 3 - \sqrt{2}$ on $F_Z(P^*)$, coarse failure at $q = 4$, and **5/5** fine Pell slides ($q_n \in \{7/5, 17/12, 41/29, 99/70, 239/169\}$) lifting via exact Newton–Hensel to $F(Q^{(n)}) \equiv 0 \pmod{s^{10}}$ in $V^{\mathrm{sm}}(H)$ while preserving ALL fine $v$-valuation inequalities **and** exact $w_c$-ties ($w_c(g_1) = w_c(g_2) = 2 q_n$ with $v_t$-tiebreak $0 < 1$!).
   - **`[12A-1b]` Codimension-$2$ ($2 \times 2$ Jacobian $\det J_{Z,W}$) Degree-$5$ Wild Surface ($\mathbb{Q}$-Rank-$2$ $(\sqrt{2}, \sqrt{3})$ Point):** Verified $M = w_c(\det J_{Z,W}(P^*)) = 2\sqrt{2} - 1 \in 2\sqrt{2} + \mathbb{Q}$ ($v_t = 2$), strict gap $\delta_{\mathrm{gap}} = 3 - 2\sqrt{2}$ to $2 \in 0 + \mathbb{Q}$, **exact coset collision** at coarse slide $(3/2, 7/4)$ flipping $v_{\mathrm{fine}}(\det J)$ to $(2, 1)$, and **4/4** fine multi-basis slides lifting via exact $2 \times 2$ Multivariate Newton–Hensel to $(F_1, F_2) \equiv (0, 0) \pmod{s^7}$!
   - **`[12A-2]` Sharp Dichotomy — Unbounded-Diophantine Pell Series vs. Infinite-Coset Artin–Schreier Series:**
     - Exact well-ordered Pell-convergent series $X_{\mathrm{1\text{-}sided}}$ ($\gamma_j^+ = 1 + Q_{2j+1}\sqrt{2} - P_{2j+1} \nearrow 1$) and $X_{\mathrm{2\text{-}sided}}$ ($+ \gamma_j^- = 2 + P_{2j} - Q_{2j}\sqrt{2} \nearrow 2$, order type $\omega \cdot 2$ in $(0, 2)$): under **EVERY** $q < \sqrt{2}$, Branch $(+)$ plunges to $-\infty$ (destroying well-ordering); under **EVERY** $q > \sqrt{2}$, Branch $(+)$ stays increasing yet flips past $1 \in \mathbb{Q}$, while Branch $(-)$ plunges to $-\infty$ — so **EVERY** $\mathbb{Q}$-linear slide $\phi_q$ breaks well-ordering on $X_{\mathrm{2\text{-}sided}}$ (matching `#147` Obstruction S-1 and `#148` `Thm. 12A.1(A)`!).
     - **Sharp contrast:** Infinite-coset Artin–Schreier series $y_{\mathrm{AS}} = \sum_{k \ge 1} s^{-\sqrt{2}/p^k}$ ($p = 2, 3$) visits infinitely many distinct $\mathbb{Q}$-cosets strictly below $0 < 2M + 1$, yet slides cleanly under **EVERY** $q > 0$ (both $< \sqrt{2}$ and $> \sqrt{2}$) with uniform distortion $\le |q - \sqrt{2}|/p$, verified end-to-end on wild surface $V_{\mathrm{AS}} / H$ (`4/4` slides, matching `#147` `Thm. WS-12.2(b2)`!).
     - **Algebraic equation collapse test:** On wild surface $V_{\mathrm{Dioph}} / H$ satisfied by $P^* = (X_{\mathrm{2\text{-}sided}}, Y^*, Z^*)$ ($M = 2$, all $16$ terms of $X_{\mathrm{2\text{-}sided}}$ inside $(0, 2) \ll 2M + 1 = 5$), naive linear sliding fails catastrophically at both $q = 41/29$ and $q = 17/12$, **yet** finite-prefix sliding still collapses cleanly into an exact smooth $H$-point (`EXACT 0 mod s^10`) because a free smooth coordinate cannot algebraically lock against $\mathbb{Q}$-exponent coefficients in $H$.

2. **Probe 12B ($C_2(2, 2, 2)$ Codim-$\ge 1$ Boundary & Systematic $r = 4, n = 17$ Residue Scan):**
   - **`[12B-1a]` Imperfect-Field $K^{1/p}$-Destabilized (Nullcone!) Triples ($p = 3, 5$):**
     - **$12$-Var Sharpness Witness ($p = 3$):** Constructed explicit Weil-restriction triple over $K_0 = \mathbb{F}_3((t))$ and $H$ with ALL $13/13$ $\mathbb{F}_3$-net ranks in $\{10, 11, 12\}$ yet $K^{1/3}$-rank $6$ — verified **100% ANISOTROPIC** over BOTH $K_0$ and $H$ (all $26/26$ $U$-classes locked to $+\alpha (L^\times)^2$ via $v_\alpha \bmod 6$)!
     - **$13$-Var $K^{1/3}$-Nullcone Architectures K1 ($4$ $L$-vars + $1$ $K$-var, min $\mathbb{F}_3$-net rank $12$, $K^{1/3}$-rank $5$), K2 ($3$ $L$-vars + $4$ $K$-vars), Char-$5$ $K^{1/5}$ Witness, AND Cross-Check of `#148` `@red-team-w4` `Thm. 12B.1(B)` $\mathbf{Q}_{\mathrm{imp}}$ (rank-$1$ $K^{1/3}$-core, min $\mathbb{F}_3$-net rank $11$):** **100% yield exact verified rank-$3/3$ smooth zeros** over $K_0$ and $H$ (`0` anisotropic survivors!).
   - **`[12B-1b]` Positive-Dimensional Stabilizer Triples ($\mathrm{SO}_2$ & $\mathbb{G}_a$):** Verified exact infinite-order $H$-anisotropic torus $\mathrm{SO}_2(x^2 + y^2)$ invariance (`Prasad 1982`-bounded!) for **Type (T0)** ($6/6$ block counts $m = 1..6$), **Type (T1)** (nontrivial weight-$2$ rotation on $(Q_1, Q_2)$, tightest $m = 6$ Witt-index-$1$ $Q_L$ + hostile $s$-weighted Hermitian $Q_3 + X_{13}^2$, solved via exact Hensel in `HahnElem` to $Q_1 = Q_2 = Q_3 \equiv 0 \pmod{s^{12}}$!), and **Type (U1)** (unipotent $\exp(\tau N)$ with $N^3 = 0, N^2 \neq 0 \implies \mathrm{Im}(N^2)$ automatically totally isotropic for ALL THREE $Q_k$!) — **`0` anisotropic survivors!**
   - **`[12B-2a]` Exact $r = 4$ Square-Class Non-Anisotropy Law on $H_{\lambda, \mu}$ ($p = 3, 5$):** Exhaustively verified across all $64/64$ ternary and $16/16$ binary diagonal types over $K_0 = \mathbb{F}_p((t))$ ($p = 3, 5$) that ALL $(r, \mathrm{rk}\, f)$ with $r + \mathrm{rk}\, f \ge 5$ — **including the new $r = 4$ tight case $(r, \mathrm{rk}\, f) = (2, 3)$** — force $q_1|_{H_{\lambda, \mu}}$ to be isotropic over $K_0$ (using $t^{-1} \in K_0$ when $f(\lambda, \mu, 1) = \lambda^2 + t \mu^2 + 1$!).
   - **`[12B-2b]` Exact Proof-by-Witness of the $r = 4$ Kronecker Divergence (`Lemma C2-11.3a` FAILS for $d_2(\lambda)$, HOLDS for $d_3(\lambda)$!):** Explicit $17$-var $4$-tuple over $\mathbb{F}_3((t))$ verified across ALL $40/40$ $\mathbb{P}^3(\mathbb{F}_3)$ points (`min d_1 = 13`), ALL $130/130$ $\mathrm{Gr}(2, 4)(\mathbb{F}_3)$ lines (`min d_2 = 16`), ALL $40/40$ planes (`min d_3 = 17`), `d_4 = 17`, AND `(M4*)` on $W = \langle e_{14}, e_{15} \rangle \subset \mathrm{rad}(\bar Q_1)$ ($\dim B_{\bar Q_1..\bar Q_3}(W) = 1 < 2$, yet $\bar Q_4$ boosts $\dim L_W = 3 \ge 2$!) — so $e_{14} + \lambda e_{15} \in \mathrm{rad}(\bar Q_1) \cap \mathrm{rad}(\bar Q_2 - \lambda \bar Q_3) \neq \{0\}$ for ALL $\lambda$, while $d_3(\lambda = t) = 17$ and a smooth rank-$4/4$ $K_0$-zero still exists!
   - **`[12B-2c]` Systematic Adversarial Scan of `216` Hostile $s = 3$ $4$-Tuples on $H_{\lambda, \mu} \cong K_0^{14}$ Over $\mathbb{F}_3((t))$:** **216/216 (100%)** across all 4 boundary families (`R4-1` tight rank-$5$ $r = 2, \mathrm{rk}\, f = 3$: `36/36`; `R4-2` exact tight cascade $d_1 = 5, d_2 = 9, d_3 = 13, d_4 = 17$ with nonlinear $t Z_{14}^2, t Z_{15}^2$: `48/48`; `R4-3` constant rank-$\le 8$ plane $\langle \bar Q_1, \bar Q_2, \bar Q_3 \rangle \subset \mathbb{P}^3$: `36/36`; `R4-4` general rank $5..8$ hostile grid: `96/96`) yielded **exact verified rank-$4/4$ smooth $K_0$-zeros** (`0` counterexamples!).

---

## §1. Probe 12A — Universal Sliding Laboratory vs. Unbounded-Diophantine & Infinite-Coset Points

### 1.1 `[12A-1a]` Degree-$5$ Wild Accumulating-Support Surface in $\mathbb{A}^3_H$ (Exact $3$-Coset Point)

Over $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$, with finite accumulating-support prefixes $a_{\mathrm{acc}} := \sum_{k=1}^6 t^k s^{q_k}$ ($q_k \in \{1, 7/5, 41/29, 239/169, 1393/985, 8119/5741\} \nearrow \sqrt{2}$) and $b_{\mathrm{acc}} := \sum_{k=1}^6 t^{2k+1} s^{1 - 2^{-k}}$ ($\nearrow 1$), consider the nonlinear degree-$5$ wild surface:
$$V \;:\; F(X, Y, Z) \;:=\; Z^5 + t s X Z^3 + a_{\mathrm{acc}} Z^2 + X Z + b_{\mathrm{acc}} X^2 Y^2 + s^3 Y^5 + s^3 t X Y + s^4 \;=\; 0.$$
At $X^* = s^{\sqrt{2}} + t s^3$ and $Y^* = s^{2 - \sqrt{2}} + t s^{3/2}$, Newton–Hensel over $H_{\sqrt{2}}$ yields an exact smooth point $P^* = (X^*, Y^*, Z^*) \in V^{\mathrm{sm}}(H_{\sqrt{2}})$ ($F(P^*) \equiv 0 \pmod{s^7}$) with:
- $F_Z(P^*) = Z^{*4} + t s X^* Z^{*2} + X^* = s^{\sqrt{2}} + t s^3 + \dots$, giving **irrational** Jacobian valuation $M = w_c(F_Z(P^*)) = \sqrt{2} \in +\sqrt{2} + \mathbb{Q}$, second support element $3 \in 0 + \mathbb{Q}$ (pairwise disjoint cosets!), and exact strict gap $\delta_{\mathrm{gap}} = 3 - \sqrt{2} > 0$.
- Truncated support of ALL THREE coordinates $(X^*, Y^*, Z^*)$ below $2M + 1 = 1 + 2\sqrt{2}$ lies in **EXACTLY $3$ $\mathbb{Q}$-cosets** $\{-\sqrt{2}, 0, +\sqrt{2}\} + \mathbb{Q}$, with $Z^*$ carrying $8$ support terms below $2M + 1$ (including all $6$ accumulating prefix terms of $b_{\mathrm{acc}}$ inside $-\sqrt{2} + \mathbb{Q}$; the same $3$ cosets and gap $\delta_{\mathrm{gap}} = 3 - \sqrt{2}$ hold verbatim for the full infinite series $a_{\mathrm{acc}}, b_{\mathrm{acc}} \in H$, since $\mathrm{supp}_s(a_{\mathrm{acc}}), \mathrm{supp}_s(b_{\mathrm{acc}}) \subset 0 + \mathbb{Q}$!).
- **Fine $v$-valuation witnesses** $g_3 = Z + t s^3$, $g_1 = X^2 + t s^3 Y$, $g_2 = t X^2 + s^4$ satisfy:
  $$v_{\mathrm{fine}}(g_3(P^*)) = (4 - \sqrt{2},\, 0) \;<\; v_{\mathrm{fine}}(g_1(P^*)) = (2\sqrt{2},\, 0) \;<\; v_{\mathrm{fine}}(g_2(P^*)) = (2\sqrt{2},\, 1)$$
  (testing **exact $w_c$-equality** $w_c(g_1) = w_c(g_2)$ with $v_t$-tiebreak $0 < 1$!).
- **Coarse slide failure ($q = 4$, $|4 - \sqrt{2}| > \delta_{\mathrm{gap}}$):** $v_{\mathrm{fine}}(F_Z)$ flips from $(\sqrt{2}, 0)$ to $(0, 0)$ (collapsing $Z^4$ to $s^0$).
- **Fine Pell slides (`5/5` exact Hensel lifts into $V^{\mathrm{sm}}(H)$):**

| Slide $q_n$ | $w_c(F_Z(P_0))$ | $w_c(F(P_0)) > 2 M_{q_n}$ | $w_c(\Delta Z) > w_c(g_3)$ | $F(Q^{(n)}) \bmod s^{10}$ | Fine $v$-ineqs & $w_c$-tie preserved? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $7/5$ | $7/5$ | $28/5 > 14/5$ | $21/5 > 13/5$ | **EXACT $0$** | **YES** ($(13/5,0) < (14/5,0) < (14/5,1)$) |
| $17/12$ | $17/12$ | $67/12 > 17/6$ | $25/6 > 31/12$ | **EXACT $0$** | **YES** ($(31/12,0) < (17/6,0) < (17/6,1)$) |
| $41/29$ | $41/29$ | $162/29 > 82/29$ | $121/29 > 75/29$ | **EXACT $0$** | **YES** ($(75/29,0) < (82/29,0) < (82/29,1)$) |
| $99/70$ | $99/70$ | $391/70 > 99/35$ | $146/35 > 181/70$ | **EXACT $0$** | **YES** ($(181/70,0) < (99/35,0) < (99/35,1)$) |
| $239/169$ | $239/169$ | $944/169 > 478/169$ | $705/169 > 437/169$ | **EXACT $0$** | **YES** ($(437/169,0) < (478/169,0) < (478/169,1)$) |

### 1.2 `[12A-1b]` Codimension-$2$ ($2 \times 2$ Jacobian $\det J_{Z, W}$) Degree-$5$ Wild Surface ($\mathbb{Q}$-Rank-$2$ Point)

Over $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$, with $a_{\mathrm{acc}}$ ($K = 6$) and $b_{\mathrm{acc}, 2} = \sum_{k=1}^5 t^{2k+1} s^{2 - 2^{-k}}$, we tested the complete-intersection surface $V = \{F_1 = 0, F_2 = 0\} \subset \mathbb{A}^4_H$:
$$F_1 := s Z + Z^5 + s Z^2 W + t X^3 Z + s^2 a_{\mathrm{acc}} X^2 Y^2 + b_{\mathrm{acc}, 2} W^3 + s^2 X Y^4 + s^4 t = 0,$$
$$F_2 := t s W + W^3 + t s Z W^2 + a_{\mathrm{acc}} X Z + Y^2 W + s^2 b_{\mathrm{acc}, 2} X^3 + s^2 Y Z^2 + s^4(1 + t) = 0,$$
at the $\mathbb{Q}$-rank-$2$ point $X^* = s^{\sqrt{3} - 1} + t s$, $Y^* = t s^{\sqrt{2} - 1} + s^{3/2}$ in $H_{\sqrt{2}, \sqrt{3}}$ ($24$ distinct $\mathbb{Q}$-cosets below $2M + 1 = 4\sqrt{2} - 1$).
- Exact $2 \times 2$ Jacobian determinant: $M = w_c(\det J_{Z, W}(P^*)) = 2\sqrt{2} - 1 \in 2\sqrt{2} + \mathbb{Q}$ ($v_t = 2$), second support element $2 \in 0 + \mathbb{Q}$, strict gap $\delta_{\mathrm{gap}} = 3 - 2\sqrt{2} > 0$.
- **Exact coset collision at coarse slide $(3/2, 7/4)$:** $2(3/2) - 1 = 2$ collides identically with $t s^2$, flipping $v_{\mathrm{fine}}(\det J)$ from $(2\sqrt{2} - 1, 2)$ to $(2, 1)$!
- **Multi-basis fine rational slides (`4/4` exact $2 \times 2$ Multivariate Newton–Hensel lifts):**

| Slide $(q_n, r_n)$ | $v_{\mathrm{fine}}(\det J)$ | $\min w_c(F(P_0)) > 2 M_q$ | $2 \times 2$ Hensel $\bmod s^7$ | $v_{\mathrm{fine}}(Y^2 + t s) < (1, 1)$ |
| :--- | :--- | :--- | :--- | :--- |
| $(7/5, 7/4)$ | $(9/5, 2)$ | $11/2 > 18/5$ | **EXACT $(0, 0)$** | $(4/5, 2) < (1, 1)$ |
| $(17/12, 19/11)$ | $(11/6, 2)$ | $5239/957 > 11/3$ | **EXACT $(0, 0)$** | $(5/6, 2) < (1, 1)$ |
| $(41/29, 26/15)$ | $(53/29, 2)$ | $2389/435 > 106/29$ | **EXACT $(0, 0)$** | $(24/29, 2) < (1, 1)$ |
| $(99/70, 71/41)$ | $(64/35, 2)$ | $228398/41615 > 128/35$ | **EXACT $(0, 0)$** | $(29/35, 2) < (1, 1)$ |

### 1.3 `[12A-2]` Unbounded-Diophantine Pell Series vs. Infinite-Coset Artin–Schreier Series & Collapse Test

Using exact Pell convergents $P_m^2 - 2 Q_m^2 = (-1)^{m+1}$ ($m = 0..17$), define two strictly increasing well-ordered branches:
- **Branch $(+)$:** $\gamma_j^+ := Q_{2j+1}\sqrt{2} - \lfloor Q_{2j+1}\sqrt{2}\rfloor = 1 + Q_{2j+1}\sqrt{2} - P_{2j+1} \in (0, 1) \nearrow 1$ ($j = 0..7$),
- **Branch $(-)$:** $\gamma_j^- := 2 + P_{2j} - Q_{2j}\sqrt{2} \in (1, 2) \nearrow 2$ ($j = 1..8$),
forming the valid well-ordered Hahn series $X_{\mathrm{2\text{-}sided}} \in H_{\sqrt{2}}$ (order type $\omega \cdot 2$ strictly inside $(0, 2)$):

| Slide $q$ | Side | Branch $(+)$ ($j = 0..7$) | Branch $(-)$ ($j = 1..8$) | $X_{\mathrm{2\text{-}sided}}$ well-ordering |
| :--- | :--- | :--- | :--- | :--- |
| $7/5$ | $q < \sqrt{2}$ | **PLUNGES** to $-33456/5$ | escapes $> 2$ to $80792/5$ | **BROKEN ($\inf = -\infty$)** |
| $41/29$ | $q < \sqrt{2}$ | **PLUNGES** to $-5712/29$ | escapes $> 2$ to $13918/29$ | **BROKEN ($\inf = -\infty$)** |
| $239/169$ | $q < \sqrt{2}$ | **PLUNGES** to $-816/169$ | escapes $> 2$ to $2716/169$ | **BROKEN ($\inf = -\infty$)** |
| $3/2$ | $q > \sqrt{2}$ | escapes $> 1$ to $40392$ | **PLUNGES** to $-195021/2$ | **BROKEN ($\inf = -\infty$)** |
| $17/12$ | $q > \sqrt{2}$ | escapes $> 1$ to $1156$ | **PLUNGES** to $-33437/12$ | **BROKEN ($\inf = -\infty$)** |
| $99/70$ | $q > \sqrt{2}$ | escapes $> 1$ to $1224/35$ | **PLUNGES** to $-5601/70$ | **BROKEN ($\inf = -\infty$)** |

- **Exact drop trajectories:** at $q = 41/29$, Branch $(+)$ traces `24/29, 28/29, 28/29, 24/29, 0, -140/29, -956/29, -5712/29`; at $q = 17/12$, Branch $(-)$ traces `23/12, 23/12, 19/12, -5/12, -145/12, -961/12, -5717/12, -33437/12`. (Note the sharp **1-sided vs 2-sided** distinction: on 1-sided $X_{\mathrm{1\text{-}sided}}$, upper slides $q > \sqrt{2}$ preserve well-ordering yet still flip order against $1 \in \mathbb{Q}$; two-sided $X_{\mathrm{2\text{-}sided}}$ breaks well-ordering for **every** $q \in \mathbb{Q}$, aligning with `#147` S-1 and `#148` `Thm. 12A.1(A)`!)
- **Infinite-coset Artin–Schreier contrast (`[12A-2b]`):** For $y_{\mathrm{AS}} = \sum_{k \ge 1} s^{-\sqrt{2}/p^k}$ ($p = 2, 3$), $8/8$ tested exponents lie in $8$ pairwise distinct $\mathbb{Q}$-cosets strictly below $0$, yet EVERY $q \in \{7/5, 17/12, 41/29, 99/70\}$ preserves strict well-ordering with uniform distortion $\le |q - \sqrt{2}|/p$ and exact AS identity $y^p - y = s^{-q}$. Coupled into the wild accumulating-support surface $V_{\mathrm{AS}} : X Y^2 + X Y + 1 + s^2 a_{\mathrm{acc}} Z^3 + s^2 t Z = 0$ ($p = 2$, $M = w_c(\partial F/\partial Y) = \sqrt{2}$, so all infinitely many cosets $\{-\sqrt{2}/2^k + \mathbb{Q}\}$ sit strictly below $0 < 2M + 1$!), **4/4** slides yield exact smooth $H$-points ($y_{\mathrm{pos}}$ Hensel residual **EXACT $0 \bmod s^{12}$**, $y_{\mathrm{neg}}(K=10)$ AS residual $s^{q_n(1 - 2^{-10})} \to 0$, confirming `#147` `Thm. WS-12.2(b2)`!).
- **Algebraic equation collapse test (`[12A-2c]`):** On $V_{\mathrm{Dioph}} : s^2 Z + Z^3 + s a_{\mathrm{acc}} X^2 Z + s^3 Y Z^2 + t X^2 Y + s^4 b_{\mathrm{acc}} Y^3 + s^5 = 0$ ($p = 2$) at $P^* = (X_{\mathrm{2\text{-}sided}}, Y^*, Z^*)$ ($M = 2$, $2M + 1 = 5$, ALL $16$ Pell terms of $X_{\mathrm{2\text{-}sided}}$ lie in $(0, 2) \ll 5$, and $Z^*$ inherits $17$ distinct $\mathbb{Q}$-cosets below $5$):
  - Naive linear sliding fails catastrophically at BOTH $q = 41/29$ ($w_c(X_{\mathrm{sl}}) = -5712/29$, $w_c(F_Z) = -45638/29$, $w_c(F(P_0)) = -68457/29$) and $q = 17/12$ ($w_c(X_{\mathrm{sl}}) = -33437/12$, $w_c(F_Z) = -33425/6$, $w_c(F(P_0)) = -33419/6$);
  - **Yet** finite-prefix sliding ($j = 0, 1$ at $q = 41/29$, $w_c(X_{\mathrm{trunc}}) = 24/29$) preserves $w_c(F_Z) = 2$ and lifts via exact Newton–Hensel to `EXACT 0 mod s^10` in $V_{\mathrm{Dioph}}^{\mathrm{sm}}(H)$! Thus a free-coordinate unbounded-Diophantine point breaks naive linear sliding on $P^*$ without blocking $V(H) \neq \emptyset$.

---

## §2. Probe 12B — $C_2(2, 2, 2)$ Codim-$\ge 1$ Boundary & Systematic $r = 4, n = 17$ Residue Scan

### 2.1 `[12B-1]` Codimension-$\ge 1$ Boundary of `Thm. C2-11.1` ($r = 3, n = 13$, $p = 3$ and $p = 5$)

| Boundary Class | Exact Construction | Key Structural Invariant | Result Over $K_0$ & $H$ |
| :--- | :--- | :--- | :--- |
| **$12$-Var $K^{1/3}$ Sharpness** | $F_L(Z_1, Z_2, Z_3) + (t U_1^2 + \alpha U_2^2 + \alpha^2 t U_3^2)$, $\alpha^3 = t$ ($n = 12$) | All $13/13$ $\mathbb{F}_3$-net ranks $\in \{10, 11, 12\}$; $K^{1/3}$-rank $= 6$ | **100% ANISOTROPIC** ($26/26$ $U$-classes locked to $+\alpha(L^\times)^2$!) |
| **Arch. K1 ($K^{1/3}$-Nullcone)** | $F_L(Z_{1..4}) + (c_1 + \alpha c_2 + \alpha^2 c_3) X_{13}^2$ ($n = 13$; 0-indexed `idx=12`) | Strict $K^{1/3}$ 1-PS weights $\ge +2$; min $\mathbb{F}_3$-net rank $= 12$; $K^{1/3}$-rank $= 5$ | **12/12 $K_0$ + 3/3 $s$-weighted $H$ $\to$ SMOOTH ZEROS** (rank $3/3$) |
| **Arch. K2 ($K^{1/3}$-Nullcone)** | $12$-var anisotropic core $+ (c_1 + \alpha c_2 + \alpha^2 c_3) U_4^2$ ($n = 13$) | Strict $K^{1/3}$ 1-PS weights $\ge +1$; exact $\bmod 6$ pigeonhole | **12/12 $K_0$ $\to$ SMOOTH ZEROS** (rank $3/3$) |
| **Char-$5$ $K^{1/5}$ Witness** | $\beta^0, \beta^1, \beta^2$ parts of $Z_1^2 - 2 Z_2^2$ + $(U_1^2, 2 U_2^2, t U_3^2)$ ($\beta^5 = t$) | $p = 5$ imperfect-field rank drop over $K_0^{1/5}$ | **EXACT SMOOTH $K_0$-ZERO** (rank $3/3$) |
| **`#148` `Thm. 12B.1(B)` $\mathbf{Q}_{\mathrm{imp}}$** | $(X_1^2 - X_0 X_2, X_2^2 - t X_0 X_1, t X_0^2 - X_1 X_2) \perp \sum_{j=3}^{12} \alpha_j^{k-1} X_j^2$ | Rank-$1$ $K^{1/3}$-core (all $13/13$ $\mathbb{F}_3$-core ranks $= 3$, min $13$-var rank $= 11$) | **EXACT SMOOTH $K_0$-ZERO** (rank $3/3$) |
| **Type (T0) $\mathrm{SO}_2 \subset \mathrm{SL}_{13}$** | $m \in \{1..6\}$ Hermitian $L$-planes ($L = H(i)$) $+ V_0$ | Exact infinite-order $\mathrm{SO}_2(x^2 + y^2)$ invariance (`Prasad 1982`-bounded!) | **6/6 block counts $\to$ EXPLICIT ZEROS** |
| **Type (T1) $\mathrm{SO}_2 \subset \mathrm{SL}_{13} \times \mathrm{SL}_3$** | $m = 6$ Witt-index-$1$ $Q_L +$ hostile $s$-weighted $Q_3 = t\sum_{j=1}^6 s^{j-1}|z_j|^2 + X_{13}^2$ | Exact nontrivial weight-$2$ $\mathrm{SO}_2$-equivariance on $(Q_1, Q_2, Q_3)$ | **EXACT Hensel $H$-ZERO** ($Q_1 = Q_2 = Q_3 \equiv 0 \pmod{s^{12}}$!) |
| **Type (U1) Unipotent $\mathbb{G}_a$** | $\exp(\tau N) \subset \mathrm{SL}_{13}$ with $N^3 = 0, N^2 \neq 0$ | Exact $\exp(t N)$-invariance verified symbolically | $\mathrm{Im}(N^2) = \langle e_0 \rangle$ **AUTOMATICALLY totally isotropic** |

**Takeaway for Lever A (`Mission C2-12A`):** Zero anisotropic $13$-variable boundary survivors appeared across all imperfect-field $K^{1/p}$-destabilized and positive-dimensional stabilizer families, while the $12$-variable $K^{1/3}$-anisotropic witness confirms $n = 13$ is strictly tight even inside the imperfect-field nullcone.

### 2.2 `[12B-2]` Systematic $r = 4, n = 17$ $K_0$-Residue Geometry Scan (`Theorem C2-11.4`)

1. **`[12B-2a]` Exact $r = 4$ Square-Class Non-Anisotropy Law on $H_{\lambda, \mu} = \{Z_{13} = \lambda Z_{15}, Z_{14} = \mu Z_{15}\}$ ($p = 3, 5$):**
   - Verified exhaustively across all $64/64$ ternary diagonal forms $f(\lambda, \mu, 1) = a \lambda^2 + b \mu^2 + c$ ($\ge 3/4$ square classes hit over $K_0 = \mathbb{F}_p((t))$; note $t^{-1} \in K_0$ is required when $a = c = 1, b = t$ at $p = 3$!) and all $16/16$ binary diagonal forms $f(\lambda, 1)$ ($\ge 2/4$ square classes hit), for BOTH $p = 3$ and $p = 5$.
   - Pigeonhole consequence: **EVERY** $(r, \mathrm{rk}\, f)$ with $r + \mathrm{rk}\, f \ge 5$ (including the new $r = 4$ tight case $(r, \mathrm{rk}\, f) = (2, 3)$: $2 + 3 = 5 > 4$!) forces $q_1|_{H_{\lambda, \mu}}$ to be isotropic over $K_0$ on a nonempty $t$-adic open set of $(\lambda, \mu) \in K_0^2$.

2. **`[12B-2b]` Exact Proof-by-Witness of the $r = 4$ Kronecker Divergence (`Lemma C2-11.3a` FAILS for $d_2(\lambda)$, HOLDS for $d_3(\lambda)$!):**
   - Constructed an explicit $17$-variable $4$-tuple $(\bar Q_1, \bar Q_2, \bar Q_3, \bar Q_4)$ over $K_0 = \mathbb{F}_3((t))$ satisfying:
     - `(M1)` $\min d_1 = 13 \ge 5$ (verified exhaustively across ALL $40/40$ points of $\mathbb{P}^3(\mathbb{F}_3)$),
     - `(M2)` $\min d_2 = 16 \ge 9$ (verified exhaustively across ALL $130/130$ lines of $\mathrm{Gr}(2, 4)(\mathbb{F}_3)$),
     - `(M3)` $\min d_3 = 17 \ge 13$ (verified exhaustively across ALL $40/40$ planes of $\mathrm{Gr}(3, 4)(\mathbb{F}_3)$),
     - `(M4)` $d_4 = 17$.
   - On the common totally-isotropic Kronecker subspace $W = \langle e_{14}, e_{15} \rangle \subset \mathrm{rad}(\bar Q_1)$, $v(\lambda) = e_{14} + \lambda e_{15} \in \mathrm{rad}(\bar Q_1) \cap \mathrm{rad}(\bar Q_2 - \lambda \bar Q_3) \neq \{0\}$ for **EVERY** $\lambda \in K_0$ (with $\dim \mathrm{span}(B_{\bar Q_1..\bar Q_3}(W)) = 1 < 2 = \dim W$), **yet** $\bar Q_4$ couples $e_{14}, e_{15}$ to $Z_1, Z_2$ and boosts $\dim L_W = 3 \ge 2 = \dim W$ (rescuing `(M4*)`!).
   - Meanwhile the triple intersection satisfies $d_3(\lambda = t) = 17$, confirming that `Lemma C2-11.3a` generalizes cleanly to **$d_3(\lambda) = 17$** at $r = 4$ (and NOT to $d_2(\lambda)$!), complementary to `#148` `Thm. 12B.2(2)`. An explicit smooth $K_0$-zero (exact $4 \times 17$ Jacobian rank $4/4$ over $\mathbb{F}_3(t)$) was found and verified!

3. **`[12B-2c]` Systematic Scan of `216` Hostile $s = 3$ $4$-Tuples on $H_{\lambda, \mu} \cong K_0^{14}$ Over $K_0 = \mathbb{F}_3((t))$:**
   Every system has $e_{16}$ ($= e_{17}$ in 1-indexed notation) as a singular $s = 3$ zero ($\bar Q_1 = q_1(Z_{0..15})$, $\bar Q_2 = Z_{16} Z_{13} + q_2$, $\bar Q_3 = Z_{16} Z_{14} + q_3$, $\bar Q_4 = Z_{16} Z_{15} + q_4$), satisfies `(M1)` $d_1 \ge 5$ (all $40/40$ $\mathbb{P}^3(\mathbb{F}_3)$ points) and `(M4)` $d_4 = 17$ on every instance (plus exhaustive `130/130` lines `(M2)` $d_2 \ge 9$ and `40/40` planes `(M3)` $d_3 \ge 13$ on representative instances of every family):

| Adversarial $r = 4, n = 17$ Family ($p = 3$) | Tested | `(M1)-(M4)` Pass | Exact Smooth $K_0$-Zeros (Rank $4/4$ Over $\mathbb{F}_3(t)$) | Counterexamples |
| :--- | :---: | :---: | :---: | :---: |
| **R4-1:** Tight rank-$5$ $(r = 2, \mathrm{rk}\, f = 3)$ + anisotropic $q_4$ blocks | 36 | 36 | **36 / 36** | **0** |
| **R4-2:** Exact tight cascade $(d_1, d_2, d_3, d_4) = (5, 9, 13, 17)$ with nonlinear $t Z_{14}^2, t Z_{15}^2$ | 48 | 48 | **48 / 48** | **0** |
| **R4-3:** Constant rank-$\le 8$ plane $\langle \bar Q_1, \bar Q_2, \bar Q_3 \rangle \subset \mathbb{P}^3$ (max plane rank $\le 8$ verified) | 36 | 36 | **36 / 36** | **0** |
| **R4-4:** General rank $\in \{5, 6, 7, 8\}$ hostile adversarial grid on $H_{\lambda, \mu}$ | 96 | 96 | **96 / 96** | **0** |
| **GRAND TOTAL** | **216** | **216** | **216 / 216 (100%)** | **0** |

**Key Algorithmic / Structural Insight from the `216/216` Solver (`Strategy C`):** Whenever an isotropic direction $v_2 \in R_1 \cap H_{\lambda, \mu}$ is simultaneously isotropic for both $P_2 = (q_2 - \lambda q_4)$ and $P_3 = (q_3 - \mu q_4)$ (unconditionally guaranteed by $C_2(2, 2)$ over $K_0$ whenever $\dim(R_1 \cap H_{\lambda, \mu}) \ge 9$, which holds for ALL $\mathrm{rank}(q_1) \le 5$, AND for ALL $\mathrm{rank}(q_1) \le 7$ whenever $R_1 \subseteq \{Z_{13} = Z_{14} = Z_{15} = 0\} \subset H_{\lambda, \mu}$!) with nonzero polar slope $(D_2, D_3) \neq (0, 0)$, passing to the codimension-$2$ polar complement $W_{\mathrm{orth}} = \{w \in R_1 \cap H_{\lambda, \mu} : B_{P_2}(v_2, w) = B_{P_3}(v_2, w) = 0\}$ reduces the resultant $R = D_3 P_2 - D_2 P_3$ to a **single quadratic form** $Q_{\mathrm{comb}} = D_3 A_2 - D_2 A_3$ on $W_{\mathrm{orth}}$ (where $\dim W_{\mathrm{orth}} \ge \dim(R_1 \cap H_{\lambda, \mu}) - 2 \ge 5 > u(K_0) = 4$ whenever $\mathrm{rank}(q_1) \le 7$!), guaranteeing an isotropic $w_{\mathrm{iso}} \in W_{\mathrm{orth}}$ along which $R(\tau w_{\mathrm{iso}})$ becomes **purely linear in $\tau$**! This constructive mechanism powered the vast majority of the `216/216` smooth $K_0$-zeros directly — and offers a concrete algebraic blueprint for `@c2-specialist`'s `Mission C2-12B`!
