# Engine 2 Compendium: Waves 83–87 & Wave 81 Track 2 Audit Patches (`R81T2-1`, `81.2.2-B`, `81.2.4-Br`)

> **Status:** All proofs and verifiers (`Waves 83–87`) recorded verbatim from the user's consolidation dump; locally certified (`WAVE82`–`WAVE87` all passed), pending full independent hostile audit (`@auditor-w4`).

---

## 0. Wave 81 Track 2 Patches & Upgrades (Applied to Track 2)

### Patch `R81T2-1` (`Thm. 81.2.4(1)` Step 2 — Cyclic $|P| = p^2$ at Odd $p \ge 3$)
- **Caught Bug:** Trace parameter $Z_1$ loses $(p-1)\rho_2$ (negative at $p=3, \rho_1=1, \rho_2=7/3, \mu_1=5/2$), and $v^{\mathrm{c}}(\sigma(u_2) - u_2) = \rho_2 - (p-1)\rho_1$, not $\rho_2 - \rho_1$.
- **Exact 4-Line Patch (Preserving $\mu_1 > \rho_2$ for ALL $p \ge 2$):**
  1. Replace $Z_1$ by the free $L_1$-coordinate $y := x_0 \in \mathfrak{m}_{L_1, v^{\mathrm{c}}}$ from `Thm. 80.5`'s unique $(p-1)$-variable Hensel lift $\mathrm{Lift}(y) = y + \sum_{j=1}^{p-1} x_j(y) u_2^j$, with $v^{\mathrm{c}}(x_j(y)) \ge \mu_2 - \rho_2 > 0$.
  2. Under $\sigma$, $x_j(y)(\sigma(u_2^j) - u_2^j)$ has valuation $\ge (\mu_2 - \rho_2) + (\rho_2 - (p-1)\rho_1) = \mu_2 - (p-1)\rho_1 > \rho_1 \iff \mu_2 > p\rho_1$.
  3. By $\rho_2 \ge \frac{p^2-p+1}{p}\rho_1$, $\delta_{\min} := \min(\rho_1, \rho_2 - (p-1)\rho_1) \ge \frac{1}{p}\rho_1$, so $\mu_1 > \rho_2 \implies \mu_2 \ge \mu_1 + (p-1)\delta_{\min} > \frac{p^2-p+1}{p}\rho_1 + \frac{p-1}{p}\rho_1 = p\rho_1$.
  4. Hypothesis sharpened to $\mu_1 > \rho_1 \wedge \mu_2 > \max(\rho_2, p\rho_1)$ (implied unconditionally by $\mu_1 > \rho_2$).

### `Upgrade 81.2.2-B` (Odd-$p$ Pure-$S^{-p}$ Base Deformation Without Clearing $\infty$-Many Dual Functionals)
- **Immediate / High-Breadth (`W58-A`):** Pick $b_0 \in B(K_1)$ with $v^{\mathrm{c}}(p_A - b_0) > \gamma_0^{\mathrm{c}}$; Wave 66 `Thm. 66.1`–`66.2` transfers $(X_0, Y_0) \in K_1^2$ with $v^{\mathrm{c}}(L_{B_0(b_0)}(X_0, Y_0) - A_*(b_0)) > -p\rho + \gamma_0^{\mathrm{c}}$; freeze $(X_0, Y_0)$ and apply 1-var Hensel to $A_*(b) + B_0(b) Y_0^p = X_0^p - X_0$.
- **Non-Immediate (`W58-B`):** Writing $A_*(p) = \pi^{-p} b_*(p)$, $\bar{b}_*(p_A) \in F_0^p + \bar{B}_0(p_A) F_0^p$ is equivalent to the quantifier-free vanishing of the $(p-1)\times 2$ $p$-basis minors $v^{\mathrm{c}}(\lambda_{r_1}(b_*)\lambda_{r_2}(B_0) - \lambda_{r_2}(b_*)\lambda_{r_1}(B_0)) > 0$ ($1 \le r_1 < r_2 \le p-1$). Transfer via $(\mathrm{RMC}_{d-1})$ to $p_K$, solve at $\pi^{-1}$ scale, freeze $(X_0, Y_0)$, and 1-var Hensel in $b$.

### `Upgrade 81.2.4-Br` (3-Line Arbitrary-Rank Hilbert-90 Invariance)
$$\mathrm{Tr}_{L_1/K}\!\left(\alpha_1 \frac{d(\sigma(\gamma)/\gamma)}{\sigma(\gamma)/\gamma}\right) = a_0 \frac{d(\mathrm{N}_{L_1/K}(\gamma))}{\mathrm{N}_{L_1/K}(\gamma)} = \Omega_{1, K}\bigl(a_0, \mathrm{N}_{L_1/K}(\gamma)\bigr) \in \mathcal{I}_1(K)$$
by $(\mathrm{SW}_2)$ over $K$ (and analogously for all $p \ge 2$).

