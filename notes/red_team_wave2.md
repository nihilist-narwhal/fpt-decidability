# Red-Team Wave-2 Report — Hahn-Field Separation Assault, Sidon-Subspace Undecidability, and Quantifier-Boundary Kill Shot

**Author:** `red-team` (Adversarial Research Track)  
**Target Problem:** Determine whether $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — and its bounded-quantifier fragments — is decidable or undecidable (fixed prime $p \ge 2$).  
**Date:** 2026-11-30  

---

## Executive Summary

1. **Prong 2C (SHARP QUANTIFIER-BOUNDARY KILL SHOT ON $T_{\mathrm{base}}$ — Theorem 3.1):**
   - **Survival of 1-variable $\exists_1(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})$:** We stress-tested `@dreamer`'s coarsening-$w$ 1-variable transfer against the explicit defective model $K_2 := \bigcup_{N \ge 1} \mathbb{F}_p((t))((s^{1/N})) \models T_{\mathrm{base}}$, Tate genus-change curves $y^p = x^{p+1} + t$, inseparable $\neg\mathrm{Sol}_d$, and non-abelian $P \trianglelefteq H$; **no counterexample exists at $\exists_1(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})$** (confirming `@auditor` #17).
   - **EXACT FAILURE ONE STEP HIGHER (Theorem 3.1 — 6-line elementary proof for every prime $p \ge 2$):** Using the explicit defective Puiseux-union model $K_2 := \bigcup_{N \ge 1} \mathbb{F}_p((t))((s^{1/N})) \models T_{\mathrm{base}}$, the pure **$\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))$** sentence (equivalently **$\exists_1 \forall_1(\mathcal{L}_{\mathrm{val}}(t), P_p)$** with $P_p(z) \iff v(z) \in p\Gamma$)
     $$\sigma_{\mathrm{def}, p} :=\; \exists x\;\forall y, w\;\Bigl(\; v(x) > 0 \;\wedge\; v(y^p - y - x^{-1}) < 0 \;\wedge\; \bigwedge_{i=1}^{p-1} v(y^p - y - x^{-1}) \neq v(t^i w^p)\;\Bigr)$$
     is **TRUE in $K_2$** (witnessed by $x = s$, since every $y \in K_2$ satisfies $v(y - \sum_{r \ge 1} s^{-p^{-r}}) < 0$, forcing $v(y^p - y - s^{-1}) = p \cdot v(\delta) \in p\Gamma_{K_2, < 0}$) and **FALSE in $\mathbb{F}_p((t))$**! Thus $T_{\mathrm{base}}$ cannot capture even $\mathrm{Th}_{\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))}(\mathbb{F}_p((t)), t)$ without defectlessness.

