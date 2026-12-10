# Higher-Quantifier ($\forall\exists / \exists\forall$) Induced Structure on $\Gamma = \mathbb{Z}$, the $\Phi_q$-Scaling Dichotomy, and Explicit $\mathrm{TP}_2$ for $\mathrm{Th}(\mathbb{F}_p((t)), t)$

*Audit completed 9 Dec 2026. Labels: ✅ proved here · 🟡 published citation / finite verification · ❌ disproved · ❓ open. Zero-float verification script: [`scripts/higher_quantifier_gamma_undecidability.py`](scripts/higher_quantifier_gamma_undecidability.py) (`python3 -u -W error`, `EXIT=0`, pure `int`/`Fraction`).*

---

## Executive Summary

| Question / Theorem | Status | Sharpest Finding |
| :--- | :--- | :--- |
| **Part 1: Pheidas $(\mathbb{N}, +, |_p, 0, 1)$** | **✅ PROVED** | Squaring $y = x^2$ (hence multiplication and all Diophantine sets via MRDP) is **$\exists$-definable** in $(\mathbb{N}, +, |_p, 0, 1)$ for every integer $p \ge 2$ via a 10-line $t$-cancelling binomial congruence ($4 B_2 - 2 B_1 + x \equiv x^2 \pmod{Q-1}$). Thus $\mathrm{Th}_\exists(\mathbb{N}, +, |_p, 0, 1)$ is **undecidable** (recovering Pheidas 1987). |
| **Part 2A: AS Subspace Noise-Stripping ($\Psi_1$–$\Psi_4$)** | **✅ PROVED / ❌ fails** | Unquantified inclusions $\Psi_1, \Psi_2$ depend on unit tail noise ($a = t^p(1+t)$ breaks $\Psi_2(a, t^{p^2})$). Unit-quantified $\exists c \in \mathcal{O}_K^\times\,\forall x \in \mathcal{O}_K$ ($\Psi_3, \Psi_4$) strips tail noise cleanly and depends *only* on $(v(a), v(b)) = (m, n)$, yet collapses to **pure Presburger** relations ($m = n$, $n = pm$, and bounded-$n$ congruences on $m \bmod p$). |
| **Part 2B: Nottingham vs. $\Phi_q$-Scaling Dichotomy** | **✅ PROVED** | In $\mathcal{L}_{\mathrm{val}}$ without $t$, Nottingham automorphisms $\sigma(t) = t + c_2 t^2 + \dots$ kill definability of $\{t^n\}$ at **every** $\Sigma_k$ while fixing $\Gamma$. In $H = \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$, $\mathcal{L}_{\mathrm{val}}(t)$-automorphisms $\Phi_q(t^{(r,k)}) = t^{(qr,k)}$ ($q \in \mathbb{Q}_{>0}$) + Archimedean rigidity of $\mathbb{Q}$ yield the **Grand Dichotomy Theorem**: if $\mathbb{F}_p((t)) \equiv H$, then **no** formula of any $\Sigma_k$ (even with arbitrary parameters!) can define $m \mid_p n$, $m \mid n$, or multiplication on $\Gamma$, and no $\emptyset$-definable set on $\Gamma$ can have gaps $\to \infty$ (ruling out $\{p^k\}, \{n^2\}, V_p$). |
| **Part 3: $\mathrm{TP}_2$ vs. $\mathrm{NTP}_2$ for $\mathbb{F}_p((t))$** | **✅ PROVED** | $\mathrm{Th}(\mathbb{F}_p((t)))$ **has $\mathrm{TP}_2$** even in pure $\mathcal{L}_{\mathrm{ring}}$, witnessed directly by the single existential formula $\varphi(x; a, b) :\equiv \exists w\,(w^p - w = xa + b)$ via an explicit 15-line forward-substitution $p$-power construction ($a_i = t^{-3^{i-1}Qp^{m-1}}$), giving a self-contained proof of the Chernikov–Kaplan–Simon (2015) non-$\mathrm{NTP}_2$ result. |

---

## 1. Exact Arithmetic Undecidability Threshold on $(\mathbb{N}, +, |_p, 0, 1)$ ✅

Fix an integer $p \ge 2$ and define $x \mid_p y :\iff \exists s \in \mathbb{N}\,(y = p^s x)$ on $\mathbb{N}$. Note that the set of $p$-powers $\mathcal{P} := \{p^s : s \ge 0\}$ is defined by $1 \mid_p P$, and $p \nmid u$ is $\exists$-definable in $(\mathbb{N}, +, 0, 1)$ by $\bigvee_{r=1}^{p-1} \exists q\,(u = pq + r)$.