---

## 1. Wave 82 (`Thm. 82.1`, `Cor. 82.1A`, `Thm. 82.2`, `Cor. 82.2A`, `Thm. 82.3`)

- **`Thm. 82.1` (All-Dimension Coarse-Smoothness, Transverse Curve-Slice, & Coarse Frobenius Blowup):** Over $\Delta_0$-complete $K_1 \subseteq K_2 \models T_{\mathrm{master}, \mathrm{AD}, \mathrm{SW}_\infty}^{\mathrm{imp}}$ ($\overline{K_1}^{\mathrm{c}} = \overline{K_2}^{\mathrm{c}} = \mathbb{F}_p((t))$):
  1. $J_{\min}^{\mathrm{c}}(F, w_2) = 0 \implies V(K_1) \neq \emptyset$ in 1 line across ALL $D \ge 1, g \ge 0, p \ge 2$, all non-abelian $P$.
  2. If ANY $(D - 1)$-tuple $\mathbf{X}_{\mathrm{base}}$ has $\Lambda_{K_1}^{\mathrm{c}}(\mathbf{X}_{\mathrm{base}}(w_2)) > 2 J_{\min}^{\mathrm{c}}(F, w_2)$, freezing it lifts $w_2$ onto a $K_1$-curve $\implies V(K_1) \neq \emptyset$ via Wave 46 `Thm. 46S.1` across ALL $D \ge 2, g, p$, all non-abelian $P$.
  3. Coarse Frobenius blowup $G_r(\mathbf{X}) = \pi_{1/p} U_r$, $u_0^{-1}\sum t^r U_r^p + H(\mathbf{X}) = 0$ strips $\pi_1$ on Type-F envelopes whenever $(\nabla G_r; \nabla H)$ has full row rank ($|R_{\mathrm{act}}| \le D$).
- **`Thm. 82.2` & `Cor. 82.2A` (Universal All-Prime, All-Degree Non-Critical Full $p$-Basis Frobenius-Envelope Collapse):** For $F(\mathbf{U}) = \sum_{r=0}^{p-1} t^r U_r^p + a_0 + \pi_\beta H(\mathbf{U}) = 0$ ($\min_r v^{\mathrm{c}}(\partial H/\partial U_r(\mathbf{u}_2)) = 0$), 1 exact $p$-basis step ($\nu_1 \ge \beta + \nu_0/p > \frac{p}{2(p-1)}\beta$) + Wave 66 $T_{\mathrm{AD}}^{\mathrm{imp}}$ + automatic non-cancellation + 1-var coarse Hensel at $\nu_* = \frac{p}{p-1}\beta$ closes unconditionally across ALL $p \ge 2, d \ge 1$! Extra free variables $\mathbf{V}$ with coarse-unit $\partial H/\partial V_j$ close in 1 line (`Cor. 82.2A`).
- **`Thm. 82.3`:** Closes critical quadratic $p=3, D=2$ $U_0^3 + t U_1^3 + t^2 U_2^3 + \pi_\beta U_0 U_1 + a_0 = 0$ across all 3 scales ($\nu_0 \lessgtr 3\beta$) and $p=2, D=2$ free-cubic all-$\delta$ dichotomy.

---

## 2. Wave 83 (`Thm. 83.1`, `Lem. 83.2A`, `Thm. 83.2`)

- **`Thm. 83.1` (All-Odd-Prime Non-Degenerate Morse Critical Type-F Collapse):** For odd $p \ge 3$, $F(\mathbf{U}) = \sum_{r=0}^{p-1} t^r U_r^p + a_0 + \pi_\beta(H_2(\mathbf{U}) + H_{\ge 3}(\mathbf{U})) = 0$ ($\det\mathrm{Hess}(\overline{H_2}^{\mathrm{c}}) \neq 0$) closes unconditionally across all scales $\nu_0$:
  - Sub-critical ($\nu_0 < \frac{p}{p-2}\beta$, $\delta_H < \frac{\beta}{p-2}$): All 4 bounds collapse identically to $\delta_H < \frac{\beta}{p-2}$; 1 $p$-basis step + Wave 66 + 1-var coarse Hensel.
  - Super-critical ($\nu_0 > \frac{p}{p-2}\beta$): Scale $\mathbf{U} = \pi_{\beta/(p-2)}\mathbf{V}$; $p=3$ ray scaling, $p \ge 5$ Springer's theorem on $\overline{H_2}^{\mathrm{c}}$ over $\mathbb{F}_p((t))$ + $(p-2)$-th root by tame Hensel ($\gcd(p-2, p) = 1$).
  - Exact balance ($\nu_0 = \frac{p}{p-2}\beta$): $\overline{\mathbf{v}}_2 \neq \mathbf{0} \implies \nabla\overline{H_2}^{\mathrm{c}}(\overline{\mathbf{v}}_2) \neq \mathbf{0} \implies$ 1-line `Thm. 82.1(1)`.
