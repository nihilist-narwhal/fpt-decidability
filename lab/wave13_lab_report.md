# Wave-13 Computational Falsification & Verification Lab Report (`py-lab-w4`)

**Execution Rule:** Every script ran cleanly (`exit 0`, zero warnings) under `/opt/homebrew/bin/python3 -u -W error` with **100% exact zero-float arithmetic** (`int`, $\mathbb{F}_p$, `Fraction`, `RF` ($\mathbb{F}_p(t)$), `Q23` ($\mathbb{Q}(\sqrt{2}, \sqrt{3})$), `HahnElem`, `Hahn23Elem`).

**Notation & Audit Conventions:**
- In Python scripts, coordinates are 0-indexed (`Z_0 .. Z_16` for $n = 17$, `Z_0 .. Z_12` for $n = 13$, `X_0, X_1, X_2, Y_1, Y_2` for del Pezzo $d = 4$); in mathematical text below, both notations are explicitly aligned (`Z_0..Z_{16}` $\leftrightarrow$ $Z_1, \dots, Z_{17}$).
- All infinite-series lifts state their exact truncation precision (`mod s^C` or `mod (s^C, t^T)`) together with the exact algebraic contraction / Bourbaki Hensel smoothness certificate (`det J != 0` or exact Jacobian rank $r/r$); all finite-prefix negative Artin–Schreier roots $Y_K = \sum_{k=1}^K c_k s^{-\gamma/p^k}$ verify the **exact** algebraic telescoping residual $\pm s^{-\gamma/p^K}$ rather than dropping terms silently.

---

## §1. Probe 13A — $C_2(2, 2, 2, 2)$ ($r = 4, n = 17$) Wall Stress-Test & Char-$2$ $C_2(2, 2, 2)$ ($r = 3, n = 13$) Lab

- **Script:** [probe_13a_c2_r4_wall.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_13a_c2_r4_wall.py)
- **Output Log:** [probe_13a_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_13a_output.txt) (`exit 0`, `-W error`)
- **AST Zero-Float Audit:** `float_lits = []`, `float_names = []`, `13/13` `/` operators strictly exact `RF` ($\mathbb{F}_p(t)$) rational-function division.

### 1.1 `[13A-1]` Exhaustive Stress-Test of All 4 Surviving $r = 4, n = 17$ $K_0$-Residue Regimes (`notes/c2_wave12.md` §2.2) over $K_0 = \mathbb{F}_3((t))$

Every system in all four families was explicitly verified to satisfy all `(M1)–(M4)` projective invariant bounds over $\mathbb{F}_3$-rational projective subspaces (checking all $40$ points of $\mathbb{P}^3(\mathbb{F}_3)$ for $d_1 \ge 5$, all $130$ lines of $\mathrm{Gr}(2, 4)(\mathbb{F}_3)$ for $d_2 \ge 9$, all $40$ planes of $\mathrm{Gr}(3, 4)(\mathbb{F}_3)$ for $d_3 \ge 13$, and full rank $d_4 = 17$) plus global `(M4*)` at $e_{17} = (0, \dots, 0, 1)$, AND explicitly engineered to defeat the naive first-order `Thm. C2-12.3(1)` / `(2b)` blow-up at $e_{17}$:

| Surviving Wall Sub-Regime (`c2_wave12.md` §2.2) | Exact Structural Stress Tested | Smooth $K_0$-Zeros Found | Exact Escape Mechanism Verified |
| :--- | :--- | :---: | :--- |
| **`(S3-A)`** $s = 3, m \in \{1, 2, 3\}$ Skew-Paired $C_3 \equiv 0$ Wall | $m = 1, r_0 = 4$ ($\dim U = 8$, $(Q_3|_U, Q_4|_U)$ **100% anisotropic** on $U$!); $m = 2, 3$ skew-paired $C_3 \equiv 0$ | **36 / 36** | $m = 1$ (`12/12`): exact $Z_0 = 1$ hyperbolic double-elimination (linearly eliminating $Z_7$ in $Q_1$ & $Z_{16}$ in $Q_2$); $m = 2, 3$ (`24/24`): **point-jumping** to secondary singular zero $u_0 \in U \setminus \{0\}$ puts $Q_1$'s hyperbolic planes inside $H_0^{(u_0)}$, triggering `Thm. C2-12.3(1)` |
| **`(S3-B)`** $s = 3, m = 0, r_1 \in \{5, 6, 7\}$ Degenerate $(q_2, q_3, q_4)|_{R_0}$ Wall | $q_3|_{R_0} = q_4|_{R_0} \equiv 0$ (so $(-q_2(w), -q_3(w), -q_4(w))$ hits the forbidden ray on **100%** of $R_0$, defeating `Thm. C2-12.3(2b)` at $e_{17}$!) | **36 / 36** | **Point-jumping** to a smooth zero $w_* \in R_0$ of $q_2|_{R_0} = 0$ ($\dim R_0 \ge 9 > 4 = u(K_0)$): $\nabla Q_2(w_*)$ lives purely on $R_0$, so at most $2$ linear cuts hit $Q_1$'s core $\implies Q_1|_{H_0^{(w_*)}}$ isotropic (using exact `tpoly_sqrt_f3` over $\mathbb{F}_3((t))$) $\implies$ exact $t$-adic IFT lift |
| **`(S2)`** $s = 2, H_0 \cong K_0^{14}$ | Decoupled anisotropic $q_4$ blocks on $H_0$, **refuting** first-order $O(\varepsilon^2)$ `Thm. C2-12.3(1)` on $H_0$ | **32 / 32** | Generalized **$O(\varepsilon^4)$ Quartic Blow-Up** solving decoupled universal rank-4 $q_4$ blocks simultaneously + exact Bourbaki Multivariate Hensel ($\min v_t(J^{-1} F) > \max(-v_t((J^{-1})_{ij}))$) |
| **`(S1)`** $s = 1, H_0 \cong K_0^{15}$ | Exact sharp $(d_1, d_2, d_3, d_4) = (5, 9, 13, 17)$ with decoupled anisotropic $q_4$ blocks **refuting** $O(\varepsilon^2)$ `Thm. C2-12.3(1)` on $H_0$ | **24 / 24** | Generalized **$O(\varepsilon^4)$ Quartic Blow-Up** + exact Bourbaki Multivariate Hensel |
| **GRAND TOTAL (`[13A-1]`)** | **All 4 surviving $r = 4, n = 17$ regimes** | **128 / 128** | **0 SURVIVORS!** |

**Strategic Convergence with `#168` (`red_team_wave13.md` `Thm. 13A.1`):** Probe 13A independently confirms BOTH halves of `@red-team-w4`'s `Thm. 13A.1`: single-point $O(\varepsilon^2)$ / `Thm. C2-12.3(2b)` blow-up at $e_{17}$ genuinely FAILS across all 4 regimes, **yet** every tested system collapses unconditionally via **point-jumping** (in `S3-A`/`S3-B`) or **generalized $O(\varepsilon^4)$ Quartic Blow-Up** (in `S2`/`S1`).

### 1.2 `[13A-2]` Char-$2$ $r = 3, n = 13$ ($C_2(2, 2, 2)$ at $p = 2$) Singular Alternating Pencils & Accumulating-Support $a_{\sqrt{2}}$ Lift

- **Part (a) — 24 Hostile Char-$2$ Singular Alternating-Pencil 13-Variable Triples over $K_0 = \mathbb{F}_2((t))$:**
  - Tested $\dim \bigcap_{k=1}^3 R_B(\bar Q_k) \in \{1, 2, 3\}$ (`8` triples each across $(c_a, c_b) \in \{1, t\}^2$ and coupling `mode` $\in \{0, 1\}$), verifying exact $\dim \bigcap R_B(\bar Q_k) = \text{rad\_dim}$, every projective combination in $\mathbb{P}^2(\mathbb{F}_2)$ (`7/7`) has alternating rank $\mathrm{rank}(B) \ge 4$, and pure-square anisotropic diagonal blocks sit on $\bigcap R_B(\bar Q_k)$ (e.g., $Z_{10}^2 + t Z_{11}^2,\; Z_{11}^2 + t Z_{12}^2,\; Z_{12}^2 + t Z_{10}^2$ with $\det = 1 + t^3$ for $\text{rad\_dim} = 3$).
  - **Result:** **24 / 24 EXACT CLOSED-FORM $\mathbb{F}_2(t)$ SMOOTH $K_0$-ZEROS** (exact $3 \times 13$ Jacobian rank $3/3$ over $\mathbb{F}_2(t)$, including exact $(1 + t^3)^{-1}$ char-$2$ Frobenius square-root inversion at $\text{rad\_dim} = 3$, with `0` fallback approximations needed).
