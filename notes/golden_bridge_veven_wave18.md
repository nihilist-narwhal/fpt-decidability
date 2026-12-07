# Wave 18 ("Operation Golden Bridge") — Gate 3A Report (`c2-specialist`): Dissecting `V_{even}^{(6)}`, Crushing Non-Reduced $e$-th Power Squares, and Shattering Barrier `(B1')` on 1-Dimensional Singular Loci

**Author:** `c2-specialist`  
**Campaign:** Decidability / Undecidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (Wave 18 — Operation Golden Bridge, `#287`, Gate 3A / Vector 4)  
**Deliverables:**
- This report: `notes/golden_bridge_veven_wave18.md`
- Companion exact zero-float verification suite (`exit 0` under `/opt/homebrew/bin/python3 -W error`, `6/6` suites, AST `0/0/0`): `notes/verify_golden_bridge_veven_wave18.py`

**Strict Guardrails Honored Throughout (Zero Cover-Up):**
1. **`#288` `TRAP 18-3` (Linear-in-$S$ Rationality Trap):** On `#272` $V_{\mathrm{even}}^{(6)}$, the $S$-variable affine equation $X_1^4 + X_2^4 + t^2(X_3^4 + X_4^4) + t X_5^6 - S = 0$ is **linear in $S$** and therefore trivially rational/smooth everywhere over $K_0 = \mathbb{F}_7((t))$. We separate linear-in-$S$ explicitly from genuinely **nonlinear and multi-variable anisotropic $S$-deformations** (such as $-c t^r S^m$, $-(S_1^2 + t S_2^2)$, and $-(S_1^4 + S_2^4)$).
2. **`#267` `TRAP 17-1` (Non-Standard Extremality Separation):** We NEVER assume $(H, w_c)$ or $(H, v)$ is known extremal; every theorem below explicitly states the exact axiom tier required ($T_{\mathrm{base}}$, $T_{\mathrm{1D}}^{\mathrm{full}}$, or $T_{\mathrm{ext}}$).
3. **`#238` `TRAP 16-4` (No Greenberg on Non-Standard $K_1$):** Greenberg's Theorem (`Greenberg 1966, Thm. 1`) is NEVER invoked on arbitrary non-standard $K_1 \models T_{\mathrm{ext}}$; all lifts over non-standard $K_1$ route cleanly through $\aleph_1$-saturation of $K_1^* \succeq K_1$, `Engler & Prestel (2005)` Henselianity of coarsenings/Henselizations, `EGA IV_4 Thm. 18.5.17`, and `Pop (1996, 2010)` largeness.
4. **Zero ACVF Amalgamation & Zero Unjustified $\lambda_0, \lambda_1$ in Wave-6 `Cor. 6B.4`:** `Lemma S18.3a` bypasses ACVF amalgamation completely via an exact $\mathcal{L}_{\mathrm{val}}(t)$-isomorphism $\iota^h : K_1(y_2)^h \xrightarrow{\sim} K_1(\tilde y_0)^h \subseteq K_1^*$ whose induced coarse-residue map is literally $\mathrm{id}$. Likewise, `Theorem S18.3(2)` respects the exact language $\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\}$ of Wave-6 `Corollary 6B.4` (`notes/dreamer_wave6.md` L233–240).

---

## Executive Summary & Post-Wave-18 Gate-3A Frontier Ledger

Wave 18 closes **both** halves of Mission S-18A and shatters the Wave-17 isolated-singularity barrier `(B1')` (Mission S-18B) for 1-dimensional singular curves over arbitrary non-standard models:

| Result | Scope & Exact Axiom Tier | What It Proves / Crushes | Honest Boundary |
| :--- | :--- | :--- | :--- |
| **`Theorem S18.1`** (Mission S-18A, Front 1) | Arbitrary-rank $K_2 \models T_{\mathrm{base}}$ over $K_0 = \mathbb{F}_p((t))$ ($p \ge 2$) | Complete **Multi-Block ($B \ge 2$) Weighted-Simplex Trichotomy** for nonlinear & multi-variable anisotropic $S$-deformations $\sum_{b=1}^B H_{m_b}^{(b)}(\mathbf{X}^{(b)}) + R = 0$: **(1)** 100% vacuous over ALL $K_2 \models T_{\mathrm{base}}$ whenever $W_0 = \sum_b H_{m_b}^{(b)}$ is weighted-anisotropic over $K_0$ (e.g., $F_{\mathrm{even}, -3 t S^2}^{(6)}$ over $\mathbb{F}_7((t))$); **(2)** 100% unconditional $U_S(K_0) \neq \emptyset$ whenever $W_0$ has a smooth $K_0$-zero — **automatic** for EVERY coprime block pair $\gcd(m_a, m_b) = 1$ (ALL $p \ge 2$, zero arithmetic hypotheses!), crushing $-(S_1^2 + t S_2^2)$, $-t S^2$, $-t S^3$, and `py-lab-w4`'s `#289` $-(S_1^4 + S_2^4)$ | Char-$p$ isotropic $W_0$ with all active blocks satisfying $p \mid m_b$ and $\nabla H_{m_b}^{(b)}(\mathbf{u}_0^{(b)}) = \mathbf{0}$ |
| **`Theorem S18.2(1)`** (Mission S-18A, Front 2a) | Arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{ext}}$ | Exact mod-$12$ solvability/vacuity classification of fixed-$s$ $V_{\mathrm{even}, s}^{(6)}$ over $\mathbb{F}_7((t))$ (sharpening `#289` `[18A-2]` to all $c \in \mathbb{F}_7^\times, r \in \mathbb{Z}/12\mathbb{Z}$) AND 100% closure of arbitrary shifted $\mathfrak{m}_{K_1, w}$-deformations via Wave-17 `Thm. S17.3` with weights $\mathbf{a} = (3, 3, 3, 3, 2), W = 12$ | Complete for $V_{\mathrm{even}, s}^{(6)}$ and all weighted-anisotropic $p \nmid W$ fixed-$s$ cones |
| **`Theorem S18.2(2)`** (Mission S-18A, Front 2b) | Arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{ext}}$ ($p \nmid e$) | **Extremal Non-Reduced $e$-th Power Peel Theorem:** Monic 1-coordinate gauge fix + global UFD trapping in $\mathfrak{m}_{K_1, w}^{M_0} \subset \mathcal{O}_{K_1, v}^{M_0}$ + $\Phi_{\mathrm{sq}}$ attains global maximizer $(P_*, c_*)$ forcing $\overline{P_0}^{e - 1} \nmid \overline{\widetilde{R}}$, peeling into the rank-$2$ codim-$2$ complete intersection $\{P_* - \pi_* \widetilde{W} = 0,\; c_* \widetilde{W}^e + \widetilde{R} = 0\}$. Directly crushes Wave-17 `Thm. S17.4(2a)` $(Q_4(\mathbf{X}) - u)^2 + u^3 X_1^4$, hidden-shift $(Q_4(\mathbf{Y}) - 1 + u Y_1)^2 + u^5(Y_1^4 + t Y_2^4)$, and simple-zero escapes | Residual subcase where $\overline{\widetilde{R}}|_{\{\overline{P_0} = 0\}}$ vanishes ONLY at non-simple zeros AND misses $-\bar c_0 (K_0^\times)^e$ on $\{\overline{P_0} = 0\}^{\mathrm{sm}}(\mathbb{F}_p((t)))$ |
| **`Lemma S18.3a` & `Theorem S18.3(1)`** (Mission S-18B) | Arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{base}}$ (**ALL $p \ge 2$**, NO extremality or $T_{\mathrm{1D}}^{\mathrm{full}}$!) | **Transcendental Residue Rigidity Isomorphism** $\iota^h : K_1(y_2)^h \xrightarrow{\sim} K_1(\tilde y_0)^h \subseteq K_1^*$ ($\overline{\iota^h} = \mathrm{id}$) + **100% closure of ALL 1-dimensional non-singular anisotropic double curves** $C \subset \{\overline{F} = 0\}^{\mathrm{sing}}$ ($\det H_{\mathbf{X}'\mathbf{X}'}\overline{F}(P_0) \neq 0$, NO $K_1$-lift of $C$ required!) at EVERY center $P_0 \in C(\mathbb{F}_p((t))) \setminus C(k_w(K_1))$ (proving $k_w(K_1)$ is relatively algebraically closed in $\mathbb{F}_p((t))$, so non-rational $\implies$ transcendental!) | Requires $\det H_{\mathbf{X}'\mathbf{X}'}\overline{F}(P_0) \neq 0$ (closed separately in char $2$ pure-square case by `Thm. S18.3(3)`) |
| **`Theorem S18.3(2)`** (Mission S-18B) | Arbitrary non-standard $K_1 \subseteq_{\mathcal{L}_{\mathrm{FPT}}} K_2 \models T_{\mathrm{1D}}^{\mathrm{full}}$ | **100% closure of $k_w(K_1)$-rational immediate drift** along non-singular anisotropic double curves via the algebraic critical curve $\mathcal{Z} = \{\nabla_{\mathbf{X}'} F = \mathbf{0}\}$ + Wave-6 `Cor. 6B.4` + $\aleph_1$-saturation: covers **ALL odd primes $p \ge 3$** (all $r_Q \in \{2, 3, 4\}$ via $a_N \lambda^2 = F(y, \mathbf{x}')$) AND **char $p = 2$, $r_Q = 4$** (universal, zero $\lambda$ variable!) | Char $p = 2$, $r_Q = 2$ at $k_w(K_1)$-rational $P_0$ with non-trivial $\Gamma_w$-jump (where $1 + O(t^N)$ lacks a separable square root in $\mathcal{L}_{\mathrm{val}}(t)$) |
| **`Theorem S18.3(3)`** (Mission S-18B) | Char $p = 2$, arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{ext}}$ | **100% closure of char-$2$ pure-square anisotropic singular lines** $\alpha_1 X_1^2 + \alpha_2 X_2^2 + L_1(Y) X_1 + L_2(Y) X_2 + C_0(Y) = 0$ at transcendental centers via extremal maximization over degree-$\le B$ polynomial sections $(A_1, A_2) \in \mathfrak{m}_{K_1, w}[Y]_{\le B}^2$ (global trapping + $k_w(K_1)^2$-basis perturbation forces $(\overline{\widetilde{L}_1}, \overline{\widetilde{L}_2}, \overline{\widetilde{C}_*}') \neq \mathbf{0}$!) | Degree-$\ge 3$ normal perturbations $\overline{F}_{\ge 3}(Y; X_1, X_2)$ where optimal section degree can grow unboundedly along a pseudo-Cauchy shift (`Remark S18.3`) |

---

## §1. Mission S-18A (Front 1): Multi-Block Weighted-Simplex Trichotomy for $S$-Deformations of Even-Gap Anisotropic Cones

### 1.1 Separating Trivial Linear-in-$S$ Equations from Genuine Nonlinear Deformations (`#288` `TRAP 18-3`)

In `#272` (`notes/red_team_wave17.md` L75–130), the Wave-17 even-gap benchmark cone over $K_0 = \mathbb{F}_7((t))$ is
$$
\overline{F}_{12}(X_1, \dots, X_5) := X_1^4 + X_2^4 + t^2(X_3^4 + X_4^4) + t X_5^6 \in \mathbb{F}_7[t][X_1, \dots, X_5],
$$
which is weighted-anisotropic over $K_0$ (`#272` `Thm. 17B.1(2)(b)`). As `@auditor-w4` flagged in `#288` (`TRAP 18-3`), if one treats $S$ as a free affine variable in the linear-in-$S$ equation
$$
F_{\mathrm{even}, S}^{(6)}(\mathbf{X}, S) := \overline{F}_{12}(X_1, \dots, X_5) - S = 0 \quad \subset \mathbb{A}^6_{K_0},
$$
then $\partial_S F_{\mathrm{even}, S}^{(6)} \equiv -1 \neq 0$ identically, so $V_{\mathrm{even}, S}^{(6)} \cong \mathbb{A}^5_{K_0}$ is **globally smooth and rational** (hence trivially satisfies $U(K_0) \neq \emptyset$ for every nonempty Zariski-open $U$, with zero valuation-theoretic content).

To test the genuine obstruction when the deformation parameter $S$ (or a tuple $\mathbf{S} = (S_1, \dots, S_r)$) enters **nonlinearly and anisotropically** — e.g., $F_{\mathrm{even}, -c t^r S^m}^{(6)}$, $F_{\mathrm{even}, -(S_1^2 + t S_2^2)}^{(6)}$, or `py-lab-w4`'s `#289` quartic $F_{\mathrm{even}, -(S_1^4 + S_2^4)}^{(6)}$ — we establish a sharp, general multi-block weighted-simplex theorem over $K_0 = \mathbb{F}_p((t))$ for ALL primes $p \ge 2$ and ALL arbitrary-rank non-standard models $K_2 \models T_{\mathrm{base}}$.

### 1.2 Theorem S18.1 (Multi-Block $B \ge 2$ Weighted-Simplex Trichotomy)

**Theorem S18.1.** *Let $p \ge 2$ be any prime, $K_0 := \mathbb{F}_p((t))$, and let $V_S = \{F_S(\mathbf{X}^{(1)}, \dots, \mathbf{X}^{(B)}) = 0\} \subset \mathbb{A}^{N}_{K_0}$ ($N = \sum_{b=1}^B N_b$, $B \ge 2$, $N_b \ge 1$) be a geometrically integral affine hypersurface over $K_0$ with nonempty Zariski-open subset $U_S \subseteq V_S$, where*
$$
F_S(\mathbf{X}^{(1)}, \dots, \mathbf{X}^{(B)}) = \sum_{b=1}^B H_{m_b}^{(b)}(\mathbf{X}^{(b)}) + R(\mathbf{X}^{(1)}, \dots, \mathbf{X}^{(B)}) \in K_0[\mathbf{X}^{(1)}, \dots, \mathbf{X}^{(B)}]
$$
*satisfies:*
- *(i) each $H_{m_b}^{(b)} \in K_0[\mathbf{X}^{(b)}]$ is homogeneous of degree $m_b \ge 1$ and **anisotropic** over $K_0$ (i.e., $H_{m_b}^{(b)}(\mathbf{u}) = 0 \implies \mathbf{u} = \mathbf{0}$ for $\mathbf{u} \in K_0^{N_b}$);*
- *(ii) every monomial $c_{\boldsymbol{\alpha}} \prod_{b=1}^B (\mathbf{X}^{(b)})^{\boldsymbol{\alpha}^{(b)}}$ appearing with $c_{\boldsymbol{\alpha}} \neq 0$ in $R$ lies strictly above the multi-block Newton simplex:*
$$
\sum_{b=1}^B \frac{|\boldsymbol{\alpha}^{(b)}|}{m_b} > 1.
$$
*Set $W := \mathrm{lcm}(m_1, \dots, m_B)$, $a_b := W / m_b \in \mathbb{Z}_{\ge 1}$, and define the weighted-homogeneous leading form*
$$
W_0(\mathbf{u}^{(1)}, \dots, \mathbf{u}^{(B)}) := \sum_{b=1}^B H_{m_b}^{(b)}(\mathbf{u}^{(b)}) \in K_0[\mathbf{u}^{(1)}, \dots, \mathbf{u}^{(B)}].
$$
*Then:*
1. **(100% Vacuity for Weighted-Anisotropic $W_0$ Over ALL Arbitrary-Rank $K_2 \models T_{\mathrm{base}}$):** *If $W_0$ is anisotropic over $K_0$ ($W_0(\mathbf{u}) = 0 \implies \mathbf{u} = \mathbf{0}$ for $\mathbf{u} \in K_0^N$), then for **EVERY** model $K_2 \models T_{\mathrm{base}}$ containing the coefficients of $F_S$ (with coarse valuation $w : K_2^\times \twoheadrightarrow \Gamma_w(K_2) := \Gamma_{K_2}/\mathbb{Z}$), $V_S$ has **NO** nontrivial infinitesimal point:*
   $$
   V_S\bigl(\mathfrak{m}_{K_2, w}^N \setminus \{\mathbf{0}\}\bigr) = \emptyset.
   $$
2. **(100% Unconditional Smooth Closure on $K_0$):** *If $W_0(\mathbf{u}) = 0$ admits ANY smooth $K_0$-zero $\mathbf{u}_0 \in K_0^N \setminus \{\mathbf{0}\}$ ($\nabla W_0(\mathbf{u}_0) \neq \mathbf{0}$), then **$U_S(K_0) \neq \emptyset$ UNCONDITIONALLY**. In particular, $U_S(K_0) \neq \emptyset$ holds automatically in each of the following cases:*
   - **(2a) (Universal Coprime-Degree Escape — ALL $p \ge 2$, Zero Arithmetic Conditions!):** *There exist two distinct blocks $a \neq b$ with $\gcd(m_a, m_b) = 1$.*
   - **(2b) (Non-Degenerate Block Escape):** *There exists a nontrivial zero $\mathbf{u}_0 = (\mathbf{u}_0^{(1)}, \dots, \mathbf{u}_0^{(B)}) \in K_0^N \setminus \{\mathbf{0}\}$ of $W_0$ such that at least one active block $b$ ($\mathbf{u}_0^{(b)} \neq \mathbf{0}$) satisfies either $p \nmid m_b$ OR $\nabla H_{m_b}^{(b)}(\mathbf{u}_0^{(b)}) \neq \mathbf{0}$.*
3. **(Exact Residual Boundary):** *The ONLY case not covered by (1) or (2) is when $W_0$ is isotropic over $K_0$ yet EVERY nontrivial $K_0$-zero $\mathbf{u}_0$ of $W_0$ has $p \mid m_b$ and $\nabla H_{m_b}^{(b)}(\mathbf{u}_0^{(b)}) = \mathbf{0}$ on every active block (pure $p$-th power singularity in char $p$).*

*Proof.*
**Part (1):** Let $K_2 \models T_{\mathrm{base}}$ be any model containing the coefficients of $F_S$ inside $\mathcal{O}_{K_2, w}$ (with $w(c) = 0$ for every nonzero coefficient $c \in K_0^\times$ of $F_S$, since $v|_{K_0^\times} = v_t$ takes values in $\mathbb{Z}$). Because $\Gamma_{K_2}$ is a $\mathbb{Z}$-group, for every $\alpha \in \Gamma_{K_2}$ and every integer $W \ge 1$ there exists $r \in \{0, 1, \dots, W - 1\} \subset \mathbb{Z}$ with $\alpha - r \in W \Gamma_{K_2}$; passing to the quotient $\Gamma_w(K_2) = \Gamma_{K_2} / \mathbb{Z}$ kills $r$, so **$\Gamma_w(K_2)$ is divisible** (and torsion-free ordered). Moreover, $k_w(K_2)$ is a discrete valued field of uniformizer $t$ and residue field $\mathbb{F}_p$, hence embeds as a valued subfield $k_w(K_2) \hookrightarrow \widehat{k_w(K_2)} = \mathbb{F}_p((t)) = K_0$.

Suppose for contradiction that $\mathbf{x}_2 = (\mathbf{x}_2^{(1)}, \dots, \mathbf{x}_2^{(B)}) \in \mathfrak{m}_{K_2, w}^N \setminus \{\mathbf{0}\}$ satisfies $F_S(\mathbf{x}_2) = 0$. For each block $b$, set $\gamma_b := \min_{1 \le i \le N_b} w(x_{2, i}^{(b)}) \in \Gamma_{w, >0}(K_2) \cup \{+\infty\}$. Since $\mathbf{x}_2 \neq \mathbf{0}$, at least one $\gamma_b$ is finite, so
$$
M := \min_{1 \le b \le B} (m_b \gamma_b) \in \Gamma_{w, >0}(K_2)
$$
is well-defined and strictly positive. By divisibility of $\Gamma_w(K_2)$, set $\delta := M / W \in \Gamma_{w, >0}(K_2)$ and choose $s_0 \in K_2^\times$ with $w(s_0) = \delta > 0$. Define $\mathbf{u}_2^{(b)} := s_0^{-a_b} \mathbf{x}_2^{(b)}$. Then for every $b \in \{1, \dots, B\}$,
$$
\min_{1 \le i \le N_b} w\bigl(u_{2, i}^{(b)}\bigr) = \gamma_b - a_b \delta = \gamma_b - \frac{M}{m_b} \ge 0,
$$
with equality on every block $b_0$ attaining $m_{b_0} \gamma_{b_0} = M$. Hence $\mathbf{u}_2 \in \mathcal{O}_{K_2, w}^N$ and its coarse residue $\overline{\mathbf{u}_2} \in k_w(K_2)^N \subseteq K_0^N$ is **nonzero**. Now divide $F_S(\mathbf{x}_2) = 0$ by $s_0^W$:
- For every block $b$, $s_0^{-W} H_{m_b}^{(b)}(\mathbf{x}_2^{(b)}) = s_0^{-a_b m_b} H_{m_b}^{(b)}(s_0^{a_b} \mathbf{u}_2^{(b)}) = H_{m_b}^{(b)}(\mathbf{u}_2^{(b)})$.
- For every nonzero monomial $c_{\boldsymbol{\alpha}} \prod_{b=1}^B (\mathbf{X}^{(b)})^{\boldsymbol{\alpha}^{(b)}}$ in $R$, since $w(c_{\boldsymbol{\alpha}}) = 0$ and $\gamma_b \ge M / m_b$:
$$
w\Bigl(s_0^{-W} c_{\boldsymbol{\alpha}} \prod_{b=1}^B (\mathbf{x}_2^{(b)})^{\boldsymbol{\alpha}^{(b)}}\Bigr)
\ge \sum_{b=1}^B |\boldsymbol{\alpha}^{(b)}| \gamma_b - W \delta
\ge \sum_{b=1}^B |\boldsymbol{\alpha}^{(b)}| \frac{M}{m_b} - M
= M\Bigl(\sum_{b=1}^B \frac{|\boldsymbol{\alpha}^{(b)}|}{m_b} - 1\Bigr) > 0.
$$
Reducing $s_0^{-W} F_S(\mathbf{x}_2) = 0$ modulo $\mathfrak{m}_{K_2, w}$ kills $s_0^{-W} R(\mathbf{x}_2)$ identically and gives $W_0(\overline{\mathbf{u}_2}) = 0$ with $\overline{\mathbf{u}_2} \in K_0^N \setminus \{\mathbf{0}\}$, contradicting anisotropy of $W_0$ over $K_0$.

**Part (2):** Suppose $W_0(\mathbf{u}_0) = 0$ with $\mathbf{u}_0 \in K_0^N \setminus \{\mathbf{0}\}$ and $\partial_{u_j} W_0(\mathbf{u}_0) \neq 0$ for some coordinate $u_j$ (belonging to block $b(j)$). Introduce a single scalar parameter $\lambda$ and substitute $\mathbf{X}^{(b)} = \lambda^{a_b} \mathbf{u}^{(b)}$. Every monomial in $R$ acquires $\lambda$-exponent $\sum_{b=1}^B a_b |\boldsymbol{\alpha}^{(b)}| = W \sum_{b=1}^B |\boldsymbol{\alpha}^{(b)}| / m_b > W$; since this exponent is an integer, it is $\ge W + 1$. Thus
$$
\widetilde{F}(\lambda; \mathbf{u}) := \lambda^{-W} F_S\bigl(\lambda^{a_1} \mathbf{u}^{(1)}, \dots, \lambda^{a_B} \mathbf{u}^{(B)}\bigr) = W_0(\mathbf{u}) + \lambda \widetilde{R}(\lambda; \mathbf{u}) \in K_0[\lambda, \mathbf{u}].
$$
Fix all coordinates $\mathbf{u}_{\neq j}$ at $\mathbf{u}_{0, \neq j}$, shift $u_j = u_{0, j} + Z$, and specialize $\lambda = t^k \in K_0^\times$ with $k \in \mathbb{Z}_{\ge 1}$, setting $h_k(Z) := \widetilde{F}(t^k; \mathbf{u}_{0, \neq j}, u_{0, j} + Z) \in K_0[Z]$. Because only non-negative powers of $\lambda = t^k$ appear in $\widetilde{F}(\lambda; \mathbf{u}_{0, \neq j}, u_{0, j} + Z) \in K_0[\lambda, Z]$, there exists a fixed integer $C \in \mathbb{Z}_{\ge 0}$ independent of $k \ge 1$ such that $g_k(Z) := t^C h_k(Z) \in \mathbb{F}_p[[t]][Z]$ has $\mathbb{F}_p[[t]]$-integral coefficients for ALL $k \ge 1$. As $k \to +\infty$, $v_t(g_k(0)) = C + k + v_t(\widetilde{R}(t^k; \mathbf{u}_0)) \to +\infty$, whereas $v_t(g_k'(0)) = C + v_t(\partial_{u_j} W_0(\mathbf{u}_0)) < \infty$ stabilizes for all $k \gg 0$. Hence for every $k \gg 0$, the exact $t$-adic Newton–Hensel hypothesis $v_t(g_k(0)) > 2\, v_t(g_k'(0))$ holds literally in $\mathbb{F}_p[[t]][Z]$. By **Bourbaki (1972, Ch. III §4.5 Cor. 2)**, there exists a unique $Z(t^k) \in \mathbb{F}_p[[t]]$ with $g_k(Z(t^k)) = 0$ and $g_k'(Z(t^k)) \neq 0$, yielding $u_j(t^k) := u_{0, j} + Z(t^k) \in K_0$ with $\widetilde{F}(t^k; \mathbf{u}(t^k)) = 0$ and $\partial_{u_j} \widetilde{F}(t^k; \mathbf{u}(t^k)) \neq 0$. Setting $\mathbf{X}^{(b)}(t^k) := t^{k a_b} \mathbf{u}^{(b)}(t^k) \in K_0^{N_b}$ gives $F_S(\mathbf{X}(t^k)) = 0$ and, by the chain rule,
$$
\frac{\partial F_S}{\partial X_j}\bigl(\mathbf{X}(t^k)\bigr) = t^{k(W - a_{b(j)})} \frac{\partial \widetilde{F}}{\partial u_j}\bigl(t^k; \mathbf{u}(t^k)\bigr) \neq 0,
$$
so $\mathbf{X}(t^k) \in V_S^{\mathrm{sm}}(K_0)$. Because $K_0 = \mathbb{F}_p((t))$ is Henselian and hence large (**Pop 1996, Prop. 1.1; Pop 2010, §1**), $V_S^{\mathrm{sm}}(K_0)$ is Zariski-dense in the geometrically integral variety $V_S$, whence **$U_S(K_0) \neq \emptyset$**.

- **Proof of (2a):** Suppose $\gcd(m_a, m_b) = 1$ for $a \neq b$. Pick any nonzero $\mathbf{v}_a \in K_0^{N_a} \setminus \{\mathbf{0}\}$, $\mathbf{v}_b \in K_0^{N_b} \setminus \{\mathbf{0}\}$. Anisotropy of $H_{m_a}^{(a)}$ and $H_{m_b}^{(b)}$ gives $\alpha := H_{m_a}^{(a)}(\mathbf{v}_a) \in K_0^\times$ and $\beta := H_{m_b}^{(b)}(\mathbf{v}_b) \in K_0^\times$. Choose Bézout integers $r, s \in \mathbb{Z}$ with $r m_a - s m_b = 1$, set $\gamma := -\beta/\alpha \in K_0^\times$, and put $\mathbf{u}_0^{(a)} := \gamma^r \mathbf{v}_a$, $\mathbf{u}_0^{(b)} := \gamma^s \mathbf{v}_b$, and $\mathbf{u}_0^{(c)} := \mathbf{0}$ for $c \notin \{a, b\}$. Then
  $$
  W_0(\mathbf{u}_0) = \alpha \gamma^{r m_a} + \beta \gamma^{s m_b} = \gamma^{s m_b}\bigl(\alpha \gamma^{r m_a - s m_b} + \beta\bigr) = \gamma^{s m_b}(\alpha(-\beta/\alpha) + \beta) = 0.
  $$
  Since $\gcd(m_a, m_b) = 1$, at least one of $m_a, m_b$ is prime to $p$ — say $p \nmid m_a$. By Euler's homogeneous identity on block $a$, $\mathbf{u}_0^{(a)} \cdot \nabla_{\mathbf{u}^{(a)}} W_0(\mathbf{u}_0) = m_a H_{m_a}^{(a)}(\mathbf{u}_0^{(a)}) = m_a \alpha \gamma^{r m_a} \neq 0$, so $\nabla W_0(\mathbf{u}_0) \neq \mathbf{0}$.
- **Proof of (2b):** If $p \nmid m_b$ on an active block $\mathbf{u}_0^{(b)} \neq \mathbf{0}$, anisotropy of $H_{m_b}^{(b)}$ gives $H_{m_b}^{(b)}(\mathbf{u}_0^{(b)}) \neq 0$, so Euler's identity yields $\mathbf{u}_0^{(b)} \cdot \nabla H_{m_b}^{(b)}(\mathbf{u}_0^{(b)}) = m_b H_{m_b}^{(b)}(\mathbf{u}_0^{(b)}) \neq 0$; hence in both subcases $\nabla W_0(\mathbf{u}_0) \neq \mathbf{0}$.

**Part (3)** is immediate from the negation of (1) and (2b). $\square$

### 1.3 Direct Applications to Nonlinear & Multi-Variable $S$-Deformations of `#272` $V_{\mathrm{even}}^{(6)}$ ($p = 7$)

Take $B = 3$ blocks on $\overline{F}_{12}$: $H_4^{(1)}(X_1, \dots, X_4) := X_1^4 + X_2^4 + t^2(X_3^4 + X_4^4)$ ($m_1 = 4$, anisotropic over $\mathbb{F}_7((t))$), $H_6^{(2)}(X_5) := t X_5^6$ ($m_2 = 6$, anisotropic), plus a nonlinear deformation block $H_{m_3}^{(3)}(\mathbf{S})$:

1. **Vacuity Witness — $F_{\mathrm{even}, -3 t S^2}^{(6)} := \overline{F}_{12} - 3 t S^2 + R = 0$ ($m_3 = 2$, $W = 12$):**
   On $W_0 = X_1^4 + X_2^4 + t^2(X_3^4 + X_4^4) + t(X_5^6 - 3 S^2)$ over $\mathbb{F}_7((t))$: $v_t(X_1^4 + X_2^4) \equiv 0 \pmod 4$ and $v_t(t^2(X_3^4 + X_4^4)) \equiv 2 \pmod 4$ are ALWAYS even, while $v_t(t X_5^6) \equiv 1 \pmod 6$ (leading residue in $(\mathbb{F}_7^\times)^6 = \{1\}$) and $v_t(-3 t S^2) \equiv 1 \pmod 2$ (with $3 (\mathbb{F}_7^\times)^2 = \{3, 5, 6\}$). Since $1 \notin \{3, 5, 6\}$, $x^6 - 3 s^2 \equiv 0 \pmod 7$ has ONLY $(0, 0)$, so $v_t(t(X_5^6 - 3 S^2))$ is ALWAYS odd whenever $(X_5, S) \neq (0, 0)$! Hence $W_0$ is **100% weighted-anisotropic over $\mathbb{F}_7((t))$**, and by **`Theorem S18.1(1)`**, $F_{\mathrm{even}, -3 t S^2}^{(6)}$ is **100% VACUOUS** in $\mathfrak{m}_{K_2, w}^6 \setminus \{\mathbf{0}\}$ over EVERY arbitrary-rank $K_2 \models T_{\mathrm{base}}$! (Verified exhaustively in `verify_golden_bridge_veven_wave18.py`, `[PASS S18-1]`: `48/48` + `48/48` anisotropic!)
2. **Cone-Vertex Escape — $F_{\mathrm{even}, -t S^2}^{(6)} := \overline{F}_{12} - t S^2 + R = 0$:** At $X_1 = \dots = X_4 = 0, X_5 = 1, S = 1$, $W_0 = t(1^6 - 1^2) = 0$ with $7 \nmid 2$, closed unconditionally by **`Theorem S18.1(2b)`**!
3. **Coprime-Degree Escape — $F_{\mathrm{even}, -c t^r S^3}^{(6)} := \overline{F}_{12} - c t^r S^3 + R = 0$ (ALL $c \in \mathbb{F}_7^\times$, ALL $r \in \mathbb{Z}$):** Since $\gcd(m_1, m_3) = \gcd(4, 3) = 1$, closed unconditionally by **`Theorem S18.1(2a)`**!
4. **Multi-Variable Anisotropic Quadratic Escape (`TRAP 18-3`!) — $F_{\mathrm{even}, -(S_1^2 + t S_2^2)}^{(6)} := \overline{F}_{12} - (S_1^2 + t S_2^2) + R = 0$:** Here $H_2^{(3)}(S_1, S_2) = -(S_1^2 + t S_2^2)$ is anisotropic over $\mathbb{F}_7((t))$, yet $W_0(1, 0, 0, 0, 0; 1, 0) = 1^4 - 1^2 = 0$ with $7 \nmid 2$, closed unconditionally by **`Theorem S18.1(2b)`**!
5. **Multi-Variable Anisotropic Quartic Escape (Harmonizing `#289` `[18A-2]`):** For `py-lab-w4`'s $-(S_1^4 + S_2^4)$ (with $48/48$ anisotropic mod $7$), $W_0(1, 0, 0, 0, 0; 1, 0) = 1^4 - 1^4 = 0$ with $7 \nmid 4$, closed unconditionally by **`Theorem S18.1(2b)`**!

---

## §2. Mission S-18A (Front 2): Fixed-$s$ Closure of $V_{\mathrm{even}, s}^{(6)}$ and the Extremal Non-Reduced $e$-th Power Peel Theorem

### 2.1 Complete Fixed-$s$ Anatomy of $V_{\mathrm{even}, s}^{(6)}$ and Shifted Deformations (`Theorem S18.2(1)`)

**Theorem S18.2(1) (Fixed-$s$ Closure of $V_{\mathrm{even}, s}^{(6)}$ and Arbitrary Shifted $\mathfrak{m}_{K_1, w}$-Deformations).**  
*Let $p = 7$, and let $K_1 \subseteq_{\mathcal{L}_{\mathrm{val}}(t)} K_2 \models T_{\mathrm{ext}}$ be arbitrary non-standard models.*
1. **(Exact Mod-$12$ Solvability / Vacuity Classification for Unshifted $V_{\mathrm{even}, s}^{(6)}$):** *For any fixed parameter $s \in \mathfrak{m}_{K_1, w} \setminus \{0\}$, pick $\pi_0 \in \mathfrak{m}_{K_1, w} \setminus \{0\}$ with $w(\pi_0) = \frac{1}{12} w(s)$ (using divisibility of $\Gamma_w(K_1)$), and write $\overline{\pi_0^{-12} s} = c t^{12 k + r} (1 + O(t)) \in k_w(K_1)^\times \subseteq \mathbb{F}_7((t))^\times$ with $c \in \mathbb{F}_7^\times$, $k \in \mathbb{Z}$, and $r \in \{0, 1, \dots, 11\}$. Consider $F_{\mathrm{even}, s}^{(6)}(\mathbf{X}) := X_1^4 + X_2^4 + t^2(X_3^4 + X_4^4) + t X_5^6 - s = 0$.*
   - *If $r \in \{3, 5, 9, 11\}$, OR if $r \in \{1, 7\}$ and $c \not\equiv 1 \pmod 7$, then $V_{\mathrm{even}, s}^{(6)}(\mathfrak{m}_{K_2, w}^5) = \emptyset$ (**100% VACUOUS over ALL $K_2 \models T_{\mathrm{base}}$**, sharpening `#289` `[18A-2]`'s $r = 3$ result to the exact complete mod-$12$ obstruction set!).*
   - *In ALL remaining cases — namely $r \in \{0, 2, 4, 6, 8, 10\}$ with arbitrary $c \in \mathbb{F}_7^\times$ (since $\{1, 2, 4\} + \{1, 2, 4\} = \mathbb{F}_7^\times$, so $X_1^4 + X_2^4$ surjects onto $\mathbb{F}_7^\times$), OR $r \in \{1, 7\}$ with $c \equiv 1 \pmod 7$ — $V_{\mathrm{even}, s}^{(6)}$ admits an immediate smooth $K_0$-point on $\overline{F}_{12}(\mathbf{Y}) = \overline{\pi_0^{-12} s}$ ($7 \nmid 4$ and $7 \nmid 6$), lifting via $\aleph_1$-saturation + Hensel + Pop to **$U(K_1) \neq \emptyset$ UNCONDITIONALLY** (requiring only $K_1 \models T_{\mathrm{base}}$!).*
2. **(Arbitrary Shifted $\mathfrak{m}_{K_1, w}$-Deformations Over $K_1 \subseteq K_2 \models T_{\mathrm{ext}}$):** *Let $V = \{F(\mathbf{X}) = 0\} \subset \mathbb{A}^5_{K_1}$ be ANY geometrically integral hypersurface with primitive $F \in \mathcal{O}_{K_1, w}[\mathbf{X}]$ whose coarse reduction equals $\overline{F}(\mathbf{X}) = \overline{F}_{12}(\mathbf{X}) = X_1^4 + X_2^4 + t^2(X_3^4 + X_4^4) + t X_5^6$ (including arbitrary hidden $\mathfrak{m}_{K_1, w}$-shifts and mixed-degree perturbations!). If $U(K_2) \cap \mathfrak{m}_{K_2, w}^5 \neq \emptyset$, then **$U(K_1) \neq \emptyset$ UNCONDITIONALLY**.*

*Proof.*
For (1), rescaling $X_1, \dots, X_4 = \pi_0^3 Y_1, \dots, \pi_0^3 Y_4$ and $X_5 = \pi_0^2 Y_5$ puts $\pi_0^{-12} F_{\mathrm{even}, s}^{(6)}(\mathbf{X}) = \overline{F}_{12}(\mathbf{Y}) - \pi_0^{-12} s$. Since $\overline{F}_{12}$ is weighted-anisotropic over $\mathbb{F}_7((t))$, any zero $\mathbf{x}_2 \in \mathfrak{m}_{K_2, w}^5$ MUST satisfy $\min(4 w(x_{2,1}), \dots, 4 w(x_{2,4}), 6 w(x_{2,5})) = w(s) = 12 w(\pi_0)$, forcing $\mathbf{y}_2 \in \mathcal{O}_{K_2, w}^5$ and $\overline{F}_{12}(\overline{\mathbf{y}_2}) = \overline{\pi_0^{-12} s}$. Now $v_t(Y_1^4 + Y_2^4) \in \{0, 4, 8\} \pmod{12}$ and $v_t(t^2(Y_3^4 + Y_4^4)) \in \{2, 6, 10\} \pmod{12}$ (as $Y_1^4 + Y_2^4$ is anisotropic mod $7$ and hits every element of $\mathbb{F}_7^\times$), while $v_t(t Y_5^6) \in \{1, 7\} \pmod{12}$ with leading residue $y_{5,0}^6 \equiv 1 \pmod 7$. This yields the exact vacuity vs. smooth-lifting dichotomy; for every smooth $\mathbb{F}_7((t))$-zero $\overline{\mathbf{y}}_0$, weighted Euler gives $\mathbf{a} \cdot (\overline{\mathbf{y}}_0 \odot \nabla \overline{F}_{12}(\overline{\mathbf{y}}_0)) = 12 \overline{\pi_0^{-12} s} \neq 0$, so 1D Hensel in $\aleph_1$-saturated $K_1^* \succeq K_1$ (where $k_w(K_1^*) = \mathbb{F}_7((t))$) + **Pop (1996, Prop. 1.1)** yields $U(K_1^*) \neq \emptyset$, hence $U(K_1) \neq \emptyset$.

For (2), $\overline{F} = \overline{F}_{12}$ is weighted-homogeneous of degree $W = 12$ for weights $\mathbf{a} = (3, 3, 3, 3, 2)$ with $p = 7 \nmid 12$ and weighted-anisotropic over $\mathbb{F}_7((t))$ (`#272` `Thm. 17B.1(2)(b)`). Hence Wave-17 **`Theorem S17.3`** (`notes/final_boss_git_blowup_wave17.md` §3, 100% double-sealed in `#286`, after `#279` `RT-S17-1` patch!) applies verbatim over arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{ext}}$, maximizing the weighted Gauss-content scale $\delta_{\mathbf{a}}$ at an extremal center $\mathbf{c}^* \in \mathfrak{m}_{K_1, w}^5$ and producing a smooth $\mathbb{F}_7((t))$-zero that lifts to $U(K_1) \neq \emptyset$. $\square$

---

### 2.2 Theorem S18.2(2) (Extremal Non-Reduced $e$-th Power Peel Theorem — Crushing Wave-17 `Thm. S17.4(2a)`)

In Wave 17 (`notes/final_boss_git_blowup_wave17.md` `Theorem S17.4(2a)`), the #1 non-reduced residual frontier was the family of **$m_0 \ge 4$ non-reduced squares** (exemplified by $(Q_4(\mathbf{X}) - u)^2 + u^3 X_1^4 = 0$, where rescaling $X_i = u^{1/2} Y_i$ yields $(Q_4(\mathbf{Y}) - 1)^2 + u^3 Y_1^4 = 0$ whose coarse reduction is a non-reduced square $\overline{P_0}(\mathbf{Y})^2$ with $\nabla \overline{F} \equiv \mathbf{0}$ identically!). We now crush ALL $p \nmid e$ non-reduced $e$-th power hypersurfaces — including arbitrary hidden $\mathfrak{m}_{K_1, w}$-shifts of the base factor $P_0$ — over arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{ext}}$.

**Theorem S18.2(2) (Extremal Non-Reduced $e$-th Power Peel Theorem).**  
*Let $K_1 \subseteq_{\mathcal{L}_{\mathrm{val}}(t)} K_2 \models T_{\mathrm{ext}}$ be arbitrary non-standard models ($p \ge 2$). Let $V = \{F(\mathbf{Y}) = 0\} \subset \mathbb{A}^n_{K_1}$ ($n \ge 2$) be a geometrically integral hypersurface with nonempty Zariski-open subset $U \subseteq V$, defined by a primitive polynomial $F \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$ of total degree $D = e d_0$ ($e \ge 2$, $d_0 \ge 1$) with **$p \nmid e$**. Suppose:*
1. *(Non-Reduced $e$-th Power Reduction):* $\overline{F}(\mathbf{Y}) = \bar c_0\, \overline{P_0}(\mathbf{Y})^e \in k_w(K_1)[\mathbf{Y}]$, *where $\bar c_0 \in k_w(K_1)^\times$ and $\overline{P_0} \in k_w(K_1)[\mathbf{Y}]$ is non-constant, squarefree (e.g., irreducible) of degree $d_0$.*
2. *(Integral $K_2$-Witness):* *There exists $\mathbf{y}_2 \in \mathcal{O}_{K_2, w}^n \cap U(K_2)$ whose coarse residue $\overline{\mathbf{y}_2} \in k_w(K_2)^n \subseteq \mathbb{F}_p((t))^n$ lies on the smooth locus $\{\overline{P_0} = 0\}^{\mathrm{sm}}(\mathbb{F}_p((t)))$.*

*Fix a monomial $\mathbf{Y}^{\boldsymbol{\beta}_0}$ appearing in $\overline{P_0}$ with nonzero coefficient $\bar a_{\boldsymbol{\beta}_0} \in k_w(K_1)^\times$, and pick lifts $P_0 \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$ ($\deg P_0 = d_0$, $[\mathbf{Y}^{\boldsymbol{\beta}_0}] P_0 = a_{\boldsymbol{\beta}_0}$) and $c_0 \in \mathcal{O}_{K_1, w}^\times$. Then:*
- **(A) (Global Extremal Peeling & Non-Divisibility):** *Over the gauge-fixed affine parameter space $\mathcal{A} := \{(P_{\boldsymbol{\lambda}}, c_\mu) : \deg(P_{\boldsymbol{\lambda}} - P_0) \le d_0,\; [\mathbf{Y}^{\boldsymbol{\beta}_0}] P_{\boldsymbol{\lambda}} = a_{\boldsymbol{\beta}_0},\; c_\mu = c_0 + \mu\} \cong K_1^{M_0}$ ($M_0 = \binom{n + d_0}{d_0}$), the Gauss-content valuation $w_{\mathrm{Gauss}}(F - c_\mu P_{\boldsymbol{\lambda}}^e)$ attains a **finite global maximum** $\delta_* \in \Gamma_{w, >0}(K_1)$ at a point $(P_*, c_*) \in \mathcal{A}$ satisfying $P_* - P_0 \in \mathfrak{m}_{K_1, w}[\mathbf{Y}]$ and $c_* - c_0 \in \mathfrak{m}_{K_1, w}$. Writing $F(\mathbf{Y}) = c_* P_*(\mathbf{Y})^e + \pi_*^e \widetilde{R}(\mathbf{Y})$ with $w(\pi_*) = \delta_* / e \in \Gamma_{w, >0}(K_1)$ and $\widetilde{R} \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$ primitive, we have*
  $$
  \overline{P_0}(\mathbf{Y})^{e - 1} \;\nmid\; \overline{\widetilde{R}}(\mathbf{Y}) \qquad \text{in } k_w(K_1)[\mathbf{Y}]
  $$
  *(in particular, for $e = 2$, $\overline{\widetilde{R}}|_{\{\overline{P_0} = 0\}} \not\equiv 0$).*
- **(B) (Unconditional Smooth Closure via Codim-$2$ Peeled Complete Intersection):** *The peeled codim-$2$ complete intersection $V_{\mathrm{peel}} \subset \mathbb{A}^{n + 1}_{K_1}$ defined by*
  $$
  G_1(\mathbf{Y}, \widetilde{W}) := P_*(\mathbf{Y}) - \pi_* \widetilde{W} = 0, \qquad G_2(\mathbf{Y}, \widetilde{W}) := c_* \widetilde{W}^e + \widetilde{R}(\mathbf{Y}) = 0
  $$
  *automatically contains the integral witness $(\mathbf{y}_2, \tilde w_2) \in V_{\mathrm{peel}}(\mathcal{O}_{K_2, w})$ where $\tilde w_2 := \pi_*^{-1} P_*(\mathbf{y}_2) \in \mathcal{O}_{K_2, w}$. Moreover, **$U(K_1) \neq \emptyset$ UNCONDITIONALLY** whenever ANY ONE of the following three conditions holds:*
  - **(i)** $\overline{\widetilde{R}}(\overline{\mathbf{y}_2}) \neq 0$; *OR*
  - **(ii)** $\overline{\widetilde{R}}|_{\{\overline{P_0} = 0\}}$ *admits ANY simple $\mathbb{F}_p((t))$-zero $\bar{\mathbf{y}}_1 \in \{\overline{P_0} = 0\}^{\mathrm{sm}}(\mathbb{F}_p((t)))$ (i.e., $\nabla \overline{P_0}(\bar{\mathbf{y}}_1)$ and $\nabla \overline{\widetilde{R}}(\bar{\mathbf{y}}_1)$ are $\mathbb{F}_p((t))$-linearly independent); OR*
  - **(iii)** *there exists ANY $\bar{\mathbf{y}}_0 \in \{\overline{P_0} = 0\}^{\mathrm{sm}}(\mathbb{F}_p((t)))$ with $-\overline{\widetilde{R}}(\bar{\mathbf{y}}_0)/\bar c_0 \in (\mathbb{F}_p((t))^\times)^e$.*

*Proof.*
**Step 1 (Monic-Gauge Global UFD Trapping in $\mathfrak{m}_{K_1, w}^{M_0} \subset \mathcal{O}_{K_1, v}^{M_0}$):**
Set $\delta_1 := w_{\mathrm{Gauss}}(F - c_0 P_0^e) > 0$. We claim that EVERY $(\boldsymbol{\lambda}, \mu) \in K_1^{M_0}$ satisfying $w_{\mathrm{Gauss}}(F - c_\mu P_{\boldsymbol{\lambda}}^e) > 0$ MUST lie in $\mathfrak{m}_{K_1, w}^{M_0}$.

Indeed, let $\gamma_P := w_{\mathrm{Gauss}}(P_{\boldsymbol{\lambda}})$. Because the $\mathbf{Y}^{\boldsymbol{\beta}_0}$-coefficient of $P_{\boldsymbol{\lambda}}$ is pinned at $a_{\boldsymbol{\beta}_0}$ with $w(a_{\boldsymbol{\beta}_0}) = 0$, we always have $\gamma_P \le 0$. Since $w_{\mathrm{Gauss}}(F) = 0$ and $w_{\mathrm{Gauss}}(F - c_\mu P_{\boldsymbol{\lambda}}^e) > 0$, Gauss's Lemma for $w$ gives
$$
0 = w_{\mathrm{Gauss}}(c_\mu P_{\boldsymbol{\lambda}}^e) = w(c_\mu) + e \gamma_P.
$$
Choose $\pi_P \in K_1^\times$ with $w(\pi_P) = \gamma_P$, and set $\widehat{P} := \pi_P^{-1} P_{\boldsymbol{\lambda}} \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$ (primitive) and $\hat c := c_\mu \pi_P^e \in \mathcal{O}_{K_1, w}^\times$. Reducing $c_\mu P_{\boldsymbol{\lambda}}^e \equiv F \pmod{\mathfrak{m}_{K_1, w}}$ yields
$$
\overline{\hat c} \cdot \overline{\widehat{P}}(\mathbf{Y})^e = \bar c_0 \cdot \overline{P_0}(\mathbf{Y})^e \qquad \text{in the UFD } k_w(K_1)[\mathbf{Y}].
$$
Because $\overline{P_0}$ is non-constant and squarefree, comparing prime factorizations in the UFD $k_w(K_1)[\mathbf{Y}]$ forces $\overline{\widehat{P}} = \alpha \overline{P_0}$ for some $\alpha \in k_w(K_1)^\times$, whence $[\mathbf{Y}^{\boldsymbol{\beta}_0}]\overline{\widehat{P}} = \alpha \bar a_{\boldsymbol{\beta}_0} \neq 0$.
- If $\gamma_P < 0$, then $[\mathbf{Y}^{\boldsymbol{\beta}_0}] \widehat{P} = \pi_P^{-1} a_{\boldsymbol{\beta}_0}$ has $w(\pi_P^{-1} a_{\boldsymbol{\beta}_0}) = -\gamma_P > 0$, giving $[\mathbf{Y}^{\boldsymbol{\beta}_0}] \overline{\widehat{P}} = 0$, a contradiction!
- Thus $\gamma_P = 0$ (so we may take $\pi_P = 1$, $\widehat{P} = P_{\boldsymbol{\lambda}} \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$, and $c_\mu \in \mathcal{O}_{K_1, w}^\times$). Comparing the $\mathbf{Y}^{\boldsymbol{\beta}_0}$-coefficient in $\overline{P_{\boldsymbol{\lambda}}} = \alpha \overline{P_0}$ forces $\bar a_{\boldsymbol{\beta}_0} = \alpha \bar a_{\boldsymbol{\beta}_0} \implies \alpha = 1$, hence $\overline{P_{\boldsymbol{\lambda}}} = \overline{P_0}$ and $\overline{c_\mu} = \bar c_0$, i.e. $(\boldsymbol{\lambda}, \mu) \in \mathfrak{m}_{K_1, w}^{M_0} \subset \mathcal{O}_{K_1, v}^{M_0}$!

**Step 2 (Extremal Maximization via Mod-$q$ Separation):**
Let $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_{N_D}$ list all monomials of degree $\le D$ in $\mathbf{Y}$, let $r_{\boldsymbol{\alpha}_s}(\boldsymbol{\lambda}, \mu) := [\mathbf{Y}^{\boldsymbol{\alpha}_s}](F - c_\mu P_{\boldsymbol{\lambda}}^e) \in K_1[\boldsymbol{\lambda}, \mu]$, pick any integer $q > N_D$, and set
$$
\Phi_{\mathrm{sq}}(\boldsymbol{\lambda}, \mu) := \sum_{s=1}^{N_D} t^s\, r_{\boldsymbol{\alpha}_s}(\boldsymbol{\lambda}, \mu)^q \in K_1[\boldsymbol{\lambda}, \mu].
$$
Because $\Gamma_{K_1}$ is a $\mathbb{Z}$-group with $v(t) = 1$, the $N_D$ terms have pairwise distinct $v$-valuations modulo $q \Gamma_{K_1}$ (as $1 \le s \le N_D < q$ and $\mathbb{Z} \cap q \Gamma_{K_1} = q \mathbb{Z}$). By the strict ultrametric inequality:
- $v(\Phi_{\mathrm{sq}}(\boldsymbol{\lambda}, \mu)) = \min_{1 \le s \le N_D} (s + q\, v(r_{\boldsymbol{\alpha}_s}(\boldsymbol{\lambda}, \mu)))$ and $w(\Phi_{\mathrm{sq}}(\boldsymbol{\lambda}, \mu)) = q\, w_{\mathrm{Gauss}}(F - c_\mu P_{\boldsymbol{\lambda}}^e)$ for all $(\boldsymbol{\lambda}, \mu) \in K_1^{M_0}$;
- $\Phi_{\mathrm{sq}}$ has **NO zero** in $K_1^{M_0}$, because $\Phi_{\mathrm{sq}}(\boldsymbol{\lambda}, \mu) = 0 \implies F(\mathbf{Y}) = c_\mu P_{\boldsymbol{\lambda}}(\mathbf{Y})^e$ identically, contradicting geometric integrality of $V = \{F = 0\}$ (since $e \ge 2$).

By extremality of $(K_1, v) \models T_{\mathrm{ext}}$, $v(\Phi_{\mathrm{sq}}(\mathcal{O}_{K_1, v}^{M_0}))$ attains a finite maximum at some $(\boldsymbol{\lambda}_*, \mu_*) \in \mathcal{O}_{K_1, v}^{M_0}$. Since $(\mathbf{0}, 0) \in \mathcal{O}_{K_1, v}^{M_0}$ already yields $w(\Phi_{\mathrm{sq}}(\mathbf{0}, 0)) = q \delta_1 > 0$, while Step 1 proves $w(\Phi_{\mathrm{sq}}(\boldsymbol{\lambda}, \mu)) \le 0$ for all $(\boldsymbol{\lambda}, \mu) \in K_1^{M_0} \setminus \mathcal{O}_{K_1, v}^{M_0}$, $(P_*, c_*) := (P_{\boldsymbol{\lambda}_*}, c_{\mu_*})$ is a **global maximizer** of $w_{\mathrm{Gauss}}(F - c_\mu P_{\boldsymbol{\lambda}}^e)$ over all of $K_1^{M_0}$, with $\delta_* := w_{\mathrm{Gauss}}(F - c_* P_*^e) \ge \delta_1 > 0$ and $(\boldsymbol{\lambda}_*, \mu_*) \in \mathfrak{m}_{K_1, w}^{M_0}$.

**Step 3 (Proof of $\overline{P_0}^{e - 1} \nmid \overline{\widetilde{R}}$):**
By divisibility of $\Gamma_w(K_1)$, pick $\pi_* \in \mathfrak{m}_{K_1, w} \setminus \{0\}$ with $w(\pi_*) = \delta_* / e > 0$, and write $F - c_* P_*^e = \pi_*^e \widetilde{R}$ with $\widetilde{R} \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$ primitive ($\deg \widetilde{R} \le D = e d_0$). Suppose for contradiction that $\overline{\widetilde{R}} = \overline{P_0}^{e - 1} \overline{Q}$ in $k_w(K_1)[\mathbf{Y}]$ with $\overline{Q} \neq 0$; then $\deg \overline{Q} \le e d_0 - (e - 1) d_0 = d_0$. Decompose $\overline{Q}$ along the pinned monomial $\mathbf{Y}^{\boldsymbol{\beta}_0}$:
$$
\overline{Q}(\mathbf{Y}) = \overline{\eta}\, \overline{P_0}(\mathbf{Y}) + \overline{Q_1}(\mathbf{Y}), \qquad \overline{\eta} := \frac{[\mathbf{Y}^{\boldsymbol{\beta}_0}] \overline{Q}}{\bar a_{\boldsymbol{\beta}_0}} \in k_w(K_1),
$$
so that $[\mathbf{Y}^{\boldsymbol{\beta}_0}] \overline{Q_1} = 0$ and $\deg \overline{Q_1} \le d_0$. Lift $\overline{\eta}, \overline{Q_1}$ to $\eta \in \mathcal{O}_{K_1, w}$ and $Q_1 \in \mathcal{O}_{K_1, w}[\mathbf{Y}]$ with $[\mathbf{Y}^{\boldsymbol{\beta}_0}] Q_1 = 0$ and $\deg Q_1 \le d_0$. Since **$p \nmid e$** and $c_* \in \mathcal{O}_{K_1, w}^\times$, we have $(e c_*)^{-1} \in \mathcal{O}_{K_1, w}^\times$. Define the gauge-preserving perturbation
$$
c' := c_* + \pi_*^e \eta, \qquad P'(\mathbf{Y}) := P_*(\mathbf{Y}) + \pi_*^e (e c_*)^{-1} Q_1(\mathbf{Y}) \quad \in \mathcal{A}.
$$
Expanding in powers of $\pi_*^e$ gives
$$
c' (P')^e = c_* P_*^e + \pi_*^e P_*^{e - 1}\bigl(\eta P_* + Q_1\bigr) + O(\pi_*^{2e}),
$$
whence $\pi_*^{-e}(F - c' (P')^e) = \widetilde{R} - P_*^{e - 1}(\eta P_* + Q_1) + O(\pi_*^e) \equiv \overline{\widetilde{R}} - \overline{P_0}^{e - 1} \overline{Q} = 0 \pmod{\mathfrak{m}_{K_1, w}}$. Thus $w_{\mathrm{Gauss}}(F - c' (P')^e) > e w(\pi_*) = \delta_*$, contradicting maximality of $\delta_*$! This proves **(A)**.

