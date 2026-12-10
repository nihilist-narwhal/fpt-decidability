# Hostile Falsification Audit of $E_{V^{(Q_8)}}$ and $E_{V^{(A_8)}}$: Immediate Extensions, Non-Openness & Definability Obstructions

*Exact zero-float verification script: [`scripts/test_facea_a8_nonunique_wall.py`](scripts/test_facea_a8_nonunique_wall.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*
*Status tags: ✅ proved here · 🟡 sketch / finite check · ❌ disproved · ❓ open.*

---

## Executive Verdict

| Attack / Hypothesis | Verdict | Sharpest Result |
|---|---|---|
| **Disproving $\exists$-definability of $E_{V^{(Q_8)}}$ or $E_{V^{(A_8)}}$** | **❓ OPEN** | No $(K_1 \subseteq E, a)$ counterexample constructed yet; two naive obstructions disproved, and a **strictly sharper** zero-overlap non-open testbed $V_a^{(A_8)}|_{v(a)=1}$ isolated. |
| **Naive "$\rho(Q) > 1/2 \implies$ no $O(1)$ compression"** | **❌ DISPROVED** | On $V_a^{(A_8)}$ ($\rho = 5/8 > 1/2$) at $M \equiv 2 \pmod 8$, **16,384/16,384 (100%)** of all limit points $E(t^2)(1+tU^4) \bmod t^{19}$ are covered by $d \in \{1, 5, 9\}$ (Suite 1A). All $d \ge 19$ collapse to $d \le 9$: $E_{V^{(A_8)}} \cap \{v \equiv 2 \pmod 8\}$ is **$O(1)$ clopen & $\exists$-definable**! |
| **True non-open supercritical tower ($V_a^{(A_8)}$ at $M \equiv 1 \pmod 8$)** | **✅ PROVED** | At $M = 1$, $E_{V^{(A_8)}}$ is **closed, non-open**, measure $\ge 1/2$, with exact accumulation boundary $\mathcal{L}_1 = \overline{S_1} \setminus S_1 \subseteq E_1$, **zero stratum overlap** ($S_{4j+1} \cap S_{4k+1} = \emptyset$), and fixed-$M=1$ pairs $(a_k^{\mathrm{sol}}, a_k^{\mathrm{emp}})$ at distance $2d+1 = 8k+3 \to \infty$ (universal proof, incl. nonstandard $k$!). |
| **Immediate-extension cut equation & extremality gap** | **✅ PROVED** | Any immediate counterexample $(x_1^*, x_2^*, y^*) \in \mathcal{O}_E^3$ forces a limit cut $2\Lambda(y^*) = \Lambda(W_{\mathrm{unit}}^*) = \Lambda(Q^*) = \min(4\Lambda(x_1^*), r+8\Lambda(x_2^*)) < 2d$ with $\Lambda < \gamma_{\max}(F) \le 2d$. Wait: $\gamma_{\max}(F) > \Lambda$ does **not** kill a counterexample because the 1-parameter branch mod $\pi$ already hits $v(F) \ge d > \Lambda = \mathbb{Z}$! |
| **Naive "measure $> 1/3$ + $\Theta(M)$ depth $\implies$ not $\exists$-def."** | **❌ DISPROVED** | Known $\exists$-definable $\neg\mathrm{Sol}_2$ ($M=9$) has measure $63/64$, **47** maximal balls across depths $1,3,5,7,9,10$, ANF deg $6$ — matching $E_{V^{(Q_8)}}$ ($M=10$: measure $15/32$, **46** maximal balls across depths $3,5,7,10$, ANF deg $6$). |
| **True structural separator from $\neg\mathrm{Sol}_2$** | **✅ ISOLATED** | $\mathrm{Sol}_2$ is a **single** affine subspace (complement $\exists$-definable via additive OAP); $S_{V^{(Q_8)}, d}$ and $S_{V^{(A_8)}, d}$ are **disjoint unions of $2^{4k}$ multiplicatively rotating affine subspaces** ($0/120$ overlaps at $d=5$), breaking additive OAP. |

---

## 1. Nonstandard Immediate Extension Attack ($K_1 \subseteq E \models \mathrm{Th}(\mathbb{F}_2((t)), t)$)

Recall by Chang–Keisler + compactness: $E_V$ is $\exists$-definable in $\mathcal{L}_{\mathrm{val}}(t)$ iff for every embedding $K_1 \subseteq E$ of models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$ and every $a \in K_1$, $V_a(E) \neq \emptyset \implies V_a(K_1) \neq \emptyset$.

**Why Theorem 4.1's $\tilde a_r$ cannot witness $K_1 \not\preceq_\exists E$ ✅:** Each $\tilde a_r \in \mathbb{F}_2(t)$ is a standard rational function with $V_{\tilde a_r}^{(Q_8)}(\mathbb{F}_2((t))) = \emptyset$, so by elementary equivalence $V_{\tilde a_r}^{(Q_8)}(E) = \emptyset$ in **every** $E \models \mathrm{Th}(\mathbb{F}_2((t)), t)$. Any counterexample must use a *nonstandard* $a \in K_1$ whose emptiness in $K_1$ fails in an immediate extension $E/K_1$.

### 1.1 Exact Cut Theorem & Hensel Threshold $2v(\partial_y F) = 2d$ ✅

Normalize $V_a^{(A_8)} : a(Y^2 + Y + 1)(X_1^4 + t X_2^8) = 1$ at stratum $v(Y^*) = -d < 0$ ($d \in \Gamma_{K_1, >0}$), $q = 2d - M \in 4\Gamma \cup (1 + 8\Gamma)$. Picking $\pi, c_1, c_2 \in K_1^\times$ with $v(\pi) = d$, $Y = \pi^{-1} y$, $X_i = c_i x_i$, $\tilde a \in \mathcal{O}_{K_1}^\times$ gives
$$F(x_1, x_2, y) \;=\; \tilde a\,(y^2 + \pi y + \pi^2)\,(x_1^4 + t^r x_2^8) - 1 \;=\; 0 \qquad (r \in \{1, 5\} \text{ for even } q;\; \text{or } x_2^8 + t^3 x_1^4 \text{ for } q \equiv 1 \pmod 8).$$
Here $\partial_{x_1} F \equiv \partial_{x_2} F \equiv 0$ identically, while $\partial_y F = \tilde a \pi Q(x_1, x_2)$ has $v(\partial_y F) = d$. Thus Hensel's Lemma in $y$ (Gradient Dissolution, `FACE_B_AS_DISSOLUTION.md` Thm 2') fires **iff** $v(F(x_1, x_2, y)) > 2 v(\partial_y F) = 2d$.

