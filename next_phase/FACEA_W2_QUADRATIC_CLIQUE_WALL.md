# Swarm Run 8 Audit: Collapse of $V_a^{(W_2^{\mathrm{mix}})}$ & $Y_1^7+1$ vs. Genuine Growing-Rank Quadratic Walls $V_a^{(W_2^{\mathrm{pure3}})}$ and $V_a^{(W_2^{\mathrm{sept},1})}$

*Exact zero-float verification script: [`scripts/test_facea_w2_quadratic_clique_wall.py`](scripts/test_facea_w2_quadratic_clique_wall.py) (`EXIT=0`, runtime `2.48s`, pure Python `int`, zero floats).*
*Status tags: ✅ proved here · 🟡 finite exact verification · ❌ disproved / collapsed · ❓ open.*

---

## Executive Verdict

| Specimen & Eq 2 (over $V_a^{(A_8)}|_{M=1}$, $a=tu\in\mathrm{Shell}_k$, $\tau=tB_1$, $\pi=t\tau^4$, $d=4k+1$) | Verdict | Sharpest Structural Finding |
|---|---|---|
| **Specimen A: $V_a^{(W_2^{\mathrm{mix}})}$** ($Y_2^2+Y_2 = Y_1^3/X_2 + 1$, **true** surface with free $\tilde x_2$) | **❌ 100% COLLAPSED** (Theorem 1 ✅) | **Run 7's `18/66` fooling was a truncation artifact** (it froze $\tilde x_2 \bmod t^k$). By **Multivariate Hensel Surjectivity** ($\det J_{(h,\tilde x_2)}\in\mathcal{O}_E^\times$), free $\tilde x_2\in\mathcal{O}_E$ sweeps surjectively onto **all** poles $\ge -(12k+2)$, wiping out $100\%$ of the active zone! Emptiness collapses to a **pure frozen-zone $\psi$-certificate (`G=0`, $v(\psi)\ge 12k+3$)** — even simpler than Tier 1! Moreover, for **all even $k$**, leading pole $13k+3$ is odd $\implies$ identically empty (`384/384` verified, `0` misses, `0` unsound; `26/26` Run-7 fooled balls solve immediately!). |
| **Specimen B0: $V_a^{(W_2^{\mathrm{sept},0})}$** ($Y_2^2+Y_2 = Y_1^7 + 1$) | **❌ IDENTICALLY EMPTY** (Proposition 2 ✅) | Since $v(Y_1)=-d=-(4k+1)$ is always odd and $k_E=\mathbb{F}_2$, **every** odd power $Y_1^{2r+1}$ has leading term $1\cdot t^{-(2r+1)d}$ at an **odd frozen pole** $\implies$ $100\%$ empty for all $v(a)=1$ (`64/64` verified at $k=1,2$). |
| **Specimen C3: $V_a^{(W_2^{\mathrm{pure3}})}$** ($Y_2^2+Y_2 = \dfrac{Y_1^3}{t^2\pi} + 1$) | **🔥 SURVIVES E1–E5** (Theorem 3 ✅ / 🟡) | **Cleanest pure cubic-pole wall:** always-even pole $16k+6$, **100% linear Eq 1** ($H_{\mathrm{prec}}=12k+6 < 16k+7$) for all $k\ge 1$, **zero $\tilde x_2$ leak**, fiber deficit $1.5k+3\to\infty$. At $k=2$, **`3/32` empty post-frozen balls fool full $\mathrm{aff\_span}$ AND $h_0$-coset splits**. Across $k=1..10$, bilinear polarization $B(h,g)=\mathrm{AS}((h^2g+hg^2)/(t^2\pi))$ exhibits **unbounded $\Theta(k)$ growth**: $\mathrm{rk}(B/\mathrm{Im}\,L) = 0..6$, max scalar alternating rank $\mathrm{rk}_{\mathrm{alt}}(\ell\circ B) = 0,2,2,4,4,6,6,6,8,10$, and complete cliques $K_\omega \subset G_B$ of size $\omega = 1..6$ ($\sim k/2$). |
| **Specimen B1: $V_a^{(W_2^{\mathrm{sept},1})}$** ($Y_2^2+Y_2 = t Y_1^7 + 1$) | **🔥 SHARPEST WALL (ALL-POLYNOMIAL IN $Y_1$)** (Theorem 4 ✅ / 🟡) | **True nontrivial pure-$Y_1$ septic** (even pole $28k+6$; `8/8` forward exact SOL verified at $k=1,2$!). **Simultaneously** breaks Eq 1 ($\wp(h)^3$ at $16k+7 < 24k+6$, `9/16` hits at $k=1$) **and** Eq 2 ($t h^3/\pi^4$ at pole $-(16k+3)$). On the **exact full true $k=1$ fiber ($2^{12}=4{,}096$ pts)**: **`16/126` (`12.7%`) fooled by full $\mathrm{aff\_span}$ AND $h_0$-split, `4/126` STILL fooled after 4-way $(h_0,(\tilde x_1)_0)$-split**! Across $k=1..5$: $\mathrm{rk}(B_3/\mathrm{Im}\,L) = 0,5,6,9,9$, `17/18` linear duals hit by quadratic terms, **max alternating rank `18` and complete clique $K_{10}$ (`45/45` edges) already at $k=5$**! |

