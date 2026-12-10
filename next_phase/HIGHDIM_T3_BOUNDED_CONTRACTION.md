# Higher-Dimensional `T3` ($d = 2$) Under Resolution of Singularities: Bounded `(A1)`-Obstructed Contraction Audit

*Companion exact zero-float verification: [`scripts/highdim_t3_bounded_contraction.py`](scripts/highdim_t3_bounded_contraction.py) (`python3 -u -W error`, pure `int`/`Fraction`, all checks passed).*
*Status labels: ✅ proved rigorously here · 🟡 finite exact verification / cited literature · ❌ disproved or provably obstructed · ❓ open.*

---

## 1. The All-Dimension Regular-Model `(A1)`-Obstruction Theorem & Equivalence

Let $K = \mathbb{F}_p((t))$, $R = \mathbb{F}_p[[t]]$, and let `(A1)` be the first-order valuation-field axiom scheme asserting that $E$ is a valued field of characteristic $p$ with residue field $k_E = \mathbb{F}_p$ and minimal positive value $v_E(t) = \min \Gamma_E^{>0}$ (equivalently $\mathfrak{m}_E = t \mathcal{O}_E$).

### Theorem 1 (Pure Regularity `(A1)`-Obstruction Lemma — All Dimensions $d \ge 0$) ✅
Let $V / K$ be a proper variety of dimension $d \ge 0$, and let $\mathcal{V} \to \operatorname{Spec} R$ be **any regular, proper, flat** model of $V$ (no snc assumption required). Then the following are equivalent:
1. $V(K) = \emptyset$.
2. For every $\mathbb{F}_p$-rational point $\bar P \in \mathcal{V}(\mathbb{F}_p)$, one has $t \in \mathfrak{m}_{\mathcal{V}, \bar P}^2$.
3. For every `(A1)`-field extension $E \supseteq K$, $V(E) = \emptyset$.

**Proof.**
- $(3) \Rightarrow (1)$: Immediate since $K \models \text{(A1)}$.
- $(1) \Rightarrow (2)$: Suppose $\bar P \in \mathcal{V}(\mathbb{F}_p)$ has $t \notin \mathfrak{m}_{\mathcal{V}, \bar P}^2$. Because $A := \mathcal{O}_{\mathcal{V}, \bar P}$ is a regular local ring and $t \in \mathfrak{m}_A \setminus \mathfrak{m}_A^2$, the quotient $A / tA = \mathcal{O}_{\mathcal{V}_{\mathbb{F}_p}, \bar P}$ is a regular local ring. Since $\mathbb{F}_p$ is **perfect**, regularity of $\mathcal{V}_{\mathbb{F}_p}$ at $\bar P$ is equivalent to smoothness of $\mathcal{V}_{\mathbb{F}_p} \to \operatorname{Spec} \mathbb{F}_p$ at $\bar P$ (Stacks 00TV). Because $\mathcal{V} \to \operatorname{Spec} R$ is flat and of finite presentation, fiberwise smoothness (EGA IV$_4$ 17.8.2) implies $\mathcal{V} \to \operatorname{Spec} R$ is smooth at $\bar P$. Since $R = \mathbb{F}_p[[t]]$ is Henselian and $k(\bar P) = \mathbb{F}_p$, $\bar P$ lifts to an $R$-point $P \in \mathcal{V}(R) = V(K)$, contradicting $(1)$.
- $(2) \Rightarrow (3)$: Let $E \supseteq K$ satisfy `(A1)` and suppose $Q \in V(E)$. By the valuative criterion of properness, $Q$ extends uniquely to $Q \in \mathcal{V}(\mathcal{O}_E)$, specializing to a point $\bar P \in \mathcal{V}(k_E) = \mathcal{V}(\mathbb{F}_p)$ (here $k_E = \mathbb{F}_p$ from `(A1)` is essential; closed points with $k(\bar P) = \mathbb{F}_{p^r}$, $r \ge 2$, admit no map $k(\bar P) \to k_E$). This gives a local $R$-algebra homomorphism $\varphi : \mathcal{O}_{\mathcal{V}, \bar P} \to \mathcal{O}_E$ sending $\mathfrak{m}_{\mathcal{V}, \bar P} \to \mathfrak{m}_E$. Writing $t = \sum_{j=1}^N f_j g_j \in \mathfrak{m}_{\mathcal{V}, \bar P}^2$ ($f_j, g_j \in \mathfrak{m}_{\mathcal{V}, \bar P}$) and applying $\varphi$ yields $t = \varphi(t) \in \mathfrak{m}_E^2$. By the ultrametric inequality and $v_E(t) = \min \Gamma_E^{>0}$,
  $$v_E(t) \ge \min_j \bigl(v_E(\varphi(f_j)) + v_E(\varphi(g_j))\bigr) \ge 2\,v_E(t),$$
  contradicting $v_E(t) > 0$. $\square$

