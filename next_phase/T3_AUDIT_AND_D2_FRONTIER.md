# Audit of `T3` (`Thm 46S.1`) & the Exact $d \ge 2$ Frontier for Full Decidability (9 Dec 2026)

> **Dependency update.** Arguments below invoking arbitrary-arity purely transcendental immediate transfer from Popescu require a replacement input. The supplied v9 statement and the obstruction in its one-generator proof are audited separately. [Source check and scope](POPESCU_V9_SOURCE_CHECK.md)

*Continuation of [EXTREMALITY_IMMEDIATE_TEST.md](EXTREMALITY_IMMEDIATE_TEST.md). Labels: ✅ proved/audited here · 🟡 published citation to verify at source · ❓ open.*

---

## 1. Audit of `T3` (`notes/fpt_fusion_artin_winters_rmc1_closure_wave46.md`, `Thm 46S.1`, pure curve-transfer core) ✅

**Target statement (pure curve transfer):** Let $K_1 \subseteq K_2$ be models of `(A1) + (A5)` (where `(A5)` is the r.e. Artin–Winters 6-type certificate scheme $(\mathrm{AW}_{g, D})$ from Wave 46 `Thm 46S.1(1)`, **without** needing the zooming / `(approx)` clauses of `Thm 46S.1(2)`). Then for **every** smooth projective geometrically integral curve $C / K_1$ of genus $g \ge 0$:
$$C(K_2) \neq \emptyset \;\implies\; C(K_1) \neq \emptyset.$$

### Step-by-step audit
1. **ADE multiplicity bound + Artin–Winters finiteness (`Lem 46S.1(1)`):** ✅ (modulo 🟡 published references).
   - Over $K_0 = \mathbb{F}_p((t))$, the minimal regular model $\mathcal{C}^{\mathrm{reg}}$ has component multiplicities bounded by $18g - 18$ ($g \ge 2$) via the ADE $(-2)$-tree fork ratios ($D_L: 1, E_6: 3/2, E_7: 2, E_8: 3$); verified directly.
   - Artin–Winters (1971, Thm. 1.6 & Cor. 1.7 🟡) bounds numerical fibre types, and Liu (2002, Prop. 9.1.30 🟡) bounds multiplicities under resolving $D_0$ by $M_{\mathrm{AW}}(g, D)$.
2. **Semi-contracted Gorenstein model $\mathcal{C}^{\mathrm{AW}}$ in a finite-type Hilbert scheme $\mathcal{H}_{g, D}$ (`Lem 46S.1(2)`):** ✅ (modulo 🟡 Lipman 1969 Thm. 12.1 & §14; Catanese–Franciosi–Hulek–Reid 1999 Thm. 1.1).
   - Contracting maximal interior constant-multiplicity $A_L$-chains of length $L \ge M_{\mathrm{AW}}$ (retaining the $\mathbb{F}_p$-rational middle component when $m = 1$, $L$ odd, $\operatorname{Frob}_p$-reversed) ensures every contracted non-split mult-$1$ node has odd $v(\tau) = 2k + 1 \notin 2\Gamma$, and every contracted mult-$m \ge 2$ node has $L + 1 > m$ so $Z_{\mathrm{red}}$ is globally Cartier.
   - Because $\mathcal{H}_{g, D}$ is of finite type over $\mathbb{F}_p$, $\mathcal{H}_{g, D}(\mathbb{F}_p)$ is **finite**.
3. **Exhaustive 6-type Zariski-local polynomial atlas (`Thm 46S.1(1)`):** ✅.
   - Checked the subtle step in Types `(d2)` and `(d3)`: why $t / u_0^m = C(x)/D(x)$ has uniformly bounded degree with $C(q), D(q) \in \mathcal{O}_{K_0}^\times$. Because $t = u_0^m \varepsilon_0$ ($\varepsilon_0 \in \mathcal{O}^\times$) in the Zariski local ring $\mathcal{O}_{\mathcal{C}^{\mathrm{AW}}, q}$ (by faithful flatness of $\mathcal{O} \to \mathcal{O}^h$), the conductor ideal sheaf $\mathcal{I} = (\mathcal{O}_{\mathcal{C}^{\mathrm{AW}}} :_{\mathcal{O}} t/u_0^m)$ satisfies $\mathcal{I}_q = \mathcal{O}_{\mathcal{C}^{\mathrm{AW}}, q}$ and has uniformly bounded Castelnuovo–Mumford regularity across $\mathcal{H}_{g, D}$, so a bounded-degree section $D \in H^0(\mathcal{C}^{\mathrm{AW}}, \mathcal{I}(k))$ is nonvanishing at $q$, and $C := (t/u_0^m) D$ is also nonvanishing at $q$.