**Step 4 (Integral Witness, Full-Rank-$2$ Jacobian, and Smooth Lifting to $U(K_1) \neq \emptyset$):**
On $\mathbf{y}_2 \in \mathcal{O}_{K_2, w}^n$ with $F(\mathbf{y}_2) = 0$, we have $c_* P_*(\mathbf{y}_2)^e = -\pi_*^e \widetilde{R}(\mathbf{y}_2) \in \pi_*^e \mathcal{O}_{K_2, w}$, so $e\, w(P_*(\mathbf{y}_2)) \ge e\, w(\pi_*) \implies w(P_*(\mathbf{y}_2)) \ge w(\pi_*)$. Thus $\tilde w_2 := \pi_*^{-1} P_*(\mathbf{y}_2) \in \mathcal{O}_{K_2, w}$ automatically, and $(\mathbf{y}_2, \tilde w_2) \in V_{\mathrm{peel}}(\mathcal{O}_{K_2, w})$.

The coarse reduction $\overline{V}_{\mathrm{peel}}$ has block lower-triangular Jacobian at any $(\bar{\mathbf{y}}_0, \bar{\tilde w}_0) \in \overline{V}_{\mathrm{peel}}(\mathbb{F}_p((t)))$:
$$
\overline{J}(\bar{\mathbf{y}}_0, \bar{\tilde w}_0) = \begin{pmatrix} \nabla \overline{P_0}(\bar{\mathbf{y}}_0) & 0 \\ \nabla \overline{\widetilde{R}}(\bar{\mathbf{y}}_0) & e \bar c_0 \bar{\tilde w}_0^{e - 1} \end{pmatrix}.
$$
Since $p \nmid e$ and $\bar c_0 \neq 0$, $\mathrm{rank}\, \overline{J}(\bar{\mathbf{y}}_0, \bar{\tilde w}_0) = 2$ whenever $\nabla \overline{P_0}(\bar{\mathbf{y}}_0) \neq \mathbf{0}$ AND $\bar{\tilde w}_0 \neq 0$. We obtain such a rank-$2$ point $(\bar{\mathbf{y}}_0, \bar{\tilde w}_0) \in \overline{V}_{\mathrm{peel}}(\mathbb{F}_p((t)))$ in each case:
- In **(i)**, take $(\bar{\mathbf{y}}_0, \bar{\tilde w}_0) := (\overline{\mathbf{y}_2}, \overline{\tilde w_2})$: $\bar c_0 \overline{\tilde w_2}^e = -\overline{\widetilde{R}}(\overline{\mathbf{y}_2}) \neq 0 \implies \overline{\tilde w_2} \neq 0$, and $\nabla \overline{P_0}(\overline{\mathbf{y}_2}) \neq \mathbf{0}$ by hypothesis (2).
- In **(ii)**, since $\nabla \overline{P_0}(\bar{\mathbf{y}}_1)$ and $\nabla \overline{\widetilde{R}}(\bar{\mathbf{y}}_1)$ are $\mathbb{F}_p((t))$-linearly independent, the $2 \times n$ Jacobian of $(\overline{P_0}, \overline{\widetilde{R}})$ at $\bar{\mathbf{y}}_1$ has full rank $2$. By the $t$-adic Implicit Function Theorem in complete $\mathbb{F}_p((t))$ (**Grothendieck & Dieudonné 1967, EGA IV$_4$, Thm. 18.5.17**), for every sufficiently large $N \in \mathbb{Z}_{\ge 1}$ the perturbed system $\overline{P_0}(\bar{\mathbf{y}}) = 0$, $\overline{\widetilde{R}}(\bar{\mathbf{y}}) = -\bar c_0 t^{e N}$ admits a solution $\bar{\mathbf{y}}_0 \in \{\overline{P_0} = 0\}^{\mathrm{sm}}(\mathbb{F}_p((t)))$; setting $\bar{\tilde w}_0 := t^N \in \mathbb{F}_p((t))^\times$ gives $\mathrm{rank}\,\overline{J}(\bar{\mathbf{y}}_0, \bar{\tilde w}_0) = 2$.
- In **(iii)**, choose $\bar{\tilde w}_0 \in \mathbb{F}_p((t))^\times$ with $\bar{\tilde w}_0^e = -\overline{\widetilde{R}}(\bar{\mathbf{y}}_0) / \bar c_0$.

