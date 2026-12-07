# Phase 2 (`T18-VarA`): Nonstandard Characteristic-2 Variable-$a(V, w)$ Ternary Transfer

> **Status:** Complete proof of **`Theorem T18-VarA`** covering all four valuation bands of $2 v(\partial_w a)$ for char-$2$ ternary Artin–Schreier polynomials $H(V, w, Z) = Z^2 + a(V, w) Z + G(V, w)$ at arbitrary nonstandard precision $m \in \Gamma_1$ and arbitrary value-group rank (assuming guarded dimension-$2$ transfer $\equiv \mathrm{UKP}_2$). Locally symbolically verified in [`notes/verify_core_t18_var_a.py`](../notes/verify_core_t18_var_a.py) (pending independent hostile audit).

---

## 1. Setup & The Variable-$a(V, w)$ Coupling Problem

Fix $p = 2$ and a cofinal embedding $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (cofinality is free by `F4`). Let $m \in \Gamma_{K_1, \ge 0}$ be an arbitrary (possibly nonstandard) precision threshold in the arbitrary-rank $\mathbb{Z}$-group $\Gamma_{K_1}$, and assume the Phase 2 inductive hypothesis of **guarded dimension-$2$ transfer** (transferring smooth integral points of $2$-dimensional $K_1$-varieties subject to finite rational valuation inequalities $v(f) \ge 0$, which reduces via finite étale $T^\ell = 1 + t f^\ell$ covers for odd $\ell > 1$ to $\mathrm{UKP}_2$; see [`AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md`](../AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md) §4).

Consider a char-$2$ ternary Artin–Schreier polynomial on a base-defined polynomial chart $(V, w, Z)$:
$$H(V, w, Z) \;=\; Z^2 + a(V, w) Z + G(V, w) \;\in\; \mathcal{O}_{K_1, v}[V, w, Z],$$
with an integral upper witness $(v_2, w_2, z_2) \in \mathcal{O}_{K_2, v}^3$ satisfying $v(H(v_2, w_2, z_2)) > m$.

In [`AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md`](../AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md) §4 (`T18-Sep-Add`) and §7.2(1), the separated-channel reduction required $a = a(V)$ to be independent of $w$; when $a(V, w)$ depends on $w$, shifting or rescaling $w$ injects $Z \cdot (\Delta_w a)$ cross-terms back into the $Z$-linear slot. Here we resolve this coupling completely at arbitrary nonstandard precision by partitioning $2 v(\partial_w a(v_2, w_2))$ against the odd quadratic channel depth $\lambda := v(D_w^{(2)} G(v_2, w_2))$ and $m$:
- When $2 v(\partial_w a) < \lambda$: a direct $w$-perturbation triggers $Z$-Newton–Hensel (`L3(2)`), producing an exact smooth surface point.
- When $2 v(\partial_w a) > m$: $Z$-ball scaling $Z = Z_0 + \pi_r \widetilde{Z}$ (with $w_0 = 0$) satisfies the Separated-Channel Extremality bounds (`PROJECTED_CHANNELS_AND_CASE2SUB.md` §2) with conductor $D \le \lambda$, eliminating $w$ onto the $2$-variable $(V, Z_0)$ plane.
- When $\lambda < 2 v(\partial_w a) \le m$ (note $2 v(\partial_w a) = \lambda$ is impossible because $\lambda$ is odd!): the **exact root $w_0$ of the base curve $a(v_2, w_0) = 0$** supplies a nonstandard $w$-center at exact distance $\ge h := \lfloor (m - 2 v(\partial_w a))/2 \rfloor + 1$ without requiring any base-digit approximation or base-group purity assumption, and the rescaled separated-channel conductor collapses uniformly in both parities of $m$ to **$D = m + \lambda - 2 v(\partial_w a) + 1 \le m$**, reducing to a single rational valuation inequality on the **$2$-dimensional** variety $\{a(V, W_0) = 0\} \times \mathbb{A}^1_{Z_0}$!

---

## 2. Theorem T18-VarA (All-Band Nonstandard Variable-$a(V, w)$ Ternary Transfer)