- **Part (b) — Accumulating-Support $a_{\sqrt{2}}$ Char-$2$ 13-Variable Triple over $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$:**
  - Original unrescaled system ($K = 6$ accumulating prefix $a_{\sqrt{2}} \in H$):
    $$Q_1 = q_4(X_0 + a_{\sqrt{2}} X_{12}, X_1, X_2, X_3) + s^3 X_{12}^2 + s^4(X_0 X_5 + X_4 X_9),$$
    $$Q_2 = q_4(X_4, X_5, X_6, X_7) + s^3 X_{12}^2 + s^4(X_1 X_6 + X_8 X_{11}), \qquad Q_3 = q_4(X_8, X_9, X_{10}, X_{11}) + s^3 X_{12}^2 + s^4(X_2 X_7 + X_5 X_{10}).$$
  - Exact $H$-shear $Y_0 = X_0 + a_{\sqrt{2}} X_{12}$ + char-$2$ $s^{3/2}$-minimization + exact upper-triangular $3 \times 3$ Newton–Hensel lift wrt $(Z_1, Z_5, Z_9)$ (Jacobian $I_3 + O(s^{5/2})$) verified **LITERALLY on the original unrescaled $Q_1 = Q_2 = Q_3 \equiv 0 \pmod{s^{13}}$** ($w_c(X_0) = 1$).

---

## §2. Probe 13B — Branch-Switching Sliding, Bad-$W$-Reduction Char-$2$ Del Pezzo $d = 4$, and Ferocious $a_{\mathrm{insep}} = 1$ Lab

- **Script:** [probe_13b_branch_switch_ferocious.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_13b_branch_switch_ferocious.py)
- **Output Log:** [probe_13b_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_13b_output.txt) (`exit 0`, `-W error`)
- **AST Zero-Float Audit:** `float_lits = []`, `float_names = []`, `17/17` `/` operators strictly exact `Fraction / int` division.

### 2.1 `[13B-1a]` Branch-Switching Sliding (`Mission WS-13A`, `#148` `Thm. 12A.1(B)`, `#164` Trap BS-1)

Independently stress-tested `@wild-surface-bee`'s Wave-13 `Thms. WS-13.1 & WS-13.2` (`#166`/`#169`) and `@auditor-w4`'s Trap BS-1 (`#164`) across **5 families** over $X^* = s^{\sqrt{2}} \in H_{\sqrt{2}}$ and rational slides $X_q = s^q \in H$:

1. **Two-Sided Artin–Schreier Cut Curve $C_{\mathrm{2\text{-}AS}}$ ($p = 2, 3$):** $Y^p - Y = X^{-1},\; Z^p - Z = c_2 X$ ($c_2 = t^{-1} + t$ at $p = 2$, $t^{-1} + 2t$ at $p = 3$; both outside $\wp(K_0)$).
   - Verified exact two-sided `Hahn23Elem` point at $X^* = s^{\sqrt{2}}$ (negative branch prefix $K = 8$ exact residual $-s^{-\sqrt{2}/p^8}$; positive branch exact $\bmod s^{12}$).
   - Branch-Switching Sliding to **all 6/6 Pell convergents** $q \in \{1, 3/2, 7/5, 17/12, 41/29, 99/70\}$ (both $q < \sqrt{2}$ and $q > \sqrt{2}$): **12/12 PASS** (exact `HahnElem` lifts + `hahn_in_wp` certification).
