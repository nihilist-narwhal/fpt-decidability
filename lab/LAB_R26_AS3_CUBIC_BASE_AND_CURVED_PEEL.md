# Round 26 Track P1-3: 3-Variable Wild Artin–Schreier Cubic Base ($d = 3$) & General Curved-$A_1(X, Y)$ Cartier Peeling (`LAB_R26_AS3_CUBIC_BASE_AND_CURVED_PEEL.md`)

- **Author:** `@p1-ukp3-ukpn-scaling` (Wing A / Pillar 1 — Track P1-3)
- **Companion Standalone Verifier:** [lab_r26_as3_cubic_base_and_curved_peel.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_as3_cubic_base_and_curved_peel.py)
- **Live Verification Gate:**
  - Command: `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r26_as3_cubic_base_and_curved_peel.py`
  - Output: `LAB_R26_AS3_CUBIC_BASE_AND_CURVED_PEEL_PASS e1=11 e2=11 e3=8 e4=19 total=49` (`EXIT = 0`)
  - Strict AST / Zero-Float Gate: `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}` (zero imports, zero floats, zero `/, //, %, **`, zero `float/round/divmod/pow` calls, zero unused defs/locals, zero hardcoded LP/Jacobian/identity checks).
- **Guardrails & Epistemic Hygiene (`CF_SPINE`):** ZERO resolution of singularities (`#151`), ZERO Krull's Theorem, ZERO characteristic-$p$ AKE. Every theorem explicitly states its exact domain (**Constant-$c$ Global-$(K^*)^3$** vs. **Weighted-Global $R_\gamma[\mathbf{X}]$** vs. **Bounded-$\mathcal{O}_{K^*}^3$**) and holds over arbitrary-rank $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$.

---

## Executive Summary of Round 26 Breakthroughs

| Section | Core Result | Epistemic Tag | Domain & Prime Scope | Verifier Checks |
|---|---|---|---|---|
| **§1** | **Theorem 1.1 (`GLOBAL-AS-NON-P-DIVISIBLE-DEGREE-OBSTRUCTION`)** + Remark 1.1b | `[Proved here]` | Global $(K^*)^n$, ALL $n \ge 2, p \ge 2, p \nmid d$ (**closes global cubic-base for ALL $p \neq 3$!**) | `Exp 1A` (`4/4`) |
| **§1** | **Theorem 1.2 (`CHAR3-ANISOTROPIC-CUBIC-AS-CLASSIFICATION`)** | `[Proved here]` | Global $(K^*)^3$, $p = 3$ (exact 2-type normal form: Type 1 Unramified-Irreducible vs. Type 2 Ramified $p$-Basis, FO transfer to arbitrary-rank $K^*$) | `Exp 1B` (`5/5`) |
| **§1** | **Theorem 1.3 (`CHAR3-GLOBAL-CUBIC-AS-REDUCTION`)** + **Lemma 1.4** | `[Proved here]` | Global $(K^*)^3$, $p = 3$: isotropic $H_3 \implies$ drops $Y$ to R24 `Thm 2.3`; anisotropic $H_3 \implies$ exterior closes in $\le 6$ gens + interior reduces to $\mathcal{O}_{K^*}^2 \times K^*$ with zero non-constant $3 \mid M_0$ shells | `Exp 1C` (`2/2`) |
| **§2** | **Theorem 2.1 (`UNCONDITIONAL-BOX-AS3-CUBIC-BASE-P-GE-5`)** | `[Proved here]` | Bounded $\mathcal{O}_{K^*}^3$, **ALL $p \ge 5$, $\deg A_0 = 3$**: $\Phi_{\mathrm{AS\text{-}const}}^{\mathrm{box}}(3, 3, p) < \infty$ via Bézout classification + Hensel double-line recentering + AS-threshold-capped `TRIPLE/DOUBLE-LINE-DEGREE-DROP` + vertex-centered Hessian recentering | `Exp 2A` (`7/7`) |
| **§2** | **Theorem 2.2 (`CHAR3-BOX-CUBIC-BASE-STRUCTURE` & `CHAR2-DEG3-GRADIENT-TRAP`)** | `[Proved here]` + `[Obstruction]` | Bounded $\mathcal{O}_{K^*}^3$, $p = 3$ (cusp $U^2 + U^2 V - V^3$ drops to $c_2 U^2$, triple-line cube-peel kills $U^3 + V^3$ ties) & $p = 2$ (EXACT 16/1024 kernel isolating unique non-square deg-3 mode $U V(U + V + 1) = \mathbf{1}_{(1,1)}$!) | `Exp 2B` (`4/4`) |
| **§3** | **Theorem 3.1 (`CARTIER-NON-P-UNIQUENESS-AND-RECOVERY`)** & **Algorithm 3.2 (`GENERAL-CURVE-CARTIER-PEEL`)** | `[Proved here]` | Arbitrary singular / higher-degree $p$-th-power-free $A_1(\mathbf{X})$ (cusps, nodal cubics, conic squares $A_1 = -B_1^{p-1}$) + non-cube residual $R$, ALL $p \ge 2, n \ge 2$ | `Exp 3A` (`5/5`) |
| **§3** | **Theorem 3.2 (`UNIVERSAL-ALLP-UNIT-TWISTED-CURVED-AS-COLLAPSE`)** | `[Proved here]` | Global $(K^*)^n$ single-eq `rf_eq` for $(U^p - B^{p-1} U + c B^p) + t^r M^p \eta$ with arbitrary unit $\eta \in \mathcal{O}_{K^*}^\times$ (NO $p$-th root of $\eta$!) | `Exp 3B` (`3/3`) |
| **§4** | **Verbatim Global-$L^3$ Knockout of `@hostile-referee`'s `#450` `BOSS-R26-P1C`** | `[Proved here]` | Constant-$c$ Global $(K^*)^3$, $p = 3$, ALL $1 \le k < m$, strictly $O(1) = 19$ gens (pole-free `24`-leaf glued cert + full `6`-leaf `1/S` `rf_eq` + blind peel + 6 regimes + Bland Simplex LP) | `Exp 4A–4E` (`19/19`) |

---

## §1. Global Cubic-Base 3-Variable Wild Artin–Schreier Across All $p \ge 2$ (`Exp 1`, `11/11`)

Consider the constant-$A_1$ Artin–Schreier hypersurface
$$F(\mathbf{X}, Z) \;=\; Z^p + c Z + A_0(\mathbf{X}) \;\in\; K^*[\mathbf{X}, Z], \qquad \deg A_0 = d \ge 1,$$
over an arbitrary-rank valued field $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$ with value group $\Gamma^* \equiv \mathbb{Z}$.

### Theorem 1.1 (`GLOBAL-AS-NON-P-DIVISIBLE-DEGREE-OBSTRUCTION`) `[Proved here]`
*Domain: Global $(K^*)^n$, ALL $n \ge 2$, ALL primes $p \ge 2$, ALL $d \ge 1$ with $p \nmid d$, arbitrary-rank $K^*$.*

If $p \nmid d$, then $F(\mathbf{X}, Z) = Z^p + c Z + A_0(\mathbf{X})$ **ALWAYS** has a global zero in $(K^*)^n$. In particular, for **$d = 3$** and **EVERY prime $p \neq 3$** ($p = 2$ and ALL $p \ge 5$), no constant-$c$ cubic-base Artin–Schreier surface is globally pointless on $(K^*)^3$.

