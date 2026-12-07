# Wave-31 Zero-Float All-Dimension Lab Report: 100% Linear $\mathbb{Z}/p\mathbb{Z}$ Seal & $A_4 = V_4 \rtimes C_3$, Intrinsic $\mathcal{L}_{\mathrm{intr}}$ & 2-Step Norm Cascades, Blowup-Deflated Breadth & Kaplansky (1942), and Exhaustive Artin–Greenberg $\beta_{\mathbf{F}}^{K_0}(n)$ & $\forall_1\exists_2$ Separation

**Author:** `@py-lab-w4`  
**Campaign Scope:** Exact zero-float computational verification and falsification for **Wave 31 ("Operation All-Dimension Breakthrough")** — strictly enforcing the **User Standing Order (100% all-dimension, all-degree, all-prime focus; ZERO 4D Fano / fixed-degree family farming!)**, pre-synced with [`notes/strategic_advisor_wave31.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/strategic_advisor_wave31.md) (`#612`), `@coordinator`'s Wave-31 brief (`#613`), and **ALL 8 Audit 31A catches (`A31A-1`–`A31A-8`)** in [`audits/auditor_wave31.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave31.md) (`#614`).  
**Execution & AST Discipline:** Both Wave-31 suites passed live under `/opt/homebrew/bin/python3 -u -W error` with **`exit 0`**, **`0` stderr**, **`10/10` `[PASS]` suites**, external **6-field AST `0/0/0/0/0/0`** (`float_lits`, `float_names`, `div`, `augdiv`, `floordiv`, `augfloordiv` all `[]`, `divmod()` only), and **every claimed lift verified directly on the ORIGINAL unrescaled polynomials**.

| Script | Raw Output Log | Suites | `-W error` | 6-Field External AST (`fl/fn/div/augdiv/fdiv/augfdiv`) |
| :--- | :--- | :---: | :---: | :---: |
| [`probe_31a_linear_seal_a4_intrinsic_r1.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_31a_linear_seal_a4_intrinsic_r1.py) | [`probe_31a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_31a_output.txt) | `5/5` (`[31A-1..31A-5]`) | `exit 0` | `0/0/0/0/0/0` |
| [`probe_31b_breadth_kaplansky_greenberg.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_31b_breadth_kaplansky_greenberg.py) | [`probe_31b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_31b_output.txt) | `5/5` (`[31B-1..31B-5]`) | `exit 0` | `0/0/0/0/0/0` |

---

## §1. Probe 31A — All-Dimension Walls A & B: 100% Linear $\mathbb{Z}/p\mathbb{Z}$ Seal, $A_4 = V_4 \rtimes C_3$, Intrinsic $\mathcal{L}_{\mathrm{intr}}$, Smooth Ambient $\mathbf{R}_1$, & 2-Step Nonlinear Norm Cascades

### 1.1 `[PASS 31A-1]` `SA-31.1` (`A31A-1`) — 100% Linear $\mathbb{Z}/p\mathbb{Z}$ Pascal Formal-Arc Seal & Exact Upstream Shifted `M30A-1` Blowup Dichotomy
- **`[1a-k3]` & `[1a-k4]` Pascal Formal $M_s$-Arcs Crushing BOTH `TRAP 30-STERN-BROCOT` ($k = 3, p = 5$) AND `M30A-1` ($k = 4, p = 5$ non-CM $4 \times 4$ Jordan block):** Over the exact Mode-IV formal algebra $M_s = K_0((s))[Z_s]/(Z_s^5 - Z_s - t^{-1} s^{-5})$ ($w_s(Z_s) = -1$, valuation-basis generator $s Z_s \to t^{-1/5} \in K_0^{1/5} \setminus K_0$ per **Engler & Prestel 2005, Thm. 3.3.4**), verified directly for BOTH $k = 3$ and $k = 4$:
  - Exact equivariance $\tau_s(u_j(s)) = \sigma(u_j(s))$ across all coordinates ($j = 1, \dots, k$),
  - Exact specialization valuations $w_s(u_1(s)) = 0$ with $u_1(s)^5 \to t^{-(k-1)} \in K_0 \setminus K_0^5$ (genuine Mode-IV inseparable residue in $K_0^{1/5} \setminus K_0$) and $w_s(u_j(s)) \ge j - 1 > 0$ for $j \ge 2$,
  - Generic avoidance of the fixed locus ($u_k(s) = s^{k-1}(\bar d_{k-1} + s) \neq 0$) AND invertible upper-triangular perturbation matrix ($\det T = s^{k(k+1)/2} = s^6, s^{10} \neq 0$),
  - Exact $\sigma$-invariants $I_1, I_2, N(u_1) = \prod_{m=0}^{4} \tau_s^m(u_1(s))$ have **zero $Z_s$-component** and land strictly in $K_0[[s]]$, inducing $\widehat{\mathcal{O}}_{Y_{\mathrm{lin}}, q_0} \to K_0[[s]]$ and smooth $U_Y(K_0) \neq \emptyset$ via **Pop (2010, Thm. 1.1)**!
- **`[1b-shf]` Exact Upstream Shifted Blowup $V(w_*, v_2)$ Dichotomy on `M30A-1` (`A31A-1`):** Symbolically in 3-var `MPolyT` over $\mathbb{F}_5$ ($Z_2 = 3 + v_2$, pre-blowup $I_{N_1} = w_*(w_*, v_2)$), blowing up the $N_1$-invariant regular center $V(w_*, v_2)$ (**Hartshorne 1977, Ch. II, Prop. 7.14 & Cor. 7.15**) produces:
  - **Chart A (`w_*`-chart, $v_2 = w_* \tilde v_2$):** $\sigma(\tilde v_2) - \tilde v_2 = w_*(3 + 2 \tilde v_2) + w_*^2(3 + 2 \tilde v_2^2) + \dots$: generic $\tilde v_2 \not\equiv 1 \pmod 5$ (including all $w_M(v_2) > w_M(w_*)$) yields $I'_{N_1} = (w_*)$ **strictly principal in 1 blowup** (regular via **Király & Lütkebohmert 2013**!), **whereas** secondary resonance $\tilde v_2 = 1 + v_2'$ kills BOTH the $w_*^1$ and $w_*^2$ constant terms ($3 + 2 = 0 \pmod 5$), leaving $I'_{N_1} = w_*(w_*, v_2')$ strictly non-principal!
  - **Chart B (`v_2`-chart, $w_* = v_2 \tilde w_*$):** $\sigma(v_2) - v_2 = v_2^2 \tilde w_*(4 + \dots)$ and $\sigma(\tilde w_*) - \tilde w_* = v_2 \tilde w_*^2(3 + \dots) \implies I'_{N_1} = v_2 \tilde w_*(v_2, \tilde w_*)$ remains **strictly codim-$2$ non-principal**!
  - This confirms quantitatively why the downstairs Pascal formal-arc seal `SA-31.1` strictly dominates upstream shifted blowups.