Now let $K_1^* \succeq K_1$ be an $\aleph_1$-saturated elementary extension of $(K_1, v)$. Because $k_w(K_1) \subseteq \mathbb{F}_p((t))$ is $t$-adically dense (containing $\mathbb{F}_p(t)$), every power series $\sum_{k=0}^\infty a_k t^k \in \mathbb{F}_p[[t]]$ realizes the countable partial type $\{v(Z - \sum_{k=0}^N a_k t^k) \ge N + 1 : N \in \mathbb{N}\}$ in $K_1^*$, so **$k_w(K_1^*) = \mathbb{F}_p((t))$**. Pick $j_0 \in \{1, \dots, n\}$ with $\partial_{Y_{j_0}} \overline{P_0}(\bar{\mathbf{y}}_0) \neq 0$; then the $2 \times 2$ minor of $\overline{J}(\bar{\mathbf{y}}_0, \bar{\tilde w}_0)$ in columns $(Y_{j_0}, \widetilde{W})$ is $e \bar c_0 \bar{\tilde w}_0^{e - 1} \partial_{Y_{j_0}} \overline{P_0}(\bar{\mathbf{y}}_0) \in k_w(K_1^*)^\times$. Since $(K_1^*, w)$ is Henselian (**Engler & Prestel 2005, Cor. 4.1.4**), **Grothendieck & Dieudonné (1967, EGA IV$_4$, Thm. 18.5.17)** lifts $(\bar{\mathbf{y}}_0, \bar{\tilde w}_0)$ to a solution $(\mathbf{y}^*, \tilde w^*) \in V_{\mathrm{peel}}(\mathcal{O}_{K_1^*, w})$.

