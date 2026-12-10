# Swarm Run 28: Settlement of `(Q2b)` — Defectlessness (`(A3)`) of $M := K_1(\chi(\Gamma_{E_1}))^{\mathrm{alg}} \cap E_1$

**Verification script:** [`scripts/q2b_m_defectlessness_audit.py`](scripts/q2b_m_defectlessness_audit.py) (138 lines, exact `int`/`Fraction`, `python3 -u -W error`: Suites 1–4 PASS).
**Status Legend:** ✅ proved · 🟡 exact finite verification / cited theorem · ❌ disproved · ❓ open.

---

## Executive Verdict Across All Three Regimes

| Regime | Statement | Status |
|---|---|---|
| **1. Degree-$p$ Artin–Schreier** | $M = K_1(s)^{\mathrm{alg}} \cap H$ ($K_1 = \mathbb{F}_p((t))$, $H = K_1((s^{\mathbb{Q}}))$) has **zero** degree-$p$ AS defect | **✅ PROVED** (Thm. 1) |
| **2a. Full `(A3)` (all $d \ge 1$)** | $M = K_1(s)^{\mathrm{alg}} \cap H$ is **100% defectless (`(A3)`)** for all finite extensions | **✅ PROVED** (Thm. 2) |
| **2b(i). Arbitrary-rank Hahn / Rank-1 convex** | $M = K_1(s^\Delta)^{\mathrm{alg}} \cap K_1((s^\Delta)) \models \text{(A3)}$ for **any** defectless `(A1)`-field $K_1$ and **any** divisible $\Delta$ (finite or infinite rank!); also any defectless `(A1)` $E_1 \supseteq K_1$ with $\Gamma_{K_1}$ convex, $\operatorname{rk}(\Gamma_{E_1}/\Gamma_{K_1})=1$, $k_{(E_1,w)}=K_1$ | **✅ PROVED** (Thm. 3) |
| **2b(ii). General non-convex / non-Hahn $K_1 \subseteq E_1$** | $\Gamma_{K_1}$ non-convex in $\Gamma_{E_1}$ (e.g. irrational cut inside nonstandard $\Gamma_{K_1}$) or non-Hahn $E_1$ with $\operatorname{rk}(\Gamma_{E_1}/\Gamma_{K_1}) \ge 2$ and $k_{(E_1,w)} \supsetneq k_{(M,w)}$ | **❓ OPEN** (§4) |

---

## §1. Regime 1 — Universal Cartier-Peeling Theorem (`Theorem 1` ✅)

**Theorem 1 ✅.** *Let $(E, v)$ be a Henselian defectless valued field of char $p$ with a coarsening $w: E^\times \twoheadrightarrow \Delta \hookrightarrow \mathbb{R}$ ($p$-divisible Archimedean rank $1$) and $v = w \circ \bar{v}$, whose residue field $(K_E, \bar{v})$ is defectless. Let $M \subseteq E$ be a Henselian subfield such that:*
1. *$M$ is relatively Artin–Schreier closed in $E$ ($y \in E,\; \wp_p(y) \in M \implies y \in M$),*
2. *$k_{(M, w)} = K_E$ (equal $w$-residue fields), and*
3. *$\exists \pi \in M$ with $w(\pi) = 0$ and $v(\pi) \notin p\Gamma_M$ such that $M = \bigoplus_{j=0}^{p-1} \pi^j M^p$ and $E = \bigoplus_{j=0}^{p-1} \pi^j E^p$.*

*Then $(M, v)$ has **NO** degree-$p$ Artin–Schreier defect extensions.*

