# Testing Big Idea #1: Extremality $\implies$ Immediate $\exists$-Closedness & Value-Group Splitting (9 Dec 2026)

> **Dependency update.** Arguments below invoking arbitrary-arity purely transcendental immediate transfer from Popescu require a replacement input. The supplied v9 statement and the obstruction in its one-generator proof are audited separately. [Source check and scope](POPESCU_V9_SOURCE_CHECK.md)

*Goal: test the most promising path to full decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ under RoS — model completeness of an r.e. $T \subseteq \mathrm{Th}(\mathbb{F}_p((t)), t)$ via Robinson's test + Pillar 2 (closed by RoS) + L12 ([ROS_TO_FULL_THEORY.md](ROS_TO_FULL_THEORY.md)).*

Labels: ✅ proved here, or standard with citation · ❌ disproved · 🟡 detail/citation to check · ❓ open.

---

## 1. Exact literature anchor (`AK16`, `Kuh25`)

Checked directly in the arXiv TeX sources of Anscombe–Kuhlmann ([AK16], `arXiv:1407.3759`) and Kuhlmann ([Kuh25], `arXiv:2512.06386`):
- **Extremality:** $(K, v)$ is *extremal* if for every $f \in K[X_1, \dots, X_n]$, $\{v(f(a)) : a \in \mathcal{O}_K^n\} \subseteq vK \cup \{\infty\}$ has a maximum.
- **[AK16, Thm 3.4]:** If $(K, v)$ is extremal of char $p$ with $[K : K^p] < \infty$, then images of all multivariable additive polynomials have the optimal approximation property ($K$-extremal for all $p$-polynomials).
- **[AK16, Lem 4.1]:** If $v = w \circ \bar{w}$ is extremal, then $(Kw, \bar{w})$ is extremal. Whether the coarsening $(K, w)$ is extremal is **Open Problem 12** in [Kuh25] *(correction to an earlier casual remark: coarsenings are only known to inherit OAP for $p$-polynomials, not full extremality)*.
- **[AK16, §1 Conjecture]:** Even *"every maximal valued field with $\mathbb{Z}$-group value group is extremal"* is still open in rank $\ge 2$ (proved in rank 1 via [AK16, Thm 1.13]).
- **[Kuh25, Open Problem 10]:** Is `(A1) + extremal` complete for $\mathrm{Th}(\mathbb{F}_p((t)), t)$?
- **[Kuh25, Open Problem 13]:** Is every extremal valued field existentially closed in its maximal immediate extensions?

---

## 2. Norm-form reduction for immediate extensions ✅

**Proposition 1.** Let $(K, v)$ be a valued field with residue field $Kv = \mathbb{F}_p$, and let $(E, v)$ be an **immediate** extension of $(K, v)$ ($vE = vK$, $Ev = \mathbb{F}_p$). Then:
1. For any finite list $f_1, \dots, f_r \in K[X_1, \dots, X_n]$, there is a single polynomial $F \in K[X_1, \dots, X_n]$ and $k \ge 0$ such that for all $x \in E^n$,
   $$v(F(x)) = 2^k \min_{1 \le i \le r} v(f_i(x)).$$
2. Consequently, $K \preceq_\exists E$ holds **if and only if** for every single polynomial $F \in K[X_1, \dots, X_N]$:
   $$\big(\exists a^* \in \mathcal{O}_E^N,\; F(a^*) = 0\big) \implies \big(\exists a \in \mathcal{O}_K^N,\; F(a) = 0\big).$$
3. If $(K, v)$ is **extremal**, a counterexample $(F, a^*)$ to $K \preceq_\exists E$ exists **if and only if** $F(a^*) = 0$ in $\mathcal{O}_E^N$ while $\gamma_{\max}(F) := \max_{a \in \mathcal{O}_K^N} v(F(a)) \in vK$ is finite. Any such counterexample must satisfy
   $$\sup_{a \in \mathcal{O}_K^N} v(a^* - a) \;\le\; \gamma_{\max}(F)$$
   (in particular, $a^* \notin \widehat{K}^N$, so this can only occur in rank $\ge 2$ at a pseudo-Cauchy limit with nonzero breadth).