Finally, $\mathbf{y}^*$ projects onto $V(K_1^*)$ (since $F(\mathbf{y}^*) = \pi_*^e G_2(\mathbf{y}^*, \tilde w^*) = 0$) AND is **automatically smooth on $V = \{F = 0\}$**:
$$
\frac{\partial F}{\partial Y_{j_0}}(\mathbf{y}^*)
= e c_* P_*(\mathbf{y}^*)^{e - 1} \frac{\partial P_*}{\partial Y_{j_0}}(\mathbf{y}^*) + \pi_*^e \frac{\partial \widetilde{R}}{\partial Y_{j_0}}(\mathbf{y}^*)
= \pi_*^{e - 1}\Bigl(e c_* (\tilde w^*)^{e - 1} \frac{\partial P_*}{\partial Y_{j_0}}(\mathbf{y}^*) + \pi_* \frac{\partial \widetilde{R}}{\partial Y_{j_0}}(\mathbf{y}^*)\Bigr).
$$
The parenthetical factor reduces modulo $\mathfrak{m}_{K_1^*, w}$ to $e \bar c_0 \bar{\tilde w}_0^{e - 1} \partial_{Y_{j_0}} \overline{P_0}(\bar{\mathbf{y}}_0) \neq 0$, so $w(\partial_{Y_{j_0}} F(\mathbf{y}^*)) = (e - 1) w(\pi_*) < +\infty$, hence $\mathbf{y}^* \in V^{\mathrm{sm}}(K_1^*)$! By **Pop (1996, Prop. 1.1; 2010, §1)**, $V^{\mathrm{sm}}(K_1^*)$ is Zariski-dense in $V$, giving $U(K_1^*) \neq \emptyset$, and by $K_1 \preceq K_1^*$, **$U(K_1) \neq \emptyset$**. $\square$

*(Remark: Theorem S18.2(2) directly crushes Wave-17 `Thm. S17.4(2a)`'s $(Q_4(\mathbf{X}) - u)^2 + u^3 X_1^4 = 0$ — matching `py-lab-w4`'s `#289` `[18A-2]` explicit CI resolution at $p = 5, 7$ — AND handles arbitrary hidden-shift squares such as $(Q_4(\mathbf{Y}) - 1 + u Y_1)^2 + u^5(Y_1^4 + t Y_2^4) = 0$ and simple-zero escapes $(Q_4(\mathbf{Y}) - 1)^2 + u^3 Y_2 = 0$; all three are verified on the original unrescaled polynomials in `[PASS S18-3]` of `verify_golden_bridge_veven_wave18.py`!)*

---

## §3. Mission S-18B: Shattering Barrier `(B1')` on 1-Dimensional Singular Loci Over Arbitrary Non-Standard $K_1 \subseteq K_2$

In Wave 17 (`notes/final_boss_git_blowup_wave17.md`), `Lemma S17.3a` and `Theorem S17.3` were blocked by **Barrier `(B1')`** when the singular locus $\Sigma := \{\overline{F} = 0\}^{\mathrm{sing}}$ has $\dim \Sigma = 1$: a witness $P_2 = (y_2, \mathbf{x}'_2) \in U(K_2)$ can specialize to a **transcendental point** $P_0 = (y_0, \mathbf{x}'_0) \in C(\mathbb{F}_p((t))) \setminus C(k_w(K_1))$ on a singular curve $C \subset \Sigma$ (with NO lift of $P_0$ in $K_1$ at all!), OR drift immediately along $C$ inside an infinitesimal disc around a $k_w(K_1)$-rational center $P_0 \in C(k_w(K_1))$. We shatter BOTH obstructions cleanly below.

### 3.1 Lemma S18.3a (Relative Algebraic Closure of $k_w(K_1)$ & Transcendental Residue Rigidity Isomorphism)

**Lemma S18.3a.** *Let $K_1 \subseteq_{\mathcal{L}_{\mathrm{val}}(t)} K_2 \models T_{\mathrm{base}}$ be arbitrary non-standard models ($p \ge 2$), with coarse valuation $w = v \bmod \mathbb{Z}$ and coarse residue fields $k_w(K_1) \subseteq k_w(K_2) \subseteq \mathbb{F}_p((t))$. Let $K_1^* \succeq K_1$ be an $\aleph_1$-saturated elementary extension (so $k_w(K_1^*) = \mathbb{F}_p((t))$). Then:*
1. **(Zero Algebraic-Irrational Gap):** *$k_w(K_1)$ is **relatively algebraically closed** in $\mathbb{F}_p((t))$. Consequently, any element $y_0 \in \mathbb{F}_p((t)) \setminus k_w(K_1)$ is **automatically transcendental** over $k_w(K_1)$.*
2. **(Transcendental Residue Rigidity Isomorphism):** *Let $y_2 \in \mathcal{O}_{K_2, w}$ have coarse residue $y_0 := \overline{y_2} \in k_w(K_2) \setminus k_w(K_1)$ (transcendental over $k_w(K_1)$ by (1)), and let $\tilde y_0 \in \mathcal{O}_{K_1^*, w}$ be **ANY** lift of $y_0$ in $K_1^*$. Then:*
   - *(a) For every nonzero polynomial $g(Y) \in K_1[Y] \setminus \{0\}$, $v(g(y_2)) = v(g(\tilde y_0)) \in \Gamma_{K_1}$. In particular, $\Gamma_{K_1(y_2)} = \Gamma_{K_1(y_2)^h} = \Gamma_{K_1}$ and $\Gamma_w(K_1(y_2)^h) = \Gamma_w(K_1)$.*
   - *(b) The $K_1$-isomorphism $y_2 \mapsto \tilde y_0$ extends uniquely to an exact $\mathcal{L}_{\mathrm{val}}(t)$-isomorphism of Henselizations (with respect to $v$):*
     $$
     \iota^h \;:\; \bigl(K_1(y_2)^h, v\bigr) \xrightarrow{\;\sim\;} \bigl(K_1(\tilde y_0)^h, v\bigr) \subseteq (K_1^*, v).
     $$
   - *(c) The induced coarse-residue isomorphism $\overline{\iota^h} : k_w(K_1(y_2)^h) \xrightarrow{\sim} k_w(K_1(\tilde y_0)^h)$ inside $\mathbb{F}_p((t))$ is **literally the identity map**: $\overline{\iota^h}(a) = a$ for all $a \in k_w(K_1(y_2)^h) \subseteq \mathbb{F}_p((t))$.*