### Theorem T18-VarA
Let $H(V, w, Z) = Z^2 + a(V, w) Z + G(V, w) \in \mathcal{O}_{K_1, v}[V, w, Z]$ have an integral witness $(v_2, w_2, z_2) \in \mathcal{O}_{K_2, v}^3$ with $v(H(v_2, w_2, z_2)) > m \in \Gamma_{K_1, \ge 0}$. Write at $(v_2, w_2)$:
$$a_k := D_w^{(k)} a(v_2, w_2), \qquad g_j := D_w^{(j)} G(v_2, w_2), \qquad c_* := \partial_w H(v_2, w_2, z_2) = g_1 + z_2 a_1,$$
and assume the quadratic Hasse coefficient $g_2$ has **odd valuation** $\lambda := v(g_2) = 1 + 2 v(b) \le m$ (the post-even-square-peel condition of §7.2(1)), and $v(D_w^{(j)} H(v_2, w_2, z_2)) \ge \lambda$ for all $j \ge 2$.

Then $(v_2, w_2, z_2)$ falls into one of four exhaustive regimes, each yielding $(v_1, w_1, z_1) \in \mathcal{O}_{K_1, v}^3$ with $v(H(v_1, w_1, z_1)) > m$ under guarded dimension-$2$ transfer:

1. **Regime 1 ($2 v(a(v_2, w_2)) \le m$):** Direct $Z$-Newton–Hensel (`L3(2)`).
2. **Regime 2 ($2 v(a(v_2, w_2)) > m$ and $2 v(c_*) \le m + \lambda$):** Direct $w$-Newton–Hensel (`L3(2)`), including equality $2 v(c_*) = m + \lambda$.
3. **Regime 3 ($2 v(a(v_2, w_2)) > m$, $2 v(c_*) > m + \lambda$, and $2 v(a_1) < \lambda$ — Perturbed $Z$-Newton–Hensel):**
   Put $\theta := \lfloor (m - 2 v(a_1)) / 2 \rfloor \ge 0$, and assume the higher-term perturbation bounds at $(v_2, w_2, z_2)$:
   $$v\bigl(D_w^{(j)} H(v_2, w_2, z_2)\bigr) + (j - 2)\theta > 2 v(a_1) \quad (\forall j \ge 3), \qquad v(a_k) + (k - 1)\theta > v(a_1) \quad (\forall k \ge 2)$$
   *(automatic whenever $\deg_w a = 1$ and $v(D_w^{(j)} G(v_2, w_2)) \ge \lambda$ for all $j \ge 3$)*. Then perturbing $w_2 \mapsto w_2 + \delta_w$ ($v(\delta_w) = \theta$) triggers $Z$-Newton–Hensel (`L3(2)`), yielding an exact smooth $K_2$-point of $H = 0$.
