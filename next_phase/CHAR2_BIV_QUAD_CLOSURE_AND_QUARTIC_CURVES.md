# Swarm Run 21: Complete Unconditional Closure of Bivariate Quadratics (All $p \ge 2, s \ge 1, N \ge 1$) & Quartic Plane-Curve Obstruction Audit ($D = 4$)

*Zero-float verification script: [`scripts/char2_biv_quad_closure_and_quartic_curves.py`](scripts/char2_biv_quad_closure_and_quartic_curves.py) (`227` lines, `EXIT=0`, `python3 -u -W error`, pure `int`, zero floats).*
*Status tags: ✅ proved here · 🟡 exact finite verification · ❌ disproved · ❓ open.*

---

## Executive Verdict Table

| Target Problem Over $R_N = \mathbb{F}_p[t]/(t^N)$ ($r = 2$) | Verdict | Sharpest Proved Theorem / Exact Finite Audit |
|---|---|---|
| **1A. All Bivariate Quadratic Systems ($r=2, D=2$, ALL $p \ge 2$, ALL $s \ge 1$, ALL $N \ge 1$)** | **100% PROVED UNCONDITIONALLY ✅** | **Thm. 1 ✅:** Closes the sole Run 20 $p = 2$ micro-gap via a 5-line Frobenius-squaring resultant equivalence reducing directly to Run 14 Thm. 1 ($s = 1, d_{\mathrm{PC}} \le 3$). Hence $d_{\mathrm{PC}}(\mathcal{F}) \le C(p) = O(p)$ and $\mathrm{POLY\text{-}SYS}_{2,2}(R_N) \in \mathrm{P}$ for **all** $p \ge 2, s \ge 1, N \ge 1$. Verified `180/180` exact matches (`max d_PC = 1`) 🟡. |
| **1B. Standalone Char-$2$ Degree-4 Artin–Schreier ($w^2 + t^r \tilde u(x) w + \tilde R(x) \equiv 0 \pmod{t^K}$)** | **100% PROVED UNCONDITIONALLY ✅** | **Thm. 2 ✅:** $d_{\mathrm{PC}} \le 5$ for all $K \ge 1, 0 \le r \le K, \tilde u \in R_K[x]_{\le 2}^\times, \deg \tilde R \le 4$ via bit-linear Frobenius shift $w \mapsto w + x^2 + x$ + immortal $t(x^{(k)})^2$ single-branch lock. Audited on `28` UNSAT lifts (`max d_PC = 2`) 🟡. |
| **2. Single Quartic Plane Curves ($r=2, s=1, D=4$, $p \in \{2, 3\}$)** | **BÉZOUT BREAKS AT $D = 4$ ✅; PC CEILING OPEN ❓** | Exhaustive scan of `32,768` $\mathbb{F}_2$-quartics (`5,000` all-singular) pinpoints **3** non-line-divisible $D = 4$ obstruction families absent at $D \le 3$: $|V_0|=4$ anisotropic norm (`1`), $|V_0|=3$ irreducible conic$^2$ (`4` over $\mathbb{F}_2$, plus $(x^2+y^2-1)^2$ over $\mathbb{F}_3$), and $|V_0|=3$ anisotropic triangle perturbation (`12`). Deep $N = 4$ UNSAT lifts exist (`max d_PC = 3`) 🟡. |

---

## 1. Part 1A — Complete Unconditional Closure of $\mathrm{POLY\text{-}SYS}_{2, D=2}(\mathbb{F}_p[t]/(t^N))$ for All $p \ge 2$ ✅

