# Nonlinear Bounded-Degree Existential Compression on $V_a^{(Q_8)}$: Complete Collapse of the Top Stratum & Exact Multi-Stratum Frontier

*Exact zero-float verification script: [`scripts/test_facea_q8_nonlinear.py`](scripts/test_facea_q8_nonlinear.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*
*Status tags: ✅ proved here · 🟡 finite verification / sketch · ❌ disproved · ❓ open.*

---

## Executive Verdict

| Target / Hypothesis | Verdict | Sharpest Result |
|---|---|---|
| **Theorem 4.1's $\Theta(M)$-precision family $(a_r, \tilde a_r)$ ($M = 16s+10$)** | **✅ COMPLETELY COLLAPSED** (by a 1-line $\exists$-formula!) | Despite $v(a_r - \tilde a_r) = \frac{3}{2}M \to \infty$ and $\rho(Q_8) = \frac{3}{4} > \frac{1}{2}$, $(a_r, \tilde a_r)$ is separated for **all** odd $r \ge 1$ (standard & nonstandard) by the single depth-3 $\lambda$-valuation inequality $16\,v(\lambda_1(\sigma(a))) + 10 \neq v(a)$ (Theorem 2.1). |
| **Entire top-stratum slice $B_{\mathrm{top}}^{(Q_8)} = \{v(a)=8r+2,\, u_2=1,\, r_1=1\}$ ($r \ge 2$)** | **✅ 100% COMPRESSED** (Theorem 3.1, all $r \ge 2$, incl. nonstandard!) | A **single** bounded-degree nonlinear existential $\mathcal{L}_{\mathrm{val}}(t)$-certificate $\Phi_{\mathrm{top}}(a) \equiv \text{(O1)} \vee \text{(O2)} \vee \exists \tilde H_0, H_1 \in \mathcal{O}_K\,(\dots)$ is **sound in every `(A1)`-field $E$** and **100% complete over $K = \mathbb{F}_2((t))$** for all $r \ge 2$! Verified exhaustively on all $65{,}536$ balls at $M = 18$ (**13,312/13,312 caught, 0 missed, 0 unsound**) and stressed at $M = 26, 34$ (277/277 caught, 0 unsound). |
| **Full residue map $M \equiv 1, 3, 4, 5, 6 \pmod 8$ of $V_a^{(Q_8)}$** | **✅ PARTIALLY COMPRESSED** | Exact ratios computed through $M = 14$ plus $M = 18$ ($109/256$). Universal low-precision obstructions compress $1/2$ of $M \equiv 3, 5 \pmod 8$ ($u_1 = 1$), $1/4$ of $M \equiv 1 \pmod 8 \ge 9$ ($u_1 = u_2 = 1$), and $100\%$ of the $M = 12$ top stratum ($768/768$ caught). |
| **Supercritical homogeneous cousins $A_8^{\mathrm{hom}} = K^4 + t K^8$ ($\rho = \frac{5}{8}$) & $B_8^{\mathrm{hom}} = K^8 + t K^8$ ($\rho = \frac{3}{4}$)** | **✅ OPEN-BALL EMPTINESS PROVED; ❓ FULL COMPRESSION OPEN** | Both have nonempty interior in $E$ at $M \equiv 2 \pmod 8$ ($u \equiv 1+t+t^2 \pmod{t^4}$ on $A_8^{\mathrm{hom}}$, measure $1/8$; $\{u_2=1, r_1=1\}$ on $B_8^{\mathrm{hom}}$, measure $1/4$, proved for **all** $d \ge 1$). Yet on $a \in K^2$ ($r(a) = 0$), infinitely many strata $d = 8m+1$ remain active. |
| **True surviving frontier defeating ALL single-anchor nonlinear certificates** | **✅ ISOLATED: $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ & $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$** | On $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ ($v(a) = 8r+2, u_2=1, r(a) \equiv 0$), **every** depth-1,2,3 $\lambda$-ratio vanishes identically, there is **no $t^3$-anchor** to select a unique stratum, **$\lfloor r/3 \rfloor = \Theta(M)$ strata** $d = 8m+1$ are simultaneously active, and each stratum $d = 8m+1$ branches into **$2^m$** non-unique anchors ($H_8(t^8)$ has $m$ free bits). |

---

## 1. Full Residue Map of $V_a^{(Q_8)}$ and Comparison with $A_8, B_8$ ✅

Let $K = \mathbb{F}_2((t))$, $R = \mathbb{F}_2[[t]]$, $a = t^M u$ ($u = 1 + \sum_{i \ge 1} u_i t^i$). Recall:
$$V_a^{(Q_8)} : \; Y^2 + Y = \frac{1}{a\,Q_8(X_1, X_2)} + 1, \qquad Q_8(X_1, X_2) = t^3 + t^8 \wp(X_1/t)^4 + t X_2^8.$$
For comparison we also analyze the simpler supercritical ($\rho > 1/2$) additive surfaces:
- $A_8^{\mathrm{aff}} := t^3 + K^4 + t K^8$ ($\rho = 5/8$), $A_8^{\mathrm{hom}} := K^4 + t K^8$ ($\rho = 5/8$);
- $B_8^{\mathrm{aff}} := t^3 + K^8 + t K^8$ ($\rho = 3/4$), $B_8^{\mathrm{hom}} := K^8 + t K^8$ ($\rho = 3/4$).

### 1.1 Exact Emptiness Ratios & Universal Low-Precision Obstructions on $V_a^{(Q_8)}$ ✅

By exact $W$-duality ($W = Y^2+Y+1$, $v(W) = -2d$, $q = 2d - M$, $E_{\mathrm{cut}} = 4d - M$), Suites 1A & 3B establish:

| $M$ | $M \bmod 8$ | Active $d$ | Exact Empty Ratio | Universal Low-Precision $\exists$-Obstruction (All $M$) |
|---|---|---|---|---|
| $7, 8$ | $7, 0$ | $v(aQ_8)=0$ | $0$ | None (always solvable: $X_2 = t^{-(M+1)/8}$ or $X_1 = t^{-M/8}$) ✅ |
| $1, 9$ | $1$ | $[1,2];\,[1,5,6]$ | $5/8,\; 177/256$ | For all $M \equiv 1 \pmod 8 \ge 9$: $u_1 = u_2 = 1 \implies E$ (measure $1/4$) ✅ |
| $2, 10, 18$ | $2$ | $[1];\,[1,5];\,[1,5,9]$ | $1/2,\; 15/32,\; 109/256$ | $u_2 = 0 \implies$ solved ($d=1$); $B_{\mathrm{top}} = \{u_2=1, r_1=1\}$ compressed (Thm 3.1) ✅ |
| $3, 11$ | $3$ | $[2,3];\,[2,6,7]$ | $25/32,\; 425/512$ | For all $M \equiv 3 \pmod 8$: **$u_1 = 1 \implies E$** (measure $1/2$) ✅ |
| $4, 12$ | $4$ | $[2];\,[2,6]$ | $3/4,\; 45/64$ | $M=12$ top stratum $q=0$ compressed 100% ($768/768$, Suite 3D) ✅ |
| $5, 13$ | $5$ | $[3,4];\,[3,7,8]$ | $7/8,\; \text{—}$ | For all $M \equiv 5 \pmod 8$: **$u_1 = 1 \implies E$** (measure $1/2$) ✅ |
| $6, 14$ | $6$ | $[3];\,[3,7]$ | $7/8,\; 875/1024$ | Multi-stratum ($d = 4k+3$) ❓ |

*Proof of the odd-$M$ universal obstructions ✅:* For $M \equiv 3, 5 \pmod 8$, every active stratum has $d \ge 2$, so $W_{\mathrm{unit}}^{-1} \equiv 1 \pmod{t^2}$ (no $t^1$ term) and $c_{q+1}(z_0) = u_1$. Both $q \equiv 1 \pmod 8$ ($q+1 \equiv 2 \pmod 8$ forbidden) and $q = 3$ ($c_4(Q_8) = 0$ when $v(Q_8) = 3$ since $v(X_1) \ge 1 \implies (X_1^2+tX_1)^4 \in t^{12}R$) force $u_1 = 0$. Hence $v(a - t^s x^8(1+t)) \ge v(a) + 2$ ($s \in \{3, 5\}$) obstructs $V_a^{(Q_8)}(E)$ in every char-2 valued field with $v(t) = 1, k_E = \mathbb{F}_2$. For $M = 8r + 1 \ge 9$, $d \ge 2$ forces $u_1 = 0$ while $d = 1$ ($q = 1 - 8r \le -7$) forces $u_1 = 1, u_2 = 0$; hence $u_1 = u_2 = 1$ is universally empty. ∎

### 1.2 Open-Ball Emptiness of Homogeneous $A_8^{\mathrm{hom}}$ and $B_8^{\mathrm{hom}}$ ✅

By rescaling $(X_1, X_2) \mapsto (t^{2k} X_1, t^k X_2)$ ($A_8$) or $(t^k X_1, t^k X_2)$ ($B_8$), $V_a^{(A_8^{\mathrm{hom}})}$ and $V_a^{(B_8^{\mathrm{hom}})}$ depend only on $M \bmod 8$, with **infinitely many** active strata $d \to \infty$ ($2d - M \equiv 0, 1, 4$ or $0, 1 \pmod 8$). Define the parameter-free $\lambda$-ratio (independent of $t^M$ for all even $M = 2d$):
$$r(a) \;:=\; \frac{\lambda_1(a)}{\lambda_0(a)} \;=\; \frac{\lambda_1(u)}{\lambda_0(u)} \;=\; u_1 + (u_3 + u_1 u_2) t + O(t^2) \;\in\; \mathcal{O}_K, \qquad r_1(a) := c_1(r(a)) = u_3 + u_1 u_2.$$

**Proposition 1.1 (Universal Open-Ball Emptiness for All $d \ge 1$) ✅.**
Let $M \equiv 2 \pmod 8$. Because $W_{\mathrm{unit}} = P(t)^2 + t^d P(t) + t^{2d}$ is purely even mod $t^d$, for every $d \ge 5$ we have $W_{\mathrm{unit}}^{-1} \equiv F(t^2) \pmod{t^d}$. Writing $u^{-1} = A(t^2)(1 + t r(a)^2)$ with $A(t^2) = \lambda_0(u^{-1})^2$:
1. **On $B_8^{\mathrm{hom}}$ ($K^8 + t K^8$):** Active strata are $d = 4k+1$ ($k \ge 0$). If $u_2 = 1$ ($d = 1$ fails) and $r_1(a) = 1$, then at every $d = 4k+1 \ge 5$, $c_2(z_0) = 0 \implies w_2 = u'_2$ forces $c_3(z_0) = r_1(a) = 1 \neq 0$. Thus $\{u_2 = 1, r_1 = 1\}$ (measure $1/4$) lies **entirely inside** $E_{V^{(B_8^{\mathrm{hom}})}}$.
2. **On $A_8^{\mathrm{hom}}$ ($K^4 + t K^8$):** Active strata are all odd $d \ge 1$. On the open ball $u \equiv 1 + t + t^2 \pmod{t^4}$ ($u_1 = u_2 = 1, u_3 = 0 \implies r_1 = 1$, measure $1/8$), $d = 1$ fails ($u_2 = 1$), all $d = 4k+3 \ge 3$ ($q \equiv 4 \pmod 8$) fail ($c_{q+1} = u_1 = 1 \neq 0$ at slot $5 \pmod 8$), and all $d = 4k+1 \ge 5$ fail ($c_{q+3} = r_1 = 1 \neq 0$). Hence $E_{V^{(A_8^{\mathrm{hom}})}}$ has **nonempty interior** (measure $\ge 1/8$, Suite 1B). ∎

---

## 2. Exact Global $\lambda$-Anchor Identity & Collapse of Theorem 4.1 ✅

On $V_a^{(Q_8)}$ at $M = 8r + 2$ ($r \ge 1$), the sphere $\{v(a) = M\}$ splits cleanly into three disjoint clopen pieces:
1. $u_2 = 0$ (measure $1/2$): 100% solved at $d = 1$.
2. **$B_{\mathrm{top}}^{(Q_8)} := \{u_2 = 1,\, r_1(a) = 1\}$** (measure $1/4$): by Proposition 1.1, **every lower stratum** $d' = 4k + 1$ ($0 \le k < r$) fails identically, leaving **only the top stratum** $d = 4r + 1$ ($q = 0$) active!
3. **$B_{\mathrm{mid}}^{(Q_8)} := \{u_2 = 1,\, r_1(a) = 0\}$** (measure $1/4$): both $d = 1$ and the top stratum $d = 4r+1$ ($c_3(z_0) = r_1 = 0 \neq 1$) fail, leaving the $r - 1$ intermediate strata $d = 4k+1$ ($1 \le k \le r-1$) active.

On $q = 0$, $v(Q_8) = 0 \iff v(X_1) = 0, v(X_2) \ge 0$. Writing $X_1 = 1 + t \tilde X_1$ gives $(X_1^2 + t X_1)^4 = 1 + t^4 + t^8 \wp(\tilde X_1)^4 = 1 + t^4 + t^{12} R^4$, so the exact top-stratum image has **no $\wp$-chains**:
$$Q_8(R^\times \times R) \;=\; 1 + t^3 + t^4 + t^{12} R^4 + t R^8.$$

### 2.1 Depth-2 $\lambda$-Anchor Identity ✅

Decompose $r(a) = \lambda_1(a)/\lambda_0(a) = \alpha(a)^2 + t \beta(a)^2$ ($\alpha := \lambda_0(r(a))$, $\beta := \lambda_1(r(a))$; on $B_{\mathrm{top}}$, $v(\beta) = 0$), and define the bounded-degree, parameter-free $\lambda$-rational functions of $a$:
$$\sigma(a) \;:=\; \frac{\alpha(a)}{\beta(a)} \;\in\; \mathcal{O}_K, \qquad \tilde Y_0(a) \;:=\; \frac{\lambda_0(a)}{a}\,\beta(a)^2, \qquad \tilde W_0(a) \;:=\; \tilde Y_0(a)^2 + \tilde Y_0(a) + 1.$$

**Lemma 2.1 (Exact Global Char-2 Anchor Identity) ✅.**
In **every** characteristic-2 valued field $E$ with $v(t) = 1$, since $a = \lambda_0(a)^2(1 + t r(a)^2) = \lambda_0(a)^2(1 + t \alpha^4 + t^3 \beta^4)$, we have the **exact** identity (no truncation, Suite 2A):
$$\frac{1}{a\,\tilde Y_0(a)^2} \;=\; \frac{a}{\lambda_0(a)^2\,\beta(a)^4} \;=\; \beta(a)^{-4} \;+\; t\,\sigma(a)^4 \;+\; t^3.$$

**Corollary 2.2 (Anchor Localization & First-Half Obstructions O1, O2, O23) ✅.**
Suppose $a \in B_{\mathrm{top}}^{(Q_8)}$ ($M = 8r + 2$, $d = 4r + 1$) admits a solution $(X_1, X_2, Y)$ with $Y = \tilde Y_0(a)(1 + \varepsilon)$. Since $(a Y^2)^{-1} \equiv Q_8(X_1, X_2) \pmod{t^d}$:
1. Matching the even part into $K^4 \pmod{t^d}$ forces $(1+\varepsilon)^{-2} \in 1 + t^4 R^4 \pmod{t^d}$; matching the $3 \pmod 4$ part $t^3 (1+\varepsilon)^{-2} \equiv t^3 \pmod{t^d}$ forces $(1+\varepsilon)^{-2} \equiv 1 \pmod{t^{4r-2}}$, hence $(1+\varepsilon)^{-2} \equiv 1 \pmod{t^{4r}}$, so $v(\varepsilon) \ge 2r$ and **$v(Y - \tilde Y_0(a)) \ge -d + 2r = -(2r+1)$**.
2. Matching $c_4 = 1$ ($r \ge 2$) and $c_8 = 0$ ($r \ge 3$) in $\beta^{-4} \pmod{t^d}$ forces **(O1 false)**: $\beta \equiv 1 + t \pmod{t^2}$ ($r=2$) or $\beta \equiv 1 + t + t^2 \pmod{t^3}$ ($r \ge 3$).
3. Matching $t\sigma^4 = t\lambda_0(\sigma)^8 + t^5 \lambda_1(\sigma)^8 \in t R^8 \pmod{t^d}$ forces $4 v(\lambda_1(\sigma)) + 2 \ge 2r$, i.e., **(O2 false)**: $16\,v(\lambda_1(\sigma(a))) + 10 \ge v(a)$.
4. **Theorem 2.1 (Collapse of Theorem 4.1's Family) ✅:** For odd $r = 2s + 1$ ($M = 16s + 10$) and $u_1 = 0$, expanding $(a W)^{-1}$ at $t^d = t^{4r+1} \equiv 5 \pmod 8$ gives $c_{4r+1}(z_0) = 1 + c_{2r}(\sigma^2) = 0$, forcing $v(\lambda_1(\sigma(a))) = (M - 10)/16$. Thus the single bounded-degree existential $\mathcal{L}_{\mathrm{val}}(t)$-formula
   $$\Phi_{\mathrm{O23}}(a) \;\equiv\; v(a) \equiv 10 \pmod{16} \;\wedge\; u_1 = 0 \;\wedge\; u_2 = 1 \;\wedge\; r_1 = 1 \;\wedge\; 16\,v\big(\lambda_1(\sigma(a))\big) + 10 \neq v(a)$$
   separates $\tilde a_r$ ($v(\lambda_1(\sigma)) = \infty$, **caught!**) from $a_r$ ($v(\lambda_1(\sigma)) = (M-10)/16$, **not caught!**) for **every** odd $r \ge 1$ (standard and nonstandard; Suite 2B). ∎

---

## 3. Theorem 3.1: Complete 2nd-Order Nonlinear Dual Compression of $B_{\mathrm{top}}^{(Q_8)}$ (All $r \ge 2$) ✅

Can pairs $(b_r, \tilde b_r) \in B_{\mathrm{top}}^{(Q_8)}$ that **evade** (O1), (O2), and $\Phi_{\mathrm{O23}}$ (Suite 4: $v(b_r - \tilde b_r) > \frac{3}{2} M$) still be compressed? **YES — 100% of $B_{\mathrm{top}}^{(Q_8)}$ compresses for ALL $r \ge 2$!**

Write $Y = \tilde Y_0(a) + Z$ with $v(Z) \ge -(2r+1)$ (Corollary 2.2(1)), so $W = \tilde W_0(a) + \wp(Z)$ and
$$\frac{1}{a(\tilde W_0 + \wp(Z))} \;=\; \frac{1}{a \tilde W_0} \;+\; \frac{\wp(Z)}{a \tilde W_0^2} \;+\; \frac{\wp(Z)^2}{a \tilde W_0^3} \;+\; O(t^{12r}).$$

**Lemma 3.1 (Quadratic Taylor Remainder Miracle for All $r \ge 2$) ✅.**
For any $a \in B_{\mathrm{top}}^{(Q_8)}$ ($r \ge 2$) and any $Z \in K$ with $v(Z) \ge -(2r+1)$, we have
$$\frac{\wp(Z)^2}{a\,\tilde W_0(a)^3} \;\in\; t^{12} R^4 + t R^8 + t^{2d+1} R.$$
*Proof.* Since $v(\wp(Z)^2) \ge -(8r+4)$ and $v(a\tilde W_0^3) = -4d = -(16r+4)$, the term has valuation $\ge 8r$. Moreover $\wp(Z)^2 = Z^4 + Z^2 = c t^{-(8r+4)} + O(t^{-8r})$ has no $t^{-(8r+3)}, t^{-(8r+2)}, t^{-(8r+1)}$ terms. On $B_{\mathrm{top}}$, $c_2(z_0) = 0$ forces $w_2 = u_2 + u_1 = 1 + u_1$, so $a \tilde W_0^3 = t^{-4d}(1 + u_1 t + t^2)(1 + (1+u_1)t^2) + O(t^{-4d+3}) = t^{-4d}(1 + u_1 t + u_1 t^2 + O(t^3))$. Because $(1 + u_1 t + u_1 t^2)^{-1} \equiv 1 + u_1 t + \mathbf{0 \cdot t^2} \pmod{t^3}$ for both $u_1 \in \{0, 1\}$, we obtain $\frac{\wp(Z)^2}{a \tilde W_0^3} \equiv c(t^{8r} + u_1 t^{8r+1} + 0\cdot t^{8r+2}) \pmod{t^{8r+3}}$ (Suite 3A). For all $r \ge 2$, $8r \ge 16 \ge 12$ lies in $t^{12} R^4$ and $8r+1$ lies in $t R^8$. *(At $r = 1$, $8r = 8 < 12$ is forbidden, explaining the unique $r = 1$ exception!)* ∎

**Theorem 3.1 (Complete Nonlinear Bounded-Degree $\exists$-Certificate for $B_{\mathrm{top}}^{(Q_8)}$, All $r \ge 2$) ✅.**
For any $a \in B_{\mathrm{top}}^{(Q_8)}$ with $v(a) = 8r + 2$ ($r \ge 2$), define the bounded-degree existential $\mathcal{L}_{\mathrm{val}}(t)$-formula $\Phi_{\mathrm{top}}(a) \equiv \text{(O1)} \vee \text{(O2)} \vee \Phi_{\mathrm{dual}}(a)$, where $\Phi_{\mathrm{dual}}(a)$ states:
$$\exists\,\tilde H_0, H_1 \in \mathcal{O}_K,\;\exists\,\xi, \eta \in K:\quad \left\{\begin{aligned}
&\tilde H_0^2 + \tilde H_0 = t H_1^2, \qquad g := \tilde H_0\, a\,\tilde W_0(a)^2,\\
&v\!\left(\lambda_0^{(4)}(t^{12} g)\right) \ge 1, \qquad v\!\left(\lambda_0^{(8)}(t g)\right) \ge 1,\\
&\tilde H_0\,\tilde W_0(a) + g(1 + t^3 + t^4) + 1 = \xi^2 + \xi + t \eta^2.
\end{aligned}\right.$$
1. **Universal Soundness ✅:** In **every** `(A1)`-valued field $E$ (including all nonstandard models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$), $E \models \Phi_{\mathrm{top}}(a) \implies V_a^{(Q_8)}(E) = \emptyset$.
2. **Exact Completeness over $K = \mathbb{F}_2((t))$ ✅:** For every $r \ge 2$ and every $a \in B_{\mathrm{top}}^{(Q_8)}$, $V_a^{(Q_8)}(K) = \emptyset \iff K \models \Phi_{\mathrm{top}}(a)$.

*Proof.*
**(1) Soundness:** Suppose $(X_1, X_2, Y) \in V_a^{(Q_8)}(E)$ and (O1), (O2) fail. By Corollary 2.2(1), $Y = \tilde Y_0(a) + Z$ with $v(Z) \ge -(2r+1)$. Multiply $(a(\tilde W_0 + \wp(Z)))^{-1} - (1+t^3+t^4) = Q_8(X_1, X_2) - (1+t^3+t^4) \in t^{12}\mathcal{O}_E^4 + t\mathcal{O}_E^8$ by $g = \tilde H_0 a \tilde W_0^2$ ($v(g) \ge -2d$). Because $v(\lambda_0^{(4)}(t^{12}g)) \ge 1$ and $v(\lambda_0^{(8)}(tg)) \ge 1$, $g$ annihilates $t^{12}\mathcal{O}_E^4 + t\mathcal{O}_E^8 + t^{2d+1}\mathcal{O}_E$ modulo $S_2(E)$ (which includes the quadratic remainder by Lemma 3.1!). Meanwhile $g \cdot \frac{\wp(Z)}{a\tilde W_0^2} = \tilde H_0(Z^2+Z) = \wp(\tilde H_0 Z) + t(H_1 Z)^2 \in S_2(E)$. Hence $\tilde H_0 \tilde W_0 + g(1+t^3+t^4) \in S_2(E)$, contradicting the last axiom $1 \notin S_2(E)$.

**(2) Completeness:** Suppose (O1), (O2) fail and $V_a^{(Q_8)}(K) = \emptyset$. Set $U := t^{12} R^4 + t R^8 \pmod{t^{2d+1}}$, $v_a := (a\tilde W_0)^{-1} - (1+t^3+t^4) \bmod t^{2d+1}$, $V_{\mathrm{small}} := \{\wp(Z)/(a\tilde W_0^2) : Z \in t^{-(2r+1)} R\}$, and $V_{\mathrm{all}} := \{\wp(Z)/(a\tilde W_0^2) : Z \in t^{-(4r+1)} R\}$. By Lemma 3.1, $V_a^{(Q_8)}(K) = \emptyset \iff v_a \notin V_{\mathrm{small}} + U$. We claim $v_a \notin V_{\mathrm{all}} + U$: indeed, since (O1) and (O2) fail, $v_a \in U \pmod{t^{4r+1}}$. If $v_a \equiv \wp(Z)/(a\tilde W_0^2) \pmod{U}$ for $Z \in t^{-(4r+1)}R$, then $\wp(Z)/(a\tilde W_0^2) \equiv (\beta^{-4} + t\sigma^4 + t^3)(Z/\tilde Y_0)^2 \in U \pmod{t^{4r+1}}$. The even part forces $(Z/\tilde Y_0)^2 \in K^4 \pmod{t^{4r+1}}$ and the $3\pmod 4$ part $t^3(Z/\tilde Y_0)^2 \equiv 0 \pmod{t^{4r+1}}$ forces $2 v(Z/\tilde Y_0) \ge 4r-2$; being a multiple of $4$, this forces $2 v(Z/\tilde Y_0) \ge 4r$, i.e. $v(Z) \ge -(2r+1)$, so $v_a \in V_{\mathrm{small}} + U$, contradiction. Now by finite-dimensional $\mathbb{F}_2$-duality (Fredholm alternative) on $R/t^{2d+1}R$, there exists $g \in t^{-2d}R/R$ annihilating $U$ and $V_{\mathrm{all}}$ with $c_0(g v_a) = 1$. Writing $H := g/(a\tilde W_0^2) \in R/t^{2d+1}R$, annihilating $V_{\mathrm{all}}$ means $c_{2k}(H) = c_k(H)$ for all $1 \le k \le 4r+1$, i.e. $H + \lambda_0(H) \in t^{4r+2}R$; by Hensel's Lemma, $H$ lifts to an exact pair $(\tilde H_0, H_1) \in R^2$ with $\tilde H_0^2 + \tilde H_0 = t H_1^2$ matching $H \bmod t^{2d+1}$. ∎

*Exact numerical verification (Suites 3B–3D, 4):* At $r = 2$ ($M = 18$, exhaustive over all $65{,}536$ balls of $B_{\mathrm{top}}$): O1/O2 catch $49{,}152$; $\Phi_{\mathrm{dual}}$ catches **13,312/13,312** remaining empty balls (0 missed, 0 unsound). At $r = 3$ ($M=26$, 250 balls) and $r = 4$ ($M=34$, 100 balls): **195/195** and **82/82** caught, 0 unsound. On high-precision pairs $(b_r, \tilde b_r)$ evading O1/O2/O23 with $v(b_r - \tilde b_r) > \frac{3}{2} M$, explicit witnesses $(\tilde H_0, H_1)$ satisfy all 4 axioms (Suite 4). Even $M = 12$ ($d = 6$) top stratum is 100% caught (**768/768**, 0 unsound).

---

## 4. The True Surviving Frontier: Multi-Stratum $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ & $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ ✅ / ❓

What **still resists** every bounded-degree nonlinear $\exists$-ansatz tested here?
Restrict $V_a^{(Q_8)}$ ($M = 8r + 2$) to **$B_{\mathrm{mid}}^{(Q_8)} \cap K^2$**, i.e. $a = t^{8r+2} u$ with $u \in 1 + t^2 + t^4 \mathbb{F}_2[[t^2]]$ (so $r(a) \equiv 0$, $\alpha = \beta = \sigma \equiv 0$ identically — **every** depth-1,2,3 $\lambda$-ratio vanishes!):

1. **$\Theta(M)$ simultaneously active strata with no $t^3$-anchor ✅:**
   - $d = 1$ fails ($u_2 = 1$); every odd $k$ ($d = 4k+1 \equiv 5 \pmod 8$) fails because $z_0 = A(t^2)(P^{-2} + t^d P^{-3})$ forces $c_{q+d}(z_0) = 1$ at forbidden slot $5 \pmod 8$; every $k > \frac{2}{3} r$ ($q + d > 3$) fails because $z_{0,\mathrm{odd}} \equiv 0 \pmod{t^{q+d}}$ violates $c_3(z_0) = 1$.
   - The remaining **$\lfloor r/3 \rfloor = \Theta(M)$ strata $d = 8m + 1$ ($1 \le m \le \lfloor r/3 \rfloor$)** are ALL active simultaneously! For $M = 8r + 2 > 6d - 8$ (verified explicitly at $M = 98$ for $d = 9, 17$, Suite 5), the $Q_8$ constraints stabilize identically to homogeneous $V_a^{(B_8^{\mathrm{hom}})}$!
2. **Exponentially branching anchors inside EACH stratum $d = 8m + 1$ ✅:**
   At $d = 8m + 1$, $A(t^2)/P(t)^2 \in \mathbb{F}_2[[t^8]] \pmod{t^d}$ leaves $H_8(t^8) = 1 + \sum_{j=1}^m h_j t^{8j}$ with **$m$ free bits ($2^m$ anchor branches)** — unlike $B_{\mathrm{top}}^{(Q_8)}$, where $t^3$ uniquely locked $H(t^4) = \beta^{-4} \pmod{t^{4r}}$!
3. **Concrete multi-stratum separation in $K^2$ ✅ / 🟡:**
   On $(K^2, u_2 = 1)$, $d = 9$ solves $64/256 = 1/4$; among $d = 9$-empty extensions, $d = 17$ solves $32/256 = 1/8$ (Suite 5). Explicitly, $u_{\mathrm{sol}} = 1 + t^2 + t^{20}$ and $u_{\mathrm{emp}} = 1 + t^2$ both lie in $K^2$ ($r \equiv 0$), agree mod $t^{20}$, and fail $d = 1, 5, 9, 13$, yet $u_{\mathrm{sol}}$ is solved at $d = 17$ while $u_{\mathrm{emp}}$ fails $d = 9, 17, 25$.
   *Exact proof for the $H_8 = 1$ branch of $u_{\mathrm{emp}} = 1 + t^2$ (all $m \ge 1$) ✅:* At $d = 8m+1$, $A(t^2) = (1+t)^{-2}$; $H_8 = 1$ forces $P(t) = (1+t^{4m+1})/(1+t) + t^{4m+1} P_1(t)$, so $(1+t)P(t) = 1 + t^{4m+1} R(t)$ with $R(0) = 1$. Using $W_{\mathrm{unit}}^{-1} \equiv P^{-2} + t^d P^{-3} \pmod{t^{2d+1}}$ and $(1+x)^{-3} \equiv 1 + x \pmod{x^4}$ yields
   $$z_0 \;\equiv\; 1 + t^{8m+1} + t^{8m+2}\big(R(t)^2 + 1\big) + t^{12m+2}(1+t)R(t) \pmod{t^{16m+3}}.$$
   Matching $t^{8m+2}(R^2+1) \in \mathbb{F}_2[[t^8]]$ forces $R(t) = 1 + O(t^3)$, whence $c_{12m+3}(z_0) = 1$ (since $t^{8m+2}(R^2+1)$ is purely even and cannot cancel $t^{12m+3}$), contradicting $12m+3 \equiv 3 \text{ or } 7 \pmod 8$ for every $m \ge 1$. ∎

---

## 5. Taxonomy of Nonlinear Certificate Ansätze Tested ✅ / ❌ / ❓

| Certificate Ansatz | Where It Succeeds ✅ | Where It Fails / Resists ❌ / ❓ |
|---|---|---|
| **Low-precision congruence balls** | $1/2$ of $M \equiv 3,5\pmod 8$; $1/4$ of $M \equiv 1\pmod 8 \ge 9$; $1/8$ of $A_8^{\mathrm{hom}}$; $1/4$ of $B_8^{\mathrm{hom}}$. | Fails on $B_{\mathrm{top}}^{(Q_8)}$ (Thm 4.1) and $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ (unbounded precision). |
| **Depth-3 $\lambda$-valuation certificates** ($\Phi_{\mathrm{O2}}, \Phi_{\mathrm{O23}}$) | **100%** collapses Theorem 4.1's infinite family $(a_r, \tilde a_r)$ ($M = 16s+10$) + $3/4$ of $B_{\mathrm{top}}^{(Q_8)}$ at $M = 18$. | Evaded by second-order pairs $(b_r, \tilde b_r) \in B_{\mathrm{top}}^{(Q_8)}$ with $v(b_r - \tilde b_r) > \frac{3}{2}M$ (Suite 4), and vanishes identically ($r \equiv 0$) on $K^2$. |
| **2nd-order $\lambda$-anchor + Cartier-AS dual** ($\Phi_{\mathrm{top}}$, Thm 3.1) | **100% sound & complete** on **all** of $B_{\mathrm{top}}^{(Q_8)}$ for **every** $r \ge 2$ (incl. nonstandard $M$) and $M = 12$ ($q=0$). | Requires a **unique** anchor $\tilde Y_0(a)$ (locked by $t^3$ at $q = 0$, or a single intermediate stratum $q = -8m$ locked by $v(r(a) \bmod K^4) = 4m+1$ 🟡). Breaks on $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ where $\Theta(M)$ strata $d = 8m+1$ are simultaneously active with $2^m$ anchor branches each. |
| **Global $p$-basis / Artin–Schreier / bounded-degree $\exists$-witnesses for $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$** | None found to compress all $\lfloor r/3 \rfloor$ strata simultaneously. | ❓ **Exact surviving Face A frontier:** compressing a $\Theta(M)$-stratum disjunction with $2^m$-branching anchors inside $K^2$ (equivalently $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$). |

**Sharpest Open Face A Question ❓:**
Theorem 3.1 proves that even in the supercritical regime $\rho = 3/4 > 1/2$ with unbounded $\Theta(M)$ precision, **any single-anchor stratum** compresses completely via 2nd-order $\lambda$-localization + Cartier-AS duality (so Theorem 4.1's $(a_r, \tilde a_r)$ alone does **not** obstruct nonlinear $\exists$-compression!). The genuine unresolved obstacle on $V_a^{(Q_8)}$ (and $V_a^{(B_8^{\mathrm{hom}})}$) is **simultaneous $\Theta(M)$-stratum disjunction with $2^m$-branching anchors** on $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ ❓.