**Proof (airtight, no Hahn-split assumption needed!).**
Let $\lambda_j: E \to E$ ($0 \le j < p$) be the Cartier coordinates $x = \sum_{j=0}^{p-1} \pi^j \lambda_j(x)^p$, restricting to $\lambda_j(M) \subseteq M$.
1. **Universal $w$-contraction ✅:** Since $v(\pi^j \lambda_j(x)^p) = j v(\pi) + p v(\lambda_j(x))$ lie in pairwise distinct cosets mod $p\Gamma_E$, there is zero leading-term cancellation: $v(x) = \min_j v(\pi^j \lambda_j(x)^p)$. Projecting along $v \mapsto w$ (with $w(\pi)=0$) gives $w(x) = \min_j p\, w(\lambda_j(x))$, hence **$w(\lambda_j(x)) \ge \frac{1}{p} w(x)$ for all $x \in E, 0 \le j < p$**.
2. **Telescoping peeling in $M$ ✅ (🟡 Suite 1):** Given $a \in M$ (if $w(a) \ge 0$, jump straight to Case B with $y^* = 0$), set $x_0 := a$ and inductively $x_{k+1} := \lambda_0(x_k) \in M$, $b_k := \sum_{j=1}^{p-1} \pi^j \lambda_j(x_k)^p \in M$. Since $x_k = \wp_p(x_{k+1}) + x_{k+1} + b_k$, summing $0 \le k < K$ with $y_K := \sum_{k=1}^K x_k \in M$ and $B_K := \sum_{k=0}^{K-1} b_k \in \bigoplus_{j=1}^{p-1} \pi^j M^p$ gives the exact identity
   $$a^{(K)} \;:=\; a - \wp_p(y_K) \;=\; x_K + B_K \;\in\; M, \qquad w(x_k) \ge p^{-k} w(a) \nearrow 0, \quad w(b_k) \ge p^{-k} w(a) \nearrow 0.$$
3. **Case A ($\exists q_0 < 0$ with $w(B_k) \le q_0$ for infinitely many $k$) ✅ (🟡 Suites 1–2):**
   By Archimedeanity of $\Delta \hookrightarrow \mathbb{R}$, choose $K \ge 1$ with $p^{-K} w(a) > q_0$. For all $m \ge K$, $w(b_m) \ge p^{-m} w(a) > q_0$, so $w(B_k - B_K) > q_0$ for all $k \ge K$; thus $w(B_K) \le q_0 < p^{-K} w(a) \le w(x_K)$. Hence $v(a^{(K)}) = v(B_K) < 0$. Because $B_K \in \bigoplus_{j=1}^{p-1} \pi^j M^p$, its nonzero summands have distinct $v$-valuations $\equiv j v(\pi) \not\equiv 0 \pmod{p\Gamma_M}$, forcing $v(a^{(K)}) \notin p\Gamma_M$. Thus $Z_K := Z - y_K$ satisfies $p\,v(Z_K) = v(a^{(K)}) \notin p\Gamma_M$, giving $e(M(Z)/M) = p$ (**zero defect**).
