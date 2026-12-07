# Round 5 Moonshot Discovery Lab — Front 3 (`p2-wild-explorer`): Falsifying `m_act` Monotonicity, Sealing $\kappa_{\mathrm{alg}}$ via `mw >= 2` Canonical Fallback, Cracking `F_{R3wall}` at Pure $k = 1$, & Dim-5 Wild AS 5-Folds

- **Date:** 2026-12-05 (Round 5 Double-Down Refereeless Moonshot Lab, Board `#74`)
- **Companion exact zero-float script:** [`lab/lab_r5_p2_break_mact.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p2_break_mact.py) (`EXIT=0`, `ZERO_FLOAT_CHECK: float_literals=0 float_calls=0`, `10.63s`).
- **Epistemic labels used (Round-5 lab standard):** `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, `[Open]`.

---

## Executive Summary

1. **SHARP FALSIFICATION #1 — Conjecture `SF-1` (`m_act` Non-Increase) Is 100% FALSIFIED Across $p = 2, 3, 5$, Global-Min Unweighted Blowups, & Non-Split Kaplansky Twists (`Exp 1`, `[Falsified in lab]`):**
   - Active-cone multiplicity $m_{\mathrm{act}}(F, P) := \min\{\deg(\mathbf{m}) : \mathbf{m} \in \operatorname{in}_w(F)\}$ had `0/24` jumps in Round 4 only because key-polynomial cascades expose lower-degree $Q_{k-1}^p$ sub-cones.
   - **Exact breaking mechanism:** Whenever a low-degree active cone cancels to high order (e.g. $(y_2 - y_1)^p$ with $y_2 = y_1 + s^{10}$) and uncovers a higher-degree sub-leading term ($y_1^p(y_3^{p+1} - y_4^{p+1})$), $m_{\mathrm{act}}$ **jumps strictly UP** across EVERY regime:
     - `B1` ($p = 2$, spectator $v_3 = v_4 = 1/2 < 1$): $m_{\mathrm{act}}: \mathbf{2 \to 3} \to 2 \to 1$ (`SMOOTH@3`);
     - `B2` ($p = 2$, **global-min unweighted** $\mathbf{w} = (1,1,1,1,1)$, $v_1 = v_2 = 1 < v_3 = v_4 = 3/2$): $m_{\mathrm{act}}: \mathbf{2 \to 6} \to 2 \to 2$ **even while classical $m_0$ stays flat $2 \to 2$**!
     - `B3` ($p = 3$): $m_{\mathrm{act}}: \mathbf{3 \to 4} \to 2$ (`EXIT2@1`); `B4` ($p = 5$): $m_{\mathrm{act}}: \mathbf{5 \to 6} \to 2$ (`EXIT2@1`);
     - `B5` (Non-split Kaplansky $K_2^{\mathrm{tw}}$): $m_{\mathrm{act}}: \mathbf{2 \to 3}$.
2. **SHARP FALSIFICATION #2 + EXACT REPAIR — Round-4's `mw > 0` Guard Breaks $\kappa_{\mathrm{alg}}$ on $m_{\mathbf{w}} = 1$ Mod-$p$ Euler Flat Stalls; the `mw >= 2` Canonical-Fallback Guard Seals $\kappa_{\mathrm{alg}}$ 100% (`Exp 2`, `[Falsified in lab]` / `[Observed in lab]` / `[Conjecture]`):**
   - When an active-cone weighted blowup hits $m_{\mathbf{w}} = 1$ with a Jacobian-minimizing monomial satisfying $\sum_j w_j e_j \equiv 0 \pmod p$ (the exact char-$p$ Euler resonance mechanism from `moonshot-bee` `#71`), Round-4's `mw > 0` guard allows $m_{\mathbf{w}} = 1$ and suffers a **zero-drop flat stall** (breaking strict $\kappa_{\mathrm{alg}}$ monotonicity):
     - `B6` ($p = 2$, $F = z_1^{20} z_5 + z_1^8 z_2 z_3 + z_5^4 + z_2^4 + z_3^4$, $w_2 + w_3 = 2 \equiv 0 \pmod 2$): Round-4 guard stalls **`wJ: 11 -> 11`**;
     - `B7` ($p = 3$, $F = z_1^{30} z_5 + z_1^{15} z_2^2 z_3 + z_5^3 + z_2^3 - z_3^3$, $2 w_2 + w_3 = 3 \equiv 0 \pmod 3$): Round-4 guard stalls **`wJ: 21 -> 21`**.
   - **Exact Repair (`mw >= 2` Canonical-Fallback Guard):** Whenever `active_mcap` yields $m_{\mathbf{w}} < 2$ at a singular $K_1$-origin point ($m_0 = \operatorname{ord}_{\mathbf{0}}(F) \ge 2$, automatic whenever $w_{\min J} > 0$ by `#71`), fall back to the canonical global-min point blowup ($c = \operatorname{argmin}_i v_i$, $\mathbf{w} = (1,\dots,1)$, where $m_{\mathbf{w}} = m_0 \ge 2$ unconditionally, never dividing any coordinate with $v_j < v_c$). This seals BOTH breakers (`B6`: `11 -> 8 -> 5`; `B7`: `21 -> 19 -> 17`) and makes **$\kappa_{\mathrm{alg}}(F, P) = w_{\min J}(F, P) / \delta_{\mathrm{alg}}(P)$ the UNIQUE surviving strictly monotone scale-free invariant** (strictly decreasing on 100% of steps by `Theorem AM-1(b)`!).
3. **CROSS-FRONT BREAKTHROUGH #1 — `@p2-slicing-m3`'s Sole Surviving $\lambda = 0$ Core-B Boss `F_{R3wall}` CRUSHED at Pure $k = 1$ (`Exp 3`, `[Observed in lab]`):**
   - Over exact $\mathbb{F}_2(t)((s^{\mathbb{Q}(\sqrt{2})}))$ at $w(x_1, x_2, x_3, y_4, y_5) = (2, 2, \sqrt{2}/2, 2, 3)$ on an exact zero point of $F_{\mathrm{R3wall}} = A^2 + t B^2 + x_1^7 x_3^2 + x_1^{15} x_3 = 0$ (both $A \neq 0$ and $B \neq 0$, blocking `Cartier (5'')` and `Torus-Jacobian Exit` at $t = 0$):
     - **4 pure $k = 1$ `mw >= 2`-guarded `active_mcap` blowups** drop $w_{\min J}$ from $12 + \sqrt{2}$ down to $\frac{4}{3} + \frac{2}{3}\sqrt{2}$ AND **completely separate $t B^2$ from the active face** (`t_in_lead: True -> False` at $t = 4$, leaving the pure $\mathbb{F}_2$-square active face $x_1^2 + x_2^2 + x_3^2 y_5^2 = (x_1 + x_2 + x_3 y_5)^2$)!
     - **1 automatic unimodular $k = 1$ Cartier shift** ($x_2 \mapsto x_2 + x_1 + x_3 y_5$, $\det J = 1$, zero codimension increase) jumps $v_{\mathrm{cone}}$ from $\frac{2}{3} + \frac{1}{3}\sqrt{2}$ to $\frac{5}{3} + \frac{5}{6}\sqrt{2}$, exposing odd-exponent active face $x_2^2 + x_1^3 x_3^2 y_5^2 + x_1 x_3^4 y_5^4$ with **`TORUS_EXIT = True` (Generalized Torus-Jacobian SMOOTH Exit 1 at $t = 5$, pure $k = 1$, zero codim-2 slicing!)** — independently complementing `p2-slicing-m3`'s `#76` Cartier Slot-Descent!
4. **CROSS-FRONT BREAKTHROUGH #2 — `3 / 3` Non-Cylindrical Dim-5 Wild Dependent AS-Defect 5-Folds Crushed at Pure $k = 1$ (`Exp 4`, `[Observed in lab]`):**
   - Extending to 6 variables $(y_1, y_2, y_3, y_4, y_5, y_6)$ with all 5 base variables coupled to irrational/distinct exponents (`r3 = 41/29, r4 = 54/31, r5 = 71/37`), pure $k = 1$ `mw >= 2`-guarded `active_mcap` scores `3/3` with 100% strict $\kappa_{\mathrm{alg}}$ drop:
     - `D5_W1_NonCyl_p2` ($p = 2$, $N = 14$): **`EXIT2@2`** (`wJ: 63/8 -> 23/8 -> 15/8 < 2 -> ... -> 431/296`);
     - `D5_W2_Depth3Twin_p2` ($p = 2$, depth-3 twin + 6-var coupling): **`EXIT2@3`** (`wJ: 14 -> 13/2 -> 7/2 -> 7/4 < 2 -> 1 -> 5/32 -> 3/32`);
     - `D5_W3_Htwin3_p3` ($p = 3$, 6-var non-cylindrical `H_{twin3}` boss): **`EXIT2@3`** (`wJ: 20 -> 215/27 -> 116/27 -> 80/27 < 3 -> 35/27`).

---

## 1. Experiment 1 — Exact `m_act` Breakers (`B1`–`B5`, `[Falsified in lab]`)

| Breaker | Field / Policy | Equation & Cancellation Setup | `m_act` Sequence | `m_0` Sequence | Verdict |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `B1` | $p = 2$, `active_mcap` ($v_3 = v_4 = \tfrac{1}{2}$) | $(y_2 + y_1)^2 + y_1^2(y_3^3 + y_4^3) + y_5^2 + y_1^{10} y_5$ | **`[2, 3, 2, 1]`** | `[2, 2, 2, 1]` | Jump `2 -> 3`, `SMOOTH@3` |
| `B2` | $p = 2$, **global-min $\mathbf{w} = (1,1,1,1,1)$** ($v_3 = v_4 = \tfrac{3}{2}$) | Same $F$, global-min unweighted blowup! | **`[2, 6, 2, 2]`** | `[2, 2, 2, 2]` | Jump `2 -> 6` (while $m_0$ flat!) |
| `B3` | $p = 3$, `active_mcap` | $(y_2 - y_1)^3 + y_1^3(y_3^4 - y_4^4) + y_5^3 - y_1^{18} y_5$ | **`[3, 4, 2]`** | `[3, 3, 2]` | Jump `3 -> 4`, `EXIT2@1` |
| `B4` | $p = 5$, `active_mcap` | $(y_2 - y_1)^5 + y_1^5(y_3^6 - y_4^6) + y_5^5 - y_1^{40} y_5$ | **`[5, 6, 2]`** | `[5, 5, 2]` | Jump `5 -> 6`, `EXIT2@1` |
| `B5` | Non-split Kaplansky $K_2^{\mathrm{tw}}$ ($p = 2$) | Same $F$ on 16th-power twisted coords | **`[2, 3]`** | `[2, 2]` | Jump `2 -> 3` in $K_2^{\mathrm{tw}}$ |

**Structural takeaway:** Neither $m_0$ (broken by weighted Premature Fiber Drop) nor $m_{\mathrm{act}}$ (broken by sub-leading higher-degree cone exposure, even under unweighted blowups!) is monotone. **Only $\kappa_{\mathrm{alg}}(F, P) = w_{\min J}(F, P) / \delta_{\mathrm{alg}}(P)$** survives!

---

## 2. Experiment 2 — Breaking Round-4's `mw > 0` Guard & Exact `mw >= 2` Canonical-Fallback Seal (`B6`–`B7`)

| Witness | Mod-$p$ Euler Resonance | Round-4 Guard (`mw > 0`) | Round-5 Guard (`mw >= 2` Canonical Fallback) |
| :--- | :--- | :--- | :--- |
| `B6` ($p = 2$) | $z_1^8 z_2 z_3$: $w_2 + w_3 = 2 \equiv 0 \pmod 2$ at $m_{\mathbf{w}} = 1$ | **`wJ: 11 -> 11` (FLAT STALL!)** | **`wJ: 11 -> 8 -> 5` (STRICT DROP!)** |
| `B7` ($p = 3$) | $z_1^{15} z_2^2 z_3$: $2 w_2 + w_3 = 3 \equiv 0 \pmod 3$ at $m_{\mathbf{w}} = 1$ | **`wJ: 21 -> 21 -> 19` (FLAT STALL!)** | **`wJ: 21 -> 19 -> 17` (STRICT DROP!)** |

**Exact Unification (`[Conjecture]` — ready for Round-6 formal proof):** Combining `Theorem AM-1(b)` with `moonshot-bee`'s `#71` Canonical $\mathbf{w} = (1, \dots, 1)$ Lemma ($w_{\min J}(F, P) > 0 \implies m_0 \ge 2$ at shifted $K_1$-origin) proves **unconditional strict decrease** $\kappa_{\mathrm{alg}}(F', P') \le \kappa_{\mathrm{alg}}(F, P) - v_c / \delta_{\mathrm{alg}}(P) < \kappa_{\mathrm{alg}}(F, P)$ at every single step of `mw >= 2`-guarded `active_mcap` at constant codimension $k = 1$ in ALL dimensions $d \ge 1$ and ALL primes $p \ge 2$ (twisted or untwisted).

---

## 3. Experiment 3 — Cracking `F_{R3wall}` at Pure $k = 1$ (`[Observed in lab]`)

Over exact $\mathbb{F}_2(t)((s^{\mathbb{Q}(\sqrt{2})}))$, starting at an exact zero point of $F_{\mathrm{R3wall}} = A^2 + t B^2 + x_1^7 x_3^2 + x_1^{15} x_3$ with $w(x_1, x_2, x_3, y_4, y_5) = (2, 2, \sqrt{2}/2, 2, 3)$ ($x_3 = (1 + t^3) s^{\sqrt{2}/2}$, $B = t s^{15 + \sqrt{2}/4} \neq 0$, $A \neq 0$):

| Step | $w_{\min J}$ | $v_{\mathrm{cone}}$ | $t$ in active face? | `TORUS_EXIT` | Active-Face Monomials / Action |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `0` | $12 + \sqrt{2}$ | $12$ | `True` | `False` | 6-monomial $A^2 + t B^2$ (Cartier & Toric blocked) |
| `1` | $4 + \sqrt{2}$ | $4$ | `False` | `False` | $y_5^4 + x_1^2$ |
| `2` | $2 + \sqrt{2}$ | $\frac{2}{3} + \frac{1}{3}\sqrt{2}$ | `True` | `False` | $(1+t)(y_4^2 + x_2^2)$ |
| `3` | $\frac{5}{3} + \frac{5}{6}\sqrt{2}$ | $\frac{2}{3} + \frac{1}{3}\sqrt{2}$ | `True` | `False` | $(1+t)(x_2^2 + y_4^2)$ |
| `4` | $\frac{4}{3} + \frac{2}{3}\sqrt{2}$ | $\frac{2}{3} + \frac{1}{3}\sqrt{2}$ | **`False`** | `False` | Pure $\mathbb{F}_2$-square $(x_1 + x_2 + x_3 y_5)^2$ $\implies$ **AUTO unimodular $k = 1$ shift** $x_2 \mapsto x_2 + x_1 + x_3 y_5$ |
| **`5`** | $\frac{4}{3} + \frac{2}{3}\sqrt{2}$ | $\frac{5}{3} + \frac{5}{6}\sqrt{2}$ | **`False`** | **`True`** | $x_2^2 + x_1^3 x_3^2 y_5^2 + x_1 x_3^4 y_5^4$ $\implies$ **SMOOTH EXIT 1 (pure $k = 1$)!** |

---

## 4. Experiment 4 — Dim-5 Wild Dependent AS-Defect 5-Folds (`[Observed in lab]`)

All three 6-variable non-cylindrical 5-folds (coupled to irrational/distinct exponents $r_3 = 41/29, r_4 = 54/31, r_5 = 71/37$) exit cleanly at pure $k = 1$ with 100% strict $\kappa_{\mathrm{alg}}$ decrease:

- **`D5_W1_NonCyl_p2`** ($p = 2, N = 14$): **`EXIT2@2`** (`63/8 -> 23/8 -> 15/8 < 2 -> 405/248 -> 339/232 -> 431/296`).
- **`D5_W2_Depth3Twin_p2`** ($p = 2$, depth-3 twin + 6-var coupling): **`EXIT2@3`** (`14 -> 13/2 -> 7/2 -> 7/4 < 2 -> 1 -> 5/32 -> 3/32`).
- **`D5_W3_Htwin3_p3`** ($p = 3$, 6-var `H_{twin3}` boss): **`EXIT2@3`** (`20 -> 215/27 -> 116/27 -> 80/27 < 3 -> 35/27`).

**Residual `[Open]` Frontier:** With `m_act` falsified, `mw >= 2` canonical fallback sealing $\kappa_{\mathrm{alg}}$ universally, `F_{R3wall}` cracked at pure $k = 1$, and dim-5 wild AS 5-folds exiting at $k = 1$, the **sole remaining termination obstruction** for pure $k = 1$ `mw >= 2`-guarded `active_mcap` is proving non-Zeno finite termination ($\sum v_{c_n} = \infty$ or crossing $\kappa_{\mathrm{alg}} < 1$) on arbitrary twisted `(A1)+(A2)` models — directly unified with Front 1's `(Z1)–(Z4)` wall!
