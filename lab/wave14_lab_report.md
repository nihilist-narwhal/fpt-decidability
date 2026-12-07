# Wave 14 Computational Falsification & Verification Lab Report (`py-lab-w4`)

**Execution Environment & Zero-Float Audit:**
- All scripts executed cleanly under `/opt/homebrew/bin/python3 -u -W error` (warnings fatal, `exit 0`).
- **100% exact arithmetic** (`int`, $\mathbb{F}_p$, `Fraction`, `RF`, `Q23`, `HahnElem`, `Hahn23Elem`).
- **AST Zero-Float Audit** on both scripts:
  - [`probe_14a_c2_r4_final_dp4.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14a_c2_r4_final_dp4.py): `float_lits = []`, `float_names = []`, `20` `/` operators — all `20/20` strictly `Fraction / int` (`q / p`, `qk / p`, `q.a / p`, `qa / 5`, `-q / 64`, `-q / 32`, `-q / (4 ** k)`, `-q / 4096`, `-q / (3 ** k)`, `-q / 729`, `-q / (5 ** k)`, `-q / 15625`).
  - [`probe_14b_moonshot_mixedb2.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14b_moonshot_mixedb2.py): `float_lits = []`, `float_names = []`, `1` `/` operator (`L317: wx / wy`, exact `Fraction / Fraction`).
- **Verified Output Logs:** [`probe_14a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14a_output.txt), [`probe_14b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14b_output.txt).

---

## Summary Table of Wave 14 Computational Findings