*Proof.*
**(1)** Let $\alpha \in \mathbb{F}_p((t))$ be algebraic over $k_w(K_1)$. Choose minimal $r \ge 0$ such that $\beta := \alpha^{p^r}$ is separable over $k_w(K_1)$, with minimal polynomial $f \in k_w(K_1)[Z]$ ($f'(\beta) \neq 0$). By **Engler & Prestel (2005, Cor. 4.1.4)**, $(k_w(K_1), \bar v)$ is Henselian (as $(K_1, v)$ is Henselian), and $k_w(K_1)$ is $t$-adically dense in $\mathbb{F}_p((t))$ (containing $\mathbb{F}_p(t)$). Picking $b \in k_w(K_1)$ with $v_t(b - \beta) > 2 v_t(f'(\beta))$ yields $v_t(f(b)) > 2 v_t(f'(b))$, so Hensel's Lemma in $(k_w(K_1), \bar v)$ lifts $b$ to the unique root $\beta$ of $f$ in $\mathbb{F}_p((t))$ near $b$, forcing $\beta \in k_w(K_1)$.

Now induct downwards from $j = r$ to $j = 0$: suppose $\alpha^{p^j} \in k_w(K_1)$ ($j \ge 1$) and lift $\alpha^{p^j}$ to $c \in \mathcal{O}_{K_1, w}$. Since $K_1 \models T_{\mathrm{base}}$, $[K_1 : K_1^p] = p$ with $p$-basis $\{t\}$, so $c = \sum_{i=0}^{p-1} c_i^p t^i$ uniquely with $c_i \in K_1$. Because $v(c) = \min_i (p v(c_i) + i)$, passing modulo $\mathbb{Z}$ gives $0 \le w(c) = \min_i (p w(c_i))$, so $c_i \in \mathcal{O}_{K_1, w}$ for all $i$. Reducing modulo $\mathfrak{m}_{K_1, w}$ yields $(\alpha^{p^{j-1}})^p = \alpha^{p^j} = \sum_{i=0}^{p-1} \overline{c_i}^p t^i$ in $\mathbb{F}_p((t))$. Linear independence of $\{1, t, \dots, t^{p-1}\}$ over $\mathbb{F}_p((t))^p$ forces $\overline{c_i} = 0$ for $i \ge 1$ and $\alpha^{p^{j-1}} = \overline{c_0} \in k_w(K_1)$. Hence $\alpha \in k_w(K_1)$.

**(2a)** Let $g(Y) = \sum_{j=0}^d c_j Y^j \in K_1[Y] \setminus \{0\}$. Set $\gamma_g := \min_j w(c_j) \in \Gamma_w(K_1)$ and pick $\pi_g \in K_1^\times$ with $w(\pi_g) = \gamma_g$, so $g(Y) = \pi_g \tilde g(Y)$ with $\tilde g \in \mathcal{O}_{K_1, w}[Y]$ primitive ($w_{\mathrm{Gauss}}(\tilde g) = 0$) and $\overline{\tilde g}(Y) \in k_w(K_1)[Y] \setminus \{0\}$. Because $y_0$ is transcendental over $k_w(K_1)$, $\overline{\tilde g}(y_0) \in \mathbb{F}_p((t))^\times$ is nonzero with fine valuation $m_g := v_t(\overline{\tilde g}(y_0)) \in \mathbb{Z}$. For any $z \in \mathcal{O}_{K, w}^\times$ in any model $K \models T_{\mathrm{base}}$ (meaning $v(z) \in \mathbb{Z}$), $v(z) = \bar v(\bar z) = v_t(\bar z)$ (since $t^{-v(z)} z \in \mathcal{O}_{K, v}^\times \implies \bar t^{-v(z)} \bar z \in \mathcal{O}_{k_w(K), \bar v}^\times$). Applying this to BOTH $\tilde g(y_2) \in \mathcal{O}_{K_2, w}^\times$ and $\tilde g(\tilde y_0) \in \mathcal{O}_{K_1^*, w}^\times$ (both having identical coarse residue $\overline{\tilde g}(y_0)$ — cf. the residue-transcendental Gauss valuation in **Engler & Prestel 2005, §2.2.1**!) yields
$$
v\bigl(g(y_2)\bigr) = v(\pi_g) + v_t\bigl(\overline{\tilde g}(y_0)\bigr) = v\bigl(g(\tilde y_0)\bigr) \in \Gamma_{K_1}.
$$
Hence $\Gamma_{K_1(y_2)} = \Gamma_{K_1}$, and since the Henselization is an immediate extension (**Engler & Prestel 2005, Thm. 5.2.2**), $\Gamma_{K_1(y_2)^h} = \Gamma_{K_1(y_2)} = \Gamma_{K_1}$ and $\Gamma_w(K_1(y_2)^h) = \Gamma_w(K_1)$.

**(2b)** By (2a), $\iota : (K_1(y_2), v) \xrightarrow{\sim} (K_1(\tilde y_0), v)$ ($y_2 \mapsto \tilde y_0$) is an exact valued-field isomorphism fixing $K_1$ (hence $t$). Since both $(K_2, v)$ and $(K_1^*, v)$ are Henselian, their internal Henselizations $K_1(y_2)^h \subseteq K_2$ and $K_1(\tilde y_0)^h \subseteq K_1^*$ are uniquely $K_1$-isomorphic via the extension $\iota^h$ (**Engler & Prestel 2005, Thm. 5.2.2**).

**(2c)** Because $\iota^h$ preserves $v$ (hence $w$ and $\bar v = v_t$), the induced map $\overline{\iota^h} : k_w(K_1(y_2)^h) \xrightarrow{\sim} k_w(K_1(\tilde y_0)^h)$ is a $v_t$-isometry between subfields of $(\mathbb{F}_p((t)), v_t)$ fixing $\mathbb{F}_p[t] \subseteq k_w(K_1)$ pointwise. For any $a \in k_w(K_1(y_2)^h)$ and every $N \in \mathbb{Z}_{\ge 1}$, pick $r_N \in \mathbb{F}_p[t]$ with $v_t(a - r_N) \ge N$. Then $v_t(\overline{\iota^h}(a) - r_N) = v_t(\overline{\iota^h}(a - r_N)) = v_t(a - r_N) \ge N$, so $v_t(\overline{\iota^h}(a) - a) \ge N$ for all $N \ge 1$, whence $\overline{\iota^h}(a) = a$ identically. $\square$

---

### 3.2 Theorem S18.3 (Shattering Barrier `(B1')` on 1-Dimensional Singular Curves Over Arbitrary Non-Standard $K_1 \subseteq K_2$)

**Theorem S18.3 (1-Dimensional Singular Curve Closure Theorem).**  
*Let $V = \{F(Y, X_1, \dots, X_d) = 0\} \subset \mathbb{A}^{d + 1}_{K_1}$ ($d \ge 2$) be a geometrically integral affine hypersurface over $K_1$ with nonempty Zariski-open subset $U \subseteq V^{\mathrm{sm}}$ (valid without loss of generality by Pop's largeness whenever $U(K_2) \cap V^{\mathrm{sm}}(K_2) \neq \emptyset$), defined by a primitive $F \in \mathcal{O}_{K_1, w}[Y, \mathbf{X}']$. Suppose $P_2 = (y_2, \mathbf{x}'_2) \in \mathcal{O}_{K_2, w}^{d + 1} \cap U(K_2)$ specializes modulo $\mathfrak{m}_{K_2, w}$ to a point $P_0 = (y_0, \mathbf{x}'_0) \in C(\mathbb{F}_p((t)))$ on a $1$-dimensional singular curve $C \subset \{\overline{F} = 0\}^{\mathrm{sing}}$.*

1. **(Transcendental Centers on Non-Singular Anisotropic Double Curves — ALL $p \ge 2$, ONLY Needs $T_{\mathrm{base}}$!):**  
   *Assume $K_1 \subseteq_{\mathcal{L}_{\mathrm{val}}(t)} K_2 \models T_{\mathrm{base}}$ (NO extremality and NO $T_{\mathrm{1D}}^{\mathrm{full}}$ required!). Suppose $y_0 \in \mathbb{F}_p((t)) \setminus k_w(K_1)$, the normal Hessian $H_{\mathbf{X}'\mathbf{X}'}\overline{F}(P_0) \in M_d(\mathbb{F}_p((t)))$ is **invertible**, and the degree-$2$ normal Taylor quadric $\overline{Q}_{P_0}(\mathbf{Z}')$ of $\overline{F}(y_0, \mathbf{x}'_0 + \mathbf{Z}')$ is **anisotropic** over $\mathbb{F}_p((t))$ (NO lift of $C$ over $K_1$ required!). Then **$U(K_1) \neq \emptyset$ UNCONDITIONALLY**.*
2. **($k_w(K_1)$-Rational Immediate Drift Along Non-Singular Anisotropic Double Curves Over $T_{\mathrm{1D}}^{\mathrm{full}}$):**  
   *Assume $K_1 \subseteq_{\mathcal{L}_{\mathrm{FPT}}} K_2 \models T_{\mathrm{1D}}^{\mathrm{full}}$ (note that $K_1 \subseteq_{\mathcal{L}_{\mathrm{val}}(t)} K_2$ already implies $K_1 \subseteq_{\mathcal{L}_{\mathrm{FPT}}} K_2$ automatically whenever $K_1$ is defectless, since $k_v(K_1) = k_v(K_2) = \mathbb{F}_p$ and $\Gamma_{K_2}/\Gamma_{K_1}$ is torsion-free). Suppose $P_0 = (y_0, \mathbf{x}'_0) \in C(k_w(K_1))$, $\det H_{\mathbf{X}'\mathbf{X}'}\overline{F}(P_0) \in k_w(K_1)^\times$, and $\overline{Q}_{P_0}(\mathbf{Z}')$ is anisotropic over $\mathbb{F}_p((t))$ of dimension $d = r_Q \in \{2, 3, 4\}$. If EITHER **(a) $p \ge 3$ is odd (all $r_Q \in \{2, 3, 4\}$)** OR **(b) $p = 2$ and $r_Q = 4$**, then **$U(K_1) \neq \emptyset$ UNCONDITIONALLY**.*
3. **(Char-$2$ Pure-Square Anisotropic Singular Lines Under $T_{\mathrm{ext}}$):**  
   *Assume $p = 2$ and $K_1 \subseteq_{\mathcal{L}_{\mathrm{val}}(t)} K_2 \models T_{\mathrm{ext}}$. Suppose $d = 2$ and $F$ has the pure-square quadratic singular-line form*
   $$
   F(Y, X_1, X_2) = \alpha_1 X_1^2 + \alpha_2 X_2^2 + L_1(Y) X_1 + L_2(Y) X_2 + C_0(Y),
   $$
   *where $\alpha_1, \alpha_2 \in \mathcal{O}_{K_1, w}^\times$ satisfy $\overline{\alpha_1}/\overline{\alpha_2} \notin \mathbb{F}_2((t))^2$ (e.g., $\alpha_1 = 1, \alpha_2 = t$), $L_1, L_2, C_0 \in \mathfrak{m}_{K_1, w}[Y]$, $x_{2, 1}, x_{2, 2} \in \mathfrak{m}_{K_2, w}$, and $y_0 = \overline{y_2} \in \mathbb{F}_2((t)) \setminus k_w(K_1)$. Then **$U(K_1) \neq \emptyset$ UNCONDITIONALLY**.*

*Proof.*

#### Proof of Part (1) (Transcendental Centers — ALL $p \ge 2$, ONLY $T_{\mathrm{base}}$!)
By `Lemma S18.3a(1)`, $y_0 \in \mathbb{F}_p((t)) \setminus k_w(K_1)$ is transcendental over $k_w(K_1)$. Let $K_1^* \succeq K_1$ be $\aleph_1$-saturated, pick any lift $\tilde y_0 \in \mathcal{O}_{K_1^*, w}$ of $y_0$, and let $\iota^h : K_1(y_2)^h \xrightarrow{\sim} K_1(\tilde y_0)^h \subseteq K_1^*$ be the exact $\mathcal{L}_{\mathrm{val}}(t)$-isomorphism of `Lemma S18.3a(2b–c)` (with $\overline{\iota^h} = \mathrm{id}$).

Consider the $d$ normal derivative equations evaluated at $Y = y_2$:
$$
\Phi_i(\mathbf{X}') := \frac{\partial F}{\partial X_i}(y_2, \mathbf{X}') = 0 \qquad (i = 1, \dots, d).
$$
Set $L := k_w(K_1(y_2)^h) \subseteq \mathbb{F}_p((t))$. By **Engler & Prestel (2005, Cor. 4.1.4)**, BOTH $(K_1(y_2)^h, w)$ and $(L, \bar v)$ are Henselian! Moreover, $\overline{\Phi}_i(\mathbf{X}') \in k_w(K_1)[y_0][\mathbf{X}'] \subseteq L[\mathbf{X}']$, $\overline{\Phi}(\mathbf{x}'_0) = \mathbf{0}$, and $\det J_{\overline{\Phi}}(\mathbf{x}'_0) = \det H_{\mathbf{X}'\mathbf{X}'}\overline{F}(P_0) \in \mathbb{F}_p((t))^\times$. Because $L$ is $t$-adically dense in $\mathbb{F}_p((t))$ (containing $\mathbb{F}_p(t)$) and Henselian for $\bar v = v_t|_L$, approximating $\mathbf{x}'_0$ in $L^d$ and applying **Grothendieck & Dieudonné (1967, EGA IV$_4$, Thm. 18.5.17)** over $\mathcal{O}_{L, \bar v}$ forces **$\mathbf{x}'_0 \in L^d = k_w(K_1(y_2)^h)^d$**.

Applying **EGA IV$_4$, Thm. 18.5.17** a second time over the coarse Henselian local ring $\mathcal{O}_{K_1(y_2)^h, w}$ yields a **unique** critical point $\mathbf{x}'_* \in \mathcal{O}_{K_1(y_2)^h, w}^d$ lifting $\mathbf{x}'_0$ with $\nabla_{\mathbf{X}'} F(y_2, \mathbf{x}'_*) = \mathbf{0}$. Set $Q_2 := (y_2, \mathbf{x}'_*) \in \mathcal{O}_{K_1(y_2)^h, w}^{d + 1}$ and $\boldsymbol{\Delta}_2 := \mathbf{x}'_2 - \mathbf{x}'_* \in \mathfrak{m}_{K_2, w}^d$.

- **Edge Case $\boldsymbol{\Delta}_2 = \mathbf{0}$:** Then $P_2 = Q_2 \in U(K_1(y_2)^h)$! Because $\iota^h : K_1(y_2)^h \xrightarrow{\sim} K_1(\tilde y_0)^h \subseteq K_1^*$ is a $K_1$-algebra isomorphism, $P^* := \iota^h(P_2) \in U(K_1^*)$ directly (preserving $F = 0$ and every non-vanishing open condition $h(P_2) \neq 0$ over $K_1$!), whence $U(K_1) \neq \emptyset$.
- **Main Case $\boldsymbol{\Delta}_2 \neq \mathbf{0}$:** Set $\gamma := \min_{1 \le i \le d} w(\Delta_{2, i}) \in \Gamma_{w, >0}(K_2)$ and $c_2 := F(Q_2) \in K_1(y_2)^h$. Pick $\pi_2 \in K_2^\times$ with $w(\pi_2) = \gamma$ and write $\boldsymbol{\Delta}_2 = \pi_2 \mathbf{z}'_2$ ($\mathbf{z}'_2 \in \mathcal{O}_{K_2, w}^d$, $\overline{\mathbf{z}'_2} \in \mathbb{F}_p((t))^d \setminus \{\mathbf{0}\}$). Because $\nabla_{\mathbf{X}'} F(Q_2) = \mathbf{0}$, Taylor expansion of $F(y_2, \mathbf{x}'_* + \pi_2 \mathbf{z}'_2) = 0$ gives
  $$
  0 = c_2 + \pi_2^2\, Q_*(y_2, \mathbf{x}'_*; \mathbf{z}'_2) + \pi_2^3\, R_3(y_2, \mathbf{x}'_*; \pi_2, \mathbf{z}'_2),
  $$
  where $\overline{Q_*}(y_0, \mathbf{x}'_0; \mathbf{Z}') = \overline{Q}_{P_0}(\mathbf{Z}')$ is **anisotropic** over $\mathbb{F}_p((t))$. Hence $\overline{Q}_{P_0}(\overline{\mathbf{z}'_2}) \in \mathbb{F}_p((t))^\times$, forcing $w(c_2) = 2 \gamma \in \Gamma_{w, >0}(K_1(y_2)^h) = \Gamma_{w, >0}(K_1)$ (by `Lemma S18.3a(2a)`!). By divisibility of $\Gamma_w(K_1)$, pick $\pi_1 \in K_1^\times$ with $w(\pi_1) = \gamma = \frac{1}{2} w(c_2) > 0$, set $\mathbf{w}'_2 := \pi_1^{-1} \boldsymbol{\Delta}_2 \in \mathcal{O}_{K_2, w}^d$ ($\overline{\mathbf{w}'_2} \in \mathbb{F}_p((t))^d \setminus \{\mathbf{0}\}$), and reduce $\pi_1^{-2} F(y_2, \mathbf{x}'_* + \pi_1 \mathbf{w}'_2) = 0$ modulo $\mathfrak{m}_{K_2, w}$:
  $$
  \overline{Q}_{P_0}(\overline{\mathbf{w}'_2}) + \overline{\pi_1^{-2} c_2} = 0 \qquad \text{in } \mathbb{F}_p((t)).
  $$
  Now transport $Q_2$ to $K_1^*$ via $\iota^h$: set $Q^* := (\tilde y_0, \mathbf{x}'^*) := \iota^h(Q_2) \in \mathcal{O}_{K_1^*, w}^{d + 1}$ and $c^* := \iota^h(c_2) = F(Q^*) \in K_1^*$. Since $\iota^h$ fixes $K_1$ (hence $\pi_1$ and all coefficients of $F$) and satisfies $\overline{\iota^h} = \mathrm{id}$ (`Lemma S18.3a(2c)`!), we have $\nabla_{\mathbf{X}'} F(Q^*) = \mathbf{0}$ and
  $$
  \overline{\pi_1^{-2} c^*} = \overline{\iota^h(\pi_1^{-2} c_2)} = \overline{\pi_1^{-2} c_2} = -\overline{Q}_{P_0}(\overline{\mathbf{w}'_2}) \in \mathbb{F}_p((t))^\times!
  $$
  Thus the rescaled polynomial $G^*(\mathbf{W}') := \pi_1^{-2} F(\tilde y_0, \mathbf{x}'^* + \pi_1 \mathbf{W}') \in \mathcal{O}_{K_1^*, w}[\mathbf{W}']$ reduces modulo $\mathfrak{m}_{K_1^*, w}$ to $\overline{G^*}(\mathbf{W}') = \overline{Q}_{P_0}(\mathbf{W}') + \overline{\pi_1^{-2} c_2}$, which vanishes at $\overline{\mathbf{w}'_2} \in k_w(K_1^*)^d \setminus \{\mathbf{0}\}$ with gradient
  $$
  \nabla_{\mathbf{W}'} \overline{G^*}(\overline{\mathbf{w}'_2}) = H_{\mathbf{X}'\mathbf{X}'}\overline{F}(P_0) \cdot \overline{\mathbf{w}'_2} \neq \mathbf{0}
  $$
  (valid for **ALL $p \ge 2$**, including char $p = 2$, where the symplectic Hessian matrix $H_{\mathbf{X}'\mathbf{X}'}\overline{Q}_{P_0}$ is literally the matrix of $\nabla \overline{Q}_{P_0}$ and is invertible by hypothesis!). By 1D Hensel's Lemma in $(K_1^*, w)$ (**Bourbaki 1972, Ch. III §4.5 Cor. 2**), $\overline{\mathbf{w}'_2}$ lifts to $\mathbf{w}'^* \in \mathcal{O}_{K_1^*, w}^d$ with $G^*(\mathbf{w}'^*) = 0$ and $\nabla_{\mathbf{W}'} G^*(\mathbf{w}'^*) \not\equiv \mathbf{0} \pmod{\mathfrak{m}_{K_1^*, w}}$, giving $P^* := (\tilde y_0, \mathbf{x}'^* + \pi_1 \mathbf{w}'^*) \in V^{\mathrm{sm}}(K_1^*)$. By **Pop (1996, Prop. 1.1; 2010, §1)**, $U(K_1^*) \neq \emptyset$, hence **$U(K_1) \neq \emptyset$**.

#### Proof of Part (2) ($k_w(K_1)$-Rational Immediate Drift Over $T_{\mathrm{1D}}^{\mathrm{full}}$)
Translating by a lift $(\tilde y_0, \tilde{\mathbf{x}}'_0) \in \mathcal{O}_{K_1, w}^{d + 1}$ of $P_0 \in C(k_w(K_1))$, assume $P_0 = (0, \mathbf{0})$ and $P_2 = (y_2, \mathbf{x}'_2) \in \mathfrak{m}_{K_2, w}^{d + 1} \cap U(K_2)$. Consider the algebraic critical locus $\mathcal{Z} := \{\nabla_{\mathbf{X}'} F(Y, \mathbf{X}') = \mathbf{0}\} \subset \mathbb{A}^{d + 1}_{K_1}$. Since $\det H_{\mathbf{X}'\mathbf{X}'}\overline{F}(0, \mathbf{0}) \in k_w(K_1)^\times$, **EGA IV$_4$, Thm. 18.5.17** yields a unique critical point $Q_2 = (y_2, \mathbf{x}'_*(y_2)) \in \mathcal{Z}(\mathfrak{m}_{K_2, w})$, with $\mathbf{x}'_*(y_2)$ separable algebraic over $K_1(y_2)$ inside $K_2$ (hence $\mathrm{tr.deg}_{K_1} K_1(Q_2) \le 1$).
- **If $\mathbf{x}'_2 = \mathbf{x}'_*(y_2)$:** Then $P_2 = Q_2 \in (\mathcal{Z} \cap U)(K_2)$ has $\mathrm{tr.deg}_{K_1} K_1(P_2) \le 1$, so it defines a $K_2$-point on a $K_1$-curve (or a $K_1$-rational point if $\mathrm{tr.deg} = 0$); Wave-6 **`Corollary 6B.4`** ($K_1 \preceq_{\exists_1(\mathcal{L}_{\mathrm{FPT}})} K_2$ for all $\mathrm{tr.deg}_{K_1} \le 1$ curve tuples, `notes/dreamer_wave6.md` L233–240) immediately gives $U(K_1) \neq \emptyset$!
- **If $\boldsymbol{\Delta}_2 := \mathbf{x}'_2 - \mathbf{x}'_*(y_2) \neq \mathbf{0}$:** Exactly as in Part (1), anisotropy of $\overline{Q}_0$ forces $c_2 := F(Q_2) \neq 0$, $w(c_2) = 2\gamma = 2 \min_i w(\Delta_{2, i}) \in \Gamma_{w, >0}(K_2)$, and $\overline{Q}_0(\overline{\mathbf{z}'_2}) + \overline{\pi_2^{-2} c_2} = 0$ for $\pi_2 \in K_2^\times$ with $w(\pi_2) = \gamma$.
  - **Case (2a) ($p \ge 3$ odd, all $r_Q \in \{2, 3, 4\}$):** First rescale $\pi_2 \mapsto t^m \pi_2$ with $m := \lfloor v_t(\overline{\pi_2^{-2} c_2}) / 2 \rfloor \in \mathbb{Z}$ (which preserves $w(\pi_2) = \gamma$ since $w(t) = 0$) and update $\mathbf{z}'_2 := \pi_2^{-1} \boldsymbol{\Delta}_2 \in \mathcal{O}_{K_2, w}^d$, so that $v_t(\overline{\pi_2^{-2} c_2}) \in \{0, 1\}$ (hence $\overline{\pi_2^{-2} c_2} \in \mathbb{F}_p[[t]] \setminus \{0\}$). Pick $j_0$ with $\partial_{W_{j_0}} \overline{Q}_0(\overline{\mathbf{z}'_2}) \neq 0$, set $M_0 := v_t(\partial_{W_{j_0}} \overline{Q}_0(\overline{\mathbf{z}'_2}))$, and choose an integer $r_0 \in \mathbb{Z}_{\ge 0}$ large enough that the shifted univariate quadratic $t^{r_0} \overline{Q}_0(\overline{\mathbf{z}'_2} + Z \mathbf{e}_{j_0})$ lies in $\mathbb{F}_p[[t]][Z]$. Choose **$N > \max(2 M_0 + r_0,\, 1)$** and pick $a_N \in \mathbb{F}_p[t] \subset K_1$ with $v_t(a_N - \overline{\pi_2^{-2} c_2}) \ge N$ (so $v_t(a_N) = v_t(\overline{\pi_2^{-2} c_2}) \in \{0, 1\}$). Then in $K_2$, $\beta_2 := \pi_2^{-2} c_2 / a_N$ satisfies $v(\beta_2 - 1) \ge N - v_t(a_N) \ge N - 1 \ge 1$. Because $p$ is odd, Hensel's Lemma in $(K_2, v)$ gives $u_2 \in 1 + \mathfrak{m}_{K_2, v}$ with $u_2^2 = \beta_2$. Putting $\lambda_2 := \pi_2 u_2 \in \mathfrak{m}_{K_2, w} \setminus \{0\}$ gives the **exact polynomial relation** $a_N \lambda_2^2 = F(Q_2)$ in $K_2$, so $\mathrm{tr.deg}_{K_1} K_1(y_2, \mathbf{x}'_*(y_2), \lambda_2) \le 1$! For every $k \in \mathbb{Z}_{\ge 1}$, let $\varphi_k(y, \mathbf{x}', \lambda)$ be the quantifier-free $\mathcal{L}_{\mathrm{val}}(t)$-formula over $K_1$:
    $$
    \nabla_{\mathbf{X}'} F(y, \mathbf{x}') = \mathbf{0} \;\wedge\; a_N \lambda^2 = F(y, \mathbf{x}') \;\wedge\; \lambda \neq 0 \;\wedge\; v(y) > k \;\wedge\; \bigwedge_{i=1}^d v(x'_i) > k \;\wedge\; v(\lambda) > k.
    $$
    Since $K_2 \models \exists (y, \mathbf{x}', \lambda)\, \varphi_k$ is witnessed by the $\mathrm{tr.deg}_{K_1} \le 1$ curve point $(y_2, \mathbf{x}'_*(y_2), \lambda_2)$, Wave-6 **`Corollary 6B.4`** transfers $\exists (y, \mathbf{x}', \lambda)\, \varphi_k$ down to $K_1$ for **every $k \in \mathbb{Z}_{\ge 1}$**. Passing to an $\aleph_1$-saturated elementary extension $K_1^* \succeq K_1$ realizes the countable monotone type $\{\varphi_k : k \ge 1\}$ by a single tuple $(y^*, \mathbf{x}'^*, \lambda^*) \in (K_1^*)^{d + 2}$, meaning $y^*, x'^*_i, \lambda^* \in \mathfrak{m}_{K_1^*, w}$ ($\lambda^* \neq 0$), $\nabla_{\mathbf{X}'} F(y^*, \mathbf{x}'^*) = \mathbf{0}$, and $(\lambda^*)^{-2} F(y^*, \mathbf{x}'^*) = a_N$! Then $G^*(\mathbf{W}') := (\lambda^*)^{-2} F(y^*, \mathbf{x}'^* + \lambda^* \mathbf{W}')$ reduces modulo $\mathfrak{m}_{K_1^*, w}$ to $\overline{Q}_0(\mathbf{W}') + a_N$. Consider the $\mathbb{F}_p[[t]]$-integral univariate polynomial $g(Z) := t^{r_0}\bigl(\overline{Q}_0(\overline{\mathbf{z}'_2} + Z \mathbf{e}_{j_0}) + a_N\bigr) \in \mathbb{F}_p[[t]][Z]$: it satisfies
    $$
    v_t\bigl(g(0)\bigr) = r_0 + v_t\bigl(a_N - \overline{\pi_2^{-2} c_2}\bigr) \ge r_0 + N > 2 r_0 + 2 M_0 = 2\, v_t\bigl(g'(0)\bigr),
    $$
    so **Bourbaki (1972, Ch. III §4.5 Cor. 2)** lifts $0$ to $Z_0 \in \mathbb{F}_p[[t]]$ with $g(Z_0) = 0$ and $g'(Z_0) \neq 0$ (since $v_t(Z_0) > v_t(g'(0))$ preserves $v_t(g'(Z_0)) = v_t(g'(0))$), giving a smooth $\mathbb{F}_p((t))$-zero $\bar{\mathbf{w}}'_0 := \overline{\mathbf{z}'_2} + Z_0 \mathbf{e}_{j_0} \neq \mathbf{0}$ of $\overline{Q}_0(\mathbf{W}') + a_N = 0$. Lifting in $(K_1^*, w)$ + **Pop (1996, Prop. 1.1)** gives $U(K_1^*) \neq \emptyset \implies U(K_1) \neq \emptyset$!
  - **Case (2b) ($p = 2$, $r_Q = 4$):** For every $k \in \mathbb{Z}_{\ge 1}$, let $\psi_k(y, \mathbf{x}')$ be the $\mathcal{L}_{\mathrm{val}}(t)$-formula
    $$
    \nabla_{\mathbf{X}'} F(y, \mathbf{x}') = \mathbf{0} \;\wedge\; F(y, \mathbf{x}') \neq 0 \;\wedge\; v(y) > k \;\wedge\; \bigwedge_{i=1}^4 v(x'_i) > k \;\wedge\; v(F(y, \mathbf{x}')) > k.
    $$
    This is witnessed by the $\mathrm{tr.deg}_{K_1} \le 1$ curve point $(y_2, \mathbf{x}'_*(y_2))$ (zero $\lambda$ variable!), so Wave-6 **`Corollary 6B.4`** + $\aleph_1$-saturation yield $Q^* = (y^*, \mathbf{x}'^*) \in \mathcal{Z}(\mathfrak{m}_{K_1^*, w})$ with $F(Q^*) \in \mathfrak{m}_{K_1^*, w} \setminus \{0\}$. By divisibility of $\Gamma_w(K_1^*)$, pick $\lambda^* \in \mathfrak{m}_{K_1^*, w} \setminus \{0\}$ with $w(\lambda^*) = \frac{1}{2} w(F(Q^*)) > 0$, and put $b^* := \overline{(\lambda^*)^{-2} F(Q^*)} \in \mathbb{F}_2((t))^\times$. Because $\mathbb{F}_2((t))$ is $C_2$ (**Lang 1952, Thm. 11**), the $5$-variable quadratic form $\overline{Q}_0(\mathbf{W}') + b^* Z^2$ is isotropic over $\mathbb{F}_2((t))$; anisotropy of $\overline{Q}_0$ forces $Z \neq 0$, giving $\bar{\mathbf{w}}'_0 \in \mathbb{F}_2((t))^4 \setminus \{\mathbf{0}\}$ with $\overline{Q}_0(\bar{\mathbf{w}}'_0) + b^* = 0$, which is automatically smooth since $\det H_{\mathbf{X}'\mathbf{X}'}\overline{Q}_0 \neq 0$. Lifting in $(K_1^*, w)$ + **Pop (1996, Prop. 1.1)** yields $U(K_1^*) \neq \emptyset \implies U(K_1) \neq \emptyset$!

#### Proof of Part (3) (Char-$2$ Pure-Square Anisotropic Singular Lines Under $T_{\mathrm{ext}}$)
Set $B := \max\bigl(\deg L_1,\, \deg L_2,\, \lfloor \deg C_0 / 2 \rfloor\bigr) \in \mathbb{Z}_{\ge 0}$. For any polynomial section $(A_1, A_2) \in K_1[Y]_{\le B}^2$, substituting $X_i = A_i(Y) + Z_i$ in characteristic $2$ gives
$$
F_{A_1, A_2}(Y, Z_1, Z_2) := F\bigl(Y, A_1(Y) + Z_1, A_2(Y) + Z_2\bigr) = \alpha_1 Z_1^2 + \alpha_2 Z_2^2 + L_1(Y) Z_1 + L_2(Y) Z_2 + C_{A_1, A_2}(Y),
$$
where $C_{A_1, A_2}(Y) := \alpha_1 A_1(Y)^2 + \alpha_2 A_2(Y)^2 + L_1(Y) A_1(Y) + L_2(Y) A_2(Y) + C_0(Y) \in K_1[Y]_{\le 2B + 1}$.

- **Step 1 (Global Trapping in $\mathfrak{m}_{K_1, w}[Y]_{\le B}^2 \subset \mathcal{O}_{K_1, v}^{2(B + 1)}$):** Suppose $\gamma_A := \min(w_{\mathrm{Gauss}}(A_1), w_{\mathrm{Gauss}}(A_2)) \le 0$. Pick $\pi_A \in K_1^\times$ with $w(\pi_A) = \gamma_A \le 0$ and put $\widehat{A}_i := \pi_A^{-1} A_i \in \mathcal{O}_{K_1, w}[Y]_{\le B}$ (so $(\overline{\widehat{A}_1}, \overline{\widehat{A}_2}) \neq (0, 0)$). Because $L_1, L_2, C_0 \in \mathfrak{m}_{K_1, w}[Y]$ and $\gamma_A \le 0$, $\pi_A^{-2} C_{A_1, A_2}(Y) \equiv \overline{\alpha_1}\, \overline{\widehat{A}_1}(Y)^2 + \overline{\alpha_2}\, \overline{\widehat{A}_2}(Y)^2 \pmod{\mathfrak{m}_{K_1, w}}$. For any $j \in \{0, \dots, B\}$ with $([Y^j]\overline{\widehat{A}_1}, [Y^j]\overline{\widehat{A}_2}) \neq (0, 0)$, the $[Y^{2j}]$-coefficient is $\overline{\alpha_1}([Y^j]\overline{\widehat{A}_1})^2 + \overline{\alpha_2}([Y^j]\overline{\widehat{A}_2})^2 \neq 0$ (as $\overline{\alpha_1}/\overline{\alpha_2} \notin \mathbb{F}_2((t))^2$). Thus $w_{\mathrm{Gauss}}(C_{A_1, A_2}) = 2\gamma_A \le 0$! Hence every $(A_1, A_2)$ with $w_{\mathrm{Gauss}}(C_{A_1, A_2}) > 0$ lies in $\mathfrak{m}_{K_1, w}[Y]_{\le B}^2 \subset \mathcal{O}_{K_1, v}^{2(B + 1)}$.
- **Step 2 (Zero-Section Edge Case):** If there exists $(A_1^*, A_2^*) \in \mathfrak{m}_{K_1, w}[Y]_{\le B}^2$ with $C_{A_1^*, A_2^*}(Y) \equiv 0$ identically, then $(L_1(Y), L_2(Y)) \not\equiv (0, 0)$ (otherwise $F(Y, A_1^* + Z_1, A_2^* + Z_2) = \alpha_1 Z_1^2 + \alpha_2 Z_2^2 = (\sqrt{\alpha_1} Z_1 + \sqrt{\alpha_2} Z_2)^2$ would be geometrically reducible!). Picking any $y_1 \in K_1$ with $(L_1(y_1), L_2(y_1)) \neq (0, 0)$ yields $P^* := (y_1, A_1^*(y_1), A_2^*(y_1)) \in V^{\mathrm{sm}}(K_1)$ immediately (and **Pop 1996, Prop. 1.1** gives $U(K_1) \neq \emptyset$!).
- **Step 3 (Extremal Section Maximization):** Assume $C_{A_1, A_2}(Y) \not\equiv 0$ for all $(A_1, A_2) \in K_1[Y]_{\le B}^2$. Form the mod-$q$-separated Gauss-content polynomial $\Phi_{\mathrm{sec}}(\mathbf{a}_1, \mathbf{a}_2) := \sum_{j=0}^{2B + 1} t^{j + 1} ([Y^j] C_{A_1, A_2})^q$ ($q > 2B + 2$). By extremality of $(K_1, v) \models T_{\mathrm{ext}}$ and Step 1 trapping (since $(0, 0)$ already achieves $w_{\mathrm{Gauss}}(C_0) > 0$), $\Phi_{\mathrm{sec}}$ attains a global maximum at $(A_1^*, A_2^*) \in \mathfrak{m}_{K_1, w}[Y]_{\le B}^2$, globally maximizing $\gamma_C := w_{\mathrm{Gauss}}(C_{A_1^*, A_2^*}) \in \Gamma_{w, >0}(K_1)$.
- **Step 4 (Rescaling, Witness Integrality, and Forced Smoothness at Transcendental $y_0$):** Set $\gamma_L := \min(w_{\mathrm{Gauss}}(L_1), w_{\mathrm{Gauss}}(L_2)) \in \Gamma_{w, >0}(K_1) \cup \{+\infty\}$ and $\delta_* := \min(\gamma_L, \frac{1}{2} \gamma_C) \in \Gamma_{w, >0}(K_1)$. Pick $\pi_* \in \mathfrak{m}_{K_1, w} \setminus \{0\}$ with $w(\pi_*) = \delta_*$ and set
  $$
  G(Y, W_1, W_2) := \pi_*^{-2} F_{A_1^*, A_2^*}(Y, \pi_* W_1, \pi_* W_2) = \alpha_1 W_1^2 + \alpha_2 W_2^2 + \widetilde{L}_1(Y) W_1 + \widetilde{L}_2(Y) W_2 + \widetilde{C}_*(Y) \in \mathcal{O}_{K_1, w}[Y, W_1, W_2].
  $$
  Write $z_{2, i} := x_{2, i} - A_i^*(y_2) \in \mathfrak{m}_{K_2, w}$. If $\gamma_z := \min(w(z_{2, 1}), w(z_{2, 2})) < \delta_*$, dividing $F_{A_1^*, A_2^*}(y_2, z_{2,1}, z_{2,2}) = 0$ by $\pi_z^2$ ($w(\pi_z) = \gamma_z$) kills $L_1, L_2, C_{A_1^*, A_2^*}$ modulo $\mathfrak{m}_{K_2, w}$ and contradicts anisotropy of $\overline{\alpha_1} W_1^2 + \overline{\alpha_2} W_2^2$ over $\mathbb{F}_2((t))$! Thus $w_{2, i} := \pi_*^{-1} z_{2, i} \in \mathcal{O}_{K_2, w}$, giving a zero $(y_0, \overline{w_{2,1}}, \overline{w_{2,2}}) \in \mathbb{F}_2((t))^3$ of $\overline{G}$.

  Now check $\nabla \overline{G}(y_0, \overline{w_{2,1}}, \overline{w_{2,2}})$ (where $y_0$ is transcendental over $k_w(K_1)$ by `Lemma S18.3a(1)`!):
  - *If $\delta_* = \gamma_L$:* Then $(\overline{\widetilde{L}_1}(Y), \overline{\widetilde{L}_2}(Y)) \neq (0, 0)$ in $k_w(K_1)[Y]^2$, so $(\partial_{W_1}\overline{G}, \partial_{W_2}\overline{G})|_{y_0} = (\overline{\widetilde{L}_1}(y_0), \overline{\widetilde{L}_2}(y_0)) \neq (0, 0)$!
  - *If $\delta_* = \frac{1}{2} \gamma_C < \gamma_L$:* Then $\overline{\widetilde{L}_1} = \overline{\widetilde{L}_2} = 0$, $\overline{\widetilde{C}_*}(Y) \in k_w(K_1)[Y]_{\le 2B + 1} \setminus \{0\}$, and $\partial_Y \overline{G}(y_0, \overline{w_{2,1}}, \overline{w_{2,2}}) = \overline{\widetilde{C}_*}'(y_0)$. Suppose for contradiction that $\overline{\widetilde{C}_*}'(Y) \equiv 0$, i.e. $\overline{\widetilde{C}_*}(Y) = \sum_{j=0}^B \bar c_{2j} Y^{2j} \in k_w(K_1)[Y^2]$. Because $[k_w(K_1) : k_w(K_1)^2] = 2$ (proved in `Lemma S18.3a(1)` via $c = c_0^2 + t c_1^2$) and $\overline{\alpha_1}/\overline{\alpha_2} \notin k_w(K_1)^2$, the pair $\{\overline{\alpha_1}, \overline{\alpha_2}\}$ is a **$k_w(K_1)^2$-basis of $k_w(K_1)$**! Hence each $\bar c_{2j}$ writes uniquely as $\bar c_{2j} = \overline{\alpha_1} \bar u_{1,j}^2 + \overline{\alpha_2} \bar u_{2,j}^2$ with $\bar u_{i,j} \in k_w(K_1)$. Lifting $\bar u_{i,j}$ to $u_{i,j} \in \mathcal{O}_{K_1, w}$, setting $U_i(Y) := \sum_{j=0}^B u_{i,j} Y^j \in \mathcal{O}_{K_1, w}[Y]_{\le B}$, and perturbing $A_i' := A_i^* + \pi_* U_i \in \mathfrak{m}_{K_1, w}[Y]_{\le B}$ yields
    $$
    \pi_*^{-2} C_{A_1', A_2'}(Y) = \widetilde{C}_*(Y) + \alpha_1 U_1(Y)^2 + \alpha_2 U_2(Y)^2 + \pi_*^{-1}\bigl(L_1 U_1 + L_2 U_2\bigr) \equiv 0 \pmod{\mathfrak{m}_{K_1, w}}
    $$
    (since $\gamma_L > \delta_* = w(\pi_*)$ kills the linear term modulo $\mathfrak{m}_{K_1, w}$!), giving $w_{\mathrm{Gauss}}(C_{A_1', A_2'}) > 2 \delta_* = \gamma_C$ — contradicting maximality of $(A_1^*, A_2^*)$!

  Therefore $(y_0, \overline{w_{2,1}}, \overline{w_{2,2}}) \in \overline{G}^{\mathrm{sm}}(\mathbb{F}_2((t)))$ in ALL cases! Lifting in $\aleph_1$-saturated $K_1^* \succeq K_1$ (where $k_w(K_1^*) = \mathbb{F}_2((t))$) by 1D Hensel (**Bourbaki 1972, Ch. III §4.5 Cor. 2**) gives a smooth point of $\{G = 0\}(K_1^*)$, which maps under the invertible affine shear $(Y, W_1, W_2) \mapsto (Y, A_1^*(Y) + \pi_* W_1, A_2^*(Y) + \pi_* W_2)$ (constant Jacobian determinant $\pi_*^2 \neq 0$) to $V^{\mathrm{sm}}(K_1^*)$. By **Pop (1996, Prop. 1.1; 2010, §1)** and $K_1 \preceq K_1^*$, **$U(K_1) \neq \emptyset$**. $\square$

*(Note: Degree $2$ is uniquely clean in characteristic $2$ because no intermediate powers lie between $X_i^2$ and $L_i(Y) X_i$; the identical proof extends verbatim to any char-$p$ pure-$p$-th-power anisotropic singular line $\sum_{i=1}^p \alpha_i X_i^p + \sum_{i=1}^p L_i(Y) X_i + C_0(Y)$ with no intermediate $X_i^2, \dots, X_i^{p-1}$ terms.)*

---

### 3.3 Remark S18.3 (Honest Zero-Cover-Up Post-Wave-18 Gate-3A Frontier)

After Theorems `S18.1`, `S18.2`, and `S18.3`, the genuinely open Gate-3A existential-transfer frontier over arbitrary non-standard $K_1 \subseteq K_2 \models T_{\mathrm{ext}} \cup T_{\mathrm{1D}}^{\mathrm{full}}$ shrinks to **five sharp, explicitly isolated residual cases**:
1. **Char-$2$ Pure-Square Singular Lines with Degree-$\ge 3$ Normal Perturbations:** $F = X_1^2 + t X_2^2 + \overline{F}_{\ge 3}(Y; X_1, X_2) + \mathfrak{m}_{K_1, w}\text{-terms}$, where the cross-terms in $F_{\ge 3}(Y; A_1(Y), A_2(Y))$ can cause the degree $B$ of an optimal polynomial section to grow unboundedly along a pseudo-Cauchy shift (blocking finite-dimensional extremality at fixed degree $B$!).
2. **Char-$2$, $r_Q = 2$ Non-Singular Symplectic Double Curves at $k_w(K_1)$-Rational Immediate Drift:** Transcendental centers are 100% closed by `Thm. S18.3(1)` (only $T_{\mathrm{base}}$!) and $r_Q = 4$ is 100% closed by `Thm. S18.3(2b)`, leaving only $r_Q = 2$ at $k_w(K_1)$-rational $P_0$ with non-trivial $\Gamma_w$-jump (where $1 + O(t^N)$ lacks a separable square root in $\mathcal{L}_{\mathrm{val}}(t)$).
3. **Higher-Multiplicity ($m_0 \ge 3$) Singular Curves:** 1D singular loci where the normal cone has degree $m_0 \ge 3$ and the normal shift along the curve is non-polynomial (e.g., algebraic of degree $\ge 2$ over $K_1(Y)$).
4. **Non-Reduced $e$-th Power Peel Escape Failure (`Thm. S18.2(2)` Complement):** When $p \nmid e$ and $\overline{P_0}^{e - 1} \nmid \overline{\widetilde{R}}$, yet $\overline{\widetilde{R}}|_{\{\overline{P_0} = 0\}}$ vanishes ONLY at non-simple zeros AND takes NO values in $-\bar c_0 (\mathbb{F}_p((t))^\times)^e$ on $\{\overline{P_0} = 0\}^{\mathrm{sm}}(\mathbb{F}_p((t)))$ (plus wild $p \mid e$ non-reduced powers).
5. **Higher-Dimensional Singular Loci ($\dim \Sigma \ge 2$):** 2-dimensional singular surfaces inside $\overline{V} \subset \mathbb{A}^n$ ($n \ge 4$) requiring higher-dimensional critical-locus / resolution techniques.

---

## §4. Companion Exact Zero-Float Verification Suite (`notes/verify_golden_bridge_veven_wave18.py`)

Executed under `/opt/homebrew/bin/python3 -W error notes/verify_golden_bridge_veven_wave18.py` (**exit code `0`**, **AST `0 / 0 / 0`**: `0` float literals, `0` `float()` calls, `0` `/` true-division operators), verifying all `6/6` exact suites on the **original unrescaled polynomials**:

- **`[PASS S18-1]` (`Thm. S18.1`):** Exhaustive mod-$7$ anisotropy verification (`48/48`, `48/48`) of vacuous $F_{\mathrm{even}, -3 t S^2}^{(6)}$; smooth exact lifts mod $t^{64}$ for $X_5^6$ cone-vertex escape ($F_{\mathrm{even}, -t S^2}^{(6)}$), coprime-degree escape ($F_{\mathrm{even}, -t S^3}^{(6)}$, $\gcd(4, 3) = 1$), and `#288` `TRAP 18-3` multi-variable anisotropic deformation ($F_{\mathrm{even}, -(S_1^2 + t S_2^2)}^{(6)}$).
- **`[PASS S18-2]` (`Thm. S18.2(1)`):** Fixed-$s$ shifted $V_{\mathrm{even}, u}^{(6)}$ over $\mathbb{F}_7((t))((u^{\mathbb{Q}}))$ showing weighted-extremal jump $\delta_{\mathbf{a}} : \frac{1}{3} \to \frac{1}{2}$ and exact Hensel lift verified mod $u^{24}$.
- **`[PASS S18-3]` (`Thm. S18.2(2)`):** Exact 2D coupled Hensel lifts on the codim-$2$ peeled complete intersection, substituted back into the **ORIGINAL unrescaled equations**: (3a) Wave-17 `Thm. S17.4(2a)` $(Q_4(\mathbf{X}) - u)^2 + u^3 X_1^4 = 0$ crushed mod $u^{26}$ with exact smooth gradient valuation $w(\partial_{X_1} F) = 3$; (3b) hidden-shift non-reduced square $(Q_4(\mathbf{Y}) - 1 + u Y_1)^2 + u^5(Y_1^4 + t Y_2^4) = 0$ ($w_{\mathrm{Gauss}}$ jump $1 \to 5$); (3c) simple-zero escape $(Q_4(\mathbf{Y}) - 1)^2 + u^3 Y_2 = 0$ verified on original unrescaled $F$ mod $(t^{24}, u^{24})$.
- **`[PASS S18-4]` (`Lemma S18.3a` & `Thm. S18.3(1)`):** Transcendental lacunary center $y_0 = \sum_{k \ge 0} t^{2^k}$ on (4a) a nonlinear singular parabola $\{X_1 - Y^2 = 0, X_2 = 0\}$ over $\mathbb{F}_5((t))((u^{\mathbb{Q}}))$ and (4b) a char-$2$ non-singular symplectic double line $X_1^2 + X_1 X_2 + X_2^2 + u Y X_1 + u^2(Y^3 + 1) + u^4 X_1^3 = 0$, both lifted and verified on the **ORIGINAL unrescaled polynomials** mod $(t^{24}, u^{22})$.
- **`[PASS S18-5]` (`Thm. S18.3(3)`):** Char-$2$ pure-square singular line $(X_1 + u Y + u^2)^2 + t(X_2 + u Y^2)^2 + u^5 Y^3 + u^7 X_1 = 0$ showing extremal polynomial-section jump $\delta : 1 \to \frac{5}{2}$, exact $2$-basis decomposition $y_0^3 = a_0^2 + t b_0^2$, and smooth $Y$-lift verified on the **ORIGINAL unrescaled equation** mod $(t^{24}, u^{24})$.
- **`[PASS S18-6]` (Embedded AST Zero-Float Audit):** `float_lits=0, float_calls=0, div_ops=0`.

---

## §5. Verified External Citation Ledger (`search_web`-Verified)

Every external theorem cited in this report was explicitly verified via `search_web` against its primary publication:

1. **Bourbaki, N. (1972).** *Commutative Algebra*, Chapters 1–7, Hermann / Addison-Wesley (reprinted Springer, 1989). **Chapter III, §4, no. 5, Corollary 2** (exact 1D Newton–Hensel lifting over complete local rings / valuation rings with $v(f(x_0)) > 2 v(f'(x_0))$).
2. **Engler, A. J. & Prestel, A. (2005).** *Valued Fields*, Springer Monographs in Mathematics, Springer-Verlag, Berlin.
   - **§2.2.1** (Gauss / residue-transcendental valuation extension on rational function fields $K(Y)$).
   - **Corollary 4.1.4** (for a coarsening $w$ of $v$ with residual valuation $\bar v$ on $k_w(K)$: $(K, v)$ is Henselian $\iff$ BOTH $(K, w)$ and $(k_w(K), \bar v)$ are Henselian).
   - **Theorem 5.2.2** (existence, universal property, uniqueness up to unique valued $K$-isomorphism, and immediacy $\Gamma_{K^h} = \Gamma_K$ of the Henselization).
3. **Grothendieck, A. & Dieudonné, J. (1967).** *Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*, Publications Mathématiques de l'IHÉS **32**, 5–361. **Theorem 18.5.17** (multivariable Hensel / étale lifting of smooth / simple zeros over Henselian local rings).
4. **Lang, S. (1952).** *On quasi algebraic closure*, Annals of Mathematics (2) **55** (2), 373–390. **Theorem 11** ($\mathbb{F}_p((t))$ is $C_2$, hence every $5$-variable quadratic form over $\mathbb{F}_p((t))$ is isotropic, $u(\mathbb{F}_p((t))) = 4$).
5. **Pop, F. (1996).** *Embedding problems over large fields*, Annals of Mathematics (2) **144** (1), 1–34 (**Proposition 1.1**: every Henselian valued field is large/ample; smooth $K$-points are Zariski-dense in any geometrically integral $K$-variety).
6. **Pop, F. (2010).** *Henselian implies large*, Annals of Mathematics (2) **172** (3), 2183–2195 (**§1 / Main Theorem**: self-contained proof that every Henselian valued field of arbitrary rank and characteristic is large).
