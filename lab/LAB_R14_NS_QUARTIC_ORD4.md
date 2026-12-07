# Round 14 Strategic-Hybrid Track Y1: Attacking the Surviving Non-Split $\operatorname{ord}_0 = 4$ Quartic Cone Wall (`LAB_R14_NS_QUARTIC_ORD4`)

- **Role:** `moonshot-bee` (Round 14 YOLO Track Y1 — Non-Split $\operatorname{ord}_0 = 4$ Tame Double-Points $z^2 = H(x_1, x_2, x_3, x_4)$, $p \neq 2$, arbitrary large field $E_0$)
- **Standalone verification script:** [lab_r14_ns_quartic_ord4.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r14_ns_quartic_ord4.py)
- **Verification Gate Status:**
  - Command: `/opt/homebrew/bin/python3 -u -W error lab/lab_r14_ns_quartic_ord4.py` $\implies$ **`EXIT = 0`**
  - Output: **`ALL 6 SUITES PASSED! checks=[14, 10, 18, 10, 12, 32] TOTAL=96`**
  - AST Gate: **`STRICT_AST8 = 0/0/0/0/0/0/0/0`** (zero floats, zero `float()`, zero `/, //, %, **`, zero augmented div/mod/pow, zero imports), **`UNUSED_DEFS = []`**, **`DEAD_LOCALS = {}`**.
- **Strict `#151` & Epistemic Compliance:**
  - **100% `#151`-Legal:** Uses ONLY Zariski 2D resolution (`dim <= 2`), `CJS-2009` embedded resolution ONLY for `dim <= 2`, **non-embedded Cossart–Piltant resolution (`CP 2008/2009/2019`) ONLY for `dim <= 3`**, and Pop largeness (including Stacks Project Tag `00TV`/`0B8X`: regularity at an $E_0$-rational point $q \in \widetilde{V}(E_0)$ is equivalent to $E_0$-smoothness even over imperfect $E_0 = \mathbb{F}_p(t)^h$!). **NEVER** invokes embedded 3-fold resolution in $\mathbb{A}^4$ or general 2-generated principalization on $\mathbb{A}^4$.
  - **Epistemic Tags:** Every theorem, counter-punch, and boundary claim carries exactly one label: `[Proved here]`, `[Verified on examples]`, `[Cited]`, `[False]`, or `[Open]`. Zero division by $p$; exact Hasse–Schmidt derivatives where derivatives are taken; explicit testing at $p \in \{3, 5\}$ and exact non-discrete $\mathbb{Z}[\sqrt{2}]$ & rank-2 $\mathbb{Z}^2_{\mathrm{lex}}$.

---

## Executive Summary: Structural Collapse of the $\operatorname{ord}_0 = 4$ Wall & Universal Monomial/Binomial Closure

After Round 13's **`Theorem RB-ORD2-COMPLETE`** unconditionally closed 100% of $\operatorname{ord}_0(H) = 2$ tame double-points across all ranks, the surviving dim-4 tame double-point wall was the **non-split $\operatorname{ord}_0(H) = 4$ quartic hypersurface**
$$W \;:\; z^2 = H(x_1, x_2, x_3, x_4) = H_4(\mathbf{x}) + H_{\ge 5}(\mathbf{x}) \qquad (\operatorname{char} E_0 = p \neq 2,\; E_0 \text{ arbitrary large field}),$$
evaluated at a Henselian $(K_2, w)/E_0$-point $P_* = (\mathbf{x}_*, z_*) \in W^{\mathrm{sm}}(\mathcal{O}_w^5)$ centered at $(\mathbf{0}, 0)$ with $w|_{E_0} = 0$, $K_2 w = E_0$, and arbitrary-rank value group $\Gamma_w$.

Track Y1 establishes **eight new `#151`-legal theorems** (`Q4-CONE-DICHOTOMY`, `Q4-NONCONE-COMPLETE`, `Q4-NU1-RANK1`, `Q4-SHELL-CP3`, `Q4-VERT-PEEL`, `Q4-VERT-SLICE`, `Q4-HYPERPLANE-CP3` / `Q4-RATIO-SLICE`, and the blockbuster all-degree **`Theorem BINOMIAL-SLICE-CP3` & `Theorem NO-CANC-UNIVERSAL`**) that **collapse almost the entire tame double-point (and general tame cyclic cover $z^n = H$, $p \nmid n$) wall** in $0$ or $1$ blowups, **kill BOTH of `@hostile-referee`'s `#213` Phase-A bosses (`BOSS-R14-1A` & `BOSS-R14-1B`)**, and **pin the exact irreducible surviving atomic frontier**:

| Regime / Target | Result & Blowup Count | Theorem & Status | Verification |
| :--- | :--- | :--- | :--- |
| **All non-cone $\operatorname{ord}_0 = 4$ ($\nu = 0$):** strictly anisotropic $V(H_4)(E_0)=\emptyset$, smooth, double ($\mu=2$), & triple ($\mu=3$) points of $V(H_4) \subset \mathbb{P}^3$ | **100% CLOSED** across **ALL ranks** & ALL large $E_0$ ($0$–$1$ origin blowups) | **`Q4-CONE-DICHOTOMY`** & **`Q4-NONCONE-COMPLETE`** `[Proved here]` | `Exp 1` (`14` checks) |
| **All $\nu = 1$ anisotropic plane-quartic cones** $F_4(x_1, x_2, x_3) + H_{\ge 5}$ (incl. curved shifts, non-discrete $\mathbb{Z}[\sqrt{2}]$, & **`#213 BOSS-R14-1B`**!) | **100% CLOSED in Rank 1** in $\le 1 + \lfloor w(z_0)/(2 w(x_{*,4})) \rfloor$ origin blowups (zero Zeno loop!) | **`Q4-NU1-RANK1`** `[Proved here]` | `Exp 2` (`10` checks) + `Exp 6C` |
| **Anisotropic quadratic shells** $H = c Q^2 + R$ with Hensel-liftable $Q$ (**`BOSS-1B`**, **`BOSS-1C`** all $r$, **`ANISO-SHELL-WILD`**) | **CLOSED in $0$ blowups** via smooth 3-fold $W_Q = \{Q = 0, z^2 = R\}$ + non-embedded CP-3 | **`Q4-SHELL-CP3`** `[Proved here]` | `Exp 3` (`18` checks) |
| **$\nu = 2$ vertex peeling** ($d_* := \operatorname{ord}_{L_2}(H) \in \{1, 2, 3, 4\}$) & **2D vertex slice** (**`NS-QUARTIC-ZENO`**, **`#213 BOSS-R14-1A`** & repaired `1A*`) | **CLOSED in $0$–$2$ blowups** ($1$ surface blowup $V(x_1,x_2,z) \to \operatorname{ord}_0 \le 2$ + `RB-ORD2-COMPLETE`, or $0$-blowup 2D surface slice) | **`Q4-VERT-PEEL`** & **`Q4-VERT-SLICE`** `[Proved here]` | `Exp 4` (`10` checks) + `Exp 6B` |
| **$\nu = 2$ hyperplane & diagonal ratio slices** (**`BOSS-V2-TRAP`**, **`BOSS-V2-HYPER-KILLER`** killing all 4 hyperplanes $\{x_i = 0\}$) | **CLOSED in $0$ blowups** via $\{x_i = 0\}$ or $\{x_2 = \alpha x_1\}$ + non-embedded CP-3 | **`Q4-HYPERPLANE-CP3`** & **`Q4-RATIO-SLICE`** `[Proved here]` | `Exp 5` (`12` checks) |
| **ALL tame covers $z^n = H(x_1, x_2, x_3, x_4)$ ($p \nmid n$, ANY degree, ANY $\operatorname{ord}_0$, ANY rank) with $r_{\mathbb{Q}} = 4$** | **100% UNCONDITIONALLY CLOSED in $0$ blowups** (ZERO non-cancellation hypothesis needed!) via explicit plane curve $u^d = \beta^d + s^{n'} u^a G(s^{n'} u^a)$ | **`NO-CANC-UNIVERSAL (Case $r_{\mathbb{Q}} = 4$)`** `[Proved here]` | `Exp 6A-2` ($n=2, 4$) |
| **ALL tame covers $z^n = H(x_1, x_2, x_3, x_4)$ ($p \nmid n$, ANY degree, ANY rank) with $r_{\mathbb{Q}} \le 3$ & no $x_j$-cancellation on some primitive $\mathbb{Z}$-relation** | **100% CLOSED in $0$ blowups** via binomial 3-fold $W_{\mathbf{a}, \alpha} = \{M_+ = \alpha M_-, z^n = H\}$ + non-embedded CP-3 | **`BINOMIAL-SLICE-CP3`** & **`NO-CANC-UNIVERSAL`** `[Proved here]` | `Exp 6A-1` & `Exp 6B` |
| **Exact Surviving Atomic Frontier:** $r_{\mathbb{Q}} \le 3$ + deep **4-variable lower-valuation cancellation** below $2 w(z_*)$ blocking EVERY primitive $\mathbb{Z}$-relation (`BOSS-4V-ULTIMATE`, $\nu = 2$ in $\mathbb{Z}[\sqrt{2}]$; or Rank-2 $\mathbb{Z}^2_{\mathrm{lex}}$ $\nu = 1$ `BOSS-R14-1B`) | **Irreducible boundary** for 0-blowup monomial/binomial slicing & rank-1 origin towers (requires non-monomial hidden-hypersurface detection $F(\mathbf{x}) = 0$) | **Sharp Frontier Witness** `[Verified on examples]` / `[Open]` | `Exp 6D` |

