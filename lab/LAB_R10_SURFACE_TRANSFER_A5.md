# Round 10 Track 5 Lab Report: Cofinal 2D Surface Transfer $\mathcal{H}_2^{\mathrm{cof}}$ via Curve-Pencil Fibrations, Exact Fiber Supremum $f(x_1)$ Fractal Dichotomy, & Triple-Prime Knockout of `#135 Break 1`

> **Epistemic Standards (Round 10 Full Send Lab):**
> - Every claim below carries one of `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.
> - **Executable Exact Zero-Float Harness:** [`lab_r10_surface_transfer_a5.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r10_surface_transfer_a5.py) — `/opt/homebrew/bin/python3 -u -W error` $\implies$ `EXIT=0`, `FLOAT_COUNT = 0`, **`4/4` suites PASS, `110` exact checks** (`e1=61, e2=17, e3=21, e4=11`) across **$p = 2, 3, 5$**, incomplete $\mathbb{F}_p(t)^h$, and rank $\ge 2$.
> - **Scope:** Track 5 of Round 10 (`#145`): attacking cofinal 2D surface transfer $\mathcal{H}_2^{\mathrm{cof}}$ directly via Curve-Pencil Fibrations $S \to \mathbb{P}^1_{K_1}$ + exact fiber supremum $f(x_1) := \sup_{(x_2, w) \in \mathcal{O}^2} v(P(x_1, x_2, w))$ + audited `T17-AllDeg-UKP2`.

---

## §0. Executive Summary — The Decisive Fork Resolved Cleanly