4. **Case B ($\liminf_{k \to \infty} w(B_k) \ge 0$) ✅:**
   Then $\liminf_{k \to \infty} w(a - \wp_p(y_k)) = \liminf_{k \to \infty} w(x_k + B_k) \ge 0$.
   - *Existence of $y^* \in E$ with $w(a - \wp_p(y^*)) \ge 0$:* If $w(a - \wp_p(y_k)) \ge 0$ for some $k$, take $y^* = y_k \in M$. Otherwise pass to a subsequence with $w(a - \wp_p(y_k)) < 0$ strictly increasing to $0$. For a root $Z$ of $Z^p - Z = a$, $\gamma_k := w(Z - y_k) = \frac{1}{p} w(a - \wp_p(y_k)) \nearrow 0$, so $\{y_k\}$ is a pseudo-Cauchy sequence in $(E, w)$ with pseudo-limit $Z$. Since $(E, w)$ is defectless (or maximally complete when $E$ is a finite extension of a Hahn field), Kaplansky's Theorem (1942 🟡) excludes algebraic pseudo-Cauchy sequences without pseudo-limits of degree $\le p$ (any minimal-degree algebraic pseudo-limit generates a proper finite immediate extension of $(E, w)$). Hence $\{y_k\}$ has a pseudo-limit $y^* \in E$, giving $w(Z - y^*) \ge \sup_k \gamma_k = 0$ and $w(a - \wp_p(y^*)) \ge 0$.
   - *Descent to $M$:* Since $k_{(M,w)} = K_E$, pick $\tilde{c}_0 \in \mathcal{O}_w(M)$ with $\overline{\tilde{c}_0} = \overline{a - \wp_p(y^*)}$. Then $u := (a - \wp_p(y^*)) - \tilde{c}_0 \in \mathfrak{m}_w(E)$, so Hensel's Lemma for $(E, w)$ gives $\varepsilon \in \mathfrak{m}_w(E)$ with $\wp_p(\varepsilon) = u$. Now $Y^* := y^* + \varepsilon \in E$ satisfies $\wp_p(Y^*) = a - \tilde{c}_0 \in M$, forcing **$Y^* \in M$** by (1). Setting $Z^* := Z - Y^*$ yields $(Z^*)^p - Z^* = \tilde{c}_0 \in \mathcal{O}_w(M)$. If $Z^p - Z = \overline{\tilde{c}_0}$ splits in $K_E$, Hensel for $(M, w)$ splits $M(Z)/M$; otherwise, since $(K_E, \bar{v})$ is defectless, $K_E(\overline{Z^*})/K_E$ already achieves $e \cdot f = p$, giving zero defect in $M(Z)/M$. ∎

*Critical subtlety caught & verified (🟡 Suite 2):* In a finite separable extension $M' = M(Z)$ ($Z^2 + Z = t s^{-1}$, $u = s^{1/2} Z \in M'$ with $u^2 + s^{1/2} u = t$), $K_1(t^{1/2}) \not\hookrightarrow H' = H \cdot M'$ over $K_1$, and $\lambda_1^{(u)}(t s^{-1/8}) = s^{3/16}$ does **not** preserve $H'_{<0}$. Formulating Theorem 1 via Case A/B + the universal bound $w(\lambda_j(x)) \ge \frac{1}{p} w(x)$ completely bypasses any coefficient-field or $H_{<0}$-split assumption!

---

## §2. Regime 2(a) — Full `(A3)` Defectlessness for All Degrees $d \ge 1$ (`Theorem 2` ✅)

**Theorem 2 ✅.** *Let $(K_1, v_{K_1})$ be a Henselian defectless `(A1)`-field, $\Delta \hookrightarrow \mathbb{R}$ divisible Archimedean, $E \supseteq K_1$ Henselian defectless `(A1)` with $\Gamma_{K_1}$ convex in $\Gamma_E$, $\Gamma_E/\Gamma_{K_1} = \Delta$, and $k_{(E,w)} = K_1$ (in particular $E = K_1((s^\Delta))$). Then $M := K_1(\chi(\Gamma_E))^{\mathrm{alg}} \cap E$ is **100% defectless (`(A3)`)**.*

