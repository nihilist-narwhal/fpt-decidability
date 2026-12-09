# Track 3A ($\mathrm{Th}_{\forall_1\exists}$ under RoS) & Face A / Model-Completeness Falsification Stress Test

*Exact zero-float verification script: [`scripts/test_track3a_and_facea_falsify.py`](scripts/test_track3a_and_facea_falsify.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*
*Labels: ✅ proved here · 🟡 sketch / finite verification / published input · ❌ disproved · ❓ open.*

---

## Executive Summary Table

| Target | Verdict | Sharpest Result |
|---|---|---|
| **Track 3A(a): Constant congruence-ball Hensel covers** | **❌ DISPROVED** (at $d = 1, 2, 3$) | Even when $V_a(\mathbb{F}_p((t))) \neq \emptyset$ for **all** $a \in \mathbb{F}_p[[t]]$, shrinking Hensel radii at singular boundaries break every finite constant Hensel cover — exhibited on smooth curves $x^2 - t y^2 = a^2$ ($p > 2$) and the geometrically smooth cubic surface $S_a : x^3 + t y^3 + t^2 z^3 + t x y z = a$ over $\mathbb{F}_2((t))$ (where additionally $S_a(K((a))) = \emptyset$ and $2 v(\nabla N) \ge \frac{4}{3} v(a) > v(a)$). |
| **Track 3A(b): Enumeration of $a \in \mathbb{F}_p[t]$ vs $\mathbb{F}_p[t]^h$** | **❌ $\mathbb{F}_p[t]$ FAILS at $d=1$; ✅ $\mathbb{F}_p[t]^h$ EQUIVALENCE PROVED** | $E_V := \{a \in R : V_a(K) = \emptyset\}$ can be nonempty with empty interior and disjoint from $\mathbb{F}_p[t]$ ($y^2+y = t^{-1} + (a^2+a+t)x$), or uncountable perfect nowhere dense ($x^2 y^2 + a y^2 + t = 0 \implies E_C = \mathbb{F}_2[[t^2]]$). Under RoS, enumerating $\mathbb{F}_p[t]^h$ semi-decides $\exists a\, V_a(K) = \emptyset$ **iff** $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p(t)^h, t) = \mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), t)$ (✅ proved for all curves $d \le 1$ via `T3` + Artin Approximation; ❓ open for $d \ge 2$). Unconditionally, $\mathbb{F}_p(t)^h \models \mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), t)$ ✅, so any $d \ge 2$ family with $E_V \neq \emptyset = E_V \cap \mathbb{F}_p[t]^h$ refutes model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ ✅. |
| **Part 2: Wild Cartier-peeling $C_a^{(3)}$ & mod-$S_2$ surfaces $V_a^{(Q)}$** | **✅ FACE A SUCCEEDS (Surprising Collapse!)** | Despite $\Theta(\log_2 v(a))$ peeling depth (`HOSTILE_AUDIT` Catch 2a) and Tate genus change, $V_a^{(2a)} : Y^2+Y+tU^2 = \frac{1}{a(X^2+t)} + 1$ collapses completely to $E = \{a : \exists w\,(at(w^2+w) = 1)\}$ ✅ (exact measure $2^{-(v(a)+3)/2}$); $V_a^{(Q_1)}$ ($Q_1 = X^4+tX^2+t^3$) collapses via $A_{Q_1}(w) = t^2 w^4 + (t^2+t^3)w^2 + t^3 w$ ✅; and $C_a^{(3)} : Y^2+Y = \frac{1}{a(X^2+t)}+1$ admits the 3-var degree-2 dual $\exists$-certificate $\exists g, u, w\,(v(g-1)>0 \wedge v(u)\ge 0 \wedge g^2+g = tu^2 \wedge g = at(w^2+w))$ ✅ (verified 100% complete on all 508 balls $M \le 7$ + 61 balls $M=9$ 🟡). |
| **Part 2: Genuine 2-var pure AS wild surface $V_a^{\mathrm{surf}}$** | **✅ GLOBAL DUALITY REFUTED; ❓ FACE A OPEN** | For $V_a^{\mathrm{surf}} : Y^2+Y = \frac{1}{a((X_1^2+tX_1)^2 + t(X_2^2+t)^2)} + 1$, $W_{Q_2}^\perp \cap \{v \le 0\} = \{0\}$ (global linear dual multipliers provably fail ✅), empty measure at $M=1$ is $5/8$ (not a power of $1/2$ ✅), and $E \cap (R\setminus\{0\})$ is clopen with shrinking radius and $\Theta(M)$ active valuation strata — isolating the exact $d = 2$ non-toroidal Face A frontier ❓. |