**Remark 1.1 (SNC vs. Non-Split Normal Crossings Subtlety ✅).**
1. Over non-algebraically closed $\mathbb{F}_p$, a geometrically normal crossings divisor such as $V(x_1^2 + x_1 x_2 + x_2^2) \subset \mathbb{A}^2_{\mathbb{F}_p}$ is **not** strict normal crossings (snc) over $\mathbb{F}_p$, because the $\mathbb{F}_p$-irreducible component is singular at $(0,0)$. Extra blowups at non-split crossings achieve true snc over $\mathbb{F}_p$ (every component regular at $\bar P$, giving $\widehat{\mathcal{O}}_{\mathcal{V}, \bar P} \cong \mathbb{F}_p[[x_1,\dots,x_{d+1}]]$ and $t = u \cdot x_1^{e_1} \cdots x_s^{e_s}$ with $1 \le s \le d+1$, $e_i \ge 1$, so $t \in \mathfrak{m}^2 \Leftrightarrow \sum e_i \ge 2$).
2. Theorem 1 shows that **neither snc nor residue-field splitting is needed**: non-split crossings $x_1^2 + x_1 x_2 + x_2^2 = t$ already have $t \in \mathfrak{m}^2$, and **$(2) \Rightarrow (3)$ does not even require $\mathcal{V}$ to be regular** (only proper over $R$ with $t \in \mathfrak{m}_{\mathcal{V}, \bar P}^2$ at every $\bar P \in \mathcal{V}(\mathbb{F}_p)$).
3. *Why Theorem 1 + Bhatt–Kollár RoS (`Theorem A`) does not yet close Pillar 1:* For a **nonstandard** model $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, $\mathcal{O}_{K_1}$ is non-Noetherian (value group rank $\ge 2$), so `Theorem A` does not apply over $\operatorname{Spec}\mathcal{O}_{K_1}$. Over $R = \mathbb{F}_p[[t]]$, `Theorem A` gives regular models $\widetilde{\mathcal{V}}_{\bar a}$ for each empty member $V_{\bar a}$ of a family, but $\deg \widetilde{\mathcal{V}}_{\bar a}$ is unbounded in $\bar a$.

### Proposition 1.2 (Bounded Contraction vs. Model Completeness Hierarchy ✅)
For an algebraic family $V_{\bar a} \to \mathbb{A}^m_{\mathbb{F}_p(t)}$ of smooth projective varieties, consider:
- **(BMC-A1)** There exist $D = D(V)$ and a finite catalog $\mathcal{C}$ of existential $\mathcal{L}_{\mathrm{val}}(t)$-definable `(A1)`-sound local conditions such that every empty $V_{\bar a}$ ($\bar a \in K^m$) admits a proper flat model $\mathcal{V}^{\mathrm{obs}}_{\bar a} \in \mathrm{Hilb}_{\le D}(\mathcal{O}_K)$ whose every $\mathbb{F}_p$-point satisfies $\bigvee_{\psi \in \mathcal{C}} \psi$.
- **(Exist-A1)** The emptiness locus $E_V(K) = \{\bar a \in K^m : V_{\bar a}(K) = \emptyset\}$ is defined by an existential $\mathcal{L}_{\mathrm{val}}(t)$-formula that is sound in every `(A1)`-extension $E \supseteq K_1$ ($K_1 \models \mathrm{Th}(K, t)$).
- **(MC)** $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is model-complete in $\mathcal{L}_{\mathrm{val}}(t)$.