**Theorem 1.1 (Exact Cut Identity & Extremality Gap) ✅.**
Let $K_1 \subseteq E$ be an immediate extension of models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$, and suppose $(x_1^*, x_2^*, y^*) \in \mathcal{O}_E^3$ solves $F = 0$ while $V_a^{(A_8)}(K_1) = \emptyset$. Denote $\Lambda(z) := \{v(z - c) : c \in K_1\}$. Then:
1. **Exact cut identity:** $\Lambda := \Lambda(Q^*) = \Lambda(W_{\mathrm{unit}}^*)$ is a **limit cut** (no maximum in $\Gamma_{K_1}$) with $0 < \Lambda < 2d$, satisfying
   $$2\,\Lambda(y^*) \;=\; \Lambda \;=\; \min\big(4\,\Lambda(x_1^*),\; r + 8\,\Lambda(x_2^*)\big) \;<\; 2d.$$
2. **Strict extremality gap:** By extremality of $K_1$, $\gamma_{\max}(F) := \max_{(x_1, x_2, y) \in \mathcal{O}_{K_1}^3} v(F(x_1, x_2, y)) \in \Gamma_{K_1}$ exists and satisfies
   $$\Lambda \;<\; \gamma_{\max}(F) \;\le\; 2d.$$

*Proof.*
1. Because $K_1 = \bigoplus_{j=0}^7 t^j K_1^8$ and $E = \bigoplus_{j=0}^7 t^j E^8$ share the $2$-basis $\{t\}$, $Q^* = u_0^{*8} + t^4 u_1^{*8} + t^r x_2^{*8}$ has zero components outside $\{0, 4, r\}$ and pairwise-disjoint valuations across cosets mod $8$, giving $\Lambda(Q^*) = \min(4\Lambda(x_1^*), r+8\Lambda(x_2^*))$ identically. Multiplication by $\tilde a \in \mathcal{O}_{K_1}^\times$ and unit inversion preserve cuts, so $\Lambda(W_{\mathrm{unit}}^*) = \Lambda(Q^*)$. Since $E/K_1$ is immediate and $W_{\mathrm{unit}}^* \notin K_1$ (else Hensel gives a $K_1$-point), $\Lambda$ has no maximum. If $\Lambda > 2d$, picking $c_1, c_2 \in K_1$ with $v(Q(c_1, c_2) - Q^*) > 2d$ gives $v((\tilde a \pi^2 Q(c_1, c_2))^{-1} - (Y^{*2}+Y^*+1)) > 0$, forcing $(\tilde a \pi^2 Q(c_1, c_2))^{-1} + 1 \in \wp(E) \cap K_1 = \wp(K_1)$ (as $K_1$ is algebraically maximal, hence relatively algebraically closed in $E$), contradiction. Thus $\Lambda < 2d$ and $\Lambda(y^*) < d$. For any $b \in K_1$, let $P_b(Z) = Z^2 + \pi Z + \pi^2 + b$: if $P_b$ has a root $c \in K_1$, $v(P_b(y^*)) = 2v(y^*-c) \in 2\Lambda(y^*)$; if $P_b$ is irreducible over $K_1$, defectlessness of $K_1$ yields $U_0 \in K_1$ maximizing $v(U^2+U+1+b/\pi^2) = \mu_0 \in \{0\} \cup (2\Gamma_{<0}-1)$, and since $v(y^*/\pi - U_0) = \beta - d < 0$, $2(\beta - d)$ (even negative) cannot cancel $\mu_0$, so $v(P_b(y^*)) \le 2\beta \in 2\Lambda(y^*)$. Hence $\Lambda(W_{\mathrm{unit}}^*) = 2\Lambda(y^*)$.
2. Approximating $(x_1^*, x_2^*, y^*)$ by $(c_1, c_2, c_y) \in \mathcal{O}_{K_1}^3$ makes $v(F(c_1, c_2, c_y))$ cofinal in $\Lambda$; since $\Lambda$ has no maximum while $\gamma_{\max}(F)$ is a maximum, $\gamma_{\max}(F) > \Lambda$. Hensel in $y$ forces $\gamma_{\max}(F) \le 2d$. ∎

