# Canonical Condensed Core Spine: First-Order Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$
**Renumbered Load-Bearing Spine (`A1–A4`, `L1–L3`, `T1–T15`) & Launchpad for `T16`**

> **Status & Honest Scope:** Full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **NOT** yet proved. This document is the canonical, self-contained, renumbered spine superseding [`CORE_SPINE_T1_TO_T14.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/CORE_SPINE_T1_TO_T14.md) and earlier wave-by-wave handoffs, consolidating all results and audit patches through **`T15` (Complete All-Prime Arbitrary-Degree Artin–Schreier $\mathrm{UKP}_2$, ALL primes $p \ge 2$, ALL degrees, ALL ranks, zero new axioms!)** and staging the exact **`T16`** launchpad (Char-$2$ Cubics + Degree-$4$ Additive/General Quartics $\mathrm{UKP}_2$).
>
> **Audit & Verification Transparency:** `T14(1)–(2)` and `T15` (Stages 1–3) have been line-by-line audited for arbitrary-rank $\mathbb{Z}$-group and characteristic-$p$ rigor (zero gaps found; note explicitly in `T15` Stage 3 that $v(b_{u, D_u}) + D_u \delta \ge v(B_{u, 1}(u_2))$ holds unconditionally by `L2(2)` zero-cancellation at $u_*$) and **locally symbolically verified** via [`verify_core_t14.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t14.py) (`5/5 [ALL PASS T14]`, `STRICT_AST8=0/0/0/0/0/0/0/0`) and [`verify_core_t15.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t15.py) (`5/5 [ALL PASS T15]`, `4,111` exact checks across $p = 2, 3, 5, 7$, `STRICT_AST8=0/0/0/0/0/0/0/0`), **pending independent `@auditor-w4` hostile audit** alongside `T7–T15`.

---

## §0. Standing Rules, Notation, & First-Order Axiom System $T_{\mathrm{imp}}$

### Strict Rigor & Verification Discipline
1. **Arbitrary-rank valuations:** Never assume rank $1$, Archimedean value groups, spherical completeness, or completeness beyond $\Delta_0$-completeness unless explicitly proved via a first-order axiom.
2. **Zero $\aleph_1$-saturation inside first-order proofs:** Every transfer argument between $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ must be purely algebraic / first-order ($\aleph_1$-saturation is used *only* in the meta-level compactness equivalence `T2`).
3. **Characteristic-$p$ rigor (especially $p = 2$):** Never divide by $2$, never drop Frobenius/additive squares, and always verify fine vs. coarse valuation ($v^{\mathrm{c}}$ is **not** first-order definable in $\mathcal{L}_{\mathrm{val}}$ — every call to `(A2)` or `(A3)` must use fine $v$).
4. **Honest scope & exact verification:** Never claim full decidability or hide edge cases. Symbolically verify every new algebraic identity and valuation inequality in standalone zero-float Python (`STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`, `python3 -u -W error`) before finalizing.

### Standing Notation & The 4 First-Order Axiom Schemes of $T_{\mathrm{imp}}$ (True in BOTH $\mathbb{F}_p((t))$ and $\mathbb{F}_p(t)^h$)
Fix a prime $p \ge 2$ and an embedding $K_1 \subseteq K_2 \models T_{\mathrm{imp}} := \text{(A1)} + \text{(A2)} + \text{(A3)} + \text{(A4)}$ in $\mathcal{L}_{\mathrm{ring}}(t)$ (fine valuation $v : K^\times \twoheadrightarrow \Gamma_K$ with minimal positive element $v(t) = 1$, $k_K = \mathbb{F}_p$; coarse valuation $v^{\mathrm{c}} : K^\times \twoheadrightarrow \Gamma_K^{\mathrm{c}} = \Gamma_K/\Delta_0$ with $\overline{K_1}^{\mathrm{c}} = \overline{K_2}^{\mathrm{c}} = F_0 = \mathbb{F}_p((t))$; unique $p$-basis expansion $f = \sum_{r=0}^{p-1} t^r \lambda_r(f)^p$, Cartier operator $C(f) := \lambda_{p-1}(f)$):
- **`(A1)` Defectless Imperfect Henselian ($T_{\mathrm{df}}^{\mathrm{imp}}$):** Henselian, defectless, $k_K = \mathbb{F}_p$, $\mathbb{Z}$-group $\Gamma_K$ with $v(t) = 1$, $[K : K^p] = p$ ($p$-basis $\{t\}$).
- **`(A2)` Fine-Ball Extremality ($T_{\mathrm{ext}}$):** For every $n \ge 1$ and $P \in K[X_1,\dots,X_n]$, $v(P(\mathcal{O}_{K,v}^n))$ attains a maximum (Azgin–Kuhlmann–Pop 2012; Anscombe–Kuhlmann 2016).
- **`(A3)` Cartier-Adjoint Farkas Duality ($T_{\mathrm{Farkas}}$):** Exact arbitrary-rank Pontryagin/Farkas duality for all $m \times n$ degree-$\le p^e$ additive box/valuation systems (whenever all $\gamma_i$ are finite, OR all $\beta_j$ are finite, OR $m = 1$).
- **`(A4)` Exact Cohen–Schmid–Witt Reciprocity ($T_{\mathrm{SW}_\infty^{\mathrm{exact}}}$):** Unique first-order bilinear, $\wp_W$-invariant, Verschiebung-compatible symbol $\langle \mathbf{a}, c \rangle_k \in \mathbb{Z}/p^k\mathbb{Z}$ characterizing norms $c \in \mathrm{N}_{A_{\mathbf{a}}/K}(A_{\mathbf{a}}^\times)$.

---

## §1. Core Valuation, Duality, & $D = 1$ Foundations (`L1–L3`, `T1–T3`)

- **`Lemma L1` (Arbitrary-Rank Cartier-Residue Functional):** $C = \lambda_{p-1}$ is additive, $C^k(x^{p^k} h) = x C^k(h)$, and $\mathrm{Res}_K : K \to \mathbb{F}_p$ vanishes on $\mathcal{O}_K + (C - \mathrm{id})(K)$ with $\mathrm{Res}_K(h) = \overline{th} \neq 0$ whenever $v(h) = -1$.
- **`Lemma L2` (Defectless Best-Approximation & Zero-Cancellation 1-Var Ball Pinning):** (1) Every $\xi \in \overline{K_1}\setminus K_1$ admits $c_\xi \in K_1$ with $v(x - \xi) \le v(c_\xi - \xi) \in \Gamma_{K_1}$ for all $x \in K_2$ (and likewise for $v^{\mathrm{c}}$); (2) for nonzero $P \in \mathcal{O}_{K_1,v}[X]$ and $v(P(x_2)) > \gamma \in \mathbb{Q}\otimes\Gamma_{K_1}$, $\exists c_* \in \mathcal{O}_{K_1,v}, \alpha_* \in \Gamma_{K_1,\ge 0}$ with $v(x_2 - c_*) \ge \alpha_*$ and $v_{\mathrm{Gauss}}(P(c_* + \pi_{\alpha_*} U)) > \gamma$.
- **`Lemma L3` (Relative Algebraic Closure, Exact Newton–Hensel, & Joint `L2(2)` Pinning):** (1) $K_1$ is relatively algebraically closed in $K_2$; (2) for $P(x_2 + W) = \sum p_j W^j$ with $p_1 \neq 0$, $v(p_0) \ge v(p_1)$, and $(j - 1) v(p_0) > j v(p_1) - v(p_j)$ ($\forall j \ge 2$), $\exists w \in \mathcal{O}_{K_2,v}$ ($v(w) = v(p_0) - v(p_1)$) with $P(x_2 + w) = 0, P'(x_2 + w) \neq 0$ (lifting $F(X, Y)$ to a smooth $K_2$-point and closing via `T2`/`T3`); (3) joint `L2(2)` center for any finite family $P_1,\dots,P_r$ + $\mathbb{Z}$-group ceiling $\theta_* < \beta \le \delta$.
- **`Theorem T1` (Total All-Dimension Additive Closure):** Under `(A1)+(A3)`, all $m \times n$ degree-$\le p^e$ additive box/valuation systems transfer unconditionally (all $p \ge 2$, arbitrary rank).
- **`Theorem T2` (Master Kochen Equivalence & $\mathrm{UKP}_1, \mathrm{UKP}_{\mathrm{add}}, \mathrm{UKP}_2$):** $\pi/F \in \overline{R_{\mathrm{Koch}}(K_1(\mathbf{X}))} \iff \forall K_2 \supseteq K_1, \sup_{\mathcal{O}_{K_2}^n} v(F) \le v(\pi)$. Unconditional for $\mathrm{UKP}_1, \mathrm{UKP}_{\mathrm{add}}$, and fixed-$\gamma$ $\mathrm{UKP}_2$; full $\mathrm{UKP}_2$ is 100% equivalent to closing all $D = 2$ varieties over $\mathrm{Th}(\mathbb{F}_p((t)))$, with algebraic-type defect over $(K_0^*(X)^h, w)$ as its sole immediate obstruction.
- **`Theorem T3` (All-Genus $D = 1$ Curve Transfer):** Under $T_{\mathrm{imp}}$, every smooth geometrically integral curve $C/K_1$ of any genus $g \ge 0$ (with open valuation conditions) transfers unconditionally.

---

## §2. Geometric, Tropical, & Char-2 Type-F Engines (`T4–T9`)

- **`Theorem T4` (Universal Tropical Smooth-Initial-Form Closure):** SNF + divisibility of $\Gamma_{K_1}^{\mathrm{c}}$ + DOAG QE lifts any coarse-smooth active Newton face to $V^{\mathrm{sm}}(K_1)$ under `(A1)` alone.
- **`Theorem T5` (Super-Frobenius Type-F & Codim-$1$ Case V3):** All non-critical & super-Frobenius ($m_0 \ge p$) Type-F envelopes + 100% of codimension-$1$ Case V3 hypersurfaces (all $D = 2$ Case V3 surfaces, all $p \ge 2$, all ranks) close unconditionally via `L2` + `T2` + `T4`.
- **`Theorem T6` (Fine-Ball $T_{\mathrm{ext}}$ Centering & Polynomial-Pullback Cossart–Piltant):** Fine-ball `(A2)` + Eisenstein norms $N_M$ terminate Archimedean-bounded curve-translate chains; polynomial-only Cossart–Piltant pullbacks reduce $D = 2$ `W58-B` to Type-F and singular non-rational toric faces.
- **`Theorem T7` (Universal Non-Rigidity of Cartier Companions & $\det M(Q, s)$ Law):** For coprime char-$2$ $D_0(Z) = h_{01}^2 + t h_{10}^2 = Q(Z^2)$ ($Q = A + t B, B = \partial_t Q$), $\det M(Q, s) = (\mathrm{Res}_U^{\mathrm{hom}}(A, \partial_t Q))^{(2^s-1)/2} \neq 0$, $\dim_{K^{2^\infty}} W_{\mathrm{rig}}(D_0) \le d_H$, and every nonzero companion $G_* = \sum R_k g_{f_k}$ breaks Cartier evenness in $\le \lfloor\log_2(2 d_H)\rfloor - 1$ steps.
- **`Theorem T8` (Matrix-Cartier Farkas Compression for `Wall 89A-Rig`):** Refutes naive $\mathrm{SW}_{\mathrm{rig}}$ ($s_* = (t+t^2)^{2^N}$, fixed deg-$4$ Kochen cert) and closes 100% of Gauss-orthonormal coprime `Wall 89A-Rig` surfaces (all $d_H \ge 1, r \ge 1$) inside $T_{\mathrm{imp}}$ via 1 call to `T1` (`Farkas_{r, 2r, 1}`).
- **`Theorem T9` (Char-2 2-Var Quadratic Duality & Smooth Critical Curves):** 4-Method Exact Duality Cover (`Cor. 88A.5B(3)` patch, all $k \ge 1, a \in \mathcal{O}_{K_1}$, arbitrary rank) + uniform finite `T1` closure of smooth degenerate critical curves $\Sigma = \{Q = 0\}$.

---

## §3. The Boss Engine: Complete All-Prime Arbitrary-Degree Artin–Schreier $\mathrm{UKP}_2$ (`T14(2)` & `T15`, Subsuming `T10–T11, T14(1)`)

### Theorem T14(2) (All-Prime Exact $Y$-Newton–Hensel & Universal 1-Step Integral Farkas-Peeling)
Let $p \ge 2$ be **any** prime, $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$, $F(X, Y) = Y^p - a(X)Y - b(X) \in \mathcal{O}_{K_1,v}[X, Y]$, $\pi_* \in \mathcal{O}_{K_1,v}\setminus\{0\}$ ($m_* := v(\pi_*) \ge 0$), and $(x_2, y_2) \in \mathcal{O}_{K_2,v}^2$ with $v(F(x_2, y_2)) > m_*$.
1. If $p\,v(a(x_2)) \le (p - 1)m_*$, `L3(2)` on $F(x_2, Y)$ closes via `T2`/`T3`; else `L2(2)` pins $v_{\mathrm{Gauss}}(a) > \frac{p-1}{p} m_*$.
2. When $v_{\mathrm{Gauss}}(a) > \frac{p-1}{p} m_*$ and $D := \max(\lceil\deg b/p\rceil, \deg a)$, `(A3)` yields $B_0^*,\dots,B_{p-1}^* \in \mathcal{O}_{K_1,v}[X]_{\le D}$ and $C_s^*(X^p) \in \mathcal{O}_{K_1,v}[X^p]$ ($1 \le s < p$) such that under $Y = \widetilde{Y} + B_0^*(X)$:
   $$F\bigl(X, \widetilde{Y} + B_0^*(X)\bigr) \;\equiv\; \widetilde{Y}^p - a(X)\widetilde{Y} - \sum_{r=1}^{p-1} t^r B_r^*(X)^p - \sum_{s=1}^{p-1} X^s C_s^*(X^p) \pmod{t\pi_*}.$$
3. Whenever $v(\sum_{s=1}^{p-1} x_2^s C_s^*(x_2^p)) > m_*$, $p$-basis orthogonality collapses directly to `T2` ($\mathrm{UKP}_1$). $\square$

---

### Theorem T15 (Complete All-Prime Arbitrary-Degree Artin–Schreier Transfer & Uniform $\mathrm{UKP}_2$)
Let $p \ge 2$ be **any** prime and $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$. For **every** $F(X, Y) = Y^p - a(X)Y - b(X) \in \mathcal{O}_{K_1, v}[X, Y]$ of arbitrary degrees $\deg_X a, \deg_X b \ge 0$ and every $\pi_* \in \mathcal{O}_{K_1, v}\setminus\{0\}$ ($m_* := v(\pi_*) \ge 0$):
$$\exists (x_2, y_2) \in \mathcal{O}_{K_2, v}^2:\; v\bigl(F(x_2, y_2)\bigr) > m_* \quad\implies\quad \exists (x_1, y_1) \in \mathcal{O}_{K_1, v}^2:\; v\bigl(F(x_1, y_1)\bigr) > m_*.$$
The transfer uses a uniform finite number of `L2(2)`/`L3`, `T1`, `T2`, `T3`, and `T14(2)` calls depending **only** on $p$ and $d := \max(\deg_X a, \deg_X b)$ (completely independent of $m_*$ and $\mathrm{rk}(\Gamma)$). By `T2(1)` and compactness, uniform Kochen degree bounds hold for **all** Artin–Schreier polynomials in **every** characteristic $p \ge 2$.

#### Complete 3-Stage Proof

- **Stage 1 (Reduction from Arbitrary $a(X)$ to Constant $a_0$ in $\le \lceil \log_p(d_0/(p - 1)) \rceil$ Rounds):**
  1. By `T14(2)(1)–(2)`, assume $v_{\mathrm{Gauss}}(a) > \frac{p-1}{p} m_*$ and peel to $\widetilde{F}_0(U_0, \widetilde{Y}_0) = \widetilde{Y}_0^p - a_0(U_0)\widetilde{Y}_0 - \sum_{u=1}^{p-1} t^u B_{u, 0}(U_0)^p - S_0(U_0) + \pi_* t R_0(U_0)$, with $S_0(U_0) = \sum_{s=1}^{p-1} U_0^s C_{s, 0}(U_0^p)$ having zero $U_0^{pk}$ terms and $\deg S_0 \le d_0 := p\max(\lceil\deg b/p\rceil, \deg a)$. Set $\alpha_0 := v(u_{2, 0})$, $\Lambda_0 := v(S_0(u_{2, 0}))$, $G_0 := m_* - \Lambda_0$ (exiting via `T2` if $\Lambda_0 > m_*$).
  2. *Round $r \ge 1$ ($\Lambda_{r-1} \le m_*$, $G_{r-1} = m_* - \Lambda_{r-1} \ge 0$):* $p$-basis orthogonality gives $p\,v(\tilde y_{2, r-1}) \ge \Lambda_{r-1}$ and $v(t^u B_{u, r-1}(u_{2, r-1})^p) \ge \Lambda_{r-1}$. Exit via `T2`/`T3` if `L3(2)` fires at $u_{2, r-1}$. Otherwise let $c_r \in \mathcal{O}_{K_1, v}$ be the joint `L3(3)` center of $U_{r-1} \cdot a_{r-1} \cdot (\prod_{u=1}^{p-1} B_{u, r-1}) \cdot S_{r-1} \cdot S_{r-1}'$ ($\delta_r := v(u_{2, r-1} - c_r) \ge \alpha_{r-1}$), write $S_{r-1}(c_r + U_r) = \sum_{k=0}^{d_0} s_k U_r^k$, and set $\Lambda_r' := \min_{k \ge 1, p \nmid k}(v(s_k) + k\delta_r) = v(S_{r-1}'(u_{2, r-1})) + \delta_r$.
     - *Lower bound (`L3(2)` failure):* If $v(a_{r-1}'(u_{2, r-1})\tilde y_{2, r-1}) \le \Lambda_r' - \delta_r$, then $\Lambda_r' > \frac{p-1}{p} m_* + \frac{1}{p}\Lambda_{r-1}$. Else $v(p_1) = \Lambda_r' - \delta_r$: for $j \ge 2$ with $p \nmid j$, $D^{(j)}(t^u B_{u, r-1}^p) = 0$ and Lucas mod $p$ keeps only $p \nmid k$ in $D^{(j)} S_{r-1}$, giving $v(p_j) \ge \min(\Lambda_r', \frac{(p-1)m_* + \Lambda_{r-1}}{p}) - j\delta_r$; for $j \ge p$ with $p \mid j$, $v(p_j) \ge \Lambda_{r-1} - j\delta_r$, giving $\Lambda_r' \ge \frac{j-1}{j}(m_* + 1) + \frac{1}{j}\Lambda_{r-1} > \frac{p-1}{p} m_* + \frac{1}{p}\Lambda_{r-1}$. Thus always $\Lambda_r' - \Lambda_{r-1} > \frac{p-1}{p} G_{r-1}$ and $m_* - \Lambda_r' < \frac{1}{p} G_{r-1}$.
     - *Unit-Upper-Triangular Lemma:* Since $S_{r-1}(U_{r-1}) = \sum_{p \nmid j} \sigma_j U_{r-1}^j$ has no $p$-multiple powers and $v(c_r) \ge \alpha_{r-1}$, the $\pi_{\alpha_{r-1}}$-rescaled shift map $(\sigma_j)_{p \nmid j} \mapsto (s_k)_{p \nmid k}$ is unit-upper-triangular over $\mathcal{O}_{K_1, v}$, forcing $\min_{p \nmid k}(v(s_k) + k\alpha_{r-1}) = \min_{p \nmid j}(v(\sigma_j) + j\alpha_{r-1}) \le \Lambda_{r-1}$, hence $\Lambda_r' \le \Lambda_{r-1} + d_0(\delta_r - \alpha_{r-1})$ and $\delta_r - \alpha_{r-1} > \frac{p-1}{p d_0} G_{r-1} \ge 0$ ($\delta_r > \alpha_{r-1}$ strictly).
     - *Shift & Weighted Peeling:* Shifting $U_{r-1} = c_r + U_r$ ($\alpha_r = \delta_r > \alpha_{r-1}$) and applying `T14(2)(2)` in $U_r$, $p$-basis orthogonality with $U_r$-weight $\delta_r$ forces $v(b_{0, j}^{(r)}) + j\delta_r \ge \frac{1}{p}\Lambda_{r-1}$, hence every $p \nmid k$ monomial $s_{r, k} U_r^k$ of $S_r(U_r)$ satisfies $v(s_{r, k}) + k\delta_r > m_* - \frac{1}{p} G_{r-1}$, so $G_r < \frac{1}{p} G_{r-1}$.
  3. *Termination at $R := \lceil \log_p(d_0/(p - 1)) \rceil$:* Since $p^{-R} \le \frac{p-1}{d_0}$ and $\delta_R > \dots > \delta_1 > \frac{p-1}{p d_0} G_0$, every $k \ge 1$ ($p \nmid k$) satisfies $v(s_{R, k}) + (k + p)\delta_R > m_* + (\frac{p-1}{d_0} - \frac{1}{p^R}) G_0 \ge m_*$. Picking $\beta_R \in \Gamma_{K_1, \ge 0}$ via `L3(3)` with $\max_{k \ge 1, p \nmid k} \frac{m_* - v(s_{R, k})}{k + p} < \beta_R \le \delta_R$, every non-constant term $\tilde a_j u^j \tilde y$ ($j \ge 1$) has valuation $> m_*$ on $\{v(u) \ge \beta_R\}$. Rescaling $U_R = \pi_{\beta_R} U$ completes Stage 1.

- **Stage 2 (Constant-$a_0$ Reduction to Linear-Odd Normal Form via Single All-Prime Cartier–Hasse Invariant $\Phi_1$):**
  Given $F(U, Y) = Y^p - a_0 Y - b(U)$ with $p\,v(a_0) \ge (p - 1)m_* + 1$ and $d = \deg b$, pick $s \ge 1$ with $p^s > d$ and define
  $$\Phi_1(U) \;:=\; \sum_{k=0}^s a_0^{\,E_k} \Bigl(D_U^{(p^k)} b(U)\Bigr)^{p^{s-k}}, \qquad E_k := \frac{p^{s-k+1}(p^k - 1)}{p - 1} \in p^{s-k+1}\mathbb{Z}_{\ge 0}.$$
  1. *Exact Invariance & Perturbation:* Under $b \mapsto b + B_0^p - a_0 B_0$ ($\deg B_0 < p^s$), $E_k + p^{s-k} = E_{k+1}$ telescopes identically to $-a_0^{E_{s+1}} D_U^{(p^s)} B_0 = 0$; mod-$t\pi_*$ perturbations shift $\Phi_1$ by valuation $> p^s m_*$ strictly.
  2. *Single-Invariant Detection of All $(p - 1)$ Channels:* After `T14(2)` peeling in any $V = U - c_1$, $\widetilde{b}(V) = \sum_{u=1}^{p-1} t^u B_u(V)^p + \sum_{u=1}^{p-1}\sum_{r \ge 0} d_{pr+u} V^{pr+u}$, the $k = 0$ term places $(u d_{pr+u})^{p^s}$ at $N_{r, u} = p^{s+1} r + (u - 1)p^s$ (val $\equiv 0 \pmod{p^s\Gamma}$), while each $k \in \{1,\dots,s\}$ contributes exclusively from $\sum_{j=1}^{p-1} t^j B_j^p$ (since $N_{r, u}/p^{s-k} + p^k = p^k(pr+u) \equiv 0 \pmod p$), giving exact $p$-adic valuation $s - k < s$. Pairwise disjointness forces $v(\phi_{N_{r, u}}) \le p^s v(d_{pr+u})$ whenever $v(d_{pr+u}) \le m_*$.
  3. *Centering & Cases 2A/2B:* Exit via `T2` if $v_{\mathrm{Gauss}}(\Phi_1) > p^s m_*$; else let $c_1$ be the joint `L3(3)` center of $U \cdot \Phi_1(U)$ ($V = U - c_1, \alpha = v(v_2)$), peel in $V$, and put $\mu := \min_{r, u}(v(d_{pr+u}) + (pr + u - 1)\alpha)$ (exiting via `T2` if $\mu + \alpha > m_*$). Let $c_B$ be the joint `L3(3)` center of $V \cdot \prod_{u=1}^{p-1} B_u(V)$ ($\delta_B = v(v_2 - c_B) \ge \alpha$). Both **Case 2A** ($v(S'(v_2)) = \mu$, `L3(2)` failure at $p \mid j \ge p$) and **Case 2B** ($v(S'(v_2)) > \mu$, some $k \ge 1$ $t^u B_u^p$-term beats $p^s\mu$) yield $(\mu + \alpha) + \frac{p}{p-1}(\delta_B - \alpha) > m_*$, hence $(\mu + \alpha) + j(\delta_B - \alpha) \ge (\mu + \alpha) + 2(\delta_B - \alpha) > m_*$ for every $j \ge 2$! Shifting $V = c_B + W$ kills all degree-$\ge 2$ terms of $S(V)$ mod $t\pi_*$ on $\{v(W) \ge \beta_0\}$ (`L3(3)`), reducing directly to Stage 3: $H(W, Y_1) = Y_1^p - a_0 Y_1 - \sum_{u=1}^{p-1} t^u B_u(W)^p - d_1 W \equiv 0 \pmod{t\pi_*}$.

- **Stage 3 (Multi-Polynomial Hasse-Center Degree-Descent on Non-Additive Degree Sum $N := \sum_{B_u \text{ non-add}} \deg B_u$):**
  - *Base $N = 0$:* Every $t^u B_u(W)^p$ is additive in $W \implies$ 1 call to `T1`.
  - *Inductive Step $N \ge 1$:* Let $c_*$ be the joint `L3(3)` center of $W \cdot \prod_{u=1}^{p-1}\prod_{r=1}^{\deg B_u} D_W^{(r)} B_u(W)$ ($\rho = v(w_2 - c_*)$), shift $W = c_* + U$, absorb $d_1 c_*$, set $\Lambda_\rho = v(d_1 u_2)$. Exit via `T2` if $\Lambda_\rho > m_*$, or via `L3(2)`+`T3` if Newton–Hensel fires. Otherwise let $u_*$ be the joint `L3(3)` center of $U \cdot \prod_{u=1}^{p-1} B_{u, 1}(U)$ ($\delta = v(u_2 - u_*) \ge \rho$); failure of `L3(2)` forces $\Lambda_\rho + \frac{p}{p-1}(\delta - \rho) > m_*$ ($\delta > \rho = v(u_*)$). Shift $U = u_* + V$ and absorb $d_1 u_*$ into $B_{u, 2}(V) = B_{u, 1}(u_* + V) + E_u'$. For any non-additive $B_{u, 1}$ of degree $D_u \ge 2$, let $r_u := \#\{\xi : v(u_2 - \xi) > \rho\} \ge r_{u, \mathrm{tight}} := \#\{\xi : v(u_2 - \xi) \ge \delta\}$:
    - If $r_u < D_u$: every $k > r_u$ satisfies $v(t^u \tilde\beta_{u, k}^p v_2^{pk}) \ge \Lambda_\rho + p(\delta - \rho) > m_*$, dropping $\deg B_u \to \le r_u < D_u$.
    - If $r_{u, \mathrm{tight}} = D_u$: `L2(2)` zero-cancellation at $u_*$ gives $u + p(v(b_{u, D_u}) + D_u \delta) \ge u + p\,v(B_{u, 1}(u_2)) \ge \Lambda_\rho$, and Hasse-Vieta at $c_*$ gives $v(\beta_{u, j}) + (j - r_j)\rho \ge v(b_{u, D_u}) + (D_u - r_j)\delta$ ($r_j = p^{\nu_p(j)}$) for non-power-of-$p$ $j$. Non-power-of-$p$ $D_u$ contradicts $\rho < \delta$; if $D_u = p^{s_u}$, Lucas mod $p$ forces every non-power-of-$p$ $k < D_u$ and $\binom{j}{k} \not\equiv 0 \pmod p$ to have $j$ non-power-of-$p$ and $k - r_j \ge 1$, giving $v(t^u \tilde\beta_{u, k}^p v_2^{pk}) \ge \Lambda_\rho + p(k - r_j)(\delta - \rho) \ge \Lambda_\rho + p(\delta - \rho) > m_*$, making $B_{u, 2}$ 100% additive!
    - If every non-additive $B_{u, 1}$ has $r_u = D_u, r_{u, \mathrm{tight}} < D_u$: $v(E_u') \ge v(B_{u, 1}(u_2))$ preserves all Newton slopes $< \delta$, so each $B_{u, 2}$ has $D_u - r_{u, \mathrm{tight}} \ge 1$ roots in $\{v(V) < \delta\}$; one more `L3(3)` shift triggers the $r_u < D_u$ drop, strictly decreasing $N$ in $\le 2$ shifts! $\square$

---

## §4. Higher-Dimension ($D \ge 3$) & Perfect-Hull Bridge (`T12–T13`)

- **`Theorem T12` ($D \ge 3$ Lattice-Duality & Cartier-Jacobian Descent):** Fiber-étale closure retires $E \ge 1$ Tate descent; quasi-homogeneous lattice duality transfers Schmid–Witt symbols; odd-$\ell$-th-root annular scaling closes odd-$m_0$ & rank-$0$ cancelling cones; $dA \wedge dB = 0 \iff A = F^2 + G^2 B$ + Cartier breaking closes odd-degree $B_{\mathrm{sf}}$.
- **`Theorem T13` (Perfect-Hull / Temkin $p$-Descent Equivalence):** $\mathcal{R}_{p^e}(W)(K_1^{1/p^e}) \neq \emptyset \iff W(K_1) \neq \emptyset$ (exact gap $e'(\mathcal{R}_{2^e}(W_{\mathrm{empty}})) = e + 1$).

---

## §5. Confirmed Audit Patch Ledger (Do Not Re-Introduce!)
1. **Fine vs. coarse $T_{\mathrm{ext}}$ / FO formulas:** Always formulate `(A2)` and $(\mathrm{RMC}_{D-1})$ open sets in fine $v$, never coarse $v^{\mathrm{c}}$ (`T6(1)`, `T12`).
2. **Non-integral `Wall 89A-Rig` recurrence & pole-swamping:** Recurrence is $C^r(f_0) = \sum_{j=0}^{r-1} c_j C^j(f_0)$; under scalar telescoping with $M_{\mathbf{c}} > 0$ and $m$-step descent on $G_*$, non-swamping needs $\beta > 2^{m-1} M_{\mathbf{c}}$ (bypassed by Matrix-Cartier `T8(2)`).
3. **`T5(2)` Subcase 1 fine normalization:** Normalize $\pi_{\delta'}$ by a power of $t$ so $\min_i v(v_{2,i}'/\pi_{\delta'}) = 0$ before fine Hensel.
4. **Never rely on empty coordinate slices (`Break D1-3` / `Catch A3`):** Route into `T5(2)` (or $\mathrm{UKP}_2$ if $n - r \ge 2$).
5. **No Laurent-chart rescaling:** Pull back to the polynomial equation (`T6(2)`).
6. **Nonstandard peel-shift chains (`Audit Patch #6`):** Never use naive iterative shift-and-peel on $Y^p - a_0 Y - b(X)$; always use the Cartier–Hasse invariant $\Phi_1(U)$ (`T15` Stage 2) to jump directly in 1 step!

---

## §6. Immediate Launchpad for `T16` (Beyond Artin–Schreier at $p = 2$ & General $\mathrm{UKP}_2$)

### Priority 1 (`T16` — Char-$2$ Cubics + Degree-$4$ Additive / General Quartics $\mathrm{UKP}_2$):
1. **Exact Boundary-Value Cartier–Hasse Invariant for $c_4 Y^4 + c_2 Y^2 + c_1 Y + b(U)$:**
   - *High-valuation regime ($c_4 = 1, v(c_2) > m/2, v(c_1) > \frac{3}{4} m$):* Basis A ($W_0 = 1, W_1 = 0$) & Basis B ($W_0 = 0, W_1 = 1$) satisfy exact symbolic invariance (`rem = 0`) and strict perturbation margins. **Remaining micro-check #1:** check whether $k = 2, 3$ in Basis A can tie with $t^2 B_2^4$ present and how Basis A + Basis B jointly resolve it.
   - *Intermediate regimes ($v(c_2) = 1, c_4 = 1$ and $v(c_2) = 0, c_4 = t^2$):* $s \times s$ tridiagonal boundary-value system $(W_0 = 1, W_{s+1} = 0)$ already verified for `min_pert > 2^s m` AND pairwise disjoint $2$-adic cosets ($s, s-1, \dots, 0$) in both Regime 2 ($B_{\mathrm{even}}^2$) and Regime 3 ($t B_1^2$) for $s = 2, 3, 4$.
2. **Char-$2$ Cubics $Y^3 + A(X)Y + B(X)$:**
   - $v(A'(x_2)) < m/6 \implies Z := A'(X)Y + B'(X)$ kills $Z^3$ in 1 line $\to$ **`T15`**!
   - $v(A'(x_2)) \ge m/6$ with $v(A_0) < v(u_2)$ ($v(A_0) < m/3$) $\implies$ 2 square-root peels kill $V_1^3$ ($3 v(V_1) > m$) $\to$ **`T15`**!
   - **Remaining micro-check #2:** seal the narrow band $m/6 \le v(A'(x_2)) \le 2m/3$ with $v(u_2) \le v(A_0)$.
3. **General Quartics & Universal Odd-$k$ Annihilation ($K = 2^s \ge 4$):** $j = K$ $Y$-Newton–Hensel failure + 1 $K$-th-root peel kills $a_k V^k$ strictly ($> m$) for all odd $k < K$, routing directly into additive-in-$Y$ degree-$4$ (and paving the path toward general Kaplansky defect towers: Artin–Schreier–Witt + tame steps!).

### Remaining Non-$\mathrm{UKP}_2$ Frontier:
- Odd-$p$ `T7–T8` + char-$2$ degenerate `Wall 89A-Rig`; $D = 2$ singular non-rational toric faces (`Break B5-1`, subsumed by full $\mathrm{UKP}_2$); $D \ge 3$ `G89C-1..3`.

---

## §7. Local Symbolic Verification Ledger (`verify_core_t15.py`)

Executed `/opt/homebrew/bin/python3 -u -W error /Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t15.py` (`EXIT=0`, `0` stderr, `LINES=388`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`):
```text
[PASS T15-1] Stage 1 round-bound & Lucas non-p-multiple derivative closure certified (835 checks, p=2,3,5,7)
[PASS T15-2] Stage 2 all-prime Phi_1 exact peel invariance certified (29 exact F_p[a0,t][U] identities, p=3,5)
[PASS T15-3] Stage 2 perturbation bound & all-(p-1)-channel disjoint p-adic cosets certified (1692 checks, p=3,5,7)
[PASS T15-4] Stage 2 Case 2A/2B j>=2 annihilation certified (464 checks, p=2,3,5,7)
[PASS T15-5] Stage 3 Lucas base-p non-power-of-p annihilation certified (1091 checks, p=3,5,7)
[ALL PASS T15] 5/5 Core Spine T15 all-prime verification suites passed (c1=835, c2=29, c3=1692, c4=464, c5=1091)
```
*(Full `A1–A4`, `L1–L3`, `T1–T14` legacy file cross-references are preserved in [`CORE_SPINE_T1_TO_T14.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/CORE_SPINE_T1_TO_T14.md) §8 and [`README.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/README.md).)*