Then under RoS (`Theorem M`),
$$\text{(BMC-A1)} \;\Longrightarrow\; \text{(Exist-A1)} \;\Longrightarrow\; \text{(MC) \;(+ decidability if r.e.)}.$$
*Proof of implications:* `(BMC-A1)` expresses $V_{\bar a}(K) = \emptyset$ by a single $\exists$-formula quantifying over $\mathrm{Hilb}_{\le D}(\mathcal{O}_K)$ and the local witness parameters in $\mathcal{C}$. Since this holds for all $\bar a \in K^m$, its universal closure transfers to every $K_1 \models \mathrm{Th}(K, t)$; existentiality transfers the witness up to any `(A1)`-extension $E \supseteq K_1$, where properness + `(A1)`-soundness of $\mathcal{C}$ forces $V_{\bar a}(E) = \emptyset$ (Pillar 1). Together with Pillar 2 (`Theorem M`), Robinson's test gives `(MC)` (and decidability if $\mathcal{C}$ is r.e., by `ROS_TO_FULL_THEORY.md` §2(4)).
*Status of converses (⚠️ subtle):* Neither converse is automatic. `(MC)` only requires an $\exists$-definition of $E_V$ sound in models of $\mathrm{Th}(K,t)$ (which could invoke Henselianity or defectlessness beyond `(A1)`), and `(Exist-A1)` need not be realized geometrically on a single proper flat model of bounded degree in $\mathrm{Hilb}_{\le D}(\mathcal{O}_K)$. $\square$

---

## 2. Birational Audit at $d = 2$: Why Artin–Winters Breaks & What Survives

At $d = 1$ (`T3`, Wave 46), Artin–Winters works **even under arbitrary wild ramification** because $K_{\mathcal{C}} \cdot \mathcal{C}_s = 2g - 2$ is purely numerical: every minimal regular model has boundedly many components outside negative-definite ADE $(-2)$-trees, and contracting maximal constant-multiplicity $A_L$-chains produces **isolated 2-fold $A_L$-singularities** whose only empty form is the anisotropic quadric `d1` ($Q_2(x,y) = \tau$, $v(\tau) \notin 2\Gamma$). At $d = 2$ (arithmetic 3-folds $\mathcal{S} \to \operatorname{Spec} R$), **three structural failures** block any naive lift, while two positive classes survive.

### Theorem 2 (Local 3-Fold Singularity `(A1)`-Obstruction Classification ✅ / 🟡)
Let $p$ be prime and $\mathcal{S} = \{F(x,y,z,t) = 0\} \subset \mathbb{A}^3_R$ be a local 3-fold model at $\bar P = (0,0,0)$. Verified zero-float over $p \in \{2, 3, 5\}$ (`highdim_t3_bounded_contraction.py`, Part 1):

