# Attack on the Unified 2-Variable $\Theta(\log_p m)$ Artin–Schreier Peeling Wall: Cartier–Hasse Jump Invariants, Exact Regime-4B Linearization, & Sharp Obstructions

- **Author:** `p1-ukp3-ukpn-scaling` (Hybrid Round 3 · Front 3)
- **Companion Verifier:** [`notes/verify_two_var_logm_jump.py`](../notes/verify_two_var_logm_jump.py) — standalone, zero-import, zero-float, zero `/, //, %, **`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`, `EXIT = 0`, `2,901` exact checks across 4 suites.
- **Epistemic Standard (`CF_SPINE`):** Every mathematical claim carries exactly one label (`[Proved here]`, `[Verified on examples]`, `[Cited]`, `[Gap]`, `[False]`, `[Overclaim]`, or `[Open]`). Zero division by $p$; all derivatives are Hasse–Schmidt; $p = 2$, rank $\ge 2$, and non-divisible thresholds are treated explicitly.

---

## Executive Summary

Round 2 independently uncovered the **exact same $\Theta(\log_p m)$ Artin–Schreier peeling / iteration wall** on two Pillar 1 fronts:
1. **Odd-$p$ `T18` (`UKP_2 => UKP_3`, `LAB_R2_P1_T18_ODDP.md`):** On $Z^p - a_1 w Z + t^{r_0} b^p w^p - S(V) \equiv 0 \pmod{t^{m+1}}$ ($p \ge 3$), the exact Projected 2-Channel Fixed-Point Law and additive Regime-4 dual Farkas kernel $\ker(L_V^*)$ both exhibit $\Theta(\log_p m)$ depth at nonstandard $m$.
2. **Smooth 2-Folds / Bottleneck A (`LAB_R2_P1_BOTTLENECKA.md`, `W17` & `Suite 3B`):** Below-critical Artin–Schreier 2-folds $W^p - \pi_\alpha W = b(X_1, X_2)$ admit telescoping witnesses $w_2 = \sum_{j \ge 1} \pi_\alpha^{1 - p^{1-j}} b^{1/p^j}$ requiring $\Theta(\log_p \alpha)$ scalar peels.

In 1 variable, `T15` Stage 2 (`CORE_SPINE_T1_TO_T15.md` §3) killed the $\Theta(\log_p m)$ shift-and-peel trap in **1 single step** via the Cartier–Hasse invariant $\Phi_1(U)$. Here we settle **both** sides of the 2-variable jump question — delivering **two positive breakthroughs** and **two sharp no-go obstructions**:

| Result | Status | Headline Content |
|---|---|---|
| **`Theorem U-1`** (§1) | `[Proved here]` | Unifies additive Regime-4 primal Picard, dual Farkas $\ker(L_V^*)$, and below-critical Schmid–Witt $p$-orbit sums via the exact pole-order law $d(p k) = p \cdot d(k + v(a_0))$ ($|{\rm supp}(g)| = \Theta(\log_p m)$), and pinpoints why 1-var `T15` Stage 2 beats $\Theta(\log_p m)$ in 1 step (`L3(3)` + `(A3)`). |
| **`Theorem L-4B`** (§2) | `[Proved here]` | **Positive Breakthrough 1 (All $p \ge 2$, arbitrary rank $\Gamma$):** Across **100% of Regime 4B**, the universal identity $(p - 2)^2 + 4(p - 1) = p^2$ forces $p^2 v(a_1 \Delta u \cdot \Delta Z) \ge p^2 m + 4 > p^2 m$, **linearizing bilinear Regime 4B exactly** in 1 universal Cartier shift into an additive 2-channel operator $L_S(\Delta u, \Delta Z)$ (with linear degree $k + 1$, not $2^k$, and automatic box containment). |
| **`Theorem 2V-Phi`** (§3) | `[Proved here]` | **Positive Breakthrough 2 + Obstruction on Smooth 2-Folds:** On Front 4's `W17`, `P18(2)` invariants satisfy $\Phi_{(1,0)} + \Phi_{(0,1)} = (X_1 + X_2)^8((X_1 + X_2)^{16} + a_0^8)$, exposing the exact shear line $\Delta = X_1 + X_2$ without guessing and cracking `W17` in $O(1)$ steps. **Obstruction (`W18-EllPhi`):** On $W^2 + a_0 W + X_1 E(X_1, X_2)^2 + a_0^2 = 0$, $\Phi_{(1,0)}$ vanishes along the irreducible genus-1 curve $E = 0$ (where the 2-fold is empty over $\mathbb{F}_2((t))$), admitting NO base translation or $\mathrm{GL}_2(K_1)$ shear. |
| **`Theorem NO-GO-2CH`** (§4) | `[Proved here]` | **Sharp No-Go on Coupled 2-Channel Invariants:** For $Z^p - a_0 Z + t^{r_0} b^p w^p - S(V) \equiv 0 \pmod{t^{m+1}}$, ANY $(Z, w)$-peel-invariant differential operator $\mathcal{L}[S](V) = \sum c_{j, r}(D_V^{(j)} S)^{p^r}$ of weight $s$ satisfies $v(c_{j, s}) > p^s(m - v(a_0) - \lambda/p)$ — giving an **exact phase transition at $p v(a_0) + \lambda > p m$** (precisely where Picard already terminates in $O(1)$ rounds!). Even $\mathcal{W}_{s, r_0}$-projection fails on $S(V) = t^4(V - 1)^4$. |

**Strategic Verdict (`[Proved here]` / `[Open]`):** 2-variable Cartier–Hasse invariants **do** crack linear-shear smooth 2-folds like `W17` in $O(1)$ steps and 1-shift Cartier linearization collapses bilinear Regime 4B into an exact additive system — **but** neither 2-var $\Phi_{\mathbf{r}}$ nor any coupled 2-channel differential invariant can collapse the $\Theta(\log_p m)$ loop universally (blocked by irreducible curve-vanishing `W18-EllPhi` on smooth 2-folds, and by the $p v(a_0) + \lambda \le p m$ phase transition + $V$-dependent coefficients $(a_1 u^{(1)}(V), a_1 Z^{(1)}(V))$ on odd-$p$ `T18`). Closing odd-$p$ $\mathrm{UKP}_3$ therefore genuinely requires either higher-dimensional surface transfer `(A5)_2` (Front 4) or an indirect model-theoretic transfer bypassing explicit $V$-elimination.

---

## §1. Exact Dissection of the Unified $\Theta(\log_p m)$ Wall (`Theorem U-1`)

### Theorem U-1 (Primal–Dual–Schmid–Witt Unification & 1-Variable `T15` Mechanism) `[Proved here]`
Let $p \ge 2$ be any prime, $(K, v) \models \text{(A1)}$ (arbitrary rank $\mathbb{Z}$-group $\Gamma$), $a_0 \in \mathcal{O}_K$ with $\alpha := v(a_0)$, and $m \in \Gamma_{\ge 0}$ in Regime 4 ($p\alpha > (p - 1) m$).

1. **Universal Contraction Rate (Arbitrary Rank):** For the primal Picard operator $T_{a_0, S}(Z) := \lambda_0(S + a_0 Z)$ on $Z^p - a_0 Z \equiv S \pmod{t^{m+1}}$ (or with an extra separated channel $+ t^{r_0} b^p w^p$):
   Starting from $Z^{(0)} = 0$, set $e_0 := v(S)$ and $e_k := v\bigl(a_0(Z^{(k)} - Z^{(k-1)})\bigr)$ ($k \ge 1$). Then $e_{k+1} \ge \alpha + \frac{1}{p} e_k$ for all $k \ge 0$, hence
   $$\frac{p}{p - 1}\alpha - e_k \;\le\; \frac{1}{p^k}\left(\frac{p}{p - 1}\alpha - e_0\right),$$
   with equality whenever $a_0 = \pi_\alpha$ and each iterate hits coset $0 \pmod p$ at its leading valuation. In particular, when $p\alpha = (p - 1) m + 1$ and $m$ is nonstandard, for every standard integer $k \in \mathbb{N}$ one can choose a standard $e_0 \in \mathbb{Z}_{\ge 0}$ with $(p - 1) e_0 \equiv p\alpha \pmod{p^k}$ (so $p\alpha - (p-1)e_0 \in p^k\Gamma$) attaining exact equality, leaving $m - e_k$ strictly nonstandard.
2. **Exact Dual Schmid–Witt $p$-Orbit Law (Rank 1, $K = \mathbb{F}_p((t))$, $a_0 = t^\alpha$):** Consider the additive operator $L(w, Z) = Z^p - t^\alpha Z + t^{r_0} b^p w^p \bmod t^{m+1}$ ($1 \le r_0 < p$, $\lambda = r_0 + p v(b)$). A dual Laurent functional $g = \sum_{j=0}^m g_j t^{-1-j}$ lies in $\ker(L^*)$ iff $g_{p k} = g_{k + \alpha}$ for all $k \ge 0$ (with $g_j = 0$ for $j > m$) and $g_{p k + r_0} = 0$ for all $k \ge v(b)$. Define the scaled pole order $D(j) := p\alpha - (p - 1) j \in \mathbb{Z}_{> 0}$ ($0 \le j \le m$). Then the dual recurrence is identically the **Schmid–Witt multiplicative $p$-orbit law**:
   $$D(p k) \;=\; p\alpha - (p - 1) p k \;=\; p\bigl(p\alpha - (p - 1)(k + \alpha)\bigr) \;=\; p \cdot D(k + \alpha).$$
   Consequently:
   - Every basis vector $g^{(j_0)} \in \ker(L^*)$ seeded at an empty-coset index $j_0 \le m$ ($j_0 \bmod p \notin \{0, r_0\}$) has support on the exact finite multiplicative $p$-orbit $\{j : D(j) = p^r D(j_0),\; j \ge 0\}$, of size $\lfloor \log_p(p\alpha / D(j_0)) \rfloor + 1 = \Theta(\log_p m)$ at the Regime-4 floor $p\alpha = (p - 1) m + O(1)$.
   - For every target $S \in \mathbb{F}_p[[t]]/(t^{m+1})$, the dual pairing $\langle g^{(j_0)}, S \rangle = \sum_{j \in \mathrm{supp}(g^{(j_0)})} g_j^{(j_0)} S_j$ equals the $t^{j_0}$-coefficient of $S + t^\alpha Z^*$ where $Z^* = \sum_{r \ge 0} (\lambda_0 \circ M_{t^\alpha})^r \lambda_0(S)$ is the converged primal Picard fixed point.

#### Proof
**(1)** By $p$-basis orthogonality, $p v(Z^{(k+1)} - Z^{(k)}) = v\bigl(\lambda_0(a_0(Z^{(k)} - Z^{(k-1)}))^p\bigr) \ge v(a_0(Z^{(k)} - Z^{(k-1)})) = e_k$, so $e_{k+1} = \alpha + v(Z^{(k+1)} - Z^{(k)}) \ge \alpha + \frac{1}{p} e_k$. Subtracting both sides from $\frac{p}{p-1}\alpha$ yields $\frac{p}{p-1}\alpha - e_{k+1} \le \frac{1}{p}(\frac{p}{p-1}\alpha - e_k)$, and iterating gives the bound.

**(2)** Since $L(0, t^k) = t^{p k} - t^{k + \alpha}$, orthogonality $\langle g, L(0, t^k) \rangle = 0$ is $g_{p k} - g_{k + \alpha} = 0$ for all $k \ge 0$ (with $g_j = 0$ for $j > m$). Likewise, for any $b \in \mathcal{O}_K \setminus \{0\}$ (even non-monomial), $\langle g, L(t^k, 0) \rangle = 0$ ($k \ge 0$) forms an invertible upper-triangular linear system in the variables $(g_{p j + r_0})_{j \ge v(b)}$ (leading diagonal coefficient $(b_{\mathrm{lead}})^p \in \mathbb{F}_p^\times$), uniquely forcing $g_{p k + r_0} = 0$ for all $k \ge v(b)$. The identity $D(p k) = p \cdot D(k + \alpha)$ follows directly from $p\alpha - (p - 1)(k + \alpha) = \alpha - (p - 1) k$. Because $p\alpha > (p - 1) m$, every $j \le m$ has $D(j) > 0$, and $p k > m \implies k > \frac{m}{p} \implies k + \alpha > \frac{m}{p} + \frac{p-1}{p} m = m$, so no boundary zero $g_j = 0$ ($j > m$) ever propagates into $\{0, \dots, m\}$. Thus each seed $j_0 \notin \{0, r_0\} \pmod p$ (or $j_0 < \lambda$, $j_0 \equiv r_0$) generates a unique vector $g^{(j_0)}$ supported on $\{j \ge 0 : D(j) = p^r D(j_0)\}$. Finally, writing $M := M_{t^\alpha}$ and $\lambda_0$ on $\mathbb{F}_p[[t]]/(t^{m+1})$, the adjoint maps satisfy $(\lambda_0^* e_k)_j = \mathbf{1}_{j = p k}$ and $(M^* e_j)_k = \mathbf{1}_{k = j - \alpha}$, so the adjoint of $M(\lambda_0 M)^r \lambda_0 = (M \lambda_0)^{r + 1}$ is $(\lambda_0^* M^*)^{r + 1}$. Hence $g^{(j_0)} = \sum_{r \ge 0} (\lambda_0^* M^*)^r e_{j_0}$ and $\langle g^{(j_0)}, S \rangle = \langle e_{j_0}, S + M \sum_{r \ge 0} (\lambda_0 M)^r \lambda_0(S) \rangle = (S + t^\alpha Z^*)_{j_0}$. $\square$

**Why 1-Variable `T15` Stage 2 Beats $\Theta(\log_p m)$ in 1 Step (`[Cited]` `CORE_SPINE_T1_TO_T15.md` §3 + `[Proved here]`):**
In 1 variable $F(U, Y) = Y^p - a_0 Y - b(U) \equiv 0 \pmod{t^{m+1}}$, the witness $y_2 \in K_2$ can STILL be a $\Theta(\log_p m)$-term telescoping series (e.g. $W^2 + t^8 W = U^4 + t^{10} U^3 + t^{16}$ at $v(u_2) = 2$). `T15` **never computes or unrolls** the $\Theta(\log_p m)$ $p$-orbit sum! Instead:
1. $\Phi_1(U)$ ($p^s > \deg_U b$, $s$ independent of $m$) jumps past all polynomial $B_0$-peels in 1 step;
2. **1-variable root-centering `L3(3)`** centers $\Phi_1(U)$ at a base point $c_1 \in K_1$, killing all cancellation in $\Phi_1(c_1 + V)$ so Stage 2 + Stage 3 reduce $F$ to an **additive** system in $(W, Y_1)$;
3. **1 single call to `T1` (`(A3)` Farkas)** transfers that additive system from $K_2$ to $K_1$ as a black box without expanding $\ker(L^*)$.

*Verification (`Suite 1`, `383` exact checks):* Certified $|{\rm supp}(g)| = 2, 3, 4, 5$ ($p = 2, m = 8, 16, 32, 64$), $2, 3, 4$ ($p = 3, m = 9, 27, 81$), $2, 3$ ($p = 5, m = 25, 125$), exact $p$-orbit ratio $D(j_{\mathrm{lo}}) = p \cdot D(j_{\mathrm{hi}})$, exact adjoint order $(\lambda_0^* M^*)(e_{16}) = e_{15}$, 100% primal==dual agreement across 360 randomized targets, and 1-var `T15` Stage 2 invariance on $U^4 + a_0^2$.

---

## §2. Positive Breakthrough 1: Exact Universal Regime-4B Linearization (`Theorem L-4B`)

In Round 2 (`LAB_R2_P1_T18_ODDP.md`), bilinear odd-$p$ Regime 4B ($Z^p + t^{r_0} b^p u^p - a_1 u Z \equiv S \pmod{t^{m+1}}$) appeared fundamentally non-additive, outside the scope of `(A3)` Farkas. We now prove that across **100% of Regime 4B**, in **every characteristic $p \ge 2$** and **every rank**, ONE universal Cartier shift linearizes it **exact modulo $t^{m+1}$** into an additive 2-channel operator.

### Theorem L-4B (Universal Regime-4B Bilinear-to-Additive Linearization) `[Proved here]`
Let $p \ge 2$ be **any** prime, $(K, v) \models \text{(A1)}$ (arbitrary rank $\mathbb{Z}$-group $\Gamma$), $m \in \Gamma_{\ge 0}$, $b \in \mathcal{O}_K \setminus \{0\}$, $1 \le r_0 \le p - 1$, $\lambda := r_0 + p v(b) \in \Gamma_{> 0}$, and $a_1 \in \mathcal{O}_K$ in **Regime 4B**:
$$(p - 2) m + \lambda \;\le\; p\,v(a_1) \;\le\; (p - 1) m.$$
Let $h, r \in \Gamma_{\ge 0}$ satisfy the Regime-4B box lower bounds
$$p h \;\ge\; (p - 1) m - p v(a_1) + 1, \qquad p r \;\ge\; (p - 1) m + \lambda - p v(a_1) + 1.$$
For any target $S \in \mathcal{O}_K$, decompose $S = \sum_{s=0}^{p-1} t^s S_s^p$ ($S_s = \lambda_s(S) \in \mathcal{O}_K$), define the truncated Round-1 shifts
$$Z^{(1)} \;:=\; \begin{cases} S_0 & \text{if } p r \le m, \\ 0 & \text{if } p r > m, \end{cases} \qquad u^{(1)} \;:=\; \begin{cases} b^{-1} S_{r_0} & \text{if } \lambda + p h \le m, \\ 0 & \text{if } \lambda + p h > m, \end{cases} \qquad S_{\mathrm{rem}}(S) \;:=\; \sum_{\substack{1 \le s \le p-1 \\ s \neq r_0}} t^s S_s^p,$$
and define the **additive 2-channel linear operator**
$$L_S(\Delta u, \Delta Z) \;:=\; (\Delta Z)^p + t^{r_0} b^p (\Delta u)^p - \bigl(a_1 u^{(1)}\bigr)\,\Delta Z - \bigl(a_1 Z^{(1)}\bigr)\,\Delta u.$$
Then for **every** $S \in \mathcal{O}_K$:
$$\Bigl(\exists (u, Z) \in t^h\mathcal{O}_K \times t^r\mathcal{O}_K:\; v\bigl(Z^p + t^{r_0} b^p u^p - a_1 u Z - S\bigr) > m\Bigr)$$
$$\Longleftrightarrow\;\; p\,v(S_0) \ge \min(m + 1, p r) \;\wedge\; r_0 + p\,v(S_{r_0}) \ge \min(m + 1, \lambda + p h) \;\wedge\; \Bigl(\exists (\Delta u, \Delta Z) \in \mathcal{O}_K^2:\; v\bigl(L_S(\Delta u, \Delta Z) - S_{\mathrm{rem}}(S) - a_1 u^{(1)} Z^{(1)}\bigr) > m\Bigr).$$
Moreover, whenever $\max(p r, \lambda + p h) \le m$, every solution $(\Delta u, \Delta Z) \in \mathcal{O}_K^2$ of the linearized congruence automatically satisfies $v(\Delta u) \ge h$, $v(\Delta Z) \ge r$, and $v(a_1 \Delta u \cdot \Delta Z) > m$.

#### Proof
Set $V_{\mathrm{cr}} := v(a_1) + h + r$. From the box lower bounds we immediately have two key inequalities:
$$p V_{\mathrm{cr}} \;=\; p v(a_1) + p h + p r \;\ge\; (p - 1) m + 1 + p r, \qquad p V_{\mathrm{cr}} \;\ge\; (p - 1) m + 1 + (\lambda + p h), \tag{1}$$
and combining both lower bounds directly:
$$p V_{\mathrm{cr}} \;\ge\; 2(p - 1) m + \lambda - p v(a_1) + 2. \tag{2}$$

**($\Longrightarrow$)** Suppose $(u, Z) \in t^h\mathcal{O}_K \times t^r\mathcal{O}_K$ satisfies $v(Z^p + t^{r_0} b^p u^p - a_1 u Z - S) > m$. Note $v(a_1 u Z) \ge V_{\mathrm{cr}}$.
- *Guard verification:* By $p$-basis orthogonality modulo $t^{m+1}$,
  $$p\,v(S_0) \;=\; v(S_0^p) \;\ge\; \min\bigl(m + 1,\; p v(Z),\; v(a_1 u Z)\bigr) \;\ge\; \min(m + 1, p r, V_{\mathrm{cr}}).$$
  If $p r \le m$, `(1)` gives $p V_{\mathrm{cr}} \ge p(p r) + 1 \implies V_{\mathrm{cr}} > p r$, so $p v(S_0) \ge p r \implies v(Z^{(1)}) = v(S_0) \ge r$. If $p r > m$, `(1)` gives $V_{\mathrm{cr}} > m$, so $p v(S_0) \ge m + 1$ and $Z^{(1)} = 0$ satisfies $v(Z^{(1)}) = \infty \ge r$ and $(Z^{(1)})^p \equiv S_0^p \pmod{t^{m+1}}$. Identically, $r_0 + p v(S_{r_0}) \ge \min(m + 1, \lambda + p h, V_{\mathrm{cr}}) = \min(m + 1, \lambda + p h)$, giving $v(u^{(1)}) \ge h$ and $t^{r_0} b^p (u^{(1)})^p \equiv t^{r_0} S_{r_0}^p \pmod{t^{m+1}}$ in both cases.
- *Exact quadratic vanishing ($v(a_1 \Delta u \cdot \Delta Z) > m$):* Set $\Delta Z := Z - Z^{(1)}$ and $\Delta u := u - u^{(1)}$. Matching cosets $0$ and $r_0$ of $(Z^{(1)} + \Delta Z)^p + t^{r_0} b^p (u^{(1)} + \Delta u)^p - S \equiv a_1 u Z \pmod{t^{m+1}}$ gives
  $$p\,v(\Delta Z) \;\ge\; \min(m + 1, V_{\mathrm{cr}}), \qquad \lambda + p\,v(\Delta u) \;\ge\; \min(m + 1, V_{\mathrm{cr}}). \tag{3}$$
  If $V_{\mathrm{cr}} > m$, then $p v(\Delta Z) \ge m + 1$ and $\lambda + p v(\Delta u) \ge m + 1$, so $p v(a_1 \Delta u \cdot \Delta Z) \ge p v(a_1) + 2 m + 2 - \lambda \ge (p - 2) m + \lambda + 2 m + 2 - \lambda = p m + 2 > p m$, giving $v(a_1 \Delta u \cdot \Delta Z) > m$ strictly.
  If $V_{\mathrm{cr}} \le m$, then `(3)` gives $p v(\Delta Z) \ge V_{\mathrm{cr}}$ and $p v(\Delta u) \ge V_{\mathrm{cr}} - \lambda$. Multiplying $v(a_1 \Delta u \cdot \Delta Z)$ by $p^2$ and applying `(2)` plus the Regime-4B lower bound $p v(a_1) \ge (p - 2) m + \lambda$:
  $$\begin{aligned}
  p^2\,v(a_1 \Delta u \cdot \Delta Z) &\;\ge\; p^2 v(a_1) + p(V_{\mathrm{cr}} - \lambda) + p V_{\mathrm{cr}} \;=\; p^2 v(a_1) + 2 p V_{\mathrm{cr}} - p\lambda \\
  &\;\ge\; p^2 v(a_1) + 2\bigl(2(p - 1) m + \lambda - p v(a_1) + 2\bigr) - p\lambda \\
  &\;=\; p(p - 2) v(a_1) + 4(p - 1) m - (p - 2)\lambda + 4 \\
  &\;\ge\; (p - 2)\bigl((p - 2) m + \lambda\bigr) + 4(p - 1) m - (p - 2)\lambda + 4 \\
  &\;=\; \bigl((p - 2)^2 + 4(p - 1)\bigr) m + 4 \;=\; p^2 m + 4 \;>\; p^2 m.
  \end{aligned} \tag{4}$$
  Hence $v(a_1 \Delta u \cdot \Delta Z) > m$ strictly! Since $(Z^{(1)})^p + t^{r_0} b^p (u^{(1)})^p - S \equiv -S_{\mathrm{rem}}(S) \pmod{t^{m+1}}$, expanding $H(u^{(1)} + \Delta u, Z^{(1)} + \Delta Z) - S$ yields $v(L_S(\Delta u, \Delta Z) - S_{\mathrm{rem}}(S) - a_1 u^{(1)} Z^{(1)}) > m$.

**($\Longleftarrow$)** Assume the guard holds (so $v(Z^{(1)}) \ge r$, $v(u^{(1)}) \ge h$, and $(Z^{(1)})^p + t^{r_0} b^p (u^{(1)})^p - S \equiv -S_{\mathrm{rem}}(S) \pmod{t^{m+1}}$) and let $(\Delta u, \Delta Z) \in \mathcal{O}_K^2$ satisfy $v(L_S(\Delta u, \Delta Z) - S_{\mathrm{rem}}(S) - a_1 u^{(1)} Z^{(1)}) > m$.
Set $\theta := \min\bigl(p v(\Delta Z),\, \lambda + p v(\Delta u)\bigr)$. Suppose $\theta \le m$. Then:
$$p\,v\bigl(a_1 u^{(1)} \Delta Z\bigr) \;\ge\; p(v(a_1) + h) + p v(\Delta Z) \;\ge\; (p - 1) m + 1 + \theta \;>\; p\theta,$$
$$p\,v\bigl(a_1 Z^{(1)} \Delta u\bigr) \;\ge\; p(v(a_1) + r) + (\theta - \lambda) \;\ge\; (p - 1) m + \lambda + 1 + \theta - \lambda \;>\; p\theta.$$
Thus BOTH linear terms of $L_S(\Delta u, \Delta Z)$ have valuation strictly $> \theta$, so the leading term of $L_S(\Delta u, \Delta Z)$ has valuation $\theta$ and lies exclusively in cosets $\{0, r_0\} \pmod p$. Since $S_{\mathrm{rem}}(S)$ has zero coset-$\{0, r_0\}$ components and $v(a_1 u^{(1)} Z^{(1)}) \ge V_{\mathrm{cr}}$, $p$-basis orthogonality forces $\theta \ge \min(m + 1, V_{\mathrm{cr}})$.
- If $V_{\mathrm{cr}} > m$, then $\theta \ge m + 1$, so $v(S_{\mathrm{rem}}(S)) > m$, and taking $(\Delta u', \Delta Z') = (0, 0)$ gives $(u^{(1)}, Z^{(1)}) \in t^h\mathcal{O}_K \times t^r\mathcal{O}_K$ solving $v(H(u^{(1)}, Z^{(1)}) - S) > m$ directly!
- If $V_{\mathrm{cr}} \le m$, then `(1)` forces $p r < V_{\mathrm{cr}} \le m$ and $\lambda + p h < V_{\mathrm{cr}} \le m$, so $\theta \ge V_{\mathrm{cr}}$ implies BOTH $v(\Delta Z) \ge r$ and $v(\Delta u) \ge h$ automatically, AND `(4)` gives $v(a_1 \Delta u \cdot \Delta Z) > m$ strictly! Hence $(u, Z) := (u^{(1)} + \Delta u, Z^{(1)} + \Delta Z) \in t^h\mathcal{O}_K \times t^r\mathcal{O}_K$ satisfies $v(H(u, Z) - S) > m$. $\square$

### Corollary L-4B-Deg (Exact Linear Degree Growth & Scope Boundary) `[Proved here]`
1. **Linear (not exponential) Picard degree:** On the Regime-4B box, iterating $(\Delta Z, \Delta u)$ on the additive operator $L_S$ produces the exact series $(\Delta Z^*, \Delta u^*) = \sum_{j \ge 0} \mathcal{T}_S^j (\text{Round-1 proj}(a_1 u^{(1)} Z^{(1)}))$, where $\mathcal{T}_S$ is linear in $(u^{(1)}, Z^{(1)})$. Hence the $k$-th Picard correction to the empty cosets has algebraic degree **$k + 1$** (e.g. cubic at $k = 2$, NOT $2^k$) in the Cartier digits of $S$, and full solvability is equivalent to the exact Farkas orthogonality $\ker(L_S^*) \perp \bigl(S_{\mathrm{rem}}(S) + a_1 u^{(1)} Z^{(1)}\bigr)$.
2. **Scope boundary on extra perturbations (`[Proved here]` / `[Verified on examples]`):** Extra pure $p$-th powers $C u^p$ are already additive. For a non-$p$-multiple power $C u^d$ ($d \ge 2$, $p \nmid d$), the quadratic-and-higher increment error vanishes modulo $t^{m+1}$ if and only if $v(C) + (d - 2) h + 2 v(\Delta u) > m$ (for $d = 2$, sufficient condition $p v(C) + 2\bigl(\min(V_{\mathrm{cr}}, v(C) + 2 h) - \lambda\bigr) > p m$); strict channel separation $v(C) + d h > \lambda + p h$ alone is **insufficient** even when $\lambda + p h \le m$ (explicit counterexample: $p = 3, m = 21, \lambda = 1, v(a_1) = 13, h = r = 2, C = t^6, d = 2$ has $v(C u^2) = 10 > 7 = \lambda + 3 h$, yet at $S = t^7$ ($u^{(1)} = t^2, Z^{(1)} = 0$), $\Delta u = -t^3 + \dots$ yields $C(\Delta u)^2 = t^{12} \not\equiv 0 \pmod{t^{22}}$). Likewise, higher $p$-multiple powers $C u^{2p}$ with $v(C) > \lambda$ do **not** automatically linearize ($p = 3, m = 21, \lambda = 1, h = 1, M = t^2 u^6$: $u^{(1)} = t \implies v(\Delta u) = 2 \implies v(t^2 (\Delta u)^6) = 14 \le 21$).

*Verification (`Suite 2`, `2,481` exact checks):* Verified `(4)` across $p \in \{2, 3, 5, 7\}$ (rank 1 non-divisible sweep + rank-2 $\mathbb{Z}\omega \oplus \mathbb{Z}$); verified **100.00% exact match** between exact nonlinear box DFS and 1-shift linearized additive RREF `L_S` on `PURE-p3-m24` (`120/120`), `PURE-p3-m21-int4B` (`120/120`), `p=3, m=16, va1=6` lower floor (`80/80`), char-2 `p=2, m=16, va1=7` (`100/100`), all-3-NH-fail nonlinear `H1` (`729/729`, `solv=135`), and `PLANTED-p5-m34` (`60/60`, where 1-round fails on $>10$ trials); verified exact cubic formula `s23 + w1^2*z1 + w2*z1^2 == 0 mod 3` (`81/81`) at $m = 24$, and both scope-boundary counterexamples ($t^6 u^2$ and $t^2 u^6$).

---

## §3. Positive Breakthrough 2 + Sharp Obstruction on Smooth 2-Folds (`Theorem 2V-Phi`)

### Theorem 2V-Phi (2-Variable `P18(2)` Cracks `W17` in $O(1)$ Steps, Blocked by Genus-1 Curve Vanishing `W18-EllPhi`) `[Proved here]`
Let $p = 2$, $(K_1, v) \subseteq (K_2, v) \models T_{\mathrm{imp}}$ (arbitrary rank), and $a_0 \in \mathcal{O}_{K_1} \setminus \{0\}$ with $\alpha := v(a_0)$.

1. **Positive Breakthrough — `P18(2)` Cracks Front 4's `W17` Without Guessing Shears (`[Proved here]`):**
   For `W17`: $P_{17}(X_1, X_2, W) = W^2 + a_0 W + b(X_1, X_2) = 0$ with $b(X_1, X_2) = \Phi_5(X_1, X_2) + a_0^2 = X_1^4 + X_1^3 X_2 + X_1^2 X_2^2 + X_1 X_2^3 + X_2^4 + a_0^2$, the $s = 3$ bivariate Cartier–Hasse invariants (`P18(2)`) $\Phi_{(1, 0)}(X_1, X_2)$ and $\Phi_{(0, 1)}(X_1, X_2)$ are identically invariant under all polynomial $W$-peels $b \mapsto b + B_0^2 + a_0 B_0$ ($\deg B_0 < 8$) and satisfy the exact polynomial identities in $\mathbb{F}_2[a_0, X_1, X_2]$:
   $$\Phi_{(1, 0)}(X_1, X_2) \;=\; X_2^8 (X_1 + X_2)^{16} + a_0^8 X_2^4 (X_1 + X_2)^4 + a_0^{12},$$
   $$\Phi_{(0, 1)}(X_1, X_2) \;=\; X_1^8 (X_1 + X_2)^{16} + a_0^8 X_1^4 (X_1 + X_2)^4 + a_0^{12},$$
   $$\Phi_{(1, 0)}(X_1, X_2) + \Phi_{(0, 1)}(X_1, X_2) \;=\; (X_1 + X_2)^8 \bigl((X_1 + X_2)^{16} + a_0^8\bigr).$$
   Thus $\Phi_{(1,0)} + \Phi_{(0,1)}$ algorithmically exposes the exact singular shear line $\Delta := X_1 + X_2$. Substituting $X_2 = X_1 + \Delta$ gives the exact char-$2$ identity $\Phi_5(X_1, X_1 + \Delta) = X_1^4 + X_1 \Delta^3 + \Delta^4$ (with zero $X_1^2 \Delta^2$ term), and applying the single peel $W = W_1 + X_1^2 + \Delta^2$ (requiring **no** assumption $a_0 \in K_1^2$, valid for all $a_0 \in \mathcal{O}_{K_1} \setminus \{0\}$!) leaves the exact identity
   $$P_{17}(X_1, X_1 + \Delta, W_1 + X_1^2 + \Delta^2) \;=\; W_1^2 + a_0 W_1 + X_1 \Delta^3 + a_0(X_1^2 + \Delta^2) + a_0^2,$$
   where $\partial_{X_1}(X_1 \Delta^3) = \Delta^3$ immediately triggers fine initial-form Hensel (`F1`, using only `(A1)`) in $O(1)$ steps — completely bypassing `Suite 3B`'s $\Theta(\log_2 \alpha)$ infinite series $w_2 = \sum_{j \ge 1} a_0^{1 - 2^{1-j}} b^{1/2^j}$.

2. **Sharp Obstruction — Irreducible Genus-1 Curve Vanishing (`W18-EllPhi`) (`[Proved here]`):**
   Define the smooth 2-fold over $K_1$ ($\alpha = \omega_2 \in 2\Gamma_{K_1}$, $h := \pi_{\alpha/2}$, $a_0 := h^2$):
   $$P_{\mathrm{ell}}(X_1, X_2, W) \;:=\; W^2 + a_0 W + X_1 E(X_1, X_2)^2 + a_0^2 \;=\; 0, \qquad E(X_1, X_2) \;:=\; X_2^2 + X_2 + X_1^3 + X_1 + h.$$
   Then:
   - **(i) Curve slice $\{E = 0\}$ & critical band are EMPTY:** On $\{E = 0\}$ (and whenever $v(X_1 E^2) > 2\alpha$), $P_{\mathrm{ell}} = W^2 + a_0 W + a_0^2 = 0$ has **zero solutions** in any valued field of residue field $\mathbb{F}_2$ (since $u^2 + u + 1 \neq 0$ in $\mathbb{F}_2$). Hence both `T2` ($E = 0$) and `T4` (critical-band `UKP_2`) fail.
   - **(ii) Below-critical telescoping $K_2$-point exists:** In the cofinal rank-2 Hahn extension $K_2 = \mathbb{F}_2((t^{\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0 \oplus \mathbb{Z}}))$ with $a_0 = t^{\omega_2}$ ($h = t^{\frac{1}{2}\omega_2}$), choose $(x_1, x_2)$ inside the $2$-divisible Hahn subfield $\mathbb{F}_2((t^{\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0}))$ near $(1, 1) \in E_0(\mathbb{F}_2)$ — concretely, $x_1 := 1 + t^{\frac{1}{2}\omega_2 + \omega_0} \in \mathcal{O}_{K_2}^\times$ and $x_2 := 1 + t^{\frac{1}{4}\omega_2 + \omega_0} \in \mathcal{O}_{K_2}^\times$. Then $v(E(x_1, x_2)) = \frac{1}{4}\omega_2 + \omega_0$, every exponent of $b_{\mathrm{ell}}(x_1, x_2) = x_1 E(x_1, x_2)^2 + a_0^2$ lies in $\mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_0$ (hence admits all $2^j$-th roots in $K_2$, unlike e.g. $x_1 = 1 + t + t^{\omega_0}$ where odd-valuation $t E^2$ blocks roots!), $v(b_{\mathrm{ell}}(x_1, x_2)) = \frac{1}{2}\omega_2 + 2\omega_0 < 2\omega_2$, and the well-ordered Hahn series $w_2 = \sum_{j=1}^\infty a_0^{1 - 2^{1-j}} b_{\mathrm{ell}}(x_1, x_2)^{1/2^j} \in K_2$ gives an exact smooth $K_2$-point with $v(w_2) = \frac{1}{4}\omega_2 + \omega_0 < \omega_2$.
   - **(iii) `F1`, `F1tr`, `T3B`, and linear-shear `P18(2)` ALL fail:** At $(x_1, x_2, w_2)$, the original-coordinate initial form is $Z_1(Z_2^2 + Z_2 + Z_1^3 + Z_1)^2$, which vanishes to order $\ge 2$ along $E_0 = 0$ ($\nabla f = \mathbf{0} \implies$ `F1` fails; non-base $(x_1, x_2) \implies$ `F1tr` fails; $X_1 E^2$ is non-square $\implies$ `T3B` fails). The `P18(2)` invariants satisfy $D_{X_1}^{(1)} b_{\mathrm{ell}} = E^2$, $D_{X_2}^{(1)} b_{\mathrm{ell}} = 0$, so at $s = 3$:
     $$\Phi_{(1, 0)}(X_1, X_2)\big|_{h=0} \;=\; E_0(X_1, X_2)^{16}, \qquad \Phi_{(0, 1)}(X_1, X_2)\big|_{h=0} \;=\; 0,$$
     and at $(x_1, x_2)$, $v(E^{16}) = 4\omega_2 + 16\omega_0 < 8\omega_2 \le v(a_0^8 (D_{X_1}^{(2)} b_{\mathrm{ell}})^4)$. Because $E_0(X_1, X_2) = X_2^2 + X_2 + X_1^3 + X_1$ is smooth and irreducible of genus $1$ (containing no linear factor $X_2 + c X_1 + d$ over $\mathbb{F}_2$), **no base translation or $\mathrm{GL}_2(K_1)$ linear shear** can center $\Phi_{(1, 0)}$ or remove its cancellation along $E = 0$.

#### Proof
**(1)** Direct Hasse differentiation of $\Phi_5(X_1, X_2)$ in char $2$ gives $D_{X_1}^{(1)} \Phi_5 = X_2(X_1 + X_2)^2$, $D_{X_1}^{(2)} \Phi_5 = X_2(X_1 + X_2)$, $D_{X_1}^{(4)} \Phi_5 = 1$, $D_{X_1}^{(8)} \Phi_5 = 0$. Substituting into `P18(2)` at $s = 3$ ($E_0 = 0, E_1 = 8, E_2 = 12, E_3 = 14$) gives $\Phi_{(1,0)}$ and symmetrically $\Phi_{(0,1)}$; adding in char $2$ yields $(X_1^8 + X_2^8)(X_1 + X_2)^{16} + a_0^8(X_1^4 + X_2^4)(X_1 + X_2)^4 = (X_1 + X_2)^8((X_1 + X_2)^{16} + a_0^8)$. Expanding $\Phi_5(X_1, X_1 + \Delta) = \frac{X_1^5 + (X_1 + \Delta)^5}{\Delta} = X_1^4 + X_1 \Delta^3 + \Delta^4$ in char $2$ and substituting $W = W_1 + X_1^2 + \Delta^2$ cancels $X_1^4 + \Delta^4$ identically and leaves $W_1^2 + a_0 W_1 + X_1 \Delta^3 + a_0(X_1^2 + \Delta^2) + a_0^2$.

**(2)** Over $\mathbb{F}_2$, $u^2 + u + 1 = 1$ for $u \in \{0, 1\}$, so $W^2 + a_0 W + a_0^2 = 0$ has no solution in any Henselian valued field with residue field $\mathbb{F}_2$ (if $v(W) < \alpha$, $v(W^2) < v(a_0 W)$; if $v(W) > \alpha$, $v(a_0^2) < v(a_0 W)$; if $v(W) = \alpha$, rescaling $W = a_0 u$ reduces to $u^2 + u + 1 = 0 \pmod{\mathfrak{m}}$). For (ii), because $v(b_{\mathrm{ell}}) = \frac{1}{2}\omega_2 + 2\omega_0 < 2\omega_2$, the terms $a_0^{1 - 2^{1-j}} b_{\mathrm{ell}}^{1/2^j}$ have strictly increasing valuations $(1 - 2^{-j})\omega_2 + 2^{1-j}\omega_0 \uparrow \omega_2$ and telescope formally to $w_2^2 + a_0 w_2 = b_{\mathrm{ell}}$. For (iii), in char $2$, $D_{X_1}^{(1)}(X_1 E^2) = E^2$ and $D_{X_2}^{(1)}(X_1 E^2) = 0$; substituting $X_2 = c X_1 + d$ into $E_0(X_1, X_2)$ always leaves $X_1^3$ with coefficient $1$, so $E_0$ has no linear factor. $\square$

*Verification (`Suite 3`, `18` exact symbolic polynomial checks):* Verified exact symbolic peel-invariance and factorization of $\Phi_{(1,0)}, \Phi_{(0,1)}$ on `W17`, programmatic polynomial substitution $\Phi_5(X_1, X_1 + \Delta) = X_1^4 + X_1 \Delta^3 + \Delta^4$ and full equality for the peel $W = W_1 + X_1^2 + \Delta^2$, exact $E_0^{16}$ identity and explicit 2-divisible Hahn witness on `W18-EllPhi`, and non-existence of linear factors over $\mathbb{F}_2$.

---

## §4. Sharp No-Go Theorem for Coupled 2-Channel Cartier–Hasse Invariants (`Theorem NO-GO-2CH`)

We now test whether a **coupled 2-channel Cartier–Hasse invariant** $\mathcal{L}[S](V)$ can jump past the $\Theta(\log_p m)$ loop on odd-$p$ `T18` ($Z^p - a_0 Z + \beta w^p - S(V) \equiv 0 \pmod{t^{m+1}}$, $\beta = t^{r_0} b^p$, $1 \le r_0 < p$, $p v(a_0) > (p - 1) m$).

### Theorem NO-GO-2CH (Exact Phase Transition $p v(a_0) + \lambda > p m$ & Failure of $\mathcal{W}_{s, r_0}$-Projection) `[Proved here]`
Let $p \ge 2$ be any prime, $(K_1, v) \models \text{(A1)}$ (arbitrary rank), $m \in \Gamma_{\ge 0}$, $\beta = t^{r_0} b^p \in \mathcal{O}_{K_1}$ ($1 \le r_0 < p$, $\lambda = r_0 + p v(b)$), and $a_0 \in \mathcal{O}_{K_1}$ with $p v(a_0) > (p - 1) m$.

1. **Exact Phase Transition for Additive Differential Invariants (`[Proved here]`):**
   Consider any $K_1$-linear, translation-commuting differential polynomial operator of maximum Frobenius weight $s \ge 1$,
   $$\mathcal{L}[S](V) \;:=\; \sum_{j \ge 1} \sum_{r = 0}^{s} c_{j, r}\,\bigl(D_V^{(j)} S(V)\bigr)^{p^r} \qquad (c_{j, r} \in \mathcal{O}_{K_1}),$$
   that is simultaneously invariant modulo $t^{p^s m + 1}$ under **all** $Z$-peels $\Delta_Z S = B_0(V)^p - a_0 B_0(V)$ ($\deg B_0 < D$) AND **all** $w$-peels $\Delta_w S = \beta B_1(V)^p$ ($\deg B_1 < D$, where $D > j_0 + p^e$ for some $p^e > \max(j_0, J_{\max})$ and $J_{\max} := \max\{j : \exists r,\, c_{j, r} \neq 0\}$). Then for every $j_0 \ge 1$ with $p \nmid j_0$:
   $$v(c_{j_0, s}) \;>\; p^{s - 1}\bigl(p m - p v(a_0) - \lambda\bigr) \qquad \Bigl(= p^s\bigl(m - v(a_0) - \tfrac{\lambda}{p}\bigr)\Bigr).$$
   Consequently, there is an **exact phase transition at $p v(a_0) + \lambda = p m$**:
   - **Upper strip ($p v(a_0) + \lambda > p m$):** The standard 1-variable invariant $\Phi_1[S](V)$ ($v(c_{1, s}) = 0$) **IS** simultaneously $(Z, w)$-peel-invariant modulo $t^{p^s m + 1}$ — **and** this is the exact band where $v(a_0) + \frac{\lambda}{p} > m$, so primal Picard already converges in $O(1)$ rounds!
   - **Lower band ($(p - 1) m < p v(a_0) \le p m - \lambda$):** Every $(Z, w)$-peel-invariant $\mathcal{L}$ loses valuation $> p^s(m - v(a_0) - \lambda/p)$ (at the Regime-4 floor $p v(a_0) = (p-1) m + 1$, losing $> p^{s-1}(m - \lambda - 1)$!), rendering $\mathcal{L}[S]$ completely blind modulo $t^{p^s m + 1}$ to the critical window $v(D_V^{(j_0)} S) \in \bigl(\frac{p-1}{p} m + \frac{\lambda}{p},\; m\bigr]$ where the $\Theta(\log_p m)$ loop lives!

2. **Exact $\mathcal{W}_{s, r_0}$ Disjointness AND Center-Splitting Counterexample (`[Proved here]`):**
   For every $B_1(V) \in K_1[V]$, the $w$-peel discrepancy $\Phi_1[\beta B_1^p](V)$ lies entirely inside the translation-invariant direct-sum subspace
   $$\mathcal{W}_{s, r_0} \;:=\; \bigoplus_{k=1}^s t^{r_0 p^{s-k}} K_1[V]^{p^{s-k+1}} \;\subset\; K_1[V],$$
   which is strictly disjoint from $K_1[V]^{p^s}$ (both coefficientwise and pointwise at every $v_2 \in K_2$, since every summand has exact $p$-adic valuation $s - k < s$).
   **Yet projecting modulo $\mathcal{W}_{s, r_0}$ ($\Pi_{\mathrm{kill}-\mathcal{W}}$) fails to restore shift-invariant centering:** at $p = 3, m = 16, v(a_0) = 11, \lambda = 4, s = 2$, on $S(V) = t^4(V - 1)^4 = t^4(V^4 - V^3 - V + 1)$, the valid $w$-peel $\widetilde{S}(V) = S(V) + t^4 V^3 = t^4(V^4 - V + 1)$ produces
   $$\Phi_1[\widetilde{S}](V) \;=\; t^{36}(V - 1)^{27} + a_0^9 t^{12} V^3 \;\equiv\; t^{36}(V - 1)^{27} + t^{111} V^3 \pmod{t^{145}}.$$
   Because $t^{111} V^3$ has $V$-degree $3 \notin 9\mathbb{Z}$ and $t$-exponent $111 \equiv 0 \pmod 3$, it lies **outside** $\mathcal{W}_{2, 1} = t^3 K_1[V]^9 \oplus t K_1[V]^3$. At the witness $V = 1 + t^4$, $\Phi_1[S](1 + t^4)$ has valuation $123$, whereas BOTH $\Phi_1[\widetilde{S}](1 + t^4)$ AND $\Pi_{\mathrm{kill}-\mathcal{W}}(\Phi_1[\widetilde{S}])(1 + t^4)$ drop to valuation **$111 < 123 < 144 = 9 m$**, destroying the true center $V = 1$.

#### Proof
**(1)** Let $J_{\max}$ be the maximum derivative order $j$ appearing in $\mathcal{L}$, fix $j_0 \ge 1$ with $p \nmid j_0$, and pick $e \ge 1$ with $p^e > \max(j_0, J_{\max})$ (assume $D > j_0 + p^e$). Test $\mathcal{L}[\Delta_Z S] \equiv 0 \pmod{t^{p^s m + 1}}$ on the monomial $B_0(V) = V^{j_0 + p^e}$, so $\Delta_Z S = V^{p j_0 + p^{e+1}} - a_0 V^{j_0 + p^e}$. By Lucas's theorem modulo $p$:
- For $j \le J_{\max} < p^e$, $D_V^{(j)}(-a_0 V^{j_0 + p^e}) = -a_0 \binom{j_0}{j} V^{j_0 - j + p^e}$ (nonzero only for $j \le j_0$, contributing $V$-exponent $(j_0 - j + p^e) p^r$ at weight $p^r$).
- Similarly, $D_V^{(j)}(V^{p j_0 + p^{e+1}}) = \binom{p j_0}{j} V^{p j_0 - j + p^{e+1}}$ (nonzero only for $j \le p j_0$, contributing $V$-exponent $(p j_0 - j + p^{e+1}) p^r$ at weight $p^r$).
Extract the coefficient of **$V^{p^{e + s}}$** in $\mathcal{L}[\Delta_Z S]$:
- Since $0 \le j_0 - j < p^e$ and $r \le s$, $(j_0 - j + p^e) p^r = p^{e + s}$ has the **unique** solution $r = s, j = j_0$ (with $\binom{j_0}{j_0} = 1$, contributing $-c_{j_0, s} a_0^{p^s}$).
- Since $0 \le p j_0 - j < p^{e+1}$ and $r \le s$, $(p j_0 - j + p^{e+1}) p^r = p^{e + s}$ has the **unique** solution $r = s - 1, j = p j_0$ (with $\binom{p j_0}{p j_0} = 1$, contributing $+c_{p j_0, s - 1}$).
Hence without any Vandermonde loss or division by $p$:
$$c_{p j_0, s - 1} - c_{j_0, s}\, a_0^{p^s} \;\equiv\; 0 \pmod{t^{p^s m + 1}}. \tag{5}$$
Next, test $\mathcal{L}[\Delta_w S] \equiv 0 \pmod{t^{p^s m + 1}}$ on $B_1(V) = V^{j_0 + p^e}$, so $\Delta_w S = \beta V^{p j_0 + p^{e+1}}$. Extracting the coefficient of $V^{p^{e + s}}$ gives the unique term ($r = s - 1, j = p j_0$):
$$c_{p j_0, s - 1}\, \beta^{p^{s - 1}} \;\equiv\; 0 \pmod{t^{p^s m + 1}}. \tag{6}$$
Multiplying `(5)` by $\beta^{p^{s - 1}}$ and combining with `(6)` yields:
$$c_{j_0, s}\, a_0^{p^s} \beta^{p^{s - 1}} \;\equiv\; 0 \pmod{t^{p^s m + 1}} \quad\Longrightarrow\quad v(c_{j_0, s}) + p^s v(a_0) + p^{s - 1} \lambda \;>\; p^s m,$$
i.e., $v(c_{j_0, s}) > p^{s - 1}(p m - p v(a_0) - \lambda)$ (already division-free in $\Gamma$ since $s \ge 1$). Conversely, when $p v(a_0) + \lambda > p m$, writing $\frac{p(p^k - 1)}{p - 1} = p + p^2 \frac{p^{k-1} - 1}{p - 1}$, every $k \in \{1, \dots, s\}$ term of $\Phi_1[\beta B_1^p](V)$ satisfies
$$\begin{aligned}
E_k v(a_0) + p^{s - k}\lambda &\;=\; p^{s - k}\bigl(p v(a_0) + \lambda\bigr) + p^{s - k + 1} \frac{p^{k-1} - 1}{p - 1} \cdot p v(a_0) \\
&\;>\; p^{s - k}\cdot p m + p^{s - k + 1}(p^{k-1} - 1) m \;=\; p^{s - k + 1} m + \bigl(p^s - p^{s - k + 1}\bigr) m \;=\; p^s m,
\end{aligned}$$
using $p v(a_0) > (p - 1) m$ in the second summand. Hence $\Phi_1[\beta B_1^p](V) \equiv 0 \pmod{t^{p^s m + 1}}$ identically for all $k = 1, \dots, s$.

**(2)** For each $k \in \{1, \dots, s\}$, $a_0^{E_k} (D_V^{(p^k)}(\beta B_1^p))^{p^{s-k}} = t^{r_0 p^{s-k}} (a_0^{E_k / p^{s-k+1}} b\, D_V^{(p^{k-1})} B_1(V))^{p^{s-k+1}} \in t^{r_0 p^{s-k}} K_1[V]^{p^{s-k+1}}$ (since $p^{s-k+1} \mid E_k$). Translation invariance of $K_1[V]^{p^{s-k+1}}$ and pairwise-distinct $p$-adic valuations $s - k$ establish direct-sum disjointness from $K_1[V]^{p^s}$. The $S(V) = t^4(V - 1)^4$ computation follows directly from $D_V^{(3)}(t^4(V^4 - V + 1)) = t^4 V$. $\square$

*Verification (`Suite 4`, `19` exact symbolic checks):* Verified exact phase boundary $p v(a_0) + \lambda > p m$ across $p \in \{2, 3, 5\}$, exact $\mathcal{W}_{s, r_0}$ disjointness of every nonzero monomial of $\Phi_1[\beta B_1^p]$, and exact evaluations $v(\Phi_1[S](1+t^4)) = 123$ vs $v(\Phi_1[\widetilde{S}](1+t^4)) = v(\Pi_{\mathrm{kill}-\mathcal{W}}(\Phi_1[\widetilde{S}])(1+t^4)) = 111$ on $S(V) = t^4(V - 1)^4$.

---

## §5. Consequences for Pillar 1 Scaling (`T18` / `T19`)

1. **Unified Diagnosis of Odd-$p$ `T18` (`[Proved here]`):** Combining `Theorem L-4B` (§2) with `Theorem NO-GO-2CH` (§4) closes the entire story of why separated channels / Cartier–Hasse invariants cannot jump past $\Theta(\log_p m)$ on odd-$p$ `T18`:
   - `Theorem L-4B` proves that bilinear Regime 4B IS secretly an exact additive 2-channel system $L_S(\Delta u, \Delta Z)$ after 1 Cartier shift — **but** its linear coefficients $(a_1 u^{(1)}(V), a_1 Z^{(1)}(V))$ depend on $V$ (breaking 3-variable `(A3)` directly), AND `Theorem NO-GO-2CH` proves that even with *constant* $a_0$, no 2-channel differential invariant can survive below $p v(a_0) + \lambda \le p m$!
   - Thus unrolling $L_S$ in $V$ inevitably creates an unbounded-degree ($\deg = \Theta(\log_p m)$) polynomial system in the $p$ Cartier variables $(V_0, \dots, V_{p-1})$.
2. **Exact Remaining Paths (`[Open]`):**
   - **Smooth 2-Fold Transfer / `(A5)_2` (Front 4):** Both `W18-EllPhi` (§3) and odd-$p$ `T18` (§4) point cleanly to Front 4's Bottleneck A ($\mathcal{H}_2^{\mathrm{cof}}$) — keeping the 2-fold intact via a surface model scheme `(A5)_2` rather than eliminating $(w, Z)$ into $V$.
   - **Constant-$a_0$ Additive `T18` Special Case (`[Open]`):** Notice that in the *pure constant-$a_0$ additive* case $Z^p - a_0 Z + \beta w^p - S(V) \equiv 0$ (unlike bilinear Regime 4B), if $S(V)$ is reduced to linear-odd normal form, `T1` (`(A3)` in 3 variables $(V, w, Z)$) DOES transfer it in 1 step; `Theorem NO-GO-2CH` shows only that naive $\Phi_1[S](V)$ cannot perform Stage 2 centering when $p v(a_0) + \lambda \le p m$ (one must either avoid $w$-peels that cross $\mathcal{W}_{s, r_0}$ via a non-linear / 2-variable curve invariant, or invoke surface transfer `(A5)_2`).