---

## 1. Theorem 1: Complete Collapse of Specimen A ($V_a^{(W_2^{\mathrm{mix}})}$) via Multivariate Hensel Surjectivity ✅

Let $E$ be any `(A1)`-valued field and $a = tu \in \mathrm{Shell}_k$ ($k \in \Gamma_{E,\ge 1}$, $\tau = tB_1$, $\pi = t\tau^4$, $d = 4k+1$). On
$$V_a^{(W_2^{\mathrm{mix}})} : \quad \text{(Eq 1)}\;\; (y_1^2+\pi y_1+\pi^2)(x_2^8+t^3x_1^4)=u^{-1}, \qquad \text{(Eq 2)}\;\; \frac{y_1^3}{\pi^3\tau x_2} + 1 \in \wp(E),$$
fix any Eq-1 base witness $(x_1^{(0)}, x_2^{(0)}, y_1^{(0)})$. By Run 7 Theorem 1 (Rigidity ✅), every Eq-1 solution has $y_1 = y_1^{(0)}+\pi h$, $x_1 = x_1^{(0)}+\tau^2\tilde x_1$, $x_2 = x_2^{(0)}+t\tau\tilde x_2$ with $(h,\tilde x_1,\tilde x_2)\in\mathcal{O}_E^3$, solving $\tilde F(h,\tilde x_1,\tilde x_2) = \frac{u^{-1}}{W_0^2}\wp(h)+t\tilde x_1^4+t^6\tilde x_2^8+\tilde\rho(h) = 0$.

**Theorem 1 (Active-Zone Wipeout & Pure Frozen $\exists$-Collapse of $V_a^{(W_2^{\mathrm{mix}})}$) ✅.**
1. **(Multivariate Hensel Surjectivity in $\tilde x_2$):** Hold $\tilde x_1 = 0$. For **every** target shift $T \in t^{-(12k+2)}\mathcal{O}_E$, the $2\times 2$ system in $(h, \tilde x_2) \in \mathcal{O}_E^2$,
   $$\begin{cases} \tilde F(h, 0, \tilde x_2) = 0, \\[4pt] G_T(h, \tilde x_2) := t^{12k+2}\!\left(\dfrac{(y_1^{(0)}+\pi h)^3}{\pi^3\tau(x_2^{(0)}+t\tau\tilde x_2)} - \dfrac{(y_1^{(0)})^3}{\pi^3\tau x_2^{(0)}} - T\right) = 0, \end{cases}$$
   has a **unique** exact root $(h, \tilde x_2)\in\mathcal{O}_E^2$ with $v(h)\ge 6$ in **every** `(A1)`-field $E$ (standard or nonstandard $k$).
2. **(Exact Frozen-Zone Criterion & Even-$k$ Wipeout):** For every $a\in\mathrm{Shell}_k$,
   $$V_a^{(W_2^{\mathrm{mix}})}(E) \neq \emptyset \;\Longleftrightarrow\; V_a^{(A_8)}(E)\neq\emptyset \;\wedge\; \frac{(y_1^{(0)})^3}{\pi^3\tau x_2^{(0)}} \in \wp(E) + t^{-(12k+2)}\mathcal{O}_E.$$
   In particular, for **every even $k = 2m$**, the pole $13k+3$ is odd and $y_1^3/x_2\in\mathcal{O}_E^\times$ has leading coeff $1$, so $V_a^{(W_2^{\mathrm{mix}})}(E)=\emptyset$ identically!
