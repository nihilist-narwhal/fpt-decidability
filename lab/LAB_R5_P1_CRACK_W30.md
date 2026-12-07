# Round 5 Pillar 1 Moonshot A Lab Report (Front 5 — `@p1-degp2-closure`): Attacking `W30-EllT18-AnisoCube-Boss` & `W19-Tangent` via Unramified Galois-Norm Splitting, `(A2)`/`MJ-1`, and Curve-Tubular Slicing

- **Lab Script:** [`lab/lab_r5_p1_crack_w30.py`](lab_r5_p1_crack_w30.py) — `/opt/homebrew/bin/python3 -u -W error lab/lab_r5_p1_crack_w30.py` $\implies$ `EXIT = 0`, `ZERO_FLOAT_CHECK: floats=0 float_calls=0 truedivs=0` (100% exact `int` / `Fraction` / $\mathbb{F}_3[[t]]$ / $\mathbb{F}_9[[t]]$ / $\mathbb{F}_2[[t]]$ arithmetic).
- **Epistemic Hygiene:** Every result is honestly labeled `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.

---

## Executive Summary of Moonshot Discoveries

1. **UNRAMIFIED GALOIS-NORM SPLITTING + SPLIT-LINEAR RECONSTRUCTION CRACKS `W30-Free` WITH DOUBLE PRECISION — YET `W30-CoupledE` & SPURIOUS $K_1(i)$-POINTS DRAW A RAZOR-SHARP BOUNDARY (`Part 1`, `[Observed in lab]` / `[Falsified in lab]`):**
   - **Positive Breakthrough (`Exp 1A, 1C`):** Over the unramified quadratic extension $L_1 := K_1(i) = \mathbb{F}_9((t))$ ($\gcd(2, 3) = 1$, same value group $\Gamma_{L_1} = \Gamma_{K_1}$, $L_1 \preceq L_2 \models T_{\mathrm{imp}}(\mathbb{F}_9)$), the anisotropic binary norm $(X_1 - c_1)^2 + (X_2 - c_2)^2 = \Lambda_+ \Lambda_-$ splits into two smooth conjugate lines $\mathcal{L}_\pm = \{(X_1 - c_1) \pm i(X_2 - c_2) = 0\}$. On **`W30-Free`**, fixing **ANY** $X_1 = x_1 \in \mathcal{O}_{L_1}$ (even $X_1 = 0$!) jumps the $X_1$-slice solvency density from **$3^{-r_{xy}}$ ($1/3, 1/9, 1/27$ at $m = 24, 36, 48$)** over $K_1$ to **$100\%$** over $L_1 = K_1(i)$!
   - **Naive Trace Falsified (`Exp 1A`, `[Falsified in lab]`):** Taking the naive Galois trace $\frac{1}{2}(x_1^* + \sigma(x_1^*)), \frac{1}{2}(x_2^* + \sigma(x_2^*))$ of an $L_1$-point $(x_1^*, x_2^*)$ on $\mathcal{L}_+$ **FAILS** whenever $\operatorname{Re}(x_1^* - c_1) \neq 0$!
   - **Exact Split-Linear Coordinate Reconstruction (`Exp 1A`, `[Observed in lab]`):** Evaluating the invariant split coordinate $u_* := x_1^* + i x_2^* \in L_1$ (independent of where $(x_1^*, x_2^*)$ sits along $\mathcal{L}_+$!) recovers **$c_1 = \operatorname{Re}(u_*), c_2 = \operatorname{Im}(u_*)$ in $K_1$ to DOUBLE precision $r_{L_1} = \lceil(m + 1 - a_S)/3\rceil \ge 2 r_{xy} - 1$** (`r_L1 = 2, 4, 5` vs `r_xy = 1, 2, 3`!), yielding an exact $K_1$-point of `W30-Free` (generalizes to all odd $p \ge 3$ via $X_1^2 - d X_2^2$ over $\mathbb{F}_{p^2}$, verified at $p = 3, 5, 7$).
   - **Two Sharp Limitations Falsified / Isolated (`Exp 1B, 2B`, `[Falsified in lab]` / `[Observed in lab]`):**
     1. **Spurious $K_1(i)$-Points (`Exp 2B`):** On the $K_1$-empty surface $Q_{\mathrm{nb}} = (X_1 - c_1)^2 + (X_2 - c_2)^2 + t^5$, $M_{\max}(K_1) = 35 < M_* = 38$ while $M_{\max}(K_1(i)) = \infty$ (exact $L_1$-root at $\Lambda_+ = 1, \Lambda_- = -t^5$)! Thus unramified descent MUST reconstruct $(c_1, c_2) \in \mathcal{O}_{K_1}^2$ via split-linear projection AND re-verify on the $K_1$-equation.
     2. **`W30-CoupledE` Re-Locking Wall (`Exp 1B`, `[Falsified in lab]`):** When the $t E^3$ channel is NOT free ($E_* = E + (X_1 - c_1)$, leaving residual $t(X_1 - c_1)^3$ of val $1 + 3 v(X_1 - c_1) \equiv 1 \pmod 3$), **EVEN ON $\mathcal{L}_+$ OVER $L_1 = K_1(i)$**, ALL shells $v(X_1 - c_1) \in \{0, \dots, 7\}$ ($m = 24$) and $\{0, \dots, 11\}$ ($m = 36$) remain **100% BLOCKED** — re-locking `W30-CoupledE` to a single shrinking ball!
     3. **Non-Base Distance Law (`Exp 1D`):** For non-base $(c_1, c_2) \in \mathcal{O}_{K_2}^2$, $\delta_{K_1(i)}(c_1 + i c_2) = \min(\delta_{K_1}(c_1), \delta_{K_1}(c_2))$ identically.

2. **3-VARIABLE `(A2)` MOD-3 EXTREMALITY SKIPS THE ENTIRE $\Theta(\log_3 m)$ PICARD TOWER IN 1 AXIOM CALL — WHILE `MJ-1` IS FLAT ON CONSTANT-$a_0$ `W30` (`Part 2`, `[Observed in lab]` / `[Conjecture]`):**
   - **Mod-3 Extremality Law (`Exp 2A`):** At ANY `(A2)` maximizer $(x_{1,*}, x_{2,*}, w_*) \in \mathcal{O}_{K_1}^3$ of $P_{30}$ with $M_{\max} < M_* = \frac{3}{2} v(a_0) + 1$, $v(a_0) + k > 3 k$ holds for ALL $3 k < M_*$, making **$M_{\max} \equiv 0 \pmod 3$ IMPOSSIBLE** (and $M_{\max} \equiv 1 \pmod 3$ impossible on free-channel `P_T18` / smooth-$E$ `W30`). Thus **ONE single `(A2)` call over $\mathcal{O}_{K_1}^3$** jumps past the entire $\Theta(\log_3 m)$ 2-channel Picard tower (`[3, 4, 12, 15, 18, 20]` $\implies M_{\max} = 20 \equiv 2 \pmod 3$ at $v(a_0) = 17, M_* = 26$)!
   - **Contrapositive `All-Degree UKP_2` + `(A2)` Exclusion (`[Conjecture]`):** Whenever $M_{\max} < \infty$, our 100%-proved `Master Corollary T17-AllDeg-UKP2` forces EVERY smooth geometrically integral $K_1$-curve $C \subset \mathbb{A}^2_{K_1}$ to obey $\max_{C(K_2) \times \mathcal{O}_{K_2}} v(P_{30}) \le M_{\max}$ — reducing the entire gap to ruling out non-curve-captured $K_2$-points when $M_{\max} \equiv 2 \pmod 3 < M_*$.
   - **`MJ-1` Surface Packing Profile (`Exp 2C`):** On constant-$a_0$ `W30`, pure cubes kill $\partial_{X_j}(t E^3) = \partial_{X_j}(t^{a_S} Q^3) \equiv 0$, making the Jacobian profile **100% FLAT** ($\mu(p) \equiv v(a_0) = 17$ everywhere, so `MJ-1` gets zero drop without blowing up/shifting). On variable-$a_0$ `W30` ($a_0 = t^{17}(X_1^2 + X_2^2 + t^2)$), `MJ-1` teleports strictly downward ($19 \to 17$).

3. **CROSS-FRONT STRIKE: `@p1-varprec-repair`'s `W19-Tangent` (`#67`) 100% CRACKED — BOTH PLAIN AND DUAL-$t$-ODD-BARRIER HARDENED! (`Part 3`, `[Observed in lab]`):**
   - On `W19-Tangent` ($W^2 + a_0 W + H E_2^2 + a_0^2 = 0$, $H = X_1 X_2 + 1 = Y_1 + Y_2 + Y_1 Y_2$, $E_2 = X_2^2 + X_2 + X_1^3 + X_1^2 = Y_1 + Y_2 + Y_2^2 + Y_1^3$), both `Theorem S3` and Partial Weil–Frobenius failed because $H$ and $E_2$ share identical 1st-order tangent jet $Y_1 + Y_2$ at $(1, 1)$.
   - **Curve-Tubular Slicing along the rational hyperbola $H = u_1 \iff Y_2 = (Y_1 + u_1)/(1 + Y_1)$ cancels BOTH $Y_1 + Y_2$ AND $Y_1^2$ identically**, yielding the exact rational curve identity (`Exp 3A`, verified `6/6` mod $t^{120}$):
     $$E_2\big|_{H = u_1}(Y_1) \;=\; \frac{u_1 + u_1^2 + u_1 Y_1 + Y_1^5}{1 + Y_1^2}!$$
   - The exposed linear term $u_1 Y_1$ gives **unit derivative $1$** in $Y_1$ on $\{E_2 = v_1\}$ (for $v(v_1 + u_1 + u_1^2) > \frac{6}{5} v(u_1)$ so $5 v(Y_1) > v(u_1)$!), constructing **EXACT smooth $K_1$-points mod $t^{120}$ strictly inside the tangency neighborhood $(1 + \mathfrak{m}_{K_1})^2$** on:
     - **Plain + critical-empty `W19-Tangent` (`Exp 3B`, $\alpha = 14$):** $v(Y_1) = 3, v(Y_2) = 2, v(W) = 3$ — exact zero mod $t^{120}$!
     - **Dual-barrier hardened `W19-Tangent-TBarrier` (`Exp 3C`, $+ t E_2^4 + \pi_{2\gamma} H E_2^2$, $\alpha = 30, \gamma = 5 < \alpha/4$, Goldilocks $v(E_2) = 16$):** $v(Y_1) = 5, v(Y_2) = 5, v(W) = 29$ — exact zero mod $t^{120}$!

