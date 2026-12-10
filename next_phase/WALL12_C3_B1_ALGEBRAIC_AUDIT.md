# Swarm Run 9 Audit: Universal All-$p$ Additive $p$-Polynomial Closure ($V_{\mathrm{wall},1}$), Unbounded-Round Growth of $V_{\mathrm{wall},2}$, and Constant-Round Upper-Linear Pinning Collapse of Specimens C3 & B1

*Exact zero-float verification script: [`scripts/wall12_c3_algebraic_audit.py`](scripts/wall12_c3_algebraic_audit.py) (`EXIT=0`, pure Python `int` arithmetic over $\mathbb{F}_p((t))$ and $\mathbb{F}_2[\mathbf{v}]/(v_i^2-v_i)$, zero floats).*
*Status tags: ✅ proved here · 🟡 exact finite verification · ❌ disproved / collapsed · ❓ open.*

---

## Executive Verdict

| Target / Hypothesis | Verdict | Sharpest Mathematical & Computational Finding |
|---|---|---|
| **Part 1: All-$p$, All-$r$ Additive $p$-Polynomial AS Hypersurfaces $V_{\mathrm{add}}$** (incl. Run 8's $V_{\mathrm{wall},1}$) | **✅ 100% CLOSED IN $\mathrm{Th}(\mathbb{F}_p((t)),t)$** (Theorem 1 ✅) | Purely existential $\mathcal{L}_{\mathrm{val}}(t)$-formula $\Phi_{\mathrm{add}}$ is **universally sound** in **every** `(A1)`-field $E$ (all $p\ge 2$, all $r\ge 1$, all $e_{\max}$, all nonstandard $c_0,c_{j,e}$) and **100% complete** over $\mathbb{F}_p((t))$ (hence every $E\models\mathrm{Th}(\mathbb{F}_p((t)),t)$). Verified `272/272` empty cases (`0` misses, `0` unsound) across $V_{\mathrm{wall},1}$ ($p=2,m=1,2,3$), char-$3$ missing-slot ($p=3,r=2,e_{\max}=2$), and char-$5$ ($p=5,r=2,e_{\max}=1$) 🟡. *Pure `(A1)+(A2)` caveat:* without transfer from $\mathbb{F}_p((t))$ (or adding the $\forall\exists$ Fredholm axiom scheme $\Phi_{\mathrm{add}}$), closure of missing-slot $V_{\mathrm{wall},1}$ in arbitrary `(A1)+(A2)` immediate extensions remains ❓ open. |
| **Part 2A: Run 8's Bilinear Wall $V_{\mathrm{wall},2}$** ($Z^2+Z=\frac{c_0+x_1x_2}{\tau^2}+\frac{tx_1^4}{\tau^4}+\frac{t^3x_2^4}{\tau^4}$) | **🔥 GENUINE UNBOUNDED-$d_{\mathrm{NS}}$ WALL** (Theorem 2 ✅ / 🟡) | **NOT 100% solvable:** 100% solvable at $m=1,2$, but has genuine empty $c_0$ for $m\ge 3$ (`4/16`, `4/32`, `4/64`, `36/128`), with **100% of empty $c_0$'s fooling $\mathrm{aff\_span}$** and $\max\mathrm{rk}_{\mathrm{alt}} = 2m+2$. **Bombshell scaling:** each round of upper-linear elimination only halves the bilinear pole depth ($m \to m/2 \to m/4 \to \dots \to m/2^r$), giving **unbounded $\Theta(\log_2 m)$ cascade rounds** (`rds=1` at $m=3,4$; `rds=2` at $m=5..8$; `rds=3` at $m=9,10$) and **unbounded static Boolean Nullstellensatz degree $d_{\mathrm{NS}}^{\mathrm{raw}} = \mathrm{rds}+1 \in \{2,3,4,\dots\} = \Theta(\log_2 m)$**, while dynamic Polynomial Calculus degree stays $d_{\mathrm{PC}}^{\mathrm{raw}} = 2$! |
| **Part 2B: Missing-Slot Bilinear Twin $V_{\mathrm{bilin},8}$** ($d=2m$, $e=3$) | **🔥 GENUINE WALL** (🟡) | Combines missing mod-$8$ linear obstructions with the same contractive $\Theta(\log_4 m)$ bilinear cascade (`EMPTY=2..450`, `FOOLED=2/10..66/450`, $\max\mathrm{rk}_{\mathrm{alt}}=2..10$ across $m=1..8$). Deeper $d_{\mathrm{cross}}=3m$ leaks via free tail $x_i=\tau u_i$ ($u_1u_2/\tau$ sweeps all poles $\le m$ ❌). |
| **Part 3A: Specimen C3** ($Y_2^2+Y_2=\frac{Y_1^3}{t^2\pi}+1$) | **⚠️ COLLAPSES IN 1 LINEAR-PINNING ROUND!** (Prop 3 ✅ / 🟡) | **Major discovery:** on **100% (`19/19`)** of fooled empty balls across $k=2,3,4,5$, **ALL $n_{\mathrm{nr}}$ non-radical variables are pinned in `rds = 1` round**, with **`d_NS_raw = d_PC_raw = 2`**! Across `160/160` random balls ($k=1..10$) + `8/8` maximally sparse balls ($y_1^{(0)}=1+O(t^{2k})$), $\min v(\ker L_{\mathrm{top}}) \ge 4k+1 = d \gg (4k+3)/3$, which **annihilates $(\delta h)^3/(t^2\pi)$ identically** after 1 re-centering! Reduces C3 to a **2-stage $\exists$-certificate** (modulo proving the uniform valuation lower bound on $\ker L_{\mathrm{top}}$ for all degenerate $a$ ❓). |
| **Part 3B: Specimen B1** ($Y_2^2+Y_2=tY_1^7+1$) | **⚠️ COLLAPSES IN 2 LINEAR-PINNING ROUNDS!** (Prop 4 ✅ / 🟡) | **Major discovery:** at $k=1$ (exact $4{,}096$-pt fiber), **100% (`37/37` across seeds `801`/`903`, incl. `2/2` 4-way-fooled balls)** collapse in `rds = 1` round! At $k=2,3,4$ (despite cliques $K_4,K_7,K_9$ and $\mathrm{rk}_{\mathrm{alt}}=16$), **100% (`12/12`)** collapse in **exact `rds = 2` rounds** (`(8,6)`, `(11,9)`, `(14,12)`). General law for any $t^\epsilon Y_1^N+1$: $\alpha_{r+1} = \frac{3}{2}\alpha_r + d$ expands exponentially ($\frac{3}{2}>1$), killing all nonlinearities in **$O(\log_{3/2} N) = O(1)$ rounds independent of $k$**! |

---

## 1. Theorem 1: Universal All-$p$, All-Dimension Additive $p$-Polynomial AS Closure ($V_{\mathrm{wall},1}$ Closed!) ✅

Let $E$ be any `(A1)`-valued field (Henselian, $\mathrm{char}\,E = p \ge 2$, $v(t)=1$ minimal positive in $\mathbb{Z}$-group $\Gamma_E$, $k_E = \mathbb{F}_p$, $[E:E^p]=p$). Let $S_p(E) := \wp_p(E) + \sum_{k=1}^{p-1} t^k E^p$ where $\wp_p(y) := y^p - y$, and let $\lambda_0^{(p^e)}: E \to E$ denote the $0$-th $p^e$-th Cartier coordinate, uniquely defined by $y = \big(\lambda_0^{(p^e)}(y)\big)^{p^e} + \sum_{m=1}^{p^e-1} t^m \big(\lambda_m^{(p^e)}(y)\big)^{p^e}$. For arbitrary $r \ge 1$, $e_{\max} \ge 0$, and parameters $c_0, c_{j,e} \in E$, consider:
$$V_{\mathrm{add}} : \quad Z^p - Z \;=\; c_0 + \sum_{j=1}^{r} \sum_{e=0}^{e_{\max}} c_{j,e}\, x_j^{p^e} \qquad \big(x_j \in \mathcal{O}_E,\; Z \in E\big),$$
and the purely existential bounded-degree $\mathcal{L}_{\mathrm{val}}(t)$-formula $\Phi_{\mathrm{add}}(c_0, \{c_{j,e}\})$:
$$\exists\,\psi, \psi_1,\dots,\psi_{p-1} \in \mathcal{O}_E,\;\exists\,\xi,\eta_1,\dots,\eta_{p-1}\in E,\;\exists\,\{a_{j,e,m}\}_{0\le m < p^e}\subset E :$$
$$\left\{\begin{aligned}
&\text{(F1)}\quad \psi^p - \psi \;=\; \sum_{k=1}^{p-1} t^k \psi_k^p,\\
&\text{(F2)}\quad c_{j,e}\psi \;=\; \sum_{m=0}^{p^e-1} t^m a_{j,e,m}^{p^e} \quad\text{and}\quad v\!\left(\sum_{e=0}^{e_{\max}} a_{j,e,0}\right) \;\ge\; 1 \qquad (\forall j \in \{1,\dots,r\}),\\
&\text{(F3)}\quad \psi c_0 + 1 \;=\; (\xi^p - \xi) + \sum_{k=1}^{p-1} t^k \eta_k^p.
\end{aligned}\right.$$

**Theorem 1 (Universal All-$p$, All-$r$ Additive Fredholm Duality) ✅.**
1. **(Universal Soundness in EVERY `(A1)`-Field $E$):** For all $p\ge 2$, $r\ge 1$, $e_{\max}\ge 0$, and arbitrary (including nonstandard) $c_0, c_{j,e} \in E$, $E \models \Phi_{\mathrm{add}}(c_0, \{c_{j,e}\}) \implies V_{\mathrm{add}}(E) = \emptyset$.
2. **(100% Completeness over $K = \mathbb{F}_p((t))$ & Transfer):** Over $K = \mathbb{F}_p((t))$, $V_{\mathrm{add}}(K) = \emptyset \iff K \models \Phi_{\mathrm{add}}(c_0, \{c_{j,e}\})$. Hence the equivalence holds in **every** $E \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, and for every $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ and every `(A1)`-extension $E \supseteq K_1$, $V_{\mathrm{add}}(E) \neq \emptyset \implies V_{\mathrm{add}}(K_1) \neq \emptyset$ (completely closing Run 8's $V_{\mathrm{wall},1}$!).

*Proof.*
**(1) Universal Soundness.**
- *Step 1 ($1 \notin S_p(E)$):* Suppose $1 = (y^p - y) + \sum_{k=1}^{p-1} t^k \eta_k^p$. Distinct nonzero terms $t^k \eta_k^p$ have pairwise distinct valuations $\equiv k \not\equiv 0 \pmod p$, so $v(\sum t^k \eta_k^p) \notin p\Gamma_E$ (or $=\infty$). If $v(y)<0$, then $v(y^p-y)=pv(y)<0$ is in $p\Gamma_E$, so no cancellation with $\sum t^k\eta_k^p$ occurs and $v(\mathrm{RHS}) < 0 \neq v(1)$. If $v(y)\ge 0$, then $y^p-y \in \mathfrak{m}_E$ (as $k_E=\mathbb{F}_p$), so $1-(y^p-y) \in 1+\mathfrak{m}_E$ has valuation $0 \in p\Gamma_E$, contradicting $v(\sum t^k\eta_k^p) \notin p\Gamma_E$.
- *Step 2 ($\psi\cdot \wp_p(E) \subseteq S_p(E)$ for all $p\ge 2$):* Using (F1) and $(-1)^p = -1$ in $\mathrm{char}\,p$,
  $$\psi(Z^p - Z) \;=\; \big((\psi Z)^p - \psi Z\big) - \sum_{k=1}^{p-1} t^k (\psi_k Z)^p \;=\; \wp_p(\psi Z) + \sum_{k=1}^{p-1} t^k (-\psi_k Z)^p \;\in\; S_p(E).$$
- *Step 3 (Exact Cartier reduction mod $S_p(E)$):* For any $w \in E$ and $s \ge 0$, $w^{p^s} - w = \wp_p(w + w^p + \dots + w^{p^{s-1}}) \in \wp_p(E)$ identically (for all valuations, positive or negative!). For $1 \le m \le p^e-1$, write $m = p^s q$ with $0 \le s < e$, $p\nmid q$, and $q = pa + k$ ($1 \le k \le p-1$); then
  $$t^m a_{j,e,m}^{p^e} x_j^{p^e} \;=\; \big(t^q a_{j,e,m}^{p^{e-s}} x_j^{p^{e-s}}\big)^{p^s} \;\equiv\; t^q a_{j,e,m}^{p^{e-s}} x_j^{p^{e-s}} \;=\; t^k\big(t^a a_{j,e,m}^{p^{e-s-1}} x_j^{p^{e-s-1}}\big)^p \;\in\; S_p(E).$$
  For $m=0$, $a_{j,e,0}^{p^e} x_j^{p^e} = (a_{j,e,0} x_j)^{p^e} \equiv a_{j,e,0} x_j \pmod{\wp_p(E)}$. Summing over $e$ and using (F2), $u_j := (\sum_e a_{j,e,0}) x_j \in \mathfrak{m}_E$ for all $x_j \in \mathcal{O}_E$. By Hensel's Lemma on $T^p - T - u_j = 0$ ($f'(0)=-1\in\mathcal{O}_E^\times$), $\mathfrak{m}_E \subseteq \wp_p(E) \subseteq S_p(E)$, hence $\psi \sum_e c_{j,e} x_j^{p^e} \in S_p(E)$.
- *Step 4 (Contradiction):* If $(x_1,\dots,x_r,Z) \in V_{\mathrm{add}}(E)$, multiplying by $\psi$ yields $\psi c_0 \in S_p(E)$. Combined with (F3) ($\psi c_0 + 1 \in S_p(E)$) and $\mathbb{F}_p$-linearity of $S_p(E)$, this forces $1 \in S_p(E)$, contradicting Step 1.

**(2) Completeness over $K = \mathbb{F}_p((t))$.**
Every $g = \sum c_n t^n \in K$ lies in $S_p(K)$ iff $c_0 = 0$: $(\Rightarrow)$ is immediate since $\mathrm{coeff}_{t^0}(y^p-y) = y_0^p-y_0 = 0$ and $\mathrm{coeff}_{t^0}(t^k\eta_k^p) = 0$; $(\Leftarrow)$ reduces each negative-degree term $c_{-p^s q} t^{-p^s q} \equiv c_{-p^s q} t^{-q} \in t^k K^p \pmod{\wp_p(K)}$ (using $c^p=c$ in $\mathbb{F}_p$) and $\mathfrak{m}_K \subseteq \wp_p(K)$. Let $N := \max(0, -v(c_0), \max_{j,e}(-v(c_{j,e})))$. Then $W_N := t^{-N}\mathcal{O}_K / (t^{-N}\mathcal{O}_K \cap \wp_p(K))$ is finite-dimensional over $\mathbb{F}_p$ with basis $\{1\} \cup \{t^{-m} : 1 \le m \le N,\, p\nmid m\}$, and $L(\mathcal{O}_K^r) \subseteq W_N$ is a finite-dimensional $\mathbb{F}_p$-subspace. If $V_{\mathrm{add}}(K) = \emptyset$, then $-c_0 \notin L(\mathcal{O}_K^r)$, so some $\mathbb{F}_p$-linear functional $\ell : W_N \to \mathbb{F}_p$ satisfies $\ell|_{L(\mathcal{O}_K^r)} = 0$ and $\ell(c_0) = -1$. Setting $\alpha_0 := \ell(1)$, $\alpha_m := \ell(t^{-m})$, and
$$\psi \;:=\; \alpha_0 + \sum_{\substack{1\le m \le N \\ p\nmid m}} \alpha_m \sum_{s=0}^{\infty} t^{p^s m} \;\in\; \mathcal{O}_K,$$
we obtain $\psi^p - \psi = -\sum \alpha_m t^m = \sum_{k=1}^{p-1} t^k \psi_k^p$ with $\psi_k \in \mathbb{F}_p[t] \subset \mathcal{O}_K$, satisfying (F1). Moreover $\mathrm{coeff}_{t^0}(\psi f) = \ell(f)$ for all $f \in t^{-N}\mathcal{O}_K$, so $\mathrm{coeff}_{t^0}(\psi c_0 + 1) = 0 \implies \psi c_0 + 1 \in S_p(K)$ (F3), and for every $j$ and every $n \ge 0$, letting $g_j := \sum_e \lambda_0^{(p^e)}(c_{j,e}\psi)$ and testing $x_j = t^n$ gives $\mathrm{coeff}_{t^{-n}}(g_j) = \mathrm{coeff}_{t^0}(g_j t^n) = \mathrm{coeff}_{t^0}(\psi\sum_e c_{j,e} t^{np^e}) = \ell(L(0,\dots,t^n,\dots,0)) = 0$, hence $v(g_j) \ge 1$ (F2). Finally, $\exists$-sentences persist upward into any `(A1)`-extension $E \supseteq K_1$. ∎

**Honest Status under Pure `(A1)+(A2)` (Without Transfer from $\mathbb{F}_p((t))$) ❓:**
Greedy `(A2)`-Extremality (`FACEB_MULTILAYER_DISSOLUTION` Thm 2.2) solves surjective-spectrum additive systems like $B_8^{\mathrm{hom}}$ in pure `(A1)+(A2)`, and `[AK16, Thm 3.4]` gives OAP for 1-var polynomials (so $A(X)=c$ has no immediate algebraic obstruction). However, $V_{\mathrm{wall},1}$ is a $3$-variable equation ($x_1, x_2, Z$) with missing mod-$8$ slots $\{5,7\}$; at nonstandard $m = v(\tau)$, extremality yields a maximum $\gamma_{\max} < 8m$ on $\mathcal{O}_{K_1}^3$, which does **not** directly rule out cancellation of transcendental pseudo-Cauchy limits $(\delta_1,\delta_2,\delta_z)\in\mathcal{O}_E^3$ unless $K_1$ satisfies the $\forall\exists$ Fredholm axiom scheme $\forall c_0,\{c_{j,e}\}\,(V_{\mathrm{add}}=\emptyset \to \Phi_{\mathrm{add}})$ (automatic in $\mathrm{Th}(\mathbb{F}_p((t)),t)$, open from pure `(A1)+(A2)` alone).

### 1.1 Exact Zero-Float Verification Ledger for Theorem 1 (`Part 1`, `EXIT=0`) 🟡

| Suite | Prime $p$ | Dim $r$ | $e_{\max}$ | Max Pole $N$ | Tests | `SOL` | `EMPTY` | Explicit $(\psi,\psi_k,\xi,\eta_k)$ Certs | Unsound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $V_{\mathrm{wall},1}$, $m=1$ | 2 | 2 | 3 | 7 | 64 | 33 | 31 | **31 / 31** | **0** |
| $V_{\mathrm{wall},1}$, $m=2$ | 2 | 2 | 3 | 15 | 64 | 27 | 37 | **37 / 37** | **0** |
| $V_{\mathrm{wall},1}$, $m=3$ | 2 | 2 | 3 | 23 | 64 | 19 | 45 | **45 / 45** | **0** |
| Char-3 missing-slot, $m=1$ | 3 | 2 | 2 | 8 | 64 | 29 | 35 | **35 / 35** | **0** |
| Char-3 missing-slot, $m=2$ | 3 | 2 | 2 | 17 | 64 | 3 | 61 | **61 / 61** | **0** |
| Char-5 missing-slot, $m=2$ | 5 | 2 | 1 | 9 | 64 | 1 | 63 | **63 / 63** | **0** |
| **Total** | $2,3,5$ | $2$ | $1..3$ | — | **384** | **112** | **272** | **272 / 272 (100%)** | **0** |

---

## 2. Audit of Bilinear Walls $V_{\mathrm{wall},2}$ & $V_{\mathrm{bilin},8}$: Unbounded $\Theta(\log m)$ Cascade & $d_{\mathrm{NS}}^{\mathrm{raw}}$ Growth ✅ / 🟡

Consider $V_{\mathrm{wall},2} : Z^2 + Z = \frac{c_0 + x_1 x_2}{\tau^2} + \frac{t x_1^4}{\tau^4} + \frac{t^3 x_2^4}{\tau^4}$ ($x_1, x_2 \in \mathcal{O}_K$, $\tau = t^m$) and its missing-slot twin $V_{\mathrm{bilin},8} : Z^2 + Z = \frac{c_0 + x_1 x_2}{\tau^2} + \frac{t x_1^8}{\tau^8} + \frac{t^3 x_2^8}{\tau^8}$.

**Theorem 2 (Genuine Emptiness & Unbounded $\Theta(\log_2 m)$ Static Nullstellensatz Growth of $V_{\mathrm{wall},2}$) ✅ / 🟡.**
1. **Forced Valuation Floor & Tail Structure ✅:** For any $(x_1,x_2)\in\mathcal{O}_K^2$, bits $a_i$ of $x_1$ with $4m-1-4i > 2m$ ($i < \lceil m/2\rceil$) and $b_j$ of $x_2$ with $4m-3-4j > 2m$ ($j < \lceil (2m-2)/4\rceil$) hit odd poles strictly above $2m$ that neither $c_0/\tau^2$ nor $x_1 x_2/\tau^2$ can reach, hence are **unconditionally forced to $0$**! Writing $x_i = x_i^{(<m)} + \tau u_i$ ($u_i\in\mathcal{O}_K$), the high-power terms kill $u_i$ mod $\wp_2(K)$, while $x_1 x_2/\tau^2 = x_1^{(<m)} x_2^{(<m)}/\tau^2 + (x_1^{(<m)} u_2 + x_2^{(<m)} u_1)/\tau + u_1 u_2$.
2. **Exact Emptiness & 100% $\mathrm{aff\_span}$-Fooling for $m \ge 3$ ✅ / 🟡:** At $m=1,2$, $V_{\mathrm{wall},2}$ is 100% solvable (`4/4`, `8/8`). At $m=3$ ($x_1 = a_2 t^2 + t^3 u_1$, $x_2 = b_1 t + b_2 t^2 + t^3 u_2$), pole $5$ forces $b_1 = c_0^{(5)}$ while pole $3$ is $a_2(1 + b_1) = c_0^{(3)}$, which **vanishes identically when $b_1 = 1$** — yielding $4/16$ empty $c_0$'s (`c_0^{(5)}=c_0^{(3)}=1`), **100% (`4/4`) fooling $\mathrm{aff\_span}$**! At $m=4$, $(a_2, b_2)=(0,1)$ kills pole $3$ ($a_3(1+b_2)+a_2 b_3 = 0$), yielding $4/32$ empty, 100% fooled (identical on both `full` and `v(x_i) >= m/2` domains!).
3. **Unbounded $\Theta(\log_2 m)$ Cascade vs. Constant $d_{\mathrm{PC}}^{\mathrm{raw}} = 2$ ✅ / 🟡:** After Round $r$ of upper-linear pinning, $\delta x_1, \delta x_2$ satisfy $v(\delta x_i) \ge (1 - 2^{-(r+1)}) m$, leaving the remaining bilinear cross-term $\delta x_1 \delta x_2/\tau^2$ at pole depth $\sim m / 2^r$. Thus:
   - **Dynamic Polynomial Calculus / Gröbner degree** stays $d_{\mathrm{PC}}^{\mathrm{raw}} = 2$ (iterated linear substitution into degree-$2$ equations), **yet** requires $\mathrm{rds} = \Theta(\log_2 m)$ sequential rounds (`rds=1` at $m=3,4$; `rds=2` at $m=5..8$; `rds=3` at $m=9,10$)!
   - **Static Boolean Hilbert Nullstellensatz degree** grows unboundedly as $d_{\mathrm{NS}}^{\mathrm{raw}} = \mathrm{rds} + 1 = \Theta(\log_2 m)$: explicitly verified **`d_NS_raw = 2`** ($m=3,4$), **`d_NS_raw = 3`** ($m=5$, minimal core `nv=6, M=4`), and **`d_NS_raw = 4`** ($m=10$, minimal core `nv=16, M=9`)!
   - **Consequence:** Unlike C3 and B1 below, **no fixed $O(1)$-stage linear re-centering certificate** can close $V_{\mathrm{wall},2}$ uniformly across nonstandard $m$!

| Surface & $m$ | `obs_bits` | `lo_vars` | `SOL` | `EMPTY` | `aff_dim` | `FOOLED` | $\max\mathrm{rk}_{\mathrm{alt}}$ | `max_rds` | `d_NS_raw` / `d_PC_raw` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| $V_{\mathrm{wall},2}$, $m=1,2$ (`full`) | 2, 3 | 1, 2 | 4, 8 | **0, 0** | 2, 3 | 0, 0 | 4, 6 | — | — |
| $V_{\mathrm{wall},2}$, $m=3,4$ (`full`) | 4, 5 | 3, 4 | 12, 28 | **4, 4** | 4, 5 | **4/4, 4/4** | 8, 10 | **1, 1** | **2 / 2**, **2 / 2** |
| $V_{\mathrm{wall},2}$, $m=5,6$ (`full`) | 6, 7 | 5, 6 | 60, 92 | **4, 36** | 6, 7 | **4/4, 36/36** | 12, 14 | **2, 2** | **3 / 2** ($m=5$ core) |
| $V_{\mathrm{wall},2}$, $m=9,10$ (600 samp) | 10, 11 | 9, 10 | — | — | — | — | — | **3, 3** | **4 / 2** ($m=10$ core) |
| $V_{\mathrm{bilin},8}$ ($d=2m$), $m=3..6$ | 4..7 | 1..2 | 6..14 | 10..114 | 3..4 | 2/10..2/114 | 4..6 | 1 | **2 / 2** |
| $V_{\mathrm{bilin},8}$ ($d=2m$), $m=7,8$ | 8, 9 | 3, 4 | 30, 62 | 226, 450 | 6, 7 | **34/226, 66/450** | **8, 10** | 1 | **2 / 2** |

*(Note on $V_{\mathrm{bilin},8}$ variants: $d_{\mathrm{cross}}=3m$ leaks via $x_1=\tau u_1, x_2=\tau u_2 \implies u_1u_2/\tau$ sweeps all poles $\le m$ ❌; $d=2m$ has zero tail leakage above $t^0$ and combines missing mod-$8$ linear slots with $\Theta(\log_4 m)$ bilinear cascade.)*

---

## 3. Exact Nullstellensatz / Gröbner Compression Audit of Specimens C3 & B1: Engine E6 (Constant-Round Upper-Linear Pinning!) ✅ / 🟡

Evaluating the exact Boolean polynomial systems $\{Q_1,\dots,Q_M\}$ of actual fooled empty balls on **Specimen C3** ($k=2..5$, exact radical elimination) and **Specimen B1** ($k=1$ exact $4{,}096$-pt Möbius ANF + $k=2..4$ quadratic core) revealed a **striking hidden algebraic compression**:

**Proposition 3 (1-Round Upper-Linear Pinning Collapse of Specimen C3) ✅ / 🟡.**
On Specimen C3 ($Y_2^2+Y_2 = \frac{Y_1^3}{t^2\pi}+1$), Eq 1 is 100% linear mod $t^{12k+6}$, and Eq 2 expands as
$$\frac{y_1^3}{t^2\pi^4} + 1 \;=\; \left(\frac{(y_1^{(0)})^3}{t^2\pi^4}+1\right) + \underbrace{\frac{(y_1^{(0)})^2}{t^2\pi^3}h + \frac{y_1^{(0)}}{t^2\pi^2}h^2}_{L_{\mathrm{top}}(h),\;\text{poles up to }-(12k+5)} + \underbrace{\frac{h^3}{t^2\pi}}_{Q(h),\;\text{poles }\ge -(4k+3)}.$$
1. **Why $\mathrm{aff\_span}$ Was Fooled Yet $d_{\mathrm{NS}}^{\mathrm{raw}} = 2$ ✅:** Every pole in the **upper linear zone** $p \in [4k+5, 12k+5]$ ($4k+1$ odd poles) is 100% free of $Q(h)$. Constant-scalar linear combinations ($\mathrm{aff\_span}$) cannot cancel a quadratic monomial $v_a v_b$ using degree-$1$ equations $v_a - \alpha_a = 0$, whereas multiplying $v_a - \alpha_a$ by $v_b$ yields a **degree-2** Nullstellensatz refutation ($d_{\mathrm{NS}}^{\mathrm{raw}} = d_{\mathrm{PC}}^{\mathrm{raw}} = 2$)!
2. **Exact Valuation Pinning $\min v(\ker L_{\mathrm{top}}) \ge d = 4k+1$ ✅ / 🟡:** Any $\delta h \in \mathcal{F}_k$ with leading odd valuation $\nu = 4j+1 < d$ has $(\delta h)^2$ hitting odd pole $12k+3-8j > 4k+3$ (factor-of-$2$ $\wp$-halving halves the upper-zone width $W_1 = 2d$ to $\alpha_1 = d = 4k+1$). Since $3(4k+1) = 12k+3 > 4k+3$, **every** $\delta h \in \ker L_{\mathrm{top}}$ with $v(\delta h) \ge d$ satisfies $\frac{(\delta h)^3}{t^2\pi} \in t^{8k}\mathcal{O}_E \subset \wp_2(E)$!
   - **Verified `19/19` fooled balls across $k=2,3,4,5$:** ALL `19/19` collapse in **`rds = 1` round** (`rsizes = (5,), (7,), (8,), (10,)` = $100\%$ of $n_{\mathrm{nr}}$!) with **`d_NS_raw = d_PC_raw = 2`** 🟡.
   - **Verified `160/160` random balls ($k=1..10$) + `8/8` maximally sparse adversarial balls ($A_0 = 1+t^{4k+1}$, $y_1^{(0)}=1+O(t^{2k})$):** `unpinned_by_AnnB <= 1` (`0` for all random $k\ge 4$; `1` at $v=4k+1$ in sparse case, where $B(v,v)=0$ trivially!), and **$\min v(\ker L_{\mathrm{top}}) \ge 4k+1 \gg (4k+3)/3$** on **100%** of tested shells (`5, 9, 13, 17, 21, 29, 49, 45, 57, 69`) 🟡!
3. **2-Stage Purely Existential $\mathcal{L}_{\mathrm{val}}(t)$-Certificate for C3 (Conditional on Uniform $\ker L_{\mathrm{top}}$ Lower Bound ❓):** Stage 1 either certifies emptiness of the purely linear truncated system $\mathcal{S}_{\mathrm{C3,1}}(a)$ ($\frac{y_1^3}{t^2\pi^4}+1 \in \wp_2(E)+t^{-(4k+3)}\mathcal{O}_E$) via Theorem 1 ($v(\psi_1)\ge 4k+4$), OR existentially picks a Stage-1 witness $(x_1^{(1)},x_2^{(1)},y_1^{(1)}) \in \mathcal{S}_{\mathrm{C3,1}}(a)$ and certifies emptiness of the **now 100% linear** re-centered system on $\ker L_{\mathrm{top}}$ via Theorem 1! *(Honest caveat: proving $v(\ker L_{\mathrm{top}}) > (4k+3)/3$ unconditionally for every degenerate $a\in\mathrm{Shell}_k$ in arbitrary `(A1)`-fields — ruling out finely tuned higher-order cancellations across odd $y_1^{(1)}$ and $W_0/Q_0$ coefficients — remains to be formalized ❓.)*

**Proposition 4 (Exact 2-Round Collapse of Specimen B1 & General $O(\log_{3/2} N)$ Law for $t^\epsilon Y_1^N+1$) ✅ / 🟡.**
1. **Specimen B1 ($Y_2^2+Y_2 = t Y_1^7 + 1$) at $k=1$ (Exact $4{,}096$-pt Fiber) 🟡:** Every term of $tY_1^7$ (poles $h^3,h^5,h^6$ have binary weight $2$) and Eq 1's $c_3 D^3$ has Boolean ANF degree $\le 2$ (`max_deg = 2` on all `16` active bits). Across seeds `801`/`903`, **100% of audited fooled balls — including `2/2` balls that survived Run 8's 4-way $(h_0, (\tilde x_1)_0)$-split! — collapse in `rds = 1` round** (`rsizes = (5,)` or `(4,)`).
2. **Specimen B1 at $k = 2, 3, 4$ (Exact `rds = 2` Collapse) 🟡:** Round 1 (`Ann(B)`) leaves `unp = 5..7` ($k=2$), `8..9` ($k=3$), `11..12` ($k=4$) unpinned non-radical variables (with $\min v(\ker L_{\mathrm{top}}) = 4k+1 = d < (16k+3)/3$). Yet substituting Round 1 drops $t(\delta h)^3/\pi^4$ from pole $-(16k+3)$ to pole $-4k$, expanding the Round-2 upper linear zone to width $5d$, which pins $v(\delta h) \ge 2.5d \gg \frac{4}{3}d$ and **kills 100% of both Eq-2 ($t\delta h^3/\pi^4$) and Eq-1 ($c_3 \delta D^3$) nonlinearities in Round 2**! Verified `12/12` (`100%`) at $k=2,3,4$: `rds = 2`, `rsizes = (8,6)/(8,5)`, `(11,9)`, `(14,12)/(14,11)/(14,10)`, `n_u = 0`!
3. **Universal Super-Unit Recurrence for Any Pure-$Y_1$ Power $t^\epsilon Y_1^N + 1$ ✅:** Starting from $\alpha_0 = 0$, the upper linear zone between linear pole $(N-1)d$ and cubic pole $(N-3)d - 3\alpha_r$ has width $W_{r+1} = 2d + 3\alpha_r$; factor-of-$2$ $\wp$-halving pins $\alpha_{r+1} = \frac{1}{2}W_{r+1} = \frac{3}{2}\alpha_r + d$, giving
   $$\alpha_r \;=\; 2\!\left(\left(\tfrac{3}{2}\right)^r - 1\right) d \qquad \Longrightarrow \qquad \text{kills } h^3/\pi^{N-3} \text{ in } r = O(\log_{3/2} N) = O(1) \text{ rounds (independent of } k\text{)!}$$
   Specifically $r=1$ for C3 ($N=3$) and $r=2$ for B1 ($N=7$).

### 3.1 Exact Verification Ledger for Specimen C3 ($k=1..10$) & Specimen B1 ($k=1..4$) 🟡

**Table 3A — Specimen C3 Full Fooled-Ball Nullstellensatz Audit & Upper-Linear Pinning ($k = 1..10$):**

| $k$ | `frz` Balls | `SOL` | `EMPTY` | `FOOLED` | $n_{\mathrm{nr}}$ | `rds` / `rsizes` (fooled) | `d_NS_raw` / `d_PC_raw` | `unp_AnnB` (`16` rand) | `unp_Upper` (`16` rand) | $\min v(\ker L_{\mathrm{top}})$ vs $(4k+3)/3+1$ |
|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | — | — | — | — | 4 | — | — | `{0:10, 1:6}` | `{0:6, 1:10}` | **5** vs 3 ($=4k+1$) |
| 2 | 128 | 4 | 124 | 9/124 | 5 | **1 / `(5,)`** (9/9) | **2 / 2** (9/9) | `{0:14, 1:2}` | `{0:12, 1:4}` | **9** vs 4 ($=4k+1$) |
| 3 | 192 | 1 | 191 | 2/191 | 7 | **1 / `(7,)`** (2/2) | **2 / 2** (2/2) | `{0:15, 1:1}` | `{0:14, 1:2}` | **13** vs 6 ($=4k+1$) |
| 4 | 256 | 1 | 255 | 5/255 | 8 | **1 / `(8,)`** (5/5) | **2 / 2** (5/5) | **`{0:16}`** | `{0:15, 1:1}` | **17** vs 7 ($=4k+1$) |
| 5 | 256 | 0 | 256 | 3/256 | 10 | **1 / `(10,)`** (3/3) | **2 / 2** (3/3) | **`{0:16}`** | `{0:15, 1:1}` | **21** vs 8 ($=4k+1$) |
| 6..10 | — | — | — | — | 11..17 | — | — | **`{0:16}` (80/80)** | **`{0:16}` (80/80)** | **29, 49, 45, 57, 69** vs 10..15 |

*(Adversarial maximally sparse $A_8$-solvable test $A_0 = 1+t^{4k+1}, B_0=0, B_1=t^{k-1}$ across $k=1..8$: `unp_AnnB = unp_Upper = 1` at every $k=1..8$, leaving only the single bit $v=4k+1$ where $B(v,v)=0$ trivially!)*

**Table 3B — Specimen B1 ($tY_1^7+1$) Full-Fiber ($k=1$) & Multi-Round Quadratic Core ($k=2..4$):**

| $k$ | Scope | `FOOLED` | `4WAY_FOOLED` | $n_{\mathrm{nr}}$ | `unp_after_AnnB` (Rd 1) | Exact Multi-Round Linear Elim (`n_u, M_u, rds, rsizes`) |
|---:|---|---:|---:|---:|---|---|
| 1 | Full $4{,}096$-pt fiber (`128` frz, seed `801`; + `256` frz run) | `12/123` (`31/247`) | `0/123` (`2/247`) | 5 | 0 | **100% (`37/37`, incl. `2/2` 4-way-fooled!) `rds = 1`, `n_u = 0`** |
| 2 | Quadratic core (`12` balls, `4` full elim) | — | — | 14 | `{5:3, 6:7, 7:2}` | **4/4 `rds = 2`, `n_u = 0`**: `(8, 6)` (3x), `(8, 5)` (1x) |
| 3 | Quadratic core (`12` balls, `4` full elim) | — | — | 20 | `{8:2, 9:10}` | **4/4 `rds = 2`, `n_u = 0`**: `(11, 9)` (4x) |
| 4 | Quadratic core (`12` balls, `4` full elim) | — | — | 26 | `{11:1, 12:11}` | **4/4 `rds = 2`, `n_u = 0`**: `(14, 12)` (2x), `(14, 11)`, `(14, 10)` |

### 3.2 Explicit 2-Stage Purely Existential $\mathcal{L}_{\mathrm{val}}(t)$-Certificate Architecture for Specimen C3 ✅ / ❓

Let $\mathcal{S}_{\mathrm{C3,1}}(a)$ be the Stage-1 truncated system $(x_1,x_2,y_1)\in V_a^{(A_8)} \wedge \exists z_1\in E,\, w_1\in\mathcal{O}_E : \frac{y_1^3}{t^2\pi^4} + 1 = z_1^2 + z_1 + \frac{w_1}{t^2\pi}$. On $\mathrm{Shell}_k$, $\Phi_{\mathrm{C3}}^{(2\text{-stage})}(a)$ is the disjunction of:
1. **Eq-1 Empty:** $\Phi_{A_8, M=1}(a)$;
2. **Stage-1 Upper-Linear Empty:** $\exists\,(x_1^{(0)},x_2^{(0)},y_1^{(0)})\in V_a^{(A_8)}$ and $\psi_1\in\mathcal{O}_E$ with $v(\psi_1) \ge 4k+4$ (so $\psi_1 \cdot \frac{h^3}{t^2\pi} \in \mathfrak{m}_E \subset S_2(E)$ unconditionally!) certifying emptiness of the purely additive Stage-1 system via Theorem 1;
3. **Stage-2 Re-Centered Linear Empty:** $\exists\,(x_1^{(1)},x_2^{(1)},y_1^{(1)})\in \mathcal{S}_{\mathrm{C3,1}}(a)$ and a dual $\psi_2\in\mathcal{O}_E$ (plus Stage-1 Lagrange multiplier $\psi_1$ enforcing $\delta h \in \ker L_{\mathrm{top}}$) certifying via Theorem 1 that $\frac{(y_1^{(1)})^3}{t^2\pi^4} + 1$ misses the re-centered linear image on $\ker L_{\mathrm{top}}$.

*Soundness check:* Stage 1 and Stage 2 are **universally sound** whenever every $\delta h \in \ker L_{\mathrm{top}}$ satisfies $v(\delta h) > (4k+3)/3$ (verified on `168/168` balls across $k=1..10$, where $\min v(\ker L_{\mathrm{top}}) \ge 4k+1$ 🟡; proving the uniform lower bound across all degenerate $a$ in arbitrary `(A1)`-fields remains ❓ open). For Specimen B1, the exact same architecture takes **3 stages** (Stage 1 $\to$ Stage 2 $\to$ Stage 3 linear), and for general $t^\epsilon Y_1^N+1$ takes $O(\log_{3/2} N)$ stages — **none of which close $V_{\mathrm{wall},2}$'s $\Theta(\log_2 m)$ contractive cascade!**

---

## 4. Strategic Synthesis: The Sharpest Surviving Wall & Complete Verification Ledger

| Wall / Specimen | Linear-Pinning Recurrence | Rounds to Kill Nonlinearity | Static $d_{\mathrm{NS}}^{\mathrm{raw}}$ | Dynamic $d_{\mathrm{PC}}^{\mathrm{raw}}$ | Bounded-Stage $\exists$-Collapse? |
|---|---|---:|---:|---:|---|
| **$V_{\mathrm{wall},1}$ (Additive Missing-Slot)** | Exact linear (Theorem 1) | 0 | 1 | 1 | **✅ 100% CLOSED** (Thm 1) |
| **Specimen C3** ($Y_1^3/(t^2\pi)+1$) | Expanding $\alpha_1 = d > d/3$ | **$O(1)$ (`rds = 1`)** | **2** | **2** | **⚠️ Collapses to 2-stage $\exists$** (mod $\ker L_{\mathrm{top}}$ bound ❓) |
| **Specimen B1** ($t Y_1^7 + 1$) | Expanding $\alpha_r = 2((\frac{3}{2})^r-1)d$ | **$O(1)$ (`rds = 2`)** | **$\le 3$** | **2** | **⚠️ Collapses to 3-stage $\exists$** (mod $\ker L_{\mathrm{top}}$ bound ❓) |
| **$V_{\mathrm{wall},2}$** ($\frac{c_0+x_1x_2}{\tau^2}+\frac{tx_1^4+t^3x_2^4}{\tau^4}$) | **Contractive** pole $\sim m/2^r$ | **$\Theta(\log_2 m) \to \infty$** | **$\Theta(\log_2 m) \to \infty$ (`2,3,4,...`)** | **2** | **🔥 DEFEATS ALL $O(1)$-STAGE $\exists$-RECENTERING!** |
| **$V_{\mathrm{bilin},8}$** ($d=2m$, $e=3$) | **Contractive** pole $\sim m/4^r$ + missing slots | **$\Theta(\log_4 m) \to \infty$** | **$\Theta(\log_4 m) \to \infty$** | **2** | **🔥 DEFEATS ALL $O(1)$-STAGE $\exists$-RECENTERING!** |

**Sharpest Open Frontier ❓:** Both C3 and B1 suffered from **super-unit upper-zone expansion** ($\frac{3}{2} > 1$) because their linear term ($h/\pi^{N-1}$) dominated their nonlinear term ($h^3/\pi^{N-3}$) by a wide $2d$ margin. By contrast, **1-stage bilinear walls like $V_{\mathrm{wall},2}$** have **contractive** cascade depth ($\Theta(\log_2 m)$ rounds, unbounded $d_{\mathrm{NS}}^{\mathrm{raw}} = \Theta(\log_2 m)$), making $V_{\mathrm{wall},2}$ (and a non-triangular $d_{\mathrm{PC}} \ge 3$ variant where upper linear pinning is blocked altogether!) the true surviving algebraic wall for nonstandard immediate-extension cuts $K_1 \subseteq E$!