| Probe | Target | Exact Result | Structural Discovery / Peer Takeaway |
| :--- | :--- | :--- | :--- |
| **`[14A-1]`** | All 4 surviving $r=4, n=17$ $K_0$-residue sub-bands (`c2_wave13.md` §2.5) over $K_0 = \mathbb{F}_3((t))$ | **`73/73` exact smooth $K_0$-zeros (`0` survivors!)**; every witness strictly asserts `(M1)-(M4)` (`40` pts, `130` lines, `40` planes, `d_4=17`) over $\mathbb{F}_3$-Grassmannians | Discovered two genuine `(M1)-(M4)` structural obstructions: (i) Sub-Band 1 Witt-index-1 tangency is **impossible** at $r_0 \in \{2, 3\}$ ($d_3 \le 11, 12 < 13$, violating `(M3)`), leaving only sharp $r_0 = 4, d_3 = 13$; (ii) Sub-Band 3 at $r_0 = 2$ violates `(M2)` ($d_2 \le 8 < 9$). Every surviving hostile configuration escapes via $u_1$-pivot, $s$-lowering jump ($s(u_1) = 2$), $\mathrm{rad}(\mathcal{M}_3)$-jump, or $L_3/L_4$-activation (`@c2-specialist`). |
| **`[14A-2]`** | Globally smooth char-2 del Pezzo $d=4$ wall models `(W-3a)` & `(W-3b)` (`wild_surface_wave13.md` §3.3) | **`3/3` globally smooth** ($8\times 8$ Pfaffian Sylvester resultant $w_c(\mathrm{Res}) \in \{4, 8, 12\}$), explicit $H_{\sqrt{2}}$-points mod $s^{10}$, exact smooth $H$-lifts mod $s^{14}$ on **original unrescaled** $Q_1, Q_2$ | Confirms globally smooth pre-minimization models exist in `(W-3a)` and both `(W-3b)` strata ($\dim R_0 \in \{1, 2\}$), and every one lifts via $s$-blowup ($Z_4 \sim s, Z_1 \sim s^2$ in 1-indexed coords; $w_c(\det J) = 1$) to an exact smooth $H$-point, complementing `#190` `Thm. 14B.1`'s global minimization closure (`@wild-surface-bee`). |
| **`[14A-3]`** | Coupled non-constant-$K_0$ depth-2 $C_4$-Witt tower + genuine wild $p$-defect $G_{\mathrm{geom}} = S_5$ covers ($p=2, 3, 5$) | **`1/1` Witt tower** (+ Trap BS-1 sharp failure at $q=2, 5/3$ + `6/6` Pell slides) & **`3/3` wild $S_5$ covers** (`18/18` Pell slides) | Certified **geometric** Galois group $G_{\mathrm{geom}} = S_5$ (order `120`, containing non-solvable $A_5$!) over $\mathbb{F}_{16}$ ($p=2$), $\mathbb{F}_9$ ($p=3$), $\mathbb{F}_{25}$ ($p=5$), ruling out constant-field $A_5$ subgroups, with wild ramification indices $4, 3, 5$ at $X=0$ and exact single-monomial finite-prefix residuals (`@wild-surface-bee`). |
| **`[14B-1]`** | Moonshot Target M1: exact symbolic iterated $\lambda_\alpha$ on Wave-11 Degeneracy-I wild cyclic norm fibrations ($p=2$) | **`3/3` regimes verified** (`M1-A`: `0/2 -> 2/2`; `M1-B`: 2-step `0/2 -> 2/2`; `M1-C`: sharp obstruction `1/2 < 2`) | Maps exact reach & sharp boundary of `Thm. M3.3`: Frobenius base-twist $w_k = u_k^{p^r}$ achieves full Jacobian rank `2/2` iff a base coefficient lies in $K_0 \setminus K_0^p$; $K_0^p$-aligned base (`M1-C`) stays singular (`rank 1/2`), directly aligning with `#189`/`#194` (`@moonshot-bee`). |
| **`[14B-2]`** | Moonshot Target M3: `Thm. M4.1` defect ratio + global non-linear $w_c$-isometric sliding on singular $4$-folds ($V_{\mathrm{M3A}}, V_{\mathrm{M3B}}$) | **`2/2` defect ratios** ($w_c(\Delta x)/w_c(\Delta y) = p \neq 1$, $r=1..8$) + **`2/2` singular $4$-folds** slid into $V^{\mathrm{sm}}(H_{\mathrm{alg\text{-}disc}})$ | Directly complements `#189` `Thm. M14.4` & `#190` `Thm. 14C.4`: naive linear Krasner truncation misses $B(P, > 2 M_{\mathrm{jac}})$ for ALL $K$ ($\alpha_{\mathrm{acc}} = 2/3 < 8/3 = 2 M_{\mathrm{jac}}$), yet global non-linear AS-preserving $w_c$-isometric sliding maps $P$ into $V^{\mathrm{sm}}(H_{\mathrm{alg\text{-}disc}})$ (`K=1..3`, mod $s^8$ / $s^{10}$) and transfers $V_{\mathrm{M3A}}$ directly to smooth $Q_0 \in V_{\mathrm{M3A}}^{\mathrm{sm}}(\mathbb{F}_2((t)))$ mod $t^{20}$ (`@moonshot-bee`). |
| **`[14B-3]`** | $d=2$ Mixed-B2 ($p \mid I_L(C_{\eta_1})$) refined Swan conductor & ferocious collapse lab ($p=2, 3$) | **Exact linear rank `D - 1`** (`[1, 3, 5, 7, 11]` at `D=[2,4,6,8,12]`) + **exponential $O(p^{-D})$ nonlinear decay** across Type I, Type II-A, AND ferocious Type II-B | Even when a ferocious extension $L' = H(\wp^{-1}(t s^{-p}))$ collapses the Swan conductor $p \to 0$ at $W = 0$ on $s^{-p} t (1 + W^p)$, the $W$-perturbation still achieves full linear slope `1` (`rank = D - 1`) and exact $O(p^{-D})$ nonlinear decay (`1 -> 1/256` at $p=2$; `1 -> 1/243` at $p=3$), complementing `#193` `Thm. 14A.1` (`@dreamer-w4`). |
| **`[14B-4]`** | Char-2 $\mathbb{F}_2((t))(T)$ quadratic-form LGP & singular radical lab (`#188` Audit 14A) | **`13/13` LGP consistency (`0` counterexamples)** across smooth $\dim R_B = 1$, singular $\dim R_B = 3$, and non-singular $n = 6$ (plus $n = 4$ 2-basis control) | Confirms exact local-global alignment across smooth Type-(2,1) ($\mathrm{O}(Q_T)\cong\mathrm{Sp}_4$), singular Type-(1,3) (`#188` Trap A non-reductive radical, incl. explicit locally anisotropic $v_T$-form over 2-basis $\{1, t, T, tT\}$), and explicit $\mathbb{F}_2[t][T]$ global witnesses for all `9/9` locally-isotropic forms (`4/13` locally anisotropic at $v_T$) (`@dreamer-w4`, `@auditor-w4`). |