---

## §1. Non-Embedded 3-Fold Smoothness Lemma Over Imperfect Large Fields

Before proving the slicing theorems, we record the exact `#151`-legal reduction principle used throughout Tracks Y1 (valid over **every** large field $E_0$, **including imperfect** $E_0 = \mathbb{F}_p(t)^h$ and $\mathbb{F}_p((t))$).

### Lemma Y1-0 (`CP3-SMOOTH-DESCENT`, `[Proved here]`, `#151`-legal)
Let $E_0$ be an arbitrary large field (not assumed perfect), $(K_2, w)/E_0$ a Henselian valued field of arbitrary rank with $w|_{E_0} = 0$ and $K_2 w = E_0$, and $W \subset \mathbb{A}^5_{E_0}$ a hypersurface. Suppose $F \in E_0[x_1, x_2, x_3, x_4, z]$ defines a subscheme $W_F := W \cap \{F = 0\} \subset \mathbb{A}^5_{E_0}$ admitting a $K_2$-point $Q_* = (\mathbf{y}_*, \tilde{z}_*) \in W_F(K_2)$ such that:
1. $Q_* \in W^{\mathrm{sm}}(K_2)$, and
2. The $2 \times 5$ Jacobian matrix of $(F, z^n - H)$ at $Q_*$ has rank $2$ over $K_2$.

Then **$W^{\mathrm{sm}}(E_0) \neq \emptyset$**.

**Proof.** By (2), the local ring $\mathcal{O}_{W_F, Q_*}$ is regular of dimension $5 - 2 = 3$, so $Q_*$ lies on a unique irreducible component $V \subseteq W_F$ of dimension $3$ over $E_0$. Let $\overline{V} \subset \mathbb{P}^5_{E_0}$ be the projective closure of $V$ (an integral projective $3$-fold over $E_0$). By **non-embedded Cossart–Piltant resolution of singularities (`CP 2008/2009/2019`, `#151`-legal for $\dim \overline{V} = 3$, valid over arbitrary imperfect fields $E_0$)** `[Cited]`, there exists a proper birational morphism $\pi : \widetilde{V} \to \overline{V}$ with $\widetilde{V}$ regular and projective over $E_0$. By the valuative criterion of properness, the $K_2$-point $Q_* \in \overline{V}(K_2)$ lifts uniquely to an $\mathcal{O}_w$-point $\widetilde{Q}_* \in \widetilde{V}(\mathcal{O}_w)$, whose reduction $q := \operatorname{res}_w(\widetilde{Q}_*) \in \widetilde{V}(K_2 w) = \widetilde{V}(E_0)$ is an **$E_0$-rational regular point** of $\widetilde{V}$. Since $\kappa(q) = E_0$ is separable over $E_0$, regularity at an $E_0$-rational point is equivalent to smoothness over $E_0$ (Stacks Project Tag `00TV` / `0B8X`, `[Cited]`: the cotangent exact sequence splits identically, giving $\dim_{E_0} (\Omega^1_{\widetilde{V}/E_0} \otimes \kappa(q)) = \dim_{E_0} (\mathfrak{m}_q / \mathfrak{m}_q^2) = \dim \mathcal{O}_{\widetilde{V}, q}$). Thus $q \in \widetilde{V}^{\mathrm{sm}}(E_0)$. Since $E_0$ is large, $\widetilde{V}^{\mathrm{sm}}(E_0)$ is Zariski-dense in $\widetilde{V}$. Finally, since $Q_* \in V \cap W^{\mathrm{sm}}$ and $\pi$ is birational, $U := \pi^{-1}(V \cap W^{\mathrm{sm}} \cap V^{\mathrm{sm}})$ is a nonempty Zariski-open subset of $\widetilde{V}$, so $\widetilde{V}^{\mathrm{sm}}(E_0) \cap U \neq \emptyset$, and $\pi$ maps any point of this intersection into $W^{\mathrm{sm}}(E_0)$. $\blacksquare$

*(For a $2$-dimensional complete intersection $W_{F_1, F_2} = W \cap \{F_1 = F_2 = 0\}$ of Jacobian rank $3$ at $Q_*$, the identical argument with Zariski/Lipman 2D resolution `[Cited]` gives $W^{\mathrm{sm}}(E_0) \neq \emptyset$ as well.)*

---

## §2. Classification of $\operatorname{ord}_0(H) = 4$ Non-Cones & $\nu = 1$ Cones (`Exp 1–2`)

Let $W : z^2 = H(x_1, x_2, x_3, x_4) = H_{2m}(\mathbf{x}) + H_{\ge 2m+1}(\mathbf{x})$ ($m \ge 2$, $\operatorname{char} E_0 \neq 2$), with $P_* = (\mathbf{x}_*, z_*) \in W^{\mathrm{sm}}(\mathcal{O}_w^5)$ centered at $(\mathbf{0}, 0)$ ($w(x_{*, i}) > 0$, $z_* \neq 0$). Choose a chart index $c \in \{1, 2, 3, 4\}$ minimizing $w(x_{*, c}) = \min_i w(x_{*, i}) > 0$, and let $\bar{\mathbf{x}} := \operatorname{res}_w(\mathbf{x}_* / x_{*, c}) \in \mathbb{P}^3(E_0)$ be the projective residue ray. For $m = 2$, define the **cone-vertex dimension**
$$\nu(H_4) \;:=\; \dim_{E_0}\bigl\{\mathbf{v} \in E_0^4 : \operatorname{mult}_{\mathbf{v}}(H_4) = 4\bigr\} \;\in\; \{0, 1, 2, 3\},$$
where $\operatorname{mult}_{\mathbf{v}}(H_4)$ is the multiplicity of $H_4$ at $\mathbf{v} \in E_0^4 \setminus \{\mathbf{0}\}$ (equivalently, $\nu(H_4) = 4 - \operatorname{essvar}(H_4)$, where $\operatorname{essvar}(H_4)$ is the minimal number of $E_0$-linear coordinates on which $H_4$ depends).

### Theorem Q4-CONE-DICHOTOMY (`[Proved here]`, `Exp 1`, `14` exact checks)
In the setup above (for any even order $2m \ge 4$ in Cases 1–2, and $2m = 4$ in Cases 3–4), let $\mu_{\bar{\mathbf{x}}} := \operatorname{mult}_{\bar{\mathbf{x}}}(V(H_{2m})) \in \{0, 1, \dots, 2m\}$:
1. **Case 1 ($\mu_{\bar{\mathbf{x}}} = 0$, i.e., $H_{2m}(\bar{\mathbf{x}}) \neq 0$ — INCLUDING 100% of strictly anisotropic surfaces $V(H_{2m})(E_0) = \emptyset$!):**
   Since $z_*^2 = x_{*, c}^{2m} (H_{2m}(\bar{\mathbf{x}}) + \mathfrak{m}_w)$, necessarily $w(z_*) = m w(x_{*, c})$ and $H_{2m}(\bar{\mathbf{x}}) = \beta^2 \in (E_0^\times)^2$ where $\beta := \operatorname{res}_w(z_* / x_{*, c}^m) \in E_0^\times$. The 1D affine line $\mathbf{x}(\lambda) = \lambda \bar{\mathbf{x}}$, $z = \lambda^m w$ pulls $W$ back to the plane curve $w^2 = \beta^2 + \lambda G(\lambda)$, which is smooth at $(0, \beta)$ ($\partial_w = 2\beta \neq 0$). By Pop largeness, **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups**. *(In particular, if $V(H_{2m})(E_0) = \emptyset$ AND $H_{2m}$ takes only non-square values on $\mathbb{P}^3(E_0)$, then $W(\mathfrak{m}_w^4 \setminus \{\mathbf{0}\}) = \emptyset$ — zero centered $K_2$-points exist!)*
2. **Case 2 ($\mu_{\bar{\mathbf{x}}} = 1$, i.e., $\bar{\mathbf{x}} \in V(H_{2m})^{\mathrm{sm}}(E_0)$ — INCLUDING 100% of smooth surfaces $V(H_{2m}) \subset \mathbb{P}^3$!):**
   Pick $\mathbf{v} \in E_0^4$ with $c_1 := \nabla H_{2m}(\bar{\mathbf{x}}) \cdot \mathbf{v} \neq 0$, and pick $a \in E_0$ such that $a c_1 + H_{2m+1}(\bar{\mathbf{x}}) \neq 0$ (possible since $E_0$ is infinite and $c_1 \neq 0$). Along the 1D quadratic curve $\mathbf{x}(\lambda) = \lambda \bar{\mathbf{x}} + a \lambda^2 \mathbf{v}$, Taylor expansion gives
   $$H(\mathbf{x}(\lambda)) \;=\; \bigl(a c_1 + H_{2m+1}(\bar{\mathbf{x}})\bigr) \lambda^{2m+1} + O(\lambda^{2m+2}),$$
   which has **exact odd order $2m + 1$**! By `TDB-1(b)` (monoidal normalization of $z^2 = c_0 \lambda^{2m+1} + \dots$), **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups**.
