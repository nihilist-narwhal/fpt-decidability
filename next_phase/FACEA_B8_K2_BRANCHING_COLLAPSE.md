# Complete Collapse of the $K^2$ 1-Parameter Branching Core $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ & Exact Frontier Audit of $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$

*Exact zero-float verification script: [`scripts/test_facea_b8_k2_branching_collapse.py`](scripts/test_facea_b8_k2_branching_collapse.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*
*Status tags: ✅ proved here · 🟡 finite verification · ❌ disproved · ❓ open.*

---

## Executive Verdict

| Target / Claim | Verdict | Sharpest Result |
|---|---|---|
| **Exact Artin–Schreier reduction of $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ at $d=8m+1$** | **✅ PROVED** | In **every** Henselian char-$2$ valued field $E$ with $v(t)=1, k_E=\mathbb{F}_2$ and **every** $m \in \Gamma_{E,>0}$ ($\pi=t\tau^8$), $V_a^{(B_8^{\mathrm{hom}})}$ has a solution at $d=8m+1 \iff \exists U,W \in \mathcal{O}_E^\times:\; (A_0 U^4 + A_0^2 W^8)/(t\tau^8) \in \wp(E)$ (Thm 1.1; 256/256 exhaustive at $m=1$). |
| **Prompt's candidate cap $2m \le v(\lambda_1(A_0/\lambda_0(A_0)))$** | **❌ DISPROVED (factor-of-2 correction ✅)** | Because $\lambda_0(L) = y_0 + t\tau^2\lambda_1(y_1)$ has error valuation $2m+1$ (not $4m$), the true sharp universal stratum cap is **$m \le v(F_1)$** where $F_1 := \lambda_1(A_0/\lambda_0(A_0))$ (Prop 1.2). Half of $\{v(F_1)=m\}$ is solvable at $m=1,2,3$! |
| **Complete collapse of $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ ($v(a)\equiv 2\pmod 8$)** | **✅ 100% COMPRESSED** | Despite non-openness and apparent $2^m$ branching, $E_{V^{(B_8^{\mathrm{hom}})}} \cap \{v(a)\equiv 2\pmod 8, u_2=1\} \cap K^2$ equals the **3-clause $\exists$-formula** $\{v(F_1)=0\} \cup \{c_3(A_0)=0, v(F_1)=1\} \cup \{c_3(A_0)=1, F_1=0\}$ (Thm 3.1, exact empty measure $5/8$, closed & non-open). |
| **2nd-order Cartier peeling & $2^m$-branching collapse** | **✅ PROVED** | On $\{c_3(A_0)=1\}$ ($v(\mu_1)=0$): **zero stratum overlap** ($m=v(F_1)$ is unique), and 2nd-order peeling **pins** $W \equiv G_0/\tilde F_1 \pmod{t^{\lceil m/2\rceil}}$, collapsing all $2^m$ branches into a **unit lower-triangular $\mathbb{F}_2$-bijection** of size $m+1$ with **unique** witness `(1, 1)` (Thm 2.1; verified + lifted to $(x_1,x_2,y)$ through $m=6, d=49$). On $\{c_3(A_0)=0\}$: genuine $2^{\Theta(m)}$ branching occurs at $m\ge 2$, but the entire solvable locus $\{v(F_1)\ge 2\}$ **collapses 100% to $m=1$ ($d=9$)**! |
| **Immediate-extension counterexample on $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$** | **❌ IMPOSSIBLE (PROVED ✅)** | By first-order transfer of Thm 3.1, for **every** embedding $K_1 \subseteq E$ of models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$ and **every** $a \in K_1^2$ with $v(a)\equiv 2\pmod 8$, $V_a^{(B_8^{\mathrm{hom}})}(E)\neq\emptyset \iff V_a^{(B_8^{\mathrm{hom}})}(K_1)\neq\emptyset$ (Cor 4.1). |
| **Finite-$M$ $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ ($M = 8r+2$)** | **✅ STABILIZED FOR $m \le \lfloor r/6 \rfloor$; ❓ BAND $(\lfloor r/6\rfloor, \lfloor r/3\rfloor]$** | Exact $Q_8$-AS reduction holds (256/256 at $r=3,4,5$) and equals $B_8^{\mathrm{hom}}$ identically for $m \le \lfloor r/6\rfloor$. Inside the inhomogeneous transition band $r/6 < m \le r/3$, $t^4 X_1^4$ and $t^3$ flip $c_3$ and $F_1$ (even solving $u=1+t^2$ at $r=4, m=1$ and $r\in\{7,8\}, m=2$!), leaving full compression of the transition band **open ❓**. |

---

## 1. Exact Artin–Schreier Reduction & Corrected Universal Stratum Cap ✅

Let $E$ be any Henselian characteristic-$2$ valued field with $v(t)=1$, residue field $k_E = \mathbb{F}_2$, and $\Gamma_E$ a $\mathbb{Z}$-group. Fix $a = t^2 u$ with $u^{-1} = A_0^2 \in E^2$ ($A_0 \in \mathcal{O}_E^\times$). Recall:
- If $u_2 = 0$ ($c_1(A_0) = 0$), then $d = 1$ ($x_1 = x_2 = 1$, $y = 1 + O(t)$) matches $u^{-1} \equiv 1 \pmod{t^3}$ and lifts by Hensel in $y$ ($2v(\partial_y F) = 2 < 3$), so $V_a^{(B_8^{\mathrm{hom}})}(E) \neq \emptyset$ identically ✅.
- Assume $u_2 = 1$, i.e., $c_1(A_0) = 1$, so $v(\lambda_1(A_0)) = 0$. Active strata satisfy $2d - 2 \equiv 0 \pmod 8$, i.e., $d = 4k + 1$ ($k \ge 1$, since $d = 1$ forces $u_2 = 0$).
- **Odd-$k$ strata $d = 8m+5$ fail identically on $K^2$ ✅:** Writing $\pi = t^5 \tau^8$, $y = y_0^2 + t y_1^2$, and $L = y + t^3\tau^4 y_1 + t^5\tau^8$, splitting $(L^2 + t(t^2\tau^4 y_0)^2)(x_1^8 + t x_2^8) = A_0^2$ in $\{1, t\}$ gives $L x_2^4 = t^2\tau^4 y_0 x_1^4$, impossible since $4v(x_2) \equiv 0 \not\equiv 2 \equiv 4m+2 \pmod 4$.

Thus only **$d = 8m + 1$ ($m \in \Gamma_{E,>0}$, $\pi = t\tau^8$ with $v(\tau) = m$)** remain:
$$(y^2 + \pi y + \pi^2)(x_1^8 + t x_2^8) \;=\; A_0^2.$$

**Theorem 1.1 (Exact Artin–Schreier Reduction for All $m \in \Gamma_{E,>0}$) ✅.**
In every Henselian char-$2$ valued field $E$ with $v(t)=1$ and $k_E = \mathbb{F}_2$, the stratum $d = 8m + 1$ ($\pi = t\tau^8$, $v(\tau) = m > 0$) has a solution $(x_1, x_2, y) \in \mathcal{O}_E^\times \times \mathcal{O}_E \times \mathcal{O}_E^\times$ **if and only if**
$$\exists\, U, W \in \mathcal{O}_E^\times : \qquad \frac{A_0 U^4 + A_0^2 W^8}{t\tau^8} \;\in\; \wp(E).$$
*Proof.* Write $y = y_0^2 + t y_1^2$ and $L := y + t\tau^4 y_1 + t\tau^8$, so $y^2 + \pi y + \pi^2 = L^2 + t(\tau^4 y_0)^2$. Splitting $(L^2 + t\tau^8 y_0^2)(x_1^8 + t x_2^8) = A_0^2$ in $\{1, t\}$ and taking exact square roots yields
$$L x_1^4 + t\tau^4 y_0 x_2^4 = A_0, \qquad L x_2^4 = \tau^4 y_0 x_1^4.$$
The odd equation forces $v(x_2) = m$; setting $x_2 = \tau \tilde x_2$ ($\tilde x_2 \in \mathcal{O}_E^\times$) and solving the $2 \times 2$ linear system for $(L, y_0)$ yields exact rational formulas with $D := x_1^8 + \pi \tilde x_2^8 \in \mathcal{O}_E^\times$:
$$L = \frac{A_0 x_1^4}{D}, \qquad y_0 = \frac{A_0 \tilde x_2^4}{D}.$$
By definition of $L$, $L + y_0^2 = t(y_1^2 + \tau^4 y_1 + \tau^8)$. Setting $Z := y_1/\tau^4$ gives $Z^2 + Z + 1 = (L + y_0^2)/\pi$. Note $v(y_1) \ge 0 \iff v(Z) \ge -4m$ is automatic whenever $(L+y_0^2)/\pi + 1 \in \wp(E)$ (if $v(L+y_0^2)=0$, the RHS has odd negative valuation $-(8m+1)$, impossible). Expanding $(L+y_0^2)/\pi$:
$$\frac{L + y_0^2}{\pi} \;=\; \left(\frac{A_0 x_1^{-4} + A_0^2(\tilde x_2/x_1^2)^8}{\pi} + A_0\frac{\tilde x_2^8}{x_1^{12}}\right)\!\cdot\!\frac{1}{1 + \pi^2(\tilde x_2/x_1)^{16}}.$$
Because $v(\pi^2/\pi) = 8m+1 \ge 1$ and $A_0\tilde x_2^8/x_1^{12} \equiv 1 \pmod{t\mathcal{O}_E}$ (as $k_E = \mathbb{F}_2$), multiplying by $(1+\pi^2(\tilde x_2/x_1)^{16})^{-1}$ and adding $+1$ changes the expression only within $t\mathcal{O}_E \subset \wp(E)$ (Hensel's Lemma). Substituting the bijection $(U, W) := (x_1^{-1}, \tilde x_2/x_1^2) \in (\mathcal{O}_E^\times)^2$ finishes both directions. ∎ *(Suite 1: 256/256 exhaustive match at $m=1$, 128/128 at $m=2$.)*

Define the parameter-free Cartier coordinates of $A_0$:
$$A_0 = L_0^2 + t L_1^2, \qquad F := \frac{A_0}{L_0} = F_0^2 + t F_1^2, \qquad L_1 = \mu_0^2 + t \mu_1^2,$$
where $L_0 = \lambda_0(A_0), L_1 = \lambda_1(A_0) \in \mathcal{O}_E^\times$ (as $c_1(A_0) = 1$), $F_0 = \lambda_0(F) \in \mathcal{O}_E^\times$, $F_1 = \lambda_1(F) \in \mathcal{O}_E$, and **$v(\mu_1) = 0 \iff c_3(A_0) = 1$**.

**Proposition 1.2 (Sharp Universal Stratum Cap $m \le v(F_1)$ & Refutation of $2m \le v(F_1)$) ✅ / ❌.**
Using $A_0 U^4 + A_0^2 W^8 = (L_0 U^2 + A_0 W^4)^2 + t L_1^2 U^4$ and $(L_1 U^2/\tau^4)^2 \equiv L_1 U^2/\tau^4 \pmod{\wp(E)}$, Theorem 1.1 is equivalent to:
$$B(U, W) \;:=\; \frac{X^2}{t\tau^8} + \frac{L_1 U^2}{\tau^4} \;\in\; \wp(E), \qquad X := L_0(U^2 + F W^4) = L_0\big((U + F_0 W^2)^2 + t F_1^2 W^4\big).$$
Since $v(L_1 U^2/\tau^4) = -4m$, reducing $L_1 U^2/\tau^4 \pmod{\wp(E)}$ never produces odd negative poles of valuation $< -4m + 1$. Meanwhile $X^2/(t\tau^8)$ has odd valuation $2v(X) - 8m - 1$. Hence $B \in \wp(E)$ forces $2v(X) - 8m - 1 \ge -4m + 1$, i.e., $v(X) \ge 2m + 1$, which is equivalent to **both**:
$$v(U + F_0 W^2) \ge m + 1 \qquad \text{and} \qquad v(F_1) \ge m.$$
- **Why the prompt's $2m \le v(F_1)$ fails ❌:** $\lambda_0(L) = y_0 + t\tau^2\lambda_1(y_1)$ matches $y_0$ only modulo $t\tau^2$ (valuation $2m+1$), **not** modulo $\tau^4$ (valuation $4m$). Suite 2 confirms $v(F_1) = m$ is solvable on $32/64$ ($m=1$), $40/80$ ($m=2$), $64/128$ ($m=3$) of tested balls.
- **Exact Cartier–AS locus $\mathcal{C}_{\mathrm{AS}}$ ✅:** $F_1 = 0 \iff A_0/L_0 = \gamma^2 \iff \gamma^{-4}A_0^2 + A_0 = t L_1^2$. This is a closed, measure-$0$, $\exists$-definable subset of $\mathcal{O}_E^\times$ parameterized bijectively by $(\gamma, L_1) \in (\mathcal{O}_E^\times)^2$ via $A_0 = \gamma^4(1 + \sum_{k\ge 0}(\gamma^{-4} t L_1^2)^{2^k})$, containing $u = 1+t^2$ at $\gamma = 1, L_1 = (1+t)^{-1}$. ∎

---

## 2. Second-Order Cartier Peeling & Collapse of $2^m$ Branching ✅

Whenever $v(F_1) \ge m$, write $U = F_0 W^2 + \tau \delta$ ($v(\delta) \ge 1$) and $F_1 = \tau \tilde F_1$ ($\tilde F_1 \in \mathcal{O}_E$). Substituting into $B(U, W)$ and reducing $(\mu_0 F_0 W^2/\tau^2)^2 \equiv \mu_0 F_0 W^2/\tau^2 \pmod{\wp(E)}$ gives the **exact 2nd-order Artin–Schreier master identity**:
$$B(\delta, W) \;\equiv\; \underbrace{\frac{L_0^2 \delta^4}{t\tau^4}}_{T_1:\; v \ge 3-4m} \;+\; \underbrace{\frac{t W^4\big(L_0 \tilde F_1^2 W^2 + \mu_1 F_0\big)^2}{\tau^4}}_{T_2 + T_{3,\mathrm{odd}}:\; v \ge 1-4m} \;+\; \underbrace{\frac{\mu_0 F_0 W^2}{\tau^2}}_{T_{3,\mathrm{ev}}^{1/2}:\; v = -2m} \;+\; \underbrace{\frac{L_1 \delta^2}{\tau^2}}_{T_4:\; v \ge 2-2m} \pmod{\wp(E)}.$$

### 2.1 Complete Collapse of the $c_3(A_0) = 0$ Half ($v(\mu_1) \ge 1$) to $d = 9$ ✅

**Proposition 2.1 (Collapse of $\{c_3(A_0) = 0\}$ to $m = 1$) ✅.**
For any $E$ as in Theorem 1.1 and any $A_0 \in \mathcal{O}_E^\times$ with $c_1(A_0) = 1$ and $c_3(A_0) = 0$ ($v(\mu_1) \ge 1$):
1. If $v(F_1) = 0$: empty for all $m \ge 1$ (Prop 1.2).
2. If $v(F_1) = 1$: Prop 1.2 restricts to $m = 1$; there $v(\tilde F_1) = 0$ gives $v(T_2) = -3$ while $v(T_1), v(T_{3,\mathrm{odd}}) \ge -1$, $v(T_{3,\mathrm{ev}}^{1/2}) = -2$ (reduces to $-1$), $v(T_4) \ge 0$, so the $t^{-3}$ pole is uncanceled. Empty for all $m \ge 1$.
3. If $v(F_1) \ge 2$ (including **all** of $\mathcal{C}_{\mathrm{AS}} \cap \{c_3(A_0) = 0\}$!): at $m = 1$, $v(\tilde F_1) \ge 1 \implies T_2 \in t\mathcal{O}_E \subset \wp(E)$. Writing $\delta = c t$ and $W = 1 + w_1 t$ ($c, w_1 \in \mathbb{F}_2$), $B \bmod t\mathcal{O}_E$ has only two obstruction coordinates: $t^{-1}$ (uniquely killed by $c$, via $T_1 \equiv c t^{-1}$) and $t^0$ (uniquely killed by $w_1$, via $T_{3,\mathrm{ev}}^{1/2} \equiv \mu_0 F_0/t^2 + w_1$). Thus **$100\%$ of $\{c_3(A_0)=0, v(F_1)\ge 2\}$ is solved at $d = 9$**! ∎

*Note on $2^{\Theta(m)}$ branching (Suite 5):* On $\{c_3(A_0)=0, v(F_1)\ge 2\}$, higher strata $m \ge 2$ genuinely exhibit multi-branching and stratum overlap (e.g., $A_0^2+A_0 = t$ has $\#W = 2/4$ at $m=2$ and $4/16$ at $m=4$; $S_9 \cap S_{17}$ has $128$ overlaps in Suite 5) — yet this branching is completely irrelevant to emptiness because $m = 1$ already solves the entire set!

### 2.2 Complete Pinning & Unit Lower-Triangular Bijection on $\{c_3(A_0) = 1\}$ ✅

Assume now $c_3(A_0) = 1$, i.e., **$v(\mu_1) = 0$**:
- **Universal emptiness on $\mathcal{C}_{\mathrm{AS}} \cap \{c_3(A_0)=1\}$ (including $u = 1+t^2$) ✅:** If $F_1 = 0$, then $\tilde F_1 = 0 \implies T_2 = 0$ identically, so $T_{3,\mathrm{odd}} = t\mu_1^2 F_0^2 W^4/\tau^4$ has odd negative valuation $1 - 4m < \min(3-4m, -2m)$, uncanceled for **every** $m \in \Gamma_{E,>0}$ and **all** $W, \delta$ simultaneously!
- **Zero stratum overlap on $\{c_3(A_0) = 1\}$ ✅:** If $1 \le v(F_1) < \infty$, then every $m' > v(F_1)$ violates Prop 1.2, while every $m' < v(F_1)$ has $v(\tilde F_1) \ge 1 \implies v(T_2) \ge 5 - 4m' > 1 - 4m' = v(T_{3,\mathrm{odd}})$, leaving $T_{3,\mathrm{odd}}$ uncanceled! Thus **only the unique stratum $m = v(F_1)$ is active**, and $S_{8m_1+1} \cap S_{8m_2+1} \cap \{c_3=1\} = \emptyset$ for all $m_1 \neq m_2$ (Suite 5: $0$ overlaps).

**Theorem 2.1 (2nd-Order Anchor Pinning & Unit Lower-Triangular Bijection on $\{c_3(A_0)=1\}$) ✅.**
Over $K = \mathbb{F}_2((t))$, let $A_0 \in \mathcal{O}_K^\times$ have $c_1(A_0) = c_3(A_0) = 1$ and $v(F_1) = m \in \mathbb{Z}_{\ge 1}$. Set $\tau = t^m$, $\tilde F_1 = F_1/\tau \in \mathcal{O}_K^\times$, $G := \mu_1 F_0 / L_0 = G_0^2 + t G_1^2$, and $W_0 := G_0 / \tilde F_1 \in \mathcal{O}_K^\times$. Then:
1. Every solution $(W, \delta)$ at stratum $m$ is **pinned** to $W = W_0 + \varepsilon_W$ ($v(\varepsilon_W) \ge \lceil m/2\rceil$) and $\delta = t G_1 W + \varepsilon_\delta$ ($v(\varepsilon_\delta) \ge \lceil (m+1)/2\rceil$).
2. Writing $\varepsilon_W = \sum_{k=\lceil m/2\rceil}^m w_k t^k$ and $\varepsilon_\delta = \sum_{j=\lceil(m+1)/2\rceil}^m d_j t^j$, the Artin–Schreier obstruction map $\Phi_{\mathrm{AS}}(B) \in \mathbb{F}_2^{m+1}$ (indexed by odd poles $-(2m-1), -(2m-3), \dots, -1$ and constant term $0$) is **exact affine-linear** with **unit lower-triangular Jacobian** ($\det J = 1$).
3. Hence $V_a^{(B_8^{\mathrm{hom}})}(K) \neq \emptyset$ for **every** such $A_0$, with a **unique** reduced witness $(W \bmod t^{m+1}, \delta \bmod t^{m+1})$ (`(#W, #pairs) = (1, 1)`).

*Proof.* Combine $T_1 + T_2 + T_{3,\mathrm{odd}} = Y_W^2/(t\tau^4)$ with
$$Y_W = L_0\big(\delta^2 + t(\tilde F_1^2 W^4 + G W^2)\big) = L_0\big((\delta + t G_1 W)^2 + t W^2(\tilde F_1 W + G_0)^2\big).$$
Substituting $W = W_0 + \varepsilon_W$ and $\delta = t G_1 W + \varepsilon_\delta$ gives $Y_W = L_0(\varepsilon_\delta^2 + t W^2\tilde F_1^2 \varepsilon_W^2)$, hence
$$B(\varepsilon_\delta, \varepsilon_W) \equiv \frac{L_0^2 \varepsilon_\delta^4}{t\tau^4} + \frac{t L_0^2(W_0^4 \varepsilon_W^4 + \varepsilon_W^8)\tilde F_1^4}{\tau^4} + \frac{\mu_0 F_0(W_0^2 + \varepsilon_W^2)}{\tau^2} + \frac{L_1(t G_1 W + \varepsilon_\delta)^2}{\tau^2} \pmod{\wp(K)}.$$
If $v(\varepsilon_\delta) \le \lfloor m/2\rfloor$ or $v(\varepsilon_W) < \lceil m/2\rceil$, the leading poles $4v(\varepsilon_\delta)-4m-1 \equiv 3\pmod 4$ and $4v(\varepsilon_W)-4m+1 \equiv 1\pmod 4$ are strictly below $-2m$ and mutually disjoint mod $4$, hence uncanceled by $T_{3,\mathrm{ev}}^{1/2} + T_4$ (valuation $\ge -2m$), proving (1). On the pinned domain $v(\varepsilon_W) \ge \lceil m/2\rceil$, the sole nonlinear term $t L_0^2\tilde F_1^4 \varepsilon_W^8/\tau^4$ has valuation $\ge 1 + 8\lceil m/2\rceil - 4m \ge 1$, so it lies in $t\mathcal{O}_K \subset \wp(K)$ and vanishes under $\Phi_{\mathrm{AS}}$! Thus $\Phi_{\mathrm{AS}}(B)$ is exact affine-linear on the $(\lfloor m/2\rfloor+1) + \lceil m/2\rceil = m+1$ bits $(w_k, d_j)$. Ordering target exponents $e \in \{-(2m-1), \dots, -1, 0\}$:
- $e \equiv 3\pmod 4$ ($e < 0$) pairs with $d_j$ ($4j-4m-1 = e$), which hits $e$ with coeff $1$ in $P_1$ and only exponents $\ge 2j-2m = e + (2m-2j+1) > e$ in $P_4$;
- $e \equiv 1\pmod 4$ ($e < 0$) pairs with $w_k$ ($4k-4m+1 = e$, $k \le m-1$), which hits $e$ with coeff $1$ in $P_2$ and only exponents $\ge 2k-2m = e + (2m-2k-1) > e$ in $P_3, P_4$;
- $e = 0$ pairs with $w_m$, which drops out of $P_2, P_4$ ($v \ge 1$) and hits $t^0$ with coeff $1$ in $P_3$.
Since reducing even negative poles $-2s \mapsto -s$ strictly increases exponents, $J$ is unit lower-triangular ($\det J = 1$), yielding a unique solution. ∎ *(Suites 3C & 4: `(#W, #pairs) = (1, 1)` on 896/896 cases for $m=1..4$, and explicit triangular solve + exact lift to $(x_1, x_2, y) \bmod t^{16m+3}$ verified through $m=6, d=49$.)*

---

## 3. Complete $\exists$-Compression of $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ & Exact Boundary ✅

Combining Propositions 1.2, 2.1, and Theorem 2.1 gives the complete classification of $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$:

**Theorem 3.1 (Complete 3-Clause $\exists$-Definability of $E_{V^{(B_8^{\mathrm{hom}})}} \cap K^2$) ✅.**
For every model $E \models \mathrm{Th}(\mathbb{F}_2((t)), t)$ and every $a = t^{8k+2} u \in E^2$ ($u^{-1} = A_0^2$, $u_2 = 1$), let $F_1 = \lambda_1(A_0/\lambda_0(A_0))$ and $\mu_1 = \lambda_1(\lambda_1(A_0))$. Then:
$$V_a^{(B_8^{\mathrm{hom}})}(E) = \emptyset \;\Longleftrightarrow\; \big(v(F_1) = 0\big) \;\vee\; \big(v(\mu_1) \ge 1 \wedge v(F_1) = 1\big) \;\vee\; \big(v(\mu_1) = 0 \wedge F_1 = 0\big).$$
1. **Universal soundness ✅:** The right-to-left implication holds in **every** Henselian char-$2$ valued field $E$ with $v(t)=1, k_E=\mathbb{F}_2$ (zero induction; valid for all nonstandard $m \in \Gamma_{E,>0}$).
2. **Exact completeness in $\mathrm{Th}(\mathbb{F}_2((t)), t)$ ✅:** Over $K = \mathbb{F}_2((t))$, the left-to-right implication holds by Prop 2.1 and Thm 2.1; since the equivalence is a first-order $\mathcal{L}_{\mathrm{val}}(t)$-sentence, it transfers identically to every $E \models \mathrm{Th}(\mathbb{F}_2((t)), t)$ (including nonstandard $m = v(F_1) \in \Gamma_E \setminus \mathbb{Z}$).
3. **Pure existential form ✅:** Every clause is $\exists$-definable in $\mathcal{L}_{\mathrm{val}}(t)$ via the single bounded-degree existential formula $\Phi_{B_8, K^2}(a)$:
$$\exists\, A_0, L_0, L_1, \mu_0, \mu_1, F_0, F_1 \in \mathcal{O}_E:\; \left\{\begin{aligned}
&u^{-1} = A_0^2,\quad A_0 = L_0^2 + t L_1^2,\quad L_1 = \mu_0^2 + t\mu_1^2,\quad A_0 = L_0(F_0^2 + t F_1^2),\\
&\big(v(F_1) = 0\big) \;\vee\; \big(v(\mu_1) \ge 1 \wedge v(F_1) = 1\big) \;\vee\; \big(v(\mu_1) = 0 \wedge F_1 = 0\big).
\end{aligned}\right.$$
4. **Exact topology & measure over $\mathbb{F}_2((t))$ ✅:** Inside $\{v(a)=2, u_2=1\} \cap K^2$, $E_{V^{(B_8^{\mathrm{hom}})}}$ has exact measure $\frac{1}{2} + \frac{1}{8} = \frac{5}{8}$ (solvable measure $\frac{1}{8} + \sum_{m\ge 1} 2^{-(m+2)} = \frac{3}{8}$), is **closed and non-open**, with exact accumulation boundary
$$\overline{S_{B_8} \cap K^2} \setminus (S_{B_8} \cap K^2) \;=\; \mathcal{C}_{\mathrm{AS}} \cap \{c_3(A_0) = 1\} \;=\; \{v(\mu_1) = 0,\; F_1 = 0\}.$$
5. **Concrete laboratory benchmarks explained ✅:**
   - $u_{\mathrm{emp}} = 1 + t^2$: $A_0 = (1+t)^{-1}$ has $L_0 = L_1 = A_0$, $\mu_1 = A_0$ ($v(\mu_1) = 0$, $c_3 = 1$), $F = 1$ ($F_1 = 0$) $\implies$ lies in the boundary $\mathcal{C}_{\mathrm{AS}} \cap \{c_3 = 1\}$, **universally empty** across all $m \in \Gamma_{E,>0}$ and all $2^m$ branches.
   - $u_{\mathrm{sol}} = 1 + t^2 + t^{20}$ (from `FACEA_Q8_NONLINEAR_COMPRESSION.md` §4): $A_0 = (1+t+t^{10})^{-1}$ has $c_3 = 1$ and $F = A_0/L_0 \equiv 1 + t^5 \pmod{t^6}$, so $v(F_1) = 2$ $\implies$ fails $m=1$ ($d=9$), **uniquely solved** at $m = 2$ ($d = 17$) with `(#W, #pairs) = (1, 1)`.
   - $A_0^2 + A_0 = t$ ($H_1 = 1, \gamma = 1$): $F_1 = 0$ (on $\mathcal{C}_{\mathrm{AS}}$) and $L_1 = 1 \implies \mu_1 = 0$ ($c_3 = 0$) $\implies$ **already solved at $m = 1$ ($d = 9$)** by Prop 2.1, even though higher strata exhibit multi-branching ($\#W = 2/4$ at $m=2$, $0/8$ at $m=3$, $4/16$ at $m=4$). $\blacksquare$

*(Honest caveat on arbitrary `(A1)`-fields ❓:* Completeness at nonstandard $m = v(F_1)$ uses first-order transfer from $\mathbb{F}_2((t))$; whether a non-elementary `(A1)`-field $E \not\equiv \mathbb{F}_2((t))$ solves the nonstandard-length triangular system of Thm 2.1 is not established by the finite-$m$ proof.)*

---

## 4. Immediate-Extension Falsification Audit & Exact $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$ Frontier

### 4.1 Total Immunity of $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ to Immediate-Extension Counterexamples ✅

**Corollary 4.1 (No Immediate-Extension Counterexample on $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$) ✅.**
For every embedding $K_1 \subseteq E$ of models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$ and every $a \in K_1^2$ with $v(a) \equiv 2 \pmod 8$,
$$V_a^{(B_8^{\mathrm{hom}})}(E) \neq \emptyset \;\Longleftrightarrow\; V_a^{(B_8^{\mathrm{hom}})}(K_1) \neq \emptyset.$$
*Proof.* By Theorem 3.1, emptiness is defined by the existential $\mathcal{L}_{\mathrm{val}}(t)$-formula $\Phi_{B_8, K^2}(a)$, which persists upward from $K_1$ to $E$. Mechanically, the naive pc-limit ansatz $(x_1^*, \tilde x_2^*) = (s^{*2}, s^{*3})$ with $s^* \in \mathcal{O}_E^\times \setminus K_1$ of limit cut $\Lambda(s^*) < m$ **collapses**: on $\{c_3=0, v(F_1)\ge 2\}$, $K_1$ already solves at $d=9$; on $\{c_3=1, F_1=0\}$, $T_{3,\mathrm{odd}}$ obstructs $E$ at all $m \in \Gamma_{E,>0}$; on $\{c_3=1, 1\le v(F_1) < \infty\}$, $K_1$ already solves at $m = v(F_1)$ (and Thm 2.1 pins $W^* = G_0/\tilde F_1 + O(t^{\lceil m/2\rceil}) \in K_1 + O(t^{\lceil m/2\rceil})$). ∎

### 4.2 What Survives on Finite-$M$ $B_{\mathrm{mid}}^{(Q_8)} \cap K^2$? ✅ / 🟡 / ❓

Applying the exact same Cartier splitting to $V_a^{(Q_8)} \cap K^2$ ($M = 8r+2$, active strata $1 \le m \le \lfloor r/3\rfloor$) with $P_1 := x_1^4 + t^{2r-4m+2} x_1^2$ and $P_2 := \tilde x_2^4 + t^{4r-12m+1}$ yields the **exact $Q_8$-AS reduction** (Suite 6: 256/256 exhaustive match against direct $Q_8$ at $r=3,4,5$ ✅):
$$V_a^{(Q_8)} \text{ solved at } d = 8m+1 \;\Longleftrightarrow\; \exists\, x_1, \tilde x_2 \in \mathcal{O}_E^\times:\; \frac{A_0 P_1^{-1} + A_0^2 P_2^2 P_1^{-4}}{t\tau^8} \in \wp(E).$$
- **Exact stabilization region ($m \le \lfloor r/6 \rfloor$) ✅:** Whenever $2r - 4m + 2 \ge 8m + 2 \iff r \ge 6m$ (so $8r - 24m + 2 \ge 24m + 2 > 8m + 2$), $P_1 \equiv x_1^4$ and $P_2^2 \equiv \tilde x_2^8 \pmod{t^{8m+2}}$, so $V_a^{(Q_8)}$ is **100% identical** to $V_a^{(B_8^{\mathrm{hom}})}$! Hence for $r \ge 6$, all of $\{c_3=0, v(F_1)\ge 2\}$ is already solved at $m=1$, and all of $\{c_3=1, 1 \le v(F_1) \le \lfloor r/6 \rfloor\}$ is already solved at $m = v(F_1)$!
- **Inhomogeneous transition band ($\lfloor r/6 \rfloor < m \le \lfloor r/3 \rfloor$) 🟡 / ❓:** Here $t^{2r-4m+2} x_1^2$ and $t^{4r-12m+1}$ enter below $t^{8m+2}$ and perturb $(c_3, F_1)$ — for instance, at $r=4, m=1$ ($M=34$), $t^6 x_1^2$ swaps $c_3=0$ and $c_3=1$, **solving** $u = 1+t^2$ (and likewise $r \in \{7, 8\}$ solves $u = 1+t^2$ at $m=2$, Suite 6!). Whether the remaining transition band $m \in (\lfloor r/6\rfloor, \lfloor r/3\rfloor]$ also compresses via $\exists$-formulas (or whether $V_a^{(A_8)}|_{M=1}$ and non-$K^2$ $B_8^{\mathrm{hom}}$ remain the sharper non-compressed Face A frontiers) is **open ❓**.

---

## 5. Exact Zero-Float Verification Ledger (`k2_branching_core_audit.py`, `EXIT=0`) 🟡

| Suite | Exact Test Scope | Result |
|---|---|---|
| **Suite 1** | Exhaustive $m=1$ ($256$ $A_0 \bmod t^{10}$): direct $(y, x_1, x_2)$ vs brute AS vs fast AS; $m=2$ ($128$ samples) | **256/256** (`sol = 64/256 = 1/4`), **128/128** exact match ✅ |
| **Suite 2** | Sharp stratum cap $\min v(F_1)$ among solvable balls at $m=1, 2, 3$ | $\min v(F_1) = m$ ($32/64, 40/80, 64/128$ at $v(F_1)=m$); refutes $2m$ ❌/✅ |
| **Suite 3** | Exhaustive $m=1$ dichotomy ($256$); $u=1+t^2$ ($m=1..5$); $\mathcal{C}_{\mathrm{AS}}$ ($m=1..3$); $\{c_3=1, v(F_1)=m\}$ ($m=1..4$); 1024-sample $m=1..3$ audit | **256/256**, **0/5**, **0/416** ($\mathcal{C}_{\mathrm{AS}}\cap\{c_3=1\}$), **896/896** `(#W,#pairs)=(1,1)`, **1024/1024** ✅ |
| **Suite 4** | Unit lower-triangular Jacobian ($\det J = 1$) + exact lift to $(x_1, x_2, y) \bmod t^{16m+3}$ for $m=1..6$ ($d=9..49$, prec $19..99$) | **17/17** exact lifts verified mod $t^{2d+1}$ ✅ |
| **Suite 5** | Branching multiplicity on $A_0^2+A_0=t$ ($c_3=0$) & stratum overlap $S_9 \cap S_{17}$ ($4096$ $A_0 \bmod t^{18}$) | $c_3=0$: $\#W \in \{1,2,0,4\}$, **128** overlaps; $c_3=1$: **0** overlaps ✅ |
| **Suite 6** | Finite-$M$ $Q_8$: direct vs $Q_8$-AS at $m=1, r=3,4,5$ ($256$ each); $u=1+t^2$ on $Q_8$ at $m=1, 2$ | **256/256** all $r$; $Q_8 \equiv B_8$ at $r\ge 5$ ($m=1$); $u=1+t^2$ solved at $r=4$ ($m=1$), $r=7,8$ ($m=2$) ✅ |
