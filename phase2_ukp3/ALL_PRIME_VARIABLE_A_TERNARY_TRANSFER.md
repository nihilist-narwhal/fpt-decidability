# Phase 2 (`T18-VarA-AllPrime`): Complete All-Prime Nonstandard Variable-$a(V, w)$ Ternary Transfer

> **Status:** Complete proof of **`Theorem T18-VarA-AllPrime`**, lifting [`CHAR2_VARIABLE_A_TERNARY_TRANSFER.md`](CHAR2_VARIABLE_A_TERNARY_TRANSFER.md) (`T18-VarA`) to **every prime $p \ge 2$** and arbitrary nonstandard precision $m \in \Gamma_{K_1}$, uniting `Lemma T18-Reg3-AllPrime`, `Theorem P18-Endpoint-AllPrime`, `P18(5)` Separated-Channel Extremality, and exact curve centering on $a(V, W_0) = 0$ with zero parity exceptions—even at the exact boundary $p v(a_1) = (p - 2) m + \lambda$. Locally symbolically verified in [`notes/verify_core_t18_allprime_and_t17_nonadd.py`](../notes/verify_core_t18_allprime_and_t17_nonadd.py) (pending independent hostile audit).

---

## 1. Setup

Fix any prime $p \ge 2$ and a cofinal embedding $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (cofinality is free by `F4`). Let $m \in \Gamma_{K_1, \ge 0}$ be an arbitrary (possibly nonstandard) precision threshold in the arbitrary-rank $\mathbb{Z}$-group $\Gamma_{K_1}$, and assume the Phase 2 inductive hypothesis of **guarded dimension-$2$ transfer** ($\equiv \mathrm{UKP}_2$).

Consider a char-$p$ ternary Artin–Schreier polynomial on a base-defined polynomial chart $(V, w, Z)$:
$$H(V, w, Z) \;=\; Z^p - a(V, w) Z + G(V, w) \;\in\; \mathcal{O}_{K_1, v}[V, w, Z],$$
with an integral upper witness $(v_2, w_2, z_2) \in \mathcal{O}_{K_2, v}^3$ satisfying $v(H(v_2, w_2, z_2)) > m$. Write at $(v_2, w_2)$:
$$a_k := D_w^{(k)} a(v_2, w_2), \qquad g_j := D_w^{(j)} G(v_2, w_2), \qquad c_* := \partial_w H(v_2, w_2, z_2) = g_1 - z_2 a_1.$$
Assume the $p$-th Hasse coefficient $g_p = D_w^{(p)} G(v_2, w_2)$ has **non-$p$-divisible valuation**
$$\lambda \;:=\; v(g_p) \;=\; r_0 + p v(b) \;\le\; m \qquad (1 \le r_0 \le p - 1,\; b \neq 0),$$
so $g_p = t^{r_0} b^p + (\text{val} > \lambda)$, and assume the standing higher-Hasse dominance at $(v_2, w_2, z_2)$: $v(D_w^{(j)} H(v_2, w_2, z_2)) \ge \lambda$ for all $j \ge p$ and $p v(D_w^{(j)} H(v_2, w_2, z_2)) \ge (p - j) m + j \lambda$ for $2 \le j \le p - 1$.

---

## 2. Theorem T18-VarA-AllPrime

### Theorem T18-VarA-AllPrime
Under the setup above, $(v_2, w_2, z_2)$ falls into one of **four exhaustive regimes** across **all primes $p \ge 2$**, each yielding $(v_1, w_1, z_1) \in \mathcal{O}_{K_1, v}^3$ with $v(H(v_1, w_1, z_1)) > m$ under guarded dimension-$2$ transfer:

1. **Regime 1 ($p v(a(v_2, w_2)) \le (p - 1) m$):** Direct $Z$-Newton–Hensel (`L3(2)`), producing an exact smooth $K_2$-point of $H = 0$.
2. **Regime 2 ($p v(a(v_2, w_2)) > (p - 1) m$ and $p v(c_*) \le (p - 1) m + \lambda$):** Direct $w$-Newton–Hensel (`L3(2)`), **including equality $p v(c_*) = (p - 1) m + \lambda$** for every prime $p \ge 2$, producing an exact smooth $K_2$-point of $H = 0$.
3. **Regime 3 ($p v(a(v_2, w_2)) > (p - 1) m$, $p v(c_*) > (p - 1) m + \lambda$, and $p v(a_1) < (p - 2) m + \lambda$ — Perturbed $Z$-Newton–Hensel via `Lemma T18-Reg3-AllPrime`):**
   Set the exact $\mathbb{Z}$-group floor
   $$\theta \;:=\; \left\lfloor \frac{(p - 1) m + (p - 2) - p v(a_1)}{p} \right\rfloor \;\in\; \Gamma_{K_2, \ge 0},$$
   and assume the perturbation dominance at $(v_2, w_2, z_2)$:
   $$v(a_k) + (k - 1)\theta > v(a_1) \quad (\forall\, k \ge 2), \qquad (p - 1)\bigl(v(D_w^{(j)} H(v_2, w_2, z_2)) + j\theta\bigr) > p(v(a_1) + \theta) \quad (\forall\, j \ge 2, j \neq p)$$
   *(automatic whenever $\deg_w a = 1$, $v(D_w^{(j)} G) \ge \lambda$ for $j \ge p$, and $p v(D_w^{(j)} G) \ge (p - j) m + j \lambda$ for $2 \le j < p$)*. Then perturbing $w_2 \mapsto w_2 + \delta_w$ ($v(\delta_w) = \theta$) triggers $Z$-Newton–Hensel (`L3(2)`) with **zero parity exceptions**, yielding an exact smooth $K_2$-point of $H = 0$.
4. **Regime 4 ($p v(a(v_2, w_2)) > (p - 1) m$, $p v(c_*) > (p - 1) m + \lambda$, and $p v(a_1) \ge (p - 2) m + \lambda$ — All-Prime Separated-Channel & Curve-Centered Scaling):**
   - **Sub-regime 4A ($p v(a_1) > (p - 1) m$):** Set $h := 0$ ($w_0 = 0$) and
     $$r \;:=\; \max\!\left(0,\; \left\lfloor \frac{(p - 1) m + \lambda - p v(a_1)}{p} \right\rfloor + 1\right).$$
     Assuming the unscaled separated-channel bounds at $(v_2, 0)$ (namely $p v(g_j) > (p - 1) m + \lambda$ for $p \nmid j$ ($j \ge 2$), $v(g_j) > \lambda$ for $p \mid j$ ($j \ge 2 p$), $p v(a_k) > (p - 1) m + \lambda$ for $p \nmid k$ ($k \ge 2$), and $v(a_k) > \lambda$ for $p \mid k$ ($k \ge p$), all vacuous when $\deg_w a = 1$), the conductor satisfies $D := \max(p r - (p - 1), \lambda - (p - 1)) \le \lambda \le m$, reducing $v(H) > m$ to $v(H(V, 0, Z_0)) \ge D$ on the $2$-dimensional $(V, Z_0)$-plane.
   - **Sub-regime 4B ($(p - 2) m + \lambda \le p v(a_1) \le (p - 1) m$):** Assume the $1$-var $w$-Newton–Hensel margin for $a(v_2, w)$ at $w_2$:
     $$(k - 1) v\bigl(a(v_2, w_2)\bigr) \;>\; k v(a_1) - v(a_k) \qquad (\forall\, k \ge 2)$$
     *(automatic whenever $\deg_w a = 1$ or $v(a(v_2, w_2)) > 2 v(a_1)$)*. Let $w_0 \in \mathcal{O}_{K_2, v}$ be the unique root of $a(v_2, w_0) = 0$ via `L3(2)`, and set
     $$h \;:=\; \left\lfloor \frac{(p - 1) m - p v(a_1)}{p} \right\rfloor + 1, \qquad r \;:=\; \left\lfloor \frac{(p - 1) m + \lambda - p v(a_1)}{p} \right\rfloor + 1.$$
     Assume at $(v_2, w_0)$ (writing $\tilde g_j := D_w^{(j)} G(v_2, w_0)$, $\tilde a_k := D_w^{(k)} a(v_2, w_0)$; all $\tilde a_k$ bounds for $k \ge 2$ are vacuous when $\deg_w a = 1$):
     $$p v(\tilde g_j) + p(j - 1) h > (p - 1) m + \lambda \;\; (p \nmid j, j \ge 2), \qquad v(\tilde g_j) + (j - p) h > \lambda \;\; (p \mid j, j \ge 2 p),$$
     $$p v(\tilde a_k) + p(k - 1) h > (p - 1) m + \lambda \;\; (p \nmid k, k \ge 2), \qquad v(\tilde a_k) + (k - p) h > \lambda \;\; (p \mid k, k \ge p).$$
     Then:
     1. $v(w_2 - w_0) \ge h$ holds unconditionally;
     2. Letting $m_0 := m \bmod p \in \{0, \dots, p - 1\}$, $\mathrm{rem}_1 := (r_0 - m_0) \bmod p$, $\mathrm{rem}_2 := (-m_0) \bmod p$, $s_r := p - \mathrm{rem}_1 \in \{1, \dots, p\}$, $s_h := p - \mathrm{rem}_2 \in \{1, \dots, p\}$, and $\varepsilon_D := \max(s_r, s_h) - (p - 1) = 1 - \min(\mathrm{rem}_1, \mathrm{rem}_2) \in \{-(p - 2), \dots, 1\}$ (a fixed base integer depending solely on $(m \bmod p, r_0)$!), the conductor equals
        $$D \;=\; \max\bigl(p r - (p - 1),\; \lambda + p h - (p - 1)\bigr) \;=\; (p - 1) m + \lambda - p v(a_1) + \varepsilon_D \;\le\; m$$
        **even at the exact boundary $p v(a_1) = (p - 2) m + \lambda$** (with zero parity exceptions!);
     3. Every $u$-term on $w = w_0 + \pi_h u, Z = Z_0 + \pi_r \widetilde{Z}$ has valuation $\ge \lambda + p h \ge D$, and $(v_2, w_0, z_2)$ transfers on the **$2$-dimensional** base variety $\{a(V, W_0) = 0\} \times \mathbb{A}^1_{Z_0}$ via the **single rational valuation inequality**
        $$v\!\left(\frac{H(V, W_0, Z_0) \cdot (\partial_w a(V, W_0))^p}{t^{\varepsilon_D} \pi_m^{p - 1} \cdot D_w^{(p)} G(V, W_0)}\right) \;\ge\; 0$$
        (requiring **no** base-group purity assumption $v(a_1) \in \Gamma_1$!), recovering $(v_1, w_1, z_1) \in \mathcal{O}_{K_1, v}^3$ with $v(H(v_1, w_1, z_1)) > m$ via Separated-Channel Extremality over $K_1$.