**Proof.**
1. *Reduction to finite Galois extensions:* Any finite extension $L/M$ factors as $M \subseteq L_{\mathrm{sep}} \subseteq L$. Once every finite separable extension is defectless, $[L_{\mathrm{sep}} : L_{\mathrm{sep}}^p] = [M : M^p] = p$ and the minimal positive element of $\Gamma_{L_{\mathrm{sep}}}$ is $\notin p\Gamma_{L_{\mathrm{sep}}}$, so every purely inseparable extension $L/L_{\mathrm{sep}}$ is totally ramified (zero defect). Passing to the Galois closure $N$ of $L_{\mathrm{sep}}/M$ and using multiplicativity $d(N/M) = d(N/L_{\mathrm{sep}})d(L_{\mathrm{sep}}/M)$, it suffices to prove $d(N/M) = 1$ for every finite Galois $N/M$.
2. *Sylow-$p$ tower:* Let $P \le \operatorname{Gal}(N/M)$ be a Sylow $p$-subgroup and $M_0 := N^P$. Since $p \nmid [M_0 : M]$ and defect is a power of $p$, **$M_0/M$ is defectless**. Since $P$ is a finite $p$-group (nilpotent), a subnormal series yields a tower $M_0 \subset M_1 \subset \dots \subset M_r = N$ with each $M_{i+1}/M_i$ cyclic Galois of degree $p$ (Artin–Schreier).
3. *Induction on $i$:* Assume $M_i/M$ is finite separable and defectless, and set $E_i := E \cdot M_i$.
   - *Relative algebraic closure of $M_i$ in $E_i$:* Since $M$ is relatively algebraically closed in $E$, any finite separable extension $L/M$ is linearly disjoint from $E$ over $M$ (coefficients of any $E$-factor of a minimal polynomial over $M$ lie in $M^{\mathrm{alg}} \cap E = M$). If $\beta \in E_i$ is algebraic over $M_i$, then $L := M_i(\beta) \subseteq E_i$ is separable over $M$ (else $t^{1/p} \in E_i$, contradicting separability of $E_i/E$), so $[L:M] = [E\cdot L : E] = [E_i : E] = [M_i : M]$, forcing $\beta \in M_i$.
   - *Hypotheses of Theorem 1 on $M_i \subseteq E_i$:* Since $M_i/M$ is defectless and $\Gamma_w = \Delta$ is divisible ($e_w = 1$), $[k_{(M_i, w_i)} : K_1] \ge e(M_i/M)f(M_i/M) = [M_i:M] = [E_i:E] = [k_{(E_i, w_i)} : K_1]$, forcing **$k_{(M_i, w_i)} = k_{(E_i, w_i)} =: K_1^{(i)}$** (finite over $K_1$, hence defectless!). Also $[M_i : M_i^p] = [E_i : E_i^p] = p$, and $\Gamma_{K_1^{(i)}} \supseteq \Gamma_{K_1}$ of finite index has a minimal positive element $\gamma_{\min} \notin p\Gamma_{K_1^{(i)}}$; any $\pi_i \in M_i$ with $v_i(\pi_i) = (0, \gamma_{\min})$ satisfies $w_i(\pi_i) = 0$ and $v_i(\pi_i) \notin p\Gamma_{M_i}$. Theorem 1 gives $d(M_{i+1}/M_i) = 1$. By induction, $d(N/M) = 1$. ∎

---

## §3. Regime 2(b)(i) — Arbitrary-Rank Hahn Extensions $K_1((s^\Delta))$ (`Theorem 3` ✅)

**Theorem 3 ✅.** *For **any** Henselian defectless `(A1)`-field $K_1$ (standard or nonstandard $\Gamma_{K_1}$) and **any** divisible ordered abelian group $\Delta$ (arbitrary rank, finite or infinite!), $M := K_1(s^\Delta)^{\mathrm{alg}} \cap K_1((s^\Delta))$ is **100% defectless (`(A3)`)**.*

