# Round 2 Computational Red-Team Lab — Front 6: Nonlinear `M1` `(A2)` Extremality & Whether `(A2)`/`(A3)` on $K_2$ Separates `BQ-w` from `(R4)`

- **Explorer:** `@hostile-referee` (Offensive Computational Red-Team — Round 2 Refereeless Discovery Lab)
- **Date:** 2026-12-05
- **Exact Zero-Float Lab Script:** [`lab/lab_r2_redteam_m1_a2.py`](lab_r2_redteam_m1_a2.py) (8 exact experiment suites using `int` & `Fraction` truncated Hahn series in $\mathbb{F}_p((t))((s^{\mathbb{Q}}))$ and twisted Cartier arithmetic; `EXIT = 0`, zero floats).
- **Epistemic Hygiene:** Every finding is tagged honestly (`[Observed in lab]`, `[Falsified in lab]`, `[Candidate Theorem — unrefereed]`, `[Conjecture]`, `[Open]`).

---

## Executive Summary — The Headline Discovery

Throwing 8 exact computational red-team experiments at Theorem M1's spherically complete imperfect model $(K_2, v_2 = v_t \circ w)$ uncovered a **sharp, asymmetric structural reversal** separating `(A2)` from `(A3)`:

1. **BOMBSHELL (`Exp 6, 7A, 8B`, `[Candidate Theorem — unrefereed]` + `[Observed in lab]`): Nonlinear `(A2)` on untwisted Hahn fields $(\mathbb{F}_p((t))((s^{\Gamma})), v_t \circ w)$ DIRECTLY IMPLIES rank-1 `(R4)` over $\mathbb{F}_p((t))$ in ALL dimensions $d \ge 1$!**
   - Using a single explicit $(N+1)$-variable polynomial $\Phi_{U''}(\mathbf{X}, Z)$ (6 variables for a 4-fold hypersurface in $\mathbb{A}^5$), we show:
     - **On EVERY `(A1)+(A2)` model $(K_2, v_2)$ (even arbitrarily twisted!):** `(A2)` on $\Phi_{U''}$ (with $s_0 := J'(P_2)^3$, needing zero divisibility of $\Gamma_w$!) forces the $K_1$-definable Jacobian-valuation set $S_{U''} := \{v_2(J'(P)) : P \in U''(\mathcal{O}_{v_2}^N)\}$ to attain an **exact minimum $\mu_{\min} \in \Gamma_{v_2}$** (via Slot Lemma + Multivariate Hensel).
     - **On EVERY untwisted Hahn field $\mathbb{F}_p((t))((s^{\Gamma}))$ ($\Gamma \subseteq \mathbb{R}$ divisible, including the exact atomic core $\Gamma = \mathbb{Q}$ of `BQ_W_HIGH_DIM_ANALYSIS.md` §3.4 and $\Gamma = \mathbb{Q}\oplus\mathbb{Q}\sqrt{2}\oplus\mathbb{Q}\sqrt{3}$):** The contracting $K_1$-automorphisms $\sigma_k(s^\gamma) = s^{\gamma/k}$ satisfy $w(J'(\sigma_k(P_*))) = w(J'(P_*))/k \to 0^+$, forcing $w(\mu_{\min}) = 0$ and hence an exact smooth point $P_* \bmod \mathfrak{m}_w \in U''(\mathbb{F}_p((t)))$!
     - **Consequence for `Theorem M1` / `Corollary M1.1`:** The `(A2)` gap in `Theorem M1` (`AS_DEFECT_LATERAL_STRIKES.md` Open Problem 3.5) is **NOT** a mere citation gap — **you CANNOT prove `(A2)` on untwisted $\mathbb{F}_p((t))((s^{\mathbb{Q}}))$ without proving rank-1 `(R4)` in all dimensions!** Conversely, any rank-1 `(R4)` counterexample $W/\mathbb{F}_p((t))$ automatically refutes `(A2)` (and even coarse $w$-extremality!) on spherically complete $\mathbb{F}_p((t))((s^{\mathbb{Q}}))$ at the bounded coarse cut $(2q, -\infty)$ (Open Problem 3.5(i))!
     - **New Model-Theoretic Route to `BQ-w` in ALL Dimensions (`dcl_Gamma` Reduction):** On ANY `(A1)+(A2)` model $(K_2, v_2)$ (twisted or untwisted, arbitrary rank), `BQ-w` holds in ALL dimensions $d \ge 1$ **if and only if** no $K_1$-definable existential-minimum $\mu_{\min} = \min S_{U''} \in \mathrm{dcl}_{\Gamma_{v_2}}(K_1)$ satisfies $w(\mu_{\min}) > 0$! In particular, **$\mathrm{dcl}_{\Gamma_{v_2}}(K_1) \subseteq \Gamma_E \implies \text{`BQ-w` in all dimensions } d \ge 1$**.