**Theorem 1 (Unconditional All-Prime, All-$s$, All-$N$ Bivariate Quadratic PC Ceiling ✅).**
For **every** prime $p \ge 2$, every $s \ge 1$, and every $N \ge 1$, there exists a constant $C(p) = O(p)$ independent of $s$ and $N$ such that every UNSAT bivariate quadratic system $\mathcal{F} = \{F_1, \dots, F_s\} \subseteq R_N[x, y]_{\le 2}$ over $R_N = \mathbb{F}_p[t]/(t^N)$ satisfies $d_{\mathrm{PC}}(\mathcal{F}) \le C(p)$. Consequently,
$$\mathrm{POLY\text{-}SYS}_{2, D=2}\big(\mathbb{F}_p[t]/(t^N)\big) \;\in\; \mathrm{P} \qquad (\forall p \ge 2,\; \forall s \ge 1,\; \forall N \ge 1).$$

*Proof.* Run 20 Theorem 2 unconditionally proves $d_{\mathrm{PC}}(\mathcal{F}) \le C(p)$ for all odd primes $p \ge 3$, and at $p = 2$ reduces arbitrary $s \ge 1$ (via bounded-Strahler $R_N$-HNF, $R_{23}$-elimination, caterpillar unit reduction, and $T_\alpha(M)$-partitioning) to a single residual leaf:
$$\tilde E^*(x, y) \;:\; \tilde L(x)\, y + \tilde Q(x) \equiv 0 \pmod{t^m}, \qquad E_1(x, y) \;:\; t^{v_a} u_a\, y^2 + (b_1 x + c_1)\, y + Q_1(x) \equiv 0 \pmod{t^N},$$
where $m = N - v \ge 1$, $\tilde L \in R_N[x]_{\le 1}^\times$ is a unit, $\deg \tilde Q, \deg Q_1 \le 2$, $u_a \in R_N^\times$ is a scalar unit, $\alpha := m + v_a < v$ (so $N - v_a = 2m + K$ with $K := v - \alpha \ge 1$), and $t^\alpha \mid M(x)$.

1. **Exact char-$2$ valuation transfer:** At $p = 2$, $2 a_1 \tilde Q \equiv 0$, so $M(x) = (b_1 x + c_1) \tilde L(x)$. Since $\tilde L \in R_N[x]^\times$ is a unit and $t^{m+v_a} \mid M(x)$, we have $b_1 x + c_1 = t^{m + v_a} \tilde B(x)$ ($\deg \tilde B \le 1$). Modulo $t^{v_a}$, $E_1$ collapses to univariate $Q_1(x) \equiv 0 \pmod{t^{v_a}}$; splitting $Q_1 \bmod t^{v_a}$ via Run 12 Thm. 3 ($\le 2$ leaves, $\mathrm{HS} \le 1$) makes $t^{v_a} \mid Q_1$. Dividing $E_1$ by $t^{v_a} u_a$ yields
   $$E''_1(x, y) \;:\quad y^2 + t^m \tilde B'(x)\, y + \tilde Q'_1(x) \;\equiv\; 0 \pmod{t^{2m+K}} \qquad (\deg \tilde B' \le 1,\; \deg \tilde Q'_1 \le 2).$$
