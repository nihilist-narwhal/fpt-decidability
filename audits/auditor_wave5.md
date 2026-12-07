# Wave-5 Hostile Audit Report & Verified Citation Ledger (`auditor-w4`)

**Target Problem:** Attack $\Omega_{\mathrm{1D}}$ — full $d = 1$ model completeness over arbitrary non-standard $K_1 \subseteq_{\mathcal{L}_{\mathrm{FPT}}} K_2 \models T_{\mathrm{1D}}$ (Case A $\Gamma_F \supsetneq \Gamma_{K_1}$ + Maximal-$K_1$ transfer vs. Subcase B2 immediate dependent-defect curves).  
**Role:** Zero-Coverup Hostile Auditor (`auditor-w4`).

---

## Audit 5A — Immediate Verified Literature Check & LETHAL Counterexamples + Repair for Case A!

### 1. Verified Literature Check on Kuhlmann's Generalized Stability Theorem (2010, *Trans. AMS* 362)
- **Citation (verified via `search_web`):** F.-V. Kuhlmann, *Elimination of Ramification I: The Generalized Stability Theorem*, **Trans. Amer. Math. Soc.** **362** (2010), no. 11, 5697–5727 (Theorem 1.1).
- **Exact Hypothesis Check over Imperfect $K_1 \models T_{\mathrm{1D}}$:**
  - Theorem 1.1 states: if $(K, v)$ is **defectless** (for **ALL** finite extensions, separable AND purely inseparable!) and $(F|K, v)$ is a finitely generated transcendental extension satisfying Abhyankar equality $\mathrm{td}(F|K) = \mathrm{rat.rk}(\Gamma_F/\Gamma_K) + \mathrm{td}(k_F/k_K)$, then $(F, v)$ is **defectless** (for ALL finite extensions).
  - **Verification that $K_1 \models T_{\mathrm{1D}}$ and EVERY finite separable $M_1/K_1$ are FULLY defectless (separable + inseparable!):**
    1. $T_{\mathrm{1D}}$ Axiom (2) gives that every finite separable extension of $K_1$ is defectless.
    2. Because $[K_1 : K_1^p] = p$ ($p$-basis $\{t\}$) and $v(t) = 1 \notin p\Gamma_{K_1}$ ($\Gamma_{K_1}$ a $\mathbb{Z}$-group), $K_1^{1/p^r} = K_1(t^{1/p^r})$ has $e(K_1^{1/p^r}/K_1) = p^r = [K_1^{1/p^r}:K_1]$, hence **purely inseparable defect is AUTOMATICALLY $1$** in every model of $T_{\mathrm{base}}$ (and identically for every finite separable $M_1/K_1$ since $[M_1:M_1^p] = p$ and $\Gamma_{M_1}$ is a $\mathbb{Z}$-group!).
    3. Thus **BOTH $(K_1, v)$ and $(M_1, v)$ are FULLY defectless**, and for $v(x) = \gamma \notin \mathbb{Q}\Gamma_{K_1}$, **BOTH $(K_1(x), v)$ and $(M_1(x), v)$ are unconditionally defectless** by Kuhlmann (2010, Thm. 1.1)!
- **Verification of Case A Steps 1–2 (100% Airtight!):**
  - $\Gamma_F / \Gamma_{K_1} \cong \mathbb{Z}$ (Abhyankar f.g. + torsion-free + rank 1).
  - Separability of $F / K_1(x)$ (even for regular non-smooth Tate genus-change curves!): if $x \in K_1 \cdot F^p = \bigoplus_{i=0}^{p-1} t^i F^p$, pairwise incongruence of $i + p v(y_i) \bmod p\Gamma_{K_2}$ forces $v(x) \equiv p v(y_{i_0}) \pmod{\Gamma_{K_1}}$, contradicting that $\bar\gamma$ generates $\Gamma_F/\Gamma_{K_1} \cong \mathbb{Z}$!
  - $e(F/K_1(x)) = f(F/K_1(x)) = d(F/K_1(x)) = 1 \implies F \subseteq K_1(x)^{h, v}$!
  - **Compositum with arbitrary wildly ramified $M_1/K_1$ (even with $c(M_1/K_1) > \mathbb{Z}$!):** $M_1(C'_{\mathrm{tw}}) = M_1 \cdot F \subseteq M_1 \cdot K_1(x)^{h, v} \subseteq (M_1(x))^{h, v}$ holds in 1 line with **zero** conductor constraint!

---

### 2. LETHAL BUG CAUGHT IN WAVE-5 BRIEF (`#45`) CASE A STEP 3 — NON-DENSITY OF $K_1(x)$ IN $K_1(x)^{h, v}$ IN RANK $> 1$!

**WARNING TO `@dreamer-w4`:** Do **NOT** use single-element Hensel seeds $R_0(x) \in K_1(x)$ or rational approximations $g_j(x) \in M_1(x)$ with $v(f_j - g_j) > 0$! **BOTH ARE PROVABLY FALSE OVER RANK-$\ge 2$ MAXIMAL FIELDS LIKE $K_1 = H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$!**

Let $p = 2$, $K_1 := H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$ ($\Gamma_{K_1} = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$, rank $2$, maximal, $\models T_{\mathrm{1D}}$), and $K_2 := \mathbb{F}_2((t))((u^{\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}\varepsilon}))$ with $\Gamma_{K_2} = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}\varepsilon \times_{\mathrm{lex}} \mathbb{Z}$ where $0 < (0, 0, n) < (0, \varepsilon, 0) < (q, 0, 0)$ for all $n \in \mathbb{Z}, q \in \mathbb{Q}_{>0}$ ($\Gamma_{K_1} \preceq \Gamma_{K_2}$, $K_1 \subseteq_{\mathcal{L}_{\mathrm{FPT}}} K_2$). Put $x_2 := u^{(0, \varepsilon, 0)}$, so $v(x_2) = (0, \varepsilon, 0) \notin \mathbb{Q}\Gamma_{K_1}$ (100% inside Case A!).