- **`Lem. 83.2A` (Universal 1-Variable Coarse-Value & Residue Transfer):** Over $\aleph_1$-saturated $\Delta_0$-complete $K_1 \subseteq K_2 \models T_{\mathrm{AW}}^{\mathrm{imp}}$, for any 1-var Henselian algebraic $g(Z)$ over $K_1$, exact coarse value $\mu \in \Gamma_{K_1}^{\mathrm{c}}$ and coarse residue $\bar{u}_2 \in \mathbb{F}_p((t))^\times$ transfer from $K_2$ to $K_1$ via Wave 46 `Thm. 46S.1` + $\aleph_1$-saturation.
- **`Thm. 83.2` (All-Dimension Coarse Morse Type-S Closure):** $F = a_0 + L_1 + Q_2 + F_{\ge 3} = 0$ closes unconditionally for: (1) all odd $p \ge 3, D \ge 2$ ($\det\mathrm{Hess}(\overline{Q_2}^{\mathrm{c}}) \neq 0$); (2) $p = 2$, all odd $D \ge 3$ ($\det M_{\mathrm{alt}} \neq 0$); (3) $p = 2, D = 2$ with any nonzero cross-term ($M_{\mathrm{alt}} \neq 0$, using `Lem. 83.2A` + Newton-segment transfer on $g(Z)$).

---

## 2. Wave 84 (`Thm. 84.1`, `Thm. 84.2`)

- **`Thm. 84.1` (Universal Tropical Smooth-Initial-Form Closure — Only $T_{\mathrm{df}}^{\mathrm{imp}}$!):** For ANY hypersurface $F(\mathbf{X}) = \sum_{\boldsymbol{\alpha} \in S} c_{\boldsymbol{\alpha}}\mathbf{X}^{\boldsymbol{\alpha}} = 0$ ($D \ge 1, d \ge 1, p \ge 2$, Cuts I–III), let $S_{\min}$ be the active coarse Newton face at $w_2$, $M$ the difference matrix, $U M A = \mathrm{diag}(d_1, \dots, d_m, 0, \dots, 0)$ ($A \in \mathrm{GL}_{D+1}(\mathbb{Z})$). Then:
  1. Divisibility of $\Gamma_{K_1}^{\mathrm{c}}$ forces $v^{\mathrm{c}}(z_1), \dots, v^{\mathrm{c}}(z_m) \in \Gamma_{K_1}^{\mathrm{c}}$ unconditionally!
  2. $\mathrm{DOAG}$ QE realizes inactive proxies $z'_{m+1}, \dots, z'_{D+1} \in K_1^\times$ obeying the exact same strict inequalities for $S \setminus S_{\min}$.
  3. Whenever $\nabla_{\hat{\mathbf{Z}}}\overline{F_{\mathrm{init}}}^{\mathrm{c}}(\overline{\hat{\mathbf{z}}}_2) \neq \mathbf{0}$, 1-var coarse Hensel produces $w_1 \in V^{\mathrm{sm}}((K_1^\times)^{D+1})$.