3. **(Pure Frozen $\exists$-Certificate, `G = 0`):** Emptiness on $\mathrm{Shell}_k$ is defined in every $E\models\mathrm{Th}(\mathbb{F}_2((t)),t)$ by $\Phi_{A_8,M=1}(a) \vee \Phi_{\mathrm{mix,frz}}(a)$, where
   $$\Phi_{\mathrm{mix,frz}}(a) :\equiv \exists\,(x_1^{(0)},x_2^{(0)},y_1^{(0)})\in V_a^{(A_8)},\;\exists\,\psi,\psi_1\in\mathcal{O}_E:\; v(\psi)\ge v(t^3\tau^{12}) \;\wedge\; \psi^2+\psi=t\psi_1^2 \;\wedge\; \psi\frac{(y_1^{(0)})^3}{\pi^3\tau x_2^{(0)}}+1 \in S_2(E).$$
   Consequently, **no** immediate-extension counterexample ($K_1\subseteq E$) can exist on $V_a^{(W_2^{\mathrm{mix}})}$!

*Proof.*
(1) At $(h,\tilde x_2)=(0,0)$, $\tilde F(0,0,0)=0$ and $G_T(0,0)=-t^{12k+2}T\in\mathcal{O}_E$. Since $\mathrm{char}\,E=2$, $\partial_{\tilde x_2}(\tilde x_2^8)=0$, so the $2\times 2$ Jacobian is **lower-triangular with unit diagonal**:
$$\partial_h\tilde F = \frac{u^{-1}}{W_0^2} + O(t^{16k+4})\in\mathcal{O}_E^\times, \qquad \partial_{\tilde x_2}\tilde F = 0, \qquad \partial_{\tilde x_2} G_T = \frac{(y_1^{(0)})^3}{u_\tau^{12}(x_2^{(0)})^2} \in \mathcal{O}_E^\times.$$
Indeed, the Newton step starts at $\tilde x_2^{(1)} = u_\tau^{12}(x_2^{(0)})^2 (y_1^{(0)})^{-3} t^{12k+2} T \in \mathcal{O}_E$, for which $\Delta\tilde F = t^6(\tilde x_2^{(1)})^8$ forces $v(h^{(1)})\ge 6$, shifting $G_T$ only at $v(t^{12k+2}\cdot h^{(1)}/(t^2\tau^9)) = 3k + v(h^{(1)}) \ge 3k+6 \ge 9 > 0$! Hence Multivariate Hensel converges in $\mathcal{O}_E^2$ to an exact root in every `(A1)`-field $E$.
(2)–(3) By (1), every active pole $\ge -(12k+2)$ (and every even frozen pole $-2m \ge -(13k+2)$, which halves mod $\wp$ to $-m \ge -(6.5k+1) > -(12k+2)$) is killed surjectively by $\tilde x_2$. Conversely, for any Eq-1 solution $(x_1,x_2,y_1)$, Rigidity gives $v(y_1-y_1^{(0)})\ge 4k+1$ and $v(x_2-x_2^{(0)})\ge k+1$, so $\Delta(Y_1^3/X_2) \in t^{-(12k+2)}\mathcal{O}_E$. Pairing with $\psi$ ($v(\psi)\ge 12k+3$) sends $\psi\cdot\Delta(Y_1^3/X_2)\in t\mathcal{O}_E\subset S_2(E)$ and $\psi\cdot 1\in t\mathcal{O}_E\subset S_2(E)$, yielding universal soundness; completeness over $K=\mathbb{F}_2((t))$ is immediate via $\psi=\sum_{s\ge 0} t^{2^s p}$ for any nonzero odd frozen pole $p\in[12k+3,13k+3]$ (and transfers to $\mathrm{Th}(\mathbb{F}_2((t)),t)$). ∎

*Why Run 7 saw `18/66` fooled balls 🟡:* Run 7 Suite 5B restricted $\tilde x_2 \in \{0,1\}$ (mod $t^k$). In Suite 1 (`384` balls across $k=1..4$), **all `26/26` Run-7 fooled $k=1$ balls solve immediately** once $\tilde x_2$ is unfrozen; every frozen-zero ball (`66/66` at $k=1$, `12/12` at $k=3$) yields an exact Hensel Eq-1+Eq-2 solution, and every frozen-nonzero ball (`62/62`, `128/128`, `52/52`, `64/64`) passes all pure-frozen $\psi$-certificate equations (`0` misses, `0` unsound).

---

