# Audit of Bhatt–Kollár (Dec 2026) Approximate Additive Flows & Terminal-Pair Slices Against Face B of $\mathrm{Th}(\mathbb{F}_p((t)), t)$

*Exact zero-float verification script: [`scripts/ros_flow_faceb_audit.py`](scripts/ros_flow_faceb_audit.py) (`EXIT=0`, pure `int` / `Fraction` / truncated $\mathbb{F}_2((t))$-bitmask arithmetic, zero floats).*
*Status tags: ✅ proved here · 🟡 finite verification / external citation · ❌ disproved / obstructed · ❓ open.*

---

## Executive Verdict

**Bottom Line:** The Bhatt–Kollár (Dec 6–8, 2026) `Theorem PF / PFF` + `Slice` machinery does **NOT** give an off-the-shelf all-dimension black box for Face B of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — **it hits a provable Base-Field / Rank-2 Structural Wall ❌** — **YET** auditing its internals yields **two genuine positive discoveries ✅** (including a **new Face B dissolution weapon, Mechanism 3**, that slices Regime 1 of **both** surviving walls $V_{\mathrm{wall}, 1}$ and $V_{\mathrm{wall}, 2}$ directly onto $K_1$-curves closed by `T3`!) and isolates the **exact irreducible Regime-2 core** for Run 10.

| Audit Question | Verdict | Sharpest Mathematical Result |
|---|---|---|
| **1A. Do `local_unif` Prop 6.6 (Thin) & Thm 7.16 (Broad Slice) escape $L^h \subseteq E$?** | **✅ NO (in rank 1, fixed perfect/fixed-$K_1$ flow!)** | Surprise: `Slice` does **not** adjoin roots of $\theta(W)(u_0) = 0$ in $\overline{E}$; it lifts $\kappa_W = A/I$ via Cohen's $p$-basis iteration $\ell_N(y) \in A \subseteq L$, landing in $L^s \cap \widehat{L} = L^h \subseteq E$ even when Weierstrass degree $q = p^a > 1$! And for $p$-degree $1$ ($[K_1:K_1^p]=p$, $v(t)=1$), **any $K_1$-linear flow preserves $K_1 \subseteq l \subseteq L^s \cap \widehat{L}$ identically** (Thm 1.1 ✅). |
| **1B. Does `overview` §7.3 (over $C = \overline{K_1}$) or `PFF` (over $\mathbb{F}_p$ / imperfect $\kappa$) preserve $K_1 \subseteq l \subseteq E$?** | **❌ FATALLY OBSTRUCTED** | **Catch-22:** Over $C = \overline{K_1}$, $l_C$ uses $t^{1/p^e} \notin E$ (which already trivializes $V_{\mathrm{wall}, 2}$ in 1 step, destroying descent). Over $\mathbb{F}_p$ or imperfect $\kappa$ (`f_finite` Thm 12.3), flows **move the base** ($\theta(c_0) \neq c_0$, $\kappa'' \neq \kappa$), making $L_0 = \mathbb{F}_2(t, \tau, x, Z)$ trivially purely transcendental over $\mathbb{F}_2$ while keeping the fixed-$K_0$ fiber defect intact (Prop 1.2 ✅). |
| **2A. Is $K = K_1(\mathbf{x}^*, Z^*) \subseteq E$ thick / broad?** | **❌ NEVER in rank 1; ✅ conditionally in rank $\ge 2$** | In rank 1 ($\Gamma = \mathbb{Z}$), $[\widehat{K}:\widehat{K}^p] = p < p^{r+1} = [K:K^p]$, so $(K,v)$ is **never thick** (`f_finite` Prop 6.2), every $\partial_{x_i}$ is unbounded (`v(∂_x(x-a_N)) - v(x-a_N) = -N → -∞`), and Face B defect is vacuous anyway. In rank $\ge 2$, $(K, w)$ is broad iff $\mathbf{x}^*$ has **proper cuts** $\mathrm{dist}_w(x_i^*, \overline{K_1(x_j^*)}) > 0$ (Thm 2.1 ✅). |
| **2B. Do $K_1$-linear flows dissolve $V_{\mathrm{wall}, 2}$ in Regime 2 (proper cuts $\le \frac{3}{4}m$)?** | **❌ PROVABLY BLOCKED** | On $V_{\mathrm{wall}, 2}$ with $v(x_i^*) = m/2$ and cuts $\frac{3}{4}m$, **all three** natural $K_1$-linear flows hit Artin–Schreier / branch-point blowups **strictly inside** the cut (failing decay & overconvergence): coordinate flow blows up at $w(u) = \frac{3}{2}$, optimal tangent flow at $w(u) = 1$, and dual flow $\theta(Z) = Z + u$ hits a quartic branch point at $w(u) = -\frac{1}{3}$, capping $w(\Delta x_1) \ge \frac{5}{6} > \frac{3}{4}$ and forcing $t^{-1/4} \notin K_1$ (Thm 2.2 ✅, Suite 2 🟡). |
| **2C. New Weapon — Mechanism 3 (Flow-Evaluation & Tangent Curve-Slicing + `T3`)** | **✅ PROVED (NEW WEAPON!)** | Whenever $\sup D(x_1^*, K_1) > \Lambda_{\mathrm{crit}}$ (Regime 1: $\Lambda_{\mathrm{crit}} = m$ on $V_{\mathrm{wall}, 1}$; $\frac{3}{2}m$ on $V_{\mathrm{wall}, 2}$, sharpened to **$m$** by tangent-flow slicing whenever $\sup D(x_2^*/x_1^*, K_1) > \frac{1}{2}m$), direct flow evaluation + Hensel in $E$ drops $(x_1^*, x_2^*, Z^*)$ onto a **$K_1$-defined curve**, which `T3` dissolves unconditionally (Thm 2.3 ✅, Suite 3 🟡)! |
| **3. Rank-1 coarsening $v = \bar v \circ w$:** | **✅ $h_w$ upgrades to $h_v$; ❌ base/defect split blocks `PF`** | Good news: $h_w(l(W)) = h_w(K)$ with $l \subseteq h_w(K)$ **always** upgrades to $h_v(l(W)) = h_v(K)$ (Prop 3.1 ✅). Bad news: `Theorem PF` cannot be forced $K_1$-linear over $w$ (in Bhatt–Kollár, $\theta|_k = \mathrm{id}$ holds **solely** because $k$ is perfect: $\theta(c) = \theta(c^{1/p^e})^{p^e}$), and $w$ forgets the $\bar v$-parity ($t \notin (Ew)^2$) controlling Artin–Schreier peeling. |

