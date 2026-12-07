# Round 23 Pure YOLO (Track Y2) — The Anscombe–Dittmann–Fehm Divisible $\mathbb{Q}$-Coarsening Shortcut

- **Author:** `@p2-slicing-m3` (Track Y2, ref `#362`, `#363`)
- **Date:** 2026-12-06
- **Companion Standalone Exact Verifier:** [lab_r23_adf_divisible_shortcut.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py)
- **Strict Gate Status:**
  - `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py` $\implies$ `LAB_R23_ADF_DIVISIBLE_SHORTCUT_PASS s1=9 s2=6 s3=9 s4=10 total=34`, `EXIT = 0`
  - `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`, zero hardcoded Jacobians or polynomial identities (all computed symbolically via `mp_diff` / `mp_jacobian_rank` / `mp_pow`).
- **Scope & Guardrails:**
  - **100% `#151`-legal:** Uses ONLY classical 1D Dedekind normalization, $\dim \le 2$ embedded resolution (`CJS-2009`), and $\dim \le 3$ non-embedded resolution (`CP-3`, Cossart–Piltant 2008/2009); ZERO $\dim \ge 4$ resolution or $\dim \ge 3$ embedded resolution.
  - **Zero Circularity:** NEVER assumes $E_0 \preceq_\exists K^*$ or $E_0 \preceq_\exists E_0((s^{\mathbb{Q}}))$ (which is equivalent to `(R4)`!). Uses ONLY proved axioms of $\mathbb{F}_p((t))$ (Henselianity, $\mathbb{Z}$-group, finite residue field $\mathbb{F}_p$, $[K^*:(K^*)^p] = p$ with $p$-basis $\{t\}$, first-order defectlessness, and Artin–Greenberg $E_0 \equiv_\exists \mathbb{F}_p((t))$).
  - **Zero Char-$p$ AKE:** NEVER claims $E_0 \equiv \mathbb{F}_p((t))$ or invokes Kuhlmann's tame-field AKE on imperfect fields.
  - **Strict `CF_SPINE` Epistemic Tags:** `[Proved here]`, `[Obstruction]`, `[Verified computationally]`, `[Cited]`, `[Open]`; uniformity tags `(U-large)` (all large fields $E_0$), `(U-pbasis)` ($[E_0 : E_0^p] = p$ with $p$-basis $\{t\}$), `(U-ADF)` (exact ADF coarsening $(K^*, w)$ with $\mathbb{F}_p(t)^h \subseteq E_0 = K^* w \subseteq \mathbb{F}_p((t))$ and divisible $\Gamma_w$).

---

## §0 Executive Summary & Master Epistemic Ledger

In Rounds 18–22 we treated `(R4)` for smooth 4-folds over an arbitrary large field $E_0$ and an arbitrary non-discrete valuation $w$, leaving the simultaneous 6-lock barrier `OPEN_CORE_6LOCK`. In **Track Y2** we ask: **what happens when we restrict to the exact arithmetic of the Anscombe–Dittmann–Fehm (ADF) reduction for $\mathrm{Th}(\mathbb{F}_p((t)))$?**

In ADF (2023, `arXiv:2205.05438`) and Anscombe–Fehm (2026, `arXiv:2601.17395`), every non-standard model $(K^*, v^*)$ of a recursive fragment $T_{\mathrm{ADF}} \subset \mathrm{Th}_{\mathcal{L}_{\mathrm{val}}(t)}(\mathbb{F}_p((t)))$ factors canonically as $v^* = v_t \circ w$, where:
1. $w$ is the coarsening of $v^*$ by the minimal nontrivial convex subgroup $\Delta_0 = \mathbb{Z} \cdot v^*(t) \subsetneq \Gamma_{v^*}$, so $\Gamma_w = \Gamma_{v^*} / \Delta_0$ is a nontrivial **divisible** ($\mathbb{Q}$-vector-space) ordered abelian group;
2. The $w$-residue field $E_0 := K^* w$ satisfies $\mathbb{F}_p(t)^h \subseteq E_0 \subseteq \widehat{E_0} \cong \mathbb{F}_p((t))$, has $p$-degree $[E_0 : E_0^p] = p$ with $p$-basis $\{t\}$, and satisfies $E_0 \equiv_\exists \mathbb{F}_p((t))$ (Artin–Greenberg `[Cited]`, hence $E_0$ is large and $v_t$-Henselian).

Our investigation yields a sharp **4-part separation** between what ADF's exact arithmetic **breaks** and what it **provably cannot shortcut**:

| # | Result / Mechanism | Status & Uniformity | What It Proves / Refutes | Verifier Suite |
|---|---|---|---|---|
| 1 | **`Theorem ADF-COARSENING-DEFECTLESS-AND-CARTIER-ORTHOGONAL`** | `[Proved here]` `(U-ADF)` | Non-circular 4-step Cartier valuation orthogonality $w(x) = \min_{0 \le i < p} p\, w(\Lambda_i(x))$ + 6-line proof that $(K^*, w)$ is **100% defectless and unramified-only** ($e(w_L/w) = 1$, $[E_L:E_0] = [L:K^*]$ for every finite $L/K^*$), sitting strictly dual to Kuhlmann–Pal (2016) separably tame fields. | `Suite 1A` ([L456–L478](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L456-L478)) |
| 2 | **`Theorem PERFECT-HULL-DEFECT-CREATION-OBSTRUCTION`** | `[Proved here]` `[Obstruction]` `(U-ADF)` | Passing to the perfect hull $K^*_{\mathrm{perf}} = K^*(t^{1/p^\infty})$ **destroys defectlessness** in **every valuation rank**: $u^p - u = t^{-1} s^{-p}$ is defectless over $(K^*, w)$ yet becomes an **immediate Artin–Schreier defect extension of degree $p$** over $K^*_{\mathrm{perf}}$ ($\forall c_0 \in K_n,\ w(u - c_0) \le -w(s)/p^n < w(u - y_{n+1})$), ruling out Kuhlmann's Tame Field AKE on $K^*_{\mathrm{perf}}$. | `Suite 1B` ([L480–L512](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L480-L512)) |
| 3 | **`Proposition TAME-HULL-DESCENT-OBSTRUCTION`** | `[Proved here]` `[Obstruction]` `(U-pbasis)` | Smooth conic $x^2 + xy + y^2 + t = 0$ has smooth point $(t^{1/2}, 0)$ over $E_0(t^{1/2})$ yet ZERO points over $\mathbb{F}_2((t))$ or $K^*$, blocking naive $t^{1/p^n}$-descent without keeping $K^*$-points. | `Suite 1C` ([L499–L510](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L499-L510)) |
| 4 | **`Theorem CARTIER-AS-SOLVABILITY-OBSTRUCTION`** | `[Proved here]` `(U-ADF)` | Exact transfinite recurrence $a_{q/p}^p = c_q + a_q$ ($\forall q \in \mathbb{Q}_{<0}$) governing solvability of $u^p - u = f$ in $E_0((s^{\mathbb{Q}}))$: every non-$p$-th-power $t$-term at $q < 0$ must cancel against an earlier $t^p$-term at $pq$. | `Suite 1D` ([L512–L531](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L512-L531)) |
| 5 | **`Theorem CARTIER-WEIL-CONSERVATION-AND-SELECTIVE-DROP`** | `[Proved here]` `(U-pbasis)` | **Full** Cartier–Weil descent $\mathcal{C}_1(V)$ obeys exact block-circulant norm $\det \mathcal{M}_t(M) = \det M$ (conserving every block minor & conserving $\mu(\mathcal{C}_1(V), Q_*) = \mu(V, P_*)$ across all minors on hypersurfaces); **Selective** Cartier descent $\mathcal{C}_1^{\mathrm{sel}}(V)$ (un-Frobeniusing pure $p$-th-power variables $x_j^p \mapsto x_j$) wakes dead char-$p$ columns and **strictly drops $\mu$ in 0 blowups** (e.g. $\mu = 10 w(x_1) \to 0$ in char 2; $\mu = 12 w(x_1) \to 8 w(x_1)$ unconditionally in char 3). | `Suite 2A–2B` ([L543–L627](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L543-L627)) |
| 6 | **`Theorem CHAR-P-HENSEL-WINDOW-SHARPENING`** | `[Proved here]` `(U-large)` | **All primes $p \ge 2$, ALL valuation ranks $\Gamma_w$:** Exact rescaled-unit Hensel condition $\forall r \ge 2,\ \beta_r + (r-1)\gamma > r\mu$ (for Ore/AS $p$-polynomials: **$(p-1)\gamma > p\mu$**, strictly opening the entire $\bigl(\frac{p}{p-1}\mu, 2\mu\bigr)$ Hensel-vs-Cramer window for all $p \ge 3$!), with 4-line all-rank proof (strictly stronger than finite Frobenius–Newton on rank $\ge 2$) and exact sharpness counterexample $z^p - x_1^{p-1} z + x_1^p = 0$ at $(p-1)\gamma = p\mu$. | `Suite 3A–3B` ([L640–L691](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L640-L691)) |
| 7 | **`Theorem HAHN-FREE-COORD-TRUNCATION-1D` & `Corollary PARAMETRIC-3FOLD-CRAMER-TRUNCATION`** | `[Proved here]` `(U-large)` | Over $E_0((s^{\mathbb{Q}}))$ for ALL $d \ge 1, c \ge 1$, if all $d$ free coords have $\gamma_{\mathrm{acc}}(x_{j,*}) > 2\mu_{\mathbf{z}}$ (or $> \frac{p}{p-1}\mu$ for Ore/AS), **1D Dedekind normalization ONLY** closes $V^{\mathrm{sm}}(E_0) \neq \emptyset$ regardless of arbitrary wild Hahn denominators in $\mathbf{z}_*$; if $\ge d - 2$ free coords satisfy this (for $d = 4$: just **2 of 4**!), `#151`-legal `CP-3` closes $V^{\mathrm{sm}}(E_0) \neq \emptyset$. | `Suite 3C` ([L693–L727](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L693-L727)) |
| 8 | **`Proposition FINE-VALUATION-REDUCTION-OBSTRUCTION`** | `[Proved here]` `[Obstruction]` `(U-ADF)` | Canonical fine-valuation reduction $\rho_\infty : \mathcal{O}_{v^*} \to \varprojlim_m \mathcal{O}_{v^*}/t^m \mathcal{O}_{v^*} \cong \mathbb{F}_p[[t]]$ has $\ker(\rho_\infty) = \mathfrak{m}_w$ and $\operatorname{im}(\rho_\infty) = \mathcal{O}_{E_0}$, mapping every $P_* \in (V^{\mathrm{sm}} \cap \mathfrak{m}_w^N)(K^*)$ to $\operatorname{res}_w(P_*) \in V^{\mathrm{sing}}(\mathcal{O}_{E_0})$ whenever $\mu > 0$, explaining non-circularly why fine-$v^*$ reduction + Greenberg cannot directly bypass $\mu > 0$. | `Suite 3D` ([L729–L756](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L729-L756)) |
| 9 | **Live Verbatim Double Knockout of `#363 BOSS-R23-2` + Tropically-Singular Upgrade `BOSS-R23-2+`** | `[Proved here]` + `[Verified computationally]` | `BOSS-R23-2` crushed by **BOTH** Route 1 (`CHAR-P-HENSEL-WINDOW-SHARPENING` on $u_s = 0$: residual $21 - 3\epsilon_2 \in (18, 24) \implies$ 1 rescaled-unit Hensel step / 1 Frobenius–Newton step past $24$) **AND** Route 2 (0-blowup `TROP-CONE-DISCRETE-REPLACEMENT`, $\mathbf{d} = (2, 11, 3, 3, 10)$, ALL 5 coords strictly in $\mathfrak{m}_{\mathbb{F}_3[[t]]}$, ALL 5 terms LIVE, verbatim $F_{\mathrm{R23\text{-}2}} \equiv 0 \pmod{t^{120}}$). Tropically-singular upgrade `BOSS-R23-2+` ($\nabla_{u_s, y_3, y_4} \equiv 0 \pmod 3$) crushed by **BOTH** Route 1 AND 0-blowup non-cube $x_1 = t^3 + t^4 + t^5$ `SELECTIVE-CARTIER-DROP` (exact 10-var symbolic identity + verbatim mod $t^{125}$). | `Suite 4A–4C` ([L770–L965](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L770-L965)) |