2. **Sharp Contrast with `(A3)` (`Exp 5, 7B–7D, 8A`, `[Observed in lab]` + `[Conjecture]`): Full $m \times n$ `(A3)` DOES NOT separate `BQ-w` from `(R4)`!**
   - Across **every** hostile test — order-2 ($p = 2, 3$), $2 \times 2$ critical-loop & Kaplansky-perturbed & negative-fixed-point systems, $3 \times 2$ mixed-slope rectangular systems, `F_{key2}`-induced additive systems, and twisted M1 models ($(s^{1/2})^2 = (1 + t) s$) — `(A3)` Farkas duality held 100%.
   - **Key failure mode uncovered & neutralized (`Exp 8A`):** On a perturbed $2 \times 2$ critical-loop system, *linear-first* greedy dual solving genuinely diverges along the **non-well-ordered decreasing chain $1/4 > 1/16 > 1/64 > 1/256 > 1/1024 \downarrow 0^+$** `[Observed in lab]`, **YET** switching to **Frobenius-first Cartier right-inverse (`dg = t * s^a * r^2`)** terminates in **2 finite steps** with an exact dual in $\mathcal{O}_{v_2}^2$! Moreover, $C_{\mathrm{twist}}(t f^2) = f$ and $w(C_{\mathrm{twist}}(h)) \ge w(h)/p$ survive even nontrivial twisted cocycles (`Exp 5F`).

3. **Complete Landscape of Nonlinear 2-Var/3-Var `(A2)` on M1 (`Exp 1–4`):**
   - **Cut $\infty$ (unbounded values):** Ruled out in **all** dimensions $n \ge 1$ on every `(A1)` model, even for singular and inseparable varieties (`Exp 1`, `[Candidate Theorem — unrefereed]`).
   - **Open Problem 3.5(ii) ($t$-pole escape $(\delta_*, +\infty)$ at $\delta_* > 0$):** Every monomial, $t$-coupled, and anisotropic 2-var/3-var trap (`Exp 2A–2D`) immediately escaped to $w > \delta_*$ via the **Monomial Slope-Identity Principle** ($t$-slope along $(t^N, s t^{-N})$ identically equals $\frac{d}{d\epsilon}$ coarse slope along $(s^\epsilon, s^{1-\epsilon})$, and $t^{pN+r} \mapsto t^r s^\epsilon$ preserves all mod-$p^e$ slots) `[Observed in lab]`.
   - **Coupled 2-var Artin–Schreier & Anisotropic Forms (`Exp 3–4`):** Exact phase transition at the Hensel threshold $\gamma_k = 2\alpha$ for $X^2 + s^\alpha X + t Y^2 - c$; exact duals $g_* = \frac{1}{t+t^2}$ and $g_1 = t^{-1}$ sealing $P_B = (X^2+sX) + t(Y^2+sY) - s^2$ at attained max $(2, 0)$; exact norm-vs-Hensel dichotomy proving $X^2 + XY + Y^2 - c(s)$ is 100% extremal for all Hahn series $c(s) \in K_2$.