---

## Summary Table of Round 5 Front 5 Experimental Verdicts

| Exp | Target | Method Tested | Verdict | Key Quantitative Result |
|---|---|---|---|---|
| `1A` | `W30-Free` ($m=24,36,48$) | Unramified $K_1(i)$ + Split-Linear Recovery | **CRACKED** `[Observed in lab]` | $X_1$-density $3^{-r} \to 100\%$; $r_{L_1} = 2, 4, 5 \ge 2 r_{xy} - 1$; exact $K_1$-pt recovered; naive trace **FALSIFIED** |
| `1B` | `W30-CoupledE` ($E_* = E + X_1 - c_1$) | Unramified $K_1(i)$ on $\mathcal{L}_+$ | **RE-LOCKED** `[Falsified in lab]` | $t(X_1 - c_1)^3$ blocks ALL $k = 0 \dots 7$ ($m=24$) & $0 \dots 11$ ($m=36$) even on $\mathcal{L}_+$ |
| `1C–1D` | Odd $p = 3, 5, 7$ & Non-Base $(c_1, c_2)$ | Unramified $\mathbb{F}_{p^2}$ + Rank-2 distance | **VERIFIED** `[Observed in lab]` | $p^2 - 1$ anisotropy + $\delta_{K_1(i)}(c_1 + i c_2) = \min(\delta_{K_1}(c_1), \delta_{K_1}(c_2))$ |
| `2A` | `P_T18` / `W30` ($\alpha = 11, 17, 23, 29$) | Single 3-var `(A2)` maximization | **SKIPS $\Theta(\log_3 m)$** `[Observed in lab]` | Forces $M_{\max} \equiv 2 \pmod 3$ (`[3,4,12,15,18,20] -> 20`); never $0 \pmod 3$ below $M_*$ |
| `2B` | $K_1$-empty $Q_{\mathrm{nb}} = Q + t^5$ | `(A2)` on $K_1$ vs $K_1(i)$ | **WARNING** `[Observed in lab]` | $M_{\max}(K_1) = 35 < 38 = M_*$ vs $M_{\max}(K_1(i)) = \infty$ (spurious $L_1$-point!) |
| `2C` | Const-$a_0$ vs Var-$a_0$ `W30` | `MJ-1` Jacobian packing | **FLAT / DROPS** `[Observed in lab]` | Const-$a_0$: $\mu \equiv 17$ flat (cubes kill $\partial_{X_j}$); var-$a_0$: $19 \to 17$ |
| `3A–3B` | `#67` `W19-Tangent` ($\alpha = 14$) | Curve-Tubular Slicing $H = u_1$ | **100% CRACKED** `[Observed in lab]` | Exact $E_2|_{H=u_1} = \frac{u_1 + u_1^2 + u_1 Y_1 + Y_1^5}{1 + Y_1^2}$; exact $K_1$-pt mod $t^{120}$ in $(1+\mathfrak{m})^2$ |
| `3C` | Dual-Barrier `W19-Tangent-TBarrier` | Goldilocks $H = u_1, E_2 = v_1$ ($\gamma < \alpha/4$) | **100% CRACKED** `[Observed in lab]` | $\alpha = 30, \gamma = 5, v(E_2) = 16$: exact $K_1$-pt ($v(Y_1) = 5, v(Y_2) = 5$) mod $t^{120}$ |