---

## §1 Exact ADF Coarsening Anatomy & Three Sharp Obstructions (`Suite 1`)

### 1.1 The Recursive Fragment $T_{\mathrm{ADF}}$ and Canonical Coarsening $(K^*, w)$

Let $T_{\mathrm{ADF}}$ be the recursive $\mathcal{L}_{\mathrm{val}}(t)$-theory consisting of the axioms of a Henselian valued field $(K, v)$ of characteristic $p > 0$ such that:
1. $K v = \mathbb{F}_p$ and $\Gamma_v$ is a $\mathbb{Z}$-group with minimal positive element $v(t) = 1$;
2. $[K : K^p] = p$ with $p$-basis $\{t\}$ (a single first-order sentence $\forall x\,\exists y_0, \dots, y_{p-1}\ (x = \sum_{i=0}^{p-1} t^i y_i^p)$);
3. The recursive first-order defectlessness schema $\{\Phi_{\mathrm{defectless}, d}\}_{d \ge 1}$ asserting that every irreducible monic polynomial $f \in K[X]$ of degree $d$ generates a defectless extension $L = K[X]/(f)$ of $(K, v)$ — expressible in $\mathcal{L}_{\mathrm{val}}$ via the unique Henselian norm valuation $v_L(\alpha) = \frac{1}{d} v(N_{L/K}(\alpha))$ and finite residue field $\mathbb{F}_p$ (which enforces $e(v_L/v) f(v_L/v) = d$ via bounded existential quantifiers over residue generators and value-group coset representatives; `[Cited]`: Anscombe–Dittmann–Fehm 2023 `arXiv:2205.05438`, Anscombe–Fehm 2026 `arXiv:2601.17395`).

Every axiom of $T_{\mathrm{ADF}}$ holds in the complete discrete valued field $(\mathbb{F}_p((t)), v_t)$ (`[Cited]`). Let $(K^*, v^*) \models T_{\mathrm{ADF}}$ be any non-standard model ($\Gamma_{v^*} \neq \mathbb{Z}$), let $\Delta_0 := \mathbb{Z} \cdot v^*(t) \subsetneq \Gamma_{v^*}$ be its minimal nontrivial convex subgroup, and let $w : (K^*)^\times \twoheadrightarrow \Gamma_w := \Gamma_{v^*} / \Delta_0$ be the canonical coarsening, with residue field $E_0 := K^* w$ and induced discrete valuation $v_t$ on $E_0$ (so $v^* = v_t \circ w$). Because $\Gamma_{v^*}$ is a $\mathbb{Z}$-group, the quotient $\Gamma_w = \Gamma_{v^*}/\Delta_0$ is a nontrivial **divisible** ordered abelian group (a $\mathbb{Q}$-vector space), and $\mathbb{F}_p(t)^h \subseteq E_0 \subseteq \widehat{E_0} \cong \mathbb{F}_p((t))$ with $E_0 \equiv_\exists \mathbb{F}_p((t))$ by Artin–Greenberg approximation (`[Cited]`).

### 1.2 Theorem `ADF-COARSENING-DEFECTLESS-AND-CARTIER-ORTHOGONAL` `[Proved here]` `(U-ADF)`

> **Theorem 1.1 (`ADF-COARSENING-DEFECTLESS-AND-CARTIER-ORTHOGONAL`).** *For every non-standard model $(K^*, v^*) \models T_{\mathrm{ADF}}$ with canonical coarsening $v^* = v_t \circ w$ and residue field $E_0 = K^* w$:*
> 1. **(Non-Circular Cartier Valuation Orthogonality)** *Writing every $x \in K^*$ uniquely as $x = \sum_{i=0}^{p-1} t^i \Lambda_i(x)^p$ with $\Lambda_i(x) \in K^*$, we have unconditionally:*
>    $$v^*(x) \;=\; \min_{0 \le i < p}\bigl(i + p\, v^*(\Lambda_i(x))\bigr) \qquad\text{and}\qquad w(x) \;=\; \min_{0 \le i < p} p\, w\bigl(\Lambda_i(x)\bigr).$$
>    *In particular, $\Lambda_i(\mathcal{O}_w) \subseteq \mathcal{O}_w$ and $\Lambda_i(\mathfrak{m}_w) \subseteq \mathfrak{m}_w$ for all $0 \le i < p$, the induced Cartier decomposition on $E_0 = K^* w$ is $E_0 = \bigoplus_{i=0}^{p-1} t^i E_0^p$ ($[E_0 : E_0^p] = p$), and the purely inseparable extension $K^* / (K^*)^p$ is $w$-defectless ($e = 1, f = p$).*
> 2. **(Defectlessness & Unramified-Only Structure of $(K^*, w)$)** *For EVERY finite algebraic extension $L / K^*$ (separable OR inseparable!), let $w_L$ be the unique extension of the Henselian valuation $w$ to $L$ and $E_L := L w_L$. Then:*
>    $$e(w_L / w) \;=\; 1, \qquad [E_L : E_0] \;=\; f(w_L / w) \;=\; [L : K^*], \qquad d(w_L / w) \;=\; 1.$$
>    *Thus $(K^*, w)$ is **100% defectless and purely unramified** — sitting strictly dual to Kuhlmann–Pal (2016) separably tame fields (zero defect even on inseparable extensions, divisible $\Gamma_w$, with sole imperfection $[E_0 : E_0^p] = p$).*

**Proof.**
**(1)** Because $v^*(t) = 1$ generates $\Delta_0 = \mathbb{Z} \subset \Gamma_{v^*}$ and $\Gamma_{v^*} / p\Gamma_{v^*} \cong \mathbb{Z}/p\mathbb{Z}$ (a $\mathbb{Z}$-group!), the $p$ values $i + p\, v^*(\Lambda_i(x))$ ($0 \le i < p$, omitting terms with $\Lambda_i(x) = 0$) lie in **pairwise distinct residue classes modulo $p\Gamma_{v^*}$** (specifically class $i \bmod p$). Hence NO cancellation can occur in the strict ultrametric triangle inequality, yielding the exact identity $v^*(x) = \min_{0 \le i < p}(i + p\, v^*(\Lambda_i(x)))$ unconditionally. Applying the order-preserving group homomorphism $\pi : \Gamma_{v^*} \twoheadrightarrow \Gamma_w = \Gamma_{v^*}/\Delta_0$ (which sends $i \in \Delta_0$ to $0$) gives:
$$w(x) = \pi\bigl(v^*(x)\bigr) = \min_{0 \le i < p} \pi\bigl(i + p\, v^*(\Lambda_i(x))\bigr) = \min_{0 \le i < p} p\, w\bigl(\Lambda_i(x)\bigr).$$
(Even when two distinct indices $i \neq j$ achieve the same minimum $p\, w(\Lambda_i(x)) = p\, w(\Lambda_j(x))$, they CANNOT cancel in $v^*$ because their $v^*$-values differ modulo $p$, so $w(x)$ equals that common minimum!) Consequently $w(x) \ge 0 \iff \forall i,\ w(\Lambda_i(x)) \ge 0$ (since $p \cdot \gamma \ge 0 \iff \gamma \ge 0$ in any torsion-free ordered abelian group), and $w(x) > 0 \iff \forall i,\ w(\Lambda_i(x)) > 0$. Reducing modulo $\mathfrak{m}_w$ gives $E_0 = \sum_{i=0}^{p-1} t^i E_0^p$; linear independence over $E_0^p$ follows immediately from $v_t(t^i a_i^p) \equiv i \pmod p$, so $[E_0 : E_0^p] = p$ and $f(w/w|_{(K^*)^p}) = p = [K^* : (K^*)^p]$.

**(2)** Let $L/K^*$ be any finite extension of degree $n = [L : K^*]$, and let $v_L^*$ and $w_L$ be the unique extensions of the Henselian valuations $v^*$ and $w$ to $L$ (with induced valuation $\bar{v}_L$ on $E_L := L w_L$ extending $v_t$ on $E_0$, so $v_L^* = \bar{v}_L \circ w_L$). Since $\Gamma_w$ is divisible and $\Gamma_{w_L} / \Gamma_w$ is torsion, we have $\Gamma_{w_L} = \Gamma_w$, i.e. $e(w_L/w) = 1$. By exactness of $0 \to \Gamma_{\bar{v}_L} / \Gamma_{v_t} \to \Gamma_{v_L^*} / \Gamma_{v^*} \to \Gamma_{w_L} / \Gamma_w \to 0$, we obtain $e(v_L^* / v^*) = e(\bar{v}_L / v_t)$, while $f(v_L^* / v^*) = f(\bar{v}_L / v_t)$ (the residue field of $v_L^*$ is the residue field of $\bar{v}_L$). By $\Phi_{\mathrm{defectless}, n} \in T_{\mathrm{ADF}}$ and the fundamental inequality applied twice:
$$[L : K^*] \;=\; e(v_L^* / v^*)\, f(v_L^* / v^*) \;=\; e(\bar{v}_L / v_t)\, f(\bar{v}_L / v_t) \;\le\; [E_L : E_0] \;=\; f(w_L / w) \;\le\; e(w_L / w)\, f(w_L / w) \;\le\; [L : K^*].$$
Every inequality is therefore an equality: $e(w_L / w) = 1$, $f(w_L / w) = [E_L : E_0] = [L : K^*]$, and $d(w_L / w) = 1$. $\square$

> **Structural Duality Remark (Why $(K^*, w)$ Is NOT a Kuhlmann Tame Field):**
>
> | Field Class | Henselian | $\Gamma$ Divisible | Defectless (Sep.) | Defectless (Insep.) | Residue Field Perfect | Char-$p$ AKE |
> |---|---|---|---|---|---|---|
> | Kuhlmann Tame Field | Yes | $p$-divisible | Yes | Yes | **Yes** | Known (Kuhlmann 2016) |
> | Kuhlmann–Pal (2016) Separably Tame | Yes | $p$-divisible | Yes | *No* (allows insep. defect) | *No* | Open in general |
> | **ADF Coarsening $(K^*, w)$ (`Thm 1.1`)** | **Yes** | **Divisible ($\mathbb{Q}$-vs)** | **Yes** | **Yes** | **No** ($[E_0 : E_0^p] = p$) | **Open (equivalent to $\mathrm{Th}(\mathbb{F}_p((t)))$!)** |

### 1.3 Why Passing to the Perfect Hull Fails: Three Sharp Obstructions

A tempting "pure YOLO" shortcut is to adjoin $t^{1/p^\infty}$ to $(K^*, w)$ so that the residue field $E_0(t^{1/p^\infty})$ becomes perfect, hoping that the perfect hull $(K^*_{\mathrm{perf}}, w)$ becomes a Kuhlmann tame field! **Theorem 1.2 refutes this completely.**

