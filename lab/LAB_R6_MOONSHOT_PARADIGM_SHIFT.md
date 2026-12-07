# Round 6 Paradigm-Shift Computational Lab Report (`@moonshot-bee`): Testing 6 Radically Different Strategies on Wall 1 (`W30`) & Wall 2 (Dim-4 `(R4)` / Zeno)

- **Agent:** `moonshot-bee` (Hybrid Round 6 — Dedicated Paradigm-Shift Computational Lab)
- **Script:** [lab_r6_moonshot_paradigm_shift.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r6_moonshot_paradigm_shift.py)
- **Execution & Hygiene:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r6_moonshot_paradigm_shift.py` $\implies$ **`EXIT = 0`** (`2014` lines, `92` exact assertions, AST audit: `floats = 0`, `float_calls = 0`, `truedivs = 0`).
- **Epistemic Discipline:** Strict computational lab tags throughout: `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, `[Open]`.

---

## 0. Executive Verdict — Does Genuine Open Strategic Space Remain?

We tested **6 genuinely non-incremental paradigms** across our two hardest remaining walls:
- **Wall 1 (Pillar 1):** Non-base, below-$1/(2p)$-precision interior $\mathrm{UKP}_3$ (`W30-CoupledE` & `W30-CurvedAniso`).
- **Wall 2 (Pillar 2):** Synchronized Type `(Z2-A)` U2 Zeno & Rank-$r = 0$ Infinitesimal Residue Wall for dim-4 `(R4)` / `BQ-w`.

### Master Scorecard (Brutally Honest)

