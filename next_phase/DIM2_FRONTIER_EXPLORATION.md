# Dimension-2 Frontier Exploration: Anatomy of the $d = 1 \to d = 2$ Wall

*Status: exploratory analysis, 2026-12-08. Maps the exact geometric structure of the single remaining hard wall on both Route B (imperfect-base fibration) and Route A (Pillar 1: $\mathcal{H}_2^{\mathrm{plain,cof}}$).*

> [!WARNING]
> **Self-audit status (2026-12-08, see [`SELF_AUDIT_2026-12-08.md`](SELF_AUDIT_2026-12-08.md)).**
> - **Regions 1–2 are "solved" only conditionally on `T3`.** `T3` is the campaign's curve-transfer theorem $\mathcal{H}_1^{\mathrm{plain,cof}}$; it is pending audit and uses (A5).
> - **Region 3:** the derivation $\gamma_* \notin \mathbb{Q}\Gamma_{K_1}$ is proved, using residue field $\mathbb{F}_p$ and G5 purity. Closing Region 3 is open; see `REGION3_REGION4_ANALYSIS.md` and `PU1_AND_ROUTE_C.md`.
> - **Region 4:** the "good-reduction escape" (step 3), and hence the "ONLY when bad reduction" conclusion (step 4), is a **sketch**.
> - **Bertini:** smoothness of the generic fibre of a generic pencil needs no Veronese. The Veronese is only relevant for Lefschetz-type control of the singular fibres.

---

## 1. Why the $d = 1 \to d = 2$ Wall Splits Sharply Between Route B and Route A

Reading `paper-revised.tex` §6 (line 844) alongside our NB-1a disproof (`NB1_FIBRATION.md`) reveals a critical structural difference between the two routes:

1. **On Route B (`paper-revised.tex`):**
   - Line 844 does **not** use NB-1a. Instead, it passes from $K'_B$ to $K_B'^{1/p^e}$ to eliminate both Tate genus change and inseparable boundary points, relying on $K_B'^{1/p^e} \subseteq K_2$ (perfectness).
   - Over $\mathbb{F}_p((t))$, $K_2^{1/p^e} = K_2(t^{1/p^e})$, so $K_B'^{1/p^e} \subseteq K_2(t^{1/p^e})$ **still holds**! Thus the smooth projective curve $C_\eta$ and its stable model $\mathcal{C}$ still exist over $K_2(t^{1/p^e})$.
   - **The exact failure:** transferring $p_A$ to $p_K$ and picking $w_1 \in C_{p_K}(K_1(t^{1/p^e}))$ produces a point in $W(K_1(t^{1/p^e}))$, not $W(K_1)$. Enforcing $z_k(w_1) \in K_1$ (equivalently $z_k \in K_1^{p^e}$ after applying $F^e$) just reconstructs the original variety $W$.
   - Moreover, Route B must simultaneously avoid the boundary $S$ (which can be inseparable, as in our NB-1a counterexample) **and** satisfy $g_j(w_1) \notin \wp(L)$.

2. **On Route A (Pillar 1: $\mathcal{H}_D^{\mathrm{plain,cof}}$ + Pillar 2 + L10 + L12):**
   - There are **no** Artin–Schreier conditions $g_j(w) \notin \wp(L)$, and because $K_1$ is **large**, there is **no boundary-avoidance problem**: any smooth $K_1$-point on any birational model $\bar{Y}$ of $Y$ immediately gives $Y(K_1) \neq \emptyset$.
   - Furthermore, on any **regular** proper birational model $\bar{Y}/K_1$ (which exists assuming F-finite resolution, Pillar 2), every $K_1$-rational point is automatically smooth (since $\kappa(P) = K_1$ is separable over $K_1$).
   - **Remaining geometric caveat:** A regular projective model $\bar{Y}/K_1$ over an imperfect field need not be *smooth* over $K_1$ (e.g. $S = \{w^2 = x^p + t y^p + t^2 z^p\} \subset \mathbb{P}^3_{K_1}$ for $p \ge 3$ is regular everywhere over $K_1$, yet non-smooth along $C_{\mathrm{ns}} = \{w = 0, x^p + t y^p + t^2 z^p = 0\}$).

---

## 2. Exact Four-Region Decomposition of Pillar 1 at $D = 2$