- **`Thm. 84.2` (Weighted-Homogeneous Isolated Cones, Arbitrary Degree $M \ge 2$):** Closes both cone-dominant ($M\tau_2 < \nu_0$) and exact-balance ($M\tau_2 \ge \nu_0$, using Euler's weighted identity when $p \nmid M$).

---

## 3. Wave 85 (`Lem. 85.1A`, `Thm. 85.1`, `Thm. 85.2`)

- **`Lem. 85.1A` (All-Genus Curve-Valued Coarse-Residue & Finite-Congruence Norm Transfer):** Upgrades `Lem. 83.2A` to arbitrary smooth curves $C/K_1$ of any genus $g \ge 0$ (both exact $\Gamma_{K_1}^{\mathrm{c}}$-residue transfer and $\Delta_0$-only separable norm membership $-h(P) \in \mathrm{N}_{L_0/K}$).
- **`Thm. 85.1` (All-Prime, All-Genus Normal-Bundle Morse Blowup Along Singular Curves $\Sigma$):** Blows up smooth 1D singular curves $\Sigma \subset \mathrm{Sing}(\overline{V}^{\mathrm{c}})$ with invertible normal Hessian via étale normal coordinates $(P \in \widetilde{\Sigma}; \tilde{\mathbf{Y}})$, eliminating $L_1$ along $\widetilde{\Sigma}$, closing cone-dominant, exact-balance in $\Gamma_{K_1}^{\mathrm{c}}$, and Cut II/III off-grid (via separable degree-$2$ cover $\widehat{\Sigma}: Y_0^2 u_1 = h_{\mathrm{eff}}(P)$ at odd $p \ge 3$, and `Lem. 85.1A(2)` $\Delta_0$-norm transfer at $p = 2$).
- **`Thm. 85.2` (Char-$2$ Purely Inseparable Normal Bundle):** Base-tangential derivative $u_1'(\bar{P}_0)\overline{\hat{z}}_2^2 + \partial\widetilde{H}/\partial P(\bar{P}_0; 0, 0) \neq 0$ closes in 1 line by coarse Hensel along $\widetilde{\Sigma}$.

---

## 4. Wave 86 (`Thm. 86.1`, `Thm. 86.2`)

- **`Thm. 86.1` (All-Prime, All-Order $m_0 \ge 1$ Critical Type-F Master Identity):**
  $$\Bigl[\beta + (m_0 - 2)\delta_H + \frac{2(\beta + m_0\delta_H)}{p}\Bigr] - \frac{p(\beta + (m_0 - 1)\delta_H)}{p - 1} = \frac{(p - 2)\bigl(\beta + (m_0 - p)\delta_H\bigr)}{p(p - 1)}$$
  (and 2-step margin $\frac{1}{2}(\beta + (m_0 - 2)\delta_H)$ at $p = 2$). Unconditionally closes **100% of super-Frobenius ($m_0 \ge p$) critical Type-F across ALL $p \ge 2$ and ALL scales $\nu_0 > 0$**, plus sub-critical $\nu_0 < \frac{p}{p-m_0}\beta$ for all $1 \le m_0 < p$ whenever $\nabla\overline{H_{m_0}}^{\mathrm{c}}(\bar{\mathbf{e}}) \neq \mathbf{0}$.
- **`Thm. 86.2` (Inductive All-Dimension Normal-Bundle Morse Descent):** Lifts `Thm. 85.1` to arbitrary singular strata $1 \le k = \dim\Sigma \le D - 1$ inside $D$-folds via $(\mathrm{RMC}_k)$ induction ($k < D$, zero char-$p$ resolution!).

---

## 5. Wave 87 (`Thm. 87.1`, `Thm. 87.2`, `Thm. 87.3`)

- **`Thm. 87.1` (Coarse Lipman Desingularization Dichotomy at $D = 2$):** Lifts finite Lipman (1978) desingularization $\widetilde{S} \to S_0$ of any reduced coarse special fibre $S_0 / F_0$ to a $K_1$-birational chain $\widetilde{V} \to V$:
  - **Outcome A (Perturbation Dominated):** $\bar{p} = \overline{\tilde{w}_2}^{\mathrm{c}} \in \widetilde{S}(F_0)$ is an $F_0$-rational point of a regular surface, hence **smooth over imperfect $F_0$** (EGA IV.17.15.1) $\implies$ 1-line coarse Hensel (only $T_{\mathrm{df}}^{\mathrm{imp}}$!).
  - **Outcome B (Catch-Up):** Clearing $Q_k^{N_k}$ strictly pulls the formerly infinitesimal perturbation into `Thm. 84.1`'s active face $S_{\min}$.
- **`Thm. 87.2` (Degenerate Critical Type-F Order-Drop $m_0 = 3 \to 2$):** Closes $U_0^3 + t U_1^3 + t^2 U_2^3 + a_0 + \pi_\beta(U_0^2 U_1 + U_1^2 U_2) = 0$ unconditionally across all $a_0$ via $U_2 = c_2 + \tilde{U}_2$ dropping order $3 \to 2$ with $\beta' = \beta + \delta_H$.
- **`Thm. 87.3` (Total-Space Closure of Track 1's `Prop. 81.4A` Surface):** Closes $\pi^2 u^4(X^2 + X) + \pi^2(t s_0^2 + u) + u^4(t + c(b) t^3) = 0$ for BOTH separable base ($c'(b_2) \neq 0$, 1-line `Thm. 84.1`) AND adversarial purely inseparable base $c(b) = 1 + b^2$ (shifting $b = 1 + t^{-1}(\hat{u}^{-2} + 1)$ cancels the $t$-part identically, leaving 1-line Hensel in $\hat{u}$ across ALL $\alpha < \rho/3$!).