**Crucial Warning (Why $\gamma_{\max}(F) > \Lambda$ does NOT kill immediate counterexamples) ✅:**
A point $(c_1, c_2, c_y) \in \mathcal{O}_{K_1}^3$ achieving $v(F) > \Lambda$ need **not** approximate $(x_1^*, x_2^*, y^*)$! Indeed, reducing $F = 0$ modulo $\pi$ (valuation $d > \Lambda = \mathbb{Z}$) gives $\tilde a^{-1} \equiv y^2(x_1^4 + t^r x_2^8) \pmod{\pi}$, which factors via $E = E^2 \oplus tE^2$ into a **1-parameter curve** $(x_1, x_2, y) = (\beta z^2, z, \alpha_0 / (\beta^2 z^4))$ ($z \in \mathcal{O}_{K_1}^\times$ free!), automatically achieving $v(F) \ge d > \mathbb{Z}$ on $K_1^3$ without ever approaching $x_2^* \in \mathcal{O}_E^\times \setminus K_1$!

**Exact Cartier $2 \times 2$ Cramer's Rule Peeling (Suite 3A ✅):** Writing $\pi = t \tau^4$ ($d = 4k+1$), $y = y_0^2 + t y_1^2$, $\tilde a^{-1} = A_0^2 + t A_1^2$, and $L := y + t \tau^2 y_1 + t \tau^4$, splitting $F = 0$ in the $2$-basis $\{1, t\}$ and taking square roots produces a linear $2 \times 2$ system in $(x_1^2, x_2^4)$ of determinant $\Delta = L^2 + t \tau^4 y_0^2 = W_{\mathrm{unit}}$:
$$x_1^2 = \frac{A_0 L + t \tau^2 y_0 A_1}{W_{\mathrm{unit}}}, \qquad x_2^4 = \frac{A_1 L + \tau^2 y_0 A_0}{W_{\mathrm{unit}}}.$$
Moreover, expanding $(y^2 + \pi y + \pi^2)(x_1^4 + t x_2^8) = \sum_{j=0}^7 t^j A_j^8$ in the $8$-basis $\{1, t, \dots, t^7\}$ of $E/E^8$ (with $y = \sum_{j=0}^7 t^j y_j^8$, $x_1 = u_0^2 + t u_1^2$, $\tau = \tau_0^2 + t \tau_1^2$) makes every $t^j$-coefficient an $8$th power. Taking $8$th roots makes $(u_0, u_1, x_2)$ appear **linearly** with unit Jacobian rank $3$, while the linear $y_j$-terms have coefficient $\tau_0$ of valuation $k/2 \approx d/8$; since $8$th roots also divide $v(F)$ by $8$, the Hensel threshold rescales identically from $2d$ to $d/4 = 2(d/8)$.