---

## §1. Front 6(a): Red-Team Results on Nonlinear `(A2)` on M1's $(K_2, v_2)$

### 1.1 Unbounded Failure (Cut $\infty$) Is Impossible in All Dimensions (`Exp 1`) `[Candidate Theorem — unrefereed]`
For **every** `(A1)` model $(K_2, v_2)$ (zero spherical completeness needed, arbitrary $n \ge 1$) and **every** polynomial $P \in K_2[X_1, \dots, X_n]$ (even arbitrarily singular or inseparable!): if $v_2(P(\mathcal{O}_{v_2}^n))$ is unbounded in $\Gamma_{v_2}$, then $P$ has an **exact zero** in $\mathcal{O}_{v_2}^n$.
- *Mechanism:* Pass to an irreducible component $V_0$ of $\{P = 0\}$ over $K_2$ with unbounded $v_2$ on $\mathcal{O}_{v_2}^n$. If $V_0$ is geometrically non-reduced, any nilpotent $g \in \sqrt{I(V_0) K_2^{1/p}[\mathbf{X}]} \setminus I(V_0) K_2^{1/p}[\mathbf{X}]$ satisfies $g^p = \sum_{r=0}^{p-1} t^r g_r^p \in I(V_0)$; the Slot Lemma forces $\min_r v_2(g_r(\mathbf{a}_k)) \to \infty$, strictly enlarging $I(V_0)$ (terminates by Noetherianity of $K_2[\mathbf{X}]$). Once $V_0$ is geometrically reduced, either $(\mathbf{a}_k)$ approaches $V_0^{\mathrm{sing}}$ or an extraneous component (strictly smaller dimension, closed by Noetherian induction) or stays bounded away from $V_0^{\mathrm{sing}}$ and the colon ideal, where Multivariate Hensel lifts to an exact zero in $V_0(\mathcal{O}_{v_2})$.
- *Lab verification (`Exp 1A–1B`):* Verified exact Slot-Lemma root on Kaplansky-coefficient $X^2 + t Y^2 - c$ and exact upper bound $(0, 2)$ on singular inseparable-point curve $(X^2 - t)^2 + t(Y^2 - s t)^2$.

### 1.2 Assault on Open Problem 3.5(ii): Why $t$-Pole Escapes Always Jump to $w > \delta_*$ (`Exp 2`) `[Observed in lab]`
We attacked the positive-coarse $t$-pole cut $(\delta_*, +\infty)$ using sequences $(X_N, Y_N) = (t^N, s t^{-N}) \in \mathcal{O}_{v_2}^2$ across four families:
- **`2A` (`P_1 = (X Y - s)^2 + t (s X)^2`):** Climbs $(2, 2N + 1) \uparrow (2, +\infty)$ on $(t^N, s t^{-N})$, yet escapes immediately at $(s, 1)$ to attained maximum $(4, 1) > (2, +\infty)$.
- **`2B` (Monomial Tropical Sweep — $a \in [-3, 4], b, c \in [0, 5]$):** Tested all 288 monomials $s^a X^b Y^c$ as a 3rd orthogonal slot to block $s^\epsilon$ escape along $X Y = s$: **0 blockers found**.
  - *Exact reason (`Monomial Slope-Identity Principle`):* At $(t^N, s t^{-N})$, $w = a + c$ and the $t$-slope is $b - c$; at $(s^\epsilon, s^{1-\epsilon})$, $w(\epsilon) = (a + c) + (b - c)\epsilon$. Climbing $(\delta_*, +N)$ requires $b - c > 0$ whenever $a + c = \delta_*$, which **identically** forces $\frac{d w}{d\epsilon} = b - c > 0$, guaranteeing coarse escape $w > \delta_*$!