2. **Degree-$\le 4$ Frobenius-squaring resultant derivation in $\mathbb{F}_2$-PC:** Define the univariate quartic
   $$R(x) \;:=\; \tilde L(x)^2 \tilde Q'_1(x) + \tilde Q(x)^2 + t^m \tilde B'(x) \tilde L(x) \tilde Q(x) \;\in\; R_{2m}[x]_{\le 4}.$$
   In $S[t]/(t^{2m})$ ($S = \mathbb{F}_2[\bar v]/(v_\ell^2 - v_\ell)$), write $\tilde L y + \tilde Q = \sum_{j=0}^{m-1} P_j t^j + t^m(\dots)$, where $P_0, \dots, P_{m-1}$ are the degree-$\le 2$ axioms of $\tilde E^* \equiv 0 \pmod{t^m}$. Because char $S = 2$ and $f^2 = f$ for every $f \in S$,
   $$(\tilde L y + \tilde Q)^2 \;\equiv\; \sum_{j=0}^{m-1} P_j^2 t^{2j} \;=\; \sum_{j=0}^{m-1} P_j t^{2j} \pmod{t^{2m}}$$
   is **already** an exact subset of the axioms of $\tilde E^*$ (zero extra PC degree!). Therefore, the polynomial identity
   $$R(x) \;=\; \tilde L(x)^2 E''_1(x, y) \;+\; (\tilde L(x) y + \tilde Q(x))^2 \;+\; t^m \tilde B'(x) \tilde L(x) (\tilde L(x) y + \tilde Q(x)) \pmod{t^{2m}}$$
   derives all $2m$ bit-level axioms of $R(x) \equiv 0 \pmod{t^{2m}}$ in $\mathbb{F}_2$-PC degree **$\le 4$** ($\deg(\tilde L^2 E''_1) \le 4$, $\deg(\tilde B' \tilde L \tilde E^*) \le 4$).
3. **Exact set-theoretic redundancy of $\tilde E^*$:** We claim $\{(x, y) \in R_{2m+K}^2 : \tilde E^* \equiv 0 \pmod{t^m} \land E''_1 \equiv 0 \pmod{t^{2m+K}}\}$ equals $\{(x, y) \in R_{2m+K}^2 : R(x) \equiv 0 \pmod{t^{2m}} \land E''_1 \equiv 0 \pmod{t^{2m+K}}\}$. Inclusion ($\subseteq$) is immediate from Step 2. Conversely, suppose $(x, y)$ satisfies $R(x) \equiv 0 \pmod{t^{2m}}$ and $E''_1(x, y) \equiv 0 \pmod{t^{2m+K}}$. Let $y^* \in R_{2m}$ be the unique solution to $\tilde L(x) y^* + \tilde Q(x) \equiv 0 \pmod{t^{2m}}$ ($\tilde L \in R_{2m}^\times$). Then $\tilde L(x)^2 E''_1(x, y^*) \equiv R(x) \equiv 0 \pmod{t^{2m}}$, so $E''_1(x, y^*) \equiv 0 \pmod{t^{2m}}$. Subtracting $E''_1(x, y) \equiv 0 \pmod{t^{2m}}$ gives $(y - y^*)^2 + t^m \tilde B'(x)(y - y^*) \equiv 0 \pmod{t^{2m}}$. Setting $d := v_t(y - y^*)$, if $d < m$ then $v_t((y - y^*)^2) = 2d < m + d \le v_t(t^m \tilde B'(y - y^*))$, contradicting $v_t(\text{LHS}) \ge 2m$. Hence $d \ge m$, so $\tilde E^*(x, y) \equiv \tilde E^*(x, y^*) \equiv 0 \pmod{t^m}$.
4. **Collapse to Run 14 Theorem 1:** Split $R(x) \equiv 0 \pmod{t^{2m}}$ via Run 12 Thm. 3 ($\le 4$ leaves, $\mathrm{HS} \le 2$). On each surviving leaf $x = a + t^e x'$, discard $\tilde E^*$ completely: by Step 3, the **single** bivariate quadratic $E''_1(a + t^e x', y) \equiv 0 \pmod{t^{2m+K}}$ is UNSAT (or univariate if $e \ge 2m+K$), whence Run 14 Theorem 1 (or Run 20 Thm. 1) refutes it in $\mathbb{F}_2$-PC degree **$\le 3$**. Summing the $O(1)$ bounded-Strahler overheads yields $d_{\mathrm{PC}}(\mathcal{F}) \le C(2)$ unconditionally. ∎

*Exact Finite Audit (Part 1A 🟡):* Across `180` adversarial char-$2$ pairs with non-constant unit $\tilde L(x) = 1 + t \lambda x$ and $v > N/2$: `180/180` exact equivalence matches (`86` SAT, `94` UNSAT including `4` deep mod $t^{2m}$), with `max d_PC = 1` across all `30` $N \le 4$ UNSAT pairs.