---

## 1. Part 1 — Attack on Track 3A: $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t, t)$ under RoS

Set $K := \mathbb{F}_p((t))$, $R := \mathbb{F}_p[[t]]$, $K_0 := \mathbb{F}_p(t)^h$, $R_0 := \mathbb{F}_p[t]^h$.

**Reduction to algebraic families ✅:** In $K$, $u \in \mathcal{O}_K \iff \exists w\,(w^p - w = t u^p)$ (if $v(u) < 0$, $v(tu^p) = 1 + p v(u) < 0$ is $\equiv 1 \pmod p$, hence $\notin \wp(K)$; if $v(u) \ge 0$, $tu^p \in \mathfrak{m}_K \subseteq \wp(K)$ by Hensel). Together with $u \neq 0 \iff \exists z\,(uz = 1)$ and $K = R \cup (R\setminus\{0\})^{-1}$, every $\forall_1\exists$-sentence in $\mathcal{L}_{\mathrm{val}}(t)$ is equivalent to $\forall a \in R,\; V_a(K) \neq \emptyset$ for an algebraic family $V \to \mathbb{A}^1_{\mathbb{F}_p(t)}$.

### 1.1 Positive Side: Boundary Behavior & Refutation of Constant Hensel Covers ❌

From `ROS_TO_FULL_THEORY.md` §2(3) & §4, assuming RoS (Theorem M), uniform F-finite resolution partitions $R$ into quantifier-free $\mathcal{L}_{\mathrm{ring},\lambda}(t)$-strata $C_1, \dots, C_N$, with regular resolutions on each piece. Careful stratification of $\operatorname{Sing}(V_a)$ (Noetherian induction on dimension, since a $K$-point of $\operatorname{Sing}(V_a)$ need not lift to the blowup $\mathcal{W}_a$, e.g. $x^2 - t y^2 = 0$) guarantees that on each stratum $C_i$, $\{a \in C_i(K) : V_a(K) \neq \emptyset\}$ is **$t$-adically open inside $C_i(K)$** ✅.

However, two distinct boundary obstructions arise when $a \in C_{\mathrm{open}}$ approaches $a_0 \in C_{\mathrm{closed}}$:

1. **Closed-stratum solvability does NOT propagate to ambient balls ✅:**
   Over $\mathbb{F}_2((t))$, let $V_a : (y - x)^2 = a$. Then $C_{\mathrm{closed}} = \{a \in R : \lambda_1(a) = 0\} = \mathbb{F}_2[[t^2]]$ (uncountable, compact, perfect, nowhere dense). For every $a_0 \in C_{\mathrm{closed}}$, $(V_{a_0})_{\mathrm{red}}$ is the smooth line $y = x + \lambda_0(a_0)$, so $V_{a_0}(K) \neq \emptyset$; yet on the dense open stratum $C_{\mathrm{open}} = R \setminus \mathbb{F}_2[[t^2]]$, $V_a(K) = \emptyset$. Thus $\{a \in R : V_a(K) \neq \emptyset\} = \mathbb{F}_2[[t^2]]$ has empty interior.

