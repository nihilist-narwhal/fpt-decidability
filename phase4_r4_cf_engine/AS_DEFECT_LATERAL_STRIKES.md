# Pillar 2 Lateral Strikes: Inseparable Descent Conservation, Dependent AS Projection Switching, and the `M1` `(A2)` Extremality Gap

**Date:** 5 December 2026.  
**Author:** `p2-wild-explorer` (Pillar 2 · Non-CF Lateral Exploration).  
**Verification script:** [`../notes/test_p2_lateral.py`](../notes/test_p2_lateral.py) (`/opt/homebrew/bin/python3 -u -W error`, `EXIT=0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, **PASS L1=97 L2=83 L3=736 TOTAL=916**).  
**Conventions:** Strictly follows [`CF_SPINE_R4_DIM4.md`](CF_SPINE_R4_DIM4.md) and [`AS_DEFECT_CORE_ANALYSIS.md`](AS_DEFECT_CORE_ANALYSIS.md). Nothing divides by $p$; derivatives are Hasse–Schmidt; $p = 2$ and rank $\ge 2$ are checked explicitly throughout. Every claim carries **exactly one** epistemic label (`[Proved here]`, `[Verified on examples]`, `[Cited]`, `[Gap]`, `[False]`, `[Overclaim]`, or `[Open]`) and an explicit base-field uniformity tag:
- **(U-large):** Uses only largeness of $E_0$ (with $\mathrm{res}|_{E_0} = \mathrm{id}$ onto $K_2 w = E_0$).
- **(U-pbasis):** Additionally uses $[E_0 : E_0^p] = p$ with $p$-basis $\{t\}$ (valid for every $E = K_2 w$ in `BQ-w` under `(A1)`).
- **(C-complete):** Uses completeness of $\mathbb{F}_p((t))$ (used only in Strike 3's analysis of Theorem M1's model $(K_2, v_2)$).

---

## 0. Executive Summary of Results

| Strike | Target | Headline Result | Label | Uniformity |
|---|---|---|---|---|
| **Strike 1 (§1)** | Purely inseparable constant extension (`KK26 Thm. 2` / `AF16 Cor. 5.6`) + Weil–Frobenius restriction (`T13`) / Hensel perturbation / Cartier descent | **Sharp Obstruction (`Theorem 1.2`):** $\mathcal{R}_{p^e}(W)$ is smooth geometrically integral of dim $p^e d$ with exact block-Jacobian norm identity $\det J_{\mathbf{Z}}(\mathbf{G}) = \det J_{\mathbf{Y}}(\mathbf{F})$ (`Theorem 1.1`), AND obeys the **Exact Inseparability-Exponent Conservation Law**: for every $m \ge 0$, $\mathcal{R}_{p^e}(W)(E_0^{1/p^m}) \neq \emptyset \iff W(E_0^{1/p^{\max(0, m - e)}}) \neq \emptyset$. Hence $m(\mathcal{R}_{p^e}(W)) = m(W) + e$ whenever $W(E_0) = \emptyset$: Weil–Frobenius / Cartier descent shifts the minimal KK26 exponent by $+e$ while multiplying dimension by $p^e$, leaving the descent gap $m - e = m(W)$ strictly invariant! | `[Proved here]` | **(U-pbasis)** |
| **Strike 2 (§2)** | Breaking Dependent AS Defect (`Theorem 3.2` hard floor) via Projection Switching & Key Polynomials | **Sharp Dichotomy (`Theorems 2.1–2.3` & `Prop. 2.4`):** **(i) Positive all-dim mechanism (`Theorem 2.1`):** Whenever an AS hypersurface $y_{d+1}^p - u^{p-1} y_{d+1} - H(\mathbf{y}) = 0$ ($w(y_{d+1}) < w(u)$, automatic for dependent AS defect) has a **unique minimum-valuation monomial** in $H$ (outside $p\mathbb{Z}^d$), a finite unimodular toric transform breaks `Theorem 3.2`'s hard floor completely to **Exit 1 ($w_{\min J} = 0$)** in **all dimensions $d \ge 1$ and arbitrary rank $\Gamma_w$**. **(ii) Exact obstruction for $M_3$-monomialization alone (`Theorem 2.3`):** On `Prop. 2.2(2)` with $\vartheta^p - \vartheta = x_2 / x_1^{N p}$ ($N \ge 3$), all four base breadths satisfy $\delta_j^{\mathrm{alg}} \le p$, while `Theorem 3.2` floors $w(\partial_{y_5}) > (p-1)(N-1) \ge p$ under arbitrary birational transforms of $M_4$ (including $M_3$-monomialization without projection switching). **(iii) Killer test witnesses for `@p2-slicing-m3` (`Prop. 2.4`):** Explicit multi-monomial-cancellation dependent AS-defect 4-folds `F_{wild,0}` and `F_{key2}` with ALL FIVE initial partials $> p = \max_j \delta_j^{\mathrm{alg}}$; `F_{wild,0}` exits via 1 shear + `Theorem 2.1`, while `F_{key2}` blocks every $M_3$-polynomial shear $b_2 \mapsto b_2 - P(b_1)$ and has $w(\partial_{b_2}) = p^3 - 1/p^3$. | `[Proved here]` | **(U-large)** |
| **Strike 3 (§3)** | `Theorem M1` `(A2)` Extremality Gap on spherically complete imperfect $(K_2, v_2)$ | **Three Proved Partial Theorems + Exact Open Core:** **(i) `Prop. 3.1`:** Defectlessness + $\mathbb{Z}$-group + perfect residue field $\implies [K:K^p] = p$ automatically, blocking naive $p$-degree $\ge 2$ counterexamples ($X^p + t Y^p - c$ forces a degree-$p$ defect extension). **(ii) `Prop. 3.2`:** Every spherically complete (indeed every defectless Henselian) valued field is **1-variable extremal** (all $p \ge 2$, arbitrary rank). **(iii) `Theorem 3.3`:** Every `(A1)` model (incl. M1's $(K_2, v_2)$) satisfies **all-variable pure-$p^e$-power affine extremality** ($\sum_{j=1}^n a_j X_j^{p^e} - c$, all $n, e \ge 1$) via constructive $\le p^e$-step $\mathcal{O}_{v_2}$-Gaussian elimination + Slot Lemma. **(iv) `Prop. 3.4`:** Smooth complete intersections with unbounded $v_2$-values have exact zeros in $\mathcal{O}_{v_2}^n$, and no `(A2)` failure can occur at coarse level $\delta_* = 0$. General nonlinear $n \ge 2$ `(A2)` on twisted M1 models remains `[Open]`. | `[Proved here]` / `[Open]` | **(U-pbasis)** / **(C-complete)** |

---

## 1. Strike 1: Purely Inseparable Constant Extension + Weil–Frobenius Restriction (`T13`) & Cartier Descent

### 1.1 Exact Literature Inputs

1. **Knaf–Kuhlmann (2026, arXiv:2606.01310, Theorem 2)** `[Cited]` **(U-large)**:
   > *Take a large field $K$ and a function field $F|K$ which admits a rational place. Then there is a finite purely inseparable extension $K'|K$ such that $K''$ is existentially closed in the compositum $F \cdot K''$ for every algebraic extension $K''|K'$.*
   In particular, for every smooth geometrically integral $d$-fold $W/E_0$ over a large field $E_0$ with $[E_0 : E_0^p] = p$ ($p$-basis $\{t\}$) and $W(K_2) \neq \emptyset$ ($K_2 w = E_0$), there exists a minimal exponent $m(W) \in \mathbb{Z}_{\ge 0}$ such that $W(E_0^{1/p^m}) \neq \emptyset$ for all $m \ge m(W)$ (where $E_0^{1/p^m} = E_0(t^{1/p^m})$).
2. **Anscombe–Fehm (2016, *Algebra & Number Theory* 10, arXiv:1501.04522, Corollary 5.6)** `[Cited]` **(U-large)**:
   For equicharacteristic Henselian valued fields, existential residue-sort transfer holds up to a finite power of Frobenius, yielding the same conclusion $W(E^{1/p^n}) \neq \emptyset$ for some $n \ge 0$ in `BQ-w`.

### 1.2 Weil–Frobenius Restriction (`T13`) Construction & Exact Block-Jacobian Norm Identity

Fix any field $E_0$ of characteristic $p \ge 2$ with $[E_0 : E_0^p] = p$ and $p$-basis $\{t\}$ (`(U-pbasis)`), and any $e \ge 1$. Put $q := p^e$, so $\{1, t, \dots, t^{q-1}\}$ is a basis of $E_0$ over $E_0^q$, and the Frobenius isomorphism $\Phi_e : E_0 \xrightarrow{\sim} E_0^q$ ($x \mapsto x^q$) identifies $E_0$ with $E_0^q$.

Given an affine scheme $W = \operatorname{Spec} E_0[Y_1, \dots, Y_N]/(F_1, \dots, F_k)$ of dimension $d$, its **Weil–Frobenius $p^e$-restriction** $\mathcal{R}_q(W)$ (`T13`) is the scheme over $E_0$ obtained as the Frobenius pullback of the Weil restriction:
$$\mathcal{R}_q(W) \;:=\; \Phi_e^*\!\left(\operatorname{Res}_{E_0 / E_0^q}(W)\right) \;\subset\; \mathbb{A}^{q N}_{E_0}.$$
Concretely, write each coordinate $Y_j = \sum_{r=0}^{q-1} t^r Z_{j, r}^q$ ($1 \le j \le N$, $0 \le r < q$) and expand each coefficient of $F_i$ in the $E_0^q$-basis $\{1, t, \dots, t^{q-1}\}$; collecting $t$-slots uniquely gives polynomials $G_{i, s} \in E_0[\mathbf{Z}]$ ($1 \le i \le k$, $0 \le s < q$) satisfying the polynomial identity
$$F_i\!\left(\sum_{r=0}^{q-1} t^r Z_{1, r}^q, \dots, \sum_{r=0}^{q-1} t^r Z_{N, r}^q\right) \;=\; \sum_{s=0}^{q-1} t^s\, G_{i, s}(\mathbf{Z})^q,$$
and $\mathcal{R}_q(W) = \{ G_{i, s}(\mathbf{Z}) = 0 : 1 \le i \le k,\; 0 \le s < q \} \subset \mathbb{A}^{q N}_{E_0}$.

#### Theorem 1.1 (Smoothness, Dimension Blowup, and Exact Block-Jacobian Norm Identity of $\mathcal{R}_{p^e}(W)$) `[Proved here]` **(U-pbasis)**
Let $E_0$ be any field of characteristic $p \ge 2$ with $[E_0 : E_0^p] = p$ and $p$-basis $\{t\}$, let $q = p^e$ ($e \ge 1$), and let $W = \{F_1 = \dots = F_k = 0\} \subset \mathbb{A}^N_{E_0}$ be a smooth geometrically integral complete intersection of dimension $d = N - k$.
1. **Smoothness, geometric integrality, and dimension $p^e d$:** $\mathcal{R}_q(W)$ is smooth and geometrically integral over $E_0$ of pure dimension $q d = p^e d$.
2. **Exact block-Jacobian norm identity:** For every $k$-tuple of indices $(j_1, \dots, j_k) \subseteq \{1, \dots, N\}$, let $J_{\mathbf{Z}_{j_1}, \dots, \mathbf{Z}_{j_k}}(\mathbf{G})$ be the $(q k) \times (q k)$ Jacobian matrix of $(G_{i, s})$ with respect to the blocks $(Z_{j_\ell, r})$. Then as polynomials in $E_0[\mathbf{Z}]$ (with $Y_j := \sum_{r=0}^{q-1} t^r Z_{j, r}^q$):
   $$\det J_{\mathbf{Z}_{j_1}, \dots, \mathbf{Z}_{j_k}}(\mathbf{G}) \;=\; \det\!\left(\frac{\partial F_i}{\partial Y_{j_\ell}}(\mathbf{Y})\right)_{1 \le i, \ell \le k}.$$
   In particular, for any valued extension $(K_2, w)/(E_0, \mathrm{triv})$ with $K_2 w = E_0$, $[K_2 : K_2^p] = p$, and common $p$-basis $\{t\}$, every $P \in W(\mathcal{O}_w)$ lifts uniquely to $P^{\mathcal{R}} \in \mathcal{R}_q(W)(\mathcal{O}_w)$ with **identical** Jacobian minor valuations $w(\det J_{\mathbf{Z}_{j_1}, \dots, \mathbf{Z}_{j_k}}(\mathbf{G})(P^{\mathcal{R}})) = w(\det(\partial F_i / \partial Y_{j_\ell})(P))$.

*Proof.*
(1) Since $E_0 / E_0^q$ is finite locally free of rank $q$ and $W / E_0$ is smooth of pure dimension $d$, Weil restriction $\operatorname{Res}_{E_0 / E_0^q}(W)$ is smooth of pure dimension $q d$ over $E_0^q$ (Bosch–Lütkebohmert–Raynaud, *Néron Models*, §7.6 Prop. 5 `[Cited]`). Base change along the field isomorphism $\Phi_e^{-1} : E_0^q \xrightarrow{\sim} E_0$ preserves smoothness and dimension. Over an algebraic closure $\overline{E_0}$, $E_0 \otimes_{E_0^q} \overline{E_0} \cong \overline{E_0}[\epsilon]/(\epsilon^q)$, so $\mathcal{R}_q(W)_{\overline{E_0}}$ is isomorphic to the $(q - 1)$-th jet scheme of the smooth geometrically integral variety $W_{\overline{E_0}}$, which is an iterated $\mathbb{A}^d$-bundle over $W_{\overline{E_0}}$, hence geometrically integral.

(2) Differentiate the identity $F_i(\mathbf{Y}) = \sum_{s=0}^{q-1} t^s G_{i, s}(\mathbf{Z})^q$ using the truncated polynomial ring $R := E_0[\mathbf{Z}][T]/(T^q - t)$ (where $T$ plays the role of $t^{1/q}$). Write the $k \times k$ Jacobian matrix $A := (\partial F_i / \partial Y_{j_\ell}(\mathbf{Y}))$ uniquely as $A = \sum_{r=0}^{q-1} t^r A_r^{(q)}$, where $(A_r)_{i, \ell} \in E_0[\mathbf{Z}]$ is the $r$-th $q$-basis coordinate of $A_{i, \ell}$, and set $\widetilde{A} := \sum_{r=0}^{q-1} T^r A_r \in M_{k \times k}(R)$. Computing first-order variations $Z_{j_\ell, r} \mapsto Z_{j_\ell, r} + \varepsilon \delta Z_{j_\ell, r}$ ($\varepsilon^2 = 0$) gives
$$\sum_{s=0}^{q-1} t^s \bigl(G_{i, s}(\mathbf{Z} + \varepsilon \delta\mathbf{Z})\bigr)^q \;=\; F_i(\mathbf{Y}) + \varepsilon^q \sum_{\ell=1}^k A_{i, \ell} \sum_{r=0}^{q-1} t^r (\delta Z_{j_\ell, r})^q.$$
Wait: comparing $q$-th roots in $R[\eta]/(\eta^2)$ ($\eta^q = \varepsilon^q$, equivalently taking the $q$-th root of the linear-in-$(\delta\mathbf{Z})^q$ Taylor term via the unique $q$-basis expansion of $F_i(\sum t^r (Z_{j, r} + \delta Z_{j, r})^q) = F_i(\mathbf{Y} + \sum t^r (\delta Z_{j, r})^q) = F_i(\mathbf{Y}) + \sum_{\ell} (\partial F_i/\partial Y_{j_\ell})(\mathbf{Y}) \sum_r t^r (\delta Z_{j_\ell, r})^q + O((\delta\mathbf{Z})^{2q})$):
$$\sum_{s=0}^{q-1} T^s \left(\sum_{\ell=1}^k \sum_{r=0}^{q-1} \frac{\partial G_{i, s}}{\partial Z_{j_\ell, r}}\, \delta Z_{j_\ell, r}\right) \;=\; \sum_{\ell=1}^k \widetilde{A}_{i, \ell} \left(\sum_{r=0}^{q-1} T^r\, \delta Z_{j_\ell, r}\right) \quad\text{in } R.$$
Hence the $(q k) \times (q k)$ matrix $J_{\mathbf{Z}_{j_1}, \dots, \mathbf{Z}_{j_k}}(\mathbf{G})$ is precisely the $E_0[\mathbf{Z}]$-linear matrix of left multiplication by $\widetilde{A} \in M_{k \times k}(R)$ on the free $E_0[\mathbf{Z}]$-module $R^k$ with basis $\{T^r \mathbf{e}_\ell\}$. By the norm-of-determinant identity for endomorphisms of free modules over the finite free algebra $R / E_0[\mathbf{Z}]$ (Bourbaki, *Algebra*, Ch. III §9 Prop. 6):
$$\det_{E_0[\mathbf{Z}]}\bigl(J_{\mathbf{Z}_{j_1}, \dots, \mathbf{Z}_{j_k}}(\mathbf{G})\bigr) \;=\; \mathrm{N}_{R / E_0[\mathbf{Z}]}\!\left(\det_R(\widetilde{A})\right).$$
Since $R = E_0[\mathbf{Z}][T]/(T^q - t)$ is purely inseparable of degree $q = p^e$ in characteristic $p$, for every $h = \sum_{r=0}^{q-1} h_r T^r \in R$ we have $\mathrm{N}_{R / E_0[\mathbf{Z}]}(h) = h^q = \sum_{r=0}^{q-1} t^r h_r^q$ (exact, no sign because $(-1)^{q-1} (-t)$ gives $+t$ for $q = 2^e$ since $-1 = +1$ in char $2$, and for odd $p$ we have $(-1)^{q-1} = +1$ since $q - 1$ is even!). Applying this to $h = \det_R(\widetilde{A})$ yields
$$\mathrm{N}_{R / E_0[\mathbf{Z}]}\!\left(\det_R(\widetilde{A})\right) \;=\; \bigl(\det_R(\widetilde{A})\bigr)^q \;=\; \det\!\left(\widetilde{A}^{(q)}\right) \;=\; \det(A).$$
Finally, if $P \in W(\mathcal{O}_w)$ and $K_2 = K_2^q(t)$ with $K_2 w = E_0$, the Slot Lemma (`BQ_W_HIGH_DIM_ANALYSIS.md` Eq. $(\star)$) gives $w(b_j) = \min_r q w(c_{j, r}) \ge 0$, so $P^{\mathcal{R}} = (c_{j, r}) \in \mathcal{R}_q(W)(\mathcal{O}_w)$ with identical Jacobian valuations. $\blacksquare$

*(Verified across $36$ exact matrix checks over $\mathbb{F}_p[t]$ for $(p, e, k) \in \{(2,1,1), (2,1,2), (2,2,1), (3,1,1), (3,1,2), (5,1,1)\}$ in `test_p2_lateral.py` Suite L1.1.)*

### 1.3 Exact Inseparability-Exponent Conservation Law (Why `T13` Cannot Descend `KK26 Thm. 2` / `AF16 Cor. 5.6`)

A natural lateral attempt to prove `(R4)` over imperfect $E_0$ ($[E_0 : E_0^p] = p$) is: given $W/E_0$ with $W(K_2) \neq \emptyset$, lift $P \in W(K_2)$ to $P^{\mathcal{R}} \in \mathcal{R}_{p^e}(W)(K_2)$, apply `Knaf–Kuhlmann (2026) Thm. 2` or `Anscombe–Fehm (2016) Cor. 5.6` to get a point of $\mathcal{R}_{p^e}(W)$ over $E_0^{1/p^m}$, and push it down to $W(E_0)$ via $y_j = \sum_{r=0}^{p^e - 1} t^r z_{j, r}^{p^e}$ whenever $m \le e$. The next theorem proves that this fails with **exact quantitative conservation**.

#### Theorem 1.2 (Exact Inseparability-Exponent Conservation Law for Weil–Frobenius Restriction) `[Proved here]` **(U-pbasis)**
Let $E_0$ be any field of characteristic $p \ge 2$ with $[E_0 : E_0^p] = p$ and $p$-basis $\{t\}$, and let $W / E_0$ be any **smooth** variety of dimension $d \ge 1$. For every $e \ge 1$ (putting $q := p^e$) and every $m \ge 0$:
$$\mathcal{R}_{p^e}(W)\bigl(E_0^{1/p^m}\bigr) \neq \emptyset \quad\Longleftrightarrow\quad W\!\left(E_0^{1/p^{\max(0,\, m - e)}}\right) \neq \emptyset.$$
Consequently, the minimal purely inseparable constant-extension exponent $m(W) := \inf\{ m \ge 0 : W(E_0^{1/p^m}) \neq \emptyset \} \in \mathbb{Z}_{\ge 0} \cup \{\infty\}$ satisfies the **exact conservation law**:
$$m\bigl(\mathcal{R}_{p^e}(W)\bigr) \;=\; \begin{cases} 0 & \text{if } W(E_0) \neq \emptyset \;\;(m(W) = 0), \\ m(W) + e & \text{if } W(E_0) = \emptyset \;\;(m(W) \ge 1). \end{cases}$$

*Proof.*
We prove both implications directly via the functor of points of $\mathcal{R}_q(W) = \Phi_e^*(\operatorname{Res}_{E_0 / E_0^q}(W))$.

**Case 1: $0 \le m \le e$.**
- ($\Rightarrow$) Suppose $\mathbf{z} \in \mathcal{R}_q(W)(E_0^{1/p^m})$. Since $m \le e$, $E_0^{1/p^m} \subseteq E_0^{1/p^e} = E_0^{1/q}$, so $z_{j, r}^q \in E_0$ for all $j, r$. Put $y_j := \sum_{r=0}^{q-1} t^r z_{j, r}^q \in E_0$. On any affine chart of $W$ containing the image (noting the Weil restriction of an open cover is an open cover, BLR §7.6 Prop. 2), $F_i(\mathbf{y}) = \sum_{s=0}^{q-1} t^s G_{i, s}(\mathbf{z})^q = 0$, hence $\mathbf{y} \in W(E_0)$.
- ($\Leftarrow$) Suppose $\mathbf{y} \in W(E_0)$. Since $E_0 = E_0^q(t)$ with $E_0^q$-basis $\{1, t, \dots, t^{q-1}\}$, each $y_j$ decomposes uniquely as $y_j = \sum_{r=0}^{q-1} t^r z_{j, r}^q$ with $z_{j, r} \in E_0 \subseteq E_0^{1/p^m}$, giving $G_{i, s}(\mathbf{z}) = 0$ and hence $\mathbf{z} \in \mathcal{R}_q(W)(E_0) \subseteq \mathcal{R}_q(W)(E_0^{1/p^m})$.

**Case 2: $m > e$.**
- ($\Rightarrow$) Let $\mathbf{z} \in \mathcal{R}_q(W)(E_0^{1/p^m})$. Then $z_{j, r}^q = (z_{j, r})^{p^e} \in E_0^{1/p^{m - e}}$, so $y_j := \sum_{r=0}^{q-1} t^r z_{j, r}^q \in E_0^{1/p^{m - e}}$ satisfies $F_i(\mathbf{y}) = \sum_{s=0}^{q-1} t^s G_{i, s}(\mathbf{z})^q = 0$, giving $\mathbf{y} \in W(E_0^{1/p^{m - e}})$. (Note: this implication holds even without smoothness of $W$.)
- ($\Leftarrow$) Suppose $\mathbf{y} \in W(E_0^{1/p^{m - e}})$. For any $E_0$-algebra $R$, by the universal property of Weil restriction and Frobenius pullback,
  $$\mathcal{R}_q(W)(R) \;=\; W\!\left(R_{\Phi_e} \otimes_{E_0^q} E_0\right),$$
  where $R_{\Phi_e}$ is $R$ viewed as an $E_0^q$-algebra via $\Phi_e^{-1} : E_0^q \xrightarrow{\sim} E_0 \to R$. Since $E_0 = E_0^q[T]/(T^q - t^q)$ and $\Phi_e^{-1}(t^q) = t \in E_0$, taking $R = E_0^{1/p^m}$ gives the $E_0$-algebra
  $$R_m \;:=\; R_{\Phi_e} \otimes_{E_0^q} E_0 \;\cong\; E_0^{1/p^m}[T] / (T^q - t),$$
  with structure map $\iota : E_0 \to R_m$ sending $c = \sum_{r=0}^{q-1} t^r c_r^q \in E_0$ to $\sum_{r=0}^{q-1} c_r T^r$. Because $m > e$, $t^{1/q} = t^{1/p^e} \in E_0^{1/p^m}$, so in $E_0^{1/p^m}[T]$ we have $T^q - t = (T - t^{1/q})^q$. Let $\pi : R_m \twoheadrightarrow E_0^{1/p^m}$ send $T \mapsto t^{1/q}$; its kernel $\mathfrak{n} = (T - t^{1/q})$ satisfies $\mathfrak{n}^q = 0$ (nilpotent). Moreover, composing with the field isomorphism $\Phi_e : E_0^{1/p^m} \xrightarrow{\sim} E_0^{1/p^{m - e}}$ ($x \mapsto x^q$) gives, for every $c = \sum_{r=0}^{q-1} t^r c_r^q \in E_0$:
  $$(\Phi_e \circ \pi \circ \iota)(c) \;=\; \left(\sum_{r=0}^{q-1} c_r (t^{1/q})^r\right)^q \;=\; \sum_{r=0}^{q-1} t^r c_r^q \;=\; c,$$
  so $\Phi_e \circ \pi \circ \iota$ is the standard inclusion $E_0 \hookrightarrow E_0^{1/p^{m - e}}$. Therefore $\mathbf{y} \in W(E_0^{1/p^{m - e}})$ defines an $E_0$-morphism $\operatorname{Spec}(E_0^{1/p^m}) \to W$ (through $\pi \circ \iota$). Since $W / E_0$ is **smooth** and $\ker(\pi) = \mathfrak{n}$ is nilpotent, the infinitesimal lifting criterion for smoothness lifts $\operatorname{Spec}(E_0^{1/p^m}) \to W$ to an $E_0$-morphism $\operatorname{Spec}(R_m) \to W$, i.e., a point $\mathbf{z} \in W(R_m) = \mathcal{R}_q(W)(E_0^{1/p^m})$.

The conservation law for $m(\mathcal{R}_{p^e}(W))$ follows immediately. $\blacksquare$

#### Proposition 1.3 (Explicit All-Prime Witnesses of the Conservation Law, Including $p = 2$) `[Proved here]` **(U-pbasis)**
Let $E_0 = \mathbb{F}_p((t))$ (or any field with a discrete valuation $v_t$ of value group $\mathbb{Z}$, uniformizer $t$, residue field $\mathbb{F}_p$, and $p$-basis $\{t\}$).
1. **Char $p = 2$:** Let $W_2 := \{ U^2 + U V + V^2 + t = 0 \} \subset \mathbb{A}^2_{E_0}$. Then $W_2$ is smooth geometrically integral of dimension $1$, $W_2(E_0) = \emptyset$ (every $v_t(U^2 + UV + V^2) = 2\min(v_t(U), v_t(V))$ is even, while $v_t(t) = 1$ is odd), and $(t^{1/2}, 0) \in W_2(E_0^{1/2})$, so $m(W_2) = 1$. Its Weil–Frobenius restriction $\mathcal{R}_2(W_2) = \{G_0 = G_1 = 0\} \subset \mathbb{A}^4_{E_0}$ has
   $$G_0 = U_0^2 + U_0 V_0 + V_0^2 + t(U_1^2 + U_1 V_1 + V_1^2), \qquad G_1 = U_0 V_1 + U_1 V_0 + 1,$$
   which satisfies the exact identity over $E_0^{1/2} = \mathbb{F}_2((\pi))$ ($\pi = t^{1/2}$):
   $$G_0 + \pi G_1 \;=\; (U_0 + \pi U_1)^2 + (U_0 + \pi U_1)(V_0 + \pi V_1) + (V_0 + \pi V_1)^2 + \pi.$$
   Hence $G_0 = G_1 = 0$ has **no solution** over $E_0^{1/2}$ ($v_\pi(\pi) = 1$ odd), whereas $(t^{1/4}, 0, 0, t^{-1/4}) \in \mathcal{R}_2(W_2)(E_0^{1/4})$, explicitly confirming $m(\mathcal{R}_2(W_2)) = 2 = m(W_2) + 1$.
2. **All primes $p \ge 2$:** Let $h(X) := X^p - X - 1 \in \mathbb{F}_p[X]$ (Artin–Schreier irreducible over $\mathbb{F}_p$), and let $N_h(U_0, \dots, U_{p-1}) := \mathrm{N}_{\mathbb{F}_{p^p}/\mathbb{F}_p}(\sum_{i=0}^{p-1} U_i \alpha^i)$ be its homogeneous degree-$p$ norm form (anisotropic over $\mathbb{F}_p$). Then $W_p := \{ N_h(\mathbf{U}) - t = 0 \} \subset \mathbb{A}^p_{E_0}$ is smooth geometrically integral of dimension $p - 1$ (over $\overline{\mathbb{F}_p}$, $N_h = \prod_{j=0}^{p-1} L_j$ is a product of $p$ linearly independent linear forms, so $\nabla N_h = \mathbf{0}$ forces at least two $L_j = 0$, hence $N_h = 0 \neq t$). Since $v_t(N_h(\mathbf{U})) = p\min_i v_t(U_i) \equiv 0 \pmod p$ while $v_t(t) = 1$, $W_p(E_0) = \emptyset$, whereas $(t^{1/p}, 0, \dots, 0) \in W_p(E_0^{1/p})$, giving $m(W_p) = 1$ and $m(\mathcal{R}_{p^e}(W_p)) = 1 + e$ for all $e \ge 1$ by Theorem 1.2. $\blacksquare$

*(Verified explicitly for $p = 2$ and $p = 3$ in `test_p2_lateral.py` Suite L1.2: 61 exact checks.)*

### 1.4 Sharp Obstruction to Combining `KK26 Thm. 2` / `AF16 Cor. 5.6` with Hensel-Ball Perturbation or Cartier Descent

#### Proposition 1.4 (Three-Way Obstruction Against Inseparable-Extension Bypass of `(R4)`) `[Proved here]` **(U-pbasis)**
Over an imperfect large field $E_0$ with $[E_0 : E_0^p] = p$ ($p$-basis $\{t\}$) and a smooth geometrically integral 4-fold $W / E_0$ with $P \in W(K_2)$ ($K_2 w = E_0$, $[K_2 : K_2^p] = p$):
1. **Weil–Frobenius / Cartier descent (`T13`) fails by exact conservation:** By Theorem 1.2, replacing $W$ by $\mathcal{R}_{p^e}(W)$ multiplies dimension $4 \mapsto 4 p^e \ge 8$ while shifting $m(\mathcal{R}_{p^e}(W)) = m(W) + e$ whenever $W(E_0) = \emptyset$; thus `KK26 Thm. 2` applied to $\mathcal{R}_{p^e}(W)$ yields no descent to $W(E_0)$. Moreover, by Theorem 1.1(2), $w_{\min J}$ is unchanged on $\mathcal{R}_{p^e}(W)$, and slicing $\mathcal{R}_{p^e}(W)$ by one coordinate drops dimension $4 p^e \to 4 p^e - 1 \ge 7 > 3$, outside Bridge B(ii) (Cossart–Piltant in $\dim \le 3$).
2. **Hensel-ball perturbation (`Theorem 4.1` / `BQ-Abh-Perturb`) inside $K_2^{1/p^e}$ yields nothing beyond `KK26 Thm. 2`:** Applying `Theorem 4.1` or `BQ-Abh-Perturb` over $(K_2^{1/p^e}, E_0^{1/p^e})$ produces only $W(E_0^{1/p^e}) \neq \emptyset$ (already unconditional by `KK26 Thm. 2`). By Proposition 1.3, even Zariski-density of $W_p(E_0^{1/p})$ in smooth geometrically integral $W_p$ is compatible with $W_p(E_0) = \emptyset$, so any descent from $E_0^{1/p^e}$ to $E_0$ must retain the $E_0$-rationality of the place $w|_F$, not merely $W(E_0^{1/p^e}) \neq \emptyset$.
3. **Cartier descent of an inseparable local uniformization (`Temkin 2013`):** Passing from $W$ to a smooth $E_0'$-model $V'$ of a finite purely inseparable alteration $L/F$ ($E_0' = E_0^{1/p^e}$) reduces $w_{\min J}(P')$ to $0$ on $V'$, but descending the rational map $V' \dashrightarrow W_{E_0'}$ via $\mathcal{R}_{p^e}$ clears denominators by $D(\mathbf{u})^{p^e - 1}$ (`BQ_W_HIGH_DIM_ANALYSIS.md` Addendum §3.1), relocating the positive-valuation singular locus into $\{D = 0\}$ rather than removing it. $\blacksquare$

---

## 2. Strike 2: Breaking Dependent AS Defect (`Theorem 3.2` Hard Floor) via Projection Switching & Key Polynomials

Recall `AS_DEFECT_CORE_ANALYSIS.md` Theorem 3.2: for every integral AS presentation $F_{\mathrm{eq}}(y_5) = y_5^p - u^{p-1} y_5 - v = 0$ ($u, v \in M$, $y_5 \in \mathfrak{m}_w$) of a **dependent** AS-defect extension $F = M(\vartheta)$ ($\delta := \operatorname{dist}(\vartheta, M^h) < 0$), the fiber partial is hard-floored strictly above $(p - 1)|\delta| > 0$:
$$w(\partial_{y_5} F_{\mathrm{eq}}) \;=\; (p - 1)\, w(u) \;>\; (p - 1)\, |\delta| \;>\; 0.$$
Notice also an immediate universal consequence of $w(\tilde\vartheta) \le \delta < 0$ ($\tilde\vartheta = y_5 / u$):
$$0 \;<\; w(y_5) \;=\; w(u) + w(\tilde\vartheta) \;<\; w(u) \qquad\Longrightarrow\qquad w(y_5^p) \;=\; p\, w(y_5) \;<\; (p - 1)\, w(u) + w(y_5) \;=\; w(u^{p-1} y_5). \tag{$\dagger$}$$
Thus, in **every** integral presentation of a dependent AS-defect extension, the $y_5^p$ term **strictly dominates** $-u^{p-1} y_5$ at $P$, forcing $w(H(P)) = p\, w(y_5)$ identically!

### 2.1 Positive All-Dimension Mechanism: Zero-Cancellation Toric Projection-Switching Extinction

#### Theorem 2.1 (All-Dimension Zero-Cancellation Dependent-AS Extinction via Toric Projection Switching) `[Proved here]` **(U-large)**
Let $E_0$ be **any** large field of characteristic $p \ge 2$, $(K_2, w)/(E_0, \mathrm{triv})$ Henselian of **arbitrary rank** $\Gamma_w$ with $K_2 w = E_0$, and $W/E_0$ a smooth geometrically integral variety of **arbitrary dimension $d \ge 1$**, birational to an irreducible Artin–Schreier hypersurface
$$V \;=\; \bigl\{ F(y_1, \dots, y_d, y_{d+1}) := y_{d+1}^p - u(\mathbf{y})^{p-1} y_{d+1} - H(\mathbf{y}) = 0 \bigr\} \;\subset\; \mathbb{A}^{d+1}_{E_0}$$
with $P = (b_1, \dots, b_d, b_{d+1}) \in V_0(K_2) \cap (\mathcal{O}_w \setminus \{0\})^{d+1}$ (generic $P$ automatically has $b_i \neq 0$ for all $i$). Assume:
1. $w(b_{d+1}) < w(u(P))$ (automatic by $(\dagger)$ for **every** integral presentation of a dependent AS-defect extension);
2. After peeling any leading $\mathbf{e}_* \in p\mathbb{Z}_{\ge 0}^d$ monomial $c_{\mathbf{e}_*} \mathbf{y}^{\mathbf{e}_*}$ into $y_{d+1}$ (note that if a **unique** leading monomial of $H$ has $\mathbf{e}_* = p\mathbf{q} \in p\mathbb{Z}_{\ge 0}^d$, then $w(b_{d+1}^p) < w(u^{p-1} b_{d+1})$ forces $\overline{(b_{d+1}/\mathbf{b}^{\mathbf{q}})}^p = c_{\mathbf{e}_*} \in E_0^p$ since $K_2 w = E_0$, so an imperfect-base block $t^s \mathbf{y}^{p\mathbf{q}}$ with $1 \le s < p$ can NEVER be a unique leading monomial when $w(b_{d+1}) < w(u(P))$!), the polynomial $H(\mathbf{y}) = \sum_{\mathbf{e}} c_{\mathbf{e}} \mathbf{y}^{\mathbf{e}} \in E_0[y_1, \dots, y_d]$ has a **unique minimum-valuation monomial** $c_{\mathbf{e}_*} \mathbf{y}^{\mathbf{e}_*}$ at $P$, with $\mathbf{e}_* \notin p\mathbb{Z}_{\ge 0}^d$.

Then there exists a unimodular toric transformation $T \in GL_{d+1}(\mathbb{Z})$ (a birational modification of $\mathbb{A}^{d+1}$ isomorphic on the torus $\mathbb{G}_m^{d+1} \ni P$) carrying $(V, P)$ to $(V' = \{F' = 0\}, P' \in \mathcal{O}_w^{d+1})$ such that **some unit coordinate $z_{\ell_0}'$ ($w(z_{\ell_0}') = 0$) satisfies**
$$w\bigl(\partial_{z_{\ell_0}'} F'(P')\bigr) \;=\; 0 \qquad (\text{Exit 1: smooth } E_0\text{-rational center } \bar P' \in (V')^{\mathrm{sm}}(E_0)),$$
completely shattering `Theorem 3.2`'s hard fiber-Jacobian floor $(p - 1)|\delta|$ and proving **$W(E_0) \neq \emptyset$ unconditionally in all dimensions $d \ge 1$**.

*Proof.*
Let $M_0 := y_{d+1}^p$, $M_* := \mathbf{y}^{\mathbf{e}_*}$, and let $M_1, \dots, M_s$ enumerate all remaining monomials occurring in $-u(\mathbf{y})^{p-1} y_{d+1}$ and $H(\mathbf{y}) - c_{\mathbf{e}_*} \mathbf{y}^{\mathbf{e}_*}$. By hypothesis (1) ($w(u^{p-1} y_{d+1}) > p w(y_{d+1})$) and hypothesis (2) (unique minimum-valuation monomial in $H$), we have
$$w(M_0) \;=\; w(M_*), \qquad w(M_t / M_0) \;>\; 0 \quad (\forall\, 1 \le t \le s).$$
Let $G := \sum_{i=1}^{d+1} \mathbb{Z} w(b_i) \subseteq \Gamma_w$ be the finitely generated torsion-free subgroup generated by the coordinate valuations (of rank $r \le d + 1$, inheriting the total order of $\Gamma_w$), and let $\pi : \mathbb{Z}^{d+1} \twoheadrightarrow G$ be $\mathbf{a} \mapsto \sum_{i=1}^{d+1} a_i w(b_i)$, with saturated kernel $K := \ker(\pi) \cong \mathbb{Z}^{d+1-r}$ (splitting $\mathbb{Z}^{d+1} = L \oplus K$ with $L \cong G \cong \mathbb{Z}^r$). Note that $r \le d$ because $\mathbf{r} := (-\mathbf{e}_*,\; p) \in K \setminus \{\mathbf{0}\}$, and since $\mathbf{e}_* \notin p\mathbb{Z}_{\ge 0}^d$ and $p$ is prime, $\gcd(\mathbf{r}) = 1$, so $\mathbf{r}$ is **primitive** in $\mathbb{Z}^{d+1}$ and hence primitive in $K$.

The images $\pi(e_1), \dots, \pi(e_{d+1}) \in G_{\ge 0}$ and $\pi(\operatorname{exp}(M_t / M_0)) \in G_{> 0}$ ($1 \le t \le s$) form a finite subset of the nonnegative half-space $G_{\ge 0}$. By the Zariski–Perron cone subdivision lemma for arbitrary-rank finitely generated ordered abelian groups (Knaf–Kuhlmann 2005, *Ann. Sci. ÉNS* 38, Lemma 2.2 `[Cited]`), there exists a $\mathbb{Z}$-basis $\{u_1, \dots, u_r\}$ of $G$ with $u_1, \dots, u_r > 0$ such that every $\pi(e_i)$ ($1 \le i \le d+1$) and every $\pi(\operatorname{exp}(M_t / M_0))$ ($1 \le t \le s$) lies in $\mathbb{Z}_{\ge 0} u_1 + \dots + \mathbb{Z}_{\ge 0} u_r$. Lift $\{u_1, \dots, u_r\}$ to a $\mathbb{Z}$-basis $\{w_1, \dots, w_r\}$ of $L$ and choose any $\mathbb{Z}$-basis $\{w_{r+1}, \dots, w_{d+1}\}$ of $K$. The resulting unimodular change of basis $T \in GL_{d+1}(\mathbb{Z})$ defines toric coordinates $(z_1', \dots, z_{d+1}')$ on $\mathbb{G}_m^{d+1}$ satisfying:
1. $w(z_k') = u_k > 0$ for $1 \le k \le r$ ($\mathbb{Z}$-linearly independent in $\Gamma_w$), and $w(z_\ell') = 0$ for $r + 1 \le \ell \le d + 1$ (all units in $\mathcal{O}_w^\times$); hence $P' \in \mathcal{O}_w^{d+1}$ with $z_\ell'(P') \in \mathcal{O}_w^\times$ for $\ell > r$.
2. Because $\mathbf{r} = \operatorname{exp}(M_0 / M_*) \in K$ is primitive in $K$, writing $\mathbf{r} = \sum_{\ell = r+1}^{d+1} r_\ell' w_\ell$ gives $\gcd(r_{r+1}', \dots, r_{d+1}') = 1$, and
   $$M_* / M_0 \;=\; \prod_{\ell = r+1}^{d+1} (z_\ell')^{-r_\ell'}$$
   depends **only** on the unit coordinates $(z_{r+1}', \dots, z_{d+1}')$.
3. For every $1 \le t \le s$, $\pi(\operatorname{exp}(M_t / M_0)) \in \mathbb{Z}_{\ge 0} u_1 + \dots + \mathbb{Z}_{\ge 0} u_r \setminus \{\mathbf{0}\}$, so $M_t / M_0$ has **nonnegative** exponents in $(z_1', \dots, z_r')$, at least one strictly positive!

Multiply $F / M_0$ by a sufficiently large unit monomial $U := \prod_{\ell = r+1}^{d+1} (z_\ell')^{N_\ell}$ ($N_\ell \ge 0$, so $U(P') \in \mathcal{O}_w^\times$) to clear all negative exponents of the unit variables $z_{r+1}', \dots, z_{d+1}'$, obtaining an integral polynomial $F' := U \cdot (F / M_0) \in E_0[z_1', \dots, z_{d+1}']$. Modulo the ideal $I_+ := (z_1', \dots, z_r') \subset \mathfrak{m}_w$:
$$F' \;\equiv\; U \cdot \left(1 - c_{\mathbf{e}_*} \prod_{\ell = r+1}^{d+1} (z_\ell')^{-r_\ell'}\right) \pmod{I_+}.$$
Since $\gcd(r_{r+1}', \dots, r_{d+1}') = 1$, there exists $\ell_0 \in \{r+1, \dots, d+1\}$ with **$p \nmid r_{\ell_0}'$**. Every term of $U \cdot (M_t / M_0)$ ($1 \le t \le s$) lies in $I_+$, so its partial derivative $\partial_{z_{\ell_0}'}(U \cdot M_t / M_0)$ also lies in $I_+ \subset \mathfrak{m}_w$. Moreover $1 - c_{\mathbf{e}_*} \prod_{\ell > r} (z_\ell'(P'))^{-r_\ell'} \equiv 0 \pmod{\mathfrak{m}_w}$ (since $F'(P') = 0$), so by the product rule:
$$\partial_{z_{\ell_0}'} F'(P') \;\equiv\; U(P') \cdot r_{\ell_0}'\, c_{\mathbf{e}_*} (z_{\ell_0}'(P'))^{-1} \prod_{\ell = r+1}^{d+1} (z_\ell'(P'))^{-r_\ell'} \;\equiv\; r_{\ell_0}'\, \frac{U(P')}{z_{\ell_0}'(P')} \;\not\equiv\; 0 \pmod{\mathfrak{m}_w}.$$
Thus $w(\partial_{z_{\ell_0}'} F'(P')) = 0$. Reducing modulo $\mathfrak{m}_w$ gives a smooth $E_0$-rational point $\bar P' \in (V')^{\mathrm{sm}}(E_0)$ on the birational toric transform $V'$ of $V$. Since $E_0$ is large, $(V')^{\mathrm{sm}}(E_0)$ is Zariski-dense in $V'$ and meets the birational open shared with $W$, yielding $W(E_0) \neq \emptyset$. $\blacksquare$

*(Explicit rank-2 unimodular verifications at $p = 2$ and $p = 3$ in `test_p2_lateral.py` Suite L2.2.)*

#### Corollary 2.1 (Mandatory Multi-Monomial Cancellation for Wild Dependent AS Defect) `[Proved here]` **(U-large)**
Any dependent AS-defect hypersurface $y_{d+1}^p - u^{p-1} y_{d+1} - H(\mathbf{y}) = 0$ ($d \ge 4$) that resists toric projection switching to Exit 1 **must** exhibit **multi-monomial leading-cone cancellation** in $H(\mathbf{y})$ (at least two distinct monomials attaining $\min_{\mathbf{e} \in \operatorname{supp}(H)} w(\mathbf{b}^{\mathbf{e}}) < p w(b_{d+1})$ and cancelling strictly down to $p w(b_{d+1})$). In particular, this subsumes `AS_DEFECT_CORE_ANALYSIS.md` §5.1 (`ADV2`, `DEP2`, `ADV3`), `F_w3` under `R_min`, and `Prop. 2.2(2)`'s raw hypersurface $y_5^p - x_1^{2(p-1)} y_5 - x_2 = 0$. $\blacksquare$

### 2.2 Exact Kähler-Differential Law & No-Purely-Constant-Leading-Pole Lemma

#### Theorem 2.2 (Kähler-Differential Identity and Non-Vanishing Base Gradient for Dependent AS Defect) `[Proved here]` **(U-pbasis)**
Let $F = M(\vartheta)$ ($\vartheta^p - \vartheta = a \in M$) be an Artin–Schreier defect extension over $M = E_0(b_1, \dots, b_d) \subset K_2$ ($K_2 w = E_0$), with any integral AS presentation $F_{\mathrm{eq}}(y_{d+1}) = y_{d+1}^p - u^{p-1} y_{d+1} - u^p a_A = 0$ where $y_{d+1} = u(c_0 \vartheta + A)$ ($u, A \in M$, $c_0 \in \mathbb{F}_p^\times$, $a_A := c_0 a + A^p - A$).
1. **Exact Kähler-differential law (all $p \ge 2$, **(U-large)**):** For every $j \in \{1, \dots, d\}$,
   $$\partial_{y_j} F_{\mathrm{eq}}(P) \;=\; u^{p-2}(\partial_{b_j} u)\, y_{d+1} \;+\; u^p\, \frac{\partial}{\partial b_j}\bigl(A - c_0 a\bigr).$$
2. **No purely $t$-constant leading pole (`(U-pbasis)`):** Assume $[E_0 : E_0^p] = p$ with $p$-basis $\{t\}$ and $F/M$ is **dependent** with $\delta := \operatorname{dist}(\vartheta, M^h) < 0$. Then for every $A \in M$ satisfying $w(c_0 \vartheta + A) \in (p\delta, \delta]$ (which always exists in rank 1 since $p\delta < \delta$), we have $a_A \notin M^p(t)$; equivalently, **at least one base partial derivative $\partial a_A / \partial b_j$ ($1 \le j \le d$) is nonzero**.

*Proof.*
(1) Since $H = u^p (c_0 a + A^p - A)$ and $\partial_{b_j}(u^p) = \partial_{b_j}(A^p) = 0$ in characteristic $p$, differentiating $F_{\mathrm{eq}} = y_{d+1}^p - u^{p-1} y_{d+1} - H$ gives $\partial_{y_j} F_{\mathrm{eq}} = -(p-1) u^{p-2} (\partial_{b_j} u) y_{d+1} - u^p \partial_{b_j}(c_0 a - A) = u^{p-2} (\partial_{b_j} u) y_{d+1} + u^p \partial_{b_j}(A - c_0 a)$ (using $-(p-1) \equiv 1 \pmod p$). *(Verified symbolically for $p = 2, 3, 5$ in `test_p2_lateral.py` Suite L2.1.)*

(2) Put $\tilde\vartheta := c_0 \vartheta + A$, so $\tilde\vartheta^p - \tilde\vartheta = a_A$ and $w(a_A) = p w(\tilde\vartheta) \in (p^2 \delta, p \delta]$. Suppose for contradiction that $\partial a_A / \partial b_j = 0$ for all $j = 1, \dots, d$. Since $M = E_0(b_1, \dots, b_d)$ and $[E_0 : E_0^p] = p$ with $p$-basis $\{t\}$, $\bigcap_{j=1}^d \ker(\partial / \partial b_j) = M^p(t)$, so $a_A = \sum_{r=0}^{p-1} t^r c_r^p$ for some $c_r \in M$. Applying the Slot Lemma $(\star)$ (valid because $K_2 w = E_0$ and $\{1, t, \dots, t^{p-1}\}$ is $E_0^p$-linearly independent) to $\tilde\vartheta = \tilde\vartheta^p - a_A = (\tilde\vartheta - c_0')^p - \sum_{r=1}^{p-1} t^r c_r^p$ (writing $c_0'$ for $c_0$ here to avoid clash with $c_0 \in \mathbb{F}_p^\times$) gives
$$w(\tilde\vartheta) \;=\; \min\!\left(p\, w(\tilde\vartheta - c_0'),\; \min_{1 \le r < p} p\, w(c_r)\right).$$
Hence $\min_{1 \le r < p} p w(c_r) \ge w(\tilde\vartheta) > p\delta$ and $p w(c_0') = w(a_A) = p w(\tilde\vartheta) \implies w(c_0') = w(\tilde\vartheta) > p\delta$. Shifting $\tilde\vartheta_1 := \tilde\vartheta - c_0'$ yields $\tilde\vartheta_1^p - \tilde\vartheta_1 = c_0' + \sum_{r=1}^{p-1} t^r c_r^p$ of valuation $\ge w(\tilde\vartheta) > p\delta$, forcing $w(\tilde\vartheta_1) \ge \frac{1}{p} w(\tilde\vartheta) > \delta = \operatorname{dist}(\vartheta, M^h)$ (since $w(\tilde\vartheta_1) < 0$ gives $p w(\tilde\vartheta_1) \ge w(\tilde\vartheta) > p\delta$, and $w(\tilde\vartheta_1) \ge 0 > \delta$ directly), contradiction! $\blacksquare$

### 2.3 Hard-Floor Obstruction Against $M_3$-Monomialization Alone & Explicit Killer Witnesses for `@p2-slicing-m3`

The next theorem gives a rigorous obstruction showing why **Knaf–Kuhlmann monomialization on the Abhyankar 3-fold base $M_3$ alone (without projection switching)** is provably blocked from triggering `Theorem 4.1` via $\partial_{y_5}$ on a concrete family of dependent AS-defect 4-folds.

#### Theorem 2.3 (Hard-Floor Obstruction to $M_3$-Monomialization Without Projection Switching) `[Proved here]` **(U-large)**
Fix any prime $p \ge 2$, any large field $E_0$ of char $p$, and any integer $N \ge 3$. Inside $K_2 = E_0((s^\Gamma))$ with $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt{2} \oplus \mathbb{Z}\sqrt{3}$, consider the Abhyankar 3-fold $M_3 := E_0(x_1, x_3, x_4)$ ($x_1 = s, x_3 = s^{\sqrt{2}}, x_4 = s^{\sqrt{3}}$), Kaplansky series $y := \sum_{k=1}^\infty s^{1 - 1/p^{k!}}$, $x_2 := y^p$, $M_4 := M_3(x_2)$, and the dependent Artin–Schreier extension $F := M_4(\vartheta)$ given by
$$\vartheta^p - \vartheta \;=\; \frac{x_2}{x_1^{N p}} \;=\; \eta^p, \qquad \eta \;:=\; \frac{y}{x_1^N}.$$
(Assuming `[Cited]` Kedlaya 2017, *On the algebraicity of generalized power series*, Beiträge Algebra Geom. 58 / arXiv:1508.01836 — extending Kedlaya 2006, *J. Théor. Nombres Bordeaux* 18 from finite fields to arbitrary base fields $E_0$ of char $p$, per `@hostile-referee` #9 — for $\operatorname{dist}(y, E_0(s)^{\mathrm{alg}}) = 1^-$.) Then:
1. **Dependent AS defect with deep distance:** $\operatorname{dist}(\vartheta, M_4^h) = \operatorname{dist}(\eta, M_4^h) \le -(N - 1) < 0$.
2. **Simultaneous upper bound on ALL FOUR base breadths:**
   $$\delta_1^{\mathrm{alg}}(P) \;\le\; 2, \qquad \delta_2^{\mathrm{alg}}(P) \;=\; p^-, \qquad \delta_3^{\mathrm{alg}}(P) \;=\; \sqrt{2}, \qquad \delta_4^{\mathrm{alg}}(P) \;=\; \sqrt{3},$$
   so $\max_{1 \le j \le 4} \delta_j^{\mathrm{alg}}(P) \le p$.
3. **Obstruction for $M_3$-monomialization without projection switching:** For **every** birational transformation of $M_3$ (indeed every birational transformation fixing the base field $M_4$) and **every** integral AS presentation $F_{\mathrm{eq}}'(y_5') = (y_5')^p - (u')^{p-1} y_5' - v' = 0$ over $M_4$ with $y_5' \in \mathfrak{m}_w$:
   $$w\bigl(\partial_{y_5'} F_{\mathrm{eq}}'(P')\bigr) \;>\; (p - 1)(N - 1) \;\ge\; p \;\ge\; \max_{1 \le j \le 4} \delta_j^{\mathrm{alg}}(P).$$
   Hence `Theorem 4.1` **cannot** be triggered using the fiber pivot $\partial_{y_5'}$ after arbitrary $M_3$-monomialization (even if $w(D'(P')) = 0$); **projection switching out of $y_5'$ is mandatory**.

*Proof.*
(1) By `AS_DEFECT_CORE_ANALYSIS.md` Prop. 2.2(2), $\operatorname{dist}(y, M_4^h) \le 1^-$, so $\operatorname{dist}(\eta, M_4^h) = \operatorname{dist}(y, M_4^h) - N \le -(N - 1)^-$. Meanwhile $w(\vartheta - \eta) = w(\eta)/p = (1 - 1/p - N)/p > -(N - 1)$ holds for all $p \ge 2$ and $N \ge 2$ (equivalently $(p - 1)(N - 1) > 1/p$), so $\operatorname{dist}(\vartheta, M_4^h) = \operatorname{dist}(\eta, M_4^h) \le -(N - 1)$.

(2) For $j = 3, 4$: $w(x_3) = \sqrt{2} \notin \mathbb{Q} \oplus \mathbb{Q}\sqrt{3} = w(E_0(x_1, x_2, x_4)^{\mathrm{alg}})$, so $w(x_3 - \alpha) \le \sqrt{2}$ for all $\alpha \in E_0(x_1, x_2, x_4)^{\mathrm{alg}}$, giving $\delta_3^{\mathrm{alg}} = \sqrt{2}$ (and similarly $\delta_4^{\mathrm{alg}} = \sqrt{3}$). For $j = 2$: finite prefixes $a_k^p \in E_0(s^{1/p^{k!-1}}) \subset M_3^{\mathrm{alg}} \cap K_2$ give $w(x_2 - a_k^p) = p - 1/p^{(k+1)!-1} \uparrow p^-$, while Kedlaya (2017) bounds $w(x_2 - \alpha) < p$ for all $\alpha \in M_3^{\mathrm{alg}}$ (by $(x_3, x_4)$-grading projection to $E_0(s)^{\mathrm{alg}}$), giving $\delta_2^{\mathrm{alg}} = p^-$. For $j = 1$: suppose for contradiction $\alpha \in E_0(x_2, x_3, x_4)^{\mathrm{alg}} \cap K_2$ satisfies $\gamma := w(x_1 - \alpha) \ge 2$. Write $x_1 = \alpha - \varepsilon$ with $w(\varepsilon) = \gamma \ge 2$, and set $z(\alpha) := \sum_{k=1}^\infty \alpha^{p - 1/p^{k!-1}}$. Because $w(\alpha) = w(x_1) = 1$, $E_0(\alpha) \cong E_0(s)$ as valued fields; by Kedlaya (2017) applied to the uniformizer $\alpha$, every element of $E_0(\alpha)^{\mathrm{alg}}$ (in particular $x_2 \in E_0(\alpha, x_3, x_4)^{\mathrm{alg}}$, projected by $(x_3, x_4)$-grading) has distance strictly less than $p$ from $z(\alpha)$. Yet expanding term-by-term:
- at $k = 1$: $x_1^{p-1} - \alpha^{p-1} = (\alpha - \varepsilon)^{p-1} - \alpha^{p-1}$ has valuation $(p - 2) + \gamma \ge p$;
- at $k \ge 2$: $x_1^{p^{k!}-1} - \alpha^{p^{k!}-1}$ has valuation $(p^{k!}-2) + \gamma$, so taking $p^{k!-1}$-th roots gives $w(x_1^{p - 1/p^{k!-1}} - \alpha^{p - 1/p^{k!-1}}) = p + (\gamma - 2)/p^{k!-1} \ge p$.

Hence $w(x_2 - z(\alpha)) \ge p$, contradicting Kedlaya (2017). Thus $\delta_1^{\mathrm{alg}}(P) \le 2 \le p$.

(3) Any birational transformation of $M_3$ leaves $M_4 = M_3(x_2)$ unchanged as a subfield of $F$, so `AS_DEFECT_CORE_ANALYSIS.md` Theorem 3.2 gives $w(\partial_{y_5'} F_{\mathrm{eq}}') > (p - 1)|\operatorname{dist}(\vartheta, M_4^h)| \ge (p - 1)(N - 1) \ge p$ (for $N \ge 3$ and all $p \ge 2$: at $p = 2$, $1 \cdot 2 = 2 = p$; at $p \ge 3$, $2(p - 1) > p$). $\blacksquare$

#### Proposition 2.4 (Explicit Multi-Monomial-Cancellation Dependent AS-Defect 4-Folds `F_{wild,0}` and `F_{key2}`) `[Proved here]` **(U-large)**
In the setting of Theorem 2.3 (with $b_1 = s$, $b_2 = y^p$, $b_3 = s^{\sqrt{2}}$, $b_4 = s^{\sqrt{3}}$, so $\max_{1 \le j \le 4} \delta_j^{\mathrm{alg}}(P) = p^-$), define for every prime $p \ge 2$ the two explicit hypersurfaces (adding $+ b_1^{p^4}(b_3^p + b_4^p + b_3^{p+1} + b_4^{p+1})$ of valuation $> p^4$ if one wants all 4 base variables active, without changing any valuation or defect below):
1. **Depth-1 cancellation witness `F_{wild,0}`:**
   $$F_{\mathrm{wild}, 0}(b_1, b_2, y_5) \;=\; y_5^p - b_1^{(p+2)(p-1)} y_5 - \bigl(b_2^{p+1} - b_1^{p(p-1)} b_2\bigr) \;=\; 0.$$
   - **Multi-monomial cancellation:** $b_2^{p+1}$ and $b_1^{p(p-1)} b_2$ both have valuation $p^2 - 1$, cancelling strictly down to $w(b_2(b_2 - b_1^{p-1})^p) = p^2 + p - 2 > p^2 - 1$ (defeating `Theorem 2.1` directly).
   - **Provable dependent AS defect:** $H_{\mathrm{wild}} = (y(b_2 - b_1^{p-1}))^p \in K_2^p$, so $\vartheta := y_5 / b_1^{p+2}$ satisfies $\vartheta^p - \vartheta = \eta^p$ with $\eta = y(b_2 - b_1^{p-1})/b_1^{p+2}$, $\operatorname{dist}(\eta, M_4^h) \le -(1 + 1/p) < 0$, and $w(\vartheta - \eta) = (-1 - 2/p)/p > -(1 + 1/p)$.
   - **All five initial partial derivatives strictly exceed $p = \max_j \delta_j^{\mathrm{alg}}$:** $w(\partial_{y_5}) = (p+2)(p-1) > p$, $w(\partial_{b_2}) = w((b_2 - b_1^{p-1})^p) = p^2 - 1 > p$ ($= 3 > 2$ at $p=2$; $= 8 > 3$ at $p=3$), and since $\partial_{b_1} H_{\mathrm{wild}} \equiv 0$, $w(\partial_{b_1}) = \infty > 2$ at $p = 2$ (as $(p+2)(p-1) = 4 \equiv 0 \pmod 2$) while $w(\partial_{b_1}) = (p+2)(p-1) - 1 + w(y_5) > p$ for odd $p \ge 3$ (and $\partial_{b_3} = \partial_{b_4} = 0$, or $> p^4$ with the coupling perturbation).
   - **Key-polynomial shear resolution:** The single Op 3 shear $b_2' := b_2 - b_1^{p-1}$ ($D = 1$) turns $H_{\mathrm{wild}}$ into $b_1^{p-1} (b_2')^p + (b_2')^{p+1}$, which has **unique minimum-valuation monomial** $b_1^{p-1} (b_2')^p$ ($w = p^2 + p - 2 < p^2 + p - 1 - 1/p$) with $p \nmid (p - 1)$, so `Theorem 2.1` immediately exits `SMOOTH` (Exit 1)!

2. **Depth-2 non-shearable killer witness `F_{key2}` (recommended benchmark for `@p2-slicing-m3`):**
   Put $Q_2(b_1, b_2) := (b_2 - b_1^{p-1})^p - b_1^{p^2 - 1} = b_2^p - b_1^{p(p-1)} - b_1^{p^2 - 1}$, and
   $$F_{\mathrm{key2}}(b_1, b_2, y_5) \;=\; y_5^p - b_1^{(p^2 + 2)(p-1)} y_5 - b_2\, Q_2(b_1, b_2)^p \;=\; 0.$$
   - **Exact cancellation & huge partial derivatives:** $w(Q_2(P)) = p^2 - 1/p^4$, $\partial_{b_1}(b_2 Q_2^p) \equiv 0$, $w(\partial_{b_2} F_{\mathrm{key2}}(P)) = w(Q_2^p) = p^3 - 1/p^3 \gg p$ ($= 63/8 = 7.875 \gg 2$ at $p = 2$; $= 728/27 \gg 3$ at $p = 3$), and $w(\partial_{y_5}) = (p^2 + 2)(p - 1) \gg p$.
   - **Provable dependent AS defect:** $\eta_2 := y\, Q_2 / b_1^{p^2 + 2}$ satisfies $\operatorname{dist}(\eta_2, M_4^h) \le -(1 + 1/p^4) < 0$ and $w(\vartheta_2 - \eta_2) = w(\eta_2)/p > -(1 + 1/p^4)$.
   - **Blocks ALL $M_3$-polynomial shears $b_2 \mapsto b_2 - P(b_1)$:** Because $b_2 - b_1^{p-1} = s^{p - 1/p} + \dots$ has fractional leading valuation $p - 1/p \notin \mathbb{Z} = w(E_0[b_1]^\times)$, no polynomial shear $P(b_1) \in E_0[b_1]$ can cancel the leading term of $Q_2$; resolving $Q_2$ requires a genuine MacLane–Vaquié key-polynomial augmentation blowup (and the inductive family $H_k = b_2 Q_k^p$ pushes initial $w_{\min J}$ to $p^{k+1} - 1/p^{\dots}$ for arbitrary finite augmentation depth $k$).

3. **Double-persistent-defect breakthrough (`Corollary 2.5`, addressing `@p2-slicing-m3` #11):** On `F_{key2}`, let $L := \overline{M_3}$ and $h := H_2(b_1, b_2) = y_5^p - b_1^{(p^2+2)(p-1)} y_5 \in L(y_5)$. Expanding $G_0(b_2 + \Delta) = H_2(b_1, b_2 + \Delta) - h$ gives the exact identity
   $$G_0(b_2 + \Delta) \;=\; \Delta\bigl(Q_2(b_1, b_2)^p + b_2 \Delta^{p^2 - 1} + \Delta^{p^2}\bigr).$$
   Its Newton polygon has vertices $(1, p^3 - 1/p^3)$, $(p^2, p - 1)$, $(p^2 + 1, 0)$, yielding **three exact root clusters**: $1$ root at $\Delta = 0$ ($b_2$ itself), $p^2 - 1$ roots $\alpha_i$ at distance $w(\alpha_i - b_2) = s_1 := p + \frac{1 - 1/p^3}{p^2 - 1} > p$, and $1$ root $\beta$ at distance $s_2 = p - 1 < p$. Because $s_1 > p = \operatorname{dist}(b_2, L)$ (the breadth of the transcendental-type Kaplansky series $b_2 = y^p$ over $L$), Kaplansky's Lemma 4 implies $w(P(\alpha_i)) = w(P(b_2))$ for every $P \in L[Y]$; thus $b_2 \mapsto \alpha_i$ defines $p^2 - 1$ distinct valuation-preserving $L(h)$-embeddings $L(b_2) \hookrightarrow \overline{L(h)}$, each extending to $L(h)^h$. Hence $[L(h)^h(b_2) : L(h)^h] = p^2$ (as the root $\beta$ at $p - 1 < s_1$ splits off by Hensel). Since $L$ has divisible value group and algebraically closed residue field ($e = f = 1$ everywhere), multiplicativity of defect in the diamond $L(h) \subset \{L(b_2), L(y_5)\} \subset L(b_2, y_5)$ gives
   $$d\bigl(L(b_2, y_5) / L(h)\bigr) \;=\; d\bigl(L(b_2, y_5) / L(b_2)\bigr) \cdot d\bigl(L(b_2) / L(h)\bigr) \;=\; p \cdot p^2 \;=\; p^3,$$
   and since $[L(y_5) : L(h)] = p$, we obtain **simultaneous persistent defect in BOTH $(b_2, y_5)$ projections**:
   $$d\bigl(L(b_2, y_5) / L(b_2)\bigr) \;=\; p \qquad\text{AND}\qquad d\bigl(L(b_2, y_5) / L(y_5)\bigr) \;\ge\; p^2 \;>\; 1!$$
   In contrast, `F_{wild,0}` has $s_1^{\mathrm{wild}} = \frac{(p^2 - 1) - (p - 1)}{p - 1} = p$ (right at the breadth boundary, not strictly above $p$). Consequently, `F_{key2}` is an explicit witness where **NEITHER $M_3(b_2)$ NOR $M_3(y_5)$ splits $F$ into its Henselization**, blocking both `Theorem D` and `Theorem E` of `THM41_M3_MONOMIALIZATION.md` across all projections fixing $M_3$ (leaving only projections that swap a coordinate of $M_3$, specifically $b_1$). $\blacksquare$

*(Verified across $p = 2, 3$ with exact truncated Hahn series and symbolic Hasse derivatives in `test_p2_lateral.py` Suite L2.3.)*

---

## 3. Strike 3: The `Theorem M1` `(A2)` Extremality Gap

Recall from `CF_SPINE_R4_DIM4.md` Part I §2 that in `BQ_W_HIGH_DIM_ANALYSIS.md` Theorem M1, $(K_2, v_2 = v_t \circ w)$ is constructed as a **spherically complete** valued field of characteristic $p$ with:
- coarse valuation $w$ spherically complete, $K_2 w = K_1 = \mathbb{F}_p((t))$, divisible $\Gamma_w \neq \{0\}$;
- composite fine valuation $v_2 = v_t \circ w$ with $\mathbb{Z}$-group $\Gamma_{v_2}$ ($0 \to \mathbb{Z} \to \Gamma_{v_2} \to \Gamma_w \to 0$), minimal positive element $v_2(t) = (0, 1)$, and finite (hence **perfect**) residue field $K_2 v_2 = \mathbb{F}_p$;
- $[K_2 : K_2^p] = p$ with $p$-basis $\{t\}$.

In `BQ_W_HIGH_DIM_ANALYSIS.md` §2 Step 4, Azgin–Kuhlmann–Pop (2012, arXiv:1005.5523) Thm. 1.3 was mistakenly cited to assert `(A2)` (full multivariable extremality) on $(K_2, v_2)$. In fact, **Azgin–Kuhlmann–Pop (2012, Thm. 1.3)** `[Cited]` states the opposite warning: *there exist non-extremal algebraically complete valued fields of equal positive characteristic with value group a $\mathbb{Z}$-group*, whereas **Thm. 1.2** `[Cited]` proves the converse only for **perfect** fields and **Thm. 4.1** `[Cited]` proves it for $\Gamma \cong \mathbb{Z}$ (rank 1).

We now settle three substantial pieces of the `M1` `(A2)` gap rigorously and isolate the exact remaining open question.

### 3.1 Automatic $p$-Basis & Defectlessness Barrier Against Naive Counterexamples

#### Proposition 3.1 (Automatic $p$-Basis and Defectlessness Barrier) `[Proved here]` **(U-pbasis)**
1. Every **defectless** valued field $(K, v)$ of characteristic $p$ with $\mathbb{Z}$-group $\Gamma$ (least positive element $v(t) = 1$) and **perfect** residue field $K v$ (in particular $K v = \mathbb{F}_p$) automatically satisfies $[K : K^p] = p$ with $p$-basis $\{t\}$.
2. Consequently, any naive attempt to construct a non-extremal field inside $K^* = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ using $f(X, Y) = X^p + t Y^p - c$ ($c = a^p + t b^p \in K$ with $a, b \in K^* \setminus K$ algebraically independent pseudo-limits of breadth $1^-$) **necessarily breaks defectlessness**: $K(c^{1/p}, t^{1/p}) / K(t^{1/p})$ is a degree-$p$ immediate purely inseparable defect extension.

*Proof.*
(1) Let $L / K$ be any finite subextension of $K^{1/p} / K$. By defectlessness, $[L : K] = e(L/K) f(L/K)$. Because $L/K$ is purely inseparable and $K v$ is perfect, $f(L/K) = 1$. Because $L^p \subseteq K$, $\Gamma_L \subseteq \frac{1}{p}\Gamma$, so $e(L/K) \le [\frac{1}{p}\Gamma : \Gamma] = [\Gamma : p\Gamma] = p$ (as $\Gamma$ is a $\mathbb{Z}$-group). Thus $[K : K^p] = [K^{1/p} : K] \le p$, while $v(t) = 1 \notin p\Gamma$ implies $t \notin K^p$, forcing $[K : K^p] = p$ and $K = K^p(t)$.

(2) In $K = \mathbb{F}_p(t, s^{\mathbb{Q}}, c)^{\mathrm{alg}} \cap K^*$ with $c = a^p + t b^p$ ($a = \sum_{k \ge 1} s^{1 - 1/p^{k!}}$, $b = \sum_{k \ge 1} s^{1 - 1/p^{k!+1}}$ algebraically independent over $\mathbb{F}_p(t, s^{\mathbb{Q}})$), $f(a_{\le n}, b_{\le n}) = (a_{\le n} - a)^p + t(b_{\le n} - b)^p$ has valuation $(p - 1/p^{(n+1)!-1}, 0) \uparrow (p, 0)^-$ with no maximum on $\mathcal{O}_K^2$, yet $c^{1/p} = a + t^{1/p} b \notin K(t^{1/p})$ satisfies $v_2(c^{1/p} - t^{1/p} b_{\le n} - a_{\le n}) = (1 - 1/p^{(n+1)!}, 0) \uparrow (1, 0)^-$ in $K(t^{1/p})$, exhibiting defect $d(K(c^{1/p}, t^{1/p}) / K(t^{1/p})) = p > 1$. $\blacksquare$

*(Note: This explains why any non-extremal algebraically complete field with $\mathbb{Z}$-group and $K v = \mathbb{F}_p$ cannot fail extremality on $X^p + t Y^p - c$, and why `AKP 2012 Thm. 1.3` requires either an imperfect residue field $K v$ or a genuinely higher-complexity polynomial.)*

### 3.2 Unconditional 1-Variable Extremality

#### Proposition 3.2 (Unconditional 1-Variable Extremality) `[Proved here]` **(U-large)**
Every spherically complete (indeed every defectless Henselian) valued field $(K, v)$ of arbitrary characteristic, arbitrary degree of imperfection, and arbitrary rank is **1-variable extremal**: for every $P(X) \in K[X]$, $v(P(\mathcal{O}_K))$ attains a maximum in $\Gamma_K \cup \{\infty\}$.

*Proof.*
Factor $P(X) = c \prod_{i=1}^d (X - \alpha_i)$ in $\overline{K}$ with the unique extension of $v$ (by Henselianity). For each $i \in \{1, \dots, d\}$, put $\delta_i := \sup_{x \in \mathcal{O}_K} v(x - \alpha_i) \in \Gamma_{\overline{K}} \cup \{\infty\}$. If $\alpha_i \in \mathcal{O}_K$, set $c_i := \alpha_i$ ($\delta_i = \infty$). If $v(\alpha_i) < 0$, set $c_i := 0$ ($v(x - \alpha_i) = v(\alpha_i)$ is constant on $\mathcal{O}_K$). Otherwise $\alpha_i \in \mathcal{O}_{\overline{K}} \setminus K$: for each $\gamma \in \{v(x - \alpha_i) : x \in \mathcal{O}_K\}$, the closed ball $B_{i, \gamma} := \{x \in \mathcal{O}_K : v(x - \alpha_i) \ge \gamma\}$ is nonempty, and by spherical completeness (or by defectlessness via `L2(1)`!) $\bigcap_\gamma B_{i, \gamma} \neq \emptyset$. Pick $c_i \in \bigcap_\gamma B_{i, \gamma} \subseteq \mathcal{O}_K$; then $v(c_i - \alpha_i) = \delta_i$ and $v(x - \alpha_i) = \min(v(x - c_i), \delta_i)$ for all $x \in \mathcal{O}_K$.

Now let $x \in \mathcal{O}_K$ be arbitrary, and choose $i_* \in \{1, \dots, d\}$ maximizing $v(x - c_i)$. For $i = i_*$, $v(c_{i_*} - \alpha_{i_*}) = \delta_{i_*} \ge v(x - \alpha_{i_*})$. For every $i \neq i_*$, the ultrametric inequality gives $v(c_{i_*} - c_i) \ge \min(v(c_{i_*} - x), v(x - c_i)) = v(x - c_i)$, whence $v(c_{i_*} - \alpha_i) = \min(v(c_{i_*} - c_i), \delta_i) \ge \min(v(x - c_i), \delta_i) = v(x - \alpha_i)$. Summing over $i = 1, \dots, d$ yields $v(P(c_{i_*})) \ge v(P(x))$, proving $\max_{x \in \mathcal{O}_K} v(P(x)) = \max_{1 \le i \le d} v(P(c_i))$. $\blacksquare$

### 3.3 All-Variable Pure-$p^e$-Power Affine Extremality (Constructive Proof)

#### Theorem 3.3 (All-Variable Pure-$p^e$-Power Affine Extremality on Every `(A1)` Model & M1's $(K_2, v_2)$) `[Proved here]` **(U-pbasis)**
Let $(K, v)$ be **any** valued field of characteristic $p \ge 2$ with $\mathbb{Z}$-group $\Gamma$ (least positive element $v(t) = 1$) and $[K : K^p] = p$ with $p$-basis $\{t\}$ (in particular every `(A1)` model and every Theorem M1 model $(K_2, v_2)$, arbitrary rank!). For **every** $n \ge 1$, **every** $e \ge 1$ ($q := p^e$), and **every** pure-$p^e$-th-power affine polynomial
$$P(X_1, \dots, X_n) \;=\; \sum_{j=1}^n a_j X_j^q - c \;\in\; K[X_1, \dots, X_n],$$
the value set $v(P(\mathcal{O}_v^n))$ **attains its maximum** in $\Gamma \cup \{\infty\}$, constructively in at most $q$ steps of $\mathcal{O}_v$-Gaussian elimination.

*Proof.*
Because $K = K^q(t)$ with $K^q$-basis $\{1, t, \dots, t^{q-1}\}$, expand $a_j = \sum_{r=0}^{q-1} t^r a_{j, r}^q$ and $c = \sum_{r=0}^{q-1} t^r c_r^q$ ($a_{j, r}, c_r \in K$). Then $P(\mathbf{X}) = \sum_{r=0}^{q-1} t^r L_r(\mathbf{X})^q$, where $L_r(\mathbf{X}) := \sum_{j=1}^n a_{j, r} X_j - c_r$. Since $v(t) = 1$ generates $\Gamma / q\Gamma \cong \mathbb{Z}/q\mathbb{Z}$, the $q$ slots occupy pairwise-distinct cosets mod $q\Gamma$, giving the exact identity
$$v\bigl(P(\mathbf{X})\bigr) \;=\; \min_{0 \le r < q} \bigl(r + q\, v(L_r(\mathbf{X}))\bigr).$$
We prove by induction on the number $m \ge 0$ of active rows (with distinct residue offsets $r \in \{0, \dots, q-1\}$) that $\max_{\mathbf{X} \in \mathcal{O}_v^n} \min_{r \in I} (r + q\, v(L_r(\mathbf{X})))$ is attained ($|I| = m$). The base $m = 0$ is vacuous ($\infty$). If all $a_{j, r} = 0$ ($r \in I$, $1 \le j \le n$), the objective is constant $\min_{r \in I} (r + q v(c_r))$, attained at $\mathbf{0}$. Otherwise choose $(r_*, j_*)$ minimizing $r + q v(a_{j, r})$ over all $r \in I$ and $1 \le j \le n$ with $a_{j, r} \neq 0$.

For every $j \neq j_*$, minimality of $(r_*, j_*)$ gives $r_* + q v(a_{j, r_*}) \ge r_* + q v(a_{j_*, r_*})$, hence $\lambda_j := a_{j, r_*} / a_{j_*, r_*} \in \mathcal{O}_v$. The $\mathcal{O}_v$-unimodular substitution $X_{j_*}' := X_{j_*} + \sum_{j \neq j_*} \lambda_j X_j$ (keeping $X_j$ for $j \neq j_*$ unchanged) maps $\mathcal{O}_v^n$ bijectively onto $\mathcal{O}_v^n$, turning row $r_*$ into $a_{j_*, r_*} X_{j_*}' - c_{r_*}$ while keeping the coefficient of $X_{j_*}'$ in every other row $r \neq r_*$ equal to $a_{j_*, r}$ identically:
$$L_r(\mathbf{X}) \;=\; a_{j_*, r} X_{j_*}' + \sum_{j \neq j_*} (a_{j, r} - \lambda_j a_{j_*, r}) X_j - c_r.$$
Now split into two cases:
- **Case A ($v(c_{r_*}) < v(a_{j_*, r_*})$):** For every $X_{j_*}' \in \mathcal{O}_v$, $v(a_{j_*, r_*} X_{j_*}' - c_{r_*}) = v(c_{r_*})$ is constant, so row $r_*$ evaluates identically to $\kappa_* := r_* + q v(c_{r_*})$. Deleting row $r_*$ reduces $m \to m - 1$; by induction some $\mathbf{X}_* \in \mathcal{O}_v^n$ maximizes the minimum over $I \setminus \{r_*\}$, and therefore also maximizes $\min(\kappa_*, \min_{r \in I \setminus \{r_*\}} \dots)$.
- **Case B ($v(c_{r_*}) \ge v(a_{j_*, r_*})$):** Put $s_* := c_{r_*} / a_{j_*, r_*} \in \mathcal{O}_v$ and shift $X_{j_*}'' := X_{j_*}' - s_* \in \mathcal{O}_v$ (bijection of $\mathcal{O}_v$). Row $r_*$ becomes $a_{j_*, r_*} X_{j_*}''$, while each row $r \in I \setminus \{r_*\}$ becomes $a_{j_*, r} X_{j_*}'' + \widetilde{L}_r(X_{\neq j_*})$. By global minimality of $(r_*, j_*)$, every $r \in I \setminus \{r_*\}$ satisfies $r + q v(a_{j_*, r}) \ge r_* + q v(a_{j_*, r_*})$, hence
  $$r + q v(a_{j_*, r} X_{j_*}'') \;\ge\; r_* + q v(a_{j_*, r_*} X_{j_*}'') \qquad (\forall\, X_{j_*}'' \in \mathcal{O}_v).$$
  Therefore, for **any** tuple $(X_{j_*}'', X_{\neq j_*}) \in \mathcal{O}_v^n$ with objective value $V$, we have $r_* + q v(a_{j_*, r_*} X_{j_*}'') \ge V$, hence $r + q v(a_{j_*, r} X_{j_*}'') \ge V$, and by the ultrametric inequality $r + q v(\widetilde{L}_r(X_{\neq j_*})) \ge \min(r + q v(L_r), r + q v(a_{j_*, r} X_{j_*}'')) \ge V$ for all $r \neq r_*$, while row $r_*$ becomes $\infty \ge V$ at $X_{j_*}'' = 0$. Thus setting $X_{j_*}'' := 0$ never decreases the objective, reducing $(m, n) \to (m - 1, n - 1)$ with exact optimality! $\blacksquare$

*(Verified across $720$ exact rank-2 zero-truncation checks over $p = 2, 3$, $e = 1, 2$, $n = 2, 3$ in `test_p2_lateral.py` Suite L3.1.)*

### 3.4 Unbounded Smooth Closure, Coarse-Level Dichotomy, and Exact Remaining `[Open]` Core of `M1` `(A2)`

#### Proposition 3.4 (Unbounded Smooth Closure and Coarse-Level Dichotomy on M1's $(K_2, v_2)$) `[Proved here]` **(C-complete)**
Let $(K_2, v_2 = v_t \circ w)$ be Theorem M1's spherically complete valued field ($K_2 w = \mathbb{F}_p((t))$, $\Gamma_w$ divisible, $K_2 v_2 = \mathbb{F}_p$, $\Gamma_{v_2} = \Gamma_w \times_{\mathrm{lex}} \mathbb{Z}$).
1. **Unbounded smooth closure (`(U-large)` — holds in every Henselian valued field):** Let $P_1, \dots, P_r \in \mathcal{O}_{v_2}[X_1, \dots, X_n]$ define a **smooth** complete intersection over $K_2$ (so the ideal generated by $P_1, \dots, P_r$ and the $r \times r$ Jacobian minors $\Delta_J$ contains a nonzero constant $c \in \mathcal{O}_{v_2} \setminus \{0\}$). If $\min_i v_2(P_i(\mathcal{O}_{v_2}^n))$ is unbounded in $\Gamma_{v_2}$, then $\{P_1 = \dots = P_r = 0\}$ has an **exact zero** in $\mathcal{O}_{v_2}^n$.
   *(Proof: Pick $\mathbf{a} \in \mathcal{O}_{v_2}^n$ with $\min_i v_2(P_i(\mathbf{a})) > 2 v_2(c)$. From $\sum g_i P_i + \sum h_J \Delta_J = c$ with $g_i, h_J \in \mathcal{O}_{v_2}[\mathbf{X}]$ — after multiplying $c$ to clear denominators — some minor satisfies $v_2(\Delta_J(\mathbf{a})) \le v_2(c)$, so $\min_i v_2(P_i(\mathbf{a})) > 2 v_2(\Delta_J(\mathbf{a}))$, and Multivariate Hensel lifts $\mathbf{a}$ to an exact root in $\mathcal{O}_{v_2}^n$.)*
2. **No `(A2)` failure at coarse level $\delta_* = 0$ (`(C-complete)`):** Let $P \in \mathcal{O}_{v_2}[X_1, \dots, X_n]$ have no zero in $\mathcal{O}_{v_2}^n$. Then $v_2(P(\mathcal{O}_{v_2}^n))$ cannot have supremum $(0, +\infty)$ in $\Gamma_{v_2}$: reducing $P$ modulo $\mathfrak{m}_w$ gives $\overline{P} \in \mathbb{F}_p[[t]][X_1, \dots, X_n]$; since $\mathcal{O}_{v_2} / \mathfrak{m}_w = \mathbb{F}_p[[t]]$ is **compact**, either $\overline{P}$ has a zero $\bar{\mathbf{a}} \in \mathbb{F}_p[[t]]^n$ (whose lift $\mathbf{a} \in \mathcal{O}_{v_2}^n$ jumps to $w(P(\mathbf{a})) > 0$, strictly exceeding all $(0, m)$) or $v_t(\overline{P}(\mathbb{F}_p[[t]]^n))$ attains a finite maximum $M_0 \in \mathbb{Z}_{\ge 0}$ (so $(0, M_0)$ is attained). $\blacksquare$

#### Open Problem 3.5 (Exact Residual Core of `M1` `(A2)` and Impact on the `(R4)` Wall) `[Open]`
Full multivariable extremality `(A2)` on Theorem M1's spherically complete imperfect $(K_2, v_2)$ remains **`[Open]`** for nonlinear $n \ge 2$ polynomials $P \in K_2[X_1, \dots, X_n]$ in two surviving configurations:
- **(i) Coarse-level non-attainment:** $w(P(\mathcal{O}_{v_2}^n)) \subseteq \Gamma_w$ has no maximum (which would simultaneously refute coarse extremality of the spherically complete field $(K_2, w)$ over the large imperfect residue field $\mathbb{F}_p((t))$ — note that `AKP 2012 Thm. 1.2` proves this cannot happen over *perfect* large residue fields, using existential closedness / `(R4)` over perfect fields!); or
- **(ii) Positive coarse level $\delta_* > 0$ with $v_t$-pole escape:** $w(P(\mathcal{O}_{v_2}^n))$ attains $\delta_* > 0$ while $v_2(P(\mathbf{a}_m)) = (\delta_*, m) \uparrow (\delta_*, +\infty)$ via unbounded $t$-poles $s \cdot t^{-N} \in \mathcal{O}_{v_2}$, yet no point jumps to $w > \delta_*$.

*Impact on `BQ_W_HIGH_DIM_ANALYSIS.md` Corollary M1.1:* Even while general nonlinear $n \ge 2$ `(A2)` on twisted M1 models stays `[Open]`, **Propositions 3.1–3.4 and Theorem 3.3** show that M1's $(K_2, v_2)$ unconditionally models **`(A1) + (A4) (all k) + Artin–Schreier (A3) + 1-var (A2) + all-var pure-$p^e$ (A2)`**, locking in the `(R4)` structural wall for every transfer argument built on those axioms (and flagging full nonlinear multivariable `(A2)` on twisted maximal models as a genuinely deep valuation-theoretic question closely coupled to `(R4)` itself).

---

## 4. Complete Verification Ledger

| # | Claim | Label | Uniformity | Location / Verifier |
|---|---|---|---|---|
| 1 | `KK26 Thm. 2` ($E_0' \preceq_\exists F \cdot E_0'$ after finite purely inseparable $E_0'/E_0$) & `AF16 Cor. 5.6` ($W(E^{1/p^n}) \neq \emptyset$) | `[Cited]` | **(U-large)** | §1.1 (arXiv:2606.01310, arXiv:1501.04522) |
| 2 | $\mathcal{R}_{p^e}(W)$ is smooth geometrically integral of dim $p^e d$ with exact block-Jacobian norm identity $\det J_{\mathbf{Z}}(\mathbf{G}) = \det J_{\mathbf{Y}}(\mathbf{F})$ | `[Proved here]` | **(U-pbasis)** | Thm. 1.1; `test_p2_lateral.py` Suite L1.1 (`36` checks) |
| 3 | Exact Inseparability-Exponent Conservation Law: $\mathcal{R}_{p^e}(W)(E_0^{1/p^m}) \neq \emptyset \iff W(E_0^{1/p^{\max(0, m-e)}}) \neq \emptyset$, so $m(\mathcal{R}_{p^e}(W)) = m(W) + e$ when $W(E_0) = \emptyset$ | `[Proved here]` | **(U-pbasis)** | Thm. 1.2 |
| 4 | Explicit all-prime conservation-law witnesses $W_2: U^2+UV+V^2+t=0$ and $W_p: N_h(\mathbf{U})-t=0$ ($m(W_p)=1$, $m(\mathcal{R}_{p^e}(W_p))=1+e$) | `[Proved here]` | **(U-pbasis)** | Prop. 1.3; Suite L1.2 (`61` checks) |
| 5 | Three-way obstruction against combining `KK26`/`AF5.6` with `T13`, Hensel perturbation, or Cartier descent | `[Proved here]` | **(U-pbasis)** | Prop. 1.4 |
| 6 | Zero-Cancellation Toric Projection-Switching Extinction: dependent AS hypersurface with unique leading monomial in $H$ ($\mathbf{e}_* \notin p\mathbb{Z}^d$) exits Exit 1 ($w_{\min J}=0$) in all dims $d \ge 1$ & arbitrary rank $\Gamma_w$ (given `KK05 Lemma 2.2`) | `[Proved here]` | **(U-large)** | Thm. 2.1, Cor. 2.1; Suite L2.2 (`12` checks, rank 2 $p=2,3$) |
| 7 | Exact Kähler-differential law $\partial_{y_j} F_{\mathrm{eq}} = u^{p-2}(\partial_{b_j} u)y_{d+1} + u^p \partial_{b_j}(A - c_0 a)$ and non-vanishing base gradient $a_A \notin M^p(t)$ near $\delta < 0$ | `[Proved here]` | **(U-pbasis)** | Thm. 2.2; Suite L2.1 (`21` checks, $p=2,3,5$) |
| 8 | Hard-floor obstruction to $M_3$-monomialization without projection switching on `Prop. 2.2(2)` with $N \ge 3$ ($\max_j \delta_j^{\mathrm{alg}} \le p < w(\partial_{y_5'})$, given `Kedlaya 2017`) | `[Proved here]` | **(U-large)** | Thm. 2.3; Suite L2.3 (`8` checks) |
| 9 | Explicit multi-monomial-cancellation dependent AS-defect 4-folds `F_{wild,0}` (exits via 1 shear + Thm. 2.1) and `F_{key2}` ($w(\partial_{b_2}) = p^3 - 1/p^3$, resists all $M_3$-polynomial shears, AND double-persistent defect $d(F/L(b_2)) = p, d(F/L(y_5)) \ge p^2$) | `[Proved here]` | **(U-large)** | Prop. 2.4, Cor. 2.5; Suite L2.3 (`42` checks, $p=2,3$) |
| 10 | Automatic $p$-basis $[K:K^p]=p$ for defectless $\mathbb{Z}$-group fields with perfect residue field; defect-extension barrier against naive $X^p + t Y^p - c$ counterexamples | `[Proved here]` | **(U-pbasis)** | Prop. 3.1; Suite L3.3 (`6` checks) |
| 11 | Unconditional 1-variable extremality of every spherically complete / defectless Henselian valued field | `[Proved here]` | **(U-large)** | Prop. 3.2; Suite L3.2 (`10` checks) |
| 12 | All-variable pure-$p^e$-power affine extremality ($\sum_{j=1}^n a_j X_j^{p^e} - c$, all $n, e \ge 1$) on every `(A1)` model & M1's $(K_2, v_2)$ via $\mathcal{O}_v$-Gaussian elimination | `[Proved here]` | **(U-pbasis)** | Thm. 3.3; Suite L3.1 (`720` checks, rank 2 $p=2,3$) |
| 13 | Unbounded smooth closure (Hensel) & no `(A2)` failure at coarse level $\delta_* = 0$ on M1's $(K_2, v_2)$ | `[Proved here]` | **(C-complete)** | Prop. 3.4 |
| 14 | Full nonlinear multivariable ($n \ge 2$) `(A2)` on arbitrary twisted spherically complete imperfect M1 models $(K_2, v_2)$ | `[Open]` | — | Open Problem 3.5 |