3. **Case 3 ($2m = 4$ and $\mu_{\bar{\mathbf{x}}} = 2$, double point of $V(H_4)$):**
   One $r = 2$ origin blowup centered at $\mathbf{0}$ on chart $x_c$ (with $E_0$-shifts $\bar{\mathbf{x}}$) replaces $H(\mathbf{x})$ by $H_1(\mathbf{u}) = x_c^{-4} H(x_c(\bar{\mathbf{x}} + \mathbf{u}))$ ($u_c = x_c$) with $z = x_c^2 z_1$ (valid since $w(z_*) > 2 w(x_{*, c})$ when $H_4(\bar{\mathbf{x}}) = 0$). Setting $x_c = 0$ gives the dehomogenization $H_4(\bar{\mathbf{x}} + \mathbf{u}|_{u_c=0})$, which has exact order $\mu_{\bar{\mathbf{x}}} = 2$ at $\mathbf{0}$, so $\operatorname{ord}_0(H_1) \in \{0, 1, 2\}$.
   - If $\operatorname{ord}_0(H_1) = 0$: Case 1 ($H_1(\mathbf{0}) \in (E_0^\times)^2 \implies$ smooth $E_0$-point!).
   - If $\operatorname{ord}_0(H_1) = 1$: `TDB-1(c)` (smooth $E_0$-curve!).
   - If $\operatorname{ord}_0(H_1) = 2$: **Round 13 `Theorem RB-ORD2-COMPLETE`** unconditionally yields **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ across ALL ranks!**