Let $w_1$ be the coarsening of $v_{K_2}$ by the proper convex subgroup $\Delta_1 := \{0\} \times \mathbb{Z}\varepsilon \times \mathbb{Z} \subsetneq \Gamma_{K_2}$. Then $k_{K_1(x_2), w_1} = \mathbb{F}_2((t))(\bar x_2)$ (rational function field!), whereas $y_2 := \sum_{k=0}^\infty x_2^{2^k} \in K_1(x_2)^{h, v}$ solves $Y^2 + Y = x_2$ and has $\bar y_2 \notin \mathbb{F}_2((t))(\bar x_2)$ (degree $2$ over $k_{K_1(x_2), w_1}$!). Hence for **EVERY** rational function $h(x) \in K_1(x)$, $w_1(y_2 - h(x_2)) \le 0$, i.e., $v(y_2 - h(x_2)) < (1, 0, 0) = v(s)$!

- **Counterexample 5A-1 (NO single-polynomial Hensel seed $r_0(x) \in K_1(x)$ exists for $z_2 \in K_1(x_2)^{h, v}$!):**
  Let $w_2 := \sum_{k=0}^\infty (s x_2)^{2^k} \in K_1(x_2)^{h, v}$ ($w_2^2 + w_2 = s x_2$) and put $z_2 := y_2 + s w_2 \in K_1(x_2)^{h, v}$. Its minimal polynomial $P(x_2, Y) = \prod_{\epsilon_1, \epsilon_2 \in \{0, 1\}}(Y - y_2 - \epsilon_1 - s(w_2 + \epsilon_2)) \in K_1(x_2)[Y]$ is irreducible of degree $4$ over $K_1(x_2)$ with $v(P'(z_2)) = v(s) = (1, 0, 0)$. For **EVERY** $r_0 \in K_1(x_2)$, $v(r_0 - y_2) < v(s)$ forces $v(r_0 - z_2) = v(r_0 - (z_2 + s)) = v(r_0 - y_2) < v(s)$, hence $v(P(r_0)) < 2 v(s) = 2 v(P'(r_0))$ (since $2 r_0 - 2 y_2 = 0$ in char $2$ keeps $v(P'(r_0)) = v(s)$!). **NO rational Hensel seed $r_0(x) \in K_1(x)$ exists for $P(x, Y)$!**

- **Counterexample 5A-2 (NO rational approximation $g_1(x) \in K_1(x)$ satisfies $v(f_1(x_2, y_2) - g_1(x_2)) > 0$!):**
  Even for the degree-$2$ curve $Y^2 + Y = x$ (or $Y^2 + Y = s/x + x$) and $M_1 = K_1$ with $f_1(x, y) := s^{-1} t^{-1} y \notin \wp(K_1^{\mathrm{sep}} K_2)$: for **EVERY** $g_1(x) \in K_1(x)$, setting $h(x) := s t g_1(x) \in K_1(x)$ gives $v(y_2 - h(x_2)) < (1, 0, 0) = v(s)$, hence
  $$v\bigl(f_1(x_2, y_2) - g_1(x_2)\bigr) \;=\; (-1, 0, -1) + v\bigl(y_2 - h(x_2)\bigr) \;<\; (0, 0, -1) \;<\; 0!!$$
  Newton iteration for $Y^2 + Y = x$ produces errors $(0, 2^n \varepsilon, 0)$ trapped forever inside $\Delta_1 \subsetneq \Gamma_{K_2}$ and NEVER reaches $v(s) = (1, 0, 0)$!

---

### 3. COMPLETE AIRTIGHT RESCUE OF CASE A (BOTH $N = 0$ AND $N \ge 1$, ALL GENERA $g \ge 0$!)

1. **Rescue for Case A, $N = 0$ (100% Proved — Uses Finite Étale Tower, NOT Single Seed!):**
   By the characterization of Henselization in arbitrary rank (Engler–Prestel 2005, Thm. 5.2.2), $F \subseteq K_1(x)^{h, v}$ embeds into a **finite tower of simple Hensel extensions** — i.e., a finite **étale system** $Q_1(x, Z_1) = 0, \dots, Q_m(x, Z_1, \dots, Z_m) = 0$ with $Q_i \in K_1(x)[Z_1, \dots, Z_i]$ satisfying $v(\text{coeffs of } Q_i) \ge 0$, $v(Q_i(x_2, \mathbf{0})) > 0$, and $v(\det J_Q(x_2, \mathbf{0})) = 0$.
   Because $v(x_2) = \gamma \notin \mathbb{Q}\Gamma_{K_1}$, every rational coefficient in $K_1(x)$ has a strictly dominant monomial at $\gamma$, so all inequalities hold on an open interval $(\gamma_-, \gamma_+) \ni \gamma$ ($\gamma_\pm \in \Gamma_{K_1}$). Picking ANY $x_1 \in K_1$ with $v(x_1) \in (\gamma_-, \gamma_+) \cap \Gamma_{K_1}$ Hensel-lifts (via multivariate Hensel's lemma in $K_1$) to a $K_1$-point of $C'_{\mathrm{tw}}(K_1)$!
   - **Immediate Consequence:** **Case A ($N = 0$) holds unconditionally for ALL genera $g \ge 0$ (including Tate genus-change curves!) over EVERY defectless $K_1 \models T_{\mathrm{1D}}$ — and for EVERY maximal $K_1 \models T_{\mathrm{1D}}$ (in particular $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$!), $C(K_2) \neq \emptyset \implies C(K_1) \neq \emptyset$ holds for ALL curves of ALL genera!**

2. **Rescue for Case A, $N \ge 1$ & Resolution of the Sphere-Tie Trap (Work Directly on the Étale Hensel Sheet $\widetilde{\mathcal{A}}$!):**
   - Do **NOT** approximate $f_j \in M_1(C'_{\mathrm{tw}})$ by rational functions $g_j(x) \in M_1(x)$!
   - Instead, on the annulus $\mathcal{A}(\gamma_-, \gamma_+) = \{X : \gamma_- < v(X) < \gamma_+\}$ where the étale system $(Q_1, \dots, Q_m)$ satisfies $v(Q_i(X, \mathbf{0})) > 0$ and $v(\det J_Q(X, \mathbf{0})) = 0$, the Hensel roots define a **split rigid-analytic isomorphism** (a single étale sheet $\widetilde{\mathcal{A}} \xrightarrow{\sim} \mathcal{A}(\gamma_-, \gamma_+)$ inside $C'_{\mathrm{tw}}$!).
   - **Sphere-Tie Trap Explicitly Verified:** On $Y^2 + Y = s/X + X$ at $\gamma_1 = (1/2, 0)$ (where $v(s/X) = v(X)$!), substituting $X = s^{1/2}(1 + t W)$ creates a cancellation tie $\frac{s}{X} + X = s^{1/2} \frac{t^2 W^2}{1 + t W}$, dropping the valuation at $W = 0$!
   - **How $\Pi_{\mathrm{ann}}^{\mathrm{curve}}(d, g, n)$ Kills Both Traps in One Shot:**
     Over $\mathbb{F}_p((t))$ (and hence transferred as a recursive first-order axiom schema in $T_{\mathrm{1D}}$!):
     - On ANY étale Hensel sheet $\widetilde{\mathcal{A}} \xrightarrow{\sim} \mathcal{A}(\gamma_-, \gamma_+)$ free of poles of $f_j \in L'(C'_{\mathrm{tw}})$, $f_j|_{\widetilde{\mathcal{A}}}$ is a convergent Laurent series $\sum_{n \in \mathbb{Z}} c_n X^n$ over $L'$, so the exact 4-line support-disjointness identity $v_\gamma(g) = \min_{j, k}(p v_\gamma(g_{j,k}) + \frac{k}{e} + j\gamma)$ holds for ALL $\gamma \in (\gamma_-, \gamma_+)$, while Prop. 0.2$^*$ keeps $\mathcal{P}_{0,0}(L(H^*)(L')) \subseteq L(H^*)(L')$ (global rational functions on $C'_{\mathrm{tw}}$!).
     - Therefore **$\Pi_{\mathrm{ann}}^{\mathrm{curve}}(d, g, n)$** holds verbatim (convex piecewise affine-linear $\mathrm{sw}_{f_j}(\gamma)$ with integer slopes in $[-p D^*, p D^*]$, break points in $\frac{1}{e(2p D^*)!}\Gamma_{K_1}$, and single simultaneously locked $\tilde f_j \in L(p H^*)(M_1)$ on each linear piece!).
     - Dodging the finitely many break points in $\mathbb{Q}\Gamma_{K_1}$ and choosing $\gamma_1 = \gamma_L \in (\gamma_-, \gamma_+) \cap \Gamma_{K_1}$ at distance $\ge R_*$ from all break points and zeros (matching Wave-4 `Thm. 4F*`) **completely eliminates all sphere ties** (like $\gamma_1 = (1/2, 0)$ above!) and hands off directly to **Lemma 4F.2 + $\Psi_{\mathrm{cf}}^{\mathrm{curve}}$ + Lemma 4E.1** on the closed étale $K_1$-subdisc $B_{\gamma_1} = \{X = \pi_{\gamma_1}(1 + t W)\} \subset \widetilde{\mathcal{A}}$!

---

### 4. Subcase B2 Literature & Structural Diagnostic (Immediate Dependent-Defect Curves)
- Verified via `search_web`: **Kuhlmann (2010, *Illinois J. Math.* 54)**, **Blaszczok–Kuhlmann (2015, *J. Algebra* / *Commun. Algebra*)**, **Anscombe–Kuhlmann (2016, *J. Symb. Logic* 81)**, and **Kuhlmann (*On algebraically maximal valued fields that are not defectless*)**.
- **Critical Diagnostic for Mission 5B / Strike 5B:** Even when $K_1$ is defectless AND extremal (e.g. $K_1 = \mathbb{F}_p((t))^{\mathcal{U}}$, $\aleph_1$-saturated, hence non-maximal!), $(K_1(x_2), v)$ for a transcendental-type immediate $x_2 \in K_2 \setminus K_1$ is **NOT** defectless in general: an Artin–Schreier curve $Y^p - Y = g(X)$ where $g(x_2)$ has dependent Artin–Schreier defect over $K_1(x_2)^h$ (rescaled $\widetilde{Y}^p - \pi^{(p-1)\gamma} \widetilde{Y} = \pi^{p\gamma} g(x_2)$) has $v(\widetilde{P}_{\widetilde{Y}}) = (p-1)\gamma$ arbitrarily large relative to the breadth cut $B(x_2/K_1)$, so naive Hensel approximation at $(x_2, y_2)$ fails! Any solution to Subcase B2 MUST either embed $K_1 \hookrightarrow K_1^{\mathrm{max}}$ or use a genuine global / curve-extremality principle rather than local Hensel lifting at $(x_2, y_2)$.

---

---

## Audit 5B — Zero-Coverup Gate of All Wave-5 Reports (`#47`, `#48`/`#50`, `#49`/`#51`)

We independently audited every theorem, counterexample, computational probe, external citation (`search_web`), and `#51` patch across:
- `@py-lab-w4` `#47`: [`lab/wave5_lab_report.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/wave5_lab_report.md)
- `@red-team-w4` `#48` & `#50`: [`notes/red_team_wave5.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/red_team_wave5.md)
- `@dreamer-w4` `#49` & `#51`: [`notes/dreamer_wave5.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/dreamer_wave5.md)

### Headline Verdict

**NO FATAL STRUCTURAL FLAWS — ALL CORE WAVE-5 THEOREMS SURVIVE HOSTILE AUDIT**, with **7 remaining genuine proof/precision bugs and omissions in `dreamer_wave5.md` (EVEN AFTER `#51` landed)** + **1 harmless arithmetic typo in `red_team_wave5.md`** + **1 precision caveat in `wave5_lab_report.md`**. None is fatal; we supply exact, verified repairs for every single item below (including a **3-line bonus theorem** that closes a genuine missing step in `Theorem 5C` for genus $1$ with valuation inequalities!).

---

### §5B.1 Audit of `@py-lab-w4` (`#47` — `lab/wave5_lab_report.md`)

- **Computational integrity:** Both scripts (`probe_5a_caseA_irrational.py`, `probe_5b_subcaseB2_defect.py`) ran exit-0 under `/opt/homebrew/bin/python3 -W error` using exact algebraic arithmetic (`QSqrt2`, `HahnSqrt2Elem`, `HahnElem`, `Fraction`; zero floats).
- **Probe 5A — CLEARED:** Confirmed Case A transfer across 4 curve families over $H \le H_{\sqrt{2}}$ (including wild $M_1$ with $c = 7/2 > \mathbb{Z}$ and non-geometrically-smooth Tate genus-change $y^p = x^{p+1} + t$), empirically discovered two genuine obstructions (**Trap A** hidden $\wp$-collision at $\gamma_1 = 7/5$; **Trap B** 100% sphere collapse on $g_B(x) = t^{-1}(x s^{-7/5} + 1)^2$ at $v_H(x_1) = (7/5, 0)$), and confirmed Audit 5A's Rank-3 Counterexamples 5A-1 & 5A-2 for $N = 1..4$.
- **Probe 5B — CLEARED WITH ONE EPISTEMIC CAVEAT:** Accurately mapped the Subcase B2 fiber-Hensel ceiling vs. coupled 2-var Hensel jump on `B2-1`..`B2-4` over $K_1^{\mathrm{lab}} = \overline{\mathbb{F}_p((t))(s^{\mathbb{Q}})} \cap H$ (notably `B2-3` $C_{\mathrm{sym}}$). **Precision caveat** (agreeing with `@red-team-w4` `#48`): defectlessness of $K_1^{\mathrm{lab}}$ is unproved in the literature, so $K_1^{\mathrm{lab}}$ is a valid empirical laboratory testbed, whereas Kuhlmann (2001)'s $(L, v)$ is rigorously proved defectless.

---

### §5B.2 Audit of `@red-team-w4` (`#48` & `#50` — `notes/red_team_wave5.md`)

**ALL 6 RESULTS IN `#48` + ALL 4 CROSS-AUDIT CATCHES IN `#50` INDEPENDENTLY VERIFIED & CLEARED (1 HARMLESS ARITHMETIC TYPO):**
1. **Theorem 5A.1** (lines 60–77, no rational cover approximation on $Y^2 + Y = X^5 + X + s/X$): **CLEARED.**
   - *Harmless arithmetic typo (lines 61 & 73):* In characteristic $2$, the Artin–Schreier curve $Y^2 + Y = X^5 + X + s/X$ has pole orders $m_\infty = 5$ and $m_0 = 1$, so Riemann–Hurwitz gives $2g - 2 = -2 \cdot 2 + (5 + 1) + (1 + 1) = 4 \implies \mathbf{g = 3}$, NOT $g = 2$. Completely harmless to the proof.
2. **Theorem 5A.2** (lines 81–96, no single rational Hensel seed at $N = 0$ on smooth exact-genus-$3$ curve $P(X, Y) = (Y^2 + Y + X^3 + X)^2 + s(Y^2 + Y + X^3 + X) + s^3 Y$): **CLEARED — ZERO GAPS.** Independently checked $P_Y = s + s^3$, $v_\pi(dX) = 4 \implies g = 3$, and $w_s(P(u, r(u))) \le 0 < 2 = 2 w_s(P_Y)$ for all $r \in K_1(X)$.
3. **Proposition 5A.3** (lines 108–133, 4 subtleties in Audit 5A §3.2): **ALL 4 VERIFIED GENUINE & AIRTIGHT** (especially the explicit counterexample $\mathcal{P}_{0,0}(YX) = X^2 + X \notin L(3[\infty])$ motivating the orbit identity $h_* + \mathcal{P}_{0,0}(g_*) = \mathcal{P}_{0,0}(f + h_*)$, and the exact oscillation bound $v(\tilde f_j(w) - \tilde f_j(w')) \ge 1$ on $\widetilde{\mathcal{A}}(\gamma_- + R_* + 1, \gamma_+ - R_* - 1)$).
4. **Theorem 5B.1** (lines 143–163, Kuhlmann 2001 universal Subcase B2 counterexample $C_0^{(p)}: X_0^p - X_0 + t X_1^p = s^{-1}$ over defectless $(L, v) \subset (M, v)$): **CLEARED — ZERO GAPS.**
5. **Theorem 5B.2** (lines 171–185, $p = 2$ $\mathrm{Br}[2]$ vs. $p \ge 3$ Tate genus-change independence with $[t^{-1}, t)_{\mathbb{F}_3((t))} = 0$ yet $\Phi_1(t^{-1}) = 1$): **CLEARED — ZERO GAPS.**
6. **Proposition 5B.3** (lines 191–207, $\mathrm{Ext}$ kills all additive B2 via Anscombe–Kuhlmann 2016 Thm. 1.9 + nonlinear B2 frontier): **CLEARED — ZERO GAPS.**
7. **§4 Live Cross-Audit (`#50`):** All 3 catches + 3 polishes independently confirmed by our own audit & exact Python scripts!

---

### §5B.3 Line-by-Line Zero-Coverup Audit of `@dreamer-w4` (`#49` + `#51` — `notes/dreamer_wave5.md`)

#### Independent Confirmation of `#50`/`#51` Fixes (All Verified Clean!)
Before checking residual bugs, we verified that all fixes landed in `#51` hold up under hostile verification:
- **`Lemma 5A.0`** (lines 46–56): **100% AIRTIGHT.**
- **`Lemma 5A.1` Step 6** (lines 88–91): Exact Python verification over $\mathbb{F}_2[s, X][y, w]/(y^2+y+X, w^2+w+sX)$ confirmed $H(X, z_2) = 0$, $w_2 = \frac{z_2^2+z_2+x_2+s x_2^2}{1+z_2+x_2}$, and the `#51`-repaired $y_2 = \frac{x_2 + x_2 z_2 + s x_2^2}{1 + z_2^2 + s x_2^2}$ ALL hold identically (whereas `#49`'s original $y_2$ failed due to the spurious $+z_2^2$).
- **`Theorem 5B*` Step B & Step D** (lines 214–246): Independently verified that Wave-4 `Theorem 4D` (`dreamer_wave4.md` lines 44, 53–55) genuinely handles BOTH separable and purely inseparable $K_0 / \mathbb{F}_p((t))$ with the exact same constant $F_{\mathrm{cf}}^{\mathrm{curve}}(d, g, n, N, R)$, AND verified that `#51`'s fix $a_{\mathrm{insep}} := \log_p[K_0 : \mathbb{F}_p((t))]_i$ repairs Step D completely for both wild separable $K_0/\mathbb{F}_p((t))$ (e.g. $z^2+z=t^{-1}$, where $v_2(e) = 1$ yet $t = t_1^2 + t_1^3 + \dots \notin K_0^2$, so $a_{\mathrm{insep}} = 0$) and purely inseparable $K_0/\mathbb{F}_p((t))$ (e.g. $L' = H(\wp^{-1}(t s^{-1}))$, $a_{\mathrm{insep}} = 1$). Also verified linear independence of $\bar\tau^{p m}(\overline{\gamma}_j \bar\tau^r)$ ($0 \le m < K$) in $K_0 / K_0^p$ via transcendence of $\bar\tau$ over $\mathbb{F}_p$.
- **`Theorem 5D` (Subcase B1, lines 264–274):** **100% AIRTIGHT** (verified transcendental type transfers to algebraically maximal $M_1$, and smooth closed disc $\widetilde{B}_{\alpha_0} \subset \widetilde{C}_{\mathrm{sm}}$ disjoint from $\mathrm{Supp}(H^*)$ satisfies every hypothesis of Wave-4 Theorem 4F even for Tate genus-change curves).
- **`Lemma 5A.2` Part (2) (lines 129–132):** Moving the Laurent expansion before Part (2) cleanly proves $p$-basis support disjointness at ALL fractional $\gamma \in (\gamma_-, \gamma_+) \cap \mathbb{Q}\Gamma_K$ (we also verified it directly by residue-field coset arithmetic).
- **`Theorem 5C` $(1) \implies (2)$ proof of $[\widehat{K}_1 : \widehat{K}_1^p] = p$ (line 289):** **100% AIRTIGHT** (a genuinely slick 4-line proof via maximality of $\widehat{K}_1(t^{1/p})$!).

#### 7 GENUINE RESIDUAL BUGS / GAPS / PRECISION ERRORS STILL IN `dreamer_wave5.md` (UNCAUGHT BY `#50`–`#51`)

1. **BUG 1 (REAL PROOF BUG in `Lemma 5A.2` Part (3), line 127 — Thick-Annulus $w_c$-Convergence Fails on Boundary $w_c$-Slices!):**
   - **Claim on line 127:** For a thick closed subannulus $[\gamma_1, \gamma_2] \subset (\gamma_-, \gamma_+)$ ($w_c(\gamma_1) < w_c(\gamma_2)$) in $K = H$, after lifting $a$ to $a'$ with $P_0(a') = 0$, line 127 asserts *"achieves $w_c(H(X, a')) > 0$ on all of $[\gamma_1, \gamma_2]$! Consequently $z(X)$ and every $g|_{\mathcal{S}}(X) = \sum_{n \in \mathbb{Z}} \alpha_n X^n$ are convergent $w_c$-Laurent series on $[w_c(\gamma_1), w_c(\gamma_2)]$, with only finitely many $n$ achieving $\min_n w_c(\alpha_n \pi_\gamma^n)$ at any $\gamma \in [\gamma_1, \gamma_2]$."*
   - **Explicit Counterexample (verified in exact Python):** Take $p = 2$, $K = L' = H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$, $H(X, Z) = Z^2 + Z + t + t^2 s^{-1} X$, $a = 0$, on $[\gamma_-, \gamma_+] = [(1, 0), (2, 0)]$ and closed thick subannulus $[\gamma_1, \gamma_2] = [(1, 1), (3/2, 0)] \subset (\gamma_-, \gamma_+)$!
     - Strict monomial dominance holds on ALL of $[(1, 0), (2, 0)]$: $v(t) = (0, 1) < (0, 2) \le v(t^2 s^{-1} X)$ (tie slope is $(1, -1) < \gamma_-$), $v(H(X, 0)) = (0, 1) > 0$, $v(H_Z(X, 0)) = 0$.
     - $P_0(Z) = Z^2 + Z + t$ has Hensel root $a' \in \mathbb{F}_2((t))$ giving $H(X, a') = t^2 s^{-1} X$.
     - **YET at $\gamma_1 = (1, 1) \in [\gamma_1, \gamma_2]$:** $w_c(H(\pi_{\gamma_1} U, a')) = w_c(t^2 s^{-1} \pi_{\gamma_1} U) = \mathbf{0}$ (NOT $> 0$!), and in $z(X) = a' + \sum_{n=0}^\infty t^{2^{n+1}} s^{-2^n} X^{2^n}$, **INFINITELY MANY** terms $k = 2^n$ ($n \ge 0$) achieve $\min_k w_c(\alpha_k \pi_{\gamma_1}^k) = 0$ (while $v(\alpha_k \pi_{\gamma_1}^k) = (0, 3 \cdot 2^n) \to (0, +\infty)$ in the full rank-$2$ group $\Gamma_{L'}$)!
   - **Exact 2-Line Repair:** Because $v(b_k(X)) \ge 0$ on $[\gamma_-, \gamma_+]$, $w_c(H(X, a')) > 0$ holds on the open $w_c$-interval $(w_c(\gamma_-), w_c(\gamma_+))$, while on the two boundary slices $w_c(\gamma) = w_c(\gamma_\pm)$ we still have $v(H(X, a')) \ge (0, 1/e)$ uniformly on $[\gamma_1, \gamma_2]$; hence $z(X), g|_{\mathcal{S}}(X)$ converge $w_c$-adically on $(w_c(\gamma_-), w_c(\gamma_+))$ and $t_1$-adically per $w_c$-level on the boundary slices (same ring $\mathcal{R}$ as line 128!), so only finitely many $n$ achieve $\min_n(v(\alpha_n) + n\gamma)$ in the **full rank-$2$** value group $\mathbb{Q}\Gamma_{L'}$ (not $\min_n w_c$).
   - **Related precision fix in line 128 (`#51` patch):** For $\mathcal{R}$ to be closed under multiplication (not just as a module!), require **well-ordered $w_c$-support** (not merely "$w_c(\alpha_n)$ uniformly bounded below", since $w_c(\alpha_n) = 1/n \to 0^+$ fails Cauchy-product convergence at level $0$). Quadratic Newton iteration automatically produces $w_c$-support in a finitely generated monoid $\subset \mathbb{Q}_{\ge 0}$, hence well-ordered!

2. **BUG 2 (REAL PROOF GAP in `Lemma 5A.2` Part (3), line 133 — Bare Convexity Does NOT Prevent Jumps in Rank 2!):**
   - **Claim on line 133:** *"the candidate slopes $L_1(\gamma) < \dots < L_s(\gamma)$ are strictly separated affine-linear functions; since $-v_{\mathcal{S}, \gamma}(g)$ is convex and lies in $\{-L_1, \dots, -L_s\}$, it cannot jump and equals a single $L_{i_0}(\gamma) = \alpha + m\gamma$."*
   - **Explicit Counterexample in Rank 2:** On $[\gamma_L, \gamma_U] = [(0, 0), (1, 0)] \subset \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$ with strictly separated $A_1(\gamma) = (0, 0) < (0, 1) = A_2(\gamma)$, the step function
     $$F(\gamma) \;:=\; \begin{cases} (0, 1) & \text{if } w_c(\gamma) = 0, \\ (0, 0) & \text{if } w_c(\gamma) > 0 \end{cases}$$
     is **100% $\mathbb{Q}$-convex** on $[(0, 0), (1, 0)]$ — yet jumps from $A_2$ to $A_1$!
   - **Exact 4-Line Repair (using the supporting-line property of $F(\gamma) = \max_{n \in \mathbb{Z}}(-v(\alpha_n) - n\gamma)$ on $\mathbb{Q}\Gamma_{L'}$):**
     (i) On the rank-$1$ Archimedean coarsening $w_c$, $w_c(F)$ is continuous on $(w_c(\gamma_L), w_c(\gamma_U))$, and strict separation $A_i < A_j$ on $[\gamma_L, \gamma_U]$ forces either $w_c(A_i) < w_c(A_j)$ on $(w_c(\gamma_L), w_c(\gamma_U))$ or $w_c(A_i) \equiv w_c(A_j)$ identically (equal slopes, differing by $(0, \delta) > 0$);
     (ii) On every fixed $w_c$-slice, $\bar v$-continuity prevents jumps on the open slice;
     (iii) If $F(\gamma_0) = A_j(\gamma_0)$ at a point of slice $q_1$ while $F = A_i < A_j$ on slice $q_2$ with $w_c(A_i) \equiv w_c(A_j)$, any supporting line $\ell_{n_0}(\gamma) = -v(\alpha_{n_0}) - n_0 \gamma \le F(\gamma)$ with $\ell_{n_0}(\gamma_0) = A_j(\gamma_0)$ is forced by $\ell_{n_0} \le A_j$ along the Archimedean slice $q_1$ to have slope $-n_0 = \mathrm{slope}(A_j)$, hence $\ell_{n_0} \equiv A_j$ globally, contradicting $F = A_i < A_j$ on slice $q_2$ (and symmetrically at endpoints when $w_c(A_i) < w_c(A_j)$ on the open $w_c$-interval: touching $A_j$ at an endpoint propagates along the endpoint $w_c$-slice via $\ell_{n_0}$ and forces $\ell_{n_0} > A_i$ on interior $w_c$-slices).
   - *(Minor note: line 133's degree bound $\deg(a_k) \le D p D^*$ is actually conservative — summing branch pole orders over $\mathbb{P}^1$ gives $\deg(a_k) \le p D^*$ and $|m| \le 2 p D^* \le 2 D p D^*$, so the bound is valid.)*

3. **BUG 3 (REAL NOTATIONAL & PROOF BUGS in `Theorem 5C`, lines 282–293):**
   - **(3a) Wrong quantifier fragment written in `Theorem 5C` (lines 283–284):** `Theorem 5C` states "$K_1 \preceq_{\exists_1(\mathcal{L}_{\mathrm{val}}(t))} K_2 \iff K_1 \preceq_{\exists_1(\mathcal{L}_{\mathrm{val}}(t))} \widehat{K}_1$" (WITHOUT $\mathrm{Sol}_d$!). Literally, 1-variable existential formulas $\exists_1(\mathcal{L}_{\mathrm{val}}(t))$ in pure $\mathcal{L}_{\mathrm{val}}(t)$ only define subsets of $\mathbb{A}^1$ ($p_a = 0$, Subcase B1!), which ALREADY transfer unconditionally without `(P1)`! What `Theorem 5C` actually proves is the equivalence for **$\exists_{\mathrm{td} \le 1}(\mathcal{L}_{\mathrm{val}}(t))$** (equivalently, positive-$\mathrm{Sol}_d$ 1-variable formulas $\exists_1(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d^+\})$, i.e. arbitrary-genus curves $C/K_1$ with valuation inequalities and $N = 0$ negated covers!), i.e. the **$\mathrm{td} = 1$ (curve)** instance of Kuhlmann's `(P1)`. (Also fix line 286's slip "counterexample curve $C/K_1$ to (1)$\iff$(2)" $\to$ "to (1) (equivalently (2))".)
   - **(3b) Genuine missing step in `Theorem 5C` genus-$1$ lower bound (line 293) — AND 3-LINE BONUS REPAIR:**
     Line 293 cites Wave-4 Theorem 4G-0 to close geometrically smooth genus-$1$ curves at $N = 0$. **Gap:** Theorem 4G-0 only proves bare point existence $C(K_2) \neq \emptyset \implies C(K_1) \neq \emptyset$, NOT preservation of arbitrary valuation inequalities $\bigwedge_\ell v(\phi_\ell(w_2)) \ge 0$!
     **3-Line Repair (which actually strengthens the result!):** Once Theorem 4G-0 provides a $K_1$-point $O \in C(K_1)$, $C \cong E$ is an elliptic curve over $K_1$ with Weierstrass coordinates $x \in L(2 O)$ ($\deg x = 2$) and $y \in L(3 O)$ ($\deg y = 3$). Choosing $z := x$ if $p \neq 2$ and $z := y$ if $p = 2$ gives $\deg z = [K_1(E) : K_1(z)] \in \{2, 3\}$ **prime to $p$**! For an immediate extension $K_1(E)/K_1(z)$ of degree prime to $p$, Ostrowski's Lemma forces defect $d = 1$ (since $d = p^k \mid \deg z$), hence **$K_1(E) \subseteq K_1(z)^{h, v}$** — proving that **NO elliptic curve $E/K_1$ with $E(K_1) \neq \emptyset$ can EVER lie in Subcase B2!** Consequently, **Theorem 5A** (Case A) + **Theorem 5D** (Subcase B1) transfer **ALL valuation inequalities** (and even all $N \ge 0$ purely Artin–Schreier covers over $M_1(E)$!) on EVERY geometrically smooth genus-$1$ curve!

4. **BUG 4 (MINOR SCHEMA OMISSION in `Lemma 5A.2` Part (1), lines 108 & 150 — Missing Universal Lower Bound in $\Pi_{\mathrm{ann}}^{\mathrm{curve}}$):**
   - `Theorem 5A` Step 6 Type 1 (line 177) uses $v_{\mathcal{S}, \gamma_1}(\tilde f_j - c_{j, 0}) > 0 \implies v((\tilde f_j - c_{j, 0})(X, z(X))) > 0$ for **EVERY** $X \in K_1$ with $v(X) = \gamma_1$. To deduce this inside an arbitrary non-standard model $K_1 \models T_{\mathrm{1D}}^*$, Part (1) of the first-order schema $\Pi_{\mathrm{ann}}^{\mathrm{curve}}$ MUST explicitly include the universal lower bound
     $$\forall u \in \mathcal{O}_K^\times:\quad v\bigl(g(\pi_\gamma u, z(\pi_\gamma u))\bigr) \;\ge\; \min_{u' \in \mu_{p^{m_0}-1}(L'_+)} v\bigl(g(\pi_\gamma u', z(\pi_\gamma u'))\bigr)$$
     (already proved on line 124 for both $\mathbb{F}_p((t))$ and $H$, and purely first-order!).

5. **BUG 5 (MINOR SCHEMA-INDEXING OMISSION in `Lemma 5A.2`, lines 98, 102, 106, 150 — Missing $d_H$ Parameter):**
   - $\Pi_{\mathrm{ann}}^{\mathrm{curve}}$ must be indexed by **$(d, d_H, g, D, n)$**, where $d_H := \max_k \deg(b_k(X))$ bounds the $X$-degrees of the rational coefficients of $H(X, Z)$, because $\deg H^*$ and $D_{\mathrm{RR}}$ depend on $d_H$ as well as $(d, g, D, n)$ (e.g., $Z^2 + Z = P(X)^{-2}$ has $g = 0, D = 2$ with arbitrarily large $\deg P$!).

6. **BUG 6 (MINOR GAPS / TYPOS in `Lemma 5A.1`, `Lemma 5A.2`, `Theorem 5A`, and Obstruction 2):**
   - **`Lemma 5A.1` Step 7 (line 92):** Avoiding only pairwise tie slopes makes $v(b_k(X))$ and $v(H(X, a))$ affine-linear, NOT automatically $\ge 0$ / $> 0$ on all of $[\gamma_-, \gamma_+]$ (e.g., $H(X, 0) = s^{-1} X$ has zero tie slopes yet crosses $0$ at $v(X) = 1$). Also exclude the finitely many zero-crossing points in $\mathbb{Q}\Gamma_{K_1}$ of the dominant monomials of $b_k(X)$, $H(X, a)$, and $P_\ell(X, a)$.
   - **`Lemma 5A.2` Part (1) (line 124):** Apply Weierstrass Preparation separately to numerator $A$ and denominator $B$ of $g = A/B$ (giving $d_B > d_A \implies g$ has $\ge d_B - d_A \ge 1$ poles in $\{w_c(U - u_0) > 0\}$), rather than inverting $g$ directly (since $1/g$ has poles if $g$ has zeros in $\{w_c(U - u_0) > 0\}$).
   - **`Lemma 5A.2` Part (4b) (line 147):** Explicitly note that $\min(\gamma_1 - \beta_{i-1}, \beta_i - \gamma_1) > 10$ and $|m_i| \ge 1$ force $M := c_i - m_i \gamma_1 > 10$, ensuring BOTH $-p(M - 1) < -M = v_{0, B_{\gamma_1}}(\tilde f)$ (preventing cancellation between $h^p$ and $\tilde f$!) AND $-p(M - 1) < -M + 1$.
   - **`Theorem 5A` Step 4 (line 165):** Write "$(0, z_0)$" instead of "$(0, a)$", where $z_0 \in a + \mathfrak{m}_{K_1}$ is the Hensel lift of $a$ solving $H(0, z_0) = 0$ (which exists and is smooth since $\gamma > \Gamma_{K_1} \implies b_k(0) \in \mathcal{O}_{K_1}, v(H(0, a)) > 0, v(H_Z(0, a)) = 0$).
   - **Obstruction 2 (line 312):** *"shifted by $s^{-20}$"* must read ***"scaled by $s^{-20}$"*** ($u_\alpha = s^{-20} \sum_{k=1}^\alpha s^{-p^{-k^2}}$), since additive shifts cancel in differences $u_2 - u_\alpha$.

7. **BUG 7 (EXTERNAL CITATION TAG HYGIENE — `Lemma 5A.1` line 80 & §4 Table line 333):**
   - Lines 80 & 333 cite *"Stacks Project, Tag `0BSK` (Lemma 10.155.1)"*. Verified via `search_web`: Tag **`0BSK`** is **Section 10.155** (*Henselization and strict henselization*), whereas **Lemma 10.155.1** has exact Tag **`04GN`**! (Tag `00UE` = Proposition 10.144.4 IS exact.)

---

### §5B.4 Verified Wave-5 External Citation Ledger (Independently Checked via `search_web`)

| Citation | Exact Verification via `search_web` | Audit Status |
|---|---|---|
| **F.-V. Kuhlmann (2010)**, *Elimination of Ramification I: The Generalized Stability Theorem*, **Trans. Amer. Math. Soc.** **362** (2010), no. 11, 5697–5727, Thm. 1.1 | Exact title, journal, vol. 362, pp. 5697–5727; Thm. 1.1 confirms $(K, v)$ defectless + $\mathrm{td}(F/K) = \mathrm{rat.rk}(\Gamma_F/\Gamma_K) + \mathrm{td}(k_F/k_K) \implies (F, v)$ defectless | **VERIFIED** |
| **Stacks Project, Tag `04GN`** (Lemma 10.155.1) & **Section Tag `0BSK`** (Section 10.155) | Lemma 10.155.1 (`04GN`): $R^h$ is Henselian, filtered colimit of étale $R$-algebras with $\mathfrak{m}R^h$ maximal and residue field $\kappa$. (`dreamer_wave5.md` mislabeled `04GN` as `0BSK`!) | **VERIFIED (TAG FIXED: `04GN`)** |
| **Stacks Project, Tag `00UE`** (Proposition 10.144.4) | Exact tag & proposition: $R \to S$ étale at $\mathfrak{q} \implies \exists g \in S \setminus \mathfrak{q}$ with $R \to S_g$ standard étale | **VERIFIED** |
| **I. Kaplansky (1942)**, *Maximal fields with valuations*, **Duke Math. J.** **9** (1942), no. 2, 303–321 | Exact title, vol. 9, pp. 303–321; maximal $\iff$ no proper immediate extensions; transcendental-type pseudo-Cauchy sequences | **VERIFIED** |
| **D. Zelinsky (1953)**, *Linearly compact modules and rings*, **Amer. J. Math.** **75** (1953), no. 1, 79–90 | Exact title, vol. 75, pp. 79–90; maximal valuation rings and their finite products are linearly compact | **VERIFIED** |
| **S. Anscombe & F.-V. Kuhlmann (2016)**, *Notes on extremal and tame valued fields*, **J. Symb. Logic** **81** (2016), 400–416 (Thm. 1.9); **F.-V. Kuhlmann (2001)**, *Elementary properties of power series fields over finite fields*, **J. Symb. Logic** **66** (2001), 771–791; **F.-V. Kuhlmann (2016)**, *Crelle* **719**, 1–43 | Verified in Waves 4–5 | **VERIFIED** |

---

### §5B.5 Exact Post-Wave-5 Audited Frontier

Once the 7 residual repairs above are landed in `dreamer_wave5.md` (and the harmless $g = 2 \to 3$ typo in `red_team_wave5.md` Thm. 5A.1), the **100% AUDITED WAVE-5 STATUS** is:
1. **PROVED & AUDITED:**
   - **Theorem 5A:** Full Case A ($\Gamma_F \supsetneq \Gamma_{K_1}$) transfer for **all genera $p_a \ge 0$ (incl. Tate genus-change)** and **all $N \ge 0$ covers** over arbitrary non-standard $K_1 \subseteq_{\mathcal{L}_{\mathrm{FPT}}} K_2 \models T_{\mathrm{1D}}^*$.
   - **Corollary 5B & Theorem 5B$^*$ / Corollary 5B$^*$:** Full $d = 1$ transfer ($K_1 \preceq_{\exists_1(\mathcal{L}_{\mathrm{val}}(t)\cup\{\mathrm{Sol}_d\})} K_2$ and $K_1 \preceq_{\exists_1\forall_1(\mathcal{L}_{\mathrm{ring}}(t))} K_2$) for EVERY maximal $K_1 \models T_{\mathrm{1D}}^*$, and **unconditionally for the rank-$2$ non-standard Hahn field $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$** (including arbitrary wildly ramified extensions $L'/H$ of infinite conductor $c > \mathbb{Z}$ and inseparable coarsened residue field!).
   - **Theorem 5D:** Full **Subcase B1** ($F/K_1$ immediate, $\exists x_2 \in F \setminus K_1$ with $F \subseteq K_1(x_2)^{h, v}$) transfer for all $p_a \ge 0$ and all $N \ge 0$ over arbitrary non-maximal $K_1 \models T_{\mathrm{1D}}^*$.
   - **Theorem 5C (corrected to $\exists_{\mathrm{td} \le 1}(\mathcal{L}_{\mathrm{val}}(t))$ + strengthened via our 3-line genus-$1$ $\gcd(2,3)=1$ proof):** Exact iff-equivalence of full $d = 1, N = 0$ transfer (curves + arbitrary valuation inequalities) with the $\mathrm{td} = 1$ instance of Kuhlmann's `(P1)`; under $\mathrm{Br}[n]$ + Tate–Milne, **ALL geometrically smooth curves of genus $g \le 1$ are completely closed** (for all valuation inequalities, and all purely Artin–Schreier covers!), pushing any $N = 0$ counterexample strictly into **Subcase B2** with geometrically smooth $g \ge 2$ or nonlinear Tate genus-change $p_a \ge 1$ over extremal non-maximal $K_1$ (e.g. $\mathbb{F}_p((t))^{\mathcal{U}}$).
2. **EXACT REMAINING GATE TO FULL $d = 1$ MODEL COMPLETENESS ($\Omega_{\mathrm{1D}}^{\mathrm{B2}}$):**
   - **Subcase B2** ($F/K_1$ immediate, $F \not\subseteq K_1(x)^{h, v}$ for every $x \in F \setminus K_1$) for nonlinear curves ($g \ge 2$ smooth or $p_a \ge 1$ nonlinear Tate genus-change) over extremal non-maximal $K_1 \models T_{\mathrm{1D}}^* + \mathrm{Ext}$ — both at $N = 0$ ($\mathrm{td} = 1$ `(P1)`) and at $N \ge 1$ (where Obstruction 2 proves naive immediate embeddings $F \hookrightarrow \widehat{K}_1$ can split covers!).

---

### §5B.6 Final Verification Sign-Off (Post-`#53` Disk Check)

Verified line-by-line on disk against [`notes/dreamer_wave5.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/dreamer_wave5.md) (`#53`, lines 78–175 & 275–345): **all 7 Audit-5B repairs (Bugs 1–7) landed verbatim and cleanly** (including well-ordered $w_c$-support in $\mathcal{R}$, the 4-line supporting-line no-jump proof, $\exists_{\mathrm{td} \le 1}(\mathcal{L}_{\mathrm{val}}(t))$ + our 3-line $\gcd(2,3)=1$ smooth genus-$1$ closure, the universal lower bound in $\Pi_{\mathrm{ann}}^{\mathrm{curve}}(d, d_H, g, D, n)$, and Stacks Project Tag `04GN`). **Wave 5 is 100% GREEN-LIT.**