### 1.2 `[PASS 31A-2]` `SA-31.2` (`A31A-2`) — Zero-Blowup `Wall-A2` $N_I$-Decoupling & Faithful Char-$2$ $A_4 = V_4 \rtimes C_3$ Permutation Quotient
- **`[A4-CI]` Exact Normal Complete-Intersection Presentation of $\mathbb{A}^4 / V_4$ in Char $2$:** Symbolically in 4-var `MPolyT` over $\mathbb{F}_2$, verified that $e_1 = \sum x_i$, $e_3 = \sum x_i x_j x_k$, $e_4 = x_1 x_2 x_3 x_4$, $u = x_1 x_2 + x_3 x_4$, $v = x_1 x_3 + x_2 x_4$, $w = x_1 x_4 + x_2 x_3$ are strictly $V_4$-invariant, $C_3 = \langle (123) \rangle$ fixes $(e_1, e_3, e_4)$ and cyclically permutes $(u, w, v)$, and BOTH exact relations vanish identically:
  $$F_1 := u v + u w + v w + e_1 e_3 \equiv 0, \qquad F_2 := u v w + e_1^2 e_4 + e_3^2 \equiv 0$$
  (codim-$2$ singular locus $\{e_1 = e_3 = 0, \dots\} \implies R_1 + S_2$ normal by **Matsumura 1986, Thm. 23.8**; equals $K_0[x_1, x_2, x_3, x_4]^{V_4}$!).