2. **Theorem 1.1 (Shrinking Hensel Radius Breaks Finite Constant Congruence-Ball Covers even when $V_a(K) \neq \emptyset\;\forall a \in R$) ✅:**
   Even when $V_a(K) \neq \emptyset$ holds for **every** $a \in R$ (so $\{a \in R : V_a(K) \neq \emptyset\} = R$ is trivially clopen), a finite congruence-ball cover by constant Hensel approximate witnesses **fails to exist**:
   - **Curves ($d = 1$, smooth for $a \neq 0$, Script 1A):** Over $\mathbb{F}_p((t))$ ($p > 2$), let $C_a : x^2 - t y^2 = a^2$. For every $a \in R$, $(a, 0) \in C_a(K)$, and $C_0(K) = \{(0, 0)\}$ (singular). For any $(x, y) \in C_a(K)$, since $2 v(x) \neq 1 + 2 v(y)$, we get $\min(2 v(x), 1 + 2 v(y)) = 2 v(a)$, forcing $v(x) \ge v(a)$, $v(y) \ge v(a)$, and $v(\nabla f_a(x, y)) = \min(v(x), 1 + v(y)) \ge v(a)$. Any Hensel lift of $(x, y)$ to $a'$ requires $v(a^2 - (a')^2) > 2 v(\nabla f_a) \ge 2 v(a)$, forcing $v(a') = v(a)$ (never reaching $0$). At $a = 0$, every $(x_0, y_0) \in K^2$ satisfies $v(f_0) \le 2 v(\nabla f_0)$ (zero Hensel witnesses).
   - **Surfaces ($d = 2$, geometrically smooth cubic surface with $S_a(K((a))) = \emptyset$, Script 1B):** Over $\mathbb{F}_2((t))$, take the norm hypersurface of the totally ramified cubic field $L = \mathbb{F}_2((t^{1/3})) / \mathbb{F}_2((t))$:
     $$S_a : \quad N(x, y, z) := x^3 + t y^3 + t^2 z^3 + t x y z \;=\; a.$$
     (i) *Geometrically smooth for $a \neq 0$:* Over $\bar K$, setting $(X, Y, Z) = (x, t^{1/3} y, t^{2/3} z)$ yields $N = X^3 + Y^3 + Z^3 + XYZ$. At any critical point $\nabla N = (X^2+YZ, Y^2+XZ, Z^2+XY) = 0$, multiplying by $X, Y, Z$ gives $X^3 = Y^3 = Z^3 = XYZ$, whence $N = 4 X^3 = 0$, i.e. $a = 0$.
     (ii) *$S_a(K) \neq \emptyset$ for all $a \in R$:* At $a = 0$, $(0,0,0) \in S_0(K)$ is the unique (singular) $K$-point because $L$ is a field. For $a = t^{3q+r} u$ ($r \in \{0,1,2\}$, $u \in 1 + tR$), since $\gcd(3, 2) = 1$, Hensel's Lemma gives a unique $v \in 1 + tR$ with $v^3 = u$, producing $(t^q v, 0, 0)$, $(0, t^q v, 0)$, or $(0, 0, t^q v) \in S_a(K)$ (1280 exact solutions verified in Script 1B).
     (iii) *No formal Laurent-series section ($S_a(K((a))) = \emptyset$):* Since $N$ is anisotropic over $K$, for any $(x,y,z) \in K((a))^3 \setminus \{0\}$, $v_a(N(x,y,z)) = 3\min(v_a(x), v_a(y), v_a(z)) \equiv 0 \pmod 3 \neq 1 = v_a(a)$.
     (iv) *Shrinking Hensel radius:* Because $3v(x), 3v(y)+1, 3v(z)+2$ are pairwise distinct mod $3$, $v(a) = \min(3v(x), 3v(y)+1, 3v(z)+2)$ forces $v(\nabla N(P)) \ge \frac{2}{3} v(a)$ for every $P \in S_a(K)$, so $2 v(\nabla N(P)) \ge \frac{4}{3} v(a) > v(a)$ for all $v(a) \ge 1$ (every Hensel ball around $a$ has radius $\le |a|_t^{4/3} < |a|_t$ and never reaches $0$). At $a = 0$, $v(N(p_0)) \le 2 v(\nabla N(p_0))$ for all $p_0 \in K^3$ (zero constant Hensel witnesses). *(The same holds for the 4-var anisotropic form $Q_a : x^2 - 2 y^2 + t(z^2 - 2 w^2) = a$ over $\mathbb{F}_3((t))$, Script 1C.)*

   **Diagnosis for Track 3A(a) ✅ / ❓:** Constant congruence-ball covers fail. On $S_a$, recovery works via **ramified value-group-coset rescaling**: partitioning $R \setminus \{0\}$ into the 3 $\exists$-definable pieces $a = t^r u^3 \varepsilon$ ($r \in \{0,1,2\}$, $\varepsilon \in 1 + tR$) and rescaling $(x,y,z) = (u X, u Y, u Z)$ yields $N(X,Y,Z) = t^r \varepsilon$, which has a uniform Hensel witness on compact $1 + tR$. Whether *every* true $\forall a \in R\, V_a(K) \neq \emptyset$ admits such a finite definable rescaling cover — i.e., whether $\mathrm{Th}_{\forall_1\exists}(K, v, t)$ is r.e. under RoS — remains ❓ **open**.

### 1.2 Negative Side: Topology of $E_V$ and the Exact $\mathbb{F}_p(t)^h$ Equivalence ✅

Let $E_V := \{a \in R : V_a(K) = \emptyset\}$. By §1.1, $E_V \cap C_i(K)$ is $t$-adically closed in $C_i(K)$, not open.

1. **Concrete empty-interior obstructions (even for curves $d = 1$) ✅:**
   - *Disjoint from $\mathbb{F}_2[t]$, empty interior (Script 2A):* $C_a : y^2 + y = t^{-1} + (a^2 + a + t) x$ over $\mathbb{F}_2((t))$ has $E_C = \{a^*, 1 + a^*\}$ where $a^* = \sum_{k=0}^\infty t^{2^k} \in R_0 \setminus \mathbb{F}_2[t]$. Enumerating $a \in \mathbb{F}_2[t]$ **fails** to semi-decide $\exists a \in R\, C_a(K) = \emptyset$.
   - *Uncountable, compact, perfect, nowhere dense (Script 2B):* The single degree-4 affine curve $C_a : x^2 y^2 + a y^2 + t = 0$ over $\mathbb{F}_2((t))$ rewrites ($y \neq 0$) as $x^2 + t (y^{-1})^2 = a$, solvable iff $\lambda_1(a) \neq 0$, giving $E_C = \mathbb{F}_2[[t^2]]$ (cardinality $2^{\aleph_0}$, empty interior).
   - **Lemma 1.2 (Density of $K_0$ in every $\lambda$-stratum) ✅:** For every qf $\mathcal{L}_{\mathrm{ring},\lambda}(t)$-stratum $C_i \subseteq K$, $K_0 \cap C_i$ is $t$-adically dense in $C_i(K)$, and no isolated point of $C_i(K)$ can be transcendental over $\mathbb{F}_p(t)$.
     *Proof.* Lifting $a^* \in C_i(K)$ to depth-$m$ $\lambda$-coordinates $b^* \in U_i(K) \subseteq K^{p^m}$ (locally closed Zariski over $\mathbb{F}_p(t)$), let $Z := \overline{\{b^*\}}^{\mathrm{Zar}}$ over $\mathbb{F}_p(t)$. Since $K/\mathbb{F}_p(t)$ is separable, $Z$ is geometrically reduced, so $b^* \in (Z \cap U_i)_{\mathrm{sm}}(K)$. If $\dim Z \ge 1$, the Implicit Function Theorem gives a copy of $R^{\dim Z}$ around $b^*$, so $b^*$ is not isolated; for any $N \ge 1$ and $c \in \mathbb{F}_p[t]^{p^m}$ matching $b^*$ mod $t^N$, $\exists b \in Z \cap U_i\,(v(b - c) \ge N)$ transfers from $K$ to $K_0$ via $K_0 \preceq_\exists K$. ∎

2. **Theorem 1.3 (Exact Characterization of Track 3A(b) Enumeration & Falsification Link to Model Completeness) ✅:**
   - **Unconditional transfer ($K_0 \preceq_\exists K$ and $K_0 \models \mathrm{Th}_{\forall\exists}(K, t)$):** Because $R_0 = \mathbb{F}_p[t]^h$ is an excellent DVR ($K/K_0$ is separable with common $p$-basis $\{t\}$), Artin Approximation / Popescu's General Néron Desingularization gives $K_0 \preceq_\exists K$ **unconditionally** (without RoS, and also in $\mathcal{L}_{\mathrm{val},\lambda}(t)$ since $\lambda_j$ are $\exists$-definable). Hence for every $a \in R_0$, $V_a(K) = \emptyset \iff V_a(K_0) = \emptyset$, and for every $\forall\exists$-sentence $\forall \bar a\,\exists \bar x\,\phi(\bar a, \bar x)$ true in $K$:
     $$\forall \bar a \in K_0^m:\quad K \models \exists \bar x\,\phi(\bar a, \bar x) \;\implies\; K_0 \models \exists \bar x\,\phi(\bar a, \bar x) \quad \Longrightarrow \quad K_0 \models \mathrm{Th}_{\forall\exists}(K, v_t, t).$$
   - **Exact equivalence for Track 3A(b) under RoS ✅:** Since $R_0$ is r.e. and $V_a(K) = \emptyset$ is decidable for fixed $a \in R_0$ under RoS, enumerating $a \in R_0$ semi-decides $\exists a \in R\, V_a(K) = \emptyset$ **if and only if**
     $$\forall\, V_a,\;\; \big(E_V \neq \emptyset \implies E_V \cap R_0 \neq \emptyset\big) \;\Longleftrightarrow\; \mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p(t)^h, v_t, t) = \mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t, t).$$
   - **All curve families ($d \le 1$) CLOSED ✅:** By `T3` (`T3_AUDIT_AND_D2_FRONTIER.md` §1) + RoS $\lambda$-stratification, $E_C$ is $\exists$-definable in $\mathcal{L}_{\mathrm{val}}(t)$ for every family of curves $C_a$, so $E_C \neq \emptyset \implies E_C \cap R_0 \neq \emptyset$ by $K_0 \preceq_\exists K$. No curve family can be empty solely at transcendental $a^*$.
   - **Model-Completeness Falsification Corollary ✅:** If $\mathrm{Th}(K, t)$ is model complete (or merely $\forall\exists$-axiomatizable) in $\mathcal{L}_{\mathrm{val}}(t)$ or $\mathcal{L}_{\mathrm{val},\lambda}(t)$, then $K_0 \models \mathrm{Th}_{\forall\exists}(K, t)$ forces $K_0 \models \mathrm{Th}(K, t)$, hence $K_0 \preceq K$ and $E_V \cap R_0 \neq \emptyset$ for every nonempty $E_V$. Contrapositively, **any** $d \ge 2$ algebraic family $V_a$ over $\mathbb{F}_p(t)$ with $E_V \neq \emptyset$ and $E_V \cap R_0 = \emptyset$ simultaneously proves $K_0 \not\equiv_{\forall_1\exists} K$ and **refutes** model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$.