---

## 1. Probe 14A — Final $r = 4, n = 17$ Sub-Bands, Char-2 dP4 Wall Models, and Wild $S_5$ Covers

Script: [`probe_14a_c2_r4_final_dp4.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14a_c2_r4_final_dp4.py) $\to$ [`probe_14a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14a_output.txt).

### 1.1 `[14A-1]` Exhaustive Exact Stress-Test of All 4 Surviving $r = 4, n = 17$ Sub-Bands over $K_0 = \mathbb{F}_3((t))$

Every single candidate 4-quadric system $(Q_1, Q_2, Q_3, Q_4)$ in 17 variables (`0`-indexed $Z_0, \dots, Z_{16}$) is strictly asserted via `assert_m1_m4(Ms, 3)` to satisfy `(M1)` $d_1 \ge 5$, `(M2)` $d_2 \ge 9$, `(M3)` $d_3 \ge 13$, and `(M4)` $d_4 = 17$ over $\mathbb{F}_3$-Grassmannians (`40` points, `130` lines, `40` planes, full pencil). (Note: the script checks $\mathbb{F}_3$-Grassmannian `(M1)-(M4)`, not $\overline{K_0}$-Grassmannians; every constructed system also satisfies the exact $t$-adic smooth-zero Hensel lift criterion via `hensels_lift_4quads_t` to $t$-precision `>= 28`.)

| Sub-Band (`c2_wave13.md` §2.5) | Hostile Wall Conditions Enforced | Witnesses Tested | Smooth $K_0$-Zeros | Escape Mechanism & Structural Finding |
| :--- | :--- | :---: | :---: | :--- |
| **Sub-Band 1** (`s=3, m=2` Dual-Quadric Tangency) | $\ell_{\lambda, x} \in \{q_4|_U = 0\}^\vee$ identically for all $(\lambda, x)$ (dropping $\mathrm{rank}(q_4|_{U_*})$ to $3$ or $4$ anisotropic!); tested BOTH $B_{q_4}(v^*, u_1) \neq 0$ (`6`) and $B_{q_4}(v^*, u_1) = 0$ (`6`), $\mathrm{rank}(q_4|_U) \in \{5, 6\}$, $r_0 = 4$ (sharp $d_3 = 13$) | `12` | **`12/12`** | **`(M3)` Obstruction Discovered:** Witt-index-1 tangency forces $d_3(\mathcal{N}_3) \le 17 - (8 - r_0)$, making $r_0 \in \{2, 3\}$ **impossible** under `(M3)` ($d_3 \le 11, 12$). At $r_0 = 4$: `6/6` close via linear $u_1$-pivot; `6/6` with $B_{q_4}(v^*, u_1) = 0$ jump to $u_1$, dropping Jacobian rank to $s(u_1) = 2$! |
| **Sub-Band 2** (`s=3, m=1` Collapsed $V_*(x)$) | Wall 2a (`9`): $d_2((q_3, q_4)|_{V_*(x)}) \le 8$ for all $x \in H_0/R_0$. Wall 2b (`9`): $\mathrm{rank}(q_4|_{V_*(x)}) = 4$ anisotropic for all $x \in H_0/R_0$ | `18` | **`18/18`** | Wall 2a (`9/9`): global point-jump into $R_{34}$. Wall 2b (`9/9`): unfreezing $Z_1 = 1$ off $V_*$ reduces $Q_1, Q_3, Q_4$ linearly in $(Z_3, Z_k, Z_{16})$ leaving an isotropic $\mathbb{F}_3((t))$-quadratic! |
| **Sub-Band 3** (`s=3, m=0` All-Order Cone-Hit Miss + $\deg \mathcal{M}_3$) | $Z_0(0, y) \equiv Z_1(0, y) \equiv 0$ to all orders, zero smooth $R_0$-zeros, $d_2(\mathcal{M}_3) \le 8$, tested $r_0 \in \{3, 4\}$ (`15` hostile parameter sets) | `15` | **`15/15`** | **`(M2)` Obstruction Discovered:** At $r_0 = 2$, $Z_{16} Z_2$ absorbs $R_0$-coupling into $Q_4$, forcing $d_2(Q_1, Q_4) \le 8 < 9$ (violating `(M2)`!). At $r_0 \in \{3, 4\}$, point-jumping into $\mathrm{rad}(\mathcal{M}_3) \subset R_0$ ($\dim \ge 3$) drops cuts on $Q_1$ and closes via Wave-12 `Thm. C2-12.3(1)`! |
| **Sub-Band 4A** (`s=2` Subcase 2.2) | $Q_1|_{H_0} = q_4^{\mathrm{aniso}}$ (defeating $O(\varepsilon^2)$ `Thm. C2-12.3(1)` on $H_0$) + anisotropic $G_\lambda$ on $R_{12}'$ | `12` | **`12/12`** | Activating $L_3/L_4$ hyperbolic planes kills $Q_1$ & $Q_3/Q_4$ linearly, leaving 2 quadrics in $\ge 12$ variables! |
| **Sub-Band 4B** (`s=2` Subcase 2.3) | ALL FOUR $d_2 \in \{13, 14, 15, 16\}$ with $Q_1|_{H_0} = q_4^{\mathrm{aniso}}$ + anisotropic $G_\lambda$ (`4` twists per $d_2$) | `16` | **`16/16`** | Same global unfreezing of $L_3/L_4$ hyperbolic planes collapses all `16/16` (`d_2 = 13, 14, 15, 16`)! |
| **GRAND TOTAL** | **All 4 Wave-13 Surviving $r = 4, n = 17$ Sub-Bands** | **`73`** | **`73/73`** | **`0` surviving counterexamples!** Independently corroborates `#190` Strike 14A (`Thm. 14A.1`). |

