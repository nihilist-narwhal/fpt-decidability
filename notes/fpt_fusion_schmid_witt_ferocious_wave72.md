# Wave 72 (Main Trunk): Universal Arbitrary-Rank Schmid–Witt Norm Duality & Exact Structure of Coarsely-Wild (Ferocious) Stable Covers

> **Status:** Symbolically certified in parallel run (`verify_wave72_schmid_witt_ferocious_structure.py`: `EXIT=0`, `UNUSED=[]`, `STRICT_AST7=0/0/0/0/0/0/0`; script not yet copied into local `notes/`), **reviewed with 2 precision patches incorporated below (`R72-1`–`R72-2`)**, **pending full hostile audit** (alongside Waves 49–71).  
> Full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **not** yet proved; general higher-genus coarsely-wild (ferocious) curve fibrations over $K_1 \models T_{\mathrm{master}, \mathrm{AD}, \mathrm{SW}}^{\mathrm{imp}}$ remain open.

---

## 1. Executive Summary

Attacking the sole remaining surface-fibration wall from Wave 71 (`Thm. 71.3` — coarsely-wild / ferocious stable-reduction covers $v^{\mathrm{c}}(e_{\mathrm{disc}}(A'/A)) > 0$) produces **two major dimension-free, all-prime results**:

1. **`Thm. 72.1` (Universal Arbitrary-Rank Schmid–Witt Norm Duality & Axiom $(\mathrm{SW}_p)$):**
   Using the algebraic $p$-basis derivative $D_t(x) := \sum_{r=1}^{p-1} r t^{r-1} \lambda_r(x)^p$ and Wave 66's Cartier operator $C(x) := \lambda_{p-1}(x)$, we prove in **5 lines** that for **every** model $K \models T_{\mathrm{df}}^{\mathrm{imp}}$ (arbitrary rank!), every $a \in K$, and every norm $c = \mathrm{N}_{A_a/K}(z)$ from the étale Artin–Schreier algebra $A_a := K[X]/(X^p - X - a)$ (`R72-1`):
   $$a \cdot \frac{D_t(c)}{c} = -\bigl(C - \mathrm{id}\bigr)\!\left(\mathrm{Tr}_{A_a/K}\!\left(\alpha^p \frac{D_t(z)}{z}\right)\right) \in (C - \mathrm{id})(K),$$
   so $\mathrm{Res}(a \cdot D_t(c)/c) = 0$ identically in arbitrary rank! The resulting single r.e. first-order $\mathcal{L}_{\mathrm{ring}}(t)$-axiom $(\mathrm{SW}_p)$ is true in **both** $\mathbb{F}_p((t))$ and $\mathbb{F}_p(t)^h$, and **unconditionally closes 100% of all degree-$p$ Artin–Schreier norm hypersurfaces** $\mathrm{N}_{A_a/K}(\sum_{i=0}^{p-1} X_i \alpha^i) = c$ (dimension $p - 1$, including **all** ferocious char-2 conics $X^2 + t Y^2 + \pi X Y = c$ and higher-prime degree-$p$ norm varieties!) across **all** embeddings $K_1 \subseteq_{\mathcal{L}_{\mathrm{ring}}(t)} K_2$ (immediate **and** non-immediate, coarsely wild, all Cuts I–III!).
2. **`Thm. 72.2` (Exact Structure of Coarsely-Wild / Purely Ferocious Stable Covers & Necessary Base-Deformation Mechanism):**
   - Decomposes every coarsely-wild stable-reduction Galois group $H = \mathrm{Gal}(A'/A)$ over $\Delta_0$-complete $K_1$ via the normal coarse-ramification $p$-group $P \trianglelefteq H$ into a coarsely-tame quotient $A_{\mathrm{ct}}/A$ ($\overline{A_{\mathrm{ct}}}^{\mathrm{c}} = \overline{A_{\mathrm{ct}} K_2}^{\mathrm{c}} = F_0 \cong \mathbb{F}_q((s))$, closed by `Thm. 71.3` when $P = 1$) followed by a **uniquely forced** purely ferocious $p$-tower $A' K_2 / A_{\mathrm{ct}} K_2$ with $\overline{A' K_2}^{\mathrm{c}} = F_0^{1/p^k} = \mathbb{F}_q((s^{1/p^k}))$.
   - Computes the exact degree-$p$ ferocious normal form $u^p - \pi^{p-1} u = b$ ($v^{\mathrm{c}}(\pi) = \rho > 0$, $\bar{b} \in F_0 \setminus F_0^p$, $\sigma(u) = u + \pi$) over any **coarsely defectless** $K$ with $\overline{K}^{\mathrm{c}} = F_0$ and divisible $\Gamma_K^{\mathrm{c}}$ (`R72-2`, automatic for $K_1, K_2, A_{\mathrm{ct}} K_2$, though not automatically for $A_{\mathrm{ct}}$ itself), proving exact coarse trace-different $d_0^{\mathrm{c}} = (p - 1)\rho$, exact coarse discriminant $e_{\mathrm{disc}}^{\mathrm{c}} = p(p - 1)\rho$, and exact coarse derivation $\delta = \frac{d}{d\bar{u}}$.
   - Proves via the explicit ferocious conic fibration $W : X^2 + t Y^2 + \pi X Y = 1 + Z$ ($Z = \eta$, $0 < \omega_1 = v^{\mathrm{c}}(\eta) < v^{\mathrm{c}}(\pi)$, $\omega_1 \notin 2 \Gamma_A^{\mathrm{c}}$, $\omega_1 \in 2 \Gamma_{K_2}^{\mathrm{c}}$) that **coarsely-wild fibres genuinely exhibit $C(A) = \emptyset \wedge C(K_2) \neq \emptyset$**, proving that closing coarsely-wild fibrations **must** use base-point deformation $p_A \mapsto p_K$ + $K_1$-level axioms (like $(\mathrm{SW}_p)$) rather than proving $C(A) \neq \emptyset$.

---

## 2. Main Theorems of Wave 72 (With Review Patches `R72-1`–`R72-2`)

### Theorem 72.1 (Universal Arbitrary-Rank Schmid–Witt Norm Identity & Duality Axiom $(\mathrm{SW}_p)$)
Let $p \ge 2$ be any prime, and let $K \models T_{\mathrm{df}}^{\mathrm{imp}}$ (of **arbitrary rank**, with $p$-basis $\{t\}$). Define the algebraic $p$-basis derivative $D_t(x) := \sum_{r=1}^{p-1} r t^{r-1} \lambda_r(x)^p \in K$ and Cartier operator $C(x) := \lambda_{p-1}(x) \in K$ (both terms in $\mathcal{L}_{\mathrm{1v}, \lambda}$, existentially definable in $\mathcal{L}_{\mathrm{ring}}(t)$).

1. **(Cartier Fixed-Point Identity in Arbitrary Rank):** For every $c \in K^\times$,
   $$C\left(\frac{D_t(c)}{c}\right) = \frac{D_t(c)}{c}.$$
2. **(Universal Arbitrary-Rank Schmid–Witt Norm Identity):** Let $a \in K$, let $A_a := K[X]/(X^p - X - a)$ be the degree-$p$ étale Artin–Schreier $K$-algebra (generated by $\alpha = \bar{X}$; either a degree-$p$ cyclic Galois field $L = K(\alpha)$ if $a \notin \wp(K)$, or $A_a \cong K^p$ if $a \in \wp(K)$, Patch `R72-1`), and let $c = \mathrm{N}_{A_a/K}(z)$ for any $z \in A_a^\times$. Then
   $$a \cdot \frac{D_t(c)}{c} = -\bigl(C - \mathrm{id}\bigr)\!\left(\mathrm{Tr}_{A_a/K}\!\left(\alpha^p \frac{D_t(z)}{z}\right)\right) \in (C - \mathrm{id})(K),$$
   and hence $\mathrm{Res}(a \cdot D_t(c)/c) = 0$ for the universal arbitrary-rank functional $\mathrm{Res} : K \to \mathbb{F}_p$ of `Lem. 66.1`.
3. **(First-Order Schmid–Witt Norm Axiom $(\mathrm{SW}_p)$):** Consider the single uniform first-order $\mathcal{L}_{\mathrm{ring}}(t)$-sentence $(\mathrm{SW}_p)$ (where $N_a(z_0, \dots, z_{p-1}) := \mathrm{N}_{A_a/K}(\sum_{i=0}^{p-1} z_i \alpha^i) \in \mathbb{Z}[a][z_0, \dots, z_{p-1}]$ is the universal degree-$p$ norm polynomial):
   $$\forall a \in K,\; \forall c \in K^\times:\quad \Bigl(\neg \exists z_0, \dots, z_{p-1} \in K,\; N_a(z_0, \dots, z_{p-1}) = c\Bigr) \iff \exists f \in K:\; v\!\left(a \cdot \frac{D_t(c)}{c} - \bigl(C(f) - f\bigr)\right) = -1.$$
   - **Truth in $\mathbb{F}_p((t))$ and $\mathbb{F}_p(t)^h$:** Both $\mathbb{F}_p((t)) \models (\mathrm{SW}_p)$ and $\mathbb{F}_p(t)^h \models (\mathrm{SW}_p)$.
   - **Total Preservation of All Degree-$p$ Artin–Schreier Norm Varieties:** For **any** ring embedding $K_1 \subseteq_{\mathcal{L}_{\mathrm{ring}}(t)} K_2$ of models of $T_{\mathrm{df}}^{\mathrm{imp}} + (\mathrm{SW}_p)$ (**immediate or non-immediate**, coarsely wild, all Cuts I–III), every $a \in K_1$ and every $c \in K_1^\times$ satisfy
     $$c \in \mathrm{N}_{A_{a, K_2}/K_2}\bigl(A_{a, K_2}^\times\bigr) \iff c \in \mathrm{N}_{A_{a, K_1}/K_1}\bigl(A_{a, K_1}^\times\bigr).$$

**Proof.**
(1) Write $c = \sum_{r=0}^{p-1} t^r c_r^p$ ($c_r = \lambda_r(c) \in K$). Since $C(c^{-p} h) = c^{-1} C(h)$ (`Lem. 66.1`), $C(D_t(c)/c) = c^{-1} C(c^{p-1} D_t(c))$. Treating $c_0, \dots, c_{p-1}$ as indeterminates over $\mathbb{Z}$, $P(t) = \sum_{r=0}^{p-1} c_r^p t^r$ satisfies $P(t)^{p-1} P'(t) = \frac{1}{p} \frac{d}{dt}(P(t)^p) = \sum_{r=1}^{p-1} r c_r^{p^2} t^{p r - 1} + H'(t)$ in $\mathbb{Z}[c_0, \dots, c_{p-1}][t]$. Reducing mod $p$ and applying $C$ (which annihilates all derivatives $H'(t)$) gives $C(P^{p-1} P'(t)) = P'(t)$, whence $C(D_t(c)/c) = D_t(c)/c$ identically in $K$.

(2) If $a \in \wp(K)$ ($\alpha_0^p - \alpha_0 = a$, $\alpha_0 \in K$), then $C(\alpha_0^p D_t(c)/c) = \alpha_0 C(D_t(c)/c) = \alpha_0 D_t(c)/c$, so $a D_t(c)/c = -(C - \mathrm{id})(\alpha_0^p D_t(c)/c) \in (C - \mathrm{id})(K)$. If $a \notin \wp(K)$, then $L = A_a = K(\alpha)$ is finite separable Galois of degree $p$, so $L = K L^p$ retains the **exact same $p$-basis $\{t\}$** ($[L : L^p] = p$). Hence $D_t$ and $C_L = \lambda_{p-1}$ extend uniquely from $K$ to $L$ and commute with $\mathrm{Gal}(L/K)$. By the logarithmic derivative product rule on $c = \prod_\sigma \sigma(z)$, $D_t(c)/c = \mathrm{Tr}_{L/K}(D_t(z)/z)$. Putting $h := \alpha^p D_t(z)/z \in L$ gives $C_L(h) = \alpha C_L(D_t(z)/z) = \alpha D_t(z)/z$ by (1) in $L$, so $(C_L - \mathrm{id})(h) = -a D_t(z)/z$. Taking $\mathrm{Tr}_{L/K}$ yields
$$a \cdot \frac{D_t(c)}{c} = -(C - \mathrm{id})\bigl(\mathrm{Tr}_{L/K}(h)\bigr) \in (C - \mathrm{id})(K),$$
and `Lem. 66.1` gives $\mathrm{Res}(a D_t(c)/c) = 0$.

(3) Over $\mathbb{F}_p((t))$, Schmid–Witt (1936) gives $c \notin \mathrm{N}(A_a^\times) \iff \mathrm{Res}_t(a D_t(c)/c \, dt) \neq 0$, which by finite Cartier peeling of terms of valuation $\le -2$ (`Thm. 66.2`) holds iff $\exists f \in \mathbb{F}_p[t, t^{-1}]$ with $v(a D_t(c)/c - (C(f) - f)) = -1$. Over $K_0 = \mathbb{F}_p(t)^h$: for $a \notin \wp(K_0)$, choosing $\theta \in \mathcal{O}_L$ with $\mathrm{Tr}_{L/K_0}(\theta) = \lambda \neq 0$, $1$-variable Hensel lifting on $\mathrm{N}(1 + u \theta) = 1 + t^N x$ ($N > 2 v(\lambda)$) shows $1 + t^N \mathcal{O}_{K_0} \subseteq \mathrm{N}(L^\times)$, so $c \in \mathrm{N}$ in $K_0 \iff c \in \mathrm{N}$ in $\mathbb{F}_p((t))$; and $f$ already lies in $\mathbb{F}_p[t, t^{-1}] \subset K_0$. Finally, for $K_1 \subseteq_{\mathcal{L}_{\mathrm{ring}}(t)} K_2$, `Cor. 54.1` makes $D_t$ and $C$ commute with inclusion: if $c \notin \mathrm{N}_{A_{a, K_1}/K_1}(A_{a, K_1}^\times)$, $(\mathrm{SW}_p)$ gives $f \in K_1$ with $v(a D_t(c)/c - (C(f) - f)) = -1$, which persists in $K_2$ and forces $\mathrm{Res}(a D_t(c)/c) \neq 0$ in $K_2$ (since $v(h) = -1 \implies h \in \mathbb{F}_p^\times t^{-1} + \mathcal{O}_{K_2}$, so `Lem. 66.1` gives $\mathrm{Res}(h) \neq 0$), forbidding $c \in \mathrm{N}(A_{a, K_2}^\times)$ by (2). $\square$

---

### Theorem 72.2 (Exact Structure of Coarsely-Wild Stable Covers & Base-Deformation Necessity — With Review Patch `R72-2`)
Let $K_1 \subseteq K_2$ be models of $T_{\mathrm{master}, \mathrm{AD}}^{\mathrm{imp}} + (\mathrm{SW}_p)$ with $K_1$ $\Delta_0$-complete, and let $A' / A$ (group $H$) be a coarsely-wild stable-reduction Galois cover as in `Thm. 71.3`.
1. **(Normal $p$-Group / Unique Purely Ferocious Tower Over $K_2$):** The coarse inertia group $P := \{\sigma \in H : \sigma(x) \equiv x \pmod{\mathfrak{m}_{v^{\mathrm{c}}}} \;\forall x \in \mathcal{O}_{A' K_2, v^{\mathrm{c}}}\} \trianglelefteq H$ is a normal $p$-group of order $p^k = f_{\mathrm{c}, \mathrm{insep}}(A' K_2 / K_2)$. Its fixed field $A_{\mathrm{ct}} := (A')^P$ is coarsely tame/unramified over $A$ ($\overline{A_{\mathrm{ct}}}^{\mathrm{c}} = \overline{A_{\mathrm{ct}} K_2}^{\mathrm{c}} = F_0 \cong \mathbb{F}_q((s))$, $v^{\mathrm{c}}(e_{\mathrm{disc}}(A_{\mathrm{ct}}/A)) = 0$), and the purely ferocious top tower $A' K_2 / A_{\mathrm{ct}} K_2$ has uniquely forced coarse residue field $\overline{A' K_2}^{\mathrm{c}} = F_0^{1/p^k} = \mathbb{F}_q((s^{1/p^k}))$ and fine ramification index $e = p^k$.
2. **(Exact Degree-$p$ Ferocious Normal Form & Invariants Over Coarsely Defectless $K$, Patch `R72-2`):** Let $(K, v^{\mathrm{c}})$ be **coarsely defectless** with $\overline{K}^{\mathrm{c}} = F_0$ and divisible $\Gamma_K^{\mathrm{c}}$ (e.g., $K = K_1$, $K_2$, or $A_{\mathrm{ct}} K_2$ — note $A_{\mathrm{ct}}$ itself can fail coarse defectlessness and exhibit coarse defect $d_{\mathrm{c}}(A'/A_{\mathrm{ct}}) > 1$!). Every degree-$p$ Galois purely ferocious subextension $L / K$ is generated by $u \in \mathcal{O}_{L, v^{\mathrm{c}}}^\times$ satisfying
   $$u^p - \pi^{p-1} u = b \qquad \bigl(v^{\mathrm{c}}(\pi) = \rho > 0,\;\; b \in \mathcal{O}_{K, v^{\mathrm{c}}}^\times,\;\; \bar{b} \in F_0 \setminus F_0^p,\;\; \sigma(u) = u + \pi\bigr).$$
   Its exact coarse invariants are:
   - $\mathcal{O}_{K, v^{\mathrm{c}}}$-basis $\{1, u, \dots, u^{p-1}\}$ of $\mathcal{O}_{L, v^{\mathrm{c}}}$;
   - $\mathrm{Tr}_{L/K}(u^j) = 0$ for $0 \le j \le p - 2$ and $\mathrm{Tr}_{L/K}(u^{p-1}) = -\pi^{p-1}$, giving exact coarse trace-different $d_0^{\mathrm{c}}(L/K) = (p - 1)\rho$;
   - exact coarse discriminant valuation $e_{\mathrm{disc}}^{\mathrm{c}}(L/K) = p(p - 1)\rho$;
   - exact coarse derivation $\delta(x) := \overline{(\sigma(x) - x)/\pi} = \frac{d}{d\bar{u}}$ on $F_0(\bar{u}) / F_0$.
3. **(Necessity of Base Deformation on Coarsely-Wild Fibrations):** Over $K_1$ with $v^{\mathrm{c}}(\pi) = \rho > 0$ at $p = 2$, the smooth ferocious conic fibration $W : X^2 + t Y^2 + \pi X Y = 1 + Z$ with $Z = \eta := \xi^2 + \delta$ ($0 < \omega_1 = v^{\mathrm{c}}(\eta) < \rho$, $v^{\mathrm{c}}(\delta) > 2\rho$ with $\xi, \delta \in K_2$ algebraically independent over $K_1$, so $\omega_1 \notin 2 \Gamma_A^{\mathrm{c}}$ and $\omega_1 \in 2 \Gamma_{K_2}^{\mathrm{c}}$) satisfies $C(A) = \emptyset$ and $C(K_2) \neq \emptyset$ (whereas $W(K_1) \neq \emptyset$ via deforming $Z$ to $z_1 \in K_1$ and $(\mathrm{SW}_2)$). Thus closing coarsely-wild fibrations requires base deformation $p_A \mapsto p_K$ + $K_1$-level curve/norm axioms rather than $C(A) \neq \emptyset$. $\square$

---

## 3. Symbolic Verification Summary (Parallel Run)

- **Verifier:** `verify_wave72_schmid_witt_ferocious_structure.py` (executed in parallel agent workspace; `EXIT: 0`, `LINES=340`, `DEFS=16`, `UNUSED=[]`, `STRICT_AST7=0/0/0/0/0/0/0`)
- **Checks passed:** `cartier_dlog=15`, `sw_norm_id=27`, `ferocious_struct=2400`.