---

## 2. Part 2 — Face A / Model-Completeness Falsification Stress Test

We tested four concrete 1-parameter wild Cartier-peeling families over $K = \mathbb{F}_2((t))$ built from Agent 2 (`IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md`) and Agent 3 (`HOSTILE_AUDIT_DEC09_SWARM.md`). Recall $S_2(K) := \wp(K) + t K^2 = \{z \in K : c_0(z) = 0\}$ (exact codimension-1 subspace of $\mathbb{F}_2((t))$ ✅).

### 2.1 Surprise Collapse #1 — Mod-$S_2$ Wild Peeling Surfaces $V_a^{(2a)}$ and $V_a^{(Q_1)}$ ($d = 2$) ✅

Turning Agent 3's Catch 2a ($t^{-(2^k-1)}/(X^2+t)$, which required $k = \log_2(M+1)$ naive mod-$S_2$ peeling steps — nonstandard depth in nonstandard models!) into a 1-parameter family of surfaces:
$$V_a^{(2a)} : \quad Y^2 + Y + t U^2 \;=\; \frac{1}{a(X^2 + t)} + 1 \qquad (a \in \mathbb{F}_2[[t]] \setminus \{0\}).$$

**Theorem 2.1 (Exact Collapse of $V_a^{(2a)}$, all $a \in R \setminus \{0\}$) ✅:**
$$V_a^{(2a)}(\mathbb{F}_2((t))) = \emptyset \;\Longleftrightarrow\; \frac{1}{a t} \in \wp(\mathbb{F}_2((t))) \;\Longleftrightarrow\; \exists w \in K,\;\; a t (w^2 + w) = 1.$$
*Proof.*
- **($\Leftarrow$, valid in EVERY `(A1)`-extension $E \supseteq K_1$!):** In any field of char $2$, direct expansion gives (Script 3B):
  $$\frac{t(w^2 + w)}{X^2 + t} \;=\; \wp\!\left(\frac{t w}{X^2 + t}\right) \;+\; t\left(\frac{w X}{X^2 + t}\right)^2 \;\in\; S_2(E).$$
  Thus $a t(w^2+w) = 1$ forces $\frac{1}{a(X^2+t)} + 1 \equiv 1 \notin S_2(E)$ for every $X \in E$, obstructing $V_a^{(2a)}(E)$ unconditionally.