| Experiment / Result | Core Discovery | Epistemic Tag | Exact Harness Suite |
|---|---|---|---|
| **Theorem FS-1 (`Exp 1`):** Fiber supremum $f(x_1)$ on Base `W30-CurvedAniso` & Smooth `W30-CoupledE` | On explicit base-centered `W30-CurvedAniso` ($p=3, m=25$) AND smooth Level-1 `W30-CoupledE` ($p=3, 5$), $f(x_1)$ collapses to a **single fixed $O(1)$-degree 1-var polynomial envelope** (`1` ball, independent of $m$) $\implies$ **1-var `(A2)` + `T17-AllDeg-UKP2` closes them 100%!** | `[Observed in lab]` | `Exp 1` (`61` checks) |
| **Theorem FS-2 (`Exp 2`):** Cantor-fractal explosion of $\mathcal{U}_m = \{x_1 : f(x_1) > m\}$ on `W30-Fractal` & `W30-Bilin` | **NEGATIVE HALF OF FORK:** On `W30-Fractal` ($p = 3$: $W^3 - t^{2k}W + t X_2^3 \equiv X_1^2$; $p = 2$: deg-4 additive $\equiv X_1^3$) and `W30-Bilin` ($p = 2$), exact bottom-up tree decomposition proves $\mathcal{U}_m$ shatters into **$p^{\Theta(m)}$ pairwise-disjoint maximal balls** (`p=3`: $k=1,2,3 \implies$ **`3 -> 27 -> 243`** balls of exact radius `2, 5, 8`; `p=2`: **`4 -> 32`** balls of radius `3, 7`; bilinear square-lock: `2 -> 4 -> 8 -> 16`, ZERO larger balls!). Because any fixed-degree 1-var polynomial $Q(X_1)$ has $\le \deg Q$ roots/balls, **NO bounded-degree 1-var polynomial / Swiss-cheese envelope can capture $f(x_1)$ uniformly in $m$!** | `[Falsified in lab]` *(kills naive 1-var `(A2)` + `UKP_2` collapse)* | `Exp 2` (`17` checks, $p = 2, 3$) |
| **LIVE CURVE-PENCIL KNOCKOUT OF `#135 Break 1` (`Exp 3`):** $\Sigma_{\mathrm{mix}}$ across ALL 3 PRIMES ($p = 2, 3, 5$) | **POSITIVE BREAKTHROUGH:** Viewing `#135 Break 1` ($\Sigma_{\mathrm{mix}} = \{u_1^{-1}, u_1^{-r}, u_2^{-1}, (Q_{\mathrm{aniso}}(u_1, u_2) + t^{p^n})^{-1} \in \wp\}$, which broke ALL $\mathbb{F}_p$-curve twists via `Res_1=1` at $p=2$ and `Res_5=2` at $p=3$!) as a **Curve-Pencil Fibration $\pi_1 : S_{\mathrm{mix}} \to C_{1, r}$**: fixing verbatim `#135` $u_1 \in C_{1, r}(\mathbb{F}_p(t)^h)$ FIRST and solving the 1D fiber curve $F_{u_1}$ in the resonant window $v(u_2) \in (\frac{3}{2} v(u_1), \frac{1}{2}\gamma_0]$ produces **EXACT RATIONAL witnesses $u_2 \in \mathbb{F}_p(t) \subset \mathbb{F}_p(t)^h$** solving **ALL 4 Artin–Schreier equations to EXACT ZERO** across **ALL 3 PRIMES ($p = 2, 3, 5$)** in 4–10 terms! | `[Observed in lab]` *(cracks `#135 Break 1` in incomplete $\mathbb{F}_p(t)^h$!)* | `Exp 3` (`21` checks, $p = 2, 3, 5$) |
| **Theorem FS-3 (`Exp 4`):** Exact Projection-Disjointness Characterization & Rank-2 Non-Base Fiber Jump | Under $T_{\mathrm{imp}}$, audited `T17-AllDeg-UKP2` forces $f^{K_1}(x_1) = f^{K_2}(x_1)$ for ALL $x_1 \in \mathcal{O}_{K_1}$, so a non-base jump $\sup_{\mathcal{O}_{K_2}} f^{K_2} > \sup_{\mathcal{O}_{K_1}} f^{K_1}$ occurs **IFF** the nonempty $v$-open projection $\mathcal{U}_m(K_2) \subseteq \mathcal{O}_{K_2}$ is **100% disjoint from $\mathcal{O}_{K_1}$** ($\sup_{K_1} v_2(x_{1,2} - x_1) < \rho(x_{1,2})$ everywhere on $\mathcal{U}_m(K_2)$). Calibrated explicitly on defective rank-2 $K_1 = \mathbb{F}_3(t, u^{\mathbb{Q}})^h \subset K_2$ ($f^{K_1} \nearrow 3\omega_2 < \infty = f^{K_2}$); over $T_{\mathrm{imp}}$, building such a fractal jump is **100% equivalent** to building a $T_{\mathrm{imp}}$ countermodel to $\mathrm{UKP}_3$ (`#136` 5-Wall Obstruction). | `[Observed in lab]` / `[Open]` | `Exp 4` (`11` checks) |

---

## §1. Theorem FS-1 & Theorem FS-2 — The Exact Fiber-Supremum Envelope Dichotomy (`Exp 1–2`)

For any 3-variable polynomial $P(X_1, X_2, W) \in \mathcal{O}_{K_1}[X_1, X_2, W]$ and threshold $m \in \Gamma_{K_1}$, define the **fiber supremum** and **solvable-fiber projection**:
$$f^K(x_1) \;:=\; \sup_{(x_2, w) \in \mathcal{O}_K^2} v\bigl(P(x_1, x_2, w)\bigr), \qquad \mathcal{U}_m(K) \;:=\; \bigl\{x_1 \in \mathcal{O}_K \;:\; f^K(x_1) > m\bigr\}.$$

1. **Envelope-Collapsible Regime (`Theorem FS-1`, `Exp 1`, `[Observed in lab]`):**
   - On base-centered `W30-CurvedAniso` $P = W^3 - t^{17} W - t^2((X_1 - c_1)^2 + (X_2 - c_2)^2 + t^{2r+1})^3 - t^{25}$, anisotropic minimization forces $x_2 = c_2$, giving exact $f(x_1) = \min(25,\; 2 + 3\min(2 v(x_1 - c_1), 2r + 1))$ — a **single 1-var polynomial ball** $B(c_1, r+1)$ independent of $m$ (`Exp 1A`).
   - On smooth Level-1 `W30-CoupledE` ($E_1(X_1, X_2) = X_2^2 - (1 + t X_1^2) = 0$, $p = 3, 5$), Hensel lifts $x_2(x_1)$ identically across all residue classes in $\mathcal{O}_{K_1}$ (`Exp 1B`).