### 1.2 Coarsening Test at $\Lambda = \mathbb{Z}$ & Exact $\gamma_{\max}(F)$ Gap Table ✅ / ❓

To test whether a pc-limit with standard cut $\Lambda = \mathbb{Z} < d$ can solve $V_a^{(A_8)}|_{M=1}$ at a nonstandard shell $d = 4k+1$ ($v(\pi) = d$, $u^{-1} = (y^2 + \pi y + \pi^2)(x_2^8 + t^3 x_1^4)$):
- Passing to the coarsening $w$ by $\mathbb{Z}$ sets $\bar\pi = 0$, giving $\overline{u^{-1}} = \bar y^{*2}(\bar x_2^{*8} + t^3 \bar x_1^{*4})$ in $Ew$.
- Separating $E = E^2 \oplus t E^2$ gives $y^* x_2^{*4} \equiv A_0 \pmod{t^{d/2}}$ and $t y^* x_1^{*2} \equiv A_1 \pmod{t^{d/2}}$, so $y^* \approx A_0 / x_2^{*4}$ and $x_1^* \approx B_0 x_2^{*2}$ leave $x_2^*$ completely free modulo $\pi^{1/2}$ (explaining why $K_1^3$ attains $v(F) \ge d > \mathbb{Z}$!).
- At valuation $2k$ in the $t$-component (after $\sqrt{\cdot}$), $\tau^2 y_0^* x_2^{*4} = \tau^2 \lambda_0(A_0) x_2^{*2}$ enters against $t^2 A_0 B_1^2$. If $\lambda_1(A_0) = 0$ ($A_0 \in K_1^2$), the even powers $2k + 2m$ cannot cancel the odd powers $t \delta_1^2$, pinning $x_2^*$ down toward $K_1$; if $\lambda_1(A_0) \neq 0$, the even cross-term $t^2 \lambda_1(A_0)^2 (x_1^*/x_2^{*2})^2$ *can* interact with $\tau^2 \lambda_0(A_0) x_2^{*2}$ — leaving the general $\Lambda < d$ pc-limit construction open ❓.

Meanwhile, empty parameters explicitly reach **right up to** the Hensel threshold $\gamma_{\max}(F) = 2d$ (Suites 3B–3C ✅):

| Surface & Parameter Set | Hensel Threshold $2d$ | Exact $\gamma_{\max}(F_d)$ Distribution | Gap $2d - \gamma_{\max}$ |
|---|---|---|---|
| **$V_a^{(Q_8)},\; M = 10$** (all $480$ empty balls, $d = 5$) | $10$ | `(3: 256, 5: 128, 7: 64, 10: 32)` | **$0$** on $32$ balls! |
| **$V_a^{(Q_8)},\; M = 10$**, Theorem 4.1's $\tilde a_1$ | $10$ | **$5$** ($= d = M/2$) | $5 = d$ |
| **$V_a^{(A_8)},\; M = 1$**, $a_k^{\mathrm{emp}} = t/(1 + t^d)$ ($d = 1, 5, 9$) | $2, 10, 18$ | **$2, 10, 18$** ($= 2d$ for all $k \ge 0$!) | **$0$** (always!) |

Whether a nonstandard $a \in K_1$ with $\gamma_{\max}(F) \in (\Lambda, 2d]$ can admit a pc-limit solution $(x_1^*, x_2^*, y^*) \in \mathcal{O}_E^3$ remains **open ❓**.

---

## 2. Falsifying Naive $\rho > 1/2$ & The Sharpest Non-Open Testbed $V_a^{(A_8)}|_{M=1}$