4. **Regime 4 ($2 v(a(v_2, w_2)) > m$, $2 v(c_*) > m + \lambda$, and $2 v(a_1) > \lambda$ — Separated-Channel & Curve-Centered Scaling):**
   - **Sub-regime 4A ($2 v(a_1) > m$):** Put $r := \max\bigl(0,\, \lfloor (m + \lambda - 2 v(a_1))/2 \rfloor + 1\bigr)$ and assume at $(v_2, 0)$ (with $w_0 = 0$, $h = 0$):
     $$2 v(d_j) > m + \lambda \; (j \ge 3\text{ odd}), \quad v(d_j) > \lambda \; (j \ge 4\text{ even}), \quad 2 v(a_k) > m \; (k \ge 2),$$
     $$2 v(a_k) + 2 r > m + \lambda \; (k \ge 3\text{ odd}), \quad v(a_k) + r > \lambda \; (k \ge 2\text{ even}).$$
     Then $D := \max(2 r - 1, \lambda - 1) \le \lambda$, and $(v_2, z_2)$ transfers on the $2$-variable $(V, Z_0)$ plane via the scalar inequality $v(H(V, 0, Z_0)) \ge D$.
   - **Sub-regime 4B ($\lambda < 2 v(a_1) \le m$):** Assume the $1$-variable $w$-Newton–Hensel margin for $a(v_2, w)$ at $w_2$:
     $$(k - 1) v\bigl(a(v_2, w_2)\bigr) \;>\; k v(a_1) - v(a_k) \qquad (\forall k \ge 2)$$
     *(automatic whenever $\deg_w a = 1$, or whenever $v(a(v_2, w_2)) > 2 v(a_1)$)*. Let $w_0 \in \mathcal{O}_{K_2, v}$ be the unique root of $a(v_2, w_0) = 0$ supplied by `L3(2)`, set
     $$h \;:=\; \left\lfloor \frac{m - 2 v(a_1)}{2} \right\rfloor + 1, \qquad r \;:=\; \left\lfloor \frac{m + \lambda - 2 v(a_1)}{2} \right\rfloor + 1,$$
     and assume at $(v_2, w_0)$ (writing $\tilde g_j := D_w^{(j)} G(v_2, w_0)$ and $\tilde a_k := D_w^{(k)} a(v_2, w_0)$):
     $$2 v(\tilde g_j) + 2(j - 1) h > m + \lambda \; (j \ge 3\text{ odd}), \qquad v(\tilde g_j) + (j - 2) h > \lambda \; (j \ge 4\text{ even}),$$
     $$2 v(\tilde a_k) + 2 k h > m \; (k \ge 2), \qquad 2 v(\tilde a_k) + 2 r + 2(k - 1) h > m + \lambda \; (k \ge 3\text{ odd}), \qquad v(\tilde a_k) + r + (k - 2) h > \lambda \; (k \ge 2\text{ even}).$$
     Then $v(w_2 - w_0) \ge h$, the conductor is uniformly $D = m + \lambda - 2 v(a_1) + 1 \le m$ (in **both** parities of $m$), and $(v_2, w_0, z_2)$ transfers on the **$2$-dimensional** base variety $\{a(V, W_0) = 0\} \times \mathbb{A}^1_{Z_0}$ via the single rational valuation inequality
     $$v\!\left(\frac{H(V, W_0, Z_0) \cdot (\partial_w a(V, W_0))^2}{t \pi_m \cdot D_w^{(2)} G(V, W_0)}\right) \;\ge\; 0,$$
     followed by Separated-Channel Extremality over $K_1$ to recover $(v_1, w_1, z_1) \in \mathcal{O}_{K_1, v}^3$ with $v(H(v_1, w_1, z_1)) > m$.

---

## 3. Complete Proof

**Exhaustiveness:** Since $\lambda = 1 + 2 v(b)$ is odd and $2 v(a_1)$ is even, $2 v(a_1) \neq \lambda$ always. Hence Regimes 1–4 are $100\%$ exhaustive.