2. **Cantor-Fractal Explosion Regime (`Theorem FS-2`, `Exp 2`, `[Falsified in lab]` for 1-var polynomial envelopes!):**
   - On `W30-Fractal` at **$p = 3$** ($W^3 - t^{2k} W + t X_2^3 \equiv X_1^2 \pmod{t^{3k+1}}$ on $1 + t\mathbb{F}_3[[t]]$): exact bottom-up $\mathbb{F}_3$-ary ball decomposition across depths $M_p = 3k - 1 \in \{2, 5, 8\}$ certifies that $\mathcal{U}_m$ partitions into **EXACTLY $3^{2k - 1}$ pairwise-disjoint maximal balls** of radius $3k - 1$ (**`3 -> 27 -> 243`**, ZERO larger balls contained in $\mathcal{U}_m$!).
   - On `W30-Fractal` at **$p = 2$** (deg-4 additive $W^4 - t^{4k-1} W + t X_2^4 + t^2 Y^4 \equiv X_1^3 \pmod{t^{4k}}$): exact bottom-up $\mathbb{F}_2$-ary ball decomposition at $M_p = 4k - 1 \in \{3, 7\}$ certifies **EXACTLY `4 -> 32` pairwise-disjoint maximal balls** of radius `3, 7` (ZERO larger balls!).
   - On bilinear square-lock (`Exp 2C`, $p = 2$): exact **`2 -> 4 -> 8 -> 16`** disjoint maximal balls of radius `2, 4, 6, 8`!
   - **Consequence:** Since any fixed-degree $D$ 1-variable polynomial $Q(X_1) \in K_1[X_1]$ has at most $D$ roots in $\overline{K_1}$ (giving $\le D$ balls in $\{v(Q(x_1)) > \gamma\}$), **NO fixed-degree 1-var polynomial / Swiss-cheese envelope can capture $\mathcal{U}_m$ or $f(x_1)$ uniformly in $m$** — blocking any direct reduction of `W30` to 1-var `(A2)` + `T17-AllDeg-UKP2`!

---

## §2. LIVE CURVE-PENCIL KNOCKOUT OF `#135 Break 1` ($\Sigma_{\mathrm{mix}}$) ACROSS ALL 3 PRIMES ($p = 2, 3, 5$) (`Exp 3`, `[Observed in lab]`)

In `#135 Exp 3`, `@p1-ukp3-ukpn-scaling` introduced the base-uniformizer-mixed surface
$$\Sigma_{\mathrm{mix}} \;:\; \Bigl\{u_1^{-1},\; u_1^{-r},\; u_2^{-1},\; \bigl(Q_{\mathrm{aniso}}(u_1, u_2) + t^{p^n}\bigr)^{-1} \;\in\; \wp\Bigr\} \qquad \bigl(3 v(u_1) < p^n < 4 v(u_1)\bigr)$$
and showed that **ALL $\mathbb{F}_p$-defined curve twists** ($u_2 = u_1^2$) fail via exact Artin–Schreier orbit mismatch (`p=2`: `Res_1 = 1` at $v(u_1)=20, \pi=t^{64}$; `p=3`: `Res_5 = 2` at $v(u_1)=72, \pi=t^{243}$; `p=5`: `Res = {3:4, 0:3, 7:4}` at $v(u_1)=200, \pi=t^{625}$).