*(Note: For constant-$a(V)$ $(p - 1)$-channel separated charts at the linear boundary $p v(c_{r_*}) = (p - 1) m + \lambda_{r_*}$ where intermediate terms fail the $w$-NH margin, `Theorem P18-Endpoint-AllPrime` supplies the exact `(A1)+(A3)` residue criterion and base-ball `T1` transfer for all primes $p \ge 2$.)*

---

## 3. Complete Proof

**Regime 1:** For $P(Z) := H(v_2, w_2, Z)$, $v(P(z_2)) \ge m + 1$, $v(P'(z_2)) = v(a(v_2, w_2))$, and the only higher $Z$-Hasse term is $Z^p$ ($j = p$, coeff $1$). Since $p v(a) \le (p - 1) m < (p - 1)(m + 1)$, $(p - 1) v(P(z_2)) - p v(P'(z_2)) > 0$, so `L3(2)` produces an exact smooth $K_2$-point of $H = 0$.

**Regime 2:** For $P(w) := H(v_2, w, z_2)$, $h_0 := v(P(w_2)) \ge m + 1$ and $v(P'(w_2)) = v(c_*)$ with $p v(c_*) \le (p - 1) m + \lambda$.
- For $j \ge p$: $v(D_w^{(j)} P(w_2)) \ge \lambda$, so
  $$p\bigl((j - 1) h_0 - j v(c_*) + \lambda\bigr) \;\ge\; p(j - 1)(m + 1) - j((p - 1) m + \lambda) + p\lambda \;=\; (j - p)(m - \lambda) + p(j - 1) \;>\; 0.$$
- For $2 \le j \le p - 1$: $p v(D_w^{(j)} P(w_2)) \ge (p - j) m + j \lambda$, so
  $$p\bigl((j - 1) h_0 - j v(c_*) + v(H_j)\bigr) \;\ge\; p(j - 1)(m + 1) - j((p - 1) m + \lambda) + (p - j) m + j\lambda \;=\; p(j - 1) \;>\; 0.$$
Hence `L3(2)` in $w$ lifts $(v_2, w_2, z_2)$ to an exact smooth $K_2$-point of $H = 0$, even at equality $p v(c_*) = (p - 1) m + \lambda$.

**Regime 3:** Since $p v(a_1) < (p - 2) m + \lambda \le (p - 1) m$, the numerator $(p - 1) m + (p - 2) - p v(a_1) \ge p - 1 \ge 1$, so $\theta \ge 0$. By definition of floor,
$$p(v(a_1) + \theta) \;\le\; (p - 1) m + (p - 2) \;<\; (p - 1)(m + 1),$$
and $p\theta \ge (p - 1) m + (p - 2) - p v(a_1) - (p - 1) = (p - 1) m - p v(a_1) - 1$, whence
$$(p - 1)(\lambda + p\theta) - p(v(a_1) + \theta) \;=\; (p - 1)\lambda + p(p - 2)\theta - p v(a_1)$$
$$\ge\; (p - 1)\lambda + (p - 2)\bigl((p - 1) m - p v(a_1) - 1\bigr) - p v(a_1) \;=\; (p - 1)\bigl((p - 2) m + \lambda - p v(a_1)\bigr) - (p - 2) \;\ge\; (p - 1) - (p - 2) \;=\; 1 \;>\; 0!$$
(Check $p = 2$: $p - 2 = 0$, and $(1)(\lambda + 2\theta) - 2(v(a_1) + \theta) = \lambda - 2 v(a_1) \ge 1 > 0$ directly!)
For $j = 1$ ($c_* \delta_w$): $p v(c_*) > (p - 1) m + \lambda \implies p(p - 1)(v(c_*) + \theta) > (p - 1)^2 m + (p - 1)(\lambda + p\theta) \ge p^2 (v(a_1) + \theta)$ because $(p - 1) m \ge p(v(a_1) + \theta) - (p - 2)$ and $(p - 1)(\lambda + p\theta) > p(v(a_1) + \theta)$: explicitly,
$$p(p - 1)(v(c_*) + \theta) - p^2(v(a_1) + \theta) \;>\; (p - 1)\bigl((p - 1) m + \lambda\bigr) + p(p - 1)\theta - p^2(v(a_1) + \theta)$$
$$=\; (p - 1)\bigl((p - 1) m - p v(a_1)\bigr) + (p - 1)\lambda - p\theta - p v(a_1) \;=\; (p - 1)\bigl((p - 2) m + \lambda - p v(a_1)\bigr) + \bigl((p - 1) m - p(v(a_1) + \theta)\bigr)$$
$$\ge\; (p - 1) \cdot 1 - (p - 2) \;=\; 1 \;>\; 0!!$$
Together with the higher-term bounds, $v(a(v_2, w_2 + \delta_w)) = v(a_1) + \theta$ and $(p - 1) v(H(v_2, w_2 + \delta_w, z_2)) > p v(a(v_2, w_2 + \delta_w))$, so `L3(2)` in $Z$ produces an exact smooth $K_2$-point of $H = 0$.

**Regime 4A:** Identical to `T18-VarA` Regime 4A with $p$ in place of $2$: $p r \le (p - 1) m + \lambda - p v(a_1) + p \le \lambda + p - 1 \implies D = \max(p r - (p - 1), \lambda - (p - 1)) \le \lambda \le m$; both separated-channel bounds hold for $\pi_r a_1 \widetilde{Z} w$, and every $w$-term has valuation $\ge \lambda \ge D$, eliminating $w$ onto $(V, Z_0)$.

**Regime 4B:**
1. **Exact $w$-center distance:** By `L3(2)` on $a(v_2, w)$, $w_0 \in \mathcal{O}_{K_2}$ satisfies $a(v_2, w_0) = 0$, $v(\partial_w a(v_2, w_0)) = v(a_1)$, and $p v(w_2 - w_0) = p v(a(v_2, w_2)) - p v(a_1) > (p - 1) m - p v(a_1)$, whence $v(w_2 - w_0) \ge \lfloor ((p - 1) m - p v(a_1))/p \rfloor + 1 = h$.
2. **Exact conductor $D \le m$ (including boundary $p v(a_1) = (p - 2) m + \lambda$!):**
   By definition of $s_r, s_h \in \{1, \dots, p\}$,
   $$p r = (p - 1) m + \lambda - p v(a_1) + s_r, \qquad p h = (p - 1) m - p v(a_1) + s_h,$$
   so $D = \max(p r - (p - 1), \lambda + p h - (p - 1)) = (p - 1) m + \lambda - p v(a_1) + \varepsilon_D$ where $\varepsilon_D = \max(s_r, s_h) - (p - 1) \le 1$.
   - If $p v(a_1) > (p - 2) m + \lambda$: $D \le (p - 1) m + \lambda - ((p - 2) m + \lambda + 1) + 1 = m$.
   - If $p v(a_1) = (p - 2) m + \lambda$: then $\lambda \equiv 2 m \pmod p$, i.e. $r_0 \equiv 2 m_0 \pmod p$. Since $1 \le r_0 \le p - 1$, we MUST have $m_0 \not\equiv 0 \pmod p$ (so $s_h = m_0 \le p - 1$!) AND $r_0 - m_0 \equiv m_0 \not\equiv 0 \pmod p$ (so $s_r = p - m_0 \le p - 1$!). Thus $\max(s_r, s_h) \le p - 1$, giving $\varepsilon_D \le 0$ and **$D = m + \varepsilon_D \le m$**!
3. **Separated-channel bounds & $u$-term elimination $\ge D$:**
   On $w = w_0 + \pi_h u, Z = z_0 + \pi_r \widetilde{Z}$ ($\lambda_0 = p r$, $\lambda' = \lambda + p h$):
   - $a(v_2, w_0) = 0$ identically;
   - For $\pi_r \pi_h \tilde a_1 \widetilde{Z} u$: $p(r + h + v(a_1)) > (p - 1) m + p r$ (by $p h > (p - 1) m - p v(a_1)$) and $p(r + h + v(a_1)) > (p - 1) m + \lambda + p h$ (by $p r > (p - 1) m + \lambda - p v(a_1)$);
   - $\lambda' - D = (p - 1) + s_h - \max(s_r, s_h) \ge (p - 1) + 1 - p = 0 \implies \lambda' \ge D$;
   - Since $D \le m$ and $\lambda' \ge D$, every term satisfying $p v(C) > (p - 1) m + \lambda'$ satisfies $p v(C) > (p - 1) D + D = p D \implies v(C) > D$, and every term satisfying $v(C) > \lambda'$ satisfies $v(C) > D$;
   - For the linear $u$-term $\tilde c_{\mathrm{eff}} u = \pi_h (\tilde g_1 - z_2 \tilde a_1) u$: expanding $c_* = \partial_w H(v_2, w_2, z_2) = (\tilde g_1 - z_2 \tilde a_1) + \sum_{j \ge 2, p \nmid j} j (\tilde g_j - z_2 \tilde a_j) (w_2 - w_0)^{j - 1}$ around $w_0$ (note $p \mid j$ terms vanish identically in $\partial_w H$!), every $j \ge 2$ term has $p v((\tilde g_j - z_2 \tilde a_j)(w_2 - w_0)^{j-1}) \ge p \min(v(\tilde g_j), v(\tilde a_j)) + p(j - 1) h > (p - 1) m + \lambda$, and $p v(c_*) > (p - 1) m + \lambda$, so $p v(\tilde g_1 - z_2 \tilde a_1) > (p - 1) m + \lambda$, whence $p v(\tilde c_{\mathrm{eff}}) > (p - 1) m + \lambda' \ge p D \implies v(\tilde c_{\mathrm{eff}}) > D$!
   - Likewise, every higher $Z_0 \tilde a_k \pi_h^k u^k$ and $\pi_r \tilde a_k \pi_h^k \widetilde{Z} u^k$ term ($k \ge 2$) satisfies its separated-channel bound directly from $p v(\tilde a_k) + p(k - 1) h > (p - 1) m + \lambda$ ($p \nmid k$) and $v(\tilde a_k) + (k - p) h > \lambda$ ($p \mid k$), since $h \ge 0, r \ge 0, \lambda \ge 1$.
   Hence every $u$-term has valuation $\ge D$, reducing $v(H) > m$ on the box to the single rational valuation inequality $v(H(V, W_0, Z_0)) \ge D = (p - 1) m + \lambda - p v(a_1) + \varepsilon_D$ on the $2$-dimensional base variety $\{a(V, W_0) = 0\} \times \mathbb{A}^1_{Z_0}$, transferring by guarded $D = 2$ transfer and lifting back over $K_1$ by `P18(5)` Separated-Channel Extremality. $\blacksquare$
