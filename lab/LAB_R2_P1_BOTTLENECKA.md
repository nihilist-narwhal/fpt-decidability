# Round 2 Lab Report — Front 4 (`p1-varprec-repair`): Probing Bottleneck A (Smooth 2-Folds at Nonstandard Jacobian Depth & the `(R4)` $\implies$ `(A5)_D` Bridge)

**Companion Exact Script (zero floats):** [`lab_r2_p1_bottleneckA.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r2_p1_bottleneckA.py)  
**Execution Status:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r2_p1_bottleneckA.py` $\implies$ `EXIT=0`, `FLOAT_COUNT=0`, `LAB_R2_P1_BOTTLENECKA_PASS suite1=224 witnesses=18 suite3_crit=262 suite4_dvr=111150 ZERO_FLOATS=TRUE`.  
**Epistemic Tags (Round 2 Lab Standard):** `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, `[Open]`.

---

## Executive Summary & Sharp Verdicts on Hypotheses (a) and (b)

We built an exact zero-float rank-2 / rank-3 $\mathbb{Z}$-group ($\Gamma = \mathbb{Q}\omega_3 \oplus \mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Q}\omega_0 \oplus \mathbb{Z}$) Hahn-series and multivariate polynomial engine over $\mathbb{F}_p$, stress-testing **18 nasty smooth 2-fold witnesses** (`W1`–`W17`, $p = 2, 3$) that break `T19-StandardJac-Slice` (`18/18` fail `W`-slicing, `17/18` fail all 3 coordinate projections), plus exhaustive finite-ring $\mathbb{F}_p[t]/(t^N)$ suites.

### Headline Verdict on Hypothesis (a) (Can `UKP_2` + Curve `(A5)` + Blowups / `F1` Rescue Nonstandard Jacobian Depth?)
- **Naive guard-depth separation `[Falsified in lab]`:** Fine rational valuation guards $v(f_i) \ge 0$ (`AUDIT-8E`) are **100% equivalent** to unguarded smooth $D$-fold transfer $\mathcal{H}_D^{\mathrm{plain}}$ via the finite étale cover $T_i^\ell = 1 + t f_i^\ell$ ($\ell = 3$ for $p = 2$, $\ell = 2$ for $p \ge 3$; Suite 1: `224/224` exact checks). Guard depth $\beta_j$ is not a separate obstruction from Jacobian depth $\alpha$.
- **Naive `(A2)` packing from $\mathrm{UKP}_{D+1}$ `[Falsified in lab]`:** On smooth 2-fold `W4` $= \{W^2 + X_1 W + X_2^3 + t X_1^4 = 0, \partial_W P = X_1 \neq 0\}$, naive $\mathrm{UKP}_3$ on $v(P) \ge 2M_0+1$ is poisoned by the singular locus (`24/96` solutions at $M_0 = 1$, `192/1664` at $M_0 = 2$, including $(0,0,0)$). Blocking $\partial_W P = 0$ via $U \cdot \partial_W P = \pi_{M_0}$ (or `#33`'s Minimum-Jacobian packing $\Phi_{U''}(\mathbf{X}, Z)$) forces **$D + 2 = 4$ variables ($\mathrm{UKP}_4$)**, confirming the **+1 variable circularity** (`T19` needs $\mathcal{H}_2 \to \mathrm{UKP}_3$, while naive packing needs $\mathrm{UKP}_4 \to \mathcal{H}_2$).
- **Three Unexpected Superweapons Rescue Massive Swaths of Bottleneck A (`[Observed in lab]` / `[Conjecture]`):**
  1. **Tier 1C (`F1` Fine Initial-Form Residue Jacobian, using ONLY `(A1)`!)** crushes `5/17` all-projection-failing witnesses (`W4, W5, W8, W11`, plus `W14a` after 1 base translation $X_2 = \pi_{\omega_2/2} + \Delta_2$!) — AND on the `THREE_TRANSFER_ROUTES` §1 nonadditive anisotropic norm `W12`, **3rd-order polynomial shear $k = 3$ exposes linear $t R_3 Y_1^4$ in $t H U$, making `F1` rescue `W12` too!** For any Artin–Schreier 2-fold $W^p - a W = b$, `F1` automatically fires via $\partial_{Z_W} f = -a_{\mathrm{lead}} \neq 0$ unless $a W$ is strictly buried under deeper cancelling monomials of $b$ or $W^p$.
  2. **NEW Tier 3B (Auxiliary Frobenius-Root Lift + Multivariate `F1`, using ONLY `(A1)`!)** cracks even the degree-$p^2 = 4$ pure-square-face witness `W15` ($W^4 + X_1^2 W^2 + \pi_{3\omega_2} W + X_2^4 + \pi_{4\omega_2} + \dots = 0$, EMPTY on the entire critical polydisc, failing Tiers `1A, 1B, F1, F1tr, 2, 3A, 4`!) by introducing $Z' = W^2 + X_1 W + X_2^2$ and lifting to a 2-equation system in $\mathbb{A}^4$ with **full-rank $2 \times 4$ initial-form Jacobian** ($\mathrm{rk} = 2$), explicitly producing a smooth $K_1$-point via multivariate Hensel!
  3. **NEW Tier 4 (Critical-Band Artin–Schreier $\iff \mathrm{UKP}_2$ Equivalence, Suite 3A, `262/262` exact checks across $p = 2, 3, 5$):** For **every** constant-$a$ Artin–Schreier 2-fold $W^p - \pi_\alpha W = b(X_1, X_2)$ ($\alpha = (p-1)\beta + r$, $M_{\mathrm{crit}} = \lfloor \frac{p\alpha}{p-1}\rfloor + 1$), a witness in the critical band ($v(w_2) \ge \beta$ for $r = 0$, $v(w_2) > \beta$ for $r > 0$) — OR any witness with high `F2` mixed remainder $v(S) \ge M_{\mathrm{crit}}$ — reduces in **1 line to $\mathrm{UKP}_2$ ($v(b(X_1, X_2)) \ge M_{\mathrm{crit}}$)** (closing `W7, W8, W12, W13, W16` unconditionally once Front 5 finishes $\mathrm{UKP}_2$!).
- **The Exact Residual Wall (`[Observed in lab]` / `[Open]`):** What genuinely resists curve-only `(A5)` + `UKP_2` + fixed-depth `F1`/Aux-Frob is the **exact same $\Theta(\log_p \alpha)$ wild Artin–Schreier / low-mixed-remainder barrier found independently by Front 3 (`#29`)**:
  - Below-critical ($v(w_2) < \alpha/(p-1)$) non-square/non-peelable singular initial forms (`W17`: irreducible $\Phi_5(X_1, X_2) = X_1^4 + X_1^3 X_2 + X_1^2 X_2^2 + X_1 X_2^3 + X_2^4$, breaking `7/8` rescue tiers, witness given by the exact telescoping infinite Artin–Schreier series $w_2 = \sum_{j=1}^\infty \pi_{\omega_2}^{1 - 2^{1-j}} b^{1/2^j} \in K_2$), where each Artin–Schreier peel contracts the valuation gap $\frac{p}{p-1}\alpha - s$ by only $1/p$, requiring **$\Theta(\log_p \alpha)$ steps** (unbounded for nonstandard $\alpha = \omega_2$; Suite 3B: `alpha = 4..1024 -> 3..11` at $p = 2$, `2..7` at $p = 3$);
  - Coupled with **non-base variable $a(X_1, X_2)$** (`W14a`, `W14b`) and **rank-2 Archimedean gaps** ($v(u) = \omega_1 \ll \omega_2$, where no finite-order polynomial shear $k \in \mathbb{N}$ can push $t H^2$ past $\pi_{\omega_2} W$).

### Headline Verdict on Hypothesis (b) (Does `(R4)` Imply Fine-Valuation $\mathcal{H}_D$ / `(A5)_D`?)
- **Sharp Two-Part Answer (`[Observed in lab]` + `[Conjecture]`):**
  1. **Non-Cofinal Half — YES (and repairs `F4` line 147!):** Combining Guard Elimination ($C_{\mathrm{guard}} \to Z^\circ$) + `F4` ($E = K_2 w \models \text{(A1)–(A4)}$, $K_1 \hookrightarrow E$ cofinal) + `(R4)` (= `BQ-w` in dim $D$, **already unconditionally proved for $D \le 3$** via Cossart–Piltant proper regular models + largeness of $E$) transfers **all** non-cofinal fine guards $v(A/B) \ge 0$ AND nonvanishing $d \neq 0$ even when $w(d) > 0, w(B) > 0$ (Suite 4A). Thus:
     $$\text{`(R4)` in dim } D \;\Longrightarrow\; \bigl(\mathcal{H}_D^{\mathrm{guarded, general}} \;\Longleftrightarrow\; \mathcal{H}_D^{\mathrm{plain, cofinal}}\bigr).$$
  2. **Cofinal Half — HARD NO (`[Falsified in lab]` that `(R4)` implies `(A5)_D` or $\mathcal{H}_D^{\mathrm{cof}}$):** On **every** cofinal rank-$\ge 2$ embedding $K_1 \hookrightarrow E$, the convex hull $\Delta = \mathrm{conv}_{\Gamma_E}(\Gamma_{K_1}) = \Gamma_E$, so the only coarsening $w$ trivial on $K_1$ is the **trivial valuation $w \equiv 0$** ($E w = E$), rendering `(R4)` **100% vacuous** (Suite 4B). Decisive calibration at $D = 1$: `(R4)` holds unconditionally for curves under `(A1)` alone (smooth projective completion), yet `(A1)–(A4)` alone still fails to yield `T3` ($\mathcal{H}_1^{\mathrm{cof}}$) without `(A5)`!
  3. **Why DVR Cossart–Piltant Works Over Rank-1 $\mathbb{F}_p((t))$ Yet Stalls for First-Order `(A5)_2` in Rank $\ge 2$ (Suite 4C):** Over a rank-1 DVR $\mathcal{O}_{K_0}$, $v_E(t) = 1$ is the minimal positive element of ANY $\mathbb{Z}$-group $\Gamma_E$, so $1 = \sum_{i=1}^r m_i v_E(u_i)$ forces $r = 1, m_1 = 1, v_E(u_1) = 1$ (`111,150/111,150` tuples checked) $\implies$ the regular model is smooth at $s_0$ and lifts immediately to $W(K_0)$ by Hensel. Over rank-$\ge 2$ $\mathcal{O}_{K_1}$, a parameter $a = \pi_{\omega_2}$ is nonstandard, so $a = \prod u_i^{m_i}$ admits singular ($m_i \ge 2$) non-base solutions (e.g. $u_1^2 u_2^2 = \pi_{\omega_2}$ with $v(u_1) = \frac{1}{4}\omega_2 + \omega_1$), and DVR blowup trees grow as $\Theta(\alpha)$ (or $\Theta(\log_p \alpha)$ even after parameterized scalings in the below-critical wild AS regime, Suite 3B), obstructing direct transfer of Cossart–Piltant into a bounded-complexity first-order r.e. scheme `(A5)_2`.

---

## 1. Suite 1 — Exact Guard Elimination & the $\mathrm{UKP}_{D+1}$ Singular Trap

### 1.1 Guard Elimination (`[Observed in lab]` / `[Conjecture — direct proof sketch]`)
Fix any prime $p \ge 2$ and $\ell \ge 2$ with $p \nmid \ell$ ($\ell = 3$ for $p = 2$, $\ell = 2$ for $p \ge 3$). Over any $K \models \text{(A1)}$:
$$v(f) \ge 0 \;\Longleftrightarrow\; \exists T \in K : T^\ell = 1 + t f^\ell \qquad \text{(and } v(g) > 0 \iff v(g/t) \ge 0\text{)}.$$
- **Forward:** $v(f) \ge 0 \implies 1 + t f^\ell \in 1 + \mathfrak{m}_K \implies$ unique Hensel root $T \in 1 + \mathfrak{m}_K$.
- **Backward:** $v(f) < 0 \implies v(t f^\ell) = 1 + \ell v(f) \le 1 - \ell < 0$ lies in coset $1 \pmod{\ell}$, impossible in $\ell\Gamma$.
- **Geometric effect:** Replacing rational guards $v(A_j/B_j) \ge 0$ on $Z$ by the smooth finite étale cover $Z_{\mathrm{guard}} = \{B_j^\ell T_j^\ell = B_j^\ell + t A_j^\ell\} \to Z^\circ$ and taking the unique connected component $C_{\mathrm{guard}} \ni (p_2, \mathbf{T}_2)$ (`Lemma T19-ConnComp`) eliminates **all** guards without raising dimension $D$, converting guard depth $\beta_j$ into Jacobian depth $\alpha_{T_j} = \ell \beta_j$ (verified explicitly on `W1`: $\beta_B = 2\omega_2 \mapsto \alpha_T = 6\omega_2$).
- **Lab verification (`Suite 1`):** `48` rank-2/rank-3 Hahn series cases ($p = 2, 3, 5$) + `176` exhaustive Laurent series cases ($p = 2, 3$) = `224/224` PASS.

### 1.2 The $\mathrm{UKP}_{D+1}$ Singular-Avoidance Trap (`[Observed in lab]`)
On smooth 2-fold `W4` $= \{P = W^2 + X_1 W + X_2^3 + t X_1^4 = 0, \partial_W P = X_1 \neq 0\}$ over $\mathbb{F}_2[t]/(t^{2M_0+1})$:

| Threshold $M_0$ | Ring $\mathbb{F}_2[t]/(t^{2M_0+1})$ | Total `UKP_3` solutions of $P \equiv 0$ | **Singular trap** ($v(\partial_W P) > M_0$, fails Hensel!) | Valid smooth solutions ($v(\partial_W P) \le M_0$) |
|---:|---|---:|---:|---:|
| $1$ | $\mathbb{F}_2[t]/(t^3)$ | $96$ | **$24$** (incl. $(0,0,0)$) | $72$ |
| $2$ | $\mathbb{F}_2[t]/(t^5)$ | $1,664$ | **$192$** (incl. $(0,0,0)$) | $1,472$ |

To exclude the singular locus via `(A2)` packing (imposing $U \cdot \partial_W P = \pi_{M_0}$, matching `#33`'s Minimum-Jacobian polynomial $\Phi_{U''}(\mathbf{X}, Z)$ with extra variable $Z$) requires **$D + 2 = 4$ variables ($\mathrm{UKP}_4$)**, locking naive induction into a **+1 variable circularity**.

---

## 2. Suite 2 — 18-Witness Smooth 2-Fold Stress-Test Matrix (`W1`–`W17`)

All 18 witnesses live in the cofinal rank-2 embedding $\Gamma_{K_1} = \mathbb{Q}\omega_2 \oplus \mathbb{Z} \subset \Gamma_{K_2}^{\mathrm{cof}} = \mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Q}\omega_0 \oplus \mathbb{Z}$ ($1 \ll \omega_0 \ll \omega_1 \ll \omega_2$). Every witness point $p_2 \in S(K_2)$ was constructed and verified in exact Hahn arithmetic (Hensel-lifted or exact Artin–Schreier series).

**Legend of the 8 Tested Rescue Columns:**
- `T1A`: `T19-StandardJac-Slice` projecting along $W$ ($\exists i \in \{1,2\}: \delta_{K_1}(x_i) > \rho_*$).
- `T1B`: `T19-StandardJac-Slice` with **Projection Switching** (trying all 3 projections $W, X_1, X_2$).
- `F1`: Fine Initial-Form Residue Jacobian (`SOLVABILITY_TRANSFER_FOLLOWUP.md` §1, **uses ONLY `(A1)`!**) in original coordinates ($\nabla f(\mathbf{1}) \neq \mathbf{0}$ in $\mathbb{F}_p$).
- `F1tr`: `F1` after a single **base translation** ($X_i \mapsto c_i + Y_i$, $c_i \in K_1$).
- `T2`: **Smooth Base Curve Slice** $C(X_1, X_2) = 0 \implies$ curve-only `T3` (`(A5)`).
- `T3A`: **1–2 Explicit Weighted / Curve / Shear Blowups** (e.g. `W13` 2-step blowup + slack freeze $Z = 0$; `W17` linear shear + 2 peels + `F1`).
- `T3B`: **NEW Auxiliary Frobenius-Root Lift + Multivariate `F1`** (or finite-order shear + `F1`, **uses ONLY `(A1)`!**).
- `T4`: **Direct `UKP_2` / Critical-Band Artin–Schreier Reduction to `UKP_2`** (Suite 3A).

| ID | $p$ | `T1A` | `T1B` | `F1` | `F1tr` | `T2` | `T3A` | `T3B` | `T4` | $\alpha_W = v(\partial_W P)$ | Defining Equation / Pathology & Exact Rescue |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---|---|
| **W1** | 2 | NO | NO | NO | NO | **OK** | **OK** | NO | **OK** | $6\omega_2$ | `AUDIT-8E` linear guard (after Guard-Elim $B^3 T^3 + B^3 + t A^3 = 0$). Rescued by **T2** ($X_1+X_2=\pi_{2\omega_2}$) & **T4**. |
| **W2** | 3 | NO | NO | NO | NO | **OK** | **OK** | NO | NO | $0$ ($\beta_B=3\omega_2$) | Nonlinear quadratic guard $B = X_1^2 - X_2 - \pi_{\omega_2}$. Rescued by **T2** (parabola $B = -\pi_{3\omega_2}$). |
| **W3** | 2 | NO | NO | NO | NO | NO | NO | NO | **OK** | $0$ ($\beta_B=2\omega_2+1$) | Purely inseparable guard $A = X_1^2 + t X_2^2 + (1+t)\pi_{2\omega_2}$ ($\nabla A \equiv \mathbf{0}$). Rescued ONLY by **T4 (`UKP_2`)**. |
| **W4** | 2 | NO | NO | **OK** | **OK** | NO | **OK** | **OK** | NO | $\omega_1$ | Pure-$\mathbb{F}_2[t]$ $W^2 + X_1 W + X_2^3 + t X_1^4 = 0$ (all 3 partials nonstandard). Rescued by **`F1`** ($\nabla f=(1,1,1)$) & **T3A** (1 blowup). |
| **W5** | 3 | NO | NO | **OK** | **OK** | NO | **OK** | **OK** | NO | $2\omega_1$ | Pure-$\mathbb{F}_3[t]$ $W^3 - X_1^2 W - X_2^4 - t X_1^5 = 0$. Rescued by **`F1`** & **T3A** (1 blowup). |
| **W6** | 2 | NO | **OK** | **OK** | **OK** | **OK** | **OK** | **OK** | **OK** | $\omega_2$ | Control $W^2 + \pi_{\omega_2} W + X_1 + t X_2^2 + \pi_{2\omega_2} = 0$ ($\partial_{X_1}=1$). Proves hard witnesses MUST have all 3 partials nonstandard (**T1B** wins). |
| **W7** | 2 | NO | NO | NO | NO | **OK** | **OK** | NO | **OK** | $\omega_2$ | Curve-critical AS $W^2 + \pi_{\omega_2} W + t(X_1 X_2 - 1)^2 + \pi_{2\omega_2}(X_1^2 + X_2) = 0$. Rescued by **T2** ($X_1 X_2 = 1$) & **T4** (Crit-Band `UKP_2`). |
| **W8** | 2 | NO | NO | **OK** | **OK** | **OK** | **OK** | **OK** | **OK** | $\omega_2$ | Nodal toroidal AS $W^2 + \pi_{\omega_2} W + t X_1^2 X_2^2 + \pi_{2\omega_2}(X_1+X_2) = 0$. Rescued by **`F1`** ($\partial_{Z_W}=1$!), **T3A** (Type `(c)` slice $X_1 X_2 = \pi_{\omega_2}$), **T4**. |
| **W9** | 2 | NO | NO | NO | NO | **OK** | **OK** | NO | NO | $\omega_2$ | Variable-$a$ curve-vanishing $W^2 + (X_1 + X_2^2) W + t\pi_{\omega_2/2}(X_1 + X_2^2)^2 + \pi_{2\omega_2}(X_1^2 + X_2^3) = 0$. Rescued by **T2/T3A** (parabola $X_1+X_2^2=\pi_{\omega_2}$). |
| **W10** | 3 | NO | NO | NO | NO | NO | **OK** | NO | NO | $\omega_2$ | Wild Frobenius $W^3 - \pi_{\omega_2} W + X_2^3 + t(1 - X_1^3) + \pi_{2\omega_2} X_1 X_2 = 0$ ($v(W) < \frac{1}{2}\omega_2$ buries $\pi_{\omega_2} W$). Rescued by **T3A** (shear $U=W+X_2$ + curve). |
| **W11** | 3 | NO | NO | **OK** | **OK** | **OK** | **OK** | **OK** | NO | $2\omega_2$ | Below-critical mixed-rem $W^3 - \pi_{2\omega_2} W - (X_1 X_2^2 - \pi_{2\omega_2} X_1 + t(X_1-X_2)^3 + \dots) = 0$. Rescued by **`F1`** ($\partial_{Z_1}=-1$) & **T2** ($X_1=X_2$). |
| **W12** | 2 | NO | NO | NO | NO | **OK** | **OK** | **OK** | **OK** | $\omega_2$ | Smooth anisotropic norm (`3TR` §1) $W^2 + \pi_{\omega_2} W + t(H^2 + HU + U^2) + \pi_{2\omega_2}(X_1+X_2)^2 = 0$. **SHOCK:** `F1` fails $k=0,1,2$, **SUCCEEDS at shear $k=3$** ($t R_3 Y_1^4$)! Also **T2** & **T4**. |
| **W13** | 2 | NO | NO | NO | NO | NO | **OK** | NO | **OK** | $\omega_2$ | **2-Step `WildAS`** $W^2 + \pi_{\omega_2} W + t(X_1 X_2 - 1)^2 + t\pi_{\omega_2}(X_1+X_2) + \pi_{2\omega_2}(X_1^3+X_2^3) = 0$. **Survives 1st blowup** (all 3 partials STILL $\ge \omega_2$!); rescued by **2nd blowup + $Z=0$** & **T4**. |
| **W14a** | 2 | NO | NO | NO | **OK** | NO | NO | **OK** | NO | $\frac{7}{4}\omega_2 - \omega_1$ | **`T18-CoreB` shear-quad** $W^2 + (\pi_{\omega_2}+\pi_{\omega_2/2} X_2)W + X_1 X_2^2 + \pi_{\omega_2} X_1 + t\pi_{3\omega_2}(X_1^2+1) + \pi_{4\omega_2}(X_1^3+X_2^3+1) = 0$. Curve $a=0$ **EMPTY**, base shear **IMPOSSIBLE** (`Prop 3.1`). **SHOCK:** 1 base translation $X_2 = \pi_{\omega_2/2} + \Delta_2$ unlocks **`F1tr`** ($Z_W^2 + Z_1 Z_\Delta^2 \implies \partial_{Z_1}=1$)! |
| **W14b** | 3 | NO | NO | NO | NO | **OK** | NO | NO | NO | $2\omega_2 + 4\omega_0$ | **Non-base-$a$ algebraic-circle AS** $W^3 - (X_1 X_2 - 1)^2 W - (t(X_1^2+X_2^2+1)^3 + t^2\pi_{\omega_2/2}(X_1 X_2 - 1)^3 + \pi_{4\omega_2}(\dots)) = 0$. Fails `T1, F1` (all shears), `T3A, T3B, T4`. Rescued ONLY by **T2** (circle $X_1^2+X_2^2+1=0$). |
| **W15** | 2 | NO | NO | NO | NO | NO | NO | **OK** | NO | $3\omega_2$ | **Deg-4 pure-square face** $W^4 + X_1^2 W^2 + \pi_{3\omega_2} W + X_2^4 + \pi_{4\omega_2} + t X_1^{14} + \pi_{7\omega_2}(X_1^3+X_2^3) = 0$. **EMPTY** on critical polydisc ($\widetilde{W}^4 + \widetilde{W} + 1 \neq 0$). Breaks `T1, F1, F1tr, T2, T3A, T4`! **BREAKTHROUGH:** Rescued by **T3B** ($Z'=W^2+X_1 W+X_2^2 \implies$ rank-2 $2 \times 4$ `F1`, explicit $K_1$-point constructed!). |
| **W16** | 2 | NO | NO | NO | NO | **OK** | NO | NO | **OK** | $\omega_2$ | **Genus-1 elliptic critical AS** $W^2 + \pi_{\omega_2} W + t E(X_1, X_2)^2 + \pi_{2\omega_2}(X_1^2 X_2 + X_1 X_2^2 + X_1 + X_2) = 0$ ($E = X_2^2 + X_2 + X_1^3 + X_1 + \pi_{\omega_2/2}$). `F1` fails all poly shears; rescued by **T2** ($E=0 \to$ `T3`) & **T4**. |
| **W17** | 2 | NO | NO | NO | NO | NO | **OK** | NO | NO | $\omega_2$ | **Irreducible $\Phi_5$ below-crit AS** $W^2 + \pi_{\omega_2} W + (X_1^4 + X_1^3 X_2 + X_1^2 X_2^2 + X_1 X_2^3 + X_2^4) + \pi_{2\omega_2} = 0$. **EMPTY** on critical box; non-square singular face $Z_W^2 + \Phi_5(Z_1, Z_2)$ ($\nabla f(\mathbf{1}) = \mathbf{0}$); exact telescoping infinite AS witness $w_2$. **Breaks 7/8 tiers!** Cracked ONLY by composite (shear $\Delta = X_1+X_2$ + 2 peels + `F1`). |

### Key Structural Lessons From the 18-Witness Matrix (`[Observed in lab]`)
1. **Why `W12` broke at $k = 3$ while `W7`/`W16` survive all finite shears in rank 2:** On `W12`, solvability $v(t U^2) = 1 + 8 v(u) > 2\omega_2$ forces $v(u) > \frac{1}{4}\omega_2$ (Archimedean-comparable to $\omega_2$), which forces the 3rd-order shear $Y_2 = Y_1 + Y_1^2 + Y_1^3 + R_3$ to align $v(R_3) = 4 v(u) = v(U)$, exposing the linear-$R_3$ monomial $t R_3 Y_1^4$ inside $t H U$! On `W7` and `W16`, when $v(u) = \omega_1 \ll \omega_2$ is genuinely infinitesimal compared to $\omega_2$, $v(t R_k^2) = 1 + 2(k+1)\omega_1 \ll 2\omega_2$ for **all** standard $k \in \mathbb{N}$: no finite polynomial shear can ever unbury $\pi_{\omega_2} W$, proving that algebraic curve slicing (`T2` $\to$ `T3`) or `UKP_2` (`T4`) is genuinely indispensable in rank $\ge 2$.
2. **Power & Limit of Tier 3B (Auxiliary Frobenius-Root Lift + Multivariate `F1`):** On `W15`, introducing ONE auxiliary Frobenius root $Z' = W^2 + X_1 W + X_2^2$ converted a singular pure-square 1-equation 2-fold in $\mathbb{A}^3$ into a **full-rank 2-equation complete intersection in $\mathbb{A}^4$**, transferring directly to $K_1$ under **`(A1)` alone** (without touching `(A5)_2` or `UKP_2`!). Its two exact boundaries are:
   - **Non-square irreducible singular faces** (`W17`: $Z_W^2 + \Phi_5(Z_1, Z_2)$ has no Frobenius square root until a preliminary linear shear $\Delta = X_1 + X_2$ is guessed);
   - **Below-critical wild Artin–Schreier depth** (Suite 3B below), where reaching the linear term $\pi_\alpha W$ requires $\Theta(\log_p \alpha)$ iterated Frobenius lifts (infinite for nonstandard $\alpha = \omega_2$).

---

## 3. Suite 3 — Critical-Band AS $\iff \mathrm{UKP}_2$ & Exact Blowup/Peel Step Scaling

### 3.1 Critical-Band Artin–Schreier Reduction to `UKP_2` (`[Observed in lab]` / `[Conjecture]`)
Write $\alpha = (p - 1)\beta + r$ ($0 \le r \le p - 2$) and $M_{\mathrm{crit}} := \lfloor \frac{p\alpha}{p-1} \rfloor + 1 = p\beta + r + 1$. For $W^p - \pi_\alpha W = b(X_1, X_2)$ over any $K \models \text{(A1)}$:
$$\bigl(\exists w \in \mathcal{O}_K : v(w) \ge \beta\text{ [if }r=0\text{] or }v(w) \ge \beta+1\text{ [if }r>0\text{]},\; w^p - \pi_\alpha w = b(x_1, x_2)\bigr) \;\Longleftrightarrow\; v(b(x_1, x_2)) \ge M_{\mathrm{crit}}.$$
- **Lab verification (`Suite 3A`):** Verified across `262/262` exact cases for $p \in \{2, 3, 5\}$, all $\alpha = 1 \dots 8$ (covering every remainder $r \in \{0, \dots, p-2\}$), both forward (Fermat's Little Theorem kills the $p\beta$-th digit when $r=0$) and backward (scaled fixed point $W_{k+1} = \pi_\alpha^{-1}(W_k^p - b)$ converges to an exact Hensel root in the critical band!).
- **Consequence with `F2` (`SOLVABILITY_TRANSFER_FOLLOWUP.md` §2):** After 1-step `(A2)` extremality peeling $b \equiv B_0^p - \pi_\alpha B_0 + \sum_{r=1}^{p-1} t^r B_r^p + S \pmod{M_{\mathrm{crit}}}$, **every** high-remainder witness ($v(S(x_1, x_2)) \ge M_{\mathrm{crit}}$) of **every** constant-$a$ Artin–Schreier smooth 2-fold reduces in 1 line to **`UKP_2`**!

### 3.2 Three Exact Blowup / Peel Complexity Classes as Depth $\alpha = v(\pi_{\omega_2}) \to \infty$ (`[Observed in lab]`)

| Depth $\alpha$ | Standard DVR Blowups (`W13`, $t^1$-steps) | Parameterized Blowups (`W13`, $\pi_\gamma$-steps) | Below-Crit AS Peel ($p = 2$, $s_0 = 2 \to M_{\mathrm{crit}}$) | Below-Crit AS Peel ($p = 3$, $s_0 = 3 \to M_{\mathrm{crit}}$) |
|---:|---:|---:|---:|---:|
| $4$ | $6$ | $2$ | $3$ | $2$ |
| $8$ | $12$ | $2$ | $4$ | $3$ |
| $16$ | $24$ | $2$ | $5$ | $3$ |
| $32$ | $48$ | $2$ | $6$ | $4$ |
| $64$ | $96$ | $2$ | $7$ | $5$ |
| $128$ | $192$ | $2$ | $8$ | $5$ |
| $256$ | $384$ | $2$ | $9$ | $6$ |
| $512$ | $768$ | $2$ | $10$ | $7$ |
| $1024$ | $1536$ | $2$ | $11$ | $7$ |
| **Asymptotic** | **$\Theta(\alpha)$** | **$O(1)$** (contracts like $U_1 U_2 = \pi_L$) | **$\Theta(\log_2 \alpha)$** (+1 per doubling!) | **$\Theta(\log_3 \alpha)$** |

**Cross-Front Convergence with Front 3 (`#29`):** Front 3 independently discovered that odd-$p$ `T18` Regime 4B's exact **Projected 2-Channel Fixed-Point Law** converges at rate $(1 - p^{-k}) m$ — requiring **$\Theta(\log_p m)$ rounds** (with dual Farkas `(A3)` top functional support size $= \log_3 m$)! Our Suite 3B exhibits the **identical $\Theta(\log_p \alpha)$ law** on below-critical smooth Artin–Schreier 2-folds ($2\alpha - s_k = (2\alpha - s_0)/2^k$ for $p=2$, $\frac{3}{2}\alpha - s_k = (\frac{3}{2}\alpha - s_0)/3^k$ for $p=3$). Thus **Bottleneck A (smooth 2-folds) and Front 3 (odd-$p$ `T18`) meet at the exact same $\Theta(\log_p)$ nonstandard barrier!**

---

## 4. Suite 4 — Hypothesis (b): Exact Fine-vs-Coarse `(R4)` Bridge Probe

1. **Test 4A (Non-Cofinal Rank-3 Embedding, $1 \ll \omega_1 \ll \omega_2 \ll \omega_3$, `w(g) = g_3`):**
   - Took $Z = \mathbb{A}^2$ with open inequation $d = X_1 \neq 0$ and fine guard $v((t X_1 + X_1^2 + X_2^3)/X_1) \ge 0$ at $x_1 = x_2 = \pi_{\omega_3}$. Here $w(d) = w(B) = 1 > 0$, so naive `F4` (`SOLVABILITY_TRANSFER_FOLLOWUP.md` line 147) fails because $d$ reduces to $0$ in $E = K_2 w$.
   - Guard Elimination (`T^3 = 1 + t(A/B)^3`) + blowing up $(X_1, X_2) = (0, 0)$ ($X_2 = X_1 U$) yields the smooth birational chart $V_0: T^3 + 1 + t(t + X_1 + X_1^2 U^3)^3 = 0$; the $K_2$-point specializes mod $\mathfrak{m}_w$ to the **smooth** $E$-point $q_E = (0, 1, (1 + t^4)^{1/3}) \in V_0^{\mathrm{sm}}(E)$ on $\{X_1 = 0\}$, and Henselian largeness of $E$ deforms it to $X_{1,E} = t^2 \in E \setminus \{0\}$, restoring **both** $d(p_E) \neq 0$ ($v_E(d) = 2 \in \Delta$) **and** the fine guard $v_E(A/B) = 1 \ge 0$!
   - **Cross-link to Front 6 (`#33`):** Combined with `#33`'s Minimum-Jacobian Principle ($\mathrm{dcl}_{\Gamma_{v_2}}(K_1) \subseteq \Gamma_E \implies$ `BQ-w` in all dimensions $D \ge 1$), Guard Elimination + `(R4)` **completely reduces** arbitrary-embedding guarded $\mathcal{H}_D$ to **cofinal unguarded $\mathcal{H}_D^{\mathrm{plain, cofinal}}$** — and for $D \le 3$ this reduction is **already unconditional** via Cossart–Piltant!
2. **Test 4B (Cofinal Rank-2 Embedding):** Verified explicitly that every $g \in \Gamma_{K_2}^{\mathrm{cof}}$ is bracketed by base elements $b_{\mathrm{lo}} < g < b_{\mathrm{hi}}$ in $\Gamma_{K_1}$, forcing $\Delta = \Gamma_{K_2}^{\mathrm{cof}}$, $w \equiv 0$, $E = K_2$: **`(R4)` is 100% vacuous on cofinal embeddings.** Calibrated at $D = 1$: `(R4)` holds unconditionally for curves under `(A1)` alone, yet `(A1)–(A4)` alone cannot prove `T3` ($\mathcal{H}_1^{\mathrm{cof}}$) without `(A5)`.
3. **Test 4C (DVR Regular Models vs. Rank $\ge 2$ $\mathcal{O}_{K_1}$):** Exhaustively checked `111,150` tuples $(r, \mathbf{m}, \mathbf{v})$ over any $\mathbb{Z}$-group $\Gamma_E$ with minimal positive element $v_E(t) = 1$: $\sum_{i=1}^r m_i v_E(u_i) = 1 \iff r = 1, m_1 = 1, v_E(u_1) = 1$ (`100%`), explaining why arithmetic 3-fold Cossart–Piltant unconditionally proves $\mathcal{H}_2(K_0 \hookrightarrow K_2)$ over the rank-1 DVR $K_0 = \mathbb{F}_p((t)) / \mathbb{F}_p(t)^h$. Over rank-$\ge 2$ $\mathcal{O}_{K_1}$, exhibited 3 explicit singular ($m_i \ge 2$) non-base solutions to $\pi_{\omega_2} = \prod u_i^{m_i}$ ($p = 2, 3$), pinpointing why DVR resolution does not automatically transfer as a uniform first-order scheme `(A5)_2`.

---

## 5. Candidate Round-3 Mechanisms to Break the +1 Variable Loop (`[Conjecture]` / `[Open]`)

1. **Immediate Low-Hanging Fruit (Pure `(A1)` + Curve-Only `T3` + `UKP_2`):**
   - Formalize **Guard Elimination** ($\mathcal{H}_D \iff \mathcal{H}_D^{\mathrm{plain}}$, fixing `F4` line 147 when paired with `(R4)` / Cossart–Piltant for $D \le 3$);
   - Formalize the **Critical-Band AS $\iff \mathrm{UKP}_2$ Theorem** (closing ALL constant-$a$ critical-band and high-`F2`-remainder smooth 2-folds directly from `UKP_2`!);
   - Formalize **Tier 3B (Auxiliary Frobenius-Root Lift + Multivariate `F1`)**: systematically strip pure-$p$-th-power initial forms $f = g^p$ into complete intersections in $\mathbb{A}^{n+1}$ and invoke `(A1)`-only multivariate `F1` whenever the lifted Jacobian achieves full rank!
2. **Genuine Open Core for Breaking Bottleneck A ($\mathcal{H}_2^{\mathrm{cof}}$) Without Circularity:**
   - **Path 1 (Parametric Semistable Surface Axiom `(A5)_2`):** Formulate a **first-order r.e. parameterized chart scheme `(A5)_2`** over $\mathbb{F}_p((t))$ (true in $\mathbb{F}_p((t))$ by Cossart–Piltant / toroidalization + Kuhlmann defect classification!) that contracts both $O(\alpha)$ toric blowup chains AND $\Theta(\log_p \alpha)$ Artin–Schreier peel chains into finitely many bounded-degree chart types (just as curve `(A5)` contracts $A_{L-1}$-chains into $U_1 U_2 = \pi_L$); test first on $D = 2$ Artin–Schreier surfaces (`W14a, W14b, W17`)!
   - **Path 2 (Bypassing +1 Variable Circularity via `#33`'s Minimum-Jacobian Principle?):** `#33` shows that on any `(A1)+(A2)` model, the minimum Jacobian valuation $\mu_{\min} = \min_{P \in U''(\mathcal{O})} v(J'(P))$ is **definable over $K_1$** ($\mu_{\min} \in \mathrm{dcl}_{\Gamma}(K_1)$). For a **cofinal** embedding $K_1 \subseteq K_2$, **if** one can transfer a *single* upper bound $v(J') \le \mu_{\min}$ without adding the slack variable $Z$, or bound $\mu_{\min}$ in $\Gamma_{K_1}$ via an `F1`/Hasse-jet invariant on the singular locus $\{P = 0, \partial_W P = 0\}$ (a **1-dimensional curve** controlled by curve-only `T3`!), that could break the $+1$ variable loop from $\mathcal{H}_1$ (`T3`) + $\mathrm{UKP}_2$ alone! (Promising Round-3 hypothesis — completely open.)