4. **Transfer $C(K_2) \neq \emptyset \implies C(K_1) \neq \emptyset$ (1-line check for pure curve transfer):** ✅.
   - Let $w_2 \in C(K_2)$ specialize to $q \in \mathcal{C}^{\mathrm{AW}}_s(\mathbb{F}_p)$.
   - Types `(d1)` ($v(\tau) \notin 2\Gamma$), `(d2)` ($1 = m v(u_0)$, $m \ge 2$), and `(d3)` ($1 \ge m_1 + m_2 \ge 2$) have **zero $K_2$-points** in every `(A1)`-extension $K_2 \supseteq K_1$.
   - Type `(a)` (smooth mult-$1$) lifts to $C(K_1)$ by Hensel's Lemma.
   - Type `(b)` carries a $K_1$-rational point $P_q \in C(K_1)$ directly.
   - Type `(c)` (split mult-$1$ node $U_1 U_2 = \tau$, $\tau \in \mathfrak{m}_{K_1} \setminus \{0\}$): since $w_2 \in \mathfrak{m}_{K_2}^2$ satisfies $U_1 U_2 = \tau$, we must have $v(\tau) \ge 2$; then $(U_1, U_2) = (t, \tau/t) \in \mathfrak{m}_{K_1}^2$ gives a $K_1$-point directly.

**Consequence ✅:** The **$r = 1$ (trdeg-$1$) case** of Pillar 1 — including **all $r = 1$ Artin–Schreier defect curves** $q(x)^p y^p - q(x)^{p-1} y = p(x)$ from [EXTREMALITY_IMMEDIATE_TEST.md](EXTREMALITY_IMMEDIATE_TEST.md) §4 — is **closed** over `(A1) + (A5)`. We do not need to prove the $r = 1$ case from `(A2)` extremality alone.

---

## 2. Exact anatomy of the remaining $d \ge 2$ wall (under RoS)

Combining RoS (Theorem M) + `T3` + [Kuh16, Thm 1.3] + [EXTREMALITY_IMMEDIATE_TEST.md](EXTREMALITY_IMMEDIATE_TEST.md):
- **Closed ✅:** $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$; Pillar 2 (`(R4)_D`) in all dimensions; all defect-free extensions in all dimensions; all $d = 1$ curves (including all $r = 1$ Artin–Schreier defect extensions).
- **Exact remaining gap for full decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (two equivalent faces):**

### Face A: Uniform bounded-degree obstruction atlas for $d \ge 2$ (`W47-A`)
Over $\mathbb{F}_p[[t]]$, Theorem A (RoS) gives a regular snc model $\widetilde{\mathcal{V}}_a$ for each individual variety $V_a$ of degree $\le D$, where every $\mathbb{F}_p$-point is either live (smooth mult-$1$, Hensel $\implies K_1$-point) or obstructed ($\sum e_i \ge 2 \implies$ zero $K_2$-points).
- **The gap:** $\deg \widetilde{\mathcal{V}}_a$ is unbounded in $a$ (e.g. Kulikov Type III degenerations of K3 surfaces have $\Theta(n^2)$ components, Wave 47 `Thm 47A.3`).
- **Equivalence ✅ (Chang–Keisler + Compactness):** A uniformly bounded-degree existential obstruction certificate for $V_a(K) = \emptyset$ (analogous to how `(AW_{g,D})` compressed $A_L$-chains into a single scalar $\tau$ with $v(\tau) \notin 2\Gamma$) exists **if and only if** $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is model complete in $\mathcal{L}_{\mathrm{val}}(t)$.
- **Positive clue from Wave 47 `Thm 47A.3`:** Every known $d = 2$ example that broke unweighted minimal-model boundedness ($W_n^{(\mathrm{II})}$, Kulikov $W_n^{(\mathrm{III})}$, $W_{\mathrm{NT}, m}$) *did* compress into a bounded-degree weighted/toroidal chart. The open case is **wild non-toroidal singularities**.

### Face B: Immediate $r \ge 2$ Artin–Schreier defect surfaces + `(Q1)/(Q2)` on $M$
In valuation theory, the first open case is $r = 2$: an immediate extension $E/K_1$ of models of `(A1)+(A2)+(A5)` and an Artin–Schreier defect surface $y^p - y = g(x_1, x_2)$ with $(x_1^*, x_2^*, y^*) \in V(E)$, where $(x_1^*, x_2^*)$ is purely transcendental immediate over $K_1$ (hence $K_1 \preceq_\exists K_1(x_1^*, x_2^*)^h$ by Popescu 2025) and $y^*$ is an immediate Artin–Schreier defect root over $K_1(x_1^*, x_2^*)^h$. Unlike $r = 1$ (where the polar locus $D_0$ is $0$-dimensional), here the polar locus $V(q(x_1, x_2))$ is a $1$-dimensional curve whose wild conductor can degenerate in nonstandard models.