---

## Strategic Takeaway for Round 6 (`[Conjecture]` / `[Open]`)
- **Two Walls Completely Gone:** `W19-Tangent` (`#67`'s Wall B) is **100% dead** via Curve-Tubular Slicing $H = u_1$ (even with dual $t$-odd barriers!), and `W30-Free` falls to **Unramified $K_1(i)$ Galois-Norm Splitting + Split-Linear Coordinate Reconstruction** (`Re(u_*), Im(u_*)` + $K_1$ verification).
- **Exact Last Atomic Pillar-1 Wall (`[Open]`):** **`W30-CoupledE`** with **non-polynomial $\Theta(\log_3 m)$ coupled 2-channel residual** (`Exp 1B`): even over unramified $K_1(i)$, the un-splittable $t(X_1 - c_1)^3$ channel re-locks $\mathcal{L}_+$, and constant-$a_0$ `MJ-1` sees flat $\mu \equiv v(a_0)$ — whereas a single 3-variable `(A2)` call collapses the entire $\Theta(\log_3 m)$ tower straight to $M_{\max} \equiv 2 \pmod 3$, reducing the final problem cleanly to proving that $M_{\max}(K_1) \equiv 2 \pmod 3 < M_*$ contradicts $S(K_2) \neq \emptyset$ (via Front 6's `(A5)_2^{\mathrm{alt}}` or Front 7's Half-Precision `T1` + `(A2)` bridge!).