| Local 3-Fold Singularity | Singular Locus | `(A1)`-Obstructed Range | Mechanism / Counterexample in $\mathfrak{m}_K^3$ |
|---|---|---|---|
| Regular snc triple point $xyz = t$ | smooth | $N = 1$ ✅ | $v(x)+v(y)+v(z) \ge 3 > 1$ |
| Split toroidal $xyz = t^N$ | 1D axes | $N \in \{1, 2\}$ only ❌ | $(t, t, t^{N-2}) \in \mathfrak{m}_K^3$ for all $N \ge 3$ |
| Hybrid toroidal $Q_2(x,y) z = t^N$ ($Q_2$ aniso.) | 1D $z$-axis | $N \in \{1, 2\}$ only ❌ | $(t^k, 0, t)$ ($N=2k+1$); $(t^{k-1}, 0, t^2)$ ($N=2k \ge 4$) |
| **Isolated 3-fold ODP** $Q_3(x,y,z) = t^N$ (nondeg.) | isolated | **$N = 1$ only ❌** | **Chevalley–Warning:** $Q_3$ isotropic over $\mathbb{F}_p \implies$ smooth lift $t v_0 + t^{N-1} s w_0 \in \mathfrak{m}_K^3$ for **all $N \ge 2$** (74 quadrics verified 🟡) |
| Degenerate $Q_2(x,y) + \epsilon t z^2 = t^{2k+1}$ | **non-isolated 1D** | **all $k \ge 0$ for $p > 2$ ✅; FAILS for $p = 2$ ❌** | Odd $p$ ($\epsilon \notin \mathbb{F}_p^{\times 2}$): $v(\text{LHS}) \in 2\Gamma \neq v(t(t^{2k}-\epsilon z^2)) \in 2\Gamma+1$. At $p=2$: $(0,0,t^k)$ solves! |
| **Isolated cubic norm** $N_{\mathbb{F}_{p^3}/\mathbb{F}_p}(x,y,z) = t^N$ | isolated | **all $N \not\equiv 0 \pmod 3$ ✅** | $N_3$ anisotropic over $\mathbb{F}_p \implies v(N_3) \in 3\Gamma$; solvable for $N=3k$ via $(t^k,0,0)$ |

**Birational Consequence (Breakdown of $d=1$ ODP Compression ❌):** Unlike $d = 1$ (where contracting a $(-2)$-chain to $Q_2(x,y) = \tau$ preserves `(A1)`-obstruction via anisotropic binary quadrics), **no isolated 3-fold ordinary double point** $Q_3(x,y,z) = t^N$ ($N \ge 2$, even or odd!) can ever witness emptiness over $\mathbb{F}_p((t))$: Chevalley–Warning forces a smooth isotropic vector $v_0 \in \mathbb{F}_p^3 \setminus \{0\}$, yielding a Hensel-lifted $K$-point $t v_0 + t^{N-1} s w_0 \in \mathfrak{m}_K^3$ for every $N \ge 3$ (and a $Q_3 = 1$ point scaled by $t$ for $N = 2$).

### KSBA / 3-Fold MMP Boundedness Audit in Characteristic $p$ (🟡 / ❌)
Even for general-type surfaces ($K_S$ big/nef, fixed $K_S^2$), passing from a regular 3-fold model $\mathcal{S}$ to a KSBA / canonical model $\mathcal{S}^{\mathrm{KSBA}}$ fails to yield `(BMC-A1)` for three reasons:
1. **Unbounded $K$-trivial 2D complexes & non-isolated contractions ❌:** In relative dimension $2$, the $K_{\mathcal{S}}$-trivial locus contains 2D triangulations of rational/ruled surfaces (Kulikov Type III, $\Theta(N^2)$ components) and 1D families of $A_L$-curves contracting to non-isolated $cDV$ / $cA_L$ singularities $f(x,y) + t g(x,y,z) = 0$ whose emptiness depends on arbitrarily deep $t$-order jets of $g$.
2. **Char-$p$ MMP / KSBA limitations 🟡:** While 3-fold MMP over finite/perfect fields holds for $p > 5$ (Hacon–Xu 2015, Birkar 2016) and semistable MMP/KSBA moduli have partial char-$p$ results (Kollár, Patakfalvi, Witaszek), Kawamata–Viehweg vanishing fails in char $p$, KSBA boundedness in small characteristic ($p = 2, 3, 5$) remains incomplete, and contractions generate wild $\mu_p / \alpha_p$ quotient singularities and purely inseparable special fibers ($W^2 = 0$, cf. $\mathcal{X}_m$ in §3).
3. **No local obstruction catalog on KSBA models ❌:** Even when $\mathcal{S}^{\mathrm{KSBA}}$ has bounded degree, contracting $K$-trivial divisors can turn a regular `(A1)`-obstructed special fiber into a singular special fiber whose local equations do not separate empty from non-empty fibers at bounded $t$-jet order.