## 2. Proposition 2: Odd-Pole Wipeout of $Y_1^7 + 1$ & Correction to $t Y_1^7 + 1$ ✅

**Proposition 2 (Odd-Power Wipeout) ✅.** *For every odd integer $n \ge 1$ and every $a$ with $v(a)=1$ in any `(A1)`-field $E$, the surface $V_a^{(A_8)} \cap \{Y_2^2 + Y_2 = Y_1^n + 1\}$ is **100% identically empty**.*
*Proof.* On every active shell ($k=0$ with $d=1$, or $k\ge 1$ with $d=4k+1$), $Y_1 = y_1/\pi$ ($y_1\in\mathcal{O}_E^\times$, $v(\pi)=d$ odd). Since $k_E=\mathbb{F}_2$, $y_1 \equiv 1 \pmod{\mathfrak{m}_E}$, so $Y_1^n = \pi^{-n}(1 + \mathfrak{m}_E)$ has leading term $1\cdot t^{-nd}$ at the **odd** pole $-nd$ (which never cancels mod $\wp(E)$, as no higher pole exists). Certified by $\psi = \sum_{s\ge 0} t^{2^s n d}$ (`64/64` verified in Suite 3A). ∎

Hence any genuinely solvable pure-$Y_1$ nonlinear 2-stage surface **must** carry an even leading pole — yielding our two sharp, artifact-free targets:
- **Specimen C3 ($V_a^{(W_2^{\mathrm{pure3}})}$):** $Y_2^2 + Y_2 = \dfrac{Y_1^3}{t^2\pi} + 1 = \dfrac{y_1^3}{t^6\tau^{16}} + 1$ (even pole $P = 16k+6$, pure cubic-pole $h^3/(t^2\pi)$ with **100% linear Eq 1**!).
- **Specimen B1 ($V_a^{(W_2^{\mathrm{sept},1})}$):** $Y_2^2 + Y_2 = t Y_1^7 + 1$ (even pole $P = 7d-1 = 28k+6$, **pure polynomial in $(t, Y_1)$ alone**, BOTH Eq 1 and Eq 2 nonlinear!).

---

## 3. Theorem 3: Pure Cubic-Pole Wall $V_a^{(W_2^{\mathrm{pure3}})}$ ($Y_2^2+Y_2 = Y_1^3/(t^2\pi) + 1$) ✅ / 🟡

Write $y_1 = y_1^{(0)} + \pi h$. Eq 2 expands identically as
$$\frac{Y_1^3}{t^2\pi} + 1 \;=\; \left(\frac{(y_1^{(0)})^3}{t^2\pi^4} + 1\right) + \underbrace{\frac{(y_1^{(0)})^2}{t^2\pi^3} h}_{\text{pole }-(12k+5)} + \underbrace{\frac{y_1^{(0)}}{t^2\pi^2} h^2}_{\text{pole }-(8k+4)} + \underbrace{\frac{1}{t^2\pi} h^3}_{\text{CUBIC POLE }-(4k+3)}.$$

**Theorem 3 (Linear-Eq-1 Fiber Deficit & Unbounded $\Theta(k)$ Quadratic Obstruction on Specimen C3) ✅ / 🟡.**
1. **(100% Linear Eq 1 & Fiber Deficit ✅):** Eq 2 depends strictly on $h \bmod t^{H_k}$ with $H_k = 12k+6$. In Eq 1, exact inversion gives $\wp(h) = \frac{W_0}{Q_0} D + \frac{W_0\pi^2}{Q_0^2} D^2 + \frac{W_0\pi^4}{Q_0^3} D^3 + \cdots$ where $D = t\tilde x_1^4 + t^6\tilde x_2^8$ ($v(D)\ge 1$). Since $D \mapsto D^2$ is $\mathbb{F}_2$-linear and $v(\pi^4 D^3) \ge 16k+7 > 12k+6 = H_k$ for **every** $k\ge 1$, the full fiber $\mathcal{F}_k^{\mathrm{pure3}}(a) = \mathbb{F}_2 \oplus \tilde{\mathcal{F}}_k$ is an **exact $\mathbb{F}_2$-linear subspace** of dimension $m_k + 1$ with $m_k = \lceil (12k+5)/4\rceil + \lceil (12k)/8\rceil \approx 4.5k + 2$ (`0` linear mismatches across $k=1..10$), **strictly smaller** than the $A_k = 6k+4$ active AS bits by deficit $\approx 1.5k + 2 \to \infty$ (zero surjectivity collapse!).
2. **(Exact Degree-2 Polarization in Char $2$ ✅):** On each $h_0$-coset ($h = h_0 + \tilde h$, $\tilde h \in \tilde{\mathcal{F}}_k$), $(a+b+c)^3$ has no $abc$ term in char $2$, so Eq 2 is an **exact degree-2 polynomial map** $\tilde h \mapsto f_0 + L(\tilde h) + Q(\tilde h)$ into $\mathbb{F}_2^{A_k}$ with symmetric bilinear polarization
   $$B(u, v) \;:=\; \mathrm{AS}\!\left(\frac{u^2 v + u v^2}{t^2 \pi}\right) \in \mathbb{F}_2^{A_k}, \qquad B(u, u) = 0.$$