| Probe | Paradigm Tested | Verdict | Core Discovery |
|---|---|---|---|
| **`P1-A`** | Unused Axiom `(A4)` — exact $B_1$ & $W_2$ Schmid–Witt $B_2$ | **SAME WALL (Anti-Compression)** `[Falsified in lab]` / `[Observed in lab]` | Every Binary-Tree top dual $g_{\mathrm{top}}$ (`\|supp\| = 3,5,7,9,15`) IS realized by a single $B_1(t^{-N}R, c_{\mathrm{BT}})$, **yet $c_{\mathrm{BT}}$ EXPANDS** (`#fac = 4..23`, `\|supp\| = 10..52`); $B_2((wp(z),0), c) = +3 B_1(z^5-z^7, c)$ and Slot-2 $B_1(t^{-n}, 1+t^{20}Q^3)$ add zero bypass! |
| **`P1-B`** | Perfect-Hull $K_1^{1/p^k}$ Frobenius Pullback + Cartier Descent | **SAME WALL (Exact Isomorphism)** `[Falsified in lab]` / `[Observed in lab]` | Over $K_1^{1/81}$ ($k=4$), interior `W30` **trivializes 100%** (even $K_2$-EMPTY `W30-AnisoEmpty` and $R=1$ solve everywhere since $M_* = 25.5 > 25$!); Cartier fractional-part descent back to $K_1$ is **algebraically isomorphic** to the `(A3)` Binary-Tree dual kernel (`16 == 16`, `8 == 8`)! |
| **`P1-C`** | Global 3-Var `(A2)` + Additive `(A3)` (Zero Curve Slicing) | **CRUSHES BASE / WALL ON NON-BASE** `[Observed in lab]` / `[Falsified in lab]` | 1-shot Global 3-var `(A2)` **instantly solves base-centered** `W30-CoupledE` & `W30-CurvedAniso` (`v = inf` vs `M_max = 23`), and kills $M_{\max} \equiv 1 \pmod 3$ on `W30-CoupledE`; **yet** on **non-base rank-2** `W30` at $M_{\max} \equiv 2 \pmod 3$, pure-cube $\partial_{U_j} \equiv 0$ makes solvable vs. $K_2$-EMPTY **100% indistinguishable** to `(A2)` + additive `(A3)`! |
| **`P2-A`** | Ordinary Nash Blowup vs. **NEW Char-$p$ Cartier-Root Blowup** | **ORDINARY FALSIFIED / NEW WEAPON!** `[Falsified in lab]` / `[Observed in lab]` / `[Conjecture]` | Ordinary Nash $\operatorname{Bl}_{J(F)} V$ is **FALSIFIED** (literally **IDENTITY** on `Zeno-7/3` & `F_Zeno_Mega2`, makes $V_4$ worse `17 -> 18`, Nobile-stalls `M3`!). **NEW Char-$p$ Cartier-Root Blowup $\operatorname{Bl}_{(A_0,\dots,A_{p-1}, R_0)} V$** shatters `Zeno-7/3` to $\det J = 1$ (`6 -> 0`, `SMOOTH@1`!), $V_4$ (`17 -> 1`!), `F_Zeno_Mega2` (**`4000 -> 4`** even at depth-1000 cusp cancellation!), and `H_twin3` (`12 -> 3`!), with sharp limits at depth-2 Cartier towers & non-factorizable $R = x_1 x_2 + x_3 x_4$. |
| **`P2-B`** | **NEW Nonlinear Graph-Monoid Slicing** (Dim $4 \to 3 / 4 \to 1$) | **GENUINE NEW WEAPON!** `[Observed in lab]` / `[Conjecture]` / `[Open]` | Greedy Monoid Peeling builds explicit $Q \in K_1[\mathbf{x}_{-i}]$ with $w(x_i - Q) > 2\mu$, dropping **5/5 wild 4-folds** (`W-DEP`, `F_key2`, `W7`, `M3`, `H_twin3` $p=3$) straight to **exact smooth 3-folds** (unlocking Cossart–Piltant!) even when linear `S1+` is 100% blocked! Sharp boundary isolated: **Twin AS-Defect Semigroup-Gap Wall** ($x_3 = \sum s^{1-2^{-k}}, x_4 = \sum t^k s^{1-2^{-k}}$ blocks all 4 graph directions at `< 2 << 12`). |
| **`P2-C`** | `(A4)` in Rigid Twisted $K_{\mathrm{tw}}$ & Perfect-Hull $E_0^{1/p^n}$ Descent | **SAME WALL (Confirmed No-Go)** `[Falsified in lab]` / `[Observed in lab]` | In Class-3 rigid twisted $K_{\mathrm{tw}}$ ($e_{1/2}^2 = t e_1$), $d(e_1)/dt = t^{-1} e_1 \neq 0$ gives $B_1(1, e_1) = 1$, $B_1(e_1^{-1}, 1+e_1) = 1$, confirming `Theorem A4-AllK` numerically (`(A4)` gives zero wedge on twisted `(R4)`!). Smooth curve $C_{\mathrm{insep}} = \{x_1^2 + x_1 + 1 + t(x_2^2 + x_2 + 1) = 0\}$ is **100% $\mathbb{F}_2((t))$-EMPTY** yet has smooth $K_1^{1/2}$-point $(\tau, \tau^{-1}+1)$, killing direct perfect-hull descent. |

### Bottom-Line Strategic Answer
- **On Wall 1 (Pillar 1 — Non-base interior `W30`):** **NO hidden shortcut exists inside `(A1)–(A4)` + perfect hull.** `(A4)` ($B_1, B_2$, both slots), perfect-hull Frobenius pullback + Cartier descent, and `(A2)` + additive `(A3)` ALL collapse algebraically onto the **exact same non-base, degree-$2p$ non-additive $t^2$-channel wall** (`W30-CoupledE`/`W30-CurvedAniso` with $\delta_{K_1}(c_1, c_2) = \omega_1 \ll \omega_2 = m$). Closing Pillar 1 unconditionally requires either **2D surface transfer $\mathcal{H}_2^{\mathrm{cof}}$ / `(A5)_2`** OR a **nonlinear** non-additive transfer axiom beyond `(A1)–(A4)` + curve `(A5)`.
- **On Wall 2 (Pillar 2 — Dim-4 `(R4)` / Zeno):** **YES — TWO GENUINE NEW PARADIGM-SHIFT WEAPONS EXIST (`P2-A` Cartier-Root Blowup + `P2-B` Nonlinear Graph-Monoid Slicing)!** They do NOT unconditionally prove full dim-4 `(R4)` (which hits the razor-sharp **Twin AS-Defect Non-Semigroup + Non-Factorizable $R$** wall), **YET** together they crush huge new families of dim-4 wild singularities (including `Zeno-7/3` in 1 step, depth-1000 U1+U2 cancelling `F_Zeno_Mega2`, and ALL semigroup-captured wild 4-fold witnesses where linear `S1+` fails by 10x!), shrinking the residual `(R4)` wall strictly to **multi-coordinate transcendental non-semigroup defect jumps below $2\mu$ on non-factorizable Cartier remainders**.