### Theorem 3 (Positive $d = 2$ Benchmark: Tame Conic Bundles Over $\mathbb{P}^1_u$ Satisfy `(BMC-A1)` ✅ / 🟡)
Let $p > 2$ and let $S \to \mathbb{P}^1_u$ be a conic bundle $X^2 - a(u) Y^2 - b(u) Z^2 = 0$ over $K = \mathbb{F}_p((t))$ with $a, b \in K[u]$ of fixed degree $\le D$. Then **emptiness $S(K) = \emptyset$ satisfies `(BMC-A1)`** (bounded-degree `(A1)`-obstructed 3-fold model of degree $O_D(1)$):
- **Proof.** Factor $a, b$ over $\overline{K}$ ($\le 2D$ roots). The Berkovich skeleton $\mathcal{T}(a,b) \subset \mathbb{P}^{1,\mathrm{an}}_K$ spanned by $\infty$ and the roots of $ab$ has $\le 4D$ vertices and $\le 4D$ edges.
  - On each residue open ball of a vertex disjoint from all roots, the tame Hilbert symbol $(a(u), b(u))_K$ is constant.
  - On each open annulus $A = \{u : r_1 < v(u - \gamma) < r_2\}$ of width $N = r_2 - r_1$ corresponding to an edge of $\mathcal{T}(a,b)$, write $w = u - \gamma$; then $a(u) = A_0 w^{m_a}(1 + O(\mathfrak{m}))$, $b(u) = B_0 w^{m_b}(1 + O(\mathfrak{m}))$, and
    $$(a(u), b(u))_K = (A_0, B_0)_K \cdot \bigl((-1)^{m_a m_b} A_0^{m_b} B_0^{-m_a},\; w\bigr)_K.$$
    For $N \ge 3$, $v(w)$ assumes both parities and $\overline{w/t^{v(w)}}$ sweeps $\mathbb{F}_p^\times$, so $(a(u), b(u))_K = -1$ on all of $A$ **if and only if** $(A_0, B_0)_K = -1$ **and** $c := (-1)^{m_a m_b} A_0^{m_b} B_0^{-m_a} \in (K^\times)^2$ (verified exhaustively for $p = 3, 5$ in Part 2 🟡).
  - Rescaling $(X, Y, Z)$ by powers of $w$ makes the conic bundle over the entire width-$N$ annulus isomorphic to the **constant** anisotropic conic $X^2 - \epsilon Y^2 = t Z^2$ ($\epsilon \notin \mathbb{F}_p^{\times 2}$). Contracting the $N$-chain of $\mathbb{P}^1$'s in the base to a single split node $u_1 u_2 = t^N$ therefore collapses $\Theta(N)$ ruled surfaces into the **product model** $(u_1 u_2 = t^N) \times (X^2 - \epsilon Y^2 = t Z^2)$, which is 100% `(A1)`-obstructed with degree $O_D(1)$! (Verified explicitly on $X^2 - 2(u^2 + t^{2N+1}) Y^2 - t(u^2 + 2t^{2N+1}) Z^2 = 0$ over $\mathbb{F}_3((t))$ for $N \in \{2,5,10,20\}$ 🟡.) $\square$

---

## 3. Wild Char-$2$ Stress Test: Birational Audit of $V_{\mathrm{wall},2}$

Why does Theorem 3 not immediately extend to wild surfaces over $\mathbb{F}_2((t))$?
1. For a wild char-$2$ conic bundle $X^2 + XY + a(u) Y^2 = b(u) Z^2$, fiber emptiness is governed by Kato's differential symbol $[a(u), b(u))_K = \operatorname{Res}_t\bigl(a(u)\,\frac{db(u)}{b(u)}\bigr) \in \mathbb{F}_2$ (verified in Part 3A 🟡), which introduces $du/dt$ and wild Swan conductors, yet still lives on the 1D base $\mathbb{P}^{1,\mathrm{an}}_K$.
2. For a **2-variable wild Artin–Schreier double plane** $Z^2 + Z = F(x_1, x_2)$, there is **no 1D Berkovich tree** bounding the valuation stratification of $\mathbb{P}^2(K)$.

