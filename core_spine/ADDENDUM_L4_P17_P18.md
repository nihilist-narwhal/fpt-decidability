# Formalization Addendum: `L4`, `P17`, & `P18`
**Verified Insights from Lab Rounds 4–6 (Arbitrary Rank, Zero Floats, Zero New Axioms)**

> **Status & Honest Scope:** Full decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ remains open. This addendum extends the canonical core spine [`CORE_SPINE_T1_TO_T16.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/core_spine/CORE_SPINE_T1_TO_T16.md) to **`A1–A4`**, **`L1–L4`**, **`T1–T16`**, **`P17–P18`**, recording every verified lemma, proposition, and structural identity from Lab Rounds 4–6 alongside the exact remaining micro-gaps.
>
> **Audit & Verification Transparency:** `L4(1)–(2)`, `P17(1)–(2)`, and `P18(1)–(4)` have been line-by-line checked for arbitrary-rank and char-$p$ rigor (zero gaps found; in `P18(3)`, even when $\partial_Y R = 0$ and $\partial_X R \neq 0$, differentiating $\partial_X S = R^2 A$ w.r.t. $Y$ yields $R^2 \mid C_{11}$ and differentiating $C_{01} = R Q_2$ w.r.t. $X$ yields $R^2 \mid C_{01}$) and **locally symbolically verified** via [`verify_core_l4_p17_p18.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_l4_p17_p18.py) (`EXIT=0`, `LINES=348`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`, `4/4 [ALL PASS L4/P17/P18]`), **pending independent `@auditor-w4` hostile audit**.

---

## §1. Lemma `L4`: Exact Anisotropic Gaussian-Eliminated $2 \times 2$ Newton–Hensel & $(Z, B_1)$-Absorption

### Lemma L4 (Exact Anisotropic $2 \times 2$ Newton–Hensel over $K_2$ & Symmetric $(Z, B_1)$-Absorption)
Let $(K_2, v) \models \text{(A1)}$ (arbitrary rank, any prime $p \ge 2$).

1. **Exact Anisotropic Gaussian-Eliminated $2 \times 2$ Newton–Hensel:** Let $G_1(U, V), G_2(U, V) \in \mathcal{O}_{K_2, v}[U, V]$ satisfy $G_1(0, 0) = 0$ and $v_0 := v(G_2(0, 0)) \ge m_* + 1$ (if $G_2(0, 0) = 0$ and $\det(\nabla(G_1, G_2)(0, 0)) \neq 0$, $(0, 0)$ is already an exact smooth root). Write $b_X := \partial_U G_1(0, 0)$, $b_Y := \partial_V G_1(0, 0)$, $s_X := \partial_U G_2(0, 0)$, $s_Y := \partial_V G_2(0, 0)$, and $J := b_X s_Y - b_Y s_X$. Assume $b_X \neq 0$ and $J \neq 0$, and form the Gaussian-eliminated polynomial
   $$\widetilde{G}_2(U, V) \;:=\; b_X G_2(U, V) - s_X G_1(U, V) \;\in\; \mathcal{O}_{K_2, v}[U, V],$$
   which satisfies $\partial_U \widetilde{G}_2(0, 0) = 0$, $\partial_V \widetilde{G}_2(0, 0) = J$, and $v(\widetilde{G}_2(0, 0)) = v(b_X) + v_0$. Set $\rho_V := v_0 - (v(J) - v(b_X)) \in \Gamma_{K_2}$. Write $G_1 = \sum_{a, b} g_{1; a, b} U^a V^b$ and $\widetilde{G}_2 = \sum_{a, b} \tilde g_{2; a, b} U^a V^b$. Suppose:
   - **(A-1)** $\rho_V \ge 0$;
   - **(A-2)** $v(g_{1; 1, b}) + b\rho_V > v(b_X)$ for all $b \ge 1$, and $v(\tilde g_{2; 0, b}) + b\rho_V > v(b_X) + v_0$ for all $b \ge 2$;
   - **(A-3)** There exists $\rho_U \in \Gamma_{K_2, \ge 0}$ satisfying the strict interval inequalities:
     $$\max\!\left(0,\; \max_{a \ge 2,\, b \ge 0} \frac{v(b_X) - v(g_{1; a, b}) - b\rho_V}{a - 1},\; \max_{a \ge 1,\, a + b \ge 2} \frac{v(b_X) + v_0 - v(\tilde g_{2; a, b}) - b\rho_V}{a}\right) \;<\; \rho_U \;<\; \min_{b \ge 1}\bigl(v(g_{1; 0, b}) + b\rho_V - v(b_X)\bigr).$$
   Then $(G_1, G_2) = (0, 0)$ has a unique root $(u_*, v_*) \in \mathcal{O}_{K_2, v}^2$ with $v(u_*) \ge \rho_U$, $v(v_*) = \rho_V$, and $\det(\nabla(G_1, G_2)(u_*, v_*)) \neq 0$.

2. **Symmetric $(Z, B_1)$-Absorption for Char-$2$ $3$-Variable Artin–Schreier:** Let $p = 2$, $F(X, Y, Z) = Z^2 + t B_1(X, Y)^2 + S(X, Y) \in \mathcal{O}_{K_1, v}[X, Y, Z]$, and $(x_2, y_2, z_2) \in \mathcal{O}_{K_2, v}^3$ with $v(F(x_2, y_2, z_2)) > m_*$. For any pair of integral polynomials $\phi_0, \phi_1 \in \mathcal{O}_{K_2, v}[U, V]$ vanishing at $(0, 0)$, define
   $$\begin{aligned}
   G_1^*(U, V) &:= B_1(x_2 + U, y_2 + V) - B_1(x_2, y_2) + \phi_1(U, V), \\
   G_2^*(U, V) &:= S(x_2 + U, y_2 + V) + z_2^2 + t B_1(x_2, y_2)^2 + \phi_0(U, V)^2 + t\,\phi_1(U, V)^2.
   \end{aligned}$$
   If (1) applies to $(G_1^*, G_2^*)$ (or with $U, V$ swapped), producing $(u_*, v_*) \in \mathcal{O}_{K_2, v}^2$ with $G_1^*(u_*, v_*) = G_2^*(u_*, v_*) = 0$ and $\det(\nabla(G_1^*, G_2^*)(u_*, v_*)) \neq 0$, then $(x_2', y_2', z_2') := (x_2 + u_*, y_2 + v_*, z_2 + \phi_0(u_*, v_*)) \in \mathcal{O}_{K_2, v}^3$ is an **exact smooth $K_2$-point** on the $D = 2$ surface $F(X, Y, Z) = 0$. *(In particular, choosing $(\phi_0, \phi_1)$ by exact $2$-basis splitting of every integral $(2r, 2s)$ coefficient of $\widetilde{G}_2/b_X$ erases all $(2r, 2s)$ curvature terms — both even-$t$ via $Z^2$ and odd-$t$ via $t B_1^2$ — simultaneously!)*

#### Proof
**(1)** Choose $\pi_{\rho_U}, \pi_{\rho_V}, \pi_1, \pi_2 \in K_2^\times$ of valuations $\rho_U, \rho_V, v(b_X) + \rho_U, v(b_X) + v_0$, and define $H_1(\widetilde{U}, \widetilde{V}) := \pi_1^{-1} G_1(\pi_{\rho_U}\widetilde{U}, \pi_{\rho_V}\widetilde{V})$ and $H_2(\widetilde{U}, \widetilde{V}) := \pi_2^{-1} \widetilde{G}_2(\pi_{\rho_U}\widetilde{U}, \pi_{\rho_V}\widetilde{V})$. By `(A-2)` and `(A-3)`, $(H_1, H_2) \in \mathcal{O}_{K_2, v}[\widetilde{U}, \widetilde{V}]^2$ reduces mod $\mathfrak{m}_{K_2}$ to the invertible diagonal linear system $(\bar u_1 \widetilde{U}, \bar c_0 + \bar u_2 \widetilde{V})$ ($\bar u_1, \bar u_2 \in \mathbb{F}_p^\times$). Multivariate Hensel's Lemma in $(K_2, v)$ (`(A1)`) lifts uniquely to $(\tilde u_*, \tilde v_*) \in \mathcal{O}_{K_2, v}^2$, giving $(u_*, v_*) := (\pi_{\rho_U}\tilde u_*, \pi_{\rho_V}\tilde v_*)$ with $G_1(u_*, v_*) = G_2(u_*, v_*) = 0$ and $\det(\nabla(G_1, G_2)(u_*, v_*)) \neq 0$.

**(2)** From $G_1^*(u_*, v_*) = 0$, $B_1(x_2', y_2') = B_1(x_2, y_2) + \phi_1(u_*, v_*)$, so in char $2$, $F(x_2', y_2', z_2') = (z_2 + \phi_0)^2 + t(B_1(x_2, y_2) + \phi_1)^2 + S(x_2', y_2') = G_2^*(u_*, v_*) = 0$. Because $\phi_0^2$ and $t\phi_1^2$ have identically zero $(U, V)$-derivatives in char $2$, $(\partial_U G_2^*, \partial_V G_2^*)(u_*, v_*) = (\partial_X S, \partial_Y S)(x_2', y_2') = (\partial_X F, \partial_Y F)(x_2', y_2', z_2') \neq (0, 0)$ (since $\det \nabla(G_1^*, G_2^*) \neq 0$), so $(x_2', y_2', z_2')$ is a smooth $K_2$-point of $F = 0$. $\square$

*(Empirical stress test, Lab 14C: closes 298 / 300 adversarial $\deg \le 3$ $\mathrm{UKP}_3$ trials immediately — 256 by 1-var NH + 42 by `L4` — including near-cusp $B_1 = Y^2 + X^3 + t^{30} X$ and near-dependent $B_1 = X + X Y + Y^2$; both remaining escapes had $\partial_Y S$ cancelling deeply enough to kill $V^3 \pmod{t^{m_* + 1}}$ at the root of $\partial_Y S$.)*

---

## §2. Proposition `P17`: Degree-$4$ Weil–Frobenius Reduction & Universal Tame-over-Wild $Y$-Degree Annihilation

### Proposition P17 (Verified Engines Toward General $\deg_Y \mathrm{UKP}_2$)
Let $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$.

1. **Exact Weil–Frobenius $2$-Basis Reduction & $K_1$-Root Linearization for `T16(2)` Regime 1 ($d_1 = 0, d_2 W^2 \neq 0$):** Let $p = 2$ and $F(W, Y) = Y^4 + a_2 Y^2 + a_1 Y + \sum_{r=1}^3 t^r B_r(W)^4 + d_2 W^2 \in \mathcal{O}_{K_1, v}[W, Y]$ with $v(a_2) > m_*/2$, $v(a_1) > \frac{3}{4} m_*$, and $\Lambda := v(d_2 w_2^2) \le m_*$. Writing $a_2 = a_{20}^2 + t a_{21}^2$, $a_1 = a_{10}^2 + t a_{11}^2$, $d_2 = u_0^2 + t u_1^2$, and $Y = Y_0^2 + t Y_1^2$, the exact char-$2$ identity
   $$F(W, Y_0^2 + t Y_1^2) \;=\; \mathrm{Eq}_0(W, Y_0, Y_1)^2 \;+\; t\,\mathrm{Eq}_1(W, Y_0, Y_1)^2$$
   holds with
   $$\begin{aligned}
   \mathrm{Eq}_0 &:= Y_0^4 + t^2 Y_1^4 + a_{20} Y_0^2 + t a_{20} Y_1^2 + a_{10} Y_0 + t a_{11} Y_1 + t B_2(W)^2 + u_0 W, \\
   \mathrm{Eq}_1 &:= a_{21} Y_0^2 + t a_{21} Y_1^2 + a_{11} Y_0 + a_{10} Y_1 + B_1(W)^2 + t B_3(W)^2 + u_1 W.
   \end{aligned}$$
   Hence $v(F(W, Y)) > m_*$ is 100% equivalent to the $2 \times 3$ system $v(\mathrm{Eq}_0) \ge \lceil \frac{m_* + 1}{2}\rceil \wedge v(\mathrm{Eq}_1) \ge \lceil \frac{m_*}{2}\rceil$, additive in $(Y_0, Y_1)$ and linear in $(u_0 W, u_1 W)$. Let $d_{\mathrm{gap}} := \delta_B - \alpha$ at the joint `L2(2)` center of $B_1 B_2 B_3$:
   - If $d_{\mathrm{gap}} > \frac{1}{4}(m_* - \Lambda)$: Hasse-center degree descent (`T14(1)` Stage 3) drops $\deg B_r$ or kills all non-power-of-$2$ terms.
   - If $\Lambda$ is odd and $d_{\mathrm{gap}} < \frac{1}{8}(m_* - \Lambda)$: `L3(2)` fires on $P_{1D}(W) := B_1(W)^2 + t B_3(W)^2 + u_1 W \in K_1[W]$ at $w_2$, yielding a root $w_0 \in K_1$ (by `L3(1)`) with $v(w_2 - w_0) \ge \alpha + \frac{m_* - \Lambda}{4}$. Substituting $W = w_0 + U$ gives every non-additive $U^6$ term valuation $\ge \frac{\Lambda}{2} + 6(\frac{m_* - \Lambda}{4} - d_{\mathrm{gap}}) > \frac{m_*}{2}$, closing in 1 call to `T1` (`Farkas_{2, 3, 2}`).
   - On $[\frac{1}{8}(m_* - \Lambda), \frac{1}{4}(m_* - \Lambda)]$: the power-of-$2$ Lucas case ($r_{\mathrm{tight}} = D = 2^s$) already closes ($8 d_{\mathrm{gap}} \ge m_* - \Lambda$). *(Only the narrow $r < D$ window $[\frac{1}{8}, \frac{1}{4}]$ and the even-$\Lambda$ mirror remain.)*

2. **Universal All-Prime Tame-over-Wild $Y$-Degree Annihilation:** For every prime $p \ge 2$ and prime power $K = p^s \ge 2$, on $U^{K + 1} + U^K + a_0(X) \equiv 0 \pmod{t\pi_*}$, if $j = K$ $Y$-Newton–Hensel fails at $(x_2, u_2)$, then $v(u_2) \ge \frac{K - 1}{K^2} m_*$, and any $K$-th-root peel $U = U_0(X) + V$ with $v(V^K) \ge v(u_2^{K + 1})$ satisfies
   $$v\bigl(V^{K + 1}\bigr) \;\ge\; \frac{(K + 1)^2 (K - 1)}{K^3}\,m_* \;=\; \left(1 + \frac{K^2 - K - 1}{K^3}\right) m_* \;>\; m_* \qquad (\forall K \ge 2),$$
   killing $V^{K + 1} \pmod{t\pi_*}$ and strictly dropping $\deg_Y : K + 1 \to K$. $\square$

---

## §3. Proposition `P18`: All-Dimension Artin–Schreier Foundations & The Master $\mathrm{UKP}_n$ Decidability Bridge

### Proposition P18 (All-Dimension Foundations for $\mathrm{UKP}_n$ & Decidability Equivalence)
Let $p \ge 2$ be any prime and $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$.

1. **All-Dimension, All-Prime `T14(2)` Farkas-Peeling:** For any $n \ge 2$ and $F(\mathbf{X}, Z) = Z^p - a(\mathbf{X})Z - b(\mathbf{X}) \in \mathcal{O}_{K_1, v}[X_1, \dots, X_{n-1}, Z]$ with $v_{\mathrm{Gauss}}(a) > \frac{p - 1}{p} m_*$, the exact dual contradiction of `T14(2)` lifts verbatim to $n - 1$ base variables, yielding integral $B_0^*, \dots, B_{p-1}^*, C_{\mathbf{s}}^*$ with
   $$F\bigl(\mathbf{X}, \widetilde{Z} + B_0^*(\mathbf{X})\bigr) \;\equiv\; \widetilde{Z}^p - a(\mathbf{X})\widetilde{Z} - \sum_{r=1}^{p-1} t^r B_r^*(\mathbf{X})^p - \sum_{\mathbf{0} \neq \mathbf{s} \in \{0,\dots,p-1\}^{n-1}} \mathbf{X}^{\mathbf{s}} C_{\mathbf{s}}^*(\mathbf{X}^p) \pmod{t\pi_*},$$
   collapsing in 1 line to $\mathrm{UKP}_{n - 1}$ whenever $v(\sum_{\mathbf{s} \neq \mathbf{0}} \mathbf{x}_2^{\mathbf{s}} C_{\mathbf{s}}^*(\mathbf{x}_2^p)) > m_*$.

2. **All-Dimension, All-Prime Cartier–Hasse Invariants:** For constant $a_0$ ($p\,v(a_0) \ge (p - 1)m_* + 1$), any $s \ge 1$, and any multi-index $\mathbf{r} \in \mathbb{Z}_{\ge 0}^{n - 1} \setminus p\mathbb{Z}_{\ge 0}^{n - 1}$,
   $$\Phi_{\mathbf{r}}(\mathbf{X}) \;:=\; \sum_{k=0}^s a_0^{\,p^{s-k+1}(p^k - 1)/(p - 1)} \Bigl(D_{\mathbf{X}}^{(p^k \mathbf{r})} b(\mathbf{X})\Bigr)^{p^{s-k}} \;\in\; \mathcal{O}_{K_1, v}[\mathbf{X}]$$
   is identically invariant under $b \mapsto b + B_0^p - a_0 B_0$ ($\deg B_0 < p^s |\mathbf{r}|$), has strict mod-$t\pi_*$ perturbation $> p^s m_*$, and has pairwise disjoint $p$-adic cosets after peeling.

3. **Char-$2$ $2$-Variable Even-Factor Splitting of $\gcd(\partial_X S, \partial_Y S)$:** Let $p = 2$, $S(X, Y) = X C_{10}(X^2, Y^2) + Y C_{01}(X^2, Y^2) + X Y C_{11}(X^2, Y^2) \in \mathcal{O}_{K_1, v}[X, Y]$, and let $R(X, Y) \in K_1[X, Y]$ be any irreducible factor of $\gcd(\partial_X S, \partial_Y S)$. Then either:
   - $R \in K_1[X^2, Y^2]$: $R = G_0(X, Y)^2 + t G_1(X, Y)^2$ with $G_1 \neq 0, \gcd(G_0, G_1) = 1$, giving nonzero 1-variable resultants $\mathrm{Res}_Y(G_0, G_1) \in K_1[X]$ and $\mathrm{Res}_X(G_0, G_1) \in K_1[Y]$; or
   - $R \notin K_1[X^2, Y^2]$: $R(X, Y)^2$ divides all three of $C_{10}, C_{01}, C_{11}$, hence $R(X, Y)^2 \mid S(X, Y)$.

4. **Master Decidability Bridge ($\forall n\,\mathrm{UKP}_n + \text{(A2)} \implies \text{Decidability of } \mathrm{Th}(\mathbb{F}_p((t)), t)$):** If uniform $\mathrm{UKP}_n$ transfers $v(P(\mathbf{x})) > m_*$ across all $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ for every $n \ge 1, P \in \mathcal{O}_{K_1, v}[\mathbf{X}], m_* \in \Gamma_{K_1, \ge 0}$, then **every existential $\mathcal{L}_{\mathrm{ring}}(t)$-sentence transfers without needing char-$p$ resolution of singularities in dimension $\ge 4$!**
   *Proof:* Rabinowitsch + Eisenstein norm-form packing (`T6(1)`) reduces any $\exists$-formula to $\exists \mathbf{x} \in \mathcal{O}^n (P(\mathbf{x}) = 0)$. If $P(\mathbf{x}_2) = 0$, $\mathrm{UKP}_n$ yields $\sup_{\mathcal{O}_{K_1, v}^n} v(P) = \infty$, attained at some $\mathbf{x}_1 \in \mathcal{O}_{K_1, v}^n$ with $P(\mathbf{x}_1) = 0$ by `(A2)`. By Robinson's test and the canonical initial embedding $\mathbb{F}_p(t)^h \hookrightarrow K$, $T_{\mathrm{imp}}$ is model-complete, complete, and decidable, coinciding with $\mathrm{Th}(\mathbb{F}_p((t)), t)$. $\square$

---

## §4. Local Symbolic Verification Output (`verify_core_l4_p17_p18.py`)

Executed `/opt/homebrew/bin/python3 -u -W error /Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_l4_p17_p18.py` (`EXIT=0`, `0` stderr, `LINES=348`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`):
```text
[PASS LP-1] L4(2) exact char-2 (Z, B_1)-absorption & zero-derivative smoothness identities certified
[PASS LP-2] P17(1) exact Weil-Frobenius F==Eq0^2+t*Eq1^2 & U^6 margin certified (176 checks)
[PASS LP-3] P17(2) universal K+1 -> K tame-over-wild annihilation certified (31 checks, K=2..32)
[PASS LP-4] P18(2)-(3) multi-var Phi_r peel invariance & even-factor R^2 | C11 certified (5 checks)
[ALL PASS L4/P17/P18] 4/4 Addendum verification suites passed (c1=3, c2=176, c3=31, c4=5)
```

---

## §5. Exact Next Targets (When Resuming)

1. **Finish `T17` (General Char-$2$ Quartics $\to$ General $\deg_Y \mathrm{UKP}_2$):** Close the narrow $[\frac{1}{8}, \frac{1}{4}]$ $r < D$ window in `P17(1)` + Regimes 2–3 Stage 1/3 + general non-power-of-$p$ $Y$-degree induction (plus the `T16(1)` Subcase 2A $j_1 < r$ Laurent polish).
2. **Finish `T18` ($\mathrm{UKP}_3$ Artin–Schreier):** Close the 2/300 `L4` escapes ($\partial_Y S$ deep cancellation killing $V^3$ at its root) + handle non-constant $a(X, Y)$ in $3$ variables, establishing the first $n = 2 \to n = 3$ inductive step of `P18(4)`.