**Regimes 1 & 2 (Direct Newton–Hensel):**
- In Regime 1, $H_Z(v_2, w_2, z_2) = a(v_2, w_2)$ and $D_Z^{(2)} H = 1$, so $v(H) \ge m + 1 > 2 v(H_Z)$ triggers `L3(2)` in $Z$, producing an exact smooth $K_2$-point $(v_2, w_2, z_2') \in \mathcal{O}_{K_2}^3$ of $H = 0$, which transfers by guarded $D = 2$ transfer.
- In Regime 2, at fixed $(v_2, z_2)$, $P(w) := H(v_2, w, z_2)$ has $v(P(w_2)) \ge m + 1$, $v(P'(w_2)) = v(c_*)$, and $v(D_w^{(j)} P(w_2)) \ge \lambda$ for all $j \ge 2$. Since $2 v(c_*) \le m + \lambda < (m + 1) + \lambda$ and $m + 1 > v(c_*)$ (as $\lambda \le m \implies 2 v(c_*) \le 2 m < 2(m + 1)$), for every $j \ge 2$:
  $$(j - 1) v(P(w_2)) - j v(c_*) + v\bigl(D_w^{(j)} P(w_2)\bigr) \;\ge\; (m + 1) - 2 v(c_*) + \lambda + (j - 2)\bigl(m + 1 - v(c_*)\bigr) \;>\; 0.$$
  Thus `L3(2)` in $w$ produces an exact smooth $K_2$-point $(v_2, w_2', z_2) \in \mathcal{O}_{K_2}^3$ of $H = 0$, transferring by guarded $D = 2$ transfer.

**Regime 3 (Perturbed $Z$-Newton–Hensel for $2 v(a_1) < \lambda$):**
Since $2 v(a_1) < \lambda \le m$, we have $\theta = \lfloor (m - 2 v(a_1))/2 \rfloor \ge 0$ and $2 v(a_1) + 2\theta \le m$. Pick $\delta_w \in \mathcal{O}_{K_2}$ with $v(\delta_w) = \theta$.
1. Evaluate $H_Z = a(v_2, w_2 + \delta_w) = a(v_2, w_2) + a_1 \delta_w + \sum_{k \ge 2} a_k \delta_w^k$:
   - $v(a(v_2, w_2)) > m/2 \ge v(a_1) + \theta$,
   - $v(a_k \delta_w^k) = v(a_k) + k\theta > v(a_1) + \theta$ for all $k \ge 2$ by hypothesis.
   Hence $v(H_Z(v_2, w_2 + \delta_w, z_2)) = v(a_1) + \theta$, so $2 v(H_Z) = 2 v(a_1) + 2\theta \le m$.
2. Evaluate $H(v_2, w_2 + \delta_w, z_2) = H(v_2, w_2, z_2) + c_* \delta_w + D_w^{(2)} H(v_2, w_2, z_2) \delta_w^2 + \sum_{j \ge 3} D_w^{(j)} H(v_2, w_2, z_2) \delta_w^j$:
   - $j = 0$: $v(H(v_2, w_2, z_2)) \ge m + 1 > 2 v(a_1) + 2\theta$.
   - $j = 1$: since $2 v(c_*) > m + \lambda$, $2\theta \le m - 2 v(a_1)$, and $\lambda > 2 v(a_1)$,
     $$2\bigl(v(c_*) + \theta\bigr) \;>\; m + \lambda + 2\theta \;\ge\; (2 v(a_1) + 2\theta) + \lambda + 2\theta \;>\; 4 v(a_1) + 4\theta \;=\; 2\bigl(2 v(a_1) + 2\theta\bigr).$$
   - $j = 2$: $v(D_w^{(2)} H(v_2, w_2, z_2) \delta_w^2) \ge \lambda + 2\theta > 2 v(a_1) + 2\theta$.
   - $j \ge 3$: $v(D_w^{(j)} H \cdot \delta_w^j) = v(D_w^{(j)} H) + (j - 2)\theta + 2\theta > 2 v(a_1) + 2\theta$ by hypothesis.
   Therefore $v(H(v_2, w_2 + \delta_w, z_2)) > 2 v(H_Z(v_2, w_2 + \delta_w, z_2))$, so `L3(2)` in $Z$ produces an exact smooth $K_2$-point of $H = 0$, transferring by guarded $D = 2$ transfer.

**Regime 4A ($2 v(a_1) > m$):**
On the $Z$-ball $Z = Z_0 + \pi_r \widetilde{Z}$ ($w_0 = 0$, $h = 0$), the principal channels are $\pi_r^2 \widetilde{Z}^2$ ($\lambda_0 = 2 r$) and $t b^2 w^2$ ($\lambda_1 = \lambda$). The cross-term $\pi_r a_1 \widetilde{Z} w$ satisfies both Separated-Channel Extremality bounds (`PROJECTED_CHANNELS_AND_CASE2SUB.md` §2):
- In $\widetilde{Z}$: $2 v(\pi_r a_1) = 2 r + 2 v(a_1) > m + 2 r = m + \lambda_0$ (since $2 v(a_1) > m$).
- In $w$: $2 v(\pi_r a_1) = 2 r + 2 v(a_1) > m + \lambda = m + \lambda_1$ (by choice of $r$).
Moreover, since $2 v(a_1) \ge m + 1$, $m + \lambda - 2 v(a_1) \le \lambda - 1$, so $2 r \le \lambda + 1$ and $D = 1 + \max(2 r - 2, \lambda - 2) = \max(2 r - 1, \lambda - 1) \le \lambda$. Every $w$-term has valuation $\ge \lambda \ge D$, so setting $w = 0, \widetilde{Z} = 0$ reduces $v(H) > m$ to $v(H(V, 0, Z_0)) \ge D$ on $(V, Z_0)$, which transfers by guarded $D = 2$ transfer (with all coefficient guards preserved as finite rational valuation inequalities) and lifts back via Separated-Channel Extremality over $K_1$.

**Regime 4B ($\lambda < 2 v(a_1) \le m$ — Exact Curve Centering on $a(V, W_0) = 0$):**
1. **Nonstandard $w$-center via `L3(2)`:** By the $w$-Newton–Hensel margin on $a(v_2, w)$, `L3(2)` produces a unique root $w_0 \in \mathcal{O}_{K_2, v}$ of $a(v_2, w_0) = 0$ with $v(\partial_w a(v_2, w_0)) = v(a_1)$ and
   $$v(w_2 - w_0) \;=\; v\bigl(a(v_2, w_2)\bigr) - v(a_1) \;>\; \frac{m}{2} - v(a_1) \;=\; \frac{m - 2 v(a_1)}{2}.$$
   Because $v(w_2 - w_0) \in \Gamma_{K_2}$ is an integer in the $\mathbb{Z}$-group, $v(w_2 - w_0) \ge \lfloor (m - 2 v(a_1))/2 \rfloor + 1 = h \ge 1$.
2. **Exact conductor $D = m + \lambda - 2 v(a_1) + 1 \le m$ in both parities of $m$:**
   Set $\lambda' := \lambda + 2 h$ and $\lambda_0 := 2 r$. Since $\lambda$ is odd and $2 v(a_1)$ is even:
   - *If $m$ is even:* $2 h = m - 2 v(a_1) + 2 \implies \lambda' - 1 = m + \lambda - 2 v(a_1) + 1$, while $2 r = m + \lambda - 2 v(a_1) + 1 \implies 2 r - 1 = m + \lambda - 2 v(a_1)$.
   - *If $m$ is odd:* $2 h = m - 2 v(a_1) + 1 \implies \lambda' - 1 = m + \lambda - 2 v(a_1)$, while $2 r = m + \lambda - 2 v(a_1) + 2 \implies 2 r - 1 = m + \lambda - 2 v(a_1) + 1$.
   In **both** parities, $D := \max(2 r - 1, \lambda' - 1) = m + \lambda - 2 v(a_1) + 1$, and since $2 v(a_1) \ge \lambda + 1$, $D \le m$!
3. **Verification of all Separated-Channel bounds on $w = w_0 + \pi_h u$, $Z = z_0 + \pi_r \widetilde{Z}$:**
   Because $a(v_2, w_0) = 0$, the constant term of $a(v_2, w_0 + \pi_h u)$ vanishes identically!
   - *Linear $u$-term $\tilde c_{\mathrm{eff}} u = \pi_h \partial_w H(v_2, w_0, z_2) \cdot u$:* In char $2$, $\frac{d}{dw}(w^2) = 0$, so
     $$\partial_w H(v_2, w_0, z_2) \;=\; c_* + \sum_{j \ge 3, \text{ odd}} D_w^{(j)} H(v_2, w_2, z_2) (w_0 - w_2)^{j-1}.$$
     Every $j \ge 3$ odd term has $2 v(\text{term}) \ge 2 v(\tilde g_j) + 2(j - 1) h > m + \lambda$ (and similarly for odd $k \ge 3$ terms of $z_2 a_k$), so $2 v(\partial_w H(v_2, w_0, z_2)) > m + \lambda$. Hence $2 v(\tilde c_{\mathrm{eff}}) = 2 h + 2 v(\partial_w H(v_2, w_0, z_2)) > m + \lambda + 2 h = m + \lambda'$!
   - *Quadratic $u$-term:* $v(D_w^{(2)} G(v_2, w_0)) = \lambda$ (since $v(w_2 - w_0) \ge h$ and $v(\tilde g_j) + (j - 2)h > \lambda$ for $j \ge 4$ even, $v(\tilde g_j) + (j - 2)h > (m + \lambda)/2 - h > \lambda$ for $j \ge 3$ odd!), so the scaled quadratic channel starts at $\lambda' = \lambda + 2 h$.
   - *Cross-term $\pi_r \pi_h \tilde a_1 \widetilde{Z} u$:*
     - In $\widetilde{Z}$: $2 v(\pi_r \pi_h \tilde a_1) = 2 r + 2 h + 2 v(a_1) > m + 2 r = m + \lambda_0$ (since $2 h > m - 2 v(a_1)$).
     - In $u$: $2 v(\pi_r \pi_h \tilde a_1) = 2 r + 2 h + 2 v(a_1) > m + \lambda + 2 h = m + \lambda'$ (since $2 r > m + \lambda - 2 v(a_1)$).
   - *Higher $u^j$ ($j \ge 3$) and $\widetilde{Z} u^k$ ($k \ge 2$) terms:* Guaranteed directly by the stated hypotheses.
4. **Scalar equivalence & $2$-dimensional transfer:**
   Every $u$-term has valuation $\ge \lambda' \ge D$ (when $m$ is odd, $\lambda' = D$; when $m$ is even, $\lambda' = D + 1$), and $2 v(\tilde c_{\mathrm{eff}}) > m + \lambda' \ge 2 D - 1 \implies v(\tilde c_{\mathrm{eff}}) \ge D$, while $2 v(\pi_r \pi_h \tilde a_1) > 2 D \implies v(\pi_r \pi_h \tilde a_1) > D$. Thus evaluating at $u = (w_2 - w_0)/\pi_h \in \mathcal{O}_{K_2}, \widetilde{Z} = 0$ gives $v(H(v_2, w_0, z_2)) \ge D$, and conversely by Separated-Channel Extremality (`PROJECTED_CHANNELS_AND_CASE2SUB.md` §2), at **any** point $(v, w_0, z_0)$ satisfying the guards,
   $$\exists (u, \widetilde{Z}) \in \mathcal{O}_K^2:\; v\bigl(H(v, w_0 + \pi_h u, z_0 + \pi_r \widetilde{Z})\bigr) > m \;\Longleftrightarrow\; v\bigl(H(v, w_0, z_0)\bigr) \ge D.$$
   Since $D = m + \lambda - 2 v(a_1) + 1$, the scalar test is the **single rational valuation inequality**
   $$v\!\left(\frac{H(V, W_0, Z_0) \cdot (\partial_w a(V, W_0))^2}{t \pi_m \cdot D_w^{(2)} G(V, W_0)}\right) \;\ge\; 0,$$
   and every rescaled higher-term bound (e.g. $2 v(\tilde g_j) + 2(j - 1) h > m + \lambda$ with $2 h = m - 2 v(a_1) + \delta_m$, $\delta_m \in \{1, 2\}$ fixed by the parity of $m$) is likewise a finite rational valuation inequality on $(V, W_0, Z_0)$—requiring **no** base-group assumption $v(a_1) \in \Gamma_1$!
   Finally, because $a(V, W_0) = 0$ is an exact smooth base equation at $(v_2, w_0)$ ($\partial_w a(v_2, w_0) \neq 0$), the guarded locus inside $\{a(V, W_0) = 0\} \times \mathbb{A}^1_{Z_0}$ is $2$-dimensional, transferring $(v_2, w_0, z_2)$ to $(v_1, w_{0, 1}, z_{0, 1}) \in \mathcal{O}_{K_1, v}^3$ via guarded $D = 2$ transfer. Over $K_1$, $h_1, r_1 \in \Gamma_{K_1}$ automatically exist as valuations of elements $\pi_{h_1}, \pi_{r_1} \in K_1^\times$, and Separated-Channel Extremality over $K_1$ yields $(u_1, \widetilde{z}_1) \in \mathcal{O}_{K_1, v}^2$ with $v(H(v_1, w_{0, 1} + \pi_{h_1} u_1, z_{0, 1} + \pi_{r_1} \widetilde{z}_1)) > m$. $\blacksquare$

---

## 4. Exact Symbolic Verification

Verified across all four regimes, both parities of $m$, non-divisible / arbitrary valuations, constructive Hensel and extremality lifts over $\mathbb{F}_2[[t]]/(t^M)$, and rational-function guard encodings in [`notes/verify_core_t18_var_a.py`](../notes/verify_core_t18_var_a.py).