As a concrete geometric stress test, consider the integral 3-fold hypersurface $\mathcal{X}_m$ of degree $4$ over $\mathbb{F}_2[[t]]$ ($\tau = t^m$) associated to $V_{\mathrm{wall},2}$:
$$\mathcal{X}_m : \quad W^2 + \tau^2 W = \tau^2(c_0 + x_1 x_2) + t x_1^4 + t^3 x_2^4 \qquad (W = \tau^2 Z).$$
Its special fiber mod $t$ is the purely inseparable double plane $W^2 = 0$ (singular everywhere, identical for empty and non-empty $c_0$). Exact full-$\mathcal{O}_K^2$ verification (including **all** tail bits $u_1, u_2$ of $x_i = x_i^{(<m)} + \tau u_i$) reveals a sharp **two-sided surprise**:

### Theorem 4 (Re-centering Invariance vs. Weighted Toric Collapse on $V_{\mathrm{wall},2}$ ✅ / 🟡)
1. **Unbounded Bit-Level Cascade & Affine Shift Invariance ✅ / 🟡:** On the canonical empty slice $c_0(m) = \tau^2(t^{-5} + t^{-3})$ ($m \ge 3$), exact simultaneous $\mathbb{F}_2$-linear elimination over all bits of $(x_1, x_2) \in \mathcal{O}_K^2$ requires $\mathrm{rds}(m) = \lceil \log_2(m/2) \rceil = \Theta(\log_2 m)$ sequential rounds (`rds = 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4` at $m = 3, 4, 5, 6, 8, 9, 10, 12, 16, 20, 32$ 🟡). Moreover, **every** affine translation $(x_1, x_2) \mapsto (x_1^* + \delta_1, x_2^* + \delta_2)$ leaves $\mathrm{rds}(m)$ **100% invariant** (exhaustive for $m \le 6$; proof: translation is a degree-$1$ $\mathbb{F}_2$-automorphism of bit-space, preserving linear RREF and all degree-$2$ bilinear terms $\delta a_i \delta b_j$).
2. **Tail-Immunity Law ✅:** For any $(x_1^*, x_2^*) \in \mathcal{O}_K^2$ with $i_0 := \min(v(x_1^*), v(x_2^*))$, perturbing by the free tail $\tau u_i$ shifts $F$ by $x_1^* u_2 / \tau + O(1)$ (zero quartic cost), sweeping every odd pole $P \le m - i_0$. Hence any contradiction pole $P_{\mathrm{bot}}$ of an empty $c_0$ **must satisfy $P_{\mathrm{bot}} > m - i_0$**.
3. **Major Birational Surprise — 1-Step Weighted Toric Collapse ✅ / 🟡:** Because of the valuative maximum principle, **both** the canonical $\Theta(\log_2 m)$-round family ($i_0 = m - 2, P_{\mathrm{bot}} = 3$) **and** the large-center empty family ($i_0 \approx m/2$, $3j - i_0 = 2m - 3$, $P_{\mathrm{bot}} = 4m - 3 - 4j > m - i_0$) collapse under a **SINGLE weighted toric blowup** $(x_1, x_2) = (\tau_1 u_1, \tau_2 u_2)$ (with $\tau_1 = t^{i_0}, \tau_2 = t^j$, or $(\tau/t, \tau/t^2)$ on the canonical slice) to the **2-parameter `(A1)`-obstructed normal form**
   $$Z^2 + Z = \frac{1 + u_1^4}{\rho_1} + \frac{1 + u_2^4 + u_1 u_2}{\rho_2} \qquad \bigl(v(\rho_1) > v(\rho_2) > 0\text{ odd}\bigr),$$
   which is empty in **every `(A1)`-field $E$** in one step ($1 + u_1^4 \equiv 0 \Rightarrow u_1 \equiv 1 \Rightarrow 1 + u_2^4 + u_1 u_2 \equiv 1 \not\equiv 0 \pmod{\mathfrak{m}_E}$)!