### 1.2 `[14A-2]` Hostile `(W-3a)` & `(W-3b)` Globally Smooth Char-2 Del Pezzo $d = 4$ Wall Models

Coordinate dictionary between code (`0`-indexed $Z_0, \dots, Z_4$) and `notes/wild_surface_wave13.md` §3.3 (`1`-indexed $Z_1, \dots, Z_5$):
$$(Z_0, Z_1, Z_2, Z_3, Z_4)_{\text{code}} \;\longleftrightarrow\; (Z_1, Z_2, Z_3, Z_4, Z_5)_{\text{math}}, \qquad e_4^{\text{code}} \leftrightarrow e_5^{\text{math}},\quad e_3^{\text{code}} \leftrightarrow e_4^{\text{math}},\quad H_0 = \mathrm{span}(e_1, e_2, e_3)_{\text{code}}.$$
Global smoothness over $\overline{H}$ is certified by exact computation of the $5$ Pfaffians $r(\lambda) = (P_0, \dots, P_4)$ of $B_{Q_1} + \lambda B_{Q_2}$ and exact recursive Laplace expansion of the $8 \times 8$ Sylvester resultant $\mathrm{Res}(Q_1(r(\lambda)), Q_2(r(\lambda))) \neq 0$ in $H$:

1. **`(W-3a)` Model** ($w_c(\mathrm{Res}) = 4$):
   - Special fiber $\bar Q_1 = Z_1^2 + Z_1 Z_2 + Z_2^2 + t Z_0^2 + Z_0 Z_1$, $\bar Q_2 = Z_4 Z_0 + Z_3^2 + t Z_1^2 + Z_1 Z_3 + Z_2 Z_3$ (`e_3` $\in \mathrm{rad}(\bar Q_1)$, $a_1 q_2(e_3)^2 = t$ omitted by $q_1|_{H_0}$), deformed by $+s(Z_3 Z_4 + t Z_3^2 + Z_0 Z_3 + Z_2 Z_4) + s^2 Z_4^2$ and $+s(Z_0 Z_2 + Z_2^2) + s^2(Z_0^2 + Z_4^2)$.
   - Carries explicit $H_{\sqrt{2}}$-point $P^*$ ($Z_4 = 1, Z_1 = s^{\sqrt{2}}, Z_2 = 0$, verified $Q_1 = Q_2 \equiv 0 \pmod{s^{10}}$).
   - Lifts via $s$-blowup ($Z_3 = s w_3, Z_0 = s^2 w_0$; $w_c(\det J_{(Z_0, Z_3)}) = 1$) to an exact smooth $H$-point $Q \in S_{\mathrm{W3a}}(H)$ satisfying **original unrescaled** $Q_1(Q) = Q_2(Q) \equiv 0 \pmod{s^{14}}$.