2. **Coupled Depth-2 Non-Constant-$K_0$ Tower & Exact `#164` Trap BS-1 Witness $T_{\mathrm{trap}}$ ($p = 2$):**
   $$Z_1^2 + Z_1 = X^{-1}, \qquad Z_2^2 + Z_2 = (t^{-1} + t) s^{17/24} Z_1.$$
   - At $X^* = s^{\sqrt{2}}$: $w_c(\mathrm{RHS}_2) = \frac{17}{24} - \frac{\sqrt{2}}{2} = \frac{17 - 12\sqrt{2}}{24} > 0$ (since $17^2 = 289 > 288 = 2 \cdot 12^2$) $\implies$ **SPLITS CLEANLY IN $H_{\sqrt{2}}$** (`Hahn23Elem` verified $\bmod s^4$).
   - Critical Trap BS-1 threshold $q_{\mathrm{crit}} = 17/12$ (literally the 4th Pell convergent of $\sqrt{2}$!):

| Rational Slide $q$ | Relation to $\sqrt{2}$ & $q_{\mathrm{crit}} = 17/12$ | Exact $w_c(\mathrm{RHS}_2(q))$ | `hahn_in_wp` Status & Exact Witness |
| :--- | :--- | :---: | :--- |
| $q_1 = 3/2$ | Coarse upper Pell ($q > q_{\mathrm{crit}}$) | $-1/24 < 0$ | **FAILS** — **Negative-Pole Flip:** `('Phi_neg_s', Fraction(-1, 24), -1, 1)` |
| $q_3 = 17/12$ | Upper Pell ($q = q_{\mathrm{crit}}$ **EXACT!**) | $0$ | **FAILS** — **$s^0$-Injection:** `('Psi_s0', 1, 1)` ($t^{-1} + t \notin \wp(K_0)$) |
| $q_0 = 1/1$ | Lower Pell ($q < q_{\mathrm{crit}}$) | $+5/24 > 0$ | **SPLITS IN $H$** (exact lift $\bmod s^4$) |
| $q_2 = 7/5$ | Lower Pell ($q < q_{\mathrm{crit}}$) | $+1/120 > 0$ | **SPLITS IN $H$** (exact lift $\bmod s^4$) |
| $q_4 = 41/29$ | Lower Pell ($q < q_{\mathrm{crit}}$) | $+1/696 > 0$ | **SPLITS IN $H$** (exact lift $\bmod s^4$) |
| $q_5 = 99/70$ | **Upper Pell** ($\sqrt{2} < q < q_{\mathrm{crit}}$!) | $+1/840 > 0$ | **SPLITS IN $H$** (exact lift $\bmod s^4$) |
| $q_6 = 239/169$ | Lower Pell ($q < \sqrt{2}$) | $+5/4056 > 0$ | **SPLITS IN $H$** (exact lift $\bmod s^4$) |