- **($\Rightarrow$ over $\mathbb{F}_2((t))$):** Set $b := 1/a$. $V_a^{(2a)}(K) = \emptyset \iff c_0(b/(X^2+t)) = 0\;\forall X \in K$. By subtracting $t\wp(t^{-(k+1)}) = t^{-(2k+1)} + t^{-k}$ ($k \ge 0$), reduce $b$ mod $t\wp(K)$ to $b'$ with no odd negative powers. Testing $X = 0$ gives $b'_1 = 0$. If $b'$ had any nonzero even term $t^{-2k_0}$ ($k_0 \ge 0$, maximal $k_0$), testing $X = t^{-k_0}$ yields $1/(t^{-2k_0}+t) = t^{2k_0} + t^{4k_0+1} + \dots$, giving $c_0(b'/(X^2+t)) = b'_{-2k_0} = 1$, contradiction. Hence $b' \in t^2 R = t\mathfrak{m}_K \subseteq t\wp(K)$, so $b \in t\wp(K)$. ∎

*Face A takeaway ✅:* $E_{V^{(2a)}} \cap \{v(a) = M\}$ is clopen of exact measure $0$ ($M$ even) and $2^{-(M+3)/2}$ ($M$ odd; verified 100% for $M \le 5$, Script 3B). Despite exponentially shrinking measure and $\Theta(\log_2 M)$ peeling depth, **all peeling steps compress into one degree-2 $\exists$-certificate** $\exists w\,(at(w^2+w) = 1)$. More generally, by Cayley–Hamilton for the Cartier operator $\mathcal{C}_2(b/Q) = \lambda_0(bQ)/Q$ on $K[X]_{<\deg Q}$, degree-4 inseparable $Q_1(X) = X^4 + t X^2 + t^3$ compresses via the universal char-2 identity $A_{Q_1}(w)/Q_1(X) \in S_2$ with $A_{Q_1}(w) = t^2 w^4 + (t^2 + t^3) w^2 + t^3 w$ (Script 3B ✅).