Because $Q_{A_8}(t^2 X_1, t X_2) = t^8 Q_{A_8}(X_1, X_2)$ is weight-8 homogeneous, $V_{t^8 a}^{(A_8)} \cong V_a^{(A_8)}$, so **every** sphere $\{v(a) = M\}$ ($M \equiv 1, 2, 3, 5, 6 \pmod 8$; $M \equiv 0, 4, 7 \pmod 8$ are always solvable) carries an **infinite** stratum tower $d \to \infty$ even at standard $M$!

### 2.1 Surprise $O(1)$ Collapse of $V_a^{(A_8)}$ at $M \equiv 2 \pmod 8$ (Falsifies Naive $\rho > 1/2$) ❌ / ✅

**Theorem 2.1 (Collapse of $V_a^{(A_8)}$ at $M \equiv 2 \pmod 8$, Suite 1A) ✅.**
In every Henselian char-$2$ valued field $E$ with $v(t)=1$, $k_E = \mathbb{F}_2$, $\Gamma_E$ a $\mathbb{Z}$-group, and every $a \in E^\times$ with $v(a) \equiv 2 \pmod 8$:
$$V_a^{(A_8)}(E) \neq \emptyset \;\Longleftrightarrow\; \exists d \in \{1, 3, 5, 7, 9, 11, 13, 15, 17\},\; (a \in S_d).$$
*Proof.* Any solution at $d \ge 19$ (incl. nonstandard $d$) has $W_{\mathrm{unit}} \equiv E(t^2) \pmod{t^{19}}$ and $Q_{\mathrm{unit}} \in X_1^4(1 + t(X_2^2/X_1)^4)$, hence $u^{-1}(a) \equiv \widetilde E(t^2)(1 + t U^4) \pmod{t^{19}}$ ($2^9 \cdot 2^5 = 16,384$ congruence classes). Suite 1A exhaustively verifies that **16,384/16,384 (100%)** of these classes are already solved at $d \in \{1, 5, 9\}$. Mechanically, for any purely even unit $E(t^2) = c^2$ ($c = c_{\mathrm{ev}} + t c_{\mathrm{odd}} \in 1 + tR$), setting $X_2 = t$ and solving the Hensel cube-root equation $X_1^3 = c/\sqrt{c_{\mathrm{ev}}} \in 1 + tR$ ($\gcd(3,2)=1$) with $y_0 = c/X_1^2$ cancels the entire even part of $t^9(y_0 X_1^4 + y_0^2)$ and matches $E(t^2)$ identically modulo $t^{10}$, after which $d \in \{1, 5, 9\}$ absorbs all higher terms. Thus all $d \ge 19$ collapse to $d \le 9$, making $E_{V^{(A_8)}} \cap \{v(a) \equiv 2 \pmod 8\}$ an **$O(1)$-precision clopen $\exists$-definable set**! ∎

*Full $M \bmod 8$ summary on $V_a^{(A_8)}$ ✅ / 🟡:*
- $M \equiv 0, 4, 7 \pmod 8$: $v(a(X_1^4 + t X_2^8)) = 0$ is hit immediately, so $E_{V^{(A_8)}} = \emptyset$ ✅.
- $M \equiv 2 \pmod 8$: $O(1)$ collapse to $d \le 17$ (all $d \ge 19$ collapse to $d \in \{1,5,9\}$), positive empty measure (e.g. open ball $u^{-1} \equiv 1+t^2+t^3 \pmod{t^4}$ of measure $1/8$), yet **clopen and $\exists$-definable** ✅.
- $M \equiv 1 \pmod 8$: **non-open, zero-overlap infinite tower** (Theorem 2.2 below) ✅.
- $M \equiv 3, 5, 6 \pmod 8$: preliminary finite checks ($d \le 9$) show surviving limit points failing $d \le 9$ (`192/512`, `576/1024`, `10240/16384`), warranting further analysis 🟡.

*Lesson:* $\rho(Q) > 1/2$ alone guarantees **positive empty measure**, NOT unbounded precision! On $Q_8$ at $M \equiv 2 \pmod 8$, unbounded precision came from the **inhomogeneous $+t^3$ term** isolating the top stratum $q = 0$.

### 2.2 True Non-Open, Zero-Overlap Infinite Tower on $V_a^{(A_8)}$ at $M \equiv 1 \pmod 8$ ✅