Suppose $\bar{Y}/K_1$ is a **smooth** projective surface over a nonstandard model $K_1 \models T_{\mathrm{imp}}$, and $K_1 \subseteq K_2$ is a **cofinal** extension of models with $y_2 \in \bar{Y}(K_2)$.

After a $2$-Veronese (for $p \ge 3$) or $3$-Veronese (for $p = 2$) embedding, the dual variety $\bar{Y}^\vee$ is proper, so a general Bertini pencil $\tilde{\pi} : \widetilde{Y} \to \mathbb{P}^1_{K_1}$ (obtained by blowing up the smooth finite étale base locus) has **smooth projective generic fibre** $C_\eta / K_1(u)$ (**zero Tate genus change**!).

Let $p_A := \tilde{\pi}(y_2) \in \mathbb{P}^1(K_2)$ (assuming $p_A$ is not in the finite discriminant locus $\Delta \subset \mathbb{P}^1_{K_1}$; if it is, $p_A \in K_1$ by G5 and we are in $D = 1$). Because $\tilde{\pi}$ is smooth at $y_2$, the Implicit Function Theorem gives a radius $\gamma_2 \in \Gamma_{K_2}$ such that **every** $p \in \mathbb{P}^1(K_2)$ with $v(p - p_A) > \gamma_2$ has $C_p(K_2) \neq \emptyset$.

Define the approximation set $S(p_A) := \{v(p_A - c) : c \in K_1\} \subseteq \Gamma_{K_2}$. There are **four exhaustive regions**:

### Region 1: $K_1$ is dense in $K_1(p_A)$ ($S(p_A)$ is cofinal in $\Gamma_{K_1}$, hence in $\Gamma_{K_2}$) — **SOLVED (2 lines)**
Since $K_1 \subseteq K_2$ is cofinal, there exists $c \in K_1$ with $v(p_A - c) > \gamma_2$. Then $C_c$ is a smooth projective curve **over $K_1$** with $C_c(K_2) \neq \emptyset$. By `T3` (1-dimensional curve transfer, $\mathcal{H}_1^{\mathrm{plain,cof}}$), $C_c(K_1) \neq \emptyset$, hence $\widetilde{Y}(K_1) \neq \emptyset$.

### Region 2: $S(p_A)$ has no maximum, breadth $\Delta_0 \subsetneq \Gamma_{K_1}$, AND $\gamma_2 \in \widetilde{\Delta}_0 := \operatorname{conv}_{\Gamma_{K_2}}(\Delta_0)$ — **SOLVED (2 lines)**
Since $\Delta_0$ is cofinal in $\widetilde{\Delta}_0$, there exists $\delta \in \Delta_0$ with $\delta > \gamma_2$, hence $c \in K_1$ with $v(p_A - c) > \delta > \gamma_2$. Again $C_c(K_2) \neq \emptyset \xrightarrow{\text{T3}} C_c(K_1) \neq \emptyset$.

### Region 3: $S(p_A)$ has a maximum $\gamma_* = v(p_A - c_0) \le \gamma_2$ (value-group jump)
By the same argument as `DS-1` Theorem 2.1 (residue field $\mathbb{F}_p$), $\gamma_* \notin \Gamma_{K_1}$, and by G5 (purity of $\Gamma_{K_1}$ in $\Gamma_{K_2}$), $\gamma_* \notin \mathbb{Q}\Gamma_{K_1}$. Thus $K_1(p_A)/K_1$ is a purely transcendental **value-group-only** extension ($\Gamma_{K_1(p_A)} = \Gamma_{K_1} \oplus \mathbb{Z}\gamma_*$).
- By **RS-1**, any open interval $(\alpha, \beta) \subset \mathbb{Q}\Gamma_{K_1}$ containing $\gamma_*$ has nonstandard length ($\beta - \alpha > n$ for all standard $n$), so it contains $K_1$-radii $\gamma_1 \in \Gamma_{K_1} \cap (\alpha, \beta)$ in **every** standard congruence class mod $m$.
- **Open sub-question for Region 3:** Does $C_p(K_2) \neq \emptyset$ at $p_A = c_0 + u$ ($v(u) = \gamma_* \notin \mathbb{Q}\Gamma_{K_1}$) propagate to a $K_1$-point $p_K = c_0 + \pi_{\gamma_1}$ for some $\gamma_1 \in \Gamma_{K_1} \cap (\alpha, \beta)$ (matching congruence classes and any auxiliary $\lambda$-ratios of $u$)?