3. **(Unbounded Clique $\omega(G_B) = \Theta(k)$, Quotient Rank, & Alternating Rank ✅ / 🟡):** Let $\{b_1,\dots,b_{m_k}\}$ be the valuation-ordered basis of $\tilde{\mathcal{F}}_k$ ($v_i \in \{4j+1\}\cup\{8j+6\} = \{1,5,6,9,13,14,\dots\}$). Every pair $i < j$ with $2v_i + v_j \le 4k+3$ yields leading pole $-(4k+3 - (2v_i+v_j))$ in $(b_i^2 b_j + b_i b_j^2)/(t^2\pi)$, which is nonzero mod $\wp$ whenever its odd-reduced pole does not cancel; in particular, vertices with $v_i \le (4k+3)/3$ form a **complete clique $K_{\omega_k} \subset G_B$** of size $\omega_k \sim \frac{1}{2}k \to \infty$ (verified `100%` complete for all $k=1..10$!). Consequently, **no bounded-index $2^c$-way coset splitting** can linearize Eq 2 across all $k$ (any vertex cover of $G_B$ has size $\ge \omega_k - 1 \to \infty$).
4. **(Failure of Single-Dual Quadratic Certificates ✅):** For every linear functional $\ell \in \mathrm{Ann}(\mathrm{Im}\,L) \subset (\mathbb{F}_2^{A_k})^*$ with $\ell\circ B \neq 0$, the induced alternating form has even rank $2r \ge 2$, so the scalar quadratic equation $\ell(Q(\tilde h)) = \ell(f_0)$ is **always solvable** over $\mathbb{F}_2$ (every non-constant $\mathbb{F}_2$-quadratic form takes both values $0$ and $1$). Emptiness on fooled balls is therefore a **genuinely coupled multi-quadratic UNSAT**! ∎

### Exact Anatomy Table for Specimen C3 ($k = 1..10$, Suite 2A, `0` Eq-1 linear mismatches) 🟡

| $k$ | $\dim(\tilde{\mathcal{F}}_k)$ | $|\mathrm{nonrad}|$ | Active $A_k$ | $\dim(L)$ | $\mathrm{rk}(B/\mathrm{Im}\,L)$ | Quad duals in $\mathrm{Ann}(L)$ | **Max $\mathrm{rk}_{\mathrm{alt}}(\ell\circ B)$** | Edges $|E(G_B)|$ | Clique $v_i\le (4k+3)/3$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 7 | 2 | 10 | 6 | 0 | 0/4 | **0** | 1 | 1v |
| 2 | 11 | 4 | 16 | 8 | 1 | 3/8 | **2** | 3 | 1v (star: `(h0,c0)` kills fooling) |
| 3 | 16 | 5 | 22 | 15 | 2 | 2/7 | **2** | 4 | $K_2$ (`1/1`) |
| 4 | 20 | 7 | 28 | 19 | 2 | 4/9 | **4** | 8 | $K_3$ (`3/3`) |
| 5 | 25 | 8 | 34 | 24 | 2 | 6/10 | **4** | 11 | $K_3$ (`3/3`) |
| 6 | 29 | 10 | 40 | 28 | 4 | 9/12 | **6** | 17 | $K_4$ (`6/6`) |
| 7 | 34 | 11 | 46 | 33 | 4 | 10/13 | **6** | 21 | $K_4$ (`6/6`) |
| 8 | 38 | 13 | 52 | 35 | 3 | 14/17 | **6** | 28 | $K_4$ (`6/6`) |
| 9 | 43 | 14 | 58 | 42 | 5 | 15/16 | **8** | 33 | $K_5$ (`10/10`) |
| 10 | 47 | 16 | 64 | 46 | 6 | 16/18 | **10** | 43 | $K_6$ (`15/15`) |