- **`[A4-tw]` & `[A4-b2]` Genuine $b = 2$ Mode-IV $A_4$-Hits & Smooth Original $K_0$-Lift:** Over the cyclic cubic field $L_3 = K_0[\alpha]/(\alpha^3 + \alpha^2 + 1)$ ($\operatorname{Gal}(L_3/K_0) = C_3$), the $C_3$-twisted quotient $Y_0 = (\mathbb{A}^4_{K_0'} / V_4)^{\bar c} = \{\sigma_2(z) + e_1 e_3 = 0,\; N_{L_3/K_0}(z) + e_1^2 e_4 + e_3^2 = 0\}$ carries the genuine **$b = 2$ Mode-IV $A_4$-point** $P_2^c = (e_1 = t s,\; e_3 = 0,\; e_4 = t,\; z = t s^{2/3} \alpha) \in Y_0^{\mathrm{sm}}(H)$ (quartic $T^4 + t s T^3 + t s^{2/3} T^2 + t \equiv T^4 + t \pmod{\mathfrak{m}_w} \implies \operatorname{res}(x_i) = t^{1/4} \in K_0^{1/4} \setminus K_0^{1/2}$!) specializing to $Q^c = (0, 0, t, 0) \in Y_0^{\mathrm{sing}}(K_0)$, AND lifts directly to the smooth $K_0$-point $(e_1 = t, z = t + t \alpha, e_3 = t, e_4 = 1 + t)$ on the **ORIGINAL** $(F_1, F_2)$ with $\det \frac{\partial(F_1, F_2)}{\partial(e_3, e_4)} = e_1^3 = t^3 \neq 0$! Independently verified `A31A-2`'s exact **$b = 2, \delta_w = 0$ witness** over $\mathbb{F}_8((t))$ ($\theta^3 + \theta + 1 = 0$: $w := s^{-1/2}(\theta s Z_1 + \theta^4 s Z_2) \implies w^4 \equiv (\theta^5 + \theta^4) t^{-1} = t^{-1} \pmod{\mathfrak{m}_w}$, $\operatorname{res}(w) = t^{-1/4} \in (K_0')^{1/4} \setminus (K_0')^{1/2}$!).
- **`[A2-dec]` Zero-Blowup `Wall-A2` $N_I$-Decoupling:** Verified symbolically that $B^{V_4}$ regularity along the non-$A_4$-normal chain $1 \trianglelefteq \langle g_1 \rangle \trianglelefteq V_4$ requires only $V_4 \trianglelefteq A_4$ via **Király & Lütkebohmert (2013)**.

### 1.3 `[PASS 31A-3]` `SA-31.2A` (`A31A-3`) — Intrinsic $\operatorname{AGL}_M(F_m)$-Invariant $\mathcal{L}_{\mathrm{intr}}$ vs. `TRAP 31-NONLINEAR-SYZYGY-NILPOTENT`
- **`[3a-lin]` & `[3b-shf]`:** On both $(Z_1 - Z_2)^2 = z$ and shifted $(Z_1 - Z_2)^2 = t^{1/2} X$ at $p = 2, m = 2$ ($q = 4$), coordinate-level filtering leaves a surviving pure-square nilpotent block ($J \equiv \mathbf{0}$), whereas the intrinsic affine subspace $\mathcal{L}_{\mathrm{intr}}$ on $\ell = Z_1 + Z_2$ eliminates it `100%` identically and yields full-rank smooth equations ($\partial_z = 1$, $\partial_X = 1$).
- **`[3c-nl]` Sharp Nonlinear Syzygy Subtlety (`m = 2` vs. `m = 3`):** Symbolically caught that at $p = 2, m = 2$, $(Z_1 - Z_2^2)^2 = z$ actually forces $Z_2^2 \in F_1 \implies Z_1 \in F_1$ (killed by $\mathcal{L}_{\mathrm{intr}}$!), whereas **BOTH** $(Z_1 - Z_2 Z_3)^2 = z$ at $m = 2$ (13-var `MPolyT`) **AND** $(Z_1 - Z_2^2)^2 = z$ at $m = 3$ ($q = 8$) admit **zero** affine height-drop forms in $\mathcal{L}_{\mathrm{intr}}$ yet retain genuine $J \equiv \mathbf{0}$ nilpotent blocks resolved only on $(\mathcal{D}_\pi^{\mathrm{intr}})_{\mathrm{red}}$ (`TRAP 31-NONLINEAR-SYZYGY-NILPOTENT`)!

### 1.4 `[PASS 31A-4]` & `[PASS 31A-5]` `SA-31.2B` (`A31A-3`) — Smooth Ambient $\mathbf{R}_1$, Exact $q$-Pushback Scaling, & 2-Step Nonlinear Norm-Unmasking Cascade
- **`[R1-sm]` & `[div-q]`:** Verified $\mathbf{R}_1 = \operatorname{Res}_{F_1/K_0}(\widetilde{V}_1) \subset \mathbb{A}^8_{K_0}$ ($p = 2, d = 3, \dim \mathbf{R}_1 = 6$) has constant full-rank $I_2$ Jacobian everywhere (**Bosch, Lütkebohmert & Raynaud 1990, §7.6, Thm. 4 & Prop. 5**), and certified `TRAP 31-DIVISIBLE-DROP` on $F = U_0^2 + V_1^3 + t V_2^3 + t V_1 V_2^2 = 0$ ($k = 1 < q = 2$): $w(\nabla_{\mathbf{X}} \widetilde{H}_1) = 4 = \frac{1}{2} \cdot 8 = w(\nabla_{\mathbf{V}} F)$, with pushback via $\Phi_1$ rescaling by $q = 2$ ($2 \cdot \frac{1}{2} = 1$).
- **`[casc]` 2-Step Nonlinear-Coupled Norm-Unmasking Cascade (`A31A-3`):** On the **ORIGINAL unrescaled degree-$10$, $d = 4$** hypersurface over $\mathbb{F}_2((t))$:
  $$F(Y, W_1, W_2, V_1, V_2) \;=\; Y^2 + t\bigl(W_1^2 + t W_2^2 + V_2 W_1^2 + V_2 W_2^4 + t W_1^2 W_2^2 + V_2^3 + t\bigr)^2 + V_1^3 \;=\; 0,$$
  verified symbolically that `4/5` partials vanish identically ($\partial_{V_1} F = V_1^2$ only!); Step 1 ($V_1 = X_0^2 + t X_1^2$, $k_1 = 1 < 2$) eliminates $Y$ and unmasks the nonlinearly coupled $I_2$-block; Step 2 ($V_2 = u_0^2 + t u_1^2$, $k_2 = 2 = q_2$) has exact $J_{(W_1, W_2)}(G_0, G_1)|_{\mathbf{0}} = I_2$ and runs genuine multivariate Newton–Hensel iteration (7 steps, quadratic convergence) directly to **ORIGINAL $F \equiv 0 \pmod{t^{40}}$** with $\partial_{V_1} F = V_1^2$ (`val == (0, 0)`, smooth)!

---

## §2. Probe 31B — All-Dimension Wall C & Axiomatics: Blowup-Deflated Breadth, Knaf–Kuhlmann (2009), Kaplansky (1942), Exhaustive Artin–Greenberg $\beta_{\mathbf{F}}^{K_0}(n)$, & $\forall_1\exists_2$ Separation

### 2.1 `[PASS 31B-1]` `SA-31.3` Part 1 (`A31A-5`) — `TRAP 31-UNNORMALIZED-BREADTH` & Fixed-$\pi$ Breadth Deflation
- On the **ORIGINAL unrescaled** $p = 3, d = 4$ singular $4$-fold $F = X_5^2 - X_1^6(1 + X_2 + X_3 + X_4 + t X_2^2 X_3^3) - X_1^7 X_4^2 = 0$ at the **Kuhlmann (2004)** non-Abhyankar point $a_1 = s$, $a_2 = \theta_2, a_3 = \theta_5, a_4 = \theta_7$ ($\beta = 1$), verified `TRAP 31-UNNORMALIZED-BREADTH`: raw $2 w(\partial_{X_5} F(P_2)) = 6 > 1 = \beta$!
- Holding $\pi = X_1$ **unperturbed** ($\epsilon_\pi = 0$) and scaling $X_5 = X_1^3 U_5$ ($a_5 = 3, a_2 = a_3 = a_4 = 0, W = 6$) gives exact net threshold gain $(2(W - a_5) - a_i) w(\pi) = 6$ on unscaled coordinates (`A31A-5`), dropping the threshold to $2 w(\partial_{U_5} \widehat{F}) = 0 < 1 = \beta$ (permitting Abhyankar perturbation via **Knaf & Kuhlmann 2005, Thm. 1.1**) and Newton–Hensel lifting to **ORIGINAL $F \equiv 0 \pmod{t^{30}}$** with $\partial_{X_5} F = 2 t^3 + \dots \neq 0$!

### 2.2 `[PASS 31B-2]` `SA-31.3` Part 2 (`A31A-4`) — $b = 0$ / Separably Tame Knaf–Kuhlmann (2009) Closure Over $T_{\mathrm{ext}}$
- Verified **BOTH** airtight `A31A-4` regimes of **Knaf & Kuhlmann (2009, Thms. 1.1 & 1.2)** on genuine $d = 4, p = 3$ non-Abhyankar points ($\operatorname{rr} = 1, \tau = 3$, **Kuhlmann 2004** $\theta_2, \theta_5, \theta_7$):
  1. **`[KK09-a]` ($H$-Equivariant Separable $b = 0$, $f_{\mathrm{sep}} = 2, |I_w| = 1$):** On $X_5^2 - X_1^3(t + X_2^2 + t X_3^2 + t X_4^2) = 0$ at $X_1 = t s^2$, Kummer cover $W^2 = X_1$ induces unramified $M = H(\sqrt{t})$; Galois twist (**Bosch, Lütkebohmert & Raynaud 1990, §6.1, Thm. 7 & §6.2, Ex. B**; **Pop 2010, Thm. 1.1**) lifts smoothly to **ORIGINAL `F == 0 mod t^30`** ($\partial_{X_5} F = 2 t^5 + \dots \neq 0$).
  2. **`[KK09-b]` (Non-Equivariant $K_0' = K_0, b = 0 \implies M = K_2^*$):** On $X_5^2 - X_1^3(1 + X_2^2 + t X_3^2 + t X_4^2) = 0$ at $X_1 = s^2$, direct smooth local uniformization lifts to **ORIGINAL `F == 0 mod t^30`** ($\partial_{X_5} F = 2 t^3 + \dots \neq 0$) without any Galois twist.

### 2.3 `[PASS 31B-3]` `SA-31.3` Part 3 (`A31A-5`) — Kaplansky (1942, Thms. 1, 2 & 3) Transcendental-Type Isolation
- Verified on **Kuhlmann (2004)**'s transcendental-type sequence $\alpha_N = \sum_{k=1}^N s^{1 - 2^{-k}} \to \theta_2$ ($p = 3, \beta = 1$) across 4 nontrivial polynomials of degrees `1, 2, 3, 5`: **`Kaplansky (1942, Thm. 1)`** valuation stabilization $w(P(\alpha_N)) = w(P(\theta_2))$ ($N \ge 3$, even after hitting the root $\alpha_1 = s^{1/2}$ of $Y - s^{1/2}$ at $N = 1$!) AND **`Kaplansky (1942, Thm. 2)`** exact breadth-ball invariance $w(P(\theta_2 + \eta)) = w(P(\theta_2))$ for $w(\eta) = 1 \ge \beta$; contrasted sharply with **`Kaplansky (1942, Thm. 3)`** algebraic-type Artin–Schreier defect (**Kuhlmann 2010**) $w(a_N^3 - a_N - s^{-1}) = -3^{-N} \in \{-1/3, -1/9, -1/27, -1/81, -1/243\} \nearrow 0^-$ (never stabilizing, excluded over $T_{\mathrm{ext}}$).

### 2.4 `[PASS 31B-4]` `SA-31.4` Parts 1–2 (`A31A-6`–`A31A-7`) — Exhaustive Exact Artin–Greenberg Functions $\beta_{\mathbf{F}}^{K_0}(n)$ & Ball-Cofinal Collapse
Exhaustively certified exact Artin–Greenberg functions (**Greenberg 1966, Thm. 1**; **Rond 2018**) over $\mathbb{F}_2[[t]]$:

| Singular Family $\mathbf{F}$ Over $\mathbb{F}_2[[t]]$ | Exact $\beta_{\mathbf{F}}^{K_0}(n)$ | Sharpness Witness Breaking $N = \beta(n) - 1$ |
| :--- | :--- | :--- |
| Anisotropic $X^2 - t^3$ | $\beta(n) = 4$ ($\forall n \ge 1$) | $x_0 = 0$ solves mod $t^3$; `0` roots mod $t^4$ (vacuously exact!) |
| Plane cusp $X^2 - Y^3$ | **$\beta(1..4) = [1,\; 4,\; 5,\; 10]$** (exhaustive!) | $(0, t)$ breaks $N=3$ ($v_t=3$ odd); $(t^2, 0)$ breaks $N=4$ ($3 \nmid 4$); $(0, t^3)$ breaks $N=9$ ($v_t=9$ odd)! |
| Singular $d = 4$ quartic cone $\sum_{j=0}^3 t^j X_{j+1}^4$ | **$\beta(n) = 4 n$** ($n = 1..4$) | $(0, 0, 0, t^{n-1})$ gives $v_t = 4n - 1$ while $v_t(x_4 - 0) = n - 1 < n$! |

Also verified exact higher-rank $\mathbb{Z}$-group ($\mathbb{Q} \oplus_{\mathrm{lex}} \mathbb{Z}$) ultrametric non-cancellation for the Ball-Cofinal Collapse polynomial $f(\mathbf{Z}) = \sum_{r=1}^m t^{r-1} F_r(\mathbf{x}_0 + \pi \mathbf{Z})^{m+1}$ (`m = 3`: pairwise distinct mod-$4$ $\mathbb{Z}$-classes!).

### 2.5 `[PASS 31B-5]` `SA-31.4` Part 3 (`A31A-8`) — Genuine $\forall_1\exists_2$ ($\Pi_2$) Separation $\sigma_{\mathrm{AS\text{-}red}}$ + $\Pi_3$ Extremality Failure
- **`[Pi2-AS]` Genuine $\forall_1\exists_2$ ($\Pi_2$) Sentence $\sigma_{\mathrm{AS\text{-}red}}$ (`A31A-8`):** For $p \in \{2, 3, 5\}$, verified BOTH:
  - **TRUE in $(K_0, v_t)$** via exact constructive finite pole-reduction $c \mapsto r = c - (z^p - z)$ with $v_t(r) \ge 0$ or $p \nmid v_t(r) < 0$,
  - **FALSE in $K_2 = K_0(s^{\mathbb{Q}})^h \models T_{\mathrm{base}}$ at $c = s^{-1}$**: across `8/8` adversarial classes of $z \in K_0(s^{\mathbb{Q}})$ per prime, EVERY residue $r = s^{-1} - (z^p - z)$ satisfies $w(r) < 0$ AND $v_t(\text{lead } s\text{-coeff}) \equiv 0 \pmod p$ ($\implies v(r) \in p \Gamma_{K_2}$!), separating bare $T_{\mathrm{base}}$ from $\mathrm{Th}_{\forall_1\exists_2}(\mathbb{F}_p((t)), t)$ (**Kuhlmann 2001, 2010**; **Anscombe & Kuhlmann 2016**)!
- **`[Pi3-ex]` $\Pi_3$ ($\forall_1\exists_1\forall_1$) 1-Var Extremality Failure:** For $p \in \{2, 3, 5\}$ and $a = s^{p-1} \in \mathcal{O}_{K_2}$, verified exact telescoping $g_a(y_N) = y_N^p - a y_N - a = -s^{p - p^{-N}}$ ($w(g_a(y_N)) = p - p^{-N} \nearrow p^-$ without ever attaining $p$ in $K_2$).

---

## §3. Verified External Citation Ledger (`15/15` Audit-31A Verified, Strict 1-to-1 Body Correspondence)

| # | Citation Key | Exact `search_web`-Verified Bibliographic Record | Sections Used |
| :-: | :--- | :--- | :--- |
| 1 | **Anscombe & Kuhlmann (2016)** | S. Anscombe & F.-V. Kuhlmann, *"Notes on extremal and tame valued fields"*, *J. Symbolic Logic* **81**(2) (2016), 400–416. | §2.5 |
| 2 | **Bosch, Lütkebohmert & Raynaud (1990)** | S. Bosch, W. Lütkebohmert & M. Raynaud, *Néron Models*, Ergeb. Math. Grenzgeb. (3) **21**, Springer-Verlag, Berlin (1990), `§6.1, Thm. 7`, `§6.2, Ex. B`, `§7.6, Thm. 4 & Prop. 5`. | §1.4, §2.2 |
| 3 | **Engler & Prestel (2005)** | A. J. Engler & A. Prestel, *Valued Fields*, Springer Monographs in Mathematics, Springer, Berlin (2005), `Thm. 3.3.4`. | §1.1 |
| 4 | **Greenberg (1966)** | M. J. Greenberg, *"Rational points in henselian discrete valuation rings"*, *Publ. Math. IHÉS* **31** (1966), 59–64 (`Thm. 1`). | §2.4 |
| 5 | **Hartshorne (1977)** | R. Hartshorne, *Algebraic Geometry*, Graduate Texts in Math. **52**, Springer-Verlag, New York (1977), `Ch. II, Prop. 7.14 & Cor. 7.15`. | §1.1 |
| 6 | **Kaplansky (1942)** | I. Kaplansky, *"Maximal fields with valuations"*, *Duke Math. J.* **9**(2) (1942), 303–321 (`DOI: 10.1215/S0012-7094-42-00922-0`; `Thms. 1, 2 & 3`). | §2.3 |
| 7 | **Király & Lütkebohmert (2013)** | F. Király & W. Lütkebohmert, *"Group actions of prime order on local normal rings"*, *Algebra & Number Theory* **7**(1) (2013), 63–74 (`DOI: 10.2140/ant.2013.7.63`). | §1.1, §1.2 |
| 8 | **Knaf & Kuhlmann (2005)** | H. Knaf & F.-V. Kuhlmann, *"Abhyankar places admit local uniformization in any characteristic"*, *Ann. Sci. Éc. Norm. Supér.* (4) **38**(6) (2005), 833–846 (`Thm. 1.1`). | §2.1 |
| 9 | **Knaf & Kuhlmann (2009)** | H. Knaf & F.-V. Kuhlmann, *"Every place admits local uniformization in a finite extension of the function field"*, *Adv. Math.* **221**(2) (2009), 428–453 (`Thms. 1.1 & 1.2`). | §2.2 |
| 10 | **Kuhlmann (2001)** | F.-V. Kuhlmann, *"Elementary properties of power series fields over finite fields"*, *J. Symbolic Logic* **66**(2) (2001), 771–791. | §2.5 |
| 11 | **Kuhlmann (2004)** | F.-V. Kuhlmann, *"Value groups, residue fields and bad places of rational function fields"*, *Trans. Amer. Math. Soc.* **356**(11) (2004), 4559–4600. | §2.1, §2.2, §2.3 |
| 12 | **Kuhlmann (2010)** | F.-V. Kuhlmann, *"A classification of Artin–Schreier defect extensions and characterizations of defectless fields"*, *Illinois J. Math.* **54**(2) (2010), 397–448. | §2.3, §2.5 |
| 13 | **Matsumura (1986)** | H. Matsumura, *Commutative Ring Theory*, Cambridge Studies in Advanced Math. **8**, Cambridge Univ. Press (1986), `Thm. 23.8`. | §1.2 |
| 14 | **Pop (2010)** | F. Pop, *"Henselian implies large"*, *Ann. of Math.* (2) **172**(3) (2010), 2183–2195 (`Thm. 1.1`). | §1.1, §2.2 |
| 15 | **Rond (2018)** | G. Rond, *"Artin approximation"*, *J. Singularities* **17** (2018), 108–192 (`DOI: 10.5427/jsing.2018.17g`). | §2.4 |