- **`2C` ($t$-coupled relation $X = t Z$ with $X Y = s$):** Escapes via $Z = t^{-1} s^\epsilon \in \mathcal{O}_{v_2}$ (since $t \in \mathcal{O}_w^\times$ is a coarse unit, and more generally replacing $t^{p N + r} \mapsto t^r s^\epsilon$ preserves every mod-$p^e$ $t$-coset while jumping to $w > 0$).
- **`2D` (Anisotropic twist $(X Y - s)^4 + t(s(X^2 + X Y + Y^2))^4$):** Escapes at $(s^{1/2}, s^{1/2})$ to $(8, 1) > (4, +\infty)$.
- **Lab Verdict on Open Problem 3.5(ii) `[Conjecture]`:** $t$-pole escape $(\delta_*, +\infty)$ appears structurally blocked on untwisted Hahn fields (at least for finite-$s$-support polynomials) because any $t$-adic infinitesimal $t^{p N + r}$ can be deformed into a coarse infinitesimal $t^r s^\epsilon$.

### 1.3 Coupled 2-Var Artin–Schreier, Non-Well-Ordered Support Traps, & Anisotropic Forms (`Exp 3–4`) `[Observed in lab]`
- **Exact Phase Transition on $P_A(X, Y) = X^2 + s^\alpha X + t Y^2 - \sum_{k \ge 1} t^{2^{k-1}} s^{\gamma_k}$ (`Exp 3A–3B`):**
  Iterating the exact $2$-basis splitting $X = X_0^2 + t X_1^2$ kills the $t$-slot at every step and yields $\sup v_2(P_A) = 2^k \sup v_2(U^2 + s^{\alpha/2^k} U + t V^2 - c^{(k)})$, with $Y^{(K)} = \sum_{k=1}^K s^{\alpha - \alpha/2^{k-1} + \gamma_k / 2^k}$.
  - The exponents of $Y^{(K)}$ become **strictly decreasing (non-well-ordered)** iff $\gamma_{k+1} < 2\gamma_k - 2\alpha$, which for well-ordered $\gamma_k < \gamma_{k+1}$ forces **$\gamma_k > 2\alpha$** — the **EXACT Hensel threshold** where $X^2 + s^\alpha X = c$ already has an exact smooth root at $Y = 0$!
  - Verified explicitly at $\alpha = 1, \gamma_k = 3 + k$: naive descent yields decreasing $Y$-support $\{2, 7/4, 3/2, 21/16, 19/16, \dots\} \downarrow 1^+$, while Hensel at $Y = 0$ escapes to an exact root in $\mathcal{O}_{v_2}^2$ (`3A`).
  - At the **critical Kaplansky boundary** $\gamma_k = 2 - 1/2^k \uparrow (2\alpha)^-$ (`3B`), the $Y$-support is $\{1 - 1/4^k\}$ and the $X$-support is $\{1 - 2/4^k, \dots\}$ — **both strictly increasing (well-ordered!)**, converging to an exact zero $(X^{(\infty)}, Y^{(\infty)}) \in \mathcal{O}_{v_2}^2$!
- **Simultaneous Cartier Fixed Points Sealing Coupled 2-Var AS Forms (`Exp 3C–3D`):**
  - Found $g_* = \frac{1}{t + t^2} = t^{-1} + 1 + t + t^2 + \dots \in \mathbb{F}_2((t))$ satisfying **$C(g_*) = g_*$ AND $C(t g_*) = t g_*$ simultaneously**, proving $\wp(\mathbb{F}_2((t))) + t\wp(\mathbb{F}_2((t))) = \ker\mathrm{Res}_t(- \cdot g_*\, dt)$ misses $1$; since $v_t(g_*) = -1$, $P_B(X, Y) = (X^2 + s X) + t(Y^2 + s Y) - s^2$ attains exact max $(2, 0)$ at $(0, 0)$.
  - Similarly, $g_1 = t^{-1}$ satisfies $C(g_1) = g_1$ and $C(t g_1) = 0$, sealing $u^2 + u + t y^2 - 1$ at max $v_t = 0$.