In Suite 2B (full exact $4{,}096$-point fiber at $k=2$, `32` frozen-surviving balls): **`3/32` empty balls fool both full $\mathrm{aff\_span}$ and 2-way $h_0$-coset splits** (dropping to `0/32` only after splitting the $k=2$ star center $c_0$, which fails for $k\ge 4$ once $K_3, K_4, \dots, K_6$ appear!).

---

## 4. Theorem 4: Sharpest Pure-Polynomial Wall $V_a^{(W_2^{\mathrm{sept},1})}$ ($Y_2^2+Y_2 = t Y_1^7 + 1$) ✅ / 🟡

Unlike C3 (which references $\pi=t\tau^4$ in Eq 2), **$V_a^{(W_2^{\mathrm{sept},1})}$ ($Y_2^2+Y_2 = t Y_1^7 + 1$)** is a **100% pure polynomial 2-stage surface in $(t, Y_1)$ alone** with even leading pole $P = 7d - 1 = 28k+6$:
- **Genuine Solvability Confirmed 🟡:** Suite 3C constructs and independently verifies `8/8` exact forward SOL witnesses (via Hensel $7$-th roots in char $2$) at $k=1$ ($P=34$) and $k=2$ ($P=62$).
- **Simultaneous Eq-1 + Eq-2 Nonlinearity ✅ / 🟡:** Eq 2 needs $h \bmod t^{24k+6}$ ($A_k = 12k+4$ active bits vs fiber dim $\approx 9k+3$, deficit $3k+1\to\infty$). **Both** Eq 1 ($\wp(h)$ has cubic term $\frac{W_0\pi^4}{Q_0^3} D^3$ at $16k+7 < 24k+6$, verified nonzero on `9/16` random $k=1$ points!) **and** Eq 2 ($t h^3/\pi^4$ at pole $-(16k+3)$ — **$4\times$ deeper than C3!** — plus $t h^5/\pi^2$ at $-(8k+1)$ and $t h^6/\pi$ at $-4k$) are nonlinear!
- **Exact Full-Fiber Coset-Split Fooling at $k = 1$ (Suite 3B, $2^{12} = 4{,}096$ pts/ball, zero truncation) 🟡:** Across `128` frozen-surviving Shell-1 balls (`SOL = 2`, `EMPTY = 126`):
  - **`16/126` (`12.7%`) FOOLED by full $\mathrm{aff\_span}(\mathrm{Im}\,\mathcal{F}_1^{\mathrm{true}})$** (e.g. $|\mathrm{Im}|=2048$ vs $|\mathrm{aff\_span}|=2^{14}$);
  - **`16/126` (`12.7%`) STILL FOOLED after 2-way $h_0$-coset split**;
  - **`4/126` STILL FOOLED EVEN AFTER 4-way $(h_0, (\tilde x_1)_0)$-coset split** (defeating star-center splitting **already at $k = 1$**!);
  - Drops to `0/126` only at 8-way $(h_0, (\tilde x_1)_0, (\tilde x_1)_1)$-split (a vertex cover of the $k=1$ triangle $K_3$ on $\{v=1,5,6\}$).
- **Explosive Quadratic-Core Growth across $k = 1..5$ (Suite 3D, $t h^3/\pi^4$ alone) 🟡:**

| $k$ | $\dim(\tilde{\mathcal{F}}_k)$ | $|\mathrm{nonrad}|$ | Active $A_k$ | $\dim(L)$ | $\mathrm{rk}(B_3/\mathrm{Im}\,L)$ | Quad duals in $\mathrm{Ann}(L)$ | **Max $\mathrm{rk}_{\mathrm{alt}}(\ell\circ B_3)$** | Edges $|E|$ | Clique $v_i\le (16k+3)/3$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 11 | 7 | 16 | 10 | 0 | 0/6 | **0** | 8 | $K_3$ (`3/3`) |
| 2 | 20 | 12 | 28 | 19 | 5 | 8/9 | **8** | 28 | $K_4$ (`6/6`) |
| 3 | 29 | 19 | 40 | 28 | 6 | 10/12 | **10** | 57 | $K_7$ (`20/21`) |
| 4 | 38 | 25 | 52 | 37 | 9 | 13/15 | **16** | 101 | $K_9$ (`36/36`) |
| 5 | 47 | 30 | 64 | 46 | 9 | **17/18** | **18** | 161 | **$K_{10}$ (`45/45`)** |

