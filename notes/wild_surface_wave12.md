# Wave-12 Research Report (`wild-surface-bee`, Front 2): Universal All-Dimension / All-Degree Sliding Theorems (`WS-12.1`–`WS-12.2`) & Char-$2$ Del Pezzo Degree $4$ Wound-Unipotent Lifting (`WS-12.3`)

**Campaign Target:** $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — Universal Lever B ($H := K_0((s^{\mathbb{Q}})) \preceq_{\exists(\mathcal{L}_{\mathrm{val}}(H))} H_{\mathbb{R}} := K_0((s^{\mathbb{R}}))$, where $K_0 := \mathbb{F}_p((t))$ with fine rank-$2$ valuation $v = (w_c, v_t)$)  
**Companion Zero-Float Verification Script:** [verify_wild_surface_wave12.py](file:///Users/neoleo/.gemini/antigravity/brain/5a1bc98c-a196-4455-b63f-497dd214c3c9/scratch/verify_wild_surface_wave12.py) (exit code `0` under `/opt/homebrew/bin/python3 -W error`, AST-verified zero floats and zero `/` operators, all 6 suites `[PASS 1A, 1B, 2A, 2B, 2C, 3]`)

---

## Executive Summary

Wave 12 executes a decisive pivot from surface-by-surface resolution to **Universal Lever B**, establishing dimension-free, degree-free, characteristic-free existential transfer theorems over $(H, v) \subset (H_{\mathbb{R}}, v)$ together with an exact characterization of the residual Diophantine obstructions, and closing **100% of good-$W$-reduction smooth characteristic-$2$ del Pezzo surfaces of degree $4$**:

| Result | Scope & Hypotheses | Key Breakthrough |
| :--- | :--- | :--- |
| **`Theorem WS-12.1`** | **ALL** dims $d \ge 0$, **ALL** degrees $D \ge 1$, **ALL** $p \ge 2$, arbitrary accumulating-support $H$-coeffs, **ZERO smoothness hypothesis**, **ALL** fine rank-$2$ $v$-equalities & inequalities | Mac Lane separability of $H_{\mathbb{R}}/H$ + Nakayama component separator $h_0$ + exact free $H$-algebra homomorphism $\Phi_\phi$ + 1-Line Disjoint-Coset Miracle slide **EVERY** finite-$\mathbb{Q}$-coset witness $P \in H_{\mathbb{R}}^n$ to an exact witness $Q \in H^n$! |
| **`Corollary WS-12.1b`** | **Unconditional** existential transfer into $H_{\mathbb{R}, \mathrm{disc}}$ (closed discrete support) | $(H, v) \preceq_{\exists(\mathcal{L}_{\mathrm{val}}(H))} (H_{\mathbb{R}, \mathrm{disc}}, v)$ unconditionally in **ALL** dimensions, degrees, and characteristics! |
| **`Theorem WS-12.2`** | **Infinite-coset** witnesses satisfying Bounded-Discrepancy Well-Ordered Retraction **(R1)+(R2)** | Extends `WS-12.1` to (b1) finite-coset / $H_{\mathbb{R}, \mathrm{disc}}$, (b2) componentwise well-ordered bounded finite-rank supports (covering **all Artin–Schreier defect series** $\sum c_k s^{-\theta/p^k}$), AND (b3) **arbitrary infinite-$\mathbb{Q}$-rank** supports with $\mathbb{Q}$-linearly independent non-rational cosets (of **ANY** ordinal type, via Immediate-Successor Interval Retraction). |
| **Obstructions S-1 & S-2** | **Zero-Coverup** sharp boundary of linear retraction | Proves TWO sharp counterexamples in $\mathbb{Q} + \mathbb{Q}\sqrt{2}$: **S-1** breaks (R1) via unbounded Diophantine combinations $\pm k_m\sqrt{2} \mp \lfloor k_m\sqrt{2}\rfloor \nearrow 1$; **S-2** satisfies (R1) with $|q_{\sqrt{2}}(\gamma)| = 1 - \frac{1}{m} < 1$ yet **breaks (R2) for EVERY $\phi \neq \mathrm{id}$** via compensating anti-well-ordered oscillations! |
| **`Theorem WS-12.3` & `Cor. WS-12.3b`** | Smooth **char-$2$ del Pezzo degree $4$** Kronecker wound-unipotent torsors ($S \cap W = \emptyset$, arbitrary non-split Arf $\Delta(\tau_0) \notin \wp(L)$, arbitrary $a_{\sqrt{2}}$) | Proves uniform $P$-independent pole bound $B_X(P) \ge B_S := \min(-2K_W, C_{bd})$ and exact char-$2$ additive-squaring geometric-telescoping lift ($w_c(\mathbf{w}_k) \ge r_{\mathrm{sym}} + 2^k \eta$) into $E_\lambda(H_{\mathbb{R}})$ + `Thm. 7A` for EVERY point with $\alpha_{\mathrm{irr}}(\lambda^*) > \Theta_S$ (even unbounded Diophantine!). **`Cor. WS-12.3b` closes 100% of good-$W$-reduction smooth char-$2$ dP4 surfaces ($\Theta_S = 0$) unconditionally!** |

---

## §1. Mission WS-12A (Part I): Universal All-Dimension / All-Degree Finite-$\mathbb{Q}$-Coset Sliding (`Theorem WS-12.1`)

### 1.1 Exact Statement

> **Theorem WS-12.1 (Universal Finite-$\mathbb{Q}$-Coset Existential Sliding — All Dimensions, All Degrees, All Characteristics, Singular Included).**  
> Let $p$ be any prime, $K_0 := \mathbb{F}_p((t))$, $H := K_0((s^{\mathbb{Q}})) \subset H_{\mathbb{R}} := K_0((s^{\mathbb{R}}))$, equipped with the fine rank-$2$ valuation $v = (w_c, v_t) : H_{\mathbb{R}}^\times \to \mathbb{R} \times_{\mathrm{lex}} \mathbb{Z}$ (where $w_c$ is the coarse $s$-valuation and $v_t(\mathrm{lc}_{w_c}(\cdot))$ is the $t$-valuation of the leading $K_0$-coefficient).  
> Let $\psi(X_1, \dots, X_n)$ be **ANY** quantifier-free formula in the valued-field language $\mathcal{L}_{\mathrm{val}}(H)$ (a Boolean combination of arbitrary polynomial equations $F(\mathbf{X}) = 0$, inequations $g(\mathbf{X}) \neq 0$, and fine valuation comparisons $v(g(\mathbf{X})) \le v(h(\mathbf{X}))$ or $v(g(\mathbf{X})) < v(h(\mathbf{X}))$, with arbitrary accumulating-support coefficients in $H$, arbitrary dimension, arbitrary degree, and **NO smoothness assumption**).  
>
> Suppose $P = (x_1^*, \dots, x_n^*) \in H_{\mathbb{R}}^n$ satisfies $(H_{\mathbb{R}}, v) \models \psi(P)$ AND has **locally finite $\mathbb{Q}$-coset support** in the following sense: for every real cutoff $T \in \mathbb{R}$, the truncated support
> $$\mathrm{supp}_{\le T}(P) \;:=\; \bigcup_{i=1}^n \bigl(\mathrm{supp}(x_i^*) \cap (-\infty, T]\bigr) \;\subseteq\; \mathbb{R}$$
> meets only **finitely many** $\mathbb{Q}$-cosets in $\mathbb{R}/\mathbb{Q}$ (equivalently, its image in $\mathbb{R}/\mathbb{Q}$ is finite).  
>
> Then there exists $Q \in H^n$ such that $(H, v) \models \psi(Q)$. In fact, $Q$ lies in the $H$-Zariski closure $W := \overline{\{P\}}^{H\text{-Zar}} \subseteq \mathbb{A}^n_H$, and for every polynomial $u \in H[\mathbf{X}]$ appearing in $\psi$ with $u(P) \neq 0$, we have $\mathrm{lc}_{w_c}(u(Q)) = \mathrm{lc}_{w_c}(u(P)) \in K_0^\times$ and all coarse equalities and strict inequalities among $\{w_c(u(P))\}$ are preserved identically.

### 1.2 Complete Proof

Without loss of generality, put $\psi$ in disjunctive normal form and replace $\psi$ by a satisfied disjunct: a finite conjunction of polynomial equations $G_a(\mathbf{X}) = 0$, inequations $g_\ell(\mathbf{X}) \neq 0$, and fine valuation comparisons $v(g_\ell(\mathbf{X})) \le v(h_\ell(\mathbf{X}))$ or $v(g_\ell(\mathbf{X})) < v(h_\ell(\mathbf{X}))$. Let $\mathcal{E} \subset H[\mathbf{X}]$ be the finite set of all polynomials occurring in this conjunction. If $\mathrm{supp}(x_i^*) \subseteq \mathbb{Q}$ for all $i$, then $P \in H^n$ already and we take $Q = P$.

#### Step 1: Mac Lane Separability & Nakayama Component Separator (Eliminating Smoothness & Handling All Zero-Value Constraints)

1. **Separability of $H_{\mathbb{R}}/H$:** Because $\mathbb{Q}$ is $p$-divisible and $K_0 = \mathbb{F}_p((t)) = \bigoplus_{j=0}^{p-1} t^j K_0^p$, every $h = \sum_{\gamma \in \mathbb{Q}} c_\gamma s^\gamma \in H$ expands uniquely as $\sum_{j=0}^{p-1} t^j \bigl(\sum_{\gamma} c_{\gamma, j} s^{\gamma/p}\bigr)^p$, so $[H : H^p] = p$ and $H^{1/p} = H(t^{1/p})$ with minimal polynomial $T^p - t \in H[T]$. Over $H_{\mathbb{R}} = K_0((s^{\mathbb{R}}))$, if $f^p = t$ for some $f = \sum_{\gamma \in \mathbb{R}} a_\gamma s^\gamma \in H_{\mathbb{R}}$, then $p \cdot w_c(f) = w_c(t) = 0 \implies w_c(f) = 0$, and comparing $s^0$-coefficients gives $a_0^p = t$ in $K_0 = \mathbb{F}_p((t))$, impossible since $v_t(t) = 1 \not\equiv 0 \pmod p$. Hence $T^p - t$ remains irreducible over $H_{\mathbb{R}}$, so $[H_{\mathbb{R}}(t^{1/p}) : H_{\mathbb{R}}] = p = [H^{1/p} : H]$; thus $H_{\mathbb{R}}$ and $H^{1/p}$ are linearly disjoint over $H$. By **Mac Lane's separability criterion** (**Matsumura 1986**, *Commutative Ring Theory*, **Thm. 26.2**; **Bourbaki**, *Algebra II*, **Ch. V, §15.4**, pp. V.122–V.125), the extension $H_{\mathbb{R}} / H$ is **separable**.

2. **Separably Generated Residue Field & Lower-Triangular Complete-Intersection Equations:** Let $\mathfrak{p} := \{f \in H[\mathbf{X}] : f(P) = 0\}$ be the prime ideal of $W := \overline{\{P\}}^{H\text{-Zar}} \subseteq \mathbb{A}^n_H$. Every $f \in \mathcal{E}$ with $f(P) = 0$ lies in $\mathfrak{p}$ (and therefore vanishes automatically at EVERY point of $W(H)$!). Let $\{u_1, \dots, u_{m_0}\} := \{f \in \mathcal{E} : f(P) \neq 0\} \subset H[\mathbf{X}] \setminus \mathfrak{p}$.  
   Since $H(P) = \mathrm{Frac}(H[\mathbf{X}]/\mathfrak{p}) \subseteq H_{\mathbb{R}}$ is a finitely generated subextension of the separable extension $H_{\mathbb{R}}/H$, **Matsumura (1986, Thm. 26.2)** implies $H(P)/H$ is **separably generated**. Let $d := \mathrm{tr.deg}_H H(P)$ and $c := n - d = \mathrm{ht}(\mathfrak{p})$.
   - **Case $c = 0$ ($\mathfrak{p} = (0)$):** There are no vanishing polynomials in $\mathcal{E}$ ($W = \mathbb{A}^n_H$). Skip Step 5 below and set $Q' := \mathbf{y}_\phi$ directly in Step 4; every assertion of the theorem holds immediately without any Hensel lift!
   - **Case $c \ge 1$:** Re-indexing coordinates $(X_1, \dots, X_n)$, let $x_{c+1}^*, \dots, x_n^*$ be a separating transcendence basis of $H(P)/H$, and build the finite separable tower $F_0 := H(x_{c+1}^*, \dots, x_n^*) \subset F_1 := F_0(x_1^*) \subset \dots \subset F_c := H(P)$. For each $a = 1, \dots, c$, let $m_a(T) \in F_{a-1}[T]$ be the minimal polynomial of $x_a^*$ over $F_{a-1}$ (separable, so $m_a'(x_a^*) \neq 0$). Expressing its coefficients as rational functions in $x_1^*, \dots, x_{a-1}^*, x_{c+1}^*, \dots, x_n^*$ and clearing a common denominator $D_a \in H[X_1, \dots, X_{a-1}, X_{c+1}, \dots, X_n]$ with $D_a(P) \neq 0$ produces a polynomial
     $$F_a(X_1, \dots, X_a, X_{c+1}, \dots, X_n) \;\in\; \mathfrak{p} \qquad (a = 1, \dots, c)$$
     independent of $X_{a+1}, \dots, X_c$, with $\frac{\partial F_a}{\partial X_a}(P) = D_a(P)\, m_a'(x_a^*) \neq 0$. Thus the $c \times c$ Jacobian matrix $J(\mathbf{X}) := \bigl(\frac{\partial F_a}{\partial X_b}\bigr)_{1 \le a, b \le c}$ is lower-triangular at $P$ with nonzero diagonal entries, so $\det J(P) \neq 0$ (hence $\det J \notin \mathfrak{p}$).

3. **Nakayama Component Separator $h_0$:** In the regular local ring $R := H[\mathbf{X}]_\mathfrak{p}$ of dimension $\mathrm{ht}(\mathfrak{p}) = c$, the cotangent space $\mathfrak{p}R / \mathfrak{p}^2 R$ has dimension $c$ over $\kappa(\mathfrak{p})$. The $\kappa(\mathfrak{p})$-linear differential map $d : \mathfrak{p}R / \mathfrak{p}^2 R \to \bigoplus_{i=1}^n \kappa(\mathfrak{p})\,dX_i$ maps $F_1, \dots, F_c$ to $c$ linearly independent vectors (as $\det J \notin \mathfrak{p}$), so $F_1, \dots, F_c$ span $\mathfrak{p}R / \mathfrak{p}^2 R$. By Nakayama's Lemma, $(F_1, \dots, F_c)R = \mathfrak{p}R$. Since $H[\mathbf{X}]$ is Noetherian, write $\mathfrak{p} = (p_1, \dots, p_s)$; for each $\alpha \in \{1, \dots, s\}$ there exists $h_\alpha \in H[\mathbf{X}] \setminus \mathfrak{p}$ such that $h_\alpha p_\alpha \in (F_1, \dots, F_c)H[\mathbf{X}]$. Set
   $$h_0 \;:=\; \prod_{\alpha=1}^s h_\alpha \;\in\; H[\mathbf{X}] \setminus \mathfrak{p}.$$
   Then $h_0(P) \neq 0$, and for EVERY $Q \in H^n$ satisfying $F_1(Q) = \dots = F_c(Q) = 0$ and $h_0(Q) \neq 0$, we have $h_0(Q)\, p_\alpha(Q) = 0 \implies p_\alpha(Q) = 0$ for all $\alpha$, so $Q \in W(H)$ and every $f \in \mathcal{E}$ with $f(P) = 0$ vanishes at $Q$! Append $h_0$ to the nonzero auxiliary list, obtaining $\{u_1, \dots, u_m\} \subset H[\mathbf{X}] \setminus \mathfrak{p}$ ($m := m_0 + 1$, $u_m := h_0$).

#### Step 2: Exact Strictly-Positive Integral Normalization

Define the integer shift
$$B_0 \;:=\; \Bigl\lfloor \max\bigl(0,\; \max_{1 \le i \le n}(-w_c(x_i^*))\bigr) \Bigr\rfloor + 1 \;\in\; \mathbb{Z}_{\ge 1},$$
and change coordinates $\mathbf{X} = s^{-B_0} \mathbf{Y}$ ($s^{B_0} \in H^\times$), setting $P' := s^{B_0} P = (y_1^*, \dots, y_n^*)$. Then:
1. **$w_c(y_i^*) = w_c(x_i^*) + B_0 \ge 1$ for every $i = 1, \dots, n$** (so every exponent $\gamma \in \mathrm{supp}(y_i^*)$ satisfies $\gamma \ge 1$!), and $\mathrm{supp}_{\le T}(P') = B_0 + \mathrm{supp}_{\le T - B_0}(P)$ still meets only finitely many $\mathbb{Q}$-cosets for every $T \in \mathbb{R}$.
2. Setting $\tilde F_a(\mathbf{Y}) := s^{C_a} F_a(s^{-B_0}\mathbf{Y})$ ($C_a \in \mathbb{Z}_{\ge 0}$) and $\tilde u_j(\mathbf{Y}) := s^{C_u} u_j(s^{-B_0}\mathbf{Y})$ using ONE **common** integer $C_u \in \mathbb{Z}_{\ge 0}$ for all $j = 1, \dots, m$, we obtain $\tilde F_a, \tilde u_j \in \mathcal{O}_{H, w_c}[\mathbf{Y}]$ for all $a, j$, while preserving the zero locus $\{\tilde F_1 = \dots = \tilde F_c = 0\}$, all non-vanishing conditions $\tilde u_j \neq 0$, and ALL fine rank-$2$ valuation comparisons $v(\tilde u_j) \lesseqgtr v(\tilde u_k)$ identically (since multiplying every $u_j$ by the same $s^{C_u}$ shifts all $w_c$ by $+C_u$ and leaves all $\mathrm{lc}_{w_c} \in K_0^\times$ unchanged). Drop tildes henceforth and write $F_a, u_j \in \mathcal{O}_{H, w_c}[\mathbf{Y}]$, $P' = (y_1^*, \dots, y_n^*) \in \mathfrak{m}_{H_{\mathbb{R}}, w_c}^n$ with $w_c(y_i^*) \ge 1$.

#### Step 3: Truncation Cutoff $T$ & Exact Free $H$-Algebra Homomorphism $\Phi_\phi$

Let $D := \max(1, \max_a \deg F_a, \max_j \deg u_j)$ and $D^* := \max(D, c(D - 1))$ (so $\deg(\det J) \le D^*$). Set:
$$M \;:=\; w_c(\det J(P')) \;\ge\; 0, \qquad \gamma_j \;:=\; w_c(u_j(P')) \;\ge\; 0 \;\; (1 \le j \le m),$$
$$\Gamma_{\max} \;:=\; \max(M,\, \gamma_1, \dots, \gamma_m) \;\ge\; 0, \qquad T \;:=\; M + \Gamma_{\max} + 2 \;\ge\; 2M + 2.$$
Truncate each coordinate $y_i^*$ at $T$: write $y_i^* = \tilde y_i + r_i$ where $\mathrm{supp}(\tilde y_i) = \mathrm{supp}(y_i^*) \cap [1, T]$ and $w_c(r_i) > T$. Because every $G \in \mathcal{O}_{H, w_c}[\mathbf{Y}]$ is Lipschitz of constant $1$ on $\mathcal{O}_{H_{\mathbb{R}}, w_c}^n$, we have $w_c(G(\tilde{\mathbf{y}}) - G(P')) \ge \min_i w_c(r_i) > T$; hence:
- $w_c(F_a(\tilde{\mathbf{y}})) > T$ for all $a = 1, \dots, c$;
- $w_c(\det J(\tilde{\mathbf{y}})) = M$ and $\mathrm{lc}_{w_c}(\det J(\tilde{\mathbf{y}})) = \mathrm{lc}_{w_c}(\det J(P'))$;
- $w_c(u_j(\tilde{\mathbf{y}})) = \gamma_j$ and $\mathrm{lc}_{w_c}(u_j(\tilde{\mathbf{y}})) = \mathrm{lc}_{w_c}(u_j(P'))$ for all $j = 1, \dots, m$.

By hypothesis, $\bigcup_{i=1}^n \mathrm{supp}(\tilde y_i) \subseteq [1, T]$ meets only finitely many $\mathbb{Q}$-cosets, say represented by $\mu_1, \dots, \mu_L \in \mathbb{R}$. Let $V := \mathbb{Q} + \sum_{k=1}^L \mathbb{Q} \mu_k \subset \mathbb{R}$ (a finite-dimensional $\mathbb{Q}$-vector space). For each coset $\bar\nu \in V/\mathbb{Q}$, pick a representative $\eta_{\bar\nu} \in \bar\nu$ (with $\eta_{\bar 0} = 0$). Because distinct $\mathbb{Q}$-cosets $\eta_{\bar\nu} + \mathbb{Q}$ are pairwise disjoint in $\mathbb{R}$, the elements $\{s^{\eta_{\bar\nu}}\}_{\bar\nu \in V/\mathbb{Q}}$ are **$H$-linearly independent** inside $H_{\mathbb{R}}$. Therefore, the $H$-subalgebra of finite $H$-linear combinations
$$A_V \;:=\; \bigoplus_{\bar\nu \in V/\mathbb{Q}} H \cdot s^{\eta_{\bar\nu}} \;\subset\; H_{\mathbb{R}}$$
is a **free $H$-module** with basis $\{s^{\eta_{\bar\nu}}\}$. Each $\tilde y_i$ lies in $A_V$ because for every $\bar\nu$, $\mathrm{supp}(\tilde y_i) \cap (\eta_{\bar\nu} + \mathbb{Q}) - \eta_{\bar\nu}$ is a well-ordered subset of $\mathbb{Q}$, giving a genuine element $h_{i, \bar\nu} \in H$ with $\tilde y_i = \sum_{\bar\nu} h_{i, \bar\nu} s^{\eta_{\bar\nu}}$ (a **finite** sum!).

For ANY $\mathbb{Q}$-linear retraction $\phi : V \to \mathbb{Q}$ satisfying $\phi|_{\mathbb{Q}} = \mathrm{id}_{\mathbb{Q}}$, define $\Phi_\phi : A_V \to H$ on the free $H$-basis by $\Phi_\phi(h \cdot s^{\eta_{\bar\nu}}) := h \cdot s^{\phi(\eta_{\bar\nu})}$. Notice:
1. If $\eta' = \eta + q$ ($q \in \mathbb{Q}$), then $\Phi_\phi((h s^q) s^\eta) = h s^{q + \phi(\eta)} = h s^{\phi(\eta')}$, so $\Phi_\phi$ is independent of coset representatives;
2. $\Phi_\phi((h s^\eta)(g s^\zeta)) = (hg) s^{\phi(\eta+\zeta)} = (hg) s^{\phi(\eta)+\phi(\zeta)} = \Phi_\phi(h s^\eta)\Phi_\phi(g s^\zeta)$, so **$\Phi_\phi : A_V \to H$ is an exact $H$-algebra homomorphism!**
3. Consequently, for **EVERY** polynomial $G \in H[\mathbf{Y}]$ (even with arbitrary accumulating-support $a_{\sqrt{2}}$-coefficients in $H$ — zero coefficient truncation needed!), writing $\mathbf{y}_\phi := (\Phi_\phi(\tilde y_1), \dots, \Phi_\phi(\tilde y_n)) \in H^n$, we have the **exact identity in $H$**:
   $$G(\mathbf{y}_\phi) \;=\; \Phi_\phi\bigl(G(\tilde{\mathbf{y}})\bigr).$$

#### Step 4: The 1-Line Disjoint-Coset Miracle & Exact Fine Rank-$2$ Tie Preservation

Let $\Omega_{D^*} \subset V/\mathbb{Q}$ be the **finite** set of cosets formed by sums of at most $D^*$ cosets from $\{\bar\mu_1, \dots, \bar\mu_L\}$ (including $\bar 0$). Every polynomial $G \in \{F_1, \dots, F_c, \det J, u_1, \dots, u_m\}$ has $\deg G \le D^*$ and coefficients in $H$, so its evaluation expands over $\Omega_{D^*}$ as a finite sum:
$$G(\tilde{\mathbf{y}}) \;=\; \sum_{\bar\nu \in \Omega_{D^*}} A_{G, \bar\nu}\, s^{\eta_{\bar\nu}} \qquad (A_{G, \bar\nu} \in H).$$
For each $\bar\nu$ with $A_{G, \bar\nu} \neq 0$, the term $A_{G, \bar\nu} s^{\eta_{\bar\nu}}$ has valuation $w_c(A_{G, \bar\nu}) + \eta_{\bar\nu} \in \eta_{\bar\nu} + \mathbb{Q}$. **Because distinct $\mathbb{Q}$-cosets are pairwise disjoint in $\mathbb{R}$, NO two distinct cosets $\bar\nu_1 \neq \bar\nu_2$ can ever have the same valuation!** Therefore:
- For every $G \in \{\det J, u_1, \dots, u_m\}$ (which is nonzero at $\tilde{\mathbf{y}}$), the minimum valuation $w_c(G(\tilde{\mathbf{y}}))$ is attained at a **UNIQUE** winning coset $\bar\nu_G \in \Omega_{D^*}$ with $\mathrm{lc}_{w_c}(A_{G, \bar\nu_G}) = \mathrm{lc}_{w_c}(G(\tilde{\mathbf{y}})) = \mathrm{lc}_{w_c}(G(P'))$, and every competing coset $\bar\nu \neq \bar\nu_G$ with $A_{G, \bar\nu} \neq 0$ has strictly larger valuation.
- Define the strictly positive gap
  $$\Delta_{\mathrm{gap}} \;:=\; \min\Bigl(\{1\} \cup \bigl\{(w_c(A_{G, \bar\nu}) + \eta_{\bar\nu}) - w_c(G(\tilde{\mathbf{y}})) : G \in \{\det J, u_j\},\; \bar\nu \neq \bar\nu_G,\; A_{G, \bar\nu} \neq 0\bigr\} \cup \bigl\{|\gamma_j - \gamma_k| : \gamma_j \neq \gamma_k\bigr\}\Bigr) \;>\; 0.$$
- Set $\delta := \frac{1}{4}\Delta_{\mathrm{gap}} \in (0, \frac{1}{4}]$. Choosing a $\mathbb{Q}$-basis $\{1, \theta_1, \dots, \theta_r\}$ of $V$ and approximating each $\theta_k$ sufficiently closely in $\mathbb{Q}$ produces a $\mathbb{Q}$-linear retraction $\phi : V \to \mathbb{Q}$ fixing $\mathbb{Q}$ such that $|\phi(\eta_{\bar\nu}) - \eta_{\bar\nu}| < \delta$ for ALL $\bar\nu \in \Omega_{D^*}$ (a finite set!).

Now evaluate $G(\mathbf{y}_\phi) = \Phi_\phi(G(\tilde{\mathbf{y}})) = \sum_{\bar\nu \in \Omega_{D^*}} A_{G, \bar\nu} s^{\phi(\eta_{\bar\nu})} \in H$:
1. **Strict integrality of $\mathbf{y}_\phi$:** Every exponent $\gamma \in \mathrm{supp}(\tilde y_i)$ satisfies $\gamma \ge 1$ and $\gamma \in \eta_{\bar\nu} + \mathbb{Q}$ for some $\bar\nu \in \Omega_{D^*}$, so $\phi(\gamma) = \gamma + (\phi(\eta_{\bar\nu}) - \eta_{\bar\nu}) > 1 - \frac{1}{4} = \frac{3}{4} > 0$. Hence **$\mathbf{y}_\phi \in \mathfrak{m}_{H, w_c}^n \subset \mathcal{O}_{H, w_c}^n$**!
2. **Residual bound on $F_a$:** Every nonzero coset term of $F_a(\tilde{\mathbf{y}})$ satisfies $w_c(A_{F_a, \bar\nu}) + \eta_{\bar\nu} \ge w_c(F_a(\tilde{\mathbf{y}})) > T$, so after applying $\phi$, every term has valuation $> T - \delta$. By the ultrametric inequality, **$w_c(F_a(\mathbf{y}_\phi)) > T - \delta$** for all $a = 1, \dots, c$.
3. **Preservation of winning coset & leading $K_0$-coefficient on $\det J$ and every $u_j$:** For $G \in \{\det J, u_1, \dots, u_m\}$, the winning coset term $\bar\nu_G$ moves to valuation $w_c(G(\tilde{\mathbf{y}})) + (\phi(\eta_{\bar\nu_G}) - \eta_{\bar\nu_G}) < w_c(G(\tilde{\mathbf{y}})) + \delta$, while EVERY competing coset $\bar\nu \neq \bar\nu_G$ has valuation $> w_c(G(\tilde{\mathbf{y}})) + \Delta_{\mathrm{gap}} - \delta = w_c(G(\tilde{\mathbf{y}})) + 3\delta > w_c(G(\tilde{\mathbf{y}})) + \delta + 2\delta$. Thus $\bar\nu_G$ STILL strictly beats every other term (even if non-winning terms collide!), so:
   $$w_c(G(\mathbf{y}_\phi)) \;=\; \phi\bigl(w_c(G(\tilde{\mathbf{y}}))\bigr) \;\in\; \bigl(w_c(G(P')) - \delta,\; w_c(G(P')) + \delta\bigr), \qquad \mathrm{lc}_{w_c}(G(\mathbf{y}_\phi)) \;=\; \mathrm{lc}_{w_c}(G(P')) \;\in\; K_0^\times!$$
4. **Exact Fine Rank-$2$ Tie & Order Preservation:**
   - If $\gamma_j < \gamma_k$, then $\gamma_k - \gamma_j \ge \Delta_{\mathrm{gap}} = 4\delta$, so $w_c(u_j(\mathbf{y}_\phi)) < \gamma_j + \delta < \gamma_k - \delta < w_c(u_k(\mathbf{y}_\phi))$.
   - If $\gamma_j = \gamma_k$, then $w_c(u_j(\tilde{\mathbf{y}})) = w_c(u_k(\tilde{\mathbf{y}}))$ as real numbers in $V$ (so disjointness of $\mathbb{Q}$-cosets forces $\bar\nu_{u_j} = \bar\nu_{u_k}$ with identical rational shift!), giving the **EXACT coarse equality** $w_c(u_j(\mathbf{y}_\phi)) = \phi(\gamma_j) = \phi(\gamma_k) = w_c(u_k(\mathbf{y}_\phi))$ AND identical leading $K_0$-coefficients $\mathrm{lc}_{w_c}(u_j(\mathbf{y}_\phi)) = \mathrm{lc}_{w_c}(u_j(P'))$, $\mathrm{lc}_{w_c}(u_k(\mathbf{y}_\phi)) = \mathrm{lc}_{w_c}(u_k(P'))$!

#### Step 5: Multivariate Newton–Hensel Lift in $\mathcal{O}_{H, w_c}$ ($c \ge 1$)

Fix the last $d = n - c$ coordinates at $(y_{c+1, \phi}, \dots, y_{n, \phi}) \in \mathcal{O}_{H, w_c}^d$ and consider the square system $\mathbf{F}(\mathbf{Z}) = \mathbf{0}$ in $\mathbf{Z} = (Y_1, \dots, Y_c)$ over the Henselian valued ring $\mathcal{O}_{H, w_c}$ (complete in the $w_c$-adic valuation). Set $M_\phi := w_c(\det J(\mathbf{y}_\phi)) < M + \delta$. Since $T = M + \Gamma_{\max} + 2 \ge 2M + 2$ and $\delta \le \frac{1}{4}$:
$$w_c\bigl(\mathbf{F}(\mathbf{y}_\phi)\bigr) - 2 M_\phi \;>\; (2M + 2 - \delta) - (2M + 2\delta) \;=\; 2 - 3\delta \;\ge\; \frac{5}{4} \;>\; 0.$$
By Multivariate Newton–Hensel's Lemma over the Henselian valuation ring $\mathcal{O}_{H, w_c}$ (**Bourbaki**, *Commutative Algebra*, **Ch. III, §4.5, Cor. 2**), there exists a unique solution $Q' = (q_1', \dots, q_c', y_{c+1, \phi}, \dots, y_{n, \phi}) \in \mathcal{O}_{H, w_c}^n$ satisfying $\mathbf{F}(Q') = \mathbf{0}$ and
$$w_c(Q' - \mathbf{y}_\phi) \;\ge\; w_c\bigl(\mathbf{F}(\mathbf{y}_\phi)\bigr) - M_\phi \;>\; (M + \Gamma_{\max} + 2 - \delta) - (M + \delta) \;=\; \Gamma_{\max} + 2 - 2\delta.$$
For EVERY $j \in \{1, \dots, m\}$, since $u_j \in \mathcal{O}_{H, w_c}[\mathbf{Y}]$ and $Q', \mathbf{y}_\phi \in \mathcal{O}_{H, w_c}^n$:
$$w_c\bigl(u_j(Q') - u_j(\mathbf{y}_\phi)\bigr) \;\ge\; w_c(Q' - \mathbf{y}_\phi) \;>\; \Gamma_{\max} + 2 - 2\delta \;>\; \Gamma_{\max} + \delta \;>\; w_c\bigl(u_j(\mathbf{y}_\phi)\bigr)$$
(as $2 - 3\delta \ge \frac{5}{4} > 0$). By the ultrametric triangle inequality, for EVERY $j = 1, \dots, m$:
$$w_c\bigl(u_j(Q')\bigr) \;=\; w_c\bigl(u_j(\mathbf{y}_\phi)\bigr) \qquad \text{AND} \qquad \mathrm{lc}_{w_c}\bigl(u_j(Q')\bigr) \;=\; \mathrm{lc}_{w_c}\bigl(u_j(\mathbf{y}_\phi)\bigr) \;=\; \mathrm{lc}_{w_c}\bigl(u_j(P')\bigr) \;\in\; K_0^\times.$$
In particular, $h_0(Q') = u_m(Q') \neq 0$, so $Q' \in W'(H)$ (hence $Q := s^{-B_0} Q' \in W(H)$ satisfies EVERY polynomial equation $f(Q) = 0$ for $f \in \mathfrak{p}$), every inequation $u_j(Q) \neq 0$, and every fine rank-$2$ valuation comparison $v(g_\ell(Q)) \lesseqgtr v(h_\ell(Q))$ (including cases where $g_\ell(P) = 0$ or $h_\ell(P) = 0$, since zero-vanishing is preserved on $W(H)$!). $\blacksquare$

### 1.3 Unconditional Existential Transfer Into $H_{\mathbb{R}, \mathrm{disc}}$

Let $H_{\mathbb{R}, \mathrm{disc}} \subset H_{\mathbb{R}}$ denote the subfield of Hahn series $f = \sum_{\gamma \in \mathbb{R}} c_\gamma s^\gamma \in H_{\mathbb{R}}$ whose support $\mathrm{supp}(f) \subset \mathbb{R}$ is a **closed discrete** subset of $\mathbb{R}$ (equivalently, $\mathrm{supp}(f) \cap (-\infty, T]$ is finite for every $T \in \mathbb{R}$, i.e., $\mathrm{supp}(f)$ has order type $\le \omega$ with no finite accumulation point). Note that $H_{\mathbb{R}, \mathrm{disc}}$ is closed under addition, multiplication, and multiplicative inversion (by Neumann's combinatorial lemma on closed discrete subsets bounded below!), and is a Henselian rank-$2$ valued field with value group $\mathbb{R} \times_{\mathrm{lex}} \mathbb{Z}$ containing arbitrary $\mathbb{R}$-exponents.

> **Corollary WS-12.1b (Unconditional All-Dimension, All-Degree, All-$p$ Existential Transfer for $H_{\mathbb{R}, \mathrm{disc}}$).**  
> For EVERY prime $p \ge 2$,
> $$(H, v) \;\preceq_{\exists(\mathcal{L}_{\mathrm{val}}(H))}\; (H_{\mathbb{R}, \mathrm{disc}}, v)$$
> holds unconditionally — for ALL varieties (smooth or arbitrarily singular), ALL dimensions $d \ge 0$, ALL degrees $D \ge 1$, and ALL accumulating-support parameters in $H$!

**Proof.** For any $P = (x_1^*, \dots, x_n^*) \in H_{\mathbb{R}, \mathrm{disc}}^n$ and any cutoff $T \in \mathbb{R}$, each $\mathrm{supp}(x_i^*) \cap (-\infty, T]$ is finite, hence $\mathrm{supp}_{\le T}(P)$ is finite and meets only finitely many $\mathbb{Q}$-cosets. Apply `Theorem WS-12.1`. $\blacksquare$

*(Note: Every existential formula over $H$ whose $H_{\mathbb{R}}$-witness has accumulating support inside finitely many $\mathbb{Q}$-cosets — such as $s^{\sqrt{2}} a_{\sqrt{2}} + s^{\sqrt{3}} a_{\pi}$ — is ALSO covered by `Theorem WS-12.1`, strictly beyond $H_{\mathbb{R}, \mathrm{disc}}$!)*

---

## §2. Mission WS-12A (Part II): Beyond Finite Cosets — Universal Bounded-Discrepancy Retraction (`Theorem WS-12.2`) & Sharp Diophantine Obstructions

Can we extend `Theorem WS-12.1` to witnesses $P \in H_{\mathbb{R}}^n$ whose truncated support $E := \mathrm{supp}_{\le T}(P') \subseteq [1, T]$ meets **INFINITELY MANY** $\mathbb{Q}$-cosets? `Theorem WS-12.2` gives BOTH the exact universal criterion covering three rich infinite-coset families AND the exact two-part Diophantine obstruction proving why linear retraction cannot go further without new geometric/algebraic input!

### 2.1 Universal Bounded-Discrepancy Retraction Theorem & Sharp Obstructions

> **Theorem WS-12.2 (Universal Bounded-Discrepancy Well-Ordered Retraction & Sharp Obstructions S-1, S-2).**  
> Keep the notation of `Theorem WS-12.1` ($P' = s^{B_0} P \in \mathfrak{m}_{H_{\mathbb{R}}, w_c}^n$, $w_c(y_i^*) \ge 1$, cutoff $T := M + \Gamma_{\max} + 2$, truncated support $E := \bigcup_{i=1}^n (\mathrm{supp}(y_i^*) \cap [1, T]) \subseteq [1, T]$, and $V_E := \mathbb{Q} + \mathrm{span}_{\mathbb{Q}}(E) \subseteq \mathbb{R}$).
>
> **(a) Universal Retraction Criterion `(R1)+(R2)`:** Suppose that for every $\varepsilon > 0$, there exists a $\mathbb{Q}$-linear retraction $\phi : V_E \to \mathbb{Q}$ with $\phi|_{\mathbb{Q}} = \mathrm{id}_{\mathbb{Q}}$ satisfying:
> - **(R1) Uniform Discrepancy on $E$:** $\sup_{\gamma \in E} |\phi(\gamma) - \gamma| < \varepsilon$;
> - **(R2) Well-Ordering & Finite Fibers on $E$:** $\phi(E) \subset \mathbb{Q}$ is well-ordered AND every fiber $\phi^{-1}(q) \cap E$ ($q \in \mathbb{Q}$) is finite.
>
> Then there exists $Q \in W(H) \subseteq H^n$ such that $(H, v) \models \psi(Q)$ (preserving ALL equations, inequations, coarse valuation ties, strict inequalities, and exact leading $K_0$-coefficients!).
>
> **(b) Three Concrete Support Classes Unconditionally Satisfying `(R1)+(R2)`:**
> - **(b1) Locally Finite-$\mathbb{Q}$-Coset & $H_{\mathbb{R}, \mathrm{disc}}$ Supports** (recovering `Theorem WS-12.1` and `Corollary WS-12.1b`);
> - **(b2) Componentwise Well-Ordered Bounded Finite-$\mathbb{Q}$-Rank Supports:** $E \subseteq \Lambda_0 + \sum_{u=1}^r \Lambda_u \theta_u$, where $\{1, \theta_1, \dots, \theta_r\}$ is a $\mathbb{Q}$-basis of $V_E$ with **positive** $\theta_1, \dots, \theta_r \in \mathbb{R}_{>0}$, $\Lambda_0 \subset \mathbb{Q}$ is well-ordered, and each $\Lambda_u \subset \mathbb{Q}$ ($1 \le u \le r$) is **well-ordered and bounded** (this covers ALL **Artin–Schreier defect series** $\sum_{k=1}^\infty c_k s^{a - \theta/p^k}$ with $\Lambda_1 = \{-1/p^k : k \ge 1\}$ strictly increasing and bounded in $[-1, 0]$!);
> - **(b3) Arbitrary (Possibly Infinite!) $\mathbb{Q}$-Rank Supports with $\mathbb{Q}$-Linearly Independent Non-Rational Cosets:** $E \subset [1, T]$ is any well-ordered set (of **ANY** countable ordinal type $\omega, \omega+1, \omega^2, \omega^\omega, \dots$!) whose distinct non-rational $\mathbb{Q}$-cosets $\{\theta_\alpha + \mathbb{Q}\}_{\alpha \in I}$ are $\mathbb{Q}$-linearly independent in $\mathbb{R}/\mathbb{Q}$, such that all but finitely many coset slices $E \cap (\theta_\alpha + \mathbb{Q})$ are finite.
>
> **(c) Sharp Two-Part Obstruction to Linear Retraction (Zero Cover-Up!):** Inside the rank-$1$ space $V = \mathbb{Q} + \mathbb{Q}\sqrt{2}$, there exist explicit strictly increasing well-ordered supports $E_{\mathrm{S1}}, E_{\mathrm{S2}} \subset (0, 1)$ of order type $\omega$ ($\nearrow 1$) such that:
> - **Obstruction S-1 (Unbounded Diophantine Relations):** For EVERY $\mathbb{Q}$-linear retraction $\phi : V \to \mathbb{Q}$ fixing $\mathbb{Q}$ (necessarily $\phi(\sqrt{2}) = q \neq \sqrt{2}$), $\inf_{\gamma \in E_{\mathrm{S1}}} \phi(\gamma) = -\infty$ (violating BOTH `(R1)` AND boundedness below / `(R2)`!);
> - **Obstruction S-2 (Bounded Compensating Anti-Well-Ordered Oscillations):** Every $\gamma \in E_{\mathrm{S2}}$ has bounded irrational coordinate $|q_{\sqrt{2}}(\gamma)| = 1 - \frac{1}{m} < 1$, so **`(R1)` HOLDS for EVERY $\varepsilon > 0$**, yet for **EVERY** $\mathbb{Q}$-linear retraction $\phi : V \to \mathbb{Q}$ fixing $\mathbb{Q}$ ($\Delta := \phi(\sqrt{2}) - \sqrt{2} \neq 0$), $\phi(E_{\mathrm{S2}})$ contains an **infinite strictly decreasing sequence** (for all $m > 3/|\Delta|$), violating **`(R2)` unconditionally!**

### 2.2 Complete Proof of `Theorem WS-12.2`

#### Proof of Part (a) (Universal `(R1)+(R2)` Sliding)

Perform Steps 1–2 of `Theorem WS-12.1` unchanged (Mac Lane separability, Nakayama separator $h_0$, shift $\mathbf{X} = s^{-B_0}\mathbf{Y}$ so $w_c(y_i^*) \ge 1$ and $F_a, u_j \in \mathcal{O}_{H, w_c}[\mathbf{Y}]$, truncation $\tilde{\mathbf{y}} = P'_{\le T}$ at $T = M + \Gamma_{\max} + 2$). Let $E := \bigcup_{i=1}^n \mathrm{supp}(\tilde y_i) \subseteq [1, T]$ and $D^* := \max(D, c(D - 1))$.

1. **Exact Well-Ordered Gap $\Delta_{\mathrm{all}} > 0$:** For each nonzero polynomial evaluation $G(\tilde{\mathbf{y}})$ ($G \in \{\det J, u_1, \dots, u_m\}$), its support $\mathrm{supp}(G(\tilde{\mathbf{y}})) \subset \mathbb{R}_{\ge 0}$ is well-ordered, hence has a unique smallest element $\eta_G := w_c(G(\tilde{\mathbf{y}}))$; if $|\mathrm{supp}(G(\tilde{\mathbf{y}}))| \ge 2$, the nonempty set $\mathrm{supp}(G(\tilde{\mathbf{y}})) \setminus \{\eta_G\}$ has a unique smallest element $\eta_{G, 2} > \eta_G$, giving a strictly positive gap $\Delta_G := \eta_{G, 2} - \eta_G > 0$ (set $\Delta_G := 1$ if $|\mathrm{supp}(G(\tilde{\mathbf{y}}))| = 1$). Define:
   $$\Delta_{\mathrm{all}} \;:=\; \min\Bigl(\{1, \Delta_{\det J}\} \cup \{\Delta_{u_j} : 1 \le j \le m\} \cup \{|\gamma_j - \gamma_k| : \gamma_j \neq \gamma_k\}\Bigr) \;>\; 0.$$
   Choose $\varepsilon > 0$ so that $\delta := D^* \varepsilon \le \frac{1}{4}\Delta_{\mathrm{all}} \le \frac{1}{4}$ (so $\varepsilon \le \frac{1}{4}$ as well), and take $\phi : V_E \to \mathbb{Q}$ satisfying `(R1)+(R2)` for this $\varepsilon$.

2. **Exact Finite-Fiber Regrouping via Neumann's Lemma (1949):** For each $i$, write $\tilde y_i = \sum_{\gamma \in E} c_{i, \gamma} s^\gamma$ ($c_{i, \gamma} \in K_0$) and define
   $$y_{i, \phi} \;:=\; \sum_{q \in \phi(E)} \Bigl(\sum_{\substack{\gamma \in E \\ \phi(\gamma) = q}} c_{i, \gamma}\Bigr) s^q \;\in\; H.$$
   By `(R2)`, $\phi(E)$ is well-ordered and every inner sum is finite, so $y_{i, \phi} \in H$; by `(R1)`, $\phi(\gamma) > \gamma - \varepsilon \ge \frac{3}{4} > 0$, so $\mathbf{y}_\phi \in \mathfrak{m}_{H, w_c}^n \subset \mathcal{O}_{H, w_c}^n$.  
   Now take ANY polynomial $G(\mathbf{Y}) = \sum_{|\alpha| \le D^*} h_\alpha \mathbf{Y}^\alpha \in \mathcal{O}_{H, w_c}[\mathbf{Y}]$ ($h_\alpha = \sum_{\beta \in S_\alpha} a_{\alpha, \beta} s^\beta \in \mathcal{O}_{H, w_c}$ with $S_\alpha \subset \mathbb{Q}_{\ge 0}$ well-ordered). For each monomial $h_\alpha \mathbf{Y}^\alpha$ of degree $k = |\alpha| \le D^*$:
   - Every term expands over $\Sigma_\alpha := S_\alpha + k \cdot E$, and $\phi$ maps $\beta + \gamma_1 + \dots + \gamma_k \mapsto \beta + \phi(\gamma_1) + \dots + \phi(\gamma_k) \in S_\alpha + k \cdot \phi(E)$.
   - By **B. H. Neumann's combinatorial lemma** (**Neumann 1949**, *Trans. Amer. Math. Soc.* **66**, pp. 202–252), the finite sum $S_\alpha + k \cdot \phi(E)$ of well-ordered sets is well-ordered, AND every $q \in \mathbb{Q}$ has only **finitely many** representations $q = \beta + q_1 + \dots + q_k$ with $(\beta, q_1, \dots, q_k) \in S_\alpha \times \phi(E)^k$.
   - Combining this with finiteness of each fiber $\phi^{-1}(q_r) \cap E$ from `(R2)`, for every $q \in \mathbb{Q}$ there are only **finitely many** tuples $(\beta, \gamma_1, \dots, \gamma_k) \in S_\alpha \times E^k$ with $\phi(\beta + \gamma_1 + \dots + \gamma_k) = q$.
   - Partitioning that finite set of tuples first by the exact sum $\eta = \beta + \gamma_1 + \dots + \gamma_k$ (whose inner sum is precisely $\mathrm{coeff}_{s^\eta}(G(\tilde{\mathbf{y}}))$, vanishing for cancelled $\eta$!) yields the **exact finite-sum regrouping identity in $H$**:
     $$G(\mathbf{y}_\phi) \;=\; \sum_{q \in \mathbb{Q}} \Bigl(\sum_{\substack{\eta \in \mathrm{supp}(G(\tilde{\mathbf{y}})) \\ \phi(\eta) = q}} \mathrm{coeff}_{s^\eta}\bigl(G(\tilde{\mathbf{y}})\bigr)\Bigr) s^q.$$

3. **Uniform Degree-$D^*$ Discrepancy & Exact Lift:** Every $\eta \in \mathrm{supp}(G(\tilde{\mathbf{y}}))$ has the form $\eta = \beta + \gamma_1 + \dots + \gamma_k$ with $\beta \in \mathbb{Q}$, $\gamma_r \in E$, and $k \le D^*$. Since $\phi(\beta) = \beta$:
   $$\bigl|\phi(\eta) - \eta\bigr| \;=\; \Bigl|\sum_{r=1}^k \bigl(\phi(\gamma_r) - \gamma_r\bigr)\Bigr| \;<\; k \varepsilon \;\le\; D^* \varepsilon \;=\; \delta \;\le\; \frac{1}{4}\Delta_{\mathrm{all}}.$$
   Therefore:
   - On $F_a$: every $\eta \in \mathrm{supp}(F_a(\tilde{\mathbf{y}}))$ has $\eta > T$, so $\phi(\eta) > T - \delta \implies w_c(F_a(\mathbf{y}_\phi)) > T - \delta$.
   - On $G \in \{\det J, u_1, \dots, u_m\}$: the winning exponent $\eta_G$ maps to $\phi(\eta_G) < \eta_G + \delta$, whereas every other exponent $\eta \in \mathrm{supp}(G(\tilde{\mathbf{y}})) \setminus \{\eta_G\}$ satisfies $\eta \ge \eta_G + \Delta_{\mathrm{all}}$, so $\phi(\eta) > \eta_G + \Delta_{\mathrm{all}} - \delta \ge \eta_G + 3\delta > \phi(\eta_G) + 2\delta$. Hence $\phi(\eta_G)$ is STILL the **unique** minimum exponent with **no fiber collision** at $\phi(\eta_G)$:
     $$w_c(G(\mathbf{y}_\phi)) \;=\; \phi(\eta_G) \;\in\; (\eta_G - \delta, \eta_G + \delta), \qquad \mathrm{lc}_{w_c}(G(\mathbf{y}_\phi)) \;=\; \mathrm{lc}_{w_c}(G(P')) \;\in\; K_0^\times!$$
   - In particular, whenever $w_c(u_j(P')) = w_c(u_k(P'))$, we have $\eta_{u_j} = \eta_{u_k}$ in $V_E$, so $\phi(\eta_{u_j}) = \phi(\eta_{u_k})$ **identically**, preserving exact coarse ties AND fine $v_t$-comparisons!
   - Applying Multivariate Newton–Hensel exactly as in Step 5 of `Theorem WS-12.1` lifts $\mathbf{y}_\phi$ to $Q' \in W'(H)$ with $Q = s^{-B_0} Q' \in W(H)$ satisfying $(H, v) \models \psi(Q)$. $\blacksquare$

#### Proof of Part (b) (Verification of Classes (b1), (b2), (b3))

- **(b1):** Already proved in `Theorem WS-12.1` (every finite union of rigid rational translates of well-ordered sets is well-ordered with fiber size bounded by the number of cosets).
- **(b2):** Let $B_\Lambda := \max(1, \sup\{|\lambda| : \lambda \in \bigcup_{u=1}^r \Lambda_u\}) < \infty$. Since $\theta_u > 0$ for each $u = 1, \dots, r$, choose $q_u \in \mathbb{Q}$ with $0 < |q_u - \theta_u| < \min\bigl(\frac{\theta_u}{2},\, \frac{\varepsilon}{2 r B_\Lambda}\bigr)$ and define $\phi(\lambda_0 + \sum_{u=1}^r \lambda_u \theta_u) := \lambda_0 + \sum_{u=1}^r \lambda_u q_u$. Then:
  1. For every $\gamma = \lambda_0 + \sum_{u=1}^r \lambda_u \theta_u \in E$, $|\phi(\gamma) - \gamma| \le \sum_{u=1}^r |\lambda_u| \cdot |q_u - \theta_u| \le \frac{\varepsilon}{2} < \varepsilon$ (`(R1)`!).
  2. Since $q_u > \frac{\theta_u}{2} > 0$ and each $\Lambda_u$ is well-ordered, each scaled set $q_u \Lambda_u \subset \mathbb{Q}$ is well-ordered! By **Neumann (1949)**, $\Lambda_0 + \sum_{u=1}^r q_u \Lambda_u$ is well-ordered and every $q \in \mathbb{Q}$ has only finitely many representations $q = \lambda_0 + \sum_{u=1}^r q_u \lambda_u$ with $(\lambda_0, \dots, \lambda_r) \in \Lambda_0 \times \prod_u \Lambda_u$. Because $\{1, \theta_1, \dots, \theta_r\}$ is a $\mathbb{Q}$-basis of $V_E$, distinct $\gamma \in E$ correspond to distinct tuples $(\lambda_0, \dots, \lambda_r)$, so $\phi(E)$ is well-ordered with **finite fibers** (`(R2)`!).
- **(b3) (Immediate-Successor Interval Retraction):** Decompose $E$ into disjoint coset slices:
  $$E \;=\; (E \cap \mathbb{Q}) \;\sqcup\; \bigsqcup_{j=1}^N E_{\alpha_j} \;\sqcup\; E_{\mathrm{fin}}, \qquad E_{\mathrm{fin}} \;:=\; \bigsqcup_{\alpha \in I \setminus \{\alpha_1, \dots, \alpha_N\}} E_\alpha,$$
  where $E_\alpha := E \cap (\theta_\alpha + \mathbb{Q})$, each $E_{\alpha_j}$ ($1 \le j \le N$) is infinite (and well-ordered), and every $E_\alpha \subset E_{\mathrm{fin}}$ is **finite** and nonempty. Because $\{\theta_\alpha + \mathbb{Q}\}_{\alpha \in I}$ is $\mathbb{Q}$-linearly independent in $\mathbb{R}/\mathbb{Q}$, $\{1\} \cup \{\theta_\alpha : \alpha \in I\}$ is a $\mathbb{Q}$-basis of $V_E$, so we may choose $\phi(\theta_\alpha) \in \mathbb{Q}$ **independently** for each $\alpha \in I$!
  1. For each $j = 1, \dots, N$, choose any $\phi(\theta_{\alpha_j}) \in (\theta_{\alpha_j}, \theta_{\alpha_j} + \frac{\varepsilon}{2}) \cap \mathbb{Q}$. Then $\phi(E_{\alpha_j}) = E_{\alpha_j} + (\phi(\theta_{\alpha_j}) - \theta_{\alpha_j})$ is a rigid translate of the well-ordered set $E_{\alpha_j}$, hence well-ordered with fiber size $1$.
  2. Since $E_{\mathrm{fin}} \subseteq E$ is well-ordered, every non-maximal element $\gamma \in E_{\mathrm{fin}}$ has a unique **immediate successor** $\gamma^+ := \min\{\gamma' \in E_{\mathrm{fin}} : \gamma' > \gamma\} > \gamma$ (if $\gamma = \max E_{\mathrm{fin}}$, set $\gamma^+ := \gamma + \frac{\varepsilon}{2}$). For each $\alpha \in I \setminus \{\alpha_1, \dots, \alpha_N\}$, because $E_\alpha$ is **finite**, the margin
     $$\varepsilon_\alpha \;:=\; \min\Bigl(\Bigl\{\frac{\varepsilon}{2}\Bigr\} \cup \bigl\{\gamma^+ - \gamma : \gamma \in E_\alpha\bigr\}\Bigr) \;>\; 0$$
     is strictly positive! Choose $\phi(\theta_\alpha) \in (\theta_\alpha, \theta_\alpha + \varepsilon_\alpha) \cap \mathbb{Q}$. Then for EVERY $\gamma = \theta_\alpha + q \in E_\alpha$, we have $\gamma < \phi(\gamma) = \phi(\theta_\alpha) + q < \gamma + \varepsilon_\alpha \le \min(\gamma + \frac{\varepsilon}{2}, \gamma^+)$. Consequently, for ANY $\gamma_1 < \gamma_2$ in $E_{\mathrm{fin}}$, we have $\gamma_1^+ \le \gamma_2$ and hence
     $$\phi(\gamma_1) \;<\; \gamma_1^+ \;\le\; \gamma_2 \;<\; \phi(\gamma_2)!$$
     Thus $\phi|_{E_{\mathrm{fin}}}$ is **strictly order-preserving** (of arbitrary ordinal type!), so $\phi(E_{\mathrm{fin}})$ is well-ordered with fiber size $1$.
  3. Combining all $N + 2$ pieces, $\phi(E) = (E \cap \mathbb{Q}) \cup \bigcup_{j=1}^N \phi(E_{\alpha_j}) \cup \phi(E_{\mathrm{fin}})$ is a finite union of well-ordered sets (hence well-ordered!), every fiber $\phi^{-1}(q) \cap E$ has size $\le N + 2$, and $\sup_{\gamma \in E} |\phi(\gamma) - \gamma| \le \frac{\varepsilon}{2} < \varepsilon$. $\blacksquare$

#### Proof of Part (c) (Exact Construction of Obstructions S-1 & S-2)

Let $I_m^+ := \bigl(1 - \frac{1}{m^2},\, 1 - \frac{1}{m^2} + \frac{1}{4m^3}\bigr)$ and $I_m^- := \bigl(1 - \frac{1}{m^2} + \frac{1}{2m^3},\, 1 - \frac{1}{m^2} + \frac{3}{4m^3}\bigr)$ for every integer $m \ge 2$. Since
$$\Bigl(1 - \frac{1}{(m+1)^2}\Bigr) - \Bigl(1 - \frac{1}{m^2} + \frac{3}{4m^3}\Bigr) \;=\; \frac{(5m + 3)(m - 1)}{4 m^3 (m + 1)^2} \;>\; 0 \qquad (\forall m \ge 2),$$
the intervals satisfy $I_2^+ < I_2^- < I_3^+ < I_3^- < \cdots \nearrow 1$, so any choice of one point in each interval produces a strictly increasing sequence of order type $\omega$! Let $\phi : \mathbb{Q} + \mathbb{Q}\sqrt{2} \to \mathbb{Q}$ be ANY $\mathbb{Q}$-linear retraction fixing $\mathbb{Q}$, uniquely determined by $q := \phi(\sqrt{2}) \in \mathbb{Q}$, with nonzero error $\Delta := q - \sqrt{2} \neq 0$.

- **Obstruction S-1 (Unbounded Diophantine Relations):** Because $\sqrt{2} \notin \mathbb{Q}$, the fractional parts $\{k \sqrt{2} \bmod 1 : k \ge m\}$ and $\{-k \sqrt{2} \bmod 1 : k \ge m\}$ are dense in $[0, 1]$ for every $m \ge 2$. Pick integers $k_m^+, k_m^- \ge m$ such that
  $$\alpha_m^+ \;:=\; k_m^+ \sqrt{2} - \lfloor k_m^+ \sqrt{2} \rfloor \;\in\; I_m^+, \qquad \alpha_m^- \;:=\; \lceil k_m^- \sqrt{2} \rceil - k_m^- \sqrt{2} \;\in\; I_m^-,$$
  and set $E_{\mathrm{S1}} := \{\alpha_m^+, \alpha_m^- : m \ge 2\}$. Then:
  - If $\Delta < 0$: $\phi(\alpha_m^+) = \alpha_m^+ + k_m^+ \Delta < 1 - m|\Delta| \to -\infty$ as $m \to \infty$;
  - If $\Delta > 0$: $\phi(\alpha_m^-) = \alpha_m^- - k_m^- \Delta < 1 - m\Delta \to -\infty$ as $m \to \infty$.
  Thus **every** retraction $\phi$ sends $E_{\mathrm{S1}}$ to an unbounded-below set (violating BOTH `(R1)` and `(R2)`!).

- **Obstruction S-2 (Bounded Compensating Anti-Well-Ordered Oscillations):** For each $m \ge 2$, choose $r_m^+, r_m^- \in \mathbb{Q}$ such that
  $$\gamma_m^+ \;:=\; r_m^+ + \Bigl(1 - \frac{1}{m}\Bigr)\sqrt{2} \;\in\; I_m^+, \qquad \gamma_m^- \;:=\; r_m^- - \Bigl(1 - \frac{1}{m}\Bigr)\sqrt{2} \;\in\; I_m^-,$$
  and set $E_{\mathrm{S2}} := \{\gamma_m^+, \gamma_m^- : m \ge 2\}$. Every $\gamma \in E_{\mathrm{S2}}$ has irrational coefficient $\pm(1 - \frac{1}{m})$ bounded strictly by $1$, so $|\phi(\gamma) - \gamma| < |\Delta|$ everywhere — hence **`(R1)` holds for EVERY $\varepsilon > 0$** (just take $|q - \sqrt{2}| < \varepsilon$)!  
  Yet notice that for both signs $\sigma \in \{+, -\}$, we have $\gamma_{m+1}^\sigma - \gamma_m^\sigma < \bigl(1 - \frac{1}{(m+1)^2} + \frac{3}{4(m+1)^3}\bigr) - \bigl(1 - \frac{1}{m^2}\bigr) < \frac{3}{m^2(m+1)}$. Now evaluate $\phi(\gamma_m^\sigma) = \gamma_m^\sigma + \sigma(1 - \frac{1}{m})\Delta$:
  - **If $\Delta < 0$:** Take $\sigma = +$ and write $|\Delta| = -\Delta > 0$. For EVERY $m > 3 / |\Delta|$:
    $$\phi(\gamma_m^+) - \phi(\gamma_{m+1}^+) \;=\; \frac{|\Delta|}{m(m + 1)} - (\gamma_{m+1}^+ - \gamma_m^+) \;>\; \frac{m|\Delta| - 3}{m^2(m + 1)} \;>\; 0!$$
  - **If $\Delta > 0$:** Take $\sigma = -$ (so $-\Delta = -|\Delta|$). For EVERY $m > 3 / |\Delta|$:
    $$\phi(\gamma_m^-) - \phi(\gamma_{m+1}^-) \;=\; \frac{|\Delta|}{m(m + 1)} - (\gamma_{m+1}^- - \gamma_m^-) \;>\; \frac{m|\Delta| - 3}{m^2(m + 1)} \;>\; 0!$$
  Hence for **EVERY** $\mathbb{Q}$-linear retraction $\phi : \mathbb{Q} + \mathbb{Q}\sqrt{2} \to \mathbb{Q}$ fixing $\mathbb{Q}$, $\phi(E_{\mathrm{S2}})$ contains an infinite strictly decreasing sequence, breaking `(R2)` unconditionally! $\blacksquare$

---

## §3. Mission WS-12B: Char-$2$ Smooth Del Pezzo Degree $4$ Wound-Unipotent Torsors (`Theorem WS-12.3`)

We now attack the SOLE remaining case from Wave 11 `Theorem WS-11.3(4)(b)` for smooth char-$2$ del Pezzo surfaces of degree $4$ over $H = K_0((s^{\mathbb{Q}}))$ ($K_0 = \mathbb{F}_2((t))$): the Kronecker normal form of **I. Dolgachev & A. Duncan (2018)** (*Algebra & Number Theory* **12**(1), 99–130),
$$S \;:\; \begin{cases}
Q_1 \;=\; a_0 X_0^2 + a_1 X_1^2 + a_2 X_2^2 + b_1 Y_1^2 + b_2 Y_2^2 + X_0 Y_1 + X_1 Y_2 \;=\; 0, \\
Q_2 \;=\; c_0 X_0^2 + c_1 X_1^2 + c_2 X_2^2 + d_1 Y_1^2 + d_2 Y_2^2 + X_1 Y_1 + X_2 Y_2 \;=\; 0
\end{cases} \;\subset\; \mathbb{P}^4_H,$$
with $a_i, b_i, c_i, d_i \in H$ (allowing arbitrary accumulating-support $a_{\sqrt{2}}$-coefficients AND arbitrary non-split discriminant Arf invariant $\Delta(\tau_0) \notin \wp(L)$!), and $W := \{Y_1 = Y_2 = 0\} \cong \mathbb{P}^2_H$.

### 3.1 Exact Invariants & Uniform Point-Independent Pole Bound

Since $[H : H^2] = 2$ with $2$-basis $\{1, t\}$ (and identically $[H_{\mathbb{R}} : H_{\mathbb{R}}^2] = 2$ with the same $2$-basis $\{1, t\}$), write uniquely
$$a_i \;=\; \alpha_i^2 + t \beta_i^2, \qquad c_i \;=\; \gamma_i^2 + t \delta_i^2 \qquad (\alpha_i, \beta_i, \gamma_i, \delta_i \in H,\; i = 0, 1, 2),$$
and form the $4 \times 3$ matrix $M_W \in \mathrm{Mat}_{4 \times 3}(H)$ with rows $(\alpha_0, \alpha_1, \alpha_2)$, $(\beta_0, \beta_1, \beta_2)$, $(\gamma_0, \gamma_1, \gamma_2)$, $(\delta_0, \delta_1, \delta_2)$, defining four linear forms $L_1, L_2, L_3, L_4 \in H[X_0, X_1, X_2]$ so that
$$a_0 X_0^2 + a_1 X_1^2 + a_2 X_2^2 \;=\; L_1(\mathbf{X})^2 + t L_2(\mathbf{X})^2, \qquad c_0 X_0^2 + c_1 X_1^2 + c_2 X_2^2 \;=\; L_3(\mathbf{X})^2 + t L_4(\mathbf{X})^2.$$
- **Linear Transfer on $W$:** For any field $F \in \{H, H_{\mathbb{R}}\}$ with $F = F^2 \oplus t F^2$, a nonzero $\mathbf{x} \in F^3$ satisfies $Q_1(\mathbf{x}, 0, 0) = Q_2(\mathbf{x}, 0, 0) = 0 \iff L_1(\mathbf{x}) = L_2(\mathbf{x}) = L_3(\mathbf{x}) = L_4(\mathbf{x}) = 0 \iff \mathrm{rank}_H(M_W) \le 2$. Hence $(S \cap W)(H_{\mathbb{R}}) \neq \emptyset \iff (S \cap W)(H) \neq \emptyset$!
- **Assume $(S \cap W)(H) = \emptyset$.** Then $\mathrm{rank}_H(M_W) = 3$ and $(S \cap W)(H_{\mathbb{R}}) = \emptyset$, so every $P = [x_0^* : x_1^* : x_2^* : y_1^* : y_2^*] \in S(H_{\mathbb{R}})$ has $(y_1^*, y_2^*) \neq (0, 0)$. Define the three intrinsic rational invariants of $S$:
  $$K_W \;:=\; \min\Bigl\{\max\bigl(0,\, -w_c(C^{-1})\bigr) : C \text{ is a } 3 \times 3 \text{ invertible submatrix of } M_W\Bigr\} \;\in\; \mathbb{Q}_{\ge 0},$$
  $$C_{bd} \;:=\; \min\bigl(0,\, w_c(b_1),\, w_c(b_2),\, w_c(d_1),\, w_c(d_2)\bigr) \;\in\; \mathbb{Q}_{\le 0},$$
  $$r_{\mathrm{sym}} \;:=\; \max\Bigl(0,\; -\min_{i=0,1,2}\bigl(w_c(a_i),\, w_c(c_i)\bigr)\Bigr) \;\in\; \mathbb{Q}_{\ge 0},$$
  where for a matrix $A = (a_{jk})$, $w_c(A) := \min_{j, k} w_c(a_{jk})$. Note that the projective Kronecker $H$-isomorphism
  $$\sigma \;:\; (X_0, X_1, X_2, Y_1, Y_2) \;\longmapsto\; (X_2, X_1, X_0, Y_2, Y_1), \qquad (Q_1, Q_2) \;\longmapsto\; (Q_2, Q_1)$$
  preserves the Kronecker normal form (swapping $X_0 Y_1 + X_1 Y_2 \leftrightarrow X_1 Y_1 + X_2 Y_2$) AND leaves all three invariants $K_W, C_{bd}, r_{\mathrm{sym}}$ **strictly invariant**!

> **Lemma WS-12.3a (Exact $w_c$-Orthogonality & Uniform $P$-Independent Pole Bound).**  
> Assume $(S \cap W)(H) = \emptyset$. For **EVERY** $P = [x_0^* : x_1^* : x_2^* : 1 : \lambda^*] \in S(H_{\mathbb{R}})$ with $w_c(\lambda^*) \ge 0$, the affine $X$-valuation $B_X(P) := \min(w_c(x_0^*), w_c(x_1^*), w_c(x_2^*))$ obeys the **uniform point-independent lower bound**:
> $$B_X(P) \;\ge\; B_S \;:=\; \min(-2 K_W,\; C_{bd}) \;\in\; \mathbb{Q}_{\le 0}.$$

**Proof.**
1. **Exact $w_c$-Orthogonality of $\{1, t\}$ over $H_{\mathbb{R}}^2$:** For any $u, v \in H_{\mathbb{R}}$, we claim $w_c(u^2 + t v^2) = 2 \min(w_c(u), w_c(v))$. Indeed, if $w_c(u) \neq w_c(v)$ this is immediate from the ultrametric triangle inequality; if $w_c(u) = w_c(v) = \gamma$, writing $u = u_0 s^\gamma + (\text{higher})$ and $v = v_0 s^\gamma + (\text{higher})$ ($u_0, v_0 \in K_0^\times$), the $s^{2\gamma}$-coefficient of $u^2 + t v^2$ is $u_0^2 + t v_0^2 \neq 0$ because $v_t(u_0^2) = 2 v_t(u_0)$ is even whereas $v_t(t v_0^2) = 1 + 2 v_t(v_0)$ is odd!
2. Let $C \in \mathrm{GL}_3(H)$ be a $3 \times 3$ submatrix of $M_W$ achieving $K_W$, with corresponding row vector $\mathbf{v}_C(\mathbf{x}^*) = C \mathbf{x}^*$. Then $\mathbf{x}^* = C^{-1} \mathbf{v}_C(\mathbf{x}^*)$, so $B_X(P) = w_c(\mathbf{x}^*) \ge w_c(C^{-1}) + w_c(\mathbf{v}_C(\mathbf{x}^*)) \ge -K_W + \min_{1 \le r \le 4} w_c(L_r(\mathbf{x}^*))$, whence $\min_{1 \le r \le 4} w_c(L_r(\mathbf{x}^*)) \le B_X(P) + K_W$.
3. By Step 1, $\min\bigl(w_c(\sum a_i (x_i^*)^2),\, w_c(\sum c_i (x_i^*)^2)\bigr) = 2 \min_{1 \le r \le 4} w_c(L_r(\mathbf{x}^*)) \le 2 B_X(P) + 2 K_W$.
4. Conversely, from $Q_1(P) = Q_2(P) = 0$ and $w_c(\lambda^*) \ge 0$, both $\sum a_i (x_i^*)^2 = x_0^* + \lambda^* x_1^* + b_1 + b_2 (\lambda^*)^2$ and $\sum c_i (x_i^*)^2 = x_1^* + \lambda^* x_2^* + d_1 + d_2 (\lambda^*)^2$ have $w_c \ge \min(B_X(P), C_{bd})$.
5. Combining Steps 3–4 yields $\min(B_X(P), C_{bd}) \le 2 B_X(P) + 2 K_W$. If $B_X(P) \ge C_{bd}$, then $B_X(P) \ge B_S$ trivially; if $B_X(P) < C_{bd}$, then $B_X(P) \le 2 B_X(P) + 2 K_W \implies B_X(P) \ge -2 K_W \ge B_S$. $\blacksquare$

### 3.2 Exact Char-$2$ Geometric-Telescoping Lift & 100% Good-$W$-Reduction Closure

For any $\lambda^* \in \mathcal{O}_{H_{\mathbb{R}}, w_c}$, define its **irrational perturbation depth**
$$\alpha_{\mathrm{irr}}(\lambda^*) \;:=\; \min\bigl(\mathrm{supp}(\lambda^*) \setminus \mathbb{Q}\bigr) \;\in\; (0, +\infty]$$
(with $\alpha_{\mathrm{irr}}(\lambda^*) := +\infty$ if $\lambda^* \in H$; note that $\alpha_{\mathrm{irr}}(\lambda^*) > 0$ ALWAYS when $w_c(\lambda^*) \ge 0$, because $0 \in \mathbb{Q}$ is rational and $\mathrm{supp}(\lambda^*) \setminus \mathbb{Q} \subset (0, +\infty)$ is well-ordered!). Define the **surface threshold**:
$$\Theta_S \;:=\; \max\Bigl(r_{\mathrm{sym}} - B_S,\; \frac{r_{\mathrm{sym}} - C_{bd}}{2}\Bigr) \;\in\; \mathbb{Q}_{\ge 0}.$$

> **Theorem WS-12.3 (Char-$2$ Del Pezzo Degree $4$ Wound-Unipotent Torsor Lifting Theorem).**  
> Let $S / H$ be a smooth char-$2$ del Pezzo surface of degree $4$ in Dolgachev–Duncan Kronecker normal form with $(S \cap W)(H) = \emptyset$. Suppose there exists $P = [x_0^* : x_1^* : x_2^* : y_1^* : y_2^*] \in S(H_{\mathbb{R}})$ whose normalized base coordinate $\lambda^* \in \{y_2^*/y_1^*,\, y_1^*/y_2^*\} \cap \mathcal{O}_{H_{\mathbb{R}}, w_c}$ satisfies
> $$\alpha_{\mathrm{irr}}(\lambda^*) \;>\; \Theta_S$$
> (with **ZERO** restriction on the support of $x_0^*, x_1^*, x_2^*$, or on $\mathrm{supp}(\lambda^*) \cap [\alpha_{\mathrm{irr}}(\lambda^*), \infty)$ — including unbounded Diophantine points violating `WS-12.1` and `WS-12.2`!).  
> Then there exists an $H$-rational base point $\lambda \in \mathcal{O}_{H, w_c}$ such that the $H$-defined fiber curve $E_\lambda \subset S$ satisfies $E_\lambda(H_{\mathbb{R}}) \neq \emptyset$, and hence by Wave-7 `Theorem 7A` (unconditional all-curve transfer for $H \preceq_\exists H_{\mathbb{R}}$), **$S(H) \neq \emptyset$**!

**Proof.** Applying the Kronecker symmetry $\sigma$ if $y_1^* = 0$ or $w_c(y_2^*/y_1^*) < 0$ (which leaves $K_W, C_{bd}, r_{\mathrm{sym}}, B_S, \Theta_S$ invariant!), we may assume $P = [x_0^* : x_1^* : x_2^* : 1 : \lambda^*]$ with $w_c(\lambda^*) \ge 0$ and $\alpha := \alpha_{\mathrm{irr}}(\lambda^*) > \Theta_S$. If $\lambda^* \in H$, then $P \in E_{\lambda^*}(H_{\mathbb{R}})$ directly and `Thm. 7A` gives $S(H) \neq \emptyset$.

Otherwise $\alpha \in (\Theta_S, +\infty)$. Truncate $\lambda^*$ strictly below $\alpha$:
$$\lambda \;:=\; \sum_{\substack{\gamma \in \mathrm{supp}(\lambda^*) \\ \gamma < \alpha}} c_\gamma s^\gamma \;\in\; \mathcal{O}_{H, w_c}, \qquad \delta \;:=\; \lambda^* - \lambda \;\in\; H_{\mathbb{R}} \quad \text{with } w_c(\delta) = \alpha > \Theta_S \ge 0.$$
Fix $X_2 := x_2^*$ and seek $(X_0, X_1) = (x_0^* + u, x_1^* + v) \in H_{\mathbb{R}}^2$ on the $H$-defined fiber $E_\lambda(H_{\mathbb{R}})$. Expanding $Q_1(x_0^* + u, x_1^* + v, x_2^*, 1, \lambda) = 0$ and $Q_2(x_0^* + u, x_1^* + v, x_2^*, 1, \lambda) = 0$ in characteristic $2$ (using $(x + u)^2 = x^2 + u^2$, $\lambda = \lambda^* + \delta$, $\lambda^2 = (\lambda^*)^2 + \delta^2$, and subtracting $Q_1(P) = Q_2(P) = 0$) produces the **EXACT** $2 \times 2$ system:
$$\begin{pmatrix} 1 & \lambda \\ 0 & 1 \end{pmatrix} \begin{pmatrix} u \\ v \end{pmatrix} + \begin{pmatrix} a_0 u^2 + a_1 v^2 \\ c_0 u^2 + c_1 v^2 \end{pmatrix} \;=\; \begin{pmatrix} e_1 \\ e_2 \end{pmatrix}, \qquad \begin{pmatrix} e_1 \\ e_2 \end{pmatrix} \;:=\; \begin{pmatrix} \delta x_1^* + b_2 \delta^2 \\ \delta x_2^* + d_2 \delta^2 \end{pmatrix}.$$
Crucially, the linear matrix $J_{X_0, X_1}(\lambda) = \begin{pmatrix} 1 & \lambda \\ 0 & 1 \end{pmatrix}$ is **UNIMODULAR** ($\det = 1$, self-inverse in char $2$, with entries in $\mathcal{O}_{H, w_c}$!). Multiplying on the left by $\begin{pmatrix} 1 & \lambda \\ 0 & 1 \end{pmatrix}$ rewrites the system as the exact fixed-point equation
$$\mathbf{w} \;=\; \mathbf{w}_0 + T(\mathbf{w}), \qquad \mathbf{w}_0 \;:=\; \begin{pmatrix} e_1 + \lambda e_2 \\ e_2 \end{pmatrix}, \qquad T\begin{pmatrix} u \\ v \end{pmatrix} \;:=\; \begin{pmatrix} (a_0 + \lambda c_0) u^2 + (a_1 + \lambda c_1) v^2 \\ c_0 u^2 + c_1 v^2 \end{pmatrix}.$$
1. **Exact Initial Margin $\eta > 0$:** By `Lemma WS-12.3a`, $w_c(x_1^*), w_c(x_2^*) \ge B_S$, so $w_c(e_1), w_c(e_2) \ge \min(\alpha + B_S,\, 2\alpha + C_{bd})$. Since $w_c(\lambda) \ge 0$, $w_c(\mathbf{w}_0) \ge \min(\alpha + B_S,\, 2\alpha + C_{bd})$. Because $\alpha > \Theta_S = \max\bigl(r_{\mathrm{sym}} - B_S,\, \frac{r_{\mathrm{sym}} - C_{bd}}{2}\bigr)$, we have
   $$\eta \;:=\; w_c(\mathbf{w}_0) - r_{\mathrm{sym}} \;>\; 0!$$
2. **Exact Char-$2$ Additive-Squaring Geometric Telescoping:** Since $w_c(a_0 + \lambda c_0), w_c(a_1 + \lambda c_1), w_c(c_0), w_c(c_1) \ge -r_{\mathrm{sym}}$, every $\mathbf{w} \in H_{\mathbb{R}}^2$ satisfies $w_c(T(\mathbf{w})) \ge 2 w_c(\mathbf{w}) - r_{\mathrm{sym}}$. Defining $\mathbf{w}_{k+1} := T(\mathbf{w}_k)$ for $k \ge 0$, induction immediately yields
   $$w_c(\mathbf{w}_k) \;\ge\; r_{\mathrm{sym}} + 2^k \eta \;\longrightarrow\; +\infty \qquad (k \to \infty)!$$
3. **Exact Hahn Convergence & Solution on $E_\lambda(H_{\mathbb{R}})$:** Because $w_c(\mathbf{w}_k) \to +\infty$, for every $\gamma \in \mathbb{R}$ only finitely many $\mathbf{w}_k$ have any support $\le \gamma$; hence $\bigcup_{k=0}^\infty \mathrm{supp}(\mathbf{w}_k)$ is well-ordered and every coefficient at $s^\gamma$ is a finite sum, defining an **EXACT** Hahn vector $\mathbf{w} = (u, v)^T := \sum_{k=0}^\infty \mathbf{w}_k \in H_{\mathbb{R}}^2$. Because squaring in char $2$ is additive on infinite Hahn series with valuations $\to +\infty$ ($\bigl(\sum_k f_k\bigr)^2 = \sum_k f_k^2$ coefficient-by-coefficient since all cross terms carry factor $2 = 0$!), $T$ satisfies $T\bigl(\sum_{k=0}^\infty \mathbf{w}_k\bigr) = \sum_{k=0}^\infty T(\mathbf{w}_k) = \sum_{k=1}^\infty \mathbf{w}_k$, giving
   $$\mathbf{w}_0 + T(\mathbf{w}) \;=\; \mathbf{w}_0 + \sum_{k=1}^\infty \mathbf{w}_k \;=\; \mathbf{w}!$$
   Thus $[x_0^* + u : x_1^* + v : x_2^* : 1 : \lambda] \in E_\lambda(H_{\mathbb{R}})$, and Wave-7 `Theorem 7A` yields $E_\lambda(H) \neq \emptyset \implies S(H) \neq \emptyset$. $\blacksquare$

> **Corollary WS-12.3b (100% Unconditional Closure of Good-$W$-Reduction Smooth Char-$2$ Del Pezzo Surfaces of Degree $4$).**  
> Let $S / H$ be ANY smooth char-$2$ del Pezzo surface of degree $4$ in Dolgachev–Duncan Kronecker normal form such that all coefficients $a_i, b_i, c_i, d_i$ lie in $\mathcal{O}_{H, w_c}$ AND the mod-$\mathfrak{m}_{w_c}$ reduction satisfies $(S \cap W)(K_0) \pmod{\mathfrak{m}_{w_c}} = \emptyset$ (with arbitrary accumulating-support $a_{\sqrt{2}}$-coefficients in $\mathcal{O}_{H, w_c}$ and arbitrary non-split discriminant Arf invariant $\Delta(\tau_0) \notin \wp(L)$!). Then
> $$S(H_{\mathbb{R}}) \neq \emptyset \;\Longleftrightarrow\; S(H) \neq \emptyset$$
> holds **UNCONDITIONALLY** (even if every $H_{\mathbb{R}}$-point has unbounded Diophantine Obstruction S-1 or S-2 support!).

**Proof.** By the exact $w_c$-orthogonality of $\{1, t\}$ over $H^2$, $w_c(a_i) = 2\min(w_c(\alpha_i), w_c(\beta_i)) \ge 0$ and $w_c(c_i) = 2\min(w_c(\gamma_i), w_c(\delta_i)) \ge 0$ force every entry of $M_W$ into $\mathcal{O}_{H, w_c}$. Reducing mod $\mathfrak{m}_{w_c}$ yields $\overline{a}_i = \overline{\alpha}_i^2 + t\overline{\beta}_i^2$, $\overline{c}_i = \overline{\gamma}_i^2 + t\overline{\delta}_i^2$ in $K_0 = K_0^2 \oplus t K_0^2$, so $(S \cap W)(K_0) \pmod{\mathfrak{m}_{w_c}} = \emptyset \iff \mathrm{rank}_{K_0}(\overline{M}_W) = 3 \iff$ some $3 \times 3$ submatrix $C$ of $M_W$ satisfies $w_c(\det C) = 0 \implies C \in \mathrm{GL}_3(\mathcal{O}_{H, w_c}) \implies K_W = 0$. Since $r_{\mathrm{sym}} = 0$ and $C_{bd} = 0$ as well, we get $B_S = 0$ and **$\Theta_S = 0$**! For EVERY $P \in S(H_{\mathbb{R}})$, the normalized coordinate $\lambda^* \in \mathcal{O}_{H_{\mathbb{R}}, w_c}$ automatically satisfies $\alpha_{\mathrm{irr}}(\lambda^*) > 0 = \Theta_S$, so `Theorem WS-12.3` yields $S(H) \neq \emptyset$! $\blacksquare$

### 3.3 Exact 4-Condition Residual Wall for Smooth Char-$2$ Del Pezzo Degree $4$

Combining Wave 11 (`Theorem WS-11.3`) with Wave 12 (`Theorems WS-12.1, WS-12.2, WS-12.3` and `Corollary WS-12.3b`), any smooth char-$2$ del Pezzo surface of degree $4$ over $H$ whose $H \preceq_\exists H_{\mathbb{R}}$ transfer remains open MUST simultaneously satisfy **ALL FOUR** of the following extreme conditions:
1. **Non-Split Arf & Empty $S \cap W$:** Kronecker normal form with $\Delta(\tau_0) \notin \wp(L)$ at every odd-degree root of $F_5$ (so not closed by split-Arf `Thm. WS-11.3(2)`) and $(S \cap W)(H) = \emptyset$;
2. **Bad $W$-Reduction ($\Theta_S > 0$):** Either some coefficient $a_i, b_i, c_i, d_i$ has a $w_c$-pole OR $\mathrm{rank}_{K_0}(\overline{M}_W) \le 2$ ($K_W > 0$) across ALL $H$-isomorphic Kronecker models of $S$;
3. **Low Irrational Perturbation Depth on $\mathbb{P}^1$:** Every $P \in S(H_{\mathbb{R}})$ has normalized base coordinate $\lambda^* \in \mathcal{O}_{H_{\mathbb{R}}, w_c}$ obeying $0 < \alpha_{\mathrm{irr}}(\lambda^*) \le \Theta_S$; AND
4. **Non-Retractable Infinite-Coset Support:** Every $P \in S(H_{\mathbb{R}})$ violates the universal retraction criterion `(R1)+(R2)` of `Theorem WS-12.2` (i.e., exhibits Obstruction S-1 unbounded Diophantine combinations or Obstruction S-2 bounded anti-well-ordered oscillations on $\mathrm{supp}_{\le T}(P')$!).

---

## §4. Exact Zero-Float Verification & Verified Wave-12 Citation Ledger

### 4.1 Exact Zero-Float Verification Summary (`verify_wild_surface_wave12.py`)

Executed under `/opt/homebrew/bin/python3 -W error` (exit code `0`, zero warnings, AST-verified zero `float` literals, zero `float` calls, zero `/` operators):
- **`[PASS 1A]` (`Thm. WS-12.1`):** Wild char-$3$ degree-$5$ surface $X^3 + t Y^3 + a_{\sqrt{2}} X^2 Z^3 + s(X + t Y Z + Z^2) + s^3(1 + t a_{\sqrt{2}}) = 0$ with accumulating $a_{\sqrt{2}} \in H$ and genuine $3$-coset point $P \in V^{\mathrm{sm}}(H_{\mathbb{R}})$ (`QRad` exact arithmetic in $\mathbb{Q}(\sqrt{2}, \sqrt{3})$); verified exact homomorphism commutation $F(\Phi_\phi(\tilde P)) = \Phi_\phi(F(\tilde P))$, lifted to $Q \in V^{\mathrm{sm}}(H)$ ($w_c(F(Q)) \ge 12$), preserving the **EXACT irrational coarse tie** $w_c(g_1(P)) = w_c(g_2(P)) = \sqrt{2} \mapsto \frac{141}{100}$, fine $t$-split $v_t(\mathrm{lc}(g_1)) = 0 < 2 = v_t(\mathrm{lc}(g_2))$, and strict coarse order $w_c(g_2) < w_c(g_3)$.
- **`[PASS 1B]` (`Thm. WS-12.1`):** Reducible singular variety $V = V((X - s Y^2)(X - t), Z - s^2 Y)$ reduced via Mac Lane + Nakayama component separator $h_0 = X - t$ to exact $Q \in W(H) \subset V(H)$ with $h_0(Q) \neq 0$.
- **`[PASS 2A]` (`Thm. WS-12.2` Class b2):** Artin–Schreier defect series $y^* = \sum_{k=1}^6 t^k s^{2 - \sqrt{2}/3^k}$ on char-$3$ wild surface $X^3 - s X - t Y^3 - a_{\sqrt{2}} Y^2 + s^3 = 0$ slid cleanly to $Q \in V(H)$ ($w_c(F(Q)) \ge 12$) for BOTH $q < \sqrt{2}$ and $q > \sqrt{2}$ with strict order preservation and discrepancy $< 10^{-3}$.
- **`[PASS 2B]` (`Thm. WS-12.2` Class b3):** $18$-rank $\mathbb{Q}$-linearly independent support $\{\sqrt{p_k}\}$ of order type $\omega + 3$ retracted strictly monotonically within $\varepsilon = 10^{-3}$ via exact Immediate-Successor Interval Retraction (zero floats, exact `math.isqrt` rational bracketing).
- **`[PASS 2C]` (`Thm. WS-12.2` Obstructions S-1 & S-2):** Verified exact `QRad` construction of $E_{\mathrm{S1}}$ (plunging below $-10$ for both $q = \frac{141}{100} < \sqrt{2}$ and $q = \frac{142}{100} > \sqrt{2}$) AND $E_{\mathrm{S2}}$ (bounded $|q_{\sqrt{2}}| = 1 - \frac{1}{m} < 1$, strictly increasing $\gamma_2^+ < \dots < \gamma_{60}^- < 1$, yet strictly decreasing on $m = 40 \dots 60$ for BOTH $q = \frac{4}{3} < \sqrt{2}$ and $q = \frac{3}{2} > \sqrt{2}$!).
- **`[PASS 3]` (`Thm. WS-12.3` & `Cor. WS-12.3b`):** Globally smooth good-$W$-reduction char-$2$ dP4 with accumulating $a_{\sqrt{2}}$, verified $\det(\overline{C}) = 1 + t \neq 0$ ($K_W = 0, \Theta_S = 0$) and global smoothness invariant $(a_2 c_0 + a_0 c_2)^2 + (a_1 c_2 + a_2 c_1)(a_0 c_1 + a_1 c_0) \neq 0$ ($v_t = 2$); lifted multi-coset irrational point $P$ ($\lambda^* = 1 + t s^{\sqrt{2}/3} + s^{\sqrt{3}/2}$, $x_2^* = 1 + s^{\sqrt{2}/5}$) onto $E_1(H_{\mathbb{R}})$ ($w_c(Q_1), w_c(Q_2) \ge 10$) with exact geometric doubling step valuations $[\frac{1}{3}\sqrt{2}, \frac{2}{3}\sqrt{2}, \frac{4}{3}\sqrt{2}, \frac{8}{3}\sqrt{2}, \ge 11]$!

### 4.2 Verified Wave-12 Citation Ledger (All Checked via `search_web`)

| Citation | Exact Bibliographic Details & Role Verified via `search_web` | Status |
| :--- | :--- | :--- |
| **H. Matsumura (1986)** | *Commutative Ring Theory*, Cambridge Studies in Advanced Mathematics **8**, Cambridge Univ. Press, **Ch. 26, Theorem 26.2** (Mac Lane's separability criterion: linear disjointness from $K^{1/p} \iff$ separable, and every finitely generated subextension is separably generated; used in `Thm. WS-12.1`) | **VERIFIED** |
| **N. Bourbaki (1990)** | *Elements of Mathematics: Algebra II, Chapters 4–7*, Springer, **Chapter V, §15.4** (pp. V.122–V.125, Mac Lane's separability criterion; used in `Thm. WS-12.1`) | **VERIFIED** |
| **N. Bourbaki (1972)** | *Elements of Mathematics: Commutative Algebra*, **Chapter III, §4.5, Corollary 2** (Multivariate Hensel–Newton lemma over complete / Henselian rings; used in `Thms. WS-12.1, WS-12.2`) | **VERIFIED** |
| **B. H. Neumann (1949)** | *On ordered division rings*, **Trans. Amer. Math. Soc.** **66**, 202–252 (Combinatorial lemma: finite sums of well-ordered sets are well-ordered with finite representation fibers; used in `Thm. WS-12.2`) | **VERIFIED** |
| **I. Dolgachev & A. Duncan (2018)** | *Regular pairs of quadratic forms on odd-dimensional spaces in characteristic 2*, **Algebra & Number Theory** **12**(1), 99–130 (`arXiv:1510.06803`; Kronecker normal form of smooth char-$2$ del Pezzo surfaces of degree $4$; used in `Thm. WS-12.3`) | **VERIFIED** |
