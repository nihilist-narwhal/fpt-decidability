# Canonical Condensed Core Spine: First-Order Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$
**Renumbered Load-Bearing Spine (`A1–A4`, `L1–L3`, `T1–T14`) & Launchpad for `T15`**

> **Status & Honest Scope:** Full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **NOT** yet proved. This document is the canonical, self-contained, renumbered spine superseding earlier wave-by-wave handoffs ([`HANDOFF_FPT_DECIDABILITY_WAVE65.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/HANDOFF_FPT_DECIDABILITY_WAVE65.md), [`HANDOFF_FPT_DECIDABILITY_WAVE77.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/HANDOFF_FPT_DECIDABILITY_WAVE77.md), [`HANDOFF_FPT_DECIDABILITY_WAVE87.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/HANDOFF_FPT_DECIDABILITY_WAVE87.md)), consolidating all verified results and audit patches through `T14` into a minimal launchpad for **`T15`** (Odd-$p$ Arbitrary-Degree Artin–Schreier $\mathrm{UKP}_2$ & General Degree-$d$ $\mathrm{UKP}_2$).
>
> **Audit & Verification Transparency:** Wave 88 results underwent hostile audit in [`wave88_hostile_audit.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave88_hostile_audit.md); Waves 90–91 underwent independent hostile review with all 4 catches folded into §6 below and back-ported to [`wave90_solo_outside_the_box_synthesis.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave90_solo_outside_the_box_synthesis.md) and [`wave91_solo_wall89a_caseV3_as_ukp2.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave91_solo_wall89a_caseV3_as_ukp2.md). `T14(1)–(2)` is locally symbolically verified via [`verify_core_t14.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t14.py) (`EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `5/5 [ALL PASS T14]`), pending full independent `@auditor-w4` hostile audit alongside `T7–T14`.

---

## §0. Standing Rules, Notation, & First-Order Axiom System $T_{\mathrm{imp}}$

### Strict Rigor & Verification Discipline
1. **Arbitrary-rank valuations:** Never assume rank $1$, Archimedean value groups, spherical completeness, or completeness beyond $\Delta_0$-completeness unless explicitly proved via a first-order axiom.
2. **Zero $\aleph_1$-saturation inside first-order proofs:** Every transfer argument between $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ must be purely algebraic / first-order ($\aleph_1$-saturation is used *only* in the meta-level compactness equivalence `T2`).
3. **Characteristic-$p$ rigor (especially $p = 2$):** Never divide by $2$, never drop Frobenius/additive squares, and always verify fine vs. coarse valuation ($v^{\mathrm{c}}$ is **not** first-order definable in $\mathcal{L}_{\mathrm{val}}$ — every call to `(A2)` or `(A3)` must use fine $v$).
4. **Honest scope & exact verification:** Never claim full decidability or hide edge cases. Symbolically verify every new algebraic identity and valuation inequality in standalone zero-float Python (`STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`, `python3 -u -W error`) before finalizing.

### Standing Notation
Fix a prime $p \ge 2$. Let $K_1 \subseteq K_2$ be an embedding of models of $T_{\mathrm{imp}} := \text{(A1)} + \text{(A2)} + \text{(A3)} + \text{(A4)}$ in $\mathcal{L}_{\mathrm{ring}}(t)$ (equivalently $\mathcal{L}_{\mathrm{val},\lambda}(t)$, since $\mathcal{O}_v$ and $p$-basis coordinates $\lambda_0,\dots,\lambda_{p-1}$ are existentially definable over `(A1)`):
- Fine valuation $v : K^\times \twoheadrightarrow \Gamma_K$ ($\mathbb{Z}$-group with minimal positive element $v(t) = 1$, convex subgroup $\Delta_0 := \mathbb{Z}\cdot 1 \subseteq \Gamma_K$, residue field $k_K = \mathbb{F}_p$).
- Coarse valuation $v^{\mathrm{c}} : K^\times \twoheadrightarrow \Gamma_K^{\mathrm{c}} := \Gamma_K / \Delta_0$ (divisible ordered abelian group of arbitrary rank), with common coarse residue field $\overline{K_1}^{\mathrm{c}} = \overline{K_2}^{\mathrm{c}} = F_0 := \mathbb{F}_p((t))$.
- Unique $p$-basis expansion: every $f \in K$ writes uniquely as $f = \sum_{r=0}^{p-1} t^r \lambda_r(f)^p$ with $v(f) = \min_{0 \le r < p}(r + p\,v(\lambda_r(f)))$. The **Cartier operator** is $C(f) := \lambda_{p-1}(f)$.
- Notation: $\pi_\gamma \in K_1^\times$ denotes an element of fine valuation $\gamma \in \Gamma_{K_1}$ (or coarse valuation $\gamma \in \Gamma_{K_1}^{\mathrm{c}}$ when specified).

### The 4 First-Order Axiom Schemes of $T_{\mathrm{imp}}$ (All r.e., True in BOTH $\mathbb{F}_p((t))$ and $\mathbb{F}_p(t)^h$)
- **`(A1)` Defectless Imperfect Henselian ($T_{\mathrm{df}}^{\mathrm{imp}}$):** $(K, v)$ is Henselian, defectless, $k_K = \mathbb{F}_p$, $\Gamma_K$ is a $\mathbb{Z}$-group with minimal positive element $v(t) = 1$, and $[K : K^p] = p$ with $p$-basis $\{t\}$.
- **`(A2)` Fine-Ball Extremality ($T_{\mathrm{ext}}$):** For every $n \ge 1$ and $P \in K[X_1,\dots,X_n]$, $v(P(\mathcal{O}_{K,v}^n)) \subseteq \Gamma_K \cup \{\infty\}$ attains a maximum (Azgin–Kuhlmann–Pop 2012; Anscombe–Kuhlmann 2016).
- **`(A3)` Cartier-Adjoint Farkas Duality ($T_{\mathrm{Farkas}}$):** For all $m, n \ge 1, e \ge 0$, additive polynomials $L^{(i)}(\mathbf{X}) = \sum_{j=1}^n \sum_{k=0}^e a_{k,j}^{(i)} X_j^{p^k}$, targets $\alpha_i \in K$, box bounds $\beta_j \in \Gamma_K \cup \{-\infty\}$, and tolerances $\gamma_i \in \Gamma_K \cup \{+\infty\}$ (whenever all $\gamma_i$ are finite, OR all $\beta_j$ are finite, OR $m = 1$):
  $$\Bigl(\neg \exists \mathbf{x} \in K^n:\; \bigwedge_{j=1}^n v(x_j) \ge \beta_j \wedge \bigwedge_{i=1}^m v\bigl(L^{(i)}(\mathbf{x}) - \alpha_i\bigr) \ge \gamma_i\Bigr)$$
  $$\implies \exists g_1,\dots,g_m, f \in K:\; \bigwedge_{i=1}^m v(g_i) \ge -\gamma_i \wedge \bigwedge_{j=1}^n v\Bigl(\sum_{i=1}^m (L^{(i)})_j^*(g_i)\Bigr) \ge -\beta_j \wedge v\Bigl(\sum_{i=1}^m \alpha_i g_i - (C(f) - f)\Bigr) = -1,$$
  where $(L^{(i)})_j^*(g) := \sum_{k=0}^e C^k(a_{k,j}^{(i)} g)$, $v(\cdot) \ge +\infty$ means $= 0$, and $v(\cdot) \ge -\infty$ is vacuous.
- **`(A4)` Exact Cohen–Schmid–Witt Reciprocity ($T_{\mathrm{SW}_\infty^{\mathrm{exact}}}$):** For all $k \ge 1$, a unique first-order bilinear, $\wp_W$-invariant, Verschiebung-compatible symbol $\langle \mathbf{a}, c \rangle_k \in \mathbb{Z}/p^k\mathbb{Z}$ with $\langle \mathbf{a}, c \rangle_k = 0 \iff c \in \mathrm{N}_{A_{\mathbf{a}}/K}(A_{\mathbf{a}}^\times)$. At $p = 2, k = 1$: $\langle t a, t \rangle_1 = 0 \iff \exists(T, R) \in K^2\,(T^2 + T + t R^2 = t a) \iff a \in \mathcal{O}_K + (C - \mathrm{id})(K) \iff \mathrm{Res}_K(a) = 0$.

---

## §1. Core Valuation, Duality, & $D = 1$ Foundations (`L1–L3`, `T1–T3`)

### Lemma L1 (Arbitrary-Rank Cartier-Residue Functional)
Over any $(K, v) \models \text{(A1)}$:
1. $C = \lambda_{p-1}$ is additive and $C^k(x^{p^k} h) = x\,C^k(h)$ for all $x, h \in K, k \ge 0$.
2. If $v(f) \ge 0$ then $v(C(f)) \ge 0$; if $v(f) = -1$ then $v(C(f) - f) \ge 0$; if $v(f) \le -2$ then $v(C(f)) > v(f)$ strictly so $v(C(f) - f) = v(f) \le -2$.
3. Hence $t^{-1} \notin \mathcal{O}_K + (C - \mathrm{id})(K)$, yielding an $\mathbb{F}_p$-linear functional $\mathrm{Res}_K : K \to \mathbb{F}_p$ with $\mathrm{Res}_K(\mathcal{O}_K) = 0$, $\mathrm{Res}_K(C(f)) = \mathrm{Res}_K(f)$, and $\mathrm{Res}_K(h) = \overline{th} \neq 0$ whenever $v(h) = -1$. $\square$

### Lemma L2 (Defectless Best-Approximation & Zero-Cancellation 1-Var Ball Pinning)
Let $K_1 \subseteq K_2 \models \text{(A1)}$.
1. **Best Approximation:** For every $\xi \in \overline{K_1} \setminus K_1$, there exists $c_\xi \in K_1$ such that $v(x - \xi) \le v(c_\xi - \xi) \in \Gamma_{K_1}$ for all $x \in K_2$ (and likewise $v^{\mathrm{c}}(x - \xi) \le v^{\mathrm{c}}(c_\xi - \xi) \in \Gamma_{K_1}^{\mathrm{c}}$).
2. **Zero-Cancellation 1-Var Ball Pinning:** For any nonzero $P(X) \in \mathcal{O}_{K_1,v}[X]$ and $x_2 \in \mathcal{O}_{K_2,v}$ with $v(P(x_2)) > \gamma \in \mathbb{Q}\otimes\Gamma_{K_1}$, there exist $c_* \in \mathcal{O}_{K_1,v}$ and $\alpha_* \in \Gamma_{K_1,\ge 0}$ such that $v(x_2 - c_*) \ge \alpha_*$ and $v_{\mathrm{Gauss}}(P(c_* + \pi_{\alpha_*} U)) > \gamma$. $\square$

### Lemma L3 (Relative Algebraic Closure, Exact Newton–Hensel Criterion, & Joint `L2(2)` Pinning)
Let $K_1 \subseteq K_2 \models \text{(A1)}$.
1. **Relative Algebraic Closure:** $K_1$ is relatively algebraically closed in $K_2$ ($e = 1$ since $\Gamma_{K_2}/\Gamma_{K_1}$ is torsion-free, $f = 1$ since $k_{K_2} = k_{K_1} = \mathbb{F}_p$, and defect $d = 1$ by `(A1)`).
2. **Exact Newton–Hensel Criterion in $K_2$:** Let $P(X) \in K_2[X]$, $x_2 \in \mathcal{O}_{K_2,v}$, and write $P(x_2 + W) = \sum_{j=0}^d p_j W^j$ ($p_j := D_X^{(j)} P(x_2)$). If $p_1 \neq 0$, $v(p_0) \ge v(p_1)$, and
   $$(j - 1)\,v(p_0) \;>\; j\,v(p_1) - v(p_j) \qquad (\forall j \ge 2),$$
   then there exists $w \in \mathcal{O}_{K_2,v}$ with $v(w) = v(p_0) - v(p_1) \ge 0$ such that $P(x_2 + w) = 0$ and $P'(x_2 + w) \neq 0$.  
   *Curve-Lift Consequence:* For $F(X, Y) = Y^p - a(X)Y - b(X) \in \mathcal{O}_{K_1,v}[X, Y]$ with $v(F(x_2, y_2)) > m_*$, if Exact Newton–Hensel fires on $F(X, y_2)$ at $x_2$ or on $F(x_2, Y)$ at $y_2$ lifting to a smooth $K_2$-point $(x_2', y_2') \in \mathcal{O}_{K_2,v}^2$ of $F = 0$, then the $K_1$-irreducible component $C$ through $(x_2', y_2')$ is geometrically integral by (1) — transferring via `T2` ($\mathrm{UKP}_1$) if $\deg_Y C = 1$ or via `T3` if $\deg_Y C > 1$ — yielding $(x_1, y_1) \in \mathcal{O}_{K_1,v}^2$ with $F(x_1, y_1) = 0$.
3. **Joint `L2(2)` Center & $\mathbb{Z}$-Group Ceiling:**
   - For any finite collection of nonzero $P_1,\dots,P_r \in \mathcal{O}_{K_1,v}[X]$ and $x_2 \in \mathcal{O}_{K_2,v}$, applying `L2(2)` to $Q(X) = X \cdot \prod_{i=1}^r P_i(X)$ yields a single center $c_* \in \mathcal{O}_{K_1,v}$ with $\theta := v(x_2 - c_*) \in \Gamma_{K_2,\ge 0}$ such that $v(x_2) = \min(v(c_*), \theta)$ and simultaneously for every $i = 1,\dots,r$,
     $$v\bigl(P_i(x_2)\bigr) \;=\; \min_{k \ge 0}\Bigl(v\bigl(D_X^{(k)} P_i(c_*)\bigr) + k\,\theta\Bigr).$$
   - For any finite $\{\theta_i\} \subset \mathbb{Q}\otimes\Gamma_{K_1}$ and $\delta \in \Gamma_{K_2}$ with $\delta > \theta_* := \max_i \theta_i$, writing $\theta_* = \gamma_0 + r/q$ ($\gamma_0 \in \Gamma_{K_1}, 0 \le r/q < 1$ via divisibility of $\Gamma_{K_1}/\mathbb{Z}$), $\beta := \gamma_0 + 1 \in \Gamma_{K_1}$ satisfies $\theta_* < \beta \le \delta$. $\square$

### Theorem T1 (Total All-Dimension Additive Closure)
Under `(A1)+(A3)`, every $m \times n$ degree-$\le p^e$ additive box/valuation system (all $\gamma_i$ finite, all $\beta_j$ finite, or $m = 1$) transfers unconditionally across all embeddings $K_1 \subseteq K_2$ (all $p \ge 2$, arbitrary rank). $\square$

### Theorem T2 (Master Kochen Equivalence & Unconditional $\mathrm{UKP}_1, \mathrm{UKP}_{\mathrm{add}}$)
Let $\gamma_t(z) := t^{-1}(z^p - z)/((z^p - z)^2 - 1)$ and $R_{\mathrm{Koch}}(E) := (1 + t A)^{-1} A$ ($A := \mathcal{O}_{K_1}[\mathbf{X}, \gamma_t(E)]$, $E = K_1(X_1,\dots,X_n)$).
1. **Master Equivalence:** $\pi/F(\mathbf{X}) \in \overline{R_{\mathrm{Koch}}(K_1(\mathbf{X}))} \iff \forall K_2 \supseteq K_1\ (K_2 \models \text{(A1)}),\; \sup_{\mathcal{O}_{K_2}^n} v(F) \le v(\pi)$.
2. **Unconditional Uniform Cases:** Uniform Kochen bounds hold unconditionally for all $1$-var polynomials ($\mathrm{UKP}_1$), all $n$-var additive polynomials ($\mathrm{UKP}_{\mathrm{add}}$), and all $2$-var polynomials at fixed standard $\gamma \in \mathbb{Z}_{\ge 0}$.
3. **$\mathrm{UKP}_2$ Equivalence & Defect Characterization:** Uniform $\mathrm{UKP}_2$ is 100% equivalent to closing all $D = 2$ varieties (`W58-A` + `W58-B`) over $\mathrm{Th}(\mathbb{F}_p((t)))$, and its sole immediate obstruction is algebraic-type defect over $(K_0^*(X)^h, w)$ caused by $[K_0^*(X) : K_0^*(X)^p] = p^2 > p$. $\square$

### Theorem T3 (All-Genus $D = 1$ Curve Transfer)
Under $T_{\mathrm{imp}}$, every smooth geometrically integral curve $C/K_1$ of any genus $g \ge 0$ (with any finite open valuation condition) transfers unconditionally: $C(K_2) \neq \emptyset \implies C(K_1) \neq \emptyset$. $\square$

---

## §2. Universal Geometric & Tropical Engines (`T4–T6`)

### Theorem T4 (Universal Tropical Smooth-Initial-Form Closure)
Under `(A1)` alone, for any hypersurface $F(\mathbf{X}) = 0$ ($D \ge 1, p \ge 2$), Smith Normal Form + divisibility of $\Gamma_{K_1}^{\mathrm{c}}$ + DOAG QE lifts any coarse-smooth active Newton face $\nabla\overline{F_{\mathrm{init}}}^{\mathrm{c}}(\overline{\mathbf{z}}_2) \neq \mathbf{0}$ to $V^{\mathrm{sm}}(K_1)$. $\square$

### Theorem T5 (Super-Frobenius Type-F & Codimension-$1$ Case V3 Closure)
1. All non-critical Type-F envelopes and all super-Frobenius ($m_0 \ge p$) critical Type-F envelopes close unconditionally across all $p \ge 2, D \ge 2$.
2. Every codimension-$1$ Case V3 hypersurface ($r = n - 1 \ge 1$, covering 100% of $D = 2$ Case V3 surfaces across all $p \ge 2$ and all ranks) closes unconditionally via `L2` + `T2` ($\mathrm{UKP}_1$) + `T4` (normalizing $\pi_{\delta'}$ by a power of $t$ so $\min_i v(v_{2,i}'/\pi_{\delta'}) = 0$ in Subcase 1, and including $v(R_{\mathrm{mix}}(\pi_{\delta'}\mathbf{u}_1', V_n)) > v(t^N \pi_\alpha)$ inside `T2` / monomial-wise $v_{\mathbf{w}}^{\mathrm{c}}(R_{\mathrm{mix}}(\mathbf{V}', c_* + W)) > m_0 \delta'$ in Subcase 2; general $n - r \ge 2$ with $R_{\mathrm{mix}} \equiv 0$ reduces to $\mathrm{UKP}_{n - r}$). $\square$

### Theorem T6 (Fine-Ball $T_{\mathrm{ext}}$ Centering & Polynomial-Pullback Cossart–Piltant Cascade)
1. Fine-ball `(A2)` ($\mathfrak{m}_{K_1,v^{\mathrm{c}}} \subset \mathcal{O}_{K_1,v}$) with Eisenstein norm forms $N_M$ centers pure point/curve translates strictly over $K_1$ (never needing $K_1(Z) \models T_{\mathrm{ext}}$), terminating all Archimedean-bounded curve-translate chains and collapsing smooth higher-rank coarsening runaways.
2. Using Cossart–Piltant embedded resolution in $\mathbb{A}^3_{F_0}$ strictly as an Outcome-A oracle (via $F_0$-rational-point smoothness immunity) with polynomial-only pullbacks prevents multiplicity jumps and reduces $D = 2$ `W58-B` to Type-F and singular non-rational toric faces. $\square$

---

## §3. Char-2 Isotropic Type-F & Cartier-Farkas Engine (`T7–T9`)

### Theorem T7 (Universal Non-Rigidity of Cartier Companions & $K^{2^\infty}$-Rigidity)
Over any char-$2$ field $K$ with $[K:K^2] = 2$ ($2$-basis $\{t\}$) and coprime $D_0(Z) = h_{01}^2 + t h_{10}^2 \in K[Z^2]$ ($h_{10} \neq 0, \deg_Z D_0 = 2 d_H$):
1. $D_0$ has no non-constant factor in $K^2[Z^2]$ (hence is squarefree and $C$ is injective and preserves $K$-linear independence on $V_{D_0}$).
2. For any $Q(U) = A(U) + t B(U) \in K[U]$ ($A, B \in K^2[U]$, $B = \partial_t Q$) with no non-constant factor in $K^2[U]$ and $0 \neq P \in K[U]_{<\deg Q}$, $C_{\mathrm{coeff}}^s(P/Q) \neq 0$ for all $s \ge 1$, with exact determinant law
   $$\det M(Q, s) \;=\; \bigl(\det M(Q, 1)\bigr)^{2^s - 1} \;=\; \Bigl(\mathrm{Res}_U^{\mathrm{hom}}(A, \partial_t Q)\Bigr)^{\frac{2^s - 1}{2}} \;\neq\; 0.$$
3. Every $K$-linear relation in $W_{\mathrm{rig}}(D_0)$ has all coefficients in $K^{2^\infty}$ ($\dim_{K^{2^\infty}} W_{\mathrm{rig}}(D_0) \le d_H$; over $F_0 = \mathbb{F}_2((t))$, $W_{\mathrm{rig}}(\overline{D_0})$ is a finite $\mathbb{F}_2$-space permuted by $\overline{C}$).
4. For every $K$-linearly independent rigid cycle $f_0,\dots,f_{r-1}$ and nonzero $(R_0,\dots,R_{r-1}) \in K^r$, $G_* = \sum R_k g_{f_k}$ is **never** eternally Cartier-rigid, breaking evenness in $\le \lfloor\log_2(2 d_H)\rfloor - 1$ steps. $\square$

### Theorem T8 (Matrix-Cartier Farkas Compression for `Wall 89A-Rig`)
On char-$2$ isotropic Type-F surfaces $X^2 + t Y^2 + \pi_\beta(h_0 + h_{10} X + h_{01} Y + H_{\ge 2}) = 0$ with $\gcd(\overline{h_{01}}, \overline{h_{10}}) = 1$:
1. Exact conic automorphism reduces fiber solvability to $\mathrm{Res}_{K_i}(\Omega_{\mathrm{rat}}(z)) = 0$ (refuting naive $\mathrm{SW}_{\mathrm{rig}}$ via $s_* = (t+t^2)^{2^N}$, with uniform fixed degree-$4$ Kochen certificate).
2. On any $v_{\mathrm{Gauss}}^{\mathrm{c}}$-orthogonal $K_1^{2^\infty}$-basis $\{e_j\}$ of $U = \mathrm{span}_{K_1^{2^\infty}}(f_0,\dots,f_{r-1})$, 1 call to `T1` (`Farkas_{r, 2r, 1}`) on $\mathcal{L}_M(\mathbf{S}, \mathbf{R})_j = S_j^2 + \sum_i m_{j,i} S_i + t R_j^2$ compresses the residual to $v_{\mathrm{Gauss}}^{\mathrm{c}}(e_j^* e_j) \ge 0$ (zero $M_{\mathbf{c}}$ loss).
3. Combined with `T7`, this closes 100% of Gauss-orthonormal coprime `Wall 89A-Rig` surfaces of arbitrary degree $d_H \ge 1$ and arbitrary rank $r \ge 1$ inside $T_{\mathrm{imp}}$ (zero new axioms). $\square$

### Theorem T9 (Char-2 2-Var Quadratic Duality & Smooth Critical Curves)
1. 4-Method Exact Duality Cover + 2-center kernel-kill closes char-$2$ degenerate hyperbolic quadratic pairs (`Cor. 88A.5B(3)` patch, all $k \ge 1, a \in \mathcal{O}_{K_1}$, arbitrary rank; Methods 3–4 covered verbatim by `T1` / `Farkas_{2, 2, 1}`).
2. Smooth degenerate critical curves $\Sigma = \{Q = 0\} \subset \{\nabla\overline{H} = \mathbf{0}\}$ in 2-var shallow Type-F envelopes close in a uniform finite number $K(p, m, m_1)$ of `T1` steps across all $p \ge 2$ and all degrees. $\square$

---

## §4. The Boss Engine: Artin–Schreier $\mathrm{UKP}_2$ (`T10`, `T11` [Subsumed], `T14`)

### Theorem T10 / T14(2) (All-Prime Exact $Y$-Newton–Hensel & Universal 1-Step Farkas-Peeling)
Let $p \ge 2$ be **any** prime, $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$, $F(X, Y) = Y^p - a(X)Y - b(X) \in \mathcal{O}_{K_1,v}[X, Y]$, $\pi_* \in \mathcal{O}_{K_1,v}\setminus\{0\}$ ($m_* := v(\pi_*) \ge 0$), and $(x_2, y_2) \in \mathcal{O}_{K_2,v}^2$ with $v(F(x_2, y_2)) > m_*$.
1. **Exact $Y$-Newton–Hensel Threshold:** If $p\,v(a(x_2)) \le (p - 1)m_*$, `L3(2)` applied to $F(x_2, Y)$ at $y_2$ lifts $(x_2, y_2)$ to a smooth $K_2$-point of $F = 0$, closing via `T2`/`T3`. Thus after `L2(2)` ball pinning on $a(X)$, we may assume $v_{\mathrm{Gauss}}(a) > \frac{p - 1}{p} m_*$.
2. **Universal 1-Step Integral Farkas-Peeling (ALL $p \ge 2$, ALL Degrees, ALL Ranks):** Assuming $v_{\mathrm{Gauss}}(a) > \frac{p - 1}{p} m_*$ and $D := \max(\lceil\deg b/p\rceil, \deg a)$, there exist $B_0^*,\dots,B_{p-1}^* \in \mathcal{O}_{K_1,v}[X]_{\le D}$ and $C_s^*(X^p) \in \mathcal{O}_{K_1,v}[X^p]$ ($\deg(X^s C_s^*) \le p D, 1 \le s < p$) such that
   $$B_0^*(X)^p - a(X) B_0^*(X) + \sum_{r=1}^{p-1} t^r B_r^*(X)^p + \sum_{s=1}^{p-1} X^s C_s^*(X^p) \;\equiv\; b(X) \pmod{t\pi_*}.$$
   Hence under the bijective integral substitution $Y = \widetilde{Y} + B_0^*(X)$:
   $$F\bigl(X, \widetilde{Y} + B_0^*(X)\bigr) \;\equiv\; \widetilde{Y}^p - a(X)\widetilde{Y} - \sum_{r=1}^{p-1} t^r B_r^*(X)^p - \sum_{s=1}^{p-1} X^s C_s^*(X^p) \pmod{t\pi_*}.$$
3. **1-Line Radical Collapse:** Whenever $v(\sum_{s=1}^{p-1} x_2^s C_s^*(x_2^p)) > m_*$ (in particular when $a \equiv 0, b \in \mathcal{O}[X^p]$), $p$-basis orthogonality forces $p\,v(\tilde y_2) > m_*$ and $v(\sum_{r=1}^{p-1} t^r B_r^*(x_2)^p) > m_*$, collapsing in 1 line to `T2` ($\mathrm{UKP}_1$) on $\widetilde{F}(X, 0)$ (setting $y_1 := B_0^*(x_1)$).

*Proof of (2).* Apply `(A3)` (`Farkas_{pD+1,\, p(D+1)+(p-1)D,\, 1}`, $\gamma_k = m_* + 1, \beta = -\infty$) to $\Phi(B_0,\dots,B_{p-1}, C_1,\dots,C_{p-1})$. A dual witness $(g_0,\dots,g_{pD}, f)$ with $v(g_k) \ge -(m_* + 1)$ and $\mathbf{g} \neq \mathbf{0}$ satisfies $g_k = 0$ for $p \nmid k$ (from $C_s$), $C(t^r g_{pj}) = 0$ ($1 \le r < p$) $\implies g_{pj} = t^{p-1} h_j^p$ (from $B_r$), and $h_j = \sum_{p \mid (i+j)} a_i t^{p-1} h_{(i+j)/p}^p$ (from $B_0$, noting $i + j \le 2D \le p D$ for all $p \ge 2$). Writing $m_* = p q + r_0$ ($0 \le r_0 < p$) and $\mu := \min_j v(h_j)$, $(p - 1) + p\mu \ge -(m_* + 1) \implies \mu \ge -(q + 1)$, while $v_{\mathrm{Gauss}}(a) > \frac{p-1}{p} m_* \implies v_{\mathrm{Gauss}}(a) \ge (p - 1)q + \max(1, r_0)$. At $j_0$ attaining $\mu$, every RHS term exceeds $\mu$ by $\ge v_{\mathrm{Gauss}}(a) + (p - 1)(1 + \mu) \ge \max(1, r_0) \ge 1 > 0$, forcing $\mathbf{g} = \mathbf{0}$, contradicting `L1(2)`. Integrality follows by $p$-basis orthogonality (if $\nu_{\min} := \min_{r < p} v_{\mathrm{Gauss}}(B_r^*) \le -1$, then $v_{\mathrm{Gauss}}(a B_0^*) \ge 1 + \nu_{\min} > (p - 1) + p\nu_{\min}$). $\square$

---

### Theorem T14(1) (Complete Arbitrary-Degree $p = 2$ Artin–Schreier $\mathrm{UKP}_2$ Inside $T_{\mathrm{imp}}$ — Subsuming & Patching `T11`)
Let $p = 2$ and $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$. For **every** $F(X, Y) = Y^2 + a(X)Y + b(X) \in \mathcal{O}_{K_1,v}[X, Y]$ of **arbitrary** degrees $\deg_X a, \deg_X b \ge 0$ and every $\pi_* \in \mathcal{O}_{K_1,v}\setminus\{0\}$ ($m_* := v(\pi_*) \ge 0$):
$$\exists (x_2, y_2) \in \mathcal{O}_{K_2,v}^2:\; v\bigl(F(x_2, y_2)\bigr) > m_* \quad\implies\quad \exists (x_1, y_1) \in \mathcal{O}_{K_1,v}^2:\; v\bigl(F(x_1, y_1)\bigr) > m_*.$$
The proof uses a uniform finite number of `L2(2)`, `T1`, `T2`, `T3`, and `T10` calls depending only on $d := \max(\deg_X a, \deg_X b)$ (independent of $m_*$ and $\mathrm{rk}(\Gamma)$). By `T2(1)` and compactness, uniform Kochen degree bounds hold for all $p = 2$ Artin–Schreier polynomials.

#### Complete 3-Stage Proof
- **Stage 1 (1-Step Reduction from Arbitrary $a(X)$ to Constant $a_0$):**
  1. By `T14(2)` (1)–(2), assume $v_{\mathrm{Gauss}}(a) > m_*/2$ and peel to $\widetilde{F}(X, \widetilde{Y}) = \widetilde{Y}^2 + a(X)\widetilde{Y} + t B_1(X)^2 + X C_{\mathrm{odd}}(X^2) + \pi_* t R(X)$. Put $\alpha_0 := v(x_2)$, $\gamma_{\mathrm{der}} := v(C_{\mathrm{odd}}(x_2^2))$, $\Lambda_0 := \alpha_0 + \gamma_{\mathrm{der}}$. If $\Lambda_0 > m_*$, `T14(2)`(3) closes via `T2`. Otherwise parity forces $2 v(\tilde y_2) \ge \Lambda_0$, $v(t B_1(x_2)^2) \ge \Lambda_0$, $v(a(x_2)\tilde y_2) > \frac{m_* + \Lambda_0}{2} \ge \Lambda_0$, and $v(p_1) = \gamma_{\mathrm{der}} = \Lambda_0 - \alpha_0$.
  2. Check `L3(2)` on $\widetilde{F}(X, \tilde y_2)$ at $x_2$; if it fails, let $c_* \in \mathcal{O}_{K_1,v}$ be the joint `L3(3)` center of $X \cdot a \cdot B_1 \cdot C_{\mathrm{odd}}$ ($\delta := v(x_2 - c_*) \ge \alpha_0$). Zero-cancellation gives $v(p_j) \ge \Lambda_0 - j\delta$ for all $j \ge 2$, so failure of `L3(2)` forces $m_* + 1 \le \Lambda_0 + \frac{j}{j-1}(\delta - \alpha_0) \le \Lambda_0 + 2(\delta - \alpha_0)$, hence $\delta > \alpha_0 = v(c_*)$ and $\Lambda_0 + 2\delta > m_*$.
  3. Writing $C_{\mathrm{odd}}(c_*^2 + W^2) = \sum_{r \ge 0} d_{2r+1} W^{2r}$, pick $\beta_W \in \Gamma_{K_1,\ge 0}$ via `L3(3)` with $\alpha_0 \le \beta_W \le \delta$ and $\beta_W > \max_r \frac{m_* - v(d_{2r+1}) - \alpha_0}{2(r+1)}$. Define $F_{\mathrm{const}}(W, \widetilde{Y}) := \widetilde{Y}^2 + \tilde a_0\widetilde{Y} + t B_1(c_* + W)^2 + (c_* + W)C_{\mathrm{odd}}(c_*^2 + W^2)$ ($\tilde a_0 := a(c_*)$). On $\{v(W) \ge \beta_W\}$, parity forces $v(\tilde y) \ge \frac{1}{2}\min(m_* + 1, \Lambda(\beta_W))$, hence $v(\tilde a_k w^k \tilde y) > m_*$ for all $k \ge 1$. Rescaling $W = \pi_{\beta_W} U$ completes Stage 1.

- **Stage 2 (Constant-$a_0$ Reduction to Linear-Odd Normal Form via Cartier–Hasse Invariant $\Phi_1$):**
  Given $F(U, Y) = Y^2 + a_0 Y + b(U)$ ($v(a_0) > m_*/2$, $d = \deg b$), choose $s \ge 1$ with $2^s > d$ and define
  $$\Phi_1(U) \;:=\; \sum_{k=0}^s a_0^{2^{s+1} - 2^{s+1-k}}\,\bigl(D_U^{(2^k)} b(U)\bigr)^{2^{s-k}} \;\in\; \mathcal{O}_{K_1,v}[U]$$
  *(convention $0^0 = 1$, so at $a_0 = 0$, $\Phi_1(U) = (D_U^{(1)} b(U))^{2^s}$ directly)*.
  1. *Exact Peel Invariance:* For any $B_0(U) \in K_1[U]$ of degree $< 2^s$, telescoping $D_U^{(2^k)}(g^2 + g) = (D_U^{(2^{k-1})} g)^2 + D_U^{(2^k)} g$ ($g = B_0/a_0$) leaves $a_0^{2^{s+1}-1} D_U^{(2^s)} B_0 = 0$; mod-$t\pi_*$ perturbations change $\Phi_1$ by valuation $\ge 2^s(m_* + 1)$ (using $2 v(a_0) \ge m_* + 1$).
  2. *Pairwise Disjoint $2$-Adic Cosets:* After `T10(2)` peeling in any shifted $V = U - c_1$, $\widetilde{b}(V) = t B_1(V)^2 + V C_{\mathrm{odd}}(V^2)$ ($C_{\mathrm{odd}} = \sum d_{2r+1} V^{2r}$), the $k = 0,\dots,s$ contributions to $[V^{2^{s+1} r}]\Phi_1$ occupy pairwise disjoint cosets (exact $2$-adic valuations $\ge s, s-1, \dots, 0$), so $v(\phi_{2^{s+1} r}) \le 2^s v(d_{2r+1})$ whenever $v(d_{2r+1}) \le m_*$.
  3. *Reduction:* If $v_{\mathrm{Gauss}}(\Phi_1) \ge 2^s(m_* + 1)$, then $v(d_{2r+1}) > m_*$ for all $r$ $\implies$ 1-line `T2`. Otherwise let $c_1$ be the joint `L3(3)` center of $U \cdot \Phi_1(U)$ ($V = U - c_1, \alpha := v(v_2)$), run `T10(2)` in $V$, and put $\mu := \min_r(v(d_{2r+1}) + 2r\alpha)$. If $\mu + \alpha > m_* \implies$ `T2`. Otherwise $v(\Phi_1(u_2)) \le 2^s \mu < 2^s(m_* + 1)$. Let $c_B$ be the `L3(3)` center of $V \cdot B_1(V)$ ($\delta_B := v(v_2 - c_B) \ge \alpha$):
     - *Case 2A ($v(C_{\mathrm{odd}}(v_2^2)) = \mu$, no cancellation):* Failure of `L3(2)` forces $(\mu + \alpha) + 2(\delta_B - \alpha) > m_*$.
     - *Case 2B ($v(C_{\mathrm{odd}}(v_2^2)) > \mu$, cancellation):* Some $k \in \{1,\dots,s\}$ satisfies $(2^{k+1} - 2)v(a_0) + v(D_V^{(2^k)}\widetilde{b}(v_2)) \le 2^k\mu$. The $C_{\mathrm{odd}}$-term cannot attain the min (else $\mu + \alpha \ge 2 v(a_0) \ge m_* + 1$), so the $t B_1^2$-term attains it, yielding $2^k(\delta_B - \alpha) \ge (2^k - 1)(m_* + 1 - (\mu + \alpha)) \implies (\mu + \alpha) + 2(\delta_B - \alpha) \ge m_* + 1 > m_*$.
     In both cases, shifting $V = c_B + W$ kills all $e_j W^j$ ($j \ge 2$) of $V C_{\mathrm{odd}}(V^2)$ mod $t\pi_*$ on $\{v(W) \ge \beta_0\}$ (`L3(3)`), and absorbing $e_0$ via constant `T10(2)` gives Stage 3: $H(W, Y_1) := Y_1^2 + a_0 Y_1 + t B(W)^2 + d_0 W \equiv 0 \pmod{t\pi_*}$ on $\{v(W) \ge \beta_0, Y_1 \in \mathcal{O}\}$.

- **Stage 3 (Hasse-Derivative Center Pinning & Degree-Descent on $D := \deg B$, $\le 2D$ Shifts):**
  - *Base $D \le 2$:* $t B(W)^2$ is 100% additive in $W \implies$ 1 call to `T1`.
  - *Inductive Step $D \ge 3$:* Let $c_*$ be the joint `L3(3)` center of $W \cdot \prod_{r=1}^D D_W^{(r)} B(W)$ ($\rho := v(w_2 - c_*) \ge \beta_0$), shift $W = c_* + U$, absorb $d_0 c_*$, getting $B_1(U) = \sum_{j=0}^D \beta_j U^j$ with $v(D_U^{(r)} B_1(u_2)) = \min_{j \ge r,\, \binom{j}{r}\equiv 1}(v(\beta_j) + (j - r)\rho)$ for all $1 \le r \le D$. Put $\Lambda_\rho := v(d_0) + \rho$. Exit via `T2` if $\Lambda_\rho > m_*$, or via `L3(2)` + `T3` if Exact Newton–Hensel fires. Otherwise let $u_*$ be the `L3(3)` center of $U \cdot B_1(U)$ ($\delta := v(u_2 - u_*) \ge \rho$); failure of `L3(2)` forces $\Lambda_\rho + 2(\delta - \rho) > m_*$ ($\delta > \rho = v(u_*)$). Shift $U = u_* + V$, absorb $d_0 u_*$ into $B_2(V) = B_1(u_* + V) + E_1'$, and count $r := \#\{i : v(u_2 - \xi_i) > \rho\} \ge r_{\mathrm{tight}} := \#\{i : v(u_2 - \xi_i) \ge \delta\}$ among the roots $\xi_i$ of $B_1$:
    - *Subcase 3A ($r < D$):* Every $k > r$ satisfies $1 + 2 v(\tilde\beta_k) + 2k\delta \ge \Lambda_\rho + 2(\delta - \rho) > m_*$; picking $\beta_V \in \Gamma_{K_1,\ge\beta_0}$ via `L3(3)` drops $\deg B \to \le r < D$.
    - *Subcase 3B ($r = D, r_{\mathrm{tight}} < D$):* Adding constant $E_1'$ leaves all Newton-polygon slopes $< \delta$ invariant, so $B_2(V)$ has $D - r_{\mathrm{tight}} \ge 1$ roots in $\{v(V) < \delta\}$; one more `L3(3)` shift triggers Subcase 3A, dropping $\deg B \to \le r_{\mathrm{tight}} < D$.
    - *Subcase 3C ($r_{\mathrm{tight}} = D$):* Vieta + Hasse pinning gives $v(\beta_j) + (j - r_j)\rho \ge v(b_D) + (D - r_j)\delta$ ($r_j := 2^{\nu_2(j)}$) for all non-power-of-$2$ $j \in \{3,\dots,D\}$. If $D$ is not a power of $2$, $j = D$ contradicts $\rho < \delta$. If $D = 2^s$, Lucas's Theorem forces $1 + 2 v(\tilde\beta_k) + 2k\delta \ge \Lambda_\rho + 4(\delta - \rho) > m_*$ for every non-power-of-$2$ $k \in \{3,\dots,D - 1\}$; picking $\beta_V$ via `L3(3)` kills every non-additive term mod $t\pi_*$, closing in 1 call to `T1`! $\square$

---

## §5. Higher-Dimension ($D \ge 3$) & Perfect-Hull Bridge (`T12–T13`)

- **`Theorem T12` ($D \ge 3$ Lattice-Duality & Cartier-Jacobian Descent):** Fiber-étale closure retires all $E \ge 1$ Tate descent; quasi-homogeneous lattice duality $\mathcal{E}_{\mathrm{hom}} = \mathcal{K}_{\mathrm{rel}}^\perp$ transfers Schmid–Witt symbols on finite étale covers (including non-constant $\operatorname{in}_{\mathbf{v}}(a_L)$ whenever $\overline{N}_a, \overline{D}_a$ are non-cancelling); odd-$\ell$-th-root annular scaling closes all odd-$m_0$ and rank-$0$ singular cancelling cones; and $dA \wedge dB = 0 \iff A = F^2 + G^2 B$ + Cartier breaking closes functional dependence for odd-degree $B_{\mathrm{sf}}$ (using explicit $2$-basis $\{B_0, z_1,\dots,z_m\}$).
- **`Theorem T13` (Perfect-Hull / Temkin $p$-Descent Equivalence):** For every smooth $W \subset \mathbb{A}^N_{K_1}$ and $e \ge 1$, the Weil–Frobenius $p^e$-basis restriction $\mathcal{R}_{p^e}(W) \subset \mathbb{A}^{p^e N}_{K_1}$ satisfies $\mathcal{R}_{p^e}(W)(K_1^{1/p^e}) \neq \emptyset \iff W(K_1) \neq \emptyset$ (with exact gap $e'(\mathcal{R}_{2^e}(W_{\mathrm{empty}})) = e + 1 > e$).

---

## §6. Confirmed Audit Patch Ledger (Do Not Re-Introduce!)
1. **Fine vs. coarse $T_{\mathrm{ext}}$ / FO formulas:** Always formulate `(A2)` and $(\mathrm{RMC}_{D-1})$ open sets in fine $v$, never coarse $v^{\mathrm{c}}$ (`T6(1)`, `T12`).
2. **Non-integral `Wall 89A-Rig` recurrence & pole-swamping:** Recurrence is $C^r(f_0) = \sum_{j=0}^{r-1} c_j C^j(f_0)$; under scalar telescoping with $M_{\mathbf{c}} > 0$ and $m$-step Cartier descent on $G_*$, non-swamping needs $\beta > 2^{m-1} M_{\mathbf{c}}$ (bypassed by Matrix-Cartier `T8(2)` on orthogonal $K_1^{2^\infty}$-bases).
3. **`T5(2)` Subcase 1 fine normalization:** Normalize $\pi_{\delta'}$ by a power of $t$ so $\min_i v(v_{2,i}'/\pi_{\delta'}) = 0$ before fine Hensel; include $v(R_{\mathrm{mix}})$ inside `T2` / monomial-wise $v_{\mathbf{w}}^{\mathrm{c}}$ in Subcase 2.
4. **Never rely on empty coordinate slices (`Break D1-3` / `Catch A3`):** Strict domination of $Y^\mu$ by $H_{>m_0}(X, 0, Z)$ does *not* imply $\{Y = 0\}$ has a $K_2$-point; route into `T5(2)` (or $\mathrm{UKP}_2$ if $n - r \ge 2$).
5. **No Laurent-chart rescaling:** Pull back to the polynomial equation (`T6(2)`) rather than rescaling Laurent strict transforms.
6. **Nonstandard peel-shift chains (`Audit Patch #6`):** Never use naive iterative shift-and-peel on $Y^2 + a_0 Y + b(X)$ (creates $O(\log_4 m_*)$ chains such as $Y^2 + a_0 Y + q_0 + X(X - 1)^2$); always use the Cartier–Hasse invariant $\Phi_1(U)$ (`T14(1)` Stage 2) to jump directly in 1 step!

---

## §7. Immediate Mission Brief for `T15` & Beyond

### Priority 1 (`T15` — Push the Boss!):
1. **Arbitrary-Degree Odd-$p$ Artin–Schreier $\mathrm{UKP}_2$ ($p \ge 3$):** Lift Stages 1–3 of `T14(1)` to all odd primes $p \ge 3$ using `T14(2)`!
   - **Stage 1 (Constant $a_0$ reduction):** Check Exact $X$-Newton–Hensel failure on $\widetilde{Y}^p - a(X)\widetilde{Y} - \sum_{r=1}^{p-1} t^r B_r(X)^p - \sum_{s=1}^{p-1} X^s C_s(X^p)$ $\implies$ bound $\Lambda_0 + \frac{p}{p-1}(\delta - \alpha_0)$ vs. $m_*$, and check $v(\tilde a_k w^k \tilde y) > \frac{p-1}{p} m_* + \beta_W + \frac{1}{p}\Lambda(\beta_W) > m_*$.
   - **Stage 2 (Odd-$p$ Cartier–Hasse Invariants $\Phi_s(U)$):** For $f = b/a_0^p$ and $g = B_0/a_0$ ($f_{\mathrm{new}} = f + g^p - g$), $D^{(p^k)}(g^p - g) = (D^{(p^{k-1})} g)^p - D^{(p^k)} g$ telescopes identically across $k = 0,\dots,s$ (check $p$-adic coset disjointness across the $p - 1$ odd-in-$t$ $B_r$ terms and $p - 1$ $C_s$ terms!).
   - **Stage 3 (Degree-Descent on $Y^p - a_0 Y - \sum_{r=1}^{p-1} t^r B_r(W)^p - d_0 W$):** Generalize Hasse-derivative pinning and Lucas base-$p$ digit bounds (`Subcase 3C`) to the $(p - 1)$-tuple $(B_1,\dots,B_{p-1})$.
2. **General Degree-$d$ $\mathrm{UKP}_2$ (`T16` target):** Extend from Artin–Schreier $Y^p - a(X)Y - b(X)$ to general degree-$p$ / degree-$d$ $F(X, Y)$ (first $c(X) Y^2 + a(X) Y + b(X)$ at $p = 2$, then degree-$3$/degree-$4$ in $Y$, and Kaplansky algebraic-type defect towers: Artin–Schreier–Witt + tame steps).

### Remaining Non-$\mathrm{UKP}_2$ Frontier:
- **Type-F Micro-Edges:** Odd-$p$ lift of `T7–T8` + char-$2$ $\gcd(\overline{h_{01}}, \overline{h_{10}}) \neq 1$ / non-orthonormal $K_1^{2^\infty}$.
- **$D = 2$ Singular Non-Rational Geometry:** Singular $P_0(T_1, T_2)$ at $\theta \notin \Gamma_{K_1}^{\mathrm{c}}$ (`Break B5-1`) & higher-rank coarsening singularities *(both automatically subsumed if Priority 1 reaches full $\mathrm{UKP}_2$!)*.
- **$D \ge 3$ Wall-2 Residuals:** `G89C-1..3` (singular rank-$r \ge 1$ covers, positive-rank $c_H = 1$ even cones, even-degree $B_{\mathrm{sf}}$ functional dependence).

---

## §8. Legacy Cross-Reference Table & Local Symbolic Verification Ledger

| Core ID | Legacy Campaign Provenance & Primary Workspace Files |
| :--- | :--- |
| **`A1–A4`** | $T_{\mathrm{df}}^{\mathrm{imp}}$, $T_{\mathrm{ext}}$, [`fpt_fusion_cartier_adjoint_duality_wave66.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_cartier_adjoint_duality_wave66.md) (`Thm. 66.2`), [`fpt_fusion_cohen_reciprocity_coarsely_tame_wave80.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_cohen_reciprocity_coarsely_tame_wave80.md) (`Thm. 80.1`) |
| **`L1–L3`** | Wave 66 `Lem. 66.1`; [`wave91_solo_wall89a_caseV3_as_ukp2.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave91_solo_wall89a_caseV3_as_ukp2.md) (`Lem. 91.2A`) + `T14` Exact Newton–Hensel & Joint `L2(2)` |
| **`T1–T3`** | [`fpt_fusion_cartier_adjoint_duality_wave66.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_cartier_adjoint_duality_wave66.md) (`Thm. 66.1–66.3`); [`fpt_fusion_kochen_positivstellensatz_wave68.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_kochen_positivstellensatz_wave68.md) (`Thm. 68.1–68.3`) + [`wave90_solo_outside_the_box_synthesis.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave90_solo_outside_the_box_synthesis.md) (`Thm. 90.3`); Waves 70–81 ([`fpt_fusion_cohen_reciprocity_coarsely_tame_wave80.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_cohen_reciprocity_coarsely_tame_wave80.md)) |
| **`T4–T6`** | [`waves82_to_87_engine2_compendium.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/waves82_to_87_engine2_compendium.md) (`Thm. 84.1, 86.1, 87.1`); [`wave91_solo_wall89a_caseV3_as_ukp2.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave91_solo_wall89a_caseV3_as_ukp2.md) (`Thm. 91.2`); [`wave88_trackB_d2_lipman_termination.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave88_trackB_d2_lipman_termination.md) + [`wave89_trackB_core2_curve_chains_and_embedded_cp.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave89_trackB_core2_curve_chains_and_embedded_cp.md) |
| **`T7–T9`** | [`wave89_trackA_core1_char2_isotropic_typeF.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave89_trackA_core1_char2_isotropic_typeF.md), [`wave90_solo_outside_the_box_synthesis.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave90_solo_outside_the_box_synthesis.md) (`Thm. 90.1A–C, 90.2`), [`wave91_solo_wall89a_caseV3_as_ukp2.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave91_solo_wall89a_caseV3_as_ukp2.md) (`Thm. 91.1A–B`), & Wave 92 Matrix-Cartier (`Thm. 92.1–92.4`) |
| **`T10–T11, T14`** | [`wave91_solo_wall89a_caseV3_as_ukp2.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave91_solo_wall89a_caseV3_as_ukp2.md) (`Thm. 91.3`) + `T14(1)–(2)` (verified in [`verify_core_t14.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t14.py)) |
| **`T12–T13`** | [`wave88_trackC_d3_bridge_g81_2ab.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave88_trackC_d3_bridge_g81_2ab.md), [`wave89_trackC_core4_g88c2_wall2_closure.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave89_trackC_core4_g88c2_wall2_closure.md); [`wave90_solo_outside_the_box_synthesis.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/wave90_solo_outside_the_box_synthesis.md) (`Thm. 90.4`) |

### Local `T14` Symbolic Verification Output (`verify_core_t14.py`)
Executed `/opt/homebrew/bin/python3 -u -W error /Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t14.py` (`EXIT=0`, `0` stderr, `LINES=339`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`):
```text
[PASS T14-1] T14(2) universal all-prime Farkas-peeling contraction & integrality certified (492 checks, p=2,3,5)
[PASS T14-2] T14(1) Stage 2 Phi_1 exact peel invariance certified (34 exact F_2[a0,t][U] identities, s=2..4)
[PASS T14-3] T14(1) Stage 2 perturbation bound & pairwise disjoint 2-adic cosets certified (1150 checks, s=1..5)
[PASS T14-4] T14(1) Stage 3 Subcase 3C Lucas base-2 annihilation certified (698 checks, D <= 32)
[PASS T14-5] Audit Patch #6 witness Y^2 + a0*Y + q0 + X*(X-1)^2 pinned in 1 step by Phi_1 = a0^4 + a0^4*W^2 + W^8
[ALL PASS T14] 5/5 Core Spine T14 verification suites passed (c1=492, c2=34, c3=1150, c4=698, c5=1)
```