### Region 4: $S(p_A)$ has no maximum, breadth $\Delta_0 \subsetneq \Gamma_{K_1}$, AND $\gamma_2 > \widetilde{\Delta}_0$ — **THE IRREDUCIBLE CORE**
Here $K_1$ is a nonstandard model ($\operatorname{rk}(\Gamma_{K_1}) \ge 2$), $p_A$ is an immediate transcendental pseudo-limit of non-cofinal breadth $\Delta_0 \subsetneq \Gamma_{K_1}$, and the smoothness radius $\gamma_2$ of $\tilde{\pi}$ at $y_2$ lies **strictly above** $\widetilde{\Delta}_0$.

Coarsen $v_2$ by $\widetilde{\Delta}_0$ to obtain a valuation $w_0$ (value group $\Gamma_{K_2}/\widetilde{\Delta}_0$, nontrivial on $K_1$ with divisible value group $\Gamma_{K_1}/\Delta_0$, and residue fields $F_0 = k_{w_0}(K_1) \subseteq E_0 = k_{w_0}(K_2)$ both modeling `(A1)–(A4)` by F4, with $\Delta_0$ cofinal in $\widetilde{\Delta}_0$). Then:
1. $\bar{p}_A \in E_0$ lies in the **topological closure** of $F_0$ in $E_0$ (Region 1 for $F_0 \subseteq E_0$!).
2. Because $\gamma_2 > \widetilde{\Delta}_0$, $y_2$ specializes mod $\mathfrak{m}_{w_0}$ to a **critical point** of the coarsened projection $\tilde{\pi}_{w_0}$.
3. **Good-reduction escape:** If $\widetilde{Y}$ has a **smooth** $\mathcal{O}_{w_0}(K_1)$-model, then $\bar{y}_2$ is still a smooth point of the surface $\widetilde{Y}_{w_0}$, so switching to a complementary coordinate projection (transverse to the vertical tangent at $\bar{y}_2$) drops the smoothness radius into $\widetilde{\Delta}_0$, putting $y_2$ back into **Region 2** (immediately solved)!
4. **Therefore, Region 4 occurs ONLY when $\widetilde{Y}$ has *bad reduction* over the coarsening valuation ring $\mathcal{O}_{w_0}(K_1)$ (divisible value group $\Gamma_{K_1}/\Delta_0$, residue field $F_0 \models \text{(A1)–(A4)}$), AND $y_2$ specializes to a singular point of the special fibre $\widetilde{Y}_{w_0}$!**

---

## 3. Concrete Next Experiments to Probe Regions 3 & 4

1. **Test Region 3 (value-group jump):** Take a smooth projective curve family $C_u \to \mathbb{P}^1_{K_1}$ over $K_1$ (including wild Artin–Schreier families with $p_A = c_0 + u$, $v(u) = \gamma_* \notin \mathbb{Q}\Gamma_{K_1}$) and test whether the stable model + DS-1 + RS-1 already transfers $C_{p_A}(K_2) \neq \emptyset \implies C_{p_K}(K_1) \neq \emptyset$. If yes, **all of Region 3 collapses to `T3` + `RS-1` + `DS-1`**!
2. **Test Region 4 (bad reduction over divisible-value-group coarsening $\mathcal{O}_{w_0}(K_1)$):** Because $\Gamma_{K_1}/\Delta_0$ is **divisible** (unlike $\Gamma_{K_1}$ itself, which is a $\mathbb{Z}$-group!), $\mathcal{O}_{w_0}(K_1)$ has **no minimal positive element** — its value group is a $\mathbb{Q}$-vector space! Check whether known **alteration / semistable reduction** results over rank-1/divisible valuation rings (e.g. Temkin / de Jong / the Dec 2026 Lean semistable reduction preprint `res-semistable-reduction-2026-12-08.pdf`!) apply to the coarsening ring $\mathcal{O}_{w_0}(K_1)$, or whether the char-$p$ defect of $K_1(p_A)^h(y_2) / K_1(p_A)^h$ blocks semistable reduction without inseparable base change.