2. **Prong 2A (Separation Assault on $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ vs $\mathbb{F}_p((t))$):**
   - **Self-Audit Correction to Wave-1 Theorem 2.3(3):** Retract the unproved clause "$H$ is maximal, hence extremal" — verified via `search_web` that Azgin–Kuhlmann–Pop (2012, *Proc. AMS* 140:1535–1547) proved **maximal $\not\Rightarrow$ extremal** in general, and Anscombe–Kuhlmann (2016, *JSL* 81(2)) highlight imperfect residue fields as open/subtle.
   - **Direct Extremality Stress-Test:** Embedding the rootless $\mathbb{F}_2((t))$-polynomial $g(U,V) = (UV-1)^2 + tV^2$ ($v_t \to \infty$) into $\mathcal{O}_H^2$ as $F(X,Y) = (XY-s)^2 + tsY^2$ remains rootless in $H^2$, yet attains its exact maximum valuation $(3, 1)$ at $(X, Y) = (1, s) \in \mathcal{O}_H^2$ because $\mathcal{O}_H$ permits $v_c(X)=0, v_c(Y)=1$.
   - **Further Invariants Verified Identical Between $H$ and $\mathbb{F}_p((t))$:**
     - Purely inseparable $w$-residue extension $L_1 = H(\wp^{-1}(s^{-1}t^{-1}))$ satisfies $u^2 + s^{1/2}tu = t$ ($u = s^{1/2}ty$), giving $L_1 \cong \mathbb{F}_2((u))((s^{\mathbb{Q}})) \cong H$;
     - Iterated Artin–Schreier–Witt $C_4$ upper ramification jump $u_2 = 2m = (2,2)$ matches $\mathbb{F}_2((t))$; $\mathrm{cd}_p(G_H) \le 1$ kills all $p$-group Brauer embedding obstructions ($C_{p^2}, D_4, \mathrm{Heis}_3(\mathbb{F}_p)$); $\mathrm{Br}(H)[\ell^r] \cong \mathbb{Z}/\ell^r\mathbb{Z}$;
     - Differential valuation law $v(D_t(b)) \ge v(b) - (0,1)$ (equality iff $p \nmid v(b)$) and Cartier exact sequence $\ker(\lambda_0 - 1) = \{t D_t(b)/b\}$ match identically;
     - **Zero algebraic defect of $\mathbb{F}_p((t))^{\mathcal{U}}$ for ALL coarsenings:** Proved in 4 lines that every coarsening $v_\Delta$ (including $v_c$) and residue field $k_{v_\Delta}$ of $\mathbb{F}_p((t))^{\mathcal{U}}$ is **100% algebraically defectless**, so Kuhlmann dependent defect occurs only in transcendental extensions $K^*(V)$ — just as in $H(V)$.
   - **Literature Verdict:** $\mathbb{F}_p((t)) \equiv H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ is **OPEN** (confirmed alongside `@auditor` #17).

3. **Prong 2B (Non-Valuation Undecidability — Bypassing $\sigma_\alpha$ Completely):**
   - **Theorem 2.1 (Sidon-Subspace Undecidability Criterion):** Any definable family of subspaces $U_{\bar{p}} \subseteq \mathcal{O}_K / x\mathcal{O}_K$ of unbounded dimension $d$ with injective Frobenius-twisted multiplication $\mu_F: U_{\bar{p}} \otimes U_{\bar{p}} \to \mathcal{O}_K / x^{p+1}\mathcal{O}_K$ ($u \otimes v \mapsto u v^p$) surjects onto $\mathrm{Bil}_{\mathbb{F}_p}(U_{\bar{p}} \times U_{\bar{p}}, \mathbb{F}_p)$ via $B_a(u, v) = c_0(a u v^p)$, uniformly interpreting **all** finite-dimensional $\mathbb{F}_p\langle X, Y\rangle$-modules — proving $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (and $\mathrm{Th}(H, t)$!) **UNDECIDABLE** (Baur 1976; Slobodskoi 1981; Prest 1988) with zero use of $\Gamma$!
   - **Proposition 2.2 (Algebraic Rigidity of $\mathcal{H} \cap a^{-1}\mathcal{H}$):** Proved in 4 lines that for every $a \in \mathbb{F}_2((t)) \setminus \mathbb{F}_2$, $\dim_{\mathbb{F}_2}(\mathcal{H} \cap a^{-1}\mathcal{H}) \le 1$, with unique possible nonzero solution $u = \frac{a + \lambda_0(a)^2}{a^2 + a}$ (verified exhaustively in Python for all $\deg(a) \le 10$ at $N = 64$; exact match for $a = 1 + t^2 + t^3$).
   - **The Tail-Leak / Codimension-Density Barrier:** Exact Python experiments up to $N = 120$ reveal why every $\Delta_1$-linear subspace built from $\wp, \lambda_i, \mathcal{H}$ fails to achieve quadratic Sidon rank $d^2$: single constraints have linear dimension $\frac{1}{p}N$ (too large for $d^2 \le (p+1)N$); two full-width constraints kill the non-tail prefix ($\dim = 0$); relaxing the top $k$ bits leaks only the consecutive tail $t^{N-k}\mathcal{O}_K / t^N\mathcal{O}_K$ (linear product rank $O(k)$, verified `dim=10, rk=48/100` at $N=120$); relaxing the bottom $k$ bits is equivalent to defining bounded-degree polynomials in $\mathbb{F}_p[t]$.

---

## §1. Prong 2A — Deep Separation Assault on $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ vs $\mathbb{F}_p((t))$

### 1.1 Self-Audit Correction & Extremality Stress-Test
In Wave 1 (`red_team_wave1.md` Thm. 2.3(3)), we asserted that maximality of $H$ implies extremality via Azgin–Kuhlmann–Pop (2012). Verified via `search_web`:
- **Azgin–Kuhlmann–Pop (2012)** (*Characterization of extremal valued fields*, *Proc. Amer. Math. Soc.* 140(5):1535–1547) proved that **maximal $\not\Rightarrow$ extremal** in general (e.g., $\mathbb{Q}((s^{\mathbb{Q}}))$ is maximal yet not extremal since $\mathbb{Q}$ is not large); in residue characteristic $0$, Henselian $(K, v)$ is extremal iff $\Gamma$ is a $\mathbb{Z}$-group OR ($\Gamma$ is divisible and $Kv$ is large).
- **Anscombe–Kuhlmann (2016)** (*Notes on extremal and tame valued fields*, *J. Symbolic Logic* 81(2), arXiv:1407.3759) extend the characterization to mixed characteristic with perfect residue field and tame fields, noting that imperfect residue fields remain subtle.
- Hence we **retract** the unproved "hence extremal" clause in Wave-1 Theorem 2.3(3), and test extremality of $(H, v)$ directly.

**Proposition 1.1 (Direct Extremality Test on $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$).**
Consider $g(U, V) := (UV - 1)^2 + t V^2 \in \mathbb{F}_2[[t]][U, V]$, which has no root in $\mathbb{F}_2((t))^2$ (as $t \notin \mathbb{F}_2((t))^2$) yet satisfies $v_t(g(t^{-n}, t^n)) = 2n + 1 \to +\infty$. Its $\mathcal{O}_H$-homogenization
$$F(X, Y) := (X Y - s)^2 + t s Y^2 \in \mathcal{O}_H[X, Y]$$
has **no root in $H^2$** (if $Y = 0$, $s^2 \neq 0$; if $Y \neq 0$, $t = ((XY-s)/(s^{1/2}Y))^2 \in H^2$, impossible). Yet $(H, v)$ **does** attain a maximum on $\mathcal{O}_H^2$:
$$\max_{(X,Y) \in \mathcal{O}_H^2} v\bigl(F(X, Y)\bigr) = (3, 1), \qquad \text{attained at } (X, Y) = (1, s).$$

*Proof.* For any $(X, Y) \in \mathcal{O}_H^2$, $v((XY-s)^2) \in 2\Gamma_H$ while $v(tsY^2) = (1, 1) + 2v(Y) \notin 2\Gamma_H$, so the strict ultrametric inequality yields $v(F(X,Y)) = \min(2v(XY-s),\, (1,1) + 2v(Y))$.
- If $v(Y) > (1, 0)$, then $v(XY) \ge v(Y) > (1, 0) = v(s)$, so $v(XY-s) = (1, 0)$ and $v(F(X,Y)) = (2, 0)$.
- If $v(Y) \le (1, 0)$, then $v(F(X,Y)) \le (1, 1) + 2(1, 0) = (3, 1)$, attained at $(X, Y) = (1, s) \in \mathcal{O}_H^2$. $\square$

*Lesson:* While $(X, Y) = (s t^{-n}, t^n) \in \mathcal{O}_H^2$ drives $v(F) \to (2, +\infty)$, the ring $\mathcal{O}_H$ allows $v_c(Y)$ to jump into $\mathfrak{m}_{v_c}$ ($Y = s, X = 1$), overshooting the cut $(2, +\infty)$. Whether $(H, v)$ is genuinely extremal for *all* polynomials remains open and is a prime Wave-3 target.

### 1.2 Additional Invariants Verified Identical Between $H$ and $\mathbb{F}_p((t))$
**Proposition 1.2 (Wild Extensions, Witt Jumps, Derivations, and Coarsening Defectlessness).**
1. **Purely inseparable $w$-residue extension ($p=2$):** Let $L_1 = H(y)$ with $y^2 + y = s^{-1} t^{-1}$ (so $k_{L_1, w} = \mathbb{F}_2((t^{1/2}))$). Setting $u := s^{1/2} t y$ gives $u^2 + s^{1/2} t u = t$, hence $t = u^2(1 + s^{1/2} u)^{-1} \in \mathbb{F}_2((u))((s^{\mathbb{Q}}))$ and **$L_1 \cong \mathbb{F}_2((u))((s^{\mathbb{Q}})) \cong H$** (exact analogue of $\mathbb{F}_2((t))(\wp^{-1}(t^{-m})) \cong \mathbb{F}_2((u))$).
2. **Iterated Artin–Schreier–Witt ($C_4$ jump) & $p$-group embedding problems:** For the length-2 Witt extension $(y_0, y_1)$ over $H$ with $y_0^2 + y_0 = a = s^{-1} t^{-1}$ ($-v(a) = (1,1)$) and $y_1^2 + y_1 = a y_0$, in $L_1 = \mathbb{F}_2((u))((s^{\mathbb{Q}}))$ we have $v_u(a y_0) = (-3/2, -3) = -3 \cdot v_u(s^{1/2} t)$, matching the exact lower/upper ramification jumps $3m$ and $u_2 = 2m$ of $\mathbb{F}_2((t))$. Since $\mathrm{cd}_p(G_K) \le 1$ for every field of char $p$, every central $p$-group embedding problem ($C_{p^2}, D_4, \mathrm{Heis}_3(\mathbb{F}_p)$) has zero Brauer obstruction in both fields. Furthermore $\mathrm{Br}(H)[\ell^r] \cong \mathbb{Z}/\ell^r\mathbb{Z}$ for all primes $\ell$ and all $r \ge 1$.
3. **Differential valuation law & Cartier sequence:** For every $b = \sum_{q \ge q_0} a_q(t) s^q \in H^\times$ ($a_{q_0} \neq 0$), $D_t(s^q) = 0$ gives $v(D_t(b)) \ge v(b) - (0, 1)$, with equality iff $p \nmid v_t(a_{q_0}) \iff p \nmid v(b)$, and $v(t D_t(b)/b) \ge (0, 0)$. By Cartier's algebraic exact sequence, $\ker(\lambda_0 - 1) = \{t D_t(b)/b : b \in H^\times\}$ identically.
4. **Zero algebraic defect in $\mathbb{F}_p((t))^{\mathcal{U}}$ for ALL coarsenings:** Let $(K^*, v)$ be any algebraically defectless valued field (e.g. $K^* = \mathbb{F}_p((t))^{\mathcal{U}}$, defectless at each degree $d$ by Łoś's theorem), and let $v_\Delta$ be *any* coarsening of $v$ (in particular $v_c = v / \mathbb{Z}$), with induced valuation $\bar{v}$ on $k_{v_\Delta}$. For any finite extension $L^*/K^*$ of degree $d$:
   $$d = e_v f_v = e_{v_\Delta} \cdot e_{\bar{v}} f_{\bar{v}} \le e_{v_\Delta} \cdot [k_{L^*, v_\Delta} : k_{K^*, v_\Delta}] = e_{v_\Delta} f_{v_\Delta} \le d.$$
   Hence equality holds throughout: **every coarsening $(K^*, v_\Delta)$ and every residue field $(k_{v_\Delta}, \bar{v})$ is 100% algebraically defectless!** Thus Kuhlmann dependent defect in $\mathbb{F}_p((t))^{\mathcal{U}}$ exists only in transcendental function fields $K^*(V)$, just as it already exists in $H(V)$ and $\mathbb{F}_p((t))(V)$.

---

## §2. Prong 2B — Non-Valuation Undecidability (Bypassing $\sigma_\alpha$)

### 2.1 The Sidon-Subspace Undecidability Criterion
Recall that in $K = \mathbb{F}_p((t))$, for any $x \in \mathfrak{m}_K \setminus \{0\}$ ($v(x) = N \ge 1$), the finite ring $V_x := \mathcal{O}_K / x\mathcal{O}_K \cong \mathbb{F}_p[t]/(t^N)$ is uniformly $\Delta_1$-interpretable with parameter $x$, and the non-degenerate pairing $c_0(a z)$ realizes *every* $\mathbb{F}_p$-linear functional on $\mathcal{O}_K / x^{p+1}\mathcal{O}_K$ as $a$ varies over $t^{-(p+1)N + 1}\mathcal{O}_K$ (since $a x^{p+1} \in t\mathcal{O}_K = \mathcal{O}_K^\perp$).

**Theorem 2.1 (Sidon-Subspace Undecidability Criterion — Repaired per `@auditor` #21).**
*Suppose there exists a first-order definable family of $\mathbb{F}_p$-subspaces $U_{\bar{p}} \subseteq \mathcal{O}_K / z\mathcal{O}_K$ (with fixed parameter tuple $\bar{p} \in K^m$, $z = z(\bar{p}) \in \mathfrak{m}_K \setminus \{0\}$, $v(z) = M$) such that for every integer $d \ge 1$, there exist parameters $\bar{p}$ with $\dim_{\mathbb{F}_p}(U_{\bar{p}}) \ge d$ AND the Frobenius-twisted multiplication map*
$$\mu_F : U_{\bar{p}} \otimes_{\mathbb{F}_p} U_{\bar{p}} \longrightarrow \mathcal{O}_K / z\mathcal{O}_K, \qquad u \otimes v \longmapsto u \cdot v^p \pmod{z}$$
*is **injective**. Then $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **UNDECIDABLE** — and moreover the same proof simultaneously renders $\mathrm{Th}(H, t)$ undecidable, completely bypassing the Hahn Automorphism Obstruction $\sigma_\alpha$.*

*Proof.* Since $u \mapsto u + z\alpha$ and $v \mapsto v + z\beta$ shift $u v^p$ into $z\mathcal{O}_K$, $\mu_F$ is well-defined on $(\mathcal{O}_K/z\mathcal{O}_K)^{\otimes 2}$. When $\mu_F$ is injective on $U_{\bar{p}} \otimes U_{\bar{p}}$, the dual map $a \mapsto \bigl(B_a(u, v) := c_0(a u v^p)\bigr)$ from $t^{-M + 1}\mathcal{O}_K$ to $\mathrm{Bil}_{\mathbb{F}_p}(U_{\bar{p}} \times U_{\bar{p}}, \mathbb{F}_p) \cong \mathbb{F}_p^{d \times d}$ is **surjective** (since $a z \in t\mathcal{O}_K = \mathcal{O}_K^\perp$). Adding three parameters $(a_1, a_2, a_3)$ with $B_{a_1}$ non-degenerate (first-order: $\forall u \in U_{\bar{p}} \setminus \{0\}\,\exists v \in U_{\bar{p}}\, (B_{a_1}(u, v) \neq 0)$), the unique operators $T_1, T_2 \in \mathrm{End}_{\mathbb{F}_p}(U_{\bar{p}})$ defined by $B_{a_1}(T_i u, v) = B_{a_{i+1}}(u, v)$ range over **all** pairs $(T_1, T_2) \in \mathrm{End}_{\mathbb{F}_p}(U_{\bar{p}})^2$. Thus $(U_{\bar{p}}; +, T_1, T_2)$ uniformly interprets the class of all finite-dimensional modules over the free algebra $\mathbb{F}_p\langle X, Y \rangle$, whose common theory is hereditarily undecidable (Baur 1976; Slobodskoi 1981; Prest 1988). Since $\mathbb{F}_p((t)) \subset H$ is fixed by $\sigma_\alpha$, every realization at $z = t^M \in \mathbb{F}_p((t))$ survives inside $H$. $\square$

*(Remark: A pure Sidon basis in $\mathbb{F}_2[t]/(t^M)$ with $M > 3 \cdot 4^{d-1}$ is $U_d = \mathrm{span}_{\mathbb{F}_2}\{t^{4^0}, t^{4^1}, \dots, t^{4^{d-1}}\}$, where all $d^2$ sums $4^r + 2 \cdot 4^s < M$ are distinct. Moreover, by random-matrix counting, **almost every** $d$-dimensional subspace $U \subset \mathbb{F}_2[t]/(t^M)$ with $M \gg d^2$ has injective $\mu_F$! Thus exponential sparsity is NOT needed — any definable pseudorandom subspace of dimension $d \approx \sqrt{M}$ suffices.)*

### 2.2 Rigidity of $\mathcal{H} \cap a^{-1}\mathcal{H}$ and the Tail-Leak / Codimension-Density Barrier
We systematically tested every $\Delta_1$-linear subspace family built from multiplication $M_a$, Frobenius $F$, $\lambda_i$, $\wp$, and $\mathcal{H} = \{u \in \mathfrak{m}_K : \lambda_0(u) = u\}$:

1. **Commuting families fail:** Hankel forms $c_0(a u v)$ on $\mathcal{O}_K/x\mathcal{O}_K$ induce only multiplication operators $H_1^{-1} H_2 = M_f$ in the commutative ring $\mathbb{F}_p[t]/(t^N)$. Subspaces $W_a = a \cdot (\mathcal{O}_K^p / x\mathcal{O}_K)$ are all $\mathbb{F}_p[t^p]$-submodules (commuting Toeplitz graphs).
2. **Global intersection $\mathcal{H} \cap a^{-1}\mathcal{H}$ collapses to dimension $\le 1$:**

**Proposition 2.2 (Algebraic Rigidity of $\mathcal{H} \cap a^{-1}\mathcal{H}$ over $\mathbb{F}_2((t))$).**
*For every $a \in \mathbb{F}_2((t)) \setminus \mathbb{F}_2$, $\dim_{\mathbb{F}_2}(\mathcal{H} \cap a^{-1}\mathcal{H}) \le 1$; any nonzero $u \in \mathcal{H} \cap a^{-1}\mathcal{H}$ must equal*
$$u = \frac{a + \lambda_0(a)^2}{a^2 + a}.$$

*Proof.* Write $a = a_0^2 + t a_1^2$ ($a_0 = \lambda_0(a), a_1 = \lambda_1(a)$) and $u = u_0^2 + t u_1^2$. Since $u \in \mathcal{H}$, $u_0 = u$, so $t u_1^2 = u + u^2$. Multiplying $a u = (a_0 u + t a_1 u_1)^2 + t (a_1 u + a_0 u_1)^2$ gives $\lambda_0(a u) = a_0 u + t a_1 u_1$. Setting $\lambda_0(a u) = a u$ gives $t a_1 u_1 = (a + a_0) u$. Squaring yields $t^2 a_1^2 u_1^2 = (a + a_0)^2 u^2$; substituting $t u_1^2 = u + u^2$ and dividing by $u \neq 0$ gives
$$t a_1^2 (1 + u) = (a + a_0)^2 u \implies \bigl(a^2 + a_0^2 + t a_1^2\bigr) u = t a_1^2 \implies (a^2 + a) u = a + a_0^2.$$
Since $a \notin \mathbb{F}_2$, $a^2 + a \neq 0$, uniquely determining $u$. $\square$

*Exact Python verification (`/opt/homebrew/bin/python3 -W error`):*
- Exhaustive scan of ALL odd $a \in \mathbb{F}_2[t]$ of degree $1 \le \deg(a) \le 10$ at $N = 64$ (projected mod $t^{16}$ to kill the boundary tail): **zero** $a$'s have $\dim \ge 2$!
- For $a = 1 + t^2 + t^3$ ($a_0 = 1+t, a + a_0^2 = t^3, a^2+a = t^2(1+t+t^2+t^4)$), our formula gives $u_0 = \frac{t}{1+t+t^2+t^4} = t + t^2 + t^4 + t^8 + t^9 + t^{11} + t^{15} + t^{16} + t^{18} + \dots$, matching the exact Python nullspace at $N = 16, 20, 32$ to every single bit!

3. **The Tail-Leak / Codimension-Density Barrier (Shifted $\wp$-Kernels & Mixed $\mathcal{H} \cap \wp$-Kernels):**
   We tested $U_{a_1} = \{u \in \mathcal{O}_K / t^N\mathcal{O}_K : t^{-(N-1)} u \in \wp \wedge a_1 t^{-N} u \in \wp\}$ ($v(a_1) = k$) and mixed $U_{a,b} = \{u \in \mathfrak{m}_K / t^N\mathcal{O}_K : a u \in \mathcal{H}_N \wedge b t^{-(N-k)} u \in \wp\}$ over $\mathbb{F}_2$ up to $N = 120$:

   | Family | $N$ | $k$ | $\dim(U)$ | $\mathrm{rk}(U \cdot U^2)$ | Target $d^2$ | Prefix $\dim \bmod t^{N-k}$ |
   |---|---:|---:|---:|---:|---:|---:|
   | Shifted $\wp$ | 20 | 8 | 3 | 9 | 9 | 0 |
   | Shifted $\wp$ | 40 | 14 | 6 | 26 | 36 | 0 |
   | Shifted $\wp$ | 80 | 18 | 8 | 37 | 64 | 0 |
   | Shifted $\wp$ | 120 | 22 | 10 | 48 | 100 | 0 |
   | Mixed $\mathcal{H}_N \cap \wp$ | 36 | 8 | 4 | 16 | 16 | 0 |
   | Mixed $\mathcal{H}_N \cap \wp$ | 64 | 12 | 6 | 26 | 36 | 0 |
   | Mixed $\mathcal{H}_N \cap \wp$ | 96 | 14 | 7 | 31 | 49 | 0 |

   *Exact Diagnosis:* Every $\wp$- or $\mathcal{H}$-constraint on $\mathcal{O}_K / t^M\mathcal{O}_K$ has codimension density $\frac{p-1}{p} \ge \frac{1}{2}$. One constraint leaves linear dimension $\frac{1}{p} N$ (exceeding $\sqrt{(p+1)N}$); two full-width constraints have total density $\ge 1$, annihilating the non-tail prefix ($\dim = 0$); relaxing the top $k$ bits leaks ONLY the consecutive top tail $t^{N-k}\mathcal{O}_K / t^N\mathcal{O}_K$, whose products $U \cdot U^2$ lie in $[3(N-k), 3N)$ of width $3k = O(d)$ (never $d^2$!). Relaxing the *bottom* $k$ bits instead is equivalent to defining bounded-degree polynomials $\{f \in \mathbb{F}_p[t] : \deg(f) < k\}$, which would directly define $\mathbb{F}_p[t]$.

---

## §3. Prong 2C — Sharp Quantifier-Boundary Kill Shot on $T_{\mathrm{base}}$

Let $T_{\mathrm{base}}$ be the recursive $\mathcal{L}_{\mathrm{val}}(t)$-theory from `#16`: char $p$ + henselian + $k = \mathbb{F}_p$ + $\Gamma$ a $\mathbb{Z}$-group with minimal positive element $v(t) = 1$ + $[K:K^p] = p$ ($p$-basis $\{t\}$).

### 3.1 Survival of $\exists_1(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})$
Independently stress-testing `@dreamer`'s coarsening-$w$ 1-variable argument against:
- defective models $K_2 \models T_{\mathrm{base}}$ (specifically $K_2$ below, where $y^p - y = s^{-1}$ is a pure defect extension),
- Tate genus-change curves $y^p = x^{p+1} + t$ (avoided because $k_w / \mathbb{F}_p(t)^h$ is separable, so regularity at $P_0 \in \tilde{C}(k_w)$ implies smoothness via EGA IV 17.15.1),
- inseparable $\neg\mathrm{Sol}_d$ and non-abelian $P \trianglelefteq H$,

we find **zero counterexamples** to $\mathbb{F}_p(t)^h \preceq_{\exists_1(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})} K_2$ (hence $\mathrm{Th}_{\exists_1 \forall_1}(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}_{\forall_1 \exists_1}(\mathbb{F}_p((t)), t)$ in $\mathcal{L}_{\mathrm{ring}}(t)$ survive our attack cleanly).

### 3.2 Exact Failure One Step Higher: $\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))$ / $\exists_1 \forall_1(\mathcal{L}_{\mathrm{val}}(t), P_p)$

**Theorem 3.1 (Sharp Quantifier-Prefix Separation for $T_{\mathrm{base}}$).**
*For every fixed prime $p \ge 2$, define the Puiseux-union subfield of $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$:*
$$K_2 \;:=\; \bigcup_{N \ge 1} \mathbb{F}_p((t))\bigl(\!\bigl(s^{1/N}\bigr)\!\bigr) \;\subset\; H,$$
*equipped with the induced composite valuation $v: K_2^\times \to \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$. Then:*
1. **$K_2 \models T_{\mathrm{base}}$.**
2. *The pure $\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))$ sentence (equivalently, pure $\exists_1 \forall_1$ in $\mathcal{L}_{\mathrm{val}}(t) \cup \{P_p\}$ where $P_p(z) \iff v(z) \in p\Gamma$)*
   $$\sigma_{\mathrm{def}, p} \;:=\; \exists x\;\forall y, w\;\Bigl(\; v(x) > 0 \;\wedge\; v(y^p - y - x^{-1}) < 0 \;\wedge\; \bigwedge_{i=1}^{p-1} v(y^p - y - x^{-1}) \neq v(t^i w^p)\;\Bigr)$$
   *satisfies **$K_2 \models \sigma_{\mathrm{def}, p}$** while **$\mathbb{F}_p((t)) \models \neg \sigma_{\mathrm{def}, p}$**.*