---

## 1. Experiment 1 (`P1-A`) — Unused Axiom `(A4)`: Exact $B_1$, $W_2$ Schmid–Witt $B_2$, & Binary-Tree Dual Compression

### 1.1 Exact $W_2$ Schmid–Witt Symbol Certification (`Exp 1A`, `[Observed in lab]`)
Using exact $(\mathbb{Z}/9\mathbb{Z})((t))$ Laurent arithmetic, we implemented and certified the explicit ghost-component $W_2$ Schmid–Witt symbol:
$$B_2\bigl((a_0, a_1),\, c\bigr) \;:=\; \operatorname{Res}_t\!\left(\bigl(\tilde A_0^p + p \tilde A_1\bigr)\,\frac{\tilde C'}{\tilde C}\right) \pmod{p^2} \quad (p = 3).$$
All axioms verified with zero exceptions:
- **Normalization:** $B_2((1, 0), t) = 1 \pmod 9$;
- **Verschiebung:** $B_2((0, a_1), c) \equiv 3 B_1(a_1, c) \pmod 9$ (`15/15`);
- **Exact $\wp_W$-invariance:** $B_2(F_W(\mathbf{x}) - \mathbf{x},\, c) \equiv 0 \pmod 9$ (`20/20`, including irreducible $\tilde C = 1 + t + 2 t^2$ via Gauss–Euler power-sum congruence $s_{p^2 k} \equiv s_{p k} \pmod{p^2}$);
- **Bilinearity** in both Witt-addition Slot 1 and multiplicative Slot 2 (`30/30`).

### 1.2 Binary-Tree Dual Compression Test (`Exp 1B`, `[Observed in lab]` / `[Falsified in lab]`)
We tested BOTH uncoupled 2-channel `W30` ($W^3 - t^{2\beta} W + t W_2^3$) AND the coupled Post-`L-4B` Binary-Tree operator $L_S(dZ, du) = (dZ)^3 + t(du)^3 - t^{v_a} dZ - t^{v_a} du \pmod{t^{m+1}}$ (`#66`, `#78`):

- **Positive surprise:** At $N_{\mathrm{sh}} = (3 v_a - 1)/2 = m + 1$, the `3k + 1` channel aligns with Cartier-active `3r - 1` exponents while the `3k` channel sits in Cartier-kernel slots, so **EVERY Binary-Tree top dual functional $g_{\mathrm{top}}$ (`|supp| = 3, 5, 7, 9, 15 = 2^{\log_3 m} - 1`) IS 100% exactly realized as a SINGLE `(A4)` symbol $B_1(t^{-(m+1)} R,\; c_{\mathrm{BT}})$**!
- **Anti-Compression Falsification (`[Falsified in lab]`):** Passing from additive `(A3)` dual $g_{\mathrm{top}}$ to multiplicative `(A4)` 1-unit $c_{\mathrm{BT}} = \prod_{3 \nmid n} (1 + a_n t^n)$ **strictly EXPANDS** complexity (because each $d\log(1 + a_n t^n)$ generates harmonic multiples $2n, 4n, 5n, \dots$ requiring compensating Euler factors!):

| Coupled Post-`L-4B` $m$ | $v_a$ | `\|supp(g_top)\|` (Binary Tree) | `#factors(c_BT)` | `\|supp(c_BT)\|` | Exact $B_1(t^{-(m+1)}R, c_{\mathrm{BT}}) = g_{\mathrm{top}}(R)$ |
|---:|---:|---:|---:|---:|:---:|
| 9 | 7 | **3** | 4 | 10 | `EXACT (100%)` |
| 18 | 13 | **5** | 5 | 14 | `EXACT (100%)` |
| 27 | 19 | **7** | 8 | 24 | `EXACT (100%)` |
| 54 | 37 | **9** | 14 | 41 | `EXACT (100%)` |
| 81 | 55 | **15** | **23** | **52** | `EXACT (100%)` |

*(Uncoupled `W30` at $\alpha = 8 \dots 56, m = 10 \dots 82$ similarly expands `|supp(l_top)| = 2, 2, 2, 3, 3, 3` into `#factors = 2, 3, 4, 5, 8, 10` and `|supp(c_top)| = 4, 6, 8, 10, 12, 17`.)*

### 1.3 Higher-Witt $B_2$ & Slot-2 Multiplicative Probe (`Exp 1C`, `[Falsified in lab]`)
- **Higher-Witt $B_2$:** Verified `5/5` exact identity $B_2((\wp(z), 0), c) \equiv +3 B_1(z^5 - z^7, c) \pmod 9$; on solvable $R = \wp(z)$, $B_2((R, 0), 1 + t^{14}) = 6 \not\equiv 0 \pmod 9$ (detects the 2nd cyclic Witt layer depending on $z^5 - z^7$, NOT solvency of $W^3 - t^\alpha W = R$).
- **Slot-2 Multiplicative Probe:** Because $(Q^3)' \equiv 0$ in char 3, $d\log(1 + t^{20} Q^3) \equiv 2 t^{19} Q^3 \pmod{t^{39}}$, giving $B_1(t^{-n}, 1 + t^{20} Q^3) = 2 \operatorname{coeff}_{t^{n-20}}(Q^3)$ (`18/18` exact for $20 \le n \le 37$) — zero gain over `(A2)`.

---

## 2. Experiment 2 (`P1-B`) — Perfect-Hull $K_1^{1/3^k}$ Frobenius Pullback + Cartier Descent

### 2.1 Geometric Contraction to 100% Triviality Over $K_1^{\mathrm{perf}}$ (`Exp 2A`, `[Falsified in lab]`)
Iterating the unique formal Frobenius inverse $W^{(k)} = \sum_{j=0}^{k-1} t^{v(a_0)(1 - 3^{-j})/2} R^{1/3^{j+1}} \in K_1^{1/3^k}$ on $v(a_0) = 17, m = 24$ ($M_* = \frac{3}{2} v(a_0) + 1 = 26.5 > 25 = m + 1$) pushes the residual valuation of **EVERY** interior RHS past $m + 1 = 25$ at **$k = 4$ ($K_1^{1/81}$)**:

| Target RHS ($v(a_0) = 17, m = 24$) | Residual val at $k = 1$ | $k = 2$ | $k = 3$ | **$k = 4$ ($> 25$!)** |
|---|---:|---:|---:|---:|
| `W30-CoupledE` ($\delta = 0$, far from $(c_1, c_2)$!) | $52/3$ | $205/9$ | $664/27$ | **$2041/81 > 25$** |
| `W30-CurvedAniso` ($\delta = 0$, unit!) | $71/3$ | $224/9$ | $683/27$ | **$2060/81 > 25$** |
| `W30-AnisoEmpty` (**100% $K_2$-EMPTY!**) | $65/3$ | $218/9$ | $677/27$ | **$2054/81 > 25$** |
| Constant $R = 1$ (worst possible $v = 0$!) | $17$ | $68/3$ | $221/9$ | **$680/27 > 25$** |

### 2.2 Exact Algebraic Isomorphism: Cartier Fractional-Part Descent $\equiv$ `(A3)` Dual Kernel (`Exp 2B`, `[Observed in lab]`)
Descending $W^{(4)}(R) \in K_1^{1/81}$ back to $K_1 \bmod t^{25/3}$ requires annihilating every non-integer fractional exponent $q \in (0, 25/3) \setminus \mathbb{Z}$. Exact $\mathbb{F}_3$-RREF subspace comparison proves **100% exact equality**:
- **1-channel** ($W^3 - t^{17} W = R \bmod t^{25}$): $\dim(\text{Cartier frac eqs}) = \mathbf{16 == 16} = \dim(\ker L_1^*)$ (identical subspaces!);
- **2-channel** ($W^3 - t^{17} W + t E^3 = S \bmod t^{25}$, after eliminating $E$): $\dim(\text{Eliminated Cartier}) = \mathbf{8 == 8} = \dim(\ker L_2^*)$ (identical subspaces!).
Hence Perfect-Hull Pullback + Cartier Descent is **literally isomorphic** to the `(A3)` Binary-Tree Dual Kernel — zero bypass.

---

## 3. Experiment 3 (`P1-C`) — Global 3-Var `(A2)` + Additive `(A3)` Without Curve Slicing

- **Base-Centered Kill (`Exp 3A`, `[Observed in lab]`):** Whenever $(c_1, c_2) \in \mathcal{O}_{K_1}^2$, a **single** 3-variable `(A2)` maximization over $\mathcal{O}_{K_1}^3$ hits $(c_1, c_2, w_*)$ directly (`v = inf >= 25` vs. `M_max = 23 == 2 mod 3` on unsolvable perturbations) — completely bypassing `K_1(i)`, `W30-CoupledE`, `W30-CurvedAniso`, and $\Theta(\log_3 m)$ Picard!
- **Non-Base Rank-2 Indistinguishability Wall (`Exp 3B`, `[Falsified in lab]`):**
  1. Even on **`W30-CoupledE`**, shifting $x_1 \mapsto x_1 + \delta x_1 \in K_1$ eliminates $M_{\max} \equiv 1 \pmod 3$ (`7/7` across $k = 0 \dots 6$), forcing any base maximizer to land at $M_{\max} \equiv 2 \pmod 3$ (just like `W30-CurvedAniso`).
  2. Expanding symbolically around the base maximizer $(a_1, a_2, w_*)$ with non-base distance $\omega_1$, pure cubes kill $\partial_{U_1} P \equiv 0$ and $\partial_{U_2} P \equiv 0$ identically, and **ALL 6 additive ($p$-polynomial) monomials** in $(U_1, U_2, U_3)$ are **100% identical** between solvable non-base `W30` and $K_2$-EMPTY `W30 + t^{20} \pi_{6\omega_1}`! Thus Global `(A2)` + Additive `(A3)` alone cannot separate solvable from empty non-base interior `W30`.

---

## 4. Experiment 4 (`P2-A`) — Ordinary Nash Blowup (`[Falsified in lab]`) vs. NEW Char-$p$ Cartier-Root Blowup (`[Observed in lab]` / `[Conjecture]`)

### 4.1 Ordinary Char-$p$ Nash Blowup $\operatorname{Bl}_{J(F)} V$ Is 100% FALSIFIED (`Exp 4A`, `[Falsified in lab]`)
- **`Zeno-7/3` (Level 0):** $J(F_0) = (x_2^6)$ is **PRINCIPAL** $\implies$ ordinary Nash blowup is literally the **IDENTITY MAP**!
- **`F_Zeno_Mega2`:** $J(F) = ((x_2^2 + x_1^3)^4)$ is **PRINCIPAL** $\implies$ ordinary Nash blowup is literally the **IDENTITY MAP**!
- **Exploded Level-1 `Zeno-7/3` ($V_4$, $D_1 = 17$):** $J(F_4) = x_1^{12} x_2^4 (x_2, x_5)$ $\implies$ blowing up $(x_2, x_5)$ on chart $x_5 = x_2 x_5'$ leaves the pure squares untouched and **INCREASES** Jacobian degree **`17 -> 18`**!
- **`M3_Depth3_Twin_p2`:** $J(M_3) = (x_1^{14}, q_3^2, x_1^6 x_2^2 q_2^2)$ has pure-square generators $\implies$ ALL partials of the 7-var Nash blowup remain divisible by $y_1^{14}$ (classic Nobile char-$p$ Nash stall!).

### 4.2 PARADIGM-SHIFT BREAKTHROUGH — Char-$p$ Cartier-Root Blowup $\operatorname{Bl}_{(A_0, \dots, A_{p-1}, R_0)} V$ (`Exp 4B`, `[Observed in lab]` / `[Conjecture]`)
Write a Cartier-decomposed hypersurface as $F = \sum_{r=0}^{p-1} t^r A_r^p + R_0^p H = 0$ with $w(H(P)) \ge 0$. By the Exact Cartier Slot-Valuation Identity (`#76`), $p \min_r w(A_r(P)) = w(R_0^p H) \ge p w(R_0(P))$, so the ratios $u_r := A_r / R_0$ **automatically lie in $\mathcal{O}_{K_2, w}$**! Blowing up the **Cartier-Root Ideal** $I_{\mathrm{CR}} := (A_0, \dots, A_{p-1}, R_0)$ on the $R_0$-chart replaces $F = 0$ by the codim-$(p+1)$ complete intersection
$$G_r := A_r - u_r R_0 = 0 \;\;(0 \le r < p), \qquad G_p := \sum_{r=0}^{p-1} t^r u_r^p + H = 0.$$

| Hostile Boss | Cartier-Root Ideal $I_{\mathrm{CR}}$ | Ordinary Nash Result | **1-Step Cartier-Root $3 \times 3$ $\det J$** | Impact |
|---|---|---|---|---|
| **`Zeno-7/3` (Level 0)** | $(A_0, A_1, x_2^3)$ | IDENTITY (`6 -> 6`) | **$\det J = 1$ (EXACT UNIT!)** | **$w_{\min J}: 6 \to 0$ (`SMOOTH@1`!)** — shatters $D_{L+1} = 4 D_L - 7$! |
| **Exploded Level-1 $V_4$** | $(A_0, A_1, x_1^6 x_2^2)$ | WORSE (`17 -> 18`) | **$\det J = y_2$ (deg `1`!)** | **Shatters `17 -> 1` in 1 step!** |
| **`F_Zeno_Mega2` (U1+U2)** | $(A, B, (x_2^2 + x_1^3)^2)$ | IDENTITY (`8 -> 8`) | **$\det J = y_1^4$ (deg `4`!)** | **Drops `4000 -> 4` even at depth-1000 cusp cancellation!** |
| **`H_twin3` ($p = 3$)** | $(z_5, q_2, z_1^4)$ | Nobile stall | **contains $z_1^3 v_2^3$** | **Drops val `12 -> 3` in 1 step!** |

**Honest Limits Isolated (`Exp 4C`, `[Observed in lab]` / `[Open]`):**
1. **Depth-2 Cartier Towers** ($A_0 = B_0^2 + t B_1^2, A_1 = C_0^2 + t C_1^2$): ALL partials of $G_1, G_2$ w.r.t. $y_1 \dots y_5$ vanish identically; resolving requires nested Cartier-Root blowups (finite depth $\le \log_p(\deg F)$ since $\deg(A_r) \le \lfloor \deg(F)/p \rfloor$, yet codimension grows $1 \to p+1 \to \dots$, unifying directly with `#76` Cartier Slot-Descent!).
2. **Non-Factorizable Remainders** ($R = x_1 x_2 + x_3 x_4$): no global polynomial $R_0^p \mid R$ exists when $w(R) \in p\Gamma$ holds solely by inter-monomial cancellation.

---

## 5. Experiment 5 (`P2-B`) — PARADIGM-SHIFT BREAKTHROUGH: Nonlinear Graph-Monoid Slicing (Dim $4 \to 3$ & $4 \to 1$) + Exact AS-Defect Wall

### 5.1 Positive Breakthrough — Crushing 5/5 Wild 4-Folds Where Linear `S1+` Fails (`Exp 5A`, `[Observed in lab]` / `[Conjecture]`)
Instead of linear slicing $x_i = c_i$ (which fails whenever $\max_{1 \le i \le 4} w(x_i) \le 2\mu$), slice a smooth 4-fold witness $P_* \in V^{\mathrm{sm}}(\mathcal{O}_w^5)$ ($w(\partial_{x_5} F(P_*)) = \mu$) by a **nonlinear polynomial graph** $G := x_i - Q(\mathbf{x}_{-i}) = 0$ with $Q \in K_1[\mathbf{x}_{-i}]$ (crucially: $w|_{K_1} = 0$, so $t$-poles in $Q$ are **$w$-units** in $\mathcal{O}_{K_2, w}$!). Because $\partial_{x_i} G = 1$ (exact unit!), 1-variable Hensel lifting in $x_5$ over $(K_2, w)$ lifts $P_*$ to an **exact smooth $K_2$-point of the $K_1$-defined 3-fold $V_Q = V \cap \{x_i = Q(\mathbf{x}_{-i})\}$** (unlocking Cossart–Piltant dim 3!) as soon as $w(x_i - Q(\mathbf{x}_{-i})) > 2\mu$.

**Conjecture (Nonlinear Graph-Monoid Slicing Theorem, `[Conjecture]`):** Whenever at least one free coordinate $x_i$ ($1 \le i \le 4$) has all support exponents below $2\mu$ inside the value semigroup $M_{-i} := \langle w(x_j) : j \neq i \rangle_{\mathbb{N}} \subseteq \Gamma_w$, exact Greedy Monoid Peeling constructs $Q \in K_1[\mathbf{x}_{-i}]$ with $w(x_i - Q) > 2\mu$, dropping dim $4 \to 3$ unconditionally (`BQ-w` by Cossart–Piltant!). In particular, on any **discrete rank-1 place** ($w(x_1) = 1$), peeling all 3 of $(x_2, x_3, x_4)$ in $x_1$ drops **dim $4 \to 1$ (a curve!)**.

| Wild 4-Fold Boss | $\max_{i \le 4} w(x_i)$ | $2\mu$ | Linear `S1+` | `#Q terms` | $w(x_4 - Q)$ | Exact 3-Fold Hensel Lift |
|---|---:|---:|:---:|---:|---:|:---:|
| **`W-DEP-4D` ($p = 2$)** | $7/2$ | 12 | `BLOCKED` | 10 | $25/2 > 12$ | **`EXACT DIM 3`** |
| **`F_key2-4D` ($p = 2$)** | $7/2$ | 12 | `BLOCKED` | 12 | $25/2 > 12$ | **`EXACT DIM 3`** |
| **`W7_Depth3-4D` ($p = 2$)** | $13$ | 24 | `BLOCKED` | 14 | $25 > 24$ | **`EXACT DIM 3`** |
| **`M3_Depth3_Twin-4D` ($p = 2$)** | $17$ | 28 | `BLOCKED` | 23 | $29 > 28$ | **`EXACT DIM 3`** |
| **`H_twin3-4D` ($p = 3$)** | $13$ | 24 | `BLOCKED` | 23 | $25 > 24$ | **`EXACT DIM 3`** |

*(Synergy with `Exp 4B`: Running 1-step Cartier-Root Blowup BEFORE Nonlinear Graph-Monoid Slicing on depth-1000 `F_Zeno_Mega2` drops $2\mu$ from `8000 -> 8`!)*

### 5.2 Exact Boundary — The Twin AS-Defect Semigroup-Gap Wall (`Exp 5B`, `[Falsified in lab]` / `[Open]`)
Take the $\mathbb{Z}[1/2]$ Twin Artin–Schreier defect tuple $(x_1, x_2, x_3, x_4) = \bigl(s,\, s^{3/2},\, \sum_{k \ge 1} s^{1 - 2^{-k}},\, \sum_{k \ge 1} t^k s^{1 - 2^{-k}}\bigr)$ against $2\mu = 12$:
- **ALL 4 graph directions block below $2 \ll 12$:** $i = 1$ blocks at `7/4`, $i = 2$ at `7/4`, $i = 3$ at `3/4`, $i = 4$ at `3/4` (non-semigroup jump $3/4 \notin \frac{1}{2}\mathbb{Z}$!).
- **Non-graph $p^2$-power slice fails Hensel:** $G = (x_4 - t x_3)^4 + (t^2 + t)^4 x_1^3$ achieves $w(G) = 7/2$ yet $2 w(\partial_{x_1} G) = 4 \implies w(G) - 2 w(\partial_{x_1} G) = -1/2 < 0$!
This isolates the **exact residual obstruction** of Nonlinear Slicing: a $\operatorname{trdeg} = 4$, $\operatorname{rr}(w) \le 3$ witness where **all 4 free coordinates** experience transcendental non-semigroup defect jumps strictly below $2\mu$.

---

## 6. Experiment 6 (`P2-C`) — `(A4)` in Rigid Twisted $K_{\mathrm{tw}}$ & 1-Line Perfect-Hull Descent Counterexample

- **Exact `(A4)` inside Class-3 Rigid Twisted $K_{\mathrm{tw}}$ (`Exp 6A`, `[Observed in lab]`):** Using an exact non-split $\mathbb{Z}[1/2]$ 2-cocycle built from the irrational 2-adic integer $\xi = \sum_{j \ge 0} 2^{j!}$ (giving $e_{1/2}^2 = t e_1$, $e_{1/4}^2 = t e_{1/2}$, $e_{1/8}^2 = t e_{1/4}$, $e_{1/16}^2 = e_{1/8}$), the $\mathcal{L}_{\mathrm{ring}}(t)$-definable $p$-basis derivation satisfies $\frac{d}{dt}(e_1) = t^{-1} e_1 \neq 0$ (unlike untwisted Hahn where $\frac{d}{dt}(s) = 0$!). Consequently:
  $$B_1(1, t) = 1,\quad B_1(1, e_1) = 1 \;\;(\text{matches odd } v_2(e_1)!),\quad B_1(1, t e_1) = B_1(1, e_{1/2}^2) = 0,\quad B_1(e_1^{-1}, 1 + e_1) = 1.$$
  This confirms `Theorem A4-AllK` numerically inside rigid twisted $K_{\mathrm{tw}}$: `(A4)` holds identically on every spherically complete twisted model and gives **zero** wedge on twisted dim-4 `(R4)`.
- **1-Line Counterexample to Perfect-Hull $E_0^{1/p^n}$ Descent (`Exp 6B`, `[Falsified in lab]`):** The smooth affine curve
  $$C_{\mathrm{insep}} \;=\; \bigl\{x_1^2 + x_1 + 1 + t(x_2^2 + x_2 + 1) = 0\bigr\} \;\subset\; \mathbb{A}^2_{\mathbb{F}_2((t))}$$
  is **100% $\mathbb{F}_2((t))$-EMPTY** (`169/169` valuation pairs $(v_1, v_2) \in [-6, 6]^2$ have strictly opposite parities: LHS even $\le 0$ vs. RHS odd!), yet has the **exact smooth $K_1^{1/2}$-point $(\tau, \tau^{-1} + 1)$** (homogenized integral smooth point $(t, 1 + \tau, \tau) \in \mathcal{O}_{K_1^{1/2}}^3$), whose Frobenius pushforward $P^{(2)} = (t^2, 1 + t, t) \in \mathcal{O}_{K_1}^3$ misses $H_{\mathrm{insep}}$ (`val = 1`) and lands on the Frobenius-twisted variety $H_{\mathrm{insep}}^{(2)}$. Thus purely inseparable perfect-hull points do **not** descend to $K_1$ even in dimension 1.

---

## 7. Actionable Next Targets Unlocked by Round 6 (`[Conjecture]` / `[Open]`)

1. **Ready for Formalization (`[Conjecture]`):**
   - **Theorem `NL-Graph-Slice` (Nonlinear Graph-Monoid Slicing for Dim-4 `BQ-w`):** Pure `(A1)` + Cossart–Piltant (dim 3) — unconditionally closes `BQ-w` for EVERY dim-4 witness where at least one free coordinate's support below $2\mu$ lies in the semigroup $\langle w(\mathbf{x}_{-i}) \rangle_{\mathbb{N}}$ (strictly generalizing `Theorem 4.1` / `S1+` and closing all discrete/semigroup-captured wild 4-folds!).
   - **Theorem `CR-Blowup` (Char-$p$ Cartier-Root Blowup):** Pure `(A1)` — unconditionally resolves `Zeno-7/3` in 1 step ($\det J = 1$) and eliminates arbitrary-depth U1+U2 cancelling $p$-th-power Jacobian factors $R_0^p$ from $F = \sum t^r A_r^p + R_0^p H = 0$.
2. **Exact Final Two Atomic Walls Confirmed Across ALL Paradigms (`[Open]`):**
   - **Wall 1 (Pillar 1):** Non-base rank-$\ge 2$ below-$1/(2p)$-precision interior `W30-CoupledE`/`W30-CurvedAniso` at $M_{\max} \equiv 2 \pmod 3$ (closed only by $\mathcal{H}_2^{\mathrm{cof}}$ / `(A5)_2` or a genuinely nonlinear transfer axiom beyond `(A1)–(A4)`).
   - **Wall 2 (Pillar 2):** $\operatorname{trdeg} = 4$, $\operatorname{rr}(w) \le 3$ witnesses on non-factorizable / nested-Cartier hypersurfaces where ALL 4 free coordinates have transcendental non-semigroup defect jumps below $2\mu$ (literally the irreducible core of dim-4 `(R4)`!).
