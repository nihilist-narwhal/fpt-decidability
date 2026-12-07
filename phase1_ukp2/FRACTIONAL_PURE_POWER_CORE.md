# Phase 1C (`T17-PureFrob-Annulus-AllE`, `T17-PureFrob-DegP2`, `T17-DeepAdd-Annulus-DegP2`, & `T17-FracCore-Quartic-Decomp`): Attack on the Fractional Pure-Power Outcome-4 Core

> **Status & Honest Labels:**
> - **`Theorem T17-PureFrob-Annulus-AllE`** (`[Proved here]`, `[Verified on examples]`): Complete all-prime ($p \ge 2$), all-order ($e \ge 2$), arbitrary-rank, curve-varying-precision ($v(Q(z)(W^{p^e} - C(z))^N) \ge \widetilde{M}$) degree reduction $p^e \to p^a < p^e$ (or `T3`) on **every non-base `(A5)` annulus** ($\gamma_* \notin \Gamma_{K_1}$) via geometric-weight hull selection $w_j = (\frac{p}{p-1})^j \delta_j$, exact $G_{0, 0}^{(a)}$-centering on $Z^\circ = \{G_{0, 0}^{(a)}(z) = W_1^{p^{e-a}}\}$, and finite-degree non-monic Hensel factorization. Closes **100% of $e = 2$** on non-base annuli unconditionally inside $T_{\mathrm{imp}}$.
> - **`Theorem T17-PureFrob-DegP2`** (`[Proved here]`, `[Verified on examples]`): Complete **100% unconditional transfer** of all pure Frobenius-power degree-$p^2$ rows $v(Q(z)(W^{p^2} - C(z))^N) \ge \widetilde{M}$ (with arbitrary finite open curve valuation guards) across **every prime $p \ge 2$**, **every smooth geometrically integral curve $Z / K_1$**, **every ordered-group rank**, and **every nonstandard precision $\widetilde{M} \in \Gamma_{K_1, > 0}$** inside $T_{\mathrm{imp}} = \text{(A1)} + \text{(A2)} + \text{(A3)} + \text{(A4)} + \text{(A5)}$ (with `(A5)` invoked solely on $K_1$). Immediately closes the mixed Case 2-Sub regime at $a_1 = 0$ (Launchpad L133), Launchpad L406 ($H_k(X) = X^3 + (1 + t^{3k}) X$), and the $\log_2(K)$ shift-and-peel trap $W^4 - (Y^3 + t Y^2 + a_0) \equiv 0 \pmod{t^{4K}}$.
> - **`Theorem T17-DeepAdd-Annulus-DegP2`** (`[Proved here]`, `[Verified on examples]`): Complete **100% unconditional transfer** of all deep additive degree-$p^2$ rows $v(Q(z)(W^{p^2} + a_p(z) W^p + a_1(z) W - C(z))^N) \ge \widetilde{M}$ ($v(a_p(z_2)) > \frac{p-1}{p} M_{\mathrm{eff}}$, $v(a_1(z_2)) > \frac{p^2 - 1}{p^2} M_{\mathrm{eff}}$) on **every non-base `(A5)` annulus** ($\gamma_* \notin \Gamma_{K_1}$) across all primes $p \ge 2$ and arbitrary smooth curves $Z / K_1$.
> - **`Theorem T17-FracCore-Quartic-Decomp`** (`[Proved here]`, `[Verified on examples]`): Complete structural decomposition of the non-pure $p = 2, d = 4$ fractional pure-power core $F(z, W) = W^4 + a_3(z) W^3 + a_2(z) W^2 + a_1(z) W + a_0(z)$, proving exact reduction to `F2`-deep peeling ($\alpha_3 > 3\tau$), degree $2 < 4$ (`T17-VarPrec`, $v(R_0) \ge 4\tau$), or pure Frobenius-power (`T17-PureFrob-DegP2`, $v(a_3 u_2 G(z_2, u_2)) \ge 4\tau$) via the exact identity $F_1(z, U) = G(z, U)^2 + a_3(z) U \cdot G(z, U) + R_0(z)$, and isolating the **exact minimal surviving non-pure sub-obstruction** with a concrete witness.
> - **Remaining Sub-Obstructions** (`[Open]`): Explicitly isolated in §5 (O1: deep additive $a_p, a_1 \neq 0$ on unit-Jacobian charts; O2: mid-depth non-additive coupling $\tau < v(a_j) \le (1 - q_j / p^2) M_{\mathrm{req}}$; O3: lifting Theorem 2 from $e = 2$ to $e \ge 3$ on unit-Jacobian charts).
>
> Certified by the standalone zero-float, zero-import, `STRICT_AST8`-clean symbolic verifier [`notes/verify_core_t17_frac_pure_power.py`](../notes/verify_core_t17_frac_pure_power.py) (pending independent hostile audit).

---

## 0. Context & Target Core

By `Theorem T17-GaloisNormCollapse`, `Theorem T17-OptimalCut-VarPrec`, and `Theorem T17-AllDeg-BelowP2` ([`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`](ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md)), every monic polynomial $F(z, W) \in \mathcal{O}_1(Z)[W]$ of degree $1 \le d < p^2$ over an arbitrary smooth geometrically integral curve $Z / K_1$ with curve-varying precision $v(Q(z) F(z, W)^N) \ge \widetilde{M}$ transfers unconditionally inside $T_{\mathrm{imp}}$, as do 100% of Outcome-1, Outcome-3, and integral-slope Outcome-4 witnesses at $d = p^2$.

The **sole remaining Phase 1C obstruction** across all degrees $d \ge 1$ and all primes $p \ge 2$ is the **fractional pure-power Outcome-4 core**:
$$d = p^e \;\; (e \ge 2), \qquad \tau \notin \Gamma_{K_2} \; (\text{exact denominator } p^r,\; 1 \le r \le e),$$
$$v\bigl(F(z_2, w_2)\bigr) = p^e \tau \notin p^e \Gamma_{K_2}, \qquad v\bigl(D_W^{(j)} F(z_2, w_2)\bigr) > (p^e - j)\tau \;\; (\forall\, 1 \le j < p^e),$$
with curve-varying precision $v(Q(z_2) \cdot F(z_2, w_2)^N) \ge \widetilde{M}$ ($M_{\mathrm{req}} := (\widetilde{M} - v(Q(z_2)))/N > 0$).

Throughout, $K_1 \subseteq K_2$ is an embedding of models of $T_{\mathrm{imp}} = \text{(A1)} + \text{(A2)} + \text{(A3)} + \text{(A4)} + \text{(A5)}$ (arbitrary prime $p \ge 2$, arbitrary ordered-group rank, `(A5)` invoked solely on $K_1$, zero $\omega$-completeness, zero $\aleph_1$-saturation inside first-order transfer proofs, fine $v$ in all `(A2)`/`(A3)` calls).

---

## 1. Theorem T17-PureFrob-Annulus-AllE (Complete All-Order Non-Base Annulus Reduction) `[Proved here]`