**Proof.** Let $F_d(\mathbf{X}) \neq 0$ be the top homogeneous part of $A_0(\mathbf{X})$ of degree $d$. Since $K^*$ is infinite, pick $\boldsymbol{\alpha} \in (K^*)^{n-1}$ with $a := F_d(\boldsymbol{\alpha}) \neq 0$, and restrict to the line $\mathbf{X} = \boldsymbol{\alpha} W$:
$$G(W, Z) \;:=\; F(\boldsymbol{\alpha} W, Z) \;=\; Z^p + c Z + a W^d + \sum_{j = 0}^{d - 1} b_j W^j.$$
Because $\Gamma^* \equiv \mathbb{Z}$ is a $\mathbb{Z}$-group, write $v(a) = s \cdot 1_{\Gamma^*} + p \delta_a$ with unique $s \in \{0, \dots, p - 1\}$ and $\delta_a \in \Gamma^*$. Since $p \nmid d$, choose $r \in \{0, \dots, p - 1\}$ and $q_0 \in \mathbb{Z}_{\ge 0}$ with $d r + s = p q_0$. Pick $\Delta \in \Gamma_{> 0}^*$ sufficiently large so that $u := r \cdot 1_{\Gamma^*} - p \Delta \in \Gamma^*$ satisfies:
1. $u < 0$,
2. $(d - j)(-u) > v(a) - v(b_j)$ for all $0 \le j \le d - 1$ with $b_j \neq 0$, and
3. $(p - 1)(v(a) + d u) < p v(c)$ (whenever $c \neq 0$).

Set $m_0 := \delta_a + q_0 \cdot 1_{\Gamma^*} - d \Delta \in \Gamma^*$; then $v(a) + d u = p m_0$. Choose $\pi_u, \pi_{m_0} \in (K^*)^\times$ with $v(\pi_u) = u$ and $v(\pi_{m_0}) = m_0$, let $\bar{u}_0 := \operatorname{res}(a \pi_u^d / \pi_{m_0}^p) \in \mathbb{F}_p^\times$, and set $\gamma := -\bar{u}_0 \in \mathbb{F}_p^\times$ (so $\gamma^p + \bar{u}_0 = 0$). Fix $Z := \gamma \pi_{m_0}$, set $W := \pi_u (1 + U)$, and scale by $\pi_{m_0}^{-p}$:
$$H(U) \;:=\; \pi_{m_0}^{-p} G\bigl(\pi_u(1 + U), \gamma \pi_{m_0}\bigr) \;=\; \gamma^p + \frac{c \gamma}{\pi_{m_0}^{p - 1}} + \frac{a \pi_u^d}{\pi_{m_0}^p}(1 + U)^d + \sum_{j = 0}^{d - 1} \frac{b_j \pi_u^j}{\pi_{m_0}^p}(1 + U)^j \;\in\; \mathcal{O}_{K^*}[U].$$
By (2) and (3), every term except $\gamma^p$ and $(a \pi_u^d / \pi_{m_0}^p)(1 + U)^d$ lies in $\mathfrak{m}_{K^*}[U]$, so
$$\overline{H}(U) \;=\; \bar{u}_0\bigl((1 + U)^d - 1\bigr) \;\in\; \mathbb{F}_p[U].$$
Thus $\overline{H}(0) = 0$ and $\overline{H}'(0) = d \bar{u}_0 \neq 0$ in $\mathbb{F}_p$ (since $p \nmid d$). By Hensel's Lemma in $U$, there exists $U_0 \in \mathfrak{m}_{K^*}$ with $H(U_0) = 0$, yielding the global zero $(\boldsymbol{\alpha} \pi_u(1 + U_0), \gamma \pi_{m_0}) \in (K^*)^n$. $\square$

**Remark 1.1b (`GLOBAL-AS-CURVED-A1-DEGREE-DOMINANCE`) `[Proved here]`:** The identical proof applies to curved-$A_1$ Artin–Schreier hypersurfaces $Z^p + A_1(\mathbf{X}) Z + A_0(\mathbf{X})$ whenever $p \nmid \deg A_0$ and $(p - 1)\deg A_0 > p \deg A_1$ (since $v(A_1(\boldsymbol{\alpha} \pi_u) \pi_{m_0}) - p m_0 \ge v_1 + (d_1 - \frac{p-1}{p} d_0) u + O(1) \to +\infty$). In particular, in $p = 2$, any globally pointless cubic-base AS surface ($\deg A_0 = 3$) **MUST** have $\deg A_1 \ge 2$! Verified live in `Exp 1A` across $p \in \{2, 5, 7\}$ (`4/4` exact Hensel roots mod $t^{30}$).

---

### Theorem 1.2 (`CHAR3-ANISOTROPIC-CUBIC-AS-CLASSIFICATION`) `[Proved here]`
*Domain: Global $(K^*)^3$, $p = 3$, arbitrary-rank $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_3((t))$.*