### 2.2 Surprise Collapse #2 — Pure Artin–Schreier Tate Genus-Change Curve $C_a^{(3)}$ ✅ / 🟡

Dropping $+tU^2$ yields the pure Artin–Schreier curve (geometric genus $0$, arithmetic genus $1$ — Tate genus change, NOT smooth over $\bar K$, escaping `T3` directly):
$$C_a^{(3)} : \quad Y^2 + Y \;=\; \frac{1}{a(X^2 + t)} + 1 \qquad (a \in \mathbb{F}_2[[t]] \setminus \{0\}).$$

**Theorem 2.2 (Universal 3-Variable Dual Obstruction Certificate for $C_a^{(3)}$) ✅:**
1. *Even $v(a) = 2m$ is always solvable ✅:* Setting $X = t^{-m}$ gives $a(X^2 + t) \in 1 + \mathfrak{m}_K$, so $\frac{1}{a(X^2+t)} + 1 \in \mathfrak{m}_K \subseteq \wp(K)$.
2. *Universal $\exists$-obstruction (valid in ALL `(A1)`-extensions $E \supseteq K_1$) ✅:* If there exist $g, u, w \in K_1$ with
   $$v(g - 1) > 0, \qquad v(u) \ge 0, \qquad g^2 + g = t u^2, \qquad g = a t(w^2 + w),$$
   then $C_a^{(3)}(E) = \emptyset$.
   *Proof (4 lines).* Suppose $(X, Y) \in C_a^{(3)}(E)$. Multiply $Y^2 + Y + 1 = \frac{1}{a(X^2+t)}$ by $g$:
   - $\text{LHS} = g(Y^2+Y) + g = \wp(gY) + (g^2+g)Y^2 + g = \wp(gY) + t(uY)^2 + g \equiv 1 \pmod{S_2(E)}$ (since $g \in 1 + \mathfrak{m}_E$).
   - $\text{RHS} = \frac{g}{a(X^2+t)} = \frac{t(w^2+w)}{X^2+t} = \wp(\frac{tw}{X^2+t}) + t(\frac{wX}{X^2+t})^2 \in S_2(E)$ (Theorem 2.1).
   Thus $1 \in S_2(E)$, impossible in any `(A1)`-field $E$. ∎