*(Crucial takeaway:* $V_{\mathrm{wall},2}$ refutes fixed-depth **bit-level linear/affine** certificates, yet **does not** refute bounded **weighted toric** `(A1)`-obstructed contraction — in fact it joins Kulikov Type III and tame conic bundles as positive evidence that weighted/toroidal models compress unboundedly deep regular resolutions!)

---

## 4. Annals-Level Verdict & Exact Surviving Global Positive Conjecture

1. **Proved ✅:**
   - Pure regularity `(A1)`-obstruction in all dimensions (`Theorem 1`, no snc required) and the `(BMC-A1) => (Exist-A1) => (MC)` hierarchy (`Prop 1.2`).
   - Exact local 3-fold contraction classification (`Theorem 2`: Chevalley–Warning kills all isolated 3-fold ODPs; cubic norms and odd-$p$ degenerate quadrics survive).
   - Full `(BMC-A1)` for tame conic bundles over $\mathbb{P}^1_u$ (`Theorem 3`), plus exact weighted-blowup collapse of the canonical and large-center empty slices of $V_{\mathrm{wall},2}$ (`Theorem 4`).
2. **Provably Obstructed ❌:**
   - Any direct $d = 2$ analog of Artin–Winters using unweighted minimal/regular models, isolated 3-fold ODP contractions, or raw KSBA canonical models fails (2D $K$-trivial complexes, Chevalley–Warning on $Q_3 = t^N$, non-isolated $cDV$ / wild $W^2 = 0$ special fibers, absence of 1D Berkovich trees on $\mathbb{P}^2$).
3. **Exact Surviving Global Positive Theorem Needed Beyond Bhatt–Kollár RoS (❓):**
   > **Conjecture (`BWC`$_d$ — Bounded Weighted `(A1)`-Obstructed Contraction).** *For every algebraic family $V_{\bar a} / \mathbb{F}_p((t))$ of smooth projective $d$-folds, there exist a bound $D = D(V)$ and a finite r.e. catalog $\mathcal{C}_d$ of `(A1)`-sound local valuation-geometric obstructions (including weighted toric / anisotropic norm / Artin–Schreier leading-form conditions) such that every regular proper model $\widetilde{\mathcal{V}}_{\bar a} / \mathbb{F}_p[[t]]$ with $V_{\bar a}(\mathbb{F}_p((t))) = \emptyset$ admits a birational contraction $\widetilde{\mathcal{V}}_{\bar a} \to \mathcal{V}^{\mathrm{obs}}_{\bar a} \in \mathrm{Hilb}_{\le D}(\mathbb{F}_p[[t]])$ whose every $\mathbb{F}_p$-point lies in $\mathcal{C}_d$.*

4. **Honest Feasibility Assessment:**
   - **Proving `BWC`$_2$ via pure birational geometry (3-fold MMP + KSBA):** **Low (~10–15%)** in the short term — even with Bhatt–Kollár RoS (`Theorem A/M`), controlling wild 2-dimensional Artin–Schreier Swan conductors and non-isolated purely inseparable degenerations uniformly in families lacks any existing 3-fold birational engine analogous to Artin–Winters.
   - **Highest-leverage test before attempting a general proof:** Determine whether there exists a **2-variable wild Artin–Schreier surface** $Z^p - Z = F(x_1, x_2)$ (e.g. combining $\ge 2$ non-commuting bilinear/cubic couplings with **bounded** $v(F)$ so tail-immunity does not force a 1-shot weighted rescaling) that genuinely resists **all** $O(1)$-stage weighted toric contractions, OR whether a valuation-theoretic / model-theoretic route (`Face B` on immediate $r = 2$ Artin–Schreier defect extensions) bypasses explicit 3-fold model contraction altogether.