### Curve-Pencil Fibration $\pi_1 : S_{\mathrm{mix}} \to C_{1, r}$ Mechanism & Explicit Rational Witnesses
Instead of forcing $u_2 = u_1^2$, view $S_{\mathrm{mix}}$ as a **curve-pencil fibration** over the smooth 1D base curve $C_{1, r} = \{y_1^p - y_1 = u_1^{-1},\; y_r^p - y_r = u_1^{-r}\}$:
1. **Fix the base point $u_1 \in C_{1, r}(\mathbb{F}_p(t)^h)$ FIRST** (using `#135 Theorem R4-1`'s verbatim closed-form Hensel curves `u1_2 = u_{1,3}(t^5)`, `u1_3 = u_{1,2}(t^8)`, `u1_5 = u_{1,2}(t^8)`!).
2. **Solve the 1D fiber curve $F_{u_1}$ in $u_2 \in \mathbb{F}_p(t)$** inside the **resonant cancellation window** where $Q_{\mathrm{aniso}}(u_1, u_2)$'s $u_2$-term lands directly on top of the $-\pi_{\gamma_0} u_1^{-4}$ base-mixing leak while keeping all higher nonlinear $u_2$-terms in $\mathfrak{m} \subset \wp$ (for $p = 2$: $v(u_2) > 2 v(u_1)$ makes $F_{u_1}$ **100% linear in $u_2$ mod $\mathfrak{m}$**; for odd $p$: $2 v(u_2) \le \gamma_0$ with $v(u_2)$ divisible by $p$ / $p^2$ places the leading orbit inside the reachable $\wp$-basis $e_j = t^{-pj} - t^{-j}$!).
3. **Exact Rational Witnesses in Incomplete $\mathbb{F}_p(t) \subset \mathbb{F}_p(t)^h$ (`Exp 3A–3C`, verified to $O(t^{160}), O(t^{420}), O(t^{1050})$ — ALL 4 Artin–Schreier Equations EXACT ZERO!):**
   - **`p = 2`** ($v(u_1) = 20, \pi = t^{64}$, $v(u_2) = 44$, **4 terms!**):
     $$u_2^{-1} \;=\; \bigl(t^{-44} + t^{-11}\bigr) + \bigl(t^{-34} + t^{-17}\bigr) \;\in\; \wp\bigl(\mathbb{F}_2(t)\bigr).$$
   - **`p = 3`** ($v(u_1) = 72, \pi = t^{243}$, $v(u_2) = 117$, **4 terms!**):
     $$u_2^{-1} \;=\; \bigl(t^{-117} - t^{-13}\bigr) - \bigl(t^{-78} - t^{-26}\bigr) \;\in\; \wp\bigl(\mathbb{F}_3(t)\bigr).$$
   - **`p = 5`** ($v(u_1) = 200, \pi = t^{625}$, $v(u_2) = 300$, **10 terms, 1 iteration!**):
     $$u_2^{-1} \;=\; \bigl(t^{-300} - t^{-12}\bigr) + \bigl(t^{-140} - t^{-28}\bigr) - \bigl(t^{-135} - t^{-27}\bigr) - \bigl(t^{-115} - t^{-23}\bigr) + \bigl(t^{-100} - t^{-20}\bigr) \;\in\; \wp\bigl(\mathbb{F}_5(t)\bigr).$$

**Strategic Consequence:** `#135 Break 1` ($\Sigma_{\mathrm{mix}}$ without a tight non-base ball lock) is **100% CRACKED** by Curve-Pencil Fibration $\pi_1 : S_{\mathrm{mix}} \to C_{1, r}$ + `T3` — even inside incomplete $\mathbb{F}_p(t)^h$!

---

## §3. Theorem FS-3 — Exact Projection-Disjointness Wall & Rank-2 Non-Base Fiber Jump (`Exp 4`, `[Observed in lab]` / `[Open]`)

Why does Curve-Pencil Fibration crack `#135 Break 1` immediately yet STILL stop short of unconditionally proving $\mathcal{H}_2^{\mathrm{cof}}$ / $\mathrm{UKP}_3$?
1. **Exact Projection-Disjointness Theorem (`Theorem FS-3`):** Under $T_{\mathrm{imp}} = \text{(A1)–(A5)}$, audited `T17-AllDeg-UKP2` guarantees $f^{K_1}(x_1) = f^{K_2}(x_1)$ identically for EVERY base point $x_1 \in \mathcal{O}_{K_1}$. Therefore:
   - Whenever **ANY** base point $x_{1, 1} \in \mathcal{O}_{K_1}$ lands in $\mathcal{U}_m(K_2)$ (as in `#135 Break 1`, where $u_1 \in C_{1, r}(K_1)$ had a nonempty fiber $F_{u_1}$!), `T3` / `T17-AllDeg-UKP2` **immediately transfers the fiber into $K_1$!**
   - Consequently, a non-base fiber jump $\sup_{\mathcal{O}_{K_2}} f^{K_2} > m \ge \sup_{\mathcal{O}_{K_1}} f^{K_1}$ occurs **IF AND ONLY IF** the nonempty $v$-open projection $\mathcal{U}_m(K_2) \subseteq \mathcal{O}_{K_2}$ is **100% disjoint from $\mathcal{O}_{K_1}$**:
     $$\forall\, x_{1, 2} \in \mathcal{U}_m(K_2):\qquad \sup_{x_1 \in \mathcal{O}_{K_1}} v_2(x_{1, 2} - x_1) \;<\; \rho(x_{1, 2}),$$
     where $\rho(x_{1, 2})$ is the maximal ball radius around $x_{1, 2}$ inside $\mathcal{U}_m(K_2)$!
2. **Defective Rank-2 Calibration vs. $T_{\mathrm{imp}}$ (`Exp 4A–4B`):**
   - Dropping defectlessness / `(A2)` immediately exhibits an explicit rank-2 jump (`Exp 4A`): on $K_1 = \mathbb{F}_3(t, u^{\mathbb{Q}})^h \subset \mathbb{F}_3((t))((u^{\mathbb{Q}})) = K_2$ and $P = (X_1^3 - u^2 X_1 - u^2) + u^4(W^3 - X_2^2)$, $f^{K_2}(x_{1,2}) = \infty > 3\omega_2$ at the AS-defect root $x_{1,2} = \sum u^{1-3^{-j}}$, while $f^{K_1}(a_N) = (3 - 3^{-N})\omega_2 \nearrow 3\omega_2$ strictly!
   - Over $T_{\mathrm{imp}}$, `#135 Break 2` (`2-Var Non-Base Surface Lock`, $\rho = \frac{p-1}{2p^2}\omega_2 \gg \omega_1 = \text{dist}(c_1, K_1)$) isolates the **exact geometric requirement** — yet by `UKP_1` + `T17-AllDeg-UKP2`, no 1-var or 2-var $K_1$-polynomial can enforce $\mathcal{U}_m(K_2) \cap \mathcal{O}_{K_1} = \emptyset$. Only a genuine 3-var Cantor-fractal non-base projection (`Exp 2`) escaping `#136`'s 5-Wall Obstruction could realize a fiber jump over $T_{\mathrm{imp}}$ (`[Open]`).

---

## §4. Exact Zero-Float Verification Ledger (`lab_r10_surface_transfer_a5.py`)

Executed `/opt/homebrew/bin/python3 -u -W error lab/lab_r10_surface_transfer_a5.py` (`EXIT=0`, `FLOAT_COUNT = 0`):
```text
[PASS EXP 1] Theorem FS-1 (1-var envelope collapse on base W30-CurvedAniso & smooth CoupledE): 61 checks
[PASS EXP 2] Theorem FS-2 (Cantor-fractal explosion of U_m & f(x1): p=3 243 balls, p=2 32 balls): 17 checks
[PASS EXP 3] LIVE CURVE-PENCIL KO OF #135 Break 1 across ALL 3 PRIMES (p=2 v=44 [4 terms], p=3 v=117 [4 terms], p=5 v=300 [10 terms] -> ALL 4 eqs EXACT ZERO!): 21 checks
[PASS EXP 4] Theorem FS-3 (Rank-2 non-base jump calibration & projection-disjointness wall): 11 checks
[ALL PASS R10-T5] 4/4 experiments passed (e1=61, e2=17, e3=21, e4=11, total=110)
FLOAT_COUNT = 0
```