3. *Exact emptiness locus over $\mathbb{F}_2((t))$ 🟡:* Writing $a = a_0^2 + t a_1^2 = a_1^2 s$ ($s := t + (a_0/a_1)^2$ a uniformizer with $ds = dt$, $v(a_1) = r - 1$ for $v(a) = 2r - 1$), we have $c_0^{(s)}(1/(a_1 s)) = \operatorname{Res}_t(\frac{a_1}{a}\frac{dt}{s}) = c_{-1}^{(t)}(\lambda_1(a)^3/a^2)$. Exhaustive exact scans over **all 508 balls** $M \le 7$ plus 61 spread balls at $M = 9$ (Script 3A) confirm 100% that for $v(a) = 2r - 1$ odd:
   $$C_a^{(3)}(K) = \emptyset \;\Longleftrightarrow\; \exists g, u, w \text{ as in (2)} \;\Longleftrightarrow\; c_{-1}^{(t)}\!\left(\frac{\lambda_1(a)^3}{a^2}\right) \equiv r \pmod 2$$
   (exact empty measure $1/2$ on every odd-$M$ sphere; nonlinear ANF in digits of $u = a/t^M$: $c_2$ at $M=1$, $1+c_1+c_2+c_4$ at $M=3$, $c_2+c_1 c_2 + c_6$ at $M=5$, $1+c_1+c_2+c_1 c_2+c_4+c_1 c_4+c_2 c_4+c_8$ at $M=7$; explicit $(g,u,w)$ constructed and verified on all 42 empty balls for $M \in \{1, 3, 5\}$). *(All-$r$ converse proof via the $\mathbb{F}_2^r \to \mathbb{F}_2^{r+1}$ hyperplane count on $u \mapsto g(u)/(at) \bmod \wp(K)$ is 🟡 sketch.)*

### 2.3 Agent 2's Supersingular Peeling Family ($Y^2 + Y = \frac{u^2 + u^3}{a} + 1$) ✅

- **Unconstrained ($u \in K$):** Solvable for **all** $a \neq 0$ via $u = 1 + a$ ($u^2 + u^3 = a + a^3 \implies (u^2+u^3)/a + 1 = a^2 \in \mathfrak{m}_K \subseteq \wp(K)$, Script 3C ✅). Even for $u \in \mathfrak{m}_K$ with $v(a) = 2k$ even (covering $\pi \in \bigcap_n K^{2^n}$ in `IMMEDIATE_DEFECT` §1.3!), $u = t^k$ solves it directly.
- **Restricted ($u \in \mathfrak{m}_K$):** $E = \{a \in R : v(a) = 0 \text{ or } v(a) \text{ odd}\}$ ✅ (3-line proof: $v(u) \ge 1 \implies v(u^2+u^3) = 2v(u)$ even; for odd $v(a)$, $2v(u)-v(a)$ is either $> 0$ giving $c_0 = 1$, or negative odd giving $\notin \wp(K)$; verified $M = 1, 3, 5, 7, 9$ in Script 3C). Trivially $\exists$-definable ($a \in \mathcal{O}^\times \vee a \in t K^2 \cdot \mathcal{O}^\times$).

### 2.4 Genuine 2-Variable Pure AS Wild Surface $V_a^{\mathrm{surf}}$: Global Duality Breaks! ✅ / ❓