> **Theorem 1.2 (`PERFECT-HULL-DEFECT-CREATION-OBSTRUCTION`) `[Proved here]` `[Obstruction]` `(U-ADF)`.** *Let $(K, w)$ be EITHER any non-standard ADF coarsening $(K^*, w)$ (with fine valuation $v^* = v_t \circ w$) OR the Hahn field $E_0((s^{\mathbb{Q}}))$ ($E_0 = \mathbb{F}_p(t)^h$ or $\mathbb{F}_p((t))$, fine valuation $v^* = v_t \circ w$ into $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$), and pick ANY nonzero $s \in \mathfrak{m}_w$ (with $w(s) > 0$). Consider the Artin–Schreier polynomial:*
> $$P(u) \;:=\; u^p - u - t^{-1} s^{-p} \;\in\; K[u].$$
> 1. *Over $(K, w)$ itself, $L = K[u]/(P)$ is **defectless of degree $p$**, with purely inseparable residue extension $E_L = E_0(t^{1/p})$ of degree $p$ ($e = 1, f = p, d = 1$).*
> 2. *Over the perfect hull $K_{\mathrm{perf}} := K^{1/p^\infty} = \bigcup_{n \ge 0} K(t^{1/p^n})$ (with unique Henselian extension of $w$), $P(u)$ remains **irreducible** and generates an **immediate Artin–Schreier defect extension of degree $p$** ($e = 1, f = 1, d = p$)! In particular, $(K_{\mathrm{perf}}, w)$ is **NOT defectless** and **NOT a Kuhlmann tame field**.*

**Proof.**
**(1)** Write $u = s^{-1} y$ in $L = K[u]/(P)$. Then $y^p - s^{p-1} y = t^{-1}$. Since $w(s^{p-1}) = (p-1) w(s) > 0$ and $w(t^{-1}) = 0$, the element $y$ is $w$-integral and its residue $\bar{y} \in E_L$ satisfies $\bar{y}^p = t^{-1} \notin E_0^p$. Thus $[E_L : E_0] \ge [E_0(t^{1/p}) : E_0] = p = [L : K]$, proving $P$ is irreducible and $L/K$ is defectless ($e = 1, f = p, d = 1$).

**(2)** First observe that in BOTH cases ($K = K^*$ and $K = E_0((s^{\mathbb{Q}}))$), $[K : K^p] = p$ with $p$-basis $\{t\}$: for $K^*$ this is an axiom of $T_{\mathrm{ADF}}$, and for $E_0((s^{\mathbb{Q}}))$ expanding each coefficient $c_q = \sum_{i=0}^{p-1} t^i c_{q,i}^p$ gives $\sum_q c_q s^q = \sum_{i=0}^{p-1} t^i (\sum_q c_{q,i} s^{q/p})^p$ with well-ordered supports $\subseteq \frac{1}{p}\operatorname{supp}$. By Frobenius isomorphism, $[K^{1/p} : K] = [K : K^p] = p = [K(t^{1/p}) : K]$ with $K(t^{1/p}) \subseteq K^{1/p}$, forcing $K^{1/p} = K(t^{1/p})$, and by induction $K_n := K^{1/p^n} = K(t^{1/p^n})$ for every $n \ge 1$. Hence for every $k \ge 1$, BOTH $t^{1/p^k}$ and $s^{1/p^k}$ lie in $K_k$, and $K_{\mathrm{perf}} = \bigcup_{n \ge 0} K_n$.

For each $n \ge 1$, set $y_n := \sum_{k=0}^{n-1} t^{-1/p^{k+1}} s^{-1/p^k} \in K_n$ and $u_n := u - y_n$. Since $y_n^p = t^{-1} s^{-p} + y_n - t^{-1/p^n} s^{-1/p^{n-1}}$, telescoping gives:
$$u_n^p - u_n \;=\; (u^p - u) - (y_n^p - y_n) \;=\; t^{-1/p^n}\, s^{-1/p^{n-1}}, \qquad w(u_n) \;=\; -\frac{w(s)}{p^n} \;\nearrow\; 0^-.$$
Now claim that **for EVERY $n \ge 1$ and EVERY $c_0 \in K_n = K^{1/p^n}$, we have $w(u - c_0) \le -w(s)/p^n$** (in particular, $P(u)$ has NO root in $K_{\mathrm{perf}}$, so $P$ is irreducible of degree $p$ over $K_{\mathrm{perf}}$!). Indeed, suppose for contradiction some $c_0 \in K_n$ satisfies $w(u - c_0) > -w(s)/p^n$, and set $z := c_0 - y_n \in K_n$. Then $u_n - z = u - c_0$ satisfies $w(u_n - z) > -w(s)/p^n$. Whether $w(u_n - z) \ge 0$ (giving $w((u_n - z)^p - (u_n - z)) \ge 0$) or $-w(s)/p^n < w(u_n - z) < 0$ (giving $w((u_n - z)^p - (u_n - z)) = p\, w(u_n - z) > -w(s)/p^{n-1}$), we obtain in BOTH cases:
$$w\bigl(t^{-1/p^n} s^{-1/p^{n-1}} - (z^p - z)\bigr) \;=\; w\bigl((u_n - z)^p - (u_n - z)\bigr) \;\ge\; \min\bigl(0,\, p\, w(u - c_0)\bigr) \;>\; -\frac{w(s)}{p^{n-1}} \;=\; w\bigl(t^{-1/p^n} s^{-1/p^{n-1}}\bigr).$$
Because $w$ is a coarsening of the fine valuation $v^*$ (whose extension to $K_n = K^{1/p^n}$ has value group $\Gamma_{v^*, n} = \frac{1}{p^n}\Gamma_{v^*}$), $w(B - A) > w(B)$ implies $v^*(B - A) > v^*(B)$, forcing $v^*(z^p - z) = v^*(t^{-1/p^n} s^{-1/p^{n-1}})$. Moreover $w(z^p - z) = -w(s)/p^{n-1} < 0$ forces $w(z) < 0$, so $v^*(z^p) = p\, v^*(z) < v^*(z)$, giving:
$$p\, v^*(z) \;=\; v^*(z^p - z) \;=\; -\frac{v^*(t)}{p^n} - \frac{v^*(s)}{p^{n-1}} \;\in\; p\,\Gamma_{v^*, n} \;=\; \frac{1}{p^{n-1}}\Gamma_{v^*}.$$
Multiplying by $p^n$ yields $-v^*(t) - p\, v^*(s) \in p\Gamma_{v^*}$, hence $-v^*(t) \in p\Gamma_{v^*}$, contradicting $v^*(t) \notin p\Gamma_{v^*}$!

Finally, we show $L_{\mathrm{perf}} := K_{\mathrm{perf}}[u]/(P)$ is **immediate** over $(K_{\mathrm{perf}}, w)$ ($e = 1, f = 1, d = p$) in **EVERY valuation rank $\Gamma_w$** (including non-Archimedean higher rank such as $\Gamma_w = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$!). Since $\Gamma_w$ is divisible, $e(L_{\mathrm{perf}} / K_{\mathrm{perf}}) = 1$. Since $[L_{\mathrm{perf}} : K_{\mathrm{perf}}] = p$ is prime and $e f d = p$, either $f = 1$ (so $d = p$) or $f = p$ (so $d = 1$). If $f = p$, choose $\beta \in \mathcal{O}_{L_{\mathrm{perf}}}$ whose residue generates $L_{\mathrm{perf}} w / K_{\mathrm{perf}} w$; then $1, \beta, \dots, \beta^{p-1}$ is a valuation-orthogonal $K_{\mathrm{perf}}$-basis of $L_{\mathrm{perf}}$ ($w(\sum_{j=0}^{p-1} c_j \beta^j) = \min_j w(c_j)$). Writing $u = \sum_{j=0}^{p-1} c_j \beta^j$ ($c_j \in K_{\mathrm{perf}}$) yields $w(u - y) \le \min_{1 \le j < p} w(c_j) = w(u - c_0)$ for every $y \in K_{\mathrm{perf}}$. Choosing $n \ge 1$ with $c_0 \in K_n$, our bound gives
$$w(u - c_0) \;\le\; -\frac{w(s)}{p^n} \;<\; -\frac{w(s)}{p^{n+1}} \;=\; w(u - y_{n+1}),$$
directly contradicting $w(u - y_{n+1}) \le w(u - c_0)$ in **every valuation rank**! Therefore $f = 1$ and $d = p$. $\square$

*(Verified across $p \in \{2, 3, 5\}$ — including explicit Rank-2 $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$ regression — in `Suite 1B`, [L480–L512](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L480-L512).)*

> **Proposition 1.3 (`TAME-HULL-DESCENT-OBSTRUCTION`) `[Proved here]` `[Obstruction]` `(U-pbasis)`.** *Let $E_0 = \mathbb{F}_2(t)^h$ and let $H(x, y) := x^2 + x y + y^2 + t = 0$. Then:*
> 1. *$H$ is smooth over $E_0$ and admits the smooth $E_0(t^{1/2})$-rational point $(t^{1/2}, 0)$ ($\partial_y H(t^{1/2}, 0) = t^{1/2} \neq 0$);*
> 2. *$H(\mathbb{F}_2((t))) = \emptyset$ and $H(K^*) = \emptyset$ for every $(K^*, v^*) \models T_{\mathrm{ADF}}$ (since $x^2 + xy + y^2$ is anisotropic over $\mathbb{F}_2$, forcing $v^*(x^2 + xy + y^2) = 2\min(v^*(x), v^*(y)) \in 2\Gamma_{v^*}$, incompatible with $v^*(t) = 1 \notin 2\Gamma_{v^*}$).*
>
> *Hence existence of smooth points over $E_0(t^{1/p^n})$ does NOT descend to $E_0$ without preserving the $K^*$-point.* *(Verified in `Suite 1C`, [L499–L510](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L499-L510).)*

> **Theorem 1.4 (`CARTIER-AS-SOLVABILITY-OBSTRUCTION`) `[Proved here]` `(U-ADF)`.** *Let $K = E_0((s^{\mathbb{Q}}))$ ($E_0 = \mathbb{F}_p(t)^h$ or $\mathbb{F}_p((t))$) and $f = \sum_{q \in \mathbb{Q}} c_q s^q \in K$. The Artin–Schreier equation $u^p - u = f$ has a solution $u = \sum_{q \in \mathbb{Q}} a_q s^q \in K$ if and only if:*
> 1. *For every $q \in \mathbb{Q}_{< 0}$, letting $\operatorname{supp}_{<0}(f) := \operatorname{supp}(f) \cap \mathbb{Q}_{<0}$ and defining $a_q \in E_0$ uniquely by transfinite well-ordered recursion on the well-ordered negative set $\operatorname{supp}_{<0}(f) \cup \bigcup_{k \ge 1} p^{-k}\operatorname{supp}_{<0}(f) \subset \mathbb{Q}_{<0}$ via*
>    $$a_{q/p}^p \;=\; c_q + a_q \qquad (\forall q \in \mathbb{Q}_{< 0}),$$
>    *we have **$c_q + a_q \in E_0^p$** (equivalently $\Lambda_r(c_q + a_q) = 0$ for all $r = 1, \dots, p-1$) at EVERY $q < 0$; AND*
> 2. *At $q = 0$, $c_0$ lies in the Artin–Schreier image $\wp(E_0) = \{y^p - y : y \in E_0\}$.*
>
> *In particular, $u^p - u = f$ on $K^*$ Cartier-splits as $u_i = -f_i$ identically ($1 \le i < p$) and $u_0^p - u_0 = f_0 + \sum_{i=1}^{p-1} t^i f_i^p$ (sign-adjusted at $p=2$): any non-$p$-th-power $t$-term $c_q s^q$ ($q < 0$) is solvable in $E_0((s^{\mathbb{Q}}))$ ONLY if an earlier $t^p$-term at $pq$ supplies the exact $p$-th root cancelling its non-zero $\Lambda_1, \dots, \Lambda_{p-1}$ components.*