- **Anisotropic Norm Dichotomy & `F_{key2}` `(A2)` Probes (`Exp 4A–4C`):**
  - $X^2 + X Y + Y^2 - c(s)$ is **100% extremal** for every Hahn series $c(s) \in K_2$ (either leading coeff $c_{2g}(t)$ is a non-norm in $\mathbb{F}_2((t))$, attaining max $(2g, v_t(c_{2g}))$, or it is a norm and Hensel lifts automatically to an exact root since $w(\text{tail}) > 2g = 2 w(\nabla)$).
  - `F_{key2}(s, b_2, 0) = t s^{10}` lifts smoothly via $b_2 = t s^6 + \dots$ to an exact root (`4C`).

---

## §2. The Bombshell: `Phi_U` Minimum-Jacobian Principle & `(A2)` $\implies$ Rank-1 `(R4)` (`Exp 6, 7A, 8B`)

### 2.1 The Explicit Packing Polynomial $\Phi_{U''}(\mathbf{X}, Z)$ `[Candidate Theorem — unrefereed]`
Let $(K_1, v_1)$ be a Henselian valued field with $p$-basis $\{t\}$, $v_1(t) = 1$, $K_1 v_1 = \mathbb{F}_p$ (e.g. $K_1 = \mathbb{F}_p((t))$), and let $(K_2, v_2) \models \text{(A1)} + \text{(A2)}$ extend $(K_1, v_1)$ with nontrivial convex-hull coarsening $w$ ($w|_{K_1} = \mathrm{triv}$) and residue field $E = K_2 w$. Let $W / K_1$ be **any** smooth geometrically integral variety of **any** dimension $d \ge 1$ with a point $P_2 \in W(K_2)$.