*Proof.*
1. Pick an anisotropic quadratic form $N(Z_1, Z_2) = Z_1^2 + c_1 Z_1 Z_2 + c_2 Z_2^2 \in \mathbb{F}_p[Z_1, Z_2]$ (norm form of $\mathbb{F}_{p^2}/\mathbb{F}_p$). Because $Ev = \mathbb{F}_p$, $v(N(z_1, z_2)) = 2 \min(v(z_1), v(z_2))$ for all $z_1, z_2 \in E$. Iterating $N$ on $f_1, \dots, f_r$ (padded to $2^k$) gives $F$.
2. Over an immediate extension, $g(x) \neq 0$ with $v(g(a^*)) = \gamma \in vK$ is encoded by $g(x) y = c$ ($v(c) = \gamma$, $y \in \mathcal{O}_E$), and $v(g(x)) \ge v(h(x))$ by $g(x) = h(x) y$ ($y \in \mathcal{O}_E$). Clearing denominators and applying (1) reduces every existential $\mathcal{L}_{\mathrm{val}}(K)$-formula witnessed in $E$ to a single equation $F(X) = 0$ on $\mathcal{O}_E^N$.
3. Extremality makes $\gamma_{\max}(F) < \infty \iff F$ has no zero in $\mathcal{O}_K^N$. If $v(a^* - a) > \gamma_{\max}(F)$ for some $a \in \mathcal{O}_K^N$ (assuming $F \in \mathcal{O}_K[X]$), Taylor expansion gives $v(F(a)) = v(F(a) - F(a^*)) \ge v(a - a^*) > \gamma_{\max}(F)$, contradiction. ∎

---

## 3. Disproof of naive value-group splitting ❌, and the sharpened reduction ✅

To reduce Pillar 1 ($K_1 \subseteq E$ cofinal) to **purely immediate** extensions, we tested factoring $K_1 \subseteq E$ (after passing to an $\aleph_1$-saturated $E^* \succeq E$ and coarsening by the convex hull of $vK_1$ via Pillar 2 / RoS to get a cofinal $E_1$) through an intermediate field $M_1$ realizing $vE_1$ with zero transcendence defect.

### 3a. Why naive $M_1 = \bigcup K_1(\bar{u}_{i,k})^h$ fails ❌

**Proposition 2 (Counterexample ✅).** Let $K_1 = \mathbb{F}_p((t))$ (standard, extremal, defectless), and let
$$M_1 := \mathbb{F}_p((t))(s^{\mathbb{Q}})^h = \bigcup_{N \ge 1} \mathbb{F}_p((t))(s^{1/N})^h$$
with $v(s) > \mathbb{Z}$ ($vM_1 = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$, $M_1v = \mathbb{F}_p$, $[M_1 : M_1^p] = p$). Even though $M_1$ is a directed union of defectless fields and $K_1 \preceq_\exists M_1$:
1. **$M_1$ is NOT defectless (nor algebraically maximal):** $f(Z) = Z^p - s^{p-1} Z - s^{p-1}$ is irreducible over $M_1$ yet has a root $z^* = \sum_{j=1}^\infty s^{1 - 1/p^j}$ in the immediate extension $\mathbb{F}_p((t))((s^{\mathbb{Q}}))$, giving an immediate Artin–Schreier defect extension $M_1(z^*)/M_1$ of degree $p$.
2. **$M_1$ is NOT extremal:** taking $z_k = \sum_{j=1}^k s^{1 - 1/p^j} \in \mathcal{O}_{M_1}$ gives $f(z_k) = -s^{p - 1/p^k}$, so $\{w(f(z)) : z \in \mathcal{O}_{M_1}\}$ has supremum $p$ and **no maximum** (since $w(f(z)) \ge p$ would imply $w((z/s)^p - (z/s) - s^{-1}) \ge 0$, impossible in $\mathbb{F}_p((t))(s^{1/N})^h$ where $s^{-1/p^k} = u^{-m}$ with $p \nmid m$). ∎

*(Lesson: a directed union of defectless valued fields need not be defectless; ramification indices $e = p$ can be absorbed into a $p$-divisible value group in the limit, creating Artin–Schreier defect.)*

### 3b. The sharpened reduction via $M := \overline{M_0} \cap E_1$ ✅