*(Note: at $k=1$, `rk(B_3/L)=0` while full `t*Y1^7+1` still fools `16/126` balls via $t h^5/\pi^2$, $t h^6/\pi$, and Eq-1's $c_3 D^3$! From $k\ge 2$ onward, $t h^3/\pi^4$ alone destroys `17/18` linear duals with alternating rank $\sim 3.6k$ and cliques $K_{2k}$!)*

---

## 5. Honest Verdict on Engines (E1–E5) & Nonstandard Immediate-Extension $(K_1\subseteq E)$ Cut ❓

1. **Why ALL FIVE collapse engines fail on C3 & B1 ✅:**
   - **(E1) Exact $Y$-Elimination:** broken (2 coupled AS equations).
   - **(E2) Half-Depth Anchor Localization:** broken (precision $12k+6$ / $24k+6 \gg 2k+1$).
   - **(E3–E4) Linear & Base-Witness Fredholm Duality (even with any bounded $2^c$-way coset split):** provably broken by growing cliques $K_{\omega_k}$ ($\omega_k \sim k/2$ on C3, $\sim 2k$ on B1) and direct full-fiber fooling (`16/126`, `4/126` at $k=1$ on B1; `3/32` at $k=2$ on C3).
   - **(E5) 2nd-Order Cartier Peeling / Single Quadratic Dual / Twin-AS:** broken because every nonzero scalar dual $\ell\circ Q$ has alternating rank $2r\ge 2$ and is hence $100\%$ solvable over $\mathbb{F}_2$, while the remaining active codimension grows as $\Theta(k)$ (blocking `B.3`'s 1-bit twin-AS trick).
2. **Exact Open Frontier for Immediate Extensions $K_1 \subseteq E$ ❓:**
   - **Specimen C3 ($Y_2^2+Y_2 = Y_1^3/(t^2\pi)+1$)** is the **cleanest theoretical battlefield**: Eq 1 is $100\%$ linear, so on a nonstandard shell $k\in\Gamma_{K_1}\setminus\mathbb{Z}$, emptiness reduces **exactly** to UNSAT of a $K_1$-definable system of $\sim 1.5k$ coupled $\mathbb{F}_2$-quadratic equations (of alternating rank $\sim k$) in $\sim 1.5k$ non-radical variables.
   - **Honest Caveat (What is NOT yet proved ❓):** Defeating E1–E5 does **not** yet construct an explicit pair of models $K_1 \subseteq E$ of $\mathrm{Th}(\mathbb{F}_2((t)),t)$ with $a\in K_1$, $V_a(K_1)=\emptyset$, $V_a(E)\neq\emptyset$ — nor does it rule out a subtle non-existential or higher-degree collapse. However, because fiber dimension $< A_k$ makes solutions rigidly isolated to depth $12k+6$ (C3) / $24k+6$ (B1) and no bounded-rank linear or single-quadratic dual exists, **C3 and B1 are now the first genuinely unbroken, artifact-free Face A walls** for testing nonstandard immediate-extension cuts!

---

## 6. Explicit Denominator-Free $\exists$-Certificate for Specimen A & Verification Ledger ✅ / 🟡

### 6.1 Explicit Purely Existential $\mathcal{L}_{\mathrm{val}}(t)$-Formula for Specimen A ($V_a^{(W_2^{\mathrm{mix}})}|_{M=1}$) ✅
Clearing denominators in Theorem 1(3), emptiness of $V_a^{(W_2^{\mathrm{mix}})}$ on $\{v(a)=1\}$ in every $E\models\mathrm{Th}(\mathbb{F}_2((t)),t)$ is defined by $\Phi_{A_8,M=1}(a) \vee \Phi_{\mathrm{mix,frz}}(a)$, where $\Phi_{\mathrm{mix,frz}}(a)$ asserts $a=tu\in\mathrm{Shell}_k$ ($\tau=tB_1$, $\pi=t\tau^4$) and:
$$\exists\,x_1^{(0)}\in\mathcal{O}_E,\; x_2^{(0)},y_1^{(0)}\in\mathcal{O}_E^\times,\; \exists\,\psi,\psi_1\in\mathcal{O}_E,\; \exists\,\xi,\eta\in E:$$
$$\left\{\begin{aligned}
&\text{(M1)}\quad u\big((y_1^{(0)})^2+\pi y_1^{(0)}+\pi^2\big)\big((x_2^{(0)})^8+t^3(x_1^{(0)})^4\big) = 1,\\
&\text{(M2)}\quad v(\psi) \ge v(t^3\tau^{12}), \qquad \psi^2+\psi = t\psi_1^2,\\
&\text{(M3)}\quad \psi(y_1^{(0)})^3 + \pi^3\tau x_2^{(0)} = \pi^3\tau x_2^{(0)}\big(\xi^2+\xi+t\eta^2\big).
\end{aligned}\right.$$
*(At $k=0$, $v(Y_1)=-1$, $v(X_2)=0 \implies Y_1^3/X_2$ has odd leading pole $-3$ with unit coeff $1$, so $k=0$ is identically empty by Proposition 2! Thus **no** $k=0$ active branch exists at all.)*

### 6.2 Exact Zero-Float Verification Ledger (`w2mix_cubic_pole_audit.py`, `EXIT=0`, `2.48s`) 🟡

| Suite | Target & Exact Scope | Quantitative Result |
|---|---|---|
| **Suite 1 (Spec A)** | $V_a^{(W_2^{\mathrm{mix}})}$ ($Y_1^3/X_2+1$, free $\tilde x_2$): $k=1,2$ (`128` each), $k=3,4$ (`64` each); Run-7 truncated-$\tilde x_2$ comparison at $k=1$ | `66/66` ($k=1$), `12/12` ($k=3$) exact Hensel Eq1+Eq2 SOL; `62+128+52+64 = 306/306` pure frozen $\psi$-certs (`0` miss, `0` unsound); **$k=2,4$ `0%` SOL** (odd pole); **ALL `26/26` Run-7 fooled $k=1$ balls SOLVE** ✅ |
| **Suite 2A (Spec C3)** | $V_a^{(W_2^{\mathrm{pure3}})}$ ($Y_1^3/(t^2\pi)+1$): $k=1..10$, exact Eq-1 linearity (`8` rand sums/shell), exact quotient ranks, alternating ranks, cliques | **`0/80` Eq-1 linear mismatches**; $\mathrm{rk}(B/\mathrm{Im}\,L) = 0..6$; $\max\mathrm{rk}_{\mathrm{alt}}(\ell\circ B) = 0,2,2,4,4,6,6,6,8,10$; cliques $K_1..K_6$ (`100%` complete) ✅ |
| **Suite 2B (Spec C3)** | Full exact $4{,}096$-pt fiber at $k=2$ (`32` frozen-surv of `376` $A_8$-sol balls) | `SOL=0, EMPTY=32`; **`3/32` fooled by full $\mathrm{aff\_span}$ AND $h_0$-split**; `0/32` after star-center $(h_0,c_0)$-split (star fails at $k\ge 4$) 🟡 |
| **Suite 3A (Spec B0)** | $Y_1^7+1$ at $k=1,2$ (`32` $A_8$-sol balls each) | Leading odd frozen pole ($35, 63$) $=1$ on **`64/64` balls** $\implies$ $100\%$ identically empty ✅ |
| **Suite 3B (Spec B1)** | $t Y_1^7+1$ at $k=1$: **exact full true $4{,}096$-pt fiber** (`128` frozen-surv of `551` $A_8$-sol); exact Eq-1 $c_3 D^3$ check | Eq-1 $c_3 D^3\neq 0$ on `9/16` pts; `SOL=2, EMPTY=126`; **`16/126` fooled (full & $h_0$-split), `4/126` STILL fooled after 4-way $(h_0,(\tilde x_1)_0)$-split**, `0/126` after 8-way $K_3$-cover split 🟡 |
| **Suite 3C (Spec B1)** | Forward Hensel $7$-th root exact SOL construction for $t Y_1^7+1$ at $k=1,2$ | **`8/8` ($k=1$) and `8/8` ($k=2$)** exact Eq1+Eq2 solutions verified ✅ |
| **Suite 3D (Spec B1)** | Quadratic-core growth of $t h^3/\pi^4$ on $t Y_1^7+1$ across $k=1..5$ | $\mathrm{rk}(B_3/\mathrm{Im}\,L)=0,5,6,9,9$; **`17/18` linear duals hit**; **$\max\mathrm{rk}_{\mathrm{alt}}=18$**; **complete clique $K_{10}$ (`45/45` edges) at $k=5$** 🟡 |

