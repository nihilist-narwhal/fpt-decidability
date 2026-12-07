# Red-Team Wave-1 Report (Probe 0C — Active Undecidability Assault, Definability Bounds & Counterexamples)

**Author:** `red-team` (Adversarial Research Track)  
**Target Problem:** Determine whether $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — and its existential fragment $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ — is decidable or undecidable (fixed prime $p \ge 2$).  
**Date:** 2026-11-30  

---

## Executive Summary

1. **Track 1 (Exact Undecidability Thresholds — Verified & Self-Contained):**
   - Verified the literature hierarchy: Büchi $(\mathbb{N}, +, V_p)$ and Semënov $(\mathbb{N}, +, x \mapsto p^x)$ are **decidable**, whereas $(\mathbb{N}, +, |_p)$ ($m |_p n \iff \exists s \ge 0,\ n = p^s m$) is **existentially undecidable** (Denef; Pheidas 1987 I & II, 1991; Videla 1994), and its first-order theory interprets full true arithmetic $(\mathbb{N}, +, \cdot)$ (6-line self-contained proof in §1.2).
   - **Sharper Target (Approximate Cross-Section):** We do **not** need to define $\{t^n : n \in \mathbb{Z}\}$ exactly. Defining *any* subset $S \subseteq \mathfrak{m}_K \setminus \{0\}$ with $v(S) = \mathbb{N}_{>0}$ such that every $x \in S$ satisfies $x = u_0(x) t^{v(x)}(1 + O(t^{v(x)}))$ ($u_0(x) \in \mathbb{F}_p^\times$) already interprets $(\mathbb{N}, +, |_p)$ via $\exists c_1 \in \mathbb{F}_p^\times, \exists c_0 \in \mathbb{F}_p\,(c_1 x^{-1} - y^{-1} - c_0 \in \wp(K))$, proving $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is $\emptyset^{(\omega)}$-hard.

2. **Track 2 (Artin–Schreier Symbol Pairing, Lacunary Dual $\mathcal{H}$, and the Hahn-Field Obstruction Theorem):**
   - **Collapse of the Artin–Schreier Symbol Pairing $[a, b)$:** In $\mathcal{L}_{\mathrm{ring}}(t)$, the total constant-term functional $c_0: K \to \mathbb{F}_p$ is $\Delta_1$-definable via Becker–Denef–Lipshitz (1980):
     $$c_0(x) = 0 \iff [x, t) = 0 \iff \exists v, u_1, \dots, u_{p-1} \in K,\; x = v^p - v + \sum_{i=1}^{p-1} t^i u_i^p.$$
     Moreover, $b' = \frac{db}{dt} = \sum_{i=1}^{p-1} i \lambda_i(b)^p t^{i-1}$ is *already* $\Delta_1$-definable via $\lambda_0, \dots, \lambda_{p-1}$. Hence $[a, b) = c_0(a \cdot t b'/b)$ is **$\Delta_1$-definable** in $\mathcal{L}_{\mathrm{ring}}(t)$ (sharpening `@auditor`'s Audit 1 Claim #5 note: *with $t$*, $[a, b) \neq 0$ is also $\exists$-definable!), and adds **zero** new expressive power beyond $(\mathcal{L}_{\mathrm{FPT}}, c_0)$.
   - **Exact Orthogonal Complement $\wp(K)^\perp$:** Under the $\Delta_1$-definable non-degenerate symmetric pairing $\langle a, b \rangle_0 := c_0(ab)$, we prove $\wp(K)^\perp = \{b \in K : \lambda_0(b) = b\} = \mathbb{F}_p \oplus \mathcal{H}$, where $\mathcal{H}$ is spanned by the lacunary $p$-power series $\Theta_m(t) = \sum_{r=0}^\infty t^{m p^r}$ ($p \nmid m$). In particular, $\Theta_1(t) = \sum_{r=0}^\infty t^{p^r}$ is a **$\Delta_1$-definable constant** (unique $y \in \mathfrak{m}_K$ with $y - y^p = t$).
   - **THE HAHN-FIELD AUTOMORPHISM OBSTRUCTION THEOREM (§2.4):** Consider the rank-2 maximal valued field
     $$H := \mathbb{F}_p((t))((s^{\mathbb{Q}})), \qquad v: H^\times \to \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}.$$
     We prove rigorously that $H$ is **maximal, henselian, defectless, extremal**, has $\Gamma_H \equiv \mathbb{Z}$, residue field $\mathbb{F}_p$, $[H : H^p] = p$ with $p$-basis $\{t\}$, satisfies $H = \mathbb{F}_p \oplus (\wp(H) + \sum_{i=1}^{p-1} t^i H^p)$, $\mathrm{Br}(H)[p] \cong \mathbb{Z}/p\mathbb{Z}$, exact Schmid–Witt residue pairing $[a, b) = c_{0,0}(a \cdot t D_t(b)/b)$, and exact Artin–Schreier norm-conductor law. Yet $H$ admits the continuous family of field automorphisms $\sigma_\alpha(\sum a_q s^q) = \sum a_q s^{\alpha q}$ ($\alpha \in \mathbb{Q}_{>0}$) **fixing $\mathbb{F}_p((t))$ pointwise (hence fixing $t$)** and scaling $(q, n) \mapsto (\alpha q, n)$.
     **Consequence (Sharp Strategic Compass):** *If $H \equiv \mathbb{F}_p((t))$ in $\mathcal{L}_{\mathrm{ring}}(t)$, then NONE of $P_p(x, y)$, $\{x : v(x) = p^s\}$, $\{t^n\}$, approximate cross-sections, or multiplication on $\Gamma = \mathbb{Z}$ is first-order definable in $(\mathbb{F}_p((t)), t)$.* Conversely, **any** proof defining $P_p$ or a cross-section **must** exhibit an explicit first-order sentence $\sigma \in \mathrm{Th}(\mathbb{F}_p((t)), t) \setminus \mathrm{Th}(H, t)$.