Choose a $\mathbb{Q}$-basis $\{\gamma_i\}_{i \in I}$ of $vE_1 / vK_1$. By $\aleph_1$-saturation of $E^*$ (and convexity of $\Delta$), each $\gamma_i$ is realized in $E_1$ by a sequence $(\bar{u}_{i, k})_{k \ge 0}$ with $v(\bar{u}_{i, 0}) = \gamma_i$ and $\bar{u}_{i, k-1} = t^{r_{i, k}} \bar{u}_{i, k}^p$ ($0 \le r_{i, k} < p$). Set $M_0 := K_1(\{\bar{u}_{i, k}\}) \subseteq E_1$ and
$$M := \overline{M_0} \cap E_1.$$

**Proposition 3 ✅:**
1. Every finitely generated subextension $F \subseteq M$ over $K_1$ has **zero transcendence defect** (since $M/M_0$ is algebraic and $M_0/K_1$ has $\mathrm{trdeg} = \mathrm{rr}$). Hence **$K_1 \preceq_\exists M$** by [Kuh16, Thm 1.3].
2. $M_0$ is $\lambda$-closed, $M/M_0$ is separable algebraic (since $t \notin E_1^p$), so **$M$ is $\lambda$-closed with $[M : M^p] = p$**, hence has **no immediate purely inseparable extensions** ([AM1_NOTE.md](AM1_NOTE.md) Prop. 2.1).
3. $vM = vE_1$ and $Mv = E_1v = \mathbb{F}_p$, so **$E_1 / M$ is purely immediate**, and $M$ is henselian and relatively algebraically closed in $E_1$.

**What remains open about $M$ ❓:**
- **(Q1 / AM-1 separable half):** Can $M = \overline{M_0} \cap E_1$ still have an immediate Artin–Schreier defect extension (not realized in $E_1$, only outside $E_1$)?
- **(Q2):** Is $M$ extremal (does $M \models T$)?

If both (Q1) and (Q2) hold — **or** if immediate $\exists$-closedness holds for $E_1/M$ directly — then Pillar 1 follows from immediate $\exists$-closedness alone.

---

## 4. The exact char-$p$ obstruction inside immediate $\exists$-closedness

In characteristic $0$, $K \preceq_\exists E$ for immediate $E/K$ is a 5-line proof: take $F = K(a^*) \subseteq E$, pick a transcendence basis $x_1, \dots, x_r$ of $F/K$; $K(x_1, \dots, x_r)^h$ is defectless, so the finite immediate extension $F^h / K(x_1, \dots, x_r)^h$ is **trivial** ($F^h = K(x_1, \dots, x_r)^h$), and purely transcendental immediate extensions transfer by stability of polynomial values along pc-sequences.

In characteristic $p$, **one single step breaks**:
- $K \preceq_\exists K(x_1, \dots, x_r)^h$ **still holds** (purely transcendental immediate extensions are ind-smooth in char $p$, Popescu 2025 `arXiv:2206.00472`, and $r = 1$ is immediate from Kaplansky).
- **The wall:** $K(x_1, \dots, x_r)^h$ is **NOT defectless** (transcendence defect creates intermediate Artin–Schreier / purely inseparable defect), so $F^h / K(x_1, \dots, x_r)^h$ can be a proper immediate algebraic defect extension!

**Sharpest concrete test case for Open Problem 13 (next step):**
Let $K$ be a countable nonstandard model of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (hence extremal), $E/K$ a maximal immediate extension, $x^* \in \mathcal{O}_E \setminus K$ a pc-limit of transcendental type over $K$, and $y^* \in \mathcal{O}_E$ an immediate **Artin–Schreier defect** root over $K(x^*)^h$:
$$q(x^*)^p (y^*)^p - q(x^*)^{p-1} y^* = p(x^*).$$
Can this 2-variable polynomial have a zero $(x^*, y^*) \in \mathcal{O}_E^2$ while $\max_{(x, y) \in \mathcal{O}_K^2} v(q(x)^p y^p - q(x)^{p-1} y - p(x)) < \infty$?
- Note that this is a **curve** ($r = 1$) over $K$, so testing it both directly against extremality `(A2)` AND against the campaign's `T3` (Wave 46 `Thm 46S.1`) will either close the $r = 1$ prototype of Open Problem 13 or reveal the exact missing axiom beyond `(A2)`.