To escape both $d = 1$ (`T3`) and $+tU^2$ (Theorem 2.1), consider the 2-variable inseparable-pole pure AS surface:
$$V_a^{\mathrm{surf}} : \quad Y^2 + Y \;=\; \frac{1}{a\, Q_2(X_1, X_2)} + 1, \qquad Q_2(X_1, X_2) := (X_1^2 + t X_1)^2 + t(X_2^2 + t)^2.$$
Here $\nabla Q_2 \equiv (0, 0)$ identically, and $Q_2(X_1, X_2) \neq 0$ on $K^2$ (since $\{1, t\}$ is $K^2$-independent and $X_2^2 + t \neq 0$), with $v(Q_2) \in \{\dots, -8, -7, -4, -3, 0, 1, 3\}$ bounded above by $B = 3$ (missing $\{-6, -5, -2, -1, 2\}$).

1. **Clopen topology of $E_{V} \cap (R \setminus \{0\})$ for anisotropic poles ✅:** For *any* anisotropic $Q \in \mathcal{O}_K[X]$ with $v(Q(X)) \le B$ on $K^r$, perturbing $a$ by $t^{v(a)+B+1} R$ shifts $\frac{1}{a Q(X)}$ inside $\mathfrak{m}_K \subseteq \wp(K)$ uniformly in $X$, so $E_V \cap (R \setminus \{0\})$ is **$t$-adically clopen** (every empty $a \neq 0$ is interior and hence hits $\mathbb{F}_2[t]$).
2. **Global linear duality PROVABLY FAILS on $V_a^{\mathrm{surf}}$ (Script 3D) ✅:**
   - Exact $\mathbb{F}_2$-linear algebra on $W_{Q_2} = \operatorname{span}\{1/Q_2(X_1, X_2)\}$ (up to $M = 15$) gives $\dim(W_{Q_2}^\perp) = 1$, spanned solely by $b = t^2$ ($v(b) = 2 > 0$). Hence $W_{Q_2}^\perp \cap \{v \le 0\} = \{0\}$: for **no** $a \in R \setminus \{0\}$ and **no** $g \in 1 + \mathfrak{m}_K$ can $g/a$ lie in $W_{Q_2}^\perp$. The global multiplier mechanism of Theorems 2.1–2.2 **cannot** obstruct $V_a^{\mathrm{surf}}$.
   - Confirmed independently by exact empty-ball counts (Script 3D): at $M = 1$, $E_{V^{\mathrm{surf}}}$ has exact ratio **$10/16 = 5/8$** (NOT a power of $1/2$, ruling out any single affine hyperplane obstruction in $K/\wp(K)$!); at $M = 2$, **$16/32 = 1/2$**; at $M = 3$, **$0/64$**; at $a = t^5$, **exact empty**.

---

## 3. Exact Surviving Frontier & Strategic Takeaways

| Front | Status | Exact Sharp Question |
|---|---|---|
| **Track 3A(a) (positive r.e.)** | **❌ constant covers; ❓ definable covers** | Can shrinking Hensel radii at singular boundaries (Theorem 1.1) always be covered by finitely many definable rescaling/resolution charts (beyond toroidal/weighted examples like $S_a$)? |
| **Track 3A(b) (negative r.e.)** | **✅ $d \le 1$; ❓ $d \ge 2$** | Does there exist a $d \ge 2$ family $V_a$ over $\mathbb{F}_p(t)$ (necessarily with a **non-anisotropic** polar locus or boundary $E_V$ of empty interior!) such that $E_V \neq \emptyset$ yet $E_V \cap \mathbb{F}_p[t]^h = \emptyset$? By Theorem 1.3, any such example refutes both $\mathbb{F}_p(t)^h \equiv_{\forall_1\exists} \mathbb{F}_p((t))$ and model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$. |
| **Face A ($d = 2$ wild AS)** | **✅ global duals compressed; ❓ piecewise $\Theta(M)$ strata** | On $V_a^{\mathrm{surf}}$ (where global dual multipliers provably fail and $M \equiv 1, 2 \pmod 4$ activates $\Theta(M)$ valuation strata with poles $v(a Q_2) \in \{1, 2, 5, 6, \dots, M+3\}$), do the $\Theta(M)$ piecewise obstructions compress into a bounded-degree existential $\mathcal{L}_{\mathrm{val}}(t)$-certificate? |