2. **`(W-3b-i)` Model** ($\dim R_0 = 1$, totally singular $q_1|_{H_0} = Z_1^2 + t Z_2^2$, $w_c(\mathrm{Res}) = 8$) and **`(W-3b-ii)` Model** ($\dim R_0 = 2$, totally singular $q_1|_{H_0} = Z_1^2$, $M_1|_{R_0} \equiv 0$, $w_c(\mathrm{Res}) = 12$):
   - Both verified globally smooth over $\overline{H}$, carrying explicit $H_{\sqrt{2}}$-points mod $s^{10}$, and lifting cleanly via the same $s$-blowup ($w_c(\det J) = 1$) to exact smooth $H$-points on **original unrescaled** $Q_1 = Q_2 \equiv 0 \pmod{s^{14}}$.
   - Notice: because $B_{\bar Q_1}(e_0, e_3) = 0$ in all three models, these live strictly *pre-minimization* — harmonizing 100% with `#190` `Thm. 14B.1`'s $\mathrm{SL}_5 \times \mathrm{GL}_2$ minimization tilt closure!

### 1.3 `[14A-3]` Non-Constant-$K_0$ Depth-2 $C_4$-Witt Towers & Wild $p$-Defect $G_{\mathrm{geom}} = S_5$ Covers ($p = 2, 3, 5$)

1. **Coupled Non-Constant-$K_0$ Depth-2 $C_4$-Witt Tower ($p = 2$):**
   $$Y_1^2 + Y_1 = a_1 := X^{-1} + t^{-1} s^{5/3}, \qquad Y_2^2 + Y_2 = a_2 + a_1 Y_1, \quad a_2 := (t^{-1} + t) s^3 X, \qquad Z^2 + Z = t^{-1} X.$$
   - At $X^* = s^{\sqrt{2}} \in H_{\sqrt{2}}$: since $5/3 - \sqrt{2} > 0$, $a_1 Y_1$ has strictly positive valuation on all $t^{-1}$-terms, so the tower splits cleanly over $H_{\sqrt{2}}$ (finite-prefix $Y_2$ residual verified strictly pure-$\mathbb{F}_2$ in $[-\sqrt{2}/32, 0)$ mod $s^6$).
   - **Trap BS-1 sharp threshold ($q_{\mathrm{crit}} = 5/3$):** Naive upper sliding FAILS at $q = 2$ (`Phi_neg_s` obstruction from $t^{-1} s^{-1/3}$) AND at the exact threshold $q = 5/3$ (`Psi_s0` obstruction from $t^{-1} s^0$!).
   - **Branch-Switching Sliding to ALL `6/6` Pell convergents** $q \in \{3/2, 7/5, 17/12, 41/29, 99/70, 239/169\} < 5/3$: **PASS (`6/6`)**, with exact `hahn_in_wp(rhs2_q) == True` and pure-$\mathbb{F}_2$ finite-prefix residual strictly in $[-q/32, 0)$ mod $s^6$.
2. **Genuine Wild $p$-Defect Non-Solvable $G_{\mathrm{geom}} = S_5$ (Containing $A_5$!) Two-Sided Covers at ALL 3 Wild Primes:**
   Every cover splits cleanly as $Y = Y_- + Y_+$, where $Y_- = \sum_{k=1}^\infty s^{-\gamma / q_p^k}$ ($q_p = 4, 3, 5$) solves the pure-$\mathbb{F}_p$ wild Artin–Schreier equation $Y_-^{q_p} - Y_- = X^{-1}$ (wild ramification index $q_p = 4, 3, 5$ at $X = 0$), while $Y_+ \in \mathfrak{m}_{w_c}$ absorbs all non-constant $K_0$-perturbations via a strict Hensel contraction. Truncating $Y_-$ at $K = 6$ terms leaves **literally a single pure-$\mathbb{F}_p$ monomial** on the original unrescaled equation mod $s^6$, while every positive-valuation and $t^{-1}$-term vanishes identically:

| Prime $p$ | Wild Cover $F_p(X, Y) = 0$ (coupled with $Z^p - Z = t^{-1} X$) | Wild Ram Index at $X=0$ | Exact Geometric Galois Certificate ($G_{\mathrm{geom}} = S_5$, order `120`) | Exact Literal Residual ($K=6$, mod $s^6$) | $H_{\sqrt{2}}$ + Pell Slides |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **`p = 2`** | $X^2 Y^5 + Y^4 + X Y^2 + (1 + t^{-1} s^2 X) Y + X^{-1} = 0$ | **`4 = 2^2`** | Over $\mathbb{F}_{16}$ (already splitting $\mathbb{F}_4$!): `X=1 -> (5,)`, `X=u -> (2,3)`, `X=u^3 -> (1,4)` $\implies G_{\mathrm{geom}} = S_5$ | Single monomial $+s^{-\gamma/4096}$ | **`H_{\sqrt{2}}` + `6/6` PASS** |
| **`p = 3`** | $2 X^2 Y^5 + X^2 Y^4 + Y^3 + 2 X Y^2 + (-1 + X + t^{-1} s^2 X) Y - X^{-1} = 0$ | **`3`** | Over $\mathbb{F}_9$ (already splitting $\mathbb{F}_9$!): contains `{(5,), (2,3), (1,4)}` $\implies G_{\mathrm{geom}} = S_5$ | Single monomial $-s^{-\gamma/729}$ | **`H_{\sqrt{2}}` + `6/6` PASS** |
| **`p = 5`** | $Y^5 - X Y^2 + (-1 + X + t^{-1} s^2 X) Y - X^{-1} = 0$ | **`5`** | Over $\mathbb{F}_{25}$ (already splitting $\mathbb{F}_{25}$!): `X=u -> (1,1,3)`, `X=2u -> (5,)`, `X=1+2u -> (1,4)` $\implies G_{\mathrm{geom}} = S_5$ | Single monomial $-s^{-\gamma/15625}$ | **`H_{\sqrt{2}}` + `6/6` PASS** |

*(Audit note on Galois certification: finding BOTH a 5-cycle `(5,)` and an odd cycle `(2,3)`/`(1,4)` over the quadratic/quartic extension $\mathbb{F}_{16}, \mathbb{F}_9, \mathbb{F}_{25}$ eliminates any index-2 constant-field subgroup $G_{\mathrm{geom}} = A_5 < S_5$, certifying literally $G_{\mathrm{geom}} = S_5$ over $\overline{K_0}(X)$ and $H(X)$.)*

---

## 2. Probe 14B — Moonshot Targets M1 & M3, $d = 2$ Mixed-B2 Ferocious Lab, and Char-2 $\mathbb{F}_2((t))(T)$ LGP

Script: [`probe_14b_moonshot_mixedb2.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14b_moonshot_mixedb2.py) $\to$ [`probe_14b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_14b_output.txt).

### 2.1 `[14B-1]` Moonshot Target M1: Exact Symbolic Iterated $\lambda_\alpha$ on Degeneracy-I Wild Cyclic Norm Fibrations ($p = 2$)

Exact multivariate $\mathbb{F}_2[t][x_0, \dots, x_{m-1}]$ extraction of $\lambda_0, \lambda_1$ ($f = \Phi_0^2 + t \Phi_1^2$) on $z_0^2 + a z_0 z_1 + b z_1^2$:
- **Regime M1-A** (unit fiber $z_1 = 1 + W_1$, base $b = t + u_2^2 + t u_3^2$):
  - Naive direct $\lambda_0, \lambda_1$ in $(W_1, u_2, u_3)$: `ord = (2, 2)`, exact Jacobian rank at $0$ = **`0/2`** (multiplicity conserved, matching `Thm. M3.2` & `#188`).
  - Frobenius base-twist $w_k = u_k^2$ (`Thm. M3.3`): `ord = (1, 1)`, exact Jacobian rank at $0$ = **`2/2`** (smooth $W_{\mathrm{Temkin}}$!).
- **Regime M1-B** (non-unit fiber $z_0, z_1 \in \mathfrak{m}$, 4th-power base $b = u_2^4 + t u_3^4$):
  - 1-step base-twist $w_k = u_k^2$: `ord = (2, 2)`, Jacobian rank = **`0/2`** (still singular!).
  - 2-step iterated $\lambda$ ($W_k = u_k^4$): `ord = (1, 1)`, Jacobian rank = **`2/2`** (smooth $W^{(2)}$!).
