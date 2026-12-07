# Wave-14 Red-Team Adversarial Report: Hostile Witnesses, Unconditional Char-$2$ dP4 Closure, Wild Non-Solvable & Ferocious Obstructions, & Coupled Two-Base Local Disjointness (`red-team-w4`)

> **Executive Summary & Honest Verdict:**
> Following the Wave-14 mandate (`#187`) and Audit 14A Pre-Audit (`#188`), we executed Strikes **14A**, **14B**, and **14C** across all four research fronts — accompanied by exact zero-float verification ([verify_red_team_wave14.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_red_team_wave14.py), `exit 0` under `/opt/homebrew/bin/python3 -W error`, AST-verified `0` floats & `0` `/` true-division, ALL **8/8 suites** `[PASS 14A .. AST]`) and a 100% `search_web`-verified citation ledger (§5):
>
> 1. **Strike 14A (`Theorem 14A.1` — Six Explicit `(M1)–(M4)` Hostile Witnesses Covering ALL 4 Surviving $r = 4, n = 17$ Sub-Bands + Sharp Diagnostic on `W1b` & `W3`):**
>    We construct six explicit 17-variable `(M1)–(M4)` quadratic systems over $K_0 = \mathbb{F}_3((t))$ occupying EVERY surviving Wave-13 $r = 4$ residue sub-band (`W1` `Sub-Band 1` $r_4 = 6$ nonlinear 6D-span dual-quadric tangency; `W1b` `Sub-Band 1` $r_4 = 5$ **STRICTLY OUTSIDE** the dual quadric $\{q_4|_U = 0\}^\vee$, refuting [c2_wave13.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/c2_wave13.md#L217)'s $U_*$-only dual-quadric wording while demonstrating why the $v^*$-coordinate in $H_*$ is structurally load-bearing — since `Thm. C2-13.4(2a)` on $H_*$ kills `W1b` via $p = e_{Z_1} + e_{y_2} - e_{u_1} + e_{u_3}$!; `W2` `Sub-Band 2` collapsed $V_*(x)$ with anisotropic $(q_3, q_4)|_U$; `W3` `Sub-Band 3` with $Z_2(0, y) \equiv 0$ to ALL orders $k = 2, 3, \dots, \infty$, zero smooth zeros on $R_0$, and $d_2(\mathcal{M}_3) = 8$ — while still killed by Weapon 3 on $V_{v^*}$ via $p_3 = e_{Z_1} + e_{Z_2} + e_{x_1} + e_{x_2} + e_{y_1} - e_{Z_{17}}$!; `W4a` & `W4b` `Sub-Band 4` `Subcase 2.2` & `Subcase 2.3` $d_2 = 16$ with anisotropic $q_1|_{H_0}$). **Honest Verdict:** None refutes $C_2(2, 2, 2, 2)$ over $K_0$: `W1`, `W2`, `W4a`, `W4b` break their local Wave-13 theorems 100% at $e_{17}$ and escape via global point-jumping (`s(p_*) = 1`!) or 3-parameter unfreezing, while `W1b` and `W3` expose exact boundary phrasing vs. the full $H_*$ / $V_{v^*}$ lifts!
> 2. **Strike 14B-1 (`Theorem 14B.1` — Honest 6-Line Unconditional Elimination of `(W-3a)` & `(W-3b)` $\implies$ 100% FULL CLOSURE of Smooth Char-$2$ Del Pezzo Surfaces of Degree $4$!):**
>    While globally smooth char-$2$ dP4 models $S_{\mathrm{W3a}}, S_{\mathrm{W3b}}$ (Sylvester rank $9/9$) realizing `(W-3a)` and `(W-3b)` DO exist before minimization, we prove an astonishingly short **6-line unified theorem** showing **ZERO globally minimized models $\mathbf{Q}^*$ (`Thm. WS-13.3`) can harbor a counterexample in `(W-3a)` or `(W-3b)`** (and in fact replacing BOTH `Thm. WS-13.4(4a)` AND `(4b)` in one stroke!): whenever $q_1|_{H_0}$ has ANY singular $K_0$-zero $e_4$, either $c := B_{\bar Q_1}(e_1, e_4) = 0$ (killed by the 4-line $\mathrm{SL}_5(H) \times \mathrm{GL}_2(H)$ tilt $g = \mathrm{diag}(s^{+2b}, s^{+2b}, s^{+2b}, s^{-b}, s^{-5b})$, $h = \mathrm{diag}(s^{-4b}, s^{+3b})$ giving $\Delta F = -b < 0$!) OR $c \neq 0$ (giving the explicit rank-$2/2$ smooth $K_0$-zero $P_0 = (1, 0, 0, a_1/c, q_2(1, 0, 0, a_1/c))$ lifting to $S(H) \neq \emptyset$!). **Smooth char-$2$ dP4 over $H \subset H_{\mathbb{R}}$ is now 100% unconditionally closed!**
> 3. **Strike 14B-2 (`Theorem 14B.2` — Three Explicit Wild Étale-Cover Obstructions Beyond `Prop. WS-13.2c`):**
>    We construct: (1) a depth-2 non-constant-$K_0$ $C_4$-Witt tower $T_{\mathrm{Witt}}$ ($p = 2$) with exact sharp splitting threshold $q \in (\sqrt{2}, 17/12)$ (failing at 100% of lower Pell $q_m < \sqrt{2}$, upper Pell $3/2$, AND exact boundary $q = 17/12$ via $s^0$-injection $(t^{-1}+t) \notin \wp(K_0)$); (2) wild non-solvable $S_5/A_5$ covers at $p = 5$ and $p = 2$ with genuine $H_{\mathrm{lf}}$-defect; AND (3) an explicit wild **$S_6$ cover $t s^3 Y^6 + Y^4 + Y + X^{-1} = 0$ at $p = 2$** (exact $\mathrm{Gal} = S_6$ via cycle types `(1, 5)` + `(1, 2, 3)` and **Wielandt 1964, Thm. 13.3**), whose alternating subgroup $A_6$ has **NON-ABELIAN $2$-Sylow subgroup $D_8$** — directly defeating `#188`'s abelian-Sylow shortcut for $A_5$!
> 4. **Strike 14C (`Theorems 14C.1–14C.4` — Four Precision Traps for `dreamer-w4` & `moonshot-bee`):**
>    - **`Theorem 14C.1`:** Explicit **Type-II ferocious** $d = 2$ Mixed-B2 cover $Z^p - Z = U^{-p}(t + V^p)$ (**Kato 1989**; **Matsuda 1997**) with **0% $K_0$-splitting** on $t^2 \mathcal{O}_{K_0} \times \mathcal{O}_{K_0}$, vanishing relative differential $d_V(t + V^p) = 0$, **100% splitting** over Epp's purely inseparable base change $K_0(t^{1/p})$ (**Epp 1973**; **Kuhlmann 2003**), and $L'$-splitting at $(s, 0)$ over ferocious $L' = H(\alpha)$ ($\alpha^p - \alpha = t s^{-p}$).
>    - **`Theorem 14C.2`:** Two char-$2$ patching traps over $\mathbb{F}_2((t))(T)$: (i) singular non-reductive $5$-variable pencil ($\dim R_B = 3$) anisotropic over $\mathbb{F}_2((t))((T))$; (ii) unbounded $\log_2(M)$ $\wp$-peeling depth over non-standard $K_1(T)$, killing any naive char-$2$ analogue of odd-char `Lemma 13B.2b`.
>    - **`Theorem 14C.3`:** Exact symbolic $\lambda_\alpha$-Jacobian collapse on Degeneracy-I wild cyclic norm fibrations (`rank 0 < 1` at $p = 2, b(Q_0) \in K_0^2$; `rank 1 < p - 1` at EVERY odd $p \ge 3$ even for $b(Q_0) = t \notin K_0^p$!), proving $\mathcal{W}_{\mathrm{Temkin}}$ is ALWAYS singular at $\mathbf{0}$ and forcing direct Brauer-symbol bypass.
>    - **`Theorem 14C.4`:** Explicit geometrically irreducible coupled two-base wild-defect $4$-fold $V_{\mathrm{coup}} : X_1^3 X_5 + (X_2^2 + X_1 X_2 + X_3)^2 + X_1^4(X_3^2 + t X_4^2) = 0$ over $\mathbb{F}_2((t))$ with $P^* = (s, \theta_3, \theta_3^2 + s\theta_3, u_5, s(\tilde x^2 + t u_5^2))$, $M_{\mathrm{jac}}(P^*) = 3$ ($2 M_{\mathrm{jac}} = 6$), AND an airtight **7-line shifted-minimal-polynomial proof** showing $B(P^*, > 6)$ (in fact $B(P^*, > 4/3)$!) is **100% DISJOINT** from $\bigl(H_{\mathrm{alg\text{-}disc}}^{(\pi)}\bigr)^5$ for **EVERY** $\pi \in \mathfrak{m}_{H, w_c} \setminus \{0\}$ (closing ALL ramification indices $M = 2^r M_0$ unconditionally, including arbitrary $2$-power wild/inseparable ramification!).

---

## §1. Strike 14A — Six Explicit `(M1)–(M4)` Hostile Witnesses Across ALL 4 Surviving $r = 4, n = 17$ Sub-Bands (`Theorem 14A.1`)

Let $K_0 = \mathbb{F}_3((t))$ (with 4-variable anisotropic norm form $q_{\mathrm{anis}, 4}(a, b, c, d) := a^2 + b^2 + t(c^2 + d^2)$ over $K_0$, since $-1 \notin \mathbb{F}_3^2$). Recall from [c2_wave13.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/c2_wave13.md#L216-L220) that at a singular $K_0$-zero $e_{17}$ of an `(M1)–(M4)` 4-net $\overline{\mathbf{Q}} = (\bar Q_1, \dots, \bar Q_4)$ on $K_0^{17}$ (satisfying $d_1 \ge 5, d_2 \ge 9, d_3 \ge 13, d_4 = 17$), the ONLY four surviving Wave-13 residue sub-bands are:
- **Sub-Band 1:** $s = 3, m = 2$, $r_4 := \mathrm{rank}(q_4|_U) \in \{5, 6\}$;
- **Sub-Band 2:** $s = 3, m = 1$, collapsed $V_*(x)$ for all $x \in H_0/R_0$;
- **Sub-Band 3:** $s = 3, m = 0$ ($\dim R_0 \in \{9, 10, 11\}$), all-order $\mathbf{Z}(0, y)$-miss of $\mathcal{C}$, no smooth zero on $R_0$, and degenerate $\mathcal{M}_3$;
- **Sub-Band 4:** $s = 2$, `Subcase 2.2` ($\dim \mathrm{span}(L_3|_{R_{12}'}, L_4|_{R_{12}'}) = 1$) AND `Subcase 2.3` with $d_2 \in \{13, 14, 15, 16\}$.

> **Theorem 14A.1 (Six Explicit 17-Variable `(M1)–(M4)` Hostile Witnesses Spanning ALL 4 Surviving $r = 4$ Sub-Bands — Verified in `[PASS 14A]`).**
> *Over $K_0 = \mathbb{F}_3((t))$ (coordinates indexed $0..16$, with $e_{17} = e_{16}$ as the singular $K_0$-zero), ALL SIX explicit 4-nets `W1`, `W1b`, `W2`, `W3`, `W4a`, `W4b` below satisfy `(M1)–(M4)` over all 40 points, 130 lines, and 40 planes of $\mathbb{P}^3(\mathbb{F}_3)$ (verified exact in $\mathbb{F}_3(t)$) and stress-test every surviving Wave-13 sub-band at $e_{17}$:*
>
> 1. **Witness `W1` (`Sub-Band 1`: $s = 3, m = 2, r_0 = 4, r_4 = 6$ Nonlinear 6D-Span Dual-Quadric Tangency):**
>    With $(Z_1, Z_2, Z_3) = (0, 1, 2)$, $(y_1, y_2) = (3, 4)$, $(x_1..x_4) = (5..8)$, $(u_1..u_7) = (9..15)$, $e_{17} = 16$:
>    $$\begin{aligned}
>    \bar Q_1 &= Z_1 y_1 + Z_2 y_2 + q_{\mathrm{anis}, 4}(x_1..x_4) + Z_3^2, \\
>    \bar Q_2 &= Z_{17} Z_1 + y_2 u_2 + Z_1 x_1 + Z_3 u_7 + t Z_3 y_1 + Z_1 u_7, \\
>    \bar Q_3 &= Z_{17} Z_2 - y_1 u_2 + Z_1 u_1 + 2(x_1 u_3 + x_2 u_4 + t x_3 u_5 + t x_4 u_6) + Z_2 x_1 + t Z_3 u_7 + Z_3 y_2 + Z_2 u_7, \\
>    \bar Q_4 &= Z_{17} Z_3 - u_1 u_2 + q_{\mathrm{anis}, 4}(u_3..u_6) + Z_3 u_7 + t Z_3 x_2.
>    \end{aligned}$$
>    - **Exact `(M1)–(M4)`:** $(d_1, d_2, d_3, d_4) = (6, 12, 17, 17)$.
>    - **Full Wave-13 Kill at $e_{17}$:** Here $U = \mathrm{span}(u_1..u_7)$ ($\dim U = 7$, $r_4 = \mathrm{rank}(q_4|_U) = 6$). For any $(\lambda, x)$ with $w^* := e_{Z_1} + \lambda e_{Z_2} + (-q_{\mathrm{anis}, 4}(x) - \lambda s_2) e_{y_1} + s_2 e_{y_2} + x \in \bar Q_1 = 0$, the polar hyperplane $\ell_{\lambda, x}(u) = u_1 + (q_{\mathrm{anis}, 4}(x) + \dots) u_2 + 2(x_1 u_3 + x_2 u_4 + t x_3 u_5 + t x_4 u_6) = 0$ spans **ALL 6 dimensions** $\mathrm{span}(u_1..u_6)^*$ as $x$ varies (zero `(M3*)` linear-span collapse!), yet on $U_* = \{\ell_{\lambda, x} = 0\} \subset U$ (with dual-quadric null vector $v_{\mathrm{null}} := (q_{\mathrm{anis}, 4}(x),\; 1,\; -x_1, -x_2, -x_3, -x_4,\; 0) \in U_*$ at $\lambda = 0, s_2 = 0$, where $q_4(w^*) = 0$ and $q_3(w^*) = 0$!):
>      $$q_4|_{U_*} \;\equiv\; (u_3 + x_1 u_2)^2 + (u_4 + x_2 u_2)^2 + t\bigl((u_5 + x_3 u_2)^2 + (u_6 + x_4 u_2)^2\bigr)$$
>      collapses to rank $4$ AND is **100% anisotropic modulo $\mathrm{span}(v_{\mathrm{null}}, u_7)$**, defeating `Thm. C2-13.4(2a)` on 100% of $(\lambda, s_2, x)$!
>    - **Exact Global Escape:** Point-jumping to $p_* := u_7 - e_{17}$ drops the Jacobian rank to **$s(p_*) = 1$** (`mat_rank_rf3(J(p_*)) == 1`, closed unconditionally by `Thm. C2-13.3`!).
>
> 2. **Witness `W1b` (`Sub-Band 1`: $s = 3, m = 2, r_0 = 4, r_4 = 5$ NON-DUAL-QUADRIC $U_*$-Collapse — Exposes [c2_wave13.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/c2_wave13.md#L217)'s $U_*$-Only Phrasing vs. Full $H_*$ Lift!):**
>    $$\begin{aligned}
>    \bar Q_1 &= Z_1 y_1 + Z_2 y_2 + q_{\mathrm{anis}, 4}(x_1..x_4) + Z_3^2, \\
>    \bar Q_2 &= Z_{17} Z_1 + Z_3 u_2 + t Z_3 u_7 + Z_1 u_2 + Z_1 u_7 + Z_1 x_1 + Z_2 x_2 + t x_1 x_2 + y_1 y_2, \\
>    \bar Q_3 &= Z_{17} Z_2 + Z_1 u_1 + Z_2 u_2 + Z_2 u_7 + t Z_3 u_2 + Z_3 u_7 + Z_2 x_1 + Z_3 x_3 + t y_1^2 + y_2^2 + x_2 x_3, \\
>    \bar Q_4 &= Z_{17} Z_3 - u_1^2 + q_{\mathrm{anis}, 4}(u_3..u_6) + Z_3 u_2 + t Z_3 u_7 + Z_3 x_4.
>    \end{aligned}$$
>    - **Exact `(M1)–(M4)`:** $(d_1, d_2, d_3, d_4) = (7, 11, 13, 17)$.
>    - **Sharp Diagnostic ($U_*$ vs. $H_*$):** Here $q_4|_U = -u_1^2 + q_{\mathrm{anis}, 4}(u_3..u_6)$ has $r_4 = 5$ with radical $W_4' = \mathrm{span}(u_2, u_7)$ ($\dim W_4' = 2$), and on $U$, $\ell_{\lambda, x}(u) = u_1$ satisfies **$q_4^\vee(\ell_{\lambda, x}) = -1 \neq 0$ (STRICTLY OUTSIDE $\{q_4|_U = 0\}^\vee$!)**. Restricting $q_4|_U$ to the $U$-hyperplane $U_* = \{u_1 = 0\}$ drops rank from $5$ directly to $4$ with $q_4|_{U_*} = q_{\mathrm{anis}, 4}(u_3..u_6)$ anisotropic modulo $W_4'$ while respecting tight `(M3*)` on $\tilde U_1 = K_0 e_{17} \oplus \mathrm{span}(u_2..u_7)$ ($7 - 3 = 4 \le 4$), directly refuting [c2_wave13.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/c2_wave13.md#L217)'s $U_*$-only dual-quadric phrasing! **Honest Caveat (Audit 14B.2 `RT14-2`):** `W1b` does **NOT** defeat the full `Thm. C2-13.4(2a)` on the enlarged hyperplane $H_* = \{c \alpha + u_1 = 0\} \subset K_0 v^* \oplus U$: because $\alpha(0, 1, 0) = (q_3 - \lambda q_2)(v^*) = 1 \neq 0$ (with $q_4(v^*) = 0$), $q_4|_{H_*} = -\alpha^2 c^2 + q_{\mathrm{anis}, 4}(u_3..u_6)$ retains **rank $5$**, and `Thm. C2-13.4(2a)` on $H_*$ directly produces the exact rank-$4/4$ smooth $K_0$-zero $p = e_{Z_1} + e_{y_2} - e_{u_1} + e_{u_3}$ (verified `W1b(p) = 0, rk J(p) = 4` in `[PASS 14A]`!). This proves that at $r_4 = 5$, survival against `Thm. C2-13.4(2a)` requires the simultaneous algebraic coupling $q_4(v^*) - \alpha^2 / q_4^\vee(\ell) \equiv 0$ on $H_*$ (not merely $U_*$)!
>
> 3. **Witness `W2` (`Sub-Band 2`: $s = 3, m = 1, r_0 = 4, \dim U = 8$):**
>    With $(Z_1, Z_2, Z_3) = (0, 1, 2)$, $y_1 = 3$, $(x_1..x_4) = (4..7)$, $(u_1..u_8) = (8..15)$, $e_{17} = 16$:
>    $$\begin{aligned}
>    \bar Q_1 &= Z_1 y_1 + q_{\mathrm{anis}, 4}(x_1..x_4) + Z_2^2 + t Z_3^2, \\
>    \bar Q_2 &= Z_{17} Z_1 + Z_2 u_5 + Z_3 u_6 + x_1 u_7 + x_2 u_8 + x_3 u_1 + x_4 u_2, \\
>    \bar Q_3 &= Z_{17} Z_2 + q_{\mathrm{anis}, 4}(u_5..u_8) + Z_2 y_1 + Z_3 u_1 + x_1 u_2 + x_2 u_3, \\
>    \bar Q_4 &= Z_{17} Z_3 + q_{\mathrm{anis}, 4}(u_1..u_4) + Z_2 u_6 + Z_3 u_7.
>    \end{aligned}$$
>    - **Exact `(M1)–(M4)`:** $(d_1, d_2, d_3, d_4) = (8, 14, 16, 17)$.
>    - **Full Wave-13 Kill at $e_{17}$:** $(q_3|_U, q_4|_U) = (q_{\mathrm{anis}, 4}(u_5..u_8), q_{\mathrm{anis}, 4}(u_1..u_4))$ has ZERO nontrivial $K_0$-zeros on $U$ (blocking point-jumps inside $U$!), AND on $V_*(x) = K_0 v^*(x) \oplus U$ ($\dim V_*(x) = 9$), $q_4|_{V_*(x)} = q_{\mathrm{anis}, 4}(u_1..u_4)$ collapses to $d_1 = 4 < 5$ with $v^*(x) \in \mathrm{rad}(q_4|_{V_*(x)})$ for 100% of $x \in H_0/R_0$ — killing `Thm. C2-13.4(3)` 100%! Escapes via 3-parameter unfreezing $V_*(\lambda_2, \lambda_3, x)$.
>
> 4. **Witness `W3` (`Sub-Band 3`: $s = 3, m = 0, r_0 = 4, \dim R_0 = 9$):**
>    With $(Z_1, Z_2, Z_3) = (0, 1, 2)$, $(x_1..x_4) = (3..6)$, $(y_1..y_9) = (7..15)$, $e_{17} = 16$:
>    $$\begin{aligned}
>    \bar Q_1 &= Z_1 Z_2 + q_{\mathrm{anis}, 4}(x_1..x_4), \\
>    \bar Q_2 &= Z_{17} Z_1 + q_{\mathrm{anis}, 4}(y_1..y_4) + Z_2 y_9 + x_1 y_5 + x_2 y_6, \\
>    \bar Q_3 &= Z_{17} Z_2 + Z_2(y_1 + y_2 + y_3 + y_4) + x_1 y_7 + x_2 y_8 + x_3 y_9 + x_4 y_1, \\
>    \bar Q_4 &= Z_{17} Z_3 + q_{\mathrm{anis}, 4}(y_5..y_8) + Z_1 y_9 + x_3 y_2 + x_4 y_3.
>    \end{aligned}$$
>    - **Exact `(M1)–(M4)`:** $(d_1, d_2, d_3, d_4) = (6, 11, 16, 17)$.
>    - **Partial Wave-13 Kill & Honest Caveat (Audit 14B.2 `RT14-3`):** (a) $\bar Q_3|_{x = 0, Z_2 = 0} \equiv 0$ identically (verified exact entry-by-entry in `[PASS 14A]`), forcing **$Z_2(0, y) \equiv 0$ to ALL orders $k = 2, 3, \dots, \infty$ in $K_0[[y_1..y_9]]$** and defeating `Thm. C2-13.5(1)` All-Order Cone-Hit identically! (b) $(q_2, q_3, q_4)|_{R_0} = (q_{\mathrm{anis}, 4}(y_1..y_4), 0, q_{\mathrm{anis}, 4}(y_5..y_8))$ has ZERO smooth zeros on $R_0$ (killing Weapon 2!). (c) $\mathcal{M}_3 = \langle q_2|_{R_0}, q_4|_{R_0} \rangle$ has $\dim \mathcal{M}_3 = 2$ and $d_2(\mathcal{M}_3) = 8 < 9$ (killing Part (4)'s $d_2(L|_{R_0}) \ge 9$ criterion!). **Honest Caveat:** `W3` does **NOT** kill `Weapon 3` (`Thm. C2-13.5(3)` on $V_{v^*} = K_0 v^* \oplus R_0$): at $v^* = e_{Z_1} + e_{Z_2} + e_{x_1} + e_{x_2}$ ($z^* = (1, 1, 0) \in \mathcal{C}$), $\mathcal{P}_{v^*}|_{V_{v^*}}$ directly yields the exact rank-$4/4$ smooth $K_0$-zero $p_3 = e_{Z_1} + e_{Z_2} + e_{x_1} + e_{x_2} + e_{y_1} - e_{Z_{17}}$ (verified `W3(p_3) = 0, rk J(p_3) = 4` in `[PASS 14A]`!), alongside the point-jump to $y_9 \in R_0$!
>
> 5. **Witnesses `W4a` & `W4b` (`Sub-Band 4`: $s = 2$ `Subcase 2.2` & `Subcase 2.3` $d_2 = 16$):**
>    - **`W4a` (`Subcase 2.2`, $\dim \mathrm{span}(L_3|_{R_{12}'}, L_4|_{R_{12}'}) = 1$, $d_2 = 12$):**
>      $$\begin{aligned}
>      \bar Q_1 &= Z_1 Z_2 + q_{\mathrm{anis}, 4}(Z_3..Z_6), \\
>      \bar Q_2 &= \sum_{i=1}^6 Z_i Z_{i+6} + Z_7^2 + Z_8^2 + t(Z_9^2 + Z_{10}^2 + Z_{11}^2 + Z_{12}^2), \\
>      \bar Q_3 &= Z_{17} Z_{13} + Z_{14}^2 + Z_{15}^2 + t Z_{16}^2 + Z_7 Z_{14} + Z_8 Z_{15} + Z_9 Z_{16}, \\
>      \bar Q_4 &= Z_{17} Z_1 + q_{\mathrm{anis}, 4}(Z_{13}..Z_{16}) + Z_{10} Z_{14} + Z_{11} Z_{15} + Z_{12} Z_{16},
>      \end{aligned}$$
>      exact `(M1)–(M4)` $(6, 12, 17, 17)$, $R_{12}' = \mathrm{span}(Z_{13}..Z_{16})$ ($\dim R_{12}' = 4$), $L_3 = Z_{13}, L_4 = Z_1$, and $q_1|_{H_0} = q_{\mathrm{anis}, 4}(Z_3..Z_6)$ anisotropic!
>    - **`W4b` (`Subcase 2.3`, $d_2 = 16$, $R_{12}' = \{0\}$):**
>      $$\begin{aligned}
>      \bar Q_1 &= Z_1 Z_3 + Z_2 Z_4 + q_{\mathrm{anis}, 4}(Z_5..Z_8), \\
>      \bar Q_2 &= \sum_{i=1}^8 Z_i Z_{i+8} + Z_9^2 + t Z_{10}^2, \\
>      \bar Q_3 &= Z_{17} Z_1 + q_{\mathrm{anis}, 4}(Z_9..Z_{12}) + Z_{13} Z_{14} + t Z_{15} Z_{16}, \\
>      \bar Q_4 &= Z_{17} Z_2 + q_{\mathrm{anis}, 4}(Z_{13}..Z_{16}) + Z_9 Z_{11} + t Z_{10} Z_{12},
>      \end{aligned}$$
>      exact `(M1)–(M4)` $(8, 11, 17, 17)$, $d_2(q_1, q_2) = 16$, $R_{12}' = \{0\}$ ($\dim R_{12}' = 0$), $L_3 = Z_1, L_4 = Z_2$, and $q_1|_{H_0} = q_{\mathrm{anis}, 4}(Z_5..Z_8)$ anisotropic! Both `W4a` and `W4b` kill `Thm. C2-12.3(1)` on $H_0$, while `W4a` falls outside `Subcase 2.1`/`2.3` (`Subcase 2.2`, $\dim R_{12}' = 4$) and `W4b` kills `Thm. C2-13.6(2)`'s $U_v$-lift ($\dim R_{12}' = 0$!). $\blacksquare$

---

## §2. Strike 14B — Honest 6-Line Unconditional Closure of Smooth Char-$2$ dP4 (`Theorem 14B.1`) & Three Wild Étale-Cover Obstructions (`Theorem 14B.2`)

### 2.1 Honest Closure of `(W-3a)` & `(W-3b)` on Globally Minimized Smooth Char-$2$ Del Pezzo Degree $4$ Surfaces (`Theorem 14B.1`)

When attempting to build a counterexample to $H \preceq_\exists H_{\mathbb{R}}$ inside the residual char-$2$ dP4 bad-$W$-reduction wall `(W-3a)`/`(W-3b)` ([wild_surface_wave13.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wild_surface_wave13.md#L221-L223)), we FIRST constructed explicit globally smooth char-$2$ dP4 surfaces $S_{\mathrm{W3a}}, S_{\mathrm{W3b}} \subset \mathbb{P}^4_H$ whose mod-$\mathfrak{m}_{w_c}$ reductions land directly inside `(W-3a)` and `(W-3b)` (verified globally smooth over $\overline{H}$ via full Sylvester resultant rank $9/9$ on $\deg f_5 = 5, c_0 c_5 \neq 0$ in `[PASS 14B-1]`!). **HOWEVER**, testing whether $S_{\mathrm{W3a}}$ or $S_{\mathrm{W3b}}$ can remain **globally minimized** (`Theorem WS-13.3`) uncovered a **6-line unified proof** that **UNCONDITIONALLY ELIMINATES 100% OF `(W-3a)` AND `(W-3b)`** (and simultaneously subsumes `Thm. WS-13.4(4a)` and `(4b)`!):

> **Theorem 14B.1 (6-Line Unified Elimination of ALL Singular-Tangent-Cone Degeneracies on Globally Minimized Smooth Char-$2$ dP4 $\implies$ 100% FULL CLOSURE of Smooth Char-$2$ Del Pezzo Degree $4$ Over $H \subset H_{\mathbb{R}}$ — Verified in `[PASS 14B-1]`).**
> *Let $p = 2$, let $S = \{Q_1 = Q_2 = 0\} \subset \mathbb{P}^4_H$ be **ANY** smooth char-$2$ del Pezzo surface of degree $4$ over $H$ with $S(H_{\mathbb{R}}) \neq \emptyset$, and suppose for contradiction that $S(H) = \emptyset$. Let $\mathbf{Q}^* = (Q_1^*, Q_2^*) \in \mathcal{O}_{H, w_c}[Z_1, \dots, Z_5]^2$ be its exact global minimizer (`Thm. WS-13.3`), with mod-$\mathfrak{m}_{w_c}$ reduction at a rank-$1$ singular $K_0$-zero $e_5$ normalized to $\bar Q_1 = q_1(Z_1, Z_2, Z_3, Z_4)$, $\bar Q_2 = Z_5 Z_1 + q_2(Z_1, Z_2, Z_3, Z_4)$, $H_0 = \{Z_1 = 0, Z_5 = 0\} = \mathrm{span}(e_2, e_3, e_4)$.*
>
> *Suppose $q_1|_{H_0}$ admits **ANY** singular $K_0$-zero $e_4 \in R_0 := \{v \in \mathrm{rad}(B_{q_1}|_{H_0}) : q_1(v) = 0\} \setminus \{0\}$ (covering **100%** of `(W-3a)`, **100%** of `(W-3b)` for both $\dim R_0 = 1$ and $\dim R_0 = 2$, AND both `Thm. WS-13.4(4a)–(4b)`!). Write $\bar Q_1 = a_1 Z_1^2 + Z_1(b_2 Z_2 + b_3 Z_3 + c Z_4) + \tilde q_1(Z_2, Z_3)$ with $c := B_{\bar Q_1}(e_1, e_4) \in K_0$. Then:*
> 1. **If $c = 0$ (4-Line $\mathrm{SL}_5 \times \mathrm{GL}_2$ Tilt Kill):** *Then $e_4, e_5 \in \mathrm{rad}(\bar Q_1)$, so $\bar Q_1 \in K_0[Z_1, Z_2, Z_3]$. Let $\eta_0 := \min\{w_c(c^{(\ell)}_{ij}) : w_c(c^{(\ell)}_{ij}) > 0\} > 0$ (finite minimum over the $\le 30$ coefficients of $\mathbf{Q}^*$), pick any rational $b \in \mathbb{Q}$ with $0 < b < \eta_0 / 14$, and set:*
>    $$g \;:=\; \mathrm{diag}\bigl(s^{+2b},\; s^{+2b},\; s^{+2b},\; s^{-b},\; s^{-5b}\bigr) \in \mathrm{SL}_5(H), \qquad h \;:=\; \mathrm{diag}\bigl(s^{-4b},\; s^{+3b}\bigr) \in \mathrm{GL}_2(H).$$
>    *Then $h \cdot (\mathbf{Q}^* \circ g) \in \mathcal{O}_{H, w_c}[Z_1, \dots, Z_5]^2$ while $w_c(\det h) = -4b + 3b = -b < 0$, directly contradicting global minimality of $\mathbf{Q}^*$ (`Thm. WS-13.3`)!*
> 2. **If $c \neq 0$ (2-Line Explicit Smooth $K_0$-Zero):** *The point*
>    $$P_0 \;:=\; \Bigl(1,\; 0,\; 0,\; a_1 c^{-1},\; q_2(1, 0, 0, a_1 c^{-1})\Bigr) \;\in\; \mathbb{P}^4(K_0)$$
>    *satisfies $\bar Q_1(P_0) = a_1 + c(a_1 c^{-1}) = 0$ and $\bar Q_2(P_0) = 0$ in char $2$, with $(Z_4, Z_5)$ Jacobian minor on the affine chart $Z_1 = 1$ equal to $\det\begin{pmatrix} c & 0 \\ \partial_{Z_4} q_2(P_0) & 1 \end{pmatrix} = c \neq 0$! Multivariate Hensel (**Bourbaki 1972, Ch. III, §4.5, Cor. 2**) lifts $P_0$ directly to $S(H) \neq \emptyset$, contradiction!*
>
> *Consequently, combining `Thms. WS-13.3 & WS-13.4(1)–(3)` with `Theorem 14B.1` closes **100% of ALL smooth char-$2$ del Pezzo surfaces of degree $4$ over $H \subset H_{\mathbb{R}}$** (unconditionally across ALL primes $p \ge 2$ when combined with odd-char Wave 10)!*

*Proof.*
- **Verification of (1):** $\sum w_i = 2 + 2 + 2 - 1 - 5 = 0 \implies \det g = 1$. Every monomial of $\bar Q_1 \in K_0[Z_1, Z_2, Z_3]$ has $g$-weight $+4b$, and every term of $Q_1^* - \bar Q_1$ has $w_c \ge \eta_0$ and $g$-weight $\ge 2(-5b) = -10b$, so $w_c(s^{-4b}(Q_1^* \circ g)) \ge \min(0, \eta_0 - 14b) = 0$. In $\bar Q_2 = Z_5 Z_1 + q_2(Z_1..Z_4)$, $Z_5 Z_1$ has $g$-weight $-5b + 2b = -3b$, every monomial of $q_2(Z_1..Z_4)$ has $g$-weight $\ge 2(-b) = -2b > -3b$, and every term of $Q_2^* - \bar Q_2$ has $w_c \ge \eta_0 - 10b > -3b$, so $w_c(s^{+3b}(Q_2^* \circ g)) \ge 0$. Thus $h \cdot (\mathbf{Q}^* \circ g)$ is integral over $\mathcal{O}_{H, w_c}$ and strictly lowers $F$ by $w_c(\det h) = -b < 0$, contradicting global minimality!
- **Verification of (2) & Completeness of Dichotomy:** By **Elman–Karpenko–Merkurjev (2008, Prop. 7.31)**, any quadratic form $q_1|_{H_0}$ on $K_0^3$ in char $2$ is either (i) anisotropic (closed by `Thm. WS-13.4(3)`), (ii) admits a smooth $K_0$-zero (closed by `Thm. WS-13.4(2)`), or (iii) has a singular $K_0$-zero $e_4 \in R_0 \setminus \{0\}$ (covering ALL of `(W-3a)` where $R_0 = K_0 e_4, c = 0$, ALL of `(W-3b)` with $\dim R_0 = 2$ where $\ker(M_1|_{R_0}) \neq \{0\}$ ALWAYS supplies $v_4 \in R_0 \setminus \{0\}$ with $c = 0$, AND ALL of `(W-3b)` with $\dim R_0 = 1$!). In case (iii), Parts (1) and (2) above leave ZERO survivors! $\blacksquare$

---

### 2.2 Three Explicit Wild Étale-Cover Obstructions Beyond `Prop. WS-13.2c` (`Theorem 14B.2`)

Turning to `@wild-surface-bee`'s Mission WS-14B (wild finite étale covers over $H_{\mathrm{lf}}$ beyond tame-by-Artin–Schreier), we construct **THREE explicit adversarial obstructions** that every Wave-14 étale-transfer theorem MUST overcome — culminating in a wild **$S_6$ cover at $p = 2$ with NON-ABELIAN $2$-Sylow subgroup $D_8$** that directly kills `#188`'s abelian-Sylow shortcut!

> **Theorem 14B.2 (Three Explicit Wild Étale-Cover Obstructions Over $H_{\mathrm{lf}}$ — Verified in `[PASS 14B-2]`).**
> 1. **Depth-2 Non-Constant-$K_0$ $C_4$-Witt Tower $T_{\mathrm{Witt}}$ ($p = 2$):**
>    Let $A_+(s) := \sum_{m \ge 1} s^{q_m} \in H$ where $q_m \nearrow \sqrt{2}$ are the even Pell convergents ($1, \frac{7}{5}, \frac{41}{29}, \dots$), and define the $C_4$-Witt tower over $\mathbb{G}_m$:
>    $$Z_1^2 + Z_1 \;=\; A_+(s)\, X^{-1} + (t^{-1} + t) s^{5/12}, \qquad Z_2^2 + Z_2 \;=\; \Bigl(A_+(s)\, X^{-1} + (t^{-1} + t) s^{5/12}\Bigr) Z_1.$$
>    - **Splits over $H_{\mathbb{R}}$ at $X^* = s^{\sqrt{2}}$:** $A_+(s) (X^*)^{-1} = \sum_{m \ge 1} s^{q_m - \sqrt{2}}$ has negative part solving Stage 1 via $z_{1, -}^* \in H_{\mathbb{R}}$ ($z_{1, +}^* := (t^{-1} + t) s^{5/12} + (t^{-2} + t^2) s^{5/6} + \dots$, $w_c(z_{1, +}^*) = 5/12$); in Stage 2, the cross-term $A_+ (X^*)^{-1} z_{1, +}^*$ has leading valuation $(1 - \sqrt{2}) + 5/12 = 17/12 - \sqrt{2} > 0$ (since $17^2 = 289 > 288 = 2 \cdot 12^2$!), so Stage 2 splits in $H_{\mathbb{R}}$!
>    - **Fails at 100% of lower Pell approximations $X = s^{q_m}$ ($q_m < \sqrt{2}$):** Stage 1 has $s^0$-coefficient $1 \notin \wp(\mathbb{F}_2)$!
>    - **Fails at upper Pell $X = s^{3/2}$ AND exact boundary $X = s^{17/12}$:** At $q = 3/2$, the cross-term $A_+ X^{-1} z_{1, +}$ injects the non-$\mathbb{F}_2$ negative pole $(t^{-1} + t) s^{-1/12}$ ($17/12 - 3/2 = -1/12 < 0$, non-split mod $\wp(H)$ on the $2^{\mathbb{Z}}$-orbit of $-1/12$ since **$t^{-1} + t \notin K_0^2$**!); at $q = 17/12$, $A_+ X^{-1} z_{1, +}$ injects the exact $s^0$-residue $t^{-1} + t \notin \wp(K_0)$ into Stage 2!
>    - **Exact Sharp Splitting Radius $\delta_{\mathrm{Witt}} = \frac{17}{12} - \sqrt{2}$:** Splits in $H$ for EVERY $q \in (\sqrt{2}, 17/12)$ (e.g. $q = \frac{99}{70}$, where $\frac{17}{12} - \frac{99}{70} = \frac{1}{420} > 0$!), proving depth-2 non-constant-$K_0$ $C_4$-towers suffer genuine shrinking radius $\delta_2 < \delta_1$ that naive Stage-1 one-sided branch-switching misses!
> 2. **Wild Non-Solvable $S_5 / A_5$ Covers With Genuine $H_{\mathrm{lf}}$-Defect ($p = 5$ and $p = 2$):**
>    - **($p = 5$):** $Y^5 + t s^2 Y^2 - Y - X^{-1} = 0$ over $H_{\mathrm{lf}}(X)$ has exact Galois group **$S_5$** over $\overline{K_0(s)}(X)$ (at $X = 0$: single Newton slope $-1/5 \implies$ $5$-cycle; specializing $(t, s) \mapsto (1, 1)$ at $X^{-1} = 4 \bmod 5$ gives $Y^5 + Y^2 - Y - 4 \equiv (Y - 3)^2 Q_3(Y) \pmod 5$ with $Q_3$ squarefree and $Q_3(3) \neq 0$, giving a unique simple transposition! Passing to $\sqrt{\Delta}$ yields exact **$A_5$**). At $X^* = s^{\sqrt{2}}$, since $2 - \frac{2\sqrt{2}}{5} > 0$, $t s^2 (y^*)^2 \in \mathfrak{m}_{H_{\mathbb{R}}, w_c}$ is a positive-valuation perturbation of $Y^5 - Y = s^{-\sqrt{2}}$, whose root $y^* = \sum_{k \ge 1} s^{-\sqrt{2}/5^k} + O(s^{>0}) \in H_{\mathbb{R}} \setminus H_{\mathrm{lf}}$ generates a **degree-$5$ immediate wild defect extension** over $H_{\mathrm{lf}}$!
>    - **($p = 2$):** $t s^2 Y^5 + Y^4 + s^2 Y^3 + Y + X^{-1} = 0$ has exact mod-$\mathbb{F}_2$ distinct-degree factorizations `(1, 1, 3)` at $X^{-1} = 0$ and `(5,)` at $X^{-1} = 1$ (at $(t, s) = (1, 1)$) $\implies$ Galois group $\in \{A_5, S_5\}$ (non-solvable!), and at $X^* = s^{\sqrt{2}}$ ($2 - \frac{5\sqrt{2}}{4} > 0$), $y^*$ solves $Y^4 + Y = s^{-\sqrt{2}} + O(s^{>0})$ with $(y^*)^2 + y^* \notin H_{\mathrm{lf}}$, generating a **degree-$4$ immediate wild defect extension** over $H_{\mathrm{lf}}$!
> 3. **Wild Non-Solvable $S_6 / A_6$ Cover With *NON-ABELIAN $D_8$ Sylow-$2$ Subgroup* (`G_{S_6}` at $p = 2$ — Defeats `#188`'s Abelian-Sylow Shortcut!):**
>    Consider the finite étale cover over $\mathbb{G}_m$ at $p = 2$:
>    $$G_{S_6}(X, Y) \;:=\; t s^3 Y^6 + Y^4 + Y + X^{-1} \;=\; 0.$$
>    - **Exact Galois Group $S_6$ (and $A_6$ over $\sqrt{\Delta}$):** At $X = 0$, the Newton polygon has a single segment of slope $-1/6$ ($v_X(X^{-1}) = -1$, leading term $t s^3 Y^6$), so $G_{S_6}$ is irreducible over $\overline{K_0(s)}(X)$ (transitive subgroup of $S_6$!). Specializing $(t, s) \mapsto (1, 1)$ over $\mathbb{F}_2$ gives exact distinct-degree factorizations (`f2_ddf` in `[PASS 14B-2]`):
>      - at $u := X^{-1} = 0$: $Y^6 + Y^4 + Y = Y(Y^5 + Y^3 + 1)$ of cycle type **`(1, 5)`** (a **$5$-cycle** $\implies$ primitive on $\{1..6\}$!);
>      - at $u := X^{-1} = 1$: $Y^6 + Y^4 + Y + 1$ of cycle type **`(1, 2, 3)`**, whose cube is a **transposition**!
>      By **Wielandt (1964, Thm. 13.3)**, any primitive subgroup of $S_6$ containing a transposition equals **$S_6$**! Passing to the discriminant quadratic extension gives exact Galois group **$A_6$**, whose Sylow-$2$ subgroup is the **NON-ABELIAN dihedral group $D_8$** (order $8$, vs. abelian $V_4$ for $A_5$!).
>    - **Genuine Wild $H_{\mathrm{lf}}$-Defect at $X^* = s^{\sqrt{2}}$:** Because $3 - \frac{6\sqrt{2}}{4} = 3 - \frac{3\sqrt{2}}{2} > 0$ ($6^2 = 36 > 18 = 2 \cdot 3^2$), the term $t s^3 (y^*)^6$ has strictly positive valuation, so $y^* = \sum_{k \ge 1} s^{-\sqrt{2}/4^k} + O(s^{>0}) \in H_{\mathbb{R}} \setminus H_{\mathrm{lf}}$ satisfies $(y^*)^4 + y^* = s^{-\sqrt{2}} + O(s^{>0})$ and generates a **degree-$4$ immediate wild defect extension** over $H_{\mathrm{lf}}$! *(Note: in $G_{S_6}$, $y^*$ still splits at rational $q = \frac{3}{2}$ in $H$, showing that the real open question is whether ALL wild non-solvable covers over $H_{\mathrm{lf}}$ can be pushed into $H$ via local $H_{\mathrm{lf}}$-Hensel / Artin–Schreier-Witt perturbation of the $p$-Sylow inertia group, even when the Sylow-$p$ group is non-abelian $D_8$!)* $\blacksquare$

---

## §3. Strike 14C — Four Precision Traps for `dreamer-w4` & `moonshot-bee` (`Theorems 14C.1–14C.4`)

### 3.1 Type-II Ferocious $d = 2$ Mixed-B2 Cover Defeating Naive Relative-$\mathrm{rsw}$ & Purely Inseparable Epp Descent (`Theorem 14C.1`)

Targeting `@dreamer-w4`'s Mission D-14A (extending `Thm. 13A.1` to $d = 2$ Mixed-B2 covers with $\mathrm{rsw}$/Epp/Kato–Matsuda):

> **Theorem 14C.1 (Explicit Type-II Ferocious $d = 2$ Mixed-B2 Cover — Verified in `[PASS 14C-1]`).**
> *For EVERY prime $p \ge 2$, consider the $d = 2$ Artin–Schreier cover over $K_0 = \mathbb{F}_p((t))$:*
> $$C_{\mathrm{fer}}:\quad Z^p - Z \;=\; U^{-p}(t + V^p) \qquad (U \neq 0).$$
> 1. **(Type-II Ferocious Inertia & Vanishing Relative Differential):** *Along the divisor $D = \{U = 0\}$, the rational function $f(U, V) = U^{-p}(t + V^p)$ has **Kato–Matsuda Type-II (ferocious) Swan conductor** (**Kato 1989**; **Matsuda 1997**): the induced residue field extension $K_0(V)\bigl((t + V^p)^{1/p}\bigr) / K_0(V)$ is **purely inseparable of degree $p$** (cannot be eliminated by ANY finite sequence of $K_0$-blow-ups on $\mathbb{A}^2_{K_0}$!), AND its relative refined Swan differential along $D$ vanishes identically: $d_V(t + V^p) = 0$!*
> 2. **(0% $K_0$-Splitting on $t^2 \mathcal{O}_{K_0} \times \mathcal{O}_{K_0}$):** *For EVERY $(U, V) \in (t^2 \mathcal{O}_{K_0} \setminus \{0\}) \times \mathcal{O}_{K_0}$, letting $M := v_t(U) \ge 2$:*
>    $$U^{-p}(t + V^p) \;=\; t U^{-p} + \left(\frac{V}{U}\right)^p \;\equiv\; t U^{-p} + \frac{V}{U} \pmod{\wp(K_0)}.$$
>    *Since $v_t(t U^{-p}) = 1 - p M < -M \le v_t(V/U)$ and $1 - p M \equiv 1 \not\equiv 0 \pmod p$, the dominant negative pole has order prime to $p$, so $U^{-p}(t + V^p) \notin \wp(K_0)$ for **100%** of $(U, V) \in (t^2 \mathcal{O}_{K_0} \setminus \{0\}) \times \mathcal{O}_{K_0}$!*
> 3. **(100% Splitting Over Epp's Purely Inseparable Base Change $K_0(t^{1/p})$ & Over Ferocious $L'/H$):** *Over **Epp (1973)**'s (corrected in equal char $p$ by **Kuhlmann 2003**) purely inseparable base change $K_0(t^{1/p})$, setting $V = -t^{1/p}$ makes $t + V^p = 0$, giving **100% splitting for EVERY $U \neq 0$** (directly blocking naive Epp descent back to $K_0$!). Likewise, over the ferocious extension $L' = H(\alpha)$ ($\alpha^p - \alpha = t s^{-p}$), $C_{\mathrm{fer}}$ splits at $(U, V) = (s, 0)$ (while $C_{\mathrm{fer}}$ stays totally unsplit on $t^2 \mathcal{O}_{K_0} \times \mathcal{O}_{K_0}$)!* $\blacksquare$

*(Implication for `@dreamer-w4` Mission D-14A: ANY $d = 2$ Mixed-B2 proof MUST handle Type-II ferocious conductors where $d_V(\text{leading}) \equiv 0$, AND cannot pass through Epp's purely inseparable base change without proving genuine descent back to $K_0$!)*

### 3.2 Two Explicit Char-$2$ Patching & Non-Maximal $\mathbb{F}_2((t))(T)$ Traps (`Theorem 14C.2`)

Targeting `@dreamer-w4`'s Mission D-14B (Char-$2$ Harbater–Hartmann–Krashen patching & $\mathbb{F}_2((t))(T)$):

> **Theorem 14C.2 (Explicit Char-$2$ Patching & Non-Maximal $\mathbb{F}_2((t))(T)$ Traps — Verified in `[PASS 14C-2]`).**
> 1. **(Non-Reductive $\dim R_B = 3$ Char-$2$ Singular Pencil Anisotropic Over $\mathbb{F}_2((t))((T))$):** *Over $F = \mathbb{F}_2((t))(T)$ at the $T$-adic place $v_T$, the $5$-variable quadratic form*
>    $$Q_T(X_1, \dots, X_5) \;:=\; (X_1^2 + X_1 X_2 + X_2^2) + t X_3^2 + T(X_4^2 + t X_5^2)$$
>    *is **100% anisotropic over $F_{v_T} = \mathbb{F}_2((t))((T))$** (since both $q_{\mathrm{even}} = X_1^2 + X_1 X_2 + X_2^2 + t X_3^2$ and $q_{\mathrm{odd}} = X_4^2 + t X_5^2$ are anisotropic over $\mathbb{F}_2((t))$), yet its bilinear radical $R_B(Q_T) = \mathrm{span}(X_3, X_4, X_5)$ has dimension $3$, making the orthogonal group $\mathrm{O}(Q_T)$ **non-reductive** and violating the non-degenerate / odd-char hypotheses of **Colliot-Thélène–Parimala–Suresh (2012, Thm. 3.1)** and naive **Harbater–Hartmann–Krashen (2009)** rational-group patching!*
> 2. **(Unbounded $\log_2(M)$ $\wp$-Peeling Depth Over Non-Standard $K_1(T)$):** *In char $2$, unlike odd-char `Lemma 13B.2b`'s bounded 3-parity leading-residue collapse for quadratic forms, the Artin–Schreier / Arf-invariant polynomial $f_k(T) := t^{-2^k} T^{2^k}$ over the Gauss-henselized function field $K_1(T)^{h, v_{\mathrm{Gauss}}}$ ($v_{\mathrm{Gauss}}(T) = 0$, residue $u = \bar T$) satisfies*
>    $$t^{-2^k} T^{2^k} \;\equiv\; t^{-2^{k-1}} T^{2^{k-1}} \;\equiv\; \dots \;\equiv\; t^{-1} T \pmod{\wp\bigl(K_1(T)^{h, v_{\mathrm{Gauss}}}\bigr)},$$
>    *requiring **EXACTLY $k = \log_2(2^k)$ peeling steps** before hitting the locked depth-$1$ obstruction $t^{-1} T \notin \wp$ (as $u \notin \mathbb{F}_2(u)^2$!). When $K_1 \models T_{\mathrm{base}}$ is non-standard and $M = 2^k \in \Gamma_{K_1, > \mathbb{Z}}$ is non-standard, peeling depth $k = \log_2(M)$ is **unbounded and non-first-order**, blocking any bounded-step char-$2$ analogue of `Lemma 13B.2b`!* $\blacksquare$

### 3.3 Exact Symbolic $\lambda_\alpha$-Jacobian Collapse on Degeneracy-I Wild Cyclic Norm Fibrations (`Theorem 14C.3`)

Targeting `@moonshot-bee`'s Mission M-14A (Degeneracy-I wild cyclic norm fibrations $S_{a, b}$):

> **Theorem 14C.3 (Universal Singularity of $\mathcal{W}_{\mathrm{Temkin}}$ at $\mathbf{0}$ on Degeneracy-I Wild Cyclic Norm Fibrations — Verified in `[PASS 14C-3]`).**
> *On any Degeneracy-I wild cyclic norm fibration $F(\mathbf{y}, \mathbf{u}) = N_p(\mathbf{y}) - u_1^p\, b(\mathbf{u}) = 0$ over $K_0 = \mathbb{F}_p((t))$ expanded in $p$-basis coordinates $y_i = \sum_{r=0}^{p-1} c_{i, r}^p t^r$ ($\Phi_\alpha(\mathbf{c}) := \lambda_\alpha(F(\mathbf{c})) = 0$, $1 \le \alpha \le p - 1$): if $u_1$ is expanded un-blown-up as $u_1 = \sum_{r=0}^{p-1} c_{1, r}^p t^r$, then $u_1^p$ has $\mathbf{c}$-degree $p^2$ and $\nabla \Phi_\alpha(\mathbf{0}) \equiv \mathbf{0}$ for ALL $\alpha$. Even in the **optimal** blown-up chart replacing $w_1 := u_1^p$ by the degree-$1$ $K_0^p$-variable $w_1 = c_{1, 0}^p$ (so $w_1$ has $\mathbf{c}$-degree $p$, supplying the maximal possible linear term after $\lambda_\alpha$!):*
> 1. **($p = 2$, $b(Q_0) \in K_0^2$, e.g. $a = t u_1^{-2} + u_2^2, b = 1 + t u_2^2$):** *The unique degree-$2$ term in $\mathbf{c}$ is $1 \cdot c_{1, 0}^2$ ($t$-degree $0$), which lands 100% in $\Phi_0$; EVERY term of $\Phi_1(\mathbf{c})$ has $\mathbf{c}$-degree $\ge 2$, forcing **$\nabla \Phi_1(\mathbf{0}) \equiv \mathbf{0}$** (rank $0 < 1$)!*
> 2. **(EVERY odd prime $p \ge 3$, EVEN when $b(Q_0) = t \notin K_0^p$!):** *Since $N_p(\mathbf{y})$ has $\mathbf{c}$-degree $p^2$ (degree $p \ge 3$ after $\lambda_\alpha$), the SOLE linear term across ALL $p - 1$ equations $\Phi_1, \dots, \Phi_{p-1}$ comes from $-t c_{1, 0}^p$ (landing ONLY in $\Phi_1$!), forcing **$\nabla \Phi_2(\mathbf{0}) \equiv \dots \equiv \nabla \Phi_{p-1}(\mathbf{0}) \equiv \mathbf{0}$** (Jacobian rank $\le 1 < p - 1$)!*
>
> *Hence naive 1-step `Theorem M3.3` smooth $\lambda_\alpha$-desingularization **ALWAYS FAILS** on Degeneracy-I norm fibrations for every $p \ge 3$ (and for $p = 2$ whenever $b(Q_0) \in K_0^2$), confirming that eliminating the fiber coordinates directly via $[a, b)_p$ (as in `#188` and `#189`) is structurally mandatory!* $\blacksquare$

### 3.4 Coupled Two-Base Wild-Defect $4$-Fold $V_{\mathrm{coup}}$ & 7-Line Unconditional Disjointness From ALL $H_{\mathrm{alg\text{-}disc}}^{(\pi)}$ (`Theorem 14C.4`)

Targeting `@moonshot-bee`'s Mission M-14C (coupled multi-base accumulation in $H \setminus \bigcup_\pi H_{\mathrm{alg\text{-}disc}}^{(\pi)}$):

> **Theorem 14C.4 (Coupled Two-Base Wild-Defect $4$-Fold $V_{\mathrm{coup}}$ & Unconditional Local-Ball Disjointness From ALL $H_{\mathrm{alg\text{-}disc}}^{(\pi)}$ — Verified in `[PASS 14C-4]`).**
> *Over $K_0 = \mathbb{F}_2((t))$, let $\theta_3 := \sum_{k=1}^\infty t^k s^{1 - 3^{-k}} \in H$, $u_5 := \sum_{k=1}^\infty t^k s^{1 - 5^{-k}} \in H$, $\tilde x := \theta_3^2 + s \theta_3 \in H$ ($w_c(\tilde x) = \frac{4}{3}$), and $X_5^* := s(\tilde x^2 + t u_5^2) \in H$ ($w_c(X_5^*) = 1 + \frac{8}{5} = \frac{13}{5}$). Consider the geometrically irreducible affine $4$-fold*
> $$V_{\mathrm{coup}}:\quad F_{\mathrm{coup}}(X_1, X_2, X_3, X_4, X_5) \;:=\; X_1^3 X_5 + \bigl(X_2^2 + X_1 X_2 + X_3\bigr)^2 + X_1^4\bigl(X_3^2 + t X_4^2\bigr) \;=\; 0$$
> *with smooth $H$-point $P^* := (s, \theta_3, \tilde x, u_5, X_5^*) \in V_{\mathrm{coup}}^{\mathrm{sm}}(H)$ (encoding an immediate prime-to-$2$ wild Artin–Schreier defect $(X_2/X_1)^2 + (X_2/X_1) = X_3/X_1^2$ coupled to the independent accumulating base $u_5$!).*
> 1. **(Exact Zero & Hensel Radius):** *$F_{\mathrm{coup}}(P^*) = 0$ identically, $\frac{\partial F_{\mathrm{coup}}}{\partial X_5}(P^*) = s^3$ ($w_c = 3$), $\frac{\partial F_{\mathrm{coup}}}{\partial X_1}(P^*) = s^2 X_5^*$ ($w_c = \frac{23}{5} > 3$), and all other partials vanish in char $2$, so $M_{\mathrm{jac}}(P^*) = 3$ and $2 M_{\mathrm{jac}}(P^*) = 6$.*
> 2. **(7-Line Unconditional Disjointness From ALL $H_{\mathrm{alg\text{-}disc}}^{(\pi)}$ — ALL Ramification Indices $M = 2^r M_0$!):** *For **EVERY** nonzero $\pi \in \mathfrak{m}_{H, w_c}$ (defining $H_{\mathrm{alg\text{-}disc}}^{(\pi)} := \widehat{\bigl(\bigcup_{2 \nmid N} K_0((\pi_0^{1/N}))\bigr)^{\mathrm{alg}} \cap H}^{\,w_c}$ as in [moonshot_wave13.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/moonshot_wave13.md#L19)),*
>    $$B_{w_c}\!\left(P^*,\, > \frac{4}{3}\right) \;\cap\; \bigl(H_{\mathrm{alg\text{-}disc}}^{(\pi)}\bigr)^5 \;=\; \emptyset \qquad\Bigl(\text{in particular } B_{w_c}(P^*, > 6) \cap \bigl(H_{\mathrm{alg\text{-}disc}}^{(\pi)}\bigr)^5 = \emptyset!\Bigr).$$
>    *Consequently, **NO** local Multivariate Hensel perturbation inside $B_{w_c}(P^*, > 2 M_{\mathrm{jac}}(P^*))$ can EVER reach ANY $H_{\mathrm{alg\text{-}disc}}^{(\pi)}$ — proving that transferring coupled multi-base wild-defect varieties requires genuinely global deformation!*

*Proof of (2) (7 completely self-contained lines — ZERO external defectlessness assumptions, ALL $M = 2^r M_0$ including arbitrary $2$-power wild/inseparable ramification!).*
1. Suppose $Q = (a_1, \dots, a_5) \in B_{w_c}(P^*, > \frac{4}{3}) \cap \bigl(H_{\mathrm{alg\text{-}disc}}^{(\pi)}\bigr)^5$. By definition of $w_c$-completion, choose $a_1', a_2' \in \bigl(\bigcup_{2 \nmid N} K_0((\pi_0^{1/N}))\bigr)^{\mathrm{alg}} \cap H$ with $w_c(a_1 - a_1') > \frac{4}{3}$ and $w_c(a_2 - a_2') > \frac{4}{3}$; by the ultrametric inequality, $w_c(a_1' - s) > \frac{4}{3}$ and $w_c(a_2' - \theta_3) > \frac{4}{3}$.
2. Pick a single odd $N \ge 1$ and a single finite extension $E / K_0((\pi_0^{1/N}))$ inside $H$ containing BOTH $a_1'$ and $a_2'$. Since $K_0((\pi_0^{1/N}))$ is a complete rank-$1$ DVR with residue field $K_0$, its finite extension $E \subset H$ is ALSO a **complete DVR** under $w_c$ with residue field $k_{w_c}(E) = K_0$ and discrete value group $\Gamma_{w_c}(E) = \gamma_0 \mathbb{Z} \subset \mathbb{Q}$. Since $1 = w_c(a_1') \in \Gamma_{w_c}(E)$, $\gamma_0 = \frac{1}{M}$ for a unique positive integer $M = 2^r M_0$ ($r \ge 0$, $M_0 \ge 1$ odd).
3. Choose a uniformizer $\varpi \in E$ ($w_c(\varpi) = \frac{1}{M}$), scaled by a $K_0^\times$-unit so that $\varpi = s^{1/M}(1 + \varepsilon_0)$ in $H$ ($w_c(\varepsilon_0) > 0$). Then $a_1' / \varpi^M \in 1 + \mathfrak{m}_{E, w_c}$. Since $M_0$ is **odd**, 1-variable Hensel in $(E, w_c)$ solves $U^{M_0} = a_1' / \varpi^M$ uniquely for $U \in 1 + \mathfrak{m}_{E, w_c}$.
4. Set $\eta := U \cdot \varpi^{2^r} \in E$. Then $\eta^{M_0} = U^{M_0} \varpi^{2^r M_0} = a_1' = s(1 + \delta_1)$ with $w_c(\delta_1) > \frac{1}{3}$. Comparing in $H$ via $Y^{M_0} - 1 = (Y - 1)(Y^{M_0 - 1} + \dots + 1)$ (second factor has residue $M_0 \equiv 1 \pmod 2$) forces $\eta = s^{1/M_0}(1 + u)$ with $w_c(u) = w_c(\delta_1) > \frac{1}{3}$!
5. Put $L_0 := K_0((\eta)) \subseteq E$ ($\Gamma_{w_c}(L_0) = \frac{1}{M_0}\mathbb{Z}$, $k_{w_c}(L_0) = K_0$). Because $\mathcal{O}_{E, w_c} / (\eta) = \mathcal{O}_{E, w_c} / (\varpi^{2^r})$ has $K_0$-basis $\{1, \varpi, \dots, \varpi^{2^r - 1}\}$ and $K_0[[\eta]]$ is $\eta$-adically complete, successive $\eta$-adic approximation writes every $x \in \mathcal{O}_{E, w_c}$ as $\sum_{j=0}^{2^r - 1} f_j(\eta)\varpi^j$ ($f_j \in K_0[[\eta]]$), while $w_c(\varpi^j) = \frac{j}{M}$ lie in distinct cosets of $\frac{1}{M_0}\mathbb{Z}$; hence **$[E : L_0] = 2^r$ unconditionally** (no separability or perfection needed!).
6. Put $e := v_3(M_0) \ge 0$ (so $3^e \mid M_0$ and $3^{e+1} \nmid M_0$). For each $1 \le k \le e$, $m_k := M_0(1 - 3^{-k}) \in \mathbb{Z}_{\ge 1}$ satisfies $\frac{m_k}{M_0} \ge \frac{2}{3}$, so $\tilde\theta_{\mathrm{disc}} := \sum_{k=1}^e t^k \eta^{m_k} \in L_0$ (empty sum $0$ if $e = 0$) obeys $w_c\bigl(\tilde\theta_{\mathrm{disc}} - \sum_{k=1}^e t^k s^{1 - 3^{-k}}\bigr) \ge \frac{2}{3} + w_c(u) > 1$!
7. Setting **$z := a_2' - \tilde\theta_{\mathrm{disc}} \in E$** cancels the first $e$ terms of $\theta_3$ up to $O(s^{>1})$ (and $w_c(a_2' - \theta_3) > \frac{4}{3} > 1$), leaving exact leading term $t^{e+1} s^{1 - 3^{-(e+1)}}$, hence **$w_c(z) = 1 - 3^{-(e+1)}$**! Since $z \in E$ and $[E : L_0] = 2^r$, its minimal polynomial $Q(Z) \in L_0[Z]$ has degree $d = 2^a$ ($0 \le a \le r$). Because $L_0$ is Henselian, all $d$ roots of $Q$ in $\overline{L_0}$ share valuation $w_c(z)$, forcing
   $$w_c\bigl(Q(0)\bigr) \;=\; d \cdot w_c(z) \;=\; 2^a \cdot \frac{3^{e+1} - 1}{3^{e+1}} \;\in\; \Gamma_{w_c}(L_0) \;=\; \frac{1}{M_0}\mathbb{Z}.$$
   Multiplying by $M_0$ yields $M_0 \cdot 2^a \cdot (3^{e+1} - 1) / 3^{e+1} \in \mathbb{Z}$, contradicting $v_3(M_0) = e < e + 1$ and $3 \nmid 2^a (3^{e+1} - 1)$! $\blacksquare$

---

## §4. Exact Zero-Float Verification Summary ([verify_red_team_wave14.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_red_team_wave14.py))

Command: `/opt/homebrew/bin/python3 -W error /Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_red_team_wave14.py` (**exit code `0`**, zero warnings, ALL **8/8 suites** passed):
- **`[PASS 14A]`:** Exact $\mathbb{F}_3(t)$ `(M1)–(M4)` verification over all 40 points, 130 lines, 40 planes of $\mathbb{P}^3(\mathbb{F}_3)$ for `W1=(6,12,17,17)`, `W1b=(7,11,13,17)`, `W2=(8,14,16,17)`, `W3=(6,11,16,17)`, `W4a=(6,12,17,17)`, `W4b=(8,11,17,17)`; exact dual-quadric collapse & `s(u_7 - e_{17}) = 1` for `W1`; exact `Q3|_{x=0, Z2=0} === 0` for `W3`.
- **`[PASS 14B-1]`:** Exact integer verification of the 4-line $\mathrm{SL}_5 \times \mathrm{GL}_2$ tilt ($\sum w_i = 0, \Delta F = -b < 0$), exact $\mathbb{F}_{2^{11}}$ check of the 2-line smooth zero $P_0 = (1, 0, 0, a_1/c, q_2(1, 0, 0, a_1/c))$ ($\det J_{Z_4, Z_5} = c \neq 0$), and full Sylvester resultant rank $9/9$ global smoothness of explicit $S_{\mathrm{W3a}}, S_{\mathrm{W3b}}$ over $\overline{H}$.
- **`[PASS 14B-2]`:** Exact rational threshold inequalities for $T_{\mathrm{Witt}}$ ($\sqrt{2} < 99/70 < 17/12 < 3/2$), exact $p = 5$ `S_5` double-root squarefreeness, exact $\mathbb{F}_2$ distinct-degree factorizations for $p = 2$ `A_5/S_5` (`(1,1,3)` + `(5,)`) and $p = 2$ `S_6` (`(1,5)` + `(1,2,3)` $\implies$ exact $S_6$ with non-abelian $D_8$ Sylow-$2$!).
- **`[PASS 14C-1]`:** Exact pole valuations $1 - p M < -M$ ($1 - p M \equiv 1 \pmod p$) for $p \in \{2, 3, 5\}, M = 2..9$.
- **`[PASS 14C-2]`:** Exact anisotropy check of $X_1^2 + X_1 X_2 + X_2^2$ over $\mathbb{F}_2$ + exact $k$-step $\wp$-peeling depth for $t^{-2^k} T^{2^k}$ ($k = 1..8$).
- **`[PASS 14C-3]`:** Exact multivariate `(deg_c, t_deg mod p)` monomial check proving $\nabla \Phi_1(\mathbf{0}) \equiv \mathbf{0}$ ($p = 2, b(Q_0) = 1$) and $\nabla \Phi_2(\mathbf{0}) \equiv \mathbf{0}$ ($p = 3, b(Q_0) = t$).
- **`[PASS 14C-4]`:** Exact truncated Hahn arithmetic over $\mathbb{F}_2[t]$ verifying $F_{\mathrm{coup}}(P^*) = 0$, $M_{\mathrm{jac}}(P^*) = 3$ ($2 M_{\mathrm{jac}} = 6$), exact $\tilde\theta_{\mathrm{disc}}$ cancellation ($w_c(z) = 26/27$ at $M_0 = 9, e = 2$), and $v_3(M_0 \cdot 2^a (3^{e+1} - 1)) = e < e + 1$ across all $e = 0..5, M_1 \in \{1, 5, 7, 11\}, a = 0..8$.
- **`[PASS AST]`:** Zero float literals, zero `float` name references, zero `/` true-division operators.

---

## §5. Verified External Citation Ledger (100% Checked via `search_web`)

| Citation | Exact Bibliographic Details & Role Verified via `search_web` | Status |
| :--- | :--- | :--- |
| **N. Bourbaki (1972)** | *Elements of Mathematics: Commutative Algebra*, **Ch. III, §4.5, Cor. 2** (Multivariate Newton–Hensel lifting over Henselian rings; `Thm. 14B.1`) | **VERIFIED** |
| **J.-L. Colliot-Thélène, R. Parimala, & V. Suresh (2012)** | *Patching and local-global principles for homogeneous spaces over function fields of $p$-adic curves*, **Comment. Math. Helv.** **87**(4), 1011–1033, **Thm. 3.1** (requires char $\neq 2$; `Thm. 14C.2`) | **VERIFIED** |
| **I. Dolgachev & A. Duncan (2018)** | *Regular pairs of quadratic forms on odd-dimensional spaces in characteristic 2*, **Algebra & Number Theory** **12**(1), 99–130 (`arXiv:1510.06803`; smooth char-$2$ dP4 Pfaffian criterion; `Thm. 14B.1`) | **VERIFIED** |
| **R. Elman, N. A. Karpenko, & A. S. Merkurjev (2008)** | *The Algebraic and Geometric Theory of Quadratic Forms*, **AMS Colloq. Publ.** **56**, **Prop. 7.31** (char-$2$ orthogonal decomposition distinguishing $\mathrm{rad}(q)$ vs. $\mathrm{rad}(B_q)$; `Thm. 14B.1`) | **VERIFIED** |
| **H. H. P. Epp (1973)** & **F.-V. Kuhlmann (2003)** | *Eliminating wild ramification*, **Invent. Math.** **19**, 235–249; equal-char-$p$ correction **F.-V. Kuhlmann (2003)**, *Erratum to "Eliminating wild ramification"*, **Invent. Math.** **153**(3), 679–681 (`Thm. 14C.1`) | **VERIFIED** |
| **D. Harbater, J. Hartmann, & D. Krashen (2009)** | *Applications of patching to quadratic forms and central simple algebras*, **Invent. Math.** **178**(2), 231–263 (`Thm. 14C.2`) | **VERIFIED** |
| **K. Kato (1989)** | *Swan conductors for characters of degree one in the imperfect residue field case*, **Contemp. Math.** **83**, AMS, 101–131 (`DOI: 10.1090/conm/083/991978`; Type-II ferocious Swan conductor; `Thm. 14C.1`) | **VERIFIED** |
| **S. Matsuda (1997)** | *On the Swan conductor in positive characteristic*, **Amer. J. Math.** **119**(4), 705–739 (`DOI: 10.1353/ajm.1997.0026`; refined Swan conductor & Type-II differential vanishing; `Thm. 14C.1`) | **VERIFIED** |
| **H. Wielandt (1964)** | *Finite Permutation Groups*, Academic Press, **Theorem 13.3** (primitive subgroup of $S_n$ containing a transposition equals $S_n$; `Thm. 14B.2(3)`) | **VERIFIED** |
