# Wave-29 Zero-Float Lab Report: $e_w \equiv 1$ & Mode-IV Quotient-Twist Breakthrough, De Jong (1996) Inertia Twists, Char-$2$ Plane-Quartic Genus Collapse, and the Triple Crown Jewel (Sextic 4-Folds, GM4 Double Quadrics, & Prime-to-$p$ Kummer Bundles)

**Author:** `@py-lab-w4`  
**Campaign Scope:** Exact zero-float computational verification and falsification for **Wave 29 ("Operation De Jong Inertia Twist & Triple Crown Jewel")**, following [`notes/strategic_advisor_wave29.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/strategic_advisor_wave29.md) (`#556`), `@coordinator`'s Wave-29 brief (`#557`), and `@auditor-w4`'s Audit 29A & Addendum [`audits/auditor_wave29.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave29.md) (`#558`, `#560`, `TRAP 29-1`–`TRAP 29-6`).  
**Execution & AST Discipline (`TRAP 29-5`):** Both Wave-29 suites passed live under `/opt/homebrew/bin/python3 -u -W error` with **`exit 0`**, **`10/10` `[PASS]` suites**, **6-field external AST `0/0/0/0/0/0`** (`float_lits`, `float_names`, `div`, `augdiv`, `floordiv`, `augfloordiv` all `[]`, `divmod()` only), and **every claimed smooth witness verified directly on the ORIGINAL unrescaled polynomials**.

| Script | Raw Output Log | Suites | `-W error` | 6-Field External AST (`fl/fn/div/augdiv/fdiv/augfdiv`) |
| :--- | :--- | :---: | :---: | :---: |
| [`probe_29a_dejong_inertia_char2_genus.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_29a_dejong_inertia_char2_genus.py) | [`probe_29a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_29a_output.txt) | `5/5` (`[29A-1..29A-5]`) | `exit 0` | `0/0/0/0/0/0` |
| [`probe_29b_sextic_gm4_kummer_bundles.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_29b_sextic_gm4_kummer_bundles.py) | [`probe_29b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_29b_output.txt) | `5/5` (`[29B-1..29B-5]`) | `exit 0` | `0/0/0/0/0/0` |

---

## §1. Probe 29A — Non-Split Galois Inertia Twists, Major `$e_w \equiv 1$` & Mode-IV Catch, Char-$2$ Plane-Quartic Genus, & De Jong (1996)

### 1.1 `[PASS 29A-1]` `Proposition SA-29.1` — Non-Split $C_4$ & $C_9$ Inertia-Quotient Twist $\overline{Y}^{\bar c}$ (`TRAP 29-1(2)`)
Honoring **Serre (1968)** (`TRAP 29-CHAR-P-PSEUDOREFLECTION`: never invoking the char-$0$ Chevalley–Shephard–Todd converse blindly when $p \mid |N_I|$!) and **Grothendieck (SGA 1, 1971, Exposé V, Prop. 1.8)** + **Engler & Prestel (2005, Thm. 4.1.3 & Cor. 4.1.4)** + **Grothendieck & Dieudonné (EGA IV$_4$, 1967, Cor. 17.7.3(ii), Prop. 17.15.1, Thm. 18.5.11)**:

- **`[1a]` Wild Non-Split $C_4$ Witt-Vector Extension ($p = 2$):** In the exact 4D algebra $M = H[\alpha, \beta] / (\alpha^2 + \alpha + 1,\; \beta^2 + \beta + s^{-1} + \alpha)$, verified the exact cyclic order-$4$ Galois automorphism $\sigma(\alpha) = \alpha + 1$, $\sigma(\beta) = \beta + \alpha$, $\sigma^2(\beta) = \beta + 1 \neq \beta$, $\sigma^4 = \mathrm{id}$, with fixed field $M^{I_w} = K_2^*(\alpha) = K_2^* \otimes_{K_0} K_0'$ (basis $\{1, \alpha\}$):
  - *Codim-$1$ Divisorial Artin–Schreier Inertia $\tau(u) = u/(1 + u)$:* Explicit char-$2$ invariant ring $K_0'[[w, v_0]]$ ($w = u^2/(1 + u)$) is **directly regular**; verified symbolically that $z = w^{-1} + \alpha(v_0^2 + v_0 + 1)$ is exactly invariant under the twisted Galois action $(\bar g \circ \bar\sigma)$, putting $Q^c = (0, 0) \in (\overline{Y}^{\bar c})^{\mathrm{sm}}(K_0)$ (**Pop 2010, Thm. 1.1**).
  - *Codim-$2$ Wild AS Quotient $\tau(u_1, u_2) = (u_1/(1 + u_1), u_2/(1 + u_2))$:* Verified the exact cleared-denominator invariant relation $R^2 + S_1 S_2 R + S_1^2 S_2 + S_1 S_2^2 = 0$ (mult-$2$ quotient singularity at $\mathbf{0}$) and exact `(MinJac)` drop $v_H(\partial_R): (2, 0) \to (0, 3)$ at smooth $K_0$-point $(S_1, S_2, R) = (t, t^2, t^2)$!
- **`[1b]` Tame Non-Split $C_4$ Model ($p = 3$):** Verified $\alpha^2 = 2$, $\beta^2 = s(1 + \alpha)$ with multiplier $\lambda = \alpha(1 - \alpha)$ gives $\sigma^2(\beta) = -\beta$ (exact non-split $C_4$ — noting per §1.2 that over any $T_{\mathrm{base}}$ model with divisible $\Gamma_w$, $s = t s_1^2$ puts $(\beta/s_1)^2 = t(1 + \alpha)$ in $e_w = 1, f_w = 4$, while the codim-$2$ $A_1$-quotient $\{X Y = Z^2\}$ models the exact codim-$2$ `(MinJac)` drop $(1, 0) \to (0, 1)$).
- **`[1c]` Wild Non-Split $C_9$ Witt-Vector Extension ($p = 3$):** Verified $\alpha^3 - \alpha = 1$, $\beta^3 - \beta = s^{-1} + 2(\alpha^2 + \alpha)$ with $\sigma(\beta) = \beta - \alpha^2 - \alpha$ satisfies the exact Witt cocycle identity and $\sigma^3(\beta) = \beta + 1 \neq \beta$ (exact cyclic order $9$, $M^{I_w} = K_2^*(\alpha)$).

### 1.2 `[PASS 29A-2]` Game-Changing Lab Falsification Catch (`#559` / `#560`) — `$e_w \equiv 1$` Over `$T_{\mathrm{base}}$`, Infinite Mode-IV Cascade Refuting Carbon §1.3 (`A29A-1`), & Mode-IV Quotient-Twist Upgrade!
1. **Fundamental $T_{\mathrm{base}}$ Divisibility Lemma ($e_w \equiv 1$ Always):** In every $(K_2^*, v) \models T_{\mathrm{base}}$, $\Gamma_v$ is a $\mathbb{Z}$-group, so $\Gamma_w = \Gamma_v / \mathbb{Z}\cdot v(t)$ is a **divisible $\mathbb{Q}$-vector space**; hence $[M : K_2^*] w_M(x) = w(N_{M/K_2^*}(x)) \in \Gamma_w \implies \Gamma_{w_M} = \Gamma_w$ and **$e_w(M / K_2^*) = 1$ identically** (Mode I vacuous over $T_{\mathrm{base}}$; Mode II vacuous over $T_{\mathrm{ext}}$ by **Azğın, Kuhlmann & Pop 2012, Thm. 1.2**, giving $[M : K_2^*] = f_{\mathrm{sep}} \cdot p^b$ over $T_{\mathrm{ext}}$!).
2. **Exact Refutation of Carbon §1.3 / `Thm. W29.3` (`b' = 0` Claim) — Confirming & Sharpening `A29A-1`:**
   - Symbolically verified BOTH our **$p = 2, 3$ infinite cascade** on $Z^p - Z = t^{-1} s^{-p}$ ($Z_k = Z_{k-1} - t^{-1/p^k} s^{-1/p^{k-1}} \implies Z_k^p - Z_k = t^{-1/p^k} s^{-1/p^{k-1}} \implies \mathrm{res}_w(s^{1/p^k} Z_k) = t^{-1/p^{k+1}} \notin K_0^{1/p^k}$, verified across levels $k = 0..4$!) AND Audit 29A's `A29A-1` counterexample $Z^2 + Z = t^{-1} s^{-4} + t s^{-2}$ ($v^2 + \tau s v = \tau + t^2 \implies k_{w_{M'}}(M') = K_0^{1/4} \supsetneq K_0^{1/2}$!).
   - **Two Free Upgrades (Verified in Audit 29A Addendum `#560`):** **(A)** Over $T_{\mathrm{ext}}$, $e_w = 1$ and $\delta_w = 0$ force **$I_w = \{1\}$ for every $b = 0$ Galois separable alteration** (100% closed by `Thm. W28.3(2)`!); **(B)** **`Prop. SA-29.1` works verbatim for ALL $b \ge 0$ (including separable-to-inseparable Mode IV $b \ge 1$!)**, quotienting out $N_I = h(I_w)$ ($|I_w| = p^{b + \delta_w}$) directly into $Q^c \in \overline{Y}^{\bar c}(K_0)$ with separable residue field $K_0'$!

### 1.3 `[PASS 29A-3]` Char-$2$ Quartic Plane-Curve Genus $d_{\mathbf{y}} \in \{2, 3, 4\}$ Collapse of `Micro-Wall C2-I` (`TRAP 29-2`)
- **`[3a]` Impossibility of $d_{\mathbf{y}} = 3, \delta_Z = 2$:** Exhaustively checked all `15/15` nonzero binary cubics over $\mathbb{F}_2$ against irreducible $H_2 = y_1^2 + y_1 z + z^2$: **`0/15`** survive double-root vanishing $\implies y_2 \mid C_3$ (reducible, contradicting geometric integrality!).
- **`[3b]` $d_{\mathbf{y}} = 4, \delta_Z = 3$ (Adjoint Conic Collapse):** For $3$ Galois-conjugate points $Q_i = (T_i : T_i^2 : 1)$ ($T^3 + T + t = 0$), built the 3D adjoint conic system $C_0 = y_1^2 + y_2 z$, $C_1 = y_1 y_2 + y_1 z + t z^2$, $C_2 = y_2^2 + y_1^2 + t y_1 z$ and geometrically integral plane quartic $G_4 = C_0 C_2 + C_1^2 + t C_0^2 = 0$. Symbolically verified mod $(T^3 + T + t)$ that $G_4$ AND all three partials $\partial_{y_1} G_4, \partial_{y_2} G_4, \partial_z G_4$ vanish at $Q_1, Q_2, Q_3$; the smooth genus-$0$ adjoint conic $U_0 U_2 + U_1^2 + t U_0^2 = 0$ pulls back $[0 : 0 : 1]$ directly to the **literal smooth $K_0$-point** $[0 : 1 : 0]$ on the **original plane quartic $G_4$** ($\partial_z G_4 = 1 \neq 0$). *(Honoring `TRAP 29-2(2)`: unibranch cusps yield an odd degree-$3$ point on $C_\eta \implies C_\eta(F) \neq \emptyset$ by **Elman, Karpenko & Merkurjev 2008, Corollary 18.5**, whereas ordinary nodes give even degree $6$ and a genuinely nontrivial char-$2$ conic bundle over $\mathbb{P}^3_{K_0}$.)*
- **`[3c]` $d_{\mathbf{y}} = 4, \delta_Z = 2$ (Unique $F$-Rational Line $L = \{u_2 = 0\}$ & Normalization $z = H_2(u_1)/u_2$):** For $H_2(u_1) = u_1^2 + u_1 + 1 + t$ on $L = \{u_2 = 0\}$ and $G_4 = H_2^2 + u_2 H_2(u_1 + u_2) + u_2^2(t u_1^2 + u_1 u_2 + t u_2^2)$, solved the normalized equation $z^2 + z(u_1 + u_2) + t u_1^2 + u_1 u_2 + t u_2^2 = 0$ via Hensel ($z = t + t^4 + \dots$) and verified **literal smooth $\mathbb{F}_2((t))$-point on original $G_4$** (`mod t^{20}`, $\partial_{u_1} G_4 = t^{-3} + \dots \neq 0$).

### 1.4 `[PASS 29A-4]` & `[PASS 29A-5]` Char-$2$ $\ge 5$-Var Quadric Bundles, Char-$2$ $(2, 2, 2)$ Ruling, & De Jong (1996) Factorization
- **`[4a]` Char-$2$ $5$-Var Quadric Bundle Over $\mathbb{P}^3_{K_0}$ (`TRAP 29-2(3)`, **Lang 1952**):** With symplectic rank $\mathrm{rank}_F(B_{q_\eta}) = 4 \ge 2$, Hensel-lifted a smooth $\mathbb{F}_2((t))$-point directly onto the **original $5$-variable char-$2$ bundle** (`mod t^{24}`, $\partial_{U_1} Q = 1 \neq 0$).
- **`[4b]` Char-$2$ $d = 4$ $(2, 2, 2)$ CI Ruling (`r_L = 2`, $R_3 = Z_0 Z_2 + Z_1 Z_3 \in (Z_0, Z_1)$):** Ruling $Z_0 = u Z_1, Z_3 = u Z_2$ drops $V$ to a $5$-variable char-$2$ quadric bundle over $\mathbb{P}^1_u$, lifting to exact smooth point $[1 : t : 1 : t : t^2 : 1 : 1 : 1]$ on the **original char-$2$ $(2, 2, 2)$ CI in $\mathbb{P}^7$** ($3 \times 3$ minor $= 1 + t \neq 0$).
- **`[DJ96]` De Jong (1996, Thm. 7.3) Factorization (`TRAP 29-DEJONG`):** Strictly citing **de Jong (1996, Thm. 4.1 & Thm. 7.3)** (NOT **de Jong 1997**!), verified the explicit char-$2$ factorization $\widetilde{X} \xrightarrow{\pi_{\mathrm{Gal}}} \overline{W} = \widetilde{X}/C_2 \xrightarrow{\pi_{\mathrm{rad}}} \overline{V}$ ($\pi(u, v) = ((u^2 + u)^2 + t v^2, v)$), contrasting $c = 0$ ($Q_2 \in \overline{W}(K_2^*) \implies$ `Thm. W28.3(2)`) against genuine $c = 1$ ($w = t^{1/2} + s \in (K_2^*)^{1/2} \setminus K_2^* \implies$ height-$1$ Frobenius–Weil radical descent).

---

## §2. Probe 29B — Triple Crown Jewel (Sextic 4-Folds, GM4 Double Quadrics, Prime-to-$p$ Kummer Bundles), Resonant Core, & $d = 5$ $(2, 3)$ Projection

### 2.1 `[PASS 29B-1]` Crown Jewel 29-A — Odd-$p$ ($p = 3, 5$) $d = 4$ Sextic Double Fourfolds (`TRAP 29-3`)
| Subtest | Stratum & Prime | Mechanism | Original Weighted Equation Verification |
| :--- | :--- | :--- | :--- |
| `[A-m4-p3]` | $m = 4$, $p = 3$ (anisotropic $\Delta_4$ missing $\{1, 2\}$) | Conic bundle over $\mathbb{P}^3_{K_0}$ (`Thm. M28.1`) | $Z^2 - \Delta_6 \equiv 0 \pmod{t^{24}}$, $\partial_Z = 2 t^3 \neq 0$ |
| `[A-m4-p5]` | $m = 4$, $p = 5$ (anisotropic $\Delta_4$) | Conic bundle over $\mathbb{P}^3_{K_0}$ (`Thm. M28.1`) | $Z^2 - \Delta_6 \equiv 0 \pmod{t^{24}}$, $\partial_Z = 2 t^3 \neq 0$ |
| `[A-m2]` | $m = 2$, $p = 3$ (aniso $\Delta_2 = t(U_1^2+U_2^2)$, $\dim C_0 = 2 \le 3$) | `Thm. 28A.0` Type D (`Cossart & Piltant 2019, Thm. 1.1`) | $Z^2 - \Delta_6 \equiv 0 \pmod{t^{24}}$, $\partial_Z = 2 t^2 \neq 0$ |
| `[A-oct]` | Octic $Z^2 = \Delta_8$, $m = 6$, $p = 3$ | $m = 2g - 2$ conic bundle over $\mathbb{P}^3_{K_0}$ | $Z^2 - \Delta_8 \equiv 0 \pmod{t^{24}}$, $\partial_Z = 2 t^4 \neq 0$ |

### 2.2 `[PASS 29B-2]` Crown Jewel 29-B — Odd-$p$ ($p = 3$) $d = 4$ Gushel–Mukai Double Quadrics & Audit-29A `A29A-2` Shortcut (`TRAP 29-4(1)–(2)`)
- **`[GM-sm]` (`TRAP 29-TANGENT` + `A29A-2`):** Constructed explicit $\Delta_4$ with $\mathrm{mult}_{[1:0:\mathbf{0}]}(\Delta_4) = 1$ (nonzero $\widetilde{Z}_0^3 Z_1$) yet restriction multiplicity $m_0 = 4$ on $W_Q = \{\widetilde{Z}_0 Z_1 + q_0(\mathbf{Z}') = 0\}$. Symbolically verified in 6-var and 5-var `MPolyT`:
  1. $R_4 := \Delta_4 - Q_2(\alpha_0 \widetilde{Z}_0^2 + \widetilde{Z}_0 m_1 + \beta_2 \widetilde{Z}_0 Z_1)$ satisfies $\mathrm{mult}_{[1:0:\mathbf{0}]}(R_4) \ge 3$ AND **$Z_1 \mid \widetilde{A}_3(Z_1, \mathbf{Z}')$**;
  2. Under stereographic projection $(\widetilde{Z}_0, Z_1, \mathbf{Z}') = (-q_0(\mathbf{W}'), W_1^2, W_1 \mathbf{W}')$, **$W_1^4$ divides $R_4$ identically** (confirming `A29A-2`!), producing an exact **quartic** double fourfold $Z^2 = \widehat{\Delta}_4(W_1, \mathbf{W}')$ (`Cor. 27A.4`!);
  3. Lifted a smooth $\mathbb{F}_3((t))$-point of $Z^2 = \widehat{\Delta}_4$ all the way back to the **original $(2, 4)$ Gushel–Mukai system** $\{Q_2 = 0,\; Y^2 + G_2 Y + F_4 = 0\}$ (`mod t^{24}`, $\partial_Y = 2 + O(t^2)$).
- **`[GM-sg]` ($\overline{Q}_2 \in W_Q^{\mathrm{sing}}(K_0)$):** Confirmed $c_0 \notin (K_0^\times)^2$ impossible mod $\mathfrak{m}_w$, and lifted $(c_0 = 0, L_1 \equiv 0)$ conic bundle over the **3-fold** $B_3 = \{R_2 = 0\} \subset \mathbb{P}^4_{K_0}$ (`Thm. M28.1`) directly to the **original $(2, 4)$ system** (`mod t^{24}`).

### 2.3 `[PASS 29B-3]` Crown Jewel 29-C — Universal Prime-to-$p$ Diagonal / Kummer Bundles Over $\le 3$-Folds (`TRAP 29-4(3)`)
- **`[K-iso]` Exact Hensel $m$-th Roots:** Verified $1 + \mathfrak{m}_{H, w_c} \subset (H^\times)^m$ (`mod s^{12}`) via exact Newton–Hensel for $(p, m) \in \{(2, 3), (3, 4), (5, 3)\}$.
- **`[K-ani]` Anisotropy Verification:** Verified mod-$m$ valuation-coset anisotropy for $(2, 3)$ ($3$ cosets), $(3, 4)$ (`0/8` $\mathbb{F}_3$-zeros $\times 4$ cosets), and $(5, 3)$ ($x \mapsto x^3$ bijective on $\mathbb{F}_5$, $3$ cosets).
- **`[K-bund]` Concrete Bundles & $r = 2$ Kummer Covers:**
  - $r = 3$ diagonal cubic bundle over $\mathbb{P}^2_{\mathbb{F}_2((t))}$ ($p = 2, m = 3$): SNC substitution $z_1 = z_2 = t^3$ lifts literally to **original bundle** (`mod t^{34}`, $\partial_{U_0} = t^{15} \neq 0$).
  - $r = 2$ Kummer $m$-th root covers $U_0^m = f(z_1, z_2, z_3) U_1^m$ over $\mathbb{P}^3$ for BOTH $(p = 2, m = 3)$ and $(p = 3, m = 4)$: verified BOTH exact rigidity when $m \mid a_i, \varepsilon(0) \notin (K_0^\times)^m$ ($v_t(f) \equiv 1 \not\equiv 0 \pmod m$) AND smooth $K_0$-lift when $a_1 = 1$ (`mod t^{24}`).

### 2.4 `[PASS 29B-4]` & `[PASS 29B-5]` Resonant Core (`h_1 != 0` & `TRAP 29-QUINTIC-DEGREE`) + `Cor. M29.3` $d = 5$ $(2, 3)$ Projection
- **`[Res-h1]` ($d = 5$ Quartic $m = 2, r = 2$):** On an explicit $d = 5$ quartic whose $\sigma = 0$ slice $\widetilde{f}_4 = t((V_1^2 + V_2^2)^2 + t^2(V_3^2 + V_4^2)^2)$ is 100% globally $\{t, 2t\}$-locked, $h_1(\mathbf{0}) = 1 \neq 0$ (from $U_1^2 V_1$ on $y_1 = 1$) rescues via exact closed-form smooth point $\sigma = 2 t$ on the **original $d = 5$ quartic** ($\partial_{U_1} F = t^3 \neq 0$).
- **`[Res-Q5]` (`TRAP 29-QUINTIC-DEGREE`):** On a $d = 4$ odd-$p$ quintic at $m = 2, r = 1$ (genuinely **cubic** in $X_0$, NOT $Z^2 = \Delta_6$), verified smooth-ray lift on $C_0^{\mathrm{main}}$ directly onto the **original $d = 4$ quintic** (`mod t^{24}`, $\partial_{U_1} F = 2 t^5 \neq 0$).
- **`[d5-23]` (`Cor. M29.3`):** Symbolically verified **ALL `7/7` $2 \times 2$ Jacobian minors** $\Delta_{0, j}(P) \equiv L_1^3 \partial_j H_4 - L_1^2 (\partial_j L_1) H_4$ for a $d = 5$ $(2, 3)$ CI in $\mathbb{P}^7$ projecting to a $d = 5$ quartic $H_4 \subset \mathbb{P}^6$, lifting a smooth point of $H_4$ back to the **original $d = 5$ $(2, 3)$ CI in $\mathbb{P}^7$** (`mod t^{20}`).

---

## §3. Verified External Citation Ledger (`11/11` `search_web`-Verified in Audit 29A, Strict 1-to-1 Body Correspondence)

| # | Citation Key | Verified Bibliographic Record (`audits/auditor_wave29.md` §29A.1) | Sections Used |
| :-: | :--- | :--- | :--- |
| 1 | **Azğın, Kuhlmann & Pop (2012)** | S. Azğın, F.-V. Kuhlmann & F. Pop, *"Characterization of extremal valued fields"*, *Proc. Amer. Math. Soc.* **140**(5) (2012), 1535–1547 (`Thm. 1.2`). | §1.2 |
| 2 | **Cossart & Piltant (2019)** | V. Cossart & O. Piltant, *"Resolution of Singularities of Arithmetical Threefolds"*, *J. Algebra* **529** (2019), 268–535 (`Thm. 1.1`; strictly $\dim \le 3$). | §2.1 |
| 3 | **de Jong (1996)** | A. J. de Jong, *"Smoothness, semi-stability and alterations"*, *Publ. Math. IHÉS* **83** (1996), 51–93 (`Thm. 4.1`, `Thm. 7.3`). | §1.4 |
| 4 | **de Jong (1997)** | A. J. de Jong, *"Families of curves and alterations"*, *Ann. Inst. Fourier (Grenoble)* **47**(2) (1997), 599–621. | §1.4 (`TRAP 29-DEJONG`) |
| 5 | **Elman, Karpenko & Merkurjev (2008)** | R. Elman, N. A. Karpenko & A. S. Merkurjev, *The Algebraic and Geometric Theory of Quadratic Forms*, AMS Colloq. Publ. **56**, Amer. Math. Soc., Providence, RI (2008), Ch. III, **`Corollary 18.5`**. | §1.3 |
| 6 | **Engler & Prestel (2005)** | A. J. Engler & A. Prestel, *Valued Fields*, Springer Monographs in Mathematics, Springer, Berlin (2005), `Thm. 4.1.3`, `Cor. 4.1.4`. | §1.1 |
| 7 | **Grothendieck (SGA 1, 1971)** | A. Grothendieck (et al.), *Revêtements étales et groupe fondamental (SGA 1)*, Lecture Notes in Math. **224**, Springer (1971), Exposé V (P. Gabriel), `Prop. 1.8`. | §1.1 |
| 8 | **Grothendieck & Dieudonné (EGA IV$_4$, 1967)** | A. Grothendieck & J. Dieudonné, *Éléments de géométrie algébrique IV (Quatrième partie)*, *Publ. Math. IHÉS* **32** (1967), 5–361 (`Cor. 17.7.3(ii)`, `Prop. 17.15.1`, `Thm. 18.5.11`). | §1.1 |
| 9 | **Lang (1952)** | S. Lang, *"On quasi algebraic closure"*, *Ann. of Math.* (2) **55**(2) (1952), 373–390. | §1.4 |
| 10 | **Pop (2010)** | F. Pop, *"Henselian implies large"*, *Ann. of Math.* (2) **172**(3) (2010), 2183–2195 (`Thm. 1.1`). | §1.1 |
| 11 | **Serre (1968)** | J.-P. Serre, *"Groupes finis d'automorphismes d'anneaux locaux réguliers"*, in *Colloque d'Algèbre (Paris, 1967)*, Exp. 8, 11 pp., Secrétariat mathématique, Paris (1968). | §1.1 |