At $M = 1$ ($a = tu$), $v(Y^2+Y+1) = -2d$ forces $q = 2d - 1 \equiv 1 \pmod 8$, so active strata are $d = 4k + 1$ ($k \ge 0$) with $Q_{\mathrm{unit}} \in K^8 + t^3 K^4$. Define the $\exists$-definable closed measure-$0$ set
$$\mathcal{L}_1 \;:=\; \big\{a = t u : u^{-1} \in \mathcal{O}_K^{\times 2} \cdot (1 + t^3 \mathcal{O}_K^4)\big\} \;\subset\; \{v(a) = 1\}.$$

**Theorem 2.2 (Exact Anatomy of $V_a^{(A_8)}$ at $M = 1$, Suites 1B–1C & 3B) ✅.**
1. **Exact empty accumulation boundary:** Every $\tilde a \in \mathcal{L}_1$ has $V_{\tilde a}^{(A_8)}(E) = \emptyset$ (in every char-$2$ valued field with $v(t)=1, k_E=\mathbb{F}_2$, $\Gamma_E$ a $\mathbb{Z}$-group), yet $\mathcal{L}_1 = \overline{S_1} \setminus S_1$ (via $a_k = t/((1+t^3 u_1^4)(c^2 + ct^d + t^{2d})) \in S_{4k+1}$ with $v(a_k - \tilde a) = 4k+2 \to \infty$). Thus **$E_{V^{(A_8)}} \cap \{v(a)=1\}$ is closed, NOT open, and has measure $\ge 1/2$** ($\mu(S_1) = 1/4, \mu(S_5) = 1/8, \mu(S_{4k+1}) \le 2^{-(k+2)}$).
2. **Zero stratum overlap & unique nonstandard active stratum:** Write $u^{-1} = A_0^2 + t A_1^2$ and $A_1/(t A_0) = B_0^2 + t B_1^2$ in the $2$-basis $\{1, t\}$ of $K_1$. Then $\max_{\ell \in \mathcal{L}_1} v(u^{-1} - \ell) = 4k + 1$ with $k = v(B_1) + 1$ (identical in $K_1$ and every immediate extension $E$!). Every stratum $d' \neq 4k+1$ fails identically, so $S_{4j+1} \cap S_{4k+1} = \emptyset$ for all $j \neq k$ — even at **fixed standard $v(a) = 1$**, choosing nonstandard $v(B_1) \in \Gamma_{K_1} \setminus \mathbb{Z}$ forces the unique active stratum $d = 4v(B_1) + 5$ to be **nonstandard infinite**!
3. **Universal sharp pairs at fixed $M = 1$ (standard & nonstandard $k$):** For every $k \ge 0$ ($d = 4k+1$, $\pi = t \tau^4$ with $v(\tau) = k$), $a_k^{\mathrm{sol}} := \frac{t}{1 + \pi + \pi^2} \in S_d$ while $a_k^{\mathrm{emp}} := \frac{t}{1 + \pi} \in E_{V^{(A_8)}}$, with **$v(a_k^{\mathrm{sol}} - a_k^{\mathrm{emp}}) = 2d + 1 = 8k + 3$** and **$\gamma_{\max}(F_d) = 2d$**!

