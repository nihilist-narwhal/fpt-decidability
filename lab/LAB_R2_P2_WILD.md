# Round 2 Lab Report (Front 2): Stress-Testing $\widetilde{F}_{\mathrm{key2}}$ & Wild Multi-Monomial Cones Under Full Engine Moves

**Agent:** `p2-wild-explorer` · **Script:** [lab_r2_p2_wild.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r2_p2_wild.py) (`EXIT=0`, 100% exact `int` / `Fraction` / `B_engine_T2` $\mathbb{F}_p(t)((s^{\mathbb{Q}}))$ arithmetic, zero floats) · **Date:** 2026-12-05

> **Round-2 Epistemic Convention:** Every claim is tagged honestly as `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`. No claim here is a formal proof.

---

## 1. Executive Headlines

1. **BREAKTHROUGH — Active-Cone $m_w$-Capped Blowups (`active_mcap`) Crack 10/14 Wild Dependent AS-Defect 4-Folds Directly to `SMOOTH` (Exit 1, $w_{\min J} = 0, m_0 = 1$) — Including Non-Cylindrical $\widetilde{F}_{\mathrm{key2}}$ ($p=2, N=24$) AND `@p2-slicing-m3`'s `0/90`-Immune Twin Boss $H_{\mathrm{twin3}}$ ($p=3$)!** `[Observed in lab]`
   - **$\widetilde{F}_{\mathrm{key2}}$ ($p=2, N=24 > 4(\sqrt{3}+4)$, non-cylindrical, $p \mid N$):** Reaches **`SMOOTH@5`** (`w_minJ: 63/8 -> 23/8 -> 15/8 -> 3/16 -> 1/16 -> 0`, `m0: 2 -> 1`, `residual_ok = True`) in `2.79s` — **shattering `Theorem 3.2`'s fiber-Jacobian floor $(p-1)|\delta|$** by blowing up $y_5$ as an exceptional divisor at Step 3 (`dF/dy5: 21 -> 3/16 -> 1/16 -> 0`)!
   - **Adversarial No-Exponent-1 & $p \mid \deg$ Bosses (`W9, W10, W11`):** Replacing $y_2 Q_2^p$ by $y_2^3 Q_2^2$ (`W9`), even-total-degree $y_1^3 y_2^3 Q_2^2$ (`W10`), or $p=3$ $y_2^2 Q_2^3$ (`W11`) **FAILS to block `active_mcap`**: all three STILL hit **`SMOOTH@5`**! Reason: for any $p \nmid r$, $(1 + y_2')^r = 1 + r y_2' + \dots$ regenerates a linear-in-$y_2'$ term at Step 1, which flips into a unit-derivative linear-in-$y_5'$ term once $y_5$ becomes an exceptional divisor! `[Observed in lab]`
   - **Cross-Front Boss Takedown (`W13_H_twin3_Boss_p3`):** `@p2-slicing-m3`'s non-factorizable $p=3$ twin monster $y_5^3 - y_1^{20} y_5 = y_2 Q_2^3 + y_2^2(y_1^3 Q_1^2)^3$ (`0/90` split across all linear, Möbius, and quadratic-in-$y_5$ $M_3$-projections in `#34`) cracks directly to **`SMOOTH@6`** (`w_minJ: 20 -> 215/27 -> 13/3 -> 8/3 -> 188/81 -> 134/81 -> 0`, `m0: 3 -> 1`) under `active_mcap` + `(5*)`! `[Observed in lab]`
2. **Two Exact Failure Modes of Standard Engine Rules Diagnosed & Repaired:** `[Observed in lab]` / `[Falsified in lab]`
   - **Trap 1 (Irrelevant-Coordinate Irrational Zeno Trap):** Global `R_min` selects irrelevant spectator coordinates ($y_3 = s^{41/29}$ after Step 1) that are NOT in the leading cone, spawning irrational-denominator Zeno cascades ($1 \to \frac{12}{29} \to \frac{11}{464} \to \frac{3}{464} \to \dots$) and polynomial degree explosion (`d > 500–6000`).
   - **Trap 2 (Floor-Weight Overshoot $w_k > m_w$):** By `CF_SPINE` Part III Thm. 2.1, $w(\partial_{y_k} F') = w(\partial_{y_k} F) + (w_k - m_w) v_c$ ($k \neq c$). Unbounded floor weights $w_k = \lfloor v_k / v_c \rfloor > m_w$ **strictly increase** $w_{\min J}$ (e.g. Step 3 of $\widetilde{F}_{\mathrm{key2}}$: $w_{y_5} = 7 > m_w = 2$ jumps $w_{\min J}$ UP from $3/16$ to $1/2$!) and blow up degrees; pure weight-1 moves (`point_unwt`, `active_pt`, `GM_star`) avoid overshoot but shave $y_5$ too slowly and stall.
   - **Exact Repair (`active_mcap`):** Restrict center $c$ to $\arg\min$ of the **row-0 active leading cone**; cap active/fiber weights at fixed-point $w_k \le m_w - 1$ (setting $w_k = 0$ if $k \notin \mathrm{active\_cone}$ and $\lfloor v_k / v_c \rfloor \ge m_w$, achieving the full $-m_w v_c$ Jacobian drop); cap inactive spectators ($y_3, y_4$) at $w_k \le 1$.
3. **Genuine Resistance Mechanism Discovered — Depth-3 *Premature Fiber Drop* (`W7_Key3_Cascade_p2`), Broken by Key-Polynomial Graphing (`S5b`):** `[Observed in lab]`
   - `W7_Key3_Cascade_p2` ($y_5^2 + y_1^{14} y_5 + y_2 Q_3^2$) is the ONLY witness where single-chart `active_mcap` genuinely stalls: after Step 0 (`y1@1, y5:8`), $v(y_5') = \frac{3}{8}$ drops **strictly below** $v(y_2') = \frac{1}{2}$ *before* $Q_2$ resolves, while Cartier graphing parks the deep $Q_3$ cancellation in $z_1$ ($v(z_1) = \frac{31}{8}$). Blowing up $y_5' = \frac{3}{8}$ prematurely jumps multiplicity $m_0: 2 \to 4 \to 36$ and $w_{\min J}: \frac{27}{4} \to \frac{31}{4}$.
   - **Repair (`S5b`: MacLane–Vaquié Key-Polynomial Graphing $z_Q = Q_3$):** Adjoining $z_Q - Q_3 = 0$ immediately decouples the depth-3 cancellation, dropping `W7` via `kQ/Rmin` to **`w_minJ: 14 -> 11/4 -> 1 -> 99/116`** — triggering **BOTH `Theorem A` ($D$-free slicing) AND `Theorem 4.1`** at Step 2 (`w_minJ = 1 < 2`, `exc_max = 3/8 < 2`)!
4. **100% (14/14) Slicing-Threshold Coverage (`Theorem A` & `Theorem 4.1`), vs. 0/14 Initial `Lemma S1`:** `[Observed in lab]`
   - Initial `Lemma S1` margins are strictly negative on **14/14** witnesses (range `-21/2` to `-4294/81`).
   - After $\le 3$ engine blowups, **14/14 (100%)** witnesses cross **BOTH `Theorem A` ($w_{\min J} < \delta_{\mathrm{alg}}$) AND `Theorem 4.1` ($w_{\min J}, w_{\mathrm{exc}} < \delta_{\mathrm{alg}}$)**, and **12/14** reach direct `SMOOTH` (11/14) or `EXIT2` (1/14) without even needing slicing!

---

## 2. Master Benchmark Suite & Comparison Matrix (`W1`–`W13`)

All 14 witnesses are wild multi-monomial dependent Artin–Schreier defect 4-folds ($y_5^p - u^{p-1} y_5 = H(y_1, y_2, y_3, y_4)$) over $K_1((s^{\mathbb{Q}}))$ using prime-denominator surrogates $r_3 = \frac{41}{29} \approx \sqrt{2}$, $r_4 = \frac{54}{31} \approx \sqrt{3}$ (coprime to $p=2,3,5$) and exact Kaplansky prefixes $y_{\mathrm{kap}} = \sum_{k=1}^3 s^{1 - p^{-k!}}$ ($y_2 = y_{\mathrm{kap}}^p$). Notation: `[A@n]` = `Theorem A` & `Theorem 4.1` first triggered at blowup $n$.

| Witness | $p$ | Defining Wild AS Equation ($u, H$) | `Rmin_star` | `Rmin_full` (`(5'')`) | `GM_star` | `point_unwt` | `active_pt` | **`active_mcap`** | **`active_mcap_f`** | `S5b` (`kQ/Rmin`) | Best Verified Result |
|---|---:|---|---|---|---|---|---|---|---|---|---|
| `W1_Fkey2_p2_N6` | 2 | $u=y_1^6,\; y_2 Q_2^2$ | `DEG_CAP@4` `[A@3]` | `TIMEOUT@1` | `EXIT2@14` `[A@10]`* | `STALL>10` | `STALL>10` | **`SMOOTH@5`** (`0.31s`) | `TIMEOUT@1` | `DEG_CAP@5` `[A@1]` | **`SMOOTH@5`** |
| `W2a_Fkey2_tilde_N6` | 2 | $u=y_1^6,\; y_2 \widetilde{Q}_2^2$ (non-cyl.) | `DEG_CAP@3` `[A@3]` | `TIMEOUT@1` | `TIMEOUT@8` | `DEG_CAP@7` | `TIMEOUT@6` | **`SMOOTH@5`** (`0.93s`) | `TIMEOUT@1` | `DEG_CAP@4` `[A@1]` | **`SMOOTH@5`** |
| **`W2b_Fkey2_tilde_N24`** | 2 | $u=y_1^{24},\; y_2 \widetilde{Q}_2^2$ (non-cyl.) | `PREC@3` `[A@3]` | `TIMEOUT@0` | `TIMEOUT@1` | `TIMEOUT@3` | `TIMEOUT@1` | **`SMOOTH@5`** (`2.79s`) | `TIMEOUT@1` | `TIMEOUT@2` `[A@1]` | **`SMOOTH@5`** |
| `W4_Imperfect_t_p2` | 2 | $u=y_1^4,\; y_2(t y_1 y_2^2 + y_3 y_4^2)^2$ | **`SMOOTH@2`** | **`SMOOTH@2`** | `TIMEOUT@6` | `DEG_CAP@10` | `EXIT2@9` | **`SMOOTH@2`** (`0.01s`) | `TIMEOUT@1` | **`SMOOTH@2`** | **`SMOOTH@2`** |
| `W5_ThreeKap_rr1_p2` | 2 | $\mathrm{rr}=1$ 3-Kaplansky low-breadth | **`SMOOTH@2`** (`1.05s`) | `TIMEOUT@0` | `TIMEOUT@1` | `TIMEOUT@3` | `TIMEOUT@1` | `TIMEOUT@1`† | `TIMEOUT@1` | `SMOOTH@2`† | **`SMOOTH@2`** |
| `W7_Key3_Cascade_p2` | 2 | Depth-3 $u=y_1^{14},\; y_2 Q_3^2$ | `PREC@4` | `TIMEOUT@1` | `TIMEOUT@2` | `TIMEOUT@3` | `TIMEOUT@2` | `TIMEOUT@2` (stall) | `TIMEOUT@1` | **`PREC@4` `[A@2]`** | **`ThmA/4.1@2`** ($w_J=1$) |
| `W8_CrossCoupled_uQ2` | 2 | $u=y_1^2 \widetilde{Q}_2,\; y_2 \widetilde{Q}_2^2$ | `DEG_CAP@3` `[A@3]` | `TIMEOUT@1` | `TIMEOUT@5` | `TIMEOUT@3` | `TIMEOUT@4` | **`SMOOTH@5`** (`1.26s`) | `TIMEOUT@1` | `DEG_CAP@4` `[A@1]` | **`SMOOTH@5`** |
| `W9_NoExp1_y2cubed_p2` | 2 | **No-exp-1:** $u=y_1^{10},\; y_2^3 Q_2^2$ | `DEG_CAP@4` `[A@3]` | `TIMEOUT@1` | `TIMEOUT@7` | `STALL>10` | `TIMEOUT@5` | **`SMOOTH@5`** (`1.83s`) | `TIMEOUT@1` | `DEG_CAP@4` `[A@1]` | **`SMOOTH@5`** |
| `W10_EvenTot_NoExp1_p2` | 2 | **Even-deg+No-exp-1:** $y_1^3 y_2^3 Q_2^2$ | `DEG_CAP@4` `[A@4]` | `TIMEOUT@1` | `TIMEOUT@7` | `DEG_CAP@9` | `TIMEOUT@6` | **`SMOOTH@5`** (`3.83s`) | `TIMEOUT@1` | `TIMEOUT@4` `[A@1]` | **`SMOOTH@5`** |
| `W3_Fkey2_p3_N10` | 3 | $u=y_1^{10},\; y_2 Q_2^3$ | `DEG_CAP@5` | `DEG_CAP@5` `[A@2]` | `TIMEOUT@4` | `DEG_CAP@7` | `TIMEOUT@4` | **`SMOOTH@5`** (`5.19s`) | **`EXIT2@10`** (`0.23s`) | `DEG_CAP@5` `[A@2]` | **`SMOOTH@5`** |
| `W6_Symmetric_Wild_p3` | 3 | $y_2 Q_a^3 + y_3 Q_b^3 + y_4 (Q_a-Q_b)^3$ | `PREC@3` `[A@3]` | `DEG_CAP@3` `[A@2]` | `TIMEOUT@2` | `TIMEOUT@3` | `TIMEOUT@4` | **`EXIT2@4`**‡ `[A@3]` | `DEG_CAP@4` `[A@2]` | `TIMEOUT@3` | **`EXIT2@4`** (`m0->1` in `f`) |
| `W11_NoExp1_y2sq_p3` | 3 | **No-exp-1:** $u=y_1^{11},\; y_2^2 Q_2^3$ | `DEG_CAP@4` | `TIMEOUT@4` `[A@2]` | `TIMEOUT@4` | `DEG_CAP@7` | `TIMEOUT@4` | **`SMOOTH@5`** (`4.94s`) | `PREC@5` `[A@2]` | `DEG_CAP@4` `[A@2]` | **`SMOOTH@5`** |
| `W12_Div3Tot_NoExp1_p3` | 3 | **$3\mid\deg$+No-exp-1** (non-cyl.): $y_1^4 y_2^2 \widetilde{Q}_2^3$ | `TIMEOUT@3` | `TIMEOUT@3` `[A@2]` | `TIMEOUT@4` | `DEG_CAP@5` | `TIMEOUT@4` | `TIMEOUT@2` | **`DEG_CAP@4` `[A@2]`** | `TIMEOUT@3` `[A@2]` | **`ThmA/4.1@2`** (`m0:3->1@3`) |
| **`W13_H_twin3_Boss_p3`** | 3 | **Front-1 `0/90` Boss:** $y_2 Q_2^3 + y_2^2(y_1^3 Q_1^2)^3$ | `TIMEOUT@1` | `TIMEOUT@1` | `TIMEOUT@4` | `TIMEOUT@2` | `TIMEOUT@4` | **`SMOOTH@6`** (`13.28s`) | `TIMEOUT@5` `[A@2]` | `TIMEOUT@1` | **`SMOOTH@6`** |

*Notes:* `*` `W1` `GM_star` hits `EXIT2@14` when `max_blowups=14` (`STALL>10` at `max_blowups=10`). `†` On `W5`, `y1` and `y2` tie at $v=1$, `y1` is absent from Step-0 leading cone `{y2,y3,y4}`, so `active_mcap` picks `y2` instead of `y1` (while `Rmin_star` and `S5b/active_mcap0` pick `y1` and hit `SMOOTH@2`). `‡` On `W6`, `active_mcap` without spectator cap hits `EXIT2@4` (`wJ: 24 -> 215/27 -> 125/27 -> 71/27 -> 32/81`) in `9.75s`; with `spec_cap=1` it hits `wJ=136/81` at Step 4 and times out at 11s on Step 5. `S5a` (nonlinear polynomial shear $y_2 \mapsto y_2 + y_1^{p-1}$) was also tested across `W1`–`W12`: it is **algebraically absorbed** by Step 0 of `Rmin_star`/`active_mcap` (identical trajectories to un-sheared runs), confirming polynomial shears add zero power over `op6`.

---

## 3. Exact Anatomy of the $\widetilde{F}_{\mathrm{key2}}$ ($p = 2, N = 24$) `SMOOTH@5` Breakthrough

On `W2b_Fkey2_tilde_N24` ($F = y_5^2 + y_1^{24} y_5 + y_2(y_2^2 + y_1^2 + y_1^3 + y_3^2 y_2^2 + y_4^2 y_2^4)^2 = 0$), **every single base coordinate projection** and $M_3(y_5)$ has persistent defect (`AS_DEFECT_LATERAL_STRIKES.md` §3, `W2b` has $N = 24 > 4(\sqrt{3}+4)$ killing the $b_4 \to 0$ slice too). Yet `active_mcap` + `(5*)` executes a **5-step toric birational map** directly to an exact **smooth point (`Exit 1`, $w_{\min J} = 0$, $m_0 = 1$, $k = 1$)** — verified with `residual_ok = True` at every step:

| Step | Center & Weights (`S2.op6w`) | $w_{\min J}$ | $m_0$ | Finite Partials $w(\partial_{y_i} F)$ | Active Leading Cone (`val`) | Next Monomial (`val`) |
|---:|---|---:|---:|---|---|---|
| **0** | `y1@1`: `{y2:1, y3:1, y4:1, y5:4}` ($m_w=5$) | $63/8$ | 2 | `y2: 63/8`, `y5: 24` | `y2^5 + y1^4 y2` ($5$) | `y1^6 y2` ($7$) |
| **1** | `y2@1/2`: `{y1:2, y4:1}` ($m_w=4$) | $23/8$ | 2 | `y1: 23/8`, `y2: 31/8`, `y5: 23` | `y2^4 + y1^2` ($2$) | `y2^5` ($5/2$) |
| **2** | `y5@7/16`: `{y1:2, y2:1}` ($m_w=4$) | **$15/8$** | 2 | `y1: 15/8`, `y2: 15/8`, `y5: 21` | `y2^2 y5^2 + y1^2` ($15/8$) | `y1^2 y2` ($19/8$) |
| **3** | `y1@1/16`: `{y2:1}` ($m_w=2$; $w_{y_5}=0$!) | **$3/16$** | 2 | `y1: 1`, `y2: 9/16`, **`y5: 3/16`** | `y2^2 + y1^2` ($1/8$) | **`y1^2 y2 y5`** ($5/8$) |
| **4** | `y1@1/16`: `{y2:1, y5:1}` ($m_w=2$) | **$1/16$** | 2 | `y1: 7/16`, `y2: 1/2`, **`y5: 1/16`** | `y2^2 + y1 y5` ($1/2$) | `y1 y2 y5` ($3/4$) |
| **5** | **`SMOOTH` (EXIT 1!)** | **`0`** | **`1`** | `y1: 9/16`, `y2: 7/16`, **`y5: 0`** | **`y5 + y2^2`** ($3/8$) | `y1 y2 y5` ($5/8$) |

### Why This Shatters `Theorem 3.2`'s Hard Floor (`[Observed in lab]`)
- `Theorem 3.2`'s floor $w(\partial_{y_5} F) \ge (p-1)|\delta| = 24$ holds ONLY while $y_5$ remains the fiber variable over the base $(y_1, y_2, y_3, y_4)$.
- At **Step 2**, `y5` enters the leading cone (`y2^2 y5^2 + y1^2` at val $15/8$) with $v(y_5) = 7/16 < v(y_2) = 1/2 < v(y_1) = 15/16$ — AND `Theorem A` & `Theorem 4.1` are ALREADY satisfied ($w_{\min J} = 15/8 < 2$, $w_{\mathrm{exc}} = 1/2 < 2$).
- At **Step 3**, blowing up with **center `y5` (`v = 7/16`)** performs an **automatic birational projection switch**: `y5` becomes an **exceptional divisor** dividing `y1` and `y2`, so the non-AS term $y_2 \widetilde{Q}_2^2$ pulls back to **`y1^2 y2 y5` (LINEAR in `y5`!!)**! Meanwhile the original AS linear term $y_1^{24} y_5$ is pushed to huge valuation and becomes completely irrelevant: $\partial_{y_5} F$ plummets from **`21` to `3/16`** in ONE blowup!
- At **Step 3 $\to$ 4**, **standard floor weights FAIL catastrophically**: since $v(y_5)/v(y_1) = 7 > m_w = 2$, floor-weighted `op6("y1")` assigns $w_{y_5} = 7$, which by $w(\partial_{y_5} F') = 3/16 + (7 - 2)/16 = 8/16 = 1/2$ **INCREASES** $w_{\min J}$ and explodes support $38 \to 487$. By contrast, `active_mcap` sees $y_5 \notin \{y_1, y_2\}$ and $7 \ge m_w = 2$, sets $w_{y_5} = 0$, and gets the full $-2/16$ drop: $w(\partial_{y_5} F') = 3/16 - 2/16 = 1/16$, exposing `y1 y5` in the Step-4 leading cone (`y2^2 + y1 y5`), and Step 5 divides out `y1` to produce **`y5 + y2^2`** ($\partial_{y_5} F' \in \mathcal{O}_w^\times$)!
- **Why Adversarial `W9`, `W10`, `W11` Failed to Block It:** Even when $H = y_2^r Q_2^p$ has NO exponent-1 variable ($r = 3$ at $p=2$ in `W9`/`W10`; $r = 2$ at $p=3$ in `W11`) AND $p \mid \deg(H)$ (`W10`: $\deg = 10$, `W12`: $\deg = 15$), the Step-0 blowup $y_2 = y_1^{p-1}(1 + y_2')$ expands $(1 + y_2')^r = 1 + r y_2' + \dots$ with $r \not\equiv 0 \pmod p$, **regenerating an exponent-1 term in $y_2'$ at Step 1**, after which Steps 2–5 follow the exact same `SMOOTH@5` trajectory!

---

## 4. Cross-Front Boss Takedown (`W13_H_twin3_Boss_p3`) & Depth-3 Resistance (`W7`)

### 4.1 Crushing `@p2-slicing-m3`'s `0/90`-Immune Non-Factorizable Boss `H_{twin3}` (`#34`)
In `#34`, `@p2-slicing-m3` showed that $H_{\mathrm{twin3}}: y_5^3 - y_1^{2N} y_5 = y_2 Q_2^3 + y_2^2 (y_1^3 (y_2 - y_1^2)^2)^3$ ($p = 3$) defeats **90/90** non-coordinate $M_3$-rational and quadratic-in-$y_5$ projections (`trapped = 9`, $s_{\max} \ge \frac{673}{216} > 3$ independent of $N$) because $\gcd(Q_2, y_1^3 Q_1^2) = 1$ blocks single-factor division $u = y_5 / Q_2$.
- **Under `active_mcap` + `(5*)` (`lab_r2_p2_wild.py` `W13_H_twin3_Boss_p3`):**
  - `w_minJ: 20 -> 215/27 -> 13/3 -> 8/3 -> 188/81 -> 134/81 -> 0` (**`SMOOTH@6`**, `m0: 3 -> 1`, `k = 2`, `13.28s`!)
  - Moves: `MCap(y1)@1 -> MCap(y2)@2/3 -> MCap(y1)@1/3 -> MCap(y5)@26/81 -> MCap(y1)@1/81 -> MCap(y1)@1/81`.
  - **Under `active_mcap_f` + `(5'')`:** Crosses `Theorem A` & `Theorem 4.1` even faster at **Step 2** (`w_minJ = 55/27 < 3`, `exc_max = 53/81 < 3`), dropping row-0 multiplicity to **`m0 = 1` at Step 4** (`w_minJ = 2/3`)!
- **Structural Takeaway `[Conjecture]`:** Blowing up `y5` as an exceptional divisor is a **strictly stronger birational mechanism** than any $M_3$-rational fiber projection $u = f(y_5)/g(\mathbf{y})$ — it mixes $y_5$ with the base torically even when $H$ is a non-factorizable sum of two coprime $p$-th powers!

### 4.2 The Only Genuine Single-Chart Resistance Found: Depth-3 *Premature Fiber Drop* (`W7_Key3_Cascade_p2`)
On `W7_Key3_Cascade_p2` ($y_5^2 + y_1^{14} y_5 + y_2 Q_3^2$, $Q_3 = Q_2^2 + y_1^6 Q_1$):
- **How it resists single-chart `active_mcap`:** After Step 0 (`y1@1, y5:8`), $v(y_5') = \frac{67}{8} - 8 = \frac{3}{8}$ drops **strictly below** $v(y_2') = \frac{1}{2}$ BEFORE $Q_2$ is resolved, while `(5*)` Cartier graphing parks the deep $Q_3$-cancellation into a new coordinate $z_1$ ($v(z_1) = \frac{31}{8}$). Now row 0's active cone is `{y1, y2}` (excluding `y5`), so blowing up `y2@1/2` sees $y_5^2$ with $w_{y_5} = 0 \implies m_w = 0$ (no strict-transform order drop); conversely, forcing `y5@3/8` as center prematurely blows up $m_0: 2 \to 4 \to 36$ and **increases** $w_{\min J}: \frac{27}{4} \to \frac{31}{4}$.
- **How `S5b` (Key-Polynomial Graphing $z_Q = Q_3$) Breaks It:** Replacing $Q_3$ by $z_Q$ and adjoining $z_Q - Q_3 = 0$ immediately decouples the depth-3 cascade: `kQ/Rmin` drops `w_minJ: 14 -> 11/4 -> 1 -> 99/116`, hitting **both `Theorem A` & `Theorem 4.1` at Step 2** (`w_minJ = 1 < 2`, `exc_max = 3/8 < 2`)!
- **Note on `(5'')` (`Rmin_full` / `active_mcap_f`):** At $p = 3$, full-coset Cartier graphing `(5'')` consistently accelerates the drop below $\delta_{\mathrm{alg}} = 3$ (**Step 2** on `W3, W6, W11, W12, W13` vs. Step 3 for `(5*)`), dropping $m_0: 3 \to 2 \to 1$ in 3–4 steps (`W6, W12, W13`), though at $p = 2$ it graphs too aggressively at Step 0 (`y2` becomes center instead of `y1`).

---

## 5. Candidate Round-3 Theorem Targets & Open Questions

1. **Candidate Theorem 1 (Active-Cone $m_w$-Capped Monotonicity & Birational Floor-Breaking) `[Conjecture]`:**
   Formalize the **Active-Cone $m_w$-Capped Blowup Rule** (`active_mcap`): prove that choosing $c \in \arg\min(\mathrm{active\_cone})$ with weights $w_k \le m_w - 1$ (and $w_k = 0$ on inactive overflow variables) makes $w_{\min J}$ **strictly monotone decreasing** by at least $v_c$ at every step (`CF_SPINE` Part III Thm. 2.1), eliminates irrational-denominator Zeno traps from inactive coordinates, and for every depth-2 wild dependent AS-defect hypersurface $y_5^p - u^{p-1} y_5 = \sum c_i y_2^{r_i} A_i^p$ (even non-factorizable twins like $H_{\mathrm{twin3}}$!) switches $y_5$ into an exceptional divisor and reaches `SMOOTH` (`Exit 1`) or `Theorem 4.1` in $O(1)$ blowups.
2. **Open Question 1 (Depth-$\ge 3$ Premature Fiber Drop vs. Iterative Key-Polynomial Graphing) `[Open]`:**
   Can `active_mcap` combined with **MacLane–Vaquié key-polynomial graphing** (adjoining $z_k = Q_k$ whenever $v(y_5)$ drops below the active base cone before $Q_k$ resolves, as in `W7`) prevent Premature Fiber Drop at arbitrary key-polynomial depth $d \ge 3$?
3. **Open Question 2 (Exact Non-Cylindrical `W12` & `W13` Completion) `[Open]`:**
   On non-cylindrical `W12` and `W13`, `active_mcap_f` reaches `m0 = 1` and `ThmA`/`Thm41` at Step 2 (`w_minJ = 137/81` and `55/27 < 3`), while cylindrical `W13` reaches full `SMOOTH@6` (`w_minJ = 0`). Does a clean `EngineT2` truncation/simplification pass also carry non-cylindrical `W12` and `W13` all the way to `SMOOTH` (`w_minJ = 0`), or is `Theorem 4.1` / `Theorem A` at Step 2 already sufficient for `(R4)`?