### Theorem T17-PureFrob-Annulus-AllE
Fix any prime $p \ge 2$, any $e \ge 2$, any smooth geometrically integral curve $Z / K_1$, any $N \in \mathbb{Z}_{\ge 1}$, $\widetilde{M} \in \Gamma_{K_1, > 0}$, $Q \in K_1(Z)^\times$, and $C \in K_1(Z)$ regular and integral at $(z_2, w_2) \in Z(K_2) \times \mathcal{O}_{K_2}$ satisfying $0 \le v(Q(z_2)) < \widetilde{M}$ and
$$v\Bigl(Q(z_2) \cdot \bigl(w_2^{p^e} - C(z_2)\bigr)^N\Bigr) \;\ge\; \widetilde{M}$$
(plus any finite conjunction of open curve valuation guards at $z_2$). Put $M_{\mathrm{eff}} := (\widetilde{M} - v(Q(z_2))) / N > 0$. Suppose that after applying `(A5)` over $K_1$ to $(Z, D_0)$ (including $\operatorname{div}(C, Q)$, open guards, and the $p^e$-basis components $H_{r, s}$ below), $z_2$ lies on a **non-base `(A5)` annulus** $\{0 < v(U_1') < v(\tau') / 2\}$ (Type `(c)` half-annulus or Type `(b-iii)` punctured disc) with $\gamma_*' := v(U_1'(z_2)) \notin \Gamma_{K_1}$ and global linear adapted parameter $x \in K_1(Z)$ ($x = \pi_{\gamma_0} (U_1')^{m_x}(1 + \eta)$ with $m_x = \pm 1$).

Then the transfer of $(z_2, w_2)$ reduces unconditionally inside `(A1)+(A5)` to **either**:
1. an exact smooth curve point (closing immediately by **`T3`**), **or**
2. a strictly lower prime-power degree $p^a \le p^{e - 1} < p^e$ monic curve-varying-precision row $v(Q(z) \cdot G(z'', W)^N) \ge \widetilde{M}$ (or $v(Q(z) \cdot (W_1^{p^{e - j}} - G_{0, 0}^{(j)}(z))^{p^j N}) \ge \widetilde{M}$) on a smooth geometrically integral curve $Z'' / K_1$ with finite open curve valuation guards.

**Immediate Corollary ($e = 2$):** Every non-base `(A5)` annulus witness of $v(Q(z) \cdot (W^{p^2} - C(z))^N) \ge \widetilde{M}$ transfers **100% unconditionally** inside $T_{\mathrm{imp}}$ (reducing to `T3` or `Theorem T17-VarPrec`).

### Proof

#### Step 1. Annulus $p^{2e}$-Channel Purity Separation
Since $\{t^r x^s : 0 \le r, s < p^e\}$ is a global $p^e$-basis of $K_1(Z)$ over $K_1(Z)^{p^e}$, expand uniquely
$$C(z) \;=\; \sum_{r=0}^{p^e - 1} \sum_{s=0}^{p^e - 1} t^r x^s H_{r, s}(z)^{p^e} \qquad \bigl(H_{r, s} \in K_1(Z)\bigr).$$
Because every $H_{r, s}$ has zero zeros and poles on the sub-annulus, $v(H_{r, s}(z_2)) = \gamma_{r, s} + m_{r, s} \gamma_*'$ ($\gamma_{r, s} \in \Gamma_{K_1}$, $m_{r, s} \in \mathbb{Z}$), so
$$v\bigl(t^r x^s H_{r, s}(z_2)^{p^e}\bigr) \;=\; \bigl(r + s\gamma_0 + p^e \gamma_{r, s}\bigr) \;+\; \bigl(s m_x + p^e m_{r, s}\bigr)\gamma_*'.$$
By purity of $\Gamma_{K_1} \subseteq \Gamma_{K_2}$ ($\gamma_*' \notin \mathbb{Q} \otimes \Gamma_{K_1}$) and $m_x = \pm 1$, any tie between $(r, s)$ and $(r', s')$ forces $s m_x + p^e m_{r, s} = s' m_x + p^e m_{r', s'} \implies s \equiv s' \pmod{p^e} \implies s = s'$ and then $r \equiv r' \pmod{p^e} \implies r = r'$. Thus **all $p^{2e}$ channels have strictly pairwise distinct valuations at $z_2$**. In particular $v(H_{0, 0}(z_2)) \ge 0$ (automatic integrality).

Substitute $W = H_{0, 0}(z) + W_1$ (integral $w_{1, 2} = w_2 - H_{0, 0}(z_2) \in \mathcal{O}_{K_2}$) and set $C_1(z) := C(z) - H_{0, 0}(z)^{p^e}$. For each $j \in \{1, \dots, e\}$, write $C_1(z)$ in the $p^j$-basis $\{t^r x^s : 0 \le r, s < p^j\}$ of $K_1(Z)$ over $K_1(Z)^{p^j}$:
$$C_1(z) \;=\; G_{0, 0}^{(j)}(z)^{p^j} + \sum_{r_0 = 1}^{p^j - 1} t^{r_0} G_{r_0, 0}^{(j)}(z)^{p^j} + S^{(j)}(z), \qquad S^{(j)}(z) \;:=\; \sum_{p^j \nmid s} t^r x^s H_{r, s}(z)^{p^e},$$
and define the non-increasing profile
$$\Lambda^{(0)} := M_{\mathrm{eff}}, \qquad \Lambda^{(j)} := v\bigl(S^{(j)}(z_2)\bigr) \;\; (1 \le j \le e), \qquad \Lambda^{(e)} \le \Lambda^{(e - 1)} \le \dots \le \Lambda^{(1)}.$$

#### Step 2. Direct Exits ($\Lambda^{(j)} \ge M_{\mathrm{eff}}$)
- **Exit 1 ($\Lambda^{(e)} \ge M_{\mathrm{eff}}$):** Distinct mod-$p^e \Gamma_{K_2}$ cosets in $w_{1, 2}^{p^e} - \sum_{r=1}^{p^e - 1} t^r H_{r, 0}(z_2)^{p^e} \equiv S^{(e)}(z_2) \pmod{v \ge M_{\mathrm{eff}}}$ force $p^e v(w_{1, 2}) \ge M_{\mathrm{eff}}$, so $W_1 = 0$ ($W = H_{0, 0}(z)$) already satisfies $v(Q(z_2)(H_{0, 0}(z_2)^{p^e} - C(z_2))^N) \ge \widetilde{M}$, transferring in $1$ line by **`T3`**.
- **Exit 2 ($\Lambda^{(j)} \ge M_{\mathrm{eff}}$ for some $1 \le j \le e - 1$):** Distinct mod-$p^j \Gamma_{K_2}$ cosets in $(w_{1, 2}^{p^{e - j}} - G_{0, 0}^{(j)}(z_2))^{p^j} - \sum_{r_0 = 1}^{p^j - 1} t^{r_0} G_{r_0, 0}^{(j)}(z_2)^{p^j} \equiv S^{(j)}(z_2) \pmod{v \ge M_{\mathrm{eff}}}$ force $v(Q(z_2)(w_{1, 2}^{p^{e-j}} - G_{0, 0}^{(j)}(z_2))^{p^j N}) \ge \widetilde{M}$ together with the pure curve guards $v(Q (t^{r_0} (G_{r_0, 0}^{(j)})^{p^j})^N) \ge \widetilde{M}$ ($1 \le r_0 < p^j$) and $v(Q (S^{(j)})^N) \ge \widetilde{M}$. Conversely, any $(z_1, w_{1, 1})$ satisfying these guards and the degree-$p^{e-j}$ row recovers $v(Q(z_1)(w_1^{p^e} - C(z_1))^N) \ge \widetilde{M}$.

#### Step 3. Exact Channel Parity & Geometric-Weight Hull Selection
Assume now $\Lambda^{(e)} \le \dots \le \Lambda^{(1)} < M_{\mathrm{eff}}$. For every $1 \le j \le e$:
- Every $t^{r_0} G_{r_0, 0}^{(j)}(z_2)^{p^j}$ ($1 \le r_0 < p^j$) has $\gamma_*'$-slope divisible by $p^j$, whereas every channel in $S^{(j)}(z_2)$ has $\gamma_*'$-slope not divisible by $p^j$; by purity, no $t^{r_0} G_{r_0, 0}^{(j)}(z_2)^{p^j}$ can equal $\Lambda^{(j)}$. By distinct mod-$p^j \Gamma_{K_2}$ cosets, every $t^{r_0} G_{r_0, 0}^{(j)}(z_2)^{p^j}$ ($1 \le r_0 < p^j$) has valuation **strictly $> \Lambda^{(j)}$**, and
  $$p^j \cdot v\bigl(w_{1, 2}^{p^{e - j}} - G_{0, 0}^{(j)}(z_2)\bigr) \;=\; \Lambda^{(j)} \qquad (\text{in particular } \Lambda^{(j)} \in p^j \Gamma_{K_2}!).$$
- Whenever $\Lambda^{(j)} > \Lambda^{(j+1)}$ ($1 \le j \le e - 1$), the unique minimal channel $(r_*, s_*)$ of $S^{(j+1)}(z_2)$ satisfies $p^j \mid s_*$ and $p^{j+1} \nmid s_*$; since every $t^{r_0} G_{r_0, 0}^{(j)}(z_2)^{p^j}$ ($1 \le r_0 < p^j$) has valuation $> \Lambda^{(j)} > \Lambda^{(j+1)}$, necessarily **$p^j \mid r_*$** as well. Thus $(r_*, s_*) = (p^j r_1^*, p^j s_1^*)$ with $p \nmid s_1^*$, placing it inside $G_{0, 0}^{(j)}(z)$ and yielding the **exact derivative valuation**:
  $$v\Bigl(\frac{d G_{0, 0}^{(j)}}{d x}(z_2)\Bigr) \;=\; \frac{\Lambda^{(j+1)}}{p^j} - v(x(z_2)).$$
- By Lucas's Theorem ($\binom{s}{k} \equiv 0 \pmod p$ whenever $p^{m+1} \mid s$ and $k < p^{m+1}$), for every $k \ge 1$ with $p^m \le k < p^{m+1}$ ($m \ge 0$):
  $$v\bigl(D_x^{(k)} C_1(z_2)\bigr) \;\ge\; \Lambda^{(\min(m+1, e))} - k v(x(z_2)), \qquad v\bigl(D_x^{(k)} G_{0, 0}^{(j)}(z_2)\bigr) \;\ge\; \frac{\Lambda^{(\min(j + m + 1, e))}}{p^j} - k v(x(z_2)).$$

Define the step increments and geometric weights for $j \in \{0, 1, \dots, e - 1\}$:
$$\delta_j \;:=\; \frac{\Lambda^{(j)} - \Lambda^{(j+1)}}{p^j} \;\ge\; 0, \qquad w_j \;:=\; \left(\frac{p}{p - 1}\right)^j \delta_j \;=\; \frac{\Lambda^{(j)} - \Lambda^{(j+1)}}{(p - 1)^j}.$$
Since $\Lambda^{(0)} = M_{\mathrm{eff}} > \Lambda^{(1)}$, we have $w_0 > 0$. Let **$a \in \{0, 1, \dots, e - 1\}$ be the LARGEST index maximizing $w_j$** (so $w_a > 0$, $w_j \le w_a$ for all $j < a$, and $w_{a + r} < w_a$ strictly for all $r \ge 1$).

**Key Weight Lemma:** For every $1 \le m \le e - 1 - a$:
$$\sum_{r=1}^m p^r \delta_{a + r} \;<\; \delta_a \sum_{r=1}^m (p - 1)^r \;\le\; (p^m - 1)\delta_a.$$
*(Proof: $w_{a+r} < w_a \implies \delta_{a+r} < (\frac{p-1}{p})^r \delta_a \implies p^r \delta_{a+r} < (p-1)^r \delta_a$. Induction on $m \ge 1$: at $m = 1$, $p - 1 = p^1 - 1$; for $m \to m + 1$, $\sum_{r=1}^{m+1}(p-1)^r \le (p^m - 1) + (p-1)^{m+1} < (p^m - 1) + (p-1)p^m = p^{m+1} - 1$. $\square$)*

#### Step 4. Exit 3 ($a = 0$) — Direct $x$-Newton–Hensel Lift to $W^{p^e} = C(z)$
When $a = 0$, hold $w_{1, 2}$ fixed and apply $x$-Newton–Hensel (`L3(2)`) to $C_1(z) - w_{1, 2}^{p^e} = 0$ at $z_2$:
- $v(C_1(z_2) - w_{1, 2}^{p^e}) \ge M_{\mathrm{eff}}$ and $v(\partial_x C_1(z_2)) = \Lambda^{(1)} - v(x(z_2))$ exactly.
- For $2 \le k < p$: margin $\ge (k - 1)(M_{\mathrm{eff}} - \Lambda^{(1)}) > 0$.
- For $p^m \le k < p^{m+1}$ ($1 \le m \le e - 1$): margin $\ge (k - 1)\delta_0 - (\Lambda^{(1)} - \Lambda^{(m+1)}) \ge (p^m - 1)\delta_0 - \sum_{r=1}^m p^r \delta_r > 0$ by the Key Weight Lemma!
- For $k \ge p^e$: margin $\ge (k - 1)\delta_0 - (\Lambda^{(1)} - \Lambda^{(e)}) > (p^{e-1} - 1)\delta_0 - \sum_{r=1}^{e-1} p^r \delta_r > 0$.
- Step size $v(\Delta x) \ge M_{\mathrm{eff}} - \Lambda^{(1)} + v(x) > v(x)$, keeping the lifted root $z_2^*$ strictly inside the same sub-annulus (preserving $v(Q(z_2^*)) = v(Q(z_2))$ and all open guards). The smooth $K_2$-point $(z_2^*, H_{0,0}(z_2^*) + w_{1, 2})$ of $W^{p^e} - C(z) = 0$ lies on a smooth geometrically integral $K_1$-component (`L3(1)`) and transfers unconditionally by **`T3`**.

#### Step 5. Exit 4 ($a \ge 1$) — Smooth $G_{0, 0}^{(a)}$-Centering & Finite-Degree Non-Monic Hensel Drop $p^e \to p^a < p^e$
When $a \ge 1$, since $w_a > 0$, we have $\Lambda^{(a)} > \Lambda^{(a+1)}$ and $\delta_a > 0$. Hold $w_{1, 2}$ fixed and apply $x$-Newton–Hensel to $G_{0, 0}^{(a)}(z) - w_{1, 2}^{p^{e-a}} = 0$ at $z_2$:
- Residual valuation $= \Lambda^{(a)} / p^a$; exact $x$-derivative valuation $= \Lambda^{(a+1)} / p^a - v(x)$.
- For $2 \le k < p$: margin $\ge (k - 1)\delta_a > 0$.
- For $p^m \le k < p^{m+1}$ ($1 \le m \le e - 1 - a$): margin $\ge \frac{1}{p^a}((p^m - 1)p^a \delta_a - \sum_{r=1}^m p^{a+r}\delta_{a+r}) = (p^m - 1)\delta_a - \sum_{r=1}^m p^r \delta_{a+r} > 0$ by the Key Weight Lemma!
- For $k \ge p^{e-a}$: margin $> (p^{e-1-a} - 1)\delta_a - \sum_{r=1}^{e-1-a} p^r \delta_{a+r} > 0$.
- Step size $v(\Delta x) = \delta_a + v(x) > v(x)$.

Thus $z_2$ lifts to a **unique exact smooth $K_2$-point** $(z_2^\circ, w_{1, 2})$ on the smooth geometrically integral $K_1$-curve
$$Z^\circ \;:=\; \bigl\{ (z, W_1) \in Z \times \mathbb{A}^1 : G_{0, 0}^{(a)}(z) = W_1^{p^{e-a}} \bigr\}$$
with $z_2^\circ$ strictly inside the same sub-annulus and exact distance $v(x(z_2) - x(z_2^\circ)) = v(x(z_2^\circ)) + \delta_a$.

**Standard Truncation Degree $K_{\max}(p, e)$:** Since $w_j \le w_a$ for all $0 \le j < a$, we have $\Lambda^{(j)} - \Lambda^{(j+1)} \le (p - 1)^j w_a = \frac{(p - 1)^j p^a}{(p - 1)^a}\delta_a$, giving
$$M_{\mathrm{eff}} - \Lambda^{(a)} \;=\; \sum_{j=0}^{a-1}\bigl(\Lambda^{(j)} - \Lambda^{(j+1)}\bigr) \;\le\; K_1(p, a) \cdot \delta_a, \qquad K_1(p, a) \;:=\; \left(\frac{p}{p - 1}\right)^a \sum_{j=0}^{a-1} (p - 1)^j.$$
Combining with $\Lambda^{(a)} - \Lambda^{(e)} = p^a \delta_a + \sum_{r=1}^{e-1-a} p^{a+r}\delta_{a+r} < p^{e-1}\delta_a$ yields
$$M_{\mathrm{eff}} - \Lambda^{(e)} \;<\; \bigl(K_1(p, a) + p^{e - 1}\bigr) \delta_a.$$
Set the fixed standard integer $K_{\max} := \lceil K_1(p, a) \rceil + p^{e - 1}$ (note that at **$e = 2, a = 1$**, $K_1(p, 1) = \frac{p}{p-1} \le 2$, giving $2\Lambda^{(1)} - \Lambda^{(2)} \ge M_{\mathrm{eff}}$ directly for **all $p \ge 2$**, so every $k \ge 2$ term of $(G_{0, 0}^{(1)})^p$ and every $k \ge p$ term of $S^{(1)}$ already vanishes mod $B_{M_{\mathrm{eff}}}$ without non-monic factorization!).

On the sub-annulus, the purely algebraic finite-remainder Taylor identity (unit-Jacobian `(A5)` node equations, zero $\omega$-completeness) expands $-(w_{1, 2}^{p^e} - C_1(z))$ around $z_2^\circ$ in the rescaled variable $\widetilde{W} := D_x^{(1)} G_{0, 0}^{(a)}(z^\circ) \cdot (x(z) - x(z^\circ))$ (exact valuation $\tau_a := \Lambda^{(a)} / p^a \in \Gamma_{K_2}$) to degree $D_{\max} \le p^a K_{\max}$ with error $\ge \min(\Lambda^{(a)} + K_{\max}\delta_a,\; \Lambda^{(e)} + p^a K_{\max}\delta_a) \ge M_{\mathrm{eff}}$:
$$\widetilde{F}(z^\circ, \widetilde{W}) \;:=\; \widetilde{W}^{p^a} + \sum_{k=2}^{K_{\max}} c_{k p^a}(z^\circ) \widetilde{W}^{k p^a} + \sum_{k=1}^{K_{\max}} b_k(z^\circ) \widetilde{W}^k + b_0(z^\circ) \;\equiv\; 0 \pmod{B_{M_{\mathrm{eff}}}},$$
where $b_0(z^\circ) = S^{(a)}(z^\circ) + \sum_{r_0 = 1}^{p^a - 1} t^{r_0} G_{r_0, 0}^{(a)}(z^\circ)^{p^a}$ ($v(b_0(z_2^\circ)) = \Lambda^{(a)}$).
- Every $b_k \widetilde{W}^k$ ($k \ge 1$) has valuation $\ge \Lambda^{(a)} + k \delta_a > \Lambda^{(a)}$.
- Every $c_{k p^a} \widetilde{W}^{k p^a}$ ($k \ge 2$, with $p^m \le k < p^{m+1}$) has valuation $\ge \Lambda^{(\min(a+m+1, e))} + k p^a \delta_a > \Lambda^{(a)}$ strictly by the Key Weight Lemma!
- Hence $\widetilde{F}(z_2^\circ, \pi_{\tau_a} U) / \pi_{\tau_a}^{p^a} \equiv U^{p^a} + \bar c_0 \pmod{\mathfrak{m}_{K_2}}$ ($\bar c_0 \in \mathbb{F}_p^\times$) has **exact monic residue degree $p^a < p^e$**!

By non-monic Hensel factorization in $\mathcal{O}_{K_2}[U]$ (ordinary Hensel, zero $\omega$-completeness), $\widetilde{F}(z^\circ, \widetilde{W}) = G_{\mathrm{in}}(z'', \widetilde{W}) \cdot G_{\mathrm{out}}(z'', \widetilde{W})$ on the smooth étale factorization curve $Z'' \to Z^\circ$, where $G_{\mathrm{in}}$ is **monic integral of degree $p^a \le p^{e-1} < p^e$** (all roots of valuation $\tau_a$) and $G_{\mathrm{out}}$ satisfies $v(c_{\mathrm{out}, 0}) = 0$ and $p^a v(c_{\mathrm{out}, j}) + j \Lambda^{(a)} > 0$ ($\forall j \ge 1$). Keeping the finite open curve guards on $Z''$ (sub-annulus membership, strict leading-channel dominance of $S^{(j)}$, weight-maximality $w_a$, and the $G_{\mathrm{in}}/G_{\mathrm{out}}$ coefficient bounds):
- Any transferred $(z_1'', \widetilde{W}_1)$ with $v(Q(z_1^\circ) G_{\mathrm{in}}(z_1'', \widetilde{W}_1)^N) \ge \widetilde{M}$ automatically satisfies $v(\widetilde{W}_1) \ge \Lambda_1^{(a)} / p^a$ (else $\widetilde{W}_1^{p^a}$ uniquely dominates $G_{\mathrm{in}}$ below $\Lambda_1^{(a)} < M_{\mathrm{eff}}^{(1)}$), forcing $v(G_{\mathrm{out}}(z_1'', \widetilde{W}_1)) = 0$ and $v(\widetilde{F}(z_1^\circ, \widetilde{W}_1)) \ge M_{\mathrm{eff}}^{(1)}$.
- Putting $\Delta_{x, 1} := \widetilde{W}_1 / D_x^{(1)} G_{0, 0}^{(a)}(z_1^\circ)$ gives $v(\Delta_{x, 1}) \ge v(x(z_1^\circ)) + \delta_{a, 1} > v(x(z_1^\circ))$, so Hensel lifts $z_1^\circ \mapsto z_1 \in Z(K_1)$ uniquely on the same sub-annulus with $x(z_1) = x(z_1^\circ) + \Delta_{x, 1}$, $v(Q(z_1)) = v(Q(z_1^\circ))$, and $w_1 := H_{0, 0}(z_1) + w_{1, 1} \in \mathcal{O}_{K_1}$ solving $v(Q(z_1)(w_1^{p^e} - C(z_1))^N) \ge \widetilde{M}$. $\blacksquare$

---

## 2. Theorem T17-PureFrob-DegP2 (Complete Unconditional All-Prime Transfer for $W^{p^2} - C(z)$ on Arbitrary Smooth Curves) `[Proved here]`

### Theorem T17-PureFrob-DegP2
Let $p \ge 2$ be **any** prime, $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (arbitrary rank, `(A5)` invoked only on $K_1$), $Z / K_1$ **any** smooth geometrically integral curve (arbitrary genus, no unit-Jacobian chart assumption), $N \in \mathbb{Z}_{\ge 1}$, $\widetilde{M} \in \Gamma_{K_1, > 0}$, $Q \in K_1(Z)^\times$, and $C \in K_1(Z)$ regular and integral at $(z_2, w_2) \in Z(K_2) \times \mathcal{O}_{K_2}$ with $v(Q(z_2)) \ge 0$ and
$$v\Bigl(Q(z_2) \cdot \bigl(w_2^{p^2} - C(z_2)\bigr)^N\Bigr) \;\ge\; \widetilde{M}$$
(together with any finite conjunction of open curve valuation guards at $z_2$). Then there exists $(z_1, w_1) \in Z(K_1) \times \mathcal{O}_{K_1}$ preserving all open guards with $v(Q(z_1) \cdot (w_1^{p^2} - C(z_1))^N) \ge \widetilde{M}$.

### Proof

If $v(Q(z_2)) \ge \widetilde{M}$, take $w_1 = 0$ and transfer by `T3`. Assume $0 \le v(Q(z_2)) < \widetilde{M}$. Apply `(A5)` over $K_1$ to $(Z, D_0)$ including $\operatorname{div}(C, Q)$ and all open-guard functions.
- If $z_2$ lands on a **non-base `(A5)` annulus** ($\gamma_*' \notin \Gamma_{K_1}$ — which is forced automatically whenever $v(Q(z_2)) \notin \Gamma_{K_1}$!): `Theorem T17-PureFrob-Annulus-AllE` ($e = 2$) closes **100% unconditionally**.
- Otherwise $z_2$ lands on a **unit-Jacobian chart** (Live Types `(a)`, `(b-i)` frozen to $P_q \implies \mathrm{UKP}_1$, `(b-ii)`, or `(c)` at base radius $\gamma_* \in \Gamma_{K_1}$), where $v(Q(z_2)) \in \Gamma_{K_1}$ and hence $M := \lceil (\widetilde{M} - v(Q(z_2))) / N \rceil_{\Gamma_1} \in \Gamma_{K_1, > 0}$ is a **base precision**! Pinning $Q$ and all open-guard functions at their joint zero-cancellation center (matching one extra leading residue digit if $\delta_{\text{guard}} \in \Gamma_{K_1}$ fixes all open guards identically on the entire subdisk; if $\delta_{\text{guard}} \notin \Gamma_{K_1}$, return to Theorem 1; if $\delta_{\text{guard}} \ge M$, freeze at the base center $\implies \mathrm{UKP}_1$) reduces to the **unguarded unit-Jacobian chart row** $v(w_2^{p^2} - C(q_2)) \ge M$ ($M \in \Gamma_{K_1, > 0}$).

We close this in two clean stages: **Stage I (Unit-Jacobian Curve $\to$ Polynomial Truncation)** and **Stage II (Complete Polynomial Engine on $\mathbb{A}^1_Y$)**.

---

### Stage I: Unit-Jacobian Curve Reduction to Polynomials on $\mathbb{A}^1_V$

On the unit-Jacobian chart ($P(X, Y) = 0, v(P_X) = 0$, integral regular $C$ with unit chart denominator), iterate the $p$-basis split twice:
$$C = G_0^p + \sum_{r=1}^{p-1} t^r G_r^p + S^{(1)}, \qquad G_0 = H_0^p + \sum_{r=1}^{p-1} t^r H_r^p + S^{(2)}.$$
Substitute $W = H_0(q) + W_1$, setting $G_0^{\text{new}} := G_0 - H_0^p$ and $C_1 := C - H_0^{p^2}$. Put
$$\Lambda_1 := \min\bigl(M,\; v(S^{(1)}(q_2))\bigr), \qquad \Lambda_2 := \min\bigl(\Lambda_1,\; p\,v(S^{(2)}(q_2))\bigr).$$
By distinct mod-$p\Gamma_{K_2}$ cosets: $p\,v(w_{1,2}^p - G_0^{\text{new}}(q_2)) \ge \Lambda_1$, $r + p\,v(G_r(q_2)) \ge \Lambda_1$ ($1 \le r < p$), $p^2 v(w_{1,2}) \ge \Lambda_2$, and $p(r + p\,v(H_r(q_2))) \ge \Lambda_2$.
- **If $\Lambda_1 = M$:** $v(w_{1,2}^p - G_0^{\text{new}}(q_2)) \ge \lceil M / p \rceil$ with open curve guards $v(S^{(1)}(q)) \ge M$ and $r + p\,v(G_r(q)) \ge M$ ($1 \le r < p$), closing in $1$ line by **`T17-Monic-DegP`**.
- **Assume $\Lambda_1 < M$:** Jointly pin the polynomial numerator resultants of $S^{(1)}, (S^{(1)})', G_r, S^{(2)}, (S^{(2)})', H_r$ ($1 \le r < p$) and $Y^p - Y$ (`CONSTANT_SLOPE_CURVE_TRANSFER.md` §2), yielding base center $u \in \mathcal{O}_{K_1}$ and radius $\delta = v(y_2 - u) \ge 1$. By the Euler identity (`CONSTANT_SLOPE_CURVE_TRANSFER.md` §3):
  $$d_1' := v\bigl((S^{(1)})'(q_2)\bigr) \le \Lambda_1 + (p - 2)\delta, \qquad d_2' := v\bigl((S^{(2)})'(q_2)\bigr) \le \frac{\Lambda_2}{p} + (p - 2)\delta \;\; (\text{if } \Lambda_2 < \Lambda_1).$$
  - **Curve Exit A ($Y$-NH on $w_{1,2}^{p^2} - C_1(q) = 0$):** Whenever $(p - 1)M - p\Lambda_1 + \Lambda_2 > p(p - 1)\delta$ AND $M - \Lambda_1 > 2(p - 1)\delta$, every $j \ge 2$ Taylor margin is strictly positive ($2 \le j < p$: $(j - 1)(M - \Lambda_1) - j(p - 1)\delta > 0$; $j \ge p$: $((p-1)M - p\Lambda_1 + \Lambda_2 - p(p-1)\delta) + (j - p)(M - \Lambda_1 - (p-1)\delta) > 0$) and $v(\Delta Y) > \delta$, lifting smoothly to $W_1^{p^2} = C_1(q) \implies$ **`T3`**.
  - **Curve Exit B ($G_0^{\text{new}}$-Centering):** Whenever Curve Exit A fails AND $\frac{\Lambda_1 - \Lambda_2}{p} > 4 p(p - 1)\delta$, $Y$-NH on $G_0^{\text{new}}(q) = w_{1,2}^p$ lifts $q_2 \mapsto q_2^\circ$ on $Z^\circ = \{G_0^{\text{new}}(q) = W_1^p\}$ with $\rho := v(\Delta Y) - \delta > \frac{7}{8}\frac{\Lambda_1 - \Lambda_2}{p}$ (note: even if $p\,v(w_{1,2}^p - G_0^{\text{new}}(q_2)) > \Lambda_1$, $\rho$ is only larger!). Since Exit A failed, $M - \Lambda_2 \le \frac{p}{p-1}(\Lambda_1 - \Lambda_2) + p\delta$ (if $(p-1)M - p\Lambda_1 + \Lambda_2 \le p(p-1)\delta$; if $M - \Lambda_1 \le 2(p-1)\delta$, $M - \Lambda_2 \le (\Lambda_1 - \Lambda_2) + 2(p-1)\delta$ is even smaller!). Thus $3 p \rho > M - \Lambda_2$ for all $p \ge 2$ (and $2 p \rho > M - \Lambda_2$ for $p \ge 3$), so expanding in $\widetilde{W} := (G_0^{\text{new}})'(q^\circ)\Delta Y$ truncates at degree $\le 3 p$ with error $\ge M$; on the ball $\{v(\widetilde{W}) \ge \Lambda_1 / p\}$, every term of degree $> p$ has valuation strictly $> \Lambda_1$, so non-monic Hensel factorization $\widetilde{F} = G_{\mathrm{in}} G_{\mathrm{out}}$ ($\deg G_{\mathrm{in}} = p < p^2$) closes unconditionally by **`T17-Monic-DegP`**!
  - **Truncation Exit (Both Exits A & B Fail):** Combining failure of Exit A and $\Lambda_1 - \Lambda_2 \le 4 p^2(p - 1)\delta$ gives
    $$M - \Lambda_2 \;\le\; C_p \cdot \delta, \qquad C_p \;:=\; p(4 p^2 + 1).$$
    Applying `CONSTANT_SLOPE_CURVE_TRANSFER.md` §4 with standard truncation degree $L_g := d_g + C_p$ to $g \in \{S^{(1)}, G_r, S^{(2)}, H_r\}$ yields a base radius $1 \le \beta \le \delta$ such that on the base disk $Y = u + \pi_\beta V$ ($V \in \mathcal{O}_{K_1}$), $C_1(q)$ agrees modulo $B_M$ with an integral polynomial $P(V) \in \mathcal{O}_{K_1}[V]$! Thus we reduce to Stage II: $W_1^{p^2} - P(V) \equiv 0 \pmod{B_M}$ on $\mathcal{O}_{K_1}^2$.

---

### Stage II: Complete Polynomial Engine (`T17-PureFrob-Poly-DegP2`) for $W^{p^2} - P(Y) \equiv 0 \pmod{B_M}$

Let $P(Y) \in \mathcal{O}_{K_1}[Y]$ have arbitrary degree $D$, $M \in \Gamma_{K_1, > 0}$, and $(y_2, w_2) \in \mathcal{O}_{K_2}^2$ satisfy $v(w_2^{p^2} - P(y_2)) \ge M$.

#### Step II.1. Peeling-Invariant Joint `L3(3)` Pinning of $D_Y^{(1)} P$ and $D_Y^{(p)} P$
Apply `L3(3)` joint pinning to the TWO polynomials $D_Y^{(1)} P(Y)$ and $D_Y^{(p)} P(Y)$ at $y_2$, obtaining base center $u \in \mathcal{O}_{K_1}$ and radius $\delta := v(y_2 - u) \ge 0$.
- If $\delta \ge M$: freeze $Y = u \in \mathcal{O}_{K_1} \implies$ close in $1$ line by $\mathrm{UKP}_1$.
- If $\delta \notin \Gamma_{K_1}$: $Y - u$ has non-base valuation $\delta \notin \Gamma_{K_1} \implies$ close unconditionally by **Theorem 1**.
- Assume $\delta \in \Gamma_{K_1}$ and $0 \le \delta < M$. Substitute $Y = u + \pi_\delta V$ ($v(V_2) = 0$) and peel $P(u + \pi_\delta V) = \widetilde{H}_0(V)^{p^2} + \widetilde{P}_1(V)$ ($W = \widetilde{H}_0(V) + W_1$). Decompose $\widetilde{P}_1(V)$ uniquely into its three orthogonal parts:
  $$\widetilde{P}_1(V) \;=\; \underbrace{\sum_{r=1}^{p^2 - 1} t^r B_r(V)^{p^2}}_{\text{Part 1}} \;+\; \underbrace{\sum_{r=0}^{p-1} t^r \widetilde{S}_r^{(2)}(V)^p}_{\text{Part 2}} \;+\; \underbrace{\widetilde{S}^{(1)}(V)}_{\text{Part 3}},$$
  where $\widetilde{S}^{(1)}$ and each $\widetilde{S}_r^{(2)}$ have only $p \nmid \deg_V$ monomials. Define the three Gauss invariants:
  $$\mu_1 := v_{\mathrm{G}}\bigl(\widetilde{S}^{(1)}\bigr), \qquad \mu_2 := \min_{0 \le r < p}\Bigl(r + p\,v_{\mathrm{G}}\bigl(\widetilde{S}_r^{(2)}\bigr)\Bigr), \qquad \mu_3 := \min_{1 \le r < p^2}\Bigl(r + p^2 v_{\mathrm{G}}\bigl(B_r - B_r(0)\bigr)\Bigr).$$
  Because $D_V^{(1)}(\widetilde{H}_0(V)^{p^2}) = D_V^{(p)}(\widetilde{H}_0(V)^{p^2}) = 0$ identically, $D_V^{(1)} \widetilde{P}_1(V) = \pi_\delta (D_Y^{(1)} P)(u + \pi_\delta V)$ and $D_V^{(p)} \widetilde{P}_1(V) = \pi_\delta^p (D_Y^{(p)} P)(u + \pi_\delta V)$ have **zero cancellation at $V_2$**! By the Gauss Euler identity $v_{\mathrm{G}}(S') = v_{\mathrm{G}}(S)$ (for any $p \nmid \deg_V$ polynomial $S$):
  1. $v(D_V^{(1)} \widetilde{P}_1(V_2)) = v_{\mathrm{G}}((\widetilde{S}^{(1)})') = \mu_1$ **exactly** (zero $+\delta$ penalty!).
  2. Whenever $\mu_2 < \mu_1$: $v(D_V^{(p)} \widetilde{P}_1(V_2)) = v_{\mathrm{G}}(D_V^{(p)} \widetilde{P}_1) = \mu_2$ **exactly**, and the unique $r_* \in \{0, \dots, p - 1\}$ attaining $\mu_2$ satisfies $r_* + p\,v((\widetilde{S}_{r_*}^{(2)})'(V_2)) = \mu_2$ **exactly**!

#### Step II.2. The Four Exhaustive Cases on $(\mu_1, \mu_2, \mu_3)$
- **Case 1 ($\mu_1 \ge M$):** $\widetilde{S}^{(1)}(V) \equiv 0 \pmod{B_M}$ identically on $\mathcal{O}_{K_1}$ $\implies$ 100% pure $p$-divisible $\implies$ closes in $1$ line by **`T17-A(i)` / `FROBENIUS_SPLIT_TRANSFER.md`** (`T15`).
- **Case 2 ($\mu_1 < M$, $(p-1)M - p\mu_1 + \mu_2 > 0$, AND $(p^2 - 1)M - p^2\mu_1 + \mu_3 > 0$):** $V$-Newton–Hensel on $W_1^{p^2} - \widetilde{P}_1(V) = 0$ fires at $V_2$ for **every** $j \ge 2$ ($2 \le j < p$: $(j-1)(M - \mu_1) > 0$; $p \le j < p^2$: $((p-1)M - p\mu_1 + \mu_2) + (j - p)(M - \mu_1) > 0$; $j \ge p^2$: $((p^2 - 1)M - p^2\mu_1 + \mu_3) + (j - p^2)(M - \mu_1) > 0$) with $v(\Delta V) \ge M - \mu_1 > 0$, closing by **`T3`**.
- **Case 3 ($\mu_1 < M$, $p\mu_1 \ge (p-1)M + \mu_2$, AND $(p-1)\mu_1 - p\mu_2 + \mu_3 > 0$ — Universal $\widetilde{G}_{r_*}$-Centering for ALL $0 \le r_* < p$!):**
  Here $\mu_2 < \mu_1 < M$ and $2\mu_1 - \mu_2 \ge M$ for all $p \ge 2$. Write $\widetilde{G}_{r_*}(V) := \widetilde{S}_{r_*}^{(2)}(V) + \sum_{q=0}^{p-1} t^q B_{r_* + p q}(V)^p$ ($B_0 := 0$). At $V_2$: $v(\widetilde{G}_{r_*}(V_2) - w_{1,2}^p \mathbf{1}_{r_*=0}) \ge (\mu_1 - r_*)/p$, $v(\widetilde{G}_{r_*}'(V_2)) = (\mu_2 - r_*)/p$ exactly, and every $k \ge 2$ $V$-NH margin of $\widetilde{G}_{r_*}(V) = w_{1,2}^p \mathbf{1}_{r_*=0}$ is strictly positive ($2 \le k < p$: $(k-1)(\mu_1 - \mu_2)/p > 0$; $k \ge p$: $\frac{1}{p}((k-1)\mu_1 - k\mu_2 + \mu_3) \ge \frac{1}{p}((p-1)\mu_1 - p\mu_2 + \mu_3) > 0$). Thus $V_2$ lifts smoothly to $V_2^\circ$ with $v(\Delta V) \ge (\mu_1 - \mu_2)/p > 0$:
  - Expanding $W_1^{p^2} - \widetilde{P}_1(V_2^\circ + \Delta V)$ in $\Delta V$: every $k \ge 2$ term of Part 2 (val $\ge 2\mu_1 - \mu_2 \ge M$), every $k \ge p$ term of Part 3 (val $\ge 2\mu_1 - \mu_2 \ge M$), and every $k \ge 2$ term of Part 1 (val $\ge \mu_3 + 2p(\mu_1 - \mu_2) = ((p-1)\mu_1 - p\mu_2 + \mu_3) + \mu_1 + p(\mu_1 - \mu_2) > M$) vanishes mod $B_M$! The sole surviving $k = 1$ term of Part 1 has valuation $\ge \mu_3 + p(\mu_1 - \mu_2) = \mu_1 + ((p-1)\mu_1 - p\mu_2 + \mu_3) > \mu_1$ strictly!
  - **If $r_* = 0$:** $V_2^\circ$ lies on the smooth curve $Z^\circ = \{\widetilde{G}_0(V) = W_1^p\}$, and non-monic Hensel factorization in $\widetilde{W} = \widetilde{G}_0'(V^\circ)\Delta V$ ($\deg G_{\mathrm{in}} = p < p^2$) closes unconditionally by **`T17-Monic-DegP`**.
  - **If $1 \le r_* < p$:** $V_2^\circ \in \mathcal{O}_{K_1}$ is an **exact base constant** (by `L3(1)`, since $\widetilde{G}_{r_*}(V) = 0$ has $K_1$-coefficients!). Rescaling $\Delta V = \pi_h U$ ($h = \lfloor (\mu_1 - \mu_2)/p \rfloor_{\Gamma_1}$) and dividing by the nonzero base constant $A_p := \sum_{i=0}^{p-1} t^i (\widetilde{G}_i'(V_2^\circ))^p$ ($v(A_p) = \mu_2$) yields a non-monic degree-$p^2$ polynomial in $U$ over $\mathbb{A}^1_{W_1}$ (after 1-var `L2(2)` ball restriction on $W_1^{p^2} - c_0$) whose $U^p$ coefficient is $1$ and $U^{p^2}$ coefficient lies in $\mathfrak{m}_{K_1}$; non-monic Hensel factorization in $U$ ($\deg_U G_{\mathrm{in}} = p < p^2$) closes unconditionally by **`T17-Monic-DegP`**! *(At $p = 2$, if $k = 1$ of Part 1 also vanishes mod $B_M$, it is already 100% additive $\implies$ `T1` — closing $W^4 - (Y^3 + t Y^2 + a_0) \equiv 0 \pmod{t^{4K}}$ in 1 step!)*
- **Case 4 (Cases 1–3 All Fail — Forced $\mu_3 < \min(\mu_1, \mu_2) < M$ & Collapse to $F_{\mathrm{lin}}$):**
  Since $w_{1,2}^{p^2} - \sum_{r=1}^{p^2 - 1} t^r B_r(V_2)^{p^2} \equiv \sum_{r=0}^{p-1} t^r \widetilde{S}_r^{(2)}(V_2)^p + \widetilde{S}^{(1)}(V_2) \pmod{B_M}$, distinct mod-$p^2 \Gamma_{K_2}$ cosets give $r + p^2 v(B_r(V_2)) \ge \min(\mu_1, \mu_2)$ for all $1 \le r < p^2$.
  Jointly pin $B_1(V), \dots, B_{p^2 - 1}(V)$ via `L3(3)` at $V_2$, obtaining base center $c_* \in \mathcal{O}_{K_1}$ and radius $\delta_* := v(V_2 - c_*) > 0$ (if $\delta_* \notin \Gamma_{K_1}$, Theorem 1 closes; if $\delta_* \ge M$, freeze at $c_* \implies \mathrm{UKP}_1$).
  Substitute $V = c_* + \pi_{\delta_*} U$ ($v(U_2) = 0$) and re-peel $\widetilde{H}_0^{\text{new}}(U)^{p^2}$. By the subdisk Gauss sandwich (since $D_V^{(1)} \widetilde{P}_1$ and $D_V^{(p)} \widetilde{P}_1$ already had zero cancellation at $V_2$), the new invariants satisfy:
  $$\mu_1^{\text{new}} = \mu_1 + \delta_*, \qquad \mu_2^{\text{new}} = \mu_2 + p\delta_* \; (\text{if } < \mu_1^{\text{new}}),\qquad \mu_3^{\text{new}} \ge \min(\mu_1, \mu_2)$$
  *(the non-constant part of $B_r^{\text{new}}(U)$ has $v_{\mathrm{G}} \ge \min(\mu_1, \mu_2)$ from $B_r(c_* + \pi_{\delta_*} U)$ and $\ge \min(\mu_1, \mu_2) + p^2 \delta_*$ from leaked Part 2/Part 3 terms)*.
  Check Cases 1, 2, 3 on $(\mu_1^{\text{new}}, \mu_2^{\text{new}}, \mu_3^{\text{new}})$: if any fires, we are done! If **all three still fail**, then:
  - *Subcase (4a) ($\mu_2^{\text{new}} \ge \mu_1^{\text{new}}$):* $(p^2 - 1)(M - \mu_1^{\text{new}}) \le \mu_1^{\text{new}} - \mu_3^{\text{new}} \le p\delta_* \implies M - \mu_1^{\text{new}} \le \frac{p}{p^2 - 1}\delta_* < \delta_*$ ($\forall p \ge 2$). Hence every $k \ge 2$ term of Part 3 (val $\ge \mu_1 + 2\delta_* = \mu_1^{\text{new}} + \delta_* > M$) and every $k \ge 2$ term of Part 2 (val $\ge \mu_2^{\text{new}} + p\delta_* > M$) vanishes strictly past $M$!
  - *Subcase (4b) ($\mu_2^{\text{new}} < \mu_1^{\text{new}}$):* From $(p-1)(\mu_1 + \delta_*) - p(\mu_2 + p\delta_*) + \mu_2 \le 0$ we get $(p-1)(\mu_1 - \mu_2) \le (p^2 - p + 1)\delta_*$, and from $p\mu_1^{\text{new}} \ge (p-1)M + \mu_2^{\text{new}}$ we get $M - \mu_1^{\text{new}} \le \frac{p}{(p-1)^2}\delta_*$.
    - For $p \ge 3$: $\frac{p}{(p-1)^2} \le \frac{3}{4} < 1$, so every $k \ge 2$ of Part 3 (val $\ge \mu_1^{\text{new}} + \delta_* > M$) and every $k \ge 2$ of Part 2 (val $\ge \mu_2^{\text{new}} + p\delta_* > M$, since $p^2 - 3p + 1 \ge 1$) vanishes past $M$!
    - For $p = 2$: $M - \mu_1^{\text{new}} \le 2\delta_*$ and $\mu_1^{\text{new}} - \mu_2^{\text{new}} \le 2\delta_*$, so every $k \ge 3$ of Part 3 ($\ge \mu_1^{\text{new}} + 2\delta_* \ge M$) and every $k \ge 3$ of Part 2 ($\ge \mu_2^{\text{new}} + 4\delta_* \ge M$) vanishes mod $B_M$, while $k = 2$ of Part 3 enters the linear Part 2 slot $(e_r U)^2$ and $k = 2$ of Part 2 enters Part 1!

  Thus in **all** surviving subcases, the entire equation collapses mod $B_M$ to the **linear-plus-Part-1 normal form**:
  $$F_{\mathrm{lin}}(U, W_1) \;=\; W_1^{p^2} - \sum_{r=1}^{p^2 - 1} t^r B_r(U)^{p^2} - \sum_{r=0}^{p-1} t^r (e_r U)^p - d_1 U - c_0 \;\equiv\; 0 \pmod{B_M}.$$

#### Step II.3. Lemma T17-Flin-DegreeDrop (Complete Closure of $F_{\mathrm{lin}}$) `[Proved here]`
We close $F_{\mathrm{lin}}(U, W_1) \equiv 0 \pmod{B_M}$ unconditionally by strong induction on $N := \sum_{B_r \text{ non-add}} \deg B_r$ (after discarding all monomials of $t^r B_r(U)^{p^2}$ of valuation $\ge M$):
- **Base case ($N = 0$, or $v(d_1) \ge M$):** If $v(d_1) \ge M$, pure $p$-divisible $\implies$ `T17-A(i)` (`T15`). If $N = 0$, every $B_r(U)$ is purely additive in $U$, so $F_{\mathrm{lin}}(U, W_1)$ is 100% additive $\implies$ closes in $1$ call to **`T1` (`(A3)`)**!
- **Inductive step ($N \ge 2$, $\mu_1 := v(d_1) < M$):** Absorb $c_0$ into $W_1$ and $B_r(0)$, and jointly pin ALL Hasse derivatives $D_U^{(k)} B_r(U)$ ($1 \le r < p^2, 0 \le k \le \deg B_r$) via `L3(3)` at $U_2$, yielding base center $c_3 \in \mathcal{O}_{K_1}$ and radius $\delta_3 := v(U_2 - c_3)$ (if $\delta_3 \notin \Gamma_{K_1}$, Theorem 1 closes; if $\delta_3 \ge M$, freeze at $c_3 \implies \mathrm{UKP}_1$). Rescale $U = c_3 + \pi_{\delta_3} \widehat{U}$ ($v(\widehat{U}_2) = 0$, residue $\bar u_2 \in \mathbb{F}_p^\times$), absorb the constant $d_1 c_3 + \sum t^i e_i^p c_3^p$ into $W_1$ and $\widehat{B}_r(0)$, and put $\hat\mu_1 := \mu_1 + \delta_3$, $\hat\mu_2 := \mu_2 + p\delta_3$ (if $\hat\mu_1 \ge M$, `T17-A(i)` closes!).
  - **Lucas Multiplicity Drop:** For every non-additive $\widehat{B}_r(\widehat{U})$ of non-power-of-$p$ degree $d = p^a m$ ($p \nmid m, m \ge 2$), the multiplicity $m_r$ of $\bar u_2$ in $\overline{\widehat{B}_r(\widehat{U}) / \pi_{v_{\mathrm{G}}(\widehat{B}_r)}}$ satisfies **$m_r < d$ strictly** (otherwise $D_{\widehat{U}}^{(d - p^a)} B_r(c_3 + \pi_{\delta_3} \widehat{U}) / \pi_{v_{\mathrm{G}}} \equiv c_d m (\widehat{U} - \bar u_2)^{p^a} \pmod{\mathfrak{m}}$, contradicting zero cancellation of $D_U^{(d - p^a)} B_r$ at $U_2$!).
  - Shift $\widehat{U} = \bar u_2 + \Delta$ ($v(\Delta_2) = \delta_4 \ge 1$) and absorb the constant at $\bar u_2$ into $W_1$ and $\widehat{B}_r(\bar u_2)$. Let $m_* \ge 1$ be the lowest non-constant valuation-minimal degree across the tightest $\widehat{B}_r$, and split into two exhaustive regimes:
    - **Regime II ($(p-1)M - p\hat\mu_1 + \hat\mu_2 \le 0$):** Put $E_2 := \hat\mu_1 - \hat\mu_2 > 0$ (so $M \le \hat\mu_2 + \frac{p}{p-1} E_2$) and $g := \hat\mu_2 - \min_r(r + p^2 v_{\mathrm{G}}(\widehat{B}_r^{\circ}))$. If $g \le 0$, Direct Exit 2 ($\widetilde{G}_{r_*}$-centering + non-monic degree-$p$ Hensel factorization) fires immediately! For $g > 0$, we have $p^2 m_* \delta_4 \ge g + \min(\frac{p}{p-1} E_2, E_2 + \delta_4, p\delta_4)$:
      - *If $\delta_4 \ge \frac{E_2}{p - 1}$:* $-g + p^2(m_* + 1)\delta_4 \ge \frac{p}{p-1} E_2 + p^2 \delta_4 > M - \hat\mu_2$, so every monomial of degree $d > m_*$ vanishes strictly past $M$ (**strictly dropping $N$**)!
      - *If $\delta_4 < \frac{E_2}{p - 1}$:* $(p^2 m_* - p)\delta_4 \ge g$. For every $1 \le k \le m_*$, the $\widetilde{G}_{r_*}$-centering margin (using residual $\ge (\hat\mu_1 + \delta_4 - r_*)/p$) satisfies
        $$(p k - 1)(E_2 + \delta_4) - g + p^2(m_* - k)\delta_4 \;\ge\; (p k - 1)\bigl(E_2 - (p - 1)\delta_4\bigr) \;>\; 0,$$
        and for $k > m_*$, $(p k - 1)(E_2 + \delta_4) - g > p^2 \delta_4 > 0$! Hence Direct Exit 2 ($\widetilde{G}_{r_*}$-centering) fires unconditionally $\implies$ **`T17-Monic-DegP`**!
    - **Regime I ($(p-1)M - p\hat\mu_1 + \hat\mu_2 > 0$):** Put $E_1 := M - \hat\mu_1 > 0$ and $g_1 := \hat\mu_1 - \min_r(r + p^2 v_{\mathrm{G}}(\widehat{B}_r^\circ))$. If $g_1 \le 0$, Direct Exit 1 ($\Delta$-NH) fires immediately! If $\hat\mu_2 + p\delta_4 < \hat\mu_1 + \delta_4$, the identical Regime II identity fires Direct Exit 2! Otherwise $p^2 m_* \delta_4 \ge g_1 + \min(E_1, \delta_4)$:
      - *If $\delta_4 \ge E_1$:* $-g_1 + p^2(m_* + 1)\delta_4 \ge E_1 + p^2 \delta_4 > M - \hat\mu_1$, killing every $d > m_*$ past $M$ (**strictly dropping $N$**)!
      - *If $\delta_4 < E_1$:* $(p^2 m_* - 1)\delta_4 \ge g_1$, so for every $1 \le k \le m_*$, the $\Delta$-NH margin satisfies $(p^2 k - 1)E_1 - g_1 + p^2(m_* - k)\delta_4 \ge (p^2 k - 1)(E_1 - \delta_4) > 0$, and for $k > m_*$, $(p^2 k - 1)E_1 - g_1 > p^2 \delta_4 > 0$! Hence Direct Exit 1 ($\Delta$-NH) fires unconditionally $\implies$ **`T3`**!

By strong induction on $N$, $F_{\mathrm{lin}}$ closes 100% unconditionally, completing the proof of `Theorem T17-PureFrob-DegP2`. $\blacksquare$

---

## 3. Theorem T17-DeepAdd-Annulus-DegP2 (Deep Additive Degree-$p^2$ Transfer on All Non-Base Annuli) `[Proved here]`

### Theorem T17-DeepAdd-Annulus-DegP2
Under the standing hypotheses of Theorem 1 at $e = 2$, let
$$F(z, W) \;=\; W^{p^2} + a_p(z) W^p + a_1(z) W - C(z) \;\in\; \mathcal{O}_1(Z)[W]$$
satisfy $v(Q(z_2) F(z_2, w_2)^N) \ge \widetilde{M}$ ($M_{\mathrm{eff}} := (\widetilde{M} - v(Q(z_2)))/N > 0$), $v(a_p(z_2)) > \frac{p - 1}{p} M_{\mathrm{eff}}$, and $v(a_1(z_2)) > \frac{p^2 - 1}{p^2} M_{\mathrm{eff}}$ (note that both inequalities are **automatic** for every additive polynomial in the fractional pure-power Outcome-4 core!). If $z_2$ lies on a **non-base `(A5)` annulus** ($\gamma_*' \notin \Gamma_{K_1}$), then $(z_2, w_2)$ transfers **100% unconditionally** inside $T_{\mathrm{imp}}$.

#### Proof
1. **Base Sub-Annulus Fine-Box `(A2)` Peeling:** Since $v(a_p), v(a_1), M_{\mathrm{eff}}$ are affine-linear functions of $v(U_1')$ on the sub-annulus and $\gamma_*' \notin \mathbb{Q}\Gamma_{K_1}$, Euclidean division in $\Gamma_{K_1}$ gives a base sub-annulus $I = [\alpha, \beta]$ ($\alpha < \gamma_*' < \beta$) with $M_{\max} := \max(M_{\mathrm{eff}}(\alpha), M_{\mathrm{eff}}(\beta))$ such that $\nu_I(a_p) > \frac{p - 1}{p} M_{\max}$ and $\nu_I(a_1) > \frac{p^2 - 1}{p^2} M_{\max}$. On a finite Cartier-stable lattice $L_I$ (as in `ALL_PRIME_MONIC_DEGP_ON_CURVES.md` §3), the map $B \mapsto \lambda_{00, 2}(C - a_p B^p - a_1 B)$ is a strict contraction past $M_{\max}$ ($p^2 \nu_I(\lambda_{00, 2}(a_p B^p)) > \frac{p-1}{p} M_{\max} + p\nu_I(B)$, $p^2 \nu_I(\lambda_{00, 2}(a_1 B)) > \frac{p^2-1}{p^2} M_{\max} + \nu_I(B)$). One fine-box `(A2)` call yields $B_0 \in L_I$ peeling the $(0, 0)$ $p^2$-basis slot past $M_{\max} \ge M_{\mathrm{eff}}$.
2. **Refine `(A5)` and Split:** Substitute $W = B_0(z) + W_1$, refine `(A5)` with $\operatorname{div}(B_0, H_{r, s}, a_p, a_1)$. On the resulting radial sub-annulus ($\gamma_*'' \notin \Gamma_{K_1}$), all $p^4$ channels of $C_1(z)$ have strictly pairwise distinct valuations, giving exact $\Lambda_2 := v(S^{(2)}(z_2)) \le \Lambda_1 := v(S^{(1)}(z_2))$ and $p^2 v(w_{1, 2}) \ge \Lambda_2$, whence:
   $$v\bigl(a_p(z_2) w_{1, 2}^p\bigr) \;>\; \frac{p - 1}{p} M_{\mathrm{eff}} + \frac{1}{p} \Lambda_2, \qquad v\bigl(a_1(z_2) w_{1, 2}\bigr) \;>\; \frac{p^2 - 1}{p^2} M_{\mathrm{eff}} + \frac{1}{p^2} \Lambda_2.$$
3. **Exhaustive Closure:**
   - If $\Lambda_2 \ge M_{\mathrm{eff}}$: $W_1 = 0$ closes by **`T3`**.
   - If $p\Lambda_1 < (p - 1)M_{\mathrm{eff}} + \Lambda_2$: both $a_p w_{1,2}^p$ and $a_1 w_{1,2}$ are strictly deeper than $\Lambda_1$, so $x$-Newton–Hensel on $W_1^{p^2} + a_p W_1^p + a_1 W_1 - C_1 = 0$ fires unchanged $\implies$ **`T3`**.
   - If $p\Lambda_1 \ge (p - 1)M_{\mathrm{eff}} + \Lambda_2$: set $\Lambda_* := \min(M_{\mathrm{eff}}, \Lambda_1, v(a_p w_{1,2}^p), v(a_1 w_{1,2})) \ge \frac{p-1}{p} M_{\mathrm{eff}} + \frac{1}{p}\Lambda_2$.
     - If $\Lambda_* = M_{\mathrm{eff}}$: $a_p w_{1,2}^p, a_1 w_{1,2}, S^{(1)}$ all vanish mod $B_{M_{\mathrm{eff}}}$, so exact $p$-descent drops directly to degree $p$ ($W_1^p - G_0(z)$) $\implies$ **`Theorem T17-VarPrec`**.
     - If $\Lambda_* < M_{\mathrm{eff}}$: $G_0(z) = w_{1,2}^p$ lifts smoothly to $z_2^\circ$ on $Z^\circ = \{G_0(z) = W_1^p\}$ with $\delta_x \ge \frac{\Lambda_* - \Lambda_2}{p} \ge \frac{p-1}{p^2}(M_{\mathrm{eff}} - \Lambda_2) > 0$. Expanding around $z_2^\circ$: every $k \ge 2$ of $(G_0)^p$ ($\ge \Lambda_2 + 2\frac{p-1}{p}(M_{\mathrm{eff}} - \Lambda_2) \ge M_{\mathrm{eff}}$), every $k \ge p$ of $S^{(1)}$, every $k \ge p$ of $a_p(z) W_1^p$ ($> \frac{p-1}{p} M_{\mathrm{eff}} + \frac{1}{p}\Lambda_2 + \frac{p-1}{p}(M_{\mathrm{eff}} - \Lambda_2) \ge M_{\mathrm{eff}}$), and every $k \ge 1$ of $a_1(z) W_1$ ($> \frac{p^2-1}{p^2} M_{\mathrm{eff}} + \frac{1}{p^2}\Lambda_2 + \frac{p-1}{p^2}(M_{\mathrm{eff}} - \Lambda_2) \ge M_{\mathrm{eff}}$) vanishes mod $B_{M_{\mathrm{eff}}}$ for **all $p \ge 2$**! The resulting row on $Z^\circ$ is monic of degree $p$ in $\widetilde{W} = G_0'(z^\circ)\Delta_x$, closing unconditionally by **`Theorem T17-VarPrec`**. $\blacksquare$

---

## 4. Theorem T17-FracCore-Quartic-Decomp (Non-Pure $p = 2, d = 4$ Fractional Core Decomposition & Exact Minimal Witness) `[Proved here]`

### Theorem T17-FracCore-Quartic-Decomp
Let $p = 2$, $d = 4$, and let $F(z, W) = W^4 + a_3(z) W^3 + a_2(z) W^2 + a_1(z) W + a_0(z) \in \mathcal{O}_1(Z)[W]$ have a fractional pure-power Outcome-4 witness $(z_2, w_2)$ ($\tau \notin \Gamma_{K_2}$, $v(F(z_2, w_2)) = 4\tau \ge M_{\mathrm{req}}$, $v(D_W^{(j)} F(z_2, w_2)) > (4 - j)\tau$ for $j = 1, 2, 3$). Put $\alpha_3 := v(a_3(z_2)) > \tau$.
1. **Deep Regime ($\alpha_3 \ge 3\tau$, automatically strict since $\tau \notin \Gamma_{K_2}$):** Forces $v(a_3) > \frac{3}{4} M_{\mathrm{req}}$, $v(a_2) > \frac{1}{2} M_{\mathrm{req}}$, and $v(a_1) > \frac{3}{4} M_{\mathrm{req}}$ — strictly inside `F2`'s deep non-additive peeling regime!
2. **Mid-Depth Exact Algebraic Identity ($\tau < \alpha_3 \le 2\tau$):** Since $v(a_2(z_2) + a_3(z_2) w_2) > 2\tau$, the rational shift $w_0(z) := a_2(z) / a_3(z) \in K_1(Z)$ is automatically integral at $z_2$ ($v(w_2 - w_0(z_2)) > 2\tau - \alpha_3 \ge 0$). Setting $W = w_0(z) + U$ eliminates $U^2$ identically:
   $$F_1(z, U) \;:=\; F\bigl(z, w_0(z) + U\bigr) \;=\; U^4 + a_3(z) U^3 + \tilde a_1(z) U + \tilde a_0(z),$$
   and satisfies the **exact polynomial identity in $K_1(Z)[U]$**:
   $$F_1(z, U) \;=\; G(z, U)^2 + a_3(z) U \cdot G(z, U) + R_0(z), \qquad G(z, U) := U^2 + \frac{\tilde a_1(z)}{a_3(z)}, \quad R_0(z) := \tilde a_0(z) - \frac{\tilde a_1(z)^2}{a_3(z)^2}.$$
   At $u_2 := w_2 - w_0(z_2)$ ($\theta := v(u_2)$): we have **$\alpha_3 + \theta > 2\tau$ unconditionally** and $v(G(z_2, u_2)) > 3\tau - \alpha_3$. Consequently:
   - **(a) If $\theta \ge \tau$:** $v(F(z_2, w_0(z_2))) \ge 4\tau \ge M_{\mathrm{req}} \implies$ closes in $1$ line by **`T3`**.
   - **(b) If $v(R_0(z_2)) \ge 4\tau$:** Either $v(G(z_2, u_2)) \ge \max(2\tau, 4\tau - \alpha_3 - \theta)$ or $v(G(z_2, u_2) + a_3 u_2) \ge \max(2\tau, 4\tau - \alpha_3 - \theta)$, reducing directly to a **monic degree-$2$** row ($G$ or $G + a_3 U$) $\implies$ **100% closed by `Theorem T17-VarPrec`**!
   - **(c) If $v(G(z_2, u_2)) \ge 2\tau$ (or $v(a_3 u_2 G(z_2, u_2)) \ge 4\tau$):** Since $\alpha_3 + \theta > 2\tau$, $v(G(z_2, u_2)) \ge 2\tau$ automatically implies $v(a_3 u_2 G(z_2, u_2)) > 4\tau$; in either case $a_3(z) U \cdot G(z, U)$ vanishes mod $B_{M_{\mathrm{req}}}$ (with curve-variable ball guard $v(U) \ge \theta$ or $v(a_3 U G) \ge M_{\mathrm{req}}$), leaving the pure Frobenius-power row $U^4 + \tilde a_0(z) \equiv 0 \pmod{B_{M_{\mathrm{req}}}}$ — **100% closed by `Theorem T17-PureFrob-DegP2`** (when $\theta \ge \tau$ or $a_3 U G$ vanishes on the solution ball; note that keeping the exact degree-$2$ guard $v(a_3 U (U^2 + \tilde a_1/a_3)) \ge M_{\mathrm{req}}$ in backward reconstruction is open when $v(a_3 u_2^3) < M_{\mathrm{req}}$ and $v(G(z_2, u_2)) < 2\tau$!).
   - **(d) Exact Minimal Surviving Non-Pure Subcase:** $\tau < \alpha_3 < 3\tau$, $v(G(z_2, u_2)) < 2\tau$, AND $v(a_3 u_2 G(z_2, u_2)) < 4\tau$ (explicit concrete witness verified in §5). $\blacksquare$

*(Proof of identity: $G^2 + a_3 U G + R_0 = (U^4 + \tilde a_1^2 / a_3^2) + a_3 U (U^2 + \tilde a_1 / a_3) + (\tilde a_0 - \tilde a_1^2 / a_3^2) = U^4 + a_3 U^3 + \tilde a_1 U + \tilde a_0 = F_1(z, U)$ identically in characteristic $2$. Note that in (2)(c), if $v(a_3(z_2)) + 3\theta \ge 4\tau$, then $v(a_3 u_2^3) \ge 4\tau$ and $v(\tilde a_1 u_2) \ge 4\tau$ individually, so dropping $a_3 U G$ is unconditionally valid on $\{v(U) \ge \theta\}$ without any coupled guard!)*

---

## 5. Honest Ledger of Genuinely Remaining Phase 1C Sub-Obstructions `[Open]`

After Theorems 1–4 above (and `T17-AllDeg-BelowP2` / `T17-GaloisNormCollapse`), **100% of all pure Frobenius-power degree-$p^2$ rows on arbitrary smooth curves** and **100% of all pure Frobenius-power degree-$p^e$ ($e \ge 2$) and deep additive degree-$p^2$ rows on non-base `(A5)` annuli** are now closed unconditionally inside $T_{\mathrm{imp}}$. The exact remaining Phase 1C sub-obstructions are:

1. **Sub-Obstruction O1 (`[Open]`): Deep Additive $W^{p^2} + a_p(z) W^p + a_1(z) W - C(z)$ on Unit-Jacobian Charts.**
   - *Where it sits:* `Theorem T17-DeepAdd-Annulus-DegP2` closes 100% of non-base `(A5)` annuli. On unit-Jacobian charts, Stage I (Curve Exit A + Curve Exit B + §4 polynomial truncation) still goes through cleanly, reducing to a polynomial $W_1^{p^2} + a_p(V) W_1^p + a_1(V) W_1 - P(V) \equiv 0 \pmod{B_M}$ with $v_{\mathrm{G}}(a_p) > \frac{p-1}{p} M$, $v_{\mathrm{G}}(a_1) > \frac{p^2-1}{p^2} M$. However, in Stage II, $D_V^{(1)}(a_1 B_0) = a_1 B_0'$ (val $> \frac{p^2-1}{p^2} M$) and $D_V^{(p)}(a_p B_0^p) = a_p (B_0')^p$ (val $> \frac{p-1}{p} M$) break raw peeling-invariance of $D_V^{(1)} P$ and $D_V^{(p)} P$ inside the top valuation band $(\frac{p-1}{p} M, M)$.
   - *Natural attack:* Replace raw $D_V^{(1)} P, D_V^{(p)} P$ by `T17-B`'s peel-invariant Cartier–Hasse invariants $I_{1, 0}(P), I_{1, 1}(P)$ (Launchpad L134 & L139) combined with $\widetilde{G}_{r_*}$-centering.

2. **Sub-Obstruction O2 (`[Open]`): Mid-Depth Non-Additive Coupling ($\tau < v(a_j) \le (1 - q_j / p^2) M_{\mathrm{req}}$) in the Fractional Pure-Power Core.**
   - *Concrete Minimal Witness ($p = 2, d = 4, M = 50, \tau = 25/2 \notin \Gamma$):*
     $$F_1(z, U) \;=\; \bigl(U^2 + b(z)\bigr)^2 + a_3(z) U \bigl(U^2 + b(z)\bigr) + R_0(z) \;=\; U^4 + a_3(z) U^3 + a_3(z) b(z) U + \bigl(b(z)^2 + R_0(z)\bigr)$$
     at $a_3(z_2) = t^{21}$ ($\alpha_3 = 21 \in (\tau, 2\tau)$), $u_2 = t^6$ ($\theta = 6$, $\alpha_3 + \theta = 27 > 25 = 2\tau$), $b(z_2) = t^{12} + t^{18}$ (so $V_2 = u_2^2 + b(z_2) = t^{18}$, $v(V_2) = 18 > 16.5 = 3\tau - \alpha_3$), and $R_0(z_2) = t^{36} + t^{45} + t^{50}$:
     - $v(F_1(z_2, u_2)) = 50 = 4\tau$ ($\tau = 12.5 \notin \Gamma$), $v(D_U^{(3)} F_1) = 21 > 12.5$, $v(D_U^{(2)} F_1) = 27 > 25$, $v(D_U^{(1)} F_1) = 39 > 37.5$ — strictly inside the fractional pure-power Outcome-4 core!
     - Yet $v(a_3 u_2^3) = 39 < 50$, $v(a_3 u_2 V_2) = 45 < 50$ (cancelling the $t$-odd term $t^{45}$ of $R_0(z_2)$!), and even after rescaling $U = t^6 \widehat{U}$ and dividing by $t^{24}$ ($M' = 26$, $v(\hat a_3) = 15 > M'/2 = 13$), $\hat a_3 \widehat{U} \widehat{V}$ still survives at valuation $21 < 26$.
   - Similarly, the $\alpha_3 \in (2\tau, 3\tau)$ range (where $w_0 = a_2/a_3$ need not be integral) and its $p \ge 3$ analogues remain open.

3. **Sub-Obstruction O3 (`[Open]`): Higher Pure Frobenius Orders $e \ge 3$ on Unit-Jacobian Charts.**
   - `Theorem T17-PureFrob-Annulus-AllE` ALREADY closes all $e \ge 3$ inductively on non-base `(A5)` annuli ($p^e \to p^a < p^e$). Lifting `Theorem T17-PureFrob-DegP2` from $e = 2$ to $e \ge 3$ on unit-Jacobian charts (jointly pinning $D_Y^{(1)} P, D_Y^{(p)} P, \dots, D_Y^{(p^{e-1})} P$ and applying the $e$-level geometric-weight hull of Theorem 1 + Stage II.3 Lucas multiplicity drop) has no known obstruction and is a direct structural generalization of Theorems 1 and 2.

---

## 6. Symbolic Verification Summary (`verify_core_t17_frac_pure_power.py`)

[`notes/verify_core_t17_frac_pure_power.py`](../notes/verify_core_t17_frac_pure_power.py) (zero imports, zero floats, zero `/`, `//`, `%`, `**`, zero unused defs/locals) certifies:
- **Suite FA-1 (`T17-PureFrob-Annulus-AllE`):** Key Weight Lemma across $p \in \{2, 3, 5, 7\}$, $e \in \{2, 3, 4\}$; exact $p^{2e}$-channel distinctness; exhaustive non-base annulus hull selection including the hostile $p = 2, e = 3$ profile $(100, 91, 80, 64)$ and $p = 3, e = 3$ near-tie profile; constructive $e = 2$ $G_{0, 0}^{(1)}$-centering & backward reconstruction on $C(x) = x^2 + t^{56} x^3$ and $C(x) = x^6 + t^{56} x^3$ over $\mathbb{F}_2[[t]]$.
- **Suite FP-1 (`T17-PureFrob-DegP2` Stage I & II):** Exhaustive verification of Stage II Case 4 $\to F_{\mathrm{lin}}$ collapse across $p \in \{2, 3, 5, 7\}$, `Lemma T17-Flin-DegreeDrop` Regime I & II exact factorizations $(p k - 1)(E_2 - (p - 1)\delta_4) > 0$ and $(p^2 k - 1)(E_1 - \delta_4) > 0$, Lucas multiplicity drop $m_r < d$, AND constructive $\mathbb{F}_2[[t]]$ certification of Launchpad L406 ($H_k(X) = X^3 + (1 + t^{3k}) X$) and the $\log_2(K)$ shift-and-peel trap $W^4 - (Y^3 + t Y^2 + a_0) \equiv 0 \pmod{t^{4K}}$ closed in 1 step via $G_1$-centering!
- **Suite DA-1 (`T17-DeepAdd-Annulus-DegP2`):** Exact all-prime $a_p W_1^p$ and $a_1 W_1$ Exit A & Exit B margins across $p \in \{2, 3, 5, 7\}$ and constructive $\mathbb{F}_2[[t]]$ certification of $W^4 + t^{51} W^2 + t^{76} W - (X^2 + t^{51} X) \equiv 0 \pmod{t^{100}}$ on $Z^\circ = \{X = W^2\}$.
- **Suite QD-1 (`T17-FracCore-Quartic-Decomp`):** Exact polynomial identity $F_1(z, U) = G^2 + a_3 U G + R_0$ over $\mathbb{F}_2[[t]][U]$, automatic $\alpha_3 + \theta > 2\tau$ bound, and full verification of the minimal O2 witness ($M = 50, \tau = 25/2, \alpha_3 = 21, \theta = 6, v(V_2) = 18$).