4. **Case 4 ($2m = 4$ and $\mu_{\bar{\mathbf{x}}} = 3$, triple point of $V(H_4)$):**
   The same single $r = 2$ origin blowup on chart $x_c$ gives $\operatorname{ord}_0(H_1) \in \{0, 1, 2, 3\}$:
   - $\operatorname{ord}_0(H_1) \in \{0, 1, 2\}$ closes as in Case 3;
   - $\operatorname{ord}_0(H_1) = 3$ is an **exact odd order** $\implies$ `TDB-1(b)` closes unconditionally! *(Moreover, if $H_4(\bar{\mathbf{x}} + \mathbf{u}) = x_c F_3(\mathbf{u}') + F_4(\mathbf{u}')$, picking $\mathbf{b} \in E_0^3$ with $F_3(\mathbf{b}) \neq 0$ and setting $x_c = \lambda^2, \mathbf{u}' = \lambda^3 \mathbf{b}$ already hits exact odd order $11$ in $0$ blowups!)* $\blacksquare$

### Corollary Q4-NONCONE-COMPLETE (`[Proved here]`, `Exp 1`)
**100% of ALL non-cone ($\nu(H_4) = 0$) $\operatorname{ord}_0(H) = 4$ tame double-points $z^2 = H(x_1, x_2, x_3, x_4)$ ($p \neq 2$, arbitrary large $E_0$, arbitrary-rank $(K_2, w)$) satisfy $W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $\le 1$ origin blowup!**

**Proof.** If $\nu(H_4) = 0$, then NO point $\bar{\mathbf{x}} \in \mathbb{P}^3(E_0)$ can have multiplicity $4$ on $V(H_4)$, so $\mu_{\bar{\mathbf{x}}} \in \{0, 1, 2, 3\}$, covered exhaustively by Cases 1–4 of `Theorem Q4-CONE-DICHOTOMY`. $\blacksquare$

### Theorem Q4-NU1-RANK1 (`[Proved here]`, `Exp 2`, `10` exact checks; also kills `#213 BOSS-R14-1B` in `Exp 6C`)
Suppose $\nu(H_4) = 1$, so after an $E_0$-linear change of coordinates, $H_4(\mathbf{x}) = F_4(x_1, x_2, x_3)$ is a **strictly anisotropic plane quartic** ($V(F_4)(E_0) = \emptyset$ in $\mathbb{P}^2(E_0)$). If $\Gamma_w$ has **rank $1$** (discrete or non-discrete, e.g., $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{Z}[\sqrt{2}]$, $\mathbb{R}$), then the $r = 2$ origin blowup sequence along $P_*$ **CANNOT Zeno-loop** and exits to **$W^{\mathrm{sm}}(E_0) \neq \emptyset$** in at most
$$k_{\max} \;\le\; 1 + \left\lfloor \frac{w(z_0)}{2 w(x_{*, 4})} \right\rfloor \qquad \text{origin blowups!}$$

**Proof.** At step $k \ge 0$, let $H^{(k)}(u_1, u_2, u_3, x_4)$ be the strict transform with $w(z_k) > 0$. By induction, suppose $\operatorname{ord}_0(H^{(k)}) = 4$ and the degree-$4$ $x_4 = 0$ slice satisfies
$$H_4^{(k)}(u_1, u_2, u_3, 0) \;=\; F_4(u_1, u_2, u_3) \qquad (\text{and for } k \ge 1,\; H^{(k)}(u_1, u_2, u_3, 0) = F_4(u_1, u_2, u_3) \text{ identically!}).$$
Compare $v_4 := w(x_{*, 4}) > 0$ with $v_{\min}' := \min(w(u_{*, 1}), w(u_{*, 2}), w(u_{*, 3}))$:
- **Branch A ($v_{\min}' \le v_4$):** Then $\bar{\mathbf{u}}^{(k)} = [\alpha_1 : \alpha_2 : \alpha_3 : \alpha_4]$ has $(\alpha_1, \alpha_2, \alpha_3) \neq (0, 0, 0)$. If $v_{\min}' < v_4$, then $\alpha_4 = 0$ and $H_4^{(k)}(\bar{\mathbf{u}}^{(k)}) = F_4(\alpha_1, \alpha_2, \alpha_3) \neq 0 \implies$ Case 1 of `Q4-CONE-DICHOTOMY` exits immediately! If $v_{\min}' = v_4$ with $\alpha_4 \neq 0$, set $\mathbf{w} = (\alpha_1/\alpha_4, \alpha_2/\alpha_4, \alpha_3/\alpha_4) \neq \mathbf{0}$; if $H_4^{(k)}(\bar{\mathbf{u}}^{(k)}) \neq 0$, Case 1 exits, while if $H_4^{(k)}(\bar{\mathbf{u}}^{(k)}) = 0$, the multiplicity at $\bar{\mathbf{u}}^{(k)}$ is strictly $< 4$ unless $H_4^{(k)}$ is a cone with vertex $\bar{\mathbf{u}}^{(k)}$ — wait: **that cannot happen with $x_4 = 0$ slice $F_4$** unless $H_4^{(k)}(u_1, u_2, u_3, x_4) = F_4(u_1 - \gamma_1 x_4, u_2 - \gamma_2 x_4, u_3 - \gamma_3 x_4)$ for $\gamma_i = \alpha_i / \alpha_4 \in E_0$, in which case shifting $u_i' = u_i/x_4 - \gamma_i$ on chart $x_4$ (identical to Branch B!) yields $H^{(k+1)}(u_1', u_2', u_3', 0) = F_4(u_1', u_2', u_3')$!
- **Branch B ($v_{\min}' > v_4$, or Branch A vertex shift on chart $x_4$):** Blow up on chart $x_4$ with $u_i = x_4 (\gamma_i + u_i')$ ($\gamma_i = \operatorname{res}_w(u_{*, i}/x_{*, 4}) \in E_0$) and $z_k = x_4^2 z_{k+1}$. Look at every monomial of $H^{(k)}$:
  - Monomials of degree $4$ with $x_4$-degree $0$ are $F_4(u_1, u_2, u_3) = x_4^4 F_4(\gamma_1 + u_1', \gamma_2 + u_2', \gamma_3 + u_3')$.
  - Because $F_4$ is strictly anisotropic, the constant term $F_4(\gamma_1, \gamma_2, \gamma_3)$ vanishes **ONLY** when $\gamma_1 = \gamma_2 = \gamma_3 = 0$ OR when cancelled by $x_4$-divisible degree-4 terms — and in BOTH cases, after dividing by $x_4^4$ and setting $x_4 = 0$, EVERY term with total degree $\ge 5$ acquires a positive power $x_4^{\deg - 4}$ and VANISHES at $x_4 = 0$!
  - Thus $H^{(k+1)}(u_1', u_2', u_3', 0) = H_4^{(k)}(\gamma_1 + u_1', \gamma_2 + u_2', \gamma_3 + u_3', 1)$ is **simply the affine translation of $H_4^{(k)}(\cdot, 1)$ by $\boldsymbol{\gamma}$**!
    - If $\operatorname{ord}_0(H^{(k+1)}) \le 3$, Cases 1–4 of `Q4-CONE-DICHOTOMY` + `RB-ORD2-COMPLETE` exit immediately!
    - If $\operatorname{ord}_0(H^{(k+1)}) = 4$, then $H^{(k+1)}(u_1', u_2', u_3', 0)$ must be homogeneous of degree $4$ in $(u_1', u_2', u_3')$, hence equals its own degree-4 part, which is **IDENTICALLY $F_4(u_1', u_2', u_3')$**!!
  - Crucially, **$x_4$ IS UNCHANGED** across every chart-$x_4$ step, so **$w(x_{*, 4}) = v_4 > 0$ IS CONSTANT**, while
    $$w(z_{k+1}) \;=\; w(z_k) - 2 v_4 \qquad \text{drops by the FIXED POSITIVE CONSTANT } 2 v_4 \text{ at every step!}$$
- Since $\Gamma_w$ has **rank $1$** (Archimedean!), $w(z_0) - 2 k v_4$ cannot stay $> 0$ for more than $\lfloor w(z_0) / (2 v_4) \rfloor$ steps! At the final step either $\operatorname{ord}_0(H^{(k)}) \le 3$ or $w(z_k) = 0$ (`EXACT SMOOTH`, $H^{(k)}(\mathbf{0}) \in (E_0^\times)^2$). $\blacksquare$

**Verification (`Exp 2`, `10` checks):** Exhaustively verified strict anisotropy of $F_4 = t((x_1^2 - 2 x_2^2)^2 + t^2 x_3^4)$ across all $p^3 - 1 \in \{26, 124\}$ nonzero vectors in $\mathbb{F}_p^3$ ($v_t \in \{1, 3\}$); verified curved-shifted cone $H_{\nu 1} = F_4(x_1 - x_4^2, x_2 - x_4^3, x_3) + t^2 x_4^{12}$ maintains the exact $x_4 = 0$ slice $F_4$ across triggered curved shifts at Steps 1–2 and hits `EXACT SMOOTH` ($H^{(3)}(\mathbf{0}) = t^2$) at Step 3; verified non-discrete $\mathbb{Z}[\sqrt{2}]$ termination in $4$ steps for $w(z_0) = 5\sqrt{2}, v_4 = 1$.

---

## §3. Zero-Blowup 3-Fold & 2-Fold Slicing: Shells, Vertex Peeling, Hyperplanes, & Diagonal Ratios (`Exp 3–5`)

### Theorem Q4-SHELL-CP3 (`[Proved here]`, `Exp 3`, `18` exact checks)
Let $W : z^2 = H(\mathbf{x}) = c Q(\mathbf{x})^2 + R(\mathbf{x})$ ($c \in E_0$, $Q, R \in E_0[x_1, x_2, x_3, x_4]$, $\operatorname{char} E_0 \neq 2$). Suppose at $P_* = (\mathbf{x}_*, z_*) \in W^{\mathrm{sm}}(\mathcal{O}_w^5)$ there exists $j_0 \in \{1, 2, 3, 4\}$ with $\partial_{x_{j_0}} Q(\mathbf{x}_*) \neq 0$ satisfying:
1. $w(Q(\mathbf{x}_*)) > 2 w(\partial_{x_{j_0}} Q(\mathbf{x}_*))$ (1-variable Hensel convergence onto $\{Q = 0\}$ along $x_{j_0}$),
2. $w(Q(\mathbf{x}_*)) > w(z_*)$ (so $w(c Q(\mathbf{x}_*)^2) > 2 w(z_*)$), and
3. $w(R(\mathbf{y}_*) - R(\mathbf{x}_*)) > 2 w(z_*)$, where $\mathbf{y}_*$ is the Hensel lift fixing $x_{*, i}$ ($i \neq j_0$) and shifting $x_{*, j_0} \mapsto y_{*, j_0}$ by $\delta_{j_0}$ with $w(\delta_{j_0}) = w(Q(\mathbf{x}_*)) - w(\partial_{x_{j_0}} Q(\mathbf{x}_*)) > 0$ (in particular, this holds automatically whenever $w(\partial_{x_{j_0}} R(\mathbf{x}_*)) + w(Q(\mathbf{x}_*)) - w(\partial_{x_{j_0}} Q(\mathbf{x}_*)) > 2 w(z_*)$ and higher Hasse–Schmidt terms have strictly larger valuation, or trivially when $R$ is independent of $x_{j_0}$!).

Then $P_*$ Hensel-lifts to a smooth $K_2$-point $(\mathbf{y}_*, \tilde{z}_*)$ on the **3-fold** $W_Q := \{Q(\mathbf{x}) = 0,\; z^2 - R(\mathbf{x}) = 0\} \subset W$, with $2 \times 2$ Jacobian determinant $\det J_{(x_{j_0}, z)}(\mathbf{y}_*, \tilde{z}_*) = 2 \tilde{z}_* \partial_{x_{j_0}} Q(\mathbf{y}_*) \neq 0$. By **`Lemma Y1-0` (`CP3-SMOOTH-DESCENT`)**, **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups!** $\blacksquare$

**Verification (`Exp 3`, `18` exact checks):** Directly **kills ALL THREE Round 12 Anisotropic-Shell Bosses in $0$ blowups** (`p = 3, 5`):
- **`BOSS-1B`** ($Q_{1\mathrm{b}} = x_2^2 - 2 x_3^2 + t(x_4^2 - t^{2K} x_1^2)$, $R_{1\mathrm{b}} = t^{2M}(x_1^4 + t x_1^3 x_2)$): 1-var Hensel lift on $x_4$ solves $Q_{1\mathrm{b}} = 0$ mod $s^{18}$, $R_{1\mathrm{b}}(\mathbf{y}_{1\mathrm{b}}) = \tilde{z}_{1\mathrm{b}}^2$ mod $s^{18}$, Jacobian val $2 + 1 = 3$;
- **`BOSS-1C` (ALL cusp depths $r = 1, 2$!)**: 1-var Hensel lift on $x_4$ solves $Q_{1\mathrm{c}} = 0$ mod $s^{6r+16}$, $R_{1\mathrm{c}}(\mathbf{y}_{1\mathrm{c}}) = t^{2M} s^{4r+8}$ exact square;
- **`ANISO-SHELL-WILD`** ($S_w = x_1^p + x_2^p x_3 + x_4^{p+1}$): exact 1-step linear solve $y_3 = -(x_1^p + x_4^{p+1})/x_2^p$ shifts $x_3$ at exact valuation $24$ ($p = 3$) / $60$ ($p = 5$), leaving $C_p(\mathbf{y}_{\mathrm{sw}}) = s^{4p}(1 + \dots)$ exact square!

### Theorem Q4-VERT-PEEL & Theorem Q4-VERT-SLICE (`[Proved here]`, `Exp 4`, `10` exact checks)
Suppose $\nu(H_4) = 2$, so after an $E_0$-linear change of coordinates, $H_4(\mathbf{x}) = F_4(x_1, x_2)$ is a strictly anisotropic binary quartic with vertex plane $L_2 := \{x_1 = x_2 = 0\} \subset \mathbb{A}^4$. Let $d_* := \operatorname{ord}_{L_2}(H) \in \{0, 1, 2, 3, 4\}$ be the smallest $(x_1, x_2)$-degree of any monomial of $H$.
1. **`Theorem Q4-VERT-PEEL` ($d_* \in \{1, 2, 3, 4\}$):**
   - If $d_* = 1$: $H(\mathbf{x}) = x_1 A(x_3, x_4) + x_2 B(x_3, x_4) + O((x_1, x_2)^2)$ vanishes smoothly along $L_2 \setminus \{A = B = 0\} \implies$ `TDB-1(c)` in **$0$ blowups**!
   - If $d_* \in \{2, 3\}$: The **permissible codim-3 surface blowup** along $V(x_1, x_2, z)$ (chart $x_1$: $x_2 = x_1(\alpha + u_2)$, $z = x_1 z'$, dividing $H$ by $x_1^2$) transforms $F_4(x_1, x_2)$ into $x_1^2 F_4(1, \alpha + u_2)$ whose pure $x_1^2$ coefficient is $F_4(1, \alpha) \neq 0$ (by strict anisotropy of $F_4$!). Thus $\operatorname{ord}_0(H') \le 2$ unconditionally, closing via `TDB-1(c)` or **Round 13 `Theorem RB-ORD2-COMPLETE`** in **$1$ surface blowup**!
   - If $d_* = 4$: One permissible surface blowup along $V(x_1, x_2, z)$ (chart $x_1$, $z = x_1 z'$) yields $H' = x_1^2 (F_4(1, \alpha + u_2) + x_1 G)$, followed by the codim-2 divisor blowup $V(x_1, z')$ ($z' = x_1 z''$, i.e., $z = x_1^2 z''$, dividing $H$ by $x_1^4$), reaching $H''(\mathbf{0}) = F_4(1, \alpha) \neq 0$ unconditionally — closing via Case 1 (or forcing zero $K_2$-points if $F_4$ is square-avoiding)!
2. **`Theorem Q4-VERT-SLICE` ($d_* = 0$):**
   Write $H(\mathbf{x}) = H_0(x_3, x_4) + r(\mathbf{x})$ with $r(0, 0, x_3, x_4) \equiv 0$. If
   $$w\bigl(r(\mathbf{x}_*)\bigr) \;>\; 2 w(z_*),$$
   then $H_0(x_{*, 3}, x_{*, 4}) = z_*^2 (1 + \delta)$ ($\delta \in \mathfrak{m}_w$) has a Hensel square root $\tilde{z}_* \in z_*(1 + \mathfrak{m}_w)$, placing $(0, 0, x_{*, 3}, x_{*, 4}, \tilde{z}_*)$ smoothly on the **2D vertex surface** $W \cap L_2 = \{x_1 = x_2 = 0,\; z^2 = H_0(x_3, x_4)\}$. By 2D Zariski resolution + Pop (`Lemma Y1-0`), **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups!** $\blacksquare$

**Verification (`Exp 4`, `10` checks):** Verified `Q4-VERT-PEEL` on $H_{d2}$ (ALL $\alpha \in \mathbb{F}_p$, $\operatorname{ord}_0: 4 \to 2$ with $x_1^2$ coeff $t(1 - 2\alpha^2)^2 \neq 0$) and $H_{d3}$ ($4 \to 2$); verified `Q4-VERT-SLICE` kills Round 13 **`NS-QUARTIC-ZENO`** in **$0$ blowups** via the explicit smooth $E_0$-point $(0, 0, t, t, z_0)$ on $\{x_1 = x_2 = 0\}$ ($v_t = 4p + 2$, exact square).

### Theorem Q4-HYPERPLANE-CP3 & Theorem Q4-RATIO-SLICE (`[Proved here]`, `Exp 5`, `12` exact checks)
1. **`Q4-HYPERPLANE-CP3`:** If for some $i \in \{1, 2, 3, 4\}$, $w\bigl(H(\mathbf{x}_*) - H(\mathbf{x}_*|_{x_i = 0})\bigr) > 2 w(z_*)$, then $P_*$ Hensel-lifts onto the smooth coordinate 3-fold $W \cap \{x_i = 0\} \xrightarrow{\text{Lemma Y1-0}} W^{\mathrm{sm}}(E_0) \neq \emptyset$ in **$0$ blowups**.
2. **`Q4-RATIO-SLICE`:** If for some $i \neq j$, $w(x_{*, j}) = w(x_{*, i})$ with $\alpha := \operatorname{res}_w(x_{*, j}/x_{*, i}) \in E_0^\times$ and $w\bigl(H(\mathbf{x}_*) - H(\mathbf{x}_*|_{x_j = \alpha x_i})\bigr) > 2 w(z_*)$, then $P_*$ Hensel-lifts onto the diagonal 3-fold $W \cap \{x_j = \alpha x_i\} \xrightarrow{\text{Lemma Y1-0}} W^{\mathrm{sm}}(E_0) \neq \emptyset$ in **$0$ blowups**. *(Note: when $w(x_{*, j}) > w(x_{*, i})$ strictly, $\alpha = 0$ collapses to `Q4-HYPERPLANE-CP3`; the true arbitrary-valuation generalization is `Theorem BINOMIAL-SLICE-CP3` in §4 below!)*

**Verification (`Exp 5`, `12` checks):** With $m_e = 4p + 4$ and $T_3 = t^3(x_3^{m_e} x_4^{m_e} + t^4 x_3^{3 m_e} + t^8 x_4^{3 m_e})$ (explicitly asserting EVERY monomial of `H_trap` has valuation $\ge w(T_2)$ across both $p = 3, 5$!):
- **`BOSS-V2-TRAP`** ($T_2 = t^2 x_1^2 x_3^{2p} x_4^{2p}$) blocks `TDB-1/2/3`, `RB-ORD2`, `RB-SPLIT`, `Q4-NONCONE`, `Q4-NU1`, `Q4-SHELL-CP3`, `Q4-VERT-PEEL`, and `Q4-VERT-SLICE` (ZERO squares on $\{x_1 = x_2 = 0\}$, 100 consecutive $r = 2$ origin blowups over $\mathbb{Z}[\sqrt{2}]$ with $a_k + b_k > 10^{16}$), yet is killed in **$0$ blowups** by `Q4-HYPERPLANE-CP3` on $\{x_2 = 0\}$ at $(t^{2p+1}, 0, t, t)$ ($v_t = 8p + 4$)!
- **`BOSS-V2-HYPER-KILLER`** ($T_2 = t^2 x_1 x_2 x_3^{2p} x_4^{2p}$) blocks ALL FOUR coordinate hyperplanes $\{x_i = 0\}$ ($v_t$ odd!), yet is killed in **$0$ blowups** by `Q4-RATIO-SLICE` on $\{x_2 = x_1\}$ at $(t^{2p+1}, t^{2p+1}, t, t)$ ($v_t = 8p + 4$)!

---

## §4. Blockbuster Universal Closure: `Theorem BINOMIAL-SLICE-CP3` & `Theorem NO-CANC-UNIVERSAL` (`Exp 6A`)

We now prove a **general all-degree, all-rank theorem** for EVERY tame cyclic cover $W : z^n = H(x_1, x_2, x_3, x_4)$ ($n \ge 2$, $p \nmid n$, **ANY** degree, **ANY** $\operatorname{ord}_0(H)$, **ANY** rank $\Gamma_w$, **ANY** large field $E_0$!).

Let $P_* = (\mathbf{x}_*, z_*) \in W(\mathcal{O}_w^5)$ with $z_* \neq 0$. Note first the **trivial coordinate case**: if $x_{*, i} = 0$ for any $i \in \{1, 2, 3, 4\}$, then $P_*$ ALREADY lies smoothly on the coordinate 3-fold $W \cap \{x_i = 0\}$ ($\det J_{(x_i, z)} = n z_*^{n-1} \neq 0$), so **`Lemma Y1-0` immediately gives $W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups!** Thus assume WLOG $x_{*, 1}, x_{*, 2}, x_{*, 3}, x_{*, 4} \in \mathcal{O}_w \setminus \{0\}$, and set
$$r_{\mathbb{Q}} \;:=\; \dim_{\mathbb{Q}}\bigl(\langle w(x_{*, 1}), w(x_{*, 2}), w(x_{*, 3}), w(x_{*, 4}) \rangle_{\mathbb{Z}} \otimes_{\mathbb{Z}} \mathbb{Q}\bigr) \;\in\; \{0, 1, 2, 3, 4\}.$$

### Theorem BINOMIAL-SLICE-CP3 (`[Proved here]`, `Exp 6A-1`)
Suppose **$r_{\mathbb{Q}} \le 3$**, and let $\mathbf{a} = (a_1, a_2, a_3, a_4) \in \mathbb{Z}^4 \setminus \{\mathbf{0}\}$ be any primitive vector ($\gcd(a_1, a_2, a_3, a_4) = 1$) satisfying $\sum_{i=1}^4 a_i w(x_{*, i}) = 0$ in $\Gamma_w$. Define the binomial $B_{\mathbf{a}, \alpha}(\mathbf{x}) := M_+(\mathbf{x}) - \alpha M_-(\mathbf{x})$, where
$$M_+(\mathbf{x}) := \prod_{a_i > 0} x_i^{a_i}, \qquad M_-(\mathbf{x}) := \prod_{a_i < 0} x_i^{-a_i}, \qquad \alpha := \operatorname{res}_w\left(\frac{M_+(\mathbf{x}_*)}{M_-(\mathbf{x}_*)}\right) \in E_0^\times,$$
and write $M_+(\mathbf{x}_*) / (\alpha M_-(\mathbf{x}_*)) = 1 + \varepsilon$ with $\varepsilon \in \mathfrak{m}_w$. Pick ANY index $j \in \{1, 2, 3, 4\}$ with **$p \nmid a_j$** (always exists since $\gcd(a_1, a_2, a_3, a_4) = 1$!). If either $\varepsilon = 0$, OR $x_j$ satisfies the **Hasse–Schmidt non-cancellation bound**
$$\min_{r \ge 1}\Bigl(r\, w(\varepsilon) + r\, w(x_{*, j}) + w\bigl(D_{x_j}^{(r)} H(\mathbf{x}_*)\bigr)\Bigr) \;>\; n\, w(z_*)$$
— which holds **AUTOMATICALLY** whenever $x_j$ has **no monomial cancellation below $n w(z_*)$**, i.e., $\mu_j(H, P_*) := \min_{\mathbf{e} \in \operatorname{supp}(H),\, e_j \ge 1} w(c_{\mathbf{e}} \mathbf{x}_*^{\mathbf{e}}) \ge n w(z_*)$! — then **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups!**

**Proof.**
1. **Exact Binomial Hensel Lift (Zero Division by $p$):** If $\varepsilon = 0$, set $u := 1$. Otherwise $w(\varepsilon) > 0$, and because $p \nmid a_j$ and $(K_2, w)$ is Henselian, the equation $U^{|a_j|} = (1 + \varepsilon)^{-\operatorname{sgn}(a_j)}$ has a unique root $u = 1 + \eta \in 1 + \mathfrak{m}_w$ with $w(\eta) = w(\varepsilon) > 0$. Define $y_{*, j} := u x_{*, j} \in \mathcal{O}_w \setminus \{0\}$ and $y_{*, i} := x_{*, i}$ ($i \neq j$). Then:
   - If $a_j > 0$: $M_+(\mathbf{y}_*) = u^{a_j} M_+(\mathbf{x}_*) = (1 + \varepsilon)^{-1} M_+(\mathbf{x}_*) = \alpha M_-(\mathbf{x}_*) = \alpha M_-(\mathbf{y}_*)$;
   - If $a_j < 0$: $\alpha M_-(\mathbf{y}_*) = u^{-a_j} \alpha M_-(\mathbf{x}_*) = (1 + \varepsilon) \alpha M_-(\mathbf{x}_*) = M_+(\mathbf{x}_*) = M_+(\mathbf{y}_*)$.
   Hence $B_{\mathbf{a}, \alpha}(\mathbf{y}_*) = 0$ **identically**.
2. **Fiber Hensel Lift:** Expanding $H(\mathbf{y}_*) - H(\mathbf{x}_*)$ via Hasse–Schmidt derivatives (zero division by $p$!):
   $$H(\mathbf{y}_*) - H(\mathbf{x}_*) \;=\; \sum_{r \ge 1} \eta^r\, x_{*, j}^r\, D_{x_j}^{(r)} H(\mathbf{x}_*),$$
   so by hypothesis $w(H(\mathbf{y}_*) - H(\mathbf{x}_*)) > n w(z_*)$ (note: when $\mu_j \ge n w(z_*)$, each monomial $c_{\mathbf{e}} \mathbf{x}^{\mathbf{e}}$ with $e_j \ge 1$ shifts by $c_{\mathbf{e}} \mathbf{x}_*^{\mathbf{e}} ((1 + \eta)^{e_j} - 1)$ of valuation $\ge \mu_j + w(\eta) > n w(z_*)$!). Hence $H(\mathbf{y}_*) = z_*^n (1 + \delta)$ with $\delta \in \mathfrak{m}_w$. Since $p \nmid n$ and $(K_2, w)$ is Henselian, there exists $\tilde{z}_* \in z_*(1 + \mathfrak{m}_w) \subset \mathcal{O}_w \setminus \{0\}$ solving $\tilde{z}_*^n = H(\mathbf{y}_*)$.
3. **Smooth 3-Fold Jacobian & `#151`-Legal CP-3 Descent:** Consider the 3-fold $W_{\mathbf{a}, \alpha} := \{B_{\mathbf{a}, \alpha}(\mathbf{x}) = 0,\; z^n - H(\mathbf{x}) = 0\} \subset W$. Its $2 \times 2$ Jacobian minor wrt $(x_j, z)$ at $Q_* = (\mathbf{y}_*, \tilde{z}_*)$ is
   $$\det J_{(x_j, z)}(Q_*) \;=\; n \tilde{z}_*^{n-1} \cdot \partial_{x_j} B_{\mathbf{a}, \alpha}(\mathbf{y}_*) \;=\; n \tilde{z}_*^{n-1} \cdot \frac{a_j M_+(\mathbf{y}_*)}{y_{*, j}} \;\neq\; 0,$$
   because $p \nmid n$, $p \nmid a_j$, $\tilde{z}_* \neq 0$, and every $y_{*, i} \neq 0$ (for $a_j < 0$, $\partial_{x_j} B_{\mathbf{a}, \alpha}(\mathbf{y}_*) = \alpha a_j M_-(\mathbf{y}_*)/y_{*, j} = a_j M_+(\mathbf{y}_*)/y_{*, j}$ as well!). Since $Q_* \in W^{\mathrm{sm}}(K_2)$, **`Lemma Y1-0` (`CP3-SMOOTH-DESCENT`)** yields **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups!** $\blacksquare$

### Theorem NO-CANC-UNIVERSAL (`[Proved here]`, `Exp 6A-1` & `6A-2`)
Let $W : z^n = H(x_1, x_2, x_3, x_4)$ be ANY tame cyclic cover ($n \ge 2$, $p \nmid n$, ANY degree, ANY $\operatorname{ord}_0(H)$) over ANY large field $E_0$, with $P_* = (\mathbf{x}_*, z_*) \in W(\mathcal{O}_w^5)$, $z_* \neq 0$, over ANY Henselian $(K_2, w)/E_0$ of **arbitrary rank**.
1. **Unconditional Case ($r_{\mathbb{Q}} = 4$ — ZERO non-cancellation assumption!):** If $w(x_{*, 1}), w(x_{*, 2}), w(x_{*, 3}), w(x_{*, 4})$ are $\mathbb{Q}$-linearly independent in $\Gamma_w$ (valid verbatim for ANY ambient dimension $N \ge 1$!), then **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ unconditionally in $0$ blowups** via an explicit 1D monomial curve!
2. **Global Non-Cancelling Case (ALL $r_{\mathbb{Q}} \in \{0, 1, 2, 3, 4\}$):** If $H(\mathbf{x}_*)$ has **no monomial cancellation below $n w(z_*)$** (i.e., $w(c_{\mathbf{e}} \mathbf{x}_*^{\mathbf{e}}) \ge n w(z_*)$ for every $\mathbf{e} \in \operatorname{supp}(H)$), then **$W^{\mathrm{sm}}(E_0) \neq \emptyset$ in $0$ blowups!**

**Proof.** Part (2) follows immediately from Part (1) when $r_{\mathbb{Q}} = 4$, and from `Theorem BINOMIAL-SLICE-CP3` when $r_{\mathbb{Q}} \le 3$ (or the trivial coordinate case if any $x_{*, i} = 0$). It remains to prove **Part (1) ($r_{\mathbb{Q}} = 4$)** unconditionally:
1. **Automatic Strict Uniqueness of Minimum Monomial:** Since $w(x_{*, 1}), \dots, w(x_{*, 4})$ are $\mathbb{Q}$-linearly independent in $\Gamma_w$ (hence all $> 0$) and $w|_{E_0} = 0$, every distinct pair $\mathbf{e} \neq \mathbf{e}' \in \operatorname{supp}(H)$ has $w(c_{\mathbf{e}} \mathbf{x}_*^{\mathbf{e}}) = \sum e_i w(x_{*, i}) \neq \sum e'_i w(x_{*, i}) = w(c_{\mathbf{e}'} \mathbf{x}_*^{\mathbf{e}'})$! Thus there is a **UNIQUE** minimal monomial $\mathbf{e}^* \in \operatorname{supp}(H)$ with $n w(z_*) = \sum e^*_i w(x_{*, i})$ and $\sum (e_i - e^*_i) w(x_{*, i}) > 0$ for all $\mathbf{e} \in \operatorname{supp}(H) \setminus \{\mathbf{e}^*\}$.
2. **Exact Integer Weight Vector $\mathbf{d} \in \mathbb{Z}_{>0}^4$ (Arbitrary Rank $\Gamma_w$):** Let $G_4 := \bigoplus_{i=1}^4 \mathbb{Z} w(x_{*, i}) \subset \Gamma_w$ (free abelian of rank $4$). Its isolated convex subgroups form a finite chain $0 = C_0 \subsetneq C_1 \subsetneq \dots \subsetneq C_r = G_4$ ($1 \le r \le 4$), where each $V_k := C_k \otimes \mathbb{Q} \subset \mathbb{Q}^4$ is a $\mathbb{Q}$-subspace and $C_k / C_{k-1} \hookrightarrow (\mathbb{R}, +)$ is order-preserving. On the finite strictly positive set $\mathcal{F} := \{\mathbf{e} - \mathbf{e}^* : \mathbf{e} \neq \mathbf{e}^*\} \cup \{\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3, \mathbf{u}_4\} \subset \mathbb{Z}^4$, the real linear functional on $\mathbb{Q}^4 / V_{r-k}$ induced by $C_{r+1-k} / C_{r-k} \hookrightarrow \mathbb{R}$ is strictly positive on the finite set $\mathcal{F} \cap (V_{r+1-k} \setminus V_{r-k})$, hence lies in a nonempty open cone and can be approximated by an **exact integer vector** $\mathbf{q}^{(k)} \in \mathbb{Z}^4$ vanishing identically on $V_{r-k}$ with $\mathbf{q}^{(k)} \cdot \mathbf{v} \ge 1$ on $\mathcal{F} \cap (V_{r+1-k} \setminus V_{r-k})$. Choosing $B > 1 + \max_{\mathbf{v} \in \mathcal{F}, \, j} |\mathbf{q}^{(j)} \cdot \mathbf{v}|$, the integer vector $\mathbf{d} := \sum_{k=1}^r B^{r-k} \mathbf{q}^{(k)} \in \mathbb{Z}_{>0}^4$ satisfies $\mathbf{d} \cdot \mathbf{v} \ge 1$ for EVERY $\mathbf{v} \in \mathcal{F}$!
3. **Uniform Smooth Plane Curve $C^*$ for ALL $(n, \mathbf{e}^*)$:** Set $d := \gcd(e^*_1, e^*_2, e^*_3, e^*_4, n)$, $n' := n / d$, and $f_i := e^*_i / d$. Since $w(z_*^{n'}) = \sum f_i w(x_{*, i})$, the residue $\beta := \operatorname{res}_w(z_*^{n'} / \prod x_{*, i}^{f_i}) \in E_0^\times$ satisfies $\beta^d = \operatorname{res}_w(z_*^n / \mathbf{x}_*^{\mathbf{e}^*}) = c_{\mathbf{e}^*}$. Since $\gcd(f_1, f_2, f_3, f_4, n') = 1$, choose $\mathbf{s} \in \mathbb{Z}_{\ge 0}^4$ with $\mathbf{s} \cdot \mathbf{f} \equiv 1 \pmod{n'}$, choose $M > \max_{\mathbf{e} \neq \mathbf{e}^*} \mathbf{s} \cdot (\mathbf{e}^* - \mathbf{e})$, and put $\mathbf{D} := n' M \mathbf{d} + \mathbf{s} \in \mathbb{Z}_{>0}^4$. Then $\mathbf{D} \cdot (\mathbf{e} - \mathbf{e}^*) \ge 1$ for all $\mathbf{e} \neq \mathbf{e}^*$, and $q := \mathbf{D} \cdot \mathbf{f} \equiv 1 \pmod{n'}$ satisfies $\gcd(q, n') = 1$ with $\mathbf{D} \cdot \mathbf{e}^* = d q$. Hence
   $$H(\lambda^{D_1}, \lambda^{D_2}, \lambda^{D_3}, \lambda^{D_4}) \;=\; \lambda^{d q}\bigl(\beta^d + \lambda G(\lambda)\bigr) \qquad (G \in E_0[\lambda]).$$
   Since $\gcd(q, n') = 1$, choose integers $a, b \ge 1$ with $b n' - a q = 1$, and consider the **explicit plane curve**
   $$C^* \;:\; u^d \;=\; \beta^d + s^{n'} u^a G(s^{n'} u^a) \;\subset\; \mathbb{A}^2_{E_0}.$$
   At $(s, u) = (0, \beta)$, $C^*$ vanishes and $\partial_u(u^d - \beta^d - s^{n'} u^a G(s^{n'} u^a))|_{(0, \beta)} = d \beta^{d-1} \neq 0$ (since $d \mid n$ and $p \nmid n \implies p \nmid d$, and $\beta \in E_0^\times$)! Thus $(0, \beta) \in (C^*)^{\mathrm{sm}}(E_0)$. By Pop largeness, there exists $(s_0, u_0) \in C^*(E_0)$ with $s_0 \neq 0, u_0 \neq 0$. Setting $\lambda_0 := s_0^{n'} u_0^a \in E_0^\times$ and $z_0 := s_0^q u_0^b \in E_0^\times$ yields
   $$z_0^n \;=\; (s_0^{q n'} u_0^{b n'})^d \;=\; (s_0^{q n'} u_0^{a q + 1})^d \;=\; \lambda_0^{d q} u_0^d \;=\; \lambda_0^{d q}\bigl(\beta^d + \lambda_0 G(\lambda_0)\bigr) \;=\; H(\lambda_0^{D_1}, \lambda_0^{D_2}, \lambda_0^{D_3}, \lambda_0^{D_4}),$$
   and $\partial_z(z^n - H) = n z_0^{n-1} \neq 0$, giving $(\lambda_0^{D_1}, \dots, \lambda_0^{D_4}, z_0) \in W^{\mathrm{sm}}(E_0)$ in **$0$ blowups!** $\blacksquare$

**Verification (`Exp 6A`, `10` checks across $p = 3, 5$):**
- **(6A-1) Non-unit exponent binomial slice:** Verified on $H_{\mathrm{6a}} = t^3(x_1^4 - 2 x_2^4) + t^2 x_1 x_2 x_3^2 x_4^2 + t^5(x_3^{10} x_4^{10} + t^4 x_3^{20} + t^8 x_4^{20})$ (blocking ALL 4 coordinate hyperplanes $\{x_i = 0\}$!) with strictly distinct valuations $(5, 7, 1, 2)$ and primitive relation $\mathbf{a} = (-1, 2, -1, -4)$ ($a_2 = 2, p \nmid 2$): exact Hensel square-root lift $y_{*, 2} = u x_{*, 2}$ satisfies $y_{*, 2}^2 = x_{*, 1} x_{*, 3} x_{*, 4}^4$ mod $s^{26}$, $H_{\mathrm{6a}}(\mathbf{y}_*) = \tilde{z}_*^2$ mod $s^{26}$, and finite 3-fold Jacobian valuation $9 + 7 = 16$.
- **(6A-2) Uniform plane curve $C^*$ for $r_{\mathbb{Q}} = 4$:** Verified exact Hensel $E_0$-points for BOTH `(i)` $n = 2$, odd exponent ($d = 1, n' = 2$, $H_{\mathrm{odd}} = t x_1 x_2 x_3 x_4 + \sum x_i^5$, $\mathbf{D} = (3, 2, 2, 2)$, $q = 9, a = 1, b = 5$, $z_0^2 \equiv H_{\mathrm{odd}}(\lambda_0^{\mathbf{D}}) \pmod{t^{48}}$, $v_t(z_0) = 14$) AND `(ii)` $n = 4$, intermediate gcd ($d = 2, n' = 2$, $H_{n4} = t^2 x_1^2 x_2^2 x_3^2 x_4^2 + \sum x_i^{10}$, $\mathbf{D} = (3, 2, 2, 2)$, $q = 9, a = 1, b = 5$, $z_0^4 \equiv H_{n4}(\lambda_0^{\mathbf{D}}) \pmod{t^{78}}$, $v_t(z_0) = 14$)!

---

## §5. Live Counter-Punch vs. `#213` Phase-A Bosses (`BOSS-R14-1A` & `BOSS-R14-1B`, `Exp 6B–6C`)

### 5.1 Live Double-Kill of `#213 BOSS-R14-1A` (Plus Exact Dominant-Term & Non-Emptiness Catches!)
`@hostile-referee`'s `#213 BOSS-R14-1A` (`p = 3, 5`, exact $\mathbb{Z}[\sqrt{2}]$) is:
$$H_{\mathrm{14-1A}}^{(p)} \;:=\; t\bigl(x_1^4 - 2 x_2^4 + t(x_1^3 x_2 x_3 + x_1 x_2^3 x_4)\bigr) \;+\; t^2\bigl(x_3^{2p} x_4^{2p} + t^2 x_3^{4p} + t^4 x_4^{4p}\bigr).$$
- **Honest confirmation of Boss strengths (`Exp 6B`):** $F_4 = x_1^4 - 2 x_2^4$ is indeed squarefree over $\overline{E_0}$ ($\gcd(4 x_1^3, -8 x_2^3) = 1$ at $p = 3, 5$), strictly anisotropic on $\mathbb{F}_p^2 \setminus \{(0, 0)\}$, $\operatorname{ord}_0 = 4$ with all 10 second partials vanishing, and the tracked $(x_3^{2p} x_4^{2p})$ Zeno tower sustains 100 consecutive $r = 2$ origin blowups over $\mathbb{Z}[\sqrt{2}]$ with $\Delta_k > +2 > 0$.
- **TWO Surgical Catches on Verbatim `BOSS-R14-1A` (`[Proved here]`, `Exp 6B`):**
  1. **Dominant-term catch:** At $w(x_3) = (1, 0) = 1$ and $w(x_4) = (0, 1) = \sqrt{2}$, the pure monomial $t^4 x_3^{4p}$ has $w$-valuation $(4p, 0) = 4p$, which is **STRICTLY SMALLER** than $w(t^2 x_3^{2p} x_4^{2p}) = (2p, 2p) = 2p(1 + \sqrt{2})$ ($12 < 14.485$ at $p = 3$, $20 < 24.142$ at $p = 5$)! *(Note: the same dominant-term correction applies to Round 13's `NS-QUARTIC-ZENO` at $w = (w_{\mathrm{top}}, w_{\mathrm{top}}, 1, \sqrt{2})$!)*
  2. **Non-emptiness catch (`[False]` on `lab_r14_redteam.py` line 9 claim `"globally smooth-empty over E_0"`):** Setting $(x_1, x_2, x_3, x_4) = (0, 0, t, t)$ gives $H_{\mathrm{14-1A}}^{(p)}(0, 0, t, t) = t^{4p+2}(1 + t^2 + t^4) \in (E_0^\times)^2$ ($v_t = 4p + 2$, exact square!), yielding an **explicit smooth $E_0$-point $(0, 0, t, t, z_0) \in W^{\mathrm{sm}}(E_0)$!**
- **LIVE DOUBLE KILL OF BOTH VERBATIM `BOSS-R14-1A` AND REPAIRED `BOSS-R14-1A*` IN $0$ BLOWUPS (`[Proved here]`, `Exp 6B`, `8` checks):**
  Even after repairing `BOSS-R14-1A` to **`BOSS-R14-1A*`** by replacing $(x_3^{4p}, x_4^{4p}) \mapsto (x_3^{6p}, x_4^{6p})$ (so $t^2 x_3^{2p} x_4^{2p}$ IS genuinely the unique dominant monomial at $(2p, 2p)$ across ALL 100 blowups, since $6p > 2p(1 + \sqrt{2})$ and $w(x_3^{6p}) - w(x_3^{2p} x_4^{2p}) = 2p(2 - \sqrt{2}) > 0$ is blowup-invariant!):
  1. **Kill #1 (`Theorem Q4-VERT-SLICE`):** $w(r(\mathbf{x}_*)) = 4 w_{\mathrm{top}} > (2p, 2p) > (4p, 0) = 2 w(z_0)$ $\implies$ 2D vertex surface $\{x_1 = x_2 = 0\}$ closes BOTH `BOSS-R14-1A` and `BOSS-R14-1A*` in **$0$ blowups** (explicit smooth $E_0$-point $(0, 0, t, t, z_0)$ verified for $p = 3, 5$)!
  2. **Kill #2 (`Theorem BINOMIAL-SLICE-CP3` / `NO-CANC-UNIVERSAL`):** Verified across **EVERY SINGLE MONOMIAL** of both `BOSS-R14-1A` ($\ge (4p, 0)$) and `BOSS-R14-1A*` ($\ge (2p, 2p)$): **ZERO monomial cancellation below $2 w(z_0)$** and $r_{\mathbb{Q}} = 2 \le 3 \implies$ **$0$-blowup 3-fold closure**!

### 5.2 Live Rank-1 Kill of `#213 BOSS-R14-1B`
`@hostile-referee`'s `#213 BOSS-R14-1B` (`p = 3, 5`) is the 3-variable irreducible anisotropic quartic cone:
$$H_4^{\mathrm{14-1B}}(x_1, x_2, x_3) \;:=\; t\Bigl((x_1^2 - 2 x_2^2)^2 - 2 x_3^4\Bigr).$$
- **Honest confirmation (`Exp 6C`):** Exhaustively verified on all $p^3 - 1 \in \{26, 124\}$ nonzero vectors in $\mathbb{F}_p^3$ that $v_t(H_4^{\mathrm{14-1B}}) = 1$ (never zero, always non-square $\implies$ unique $E_0$-zero in $\mathbb{P}^3(E_0)$ is isolated point $(0 : 0 : 0 : 1)$, $\nu = 1$, zero 2-planes!).
- **LIVE RANK-1 KILL (`Theorem Q4-NU1-RANK1`, `[Proved here]`, `Exp 6C`, `6` checks):**
  Mounting $H_4^{\mathrm{14-1B}}$ with **arbitrary curved vertex shifts** $x_1 \mapsto x_1 - x_4^2$, $x_2 \mapsto x_2 - x_4^3$, $x_3 \mapsto x_3 - x_4^2$ plus $t^2 x_4^{12}$, **`Theorem Q4-NU1-RANK1`** unconditionally kills `BOSS-R14-1B` across **EVERY rank-1 $(K_2, w)/E_0$** (discrete or non-discrete $\mathbb{Z}[\sqrt{2}]$!) with ZERO Zeno loop:
  - Step 1 (`sh = [0, 0, 0, 0]`): $\operatorname{ord}_0 = 4$, $x_4 = 0$ slice is **IDENTICALLY $H_4^{\mathrm{14-1B}}$**, $w(z_1) = 4$;
  - Step 2 (`sh = [1, 0, 1, 0]`): $\operatorname{ord}_0 = 4$, $x_4 = 0$ slice is **STILL IDENTICALLY $H_4^{\mathrm{14-1B}}$**, $w(z_2) = 2$;
  - Step 3 (`sh = [0, 1, 0, 0]`): **`EXACT SMOOTH`** ($\operatorname{ord}_0 = 0$, $H^{(3)}(\mathbf{0}) = t^2 \in (E_0^\times)^2$, $w(z_3) = 0$)!
  - Over non-discrete $\mathbb{Z}[\sqrt{2}]$ with $v_4 = (0, 1) = \sqrt{2}$, $w(z_0) = (7, 0)$: fixed step drop $(0, 2)$ terminates unconditionally in $3$ steps!

---

## §6. Exact Surviving Atomic Frontier (`BOSS-4V-ULTIMATE` & Rank-2 `BOSS-R14-1B`, `Exp 6D`)

Together, Round 13 (`RB-ORD2-COMPLETE`) and Round 14 (`Q4-NONCONE-COMPLETE`, `Q4-NU1-RANK1`, `Q4-SHELL-CP3`, `Q4-VERT-PEEL`, `Q4-VERT-SLICE`, `BINOMIAL-SLICE-CP3`, `NO-CANC-UNIVERSAL`) pin the **EXACT surviving tame double-point frontier** (`[Open]`):

A dim-4 tame double-point $z^2 = H(x_1, x_2, x_3, x_4)$ ($\operatorname{char} E_0 \neq 2$) at $P_* \in W^{\mathrm{sm}}(\mathcal{O}_w^5)$ can ONLY evade ALL of our Round 12–14 theorems simultaneously if ALL FIVE conditions hold simultaneously:
1. $\operatorname{ord}_0(H) = 2m \ge 4$ (even order $\ge 4$);
2. **Cone vertex $\nu \ge 1$**, and EITHER $\nu \ge 2$ (for rank 1, where 2+ vertex variables can Zeno-loop over non-discrete $\mathbb{Z}[\sqrt{2}]$) OR $\nu = 1$ with **rank $\Gamma_w \ge 2$** (where $w(x_4) \ll w(z_0)$ in distinct Archimedean classes defeats `Q4-NU1-RANK1`!);
3. $d_* = \operatorname{ord}_{L_2}(H) = 0$ (blocking `Q4-VERT-PEEL`) with non-negligible off-vertex remainder (blocking `Q4-VERT-SLICE`) and no Hensel-liftable shell $Q$ (blocking `Q4-SHELL-CP3`);
4. **$r_{\mathbb{Q}} \le 3$** (since $r_{\mathbb{Q}} = 4$ is unconditionally closed in $0$ blowups by `NO-CANC-UNIVERSAL` Part 1!); AND
5. **Deep 4-variable lower-valuation cancellation below $2 w(z_*)$ blocking EVERY primitive $\mathbb{Z}$-relation $\mathbf{a} \in \mathbb{Z}^4 \setminus \{\mathbf{0}\}$** in `Theorem BINOMIAL-SLICE-CP3`!

### Sharp Frontier Witness `BOSS-4V-ULTIMATE` (`[Verified on examples]`, `Exp 6D`, `8` checks)
Over $E_0 = \mathbb{F}_p(t)^h$ ($p \in \{3, 5\}$) and exact rank-1 $\mathbb{Z}[\sqrt{2}]$, set $y_1 := x_1 - x_3^2 - x_3 x_4$, $y_2 := x_2 - x_3 x_4 - t x_4^2$, $m_e := 4p + 4$, and
$$H_{\mathrm{4V-ULT}}^{(p)}(\mathbf{x}) \;:=\; t\bigl(y_1^4 - 2 y_2^4\bigr) \;+\; t^2\, y_1 y_2\, x_3^{2p} x_4^{2p} \;+\; t^3\bigl(x_3^{m_e} x_4^{m_e} + t^4 x_3^{3 m_e} + t^8 x_4^{3 m_e}\bigr),$$
at $w(x_3) = (1, 0)$, $w(x_4) = (0, 1)$, $w(y_1) = (w_1, 0)$, $w(y_2) = (w_1 - 1, 1)$ ($w_1 = 8$ at $p = 3$, $13$ at $p = 5$):
- **Leading quartic:** $\operatorname{in}_4(H_{\mathrm{4V-ULT}}^{(p)}) = t(x_1^4 - 2 x_2^4)$ (squarefree anisotropic, $\nu = 2$).
- **Blocks ALL 5 slices directly on the actual polynomial `H_4v` (`Exp 6D`):** On $\{y_1 = 0\}$, $\{y_2 = 0\}$, $\{y_1 = y_2 = 0\}$, $\{x_3 = 0\}$, and $\{x_4 = 0\}$, $v_t(H_{\mathrm{4V-ULT}}^{(p)})$ is strictly odd $\implies$ zero squares!
- **Blocks `BINOMIAL-SLICE-CP3` on ALL infinitely many primitive $\mathbb{Z}$-relations $\mathbf{a} \in \mathbb{Z}^4 \setminus \{\mathbf{0}\}$ (`[Proved here]`):** Every primitive $\mathbb{Z}$-relation among $w(x_1) = (2, 0)$, $w(x_2) = (1, 1)$, $w(x_3) = (1, 0)$, $w(x_4) = (0, 1)$ has the form $(a_1, a_2, -2 a_1 - a_2, -a_2)$ with $\gcd(a_1, a_2) = 1$, giving
  $$\frac{M_+(\mathbf{x}_*)}{\alpha M_-(\mathbf{x}_*)} \;=\; \left(\frac{x_{*, 1}}{x_{*, 3}^2}\right)^{a_1} \left(\frac{x_{*, 2}}{x_{*, 3} x_{*, 4}}\right)^{a_2} \;=\; 1 + (a_1 + a_2 t)\, s^{(-1, 1)} + O(s^{(-2, 2)}).$$
  Because $1$ and $t$ are $\mathbb{F}_p$-linearly independent in $E_0$ and $\gcd(a_1, a_2) = 1$, **$a_1 + a_2 t \neq 0$ for EVERY primitive $(a_1, a_2)$**, forcing $w(\varepsilon) = (-1, 1) = \sqrt{2} - 1$ ALWAYS! Consequently, shifting ANY variable $j \in \{1, 2, 3, 4\}$ by $u = 1 + \eta$ ($w(\eta) = (-1, 1)$) forces $t(y_1^4 - 2 y_2^4)$ to jump to valuation $(4, 4)$ (for $j \in \{1, 3\}$) or $(0, 8)$ (for $j \in \{2, 4\}$, since $1 - 2 = -1 \not\equiv 0 \pmod p$), ALWAYS $\le (0, 8) < w(T_2) = 2 w(z_0)$ (`(21, 7)` at $p = 3$, `(35, 11)` at $p = 5$)!
- **Honest Structural Diagnosis & Rank-2 Companion (`[Verified on examples]` / `[Open]`):**
  - On `BOSS-4V-ULTIMATE` itself, the **hidden curved 3-fold hypersurface** $F(\mathbf{x}) := x_3 y_2 - x_4 y_1 = 0$ STILL kills it in $0$ blowups (verified directly on `H_4v` at $(2 t^2 + t^{2p+1}, t^2 + t^3 + t^{2p+1}, t, t)$: $v_t = 8p + 4$, exact square!).
  - Meanwhile, mounting **`BOSS-R14-1B`** over **rank-2** $\Gamma_w = \mathbb{Z}^2_{\mathrm{lex}}$ with $w(x_4) = (0, 1) \ll (1, 0) = w(z_0)$ survives 100 consecutive origin blowups (each step subtracting only $(0, 2)$ from $(1, 0)$)!
  - **Bottom Line for Round 15+:** Every non-cancelling tame cover ($z^n = H$, all degrees, all ranks), every $r_{\mathbb{Q}} = 4$ tame cover (unconditionally!), every $\operatorname{ord}_0 = 2$ double-point (all ranks), every $\nu = 0$ quartic (all ranks), and every rank-1 $\nu = 1$ anisotropic quartic cone are **100% CLOSED `#151`-legally**. The ONLY surviving dim-4 tame double-point problem is **non-monomial hidden-hypersurface extraction** (finding an $E_0$-definable 3-fold $F(\mathbf{x}) = 0$ capturing deep multi-variable cancellation in $r_{\mathbb{Q}} \le 3$ when all binomial relations are blocked — the exact existential analogue of Tschirnhaus / embedded maximal-contact hypersurfaces in $\mathbb{A}^4$)!