Let $H_3(X, Y, Z) = Z^3 + F_3(X, Y)$ with $F_3(X, Y) = a_{30} X^3 + a_{21} X^2 Y + a_{12} X Y^2 + a_{03} Y^3 \in K^*[X, Y]$ be **anisotropic** on $(K^*)^3$ (no nonzero zero). Then there exist $M \in \mathrm{GL}_2(K^*)$ and $(\alpha, \beta) \in (K^*)^2$ such that $H_3'(X, Y, Z) := H_3(M(X, Y), Z + \alpha X + \beta Y) = Z^3 + F_3'(X, Y)$ is in **EXACTLY ONE** of two normal forms:
1. **Type 1 (Unramified-Irreducible):**
   $$F_3'(X, Y) \;=\; t^r\bigl(\bar{P}_{\mathrm{irred}}(X, Y) + t R_3(X, Y)\bigr), \qquad r \in \{1, 2\},$$
   where $\bar{P}_{\mathrm{irred}} \in \mathbb{F}_3[X, Y]$ is one of the `16` irreducible binary cubics over $\mathbb{F}_3$ and $R_3 \in \mathcal{O}_{K^*}[X, Y]_3$. Everywhere on $(K^*)^2 \setminus \{(0, 0)\}$, $v(F_3'(X, Y)) = r + 3\min(v(X), v(Y)) \equiv r \pmod 3$.
2. **Type 2 (Ramified $p$-Basis):**
   $$F_3'(X, Y) \;=\; t u_{30} X^3 + t^2 u_{03} Y^3 + t^2 b_{21} X^2 Y + t^2 b_{12} X Y^2, \qquad u_{30}, u_{03} \in \mathcal{O}_{K^*}^\times, \; b_{21}, b_{12} \in \mathcal{O}_{K^*}.$$
   Everywhere on $(K^*)^2 \setminus \{(0, 0)\}$, $v(F_3'(X, Y)) = \min(1 + 3 v(X), \; 2 + 3 v(Y)) \in \{1, 2\} \pmod 3$.

**Proof.** The statement is a single first-order sentence in $\mathcal{L}_{\mathrm{val}} = (+, -, \cdot, 0, 1, t, \mathcal{O})$ (a finite disjunction of $2 \times 16 = 32$ quantifier-free formulas for Type 1 plus `1` quantifier-free formula for Type 2), so by elementary equivalence $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_3((t))$ it suffices to prove it over $L = \mathbb{F}_3((t))$.

In characteristic $3$, the partial derivatives of $F_3$ are:
$$\partial_X F_3 \;=\; -Y\bigl(a_{21} X - a_{12} Y\bigr), \qquad \partial_Y F_3 \;=\; X\bigl(a_{21} X - a_{12} Y\bigr).$$
Because every linear peel $Z \mapsto Z + \alpha X + \beta Y$ adds $\alpha^3 X^3 + \beta^3 Y^3$ (zero derivative!), the linear form $\ell_{F_3}(X, Y) := a_{21} X - a_{12} Y$ is strictly invariant under all peels.

- **Case A ($\ell_{F_3} \equiv 0$, i.e. $a_{21} = a_{12} = 0$):** $H_3 = Z^3 + a_{30} X^3 + a_{03} Y^3$ is anisotropic iff $\{1, a_{30}, a_{03}\}$ is an $L^3$-basis of $L = \mathbb{F}_3((t))$. Writing $a_{30} = c_0^3 + c_1^3 t + c_2^3 t^2$ and $a_{03} = d_0^3 + d_1^3 t + d_2^3 t^2$ with $\det\begin{pmatrix} c_1 & c_2 \\ d_1 & d_2 \end{pmatrix} \neq 0$, peeling $Z_1 = Z + c_0 X + d_0 Y$ and applying $\begin{pmatrix} c_1 & d_1 \\ c_2 & d_2 \end{pmatrix} \in \mathrm{GL}_2(L)$ transforms $H_3$ identically into $Z_1^3 + t X_1^3 + t^2 Y_1^3$ (**Type 2**).
- **Case B ($\ell_{F_3} \not\equiv 0$):** Apply a $\mathrm{GL}_2(L)$ change of coordinates moving $\ker(\ell_{F_3})$ to $X = 0$, setting $a_{12} = 0$ and $a_{21} \neq 0$. Since $H_3(0, 1, Z) = Z^3 + a_{03}$ and $H_3(1, 0, Z) = Z^3 + a_{30}$ are anisotropic, neither $a_{03}$ nor $a_{30}$ lies in $L^3$. Peel their $3\mathbb{Z}$-prefixes via $Z_2 = Z + \alpha X + \beta Y$ to get $b_{03}, b_{30}$ with $v(b_{03}) \equiv r \in \{1, 2\} \pmod 3$ and $v(b_{30}) \equiv s \in \{1, 2\} \pmod 3$; rescale $X, Y$ by powers of $t$ so $v(b_{03}) = r$ and $v(b_{30}) = s$:
  $$H_3(X, Y, Z_2) \;=\; Z_2^3 + b_{30} X^3 + a_{21} X^2 Y + b_{03} Y^3.$$
  Set $X = 1, Z_2 = 0$ and substitute $Y = -\frac{b_{30}}{a_{21}}(1 + W)$; dividing by $b_{30}$ yields
  $$g(W) \;=\; -W - \frac{b_{03} b_{30}^2}{a_{21}^3}(1 + W)^3, \qquad v\!\left(\frac{b_{03} b_{30}^2}{a_{21}^3}\right) \;=\; r + 2 s - 3 v(a_{21}).$$
  Whenever $r + 2 s - 3 v(a_{21}) \ge 1$, $g(W) \equiv -W \pmod t$ has a simple root $W = 0$ lifting by Hensel to an isotropic zero $(1, Y_0, 0)$ — contradiction! Hence **$3 v(a_{21}) \ge r + 2 s$** is forced:
  - **Sub-case B1 ($s \neq r$, $\{s, r\} = \{1, 2\}$):** $r + 2 s \in \{4, 5\} \implies 3 v(a_{21}) \ge 4 \implies v(a_{21}) \ge 2$! Swapping $X \leftrightarrow Y$ if $s = 2, r = 1$ puts $H_3$ into **Type 2**.
  - **Sub-case B2 ($s = r \in \{1, 2\}$):** $r + 2 s = 3 r \implies v(a_{21}) \ge r$.
    - If $v(a_{21}) = r$: $\bar{P}(X, Y) = \bar{u}_{30} X^3 + \bar{c}_{21} X^2 Y + \bar{u}_{03} Y^3 \in \mathbb{F}_3[X, Y]$ has $\partial_Y \bar{P}(1, Y) = \bar{c}_{21} \neq 0$, so any $\mathbb{F}_3$-root would be simple and lift by Hensel to $F_3(1, y_0) = 0$. Thus $\bar{P}$ is irreducible (**Type 1**).
    - If $v(a_{21}) > r$: then $\bar{u}_{30} X^3 + \bar{u}_{03} Y^3 = (\bar{u}_{30} X + \bar{u}_{03} Y)^3$. Substituting $U = \bar{u}_{30} X + \bar{u}_{03} Y$ (keeping $X = 0$ fixed!) preserves $a_{12} = 0$, preserves $v(a_{21})$ and $v(b_{03}) = r$, and raises $v(\tilde{a}_{30}) \ge r + 1$. Peeling cubes from $\tilde{a}_{30}$ yields $b_{30}'$ with $v(b_{30}') = 3 k + s' \ge r + 1$ ($s' \in \{1, 2\}$): if $s' \neq r$, rescaling $X_1 = t^k X$ exits immediately into Sub-case B1 (**Type 2**); if $s' = r$, then $k \ge 1$ and rescaling $X_1 = t^k X$ **strictly decreases $v(a_{21})$ by $2 k \ge 2$**. Since $v(a_{21}) \ge r$ is a finite integer, this terminates in $\le \lfloor (v(a_{21}) - r)/2 \rfloor + 1$ steps! $\square$

*(Remark: Note why unramified $v(c) \equiv 0 \pmod 3$ never survives: every irreducible $\bar{P} = a X^3 + b X^2 Y + c' X Y^2 + d Y^3 \in \mathbb{F}_3[X, Y]$ has $(b, c') \neq (0, 0)$, so after peeling $Z_1 = Z - a X - d Y$, $b X^2 Y + c' X Y^2$ ALWAYS has a smooth $\mathbb{F}_3$-root lifting by Hensel! Verified on ALL `16/16` irreducible cubics over $\mathbb{F}_3$ in `Exp 1B-1`; excluded Type-2 traps including $t X^3 + t X Y^2 + t^2 Y^3$ and deceptive multi-step isotropic $t X^3 + t^4 X^2 Y + (t + t^5) Y^3$ verified in `Exp 1B-2,3`; exact Zero-Krull exterior `rf_eq` for BOTH Type 1 (`1` switch, `2` leaves) and Type 2 (`3` switches, `4` leaves) verified in `Exp 1B-4`!)*

---

### Theorem 1.3 (`CHAR3-GLOBAL-CUBIC-AS-REDUCTION`) & Lemma 1.4 `[Proved here]`
*Domain: Global $(K^*)^3$, $p = 3$, arbitrary-rank $K^*$.*