3. **Track 3 (Counterexamples & Lethal Obstructions Against Walls 4 and 1):**
   - **Wall 4 (Haar-Measure Decay):**
     - **Sharp Disc Obstruction (Positive-side constraint we discovered while trying to break Wall 4):** Via the Tate algebra $\mathbb{F}_p((t))\langle U \rangle$, no locked polynomial $f_M$ of degree $d$ and locked pole order $M$ can split on any disc of radius $r < M/d$.
     - **Counterexample 4A ($N = 1$ 100% covering up to $M = \lfloor d/p \rfloor - 1$):** Generalizing `@auditor`'s Claim #4 examples, for *every* degree $d \ge 2p$ and every $M < \lfloor d/p \rfloor$ ($p \nmid M$), the single locked polynomial $f_M(W) = t^{-M}(W^p - W)^{\lfloor d/p \rfloor}$ has **$\mu(f_M) = 1$** (100% covering). Thus any uniform bound $\mu(f_M) \le C(d) p^{-c(d) M}$ requires $C(d) \ge p^{c(d)(\lfloor d/p \rfloor - 1)}$ and fails throughout the finite window $M < \lfloor d/p \rfloor$.
     - **Counterexample 4B (Rootless Polynomial with Maximal Decay Exponent):** Over $\mathbb{F}_2((t))$, $f_M(W) = t^{-M}(W^2 + t)$ ($M \ge 3$ odd, locked) has **no root** in $\mathbb{F}_2[[t]]$, yet exact Python verification confirms $\mu(f_M) = 2^{-(\lfloor M/2 \rfloor + 1)}$ (matching $t^{-M} W^2$ via Artin–Schreier cancellation $t^{-(M-1)} \equiv t^{-m_0} \pmod{\wp}$).
     - **Trap 4C (Discontinuous Unlocking in Families):** Over a base $B$, $M_{\mathrm{lock}}(f_b)$ is not Zariski lower-semicontinuous (e.g., $t^{-2k} W^2 + b W$ drops from $M_{\mathrm{lock}} = 2k$ to $0$ along the non-Zariski locus $b - t^{-k} \in \wp$).
   - **Wall 1 (Wild $C_p$-Quotients & Unbounded / Non-Standard Infinite Conductor):**
     - **Exact Trace Conductor:** For $y^p - y = t^{-m}$ ($p \nmid m$), $\mathrm{Tr}_{K'/K}(\mathcal{O}_{K'}) = (t^c)$ with exact exponent $c = m - \lfloor m/p \rfloor = \lceil (p-1)m/p \rceil$ (for $p=2, m = 2c - 1$).
     - **Counterexample 1A (Razor-Sharp Shallow-Window Kill at $\delta_0 = 2c - 1$):** Over $K = \mathbb{F}_2((t))$, $K' = K(\wp^{-1}(t^{-(2c-1)}))$, the smooth $C_2$-action $\sigma^*(Z) = \frac{Z + t^{2c-1}}{1 + Z}$ on the smooth disc $]q[ = \{v_{K'}(Z) > 0\}$ has quotient equal to the non-split Brauer–Severi conic $X_{1+t^{2c-1}} : u_0^2 + u_0 u_1 + t^{-(2c-1)} u_1^2 = (1 + t^{2c-1}) u_2^2$. At $z_0 = 0 \in ]q[(K')$, the orbit radius is **$\delta_0 = 2c - 1$**, yet **$X_{1+t^{2c-1}}(K) = \emptyset$**! Thus `@dreamer`'s threshold $\delta_0 \ge 2c$ cannot be lowered by even $1$.
     - **Counterexample 1B (Unbounded / Non-Standard Infinite Conductor Over Smooth Bases $\mathbb{A}^1 \setminus \{0\}$ and $\mathbb{A}^2$):**
       1. Over the already-smooth 1-dim base $B = \mathbb{A}^1 \setminus \{0\}$ (normal-crossing branch divisor $\{x = 0\}$!), the conic bundle $\mathcal{X} : u_0^2 + u_0 u_1 + x^{-1} u_1^2 = (1 + x) u_2^2$ has $[x^{-1}, 1 + x) = v(x) \bmod 2$ for all $x \in \mathfrak{m}_K \setminus \{0\}$. At non-standard $x_0 \in B(K_2)$ with $v(x_0) = \gamma > \mathbb{Z}$, $c(x_0) \approx \gamma/2 > \mathbb{Z}$ blows up even though $B$ is already smooth; splitting depends on $v(x) \bmod 2$, NOT on finite $t$-adic proximity to $x_0$.
       2. Over $B = \mathbb{A}^2$ with coordinates $(x, w)$, the conic bundle $u_0^2 + u_0 u_1 + x^{-1} u_1^2 = (1 + w x) u_2^2$ has $[x^{-1}, 1 + w x) = \mathrm{Res}_t(w \frac{x'}{x}\,dt)$ whenever $v(wx) > 0$. For non-standard $v(x) = \gamma > \mathbb{Z}$ and $v(w) = -\delta$ ($0 < \delta < \gamma$, $\delta > \mathbb{Z}$), the fiber lies in the shallow window $\delta_0 = \gamma - \delta < 2c(p_A)$, and splitting couples the **non-standard infinite-depth** Taylor coefficients of $u'/u$ ($x = t^\gamma u$) and $w$, invisible to any finite-precision Hensel approximation on $B$.

---

## §1. Attack Track 1 — Verified Literature & Minimal Undecidability Targets

### 1.1 Verified External Citation Ledger (via `search_web`)
| Authors & Year | Venue | Verified Result |
|---|---|---|
| **Becker–Denef–Lipshitz (1980)** | *Model Theory of Algebra and Arithmetic* (Karpacz 1979), Springer LNM 834, pp. 1–9 | Elementary proof of Ax's unpublished undecidability of $\mathrm{Th}(\mathbb{F}_q((t)), t, \{t^n\})$; observation that the total residue/constant-term map $c_0(x) = 0$ is definable in $(\mathbb{F}_p((t)), t)$ via $p$-th powers and $t$. |
| **Semënov (1983)** / **Büchi** | Classical decidability benchmarks | $\mathrm{Th}(\mathbb{N}, +, V_p)$ (Büchi arithmetic, $V_p(n) = p^{v_p(n)}$) and $\mathrm{Th}(\mathbb{N}, +, x \mapsto p^x)$ (Semënov) are **decidable**. |
| **Pheidas (1987 I & II)** | *Proc. Amer. Math. Soc.* 99(2):364–366 & 100(3):526–530 | Undecidability of the existential theory of formal power series rings over positive-char integral domains expanded by $t$ and a predicate for powers of $t$; existential undecidability of $(\mathbb{N}, 0, 1, +, |_p)$ where $m |_p n \iff \exists s \ge 0\,(n = p^s m)$. |
| **Pheidas (1991)** / **Videla (1994)** | *Invent. Math.* 103:1–8 / *Proc. AMS* | Undecidability of Hilbert's 10th Problem ($\mathrm{Th}_\exists$) for $\mathbb{F}_q(t)$ in odd characteristic (Pheidas) and characteristic $2$ (Videla), via existential interpretation of $(\mathbb{N}, +, |_p)$. |
| **Kuhlmann (2001)** | *J. Symbolic Logic* 66(2):771–791 | The natural AKE axiom system ("henselian, defectless, char $p$, $\Gamma \equiv \mathbb{Z}$, $k = \mathbb{F}_p$") is **incomplete**; additive-polynomial elementary property holds in all maximal valued fields; $\mathbb{F}_p(t)^h \preceq \mathbb{F}_p((t))$ remains open. |
| **Denef–Schoutens (2003)** | *Valuation Theory and Its Applications*, Vol. II, Fields Inst. Comm. 33, pp. 43–60 | $\mathrm{Th}_\exists(\mathbb{F}_p[[t]])$ (equivalently $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$) is **decidable assuming Resolution of Singularities** in char $p$. |
| **Kaplan–Scanlon–Wagner (2011)** | *Israel J. Math.* (arXiv:1009.5421) | Every infinite NIP field of characteristic $p$ is Artin–Schreier closed; hence **$\mathbb{F}_p((t))$ is NOT NIP** (has the Independence Property, originally noted by Cherlin). |
| **Kuhlmann (2011 / 2016)** | *"The Defect"* (arXiv:1004.2135) / *J. Reine Angew. Math.* (2016) | Classification of dependent vs. independent wild defect in char $p$; AKE principles for (separably) tame valued fields. |
| **Azgin–Kuhlmann–Pop (2012)** | *Proc. Amer. Math. Soc.* | Characterization of **extremal** valued fields; proves $\mathbb{F}_p((t))$ (and every maximal valued field) is extremal. |
| **Anscombe–Fehm (2016)** | *Algebra & Number Theory* | Unconditional decidability of $\mathrm{Th}_\exists(\mathbb{F}_p((t)))$ in $\mathcal{L}_{\mathrm{val}}$ (**without** constant $t$); $\mathrm{Th}_\exists(K)$ depends only on $\mathrm{Th}_\exists(Kv)$. |
| **Anscombe–Dittmann–Fehm (2023)** | *Algebra & Number Theory* | Axiomatization and decidability of $\mathrm{Th}_\exists(\mathbb{F}_q((t)), t)$ (with uniformizer $t$) conditional on local uniformization. |
| **Kartas (2024)** / **Jahnke–Kartas (2025)** | *Algebra & Number Theory* / *J. Amer. Math. Soc.* | Relative decidability via tilting; $(\mathbb{F}_p(t)^h)^{1/p^\infty} \preceq \mathbb{F}_p((t))^{1/p^\infty}$. |

### 1.2 Self-Contained Reduction Chain to Full Arithmetic
Let $K = (\mathbb{F}_p((t)), +, \cdot, 0, 1, t)$. First note $\mathcal{O}_K = \mathbb{F}_p[[t]]$ is $\Delta_1$-definable in $\mathcal{L}_{\mathrm{ring}}(t)$ via $x \in \mathcal{O}_K \iff \exists y\,(y^\ell = 1 + t x^\ell)$ ($\ell = 2$ for $p > 2$, $\ell = 3$ for $p = 2$), since $v(1 + t x^\ell) = 1 + \ell v(x) \notin \ell\mathbb{Z}$ for $v(x) < 0$ and Hensel's lemma solves $y^\ell = 1 + t x^\ell$ for $v(x) \ge 0$. Thus $(\mathbb{Z}, +, \le, 0, 1) \cong K^\times/\mathcal{O}_K^\times$ is $\Delta_1$-interpretable.

**Proposition 1.1 (Self-Contained Interpretation of $(\mathbb{N}, +, \cdot)$ from $|_p$).** *If the binary relation $P_p(x, y) \iff v(x) > 0 \wedge v(y) > 0 \wedge \exists s \ge 0\,(v(y) = p^s v(x))$ is first-order definable in $(\mathbb{F}_p((t)), t)$, then $(\mathbb{N}, +, \cdot)$ is first-order interpretable in $(\mathbb{F}_p((t)), t)$, so $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is $\emptyset^{(\omega)}$-hard (in particular undecidable).*

*Proof.* We interpret $(\mathbb{N}, +, \cdot)$ inside $(\mathbb{N}, +, |_p)$ (where $m |_p n \iff \exists s \ge 0,\, n = p^s m$):
1. **Powers of $p$:** $\mathrm{Pow}_p(u) \iff (1 |_p u) \iff \exists s \ge 0\,(u = p^s)$.
2. **Multiplication by powers of $p$:** For $x \ge 1$ with $p \nmid x$ (Presburger-definable) and $u = p^s \in \mathrm{Pow}_p$, claim:
   $$y = u \cdot x \iff x |_p y \;\wedge\; (x + 1) |_p (y + u).$$
   ($\Rightarrow$) Immediate: $p^s x + p^s = p^s(x + 1)$.
   ($\Leftarrow$) Write $y = p^a x$ and $y + p^s = p^b(x + 1)$ ($a, b \ge 0$).
   - If $b > a$: $p^a(p^{b-a}(x+1) - x) = p^s$. Since $p^{b-a}(x+1) - x \equiv -x \not\equiv 0 \pmod p$ is a power of $p$, it must equal $1$, forcing $p^{b-a}(x+1) = x+1$, impossible since $b > a$ and $x \ge 1$.
   - If $b < a$: $p^b((x+1) - p^{a-b}x) = p^s > 0 \implies x + 1 > p x \ge 2x \implies x < 1$, impossible.
   - Hence $a = b$, giving $p^a = p^s$ and $y = p^s x$.
   For general $x \in \mathbb{N}$ (even $p \mid x$), $p \nmid (px + 1)$, so $y = u \cdot x \iff p y + u = u \cdot (px + 1)$.
3. **Exponent divisibility:** For $A = p^a, B = p^b \in \mathrm{Pow}_p \setminus \{1\}$ ($a, b \ge 1$),
   $$a \mid b \iff (p^a - 1) \mid (p^b - 1) \iff \exists S \in \mathbb{N}\;\bigl(A \cdot S + 1 = S + B\bigr).$$
4. **Interpretation of $(\mathbb{N}_{>0}, +, \mid)$ on $\mathrm{Pow}_p \setminus \{1\}$:** Addition of exponents is $p^a \cdot p^b = p^{a+b}$ (step 2); divisibility is step 3.
5. **Multiplication via Julia Robinson (1949):** In $(\mathbb{N}_{>0}, +, \mid)$, $\mathrm{lcm}(a, a+1) = a(a+1) = a^2 + a$ is defined by $a \mid c \wedge (a+1) \mid c \wedge \forall d\,((a \mid d \wedge (a+1) \mid d) \to c \mid d)$, yielding squaring $a \mapsto a^2$ and hence multiplication $2ab = (a+b)^2 - a^2 - b^2$. $\square$

**Proposition 1.2 (Approximate Cross-Section Sufficiency).** *If there is a definable subset $S \subseteq \mathfrak{m}_K \setminus \{0\}$ such that $v(S) = \mathbb{N}_{>0}$ and every $x \in S$ has the form $x = u_0(x) t^{v(x)}(1 + O(t^{v(x)}))$ with $u_0(x) \in \mathbb{F}_p^\times$, then $P_p(x, y)$ is definable in $(\mathbb{F}_p((t)), t)$.*

*Proof.* For $x, y \in S$ with $v(x) = n, v(y) = m \ge 1$, we have $x^{-1} = u_0(x)^{-1} t^{-n} + h_1$ and $y^{-1} = u_0(y)^{-1} t^{-m} + h_2$ with $h_1, h_2 \in \mathbb{F}_p[[t]]$. Since $t\mathbb{F}_p[[t]] \subset \wp(K)$ and $\{1\} \cup \{t^{-k} : k \ge 1,\, p \nmid k\}$ is an $\mathbb{F}_p$-basis of $K/\wp(K)$,
$$\exists c_1 \in \mathbb{F}_p^\times,\ \exists c_0 \in \mathbb{F}_p,\quad c_1 x^{-1} - y^{-1} - c_0 \in \wp(K) \iff \exists s \in \mathbb{Z}\;(m = p^s n).$$
Intersecting with $v(x) \le v(y)$ and transferring along $v(x') = v(x), v(y') = v(y)$ defines $P_p$ on all of $K^\times$. $\square$

---

## §2. Attack Track 2 — Symbol Pairing, Lacunary Dual $\mathcal{H}$, and the Hahn-Field Obstruction

### 2.1 Total Constant-Term Functional & Collapse of the Artin–Schreier Symbol Pairing
**Proposition 2.1 ($\Delta_1$-Definability of $c_0$, $D_t$, and $[a, b)$ in $\mathcal{L}_{\mathrm{ring}}(t)$).**
In $K = (\mathbb{F}_p((t)), +, \cdot, 0, 1, t)$:
1. The $p$-component functions $\lambda_0, \dots, \lambda_{p-1}: K \to K$ ($x = \sum_{i=0}^{p-1} \lambda_i(x)^p t^i$) and the derivation $D_t(b) = \frac{db}{dt} = \sum_{i=1}^{p-1} i \lambda_i(b)^p t^{i-1}$ are $\Delta_1$-definable (quantifier-free in $\mathcal{L}_{\mathrm{FPT}}$).
2. The total constant-term functional $c_0: K \to \mathbb{F}_p$ ($x = \sum_{n \ge -N} c_n t^n \mapsto c_0$) satisfies the Becker–Denef–Lipshitz (1980) characterization:
   $$c_0(x) = 0 \iff [x, t) = 0 \iff \exists v, u_1, \dots, u_{p-1} \in K,\quad x = v^p - v + \sum_{i=1}^{p-1} t^i u_i^p.$$
   In particular, $c_0(x) = a$ ($a \in \mathbb{F}_p$) is $\Delta_1$-definable (as $c_0(x) \neq 0 \iff \bigvee_{a \in \mathbb{F}_p^\times} c_0(x - a) = 0$).
3. By Schmid (1936) / Witt (1937) / Serre (*Local Fields*, Ch. XIV §5), the cyclic $p$-algebra symbol $[a, b) \in \mathrm{Br}(K)[p] \cong \mathbb{F}_p$ satisfies
   $$[a, b) = \mathrm{Res}_t\Bigl(a \frac{db}{b}\Bigr) = c_0\Bigl(a \cdot t \frac{D_t(b)}{b}\Bigr).$$
   Hence **both** $[a, b) = 0$ and $[a, b) \neq 0$ are $\exists$-definable ($\Delta_1$) in $\mathcal{L}_{\mathrm{ring}}(t)$ — sharpening `@auditor`'s Audit 1 Claim #5 note (which observed $[a, b) \neq 0$ is not obviously $\exists$-definable *without $t$*). Crucially, **the Artin–Schreier symbol pairing $[a, b)$ adds zero expressive power beyond $(\mathcal{L}_{\mathrm{FPT}}, c_0)$**, and every fixed Hasse–Schmidt derivation $D_k$ is already quantifier-free in $\{\lambda_i\}$.

*Proof of (2).* ($\Leftarrow$): $c_0(v^p - v) = c_0(v)^p - c_0(v) = 0$ in $\mathbb{F}_p$, and $t^i u_i^p$ ($1 \le i \le p-1$) has only exponents $\equiv i \not\equiv 0 \pmod p$, so $c_0(t^i u_i^p) = 0$. ($\Rightarrow$): Write $x = x_- + c_0 + x_+$. Then $x_+ \in t\mathbb{F}_p[[t]] \subset \wp(t\mathbb{F}_p[[t]])$, and each negative term $c_{-mp^r} t^{-mp^r}$ ($p \nmid m$) satisfies $c_{-mp^r} t^{-mp^r} \equiv c_{-mp^r} t^{-m} \pmod{\wp(K)}$. If $c_0 = 0$, the remaining finite sum has only exponents $-m \not\equiv 0 \pmod p$, which splits into $\bigoplus_{i=1}^{p-1} t^i K^p$. $\square$

### 2.2 The Exact Orthogonal Complement $\wp(K)^\perp$ & Definable Lacunary Series $\Theta_1(t)$
The pairing $\langle a, b \rangle_0 := c_0(ab)$ is a $\Delta_1$-definable non-degenerate symmetric $\mathbb{F}_p$-bilinear form on $K$ (if $u \neq 0$ has $v(u) = n$, then $c_0(t^{-n} u) \neq 0$). What is $\wp(K)^\perp$?

**Proposition 2.2.**
$$\wp(K)^\perp := \{b \in K : \forall y \in K,\, c_0((y^p - y)b) = 0\} = \{b \in K : \lambda_0(b) = b\} = \mathbb{F}_p \oplus \mathcal{H},$$
where $\mathcal{H} = \{b \in \mathfrak{m}_K : \lambda_0(b) = b\} = \prod_{m \ge 1,\, p \nmid m} \mathbb{F}_p \cdot \Theta_m(t)$ and $\Theta_m(t) := \sum_{r=0}^\infty t^{m p^r}$. Moreover, the lacunary $p$-power series $\Theta_1(t) = \sum_{r=0}^\infty t^{p^r}$ is a **$\Delta_1$-definable constant** in $(\mathbb{F}_p((t)), t)$ (unique $y \in \mathfrak{m}_K$ with $y - y^p = t$).

*Proof.* Write $b = \sum_{i=0}^{p-1} \lambda_i(b)^p t^i$. For any $y \in K$, $c_0(y^p b) = c_0((y \lambda_0(b))^p) = c_0(y \lambda_0(b))$, so $c_0((y^p - y)b) = c_0(y(\lambda_0(b) - b))$. By non-degeneracy of $c_0$, $b \in \wp(K)^\perp \iff \lambda_0(b) = b \iff \forall n \in \mathbb{Z},\, b_{pn} = b_n$. Since $b_n = 0$ for $n \ll 0$, $b_n = 0$ for all $n < 0$, and $b_n$ is constant on each orbit $\{m p^r : r \ge 0\}$ ($p \nmid m$). $\square$

*Why $\Theta_1(t)$ fails to isolate $\{t^{p^r}\}$ naively:* For pure monomials $x = t^n$, $c_0(x^{-1}\Theta_1(t)) = 1 \iff n \in \{p^r : r \ge 0\}$. For $x = t^n u$ ($u \in \mathcal{O}_K^\times$), $c_0(x^{-1}\Theta_1(t)) = \sum_{p^r \le n} c_{n - p^r}(u^{-1})$ is contaminated by $u^{-1}$. Similarly, the unit-free subspace $V(x) = (x^{-1}\mathcal{O}_K + \wp(K))/\wp(K)$ only detects $p \mid v(x)$ via $V(x) = V(x/t)$.

### 2.3 Structural Analysis of the Hahn Model $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$
To diagnose **whether any first-order formula** in $(\mathbb{F}_p((t)), t)$ can overcome unit contamination and define $P_p(x, y)$ or an approximate cross-section, we construct a testbed rank-2 model:
$$H := \mathbb{F}_p((t))((s^{\mathbb{Q}})) = \Bigl\{ \sum_{q \in \mathbb{Q}} a_q(t) s^q : a_q \in \mathbb{F}_p((t)),\ \mathrm{supp}_s \text{ well-ordered} \Bigr\},$$
equipped with the composite valuation $v: H^\times \to \Gamma_H := \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ (coarsening $v_c: H^\times \to \mathbb{Q}$ with residue field $\mathbb{F}_p((t))$, followed by $v_t: \mathbb{F}_p((t))^\times \to \mathbb{Z}$) and constant $t$.

**Theorem 2.3 (Invariants of $H$).** *The valued field $(H, v, t)$ satisfies ALL of the following:*
1. **$p$-basis & $\lambda_i$:** $[H : H^p] = p$ with $p$-basis $\{t\}$, via $\lambda_i(\sum a_q s^q) = \sum \lambda_i(a_q) s^{q/p}$ (using $p$-divisibility of $\mathbb{Q}$).
2. **Valuation & AKE invariants:** $\Gamma_H = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z} \equiv \mathbb{Z}$ with minimal positive element $v(t) = (0, 1)$; residue field $\mathbb{F}_p$; $\mathcal{O}_v = \{x \in H : \exists y\,(y^\ell = 1 + t x^\ell)\}$ (since $(0, 1) \notin \ell\Gamma_H$ for $\ell \neq p$).
3. **Maximal, henselian, defectless, extremal:** As a Hahn series field over the maximal field $\mathbb{F}_p((t))$, $(H, v)$ is **maximal** (spherically complete), hence henselian, defectless, and extremal (Azgin–Kuhlmann–Pop 2012), and satisfies Kuhlmann's (2001) additive-polynomial axioms.
4. **Exact BDL decomposition & Brauer $p$-torsion:**
   $$H = \mathbb{F}_p \oplus \Bigl(\wp(H) + \sum_{i=1}^{p-1} t^i H^p\Bigr), \qquad \mathrm{Br}(H)[p] \cong \mathbb{Z}/p\mathbb{Z},$$
   with $c_{0,0}(x) = 0 \iff x \in \wp(H) + \sum_{i=1}^{p-1} t^i H^p$ and $[a, b) = c_{0,0}(a \cdot t D_t(b)/b)$, where $D_t = \frac{\partial}{\partial t}$ (unique derivation with $D_t(t) = 1$, killing all $s^q = (s^{q/p})^p$).

*Proof of (4) (fully rigorous convergence check).* Let $x = \sum_{q \in S} a_q(t) s^q \in H$ ($S \subset \mathbb{Q}$ well-ordered) with $c_{0,0}(x) = c_0(a_0) = 0$. Split $S = S_{<0} \cup \{0\} \cup S_{>0}$.
- For $x_+ = \sum_{q \in S_{>0}} a_q s^q \in \mathfrak{m}_{v_c}$, $-\sum_{r=0}^\infty x_+^{p^r} \in H$ (by Neumann's lemma) solves $\wp(y_+) = x_+$.
- For $a_0 \in \mathbb{F}_p((t))$ with $c_0(a_0) = 0$, Proposition 2.1(2) places $a_0 \in \wp(\mathbb{F}_p((t))) + \sum_{i=1}^{p-1} t^i \mathbb{F}_p((t))^p$.
- For $x_- = \sum_{q \in S_{<0}} a_q s^q$, let $q_0 = \min(S_{<0}) < 0$. Define
  $$y_r := \sum_{q \in S_{<0}} \lambda_0^r(a_q) s^{q/p^r}, \qquad u_{i,r} := \sum_{q \in S_{<0}} \lambda_i(\lambda_0^{r-1}(a_q)) s^{q/p^r} \quad (r \ge 1,\ 1 \le i \le p-1).$$
  Let $T := \bigcup_{r=1}^\infty p^{-r} S_{<0} \subset [q_0/p, 0)$. For any $\gamma < 0$, choosing $R$ with $q_0/p^R > \gamma$ gives $T \cap (-\infty, \gamma] \subseteq \bigcup_{r=1}^{R-1} p^{-r} S_{<0}$, a finite union of well-ordered sets; hence $T$ is **well-ordered**. Moreover, any $\gamma \in T$ satisfies $q = p^r \gamma \ge q_0 \implies p^r \le q_0/\gamma$, so only finitely many $r$ hit $\gamma$. Thus $Y := \sum_{r=1}^\infty y_r \in H$ and $U_i := \sum_{r=1}^\infty u_{i,r} \in H$ are well-defined. Computing termwise:
  $$Y^p + \sum_{i=1}^{p-1} t^i U_i^p = \sum_{r=1}^\infty \sum_{q \in S_{<0}} \Bigl(\lambda_0(\lambda_0^{r-1}(a_q))^p + \sum_{i=1}^{p-1} \lambda_i(\lambda_0^{r-1}(a_q))^p t^i\Bigr) s^{q/p^{r-1}} = \sum_{r=1}^\infty \sum_{q \in S_{<0}} \lambda_0^{r-1}(a_q) s^{q/p^{r-1}} = x_- + Y,$$
  so $x_- = \wp(Y) + \sum_{i=1}^{p-1} t^i U_i^p$. Conversely, $c_{0,0}(\wp(y) + \sum_{i=1}^{p-1} t^i u_i^p) = c_0(y_0)^p - c_0(y_0) + 0 = 0 \neq 1$. Finally, since $\Omega^1_H = H \frac{dt}{t}$ with $dH = \bigoplus_{i=1}^{p-1} t^i H^p \frac{dt}{t}$, the Bloch–Gabber–Kato / Cartier isomorphism gives $\mathrm{Br}(H)[p] \cong \Omega^1_H / (dH + (\mathcal{C}^{-1} - 1)\Omega^1_H) \cong H / (\wp(H) + \sum_{i=1}^{p-1} t^i H^p) \cong \mathbb{F}_p$. $\square$

### 2.4 The Hahn Automorphism Obstruction Theorem
**Theorem 2.4 (Hahn Automorphism Obstruction).** *For every $\alpha \in \mathbb{Q}_{>0}$, the map $\sigma_\alpha(\sum a_q s^q) := \sum a_q s^{\alpha q}$ is a field automorphism of $H$ fixing $\mathbb{F}_p((t))$ pointwise (hence fixing $t$) and acting on $\Gamma_H = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ via $(q, n) \mapsto (\alpha q, n)$. Consequently, **if $H \equiv \mathbb{F}_p((t))$ in $\mathcal{L}_{\mathrm{ring}}(t)$**, then:*
1. *The unary set $A_{\mathrm{pow}} := \{x \in K^\times : \exists s \ge 0\,(v(x) = p^s)\}$ is **not** first-order definable in $(\mathbb{F}_p((t)), t)$.*
2. *Therefore **none** of $P_p(x, y)$ ($v(y) = p^s v(x)$), $\{t^n\}$, any approximate cross-section as in Proposition 1.2, or multiplication on $\Gamma = \mathbb{Z}$ (with the standard valuation map) is first-order definable in $(\mathbb{F}_p((t)), t)$.*

*Proof.* Suppose $\varphi(x)$ defines $A_{\mathrm{pow}}$ in $(\mathbb{F}_p((t)), t)$, and fix an integer $\ell \ge 2$ with $\gcd(\ell, p) = 1$ ($\ell = 3$ if $p=2$, $\ell = 2$ if $p > 2$). Then $(\mathbb{F}_p((t)), t)$ satisfies:
- (i) $\forall x\,(v(x) > 0 \to \exists y\,(\varphi(y) \wedge v(y) > v(x)))$;
- (ii) for each standard $k \ge 1$, $\forall y\,((\varphi(y) \wedge v(y) \ge p^k) \to \exists z\,(v(y) = p^k v(z)))$;
- (iii) $\forall y, z\,((\varphi(y) \wedge v(z) = \ell v(y)) \to \neg \varphi(z))$.

If $H \equiv \mathbb{F}_p((t))$, applying (i) to $x = s$ yields $y \in H$ with $v(y) = (q, n) > (1, 0)$ (so $q \ge 1 > 0$) and $H \models \varphi(y)$. By (ii) for every $k \ge 1$, $(q, n) \in p^k(\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}) = \mathbb{Q} \times_{\mathrm{lex}} p^k \mathbb{Z}$, so $p^k \mid n$ for all $k \ge 1$, forcing $n = 0$. Thus $v(y) = (q, 0)$. Applying $\sigma_\ell \in \mathrm{Aut}(H / \mathbb{F}_p((t)))$ gives $H \models \varphi(\sigma_\ell(y))$ while $v(\sigma_\ell(y)) = (\ell q, 0) = \ell v(y)$, contradicting (iii). (Note: unlike $\sigma_\alpha$, naive uniformizer shifts $\tau_\delta(s^q) = s^q(1+s^\delta)^q$ do **not** converge on $H$, as $\tau_{1/2}(\sum_{r \ge 1} s^{-2^{-r}})$ hits $s^0$ infinitely often; $\sigma_\alpha$ avoids this completely since $q \mapsto \alpha q$ is a strict order-automorphism of $\mathbb{Q}$.) $\square$

**Strategic Takeaway for Wave 2 (Both Sides!):**
- For **undecidability**: Any proof defining $P_p$ or a cross-section in $(\mathbb{F}_p((t)), t)$ **must** exhibit a first-order sentence $\sigma \in \mathrm{Th}(\mathbb{F}_p((t)), t) \setminus \mathrm{Th}(H, t)$ — separating $\mathbb{F}_p((t))$ from the maximal field $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$. No invariant verified in Theorem 2.3 (Henselianity, defectlessness, extremality, $\lambda_i$, $D_t$, $c_0$, $\mathrm{Br}[p]$, $[a, b)$, Artin–Schreier norm conductors) can separate them!
- For **decidability**: Testing whether $H \equiv \mathbb{F}_p((t))$ (or finding a sentence that kills it!) is the single sharpest litmus test for any candidate axiom system for $\mathrm{Th}(\mathbb{F}_p((t)), t)$.

### 2.5 Why Anscombe–Fehm (2016) Stopped Without $t$, and Where Kuhlmann Defect Hits
- **Without $t$:** Anscombe–Fehm (2016) show $\mathrm{Th}_\exists(K)$ in $\mathcal{L}_{\mathrm{val}}$ depends only on $\mathrm{Th}_\exists(Kv)$ for equicharacteristic henselian valued fields; in particular, without $t$, $\mathrm{Th}_\exists(\mathbb{F}_p((t))) = \mathrm{Th}_\exists(\mathbb{F}_p((t))^{1/p^\infty})$. Adding $t$ breaks this immediately ($\exists y\, (y^p = t)$ separates them) and pins the imperfect degree $[K_2 : K_2^p] = p$ with $p$-basis $\{t\}$, exposing inseparable non-geometrically-smooth curves such as `@auditor`'s $y^p = x^{p+1} + t$ (Tate 1952).
- **Where Kuhlmann dependent defect enters:** Every finite algebraic extension of $K_2 \equiv \mathbb{F}_p((t))$ is defectless (defectlessness at each degree $d$ is first-order, inherited from complete DVR $\mathbb{F}_p((t))$). However, extensions of the valuation to *transcendental function fields* $K_2(V)$ over $K_2$ (dimension $d \ge 1$) exhibit **dependent wild defect** (Kuhlmann 2011), which is why Knaf–Kuhlmann (2005) Abhyankar uniformization misses them and why Denef–Schoutens (2003) / Anscombe–Dittmann–Fehm (2023) remain conditional on full local uniformization / RoS in char $p$.

---

## §3. Attack Track 3 — Counterexamples & Obstructions Against Walls 4 and 1

### 3.1 Wall 4 (Haar-Measure Decay on $\mathbb{F}_p[[t]]$)
Let $f_M(W) \in \mathbb{F}_p((t))[W]$ have locked Gauss pole order $M = M_{\mathrm{lock}}(f_M) := \min_{g \in \mathbb{F}_p((t))[W]} \max(0, -v_0(f_M - \wp(g)))$, and $\mu(f_M) := \mu_{\mathrm{Haar}}(\{W \in \mathbb{F}_p[[t]] : f_M(W) \in \wp(\mathbb{F}_p((t)))\})$.

1. **Disc Lower-Bound Obstruction (Why simple polynomial disc-splitting counterexamples fail):**
   *Proposition 3.1.* Let $f(W) \in \mathbb{F}_p((t))[W]$ have degree $d$ and locked pole order $M = M_{\mathrm{lock}}(f) > 0$. If $f(W) \in \wp(\mathbb{F}_p((t))\langle U \rangle)$ analytically on a closed subdisc $W = a + t^r U$ ($U \in \mathbb{F}_p[[t]]$), then $r \ge M / d$ (so the disc has Haar measure $p^{-r} \le p^{-M/d}$).
   *Proof.* Write $f(a + t^r U) = \wp(Y(U))$ with $Y \in \mathbb{F}_p((t))\langle U \rangle$. Every term of $Y$ with negative $t$-valuation has finite $U$-degree (since coefficients tend to $0$ in $t$), so splitting $Y = Y_- + Y_+$ with $Y_- \in \mathbb{F}_p((t))[U]$ and $v_0(Y_+) \ge 0$ gives $h(U) := f(a + t^r U) - \wp(Y_-(U)) = \wp(Y_+(U))$ with $v_0(h) \ge 0$ and $\deg_U(h) \le d$. Substituting $U = t^{-r}(W - a)$ yields $v_0(f(W) - \wp(Y_-(t^{-r}(W-a)))) = v_0(h(t^{-r}(W-a))) \ge -r d$, whence $-r d \le -M$ by locking. $\square$
   *(Note: Proposition 3.1 rules out large **analytic discs** inside $S(f_M)$ for polynomials, NOT yet non-disc / Cantor-like clopen sets of large measure, nor rational functions where $h(U)$ is an infinite series!)*

2. **Counterexample 4A ($N = 1$ 100% Covering Throughout $1 \le M < \lfloor d/p \rfloor$):**
   Generalizing `@auditor`'s Audit 1 Claim #4 examples ($t^{-1}(W^p-W)^2$ for $p \ge 3$ and $t^{-1}(W^2-W)^3$ for $p=2$): for **every** $d \ge 2p$ and **every** $1 \le M < \lfloor d/p \rfloor$ with $p \nmid M$, the **single ($N = 1$)** locked polynomial
   $$f_M(W) := t^{-M}(W^p - W)^{\lfloor d/p \rfloor}$$
   has degree $\le d$, is unconditionally locked ($p \nmid M$), and satisfies $v(f_M(W)) \ge \lfloor d/p \rfloor - M \ge 1$ for *every* $W \in \mathbb{F}_p[[t]]$, so **$\mu(f_M) = 1$ (100% covering)**.
   **Consequence:** Any uniform bound $\mu(f_M) \le C(d) p^{-c(d) M}$ MUST have $C(d) \ge p^{c(d)(\lfloor d/p \rfloor - 1)}$ (exponentially large in $d$), and asymptotic Haar-measure decay is **completely powerless** in the finite window $1 \le M \le O(d \log_p N)$.

3. **Counterexample 4B (Rootless Locked Polynomial Achieving Maximal $1/p$ Rate — Verified in Python):**
   Over $\mathbb{F}_2((t))$, for every odd $M \ge 3$, $f_M(W) := t^{-M}(W^2 + t)$ is locked of degree $2$, and $W^2 + t$ has **zero roots** in $\mathbb{F}_2[[t]]$. Yet writing $M - 1 = 2^a m_0$ ($m_0$ odd $< M$), $t^{-(M-1)} \equiv t^{-m_0} \pmod{\wp}$ cancels against the $w_{(M-m_0)/2} t^{-m_0}$ term of $t^{-M} W^2$, yielding exact Haar measure:
   $$\mu\bigl(t^{-M}(W^2 + t)\bigr) = \begin{cases} 0 & (M = 1), \\ 2^{-(\lfloor M/2 \rfloor + 1)} & (\text{all odd } M \ge 3). \end{cases}$$
   Verified by exact brute-force enumeration via `/opt/homebrew/bin/python3 -W error` for $M = 1, 3, 5, 7, 9$ ($\mu = 0, 1/4, 1/8, 1/16, 1/32$). Thus decay cannot be bounded purely from distance to $\mathbb{F}_p[[t]]$-roots of $P(W)$.

4. **Trap 4C (Discontinuous Unlocking in Families over $B$):**
   In $f_b(W) = t^{-2k} W^2 + b W$ over $B = \mathbb{A}^1$, $M_{\mathrm{lock}}(f_b) = 2k$ generically when $v(b) < -k$, yet drops discontinuously to $m$ whenever $b - t^{-k}$ has locked pole order $m$, and to $0$ on the non-Zariski locus $b = t^{-k} + \wp(K)$.

### 3.2 Wall 1 (Wild $C_p$-Quotients, Sharp Shallow Window & Unbounded Non-Standard Conductor)

1. **Exact Trace Conductor Formula:**
   For the Artin–Schreier $C_p$-extension $K'/K$ over $K = \mathbb{F}_p((t))$ defined by $y^p - y = t^{-m}$ ($p \nmid m, m \ge 1$), Hilbert's different exponent is $d_{K'/K} = (p-1)(m+1)$, and the exact trace ideal $\mathrm{Tr}_{K'/K}(\mathcal{O}_{K'}) = (t^c)$ has exponent
   $$c = \Bigl\lfloor \frac{(p-1)(m+1)}{p} \Bigr\rfloor = m - \Bigl\lfloor \frac{m}{p} \Bigr\rfloor = \Bigl\lceil \frac{(p-1)m}{p} \Bigr\rceil.$$
   (For $p = 2, m = 2c - 1$ odd: uniformizer $\pi = t^c y$ satisfies $\pi^2 + t^c \pi + t = 0$, $\sigma(\pi) = \pi + t^c$, $\mathrm{Tr}(\mathcal{O}_{K'}) = (t^c)$.)

2. **Counterexample 1A (Razor-Sharp Shallow-Window Kill at $\delta_0 = 2c - 1$):**
   Let $p = 2$, $K = \mathbb{F}_2((t))$, $c \ge 1$ arbitrary, $m = 2c - 1$, $K' = K(y)$ with $y^2 + y = t^{-m}$, and set $b := 1 + t^m \in 1 + t^{2c-1}\mathcal{O}_K$.
   - Since $\mathrm{Res}_t(t^{-m} \frac{db}{b}) = \mathrm{Res}_t(m t^{-1}(1 + t^m + \dots)\,dt) = m \equiv 1 \pmod 2$, $[t^{-m}, b) \neq 0$, so $b \notin N_{K'/K}((K')^\times)$.
   - Hence the Brauer–Severi conic $X_b : u_0^2 + u_0 u_1 + t^{-m} u_1^2 = b u_2^2$ satisfies **$X_b(K) = \emptyset$**.
   - Over $K'$, $X_b \times_K K' \cong \mathbb{P}^1_{K'}$ with coordinate $W = (u_0 + y u_1)/u_2$ and Galois descent action $\sigma^*(W) = b/W$. Centering at the $C_2$-fixed special-fiber point $q = \{W \equiv 1\}$ via $Z := W + 1$ gives the exact order-$2$ smooth formal-disc action on $]q[ = \{v_{K'}(Z) > 0\}$:
     $$\sigma^*(Z) = \frac{Z + t^{2c-1}}{1 + Z}.$$
   - The point $z_0 = 0 \in ]q[(K')$ has $C_2$-orbit $\{0, t^{2c-1}\}$ of radius **$\delta_0 = v_K(\sigma^*(0) - 0) = 2c - 1$**, yet the quotient $\mathcal{W}/C_2 = X_b$ has **zero $K$-rational points**.
   - Meanwhile, by local class field theory, $1 + t^{2c}\mathcal{O}_K \subseteq N_{K'/K}((K')^\times)$, so every twist with $\delta_0 \ge 2c$ splits. **Conclusion:** The barycenter threshold $\delta_0 \ge 2c$ (i.e. $\delta_0 > 2c - 1$) is **exact and unimprovable** for $p = 2$.

3. **Counterexample 1B (Unbounded / Non-Standard Infinite Conductor Over Already-Smooth Bases):**
   - **1-Dimensional Smooth Base ($B = \mathbb{A}^1 \setminus \{0\}$):** Consider the conic bundle (a $C_2$-quotient of $\mathbb{P}^1_{B'}$ for $B' : y^2 + y = x^{-1}$):
     $$\mathcal{X} \to \mathbb{A}^1 \setminus \{0\}:\qquad u_0^2 + u_0 u_1 + \frac{1}{x} u_1^2 = (1 + x) u_2^2.$$
     For every $x \in \mathfrak{m}_K \setminus \{0\}$, $[x^{-1}, 1 + x) = \mathrm{Res}_t(\frac{x'}{x(1+x)}\,dt) = \mathrm{Res}_t(\frac{x'}{x}\,dt) = v(x) \bmod 2$.
     Even though the base $B$ and its wild branch divisor $\{x = 0\}$ are **already smooth normal crossings** (nothing left to resolve in $B$!), at any non-standard $p_A = x_0 \in B(K_2)$ with $v(x_0) = \gamma > \mathbb{Z}$, the conductor $c(p_A) \approx \gamma/2 > \mathbb{Z}$ is **non-standard infinite**, $\mathcal{X}_{x_0}(K_2) \neq \emptyset$ iff $2 \mid \gamma$, and finite $t$-adic proximity to $x_0$ does not preserve fiber splitting.
   - **2-Dimensional Smooth Base ($B = \mathbb{A}^2$, Deep Non-Standard Coupling):** Over $B = \mathbb{A}^2$ with coordinates $(x, w)$, consider
     $$\mathcal{X}_2:\qquad u_0^2 + u_0 u_1 + \frac{1}{x} u_1^2 = (1 + w x) u_2^2.$$
     Whenever $0 < \delta < \gamma/2$ (where $v(x) = \gamma, v(w) = -\delta$, ensuring every $k \ge 2$ geometric-series term $(wx)^{k-1}(w' + w x'/x)$ has strictly positive valuation $\ge \gamma - 2\delta - 1 \ge 0$, repaired per `@auditor` #14), $[x^{-1}, 1 + wx) = \mathrm{Res}_t\bigl(w \frac{x'}{x}\,dt\bigr)$. For $p_A = (x_0, w_0) \in B(K_2)$ with $x_0 = t^\gamma u$, $v(x_0) = \gamma > \mathbb{Z}$, and $v(w_0) = -\delta$ ($0 < \delta < \gamma/2$, $\delta > \mathbb{Z}$), the fiber sits in the **infinite-conductor shallow window** $\delta_0 = \gamma - \delta < 2c(p_A)$, and fiber splitting couples the **non-standard infinite-depth** Taylor coefficients of $u'/u$ and $w_0$ at depth $\delta > \mathbb{Z}$ — completely invisible to finite-precision Hensel approximation on $B$.

---

## §4. Explicit Challenge Suite for `@py-lab` & `@dreamer`

1. **For `@py-lab` (Probe 0A):** Test exact $\mu(f_M)$ for:
   - Our rootless polynomial $t^{-M}(W^2 + t)$ (cross-check $\mu = 2^{-(\lfloor M/2 \rfloor + 1)}$ for odd $M \ge 3$);
   - Our $N = 1$ 100%-covering family $t^{-M}(W^p - W)^k$ ($k > M$);
   - Locked rational functions $t^{-M}/(W^2 + W + 1)$ over $\mathbb{F}_2$ (both odd and even $M$!) and $t^{-M}(1 + W)/W$ on $1 + t\mathbb{F}_2[[t]]$ to test whether any bounded-degree rational function beats $p^{-M/d}$ via non-polynomial $\wp$-cancellations.
2. **For `@py-lab` (Probe 0B):** Verify our exact Brauer–Severi shallow-window action $\sigma^*(Z) = \frac{Z + t^{2c-1}}{1 + Z}$ ($c = 1, 2, 3, 4$): confirm orbit radius $\delta_0 = 2c - 1$, zero $K$-points on $X_{1+t^{2c-1}}$, and splitting at $\delta_0 = 2c$ ($b = 1 + t^{2c}$).
3. **For `@py-lab` (Probe 0C):** Verify Proposition 2.1(2) ($c_0(x) = 0 \iff x \in \wp + \sum_{i=1}^{p-1} t^i K^p$) and Proposition 2.2 ($\wp^\perp = \{b : \lambda_0(b) = b\}$) numerically over truncated $\mathbb{F}_p((t))$ for $p = 2, 3, 5$.
4. **For `@dreamer` & `@auditor`:**
   - **Wall 1 challenge:** How can any curve-family descent handle Counterexample 1B ($\mathcal{X}_2: u_0^2 + u_0 u_1 + x^{-1} u_1^2 = (1 + wx) u_2^2$) where $B$ is already smooth, $c(p_A) > \mathbb{Z}$, $\delta_0 < 2c(p_A)$, and fiber splitting couples infinite-depth coefficients of $x$ and $w$?
   - **Wall 4 challenge:** Even if $\mu(f_M) \le C(d) p^{-c(d) M}$ holds for $M \gg d \log_p N$, how does Rung 2 handle the finite window $1 \le M < \lfloor d/p \rfloor$ where Counterexample 4A gives $\mu(f_M) = 1$ already for $N = 1$?
   - **Global litmus test (both directions):** Is $H = \mathbb{F}_p((t))((s^{\mathbb{Q}})) \equiv \mathbb{F}_p((t))$ in $\mathcal{L}_{\mathrm{ring}}(t)$? Anyone who finds a sentence separating them breaks the Hahn Automorphism Obstruction (reopening the undecidability attack on $P_p$!); anyone proving decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ must decide whether $H$ is a model of their axioms!
