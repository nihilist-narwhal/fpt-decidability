# Constructive Zero-Krull Characteristic-$p$ Kochen Compiler, Regular-Model $g \ge 1$ `ANLB` Closure, Multi-Channel Masters, and the $n = 3$ Cartier Frontier

**Track:** Pillar 1 Formal Harvest H1 (`phase2_ukp3/`)  
**Date:** 2026-12-06  
**Standalone Verifier:** [verify_p1_kochen_compiler.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_kochen_compiler.py) (`174/174` exact checks PASS: `s1=50, s2=39, s3=27, s4=24, s5=17, s6=17`, `/opt/homebrew/bin/python3 -u -W error` `EXIT = 0`, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`)  
**Upstream Foundations:** [MAXIMAL_A1_HULL_TILTING_AND_SURFACE_WALLS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/MAXIMAL_A1_HULL_TILTING_AND_SURFACE_WALLS.md) (`Theorem K-Hull`, `Lemma KOCH-OP`, `Theorem KOCH-EQ`), [EXPLICIT_KOCHEN_CERTIFICATES_AND_W30_COMPLEXITY.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/EXPLICIT_KOCHEN_CERTIFICATES_AND_W30_COMPLEXITY.md) (`Theorem KOCH-CERT`, `Theorem ANLB`), and Round 12–13 discovery labs (`LAB_R12_KOCHEN_FRACTAL.md`, `LAB_R12_NONHAHN_N3_KOCHEN.md`, `LAB_R12_KOCHEN_COMPILER_N2.md`, `LAB_R13_2D_NH_CRIT_KOCHEN.md`, `LAB_R13_C7_CARTIER_EXPAND.md`, `LAB_R13_KOCHEN_COMPLETE_N2.md`).

> **Epistemic, Citation, and Domain Discipline (`CF_SPINE` + `#151` + `#182`/`#184`):**
> - Every theorem and claim below carries an explicit `CF_SPINE` label: `[Proved here]`, `[Verified computationally]`, `[Cited]`, `[Conditional on ...]`, or `[Open]`.
> - **Strict `#151` Resolution Guardrail:** Embedded resolution (**Cossart–Jannsen–Saito 2009**, `arXiv:0905.2191` / Lipman / Abhyankar) is invoked **exclusively** in dimension $\le 2$ (specifically, 2D ambient base models $(f(X) \cdot t = 0) \subset \mathbb{A}^1_{\mathcal{O}_{K_1}}$ of hyperelliptic curves $Y^2 = f(X)$, since $\dim \mathbb{A}^1_{\mathcal{O}_{K_1}} = 2$, whereas $\dim \mathbb{A}^2_{\mathcal{O}_{K_1}} = 3$ and $\dim \mathbb{A}^3_{\mathcal{O}_{K_1}} = 4$). Non-embedded resolution (**Cossart–Piltant 2008/2009/2019**) is cited solely in dimension $\le 3$ (and non-embedded dim-2 regular models $\mathcal{C} \to \operatorname{Spec} \mathcal{O}_{K_1}$ of curves $C / K_1$ exist unconditionally by Abhyankar/Lipman). Embedded resolution of 3-folds inside $\mathbb{A}^2_{\mathcal{O}_{K_1}}, \mathbb{A}^4$, or $\mathbb{A}^5$ is NEVER assumed.
> - **Explicit Domain Tagging (`#182`/`#184`):** Every Kochen certificate specifies whether it holds **Global on $L^n$** (unconstrained variables in $F = K(\mathbf{Y})$), on the **`Theorem ANLB` integral $\gamma_p$-box** ($X_i = \gamma_p(U_i) \in R_\gamma(K(\mathbf{U}))$), or on an **$\mathcal{O}_L$-box**. Every unit denominator is proved **purely algebraically** in $1 + t R_\gamma$ (or $2 + t R_\gamma$ for odd $p$) with **ZERO appeal to Krull's Theorem or valuation case-splitting**.

---

## §0. Executive Summary & Theorem Atlas

Let $(K, v, t)$ be a valued field of characteristic $p \ge 2$ satisfying `(A1-loc)` ($k_K = \mathbb{F}_p$, $v(t) = 1$ minimal positive in $\Gamma_K$, arbitrary valuation rank $\ge 1$). For $F = K(\mathbf{Y})$, define the characteristic-$p$ Kochen operator $\gamma_p(z) := \frac{z^p - z}{t((z^p - z)^2 - 1)}$, the localized Kochen subring $R_0(K; S) := (1 + t \mathcal{O}_K[\gamma_p(S)])^{-1} \mathcal{O}_K[\gamma_p(S)]$, and its integral closure $R_\gamma(F) := \widetilde{R}_0(K; F) \subseteq F$ (note `Lemma KOCH-OP` `[Cited]`). Whenever an explicit monic integral equation of degree $N$ over $R_0(K; S)$ holds for $f \in F$ (with leading unit in $1 + t \mathcal{O}_K[\gamma_p(S)]$), evaluating at any point of any `(A1-loc)` extension $(L, v)/(K, v)$ avoiding the finitely many poles forces $v(f) \ge 0$ purely by integral closedness of $\mathcal{O}_L$ — **with zero Krull, zero compactness, and explicit computable complexity**.

| Section & Theorem | Scope & Core Achievement | Domain Scope | Epistemic Tag | Verifier |
|---|---|---|---|---|
| **§1.1 `C1–C6`, `Thm. C3-ALLPRIME`** | Universal Zero-Krull combinators for **all $p \ge 2, d \ge 2, 1 \le r < d$** via exact 3-cluster $t$-adic Newton-polygon resultant proof (monic deg $2p$ independent of $d, r$!) | **Global on $F$** (`C1–C4`); **$\gamma_p$-box** (`C5–C6`) | `[Proved here]` | `Suite 1` (`50`) |
| **§1.2 `Thm. K-MONIC-CLAMP` & `T17` Compilation** | Global outer-region affine-jump eliminator + constructive compilation of `UKP_1` & all 4 `T17-AllDeg-UKP2` engines ($I_4(L(B)) = a_1^7 D_4(B)$ + mid-depth Lucas peel) | **Global on $F$** (`K-MONIC-CLAMP`); **$\gamma_p$-box** (`T17`) | `[Proved here]` | `Suite 1` |
| **§2.1 `Thm. K-POINTLESS-RES` (`C-FERMAT-NULL`)** | Universal 1-line Zero-Krull certificate for **every** mod-$t$ pointless variety (any $g \ge 0$, any $n \ge 1$) + Hasse–Weil threshold at $p = 5$ | **$\gamma_p$-box** (all 3 charts for $\mathbb{P}^2$-pointless!) | `[Proved here]` | `Suite 2` (`39`) |
| **§2.2 `Thm. CONIC-ALLODD` & 4 Deep Genus-$g$ Families** | All-odd-$p$ global conic $W(3-W) \in 2 + t R_\gamma$ + depth-independent $O(1)$ certificates for deep bad-reduction smooth $g = 1, 2, 3, \frac{p(p-1)}{2}$ curves | `CONIC-ALLODD` & `2B` (`C_k^{cusp}`): **Global on $L^2$**; `2A, 2C, 2D`: **$\gamma_p$-box** | `[Proved here]` | `Suite 2` |
| **§3 `Lemma K-PATCH-GLUE` & `Thm. REG-MOD-KOCH`** | Universal algebraic patch gluing + `#151`-legal dim-2 `CJS-2009` on $(f(X)\cdot t = 0) \subset \mathbb{A}^1_{\mathcal{O}_{K_1}}$ for hyperelliptic curves (3-leaf theorem + `Leaf(M)` unit-$\varepsilon$ + `Leaf(R-wall)` & `Leaf(M-wall)` checks) | **Global on $L^2$** (`H_k^{3leaf}`); **$\gamma_p$-box** (general affine) | `[Proved here]` *(hyperelliptic)* / `[Open]` *(non-hyp ambient $\mathbb{A}^2_{\mathcal{O}_{K_1}}$)* | `Suite 3` (`27`) |
| **§4 `Thm. M-ALLPRIME`, `CHAN-TREE`, `FRAC-KOCH-O1`** | Global all-odd-$p$ 2-channel master ($p \ge 3$), recursive $p^e$-channel tree + 3 channel projections, Global $L^3/L^4$ `FRAC-KOCH-O1`, Ideal-Syzygy, & `K-TUBE-GLUE` | `M-ALLPRIME`, `CHAN-TREE`, `FRAC-KOCH-O1`, `Ideal-Syzygy`: **Global on $L^n$**; `H_k^{tube}`: **$\gamma_3$-box in $Y$ only** | `[Proved here]` | `Suite 4` (`24`) |
| **§5 Fibered Surfaces & `FrobShadow-BILIN-LEAK`** | All-3-regime Hilbert surface `S_k^{3Reg}` + elliptic torsor `S_k^{Ell3Reg}` (with `#208` $H_{1,-}^2$ clamp) + wild AS fibration + `FrobShadow` (`#206` $\nabla_U P_F \not\equiv 0$!) + `EllFrob` syzygy | `S_k^{3Reg}`: **Global on $L^3$**; `S_k^{Ell3Reg}`, `S_k^{AS-fib}`, `EllFrob`: **$\gamma_p$-box** | `[Proved here]` | `Suite 5` (`17`) |
| **§6 `C7` Cartier Semantics & `BOSS-R13-1` Dichotomy** | `CARTIER-KOCHEN-VALID` (arbitrary rank, `(A1-Hens)` vs `(Imp-1)` separation), `CARTIER-NO-ALGEBRAIC-SECTION`, Depth-1 `C7`, & `CARTIER-RENORM` vs. `FROB-SHADOW-LEAK` | **$\mathcal{O}_L$-box** / Cartier $\gamma_p$-box | `[Proved here]` | `Suite 6` (`17`) |
| **§7 Remaining Frontier** | Exact isolation of `FIB-PBASIS-WALL` ($3^{2k-1}$ coupled multi-coord $p$-basis + `#151` dim-4 wall) & $n \ge 3$ inductive lift | — | `[Open]` | `Suite 6E` |

---

## §1. Universal Zero-Krull Algebraic Kochen Combinators (`C1–C6`, `C3-ALLPRIME`, `K-MONIC-CLAMP`)

### 1.1 Universal All-Prime Monic Degree-$2p$ Combinators — `[Proved here]`

**Theorem C1–C5 & C3-ALLPRIME (Universal Zero-Krull Algebraic Basis for All $p \ge 2$) — `[Proved here]`.**
Let $(K, v, t)$ satisfy `(A1-loc)` in arbitrary characteristic $p \ge 2$ and arbitrary rank, and let $F = K(\mathbf{Y})$. Every rational function below satisfies an explicit, purely algebraic monic integral relation over $R_0(K; S)$ with **zero Krull appeal**:

1. **`C1 (K-UNIT)` — Global on $F$:** If $x \in R_\gamma$ satisfies $x^d + \sum_{i=0}^{d-1} c_i x^i = 0$ ($c_i \in R_0$), then $u := (1 + t x)^{-1}$ satisfies
   $$Q_u(u) \;:=\; (1 - u)^d + \sum_{i=0}^{d-1} t^{d - i} c_i u^{d - i} (1 - u)^i \;=\; 0,$$
   whose $u^d$-coefficient lies in $(-1)^d + t R_0 \subseteq R_0^\times$ (`Suite 1A`).

2. **`C2 (K-ANISO-FORM)` — Global on $F$ (All $p \ge 2$, All $d \ge 2$):** For **every** monic $\mathbb{F}_p$-root-free polynomial $h(T) \in \mathbb{F}_p[T]$ of degree $d \ge 2$, every $0 \le k < d$, and any $R \in F^\times$, put $g := \gamma_p(R)$ and $P_g(R) := t g((R^p - R)^2 - 1) - (R^p - R) = 0$. Then the Sylvester resultant
   $$\Phi_{h, k}(z) \;:=\; \operatorname{Res}_R\bigl(P_g(R),\; z h(R) - R^k\bigr) \;\in\; \mathbb{F}_p[t, g][z]$$
   has **exact degree $2p$ in $z$ (independent of $d$!)** and leading $z^{2p}$-coefficient in $\bigl(\prod_{c \in \mathbb{F}_p} h(c)\bigr) + t \mathbb{F}_p[t, g] \subseteq R_0(K; \{R\})^\times$, certifying $R^k / h(R) \in R_\gamma(K; \{R\})$ (and hence $R^d / h(R) = 1 - \sum_{k < d} h_k R^k / h(R) \in R_\gamma$).

   *Proof (2-Cluster $t$-Adic Newton-Polygon Proof over $K_g := \mathbb{F}_p(g)((t))$).* Over $\overline{K_g}$, $P_g(R) = t g R^{2p} - 2 t g R^{p+1} - R^p + t g R^2 + R - t g$ has degree $2p$ and leading coefficient $t g$. Its $t$-adic Newton polygon has exact slopes $0$ (multiplicity $p$, roots $R_c = c + O(t)$ for $c \in \mathbb{F}_p$) and $-1/p$ (multiplicity $p$, roots $R_\beta$ solving $R_\beta^p = g^{-1} t^{-1}(1 + O(t^{1/p}))$, so $\prod_{\beta=1}^p R_\beta = (-1)^p(-g^{-1} t^{-1})(1 + O(t^{1/p})) = g^{-1} t^{-1}(1 + O(t^{1/p}))$ in $\mathbb{F}_p$). By the product formula, $\Phi_{h, k}(z) = (t g)^d \prod_{\alpha=1}^{2p} (z h(R_\alpha) - R_\alpha^k)$ has degree $2p$ in $z$ with leading $z^{2p}$-coefficient:
   $$(t g)^d \left(\prod_{c \in \mathbb{F}_p} h(R_c)\right) \left(\prod_{\beta=1}^p h(R_\beta)\right) \;=\; t^d g^d \cdot \Bigl(\prod_{c \in \mathbb{F}_p} h(c) + O(t)\Bigr) \cdot \Bigl(\bigl(g^{-1} t^{-1}\bigr)^d (1 + O(t^{1/p}))\Bigr) \;=\; \prod_{c \in \mathbb{F}_p} h(c) + O(t^{1/p}).$$
   Since $\Phi_{h, k}(z) \in \mathbb{F}_p[t, g][z]$ has integral $t$-exponents, the leading $z^{2p}$-coefficient lies strictly in $\prod_{c \in \mathbb{F}_p} h(c) + t \mathbb{F}_p[t, g] \subseteq R_0(K; \{R\})^\times$ (as $h$ has no $\mathbb{F}_p$-roots!). Moreover, on Cluster 1 ($v_t(R_c) \ge 0$), $v_t(R_c^k) \ge 0 = v_t(h(R_c))$, and on Cluster 2 ($v_t(R_\beta) = -1/p$), $v_t(R_\beta^k) = -k/p > -d/p = v_t(h(R_\beta))$, so every lower $z^j$-coefficient already lies in $\mathbb{F}_p[t, g]$. $\blacksquare$

3. **`C3 (K-MONOMIAL-COSET)` & `Theorem C3-ALLPRIME` (All Auxiliary Numerators!) — Global on $F$ (All $p \ge 2, d \ge 2, 1 \le r < d$):** Let $c \in \mathbb{F}_p^\times$, $0 \le k < d$, and $a \in \mathbb{Z}_{\ge 0}$ satisfy **$k - a \le d - r$**. For any $U \in F$, set $g := \gamma_p(t U)$, $\widetilde{P}_g(U) := t^{-1} P_g(t U) \in \mathbb{F}_p[t, g][U]$, and $Q(U, s) := s(1 + c t^r U^d) - t^a U^k$. Then $t^{-(2p - 1) r} \operatorname{Res}_U(\widetilde{P}_g(U), Q(U, s)) \in \mathbb{F}_p[t, g][s]$ has **exact degree $2p$ in $s$ (independent of $d, r, a, k$!)** and leading $s^{2p}$-coefficient in $(-1)^d c^{2p - 1} + t \mathbb{F}_p[t, g] \subseteq R_0(K; \{t U\})^\times$, certifying
   $$s_{d, r, c}^{(a, k)}(U) \;:=\; \frac{t^a U^k}{1 + c t^r U^d} \;\in\; R_\gamma\bigl(K; \{t U\}\bigr)$$
   purely algebraically (`Suite 1C` verifies exact $M = (2p - 1) r$ and leading unit $(-1)^d c^{2p - 1}$ across all 9 basic & auxiliary cases, including $\gcd(4, 2) > 1$!). In particular, **every** building block used in this paper is unconditionally certified in monic degree $2p$ for **all** primes $p \ge 2$:
   - Basic coset inverses $s_{d, r, c}(U) = (1 + c t^r U^d)^{-1}$ ($a = k = 0$: $0 \le d - r$);
   - Strict valuation switches $h_+(R) := \frac{t}{t + R^p} = s_{p, p-1, 1}(R/t)$ and $h_-(R) := 1 - h_+(R) = \frac{R^p}{t + R^p}$, plus exact auxiliary multipliers $h_+(R)(R/t) = \frac{R}{t + R^p} = s_{p, p-1, 1}^{(0, 1)}(R/t)$ ($1 \le 1$) and $h_-(R) R^{-1} = \frac{R^{p-1}}{t + R^p} = s_{p, 1, 1}^{(0, 1)}(R^{-1})$ ($1 \le p - 1$; verified by `rf_eq` for $p = 2, 3, 5$ in `Suite 1C`);
   - Odd-$p$ conic numerators $b_i = \frac{Z_i}{1 - c t Z_i^2}$ ($d = 2, r = 1, a = 0, k = 1$: $1 \le 1$);
   - All-odd-$p$ 2-channel auxiliary numerators $s_{W, k} = \frac{W^k}{1 - t W^p}$ ($0 \le k \le p - 1$: $k \le p - 1$), $s_{Y, 1} = \frac{Y}{1 - t^2 Y^p}$ ($1 \le p - 2$), and $s_{Y, p-1}^* = \frac{t Y^{p-1}}{1 - t^2 Y^p}$ ($(p - 1) - 1 = p - 2 \le p - 2$).

   *Proof (3-Cluster $t$-Adic Newton-Polygon Proof).* Over $\overline{K_g}$, $\widetilde{P}_g(U) = g t^{2p} U^{2p} - 2 g t^{p+1} U^{p+1} - t^{p-1} U^p + g t^2 U^2 + U - g$ has leading coefficient $g t^{2p}$ and $2p$ roots in three exact $t$-adic clusters:
   - **Cluster 1 ($1$ root):** $U_0 = g + O(t)$ ($v_t(U_0) = 0$). Here $v_t(1 + c t^r U_0^d) = 0$ (lead $1$) and $v_t(t^a U_0^k) = a \ge 0$.
   - **Cluster 2 ($p - 1$ roots):** $U_j = \zeta_j t^{-1}(1 + O(t))$, $\zeta_j \in \mathbb{F}_p^\times$ ($v_t(U_j) = -1$). Since $r < d$, $v_t(1 + c t^r U_j^d) = r - d < 0$ (lead $c \zeta_j^d t^{r - d}$, with $\prod_{\zeta \in \mathbb{F}_p^\times} \zeta = -1$ by Wilson's Theorem), and $v_t(t^a U_j^k) = a - k \ge r - d$ by hypothesis $k - a \le d - r$.
   - **Cluster 3 ($p$ roots):** $U_\beta^p = g^{-1} t^{-(p+1)}(1 + O(t^{1/p}))$ ($v_t(U_\beta) = -1 - 1/p$, with $\prod_{\beta=1}^p U_\beta = (-1)^p(-g^{-1} t^{-(p+1)})(1 + O(t^{1/p})) = g^{-1} t^{-(p+1)}(1 + O(t^{1/p}))$ in $\mathbb{F}_p$). Here $v_t(1 + c t^r U_\beta^d) = r - d - d/p < 0$ (lead $c t^r U_\beta^d$), and $v_t(t^a U_\beta^k) = a - k - k/p > r - d - d/p$ (strict inequality since $k - a \le d - r$ and $k < d$).
   Computing the leading $s^{2p}$-coefficient of $\operatorname{Res}_U(\widetilde{P}_g, Q) = (g t^{2p})^d \prod_{\alpha=1}^{2p} Q(U_\alpha, s)$:
   $$(g t^{2p})^d \cdot 1 \cdot \Bigl((-1)^d c^{p-1} t^{(p-1)(r-d)}\Bigr) \cdot \Bigl(c^p t^{p r} \bigl(g^{-1} t^{-(p+1)}\bigr)^d\Bigr) \;=\; (-1)^d c^{2p - 1}\, t^{(2p - 1) r}\bigl(1 + O(t^{1/p})\bigr),$$
   where both $g^d \cdot g^{-d} = 1$ and $t^{(2p - (p-1) - (p+1)) d} = t^0$ cancel identically, leaving exact $t$-exponent $(2p - 1) r$. Because every cluster satisfies $v_t(t^a U_\alpha^k) \ge v_t(1 + c t^r U_\alpha^d)$, every $s^j$-coefficient of $\operatorname{Res}_U(\widetilde{P}_g, Q)$ is divisible by $t^{(2p - 1) r}$ in $\mathbb{F}_p[t, g]$, and dividing out $t^{(2p - 1) r}$ yields a degree-$2p$ polynomial in $\mathbb{F}_p[t, g][s]$ with leading unit in $(-1)^d c^{2p - 1} + t \mathbb{F}_p[t, g] \subseteq R_0(K; \{t U\})^\times$. $\blacksquare$

4. **`C4 (K-GLUE-0 & K-GLUE-STRICT)` — Global on $F$:** Exact binomial gluing identities $(h_+ + h_-)^{A + B} = 1$ (and anisotropic norm gluing $(e_0^2 + e_0 e_2 + e_2^2)^{A+B} = 1$ at $p = 2$, $(e_0 - d_p e_2)^{A+B} = 1$ at odd $p$).

5. **`C5 (K-RESIDUE-SPLIT)` — On $X \in R_\gamma(F)$ (e.g. $\gamma_p$-box $X = \gamma_p(U)$), ZERO `K-UNIT` call!** Put $r(X) := ((X^p - X)^2 - 1)\gamma_p(X) \in R_\gamma$, so $X^p - X = t r(X)$. Setting $Z := X^p + t$ and $F(Z) := \prod_{c \in \mathbb{F}_p}(Z - c) = Z^p - Z$, logarithmic differentiation gives $\sum_{c \in \mathbb{F}_p} \frac{1}{Z - c} = \frac{F'(Z)}{F(Z)} = \frac{-1}{Z^p - Z}$. Since $(X - c)^p + t = Z - c$ and $Z^p - Z = (X^p + t)^p - (X^p + t) = (X^p - X)^p + t^p - t = -t\bigl(1 - t^{p - 1}(1 + r(X)^p)\bigr)$ in char $p$, multiplying by $t$ yields identically in $\mathbb{F}_p(t, X)$:
   $$\sum_{c \in \mathbb{F}_p} h_+(X - c) \;=\; \frac{1}{1 - t^{p - 1}(1 + r(X)^p)} \quad\Longrightarrow\quad \pi_c(X) \;:=\; \bigl(1 - t^{p - 1}(1 + r(X)^p)\bigr)\, h_+(X - c) \;\in\; R_\gamma,$$
   satisfying $\sum_{c \in \mathbb{F}_p} \pi_c(X) = 1$ and $\pi_c(X) \frac{X - c}{t} \in R_\gamma$ with zero `C1` call (`Suite 1D`, $p = 2, 3, 5$). $\blacksquare$

6. **`C6 (K-TUBE-GLUE)` — On $\gamma_p$-box:** For any curved polynomial tube $P_\gamma(\mathbf{X}) = H(\mathbf{X})^2 + t^{2\gamma + 1} U(\mathbf{X})$ ($U$ residue-anisotropic on $\mathcal{O}_K^n$), introducing the single tubular generator $V = H(\mathbf{X}) / t^{\gamma + 1}$ replaces $p^\gamma$ coordinate balls by $O(1)$ Kochen generators without rational parameterization of $H = 0$ (see §4.4 for the exact 1-line `H_k^{tube}` identity).

### 1.2 `Theorem K-MONIC-CLAMP` & Constructive Compilation of `UKP_1` and `T17-AllDeg-UKP2` — `[Proved here]`

**Theorem K-MONIC-CLAMP (Global Zero-Krull Affine-Jump Outer-Region Eliminator) — `[Proved here]`.**
Let $G(\widehat{X}) = \widehat{X}^d + \sum_{i=0}^{d-1} c_i \widehat{X}^i \in \mathcal{O}_K[\widehat{X}]$ be monic of degree $d \ge 1$, and let $\widehat{X} \in F$ be **unconstrained** (Global on $F$). Set $h_+ := h_+(G(\widehat{X}))$, $h_- := 1 - h_+$, and $u := h_+ \widehat{X}$. Then:
1. $u$ satisfies the explicit monic degree-$d$ equation $u^d + \sum_{i=0}^{d-1} c_i h_+^{d - i} u^i - h_+^{d - 1}(h_+ G(\widehat{X})) = 0$ over $R_\gamma(K; \{G\})$ (since $h_+ G(\widehat{X}) = t \cdot h_+(G)(G/t) \in t R_\gamma$ by `Theorem C3-ALLPRIME`), so $u \in R_\gamma(F)$ purely algebraically;
2. Defining $Q_*(u, h_+) := \sum_{i=0}^{d-1} c_i \bigl(\sum_{j=0}^{d - i - 1} h_+^j\bigr) u^i \in \mathcal{O}_K[u, h_+]$, we have the exact identity $G(u) - h_+^d G(\widehat{X}) = h_- Q_*(u, h_+)$ (`Suite 1E`, $p = 2, 3, 5; d = 2, 3$), yielding the 1-line global lift:
   $$\frac{t^m}{G(\widehat{X})} \;=\; \frac{t^m}{G(u)} \cdot \Bigl(h_+^d + \bigl(h_- G(\widehat{X})^{-1}\bigr)\, Q_*(u, h_+)\Bigr) \;\in\; R_\gamma(F)$$
   whenever $t^m / G(u) \in R_\gamma$ on the integral variable $u \in R_\gamma$.

*Proof.* Expand $G(u) - h_+^d G(\widehat{X}) = \sum_{i=0}^{d-1} c_i (h_+^i - h_+^d) \widehat{X}^i = \sum_{i=0}^{d-1} c_i (1 - h_+^{d-i}) u^i = (1 - h_+) \sum_{i=0}^{d-1} c_i (\sum_{j=0}^{d-i-1} h_+^j) u^i = h_- Q_*(u, h_+)$. Dividing by $G(u) G(\widehat{X})$ and multiplying by $t^m$ gives the lift; $h_- G(\widehat{X})^{-1} \in R_\gamma$ by `Theorem C3-ALLPRIME`. $\blacksquare$

**Constructive Compilation of `UKP_1` & All 4 `T17-AllDeg-UKP2` Engines (and Verbatim Lift of `C1–C6` to $n \ge 3$) — `[Proved here]` / `[Verified computationally]`:**
- **`UKP_1` Compiler:** Recursive `C5` residue splitting + Newton-polygon affine desert jumps (`K-GLUE-STRICT-JUMP`) lifted globally via `K-MONIC-CLAMP` compiles any univariate $G(X) \in \mathcal{O}_K[X]$ in $O_{p, d}(1)$ nodes independent of $m$ (`Suite 1G` verifies exact 3-generator $O(1)$ factorization of the 2-cluster quartic $(X^2 + t^{2k+1})((X - 1)^2 + t^{2r+1})$ independent of $k, r$; cf. `LAB_R12_KOCHEN_COMPILER_N2.md` §2).
- **`T17-AllDeg-UKP2` Rational-Chart Engines (`Suite 1F` & `LAB_R12_KOCHEN_COMPILER_N2.md` §3):**
  1. `T17-GaloisNormCollapse`: compiles globally in 1 degree-$2p$ step via `C2` + `C1`;
  2. `T17-O1-AllE`: for additive $L(W) = W^4 + a_2 W^2 + a_1 W$ ($p = 2, d = 4$), the exact Cartier–Hasse identity is $I_4(L(B)) := a_1^6 D_4(L(B)) + a_2(a_1^2 D_2(L(B)) + a_2 D_1(L(B))^2)^2 + a_1^2 D_1(L(B))^4 = a_1^7 D_4(B)$ (`Suite 1F`), which vanishes identically whenever $D_4(B) = 0$ (in particular for every degree-$\le 3$ peel polynomial $B$), pinning 1-variable obstructions directly into the `UKP_1` compiler;
  3. `T17-AllDeg-FracCore`: mid-depth non-additive Lucas-peel cascades ($W^4 + t^{k+2} W^3 + t^{2k+2}(1 + t X^2) W^2 + (t^{3k+2}(1 + t X^2)^2 + t^{3k+4}) W + P_0(X)$) collapse identically under $W = t^k(1 + t X^2) + U$ (`Suite 1F`) to 2 generators on the $\gamma_2$-box;
  4. **Verbatim Lift to $n \ge 3$:** Because `C1–C6` and `K-MONIC-CLAMP` operate on arbitrary rational functions in $F = K(Y_1, \dots, Y_n)$, every combinator lifts verbatim to all $n \ge 3$ (see §4–§5).

---

## §2. Pointless Smooth Curves of Genus $g \ge 1$: `K-POINTLESS-RES`, `CONIC-ALLODD`, and Four Deep Bad-Reduction Families

### 2.1 `Theorem K-POINTLESS-RES` (`C-FERMAT-NULL`) & Hasse–Weil Sharpness — `[Proved here]`

**Theorem K-POINTLESS-RES (Universal Zero-Krull Certificate for Mod-$t$ Pointless Varieties) — `[Proved here]`** *(independently discovered as `C-FERMAT-NULL` in `LAB_R13_2D_NH_CRIT_KOCHEN.md`)*.
Let $H(\mathbf{X}) = \overline{H}(\mathbf{X}) + t H_1(\mathbf{X}) \in \mathcal{O}_K[X_1, \dots, X_n]$ be **any** polynomial of degree $d$ in **any** dimension $n \ge 1$ (and arbitrary genus $g \ge 0$) such that $\overline{H}(\mathbf{c}) \neq 0$ for all $\mathbf{c} \in \mathbb{F}_p^n$. Then deterministic multivariate reduction modulo the universal Gröbner basis $\{X_1^p - X_1, \dots, X_n^p - X_n\}$ computes explicit polynomials $Q_1, \dots, Q_n \in \mathbb{F}_p[\mathbf{X}]$ of degree $\le (p - 1) d - p$ satisfying $\overline{H}(\mathbf{X})^{p - 1} = 1 + \sum_{i=1}^n (X_i^p - X_i) Q_i(\mathbf{X})$ identically in $\mathbb{F}_p[\mathbf{X}]$. Consequently, on the **`Theorem ANLB` $\gamma_p$-box** $X_i = \gamma_p(U_i) \in R_\gamma(K(\mathbf{U}))$ (where $X_i^p - X_i = t r(X_i)$):
$$\frac{1}{H(\gamma_p(\mathbf{U}))} \;=\; \frac{H(\gamma_p(\mathbf{U}))^{p - 2}}{1 + t\Bigl(\sum_{i=1}^n r(\gamma_p(U_i))\, Q_i(\gamma_p(\mathbf{U})) + \widetilde{H}_1(\gamma_p(\mathbf{U}))\Bigr)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma\bigl(K(\mathbf{U})\bigr)$$
with **0 polynomial-dependent auxiliary Kochen generators** beyond the $n$ nested coordinate generators $\gamma_p(X_i) = \gamma_p(\gamma_p(U_i))$ needed to form $r(X_i) = ((X_i^p - X_i)^2 - 1)\gamma_p(X_i)$ (note $r(\gamma_p(U))$ is non-integral over $R_0(K; \{U\})$ alone over $\mathbb{F}_{p^2}[[t]]$), and **monic degree $1$**.

*Proof.* Reducing $\overline{H}^{p-1} - 1$ modulo $(X_1^p - X_1, \dots, X_n^p - X_n)$ yields a remainder $R(\mathbf{X})$ of degree $\le p - 1$ in every variable $X_i$. By Fermat's Little Theorem, $R(\mathbf{c}) = \overline{H}(\mathbf{c})^{p-1} - 1 = 0$ for all $\mathbf{c} \in \mathbb{F}_p^n$, forcing $R \equiv 0$ identically by uniqueness of $\mathbb{F}_p^n$-interpolation. Lifting $\overline{H} = H - t H_1$ expands $H^{p-1} = \overline{H}^{p-1} + t \widetilde{H}_1 = 1 + t(\sum r(X_i) Q_i + \widetilde{H}_1) \in 1 + t R_\gamma$. Multiplying by $H^{p-2} \in R_\gamma$ gives the result. $\blacksquare$

**Hasse–Weil Sharpness & Verified Smooth Mod-$t$ Models (`Suite 2.1–2.2` `[Verified computationally]`):**
- At $p = 5$, Hasse–Weil gives $|E(\mathbb{F}_5)| \ge 6 - 2\sqrt{5} > 1$, so **0 of 25** Weierstrass cubics over $\mathbb{F}_5$ are smooth and affine-pointless (`Suite 2.1`); pointless smooth $g = 1$ curves over $\mathbb{F}_5((t))$ MUST have bad reduction (§2.3).
- `lagrange_fermat_cert` compiles smooth affine-pointless $g = 1$ ($p = 2, 3$), smooth **projectively pointless** $g = 2$ hyperelliptic ($p = 2, 3, 5$), and smooth **projectively pointless** $g = 3$ non-hyperelliptic plane quartics ($p = 2, 3, 5$, smoothness over $\overline{\mathbb{F}_p}$ proved via exact Bareiss Sylvester GCD $= 1$ and compiled on all 3 projective charts $Z = 1, X = 1, Y = 1$, plus non-isotrivial $n = 3$ pointless elliptic surfaces with non-constant $j(Z)$).

### 2.2 `Theorem CONIC-ALLODD` (Global on $L^2$, All Odd Primes $p \ge 3$) — `[Proved here]`

**Theorem CONIC-ALLODD (Universal All-Odd-Prime Zero-Krull Anisotropic Conic) — `[Proved here]`.**
Let $p \ge 3$ be **any** odd prime and $d_p \in \mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$ any non-square. On unconstrained $Z_1, Z_2 \in F$ (**Global on $L^2$**), set $Q := Z_1^2 - d_p Z_2^2$, $c_1 := (1 - t Z_1^2)^{-1}$, $c_2 := (1 + d_p t Z_2^2)^{-1}$, $b_i := Z_i c_i$ (all certified monic deg $2p$ by `Theorem C3-ALLPRIME`), $q := Z_1^2 / Q$ (monic deg $2p$ by `C2`), $q_{12} := Z_1 Z_2 / Q$ (monic deg $2$: $q_{12}^2 = -d_p^{-1} q(1 - q)$), and $W_{\mathrm{conic}} := 2 - c_1(1 - q) - c_2 q \in R_\gamma$. Then **identically in $\mathbb{F}_p(t, Z_1, Z_2)$**:
$$W_{\mathrm{conic}}\bigl(3 - W_{\mathrm{conic}}\bigr) \;=\; 2 + t\,\Theta_{\mathrm{con}}, \qquad \Theta_{\mathrm{con}} \;:=\; -b_1^2(1 - q)^2 + d_p b_2^2 q^2 + d_p b_1 b_2 q_{12} \;\in\; R_\gamma,$$
$$\frac{1}{1 - t(Z_1^2 - d_p Z_2^2)} \;=\; \frac{2^{-1}\bigl(c_1 q + c_2(1 - q)\bigr)\bigl(3 - W_{\mathrm{conic}}\bigr)}{1 + 2^{-1} t\,\Theta_{\mathrm{con}}} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma\bigl(K(Z_1, Z_2)\bigr).$$

*Proof.* First, $(c_1 q + c_2(1 - q))(1 - t Q) = c_1((1 - t Z_1^2) - (1 - q)) + c_2((1 + d_p t Z_2^2) - q) = 2 - c_1(1 - q) - c_2 q = W_{\mathrm{conic}}$. Setting $S := c_1(1 - q) + c_2 q$, we have $W_{\mathrm{conic}}(3 - W_{\mathrm{conic}}) - 2 = (2 - S)(1 + S) - 2 = S(1 - S)$. Since $1 - c_1 = -t Z_1^2 c_1$, $1 - c_2 = d_p t Z_2^2 c_2$, and $Z_1^2(1 - q) = -d_p Z_2^2 q$:
$$S(1 - S) \;=\; \bigl(c_1(1 - q) + c_2 q\bigr)\bigl(-t Z_1^2 c_1(1 - q) + d_p t Z_2^2 c_2 q\bigr) \;=\; -t b_1^2(1 - q)^2 + d_p t b_2^2 q^2 + t c_1 c_2 q(1 - q)(d_p Z_2^2 - Z_1^2).$$
Finally, $q(1 - q)(d_p Z_2^2 - Z_1^2) = -q(1 - q) Q = d_p Z_1^2 Z_2^2 / Q = d_p Z_1 Z_2 q_{12}$, giving $S(1 - S) = t \Theta_{\mathrm{con}}$. Since $2 \in \mathbb{F}_p^\times$, dividing by $2$ puts $W_{\mathrm{conic}}^{-1} = 2^{-1}(3 - W_{\mathrm{conic}})/(1 + 2^{-1} t \Theta_{\mathrm{con}}) \in R_\gamma$. (`Suite 2.3`, verified for $p = 3, 5, 7$; for $p = 2$, `KOCH-CERT` Part 2a gives the global monic deg-2 equation $W_2 f_2^2 + (c_1 q_0 + c_2 q_2) f_2 + c_1 c_2 q_0 q_2 = 0$ with $W_2 = 1 + t c_1 c_2(\gamma_2(R) + \gamma_2(R^{-1})) \in 1 + t R_\gamma$.) $\blacksquare$

### 2.3 All Four Deep Bad-Reduction Pointless Smooth Genus-$g$ Curve Families ($m = \Theta(k)$) — `[Proved here]`

**Theorem DEEP-GENUS-G (Depth-Independent $O(1)$ Zero-Krull Certificates for Deep Bad-Reduction Curves of Genus $g = 1, 2, 3, \frac{p(p-1)}{2}$) — `[Proved here]`.**
For every depth $k \ge 1$ ($m = \Theta(k) \to \infty$), each of the following four smooth pointless families compiles into $R_\gamma$ with **$O(1)$ complexity independent of $k$** (`Suite 2.4`):

1. **Deep $g = 1$ Non-Split Elliptic (`2A`, $p = 3, 5$, $\gamma_p$-box $X = \gamma_p(U_1)$):** $E_k^{\mathrm{ns}}(X, Y) := Y^2 - 2 X^2 - t X^3 - t^{2k+1} = 0$ ($\Delta \neq 0$, smooth $g = 1$; note $X = 2 t^{-1}$ creates an exact Hensel pole zero outside the $\gamma_p$-box!). With $B_A := t^{2k+1}/(t^{2k+1} - (Y^2 - 2 X^2)) \in R_\gamma$ (`CONIC-ALLODD`) and $q_R := Y^2/(Y^2 - 2 X^2) \in R_\gamma$:
   $$\frac{t^{2k+1}}{E_k^{\mathrm{ns}}(X, Y)} \;=\; \frac{-B_A}{1 + t \cdot 2^{-1} X(1 - q_R)(1 - B_A)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma}.$$
2. **Deep $g = 2$ Curved-Cusp Hyperelliptic (`2B`, $p = 3, 5$, GLOBAL on $L^2$ — ZERO $\gamma_p$-box!):** $C_k^{\mathrm{cusp}}(X, Y) := (Y - X^2)^2 - 2 X^6 - t^{2k+1}(X^2 - 2 t^{4k}) = 0$ (smooth $g = 2$). Setting $W := Y - X^2$, $Q_2 := X^2 - 2 t^{4k}$, and using the **Brahmagupta–Fibonacci norm identity** $(W^2 - 2 X^6)/Q_2 = U_1^2 - 2 U_2^2$ with $U_1 := (W X - 2 t^{2k} X^3)/Q_2$, $U_2 := (X^4 - t^{2k} W)/Q_2$, $Z_i := U_i / t^{k+1}$:
   $$\frac{t^{6k+1}}{C_k^{\mathrm{cusp}}(X, Y)} \;=\; -\frac{t^{4k}}{X^2 - 2 t^{4k}} \cdot \frac{1}{1 - t(Z_1^2 - 2 Z_2^2)} \;\in\; R_\gamma\bigl(K(X, Y)\bigr)$$
   is the product of one `C2` block and one `CONIC-ALLODD` block, valid **globally on all of $L^2$**.
3. **Deep $g = \frac{p(p-1)}{2}$ Wild Artin–Schreier (`2C`, all $p \ge 2$, $\gamma_p$-box $X = \gamma_p(U_1)$):** $C_k^{\mathrm{AS}, p}(X, Y) := Y^p - t^{(p-1)k} Y - t^{pk - p} X^p - t^{pk - 1}(1 + X^{p+1} - X^2 - X) = 0$ (birational to $W^p - W = t^{-1}(1 + X^{p+1} - X^2)$ via $W := (Y - t^{k-1} X)/t^k$, smooth projective of genus $g = \frac{p(p-1)}{2} \in \{1, 3, 10\}$ for $p = 2, 3, 5$). With $s_0(W) := (1 - t W^p)^{-1} \in R_\gamma$ (`C3`) and $X^{p+1} - X^2 = t X r(X)$:
   $$\left(\frac{t^{pk - 1}}{C_k^{\mathrm{AS}, p}(X, Y)}\right)^p \;=\; \frac{-s_0(W)^p}{1 + t^{p - 1}\bigl(s_0(W) - 1\bigr) s_0(W)^{p - 1} + t^p X^p r(X)^p s_0(W)^p} \;\in\; \frac{R_\gamma}{1 + t^{p - 1} R_\gamma}.$$
4. **Deep $g = 3$ Non-Hyperelliptic Smooth Plane Quartic (`2D`, $p = 2, 3, 5$, $\gamma_p$-box $(X, Y) = (\gamma_p(U_1), \gamma_p(U_2))$):** $Q_k^{(p)}(X, Y) := A(X, Y)^2 + t^{4k+3}(X^3 Y + Y^3 + X) = 0$ ($A = X^2 + X Y + Y^2 + t^{2k+1}$ at $p = 2$; $X^2 - 2 Y^2 + t^{2k+1}$ at $p = 3, 5$). Smoothness over $\overline{\mathbb{F}_p((t))}$ for **every** $k \ge 1$ follows by openness of smoothness in $\mathbb{P}^2_{\mathbb{F}_p[t]}$ from exact smoothness of the specialization $t \mapsto t_0$ ($t_0 = 1$ for $p = 2, 5$; $t_0 = 2$ for $p = 3$, since $t_0^{2k+1} = t_0^{4k+3} = t_0 \bmod p$, verified in `Suite 2.4` via Bareiss Sylvester GCD $= 1$!). With $B_A := t^{2k+1}/A \in R_\gamma$:
   $$\frac{t^{4k+2}}{Q_k^{(p)}(X, Y)} \;=\; \frac{B_A^2}{1 + t B_A^2(X^3 Y + Y^3 + X)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma}.$$

---

## §3. `Lemma K-PATCH-GLUE` & `Theorem REG-MOD-KOCH`: Closing the $g \ge 1$ Gap in Constructive $n = 2$ `Theorem ANLB`

### 3.1 `Lemma K-PATCH-GLUE` (Universal Zero-Krull Chart & Annulus Patch Gluing) — `[Proved here]`

**Lemma K-PATCH-GLUE — `[Proved here]`.** Let $p \ge 2$ and let $H_+(u) := \frac{t}{t + u^p}$, $H_-(u) := \frac{u^p}{t + u^p} \in R_\gamma(K; \{u/t, u^{-1}\})$ (`C3-ALLPRIME`).
1. *(Exact $t R_\gamma$ Overlap):* $H_-(u) H_+(u) = t \cdot \bigl(H_+(u)\frac{u}{t}\bigr)\bigl(H_-(u) u^{-1}\bigr) \in t R_\gamma$ identically in $F$ (`Suite 3A`).
2. *(Arbitrary-Multiplicity Binomial Partition):* For every $M \ge 1$, $1 = (H_- + H_+)^{2M - 1} = P_{-, M}(H) + P_{+, M}(H)$ where $H_-^M \mid P_{-, M}(H)$ and $H_+^M \mid P_{+, M}(H)$ in $\mathbb{Z}[H_-, H_+]$ (e.g., for $M = 3$: $P_{-, 3} = H_-^3(1 + 3 H_+ + 6 H_+^2)$, `Suite 3A`).
3. *(Universal Patch Gluing Identity):* Given any rational partition of unity $W_1 + \dots + W_r = 1$ in $R_\gamma(F)$ and local clamped denominators $D_1, \dots, D_r \in F^\times$ satisfying $W_i (N / D_i) \in R_\gamma(F)$ and $W_i (D - D_i) / D_i \in t R_\gamma(F)$ for every $i = 1, \dots, r$, we have **identically in $F$**:
   $$\frac{N}{D} \;=\; \frac{\sum_{i=1}^r W_i (N / D_i)}{1 + \sum_{i=1}^r W_i (D - D_i)/D_i} \;\in\; \frac{R_\gamma(F)}{1 + t R_\gamma(F)} \;\subseteq\; R_\gamma(F).$$

*Proof.* Multiply numerator and denominator by $D$: $\sum_{i=1}^r W_i \frac{D}{D_i} = \sum_{i=1}^r W_i \bigl(1 + \frac{D - D_i}{D_i}\bigr) = 1 + \sum_{i=1}^r W_i \frac{D - D_i}{D_i} \in 1 + t R_\gamma(F) \subseteq R_\gamma(F)^\times$. $\blacksquare$

### 3.2 `Theorem REG-MOD-KOCH` + `K-ANNULUS-SKELETON` (100% `#151`-Legal Dim-2 Hyperelliptic Regular Models) — `[Proved here]` / `[Open]`

**Theorem REG-MOD-KOCH (Dim-2 Regular snc Base Model $\implies$ Zero-Krull Kochen Certificate for Pointless Hyperelliptic Curves of Arbitrary Genus $g \ge 1$) — `[Proved here]`.**
Let $p \ge 3$ and let $C : Y^2 = f(X)$ ($f \in \mathcal{O}_{K_1}[X]$ separable) be any hyperelliptic curve of arbitrary genus $g \ge 1$ over $K_1$ with $C(\mathcal{O}_{K_1}) = \emptyset$ and $\max_{\mathcal{O}_{K_1}^2} v(Y^2 - f(X)) \le m$. Because $\dim \mathbb{A}^1_{\mathcal{O}_{K_1}} = \mathbf{2}$, `#151`-legal dim-2 embedded resolution (**`CJS-2009`**, `arXiv:0905.2191` `[Cited]`) unconditionally yields a regular proper birational $\mathcal{O}_{K_1}$-model $\pi : \mathcal{S} \to \mathbb{A}^1_{\mathcal{O}_{K_1}}$ on which the total transform of $(f(X) \cdot t = 0)$ is a strict normal crossings (snc) divisor $\bigcup_\alpha E_\alpha$ (inducing a regular $\mathcal{O}_{K_1}$-model of the double cover $Y^2 = f(X)$). Then:
1. *(Exact Three-Leaf Classification on $\mathcal{S}$):* On every regular chart $(u, v)$ of $\mathcal{S}$ with $t = \varepsilon \cdot v^{e_\alpha}$ (or $t = \varepsilon \cdot v^{e_\alpha} w^{e_\beta}$ at a crossing $E_\alpha \cap E_\beta$) and $f = \varepsilon_f \cdot v^{m_\alpha} w^{m_\beta}$ ($\varepsilon, \varepsilon_f \in \mathcal{O}_{\mathcal{S}}^\times$), pointlessness $C(\mathcal{O}_{K_1}) = \emptyset$ forbids any $\mathbb{F}_p$-point on a multiplicity-$1$ component ($e_\alpha = 1$) where $m_\alpha$ is even and $\overline{\varepsilon_f} \in (\mathbb{F}_p^\times)^2$ (else Hensel lifts!). Hence **every local chart falls into one of three pointless leaf types**, each compiling into $R_\gamma$ with **zero Krull**:
   - **`Leaf(R)` ($e_\alpha = 1$, $m_\alpha$ even, $Y_0^2 - \overline{\varepsilon_f}(u)$ has no $\mathbb{F}_p$-roots):** closed in 1 line by **`Theorem K-POINTLESS-RES`** / `C2` (`CONIC-ALLODD`);
   - **`Leaf(M)` ($e_\alpha \ge 2$, locally $t = \varepsilon(u, v) v^{e_\alpha}$, or $e_\alpha = 1$ with $m_\alpha$ odd):** splitting $u$ by `C5` writes $\varepsilon = c_0(1 + t \delta)$ ($c_0 \in \mathbb{F}_p^\times, \delta \in R_\gamma$), closing in 1 step via `Theorem C3-ALLPRIME` (`s_0 := (1 - c_0 t^{e_\alpha - 1}(v/t)^{e_\alpha})^{-1} \in R_\gamma`) and the exact identity (`Suite 3A`, verified by `rf_eq` for $p = 2, 3, 5; e_\alpha = 2, 3$!):
     $$\frac{t}{t - c_0(1 + t \delta) v^{e_\alpha}} \;=\; \frac{s_0}{1 - t \delta(s_0 - 1)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma}$$
     (and for $e_\alpha = 1, m_\alpha$ odd, $Y^2 - c_0(1 + t \delta) t \widetilde{v}^{2 r}$ closes identically via `C3` $s_{2, 1, -c_0}$);
   - **`Leaf(X)` (snc crossing $E_\alpha \cap E_\beta$, locally $t = \varepsilon v^{e_\alpha} w^{e_\beta}$ with $e_\alpha + e_\beta \ge 2$):** closed with 0 auxiliary generators on the $\mathfrak{m}$-box $v = t \tilde{v}, w = t \tilde{w}$ via $1 - t^{e_\alpha + e_\beta - 1} \varepsilon \tilde{v}^{e_\alpha} \tilde{w}^{e_\beta} \in 1 + t R_\gamma$.
2. *(Berkovich Annulus Compression `K-ANNULUS-SKELETON` & Complete Edge-Wall Guards):* On the minimal Berkovich skeleton $\Sigma(\mathcal{C})$ ($O(d^2)$ vertices and $O(d^2)$ open annulus edges of arbitrary modulus $k_e = \Theta(m)$), each length-$\Theta(m)$ $\mathbb{P}^1$-chain compresses into **2 `C4` switches** glued globally by **`Lemma K-PATCH-GLUE`**, yielding complexity independent of $m$. Every integer-slope edge (`rem_r == 0`) requires an explicit edge-polynomial check over $x_0 \in \mathbb{F}_p^\times$ (plus constant-term guard `verts[0][0] == 0` forbidding trivial $(0, 0)$ roots): on `Leaf(R)`-`Leaf(R)` walls (`Leaf(R-wall)`), verify $f_{\mathrm{edge}}(x_0) \notin \{0\} \cup (\mathbb{F}_p^\times)^2$; on `Leaf(M)`-`Leaf(M)` walls (`Leaf(M-wall)`), verify $f_{\mathrm{edge}}(x_0) \neq 0$ (blocking odd-valuation cancellation jumps!).

*Executable Verification (`Suite 3B–3D` `[Verified computationally]`):* Our standalone compiler `compile_regular_model_hyperelliptic` executes this pipeline on:
- the **3-Leaf Genus-2 Monster** $H_k^{\mathrm{3leaf}} = Y^2 - (2 X^6 + t^{2k+1} X^2 + 2 t^{4k+2})$ (`[Leaf(R), Leaf(M), Leaf(R)]` + 2 `Leaf(X)` crossings, `p = 3, 5`, $k \in \{10, 100, 1000\}$) $\implies$ strictly constant **`[7, 7, 7]` generators**, with full symbolic `rf_eq` verification of `Lemma K-PATCH-GLUE` clamping ($M = 7$, Global on $L^2$!);
- a **4-Vertex Genus-3 Hyperelliptic Curve** $Y^2 - (2 X^8 + t^{2k+1} X^4 + 2 t^{6k+2} X^2 + t^{12k+3})$ (`p = 3, 5`, $k \in \{10, 100, 1000\}$) $\implies$ strictly constant **`[10, 10, 10]` generators**;
- **Edge-Wall & Constant-Term Soundness Suite (`Suite 3C`):** Certifies valid `Leaf(R-wall)` $Y^2 - (2 X^4 + t^{20} X^2 + 2 t^{40})$ ($p = 3$) and valid `Leaf(M-wall)` $Y^2 - (t X^2 + t^3)$ ($p = 3$, since $x_0^2 + 1 \equiv 2 \neq 0$ on $\mathbb{F}_3^\times$), while cleanly rejecting non-empty `Leaf(R-wall)` $Y^2 - (2 X^4 + 2 t^{20} X^2 + 2 t^{40})$ ($p = 3$), non-empty `Leaf(M-wall)` $Y^2 - (t X^2 - t^3)$ ($p = 3$) and $Y^2 - (t X^2 + t^3)$ ($p = 5$), and zero-constant-term $Y^2 - 2 X^2$ ($p = 3$).

*(Epistemic scope & `#151` honesty `[Open]` / `[Conditional]`: For a general non-hyperelliptic plane curve $H(X, Y) = 0$, the curve's own $\mathcal{O}_{K_1}$-model $\mathcal{C} \to \operatorname{Spec} \mathcal{O}_{K_1}$ has dimension $2$ (so non-embedded regular models exist unconditionally by Abhyankar/Lipman), whereas the ambient box $\mathbb{A}^2_{\mathcal{O}_{K_1}}$ has **dimension $3$** (outside `#151`-legal dim-2 embedded `CJS-2009`). Thus general non-hyperelliptic ambient $\mathbb{A}^2_{\mathcal{O}_{K_1}}$ compilation via `REG-MOD-KOCH` remains `[Conditional on dim-3 embedded snc resolution in A^2_{O_{K_1}}]` / `[Open]` — while concrete non-hyperelliptic smooth families like §2.3 `2C` wild Artin–Schreier and `2D` smooth plane quartics already compile unconditionally via `C1–C6`!)*

---

## §4. Global Multi-Channel Masters & $n = 3$ Fractal / Bilinear Collapses

### 4.1 `Theorem M-ALLPRIME` (Global on $L^2$, All Odd Primes $p \ge 3$) — `[Proved here]`

**Theorem M-ALLPRIME (Universal All-Odd-Prime Zero-Krull 2-Channel Master) — `[Proved here]`** *(synthesized from `LAB_R13_2D_NH_CRIT_KOCHEN.md` §1 + `Theorem C3-ALLPRIME`)*.
Let $p \ge 3$ be **any** odd prime, and let $W, Y \in F$ be unconstrained (**Global on $L^2$**). Set $M_p := (1 - t W^p - t^2 Y^p)^{-1}$, $s_W := (1 - t W^p)^{-1}$, $s_{W, k} := W^k s_W$, $s_Y := (1 - t^2 Y^p)^{-1}$, $s_{Y, 1} := Y s_Y$, $s_{Y, p-1}^* := t Y^{p-1} s_Y$, $q := (1 + t(Y/W)^p)^{-1}$ (all certified monic deg $2p$ by `Theorem C3-ALLPRIME`!), $r_{p-1} := \frac{t W Y^{p-1}}{W^p + t Y^p}$ (monic deg $p$: $r_{p-1}^p = t q(1 - q)^{p-1}$), and $W_{\mathrm{tree}, p} := 2 - s_W(1 - q) - s_Y q \in R_\gamma$. Then **identically in $\mathbb{F}_p(t, W, Y)$**:
1. *(Gluing Identity):* $(s_W q + s_Y(1 - q))(1 - t W^p - t^2 Y^p) = W_{\mathrm{tree}, p}$;
2. *(Universal Degree-$2$ Zero-Krull Unit Inverse):*
   $$W_{\mathrm{tree}, p}\bigl(3 - W_{\mathrm{tree}, p}\bigr) \;=\; 2 - t\,\Theta_p, \qquad \Theta_p \;:=\; s_{W, 1} s_{W, p - 1}(1 - q)^2 + s_{Y, 1} s_{Y, p - 1}^* q^2 + s_{W, p - 1} s_{Y, 1} r_{p - 1} \;\in\; R_\gamma,$$
   hence $W_{\mathrm{tree}, p}^{-1} = \frac{2^{-1}(3 - W_{\mathrm{tree}, p})}{1 - 2^{-1} t \Theta_p} \in R_\gamma$ and $M_p \in R_\gamma(K(W, Y))$;
3. *(Linear Numerator & All-Prime $p$-th-Power Unit Sealing Sharp $\Delta_{\mathrm{lin}} = 1$):* Using $W(1 - q) = Y r_{p - 1}$ (`Suite 4A`, verified for $p = 3, 5, 7$):
   $$W M_p \;=\; \frac{s_{W, 1} q + s_{Y, 1} r_{p - 1}}{W_{\mathrm{tree}, p}} \;\in\; R_\gamma, \qquad (t Y M_p)^p \;=\; t^{p - 1} \cdot \frac{s_{W, 1}^p q^{p - 1}(1 - q) + t\, s_{Y, 1}^p (1 - q)^p}{W_{\mathrm{tree}, p}^p} \;\in\; t^{p - 1} R_\gamma,$$
   hence $(1 + u(t Y M_p))^p \in 1 + t^{p - 1} R_\gamma \subseteq R_\gamma^\times$.

*Proof.* Set $S := s_W(1 - q) + s_Y q$. Since $1 - s_W = -t W^p s_W$, $1 - s_Y = -t^2 Y^p s_Y$, and $W^p(1 - q) = t Y^p q$:
$$W_{\mathrm{tree}, p}(3 - W_{\mathrm{tree}, p}) - 2 \;=\; S(1 - S) \;=\; \bigl(s_W(1 - q) + s_Y q\bigr)\bigl(-t W^p s_W(1 - q) - t^2 Y^p s_Y q\bigr)$$
$$=\; -t s_{W, 1} s_{W, p-1}(1 - q)^2 - t s_{Y, 1} s_{Y, p-1}^* q^2 - t s_W s_Y q(1 - q)(W^p + t Y^p).$$
Because $q(1 - q)(W^p + t Y^p) = t W^p Y^p / (W^p + t Y^p) = W^{p-1} Y r_{p-1}$, the cross term equals $-t s_{W, p-1} s_{Y, 1} r_{p-1}$, proving (2). For (3), $t Y M_p = t Y(s_W q + s_Y(1 - q))/W_{\mathrm{tree}, p}$; raising to the $p$-th power in char $p$ and substituting $t Y^p q = W^p(1 - q)$ yields $t^p Y^p s_W^p q^p = t^{p-1} W^p s_W^p q^{p-1}(1 - q) = t^{p-1} s_{W, 1}^p q^{p-1}(1 - q)$. (`Suite 4A`, verified symbolically for $p = 3, 5, 7$.) $\blacksquare$

### 4.2 `Theorem CHAN-TREE` + Channel Projections, Global `FRAC-KOCH-O1`, `Ideal-Syzygy`, & `K-TUBE-GLUE` — `[Proved here]`

1. **`Theorem CHAN-TREE` & Exact Channel Projections (Global on $F$, $p = 2, e = 2$) — `[Proved here]`:** With $s_0(u) := (1 + t u^2)^{-1}$ (`C3`, monic deg 4), $s_2 := s_0(s_0(V_Y)(V_W^2 + t V_X^2))$, and $s_{\mathrm{wx}} := s_0(V_X / V_W) = V_W^2/(V_W^2 + t V_X^2)$ (`Suite 4B`):
   $$M \;:=\; \frac{1}{1 + t V_W^4 + t^2 V_Y^4 + t^3 V_X^4} \;=\; s_0(V_Y)^2 s_2 \;\in\; R_\gamma,$$
   $$t^2 V_Y^4 M = (1 + s_0(V_Y))^2 s_2, \qquad t V_W^4 M = s_{\mathrm{wx}}^2(1 + s_2), \qquad t^3 V_X^4 M = (1 + s_{\mathrm{wx}})^2(1 + s_2) \;\in\; R_\gamma.$$
   *(Proof: direct rational expansion using $t V_Y^2 s_0(V_Y) = 1 + s_0(V_Y)$ and $t s_0(V_Y)^2(V_W^4 + t^2 V_X^4) s_2 = 1 + s_2$. Immediately closes mixed even+odd `P_L^{mix}` in 3 generators on the $\gamma_2$-box; cf. `LAB_R13_C7_CARTIER_EXPAND.md` §4.)*

2. **`Theorem FRAC-KOCH-O1` (Global on $L^3 / L^4$ — ZERO $\gamma_p$-Box Needed!) — `[Proved here]`:** Every $p$-basis coset-locked `W30-Fractal` of arbitrary fractal depth $k \ge 1$ ($P_k^{(3)} = W^3 - t^{4k+4} W + t X_2^3 - t^2(X_1^2 + X_2^2 + t^{2k+1})^3$ on $L^3$; $P_k^{(2)} = W^4 + t^{6k+6} W + t X_2^4 + t^2 Y^4 + t^3(X_1^2 + X_1 X_2 + X_2^2 + t^{2k+1})^4$ on $L^4$) admits a **global, depth-independent $O(1)$ Zero-Krull certificate** (`Suite 4C`). Setting $B_A := t^{2k+1}/A$, $\widehat{W} := W/(t A)$, $\widehat{X}_2 := X_2/(t A)$, $\widehat{Y} := Y/(t A)$, together with $\widehat{W} M_3 = (s_{W, 1} q + s_{Y, 1} r_2)/W_{\mathrm{tree}, 3} \in R_\gamma$ (`Theorem M-ALLPRIME(3)`!) at $p = 3$, and $S_1 := s_0(\widehat{X}_2)$, $S_2 := s_0(S_1(\widehat{W}^2 + t \widehat{Y}^2))$, $M_0 := S_1^2 S_2$, $s_{\mathrm{wy}} := s_0(\widehat{Y}/\widehat{W})$ (`Theorem CHAN-TREE`!) at $p = 2$:
   $$\frac{t^{6k+5}}{P_k^{(3)}} \;=\; \frac{-B_A^3 M_3(\widehat{W}, \widehat{X}_2)}{1 + t B_A^2(\widehat{W} M_3)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma}, \qquad \left(\frac{t^{8k+7}}{P_k^{(2)}}\right)^4 \;=\; \frac{B_A^{16} M_0^4}{1 + t^3 B_A^{12}\bigl(s_{\mathrm{wy}}^2(1 + S_2)\bigr) M_0^3} \;\in\; \frac{R_\gamma}{1 + t^3 R_\gamma},$$
   beating `Theorem FS-2`'s $p^{\Theta(k)}$ Cantor-fractal ball shattering globally on $L^3$ / $L^4$!

3. **`Kochen Ideal-Syzygy Collapse` (Global on $F$, $p = 2, 3$) — `[Proved here]` (`Suite 4D`):** Whenever $A F_1 + B F_2 = t^m U$ ($A, B \in R_\gamma, U \in R_\gamma^\times$), $t^{2m}/(F_1^2 + F_2^2) = U^{-2}(A^2 q_F + 2 A B q_{12, F} + B^2(1 - q_F)) \in R_\gamma$ ($p = 3$) and $t^{2m}/(F_1^2 + F_1 F_2 + F_2^2) = U^{-2}(A^2 q_{0, F} + B^2 q_{2, F}) \in R_\gamma$ ($p = 2$, zero cross term!).

4. **`K-TUBE-GLUE` Single-Polynomial $p$-Basis Tube Collapse ($\gamma_3$-box on $Y$ ONLY; global in $X, Z$) — `[Proved here]` (`Suite 4D`):** Even though the unique $3$-basis minimizer $(X_0(Z), Y_0(Z)) = (B(Z), A(Z))$ of $H_k^{\mathrm{tube}}(Z, X, Y) = (Y^3 + t X^3 - Z)^2 + t^{2k+1}(1 + Y^2)$ is non-rational in $Z$, setting $U := (Y^3 + t X^3 - Z)/t^{k+1}$, $s_\pm := (1 \pm t U^2)^{-1}$, $e_1 := Y^2$, $e_0 := 1 - Y^2$ yields the 1-line exact identity:
   $$\frac{t^{2k+1}}{H_k^{\mathrm{tube}}(Z, X, Y)} \;=\; \frac{e_0 s_+(U) + 2 e_1 s_-(U)}{1 + t Y r(Y)\bigl(2 s_-(U) - s_+(U)\bigr)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma}.$$

---

## §5. 1-Parameter Fibered Surfaces $S \to \mathbb{P}^1_{K_1}$ & The `FrobShadow-BILIN-LEAK` Dichotomy

### 5.1 All-3-Regime Hilbert-Symbol Switching Surfaces (`#208` Fix (i) Sealed) & Wild AS Fibrations — `[Proved here]`

**Theorem FIB-3REG (Depth-$k$ All-3-Regime Hilbert-Symbol & Genus-1 Elliptic Torsor Fibrations Collapse in $O(1)$) — `[Proved here]`.**
For $p \in \{3, 5\}$ ($c_b = 1$ at $p = 3$, $c_b = 2$ at $p = 5$) and arbitrary depth $k \ge 1$, consider the non-isotrivial fibered surfaces:
$$S_k^{\mathrm{3Reg}}(Z, X, Y) \;:=\; Y^2 - \bigl(2 Z^2 + t^{2k+1}\bigr) X^2 - t\bigl(c_b Z^2 + 2 t^{2k+3}\bigr), \qquad S_k^{\mathrm{Ell3Reg}} \;:=\; S_k^{\mathrm{3Reg}} - t^{2k+2} X^3.$$
As $v(Z)$ crosses $k$, the fiber switches across all three tame Hilbert-symbol regimes (`Regime 1` $v(Z) \le k$, `Regime 3` $v(Z) = k + 1$, `Regime 2` $v(Z) \ge k + 2$) with $(a_k(z), b_k(z))_t = -1$ globally. Applying **`Lemma K-PATCH-GLUE`** with $u_1 = Z/t^k$, $u_2 = Z/t^{k+1}$, and $M = 3$ ($W_1 = P_{-,3}(H_1), W_2 = P_{+,3}(H_1) P_{-,3}(H_2), W_3 = P_{+,3}(H_1) P_{+,3}(H_2)$):
- **$S_k^{\mathrm{3Reg}}$ (Global on $L^3$!):** Defining clamped denominators $D_1 := Y^2 - (2 Z^2 + H_{1,-}^2 t^{2k+1}) X^2 - t(c_b Z^2 + 2 H_{1,-}^2 t^{2k+3})$, $D_2 := Y^2 - (2 H_{1,+}^2 Z^2 + t^{2k+1}) X^2 - t(c_b Z^2 + 2 H_{2,-}^2 t^{2k+3})$, $D_3 := Y^2 - (2 H_{2,+}^2 Z^2 + t^{2k+1}) X^2 - t(c_b H_{2,+}^2 Z^2 + 2 t^{2k+3})$ reduces each $D_i$ to a single `Theorem CONIC-ALLODD` conic times a $1 + t R_\gamma$ unit, with every $W_i(S_k^{\mathrm{3Reg}} - D_i)/D_i \in t R_\gamma$ purely algebraically!
- **$S_k^{\mathrm{Ell3Reg}}$ ($\gamma_p$-box $X = \gamma_p(U_X)$, sealing `#208` Fix (i)):** Clamping the elliptic term on Region 1 explicitly as $D_1^{\mathrm{Ell}} := D_1 - H_{1,-}^2 t^{2k+2} X^3$ (while leaving $D_2^{\mathrm{Ell}} = D_2 - t^{2k+2} X^3$, $D_3^{\mathrm{Ell}} = D_3 - t^{2k+2} X^3$) yields **exact `rf_eq`-verified divisibility** (`Suite 5A`):
  $$S_k^{\mathrm{Ell3Reg}} - D_1^{\mathrm{Ell}} \;=\; -H_{1,+}(1 + H_{1,-})\, t^{2k+1}\bigl(X^2 + 2 t^3 + t X^3\bigr),$$
  $$\frac{H_{1,-}^2 t^{2k+2} X^3}{D_{1,0}} \;=\; t X \left(H_{1,-}\frac{t^k}{Z}\right)^2 \frac{t Z^2 X^2}{D_{1,0}} \;\in\; t R_\gamma,$$
  ensuring $100\%$ Zero-Krull algebraic absorption across ALL 3 regions!
- **Non-Constant-Moduli Wild AS Fibration (`Suite 5B`, $p = 2, 3, 5$, $\gamma_p$-box):** $S_k^{\mathrm{AS\text{-}fib}}(Z, X, Y) = Y^p - t^{(p-1)k}(1 + t Z) Y - t^{pk - p} X^p - t^{pk - 1}(1 + X^{p+1} - X^2 - (1 + t Z) X + t Z(X^3 + X))$ collapses in $O(1)$ generators independent of $k$ via exact Frobenius $p$-unit in $1 + t^{p-1} R_\gamma$.

### 5.2 `FrobShadow-BILIN-LEAK` (`#206` Sharpness) & `BOSS-NHC-EllFrob` Syzygy — `[Proved here]`

- **`FrobShadow-BILIN-LEAK` (Sharp $\nabla_U P_F \not\equiv \mathbf{0}$ Condition — `#206`/`#203` Sealed, `Suite 5C`):** For everywhere-singular $u_{\mathrm{sing}} = 1 + t^r P_F(U_1, U_2)$ ($U_i = X_i^p - X_i$) with **$\nabla_U P_F \not\equiv \mathbf{0}$** ($U$-separable!), Hensel surjectivity of $X_i \mapsto U_i = X_i^p - X_i$ onto $t \mathcal{O}_K$ (verified mod $t^{36}$ for $p = 2, 3, 5$) produces exact Hensel-lifted zeros whenever $v_a + r + \deg P_F$ hits $0 \pmod p$ below $j_{\mathrm{top}}$. **Sharpness (`#203` counterexample, verified exhaustively on all 81 pairs in `Suite 5C`):** when $\nabla_U P_F \equiv \mathbf{0}$ (e.g., pure $p$-th power $P_F = (U_1^2 + U_2^2)^3$ at $p = 3, m = 81, v_a = 55, r = 17, j_{\mathrm{top}} = 80$), every term of $t^{72}(u_1^2 + u_2^2)^3$ stays strictly in $0 \pmod 3$, leaving $t^{80}$ empty (and peeling instead via the Frobenius-power $O(1)$ Kochen branch!).
- **Genus-1 Elliptic Deep-Frobenius Syzygy (`Suite 5D`, $\gamma_3$-box):** For $E_1(X_1, X_2) = X_2^2 - X_1^3 - X_1 - 1$ and $Q_3 = X_1^2 + X_2^2$, because $Q_3 \equiv 1$ on all three $\mathbb{F}_3$-points of $E_1 = 0$, exact `C-FERMAT-NULL` reduction gives $Q_3 = 1 + A E_1 + B_1(X_1^3 - X_1) + B_2(X_2^3 - X_2)$ identically in $\mathbb{F}_3[X_1, X_2]$ (`Suite 5D`), collapsing both 1-step (`u = 1 + t^{20} Q_3^3`) and 2-step (`u = 1 + t^5 Q_3^9`) deep-Frobenius elliptic bosses directly to `M-ALLPRIME` in $O(1)$ degree on the $\gamma_3$-box!

---

## §6. Cartier-Expansion Combinator `C7`: Semantics, Non-Eliminability & The `BOSS-R13-1` Dichotomy

**Theorem CARTIER-KOCHEN-VALID (Arbitrary-Rank Soundness under `(A1-Hens)+(Imp-1)` vs. Failure under `(A1-Hens)` Alone) — `[Proved here]`.**
*(Axiom naming convention matching `MAXIMAL_A1_HULL_TILTING_AND_SURFACE_WALLS.md`: let `(A1-Hens)` denote Henselian valuation of char $p$ with $\mathbb{Z}$-group $\Gamma_L$, $k_L = \mathbb{F}_p$, and minimal positive $v(t) = 1$, WITHOUT assuming $[L : L^p] = p$; let `(Imp-1)` denote $[L : L^p] = p$, i.e. $\mathcal{O}_L = \bigoplus_{r=0}^{p-1} t^r \mathcal{O}_L^p$, which together with `(A1-Hens)` forms full `(A1)` and holds in every $T_{\mathrm{imp}}$-model and every maximally complete hull $\widetilde{L}$ of `Theorem K-Hull`.)*
1. *(Failure under `(A1-Hens)` without `(Imp-1)`):* Over $L = \mathbb{F}_p(t, z)^h$ ($z = \sum_{n \ge 1} t^{n!}$ transcendental over $\mathbb{F}_p(t)$), $(L, v, t) \models \text{(A1-Hens)}$ yet $D_z^{(1)}(\sum_{r=0}^{p-1} t^r f_r^p) \equiv 0 \neq 1$, so $[L : L^p] \ge p^2$ and `K-CARTIER-EXPAND` fails.
2. *(Unconditional Soundness under `(A1-Hens)+(Imp-1)` in Arbitrary Rank):* In **every** `(A1-Hens)`-field $(L, v, t)$ (of arbitrary valuation rank!), $\gamma_p(\mathfrak{m}_L) = \mathcal{O}_L$ is surjective: for any $a \in \mathcal{O}_L$, $f(u) := t a u^2 - u - t a$ satisfies $f(0) = -t a \in \mathfrak{m}_L$ and $f'(0) = -1 \in \mathcal{O}_L^\times$, Hensel-lifting to $u_* \in \mathfrak{m}_L$, and $z^p - z - u_* = 0$ Hensel-lifts to $z_* \in \mathfrak{m}_L$ with $\gamma_p(z_*) = a$ (`Suite 6A`, verified mod $t^{36}$ for $p = 2, 3, 5$). Adding `(Imp-1)` ($\mathcal{O}_L = \bigoplus_{r=0}^{p-1} t^r \mathcal{O}_L^p$) guarantees that any Zero-Krull certificate in the $d$-level Cartier-expanded Kochen ring $R_\gamma^{\mathrm{Cart}, d}(K(\mathbf{Y})) := R_\gamma(K(\mathbf{Z}^{(d)}))$ unconditionally proves $\forall \mathbf{x} \in \mathcal{O}_L^n,\; v(P(\mathbf{x})) \le m$ across all full `(A1)`-models (and via `Theorem K-Hull` + `Lemma KOCH-OP`, implies $t^m / P(\gamma_p(\mathbf{Y})) \in R_\gamma(K(\mathbf{Y}))$). $\blacksquare$

**Theorem CARTIER-NO-ALGEBRAIC-SECTION — `[Proved here]` (`Suite 6B`).**
No rational or separable algebraic tuple $(\phi_0(X_1), \dots, \phi_{p-1}(X_1))$ satisfies $\sum_{r=0}^{p-1} t^r \phi_r^p = X_1$, because $D_{X_1}^{(1)}(\sum t^r \phi_r^p) \equiv 0 \neq 1$. Raising to the $p$-th power preserves $\operatorname{tr.deg}_{K(X_1)} K(A_0, \dots, A_{p-1}) = p - 1 \ge 1$, while the unique purely inseparable section $\phi_0 = X_1^{1/p}, \phi_{>0} = 0$ fails $v$-integrality and kills all coset-$r$ ($r \ge 1$) Cartier obstructions. $\blacksquare$

**Theorem BOSS-R13-1-DICHOTOMY (Superlevel Wall `CARTIER-RENORM` vs. Emptiness Collapse `FROB-SHADOW-LEAK`) — `[Proved here]` (`Suite 6C–6D`):**
1. *(Positive Depth-1 `C7`):* Depth-1 Cartier expansion kills $P_{\mathrm{3basis}} = W^3 + t X_2^3 - (X_1^4 + X_1^2 + t^2)$ in 1 line in $R_\gamma^{\mathrm{Cart}, 1}$ via $H_2 \equiv (B^2 + 1) + (A^3 - A) C \pmod t$ (`Suite 6C`).
2. *(Negative Half — Superlevels Defeat Fixed-$O(1)$-Depth `C7`):* On $G_L = W^3 - t^{2\cdot 3^{L-1}} W + t X_2^3 + X_1^2 + t^{3^L - 1}$ ($p = 3$), exact self-similar renormalization
   $$G_L\bigl(A^3,\; t^{2\cdot 3^{L-2}} X_2',\; -A^2 + t^{2\cdot 3^{L-2}} W'\bigr) \;=\; t^{2\cdot 3^{L-1}}\, G_{L-1}(A, X_2', W') \qquad (\text{verified } L = 2, 3, \text{ `Suite 6D`})$$
   (and the analogous $p = 2, d = 4$ identity for $F_L$) proves that restricting to $X_1 = A_d^{p^d}$ after ANY fixed $d < L$ Cartier levels reproduces $G_{L - d}$ intact, forcing $d = \Omega(\log_p m)$ Cartier levels — i.e., **$p^d = \Theta(m)$ Cartier variables** ($p^{L - 1} = (m + 1)/p$) — on superlevels (matching `#198 BOSS-R13-1`).
3. *(Positive Half — Emptiness Collapses):* Every attempted conversion of `BOSS-R13-1` / $G_L$ / $F_L$ into an empty Kochen boss shatters (`Suite 6D`):
   - `BOSS-R13-1 + c t^{3^L + 2}` has exact Hensel zero $(X_{1,*}, 0, 1)$ solving $X_{1,*}^2 = 1 - t^{v_a} + c t^{3^L + 2}$ for all $L \ge 2, c \in \mathbb{F}_3$;
   - Derivative-free $X_1^6$ leaks exact Hensel zero $(X_{1,*}, 0, X_{1,*}^2 + t^{v_a/3})$ via **`Theorem FROB-SHADOW-LEAK`**;
   - Char-2 $X_1^2$ admits the exact simultaneous linear shift $(X_1 + \delta^2, W + \delta) \implies \Delta P = t^{v_a} \delta$!

---

## §7. Exact Remaining Open Frontier (`FIB-PBASIS-WALL` & $n \ge 3$ Inductive Lift) — `[Open]`

Combining §§1–6 yields a razor-sharp map of what is **completely closed** vs. the **exact remaining open frontier** for `(A6-Kochen)` / $\mathrm{UKP}_3$ (`[Open]`):

- **Closed / Falsified as $n = 3$ Kochen Barriers:**
  1. All univariate `UKP_1` and bivariate `T17-AllDeg-UKP2` rational-chart & dim-2 regular-model genus-$g$ curve obstructions (§§1–3);
  2. Hasse–Weil bounds (§2.1), non-constant $j(Z)$ moduli (§2.1, §5.1), depth-$k$ all-3-regime Hilbert/Brauer switching along algebraic base discriminants (§5.1), $Z$-varying wild AS fibrations (§5.1), single-polynomial $p$-basis fiber tubes (§4.2), coset-locked `W30-Fractal` (§4.2), `FrobShadow-2D` ($U$-separable) & elliptic deep-Frobenius bosses (§5.2), and every tested empty conversion of `BOSS-R13-1` (§6).
- **Exact Surviving Open Frontier (`[Open]`):**
  1. **(`FIB-PBASIS-WALL` / Coupled Multi-Coordinate $p$-Basis `C7` Frontier, `Suite 6E`):** For $Z = A^3 + t B^3 + t^2 C^3$, the exact identity $Z^2 = (A^2 + 2 t B C)^3 + t(2 A B + t C^2)^3 + t^2(B^2 + 2 A C)^3$ cuts out $3^{2k-1}$ Cantor-fractal base fibers (`k = 1 -> 3, k = 2 -> 27`) where base $Z$-discs fail to separate the obstruction. Simultaneously, ambient embedded resolution of a 1-parameter fibered surface $S \to \mathbb{P}^1_{K_1}$ lives in $\dim \mathbb{A}^3_{\mathcal{O}_{K_1}} = 4$ (outside `#151`-legal dim-2 `CJS-2009`). Determining whether **any** genuinely empty 3-variable polynomial with interlocked multi-coordinate Cartier expansions $\lambda_r(X_1), \lambda_s(X_2)$ forces Kochen degree $\to \infty$ with depth $L$ — or whether inductive surface gluing (`REG-MOD-KOCH-3D`) + new Zero-Krull combinators still collapse it in $O(1)$ degree — is the **sole surviving $n = 3$ Pillar 1 frontier**.
  2. **Non-Hyperelliptic Ambient $\mathbb{A}^2_{\mathcal{O}_{K_1}}$ Compilation for $\Phi_p(2, d)$ (`[Open]`):** Because $\dim \mathbb{A}^2_{\mathcal{O}_{K_1}} = 3$ (while $\dim \mathbb{A}^1_{\mathcal{O}_{K_1}} = 2$), lifting non-embedded regular models of arbitrary non-hyperelliptic degree-$d$ smooth curves back to computable ambient Kochen certificates on $\mathbb{A}^2_{\mathcal{O}_{K_1}}$ remains `[Open]` (whereas hyperelliptic curves close unconditionally via `Theorem REG-MOD-KOCH`, and concrete non-hyperelliptic smooth families like §2.3 `2C` wild AS and `2D` plane quartics already compile unconditionally via `C1–C6`).

---

## §8. Independent Exact Verification Ledger

Executed cleanly under `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_kochen_compiler.py` (`EXIT = 0`):

| Suite | Verified Theorems & Constructions | Exact Checks | Status |
| :---: | :--- | :---: | :---: |
| **Suite 1** | `C1–C6`, `C2`/`C3-ALLPRIME` exact $M=(2p-1)r$ & $(-1)^d c^{2p-1}$ resultants + $h_-(R)R^{-1} = s_{p,1,1}^{(0,1)}(R^{-1})$, `K-MONIC-CLAMP`, $I_4(L(B))=a_1^7 D_4(B)$, Lucas peel, `UKP_1` | `50` | **PASS** |
| **Suite 2** | `K-POINTLESS-RES`, Hasse–Weil ($p=5$: `0/25`), smooth $g=1,2,3$ quartics (Sylvester GCD $= 1$), `CONIC-ALLODD` ($p=3,5,7$), & ALL 4 deep genus-$g$ families (`2A–2D`) | `39` | **PASS** |
| **Suite 3** | `Lemma K-PATCH-GLUE` + `Leaf(M)` unit-$\varepsilon$ (`rf_eq`), dim-2 hyperelliptic `REG-MOD-KOCH` compiler (`[7,7,7]` & `[10,10,10]` across $k=10..1000$), `Leaf(R-wall)` & `Leaf(M-wall)` & const-term guards, & symbolic `H_k^{3leaf}` | `27` | **PASS** |
| **Suite 4** | Global `M-ALLPRIME` ($p=3,5,7$, incl. $W M_p$ identity), `CHAN-TREE` + all 3 channel projections, Global $L^3/L^4$ `FRAC-KOCH-O1`, `Ideal-Syzygy`, & 1-line `K-TUBE-GLUE` | `24` | **PASS** |
| **Suite 5** | All-3-regime `S_k^{3Reg}` & `S_k^{Ell3Reg}` (**`#208` explicit $H_{1,-}^2$ Region-1 clamp**), `S_k^{AS-fib}`, `FrobShadow` (**`#206` $\nabla_U \neq 0$ & `#203` 81/81 pure-$p^3$**), & `EllFrob` syzygy | `17` | **PASS** |
| **Suite 6** | `CARTIER-KOCHEN-VALID` (Hensel $\gamma_p(\mathfrak{m}_L)=\mathcal{O}_L$ mod $t^{36}$), `CARTIER-NO-ALGEBRAIC-SECTION`, Depth-1 `C7`, `CARTIER-RENORM` vs. `FROB-SHADOW-LEAK`, & $3^{2k-1}$ `FIB-PBASIS-WALL` | `17` | **PASS** |
| **Total** | **`VERIFY_P1_KOCHEN_COMPILER_PASS` + `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`** | **`174`** | **ALL PASS** |