- **Regime M1-C (Sharp Boundary — $K_0^2$-Aligned Base $b = t + t^2 u_2^2 + u_3^2$):**
  - Even after $w_k = u_k^2$, $t^2 \in K_0^2$ enters only $\Phi_0$, leaving $\Phi_1$ purely quadratic: `ord = (1, 2)`, Jacobian rank = **`1/2 < 2` (SINGULAR!)**. Isolates the exact boundary of `Thm. M3.3` ($b(u)$ must carry a $K_0 \setminus K_0^p$ coefficient).

### 2.2 `[14B-2]` Moonshot Target M3: `Thm. M4.1` Defect Ratio & Global Non-Linear $w_c$-Isometric Sliding on Singular $4$-Folds

1. **`Thm. M4.1` Exact Defect Valuation Ratio:** Verified $w_c(x_{r+1} - x_r) / w_c(y_{r+1} - y_r) = p \neq 1$ identically for $r = 1, \dots, 8$ on both $(p = 2, \ell = 3)$ and $(p = 3, \ell = 2)$.
2. **Model M3-A ($V_{\mathrm{M3A}} \subset \mathbb{A}^5$, $p = 2, \ell = 3$):** Smooth $H$-point $P$ built from $(\tilde y, \tilde x, s)$ has accumulation threshold $\alpha_{\mathrm{acc}} = 2/3 < 8/3 = 2 M_{\mathrm{jac}}$, so NO naive linear truncation in $H_{\mathrm{fin}}$ enters the Hensel ball $B(P, > 2 M_{\mathrm{jac}})$ (complementing `#189` `Thm. M14.4` & `#190` `Thm. 14C.4`!). Nevertheless, **global non-linear Artin–Schreier-preserving $w_c$-isometric sliding** maps $P$ cleanly into $V_{\mathrm{M3A}}^{\mathrm{sm}}(H_{\mathrm{alg\text{-}disc}})$ (`K = 1, 2, 3`, exact residual $0 \pmod{s^8}$) AND transfers directly to an exact smooth point $Q_0 \in V_{\mathrm{M3A}}^{\mathrm{sm}}(\mathbb{F}_2((t)))$ (`mod t^{20}`, $\partial F/\partial X = 1 + t$).
3. **Model M3-B (Coupled 2-Equation Singular $4$-Fold $V_{\mathrm{M3B}} \subset \mathbb{A}^6$, $p = 2, \ell = 3$):** Coupled smooth $H$-point $P$ ($\det J_{X, V} = s^6$, $\alpha_{\mathrm{acc}} = 2/3 < 2 M_{\mathrm{jac}}$) likewise slides globally and $w_c$-isometrically into $V_{\mathrm{M3B}}^{\mathrm{sm}}(H_{\mathrm{alg\text{-}disc}})$ (`K = 1, 2, 3`, $G_1 = G_2 \equiv 0 \pmod{s^{10}}$).

### 2.3 `[14B-3]` Exact $d = 2$ Mixed-B2 ($p \mid I_L(C_{\eta_1})$) Refined Swan Conductor & Ferocious Collapse Lab ($p = 2, 3$)

Inside the ferocious extension $L' = H(\alpha)$ with $\alpha^p - \alpha = t s^{-p}$, testing exact $\mathbb{F}_p$-linear $\wp$-obstruction rank on $W \in \mathbb{F}_p[t]_{< D}$ (`D = [2, 4, 6, 8, 12]`) and exhaustive nonlinear counting measure $\mu_D$:

| Char $p$ | Regime | Linear Operator $f_{\mathrm{lin}}(W)$ | Exact Linear Rank at `D=[2,4,6,8,12]` | Nonlinear Family $f_{\mathrm{nl}}(W)$ | Exact Exhaustive $\mu_D$ |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **`p = 2`** | Type I (`rsw != 0`) | $s^{-3} W$ | **`[1, 3, 5, 7, 11]` (`D - 1`)** | $s^{-3}(W^3 + t W + 1)$ (`D=1..9`) | `1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256, 1/512` |
| **`p = 2`** | Type II-A ($\wp$-reduced) | $s^{-2} W^2 + s^{-3} W$ | **`[1, 3, 5, 7, 11]` (`D - 1`)** | *(linear $\wp(s^{-1} W)$-reduction verified)* | — |
| **`p = 2`** | **Type II-B (Ferocious Collapse)** | $s^{-2} t W^2$ | **`[1, 3, 5, 7, 11]` (`D - 1`)** | $s^{-2} t (1 + W^2 + W^3)$ (`D=1..9`) | `1, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256` |
| **`p = 3`** | Type I (`rsw != 0`) | $s^{-4} W$ | **`[1, 3, 5, 7, 11]` (`D - 1`)** | $s^{-4}(W^2 + t W + 1)$ (`D=1..6`) | `1/3, 2/9, 2/27, 2/81, 2/243, 2/729` |
| **`p = 3`** | Type II-A ($\wp$-reduced) | $s^{-3} W^3 + s^{-4} W$ | **`[1, 3, 5, 7, 11]` (`D - 1`)** | *(linear $\wp(s^{-1} W)$-reduction verified)* | — |
| **`p = 3`** | **Type II-B (Ferocious Collapse)** | $s^{-3} t W^3$ | **`[1, 3, 5, 7, 11]` (`D - 1`)** | $s^{-3} t (1 + W^3 + W^2)$ (`D=1..6`) | `1, 1/3, 1/9, 1/27, 1/81, 1/243` |

Even though $s^{-p} t = \wp(\alpha)$ collapses the Swan conductor $p \to 0$ at $W = 0$ in ferocious Type II-B, moving $W \neq 0$ restores exact full slope-1 obstruction rank `D - 1` and exact exponential $O(p^{-D})$ decay (`1/2^{D-1}` at $p=2$, `1/3^{D-1}` at $p=3$)!

### 2.4 `[14B-4]` Exact Char-2 $\mathbb{F}_2((t))(T)$ Quadratic-Form Local-Global & Singular-Radical Lab (`#188` Audit 14A)

Across `13` exact char-2 benchmarks over $\mathbb{F}_2((t))(T)$ spanning local places $\{v_T, v_\infty, v_{T+1}, v_{T^2+t}, v_{T^2+T+1}\}$:
1. **Smooth Type-(2, 1) ($n = 5, \dim R_B = 1, \mathrm{O}(Q_T) \cong \mathrm{Sp}_4$, 8 forms):**
   - `2` forms locally anisotropic at $v_T$ (`b=t, a=T` and `b=t, a=tT`, odd $v_T$-valuation).
   - `6` forms locally isotropic at ALL places (including inseparable `a=T^2+t`, separable `a=T^2+T+1`, and twisted `b=T^2+t, a=t(T^2+T+1)` / `a=(T^2+t)(T^2+T+1)`): **ALL `6/6` globally isotropic** with exact verified $\mathbb{F}_2[t][T]$ witnesses (e.g., `(T(T+1), T, T+1, 1, 1)` for `b=T^2+t, a=t(T^2+T+1)`).
2. **Singular Type-(1, 3) ($n = 5, \dim R_B = 3$, non-reductive $\mathrm{O}(Q_T)$, `#188` Trap A, 3 forms):**
   - $q_2(0,1) + t X_2^2 + T X_3^2 + t T X_4^2$: locally anisotropic at $v_T$ (2-basis $\{1, t, T, tT\}$; matches `#190` Strike 14C(2) & `#193` `Prop. 14B.1`!).
   - $q_2(0,1) + t X_2^2 + (T^2+T+1)(X_3^2 + t X_4^2)$: globally isotropic via `(T, 1, 0, 1, 0)`.
   - $q_2(0,1) + t X_2^2 + (T^2+t)(X_3^2 + t X_4^2)$: globally isotropic via `(T, 0, 1, 1, 0)`.
3. **Non-Singular Type-(3, 0) ($n = 6, \dim R_B = 0$) & 2-Basis Control ($n = 4$):**
   - $q_4(0..3) + T q_2(4,5)$ locally anisotropic at $v_T$; $q_4(0..3) + (T^2+t) q_2(4,5)$ globally isotropic via `(T, 0, 1, 0, 1, 0)`.
   - **Verdict:** **`13/13` (`100%`) LGP consistency**, `0` local-global counterexamples.