**Proof.**
1. *Finite-rank induction on $r = \operatorname{rank}(\Delta)$ (🟡 Suite 3):* Note naive rank-$r$ peeling fails (for $s_2^{-1} + t s_1^{-1}$, $(-2^{-k}, 0) < (0, -1)$ for all $k$). Instead induct on $r$: for $r \ge 1$, let $\Delta' \subsetneq \Delta$ be the maximal proper convex subgroup (rank $r-1$, divisible). Because $\Delta'$ is divisible (injective $\mathbb{Z}$-module), $0 \to \Delta' \to \Delta \to \Delta/\Delta' \to 0$ splits order-isomorphically as $(\Delta/\Delta') \times_{\mathrm{lex}} \Delta'$ with $\Delta_1 := \Delta/\Delta' \hookrightarrow \mathbb{R}$ rank-$1$ divisible, giving $K_1((s^\Delta)) \cong K_1((s^{\Delta'}))((s^{\Delta_1}))$. Put $H' := K_1((s^{\Delta'}))$ and $M' := K_1(s^{\Delta'})^{\mathrm{alg}} \cap H'$ (defectless `(A1)` by induction!). Consider $R := M'((s^{\Delta_1})) \subseteq H'((s^{\Delta_1}))$. Since $(R, w_1)$ is maximally complete with divisible value group $\Delta_1$ and residue field $M'$ relatively algebraically closed in $H'$, any $a \in H'((s^{\Delta_1}))$ algebraic over $R$ satisfies $[R(a):R] = [k_{(R(a), w_1)} : M'] = 1$, hence $M \subseteq R$ and **$M = M'(s^{\Delta_1})^{\mathrm{alg}} \cap M'((s^{\Delta_1}))$**. Theorem 2 applied to $(M', \Delta_1)$ gives $M \models \text{(A3)}$.
2. *Infinite-rank union with torsion-free quotients (🟡 Suite 4):* For arbitrary divisible $\Delta$, every finite-dimensional $\mathbb{Q}$-subspace $\Delta_0 \subseteq \Delta$ has finite rank. Its Hahn subfield $H_0 := K_1((s^{\Delta_0}))$ is defectless with $k_{H_0} = \mathbb{F}_p = k_H$ and **torsion-free** $\Gamma_H/\Gamma_{H_0} \cong \Delta/\Delta_0$, hence relatively algebraically closed in $H$. Thus $M = \bigcup_{\Delta_0} M_{\Delta_0}$ where each $M_{\Delta_0} \models \text{(A3)}$. Given any monic irreducible $P \in M[X]$ of degree $d$ with root $\alpha$, pick $\Delta_0$ containing all coefficients of $P$. Since $k_{M_{\Delta_0}} = k_M = \mathbb{F}_p$ and $\Gamma_M/\Gamma_{M_{\Delta_0}} \cong \Delta/\Delta_0$ is **torsion-free**, the finite group $\Gamma_{M_{\Delta_0}(\alpha)}/\Gamma_{M_{\Delta_0}}$ injects into $\Gamma_{M(\alpha)}/\Gamma_M$ (unlike $L_{\mathrm{div}}^h$, where torsion $\mathbb{Q}/\frac{1}{n}\mathbb{Z}$ absorbs ramification!). Hence $d = e(M_{\Delta_0}(\alpha)/M_{\Delta_0})f(M_{\Delta_0}(\alpha)/M_{\Delta_0}) \le e(M(\alpha)/M)f(M(\alpha)/M) \le d$, so $d(M(\alpha)/M) = 1$. ∎

---

## §4. Regime 2(b)(ii) — Exact Open Frontier for General Nonstandard $K_1 \subseteq E_1$ (`❓ OPEN`)

Where does the proof above genuinely stop?
1. **Non-convex $\Gamma_{K_1} \subset \Gamma_{E_1}$ (❓):** When $K_1$ is nonstandard (e.g. $\Gamma_{K_1} = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$) and $\Gamma_{E_1} = (\mathbb{Q} \oplus \mathbb{Q}\alpha) \times_{\mathrm{lex}} \mathbb{Z}$ ($\alpha \in \mathbb{R} \setminus \mathbb{Q}$), $\Gamma_{K_1}$ is **not convex** in $\Gamma_{E_1}$, so no coarsening $w$ has residue field $K_1$. (The $\mathbb{Z}$-coarsening $w_0$ has rank $1$, but $k_{(K_1, w_0)}$ can be strictly smaller than $k_{(E_1, w_0)}$, breaking hypothesis (2) of Theorem 1.)
2. **Non-Hahn $E_1$ of rank $\ge 2$ over convex $\Gamma_{K_1}$ (❓):** Without a Hahn structure $K_1((s^\Delta))$ (or an equivalent iterated rank-1 relative algebraic closure $M_2 \subseteq R$ with $k_{(R, w_1)} = M_1$), Case B at the coarsest rank-1 valuation $w_1$ yields a residue $c_0 \in k_{(E_1, w_1)}$ that need not lie in $k_{(M, w_1)}$ when $k_{(E_1, w_1)} \supsetneq k_{(M, w_1)}$.