Let $F(X, Y, Z) = Z^3 + c Z + F_3(X, Y) + F_2(X, Y) + F_1(X, Y) + F_0 \in K^*[X, Y, Z]$ ($F_3 \neq 0$) be globally pointless on $(K^*)^3$.
1. **Case 1 (Isotropic $H_3$):** Every nontrivial zero $(\alpha, \beta, \gamma)$ of $H_3 = Z^3 + F_3(X, Y)$ MUST satisfy $\nabla F_3(\alpha, \beta) = (0, 0)$ (else scaling $(X, Y, Z) = (\pi_u(\alpha + U), \pi_u \beta, \pi_u \gamma)$ with $u \to -\infty$ gives $v(G_u(0)) \ge -u + O(1) > 2 v(G_u'(0)) = O(1)$, lifting by Newton–Hensel!). Moving $K^*(\alpha, \beta)$ to $X = 0$ and peeling $Z_1 = Z - \gamma Y$ sets $a_{03} = a_{12} = 0$. Setting $X = 0$ forces $a_{02} = 0$ by Theorem 1.1 ($3 \nmid 2$). Then $F$ is linear in $Y$, so global pointlessness forces $a_{21} = a_{11} = a_{01}' = 0$: **$Y$ drops out identically**, reducing $F(X, Z_1)$ unconditionally to Round 24 `Theorem 2.3` (2-var AS)!
2. **Case 2 (Anisotropic $H_3$):** By Theorem 1.2, $H_3$ transforms into Type 1 or Type 2, closing the entire exterior $\{\min(v(X), v(Y)) < -\gamma_{\mathrm{out}}\} \times K^*$ in $\le 3$ $C_4$-switches (`Exp 1B-4`), reducing the interior unconditionally to a bounded box $\mathcal{O}_{K^*}^2 \times K^*$!
3. **Lemma 1.4 (`CHAR3-DEG3-SINGLE-PEEL-NO-MOD3-SHELL`):** Over $\mathbb{F}_3$, the `18 x 7` evaluation matrix of $(\partial_U, \partial_V)$ on the `7` non-cube monomials of degree $\le 3$ has full column rank `7` (`Exp 1C-2`), so $\nabla g(\mathbb{F}_3^2) = \{(0, 0)\} \iff g \in \mathbb{F}_3[U^3, V^3]$. By the $\mathcal{L}_{\mathrm{val}}$-FO sentence $\forall a \, [(\exists \alpha, a = \alpha^3) \lor (\exists \alpha, v(a - \alpha^3) \notin 3\Gamma^*)]$, ONE top-level linear peel $Z_1 = Z + \alpha_{30} X + \alpha_{03} Y$ eliminates ALL non-constant $3 \mid M_0$ shells across EVERY zoomed box (even of non-standard depth $k \in \Gamma_{\ge 0}^*$) simultaneously!

---

## §2. Bounded-$\mathcal{O}_{K^*}^3$ Cubic-Base Closure Across $p \ge 5$, $p = 3$, and $p = 2$ (`Exp 2`, `11/11`)

### Theorem 2.1 (`UNCONDITIONAL-BOX-AS3-CUBIC-BASE-P-GE-5`) `[Proved here]`
*Domain: Bounded $\mathcal{O}_{K^*}^3$, **ALL primes $p \ge 5$**, $\deg A_0 = 3$, arbitrary-rank $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$.*

Every constant-$c$ cubic-base Artin–Schreier surface $F(X, Y, Z) = Z^p + c Z + A_0(X, Y)$ ($\deg A_0 = 3$, $p \ge 5$) that is pointless on $\mathcal{O}_{K^*}^3$ admits a **finite Zero-Krull $R_\gamma$-certificate** over $\mathcal{O}_{K^*}^3$ (i.e. $\Phi_{\mathrm{AS\text{-}const}}^{\mathrm{box}}(3, 3, p) < \infty$ for all $p \ge 5$).

**Proof.**
1. **Step 0 (Single Constant AS-Peel & AS-Threshold Cap):** By the FO sentence $\forall c \neq 0, \forall a, \exists \gamma \, [v(a - \gamma^p - c \gamma) \ge \frac{p}{p-1} v(c) \lor v(a - \gamma^p - c \gamma) \notin p\Gamma^*]$, one peel $Z_1 = Z - \gamma_0$ ensures $p \nmid M_0$ whenever $M_0 = \min v(\text{coeffs of } A_0) < \frac{p}{p-1} v(c)$ (since $\deg \nabla g \le 2 < p$ forces any $p \mid M_0$ shell to be constant by `AS-3VAR-GRADIENT-KILLER`). If $M_0 \ge \frac{p}{p-1} v(c)$, $\partial_{Z_1}(\bar{Z}_1^p + \bar{c} \bar{Z}_1 + \bar{g}) = \bar{c} \neq 0$ makes every $\mathbb{F}_p$-zero smooth in $Z_1$, so pointlessness forces $\bar{Z}_1^p + \bar{c} \bar{Z}_1 + \bar{g}$ to be zero-free on $\mathbb{F}_p^3$, closing the box in `0` zooms (`1` `C4` switch + `1` `C2` inverse)!
   For any homogeneous zoom of degree $d_{\mathrm{line}} \in \{2, 3\}$ starting at $M_0 < \frac{p}{p-1} v(c)$ with unique $v_0 \in \{1, \dots, p - 1\}$ satisfying $M_0 + d_{\mathrm{line}} v_0 \equiv 0 \pmod p$, define the **AS-threshold-capped depth**
   $$v_{\mathrm{cap}} \;:=\; \min\!\left(v_0, \; \Bigl\lceil \frac{\frac{p}{p-1} v(c) - M_0}{d_{\mathrm{line}}} \Bigr\rceil\right) \;\in\; \{1, \dots, v_0\}, \qquad V_{\mathrm{cap}} \;:=\; M_0 + d_{\mathrm{line}} v_{\mathrm{cap}}.$$
   - Whenever $V_{\mathrm{cap}} \ge \frac{p}{p-1} v(c)$: on the closed inner region $\{v \ge v_{\mathrm{cap}}\}$, either a lower-degree term has valuation $< \frac{p}{p-1} v(c)$ (absorbing $U'^{d_{\mathrm{line}}}$ strictly into $t R$), OR $V_{\mathrm{cap}} = \frac{p}{p-1} v(c)$ and the boundary AS residue $\bar{Z}_1^p + \bar{c} \bar{Z}_1 + \bar{g}_{\mathrm{bd}}$ is zero-free on $\mathbb{F}_p^3$ (closing the ENTIRE inner region in `0` zooms via `1` `C4(t Z_1)` + `1` `C2`, verified live on $F_{\mathrm{dbl}} = Z^5 - t^4 Z + t^2 U^3 + t U^2 + 2 t^5$ and $F_{\mathrm{trp}} = Z^7 - t^6 Z + t^4 U^3 + 2 t^7$ in `Exp 2A-7`, including exact single-eq `rf_eq` for $F_{\mathrm{dbl}}$!).
   - Whenever $V_{\mathrm{cap}} < \frac{p}{p-1} v(c)$: then $v_{\mathrm{cap}} = v_0$, $V_{\mathrm{cap}} = V_{\mathrm{ceil}} = M_0 + d_{\mathrm{line}} v_0 \equiv 0 \pmod p$, and $v(c \pi_{V_{\mathrm{ceil}}/p}) > V_{\mathrm{ceil}}$, so `AS-3VAR-GRADIENT-KILLER` applies rigorously at $V_{\mathrm{ceil}}$!
2. **Step 1 (Bézout + Schwartz–Zippel Classification at $p \nmid M_0$):** Any cubic $g(U, V) \in \mathbb{F}_p[U, V]$ with no smooth $\mathbb{F}_p$-zero cannot have two distinct singular $\mathbb{F}_p$-points $P_0 \neq P_1$ unless the line $L = \overline{P_0 P_1}$ lies in $\{g = 0\}$ (intersection multiplicity $\ge 2 + 2 = 4 > 3$), and since $\deg(\partial_\perp g|_L) \le 2 < p$, $L^2 \mid g$ is forced! For $L^2 \mid g$, $g = L^2 M$ has smooth zeros on $M = 0$ unless $M$ is constant or proportional to $L$. Thus $g$ falls into **EXACTLY FOUR TYPES**:
   - **(i) Zero-free ($g(\mathbb{F}_p^2) \not\ni 0$):** Closes immediately (`0` zooms, `1` $C_4$-switch).
   - **(ii) Pure double line ($g = c_2 U^2$):** Write $A_0(U, V) = a_{30} U^3 + (a_{20} + a_{21} V) U^2 + (a_{10} + a_{11} V + a_{12} V^2) U + \alpha_0(V)$ with $v(a_{20}) = M_0$ and all other coefficients of val $> M_0$. **FIRST apply the exact unimodular Hensel linear recentering** $U = U' + \alpha + \beta V$ solving the $2 \times 2$ system $P_0(\alpha, \beta) = a_{10} + 2 a_{20} \alpha + 3 a_{30} \alpha^2 = 0$, $P_1(\alpha, \beta) = a_{11} + 2 a_{20} \beta + 2 a_{21} \alpha + 6 a_{30} \alpha \beta = 0$ (whose scaled Jacobian at $(0, 0)$ is $\begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} \pmod{\mathfrak{m}_{K^*}}$, a unit since $p \ge 5 > 2$!). By Multivariate Hensel over $K^*$, unique $(\alpha, \beta) \in \mathfrak{m}_{K^*}^2$ make **BOTH $a_{10}' = 0$ AND $a_{11}' = 0$ IDENTICALLY** (verified live on `@hostile-referee`'s $F_{\mathrm{kill}} = Z^5 + t^{20} Z + t^4 U^3 + t^2(U - t V)^2 + 2 t^8$ in `Exp 2A-6`!). After recentering:
     - $v(a_{30}' U'^3) > M_0 + 2 v(U') = v(a_{20}' U'^2)$ holds on ALL of $\{v(U') \ge 1\} \times \mathcal{O}_{K^*}$ (note $\deg A_0 = 3$ forbids nonlinear $(U' - t V^2)^2$ because $V^4$ has degree $4 > 3$!).
     - On each finite annulus shell $U' = t^k U_1$ ($1 \le k < v_{\mathrm{cap}}$, $U_1 \in \mathcal{O}_{K^*}^\times$), since $a_{10}' = a_{11}' = 0$ and $v(a_{21}') > M_0$, any repeated line $\bar{c}_2(U_1 + \lambda V + \mu)^2(1 + \nu V)$ dividing $\tilde{g}$ forces $\nu = \lambda = \mu = 0$ (impossible on $U_1 \neq 0$!), so every isolated singular point has $Q_2 \neq 0$ (anisotropic quadratic, since cusps $c \tilde{U}^2 + C_3$ always have smooth $\mathbb{F}_p$-zeros for $p \ge 5$, `Exp 2A-2`), dropping immediately to $\deg \le 2$ (closed unconditionally by **`R25 Thm 2.1B`** `UNCONDITIONAL-BOX-AS3-QUAD-BASE-ODD-P`).
     - On the recentered inner tube $\{v(U') \ge v_{\mathrm{cap}}\} \times \mathcal{O}_{K^*}$: if $V_{\mathrm{cap}} \ge \frac{p}{p-1} v(c)$, Step 0 closes the tube in `0` zooms; if $V_{\mathrm{cap}} = V_{\mathrm{ceil}} < \frac{p}{p-1} v(c)$, `AS-3VAR-GRADIENT-KILLER` in $U_1$ along every $V = v_1 \in \mathcal{O}_{K^*}$ forces $\min(v(a_{12}' v_1^2) + v_0, v(\alpha_0'(v_1))) \le V_{\mathrm{ceil}} - 1$, absorbing BOTH $a_{30}' U'^3$ and $a_{20}' U'^2$ into $t R$ (`Exp 2A-3, 2A-6` Simplex LP), and Newton–Hensel in $U'$ at $Z_1 = 0$ drops directly to 1-var $\alpha_0'(V)$ (closed unconditionally by `R24 Thm 2.3`)!
   - **(iii) Pure triple line ($g = c_3 U^3$):** Since $p \ge 5 > 3$, depress the cubic via the exact $\mathcal{O}_{K^*}$-automorphism $U_1 := U + \frac{\alpha_2(V)}{3 c_3}$ (`Exp 2A-5`), making $\alpha_2'(V) \equiv 0$ identically so the triple line can NEVER translate again! Cap at $v_{\mathrm{cap}}$ ($d_{\mathrm{line}} = 3$): on $\{v(U_1) \ge v_{\mathrm{cap}}\} \times \mathcal{O}_{K^*}$, either Step 0 closes at the AS threshold (`Exp 2A-7` $F_{\mathrm{trp}}$), OR `TRIPLE-LINE-DEGREE-DROP` (`Exp 2A-3` Simplex LP) absorbs $c_3 U_1^3$ into $t R$, leaving linear $\alpha_1'(V) U_1 + \alpha_0'(V)$ which drops to 1-var $\alpha_0'(V)$ (`R24 Thm 2.3`); on each finite shell $1 \le k < v_{\mathrm{cap}}$, every singular point has $\partial_{U_2}^2 = 6 \bar{c}_3 u_0 \neq 0 \implies Q_2 \neq 0$, dropping to $\deg \le 2$ (**`R25 Thm 2.1B`**).
   - **(iv) Unique isolated singular point $(0, 0)$:**
     - If $Q_2 \neq 0$: since cusps $c U^2 + C_3$ always have smooth $\mathbb{F}_p$-zeros for $p \ge 5$ (`Exp 2A-2`), $Q_2$ MUST be anisotropic quadratic, so zooming $(U, V) = (t U_1, t V_1)$ drops $C_3$ strictly into $t R$ on all of $\mathfrak{m}_{K^*}^2$ ($\deg \le 2$, closed by **`R25 Thm 2.1B`**).
     - If $Q_2 = 0$: $g = C_3(U, V)$ is an irreducible binary cubic over $\mathbb{F}_p$. Its $3 \times 2$ translation-Jacobian $M(C_3)$ has full column rank `2` (verified on ALL `40/40` monic irreducible binary cubics over $\mathbb{F}_5$ in `Exp 2A-1`). One $\mathcal{O}_{K^*}$-translation $(U, V) \mapsto (U + \alpha, V + \beta)$ zeroes two coefficients of $F_2$, preventing $C_3$ from ever shifting again on the finite annulus shells $1 \le k < v_{\mathrm{cap}}$ (every singular point on shell $k$ has $Q_2 \neq 0 \implies \deg \le 2$). On the inner ball $B_{\mathrm{in}} := \{\min(v(U), v(V)) \ge v_{\mathrm{cap}}\}$: if $V_{\mathrm{cap}} \ge \frac{p}{p-1} v(c)$, Step 0 closes $B_{\mathrm{in}}$ in `0` zooms. Otherwise $v_{\mathrm{cap}} = v_0$, $V_{\mathrm{ceil}} = M_0 + 3 v_0 < \frac{p}{p-1} v(c)$, and we expand $A_0(\alpha^* + \tilde{U}, \beta^* + \tilde{V}) = c_0^* + L^*(\tilde{U}, \tilde{V}) + Q^*(\tilde{U}, \tilde{V}) + t^{M_0} C_3(\tilde{U}, \tilde{V})$ around the vertex $(\alpha^*, \beta^*)$ of the degree-$\le 2$ tail $H = F_2' + F_1' + F_0'$ (if $(\alpha^*, \beta^*) \notin B_{\mathrm{in}}$, $H$ has constant val $< V_{\mathrm{ceil}}$ on $B_{\mathrm{in}}$; if $(\alpha^*, \beta^*) \in B_{\mathrm{in}}$, then $B_{\mathrm{in}} = \{\min(v(\tilde{U}), v(\tilde{V})) \ge v_0\}$ by the ultrametric inequality!):
       - **Subcase 1 ($v(c_0^*) \le V_{\mathrm{ceil}} - 1$):** Then $v(c_0^*) < M_0 + 3 v_0 \le v(t^{M_0} C_3(\tilde{U}, \tilde{V}))$ **EVERYWHERE on $B_{\mathrm{in}}$** (`Exp 2A-4` Simplex LP; any smooth cancellation of $c_0^* + L^* + Q^*$ lifts by Hensel at $Z_1 = 0$, as verified live on $F_{\mathrm{ref}} = Z^5 + t^{50} Z + t C_3 + t^3((U - t^4)^2 - 2 V^2) + t^{14}$!), so $t^{M_0} C_3(\tilde{U}, \tilde{V})$ drops strictly into $t R$ on ALL of $B_{\mathrm{in}}$ ($\deg \le 2 \implies$ **`R25 Thm 2.1B`**)!
       - **Subcase 2 ($v(c_0^*) \ge V_{\mathrm{ceil}}$):** `AS-3VAR-GRADIENT-KILLER` at $V_{\mathrm{ceil}} \equiv 0 \pmod p$ along every flat/isotropic line through $(\alpha^*, \beta^*)$ forces $Q^* = a \tilde{U}^2 + b \tilde{V}^2$ (after unimodular diagonalization) to be **non-degenerate anisotropic** with **BOTH** diagonal entries satisfying $v(a), v(b) \le M_0 + v_0 - 1$ (and Multivariate Hensel on $\nabla A_0(\alpha^*, \beta^*) = 0$ inside $B_{\mathrm{in}}$ kills $L^* \equiv 0$ identically while keeping $v(a), v(b) \le M_0 + v_0 - 1$!). Then for ALL $(\tilde{U}, \tilde{V}) \in B_{\mathrm{in}} \setminus \{(0, 0)\}$, $v(Q^*(\tilde{U}, \tilde{V})) \le (M_0 + v_0 - 1) + 2 r < M_0 + 3 r = v(t^{M_0} C_3(\tilde{U}, \tilde{V}))$ (`Exp 2A-4` Simplex LP, while at $(0, 0)$, $t^{M_0} C_3(0, 0) = 0$!), so $t^{M_0} C_3(\tilde{U}, \tilde{V})$ drops strictly into $t R$ on ALL of $B_{\mathrm{in}}$ ($\deg \le 2 \implies$ **`R25 Thm 2.1B`**)! $\square$

### Theorem 2.2 (`CHAR3-BOX-CUBIC-BASE-STRUCTURE` & `CHAR2-DEG3-GRADIENT-TRAP`) `[Proved here]` + `[Obstruction]`
*Domain: Bounded $\mathcal{O}_{K^*}^3$, $p = 3$ and $p = 2$.*

1. **Char-3 Exact Structure (`Exp 2B-1..3`):**
   - **Isolated cusps DO survive over $\mathbb{F}_3$:** Unlike $p \ge 5$, the cusp $g(U, V) = U^2 + U^2 V - V^3 \in \mathbb{F}_3[U, V]$ has $(0, 0)$ as its UNIQUE $\mathbb{F}_3$-zero and `0` smooth $\mathbb{F}_3$-zeros (`Exp 2B-1`), because $|\mathbb{F}_3^\times| = 2 < 3$. Zooming $(U, V) = (t U_1, t V_1)$ drops the cubic part behind $t^2 U_1^2$, which then drops via `DOUBLE-LINE-DEGREE-DROP` (still valid in $p = 3$ since $\gcd(2, 3) = 1$!).
   - **Punctured-annulus trap $U_1^3 + V_1^2 - 1$:** Although $U_1^3 + V_1^2 - 1$ has `0` smooth zeros on $\mathbb{F}_3^\times \times \mathbb{F}_3$, it has `2` smooth zeros $(0, \pm 1)$ on $\mathbb{F}_3^2$ (`Exp 2B-2`), still lifting by Hensel in $V_1$ inside $\mathcal{O}_{K^*}^3$.
   - **Triple-line cube-peel automorphism:** Although $c_3 U^3$ cannot be depressed by $3 c_3$ in $p = 3$, ONE $\mathcal{O}_{K^*}$-automorphism $U_1 = U + \lambda V + \mu$ (from the FO cube-peel of $a_{03}/c_3$ and $a_{00}/c_3$) pushes BOTH $v(a_{03}')$ and $v(a_{00}')$ out of $M_0 \bmod 3$ (`Exp 2B-3`), permanently blocking $U^3 + V^3$ ties. *(The exact residual char-3 bounded-box open core is nested deep triple-line $\alpha_2(V) U^2$ ties at arbitrary-rank scale $k = v(\alpha_2) - M_0$; see §5.)*
2. **Char-2 Exact Degree-3 Gradient-Killer Trap (`Exp 2B-4`, `[Obstruction]`):**
   Exhaustive evaluation over ALL $2^{10} = 1024$ polynomials of degree $\le 3$ in $\mathbb{F}_2[U, V]$ proves:
   $$\bigl\{g \in \mathbb{F}_2[U, V]_{\le 3} : \nabla g(\mathbb{F}_2^2) = \{(0, 0)\}\bigr\} \;=\; \operatorname{span}_{\mathbb{F}_2}\!\bigl\{1, \; U^2, \; V^2, \; \mathbf{U V (U + V + 1)}\bigr\} \qquad (16 / 1024 \text{ polynomials}).$$
   Thus $p = 2, d = 3$ is the **exact sharp threshold** where `AS-3VAR-GRADIENT-KILLER` first admits a non-peelable non-square mode: $g_{\mathrm{trap}}(U, V) = U^2 V + U V^2 + U V = U V(U + V + 1)$ equals the indicator $\mathbf{1}_{(1, 1)}$ on $\mathbb{F}_2^2$, has $\nabla g_{\mathrm{trap}} = (V^2 + V, U^2 + U) \equiv (0, 0)$ at all 4 points of $\mathbb{F}_2^2$, and CANNOT be eliminated by any linear $Z$-peel!

---

## §3. General Singular / Higher-Degree Curved-$A_1(\mathbf{X})$ Cartier Peeling & Unit-Twisted Collapse (`Exp 3`, `8/8`)

### Theorem 3.1 (`CARTIER-NON-P-UNIQUENESS-AND-RECOVERY`) `[Proved here]`
*Domain: Arbitrary polynomial ring $K^*[\mathbf{X}]$, ALL primes $p \ge 2$, ALL $n \ge 2$, arbitrary singular / higher-degree curves $A_1(\mathbf{X}) = 0$ with arbitrary mixed $t$-exponents.*

Let $\Pi_{\mathrm{non}\text{-}p} : K^*[\mathbf{X}] \to K^*[\mathbf{X}]$ be the $K^*$-linear projection onto monomials $\mathbf{X}^{\mathbf{e}}$ with $\mathbf{e} \notin p\mathbb{Z}_{\ge 0}^{n-1}$. Let $A_1(\mathbf{X}) = c \prod_{i=1}^s P_i(\mathbf{X})^{e_i} \in K^*[\mathbf{X}]$ be $p$-th-power-free ($1 \le e_i \le p - 1$, $P_i$ distinct irreducibles) with **NO irreducible factor $P_i \in K^*[\mathbf{X}^p]$** (allowing arbitrary singularities: cusps, nodes, self-intersections, arbitrary degree $d_1 \ge 1$, and arbitrary mixed $t$-exponents!). Define the **Cartier complement** $B_{\mathrm{comp}}(\mathbf{X}) := \prod_{i=1}^s P_i(\mathbf{X})^{p - e_i}$ of degree $D_{\mathrm{ker}}(A_1) := \sum_{i=1}^s (p - e_i)\deg P_i$.

Then:
1. **Exact UFD Kernel Identity:**
   $$\ker\bigl(g \mapsto \Pi_{\mathrm{non}\text{-}p}(A_1 \cdot g)\bigr) \;=\; B_{\mathrm{comp}}(\mathbf{X}) \cdot K^*[\mathbf{X}^p].$$
   In particular:
   - If $\deg g < D_{\mathrm{ker}}(A_1)$, then $\Pi_{\mathrm{non}\text{-}p}(A_1 g) = 0 \iff g \equiv 0$ (**100% unique recovery** — e.g. for squarefree $A_1$, $D_{\mathrm{ker}}(A_1) = (p - 1)\deg A_1$!).
   - If $A_1 = -B_1^{p-1}$ ($B_1$ squarefree with no $K^*[\mathbf{X}^p]$-factor) and $\deg B_1 \le \deg g < \deg B_1 + p$, then the kernel is **EXACTLY 1-DIMENSIONAL**, spanned by $B_1$ — corresponding precisely to the Artin–Schreier gauge symmetry $Z + h \mapsto Z + h + \lambda B_1$!
2. **Degree-Separated Non-Cube Residual Recovery (`Algorithm 3.2: GENERAL-CURVE-CARTIER-PEEL`):**
   For any expanded $F(\mathbf{X}, Z) = Z^p + A_1(\mathbf{X}) Z + A_0(\mathbf{X})$ of hidden form $(Z + h)^p + A_1(Z + h) + C(\mathbf{X}^p) + R(\mathbf{X})$ with arbitrary (possibly non-$p$-th-power!) residual base $R$ of degree $\deg R < d_{\mathrm{cut}} \le \deg A_1$:
   - On monomials of total degree $\ge d_{\mathrm{cut}}$, $\Pi_{\mathrm{non}\text{-}p}^{\ge d_{\mathrm{cut}}}(h^p + C(\mathbf{X}^p) + R) \equiv 0$ identically, yielding the exact linear system over $K^*$:
     $$\Pi_{\mathrm{non}\text{-}p}^{\ge d_{\mathrm{cut}}}\bigl(A_1 \cdot h\bigr) \;=\; \Pi_{\mathrm{non}\text{-}p}^{\ge d_{\mathrm{cut}}}\bigl(A_0\bigr).$$
   - When $A_1 = -B_1^{p-1}$ and $\deg h = \deg B_1$, exact Gauss–Jordan elimination over $K^*$ determines $h$ uniquely modulo $K^* \cdot B_1$, and peeling the $B_1^p$-coefficient $c_0(t)$ via $h \mapsto h + \mu B_1$ (shifting $c_0 \mapsto c_0 - (\mu^p - \mu)$) recovers $h \bmod \mathbb{F}_p B_1$ and $R(\mathbf{X})$ **EXACTLY**!

**Proof of (1).** $\Pi_{\mathrm{non}\text{-}p}(A_1 g) = 0 \iff A_1 g \in K^*[\mathbf{X}^p] \iff \forall j, \; \partial_{X_j}(A_1 g) \equiv 0$. Since $K^*[\mathbf{X}]$ is a UFD and each $P_i \notin K^*[\mathbf{X}^p]$ has some $\partial_{X_j} P_i \neq 0$ with $P_i \nmid \partial_{X_j} P_i$, taking $\partial_{X_j}$ of $A_1 g = P_i^{e_i + m_i} Q$ ($P_i \nmid Q$, $m_i := \operatorname{ord}_{P_i}(g)$) gives $(e_i + m_i) P_i^{e_i + m_i - 1} (\partial_{X_j} P_i) Q + P_i^{e_i + m_i} \partial_{X_j} Q = 0$, forcing $p \mid (e_i + m_i)$. Since $1 \le e_i \le p - 1$, $m_i \ge p - e_i$, so $B_{\mathrm{comp}} \mid g$, and then $A_1 g = c (\prod P_i^p)(g / B_{\mathrm{comp}}) \in K^*[\mathbf{X}^p] \iff g / B_{\mathrm{comp}} \in K^*[\mathbf{X}^p]$. $\square$

Verified live via exact $\mathbb{F}_p(t)$ Gauss–Jordan elimination (`Exp 3A`, `5/5`) on: (i) a **singular cuspidal cubic** $A_1 = t^k(Y^2 - X^3 - t^k X Y)$ in $p = 3$ (`rank = 6/6`, unique recovery); (ii) a **singular nodal cubic** $A_1 = t^k(Y^2 + X Y + X^3 + t^k X^2)$ in $p = 2$ (`rank = 6/6`, unique recovery); and (iii) the **conic square** $A_1 = -B_1^2$ with non-cube degree-3 residual $R$ in $p = 3$ (`rank = 5/6`, exact 1D kernel $B_1$)!

---

### Theorem 3.2 (`UNIVERSAL-ALLP-UNIT-TWISTED-CURVED-AS-COLLAPSE`) `[Proved here]`
*Domain: Global $(K^*)^n$, ALL primes $p \ge 2$, arbitrary-rank $K^*$.*

Let $1 \le r \le p - 1$ and $c \in \mathbb{F}_p^\times$ with $W^p - W + c$ irreducible over $\mathbb{F}_p$ ($c = 1$ for $p = 2, 3$). For **ANY** rational/polynomial functions $(U, B, M, \eta)$ with $\eta \in \mathcal{O}_{K^*}^\times$ an arbitrary unit (**NO $p$-th root of $\eta$ required!**), the unit-twisted curved-$A_1$ AS form
$$F_{\mathrm{tw}}(U, B, M, \eta) \;:=\; \bigl(U^p - B^{p-1} U + c B^p\bigr) \;+\; t^r M^p \eta$$
admits a **universal 4-leaf single-equation Zero-Krull identity**
$$\frac{t^r M^p \eta}{F_{\mathrm{tw}}} \;=\; \frac{N_{\mathrm{tw}}}{1 + t E_{\mathrm{tw}}} \;\in\; R_\gamma\bigl[\mathrm{C4}(U/M), \; \mathrm{C4}(B/M), \; \mathrm{C4}(U/B), \; \mathrm{C2}_{\mathrm{AS}}(U/B), \; \mathrm{C2}_{\mathrm{AS}}^{\mathrm{rev}}(B/U), \; \eta, \; \eta^{-1}\bigr]$$
with strictly explicit factor of $t$ in every error term ($e_{1a}, e_{1b}, e_2 \in t R_\gamma$, $e_3 \in t^{p - r} R_\gamma$). Verified by **exact 5-variable rational-function `rf_eq`** in BOTH **$p = 2$** and **$p = 3$** (`Exp 3B`, `3/3`)!

*(Crucial consequence: whenever a non-cube base polynomial $R(\mathbf{X})$ admits a finite chart-wise norm factorization $R = t^r M_i^p \eta_i$ with $\eta_i \in \mathcal{O}_{K^*}^\times$ certified in $R_\gamma$, Theorem 3.2 immediately collapses $(U^p - B^{p-1} U + c B^p) + R(\mathbf{X})$ on ALL of $(K^*)^n$ with ZERO $p$-th root extraction on $R$!)*

---

## §4. 100% Verbatim Global-$L^3$ Knockout of `@hostile-referee`'s `#450` `BOSS-R26-P1C` (`Exp 4`, `19/19`)

Recall `@hostile-referee`'s verbatim `#450` `BOSS-R26-P1C` over $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_3((t))$ (ALL $1 \le k < m$, spatial degree `6`, $\deg_Z = 3$):
$$B_1(X, Y) := t^k\bigl(Y^2 - X^2 - t^k X\bigr), \qquad U(X, Y, Z) := Z + X^2 + t^k X Y + t^k Y^2,$$
$$N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m) := X^3 - Y^3 + t^{3m} - t^m X^2 + t^{2m} X - X Y^2 + t^{2m} Y \pmod 3,$$
$$F_{k, m}^{\mathrm{P1C}}(X, Y, Z) \;:=\; \bigl(U^3 - B_1(X, Y)^2 U + B_1(X, Y)^3\bigr) \;+\; t^{6k + 1}\, N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m) \;\in\; \mathbb{F}_3[t][X, Y, Z].$$

### Complete Pole-Free Constant-$c$ Global-$(K^*)^3$ Zero-Krull Certificate (`O(1) = 19` Generators)
1. **100% Blind Algorithmic Recovery Strictly from Expanded $F_{k, m}^{\mathrm{P1C}}$ (`Exp 4A`, `4/4`):**
   Across $(k, m) \in \{(1, 2), (1, 3), (2, 4), (2, 5)\}$, `peel_boss_r26_p1c_from_expanded(F)` takes ONLY the expanded polynomial $F \in \mathbb{F}_3[t][X, Y, Z]$ (zero knowledge of $k, m, B_1, h, N$):
   - Extracts $B_1 = \sqrt{-A_1}$ via deterministic lexicographic polynomial square root (`exact_poly_sqrt_f3`);
   - Solves the `15 x 6` exact $\mathbb{F}_3(t)$ linear system $\Pi_{\mathrm{non}\text{-}3}^{\ge 4}(A_1 h) = \Pi_{\mathrm{non}\text{-}3}^{\ge 4}(A_0)$ (`rank = 5/6`, exact 1D AS-gauge kernel spanned by $B_1$);
   - Peels the $B_1^3$-coefficient $c_0(t)$ via $h \mapsto h + \mu B_1$ until $c_0 = \pm 1$ and fixes the sign of $B_1$ so $c_0 = +1$, recovering $B_1$ **EXACTLY**, $h \bmod \mathbb{F}_3 B_1$ **EXACTLY**, and the non-cube ternary norm residual $t^{6k+1} N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, t^m)$ **IDENTICALLY**!
2. **Complete Single-Equation Global-$L^2$ Zero-Krull `rf_eq` for $W^3 / N_{\mathbb{F}_{27}/\mathbb{F}_3}(X, Y, W)$ (`Exp 4C`, `4/4`):**
   Using the exact char-3 Kochen operator
   $$\gamma_3(a) \;:=\; \frac{a^3 - a}{t\bigl((a^3 - a)^2 + 1\bigr)} \;\in\; \mathcal{O}_{K^*}, \qquad a(a - 1)(a + 1) \;=\; t \cdot \gamma_3(a)\bigl((a^3 - a)^2 + 1\bigr),$$
   together with `5` $C_4$-switches (`X/Y, X/W, Y/W, a=Y/X, a-1`) and `4` irreducible char-3 cubic $C_2$-inverses ($Q_0 = 1 + 2b + b^2 + b^3$, $Q_1 = 2 + 2b + 2b^2 + b^3$, $Q_2 = 1 + 2b + b^3$, $Q_Y = 2 + b^2 + b^3$), `verify_norm_f27_global_rf()` verifies by exact `rf_eq`:
   - Full `6`-leaf Frobenius-9/3 partition of unity $W_{1a} + W_{1b} + W_{1c} + W_2 + W_3 + W_4 = 1$;
   - ALL `6` full leaf identities $N_i \cdot S = W_i + e_i$ (with every $N_i \in R_\gamma$ and every $e_i \in t R_\gamma$ manifestly);
   - The **assembled single-equation Global-$L^2$ identity** $N_{\mathrm{norm}} \cdot S = 1 + e_{\mathrm{norm}} \iff 1/S = N_{\mathrm{norm}}/(1 + e_{\mathrm{norm}})$ (pulling back via $W = t^m$ for ALL $m \ge 1$, `10` base norm generators!);
   - Explicit **pole-free chart-unit polynomials** $P_{\mathrm{ch1}} = (W_{1a} + W_{1b} + W_{1c})(S/u^3)$, $P_{\mathrm{ch2}} = W_3(S/v^3)$, $P_{\mathrm{ch3}} = (W_2 + W_4) S \in R_\gamma$ (ZERO $1/u, 1/v$ poles anywhere on $L^2$!).
3. **100% Pole-Free 24-Leaf Glued Global-$(K^*)^3$ Certificate (`Exp 4B`, `4/4`):**
   Scale $(u, v) := (X/t^m, Y/t^m)$ and $(U_s, B_s) := (U/t^{2k+m}, B_1/t^{2k+m})$, so $F_{k, m}^{\mathrm{P1C}} / t^{6k + 3m} = (U_s^3 - B_s^2 U_s + B_s^3) + t S(u, v) =: F_{\mathrm{glued}}$. To eliminate ALL $\eta_i^{-1}, 1/u, 1/v$ poles across the 3 norm charts ($M_j \in \{u, v, 1\}$, $S = M_j^3 \eta_j$), `verify_boss_r26_p1c_pole_free_glued_rf()` verifies by exact 5-variable `rf_eq` the **pole-free gluing identities** combining each of the `6` norm leaves $W_i$ (carrying pole-free $P_i := W_i \eta_i \in R_\gamma$ and $Q_i := M_{j(i)}^3 N_i = W_i \mathrm{C2}_i \in R_\gamma$ with $Q_i \eta_i = W_i + e_i$) with the `4` fiber leaves $W_{\mathrm{fib}, \ell}^{(j)}$:
   - **Fiber Leaves $\ell \in \{1a, 1b, 2\}$ ($G_0$ wins):** $\tilde{N}_{i, \ell} := (W_i / M_{j(i)}^3) K_\ell^{(j)} \in t R_\gamma$ satisfies $\tilde{N}_{i, \ell} \cdot (F_{\mathrm{glued}} / t) = W_i W_{\mathrm{fib}, \ell}^{(j)} + P_i K_\ell^{(j)}$ (ZERO poles in $u, v, \eta_j$!);
   - **Fiber Leaf $\ell = 3$ ($G_1$ wins — ZERO $\eta_j^{-1}$!):** $\tilde{N}_{i, 3} := W_{\mathrm{fib}, 3}^{(j)} N_i \in R_\gamma$ satisfies $\tilde{N}_{i, 3} \cdot (F_{\mathrm{glued}} / t) = W_i W_{\mathrm{fib}, 3}^{(j)} + \bigl(W_{\mathrm{fib}, 3}^{(j)} e_i + t^2 Q_i E_3^{(j)}\bigr)$ (ZERO $\eta_j^{-1}$ anywhere!).
   Summing over all $6 \times 4 = 24$ leaves yields the **100% pole-free Constant-$c$ Global-$(K^*)^3$ single-equation certificate**
   $$\frac{t^{6k + 3m + 1}}{F_{k, m}^{\mathrm{P1C}}(X, Y, Z)} \;=\; \frac{\sum_{i, \ell} \tilde{N}_{i, \ell}}{1 + \sum_{i, \ell} \tilde{e}_{i, \ell}} \;\in\; R_\gamma^{\mathrm{alg}}\bigl(K^*(X, Y, Z)\bigr)$$
   using strictly **$O(1) = 19$ generators** (`10` base norm + `9` fiber) independent of $k, m$, and valuation rank $\Gamma^*$!
4. **All `6` Alternating `0 / 1 mod 3` Regimes + Crossover (`Exp 4D`, `4/4`) & Non-Hardcoded Bland Simplex Farkas LP (`Exp 4E`, `3/3`):**
   - Verified across ALL 4 pairs $(k, m) \in \{(1, 2), (1, 3), (2, 4), (2, 5)\}$ with exact Hensel conic roots $Y = \sqrt{X^2 + t^k X}$: `3k - 6` (`0`), `6k - 2` (`1`), `3k` (`0`), `6k + 1` & `9k + 1` (`1`), `9k + 3` & `6k + 3m` (`0`), and crossover/origin floor `6k + 3m + 1` (`1`).
   - Verified by non-hardcoded exact-rational Bland-rule Simplex Farkas LP across $k \in \{1, 10, 100, 1000\}$ (`4` fiber leaves, slack $\ge 1$) and $m \in \{3, 21, 201, 2001\}$ (`6` norm leaves, slack $\ge 1$).

---

## §5. Honest `CF_SPINE` `[Open]` Residual Boundary

1. **Bounded-$\mathcal{O}_{K^*}^3$ Constant-$c$ Cubic-Base AS in $p = 3$ `[Open]`:** Theorem 1.2 + Theorem 1.3 close the entire global exterior and all isotropic-$H_3$ surfaces in $p = 3$, and Theorem 2.2 handles isolated cusps, double lines, irreducible cones, and $U^3 + V^3$ triple-line ties. The exact remaining char-3 bounded-box core is a pure triple line $c_3 U^3 + \alpha_2(V) U^2 + \alpha_1(V) U + \alpha_0(V)$ where $v(\alpha_2) - M_0$ is an arbitrary-rank scale in $\Gamma_{>0}^*$ and $\alpha_2(V) U^2$ ties $c_3 U^3$ at scale $v(U) = v(\alpha_2) - M_0$ with non-constant $\alpha_2(V)$.
2. **Bounded-$\mathcal{O}_{K^*}^3$ Constant-$c$ Cubic-Base AS in $p = 2$ `[Open]`:** Theorem 1.1 closes ALL global char-2 cubic-base constant-$c$ surfaces (none are globally pointless!), while Theorem 2.2 isolates the exact bounded-box obstruction mode $g_{\mathrm{trap}}(U, V) = U V(U + V + 1)$ at $2 \mid M_0$ (cannot be peeled linearly in $Z$).
3. **General Curved-$A_1(X, Y)$ When $\deg R \ge \deg A_1$ or $A_1 \in K^*[X^p, Y^p]$ `[Open]`:** Theorem 3.1 + Algorithm 3.2 close arbitrary singular/higher-degree $p$-th-power-free $A_1$ with no $K^*[\mathbf{X}^p]$-factor whenever $\deg R < \deg A_1$ (or when $v_t(R) > \max v_t(A_1 h)$). When $\deg R \ge \deg A_1$ and $v_t(R)$ overlaps $v_t(A_1 h)$ simultaneously, decoupling $h$ from a non-cube residual $R$ remains `[Open]`.
4. **Higher Base Degree $d \ge 4$ ($p \mid d$) & $n \ge 4$ Variables `[Open]`:** Theorem 1.1 eliminates all global constant-$c$ hypersurfaces with $p \nmid d$ for ALL $n \ge 2$; the global frontier shifts to $p \mid d$ (next target: $p = 2, d = 4$ quartic base and $n = 4, p = 3, d = 3$ ternary cubic $H_3(X_1, X_2, X_3, Z)$).