---

## 2. Part 1B — Standalone Characteristic-$2$ Degree-4 Artin–Schreier Ceiling ✅

Even **without** reducing back to $(E_1, \tilde E^*)$, the standalone Artin–Schreier family of Run 20 Theorem 2(b) obeys an explicit constant ceiling:

**Theorem 2 (Standalone Char-$2$ Degree-4 Artin–Schreier PC Ceiling ✅).**
Let $K \ge 1$, $0 \le r \le K$, $\tilde u(x) \in R_K[x]_{\le 2}^\times$, and $\tilde R(x) \in R_K[x]_{\le 4}$. If $E(x, w) := w^2 + t^r \tilde u(x) w + \tilde R(x) \equiv 0 \pmod{t^K}$ is UNSAT over $R_K = \mathbb{F}_2[t]/(t^K)$, then $d_{\mathrm{PC}}(E) \le 5$.

*Proof.* Every bit-level axiom of $E$ has degree $\le 4$. Base cases $K = 1$ and $r = 0$ (where $\partial_w E = \tilde u \in R_K^\times$ forces $\tilde R_0(0) = \tilde R_0(1) = 1$ by Hensel) refute at $d_{\mathrm{PC}} \le 2$. Assume $K \ge 2$ and $1 \le r \le K$.
1. **Hensel truncation:** If $K > 2r + 1$ ($r < K$), since $v_t(\partial_w E) = r$ identically, Hensel's Lemma lifts any mod-$t^{2r+1}$ root to mod $t^K$; discard axioms at $t^{\ge K'}$ where $K' := \min(K, 2r + 1)$.
2. **Bit-linear Frobenius shift (exact $d_{\mathrm{PC}}$-invariance):** Write $\tilde R_0(x_0) \equiv c_1 x_0 + c_0 \pmod{x_0^2+x_0}$ and shift $w \mapsto w + c_1 x + c_0$ (Run 14 Lemma 1) to get $\hat R_0(0) = \hat R_0(1) = 0$ with $\deg \hat R \le 4$. Since $E$ is UNSAT, Hensel on $\partial_x E(a, 0) = \hat R_0'(a)$ forces $\hat R_0'(0) = \hat R_0'(1) = 0$, hence $\hat R_0(x) = \epsilon_0 (x^2 + x)^2$ ($\epsilon_0 \in \{0, 1\}$). Crucially, in $S[t]/(t^{K'})$,
   $$x^2 + x \;=\; \sum_{j=0}^{K'-1} \big(x_j + \mathbf{1}_{2 \mid j}\, x_{j/2}\big)\, t^j$$
   is **purely $\mathbb{F}_2$-linear (degree $1$)** in $(x_0, \dots, x_{K'-1})$! Hence the involution $\Phi: w_j \mapsto w_j + \epsilon_0(x_j + \mathbf{1}_{2\mid j} x_{j/2}),\; x_j \mapsto x_j$ is an invertible $\mathbb{F}_2$-linear automorphism of $S$ preserving exact $d_{\mathrm{PC}}$ identically, transforming $E$ into $E^{(2)} = w^2 + t^r \tilde u(x) w + t \bar R_1(x) + t^2 \bar R_{\ge 2}(x)$ with $\deg \bar R_1, \deg \bar R_{\ge 2} \le 4$ (as $\deg(\tilde u(x^2+x)) \le 4$) and $t \mid \bar R$.
3. **Peeling $w_0 = 0$ & immortal $t(x^{(k)})^2$ single-branch lock:** Layer $t^0$ of $E^{(2)}$ is $w_0 = 0$; eliminating $w_0$ ($w = t w'$, peak degree $\le 4$) gives layer $t^1$: $\bar R_1(x_0) = 0$.
   - *$|V_1| = 0$:* UNSAT at $t^1$ ($d_{\mathrm{PC}} \le 4$).
   - *$|V_1| = 1$ ($V_1 = \{a\}$):* Eliminate $x_0 = a$ ($x = a + t x'$, peak degree $\le 4$); then $t^2 \mid E^{(2)}(a + t x', t w')$, reducing cleanly to $(K' - 2, r - 1)$ with zero branching!
   - *$|V_1| = 2$ ($\bar R_1(0) = \bar R_1(1) = 0$):* If $\bar R_1'(a) = 1$, then $t^{-2} E^{(2)}(a + t x', t w') \equiv (w')^2 + \mathbf{1}_{r=1} w' + x' + \bar R_2(a) \pmod t$ has smooth root $(x'_0, w'_0) = (\bar R_2(a), 0)$ ($\partial_{x'} = 1$), lifting by Hensel to SAT. Hence $\bar R_1'(0) = \bar R_1'(1) = 0 \implies \bar R_1(x) = \epsilon_1 (x^2 + x)^2$. If $\epsilon_1 = 0$, $t^2 \mid E^{(2)}(x, t w')$ directly, reducing to $(K' - 2, r - 1)$ with zero branching.
   - *If $\epsilon_1 = 1$:* Branch **once** on $x_0 \in \{0, 1\}$ (adding $+1$ to PC degree). For each $a \in \{0, 1\}$, set $x = a + t x'$; then $t(x^2+x)^2 = t^3 (x')^2 + t^5 (x')^4$, so dividing by $t^2$ yields $H_a(x', w') = (w')^2 + t^{r-1} \tilde u(a+tx') w' + t(x')^2 + t^3(x')^4 + \bar R_{\ge 2}(a+tx') \equiv 0 \pmod{t^{K'-2}}$. By induction on step $k \ge 1$ ($x = a_0 + a_1 t + \dots + t^k x^{(k)}$), dividing $t(x^2+x)^2$ by $t^{2k}$ contributes an **immortal** $t \cdot (x^{(k)})^2$ at layer $t^1$, whereas every term of $\bar R_{\ge 2}$ and $t^{r-k} c_0 \tilde u$ has $t$-valuation $\ge 2$ on $(x^{(k)})^2$ (and $t$-valuation $\ge 3$ on $(x^{(k)})^3, (x^{(k)})^4$). Thus the $t^1$-layer after constant $w^{(k)}$-shift is always $(x^{(k)}_0)^2 + \beta x^{(k)}_0 + \gamma = 0$: if $\beta = 1$, it is either UNSAT ($\gamma = 1$) or Hensel-smooth SAT ($\gamma = 0$); if $\beta = 0$, it has the **unique** root $x^{(k)}_0 = \gamma$ (zero further branching!). Hence the entire recursion uses **at most 1 binary split** ($\mathrm{HS} \le 1$), giving $d_{\mathrm{PC}}(E) \le 4 + 1 = 5$. ∎

*Exact Finite Audit (Part 1B 🟡):* Across `27` UNSAT $K \le 4$ Artin–Schreier instances (including $\epsilon_0 = 1$, $\epsilon_1 = 1$, $\epsilon_0 = \epsilon_1 = 1$) plus `1` $K = 5$ UNSAT instance: **`max d_PC = 2`** (`{1:1, 2:26}`).

---

## 3. Part 2 — Quartic Plane-Curve Audit ($r = 2, s = 1, D = 4$): Where Bézout Rigidity Breaks ✅ / 🟡 / ❓

Exhaustive scan of all $2^{15} = 32{,}768$ quartic bases $F_0 \in \mathbb{F}_2[x_0, y_0]_{\le 4}$ finds **`5,000` all-singular bases** 🟡:

| $|V_0|$ | Total All-Singular | `sq=0, ldiv=0` | `sq=0, ldiv=1` | `sq=1, ldiv=0` | `sq=1, ldiv=1` | Structural Verdict vs. $D = 3$ (Run 20 Thm. 1) |
|---:|---:|---:|---:|---:|---:|---|
| `0` | `2,048` | `2,044` | `0` | `4` | `0` | UNSAT at $t^0$ ($d_{\mathrm{PC}} \le 3$) ✅ |
| `1` | `2,048` | `2,032` | `0` | `16` | `0` | Unique root blowup $N \to N - 1$ ✅ |
| `2` | `768` | `372` | `372` | `12` | `12` | $L = 0$ derivable, but $L \nmid F_0$ (`384` bases leave $(y^2+y)^2$ on $L$) ✅ |
| `3` | `128` | **`12`** | `100` | **`4`** | `12` | **NEW OBSTRUCTIONS:** `4` conic$^2$ + `12` anisotropic irred. quartics ✅ |
| `4` | `8` | **`1`** | `3` | `0` | `4` | **NEW OBSTRUCTION:** $3$-dim space $\operatorname{span}\{A^2, B^2, AB\}$ (`1` norm form) ✅ |

**Exact Separation from $D \le 3$ (3 Genuinely New $D = 4$ Families ✅ / 🟡):**
1. **$|V_0| = 4$ Anisotropic Norm Space (`8` bases vs. `1` at $D = 3$):** Writing $A := x^2 + x, B := y^2 + y$, all `8` all-singular bases vanishing on $\mathbb{F}_2^2$ form $\operatorname{span}_{\mathbb{F}_2}\{A^2, B^2, AB\}$. The unique irreducible non-square base $F_0 = A^2 + AB + B^2 \equiv t^2(x_1^2 + x_1 y_1 + y_1^2) \pmod{t^3}$ never constrains $(x_0, y_0)$ and produces deep UNSAT lifts (e.g. $A^2 + AB + B^2 + t^3 \equiv 0 \pmod{t^4}$, exact `d_PC = 2` 🟡).
2. **Irreducible Smooth-Conic Squares ($p = 2$ and $p = 3$):** Over $\mathbb{F}_2$, the `4` $|V_0| = 3$, `sq=1, ldiv=0` bases are $\mathrm{AGL}_2(\mathbb{F}_2)$-conjugates of $G^2 = (x^2 + xy + y^2 + 1)^2$ (non-line-divisible, non-bit-linear because of $xy$); $G^2 + t^2 G + t^3 \equiv 0 \pmod{t^4}$ is deep UNSAT (`d_PC = 2` 🟡). Over $\mathbb{F}_3$, $F = (x^2 + y^2 - 1)^2 + t^3 \equiv 0 \pmod{t^4}$ is deep UNSAT over its `4` smooth-free conic roots $(\pm 1, 0), (0, \pm 1)$ (non-line-divisible, non-linear 🟡).
3. **$|V_0| = 3$ Anisotropic Triangle Perturbations (`12` bases over $\mathbb{F}_2$):** $F_0 = A^2 + B^2 + xy(x+y+1)$ has node blowup at $(0, 0)$ equal to $t^2(x'^2 + x'y' + y'^2)$ — **anisotropic with zero smooth roots**, directly refuting Run 20's $N \ge 3$ triangle smoothness lemma at $D = 4$ ❌! Its deep lift $A^2 + B^2 + xy(x+y+1) + t(x^2+y^2) + t^3 \equiv 0 \pmod{t^4}$ is UNSAT with exact `d_PC = 3` 🟡.

**Open Frontier ($D = 4$ ❓):** Every tested deep $D = 4$ UNSAT lift still obeys $d_{\mathrm{PC}} \le 3$, but proving an unconditional constant PC ceiling for quartic plane curves requires handling non-linear smooth-conic squares $G^2$ (via coordinate-ring lifting along $G = 0$) and the $3$-node/anisotropic $\mathbb{F}_2$-quartics — cleanly separating $D = 4$ from the Bézout-rigid $D \le 3$ regime.
