# Track 3A ($d = 2$) Falsification & Structural Barrier Test for Model Completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$

*Exact zero-float verification script: [`scripts/test_track3a_falsify_d2.py`](scripts/test_track3a_falsify_d2.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*
*Labels: ✅ proved here · 🟡 sketch / finite verification / published input · ❌ disproved · ❓ open.*

---

## Executive Summary

Set $K := \mathbb{F}_p((t))$, $R := \mathbb{F}_p[[t]]$, $K_0 := \mathbb{F}_p(t)^h = K \cap \mathbb{F}_p(t)^{\mathrm{alg}}$, $R_0 := \mathbb{F}_p[t]^h = R \cap \mathbb{F}_p(t)^{\mathrm{alg}}$. By `TRACK3A_AND_FACEA_FALSIFY.md` Theorem 1.3 (unconditional via Artin Approximation/Popescu), $K_0 \preceq_\exists K$ and $K_0 \models \mathrm{Th}_{\forall\exists}(K, t)$, so any $d \ge 2$ algebraic family $V \to \mathbb{A}^1_{\mathbb{F}_p(t)}$ with $E_V := \{a \in R : V_a(K) = \emptyset\} \neq \emptyset$ and $E_V \cap R_0 = \emptyset$ **unconditionally refutes** model completeness of $\mathrm{Th}(K, t)$ in $\mathcal{L}_{\mathrm{val}}(t)$ and $\mathcal{L}_{\mathrm{val},\lambda}(t)$ (and refutes Kuhlmann's Open Problem 6).

| Result / Test | Status | Sharpest Finding |
|---|---|---|
| **Thm 1: Properness & Boundary-at-Infinity Necessity** | **✅ PROVED** (all $d \ge 0$) | For *any* projective completion $\overline{V} \supseteq V$ with $D := \overline{V} \setminus V$, $E_{\overline{V}} \subseteq E_V$ is $t$-adically **open**. Hence $E_V \cap \mathbb{F}_p[t] = \emptyset \implies D_{a^*}(K) \neq \emptyset$ for **every** $a^* \in E_V$. Proper / locally bounded-pole families always satisfy $E_V \neq \emptyset \implies E_V \cap \mathbb{F}_p[t] \neq \emptyset$. |
| **Thm 2: Uncountability of Infinite $\exists$-Sets** | **✅ PROVED** (all $d \ge 0$) | Every infinite $\exists$-definable $S \subseteq K$ in $\mathcal{L}_{\mathrm{val},\lambda}(t)$ has $|S| = 2^{\aleph_0}$. **Kills** direct Christol / Cartier-finiteness or Pheidas-style polynomial-height encodings: neither $\mathbb{F}_p[t]$, $\mathbb{F}_p(t)$, nor $R_0$ is $\exists$-definable, and any counterexample must have $|S_V \cap B| = 2^{\aleph_0}$ on every ball $B$. |
| **Thm 3: Smooth-Pole Solvability Lemma** | **✅ PROVED** (all $d \ge 1$) | For any AS family $Y^p - Y = P_a(X)/Q_a(X)$, if $Q_a(X) = 0$ has a smooth $K$-point $x^*$ with $P_a(x^*) \neq 0$, then $V_a(K) \neq \emptyset$ (3-line Hensel proof). Every $K$-zero of $Q_{a^*}$ ($a^* \in E_V$) must be singular ($\nabla Q_{a^*} = 0$) or a base point ($P_{a^*} = Q_{a^*} = 0$). |
| **Thm 4: Minimal Pole-Order Blowup & $G_\delta$ Topology** | **✅ PROVED** (all $d \ge 0$) | $E_V = \bigcap_{m \ge 0} U_m$ is always $G_\delta$ ($U_m$ open), and $a^* \in E_V \implies \lim_{a \to a^*} m_V(a) = +\infty$ uniformly, where $m_V(a) := \min\{m \ge 0 : V_a(t^{-m} R) \neq \emptyset\}$. |
| **Direction 1: Non-anisotropic $d = 2$ AS surfaces ($F2', F4a, G3$)** | **✅ PROVED; ❌ no counterexample** | $V_a^{(F4a)}$ (non-anisotropic deformation of $V_a^{\mathrm{surf}}$) has exact clopen empty ratio $3/8$ at $M = 1$ (hits $\mathbb{F}_2[t]$) and is $16/16$ solvable across $K^2$ at $M = 2$. $V_a^{(G3)} : Y^2+Y = \frac{t}{X_1^2+(a^3+t)X_2^2}+1$ achieves $E_{G3}$ uncountable, compact, perfect, nowhere dense, **disjoint from all $\mathbb{F}_2(t)$** ✅ with $m_{G3}(a) \ge \lceil v(\lambda_1(a^3+t))/2\rceil \to \infty$, yet $R_0 \cap E_{G3}$ is dense in $E_{G3}$ via cubic Hensel roots ✅. |
| **Existence of $d = 2$ counterexample ($E_V \neq \emptyset = E_V \cap R_0$)** | **❓ OPEN** | Pinpointed to a non-$\lambda$-algebraic closed/Cantor or $\forall$-definable transcendental singleton inside a singular/inseparable boundary stratum where $m_V(a) \to \infty$ along every algebraic sequence $a_k \to a^*$ without vanishing of any finite-depth $\lambda$-polynomial. |

---

## 1. Four Unconditional Structural Obstructions (Direction 2)

Every result in this section is **100% unconditional** (uses neither RoS nor model completeness) and holds in **all dimensions** $d \ge 0$. First note that $K/\mathbb{F}_p(t)$ is separable (since $\{1, t, \dots, t^{p-1}\}$ is $K^p$-linearly independent, so $K$ and $\mathbb{F}_p(t)^{1/p}$ are linearly disjoint over $\mathbb{F}_p(t)$); hence every element of $K$ algebraic over $\mathbb{F}_p(t)$ is separably algebraic, giving $K_0 = K \cap \mathbb{F}_p(t)^{\mathrm{alg}}$ and $R_0 = R \cap \mathbb{F}_p(t)^{\mathrm{alg}}$ ✅.

### 1.1 Theorem 1 (Boundary-at-Infinity & Properness Obstruction) ✅

Let $V \subseteq \mathbb{A}^1 \times \mathbb{A}^n$ be any affine algebraic family over $\mathbb{F}_p(t)$, and let $\overline{V} \subseteq \mathbb{A}^1 \times \mathbb{P}^n$ be any projective completion with closed boundary $D := \overline{V} \setminus V$. Set $S_V := R \setminus E_V$ and $S_{V, m} := \{a \in R : V_a(t^{-m} R) \neq \emptyset\}$.

1. **Properness / Compactness:** $\mathbb{P}^n(K)$ is $t$-adically compact, so $\overline{V}(K) \cap (R \times \mathbb{P}^n(K))$ is compact, hence its projection $S_{\overline{V}} = \{a \in R : \overline{V}_a(K) \neq \emptyset\}$ is closed in $R$. Thus **$E_{\overline{V}} = R \setminus S_{\overline{V}}$ is $t$-adically open** in $R$, with $E_{\overline{V}} \subseteq E_V$.
2. **Boundary-at-Infinity Necessity:** If $a^* \in E_V$ satisfies $D_{a^*}(K) = \emptyset$, then $\overline{V}_{a^*}(K) = V_{a^*}(K) \cup D_{a^*}(K) = \emptyset$, so $a^* \in E_{\overline{V}} \subseteq \operatorname{int}(E_V)$. Consequently:
   - For **every proper/projective** family $\overline{V} \to \mathbb{A}^1$, $E_{\overline{V}} \neq \emptyset \implies E_{\overline{V}} \cap \mathbb{F}_p[t] \neq \emptyset$ (density of $\mathbb{F}_p[t]$ in $R$).
   - More generally, if $V$ has **locally uniformly bounded pole order** on an open ball $B \ni a^*$ (i.e. $S_V \cap B = S_{V, M} \cap B$ for one $M$, as occurs for anisotropic poles in `TRACK3A_AND_FACEA_FALSIFY.md` §2.4), then $S_V \cap B$ is compact, so $E_V \cap B$ is open and hits $\mathbb{F}_p[t]$.
   - **Necessary condition for empty interior or $E_V \cap \mathbb{F}_p[t] = \emptyset$:** For **every** $a^* \in E_V$, $D_{a^*}(K) \neq \emptyset$ in *every* projective completion $\overline{V}$ of $V$. ∎

### 1.2 Theorem 2 (Uncountability of Infinite $\exists$-Sets — Killing Direct Christol/Diophantine Encodings) ✅

**Theorem 2.** *Every infinite $\exists$-definable subset $S \subseteq K$ in $\mathcal{L}_{\mathrm{val}}(t)$ or $\mathcal{L}_{\mathrm{val},\lambda}(t)$ has cardinality $2^{\aleph_0}$. In particular, no countably infinite subset of $K$ — including $\mathbb{F}_p[t]$, $\mathbb{F}_p(t)$, $R_0 = \mathbb{F}_p[t]^h$, $\{t^n : n \ge 0\}$, and $\{t^{p^n} : n \ge 0\}$ — is $\exists$-definable in $(K, v_t, t)$.*

*Proof.*
1. By $v(u) \ge 0 \iff \exists w\,(w^p - w = t u^p)$, $u \neq 0 \iff \exists z\,(uz = 1)$, and $u = \sum_{j=0}^{p-1} t^j \lambda_j(u)^p$, $S = \pi_1(V(K))$ for an affine variety $V \subseteq \mathbb{A}^1 \times \mathbb{A}^n$ over $F := \mathbb{F}_p(t)$.
2. Let $W := \overline{V(K)}^{\mathrm{Zar}} \subseteq V$ (reduced over $F$). Since $\pi_1(V(K)) = S$ is infinite, some $F$-irreducible component $W_0$ of $W$ has $\pi_1(W_0(K))$ infinite, so $r := \dim W_0 \ge 1$ and $\pi_1|_{W_0} : W_0 \to \mathbb{A}^1_F$ is dominant.
3. **$W_0$ is geometrically reduced over $F$:** Let $I \subseteq F[X]$ be the prime ideal of $W_0$. For any $e \ge 1$ and $g \in F^{1/p^e}[X]$ with $g^{p^e} \in I$, expand $g = \sum_{k=0}^{p^e-1} t^{k/p^e} h_k$ ($h_k \in F[X]$). Then $\sum_{k=0}^{p^e-1} t^k h_k(P)^{p^e} = g^{p^e}(P) = 0$ for all $P \in W_0(K)$. Since $\{1, t, \dots, t^{p^e-1}\}$ is $K^{p^e}$-linearly independent, $h_k(P) = 0$ on $W_0(K)$, hence $h_k \in I$ by Zariski density of $W_0(K)$ in $W_0$, so $g \in I \cdot F^{1/p^e}[X]$. Thus $I \cdot F^{\mathrm{perf}}[X]$ is radical, so $W_0$ is geometrically reduced.
4. Hence $(W_0)_{\mathrm{sm}}$ is nonempty Zariski open over $F$ and meets the Zariski-dense set $W_0(K)$ at some $P_0 \in (W_0)_{\mathrm{sm}}(K)$. By the $t$-adic Implicit Function Theorem, there is an analytic immersion $\varphi : R^r \hookrightarrow (W_0)_{\mathrm{sm}}(K) \subseteq V(K)$ near $P_0$.
5. Because $\pi_1|_{W_0}$ is dominant on the $F$-irreducible variety $W_0$, it is dominant on every irreducible component of $W_0 \times_F K$ (as $\operatorname{Aut}(\bar{F}/F)$ acts transitively on geometric components). Since $\mathcal{O}_{W_0, P_0}$ embeds into $\widehat{\mathcal{O}}_{W_0, P_0} \cong K[[u_1, \dots, u_r]]$, $\pi_1 \circ \varphi$ cannot be constant on $R^r$. Restricting to an affine line $s \mapsto u_0 + sv$ ($s \in t^M R$) yields a nonconstant convergent power series $f(s) \in K[[s]]$ with $f(t^M R) \subseteq S$. By Strassmann's Weierstrass Preparation Theorem over the complete DVR $K$, every fiber of $f$ on $t^M R$ is finite; hence $|S| \ge |f(t^M R)| = |t^M R| = 2^{\aleph_0}$. ∎

**Consequences for Mechanism (b) (Christol's Theorem / Cartier Orbits / Diophantine Tests) ✅:**
- By Christol's theorem, $a \in R_0 \iff$ the Cartier $p$-kernel of $a$ is finite. One cannot directly encode "$a \in R_0$" as $S_V$ (making $E_V = R \setminus R_0$), because $R_0$ is countable and Theorem 2 forbids $S_V = R_0$ unconditionally!
- Equally, unlike the *global* function field $\mathbb{F}_p(t)$ (where Pheidas 1991 uses the product formula across all places to existentially define $p$-power relations), in the *local* field $\mathbb{F}_p((t))$ no existential formula can restrict auxiliary variables to $\mathbb{F}_p[t]$, $\mathbb{F}_p(t)$, or $R_0$.
- Therefore, in **any** counterexample $E_V \neq \emptyset = E_V \cap R_0$, the solvable locus $S_V = R \setminus E_V$ must not only cover $R_0$, it must contain $2^{\aleph_0}$ transcendental elements inside **every** open ball $B \subseteq R$ (apply Theorem 2 to $S_V \cap B$, which is $\exists$-definable and contains infinite $R_0 \cap B$).

### 1.3 Theorem 3 (Smooth-Pole Solvability Lemma for Artin–Schreier Hypersurfaces) ✅

**Theorem 3.** *Let $V_a : Y^p - Y = P_a(X)/Q_a(X)$ ($X = (X_1, \dots, X_d)$, $d \ge 1$) over $K = \mathbb{F}_p((t))$. If for a given $a \in R$, $Q_a(X) = 0$ has a smooth $K$-point $x^* \in K^d$ ($\nabla_X Q_a(x^*) \neq 0$) with $P_a(x^*) \neq 0$, then $V_a(K) \neq \emptyset$.*

*Proof.* Choose $i$ with $\partial_{X_i} Q_a(x^*) \neq 0$, fix $X_j = x_j^*$ ($j \neq i$), and set $Y := t^{-m}$ with $m \in \mathbb{Z}_{>0}$ satisfying $pm + v(P_a(x^*)) > 2 v(\partial_{X_i} Q_a(x^*))$ and $pm + v(P_a(x^*)) > v(\partial_{X_i} P_a(x^*)) + v(\partial_{X_i} Q_a(x^*))$. Define $G(X_i) := Q_a(X) - P_a(X)/(t^{-pm} - t^{-m})$. Then $v(G(x_i^*)) = pm + v(P_a(x^*)) > 2 v(G'(x_i^*)) = 2 v(\partial_{X_i} Q_a(x^*))$. By Hensel's Lemma, $G(X_i) = 0$ has a root $x_i \in K$ near $x_i^*$ with $P_a(x) \neq 0$ (hence $Q_a(x) \neq 0$), yielding $(x, t^{-m}) \in V_a(K)$. ∎ *(Verified on 24 exact Hensel witnesses in Test 1, `prec` up to $34$.)*

**Corollary (Singular / Base-Point Polar Wall) ✅:** For an AS surface $V_a : Y^p - Y = P_a(X_1, X_2)/Q_a(X_1, X_2)$ to have $a^* \in E_V$ with $Q_{a^*}$ **non-anisotropic**, every $K$-zero of $Q_{a^*}$ must be either **singular** ($\nabla Q_{a^*} = 0$, e.g. inseparable or multiplicity $\ge 2$) or a **base point** ($P_{a^*} = Q_{a^*} = 0$). (If $P_{a^*}, Q_{a^*}$ cross transversely at a base point, $P_{a^*}/Q_{a^*}$ hits all of $K$ locally, forcing $V_{a^*}(K) \neq \emptyset$.)

### 1.4 Theorem 4 ($G_\delta$ Structure, Minimal Pole-Order Blowup, & Cantor–Bendixson Dichotomy) ✅

For any affine $V \subseteq \mathbb{A}^1 \times \mathbb{A}^n$, each $S_{V, m} = \{a \in R : V_a(t^{-m} R) \neq \emptyset\}$ is compact (closed), so $U_m := R \setminus S_{V, m}$ is open and $E_V = \bigcap_{m=0}^\infty U_m$ is a **$G_\delta$** subset of $R$. Define the minimal pole order $m_V(a) := \min\{m \ge 0 : V_a(t^{-m} R) \neq \emptyset\}$ for $a \in S_V$ (and $+\infty$ for $a \in E_V$).

- **Uniform Pole Blowup ✅:** For every $a^* \in E_V$ and every $M \ge 0$, $U_M$ is an open neighborhood of $a^*$ on which $m_V(a) > M$; hence $\lim_{a \to a^*} m_V(a) = +\infty$ uniformly, and along **every** algebraic sequence $a_k \in R_0$ with $a_k \to a^*$ we have $m_V(a_k) \to +\infty$.
- **Cantor–Bendixson Topology on $\lambda$-Strata ✅ / 🟡:** Under uniform F-finite resolution (`TRACK3A_AND_FACEA_FALSIFY.md` §1.1, unconditional in total dim $\le 3$ modulo 🟡 imperfect-base uniformity of Cossart–Piltant), $E_V \cap C_i(K)$ is **closed** in each $\lambda$-stratum $C_i(K)$. Since $R_0 \cap C_i$ is dense in $C_i(K)$ (Lemma 1.2 ✅), any nonempty closed $E \subseteq C_i(K)$ with $E \cap R_0 = \emptyset$ has empty interior in $C_i(K)$, and by Cantor–Bendixson must be either:
  - **Type I (Isolated transcendental point):** $E \cap B = \{a^*\}$ on a clopen ball $B \ni a^*$, making $a^* \in R \setminus R_0$ a **$\forall$-definable transcendental singleton** in $(K, v_t, t)$ (note: $(K, v_t, t)$ is rigid — every field automorphism fixing $t$ preserves $\mathcal{O}_K = \{u : \exists w\,(w^p - w = tu^p)\}$, hence is continuous and fixes dense $\mathbb{F}_p(t)$, hence is the identity — so rigidity alone does *not* rule out a definable transcendental singleton; only model completeness / $K_0 \preceq K$ would!); or
  - **Type II (Perfect nowhere-dense / Cantor set avoiding $R_0$):** contains a nonempty perfect compact nowhere-dense set $P \subseteq C_i(K) \setminus R_0$. Topologically, such sets are abundant in the Cantor space $R$ (removing open balls $B(r_n, \varepsilon_n)$ with $\sum \mu(B_n) < 1/2$ around the countable set $R_0 = \{r_n\}$ leaves a compact nowhere-dense set of Haar measure $\ge 1/2$ completely disjoint from $R_0$ ✅). Thus **closedness on $\lambda$-strata alone does NOT obstruct a counterexample** — the obstruction must be *algebraic/definability-theoretic*, not purely topological!

### 1.5 Baire Category & Separable Projection Criterion (Unconditional) ✅

Even *without* assuming RoS or closedness of $E_V$ on $\lambda$-strata, Theorem 2 + Baire Category sharpens the structure of $S_V = R \setminus E_V$:

- **Separable Component $\implies$ Interior ✅:** In the proof of Theorem 2, let $W_0$ be an $F$-irreducible component of $\overline{V(K)}^{\mathrm{Zar}}$ dominating $\mathbb{A}^1_F$. If the projection $\pi_1|_{W_0} : W_0 \to \mathbb{A}^1_F$ is **separable** (i.e. $d\pi_1 \neq 0$ at the generic point of $W_0$), then $d(\pi_1 \circ \varphi) \neq 0$ at a generic smooth $K$-point $P_0 \in (W_0)_{\mathrm{sm}}(K)$, so by the 1-variable $t$-adic Inverse Function Theorem, $\pi_1(W_0(K)) \subseteq S_V$ contains a **nonempty $t$-adic open ball** in $R$.
- **Consequence for Dense $E_V$ ✅:** Therefore, $E_V$ can be *dense* on an open ball $B \subseteq R$ (i.e. $S_V \cap B$ has empty interior in $B$) **only if** every dominant component $W_0$ of $\overline{V(K) \cap \pi_1^{-1}(B)}^{\mathrm{Zar}}$ has **inseparable** projection $\pi_1|_{W_0}$ ($dX_0 = 0$ in $\Omega^1_{F(W_0)/F}$, so $X_0 \in F \cdot F(W_0)^p$).
- **Why Christol / Diophantine / Mahler Attacks Fail Directly ✅:**
  1. *No direct Christol test:* By Christol's theorem, $a \in R_0 \iff$ the Cartier $p$-kernel of $a$ is finite. Encoding "$a \notin R_0$" as $E_V$ requires $S_V = R_0$, which is **unconditionally impossible** by Theorem 2 (since $R_0$ is countable).
  2. *No Roth-style rational approximation gap in char $p$:* Unlike $\mathbb{Q}_p$ / $\mathbb{R}$, Roth's theorem fails in $\mathbb{F}_p((t))$ (Mahler's algebraic element $a^* = \sum_{k \ge 0} t^{p^k} \in R_0$ satisfies $a^{*p} - a^* + t = 0$ yet has irrationality exponent $p$, and $R_0$ contains algebraic series of arbitrarily large approximation exponent — e.g. $a^{*p^e} - a^* + t = 0$ has exponent $p^e$ ✅). Moreover, by Theorem 2, auxiliary variables cannot be restricted to $\mathbb{F}_p[t]$ to test rational approximation height.
  3. *Closure of $R_0$ under finite-depth algebraic/Cartier equations:* Any fixed algebraic family $V_a$ over $\mathbb{F}_p(t)$ has bounded degree $D$ and cannot iterate $\lambda_j$ unboundedly; any finite-depth $\lambda$-polynomial equation $H(\lambda^{(m)}(a)) = 0$ has $R_0$ dense in its zero locus (Lemma 1.2 ✅).

---

## 2. Direction 1: Explicit Non-Anisotropic $d = 2$ Surface Stress Tests

Guided by Theorems 1–3, we tested four concrete non-anisotropic $d = 2$ surface families over $\mathbb{F}_2((t))$ designed to defeat Theorem 3 via identically inseparable denominators ($\nabla Q_a \equiv 0$). All exact verifications are in `/tmp/opencode/swarm_run3/track3a_falsify_d2.py` (Tests 1–7, pure `int`/`Fraction`, zero floats).

### 2.1 Smooth Pole vs Moving Inseparable Pole ($V_a^{(F2')}$) ✅

- **Test 1 (Smooth non-anisotropic pole):** On $V_a : Y^2 + Y = \frac{1}{X_1^2 + X_1 X_2 + t X_2^2 + a(X_1 + X_2)} + 1$, the smooth $K$-zero $(0, 0)$ triggers Theorem 3 for every $a \neq 0$ ($\partial_{X_1} Q_a(0, 0) = a \neq 0$); Test 1 constructs and verifies 24 exact Hensel solutions for $v(a) \in \{0, \dots, 5\}$ up to precision $t^{34}$ via $Y = t^{-(v(a)+1)}$.
- **Test 2 (Moving inseparable pole $V_a^{(F2')}$):**
  $$V_a^{(F2')} : \quad Y^2 + Y \;=\; \frac{t}{(X_1 + a X_2)^2 + t(X_1 X_2 + t)^2} + 1.$$
  Here $\nabla Q_a \equiv 0$, and $Q_a = 0$ has $K$-roots iff $a \in t(K^\times)^2$ (uncountable nowhere-dense locus). Yet $(X_1, X_2) = (t^2, 0)$ gives $Q_a(t^2, 0) = t^3 + t^4$ *independently of $a$*, and $\frac{t}{t^3+t^4} + 1 = t^{-2} + t^{-1} + t + \dots \in \wp(K)$ (verified for all 64 classes mod $t^6$), so $E_{F2'} = \emptyset$.

### 2.2 Non-Anisotropic Deformation $V_a^{(F4a)}$ of $V_a^{\mathrm{surf}}$ (`TRACK3A_AND_FACEA_FALSIFY.md` §2.4) ✅

Replacing $X_2^2 + t$ by $X_2^2 + a$ in the wild surface $V_a^{\mathrm{surf}}$ (where global linear duality already failed) gives:
$$V_a^{(F4a)} : \quad Y^2 + Y \;=\; \frac{1}{a\big((X_1^2 + t X_1)^2 + t(X_2^2 + a)^2\big)} + 1.$$
Here $\nabla Q_a \equiv 0$; $Q_a$ is **non-anisotropic** precisely on $a \in K^2$ ($X_1 \in \{0, t\}, X_2 = \sqrt{a}$) and anisotropic off $K^2$.
- **Exact $M = 1$ classification ($v(a) = 1$, anisotropic sphere, Test 4) ✅:** Write $a = t(1 + c_1 t + c_2 t^2 + c_3 t^3 + c_4 t^4 + \dots)$. Since $v(a) = 1$ is odd, $v(X_2^2 + a) = \min(2v(X_2), 1) \le 1$, so $v(t(X_2^2+a)^2) \in \{\dots, -3, 1, 3\}$ never cancels with the even valuation $v((X_1^2+tX_1)^2)$. Hence $v(Q_a) \le 3$ and $v(a Q_a) \le 4$ unconditionally. For $\frac{1}{aQ_a} + 1 \in \wp(K)$ we must have $v(aQ_a) \ge 0$, forcing $v(X_1) \ge 0$ and $v(X_2) \ge 0$ ($X_1, X_2 \in R$):
  - *Stratum A ($v(X_1) = 0$):* $v(Q_a) = 0 \implies v(a Q_a) = 1$ (odd pole $-1 \implies \notin \wp(K)$).
  - *Stratum B ($v(X_1) \ge 1, v(X_2) = 0$):* $(X_2^2 + a)^2 = 1 + t^2 + O(t^4)$ and $(X_1^2+tX_1)^2 = O(t^6)$, so $a Q_a = t^2(1 + c_1 t + (c_2+1)t^2 + O(t^3))$, giving $\frac{1}{aQ_a} + 1 = t^{-2} + c_1 t^{-1} + (c_1 + c_2) + O(t)$, which lies in $\wp(K)$ iff $(c_1, c_2) = (1, 1)$.
  - *Stratum C ($v(X_1) \ge 1, v(X_2) \ge 1$):* Write $X_2 = w_0 t + O(t^2)$ and $(X_1^2 + tX_1)^2 = s t^6 + O(t^8)$ ($s, w_0 \in \mathbb{F}_2$ free). Then $Q_a = t^3(1 + (c_1+w_0)t^2 + s t^3 + c_2 t^4 + O(t^5))$, so $a Q_a \bmod t^9$ (which determines $\frac{1}{aQ_a} \bmod t$) depends **exclusively** on $(c_1, c_2, c_3, c_4) \in \mathbb{F}_2^4$ and $(s, w_0) \in \mathbb{F}_2^2$.
  - Exhaustive exact evaluation over all $16$ balls mod $t^6$ yields **$10/16$ solvable, $6/16 = 3/8$ empty** (exact empty $(c_1, c_2, c_3, c_4)$: $(1,0,0,0), (0,1,0,0), (1,0,1,0), (0,1,1,0), (1,0,0,1), (1,0,1,1)$). Thus $E_{F4a} \cap \{v(a)=1\}$ is **clopen** with non-power-of-$2$ measure $3/8$ (global linear duality fails just as on $V_a^{\mathrm{surf}}$, yet $E_{F4a}$ immediately hits $\mathbb{F}_2[t]$, e.g. $a = t + t^2$).
- **Crossing the non-anisotropic locus $K^2$ at $M = 2$ (Tests 3–4) ✅:** Exhaustive exact witnesses solve all **$16/16$** balls $a = t^2(1 + \dots) \bmod t^7$ (including $a = t^2, t^2 + t^4, t^2 + t^6 \in K^2$, e.g. $a = t^2$ solved by $(X_1, X_2) = (t^3 + t^4, t + t^3 + t^4)$). Entering the singular zero locus $a \in K^2$ *creates* solutions rather than trapping a transcendental empty set.

### 2.3 Sharpest Empty-Interior $d = 2$ Surface $V_a^{(G3)}$ (Disjoint from ALL $\mathbb{F}_2(t)$!) ✅

$$V_a^{(G3)} : \quad Y^2 + Y \;=\; \frac{t}{X_1^2 + (a^3 + t) X_2^2} + 1 \qquad (a \in \mathbb{F}_2[[t]]).$$
1. **Exact characterization of $E_{G3}$ ✅:** Write $a^3 + t = u_0^2 + t u_1^2$ ($u_i = \lambda_i(a^3 + t)$). If $u_1 = 0$, then $X_1^2 + (a^3+t)X_2^2 = (X_1 + u_0 X_2)^2 \in K^2$, so $\frac{t}{X_1^2+(a^3+t)X_2^2} \in t K^2$ has odd valuation and $+1 \notin \wp(K)$ (if $v > 0$, $c_0 = 1$; if $v < 0$, negative odd valuation $\notin \wp(K)$). If $u_1 \neq 0$, $(X_1, X_2, Y) = (u_0/u_1, 1/u_1, 0)$ solves $V_a^{(G3)}$. Expanding $a = a_0^2 + t a_1^2$ gives $u_1 = a_1(a_0^2 + t a_1^2) + 1 = a \cdot \lambda_1(a) + 1$, hence:
   $$E_{G3} \;=\; \{a \in R : a^3 + t \in \mathbb{F}_2[[t^2]]\} \;=\; \{a \in R : a \cdot \lambda_1(a) = 1\}.$$
2. **Cantor topology & complete avoidance of $\mathbb{F}_2(t)$ (Test 5) ✅:** For every $a_0 \in 1 + tR$, the cubic $t a_1^3 + a_0^2 a_1 + 1 = 0$ has simple root $a_1 \equiv 1 \pmod t$, hence a unique Hensel root $a_1(a_0) \in 1 + tR$, yielding $a = a_0^2 + t a_1^2 = 1/a_1 \in E_{G3}$. Thus $E_{G3} \cong 1 + tR$ is **uncountable, compact, perfect, and nowhere dense** (with non-anisotropic double pole at every $a \in E_{G3}$). Moreover, **$E_{G3} \cap \mathbb{F}_2(t) = \emptyset$**: if $a = P/Q \in \mathbb{F}_2(t)$ ($\gcd(P, Q) = 1$) had $(P/Q)^3 + t \in K^2$, then $Q(P^3 + t Q^3) \in \mathbb{F}_2[t]^2$ with $\gcd(Q, P^3 + tQ^3) = 1$, forcing $Q = U^2$ and $P^3 + t U^6 = V^2$; differentiating in char $2$ gives $P^2 P' + U^6 = 0 \implies P \mid U \implies P \mid Q \implies P = 1$, and then $1 + t U^6 = V^2 \implies U^6 = 0$, impossible! *(Confirmed on all $2048$ rationals $\deg P, Q \le 5$ with $Q(0) = 1$ in Test 5.)*
3. **Explicit linear pole-order blowup (Theorem 4, Test 7) ✅:** For every $(X_1, X_2, Y) \in V_a^{(G3)}(K)$, $v(X_1^2 + (a^3+t)X_2^2)$ must be odd $\ge 1$, so $v(\text{denom}) = 2(v(u_1)+v(X_2))+1$ and $v(Y) = -(v(u_1)+v(X_2))$; adding $-v(X_2)$ yields $2\max(-v(X_2), -v(Y)) \ge v(u_1)$, hence **$m_{G3}(a) \ge \lceil v(\lambda_1(a^3+t))/2 \rceil \to +\infty$** along every sequence $a_N \in \mathbb{F}_2[t]$ approaching $E_{G3}$ (e.g. $N = 14 \implies 4 \le m_{G3}(a_{14}) \le 8$).
4. **Why $E_{G3}$ STILL hits $R_0$ (Tests 5–6) ✅:** Taking any $a_0 \in 1 + t\mathbb{F}_2[t]$, the Hensel root $a = 1/a_1$ satisfies $a^3 + a_0^2 a^2 + t = 0$, so $a \in R_0 \setminus \mathbb{F}_2(t)$ (cubic algebraic!). Approximating transcendental $a_0^* = 1 + \sum_{n \ge 2} t^{n!}$ by truncations $a_{0, N} \in \mathbb{F}_2[t]$ gives algebraic $a_N \in R_0 \cap E_{G3}$ with $v(a_N - a^*) \ge 2N \to \infty$ (Test 6): **$R_0 \cap E_{G3}$ is dense in $E_{G3}$**.

### 2.4 Summary of Exact Zero-Float Verification Script (`track3a_falsify_d2.py`)

| Test | Target | Exact Result (`EXIT=0`, pure `int`/`Fraction`) |
|---|---|---|
| Test 1 | Smooth-pole Hensel lift (Thm 3) | 24/24 exact solutions ($v(a) \in \{0..5\}$, prec up to $t^{34}$) ✅ |
| Test 2 | Moving inseparable pole $V_a^{(F2')}$ | 64/64 solvable mod $t^6$; universal section $(t^2, 0)$ ✅ |
| Tests 3–4 | Non-anisotropic $V_a^{(F4a)}$ | $M=1$: exact clopen empty ratio $6/16 = 3/8$; $M=2$: $16/16$ solvable across $K^2$ ✅ |
| Test 5 | $V_a^{(G3)}$ avoidance of $\mathbb{F}_2(t)$ | 5 cubic $R_0$ witnesses (prec $t^{30}$); $0/2048$ rationals $\deg \le 5$ in $E_{G3}$ ✅ |
| Test 6 | $R_0$-density in $E_{G3}$ | $a_N \in R_0 \cap E_{G3}$ converges to transcendental $a^*$ with $v(a_N - a^*) \ge 2N$ ✅ |
| Test 7 | Pole blowup $m_{G3}(a_N) \to \infty$ | Verified $\lceil v(u_1)/2 \rceil \le m_{G3}(a_N) \le v(u_1)$ for $N = 4, \dots, 14$ ✅ |

---

## 3. Diagnosis of the Barrier & Exact Surviving Frontier (Direction 2)

Every $d = 2$ construction tested — smooth poles, moving singular poles, deformed wild surfaces, and nonlinear Cartier-coupled poles — hit $R_0$ for one of two structural reasons:
1. **Interior / clopen collapse:** Off the singular/non-anisotropic locus, uniform pole bounds force $E_V$ to contain open balls (Theorem 1, exemplified by $V_a^{(F4a)}$ at $M = 1$), immediately hitting $\mathbb{F}_p[t]$.
2. **$\lambda$-stratum capture:** Whenever $E_V$ had empty interior (even avoiding *all* of $\mathbb{F}_p(t)$, as in $V_a^{(G3)}$!), the pole-blowup locus $m_V(a) = +\infty$ collapsed to a **finite-depth $\lambda$-algebraic equation** $H(\lambda^{(m)}(a)) = 0$, where Lemma 1.2 unconditionally forces $R_0 \cap E_V$ to be dense in $E_V$.

**Exact Surviving Question for Track 3A / Model Completeness at $d = 2$ ❓:**
Combining Theorems 1–4 with Lemma 1.2 sharpens the falsification problem to a razor's edge:
> Does there exist a $d = 2$ family $V \to \mathbb{A}^1_{\mathbb{F}_p(t)}$ (necessarily non-proper with $D_{a^*}(K) \neq \emptyset$, and for AS surfaces necessarily having singular/inseparable or non-transverse base-point poles) whose emptiness locus $E_V = \bigcap_{m \ge 0} U_m$ is a **non-$\lambda$-algebraic** closed nowhere-dense set (Type I $\forall$-definable transcendental singleton or Type II Cantor set avoiding $R_0$) — equivalently, where $m_V(a) < \infty$ on every $a \in R_0$ yet $m_V(a_k) \to +\infty$ along every algebraic sequence $a_k \to a^*$ without any finite-depth $\lambda$-polynomial vanishing at $a^*$?

This converges directly with Face A (`TRACK3A_AND_FACEA_FALSIFY.md` §2.4): if every $d = 2$ wild surface compresses into bounded-depth $\exists$-definable valuation/$\lambda$-strata (Face A), then $E_V$ is $\exists$-definable, so $E_V \neq \emptyset \implies E_V \cap R_0 \neq \emptyset$ immediately by $K_0 \preceq_\exists K$; conversely, any non-compressible infinite intersection $\bigcap_{m=0}^\infty U_m$ of shrinking valuation obstructions avoiding $R_0$ would simultaneously refute Face A and model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$.

### 3.1 Concrete Blueprint for Next-Round Tests (Both Directions) ❓

The four unconditional obstructions (Theorems 1–4) filter out all naive constructions and leave two sharp, concrete research targets:

1. **Positive Direction (Extending $E_V \neq \emptyset \implies E_V \cap R_0 \neq \emptyset$ to $d = 2$):**
   - Already unconditionally closed for: all proper/projective families and all locally bounded-pole families (Theorem 1 ✅), all families with a smooth non-base-point $K$-zero of $Q_{a^*}$ (Theorem 3 ✅), all finite-depth $\lambda$-algebraic emptiness loci (Lemma 1.2 ✅), and all curve families $d \le 1$ (`T3` + RoS ✅).
   - **Next positive theorem target ❓:** Prove that for any 1-parameter family of *pure AS surfaces* $Y^p - Y = P_a(X_1, X_2)/Q_a(X_1, X_2)$ whose denominator $Q_a$ is anisotropic off a proper $\lambda$-stratum $Z \subsetneq R$, every empty fiber $a^* \in E_V \cap Z$ either admits an open neighborhood inside $E_V \cap Z$ (hence hits $R_0 \cap Z$ by Lemma 1.2) or collapses via Face A compression on $Z$ — reducing Track 3A(b) at $d = 2$ to families where $Q_a$ has a **singular $K$-zero for ALL $a$ in an open ball** (identically singular polar locus).
2. **Falsification Direction (Searching for a Non-$\lambda$-Algebraic Cantor $E_V$):**
   - By Theorems 1–4, any viable falsification candidate at $d = 2$ must satisfy **all four** structural constraints simultaneously:
     (i) non-proper with $D_{a^*}(K) \neq \emptyset$ at every $a^* \in E_V$;
     (ii) every $K$-zero of $Q_{a^*}$ singular ($\nabla Q_{a^*} = 0$) or non-transverse base point ($P_{a^*} = Q_{a^*} = 0$);
     (iii) $E_V = \bigcap_{m=0}^\infty U_m$ has empty interior on *every* $\lambda$-stratum (ruling out any uniform pole bound $M$ on any ball of $C_i$); and
     (iv) $m_V(a)$ diverges along every algebraic sequence $a_k \to a^* \in E_V$ while remaining finite on all of $R_0$ — requiring an infinite hierarchy of independent valuation/Cartier obstructions that cannot be forced by a single $\lambda$-polynomial $H(\lambda^{(m)}(a)) = 0$.
   - The cleanest untested candidate class meeting (i)–(iii) is a **non-anisotropic wild AS surface with a moving singular curve of poles** $Q_a(X_1, X_2) = R_a(X_1, X_2)^p + t S_a(X_1, X_2)^p$ whose $K$-zeros persist for *all* $a \in R$ (unlike $V_a^{(F4a)}$, where zeros occurred only on $K^2$) while $P_a / Q_a$ skips $\wp(K)$ along infinitely many valuation scales $v(R_a) \to +\infty$ ❓.

---

## 4. Consequence Under RoS (Theorem M): All-Dimension $\mathrm{Th}_{\forall\exists}$ Transfer & Track 3A(b) Closure ✅

Combining **Theorem 1** (compactness of $\mathbb{P}^N(K)$) with **Uniform F-finite Resolution in $\mathcal{L}_{\mathrm{ring}, \lambda}(t)$-families** (`ROS_TO_FULL_THEORY.md` §2(3)) and **Lemma 1.2** (`TRACK3A_AND_FACEA_FALSIFY.md` §1.2, density of $R_0^m \cap C_i$ in every $\lambda$-stratum $C_i$) immediately closes **Track 3A(b)** and the entire $\forall\exists$-fragment of Kuhlmann's Open Problem 6 in **all dimensions $d \ge 1$**, conditional on RoS (Theorem M):

**Theorem 5 (All-Dimension $\mathrm{Th}_{\forall\exists}$ Transfer & $\mathrm{Th}_{\exists\forall}$ Semi-Decidability Under RoS) ✅.**
*Assume Resolution of Singularities over F-finite fields (Theorem M). Fix any prime $p \ge 2$ and any algebraic family $V \to \mathbb{A}^m_{\mathbb{F}_p(t)}$ of arbitrary dimension $d \ge 1$. Then:*
1. *On each quantifier-free $\mathcal{L}_{\mathrm{ring}, \lambda}(t)$-stratum $C_i \subseteq R^m$ of the uniform F-finite resolution stratification (Noetherian induction on $\operatorname{Sing}(V_{\bar a})$ producing finitely many projective regular models $\mathcal{W}_{i, j} \to C_i$ with dense open $U_{i, j} \hookrightarrow \mathcal{W}_{i, j}$ such that $V_{\bar a}(K) = \emptyset \iff \bigwedge_j \mathcal{W}_{i, j, \bar a}(K) = \emptyset$ by Pop largeness and smoothness of $K$-rational regular points), the emptiness locus $E_V \cap C_i(K)$ is **$t$-adically CLOPEN** in $C_i(K)$: closed by the Implicit Function Theorem on regular fibers, and open by compactness of $\mathbb{P}^{N_{i, j}}(K)$ together with $t$-adic continuity of $\lambda$-rational functions on $C_i(K)$.*
2. *Hence $E_V \neq \emptyset \implies E_V \cap R_0^m \neq \emptyset$ (in fact $R_0^m \cap E_V$ is dense in $E_V$ on every $\lambda$-stratum, by the $m$-variable form of Lemma 1.2 via Artin Approximation $K_0 \preceq_\exists K$).*
3. *Therefore, conditional on RoS (Theorem M) alone:*
   - *$\mathrm{Th}_{\forall\exists}(\mathbb{F}_p(t)^h, v_t, t) = \mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), v_t, t)$ (all $m \ge 1$, all $d \ge 1$, all $p \ge 2$);*
   - *$\mathrm{Th}_{\exists\forall}(\mathbb{F}_p((t)), v_t, t)$ is **recursively enumerable (semi-decidable)** (enumerate $\bar a \in R_0^m$ and run ADF's $\mathrm{Th}_\exists$ algorithm on $V_{\bar a}$);*
   - *No counterexample $E_V \neq \emptyset = E_V \cap R_0$ can exist under RoS; deciding all of $\mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), v_t, t)$ under RoS reduces **solely** to **Track 3A(a)** (positive r.e.-ness of $\forall a \in R\, V_a(K) \neq \emptyset$ for a single universal quantifier).* $\blacksquare$