*Proof of (1)–(3).* For $u^{-1} = E(t^2)(1 + t^3 U^4) + t^{4k+1}\varepsilon$ ($\varepsilon \in \mathcal{O}^\times$ or $0$) and $d' = 4j+1$: modulo $t^{d'}$, $W_{\mathrm{unit}}^{-1} = F(t^2)$ is purely even, forcing $E(t^2)F(t^2) \equiv G(t^8) \pmod{t^{\min(d', 4k+1)}}$ (since even powers in $K^8 + t^3 K^4$ are $\equiv 0 \pmod 8$). If $d' < 4k+1$ (or $\varepsilon = 0$), $W_{\mathrm{unit}}^{-1} \equiv E^{-1} G(t^8) + t^{d'} \pmod{t^{d'+1}}$ forces $c_{d'}(u^{-1} W_{\mathrm{unit}}^{-1}) = 1$ at $d' \equiv 1 \pmod 4$, contradiction; if $d' > 4k+1$, $t^{4k+1}\varepsilon F(t^2)$ forces $c_{4k+1}(u^{-1} W_{\mathrm{unit}}^{-1}) = 1$ at $4k+1 \equiv 1 \pmod 4$, contradiction. For (3), at $d = 4k+1$, $1 + \pi \equiv (y^2 + \pi y + \pi^2)(G(t^8) + t^3 H(t^4)) \pmod{\pi^2 t}$ gives $t^3 H(t^4) \equiv 0 \pmod{\pi}$ and $y = \widetilde G(t^4) + t^{2k+1} r$ ($\widetilde G^2 = G^{-1}$). Dividing by $\pi$ mod $\pi t$:
$$0 \;\equiv\; (1 + \widetilde G^{-1}) + t r^2 G + t^2 G^{-1} \widetilde H + t^{2k+1} r G + \pi \pmod{\pi t}.$$
Only $t r^2 G$, $t^{2k+1} r G$, and $\pi$ can hit odd exponents $\equiv 1 \pmod 4$. If $v(r) < 2k$, then $1 + 2v(r) < 2k + 1 + v(r) < 4k + 1 = v(\pi)$, so the odd leading term of $t r^2 G$ cannot cancel, forcing $v(r) \ge 2k$ in **one step** (valid for nonstandard $k$!). Writing $r = r_{2k} \tau^2 + \dots$, at valuation $d = v(\pi)$ we get $(r_{2k}^2 + r_{2k} + 1)\pi \equiv \pi \neq 0$ (since $k_E = \mathbb{F}_2$), contradiction! ∎

---

## 3. Quantitative Definability Audit: $E_{V^{(Q_8)}}$ & $E_{V^{(A_8)}}$ vs $\mathrm{Sol}_2$ / $\neg\mathrm{Sol}_2$

Suite 2 computes the exact maximal ultrametric ball partition, ANF degree (in both $u$ and $u^{-1}$ coordinates), and subspace overlap for $V_a^{(Q_8)}$, $V_a^{(A_8)}|_{M=1}$, and the known $\exists$-definable benchmark $E_{V^{(2a)}} = \mathrm{Sol}_2$ / $S_{V^{(2a)}} = \neg\mathrm{Sol}_2$:

| Family & Sphere | Empty Measure | Max Balls of $E$ ($u^{-1}$ depth: count) | ANF deg ($u$ / $u^{-1}$) | Subspace Geometry at Top $d$ |
|---|---|---|---|---|
| **$V_a^{(Q_8)},\; M = 2$** | $1/2$ | `(2: 2)` (total **2**) | $1$ / $1$ | 1 subspace ($d=1$) |
| **$V_a^{(Q_8)},\; M = 10$** | $15/32$ | `(3: 2, 5: 4, 7: 8, 10: 32)` (total **46**) | $6$ / $6$ | 16 pairwise-disjoint rotating subspaces (size $4$, $0/120$ overlaps) |
| **$V_a^{(A_8)},\; M = 1$** ($d \le 5$) | $5/8$ (all $d$: $\ge 1/2$) | `(2: 1, 5: 8, 10: 128)` (total **137**) | $5$ / $5$ | 16 pairwise-disjoint rotating subspaces (size $8$, $0/120$ overlaps; $S_1 \cap S_5 = \emptyset$) |
| **$E_{V^{(2a)}} = \mathrm{Sol}_2,\; M = 9$** | $1/64$ | `(10: 16)` (total **16**) | $7$ / $6$ | **Single** affine subspace of codim $6$ |
| **$S_{V^{(2a)}} = \neg\mathrm{Sol}_2,\; M = 9$** *(known $\exists$-def.)* | $63/64$ | `(1: 1, 3: 2, 5: 4, 7: 8, 9: 16, 10: 16)` (total **47**) | $7$ / $6$ | Complement of 1 affine subspace (via additive OAP!) |

**Honest Falsification Diagnosis ✅:**
1. **Ball count, positive measure, and $\Theta(M)$ depth do NOT rule out $\exists$-definability ❌:** $\neg\mathrm{Sol}_2$ ($M = 9$) has 47 maximal balls across depths $1, 3, 5, 7, 9, 10$, positive measure $63/64$, and ANF degree $6$ — virtually indistinguishable at the ball-tree level from $E_{V^{(Q_8)}}$ ($M = 10$, 46 maximal balls, measure $15/32$, ANF degree $6$), yet $\neg\mathrm{Sol}_2$ **is** $\exists$-definable via $\exists x\,(v(\frac{1}{at} - x^2 - x) \in \{0\} \cup (2\Gamma_{<0} - 1))$.
2. **Mere topological non-openness + positive measure ALSO does NOT rule out $\exists$-definability ❌:** Over $\mathbb{F}_2((t))$, the closed set $t\mathcal{O}_K^2 \cup \{t(c^2 + t^3 y^4) : c \in \mathcal{O}_K^\times, y \neq 0\}$ is closed, non-open, has positive measure, and has both open interior and open complement accumulating on the measure-$0$ $\exists$-definable boundary $t\mathcal{O}_K^2$ — yet it is trivially $\exists$-definable!
3. **Exact structural invariant separating $E_{V^{(Q_8)}}$ & $E_{V^{(A_8)}}|_{M=1}$ from $\neg\mathrm{Sol}_2$ ✅:**
   $\neg\mathrm{Sol}_2$ is $\exists$-definable *solely* because $\wp(K)$ is an **additive subgroup** satisfying the Optimal Approximation Property (`[AK16, Thm 3.4]`): one existential variable $x$ shifts $a^{-1}$ to its optimal coset representative whose valuation alone certifies $a^{-1} \notin \wp(K)$.
   By contrast, on $V_a^{(Q_8)}$ ($d = 4r+1$) and $V_a^{(A_8)}|_{M=1}$ (shell $d = 4k+1$), the solvable set $S_d$ is the **disjoint union of $2^{4k}$ multiplicatively rotating affine subspaces** $\bigsqcup_{Y_-} W_0(Y_-) \cdot Q_{\mathrm{unit}}$ ($0/120$ overlaps at $d = 5$ in BOTH families; on $V_a^{(A_8)}|_{M=1}$, each subspace has codimension $7$ at $d=5$ and $12$ at $d=9$, and on $V_a^{(Q_8)}|_{M=10}$, codimension $8$ at $d=5$!). No single additive shift can simultaneously test $2^{4k}$ distinct multiplicative orientations as $k \to \infty$ (or nonstandard $k \in \Gamma_{K_1} \setminus \mathbb{Z}$).
   - **Warning on $E_{V^{(A_8)}}|_{M=1}$:** Here $E_1 = \mathcal{L}_1 \sqcup (\{v=1\} \setminus \overline{S_1})$ where $\mathcal{L}_1$ *is* $\exists$-definable; hence $E_1$ is $\exists$-definable **iff** the open set $E_1 \setminus \mathcal{L}_1 = \bigsqcup_{k \ge 0} (\text{Shell}_k \setminus S_{4k+1})$ is $\exists$-definable! Every shell $\text{Shell}_k$ is $\exists$-definable ($v(B_1) = k-1$), so the entire $\exists$-definability question reduces to whether the complement of $2^{4k}$ rotating subspaces inside a **single** nonstandard shell $d = 4k+1$ admits a uniform $\exists$-certificate!

---

## 4. Verdict & Sharpest Surviving Falsification Target ❓

We **cannot** yet claim a proof that $E_{V^{(Q_8)}}$ or $E_{V^{(A_8)}}$ is non-$\exists$-definable, nor have we ruled out an immediate-extension counterexample. However, our audit **strictly sharpens** the target from $V_a^{(Q_8)}$ to **$V_a^{(A_8)}|_{v(a)=1}$** (`a = t u` with nonstandard shell $k = v(B_1) + 1 \in \Gamma_{K_1} \setminus \mathbb{Z}$, $d = 4k+1$):
- **Zero stratum overlap** eliminates multi-stratum cancellation completely;
- **Fixed standard $v(a) = 1$** with an exact non-open accumulation boundary $\mathcal{L}_1$;
- **Single isolated equation** $(y^2 + \pi y + \pi^2)(x_2^8 + t^3 x_1^4) = u^{-1}$ ($v(\pi) = d$) whose empty points hit $\gamma_{\max}(F_d) = 2d = 2v(\partial_y F)$ right at the Gradient Dissolution boundary.

The decisive next falsification test is **purely valuation-theoretic ❓**: construct (or rule out) an immediate extension $E/K_1$ of models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$ and a nonstandard unit $u^{-1} \in K_1$ at shell $d = 4k+1$ where $(y^2 + \pi y + \pi^2)(x_2^8 + t^3 x_1^4) = u^{-1}$ has a pc-limit solution $(x_1^*, x_2^*, y^*) \in \mathcal{O}_E^3$ with limit cut $2\Lambda(y^*) = \min(8\Lambda(x_2^*), 3+4\Lambda(x_1^*)) < \gamma_{\max}(F_d) \le 2d$.