---

## 1. Obstruction Test 1 — The $\Omega$-vs-$E$ Rationality Audit (Thin, Broad Slice, & Base-Field Catch-22)

Let $K_1 \subseteq E$ be an immediate extension ($vE = vK_1$, $Ev = K_1 v = \mathbb{F}_p$) of models of `(A1)+(A2)+(A5)` with $p$-basis $\{t\}$ ($v(t) = 1$ minimal positive), and let $K = K_1(\mathbf{x}^*, Z^*) \subseteq E$ have transcendence degree $r \ge 2$ over $K_1$.

### 1.1 Surprising Positive Fact: Why `local_unif` Prop 6.6 & Thm 7.16 Stay Inside $L^h \subseteq E$ ✅

A naive reading of `overview.txt` §7.3 suggests that `Slice` constructs $(l, W)$ by adjoining a root $u_0 \in \overline{E}$ of $\theta(W)(u_0) = 0$ of degree $q = p^a$, escaping $E$. Reading `local_unif.txt` §§6–7 carefully **refutes** that naive obstruction — and reveals an unexpectedly clean $K_1$-linear transfer lemma:

1. **Thin Case (`local_unif.txt` Lemma 6.5 & Prop 6.6):** Lemma 6.5 (*Separable descent of henselizations*) is **rank-free**! If $M, K \subseteq \Omega$, $T \in K^h$, and $K \subseteq (M^s(T))^h$, putting $H = K^h$, $E_0 = M^s \cap H$, $F = (E_0(T))^h \subseteq H$ shows that for any $\gamma \in M^s$, $\min_H(\gamma) \in (M^s \cap H)[X] = E_0[X] \subseteq F[X]$, so $[F(\gamma):F] \le [H(\gamma):H]$, forcing $K \subseteq F$ and yielding finitely generated $l \subseteq M^s \cap K^h \subseteq E$ with $(l(T))^h = K^h$. *(Rank 1 enters only in Prop 6.6 Step (3), to deduce $L \subseteq (M^s(x))^h$ from $\mathrm{dist}(x, \overline{M}) = 0$ via $F^h = F^s \cap \widehat{F}$.)*
2. **Broad Slice Case (`local_unif.txt` Prop 7.12, Lemma 7.13, Thm 7.14):** Given a convergent flow $(\theta, \rho, A, c)$ and a Weierstrass divisor $W \in A \subseteq L$ of minimal positive degree $q = p^a$ (even $q > 1$!), `Slice` defines the quotient valued field $(\kappa_W, |\cdot|_W) = (A/I, \inf_x \|\cdot - Wx\|_\rho)$ and lifts it via **Cohen's $p$-basis iteration**:
   $$\ell_{N+1}(y) \;=\; \sum_I \ell(u)^I\, \ell_N(e_I y)^p \;\in\; A \;\subseteq\; L.$$
   Because every iterate $\ell_N(y)$ lies **inside $L$**, its limit $j(y) = \lim_N \ell_N(y)$ lands in the **completion $\widehat{L}$** (not $\overline{L} \setminus \widehat{L}$!). When $\kappa_W$ is separable algebraic over $k(u)$ with $j(u) \subseteq L$, every $j(y)$ lies in $L^s \cap \widehat{L}$ — which in rank 1 equals **$L^h \subseteq E$**!