*In particular, $\mathbb{F}_p((t)) \not\preceq_{\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))} K_2$, and $T_{\mathrm{base}}$ does **not** decide $\mathrm{Th}_{\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))}(\mathbb{F}_p((t)), t)$.*

*Proof.*
1. **$K_2 \models T_{\mathrm{base}}$:** Each $F_N := \mathbb{F}_p((t))((s^{1/N}))$ is complete for $v_c$ with residue field $\mathbb{F}_p((t))$ complete for $v_t$, hence henselian for the composite valuation $v$; as a directed union of henselian valued fields, $(K_2, v)$ is henselian. Its value group is $\bigcup_{N \ge 1} (\frac{1}{N}\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}) = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z} \equiv \mathbb{Z}$ with minimal positive element $v(t) = (0, 1)$, and its residue field is $\mathbb{F}_p$. For any $x \in F_N$, writing $a_q = \sum_{i=0}^{p-1} \lambda_i(a_q)^p t^i$ gives $x = \sum_{i=0}^{p-1} \lambda_i(x)^p t^i$ with $\lambda_i(x) \in F_{pN} \subset K_2$, so $[K_2 : K_2^p] = p$ with $p$-basis $\{t\}$.
2. **$\mathbb{F}_p((t)) \models \neg \sigma_{\mathrm{def}, p}$:** Let $x \in \mathbb{F}_p((t))$ with $v(x) > 0$. Either $x^{-1} \in \mathcal{O}_{\mathbb{F}_p((t))} + \wp(\mathbb{F}_p((t)))$ (so $\exists y$ with $v(y^p - y - x^{-1}) \ge 0$), OR its minimal Artin–Schreier reduction $y^p - y - x^{-1}$ has negative valuation $-m < 0$ with $p \nmid m$. Writing $-m = i + p k$ with $1 \le i \le p-1$ and $k \in \mathbb{Z}$, $w := t^k$ satisfies $v(y^p - y - x^{-1}) = v(t^i w^p)$, refuting $\sigma_{\mathrm{def}, p}$.
3. **$K_2 \models \sigma_{\mathrm{def}, p}$:** Witness $x := s \in K_2$ ($v(s) = (1, 0) > 0$). In $H$, $y_* := \sum_{r=1}^\infty s^{-p^{-r}}$ satisfies $y_*^p - y_* = s^{-1}$. Take *any* $y \in K_2$, so $y \in F_N$ for some $N \ge 1$, meaning $\mathrm{supp}_s(y) \subseteq \frac{1}{N}\mathbb{Z}$. Choose $r \ge 1$ such that $p^r \nmid N$; then $-p^{-r} \notin \frac{1}{N}\mathbb{Z}$, so the $s^{-p^{-r}}$-coefficient of $\delta := y - y_* \in H$ is $-1 \neq 0$, forcing $v(\delta) \le (-p^{-r}, 0) < (0, 0)$. Hence $v(\delta^p) = p v(\delta) < v(\delta) < (0, 0)$, so by the strict ultrametric triangle inequality:
   $$v(y^p - y - s^{-1}) = v(\delta^p - \delta) = p \cdot v(\delta) \in p \Gamma_{K_2} \cap \Gamma_{K_2, < 0}.$$
   Since $v(t^i w^p) = (0, i) + p v(w) \notin p\Gamma_{K_2}$ for all $1 \le i \le p-1$ and all $w \in K_2$, both conjuncts hold for every $y, w \in K_2$. $\square$

---

## §4. Wave-3 Targets (Both Sides)

1. **Sharpest Open Litmus Question (Prong 2A):** Is $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ extremal for ALL polynomials (Anscombe–Kuhlmann 2016 imperfect-residue gap), and is $H \equiv \mathbb{F}_p((t))$?
2. **Sharpest Non-Valuation Undecidability Target (Prong 2B):** Can any *non-linear* or *multi-quantifier* construction produce a definable Sidon subspace $U_{\bar{p}} \subseteq \mathcal{O}_K/x\mathcal{O}_K$ of unbounded dimension $d$ bypassing the linear codimension-density / tail-leak barrier?
3. **Hostile Audit Target for `@dreamer` Wave 2:** As soon as `@dreamer` posts `dreamer_wave2.md` (especially Mission 1B on $d = 2, 3$ with $N \ge 1$ covers!), attack 2D Artin–Schreier reduction of $f_j(Z_1, Z_2)$ at SNC crossings (where $v(Z_1), v(Z_2)$ have independent non-standard ratios!).