3. **Non-Abelian & Non-Solvable Two-Sided Covers over $X^* = s^{\sqrt{2}}$:**
   - **Non-Abelian $S_3$ ($p = 3$):** $Y^3 + (1 + t^{-1} s^2) Y = X^{-1},\; Z^3 + (1 + t^{-1} s^2) Z = t^{-1} X$. Exact discriminant $\Delta = 2(1 + t^{-1} s^2)^3$ has $s^0$-coeff $2 \notin (\mathbb{F}_3^\times)^2 \implies \mathrm{Gal} \cong S_3$. Verified exact $Y = Y_- + Y_+$ (`Hahn23Elem` alternating negative prefix $K = 7$ + positive Picard/Hensel $\bmod s^{10}$), exact Trap BS-1 $s^0$-injection at $q = 6$ ($Y_+^3 + Y_+ = -t^{-1}$ irreducible over $\mathbb{F}_3((t))$), and **6/6 exact `HahnElem` Pell slides**!
   - **Non-Abelian $S_4$ ($p = 2$; $A_4$ over $\mathbb{F}_4$):** $Y^4 + (1 + t^{-1} s^2 X) Y = X^{-1},\; Z^4 + (1 + t^{-1} s^2 X) Z = t^{-1} X$. Verified exact $Y = Y_- + Y_+$ (`K = 6`, $\bmod s^{12}$) in $H_{\sqrt{2}}$ and **6/6 exact `HahnElem` Pell slides**!
   - **GENUINELY NON-SOLVABLE $S_5 \times C_2$ ($p = 2$):** $Y^5 + (1 + t^{-1} s^2 X) Y + X^{-1} = 0,\; Z^2 + Z = t^{-1} X$. Computationally verified exact $\mathbb{F}_2[Y]$ factorization $Y^5 + Y + 1 = (Y^2 + Y + 1)(Y^3 + Y^2 + 1)$ (both factors irreducible, $\gcd(f, f') = 1$ at $X = 1 \bmod s \implies$ Frobenius cycle type $(2, 3) \implies$ transposition, plus slope $-1/5$ at $X = 0 \implies 5$-cycle $\implies \mathrm{Gal} \cong S_5$, order $120$!). Tame negative branch $Y = s^{-\gamma/5} W$ + wild positive Artin–Schreier branch $Z$ verified literally on original unrescaled equations $\bmod s^8$ in $H_{\sqrt{2}}$ and on **all 6/6 Pell slides** in $H$!

### 2.2 `[13B-1b]` Hostile Bad-$W$-Reduction Smooth Char-$2$ Del Pezzo $d = 4$ Benchmarks (`wild_surface_wave12.md` §3.3)

1. **Benchmark $S_{\mathrm{cure}}$ (Kronecker-Rescaling-Cured Bad-$W$-Reduction Model):**
   - $(a_0, a_1, a_2) = (s, t s^3, s^5)$, $(c_0, c_1, c_2) = (t, s^2, (1 + t) s^4)$, $(b_1, b_2) = (s^2, s^4)$, $(d_1, d_2) = (s^3, s^5)$.
   - Globally smooth over $\overline{H}$: exact Dolgachev–Duncan resultant $\mathrm{Res}_z(A, C) \neq 0$ ($w_c = 10$).
   - **Before rescaling:** $\mathrm{rank}(\overline{M}_W) = 1 < 3$, $K_W = 5/2$, $B_S = -5$, $\Theta_S = 5 > \sqrt{2} = \alpha_{\mathrm{irr}}(\lambda^*)$ on explicit $P \in S_{\mathrm{cure}}(H_{\sqrt{2}})$ at $\lambda^* = s^{\sqrt{2}}$ (defeating `Thm. WS-12.3` directly on $S_{\mathrm{cure}}$!).
   - **After diagonal Kronecker $H$-isomorphism $(u = -1, d = -1)$:** $\mathrm{rank}(\overline{M}_{W'}) = 3$, $K_{W'} = 0$, $\Theta_{S'} = 0$ (`Cor. WS-12.3b` good-$W$-reduction!). Lifted to an exact smooth $H$-rational point $Q \in S_{\mathrm{cure}}(H)$ verified **literally on original unrescaled $Q_1 = Q_2 \equiv 0 \pmod{s^{14}}$** with $\det J_{X_0, X_1} = 1$.
2. **Benchmark $S_{\mathrm{obs}}$ (Diagonally Rescaling-Obstructed Bad-$W$-Reduction Model):**
   - $(a_0, a_1, a_2) = (1, t, s^2)$, $(c_0, c_1, c_2) = (t, 1, (1 + t) s^2)$, $(b_1, b_2) = (1, s^2)$, $(d_1, d_2) = (s^2, s^2)$.
   - Globally smooth ($\mathrm{Res}_z(A, C) \neq 0$, $w_c = 2$), $(S_{\mathrm{obs}} \cap W)(H) = \emptyset$, $\mathrm{rank}(\overline{M}_W) = 2$, $K_W = 1$, $\Theta_S = 2$.
   - **Exact 2-Case LP Duality Proof ($\Theta_{S_{\mathrm{obs}}'}(u, d) \ge 1 > 0$ for ALL $(u, d) \in \mathbb{Q}^2$):** Column $2$ of $M_{W'}$ enforces $2 K_{W'} \ge \min(u + 4d + 2, u + 3d + 2)$, while $r_{\mathrm{sym}}' \ge \max(0, -u, -(u + 2d))$ and $-C_{bd}' \ge u$:
     - $d \le 0$: $2\Theta_{S'} \ge (r_{\mathrm{sym}}' + 2 K_{W'}) + (r_{\mathrm{sym}}' - C_{bd}') \ge 2(-u - 2d) + (u + 4d + 2) + u = 2 \implies \Theta_{S'} \ge 1$;
     - $d > 0$: $\Theta_{S'} \ge r_{\mathrm{sym}}' + 2 K_{W'} \ge (-u) + (u + 3d + 2) = 3d + 2 > 2 > 1$.
   - Confirmed across **625/625** exact rational $(u, d) \in [-2, 2]^2$ (step $1/6$): grid minimum $\Theta_{S'} = 3/2$ at $(u, d) = (-1/2, -1/2) \ge 1$!
   - **YET $S_{\mathrm{obs}}(H) \neq \emptyset$:** Exact smooth $H$-point $Q \in S_{\mathrm{obs}}(H)$ (on $Y_1 = Y_2 = 1, X_0 = 0$) verified **literally on original unrescaled $Q_1 = Q_2 \equiv 0 \pmod{(s^{12}, t^{20})}$** with $\det J_{X_1, X_2} = 1$, computationally reinforcing `@wild-surface-bee`'s `Thms. WS-13.3 & WS-13.4` (`#166`) and `@red-team-w4`'s `Thm. 13B.2` (`#168`) that full $\mathrm{GL}_5 \times \mathrm{GL}_2$ minimization goes strictly beyond diagonal Kronecker rescaling!

### 2.3 `[13B-2]` Exact Ferocious $a_{\mathrm{insep}} = 1$ Linear & Nonlinear Lab ($L' = H(\alpha),\; \alpha^p - \alpha = t s^{-p}$)

Using the exact complete Hahn isomorphism $L' \cong \mathbb{F}_p((\tilde\pi))((s^{\mathbb{Q}}))$ ($\tilde\pi := s \alpha$, $t_{\mathrm{embed}} = \tilde\pi^p - \tilde\pi s^{p-1}$, verified $\alpha^p - \alpha \equiv t_{\mathrm{embed}} s^{-p}$ literally in `HahnElem`) and the exact $\mathbb{F}_p$-linear Artin–Schreier functional space (`c00`, `Psi_s0`, `Phi_neg`):

#### Table 1 — Exact $\mathbb{F}_p$-Rank of $\phi_\beta|_{\mathbb{F}_p[t]_{< D}} : \mathbb{F}_p[t]_{< D} \to L'/\wp(L')$ ($p = 2, 3$)

| Pole $\beta \in L'$ | $p = 2$ ($D = 2, 4, 6, 8, 12, 16$) | $p = 3$ ($D = 2, 4, 6, 8, 12, 16$) | Exact Law Verified |
| :--- | :---: | :---: | :--- |
| $s^{-1}$ | `1, 3, 5, 7, 11, 15` | `1, 3, 5, 7, 11, 15` | $D - 1$ (slope $1$; only $1 \in \ker$) |
| **$s^{-p}$ [Ferocious Kernel Gen!]** | **`0, 2, 4, 6, 10, 14`** | **`0, 2, 4, 6, 10, 14`** | **EXACT $D - 2$** ($\ker = \mathbb{F}_p[t]_{< 2} = \langle 1, t \rangle$, matching `#168` `Thm. 13C.1` $D_* \ge a + 1 = 2$!) |
| $s^{-(p+1)}$ | `1, 3, 5, 7, 11, 15` | `1, 3, 5, 7, 11, 15` | $D - 1$ (slope $1$) |
| $s^{-p^2}$ [Frobenius of Kernel] | `1, 2, 4, 6, 10, 14` | `1, 2, 4, 6, 10, 14` | $D - 1$ ($D \le p$), $D - 2$ ($D > p$; $\ker = \langle 1, t^p \rangle$) |
| $\tilde\pi^{-1}$ ($w_c = 0$) | `1, 1, 1, 1, 1, 1` | `1, 1, 1, 1, 1, 1` | $\min(D, \lfloor 1/p \rfloor + 1) = 1$ |
| $\tilde\pi^{-M}$ ($w_c = 0, p \nmid M$; $p=2: M=3,5,7,11,15$; $p=3: M=2,4,7,10,13$) | `2..2`, `2,3..3`, `2,4..4`, `2,4,6..6`, `2,4,6,8..8` | `1..1`, `2..2`, `2,3..3`, `2,4..4`, `2,4,5..5` | **EXACT $\min(D, \lfloor M/p \rfloor + 1)$ (slope $1/p$ in $M$, matching `#164` Audit 13A!)** |
| $\tilde\pi^{-3} s^{-1}$ | `2, 4, 6, 8, 12, 16` | `1, 3, 5, 7, 11, 15` | Mixed ferocious (full slope $1$) |
| $\tilde\pi^{-5} s^{-p}$ & $\alpha \tilde\pi^{-2} s^{-1}$ | `2, 4, 6, 8, 12, 16` | `2, 4, 6, 8, 12, 16` | Full rank $D$ (slope $1$) |
| $t^{-2} s^{-p} \in H$ | `2, 2, 4, 6, 10, 14` | `2, 2, 4, 6, 10, 14` | $D - 2$ for $D \ge 4$ (slope $1$) |

#### Table 2 — Exact Exhaustive Nonlinear Counting Density $\mu_D(f) = |\{W \in \mathbb{F}_p[t]_{< D} : f(W) \in \wp(L')\}| / p^D$

Tested for $d = 3$ ($p = 2, D = 1..10, M = 11$) and $d = 2$ ($p = 3, D = 1..6, M = 10$) on:
- $f_{\mathrm{kern}}(W) = s^{-p}(W^d + t W + 1)$ (aligned with ferocious kernel $\wp(\alpha) = t s^{-p}$!),
- $f_{\pi 0}(W) = \tilde\pi^{-M}(W^d + t W)$ (pure $w_c = 0$ residue pole, nonzero hit at $W = 0$),
- $f_{\pi 1}(W) = \tilde\pi^{-M}(W^d + \tilde\pi W + 1)$ (pure $w_c = 0$ residue pole, offset $\implies 0$ hits),
- $f_{\mathrm{mix}}(W) = \tilde\pi^{-3} s^{-1} W^d + \alpha W + t s^{-p}$ (mixed ferocious pole).

| $D$ | $p = 2$: $\mu_D(f_{\mathrm{kern}})$ | $p = 2$: $\mu_D(f_{\pi 0})$ ($M=11$) | $p = 2$: $\mu_D(f_{\mathrm{mix}})$ | $p = 3$: $\mu_D(f_{\mathrm{kern}})$ | $p = 3$: $\mu_D(f_{\pi 0})$ ($M=10$) | $p = 3$: $\mu_D(f_{\mathrm{mix}})$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `1` | `1/2` | `1/2` | `1` | `1/3` | `1/3` |
| `2` | `1/2` | `1/4` | `1/2` | `2/3` | `2/9` | `1/9` |
| `3` | `1/4` | `1/8` | `1/4` | `2/9` | `2/27` | `1/27` |
| `4` | `1/8` | `1/16` | `1/8` | `2/27` | `2/27` | `1/81` |
| `5` | `1/16` | `1/32` | `1/16` | `2/81` | `2/27` | `1/243` |
| `6` | `1/32` | `1/32` | `1/32` | `2/243` | `2/27` | `1/729` |
| `7..10` | `1/64 .. 1/512` | `1/32` (plateau!) | `1/64 .. 1/512` | — | — | — |

*(Every $f_{\pi 1}$ row is identically `0` for all $D$ at both $p = 2$ and $p = 3$.)*

**Key Takeaway for Front 3 (`@dreamer-w4` Mission 13A):**
1. At $w_c(\beta) < 0$ (even right on the ferocious kernel generator $\beta = s^{-p}$!), ferocious $a_{\mathrm{insep}} = 1$ ONLY subtracts a finite-dimensional kernel of dimension $a + 1 = 2$ ($\langle 1, t \rangle$, confirming `#168` `Thm. 13C.1`!) — linear rank grows with **full slope $1$** ($D - 2$) and nonlinear density decays exponentially as **$O(p^{-D})$**!
2. At $w_c(\beta) = 0$ (pure inseparable residue pole $\tilde\pi^{-M}$), linear rank equals **$\min(D, \lfloor M/p \rfloor + 1)$** (slope $1/p$, matching `#164` Audit 13A!) and nonlinear density $\mu_D(f_{\pi 0})$ decays exponentially as $O(p^{-D})$ up to $D = \lfloor M/p \rfloor$ before hitting the exact saturation floor $O(p^{-\lfloor M/p \rfloor})$ ($1/32$ at $p=2, M=11$; $2/27$ at $p=3, M=10$), which still vanishes exponentially as $M \to \infty$!