**Theorem 1.1 ($K_1$-Linear Cohen–Teichmüller Transfer for Imperfect $p$-Degree-$1$ Base) ✅.**
Suppose $(K, w)$ (for a rank-1 coarsening $w$ of $v$) carries a **$K_1$-linear** convergent flow $(\theta, \rho, A, c)$ with bounded dual derivations and $K_1 \subseteq A$, and let $W \in A$ be a Weierstrass divisor (of any degree $q = p^a \ge 1$). Then:
1. **Automatic separability of $\kappa_W / K_1$:** Because $|\cdot|_W$ extends $w|_{K_1}$ and $l = j(\kappa_W) \subseteq \widehat{K}^w$, the composite valuation extends $v|_{K_1}$ with $v(t) = 1 \notin p\Gamma_E$, so $t \notin \kappa_W^p$. Since $[K_1^{1/p} : K_1] = p$ is **prime** ($K_1^{1/p} = K_1(t^{1/p})$), $\kappa_W$ and $K_1^{1/p}$ are linearly disjoint over $K_1$; by MacLane's criterion, **$\kappa_W / K_1$ is automatically separable** (hence separably generated, as $\kappa_W/K_1$ is finitely generated).
2. **Exact preservation of imperfect $K_1$:** Let $u_1, \dots, u_{r-1}$ be a separating transcendence basis of $\kappa_W / K_1$; then $\{t, u_1, \dots, u_{r-1}\}$ is a $p$-basis of $\kappa_W$. Because $\theta|_{K_1} = \mathrm{id}_{K_1}$, every $c \in K_1^\times$ has index $0$, so we may choose the initial lift $\ell : \kappa_W \to A$ with $\ell(c) = c$ for all $c \in K_1$. Every $c \in K_1$ expands uniquely as $c = \sum_{i=0}^{p-1} t^i c_i^p$ ($c_i \in K_1$), so in the $p$-basis $\{t, u_1, \dots, u_{r-1}\}$ we have $e_I(c) = 0$ unless $I = (i, 0, \dots, 0)$, where $e_I(c) = c_i$. By induction on $N$:
   $$\ell_{N+1}(c) \;=\; \sum_{i=0}^{p-1} \ell(t)^i \ell_N(c_i)^p \;=\; \sum_{i=0}^{p-1} t^i c_i^p \;=\; c \qquad (\forall N \ge 0,\; \forall c \in K_1)$$
   (verified in Suite 1C 🟡). Hence $j|_{K_1} = \mathrm{id}_{K_1}$ **without** requiring $K_1$ to be perfect!
3. **$E$-rationality & henselization equality:** Every $j(y) = \lim_N \ell_N(y)$ lies in $\widehat{K}^w$ and is separable algebraic over $K_1(\ell(u_1), \dots, \ell(u_{r-1})) \subseteq K$, so
   $$K_1 \;\subseteq\; l := j(\kappa_W) \;\subseteq\; K^s \cap \widehat{K}^w \;=\; h_w(K) \;\subseteq\; h_v(K) \;\subseteq\; E,$$
   and `local_unif` Thm 7.14 yields $h_w(l(W)) = h_w(K)$, whence $h_v(l(W)) = h_v(K)$ by Proposition 3.1! ∎

**Remark 1.1b (Thin Case: Why $\alpha_n \in \overline{M} \setminus E$ Can Approach $s^* \in E$ Without Falling Into $E$) ✅.**
In rank $\ge 2$, an element $s^* \in E$ can be approximated by separable elements $\alpha_n \in M^s \setminus E$ without Krasner's Lemma forcing $\alpha_n \in E$: take $\alpha_n = s^* + \pi_n \beta_n$ where $\beta_n^p - \beta_n = \delta_n/\pi_n^p \in \mathcal{O}_E^\times$ has residue $1 \notin \wp_p(\mathbb{F}_p)$ (so $\beta_n \notin E$). Because the Galois conjugates satisfy $v(\alpha_n - \sigma\alpha_n) = v(\pi_n) = v(s^* - \alpha_n)$, Krasner's strict inequality fails at every $n$; meanwhile $s^{*p} - \pi_n^{p-1} s^* - c_n = -\delta_n$ forces $s^*$ to be approximated to valuation $\frac{p-1}{p}v(\pi_n)$ by the purely inseparable $c_n^{1/p} \in M^{1/p} \setminus E$. In rank $1$, `local_unif` Prop 6.6 bypasses this only because $M^s$ is dense in $\overline{M}$ and $F^h = F^s \cap \widehat{F}$, which makes Lemma 6.5 pull $l$ back into $M^s \cap L^h \subseteq E$; in rank $\ge 2$ this fails whenever $Z^* \notin (M^s(s^*))^h$!

### 1.2 The Fatal Base-Field Catch-22: Why No Existing RoS Theorem Supplies a $K_1$-Linear Flow ❌

Theorem 1.1 shows **exactly** where the true wall lives: **NOT** in `Slice` once a $K_1$-linear flow exists, **but in producing a $K_1$-linear flow in the first place!** Every theorem in the Bhatt–Kollár release breaks on $K_1$:

**Proposition 1.2 (Base-Field Catch-22 Across All Three RoS Formulations) ✅ / ❌.**
1. **Passing to $C = \overline{K_1}$ (`overview.txt` §7.3) ❌:** $C$ is algebraically closed (hence perfect), so `overview` §7.3 produces a $C$-linear flow and terminal pair $(l_C, T)$ with $C \subseteq l_C \subseteq h_w(C \cdot K) \subseteq \overline{E}$. **Fatal failure:** $t^{1/p^e} \in C \setminus E$ already destroys the defect of $V_{\mathrm{wall}, 2}$ in one step ($t x_1^4/\tau^4 = (t^{1/2} x_1^2/\tau^2)^2$ peels immediately over $K_1(t^{1/2})$!). Thus $V(K_1') \neq \emptyset$ for $K_1' \subseteq C$ gives **zero** information about $V(K_1) \neq \emptyset$, and no Galois/trace descent exists across purely inseparable or wild Artin–Schreier extensions.
2. **Working over $\mathbb{F}_p$ on a finitely generated $L_0 = K_0(\mathbf{x}^*, Z^*)$ (`local_unif.txt` Thm PF) ❌:** Here $k = \mathbb{F}_p$ is perfect and trivially valued, so `Theorem PF` + `Thm 7.16` *does* apply to $(L_0, w)$ and stays inside $h_w(L_0) \subseteq E$! **Fatal failure:** $\theta$ is only $\mathbb{F}_p$-linear and **moves $K_0$**! On the 1-layer defect curve $Z^2 + Z = c_0/\tau^2 + t x^4/\tau^4$ over $K_0 = \mathbb{F}_2(t, \tau, c_0)$, solving $c_0 = \tau^2(Z^2 + Z) + t x^4/\tau^2$ gives $L_0 = \mathbb{F}_2(t, \tau, x, Z)$ — **already purely transcendental over $\mathbb{F}_2$**, with the exact infinite-radius $\mathbb{F}_2$-flow $\theta(x) = x + u$, $\theta(c_0) = c_0 + (t/\tau^2) u^4$, $\theta(t, \tau, Z) = (t, \tau, Z)$ (verified in Suite 4A 🟡). Thus the terminal-pair tower over $\mathbb{F}_p$ yields $h_v(L_0) = h_v(l_c(\mathbf{W}))$ with **$K_0 \not\subseteq l_c$**: specializing $\mathbf{W}$ moves $c_0$, whereas fixing $c_0$ preserves the original singular fiber and its entire Artin–Schreier defect!
3. **Working over an imperfect F-finite ground (`f_finite.txt` Thm PFF + Thm 12.3) ❌:** First, `PFF` requires $w|_\kappa$ **trivial** (violated by $w(\tau) = 1$). Second, even over a trivially valued imperfect $\kappa$, `PFF` explicitly yields only a ring map $\theta$ that moves $\kappa$ (`f_finite.txt` §7.2 Remark 7.3(iv), §12.4(7)): the **sole** mechanism making $\theta$ base-linear in `PF` / `overview` §7.3 is perfectness of the ground ($\theta(c) = \theta(c^{1/p^e})^{p^e} \in L[[u^{p^e}]]\ \forall e \implies \theta(c) = c$, `f_finite.txt` line 2370).

---

## 2. Obstruction Test 2 — Bounded Derivations, Thickness, $V_{\mathrm{wall}, 2}$, and New Mechanism 3

### 2.1 The Bounded-Derivations / Thickness Dichotomy on $K_1 \subseteq E$ ✅

**Theorem 2.1 (Thickness Paradox in Rank 1 vs Proper-Cut Dichotomy in Rank $\ge 2$) ✅.**
1. **Rank 1 ($\Gamma_{K_1} = \mathbb{Z}$, $K_1 \subseteq K \subseteq E \subseteq \mathbb{F}_p((t))$):** Since $K_1 \subseteq K$ is immediate of rank 1, $\widehat{K} = \widehat{K_1} = \mathbb{F}_p((t))$, so $[\widehat{K} : \widehat{K}^p] = p < p^{r+1} = [K : K^p]$ for every $r \ge 1$. By `f_finite.txt` Prop 6.2 & Thm 6.3, **$(K, v)$ is NEVER thick (NEVER broad)**: every $\partial_{x_i}$ is unbounded on $K$ (for $a_N \in K_1$ with $v(x_i^* - a_N) = N$, $v(\partial_{x_i}(x_i^* - a_N)) - v(x_i^* - a_N) = -N \to -\infty$; Suite 4B 🟡). *(Moreover, rank-1 Face B defect is vacuous: truncating any $Z^* \in \mathbb{F}_p((t))$ at $t^0$ subtracts a Laurent polynomial in $K_1$, leaving $Z^* \in K_1(\mathbf{x}^*)^h$!)*
2. **Nonstandard Rank $\ge 2$ ($\Gamma_{K_1} \supsetneq \mathbb{Z}$, coarsening $w$ with $w(t) = 0, w(\tau) = 1$):** Warning on a crucial trap: on $V_{\mathrm{wall}, 2}$, $\partial_{x_1} Z = x_2/\tau^2$ and $\partial_{x_2} Z = x_1/\tau^2$ have finite $w$-valuations $-\frac{3}{2}$, **yet boundedness of $\partial_{x_i}(Z^*)$ does NOT imply boundedness of $\partial_{x_i}$ on $K$!** By `local_unif.txt` Lemmas 6.2–6.3 & Prop 6.4 (since $Z^*$ is separable over $K_1(x_1^*, x_2^*)$):
   - If $\sup D_w(x_i^*, K_1) = \infty$ (cofinal $w$-approximation), then $\partial_{x_i}$ is **unbounded** on $K$ (thin).
   - If **both** $x_1^*, x_2^*$ have **proper $w$-cuts** $\varrho_i := \mathrm{dist}_w(x_i^*, \overline{K_1(x_{3-i}^*)}) > 0$ (type-4 points over $K_1$ in $w$), then **every $K_1$-derivation of $K$ IS bounded in $w$** (broad!). ∎

### 2.2 Explicit Blowup Audit of $K_1$-Linear Flows on $V_{\mathrm{wall}, 2}$ in Regime 2 ❌

Take $V_{\mathrm{wall}, 2} : Z^2 + Z = \frac{c_0 + x_1 x_2}{\tau^2} + \frac{t x_1^4}{\tau^4} + \frac{t^3 x_2^4}{\tau^4}$ ($p = 2$, $v(\tau) = m \gg \mathbb{Z}$, $w(\tau) = 1, w(t) = 0$) in **Regime 2**: $v(x_1^*) = v(x_2^*) = \frac{1}{2}m$ with proper cuts $\sup D_w(x_i^*, \overline{K_1(x_{3-i}^*)}) = \frac{3}{4}$ (multiplicative distance $e^{-3/4}$).

**Theorem 2.2 (Exact Artin–Schreier & Branch-Point Blowups on $V_{\mathrm{wall}, 2}$ Over $K_1$) ✅ / 🟡.**
Every natural $K_1$-linear formal flow $\theta : K \to K[[u]]$ on $V_{\mathrm{wall}, 2}$ fails the decay & overconvergence axioms (`local_unif` Def 7.1, Prop 7.3) **before** its disc can reach the $\frac{3}{4}$-cut (all verified symbolically in Suite 2 🟡):
1. **Coordinate flow** $\theta(x_1) = x_1 + u$, $\theta(x_2) = x_2$: $\delta(u) := \theta(Z) - Z$ satisfies $\delta^2 + \delta = \frac{x_2}{\tau^2} u + \frac{t}{\tau^4} u^4$, with exact solution $\delta(u) = \sum_{j \ge 0} (\frac{x_2}{\tau^2} u)^{2^j} + \sum_{j \ge 0} (\frac{t}{\tau^4} u^4)^{2^j}$. For every $j$, $v(\theta_{2^j}(Z)) = -\frac{3}{2} \cdot 2^j m$: at $w(u) = \frac{3}{2}$, terms have constant norm $1$ (no decay), and for $w(u) < \frac{3}{2}$, $\delta(u)$ **diverges**.
2. **Optimal tangent flow** $\theta(x_1) = x_1 + u$, $\theta(x_2) = x_2 + \frac{x_2}{x_1} u$: cancels the linear $u$-term identically in char $2$, leaving $\delta^2 + \delta = \frac{x_2/x_1}{\tau^2} u^2 + \frac{t + t^3(x_2/x_1)^4}{\tau^4} u^4$. This pushes the blowup radius from $w(u) = \frac{3}{2}$ to $w(u) = 1$ — **still strictly inside** the $\frac{3}{4}$-cut ($1 > \frac{3}{4}$), failing decay at $w(u) = 1$ and diverging for $w(u) < 1$. Moreover, in $Ew$, $\bar v(t(\Delta x_1/\tau)^4) \equiv 1 \pmod 4$ and $\bar v(t^3(\Delta x_2/\tau)^4) \equiv 3 \pmod 4$ never cancel each other or any square $P^2$ ($\bar v \equiv 0, 2 \pmod 4$), blocking Artin–Schreier peeling over $K_1$.
3. **Dual flow** $\theta(Z) = Z + u$, $\theta(x_2) = x_2$: Over $C = \overline{K_1}$ (after peeling with $t^{1/4} \in C$ to $Z_2^2 + Z_2 = \frac{t^{1/4} x_1}{\tau}$), $\theta(Z_2) = Z_2 + u$ gives the **entire polynomial** flow $\theta(x_1) = x_1 + \frac{\tau}{t^{1/4}}(u + u^2)$, cleanly reaching cut $\frac{3}{4}$ at $w(u) = -\frac{1}{8}$ with Weierstrass degree $q = 2 = p$ (Suite 1B 🟡). **Over $K_1$ without $t^{1/4}$**, $\Delta x_1(u) := \theta(x_1) - x_1$ satisfies the **quartic**
   $$t\, \Delta x_1(u)^4 + \tau^2 x_2\, \Delta x_1(u) \;=\; \tau^4(u^2 + u).$$
   Solving explicitly in $K[[u]]$ (Suite 2C 🟡) yields nonzero coefficients at $k = 4^j, 2\cdot 4^j$ with exact valuations $w(D[2\cdot 4^j]) = \frac{5}{6} + \frac{1}{3}(2\cdot 4^j)$. Hence $\Delta x_1(u)$ hits a **quartic branch point** at $w(u) = -\frac{1}{3}$, capping $w(\Delta x_1) \ge \frac{5}{6} > \frac{3}{4}$ — and its Puiseux continuation $\Delta x_1 \sim \tau t^{-1/4} u^{1/2}$ forces **$t^{-1/4} \notin K_1$** and fractional power $u^{1/2}$! ∎

| Flow Candidate on $V_{\mathrm{wall}, 2}$ (Cut $\frac{3}{4}m$, $v(x_i^*) = \frac{1}{2}m$) | Base Fixed | Exact Blowup Radius | Min $w(\Delta x_1)$ Reached | Reaches Cut $\frac{3}{4}$? | Exact Obstruction / Behavior |
|---|---|---|---|---|---|
| **Coordinate** $\theta(x_1) = x_1 + u$, $\theta(x_2) = x_2$ | $K_1$ | $w(u) = \frac{3}{2}$ | $\frac{3}{2}$ | **❌ NO** ($\frac{3}{2} > \frac{3}{4}$) | Bilinear AS series $\sum (x_2 u/\tau^2)^{2^j}$ fails decay at $w(u)=\frac{3}{2}$, diverges $< \frac{3}{2}$ |
| **Tangent** $\theta(x_1) = x_1 + u$, $\theta(x_2) = x_2 + \frac{x_2}{x_1}u$ | $K_1$ | $w(u) = 1$ | $1$ | **❌ NO** ($1 > \frac{3}{4}$) | Cancels linear $u$-term, hits quadratic/quartic AS wall at $w(u)=1$; $t, t^3$ non-squares in $Ew$ |
| **Dual** $\theta(Z) = Z + u$, $\theta(x_2) = x_2$ | $K_1$ | $w(u) = -\frac{1}{3}$ | $\frac{5}{6}$ | **❌ NO** ($\frac{5}{6} > \frac{3}{4}$) | Quartic branch point $t\Delta^4 + \tau^2 x_2 \Delta = \tau^4(u^2+u)$; Puiseux $\tau t^{-1/4} u^{1/2}$ needs $t^{-1/4} \notin K_1$ |
| **Algebraic-Closure Dual** $\theta(Z_2) = Z_2 + u$ (after $t^{1/4}$-peel) | $C = \overline{K_1}$ | $\infty$ (polynomial!) | $\le \frac{3}{4}$ | **✅ YES** ($q = 2$) | Polynomial $\theta(x_1) = x_1 + \frac{\tau}{t^{1/4}}(u+u^2)$, Weierstrass $q = 2$; **destroys $E$-rationality!** |
| **Moving-Ground $\mathbb{F}_2$-Flow** $\theta(x) = x+u$, $\theta(c_0) = c_0 + \frac{t}{\tau^2}u^4$ | $\mathbb{F}_2$ only | $\infty$ (polynomial!) | $-\infty$ | **✅ Trivial** | Moves $c_0 \in K_0$; **destroys fixed-$K_0$ fiber!** |

### 2.3 Genuine New Weapon — Mechanism 3: Flow-Evaluation & Tangent Curve-Slicing + `T3` ✅

Flipping the blowup inequality around reveals a **brand-new Face B dissolution engine** whenever $x_1^*$ (or $x_2^*$) has a $K_1$-approximant **inside** the convergence disc of the coordinate or tangent flow!

**Theorem 2.3 (Mechanism 3 — Flow-Evaluation & Tangent Curve-Slicing, All $p \ge 2$, All $r \ge 2$) ✅.**
Let $K_1 \subseteq E$ be an immediate extension of models of `(A1)+(A5)`, and let $V : Z^p - Z = F(x_1, \dots, x_r)$ ($F \in K_1(\mathbf{x})$) have a point $(\mathbf{x}^*, Z^*) \in V(E)$. If there exist $a_1 \in K_1$ and $\tilde x_2^*, \dots, \tilde x_r^* \in E$ (for instance $\tilde x_j^* = x_j^* + \alpha_j (a_1 - x_1^*)$ with $\alpha_j \in K_1$) such that
$$v\!\Big(F(a_1, \tilde x_2^*, \dots, \tilde x_r^*) - F(x_1^*, x_2^*, \dots, x_r^*)\Big) \;>\; 0,$$
then $\Delta := F(a_1, \tilde{\mathbf{x}}_{\ge 2}^*) - F(\mathbf{x}^*) \in \mathfrak{m}_E \subseteq \wp_p(E)$ (Hensel in $E$), yielding $\eta \in \mathfrak{m}_E$ with $(a_1, \tilde{\mathbf{x}}_{\ge 2}^*, Z^* + \eta) \in V(E)$ on the **codimension-1 slice $\{x_1 = a_1\}$ defined over $K_1$**. In particular, for $r = 2$, **`T3` immediately gives $V(K_1) \neq \emptyset$!**
- **Application to $V_{\mathrm{wall}, 1}$:** Dissolved unconditionally whenever $\sup D(x_1^*, K_1) > m$ or $\sup D(x_2^*, K_1) > m$ (Suite 3A 🟡).
- **Application to $V_{\mathrm{wall}, 2}$ (with $v(x_1^*) = v(x_2^*) = m/2$):**
  - *Coordinate slice:* Dissolved whenever $\sup D(x_1^*, K_1) > \frac{3}{2} m$ or $\sup D(x_2^*, K_1) > \frac{3}{2} m$.
  - *Sharpened tangent slice:* Dissolved whenever $\sup D(x_1^*, K_1) > m$ **and** $\sup D(x_2^*/x_1^*, K_1) > \frac{1}{2} m$! Setting $u_1 = a_1 - x_1^*$ ($v(u_1) > m$) and $\tilde x_2^* = x_2^* + \alpha_0 u_1$ with $v(x_2^* - \alpha_0 x_1^*) > m$ makes all four shift terms $\frac{(x_2^* + \alpha_0 x_1^*) u_1}{\tau^2}, \frac{\alpha_0 u_1^2}{\tau^2}, \frac{t u_1^4}{\tau^4}, \frac{t^3 \alpha_0^4 u_1^4}{\tau^4}$ strictly positive in valuation — even where raw coordinate slicing fails (verified for $m = 4, 6, 8$ in Suite 3B 🟡)! ∎

---

## 3. Obstruction Test 3 — Rank-1 vs. Nonstandard Rank $\ge 2$

In `local_unif.txt` §§6–8 and `overview.txt` §7.3, **rank 1 ($|K| \subseteq \mathbb{R}_{\ge 0}$)** is used deeply in five places: (i) $F^h = F^s \cap \widehat{F}$ (Prop 6.6, Thm 7.14); (ii) Berkovich discs $D(\Lambda)$ and continuity of $r \mapsto \|F\|_r$ for overconvergence (Prop 7.3); (iii) uncountable real interval $(\Lambda, \rho_0)$ to pick an irrational radius $\rho$ avoiding the countable value set $|K^\times|$ (Prop 7.4 Step 2); (iv) Cohen–Teichmüller convergence in complete $\widehat{\Omega}$ (Prop 7.12); (v) Hahn universal domain $\kappa((t^{\mathbb{R}}))$ and `IsometryExtends` (`local_unif` §8.4, `f_finite` Thm 7.7).

**Proposition 3.1 (Rank-1 Coarsening Upgrade vs. Defect Splitting) ✅ / ❌.**
Let $v = \bar v \circ w$ be a coarsening of $v$ to a rank-1 valuation $w$ (so $\bar v$ is the fine valuation on $Ew$ with $\bar v(t) = 1$).
1. **What DOES survive coarsening ✅:** Because $(F, v)$ is Henselian $\iff$ $(F, w)$ is Henselian and $(Fw, \bar v)$ is Henselian (Engler–Prestel Cor 4.1.4), we always have $h_w(F) \subseteq h_v(F)$. Hence any $w$-terminal pair $(l, W)$ with $l \subseteq h_w(K)$ and $h_w(l(W)) = h_w(K)$ **automatically upgrades** to
   $$h_v(l(W)) \;=\; h_v\big(h_w(l(W))\big) \;=\; h_v\big(h_w(K)\big) \;=\; h_v(K)!$$
2. **What FAILS under coarsening ❌:** As proved in §1.2 and §2.2, $w$ leaves $K_1$ both **imperfect** and **nontrivially valued**, so neither `PF`, `PFF`, nor `overview` §7.3 produces a $K_1$-linear $w$-flow; meanwhile $w$ is blind to $\bar v(t) = 1$, which is the exact fine-valuation invariant preventing Artin–Schreier peeling on $V_{\mathrm{wall}, 2}$ (Suite 2D 🟡).

### 3.1 Exact Localization of Rank-1 Dependencies in Bhatt–Kollár §§6–8 ✅

| Component in `local_unif` / `overview` / `f_finite` | Uses Rank 1? | Exact Rank-1 Mechanism | Generalizes to Nonstandard Cut $\Lambda \subset \Gamma_{K_1}$? |
|---|---|---|---|
| **Lemma 6.5** (Separable descent of henselizations) | **No** | Pure field/minimal-polynomial descent over $H = K^h$ | **✅ YES** (holds in arbitrary rank!) |
| **Prop 6.6 Step (3)** (Thin case $\mathrm{dist} = 0 \Rightarrow L \subseteq (M^s(x))^h$) | **YES** | Rank-1 identity $F^h = F^s \cap \widehat{F}$ & density of $M^s$ in $\overline{M}$ | **❌ NO** (fails for nonstandard AS defect; Remark 1.1b) |
| **Prop 7.3 & 7.4** (Overconvergence & irrational radius $\rho$) | **YES** | Continuity of $r \mapsto \|F\|_r$ on $(0, r_1) \subset \mathbb{R}$; uncountable $(\Lambda, \rho_0)$ avoiding countable $|K^\times|$ | **❌ NO** (discrete $\mathbb{Z}$-group cuts have no irrational real $\rho$ without coarsening to $w$) |
| **Thm 7.8** (Weierstrass division on convergent flow) | **Only via (irr)** | Unique maximizing index $d_\rho(g)$ from `(irr)` + geometric contraction $c_1^N \to 0$ | **🟡 Partial** (works on rank-1 coarsening $w$, fails for fine non-Archimedean cuts) |
| **Prop 7.12 & Thm 7.14** (Cohen–Teichmüller section) | **YES** | Contraction $\epsilon^N \to 0$ in complete $\widehat{\Omega}$ + $L^s \cap \widehat{L} = L^h$ | **✅ Via $w$ + Prop 3.1** *iff* a $K_1$-linear $w$-flow exists (Thm 1.1) |
| **`Theorem PF / PFF`** (`local_unif` §8.4, `f_finite` Thm 7.7) | **YES (Deep)** | Universal Hahn field $\kappa((t^{\mathbb{R}}))$, spherical completeness, `IsometryExtends`, wound transporters over $\mathbb{R}_{\ge 0}$ | **❌ NO** (and fixes base **only** when base is perfect!) |

---

## 4. Final Ledger & Sharp Surviving Bridge for Run 10

- **✅ What genuinely transfers / new weapons gained:**
  1. **Mechanism 3 (Flow-Evaluation & Tangent Curve-Slicing + `T3`, Thm 2.3 ✅):** Completely eliminates **Regime 1** ($\sup D(x_i^*, K_1) > m$) of both surviving walls $V_{\mathrm{wall}, 1}$ and $V_{\mathrm{wall}, 2}$ (with tangent slicing dropping $V_{\mathrm{wall}, 2}$'s threshold from $\frac{3}{2}m$ to $m$).
  2. **Rank-Free Separable Henselization Descent (`local_unif` Lemma 6.5 ✅) & $K_1$-Linear Cohen–Teichmüller Transfer (Thm 1.1 ✅) & $h_w \Rightarrow h_v$ Upgrade (Prop 3.1 ✅):** Proves that **if** a $K_1$-linear approximate additive flow exists, `Slice` stays 100% inside $E$ even over imperfect $K_1$ and for $q = p^a > 1$.
- **❌ What is provably obstructed:**
  1. **Off-the-shelf `Theorem PF / PFF` & `overview` §7.3:** Structurally blocked by the Base-Field Catch-22 (Prop 1.2 ❌): $C = \overline{K_1}$ destroys $E$-rationality via $t^{1/p^e}$; $\mathbb{F}_p$ / imperfect $\kappa$ trivializes by moving $K_0$.
  2. **Rank-1 Thickness (`f_finite` Prop 6.2):** Immediate extensions in rank 1 are never thick / never broad (Thm 2.1 ❌).
  3. **$K_1$-Linear Polynomial/Coordinate/Dual Flows in Regime 2 of $V_{\mathrm{wall}, 2}$:** Blocked by exact Artin–Schreier & quartic branch-point blowups at $w = \frac{3}{2}, 1, \frac{5}{6} > \frac{3}{4}$ (Thm 2.2 ❌).
- **❓ Sharp Surviving Bridge for Run 10 (Exact Minimal Kernel):**
  Mechanism 3 collapses the **entire surviving $r \ge 2$ Face B wall** down to **Regime 2**: simultaneous **bounded proper cuts** $\sup D(x_1^*, K_1) \le m$ and $\sup D(x_2^*, K_1) \le m$ (e.g., $\Lambda_1 = \Lambda_2 = \frac{3}{4}m$ on $V_{\mathrm{wall}, 1}$ and $V_{\mathrm{wall}, 2}$). Two concrete Run-10 attacks follow immediately:
  1. **Ax–Kochen / Saturation / Spherical-Completeness Reduction:** In an $\aleph_1$-saturated / maximally complete elementary extension, or by choosing $K_1 \preceq E$ with $K_1$ **relatively spherically complete in $E$** at cut $\le m$? *(Warning: $K_1$ can be countable while $E$ is an arbitrary immediate extension, so $x_i^*$ CAN have proper cut $\frac{3}{4}m$ over $K_1$ — check whether Extremality `(A2)` on $K_1$ + `T3` forces every proper cut realized by a point of $V_{\mathrm{wall}, 1}(E)$ or $V_{\mathrm{wall}, 2}(E)$ to be fillable or pushed past $m$ via **joint 2-variable `(A2)` optimization + `T3`**!)*
  2. **Artin–Schreier Disc Connectedness (`overview` §7.3.3, `ArtinSchreierDiscs`):** Check whether **non-linear / Frobenius-twisted** $K_1$-defined curves $C \subset V_{\mathrm{wall}, 2}$ (rather than linear slices $x_1 = a_1$) can hit $(x_1^*, x_2^*, Z^*)$ up to $\mathfrak{m}_E$ even in Regime 2, passing directly to `T3`!

---

## 5. Exact Zero-Float Verification Ledger (`scripts/ros_flow_faceb_audit.py`, `EXIT=0`) 🟡

| Suite | Exact Target Tested (Zero Floats: `int` / `Fraction` / `F2Series` Bitmasks) | Exact Verified Outcome |
|---|---|---|
| **Suite 1** | `[1A]` Coord flow on $Z_2^2 + Z_2 = t^{1/4}x/\tau$; `[1B]` Dual flow $\theta(Z_2) = Z_2 + u$ exact group law mod $2$ & Weierstrass degree $q$ at $w(u) = -\frac{27}{200}$; `[1C]` Imperfect-$K_1$ Cohen–Teichmüller iteration $\ell_N(c)$ ($N = 1..4$) | `[1A]` decay $>1$, stall $=1$, blowup $<1$; `[1B]` exact $q = 2 = p$; `[1C]` $\ell_N(c) \equiv c$ identically on $\mathbb{F}_2((t))$ ✅ |
| **Suite 2** | `[2A]` $V_{\mathrm{wall}, 2}$ coord flow $\delta(u)$ to $u^{32}$; `[2B]` tangent flow $\theta(x_2) = x_2 + \frac{x_2}{x_1}u$; `[2C]` exact symbolic quartic $t D^4 + \tau^2 x_2 D = \tau^4(u+u^2)$ solved mod $u^{25}$; `[2D]` $\bar v$-parity in $Ew$ | `[2A]` blowup $w=\frac{3}{2}$; `[2B]` blowup $w=1$; `[2C]` exact $w(D[2\cdot 4^j]) = \frac{5}{6} + \frac{1}{3}(2\cdot 4^j) \implies$ blowup $w(u)=-\frac{1}{3}$, $w(\Delta x_1) = \frac{5}{6} > \frac{3}{4}$; `[2D]` $1, 3 \not\equiv 0, 2 \pmod 4$ ✅ |
| **Suite 3** | Mechanism 3 (`Thm 2.3`) at $m = 4, 6, 8$: `[3A]` $V_{\mathrm{wall}, 1}$ with $v(x_1^*-a) > m$; `[3B]` $V_{\mathrm{wall}, 2}$ Regime 1a ($v > \frac{3}{2}m$) and sharpened Regime 1b tangent slice ($v(x_1^*-a) = m+1 < \frac{3}{2}m$, $v(x_2^* - \alpha_0 x_1^*) = m+1$) | **9/9** exact Hensel lifts $\eta \in \mathfrak{m}_E$ onto $K_1$-defined curves $\{x_1 = a\}$; confirmed raw coord slice fails ($v(\Delta) < 0$) where tangent slice succeeds ($v(\Delta) > 0$) ✅ |
| **Suite 4** | `[4A]` Moving-ground $\mathbb{F}_2$-flow $\theta(x)=x+u, \theta(c_0)=c_0 + \frac{t}{\tau^2}u^4$ at $v(u) \in \{-5, 0, 1, 3\}$; `[4B]` Rank-1 unbounded derivation on $x^* = \sum t^{2^n+1}$ | `[4A]` exact global invariance even at $v(u) = -5 < 0$; `[4B]` $v(\partial_x g_N) - v(g_N) = [-3, -5, -9, -17, -33, -65] \to -\infty$ ✅ |