**Proof.** Compare coefficients of $s^q$ in $u^p - u = \sum_{q \in \mathbb{Q}} (a_{q/p}^p - a_q) s^q = \sum_{q \in \mathbb{Q}} c_q s^q$:
- For $q < 0$: $q < q/p < 0$, so $a_q$ is already determined at strictly smaller exponent $q$ (with $a_q = 0$ below $\min \operatorname{supp}(f)$ by well-ordering!), uniquely forcing $a_{q/p}^p = c_q + a_q$, which admits a solution $a_{q/p} \in E_0$ iff $c_q + a_q \in E_0^p$.
- For $q = 0$: $q/p = 0$, giving $a_0^p - a_0 = c_0 \iff c_0 \in \wp(E_0)$.
- For $q > 0$: $0 < q/p < q$, so setting $a_q := a_{q/p}^p - c_q$ solves all positive-exponent terms unconditionally (well-ordered Neumann series $u_+ = -\sum_{k \ge 0} f_+^{p^k}$, matching Hensel's lemma on $\mathfrak{m}_w$!).
- For the global Cartier split on $K^*$: writing $u = \sum_{i=0}^{p-1} t^i u_i^p$ and $f = \sum_{i=0}^{p-1} t^i f_i^p$ gives $u^p - u = (u_0^{p^2} + \sum_{i=1}^{p-1} t^{pi} u_i^{p^2} - u_0^p) - \sum_{i=1}^{p-1} t^i u_i^p = \sum_{i=0}^{p-1} t^i f_i^p$; equating $t^i$-components ($1 \le i < p$) forces $-u_i^p = f_i^p \iff u_i = -f_i$, and substituting back into the $t^0$-component gives $u_0^{p^2} - u_0^p = f_0^p - \sum_{i=1}^{p-1} t^{pi} (-f_i)^{p^2} = (f_0 + \sum_{i=1}^{p-1} t^i f_i^p)^p$ (for $p$ odd, $(-1)^{p^2} = -1$; for $p = 2$, $-1 = +1$ so signs match for all $p \ge 2$!). Taking the unique $p$-th root gives $u_0^p - u_0 = f_0 + \sum_{i=1}^{p-1} t^i f_i^p$ for ALL primes $p \ge 2$. $\square$

*(Verified in `Suite 1D`, [L512–L531](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L512-L531): `f_bad = s^{-1} + t s^{-1/3}` is blocked at $q = -1/3$, whereas `f_good = (1 - t)^3 s^{-1} + t s^{-1/3}` cancels $t$ and solves explicitly!)*

---

## §2 Cartier–Weil Conservation Law vs. Selective Cartier Drop (`Suite 2`, 0 Blowups!)

Because $[K^* : (K^*)^p] = [E_0 : E_0^p] = p$ with $p$-basis $\{t\}$, every equation $F(\mathbf{x}) = 0$ over $E_0$ can be expanded along $\{1, t, \dots, t^{p-1}\}$. **Does Cartier–Weil descent reduce the Jacobian threshold $\mu$ on its own?** Theorem 2.1 gives the complete answer: **Full** Cartier–Weil descent obeys an exact Jacobian-norm **conservation law**, whereas **Selective** Cartier descent breaks char-$p$ dead columns and strictly drops $\mu$ in **0 blowups**!

> **Theorem 2.1 (`CARTIER-WEIL-CONSERVATION-AND-SELECTIVE-DROP`) `[Proved here]` `(U-pbasis)`.** *Let $(K, w)$ be a valued field of char $p > 0$ with $p$-basis $\{t\}$ satisfying Cartier valuation orthogonality $w(x) = \min_{0 \le i < p} p\, w(\Lambda_i(x))$ (e.g., $(K^*, w)$ or $E_0((s^{\mathbb{Q}}))$), and let $V = V(F_1, \dots, F_c) \subset \mathbb{A}^N_{E_0}$ with smooth $K$-point $P_* \in V^{\mathrm{sm}}(\mathcal{O}_w^N)$ and Jacobian threshold $\mu := w_{\min J_c}(V, P_*)$.*
>
> 1. **(Full Cartier–Weil Conservation Law `[Obstruction]`):** *Substituting $x_j = \sum_{i=0}^{p-1} t^i u_{j,i}^p$ for ALL $j = 1, \dots, N$ splits $F_a(\mathbf{x}) = \sum_{r=0}^{p-1} t^r G_{a, r}(\mathbf{u})^p$ into $p c$ equations $\mathcal{C}_1(V) \subset \mathbb{A}^{pN}_{E_0}$ with lifted point $Q_* = (\Lambda_i(x_{j,*})) \in \mathcal{C}_1(V)(\mathcal{O}_w^{pN})$. For every $c \times c$ minor $M = \frac{\partial \mathbf{F}}{\partial \mathbf{x}_I}(P_*)$, the corresponding $pc \times pc$ Jacobian submatrix of $\mathcal{C}_1(V)$ at $Q_*$ is the $p$-circulant Cartier block matrix $\mathcal{M}_t(M)$ whose $(a,r; b,i)$-entry is $\Lambda_{r-i}(M_{ab})$ ($r \ge i$) or $t\,\Lambda_{p+r-i}(M_{ab})$ ($r < i$). It satisfies the exact norm identity:*
>    $$\det \mathcal{M}_t(M) \;=\; \det M \qquad\text{and}\qquad \forall\text{ entry } e \text{ of } \mathcal{M}_t(M),\ \ w(e) \ge \frac{w(M_{ab})}{p},$$
>    *conserving EVERY block minor valuation identically — and for ALL hypersurfaces ($c = 1$), conserving the global minimum Jacobian threshold across ALL $p \times p$ minors (including mixed-variable minors!):*
>    $$\mu\bigl(\mathcal{C}_1(V), Q_*\bigr) \;=\; \mu(V, P_*).$$
>
> 2. **(Selective Cartier Drop — 0 Blowups!):** *Suppose a nonempty subset $S \subset \{1, \dots, N\}$ of variables appears in $\mathbf{F}$ ONLY through $p$-th powers $x_j^p$ ($j \in S$) — i.e., $F_a(\mathbf{x}_S, \mathbf{x}_{\notin S}) = \widetilde{F}_a(\mathbf{x}_S^p, \mathbf{x}_{\notin S})$, so $\partial_{x_j} \mathbf{F} \equiv \mathbf{0} \pmod p$ identically! Leaving $\mathbf{x}_S$ **unexpanded** while Cartier-expanding ONLY $\mathbf{x}_{\notin S}$ (writing $x_k = \sum_{i=0}^{p-1} t^i u_{k, i}^p$ for $k \notin S$) defines the **Selective Cartier Descent** $\mathcal{C}_1^{\mathrm{sel}}(V) = V(\widetilde{G}_{a, r}) \subset \mathbb{A}^{|S| + p(N - |S|)}_{E_0}$ with:*
>    - *Exact bijection on $K$- and $E_0$-points (every point of $\mathcal{C}_1^{\mathrm{sel}}(V)$ maps directly to a point of $V$, and conversely via $\Lambda_i$ on $\mathbf{x}_{\notin S}$);*
>    - *Each monomial power $x_j^{mp}$ ($j \in S$) is **un-Frobeniused** into $x_j^m$ inside $\widetilde{G}_{a, r}$ (in particular **linear** $x_j$ whenever $F_a$ is linear in $x_j^p$!), waking up the formerly dead columns via the exact identity $\partial_{x_j} \widetilde{G}_{a, r} = \Lambda_r(\partial_{y_j} \widetilde{F}_a|_{\mathbf{y}_S = \mathbf{x}_S^p}) \not\equiv 0$ (reducing to $\Lambda_r(\text{coeff of } x_j^p)$ in the linear-in-$x_j^p$ case) and strictly dropping $\mu$ in **0 blowups** whenever a $pc \times pc$ minor using columns from $S$ has valuation $< \mu(V, P_*)$!*

**Proof.**
**(1)** Over the commutative algebra $A := K[T]/(T^p - t)$ (with $T = t^{1/p}$), write $X_j := \sum_{i=0}^{p-1} T^i u_{j,i}$ so $x_j = X_j^p$, and $G_a(\mathbf{u}) := \sum_{r=0}^{p-1} T^r G_{a, r}(\mathbf{u})$ so $F_a(\mathbf{x}) = G_a(\mathbf{u})^p$. Taking the unique $p$-th root in $A$ yields the polynomial identity $G_a(\mathbf{u}) = F_a^{(1/p)}(X_1, \dots, X_N)$ (where $F_a^{(1/p)}$ applies $(\cdot)^{1/p}$ to coefficients in $A$). Differentiating with respect to $u_{j, i}$ (using $\partial X_j / \partial u_{j, i} = T^i$) yields:
$$\sum_{r=0}^{p-1} T^r \frac{\partial G_{a, r}}{\partial u_{j, i}} \;=\; \frac{\partial G_a}{\partial u_{j, i}} \;=\; \Bigl(\frac{\partial F_a}{\partial x_j}\Bigr)^{1/p} \cdot T^i.$$
Write $(\partial F_a / \partial x_j)^{1/p} = \sum_{s=0}^{p-1} T^s \Lambda_s(\partial F_a / \partial x_j) \in A$. Multiplication by the $c \times c$ matrix $M^{1/p}$ over $A$ in the free $K$-basis $\{1, T, \dots, T^{p-1}\}$ is precisely the $pc \times pc$ matrix $\mathcal{M}_t(M)$. By the standard determinant-of-norm formula for the degree-$p$ purely inseparable extension $A/K$ (where $N_{A/K}(y) = y^p$):
$$\det_K \mathcal{M}_t(M) \;=\; N_{A/K}\bigl(\det_A(M^{1/p})\bigr) \;=\; N_{A/K}\bigl((\det M)^{1/p}\bigr) \;=\; \bigl((\det M)^{1/p}\bigr)^p \;=\; \det M.$$
By Cartier orthogonality (`Theorem 1.1(1)`), every entry $\Lambda_s(M_{ab})$ (or $t\,\Lambda_s(M_{ab})$) satisfies $w(\text{entry}) \ge \frac{1}{p} w(M_{ab})$. In particular, for ANY hypersurface ($c = 1$), EVERY entry of $J \mathcal{C}_1(V)$ at $Q_*$ has $w$-valuation $\ge \frac{1}{p}\min_j w(\partial F / \partial x_j) = \frac{1}{p}\mu(V, P_*)$, so EVERY $p \times p$ minor (even mixing columns from multiple variables $x_j$!) has $w$-valuation $\ge p \cdot \frac{1}{p}\mu(V, P_*) = \mu(V, P_*)$, while the unmixed $p \times p$ block minor of the minimal column achieves exact equality $\mu(V, P_*)$! Thus $\mu(\mathcal{C}_1(V), Q_*) = \mu(V, P_*)$.

**(2)** When $F_a(\mathbf{x}_S, \mathbf{x}_{\notin S}) = \widetilde{F}_a(\mathbf{x}_S^p, \mathbf{x}_{\notin S})$ depends on $\mathbf{x}_S$ exclusively through $\mathbf{x}_S^p$, write $F_a(\mathbf{x}_S, \mathbf{x}_{\notin S}) = \sum_{r=0}^{p-1} t^r \widetilde{G}_{a, r}(\mathbf{x}_S, \mathbf{u}_{\notin S})^p$. Because each $x_j^{mp} = (x_j^m)^p$ is already a $p$-th power, taking the $p$-th root along $\{1, t, \dots, t^{p-1}\}$ maps $c(\mathbf{x}_{\notin S})\, x_j^{mp} \mapsto \Lambda_r(c(\mathbf{u}_{\notin S}))\, x_j^m$ inside $\widetilde{G}_{a, r}$ (linear in $x_j$ when $m = 1$). Since $m^p = m$ in $\mathbb{F}_p$, differentiating gives $\partial_{x_j} \widetilde{G}_{a, r} = \Lambda_r(\partial_{y_j} \widetilde{F}_a|_{\mathbf{y}_S = \mathbf{x}_S^p})$ identically (reducing to $\Lambda_r(\text{coeff of } x_j^p)$ when $\widetilde{F}_a$ is linear in $y_j = x_j^p$)! Because $\{1, t, \dots, t^{p-1}\}$ is $K^p$-linearly independent (and $E_0^p$-linearly independent), $F_a(\mathbf{x}_S, \mathbf{x}_{\notin S}) = 0 \iff \forall r \in \{0, \dots, p-1\},\ \widetilde{G}_{a, r}(\mathbf{x}_S, \mathbf{u}_{\notin S}) = 0$ identically on $K$ and on $E_0$. Finally, any smooth $E_0$-point of $\mathcal{C}_1^{\mathrm{sel}}(V)$ lying outside $V^{\mathrm{sing}}$ (i.e. where $J_{\mathbf{x}} \mathbf{F} \neq 0$, an open condition satisfied at $Q_*$ since $P_* \in V^{\mathrm{sm}}(K)$) maps directly into $V^{\mathrm{sm}}(E_0)$! $\square$

**Live Char-2 Verification (`Suite 2A–2B`, [L543–L627](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L543-L627)):**
- `Suite 2A`: Exact block-circulant norm $\det \mathcal{M}_t(a) = a \pmod{t^{45}}$ verified across $p \in \{2, 3, 5\}$ + $4 \times 4$ block matrix $\det \mathcal{M}_t(M) = \det M$ on a $2 \times 2$ matrix over $\mathbb{F}_2[[t]]$.
- `Suite 2B`: Smooth char-2 4-fold $F(x_1, x_2, x_3, x_4, z) = z^2 + x_1^{10} z + x_2^2 + t x_3^2 + x_1 x_4^2 = 0$ has $\partial_{x_2} F = \partial_{x_3} F = \partial_{x_4} F \equiv 0 \pmod 2$ and $\mu = 10 w(x_1) > 0$. Expanding ONLY $x_1 = u_1^2 + t v_1^2$, $z = z_0^2 + t z_1^2$ yields:
  $$G_0 = z + x_2 + u_1 x_4 + x_1^5 z_0 = 0, \qquad G_1 = x_3 + v_1 x_4 + x_1^5 z_1 = 0,$$
  with exact 8-variable symbolic identity $G_0^2 + t G_1^2 \equiv F$, symbolic Jacobian rank **`2/2`** at the origin ($\mu' = 0$ in **0 blowups**!), and live smooth $\mathfrak{m}_{\mathbb{F}_2[[t]]}^5$-point with $F \equiv 0 \pmod{t^{95}}$.

*(See §4.3 for the char-3 application on tropically-singular `BOSS-R23-2+` with genuinely non-cube $x_1 = t^3 + t^4 + t^5$, dropping $\mu = 12 w(x_1) \to 8 w(x_1)$ unconditionally across ALL $x_1 \neq 0$ in 0 blowups!)*

---

## §3 All-Rank Sharp Char-$p$ Hensel Window $\bigl(\frac{p}{p-1}\mu, 2\mu\bigr)$, Hahn Free-Coord Truncation, & Fine-$v^*$ Obstruction (`Suite 3`)

### 3.1 Theorem `CHAR-P-HENSEL-WINDOW-SHARPENING` `[Proved here]` `(U-large)`

In `BOSS-R23-2`, `@hostile-referee` deliberately placed the slice residual in the **char-3 Hensel-vs-Cramer window** $\bigl(\frac{3}{2}\mu, 2\mu\bigr) = (18, 24)$, where standard Hensel–Cramer ($\gamma > 2\mu$) fails! Theorem 3.1 proves that for ANY hypersurface whose low-order Hasse–Schmidt $z$-derivatives vanish (in particular EVERY Artin–Schreier / Ore $p$-polynomial!), Hensel lifting succeeds **across ALL primes $p \ge 2$ and ALL valuation ranks $\Gamma_w$** throughout the entire sharpened window $\gamma > \frac{p}{p-1}\mu$!

> **Theorem 3.1 (`CHAR-P-HENSEL-WINDOW-SHARPENING`) `[Proved here]` `(U-large)`.** *Let $(K, w)$ be ANY Henselian valued field of **arbitrary rank** $\Gamma_w$ and characteristic $p \ge 0$, with valuation ring $\mathcal{O}_w$ and residue field $E_0 = K w$. Let $F(\mathbf{x}, z) \in \mathcal{O}_w[\mathbf{x}, z]$ be a polynomial with $\mathbf{x}'_* \in \mathcal{O}_w^d$, $z_* \in \mathcal{O}_w$, and set:*
> $$\gamma \;:=\; w\bigl(F(\mathbf{x}'_*, z_*)\bigr), \qquad \mu \;:=\; w\bigl(\partial_z F(\mathbf{x}'_*, z_*)\bigr) < \infty, \qquad \beta_r \;:=\; w\bigl(D_z^{(r)} F(\mathbf{x}'_*, z_*)\bigr) \quad (2 \le r \le \deg_z F),$$
> *where $D_z^{(r)}$ denotes the $r$-th Hasse–Schmidt derivative (zero division by $p$!).*
>
> 1. **(Universal All-Rank Rescaled-Unit Hensel Criterion):** *If $\gamma > \mu$ and*
>    $$\forall r \in \{2, \dots, \deg_z F\}: \qquad \beta_r + (r - 1)\gamma \;>\; r\mu,$$
>    *then there exists a unique $z'_* \in \mathcal{O}_w$ solving $F(\mathbf{x}'_*, z'_*) = 0$ with $w(z'_* - z_*) = \gamma - \mu > 0$ AND $w(\partial_z F(\mathbf{x}'_*, z'_*)) = \mu < \infty$ (hence $(\mathbf{x}'_*, z'_*) \in V^{\mathrm{sm}}(K)$!).*
> 2. **(Sharp Artin–Schreier / Ore $p$-Polynomial Window $\bigl(\frac{p}{p-1}\mu, 2\mu\bigr)$):** *In particular, if $F(\mathbf{x}, z) = \sum_{k=1}^e c_k(\mathbf{x}) z^{p^k} - a(\mathbf{x}) z + B(\mathbf{x}) \in \mathcal{O}_w[\mathbf{x}, z]$ (any additive / Ore $p$-polynomial in $z$ over char $p > 0$), then $D_z^{(r)} F \equiv 0$ for all $r \notin \{1, p, p^2, \dots\}$ and $\beta_{p^k} = w(c_k(\mathbf{x}'_*)) \ge 0$. Hence the SINGLE inequality*
>    $$(p - 1)\gamma \;>\; p\mu \qquad\Longleftrightarrow\qquad \gamma \;>\; \frac{p}{p - 1}\mu$$
>    *suffices for ALL $k \ge 1$ and ALL ranks $\Gamma_w$! For every prime $p \ge 3$, $\frac{p}{p-1}\mu < 2\mu$, strictly opening the entire char-$p$ window $\bigl(\frac{p}{p-1}\mu, 2\mu\bigr)$ (which vanishes at $p = 2$, where $\frac{2}{2-1}\mu = 2\mu$).*
> 3. **(Consequence for `#151`-Legal 3-Fold Slicing):** *If $V = V(F) \subset \mathbb{A}^{5}_{E_0}$ is a smooth 4-fold over any large field $E_0$ with $P_* = (\mathbf{x}_*, z_*) \in V^{\mathrm{sm}}(\mathcal{O}_w^5)$, and some algebraic 3-fold slice $W_3 = V \cap \{x_j = h(\mathbf{x}_{\neq j})\}$ yields $\mathbf{x}'_*$ with $w(\partial_z F(\mathbf{x}'_*, z_*)) = \mu$ and $(p-1) w(F(\mathbf{x}'_*, z_*)) > p\mu$, then $P'_* = (\mathbf{x}'_*, z'_*) \in W_3^{\mathrm{sm}}(K)$ and **`CP-3` (`#151`-legal) immediately implies $W_3^{\mathrm{sm}}(E_0) \neq \emptyset \implies V^{\mathrm{sm}}(E_0) \neq \emptyset$**!*
> 4. **(Exact Sharpness Counterexample at $(p - 1)\gamma = p\mu$):** *For EVERY prime $p \ge 2$, the hypersurface $F(x_1, z) = z^p - x_1^{p-1} z + x_1^p = 0$ at $z_* = 0$ has $\mu = (p-1) w(x_1)$, $\gamma = p\, w(x_1)$ (exact boundary $(p-1)\gamma = p\mu$), and rescaled equation $u^p - u + 1 = 0$, which has ZERO roots in $\mathbb{F}_p$ (so no root in $\mathbb{F}_p((t))$!).*

**Proof.**
**(1)** If $F(\mathbf{x}'_*, z_*) = 0$ then $z'_* = z_*$ already works. Otherwise set $\eta_0 := -F(\mathbf{x}'_*, z_*) / \partial_z F(\mathbf{x}'_*, z_*)$, so $w(\eta_0) = \gamma - \mu > 0$, and substitute $z = z_* + \eta_0 u$. By the exact Hasse–Schmidt Taylor expansion (valid over any ring of any characteristic):
$$F(\mathbf{x}'_*, z_* + \eta_0 u) \;=\; F(\mathbf{x}'_*, z_*) + \partial_z F(\mathbf{x}'_*, z_*)\,\eta_0 u + \sum_{r=2}^{\deg_z F} D_z^{(r)} F(\mathbf{x}'_*, z_*)\,\eta_0^r u^r.$$
Dividing by $F(\mathbf{x}'_*, z_*) = -\partial_z F(\mathbf{x}'_*, z_*)\,\eta_0 \neq 0$ produces the rescaled polynomial
$$\widetilde{G}(u) \;:=\; \frac{F(\mathbf{x}'_*, z_* + \eta_0 u)}{F(\mathbf{x}'_*, z_*)} \;=\; 1 - u + \sum_{r=2}^{\deg_z F} d_r u^r, \qquad d_r \;:=\; \frac{D_z^{(r)} F(\mathbf{x}'_*, z_*)\,\eta_0^r}{F(\mathbf{x}'_*, z_*)}.$$
For every $r \ge 2$, the exact valuation of $d_r$ is:
$$w(d_r) \;=\; \beta_r + r(\gamma - \mu) - \gamma \;=\; \beta_r + (r - 1)\gamma - r\mu \;>\; 0.$$
Thus $\widetilde{G}(u) \in \mathcal{O}_w[u]$ and reduces modulo $\mathfrak{m}_w$ to $\overline{\widetilde{G}}(u) = 1 - u \in E_0[u]$, which has the simple root $\bar{u} = 1$ ($\overline{\widetilde{G}}'(1) = -1 \in E_0^\times$). By Henselianity of $(K, w)$ (of **arbitrary rank!**), there is a unique $u_* \in 1 + \mathfrak{m}_w \subset \mathcal{O}_w^\times$ with $\widetilde{G}(u_*) = 0$. Set $z'_* := z_* + \eta_0 u_* \in \mathcal{O}_w$; then $F(\mathbf{x}'_*, z'_*) = 0$, $w(z'_* - z_*) = w(\eta_0) = \gamma - \mu > 0$, and
$$\partial_z F(\mathbf{x}'_*, z'_*) \;=\; \partial_z F(\mathbf{x}'_*, z_*)\bigl(-\widetilde{G}'(u_*)\bigr) \;=\; \partial_z F(\mathbf{x}'_*, z_*)\Bigl(1 - \sum_{r=2}^{\deg_z F} r\, d_r u_*^{r-1}\Bigr) \;\in\; \partial_z F(\mathbf{x}'_*, z_*)\cdot (1 + \mathfrak{m}_w),$$
so $w(\partial_z F(\mathbf{x}'_*, z'_*)) = \mu < \infty$.

**(2)** For an Ore $p$-polynomial, $D_z^{(r)} F \equiv 0$ unless $r = p^k$ ($k \ge 1$), where $\beta_{p^k} = w(c_k(\mathbf{x}'_*)) \ge 0$. Since $(p^k - 1)\gamma - p^k\mu = \frac{p^k - 1}{p - 1}\bigl((p-1)\gamma - p\mu\bigr) + \frac{p^k - p}{p - 1}\mu \ge (p-1)\gamma - p\mu > 0$ for every $k \ge 1$ (using $\mu \ge 0$), hypothesis (1) holds automatically!

**(3)** At $P'_* = (\mathbf{x}'_*, z'_*) \in W_3(K)$, the $2 \times 5$ Jacobian of $(F, x_j - h(\mathbf{x}_{\neq j}))$ has full rank $2$ because $\partial_z(x_j - h) = 0$, $\partial_{x_j}(x_j - h) = 1$, and $\partial_z F(P'_*) \neq 0$. Thus $P'_* \in W_3^{\mathrm{sm}}(K) \subset V^{\mathrm{sm}}(K)$. Applying `#151`-legal `CP-3` (Cossart–Piltant 2008/2009 non-embedded resolution of projective 3-folds over ANY field $E_0$) to the projective closure of the irreducible component of $W_3$ through $P'_*$ produces a regular projective 3-fold $\widetilde{W}_3$; the center $\mathfrak{p}$ of $w$ on $\widetilde{W}_3$ has residue field $\kappa(\mathfrak{p}) \subseteq K w = E_0 \implies \kappa(\mathfrak{p}) = E_0$, so $\mathfrak{p}$ is **smooth over $E_0$** (even when $E_0$ is imperfect, by EGA IV$_4$ Prop. 17.15.1 / Stacks Tag `00T2`: regular + separable residue field $\implies$ smooth!). Largeness of $E_0$ yields Zariski-dense smooth $E_0$-points on $\widetilde{W}_3$, hitting the nonempty open pullback of $W_3^{\mathrm{sm}}$ and producing a point of $W_3^{\mathrm{sm}}(E_0) \subset V^{\mathrm{sm}}(E_0)$.

**(4)** Setting $z = x_1 u$ in $z^p - x_1^{p-1} z + x_1^p = 0$ yields $x_1^p(u^p - u + 1) = 0$; $u^p - u + 1$ has no root in $\mathbb{F}_p$ since $c^p \equiv c \pmod p$ for all $c \in \mathbb{F}_p$. $\square$

> **Why the Rescaled-Unit Proof Strictly Beats Naive Frobenius–Newton on Rank $\ge 2$ (`Suite 3A`, [L670–L681](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L670-L681)):**
> On a Rank-1 valuation, iterating $z_{n+1} = z_n + F(\mathbf{x}'_*, z_n)/a(\mathbf{x}'_*)$ triples the excess $(p-1)w(G(z_n)) - p\mu$ at each step and crosses $2\mu$ in finitely many steps (verified for $p \in \{3, 5\}$ in `Suite 3A`, [L646–L668](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L646-L668)). On a **Rank-2** value group $\Gamma_w = \mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$ with $p = 3$, $\mu = (12, 0)$, and $\gamma = (18, 1) > \frac{3}{2}\mu = (18, 0)$, every finite Frobenius–Newton step has excess $(0, 2 \cdot 3^n) \ll (12, 0)$ and **NEVER reaches $2\mu = (24, 0)$**, yet our 4-line rescaled-unit Hensel proof gives $w(d_1) = 2\gamma - 3\mu = (0, 2) > (0, 0)$ and lifts in **1 Hensel step**!

---

### 3.2 Theorem `HAHN-FREE-COORD-TRUNCATION-1D` & `Corollary PARAMETRIC-3FOLD-CRAMER-TRUNCATION` `[Proved here]` `(U-large)`

For any Hahn series $x = \sum_{q \in \mathbb{Q}_{\ge 0}} c_q s^q \in E_0[[s^{\mathbb{Q}_{\ge 0}}]]$, define its **first support accumulation threshold**:
$$\gamma_{\mathrm{acc}}(x) \;:=\; \inf\bigl\{\, q \in \mathbb{R}_{\ge 0} \;\big|\; \operatorname{supp}(x) \cap [0, q] \text{ is infinite} \,\bigr\} \;\in\; \mathbb{R}_{\ge 0} \cup \{+\infty\}.$$
Because $\operatorname{supp}(x)$ is well-ordered, $\gamma_{\mathrm{acc}}(x) > \theta$ holds **if and only if** $\operatorname{supp}(x) \cap [0, \theta]$ is finite, in which case the truncation $x_{\le \theta} := \sum_{q \le \theta} c_q s^q$ is a **finite** sum in $E_0[s^{1/D}]$ and strictly satisfies $w(x - x_{\le \theta}) = \min(\operatorname{supp}(x) \cap (\theta, \infty)) > \theta$!

> **Theorem 3.2 (`HAHN-FREE-COORD-TRUNCATION-1D`) `[Proved here]` `(U-large)`.** *Let $E_0$ be ANY large field (perfect or imperfect, any characteristic $p \ge 0$), $K = E_0((s^{\mathbb{Q}}))$, and $V = V(F_1, \dots, F_c) \subset \mathbb{A}^{d+c}_{E_0}$ ($d \ge 1, c \ge 1$) with smooth point $P_* = (\mathbf{x}_*, \mathbf{z}_*) \in V^{\mathrm{sm}}(\mathcal{O}_w^{d+c})$ such that $\det J_{\mathbf{z}} \mathbf{F}(P_*) \neq 0$, with $\mu_{\mathbf{z}} := w(\det J_{\mathbf{z}} \mathbf{F}(P_*)) \in \mathbb{Q}_{\ge 0}$.*
>
> *Define the Hensel threshold $\Theta := 2\mu_{\mathbf{z}}$ in general, OR $\Theta := \frac{p}{p-1}\mu_{\mathbf{z}}$ when $c = 1$ and $F_1(\mathbf{x}, z)$ is an Artin–Schreier / Ore $p$-polynomial in $z$ (via `Theorem 3.1`).*
>
> *If **ALL $d$ free coordinates** satisfy $\gamma_{\mathrm{acc}}(x_{j,*}) > \Theta$ ($j = 1, \dots, d$) — with **ZERO restriction on the dependent coordinates $\mathbf{z}_*$** (which may have arbitrary unbounded $p$-power Artin–Schreier / Hahn Zeno towers!) — then **$V^{\mathrm{sm}}(E_0) \neq \emptyset$**, proved using **1D Dedekind normalization ONLY** (zero higher-dimensional resolution!).*

**Proof.**
1. For each $j = 1, \dots, d$, since $\gamma_{\mathrm{acc}}(x_{j,*}) > \Theta$, $\operatorname{supp}(x_{j,*}) \cap [0, \Theta]$ is finite. Let $D \in \mathbb{Z}_{\ge 1}$ be the least common multiple of all denominators appearing in $\bigcup_{j=1}^d (\operatorname{supp}(x_{j,*}) \cap [0, \Theta])$, set $\tau := s^{1/D}$, and let $P_j(\tau) := (x_{j,*})_{\le \Theta} \in E_0[\tau]$. Then $w(P_j(\tau) - x_{j,*}) > \Theta$ for every $j$.
2. Because $\mathbf{F} \in E_0[\mathbf{x}, \mathbf{z}]^c \subset \mathcal{O}_w[\mathbf{x}, \mathbf{z}]^c$, we have $w(\mathbf{F}(P(\tau), \mathbf{z}_*)) > \Theta$, and since $\Theta \ge \mu_{\mathbf{z}}$ (with strict inequality whenever $\mu_{\mathbf{z}} > 0$; if $\mu_{\mathbf{z}} = 0$, $w(P_j(\tau) - x_{j,*}) > 0$ already preserves the unit $\det J_{\mathbf{z}} \mathbf{F} \in \mathcal{O}_w^\times$), $w(\det J_{\mathbf{z}} \mathbf{F}(P(\tau), \mathbf{z}_*)) = \mu_{\mathbf{z}}$. By multivariate Hensel–Cramer (when $\Theta = 2\mu_{\mathbf{z}}$) or `Theorem 3.1` (when $c = 1$ is Ore/$p$-polynomial and $\Theta = \frac{p}{p-1}\mu_{\mathbf{z}}$), there exists a unique $\mathbf{z}'_* \in \mathcal{O}_w^c$ solving $\mathbf{F}(P(\tau), \mathbf{z}'_*) = \mathbf{0}$ with $\det J_{\mathbf{z}} \mathbf{F}(P(\tau), \mathbf{z}'_*) \neq 0$.
3. Define the affine $E_0$-variety $C := V(\mathbf{F}(P_1(T), \dots, P_d(T), \mathbf{Z})) \subset \mathbb{A}^{1+c}_{E_0}$. Its $K$-point $Q_* := (\tau, \mathbf{z}'_*) \in C(K)$ satisfies $\operatorname{rank} J_{\mathbf{Z}}(Q_*) = c$, so $\dim T_{Q_*} C = 1$. Since $C$ is cut out by $c$ equations in $\mathbb{A}^{1+c}$, every irreducible component has $\dim \ge 1$; thus $Q_*$ is a smooth $K$-point on a unique irreducible 1D curve $C_0 \subseteq C$, and since $\tau$ is transcendental over $E_0$, $Q_*$ maps to the generic point of $C_0$ (separably generated over $E_0$ with separating transcendence basis $\{T\}$!).
4. Let $\pi : \overline{\widetilde{C}_0} \to \overline{C_0}$ be the **1D Dedekind projective normalization** of $\overline{C_0}$. Restricting $w$ to $E_0(C_0) \hookrightarrow K$ gives a nontrivial valuation on a 1D function field (automatically discrete of rank $1$ by Abhyankar's inequality!) with residue field $E_0 \subseteq E_0(C_0) w \subseteq K w = E_0 \implies E_0(C_0) w = E_0$. Its center $\mathfrak{p} \in \overline{\widetilde{C}_0}$ is a regular closed point with residue field $\kappa(\mathfrak{p}) = E_0$, hence **smooth over $E_0$** even when $E_0$ is imperfect (EGA IV$_4$ Prop. 17.15.1 / Stacks Tag `00T2`). Because $E_0$ is large, $\overline{\widetilde{C}_0}^{\mathrm{sm}}(E_0)$ is Zariski-dense in $\overline{\widetilde{C}_0}$, hitting the nonempty open preimage of $\{q \in C_0^{\mathrm{sm}} : (P(T(q)), \mathbf{Z}(q)) \in V^{\mathrm{sm}}\}$ (nonempty as it contains $Q_*$) and producing a point of $V^{\mathrm{sm}}(E_0)$. $\square$

> **Corollary 3.3 (`PARAMETRIC-3FOLD-CRAMER-TRUNCATION`) `[Proved here]` `(U-large)` (`#151`-legal `CP-3`).** *Under the hypotheses of `Theorem 3.2` with $d \ge 4$, suppose that **at least $k = d - 2$ of the $d$ free coordinates** (for a 4-fold $d = 4$: **just $2$ of the $4$ free coordinates**!) satisfy $\gamma_{\mathrm{acc}}(x_{j,*}) > \Theta$. Then collapsing those $d - 2$ truncated coordinates onto ONE common parameter $T = s^{1/D}$ defines a smooth **3-fold** $W_3 \subset \mathbb{A}^{3+c}_{E_0}$ with smooth $K$-point $Q_* \in W_3^{\mathrm{sm}}(K)$, and `#151`-legal **`CP-3`** immediately implies **$V^{\mathrm{sm}}(E_0) \neq \emptyset$**!*
>
> *In particular, any surviving $E_0((s^{\mathbb{Q}}))$ 4-fold obstruction MUST have **at least $3$ of its $4$ free coordinates** exhibiting infinite accumulation below $\Theta$ ($\gamma_{\mathrm{acc}}(x_{j,*}) \le \Theta$)!*

**Proof.** Without loss of generality let $x_{1,*}, \dots, x_{d-2,*}$ satisfy $\gamma_{\mathrm{acc}}(x_{j,*}) > \Theta$, and replace them by $P_1(\tau), \dots, P_{d-2}(\tau) \in E_0[\tau]$ ($\tau = s^{1/D}$) while keeping $x_{d-1,*}, x_{d,*}$ untouched. The perturbation has valuation $> \Theta$, so Hensel–Cramer (or `Theorem 3.1`) yields $\mathbf{z}'_* \in \mathcal{O}_w^c$ solving $\mathbf{F}(P_1(\tau), \dots, P_{d-2}(\tau), x_{d-1,*}, x_{d,*}, \mathbf{z}'_*) = \mathbf{0}$ with $\det J_{\mathbf{z}} \neq 0$. Thus $Q_* := (\tau, x_{d-1,*}, x_{d,*}, \mathbf{z}'_*)$ is a smooth $K$-point of the **3-fold** $W_3 = V(\mathbf{F}(P_1(T), \dots, P_{d-2}(T), x_{d-1}, x_d, \mathbf{Z})) \subset \mathbb{A}^{3+c}_{E_0}$ ($\dim T_{Q_*} W_3 = 3$). Applying `#151`-legal `CP-3` to the projective closure of the irreducible component of $W_3$ through $Q_*$ yields a regular projective 3-fold $\widetilde{W}_3$ with center $\mathfrak{p}$ of residue field $\kappa(\mathfrak{p}) = E_0$ (smooth over $E_0$ by Stacks `00T2`), and largeness of $E_0$ gives $W_3^{\mathrm{sm}}(E_0) \neq \emptyset \implies V^{\mathrm{sm}}(E_0) \neq \emptyset$. $\square$

**Live Wild 3-Power Hahn Erasure Verification (`Suite 3C`, [L693–L727](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L693-L727)):**
On the char-3 4-fold $z^3 - x_1^6 z - x_1^3(x_2^3 + t x_3^3) = 0$ pulled back along $x_1 = \tau^3$, $x_2 = -t \tau^3 + \tau^5$, $x_3 = \tau^5$, shifting $z = -t \tau^6 + \tilde{z}$ yields the 1D curve $C_1 : \tilde{z}^3 - \tau^{18} \tilde{z} - \tau^{24} = 0$, whose naive Hahn root $\tilde{z} = \sum_{n \ge 1} \tau^{9 - 1/3^{n-1}}$ has unbounded $3$-power denominators — yet 1D Dedekind normalization (`e = 3`) uniformizes $C_1$ rationally via $\tau(\sigma) = \sigma^3/(1 - \sigma^2)$, $\tilde{z}(\sigma) = \sigma^{24}/(1 - \sigma^2)^9 \in \mathbb{F}_3[[\sigma]]$, verified verbatim mod $\sigma^{120}$ AND lifted to an exact smooth $\mathbb{F}_3[[t]]$-point of the 4-fold mod $t^{120}$!

---

### 3.3 Why Fine-$v^*$ Reduction + Greenberg Alone Cannot Bypass $\mu > 0$

> **Proposition 3.4 (`FINE-VALUATION-REDUCTION-OBSTRUCTION`) `[Proved here]` `[Obstruction]` `(U-ADF)`.** *Let $(K^*, v^*) \models T_{\mathrm{ADF}}$ with $v^* = v_t \circ w$ and canonical $t$-adic completion map*
> $$\rho_\infty \;:\; \mathcal{O}_{v^*} \;\longrightarrow\; \varprojlim_{m \ge 1} \mathcal{O}_{v^*} / t^m \mathcal{O}_{v^*} \;\cong\; \mathbb{F}_p[[t]].$$
> *Then $\ker(\rho_\infty) = \bigcap_{m \ge 1} t^m \mathcal{O}_{v^*} = \mathfrak{m}_w$ and $\operatorname{im}(\rho_\infty) = \mathcal{O}_{E_0} \subset \mathbb{F}_p[[t]]$, so $\rho_\infty$ factors canonically as $\mathcal{O}_{v^*} \twoheadrightarrow \mathcal{O}_{v^*} / \mathfrak{m}_w = \mathcal{O}_{E_0} \hookrightarrow \mathbb{F}_p[[t]]$. In particular, for EVERY smooth point $P_* \in (V^{\mathrm{sm}} \cap \mathfrak{m}_w^N)(K^*)$ with $\mu(V, P_*) > 0$, the fine-valuation reduction $\rho_\infty(P_*) = \operatorname{res}_w(P_*)$ lands identically inside the singular locus $V^{\mathrm{sing}}(\mathcal{O}_{E_0})$!*

**Proof.** In $\Gamma_{v^*}$, an element $x \in \mathcal{O}_{v^*}$ lies in $\bigcap_{m \ge 1} t^m \mathcal{O}_{v^*}$ iff $v^*(x) \ge m \cdot v^*(t)$ for EVERY $m \in \mathbb{Z}_{\ge 1}$, which by definition of the minimal convex subgroup $\Delta_0 = \mathbb{Z} \cdot v^*(t)$ holds iff $v^*(x) > \Delta_0 \iff w(x) > 0 \iff x \in \mathfrak{m}_w$. Thus $\rho_\infty$ is precisely the $w$-residue map restricted to $\mathcal{O}_{v^*} = \{x \in \mathcal{O}_w : \operatorname{res}_w(x) \in \mathcal{O}_{E_0}\}$. Consequently, $\rho_\infty(P_*)$ annihilates every coordinate of $P_* \in \mathfrak{m}_w^N$, mapping $P_*$ to $\mathbf{0} \in V^{\mathrm{sing}}(\mathcal{O}_{E_0})$ whenever $\mu > 0$ — so Greenberg approximation applied to $\rho_\infty(P_*)$ yields ONLY the singular point $\mathbf{0}$ (verified lexicographically and symbolically on `BOSS-R23-2` in `Suite 3D`, [L729–L756](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L729-L756)). $\square$

---

## §4 Live Verbatim Double Knockout of `#363 BOSS-R23-2` & Tropically-Singular Upgrade `BOSS-R23-2+` (`Suite 4`)

Recall the verbatim `#363` Track Y2 boss equation over $E_0 = \mathbb{F}_3(t)^h$ in $K_2 = E_0((s^{\mathbb{Q}}))$:
$$F_{\mathrm{R23\text{-}2}}(x_1, x_2, x_3, x_4, z) \;:=\; z^3 \;-\; x_1^{12} z \;+\; t\bigl(x_1 + x_2 + x_3 + x_4\bigr)^3 \;+\; x_1^{12}\bigl((x_2 - 2 x_1)^2 + (x_3 - x_1)^2 + (x_4 - 2 x_1)^2\bigr) \;+\; t^2 x_1^{19} \;=\; 0,$$
at the smooth point $P_* \in (V_{\mathrm{R23\text{-}2}}^{\mathrm{sm}} \cap \mathfrak{m}_w^5)(E_0((s^{\mathbb{Q}})))$ with $x_{1,*} = s + \eta_1$, $x_{3,*} = s + \eta_3$, $x_{4,*} = 2s + \eta_4$ ($\eta_j = \sum_{n \ge 1} s^{2 - 1/3^{4^{4n+j}}}$, breadth $2$), and $x_{2,*} = -(x_{1,*} + x_{3,*} + x_{4,*}) + \tau_2$ ($\tau_2 = \sum_{n \ge 1} s^{7 - 1/3^{4^{4n+2}}}$, breadth $7$), where $\partial_z F_{\mathrm{R23\text{-}2}} = -x_1^{12}$ ($\mu = 12$) and all $\partial_{x_j} F_{\mathrm{R23\text{-}2}}$ have valuation $\ge 14 > 12$.

We crush `BOSS-R23-2` **verbatim** via **TWO independent general mechanisms** (ZERO ad hoc hyperplane guessing!), and then crush a harder **tropically-singular upgrade `BOSS-R23-2+`** that kills Route 2!

### 4.1 Route 1 (`Suite 4A`, [L770–L790](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L770-L790)) — `Theorem 3.1` (`CHAR-P-HENSEL-WINDOW-SHARPENING`) + `#151`-Legal `CP-3`

Take the linear 3-fold slice $W_3 := V_{\mathrm{R23\text{-}2}} \cap \{x_1 + x_2 + x_3 + x_4 = 0\}$, replacing $x_{2,*}$ by $x'_{2,*} := -(x_{1,*} + x_{3,*} + x_{4,*}) = x_{2,*} - \tau_2$ while keeping $(x_{1,*}, x_{3,*}, x_{4,*}, z_*)$ unchanged!
- Since $\partial_z F_{\mathrm{R23\text{-}2}} = -x_1^{12}$ does not depend on $x_2$, we have $\mu' = w(\partial_z F(\mathbf{x}'_*, z_*)) = 12 = \mu$ identically.
- In $\mathbb{F}_3$, $d_{2,*} := x_{2,*} - 2 x_{1,*} = -(s + s + 2s + \eta_1 + \eta_3 + \eta_4) + \tau_2 - 2(s + \eta_1) = -\eta_3 - \eta_4 + \tau_2$ (note $-3\eta_1 \equiv 0 \pmod 3$!), with exact valuation $w(d_{2,*}) = w(\eta_3) = 2 - \epsilon_3$ ($\epsilon_3 = 1/3^{4^7}$).
- Thus the exact slice residual $\Delta F := F_{\mathrm{R23\text{-}2}}(\mathbf{x}'_*, z_*)$ is:
  $$\Delta F \;=\; -t\tau_2^3 \;+\; x_{1,*}^{12}\bigl(d_{2,*}\tau_2 + \tau_2^2\bigr).$$
  Compare the valuations of its terms (where $\epsilon_2 = 1/3^{4^6} \gg \epsilon_3 = 1/3^{4^7}$):
  - $w(-t\tau_2^3) = 3(7 - \epsilon_2) = 21 - 3\epsilon_2$,
  - $w(x_{1,*}^{12} d_{2,*} \tau_2) = 12 + (2 - \epsilon_3) + (7 - \epsilon_2) = 21 - \epsilon_2 - \epsilon_3 > 21 - 3\epsilon_2$,
  - $w(x_{1,*}^{12} \tau_2^2) = 26 - 2\epsilon_2$.
  Hence $\gamma := w(F_{\mathrm{R23\text{-}2}}(\mathbf{x}'_*, z_*)) = 21 - 3\epsilon_2 \in (20, 21) \subset (18, 24) = \bigl(\frac{3}{2}\mu, 2\mu\bigr)$!
- **Knockout via `Theorem 3.1`:** Since $F_{\mathrm{R23\text{-}2}}$ is an Artin–Schreier $3$-polynomial in $z$ and $2\gamma - 3\mu = 2(21 - 3\epsilon_2) - 36 = 6 - 6\epsilon_2 > 0$, `Theorem 3.1(2)` lifts $z_*$ to a smooth point $P'_* = (\mathbf{x}'_*, z'_*) \in W_3^{\mathrm{sm}}(E_0((s^{\mathbb{Q}})))$ in **1 rescaled-unit Hensel step** (and in 1 Frobenius–Newton step reaches $3(\gamma - 12) = 27 - 9\epsilon_2 > 24 = 2\mu$!), and `Theorem 3.1(3)` (`CP-3`) immediately certifies **$V_{\mathrm{R23\text{-}2}}^{\mathrm{sm}}(E_0) \neq \emptyset$**!

### 4.2 Route 2 (`Suite 4B`, [L792–L869](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L792-L869)) — 0-Blowup Constructive `TROP-CONE-DISCRETE-REPLACEMENT` (ZERO `CP-3`!)

Even without `CP-3`, apply the unimodular linear shift $u_s = x_1 + x_2 + x_3 + x_4$, $y_3 = x_3 - x_1$, $y_4 = x_4 - 2 x_1$ (so $x_2 - 2 x_1 = u_s - y_3 - y_4$). Then in char 3:
$$(x_2 - 2 x_1)^2 + (x_3 - x_1)^2 + (x_4 - 2 x_1)^2 \;=\; 2(y_3^2 + y_3 y_4 + y_4^2) + u_s(y_3 + y_4) + u_s^2.$$
At $P_*$ ($w(x_1) = 1$, $w(y_3) = w(y_4) \approx 2$, $w(z) \approx 16/3$, $w(u_s) \approx 7$), the exact tropical initial form is:
$$\operatorname{in}_w(F_{\mathrm{R23\text{-}2}}) \;=\; z^3 + 2 x_1^{12}(y_3^2 + y_3 y_4 + y_4^2),$$
which is **tropically SMOOTH** at $(x_1, y_3, y_4, z) = (1, 2, 1, 1) \in (\mathbb{F}_3^\times)^4$: symbolically $\partial_{y_3} \operatorname{in}_w(1, 2, 1, 1) = 1 \neq 0 \pmod 3$!
Choosing the minimal positive integer cone vector $\mathbf{d} = (d_{x_1}, d_{u_s}, d_{y_3}, d_{y_4}, d_z) = (2, 11, 3, 3, 10)$ yields strictly separating weights on ALL terms (`30, 30, 34, 34, 38, 40, 46`), and setting $x_1 = t^2$, $u_s = 2 t^{11}$, $y_4 = t^3$, $z = t^{10}$ lifts $y_3 = t^3(2 + \cdots) \in \mathbb{F}_3[[t]]$ in **0 blowups** to a **100% live verbatim solution** of $F_{\mathrm{R23\text{-}2}} \equiv 0 \pmod{t^{120}}$ with:
- ALL 5 coordinates strictly in $\mathfrak{m}_{\mathbb{F}_3[[t]]}$: $v_t(x_1, x_2, x_3, x_4, z) = (2, 2, 2, 2, 10)$;
- ALL 5 equation terms 100% LIVE (zero zeroed hyperplanes!): $v_t(z^3) = 30$, $v_t(x_1^{12} q_{\mathrm{def}}) = 30$, $v_t(x_1^{12} z) = 34$, $v_t(t u_s^3) = 34$, $v_t(t^2 x_1^{19}) = 40$;
- Smooth partial $\partial_z F_{\mathrm{R23\text{-}2}} = 2 t^{24} \neq 0$!

### 4.3 Tropically-Singular Upgrade `BOSS-R23-2+` (`Suite 4C`, [L871–L965](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L871-L965)) — Smashed by `SELECTIVE-CARTIER-DROP` (0 Blowups!)

To stress-test our mechanisms beyond `BOSS-R23-2`, upgrade the quadratic $q_{\mathrm{def}}$ to pure cubes so that **ALL spatial partials $\partial_{u_s}, \partial_{y_3}, \partial_{y_4} \equiv 0 \pmod 3$ identically** (completely killing Route 2 / `TROP-CONE`!):
$$F_{\mathrm{R23\text{-}2+}}(x_1, x_2, x_3, x_4, z) \;:=\; z^3 - x_1^{12} z + t(x_1 + x_2 + x_3 + x_4)^3 + x_1^{10}(x_3 - x_1)^3 + x_1^{12}(x_4 - 2 x_1)^3 + t^2 x_1^{19} \;=\; 0.$$
1. **Route 1 (`Theorem 3.1`)** STILL smashes `BOSS-R23-2+` on the slice $u_s = 0$ (exact same window $3 w(\tau_2) \in (18, 24)$!).
2. **Route 3 (`Theorem 2.1(2)` — FULL Non-Cube `SELECTIVE-CARTIER-DROP`, 0 Blowups, ZERO `CP-3`!):** Leaving $(u_s, y_3, y_4)$ **unexpanded** while Cartier-expanding ONLY $x_1 = u_0^3 + t u_1^3 + t^2 u_2^3$ and $z = z_0^3 + t z_1^3 + t^2 z_2^3$ (working over ALL of $K^*$ — NO $x_1 \in (K^*)^3$ restriction!) splits $F_{\mathrm{R23\text{-}2+}} \equiv G_0^3 + t G_1^3 + t^2 G_2^3 \pmod 3$ into:
   $$\begin{aligned}
   G_0 &\;=\; z - x_1^4 z_0 + u_0 x_1^3 y_3 + x_1^4 y_4 + t u_1 x_1^6 \;=\; 0,\\
   G_1 &\;=\; u_s - x_1^4 z_1 + u_1 x_1^3 y_3 + t u_2 x_1^6 \;=\; 0,\\
   G_2 &\;=\; u_0 x_1^6 - x_1^4 z_2 + u_2 x_1^3 y_3 \;=\; 0.
   \end{aligned}$$
   - **Verified 10-variable exact symbolic polynomial identity** $G_0^3 + t G_1^3 + t^2 G_2^3 \equiv F_{\mathrm{R23\text{-}2+}}$ in $\mathbb{F}_3[t, u_0, u_1, u_2, z_0, z_1, z_2, u_s, y_3, y_4]$ (`lhs_sym10 == rhs_sym10`, [L897–L914](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L897-L914)).
   - **Exact symbolic Jacobian drop:** The $3 \times 3$ submatrix $\frac{\partial(G_0, G_1, G_2)}{\partial(y_4, u_s, z_2)} = \operatorname{diag}(x_1^4, 1, -x_1^4)$ has exact determinant **$-x_1^8$**, dropping $\mu = 12 w(x_1) \longrightarrow \mu' \le 8 w(x_1)$ **unconditionally for EVERY $x_1 \neq 0$** (and further to $\frac{22}{3} w(x_1)$ via $\det \frac{\partial(G_0, G_1, G_2)}{\partial(y_3, u_s, z_2)} = -u_0 x_1^7$ when $u_0$ dominates $x_1$) in **0 blowups**!
   - **Live verbatim non-cube solution (`Suite 4C`, [L923–L965](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py#L923-L965)):** At genuinely non-cube $x_1 = t^3 + t^4 + t^5 \notin E_0^3$ ($u_0 = u_1 = u_2 = t$, $z_0 = z_1 = t^6$, $y_3 = t^7$), solving $(G_2, G_1, G_0)$ linearly for $(z_2, u_s, y_4)$ produces a smooth point strictly in $\mathfrak{m}_{\mathbb{F}_3[[t]]}^5$ (`v_t = (3, 3, 3, 3, 17)`), with ALL 6 equation terms 100% LIVE (`51, 53, 52, 51, 51, 59`) and verbatim $F_{\mathrm{R23\text{-}2+}} \equiv 0 \pmod{t^{125}}$!

---

## §5 Exact Remaining `[Open]` Frontier (`OPEN_ADF_CORE`) & Verification Ledger

### 5.1 What Track Y2 Has Closed vs. What Remains `[Open]`

Combining `Theorems 1.1–3.2`, `Corollary 3.3`, and `Propositions 1.3 & 3.4` pinpoints the exact irreducible core of `(R4)` inside the ADF setting $(K^*, w)$ / $E_0((s^{\mathbb{Q}}))$ (`[Open]`):

> **Definition (`OPEN_ADF_CORE` `[Open]`):** A smooth 4-fold $V = V(F) \subset \mathbb{A}^5_{E_0}$ over $E_0 = \mathbb{F}_p(t)^h$ with smooth $E_0((s^{\mathbb{Q}}))$-point $P_* = (\mathbf{x}_*, z_*) \in V^{\mathrm{sm}}(\mathcal{O}_w^5)$ escapes ALL mechanisms of Track Y2 (`Theorems 2.1, 3.1, 3.2`, `Corollary 3.3`, and `TROP-CONE`) ONLY IF simultaneously:
> 1. **At least 3 of the 4 free coordinates** have unbounded-denominator Hahn accumulation strictly below the sharpened Hensel threshold ($\gamma_{\mathrm{acc}}(x_{j,*}) \le \frac{p}{p-1}\mu$ for Ore/AS, or $\le 2\mu$ in general — escaping `Corollary 3.3` and `Theorem 3.2`);
> 2. **No algebraic 3-fold slice** reaches the sharpened Hensel window $(p-1)\gamma > p\mu$ (escaping `Theorem 3.1` — note at $p = 2$, the window collapses to $\gamma > 2\mu$, matching `BOSS-R23-1`!);
> 3. **No unimodular shift** exposes a smooth tropical face (`TROP-CONE` blocked);
> 4. **No variable subset $S$** appears purely as $p$-th powers whose `SELECTIVE-CARTIER-DROP` drops $\mu$ below the breadth barrier (escaping `Theorem 2.1(2)` — note that full Cartier–Weil descent conserves $\mu$ by `Theorem 2.1(1)`!).

And we have proved **three sharp non-shortcuts** (`[Obstruction]`):
- **Perfect-hull Kuhlmann Tame AKE is FALSE on $K^*_{\mathrm{perf}}$** (`Theorem 1.2`: $u^p - u = t^{-1} s^{-p}$ creates immediate degree-$p$ Artin–Schreier defect upon adjoining $t^{1/p^\infty}$);
- **Naive $E_0(t^{1/p^n})$-descent fails** (`Proposition 1.3`: $x^2 + xy + y^2 + t = 0$);
- **Fine-$v^*$ reduction + Greenberg collapses $\mathfrak{m}_w$ to $V^{\mathrm{sing}}(\mathcal{O}_{E_0})$** (`Proposition 3.4`).

### 5.2 Complete Machine Verification Ledger

Command executed:
```bash
/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py
```
Exact output:
```text
LAB_R23_ADF_DIVISIBLE_SHORTCUT_PASS s1=9 s2=6 s3=9 s4=10 total=34
STRICT_AST8=0/0/0/0/0/0/0/0
BAD_CALLS=[]
UNUSED_DEFS=[]
DEAD_LOCALS={}
EXIT=0
```

| Suite | Checks | Exact Coverage in [lab_r23_adf_divisible_shortcut.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r23_adf_divisible_shortcut.py) |
|---|---|---|
| `Suite 1` (`s1`) | `9` | `1A` Cartier orthogonality ($p \in \{2,3,5\}$); `1B` `PERFECT-HULL-DEFECT-CREATION` ($p \in \{2,3,5\}$, 11 levels); `1C` `TAME-HULL-DESCENT-OBSTRUCTION` ($p=2$); `1D` `CARTIER-AS-SOLVABILITY` (`f_bad` blocked vs `f_good` solved, $p=3$). |
| `Suite 2` (`s2`) | `6` | `2A` Exact block-circulant norm $\det \mathcal{M}_t(a) = a$ ($p \in \{2,3,5\}$) + $4 \times 4$ block $\det \mathcal{M}_t(M) = \det M$ ($p=2$); `2B` 0-blowup `SELECTIVE-CARTIER-DROP` ($\mu = 10 w(x_1) \to 0$, exact 8-var symbolic identity, symbolic Jacobian rank `2/2` at origin, live mod $t^{95}$). |
| `Suite 3` (`s3`) | `9` | `3A` `CHAR-P-HENSEL-WINDOW-SHARPENING` ($p \in \{3, 5\}$ live mod $t^{110}$ + Rank-2 $\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$ witness beating finite Frobenius–Newton); `3B` sharpness $u^p - u + 1$ ($p \in \{2,3,5\}$); `3C` `HAHN-FREE-COORD-TRUNCATION-1D` ($e=3$ 1D normalization mod $\sigma^{120}$ + 4-fold lift mod $t^{120}$); `3D` `FINE-VALUATION-REDUCTION-OBSTRUCTION` ($\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ + symbolic `BOSS-R23-2` origin rank `0`). |
| `Suite 4` (`s4`) | `10` | `4A` `BOSS-R23-2` Route 1 (`CHAR-P-HENSEL-WINDOW-SHARPENING` on $u_s=0$, exact $d_{2,*} = -\eta_3 - \eta_4 + \tau_2$); `4B` `BOSS-R23-2` Route 2 (0-blowup `TROP-CONE`, symbolic $\partial_{y_3} \operatorname{in}_w = 1$, ALL 5 coords in $\mathfrak{m}_{\mathbb{F}_3[[t]]}$, ALL 5 terms LIVE, verbatim mod $t^{120}$); `4C` `BOSS-R23-2+` (symbolic $\partial_{u_s}=\partial_{y_3}=\partial_{y_4}=0$, 10-var exact symbolic identity `lhs_sym10 == rhs_sym10`, symbolic rank `3/3` + unconditional $\det = -x_1^8$, live non-cube $x_1 = t^3+t^4+t^5$ verbatim mod $t^{125}$). |