### 1.1 Synchronization Lemma (Existential Multiplication by $p$-Powers) ✅

**Lemma 1.1.** *For all $P, u, w \in \mathbb{N}$ with $u \ge 1$ and $p \nmid u$,*
$$1 \mid_p P \;\wedge\; u \mid_p w \;\wedge\; (u + 1) \mid_p (w + P) \iff \exists s \ge 0\;\big(P = p^s \;\wedge\; w = p^s u = P \cdot u\big).$$

*Proof.* ($\Leftarrow$) Immediate with $w + P = p^s(u + 1)$.
($\Rightarrow$) Write $P = p^a$, $w = p^b u$, and $p^a + p^b u = p^c(u + 1)$ with $a, b, c \in \mathbb{N}$.
- If $a < b$: dividing by $p^{\min(a, c)}$ shows $c < a \implies p^{b-c}u + p^{a-c} = u + 1$ (impossible since $p^{b-c} \ge p^2 > 1$); $c = a \implies p^{b-a}u = u$ (impossible since $u \ge 1, b > a$); $c > a \implies p^{b-a}u + 1 = p^{c-a}(u+1) \implies 1 \equiv 0 \pmod p$, contradiction.
- If $a > b$: $c \le b \implies p^{a-c} + p^{b-c}u = u + 1$ (impossible since $p^{a-c} \ge p > 1$). If $c > b$, set $k := a - b \ge 1$ and $r := c - b \ge 1$; then $u + p^k = p^r(u + 1)$, so $(p^r - 1)u = p^k - p^r$. This forces $k > r$, hence $p^r \mid (p^r - 1)u$, contradicting $\gcd(p^r, p^r - 1) = 1$ and $p \nmid u$.
Hence $a = b$ and $w = P \cdot u$. *(Necessity of $p \nmid u$: for $p = 2, u = 2, P = 4, w = 2$, $(u+1) = 3 \mid_2 6 = w + P$ yet $w \neq Pu$; Suite 1A/1A'.)* ∎

**Corollary 1.2.** *The graph $\{(P, u, w) : P \in \mathcal{P},\; w = P \cdot u\}$ is $\exists$-definable in $(\mathbb{N}, +, |_p, 0, 1)$ for all $u \in \mathbb{N}$.*
*Proof.* Apply Lemma 1.1 to $u' := p u + 1$ (which satisfies $u' \ge 1, p \nmid u'$): $w = P \cdot u \iff \exists w'\,(w' = P \cdot u' \wedge w' = p w + P)$. In particular, $P \mapsto P^2 = P \cdot P$ is $\exists$-definable on $\mathcal{P}$. ∎

### 1.2 Existential Definition of Squaring $y = x^2$ (Cancellation Proof of Pheidas 1987) ✅

**Theorem 1.3 (Pheidas 1987 ✅).** *For every integer $p \ge 2$, the squaring relation $y = x^2$ (and hence full multiplication $2uv = (u+v)^2 - u^2 - v^2$) is $\exists$-definable in $(\mathbb{N}, +, |_p, 0, 1)$. Consequently, $\mathrm{Th}_\exists(\mathbb{N}, +, |_p, 0, 1)$ is undecidable (via MRDP 🟡).*

*Proof.* We claim that for all $x, y \in \mathbb{N}$, $y = x^2$ holds if and only if there exist $P, Q, R \in \mathcal{P}$ and $A_1, A_2, B_1, B_2, C_1, C_2 \in \mathbb{N}$ satisfying the $\exists$-system (using Corollary 1.2 for every multiplication by $P, Q, Q^2, R \in \mathcal{P}$):
1. $P > x + 1$, $Q = P^2$, and $y < Q - 1$ (note $Q - 1 \ge (x+2)^2 - 1 > x^2 + x$);
2. $A_1 (Q - 1) = R - 1$ and $A_2 (Q^2 - 1) = R^2 - 1$ (written additively via $A_1 Q + 1 = A_1 + R$, etc.);
3. $A_1 = B_1(Q - 1) + x$ and $A_2 = B_2(Q^2 - 1) + x$;
4. $4 B_2 + x + C_1(Q - 1) = y + 2 B_1 + C_2(Q - 1)$.

*Soundness ($\Leftarrow$):* Write $Q = p^{2n}$ ($n \ge 1$) and $R = p^m$. Since $(p^{2n} - 1) \mid (p^m - 1) \iff 2n \mid m$, condition (2) forces $R = Q^q$ for a unique $q \in \mathbb{N}$, with $A_1 = \sum_{j=0}^{q-1} Q^j$ and $A_2 = \sum_{j=0}^{q-1} Q^{2j}$. Expanding $Q^j = (1 + (Q-1))^j$ and $Q^{2j} = (1 + (Q^2-1))^j$ gives
$$A_1 = q + \binom{q}{2}(Q-1) + \text{mult}((Q-1)^2), \qquad A_2 = q + \binom{q}{2}(Q^2-1) + \text{mult}((Q^2-1)^2).$$
By (3), $q \equiv A_2 \equiv x \pmod{Q^2 - 1}$, so $q = x + t(Q^2 - 1)$ for some $t \in \mathbb{N}$. Substituting into (3) yields:
$$B_1 = \frac{A_1 - x}{Q - 1} \equiv \frac{q - x}{Q - 1} + \binom{q}{2} = t(Q + 1) + \binom{q}{2} \equiv 2t + \binom{q}{2} \pmod{Q - 1},$$
$$B_2 = \frac{A_2 - x}{Q^2 - 1} = t + \binom{q}{2} + \text{mult}(Q^2 - 1) \equiv t + \binom{q}{2} \pmod{Q - 1}.$$
Check $\binom{q}{2} \equiv \binom{x}{2} \pmod{Q - 1}$: we have $2\big(\binom{q}{2} - \binom{x}{2}\big) = t(Q^2 - 1)(2x - 1 + t(Q^2 - 1))$. If $p$ is odd, $Q + 1$ is even so $(Q - 1) \mid \frac{Q^2-1}{2}$; if $p$ is even, $Q - 1$ is odd so $\gcd(2, Q-1) = 1$ and $(Q - 1) \mid \binom{q}{2} - \binom{x}{2}$. Thus $2 B_2 - B_1 \equiv \binom{x}{2} \pmod{Q - 1}$ (**$t$ cancels identically**), and condition (4) forces
$$y \equiv 4 B_2 - 2 B_1 + x \equiv 2\binom{x}{2} + x = x^2 \pmod{Q - 1}.$$
Since $0 \le y, x^2 < Q - 1$, this forces $y = x^2$ exactly!

*Completeness ($\Rightarrow$):* Given $x \in \mathbb{N}$ and $y = x^2$, pick $P = p^n > x + 1$, $Q = P^2$, and $R = Q^x$ ($t = 0$). Then $A_1 = (Q^x-1)/(Q-1)$, $A_2 = (Q^{2x}-1)/(Q^2-1)$, $B_1 = (A_1-x)/(Q-1) \ge 0$, $B_2 = (A_2-x)/(Q^2-1) \ge 0$ satisfy (1)–(4) (verified exhaustively in Suite 1B/1C for $p \in \{2,3,5\}$ and $t \in \{0,1,2,3,7,13\}$). ∎

### 1.3 Sharp Contrast with Decidable & Intermediate Arithmetic Thresholds 🟡 / ✅

| Expansion of $(\mathbb{N}, +, 0, 1)$ | $\mathrm{Th}_\exists$ | Full $\mathrm{Th}$ | Reference / Reason |
| :--- | :--- | :--- | :--- |
| Presburger $(\mathbb{N}, +)$ | Decidable 🟡 | Decidable 🟡 | Presburger (1929) |
| Semenov $(\mathbb{N}, +, \{p^k\})$ | Decidable 🟡 | Decidable 🟡 | Semenov (1979/1983) |
| Büchi $(\mathbb{N}, +, V_p)$ ($V_p(n) = p^{v_p(n)}$) | Decidable 🟡 | Decidable 🟡 | Büchi (1960) / $p$-automatic |
| Divisibility $(\mathbb{N}, +, \mid)$ | **Decidable** 🟡 | **Undecidable** 🟡 | Lipshitz (1978); Robinson (1949) via $\mathrm{lcm}(x, x+1)$ |
| **Pheidas $(\mathbb{N}, +, |_p)$** | **Undecidable** ✅ | **Undecidable** ✅ | Pheidas (1987) / Bès (1997) / Thm 1.3 above |

**Consequence for $\mathbb{F}_p((t))$:** Under Bhatt–Kollár RoS ($\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ decidable), $m \mid_p n$ **cannot** be $\exists$-definable on $\Gamma = \mathbb{Z}$. However, a **$\forall\exists$ or $\exists\forall$ definition** of $m \mid_p n$ (or $m \mid n$) on $\Gamma = \mathbb{Z}$ would still prove **unconditional undecidability** of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (at $\Sigma_3$).

---

## 2. Higher-Quantifier Noise-Stripping Audit & The $\Phi_q$-Scaling Dichotomy

### 2.1 Mechanism 1: Artin–Schreier Subspace Comparison ($\Psi_1$–$\Psi_4$) ✅ / ❌

Let $K = \mathbb{F}_p((t))$, $\mathcal{O}_K = \mathbb{F}_p[[t]]$, and for $a \in K^\times$ with $v(a) = m \ge 1$, define the $\mathbb{F}_p$-subspace $W(a) := \{x \in \mathcal{O}_K : x a^{-1} \in \wp_p(K)\}$. For $z = \sum c_n t^n \in K$, $z \in \wp_p(K)$ iff $c_0 = 0$ and $\lambda_q(z) := \sum_{k \ge 0} c_{-p^k q} = 0$ for all $q \ge 1$ with $p \nmid q$. Since $t \mathcal{O}_K \subseteq \wp_p(K)$, the $d_p(m) := 1 + m - \lfloor m/p \rfloor$ functionals $x \mapsto c_0(x a^{-1})$ and $x \mapsto \lambda_q(x a^{-1})$ ($1 \le q \le m, p \nmid q$) are linearly independent on $\mathcal{O}_K / t^{m+1}\mathcal{O}_K$ (each $q$ uniquely owns the leading coordinate $t^{m-q}$), so $\dim_{\mathbb{F}_p}(\mathcal{O}_K / W(a)) = d_p(m)$ ✅ (Suite 2A).

Testing the four sharpest $\forall$- and $\exists\forall$-subspace comparison formulas:
1. **$\Psi_1(a, b) :\equiv \forall x \in \mathcal{O}_K\,(x a^{-1} \in \wp_p \implies x b^{-1} \in \wp_p)$** ($W(a) \subseteq W(b)$): Depends on unit tail noise (fails for $a = t^p(1+t), b = t^p$); even restricted to pure monomials $a = t^m, b = t^n$, $\Psi_1(t^m, t^n)$ holds only for $m = n$ ($p = 2$, $1 \le m, n \le 8$) and $m = n$ plus $(m, 1)$ with $m \equiv 2 \pmod 3$ ($p = 3$, since $f_{t^m, m-1} = t^{-1}$ and $f_{t^m, m} = 1$ span $W(t)^\perp$) 🟡 (Suite 2B).
2. **$\Psi_2(a, b) :\equiv \forall x \in \mathcal{O}_K\,(x a^{-1} \in \wp_p \implies x^p b^{-1} \in \wp_p)$**: True at $b = a^p$ (since $(x a^{-1})^p \equiv x a^{-1} \pmod{\wp_p}$), but for $m \ge p$ (so $d_p(m) < m + 1$) it **fails under unit noise**: for $a = t^p(1+t)$, $\Psi_2(a, a^p)$ holds while $\Psi_2(a, t^{p^2})$ fails ❌ (Suite 2B').
3. **Unit-quantified noise stripping $\Psi_3(a, b) :\equiv \exists c \in \mathcal{O}_K^\times\,\forall x \in \mathcal{O}_K\,(x a^{-1} \in \wp_p \implies c x b^{-1} \in \wp_p)$** and **$\Psi_4(a, b) :\equiv \exists c \in \mathcal{O}_K^\times\,\forall x \in \mathcal{O}_K\,(x a^{-1} \in \wp_p \implies c x^p b^{-1} \in \wp_p)$**: Writing $a = t^m u, b = t^n w$ and substituting $x \mapsto u x$ (an automorphism of $\mathcal{O}_K$) absorbs $u, w$ into $c \in \mathcal{O}_K^\times$, so **both $\Psi_3$ and $\Psi_4$ depend *exclusively* on $(v(a), v(b)) = (m, n)$** ✅!
   - *Exact evaluation (Suite 2C 🟡):* For $p = 2$ ($1 \le m, n \le 6$), $\Psi_3(m, n) \iff m = n$, while $\Psi_4(m, n)$ holds exactly on the linear line $n = 2m$ plus bounded-$n$ congruence strata ($m=1, n\le 3$; $m \ge 3$ odd, $n \in \{1, 4\}$; $m \ge 2$ even, $n = 2$, caused by $W(t^m)$ killing $x_0$ for odd $m$ and $x_1$ for even $m \ge 4$, while $c = 1 + t$ cancels $x_0$ in $q=1$ of $c x^2 t^{-2}$). For $p = 3$ ($1 \le m, n \le 4$), $\Psi_3$ is $m = n$ plus $(2, 1)$, and $\Psi_4$ is again bounded-$n$ strata plus $n = 3m$.
   - *Verdict ❌:* Unit quantification strips tail noise cleanly, but fixed-degree Frobenius formulas only reach **Presburger** relations ($m = n$, $n = pm$, congruences mod $p$).

### 2.2 Mechanism 2: Nottingham Obstruction & The $\Phi_q$-Scaling Dichotomy Theorem ✅

First, note the sharp difference between $\mathcal{L}_{\mathrm{val}}$ (without $t$) and $\mathcal{L}_{\mathrm{val}}(t)$ (with $t$):
- **Nottingham Obstruction (without $t$) ✅:** Every continuous $\mathbb{F}_p$-algebra automorphism $\sigma \in \operatorname{Aut}_{\mathrm{cont}}(\mathbb{F}_p[[t]])$ ($\sigma(t) = t + c_2 t^2 + \dots$) preserves $v_t$ and acts **trivially** on $\Gamma = \mathbb{Z}$, while mapping $t^m \mapsto t^m(1 + c_2 t + \dots)^m$ (Suite 2D). Hence in pure $\mathcal{L}_{\mathrm{val}}$, **no** formula of any quantifier complexity $\Sigma_k$ can define $\{t^n : n \ge 0\}$ (yet Nottingham invariance does *not* by itself obstruct defining $m \mid_p n$ on $\Gamma$).
- With $t$ in the language, $\operatorname{Aut}_{\mathcal{L}_{\mathrm{val}}(t)}(\mathbb{F}_p((t))) = \{\mathrm{id}\}$ (density of $\mathbb{F}_p(t)$). Instead, the decisive automorphisms live in the Hahn field $H := \mathbb{F}_p((t^{\Gamma_H}))$ over the $\mathbb{Z}$-group $\Gamma_H := \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$!

**Theorem 2.1 ($\Phi_q$-Scaling & Gap-Collapse Theorem in $H = \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$ ✅).**
Let $\Gamma_H := \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ (a $\mathbb{Z}$-group: discrete with least positive element $1 = (0, 1)$ and $\Gamma_H / n\Gamma_H \cong \mathbb{Z}/n\mathbb{Z}$ for all $n \ge 1$) and $H := \mathbb{F}_p((t^{\Gamma_H}))$ with $t := t^{(0, 1)}$.
1. **Scaling Automorphisms:** For every $q \in \mathbb{Q}_{>0}$, $\alpha_q(r, k) := (qr, k)$ is an ordered-group automorphism of $\Gamma_H$ fixing $(0, 1)$, and $\Phi_q(\sum_{\gamma \in S} c_\gamma t^\gamma) := \sum_{\gamma \in S} c_\gamma t^{\alpha_q(\gamma)}$ is an $\mathcal{L}_{\mathrm{val}}(t)$-automorphism of $H$ fixing $t$.
2. **Gap Collapse for $\emptyset$-Definable Discrete Sets:** Let $X \subseteq (\Gamma_H)_{\ge 0}$ be any $\emptyset$-definable subset in $(H, v, t)$ (of arbitrary quantifier complexity $\Sigma_k$). By $\Phi_q$-invariance, $X \cap (\mathbb{Q}_{>0} \times \mathbb{Z}) = \mathbb{Q}_{>0} \times S$ for some $S \subseteq \mathbb{Z}$. If $X$ is unbounded and every element of $X$ has an immediate successor $x^+$ in $X$, then $S \neq \emptyset$ and for **every** $(r, k) \in \mathbb{Q}_{>0} \times S$, its immediate successor $(r_1, k_1)$ must satisfy $r_1 = r$ (otherwise $r' := (r + r_1)/2$ gives $(r, k) < (r', k) = \alpha_{r'/r}(r, k) < (r_1, k_1)$ with $(r', k) \in X$, contradiction!). Thus **every nonstandard $x \in X$ has a standard (finite) gap** $x^+ - x = (0, k_1 - k) \in \mathbb{Z}_{>0}$.
3. **Archimedean Obstruction to Multiplication (Even With Arbitrary Parameters!):** Let $\sigma_{\mathrm{ring}}$ be the single $\mathcal{L}_{\mathrm{val}}(t)$-sentence asserting that some $\bar{c} \in H^d$ makes a formula $M(\gamma, \delta; \bar{c})$ a total function $(\Gamma_{\ge 0})^2 \to \Gamma_{\ge 0}$ with $M(\gamma, 0) = 0$, $M(\gamma, \delta + 1) = M(\gamma, \delta) + \gamma$, and $\gamma > 0 \wedge \delta_1 < \delta_2 \implies M(\gamma, \delta_1) < M(\gamma, \delta_2)$. Then **$H \models \neg \sigma_{\mathrm{ring}}$**.

*Proof of (3).* If $M$ satisfied those three axioms on $(\Gamma_H)_{\ge 0}$, induction on standard $n \in \mathbb{Z}_{>0}$ gives $M(\gamma, n) = n\gamma$. At $\gamma = \delta = (1, 0)$, since $(0, n) < (1, 0)$ for every $n \in \mathbb{Z}_{>0}$, strict monotonicity forces $M((1, 0), (1, 0)) > (n, 0)$ for all $n \in \mathbb{Z}_{>0}$, impossible because $\mathbb{Q}$ is Archimedean (Suite 2E). ∎

**Corollary 2.2 (The Grand Dichotomy Theorem ✅).**
Suppose $\mathbb{F}_p((t)) \equiv \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$ in $\mathcal{L}_{\mathrm{val}}(t)$ (Kuhlmann's Hahn-field equivalence conjecture). Then in $(\mathbb{F}_p((t)), v_t, t)$:
1. **No** $\emptyset$-definable subset $X \subseteq \mathbb{N}$ of **any** quantifier complexity $\Sigma_k$ can have gaps tending to $+\infty$ ($\lim_{x \in X}(x^+ - x) = +\infty$) — ruling out $\{p^k\}$ (Semenov), $\{n^d\}$ ($d \ge 2$), $\{n!\}$, Fibonacci numbers, and Büchi's $V_p$ (since $\{p^k\} = \{x : V_p(x) = x\}$). *(Proof: for any standard $M$, $\exists N\,\forall x \in X\,(x > N \implies x^+ - x > M)$ transfers to $H$ and contradicts the finite gap of $(1, k) \in X_H$.)*
2. **No** formula of **any** quantifier complexity $\Sigma_k$, **even with arbitrary parameters $\bar{c} \in \mathbb{F}_p((t))^d$**, can define multiplication $z = x \cdot y$, squaring $y = x^2$, ordinary divisibility $m \mid n$ (via Robinson 1949), or Pheidas's $m \mid_p n$ (via Theorem 1.3) on $\Gamma = \mathbb{Z}$! *(Proof: any such definition yields a parametric definition of multiplication on $\mathbb{N}$ satisfying $\sigma_{\mathrm{ring}}$, contradicting $H \models \neg \sigma_{\mathrm{ring}}$.)*

**Equivalently (Contrapositive):** Any proof that $\mathbb{F}_p((t))$ defines $m \mid_p n$, $m \mid n$, or multiplication on $\Gamma = \mathbb{Z}$ (at any $\Sigma_k$, even with parameters) **unconditionally refutes** $\mathbb{F}_p((t)) \equiv \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$.

---

## 3. $\mathrm{TP}_2$ vs. $\mathrm{NTP}_2$ Audit: Self-Contained 15-Line Proof of $\mathrm{TP}_2$ ✅

Recall Kaplan–Scanlon–Wagner (2011) 🟡 proved $\mathbb{F}_p((t))$ has IP (not NIP), and Chernikov–Kaplan–Simon (2015, *Proc. AMS* 143, 395–406) 🟡 proved every infinite $\mathrm{NTP}_2$ field of char $p$ has $[K : \wp_p(K)] < \infty$, hence $\mathbb{F}_p((t))$ has **$\mathrm{TP}_2$**.

### 3.1 Trap Diagnosis: Why Naive Intersections Collapse Before Forward $p$-Power Lifting ✅

Consider the pure-ring existential formula $\varphi(x; a, b) :\equiv \exists w\,(w^p - w = xa + b)$, i.e. $xa + b \in \wp_p(K)$.
- **Trap 1 (Finite projection vs. full cosets):** Projecting onto fixed odd poles $Q_N = \{q \le N : p \nmid q\}$ via $\lambda_q(xa_i) = \mathrm{coeff}_{t^0}(x a_i g_q)$ (where $g_q = \sum_{k \ge 0} t^{p^k q} \in \mathbb{F}_p(t)^h$) surjects onto $(\mathbb{F}_p^{|Q_N|})^m$ for $\mathbb{F}_p(t)^h$-independent $a_i$, but does **not** control poles $q > N$.
- **Trap 2 (Coset intersection collapse):** For $a_1 = 1, a_2 = t^{-1}$ in $\mathbb{F}_2((t))$, induction on the highest pole order $M$ proves $\wp_2(\mathbb{F}_2((t))) \cap t \cdot \wp_2(\mathbb{F}_2((t))) = t^2 \mathcal{O}_K$ ✅ (Suite 3A): $M$ odd kills $c_{-M}$ via $\lambda_M(x)$; $M \ge 2$ even kills $c_{-M}$ via $\lambda_{M+1}(t^{-1}x)$. So naive CRT across $H_i = a_i^{-1}\wp_p(K)$ fails when $v(a_i)$ are close!

### 3.2 Explicit Closed-Form $\mathrm{TP}_2$ Witness Theorem ✅

**Theorem 3.1 (Explicit $\mathrm{TP}_2$ in $\mathbb{F}_p((t))$ ✅).** *For every prime $p$, the existential $\mathcal{L}_{\mathrm{ring}}$-formula $\varphi(x; a, b) :\equiv \exists w\,(w^p - w = x a + b)$ has $\mathrm{TP}_2$ in $\mathrm{Th}(\mathbb{F}_p((t)))$ (and in any Henselian valued field of char $p$ with an element $t$ of positive valuation, including $\mathbb{F}_p(t)^h$ and every nontrivial Hahn field $\mathbb{F}_p((t^\Gamma))$).*

*Proof.* By compactness, it suffices to exhibit for every $m, J \ge 1$ an $m \times J$ array $(a_i, b_{i, j})_{1 \le i \le m,\, 1 \le j \le J}$ in $K = \mathbb{F}_p((t))$ with $2$-inconsistent rows and all $J^m$ vertical paths consistent.

1. **Row parameters & $2$-inconsistency:** Choose $Q \ge 1$ with $p^{d_p(Q)} \ge J$, and pick $b_1, \dots, b_J \in \mathbb{F}_p[t^{-1}]$ of pole order $\le Q$ representing $J$ pairwise distinct cosets of $\wp_p(K)$. Set $b_{i, j} := -b_j$ and $a_i := t^{-M_i}$, where
   $$M_i := 3^{i-1} Q\, p^{m-1} \qquad (1 \le i \le m).$$
   For fixed $i$ and $j \neq j'$, $xa_i - b_j \in \wp_p(K)$ and $xa_i - b_{j'} \in \wp_p(K)$ would imply $b_j - b_{j'} \in \wp_p(K)$, contradiction. Thus every row is **$2$-inconsistent**.

2. **Consistency of every vertical path $(j_1, \dots, j_m)$:** Set $E_i := m - i$ ($E_1 = m - 1 > \dots > E_m = 0$) and $M_0 := -1$. We construct $x_1, \dots, x_m \in \mathbb{F}_p[t]$ inductively so that:
   - **(I1)** $\mathrm{supp}(x_i) \subseteq [M_{i-1} + 1, M_i]$;
   - **(I2)** $x_i \in \mathbb{F}_p[t]^{p^{E_i}}$ (every exponent of $x_i$ is divisible by $p^{E_i}$);
   - **(I3)** $(x_1 + \dots + x_i)\, t^{-M_i} \equiv b_{j_i} \pmod{\wp_p(K)}$.

   *Base $i = 1$:* Set $x_1 := t^{M_1} b_{j_1}^{p^{m-1}}$. Since $\mathrm{supp}(b_{j_1}) \subseteq [-Q, 0]$ and $M_1 = Q p^{m-1}$, $\mathrm{supp}(x_1) \subseteq [0, M_1]$, $p^{m-1} \mid \mathrm{supp}(x_1)$, and $x_1 t^{-M_1} = b_{j_1}^{p^{m-1}} \equiv b_{j_1} \pmod{\wp_p(K)}$.

   *Step $i \ge 2$:* For all $r < i$, $E_r \ge E_{i-1} = E_i + 1$ and $p^{E_{i-1}} \mid p^{m-1} \mid M_i$. Thus $S_i := (x_1 + \dots + x_{i-1}) t^{-M_i}$ is a $p^{E_{i-1}}$-th power: $S_i = R_i^{p^{E_{i-1}}} \equiv R_i \pmod{\wp_p(K)}$, where $R_i := (x_1 + \dots + x_{i-1})^{1/p^{E_{i-1}}} t^{-M_i/p^{E_{i-1}}} \in \mathbb{F}_p[t^{-1}]$ has pole order $\le M_i / p^{E_{i-1}}$ (which is $\ge Q$ since $i \ge 2$). Set $y_i := b_{j_i} - R_i \in \mathbb{F}_p[t^{-1}]$ and
   $$x_i \;:=\; t^{M_i}\, y_i^{p^{E_i}}.$$
   Since $\mathrm{supp}(y_i) \subseteq [-M_i/p^{E_{i-1}}, 0]$ and $p^{E_i}/p^{E_{i-1}} = 1/p$, we get
   $$\mathrm{supp}(x_i) \;\subseteq\; \big[M_i - M_i/p,\; M_i\big] \;\subseteq\; \big[\tfrac{3}{2} M_{i-1},\; M_i\big] \;\subseteq\; [M_{i-1} + 1,\; M_i]$$
   (using $M_i = 3 M_{i-1}$ and $M_{i-1} \ge 2$), giving **(I1)**. Because $p^{E_i} \mid M_i$, **(I2)** holds. Moreover,
   $$(x_1 + \dots + x_i) t^{-M_i} = S_i + y_i^{p^{E_i}} \equiv R_i + y_i = b_{j_i} \pmod{\wp_p(K)},$$
   giving **(I3)**. Finally, set $x := x_1 + \dots + x_m \in \mathbb{F}_p[t]$. For every $k < i$, **(I1)** gives $x_i t^{-M_k} \in t \mathcal{O}_K \subseteq \wp_p(K)$, so $x t^{-M_k} \equiv (x_1 + \dots + x_k) t^{-M_k} \equiv b_{j_k} \pmod{\wp_p(K)}$ for **all** $k = 1, \dots, m$. ∎

*Remark (Why this beats the naive dimension count for $p \ge 5$):* Although $\sum_{i=1}^m d_p(M_i) > M_m + 1$ for $p \ge 5$, working in the $p^{E_i}$-power subspace forces all $\approx \frac{p-1}{p}(M_i - M_i/p)$ high-order $p$-coprime poles to vanish identically for free. Suite 3B directly verifies exact Artin–Schreier roots $w_i^p - w_i = x t^{-M_i} - b_{j_i}$ across **all 374 vertical paths** for $(p,m,Q,J) \in \{(2,3,5,4), (2,4,3,4), (3,3,4,3), (5,3,3,3)\}$ (`EXIT=0`).

---

## 4. Strategic Synthesis for $\mathrm{Th}(\mathbb{F}_p((t)), t)$

1. **Higher-quantifier noise stripping on $\Gamma$ is tightly linked to Kuhlmann's Hahn-field problem:** By Corollary 2.2, proving undecidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ by defining $m \mid_p n$, $m \mid n$, or multiplication on $\Gamma = \mathbb{Z}$ (at *any* $\Sigma_k$, even with parameters) **strictly implies** $\mathbb{F}_p((t)) \not\equiv \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$. Conversely, if Kuhlmann's Hahn equivalence holds, $\Gamma$ carries no definable multiplication, no $|_p$, and no $\emptyset$-definable unbounded-gap predicate (even $\{p^k\}$ or $V_p$).
2. **Classification status is completely settled:** $\mathrm{Th}(\mathbb{F}_p((t)))$ is **not NIP** (KSW 2011) and **not $\mathrm{NTP}_2$** — it has $\mathrm{TP}_2$ via $\exists w\,(w^p - w = xa + b)$ (Theorem 3.1 / CKS 2015). Thus $\mathrm{NTP}_2$-transfer methods (Chernikov 2014) do not apply to $\mathbb{F}_p((t))$.
3. **Sharpest remaining attack:** Either (a) separate $\mathbb{F}_p((t))$ from $H = \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$ in pure $\mathcal{L}_{\mathrm{val}}(t)$ (which is a *necessary precondition* for any $\Gamma$-arithmetic undecidability proof!), or (b) seek undecidability via a non-$\Gamma$ encoding (e.g., interpreting arithmetic directly on the field $K$ or residue/quotient structures) or model-completeness/decidability via $\lambda$-valued Popescu/RoS methods.