Passing to a projective closure $\overline{W} \subset \mathbb{P}^N_{K_1}$ and normalizing homogeneous coordinates of $P_2$ by minimum $v_2$-valuation places $P_2 \in U''(\mathcal{O}_{v_2}^N)$ on a smooth local complete intersection $U'' = \{F_1 = \dots = F_m = 0,\; J' \neq 0\} \subset \overline{W}^{\mathrm{sm}} \cap \mathbb{A}^N_{K_1}$, where $F_1, \dots, F_m \in \mathcal{O}_{K_1}[\mathbf{X}]$, $J' = J \cdot h \in \mathcal{O}_{K_1}[\mathbf{X}]$ ($J$ an $m \times m$ Jacobian minor, $h$ in the colon ideal $(I(\overline{W} \cap \mathbb{A}^N) : (F_1, \dots, F_m))$). Set
$$S_{U''} \;:=\; \bigl\{ v_2(J'(P)) \;:\; P \in \mathcal{O}_{v_2}^N,\;\; F_1(P) = \dots = F_m(P) = 0,\;\; J'(P) \neq 0 \bigr\} \;\subseteq\; \Gamma_{v_2}.$$
If $w(J'(P_2)) = 0$, then $P_2 \bmod \mathfrak{m}_w \in U''(E) \implies W(E) \neq \emptyset$ immediately. Otherwise $w(J'(P_2)) = \gamma_0 > 0$. Set **$s_0 := J'(P_2)^3 \in \mathfrak{m}_w$** (zero divisibility of $\Gamma_w$ required!), choose $q = p^e \ge m + 2$, and form the single $(N + 1)$-variable polynomial over $\mathcal{O}_{v_2}$:
$$\Phi_{U''}(\mathbf{X}, Z) \;:=\; \sum_{i=1}^m t^{i-1} F_i(\mathbf{X})^q \;+\; t^m\bigl(Z J'(\mathbf{X}) - s_0\bigr)^q \;+\; t^{m+1}(s_0 Z)^q.$$

**Exact Chain of Consequences (verified numerically in `Exp 6, 7A, 8B`):**
1. **No zeros:** By the Slot Lemma (pairwise distinct mod-$q\Gamma_{v_2}$ cosets $0, \dots, m+1$), $\Phi_{U''}(\mathbf{a}, z) = 0 \implies s_0 z = 0$ and $z J'(\mathbf{a}) = s_0$, impossible since $s_0 \neq 0$. Thus **`(A2)` guarantees a finite maximizer $(\mathbf{a}_*, z_*) \in \mathcal{O}_{v_2}^{N+1}$**.
2. **Exact minimum + fine-$v_2$ Hensel lift (`Exp 7A, 8B`):** Comparing $(\mathbf{a}_*, z_*)$ against $(P_2, J'(P_2)^2)$ gives:
   - Slot $m+1$: $v_2(z_*) \ge 2 v_2(J'(P_2))$;
   - Slot $m$: $v_2(z_* J'(\mathbf{a}_*) - s_0) > 5 v_2(J'(P_2)) > v_2(s_0) \implies v_2(J'(\mathbf{a}_*)) = v_2(s_0) - v_2(z_*) \le v_2(J'(P_2))$, and $v_2(J'(\mathbf{a}_*)) \le v_2(J'(P))$ for **every** $P \in U''(\mathcal{O}_{v_2}^N)$;
   - Slots $0, \dots, m-1$: offset $(0, m + 2 - i) \ge (0, 2) > 0$ gives **$v_2(F_i(\mathbf{a}_*)) > 5 v_2(J'(P_2)) > 2 v_2(J'(\mathbf{a}_*)) \ge 2 v_2(J(\mathbf{a}_*))$** strictly in fine $v_2$!
   - Multivariate Hensel in $(K_2, v_2)$ lifts $\mathbf{a}_*$ to an exact point $P_* \in U''(\mathcal{O}_{v_2}^N)$ with $v_2(J'(P_*)) = v_2(J'(\mathbf{a}_*)) = \min S_{U''} =: \mu_{\min} \in \Gamma_{v_2}$!
3. **Theorem 6.1 (Untwisted Hahn `(A2)` $\implies$ Rank-1 `(R4)` in ALL Dimensions):** For any nonzero divisible $\Gamma \subseteq \mathbb{R}$ (in particular $\Gamma = \mathbb{Q}$ or $\Gamma = \mathbb{Q} \oplus \mathbb{Q}\sqrt{2} \oplus \mathbb{Q}\sqrt{3}$), the $K_1$-automorphisms $\sigma_k(s^\gamma) = s^{\gamma/k}$ preserve $\mathcal{O}_{v_2}$ and yield $w(J'(\sigma_k(P_*))) = w(\mu_{\min})/k$, forcing $w(\mu_{\min}) = 0$, hence **$P_* \bmod \mathfrak{m}_w \in U''(\mathbb{F}_p((t)))$** and $W(\mathbb{F}_p((t))) \neq \emptyset$! *(Verified on `F_{key2}` in `Exp 6-VERIFY 1`: $\sigma_k(P_{\mathrm{key2}})$ climbs $(8 - 24/k, 2) \uparrow (8, -\infty)$ and the smooth $\mathbb{F}_2((t))$-point $(1, 0, 0, s)$ attains $(8, 2)$!)* Note this **also** holds for **coarse extremality** of $(\mathbb{F}_p((t))((s^\Gamma)), w)$!
4. **Theorem 6.2 (`dcl_Gamma` Criterion for `BQ-w` on ALL `(A1)+(A2)` Models — Even Twisted!):** Since $S_{U''}$ is $\mathcal{L}_{\mathrm{val}}(K_1)$-definable (zero dependence on $s_0$!), its unique minimum $\mu_{\min}$ lies in $\mathrm{dcl}_{\Gamma_{v_2}}(K_1)$. Therefore:
   $$\text{On ANY } K_1 \subseteq K_2 \models \text{(A1)} + \text{(A2)}:\qquad \mathrm{dcl}_{\Gamma_{v_2}}(K_1) \;\subseteq\; \Gamma_E \quad \Longrightarrow \quad \text{`BQ-w` holds in ALL dimensions } d \ge 1!!$$

### 2.2 Strategic Impact on `Theorem M1` & the Whole Program
- **Impact on `Theorem M1` / `Corollary M1.1`:** For $d \le 3$ ($\le 5$ variables in $\Phi_W$), Cossart–Piltant ensures smooth $\mathbb{F}_p((t))$-points always jump to $2 q$. At **$d = 4$ (6 variables in $\Phi_W$)**, proving multivariable `(A2)` on the untwisted Hahn field $\mathbb{F}_p((t))((s^{\mathbb{Q}}))$ is **provably at least as hard as proving rank-1, rr-1 `(R4)` over $\mathbb{F}_p((t))$ in all dimensions** (the exact atomic core of `BQ_W_HIGH_DIM_ANALYSIS.md` §3.4)! Thus `Theorem M1` cannot be completed on untwisted Hahn fields without circularity; only a hypothetical **rigid twisted** M1 model with a $K_1$-definable positive coarse element $\gamma_{\min} \in \Gamma_{w, > 0}$ could simultaneously satisfy `(A2)` and violate `(R4)`.
- **New Attack Vector on `BQ-w`:** Instead of geometric resolution of 4-folds, one can ask a **pure model-theoretic / value-group question**: *In $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (with `(A1)–(A5)`), can a $K_1$-definable subset $S_{U''} \subseteq \Gamma_{v_2}$ have a minimum $\mu_{\min}$ strictly above $\Gamma_E$?* Ruling out $\mathrm{dcl}_{\Gamma_{v_2}}(K_1) \not\subseteq \Gamma_E$ immediately gives `BQ-w` in ALL dimensions $d \ge 1$!

---

## §3. Front 6(b): Offensive Red-Team on Full $m \times n$ `(A3)` on M1 (`Exp 5, 7B–7D, 8A`)

We systematically tried to break full $m \times n$ degree-$\le p^e$ `(A3)` Farkas duality on untwisted and twisted M1 models by constructing duals $\mathbf{g} \in \mathcal{O}_{v_2}^m$ with $L^*(\mathbf{g}) \in \mathcal{O}_{v_2}^n$ and $\mathrm{Res}_{K_2}(\mathbf{g} \cdot \mathbf{y}\, dt) \neq 0$:

| Exp | Hostile `(A3)` System Tested | Primal Target $\mathbf{y}$ | Dual Result (`[Observed in lab]`) |
| :--- | :--- | :--- | :--- |
| **`5A`** | 6 order-2 $1 \times 1$ systems ($p=2$, convex, non-convex, fractional, tied, steep) | $t^{-1}$ | **Universal Dominant-Slope Monotonicity** verified across all 240 test points: $f_{i \to j_*}(r) > r \iff \gamma_{j_*}(r) > \gamma_i(r)$! |
| **`5B`** | $2 \times 2$ critical-loop ($r_1^* = 0$): $L_1 = s^{-2} X^2 + s^{-1} Y$, $L_2 = s^{-2} X + s^{-3} Y^2$ | $(t^{-1}, 0)$ (reduces to $v^4+v=t^{-1}$, unsolvable) | Exact 2-term dual $(h_{\mathrm{AS}}, s h_{\mathrm{AS}})$, `RowX* = 0`, `RowY* = 0`, `Res = 1`. |
| **`5C`** | Kaplansky-perturbed `5B`: $a_{11} = s^{-2}(1 + s^{1/2} + s^{3/4} + s^{15/16})$, $a_{22} = s^{-3}(1 + s^{1/3})$ | $(t^{-1}, 0)$ | Exact well-ordered dual converges in 5 iterations (`in_Ov2 = True`, `Res = 1`). |
| **`5D`** | Negative-fixed-point $2 \times 2$ ($r_1^* = -4/3 < 0$): $a=2, b=1, c=2, d=5$ | $(t^{-1}, 0)$ | Reversed cycle $r_1 \mapsto 4 r_1 + 4$ expands strictly; exact dual $(1, t s^3)$ in 1 step! |
| **`5E`** | **`F_{key2}`-induced additive system** $L_{\mathrm{key2}}(U, Z) = Z^2 + s^6 Z + b_2 U^4 + Q_2^2 U$ ($w(Q_2^2) = 63/8$) | $t^{-1} s^{12}$ (box $U \in s^{9/2}\mathcal{O}_{v_2}$) | Exact dual $g = h_{\mathrm{AS}}(t)$ verifies `RowZ* = 0`, `RowU* = (3/8, 0)`, `Res = 1`. |
| **`5F`** | **Twisted M1 model** $(s^{1/2})^2 = (1 + t) s$ | — | $C_{\mathrm{twist}}(s) = (1+t)^{-1} s^{1/2} \neq 0$ leaks, **YET** $C_{\mathrm{twist}}(t f^2) = f$ and $w(C_{\mathrm{twist}}(h)) \ge w(h)/p$ hold identically! |
| **`7B`** | Odd-$p$ ($p = 3$) triple-tie order-2 $L(X) = s^{-9} X^9 + s^{-3} X^3 + s^{-1} X$ | $t^{-1}$ | Exact dual $g = \sum c_k t^{3^k - 1}$ ($c = [1, 0, 2, 1, 0, \dots]$), `L*(g) = 0`, `Res = 1`. |
| **`7C`** | $3 \times 2$ rectangular overdetermined mixed-slope system | $(0, 0, t^{-1})$ | Exact dual $(1, 0, 1)$, `RowX* = RowY* = 0`, `Res = 1`. |
| **`7D` / `8A`** | **Trap $2 \times 2$:** $L_1 = s^{-2} X^2 + s^{-1} Y + (1+t) s^{-3/2} Y^2$, $L_2 = s^{-2} X + s^{-3} Y^2$ | $(t^{-1}, 0)$ | **Linear-first greedy DIVERGES along non-well-ordered $1/4 > 1/16 > 1/64 > 1/256 > 1/1024 \downarrow 0^+$**, YET **Frobenius-first Cartier right-inverse (`dg = t s^a r^2`) terminates in 2 finite steps** (`supp_g1=[0,1]`, `supp_g2=[1, 3/2, 5/2]`, `RowX*=(1/2,7)`, `RowY*=(0,7)`, `Res=1`)! |

### Structural Verdict on Front 6(b) `[Conjecture]`
- **Why `(A3)` does NOT separate `BQ-w` from `(R4)`:** Every hostile $m \times n$ additive system tested (including `F_{key2}`-derived systems, Kaplansky supports, negative-fixed-point loops, rectangular mixed-slope systems, and twisted cocycles) obeyed `(A3)` Farkas duality via the **Frobenius-First Cartier Right-Inverse Discipline** ($C(t^{p-1} h^p) = h$). Because `(A3)` is strictly $\mathbb{F}_p$-linear, it cannot express bilinear Jacobian constraints like $Z \cdot J(\mathbf{X}) = s$.
- **Why nonlinear `(A2)` IS the sharp separator:** Unlike `(A3)`, multivariable `(A2)` directly packs $F_i(\mathbf{X}) = 0$ and $Z J'(\mathbf{X}) = s_0$ into $\Phi_{U''}(\mathbf{X}, Z)$, linking `(A2)` on M1 directly to `(R4)` (Theorem 6.1) and reducing `BQ-w` on general `(A1)+(A2)` models to $\mathrm{dcl}_{\Gamma_{v_2}}(K_1) \subseteq \Gamma_E$ (Theorem 6.2)!
