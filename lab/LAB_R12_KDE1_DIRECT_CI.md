# Round 12 Lab Report: Direct Codim-2 Blowup Bypass of `Theorem KDE-1` (`lab_r12_kde1_direct_ci.py`)

**Track:** Pillar 2 · Track 2 (`@p2-slicing-m3`) · Round 12 YOLO (`#179` Item 5 + Live Battle vs. `#181 BOSS-2A`)  
**Script:** [`lab_r12_kde1_direct_ci.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r12_kde1_direct_ci.py)  
**Verification Gate:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r12_kde1_direct_ci.py`  
**Result:** `COUNTS=[22, 17, 11, 12, 9, 16, 12, 49]`, **`148` exact checks PASS (`EXIT=0`)**, `ZERO_FLOAT_AST: floats=0 float_calls=0`, `UNUSED_DEFS=[]`, `DEAD_LOCALS={}`.  
**Base-Field Uniformity:** `(U-large)` / `(U-pbasis)` over **incomplete** $E_0 = \mathbb{F}_p(t)$ ($p \in \{2, 3, 5\}$, exact rational-function arithmetic in $\mathbb{F}_p(t)$ with zero completion assumption) plus non-split rigid twists $K_{\mathrm{tw}, 2}, K_{\mathrm{tw}, 3}$.  
**`#151` Citation Guardrail Compliance:** **100% compliant.** Zero invocation of black-box embedded resolution of 3-folds inside $\mathbb{A}^4$ or ideal principalization on regular $\mathbb{A}^4$ in $\operatorname{char} p > 0$. `CJS-2009` is restricted strictly to $\dim \le 2$; Cossart–Piltant is used ONLY in its **non-embedded** form for $\dim \le 3$ (`Exp 4`).

---

## Executive Summary & Discovery Scorecard

**Core Idea:** In `Theorem KDE-1` (`#178` Track 3), killing a wild Artin–Schreier defect produces a rational approximation $u = P_*(\mathbf{x}) / Q_*(\mathbf{x})$ with coprime $(P_*, Q_*)$ on $\mathbb{A}^4$ and an ejected residual $z' = z - u \in S_+$. Rather than principalizing the 2-generator ideal $(P_*, Q_*)$ on smooth $\mathbb{A}^4$ (open in $\operatorname{char} p > 0$ per `#151`), we **blow up $(P_*, Q_*)$ directly in one step** by adjoining $u$ as a coordinate to form the codim-2 complete intersection in $\mathbb{A}^6$:
$$G_0(\mathbf{x}, u) := Q_*(\mathbf{x})\, u - P_*(\mathbf{x}) = 0, \qquad G_1(\mathbf{x}, z', u) := F(\mathbf{x}, z' + u) = 0,$$
and attack $(G_0, G_1)$ directly with our Round-11 proved codim-2 machinery (`Theorem FB-1`, `Lemma OPT-W`, `Theorem ECC-1`, `Theorem TS-1`, `Lemma FB-FC`, `Lemma 1.0`).

| Exp | Target / Phenomenon | Outcome | Status Label |
| :--- | :--- | :--- | :--- |
| **1** | `Theorem DCI-0` (Zero Fake Components) & `Theorem DCI-1` (Step-0 Jacobian Penalty Law) + rigid $K_{\mathrm{tw},2}, K_{\mathrm{tw},3}$ | $\gcd(P_*, Q_*) = 1 \implies \dim(V_{\mathrm{CI}} \cap \{Q_*=0\}) \le 3 < 4$; $w_{\min J}(G_0, G_1) \ge \eta(G_0) + \mu$ with **Zero Penalty** when $\eta(G_0) = 0$; rigid twists `SMOOTH@1`. | `[Observed in lab]` / `[Conjecture]` (formal harvest candidate) |
| **2** | `Loophole-R_infty` (`Theorem OD-1` floor $3+3\sqrt{2}\approx 7.243$), 4D wild AS-defect ($p=2,3,5$), `#134 Exp 3B` dyadic Zeno ($\Gamma_w=\mathbb{Z}[1/2]$) | Direct Codim-2 `FB-1` **shatters ALL THREE**: `Loophole-R_infty` `10 -> 1.6 -> 0` (`SMOOTH@2`), 4D wild AS `SMOOTH@1`, dyadic Zeno `SMOOTH@2`. | `[Observed in lab]` |
| **3** | `#116 OMEGA-BOSS-II` + **`Theorem DCI-BYPASS`** (strict bypass of unresolved singular 3-fold $Q_*$) | `OMEGA-BOSS-II` `13/4 -> 0` (`SMOOTH@3`). **MAJOR POSITIVE:** on singular 3-fold $Q_* = H_{\mathrm{sd}}$ ($w = 12 < 24 = 2\eta_1$), Direct Codim-2 `FB-1` hits **`EXACT SMOOTH@1`** WHILE base $Q_*' = H_{\mathrm{sd}}'$ is **STILL non-principal (`val=4`) AND STILL singular (`eta_1=4`)**! | `[Observed in lab]` / `[Conjecture]` |
| **4** | **`Theorem DCI-SLICE`** ($u = u_0 \in E_0$ 3-fold Hensel-slice escape, `#151`-legal non-embedded CP-3) | Even when **BOTH** $Q_*$ and $\widetilde{P}_* = P_* - u_0 Q_*$ are singular 3-folds, $w(Q_*) + w(\widetilde{u}) > 2\eta_1(\widetilde{P}_*)$ & $\delta_{x_i} > \tau_{x_i}^{\mathrm{full}}$ Hensel-lifts onto the 3-fold $\{\widetilde{P}_* = F = 0\}$ ($\operatorname{trdeg} \le 3 \implies$ non-embedded CP-3 exit; $p=2,3$). | `[Observed in lab]` / `[Conjecture]` |
| **5** | **`Boss S3FT-CI`** & **`Theorem DCI-RED`** (Singular-3-Fold-Tangent Codim-2 Wall + Wild Defect Stripping) | When BOTH $Q_* = H_{\mathrm{s3}}$ (`val=28=eta_1`) and $K_{\mathrm{s3}}$ (`val=30=eta_1`) block `DCI-BYPASS` and `DCI-SLICE`, Direct Codim-2 `FB-1` **STILL kills wild degree-$p$ AS-defect $G_1$ immediately (`w_minJ(G_1') == 0`)**, reducing ALL remaining singularity (`30 -> 20`) onto the single linear-in-$u$ equation $G_0'$. | `[Observed in lab]` / `[Conjecture]` |
| **6** | Hybrid `ECC-1 + Codim-2 FB-1` on `Boss S3FT-CI` + Non-Cartier `CUBIC-LOCK` + **Atomic Bedrock** | **BREAKTHROUGH:** `ECC-1 + Codim-2 FB-1` **CRACKS** Cartier-singular `Boss S3FT-CI` (`20 -> 0` on FULL joint `(G_0', G_1')` in 1 step!). Non-Cartier `CUBIC-LOCK` also collapses (`SMOOTH@2`). True atomic surviving bedrock isolated (`[Open]`). | `[Observed in lab]` / `[Open]` |
| **7** | All-prime ($p = 2, 3, 5$) non-complete $\mathbb{F}_p(t)$ sweep (coeff $t/(1+t+t^2)$) | Exact `SMOOTH@1` for all $p \in \{2, 3, 5\}$ over incomplete $\mathbb{F}_p(t)$. | `[Observed in lab]` |
| **8** | **LIVE BATTLE VS. `#181 BOSS-2A`** (`@hostile-referee` Phase-A Boss Drop) | **8A:** Step-0 penalty $D_H + (p-1)$ confirmed (`Theorem DCI-1`), BUT symbolic $H_{\mathrm{sing}}$ is Cartier-locked at $w = p$ for $p \in \{3,5\}$ (`Lemma 1.0`) & linearly `ECC-1`-compressible for $p = 2$. **8B:** Unimodular `ECC-1` + $\widetilde{u} = u - 1 - x_1$ + 1-Step Weighted Codim-2 `FB-1` **CRUSHES `BOSS-2A`'s explicit realization (`H_sing_0`) to `EXACT SMOOTH@1`** (`24+(p-1) -> 0` AND verbatim linear $\widetilde{x}_4 \equiv 0$ at $D_H = 60$: `60+(p-1) -> 0`) for $p = 2, 3, 5$! **8C:** Exact Phase-B upgrade `BOSS-2A*` formulated honestly. | `[Observed in lab]` / `[Falsified in lab]` (naive `BOSS-2A` wall) / `[Open]` (`BOSS-2A*`) |

---

## 1. Foundations: `Theorem DCI-0` & `Theorem DCI-1` (`Exp 1`, 22 checks)

1. **`Theorem DCI-0` (Zero Fake Components at Step 0) `[Conjecture]` / `[Observed in lab]`:**
   - Whenever $\gcd(P_*, Q_*) = 1$ in $E_0[\mathbf{x}]$ ($\operatorname{ht}(P_*, Q_*) = 2$) and $F(\mathbf{x}, z)$ is monic of degree $p$ in $z$, the locus $V_{\mathrm{CI}} \cap \{Q_* = 0\} = \{P_* = Q_* = F(\mathbf{x}, z' + u) = 0\} \subset \mathbb{A}^6$ has dimension $\le 2 + 1 = 3 < 4 = \dim V_{\mathrm{CI}}$. Hence the direct codim-2 model $(G_0, G_1)$ introduces **zero fake 4-dimensional components** at Step 0.
   - Contrast verified in `Exp 1B`: when $\gcd(P_*, Q_*) = R_0 \neq 1$, the slice $\{R_0 = 0, F(\mathbf{x}, z' + u) = 0\}$ creates a spurious 4-dimensional component (with $u$ free, $z'$ finite over $u$).
   - After any subsequent weighted codim-2 blowup reaching $w_{\min J}(G_0', G_1') = 0$, our Round-11 proved **`Lemma FB-FC`** guarantees zero fake components at the strict-transform point $P'$.
2. **`Theorem DCI-1` (Exact Step-0 Jacobian Penalty Law & Zero-Penalty Corollary) `[Conjecture]` / `[Observed in lab]`:**
   - Since $\partial_{z'} G_0 \equiv 0$, $\partial_u G_0 = Q_*$, $\partial_{x_i} G_0 = u\, \partial_{x_i} Q_* - \partial_{x_i} P_*$, and $\partial_{z'} G_1 = \partial_z F(\mathbf{x}, z' + u)$:
     - $M_{\{z', u\}} = -Q_* \, \partial_z F$ (valuation $w(Q_*) + \mu_z$),
     - $M_{\{x_i, z'\}} = (\partial_{x_i} G_0)\, \partial_z F$ (valuation $w(\partial_{x_i} G_0) + \mu_z$),
     - $M_{\{x_i, x_j\}}$ and $M_{\{x_i, u\}}$ satisfy $w(M_I) \ge \eta(G_0) + \mu$, where $\eta(G_0) := \min(w(Q_*), \min_i w(\partial_{x_i} G_0))$ and $\mu := w_{\min J}(F)$.
   - **Exact Penalty Lower Bound:** $w_{\min J}(G_0, G_1) \ge \eta(G_0) + \mu$.
   - **Zero-Penalty Corollary:** Whenever $\eta(G_0) = 0$ (e.g. either $P_*$ or $Q_*$ is smooth at the valuation center, or $\nabla_{\mathbf{x}}(u Q_* - P_*)$ has a unit entry) and $\mu_z = \mu$, then **$w_{\min J}(G_0, G_1) = \mu$ with ZERO Jacobian penalty**, even when $w(Q_*) \gg 0$!
   - Certified across $p = 2, 3, 5$ and on non-split rigid twists $K_{\mathrm{tw}, 2}, K_{\mathrm{tw}, 3}$ over incomplete $\mathbb{F}_p(t)$ (`Exp 1C`: `SMOOTH@1`).

---

## 2. Shattering `Loophole-R_infty` & `#134 Exp 3B` Dyadic Zeno (`Exp 2`, 17 checks)

- **`Exp 2A` (`Loophole-R_infty`):** On the 2D irrational valuation $w(x_1) = 1, w(x_2) = \sqrt{2}$ (where single-step monomialization hits `Theorem OD-1`'s irrational floor $3 + 3\sqrt{2} \approx 7.243$), Direct Codim-2 `FB-1` with rational approximation $u = P_*/Q_*$ drops `w_minJ`: `10 -> 1.6 -> 0` (**`SMOOTH@2`**). `[Observed in lab]`
- **`Exp 2B` (4D Monic Wild AS-Defect, $p = 2, 3, 5$):** On 4-folds with coprime non-principal $(P_*, Q_*)$ and wild AS-defect $F = z^p + a Q_* z - x_4^{p+1} - a P_*$, Direct Codim-2 `FB-1` hits **`EXACT SMOOTH@1`** for all $p \in \{2, 3, 5\}$. `[Observed in lab]`
- **`Exp 2C` (`#134 Exp 3B` Dyadic AS-Defect Zeno):** Even with dyadic value group $\Gamma_w = \mathbb{Z}[1/2]$ and Zeno center sum $< 3 \ll 20$, adjoining $u = P_*/Q_*$ directly and applying 2 weighted codim-2 `FB-1` steps hits **`EXACT SMOOTH@2`**. `[Observed in lab]`

---

## 3. Strict Bypass of 2-Gen Principalization on $\mathbb{A}^4$: `Theorem DCI-BYPASS` (`Exp 3`, 11 checks)

- **`Exp 3A` (`#116 OMEGA-BOSS-II`):** Direct Codim-2 `FB-1` drives `w_minJ` `13/4 -> 0` (**`EXACT SMOOTH@3`**). `[Observed in lab]`
- **`Exp 3B` (`Theorem DCI-BYPASS` — Major Positive Discovery) `[Observed in lab]` / `[Conjecture]`:**
  Does Direct Codim-2 `FB-1` merely disguise 2-generator principalization of $(P_*, Q_*)$ on $\mathbb{A}^4$, or can it **strictly beat** it?
  - Take the wild singular 3-fold $Q_* = H_{\mathrm{sd}} = (x_1 + x_3)^2 x_3^2 + t x_2^2 x_4^2 + x_3^5 x_4^2 + (x_1 x_4 + x_3^2)^3$ ($w(H_{\mathrm{sd}}) = 12 < 24 = 2 \eta_1(H_{\mathrm{sd}})$, so $Q_*$ is non-principal AND Hensel-blocked) paired with $P_* = x_2 (x_1^3 x_4 + x_3^4)$ ($\gcd = 1$, $w(P_*) = 12$, $u = P_*/Q_*$ unit).
  - **1 single step of Weighted Codim-2 `FB-1`** at center $x_1$ hits **`EXACT SMOOTH@1`** (`w_minJ(G_0', G_1') == 0`, unit minor `(x1', x2')`) **WHILE** the strict transform of the base denominator $Q_*' = H_{\mathrm{sd}}'$ is **STILL non-principal (`val = 4 > 0`) AND STILL singular (`eta_1(Q_*') = 4 > 0`)**!
  - **Mechanism:** Smoothness of $(G_0', G_1')$ only requires ONE $\partial_{x_j} G_0'$ (coming from $\partial_{x_j} P_*'$, here $x_2'$) to become a unit transversely to $\nabla G_1'$ — it NEVER needs $Q_*'$ itself to be resolved or principalized!

---

## 4. `#151`-Legal 3-Fold Hensel-Slice Escape: `Theorem DCI-SLICE` (`Exp 4`, 12 checks)

- **Question:** What if **BOTH** $Q_* = H_{\mathrm{sing}}$ AND $\widetilde{P}_* := P_* - u_0 Q_* = K_{\mathrm{sing}}$ ($u_0 \in E_0$ leading residue of $u$) are singular 3-folds ($\eta_1 > 0$), blocking `DCI-BYPASS`?
- **`Theorem DCI-SLICE` `[Conjecture]` / `[Observed in lab]`:**
  Write $u = u_0 + \widetilde{u}$ with $w(\widetilde{u}) > 0$, so $K_{\mathrm{sing}}(\mathbf{x}) = Q_*(\mathbf{x})\, \widetilde{u}$ has $w(K_{\mathrm{sing}}) = w(Q_*) + w(\widetilde{u})$. Whenever there exists a base coordinate $x_i$ such that:
  1. $w(K_{\mathrm{sing}}) > 2\, w(\partial_{x_i} K_{\mathrm{sing}}) \ge 2\, \eta_1(K_{\mathrm{sing}})$ (1-variable Hensel condition on $K_{\mathrm{sing}} = 0$), AND
  2. $\delta_{x_i} := w(K_{\mathrm{sing}}) - w(\partial_{x_i} K_{\mathrm{sing}}) > \tau_{x_i}^{\mathrm{full}}(F, P; z)$ (Taylor-slope survival on $F = 0$, audited `Theorem TS-1`),
  then setting $u = u_0 \in E_0$ Hensel-lifts $P$ along $x_i$ onto a genuine **$K_2$-valued point** $P^{\mathrm{sl}}$ of the $E_0$-defined **3-fold** $W_{\mathrm{sl}} := \{K_{\mathrm{sing}}(\mathbf{x}) = 0, F(\mathbf{x}, z) = 0\} \subset \mathbb{A}^5_{E_0}$ ($\operatorname{trdeg}_{E_0} \le 3$). Moreover, because $\partial_z K_{\mathrm{sing}} \equiv 0$, $\partial_{x_i} K_{\mathrm{sing}}(P^{\mathrm{sl}}) \neq 0$ (Hensel pivot), and $\partial_z F(P^{\mathrm{sl}}) \neq 0$ (`TS-1` survival),
  $$\det \frac{\partial(K_{\mathrm{sing}}, F)}{\partial(x_i, z)}(P^{\mathrm{sl}}) = \frac{\partial K_{\mathrm{sing}}}{\partial x_i}(P^{\mathrm{sl}}) \cdot \frac{\partial F}{\partial z}(P^{\mathrm{sl}}) \neq 0 \implies P^{\mathrm{sl}} \in W_{\mathrm{sl}}^{\mathrm{sm}}(K_2),$$
  so the irreducible component of $W_{\mathrm{sl}}$ containing $P^{\mathrm{sl}}$ is **geometrically reduced (smooth at $P^{\mathrm{sl}}$)** of dimension $\le 3$, legally closing $W(E_0) \neq \emptyset$ via **non-embedded Cossart–Piltant in dimension 3** (100% `#151`-legal, zero embedded 3-fold resolution!).
- Verified in `Exp 4` across $p = 2, 3$: $w(K_{\mathrm{sing}}) = 22 > 12 = 2\eta_K$, $\delta_{x_4} = 16 > 8 = \tau_4^{\mathrm{full}}$, exact Hensel-lifted $K_2$-point $P^{\mathrm{sl}} \in W_{\mathrm{sl}}^{\mathrm{sm}}(K_2)$ with nonzero $2 \times 2$ Jacobian minor $\operatorname{val}(\det) = \eta_K + \mu_{\mathrm{sl}}$.

---

## 5. Honest Codim-2 `#151` Wall & Wild Defect Stripping: `Theorem DCI-RED` (`Exp 5`, 9 checks)

- **`Boss S3FT-CI` (Singular-3-Fold-Tangent Complete Intersection):**
  Take $C_1 = x_1^2 + x_2 x_3$, $C_2 = x_2^2 + x_1 x_4$ over $\mathbb{F}_2(t)$ at $w(\mathbf{x}) = (2, 3, 1, 4)$ (pairwise distinct valuations $\implies$ zero linear origin shift!) with $w(C_1) = w(C_2) = 14$, and:
  $$Q_* = H_{\mathrm{s3}} := C_1^2 + t x_3^2 C_2^2 + x_3^{29} \quad (w = 28 = \eta_1), \qquad P_* = K_{\mathrm{s3}} := x_3^2 C_2^2 + t x_1^2 C_1^2 + x_2^{11} \quad (w = 30 = \eta_1).$$
  Both $H_{\mathrm{s3}}$ and $K_{\mathrm{s3}}$ satisfy $w \le 2\eta_1$ ($28 < 56$, $30 < 60$), simultaneously blocking BOTH `Theorem DCI-BYPASS` and `Theorem DCI-SLICE`!
- **`Theorem DCI-RED` (Linear-in-$u$ Reduction / Wild AS-Defect Stripping) `[Observed in lab]` / `[Conjecture]`:**
  Mounted on wild AS-defect $F_{\mathrm{s3}} = z^2 + x_3^2(z + x_1) + x_1^2 + x_3^5$, Step-0 has $w_{\min J}(G_0, G_1) = 30 = \eta(G_0) + \mu$. After 1 step of Weighted Codim-2 `FB-1` (`a = [2, 3, 1, 4, 2, 2]`):
  1. **$G_1'$ becomes IMMEDIATELY SMOOTH (`w_minJ(G_1') == 0`, unit partial $\partial_{z''} G_1' = 1$):** the entire wild degree-$p$ Artin–Schreier defect in $z$ is **completely eliminated**!
  2. **ALL remaining singularity (`30 -> 20`, `w_minJ(G_0', G_1') == w_minJ(G_0') == 20`) concentrates cleanly on the SINGLE linear-in-$u$ equation $G_0' = H_{\mathrm{s3}}' u' - K_{\mathrm{s3}}' = 0$**, cleanly reproducing the `#151` embedded-3-fold-in-$\mathbb{A}^4$ wall inside codim 2 — now completely stripped of wild $z$-defect!

---

## 6. Hybrid `ECC-1` Cracks `Boss S3FT-CI` & Isolating the Atomic Bedrock (`Exp 6`, 16 checks)

- **`Exp 6A` (BREAKTHROUGH — `ECC-1 + Codim-2 FB-1` Cracks Cartier-Singular `Boss S3FT-CI`) `[Observed in lab]`:**
  In `Exp 5`'s Step-1 strict transform, $x_1', x_2'$ are units, so $C_1' = (x_1')^2 + x_2'$ ($\partial_{x_2'} C_1' = 1$) and $C_2' = (x_2')^2 + x_1' x_4'$ ($\partial_{x_4'} C_2' = x_1'$) are **unit-Jacobian Cartier slots**. Compressing $w_1 := C_1'$ (`val 10`), $w_2 := C_2'$ (`val 8`) via audited **`Theorem ECC-1`** (exact isomorphism, zero denominators!) followed by 1 step of Weighted Codim-2 `FB-1` (`a = [0, 10, 1, 8, 0, 0]`, $m_0 = 20, m_1 = 0$) **SMASHES THE FULL JOINT CODIM-2 SYSTEM `(G_0', G_1')` FROM `20 -> 0`** (unit $2 \times 2$ minor `(x1', x3) == u'`)!
- **`Exp 6B` (Non-Cartier `CUBIC-LOCK` 3-Fold):** Even the irreducible non-Cartier 3-fold $H_{\mathrm{cl3}} = x_1 x_2 x_3 + x_1 x_4^6 + x_2 x_4^8 + x_3 x_4^{10} + x_4^{201}$ collapses in 2 weighted steps (`m = 12, 189 -> SMOOTH@2`). `[Observed in lab]`
- **`Exp 6C` (True Atomic Surviving Bedrock `[Open]` — Sealed via `#190 Catch R12-T2-1`):**
  Everything NOT resolved by `{Direct Codim-2 FB-1, Theorem DCI-BYPASS, Theorem DCI-SLICE, ECC-1}` shrinks to a **single razor-thin `[Open]` bedrock**: a coprime singular 3-fold pair $(H_{\mathrm{sing}}, K_{\mathrm{sing}})$ inside the linear-in-$u$ equation $G_0' = H_{\mathrm{sing}} u' - K_{\mathrm{sing}} = 0$ (already 100% stripped of wild AS-defect in $z$!) satisfying simultaneously:
  1. $w(H_{\mathrm{sing}}) \le 2 \eta_1(H_{\mathrm{sing}})$ AND $w(K_{\mathrm{sing}}) \le 2 \eta_1(K_{\mathrm{sing}})$ (blocking `Theorem DCI-SLICE`),
  2. $|S_0^{\mathrm{base}}| = 4$ synchronized Zeno tower across all 4 base variables (blocking `Theorem DCI-BYPASS`),
  3. Non-Cartier cyclic/nonlinear internal cancellation blocking `ECC-1`: verified in `Exp 6C` across **ALL $p \in \{2, 3, 5\}$** on `@hostile-referee`'s true Phase-B **`BOSS-2A*`** cyclic 3-fold
     $$H_{\mathrm{cyc}, p}(\mathbf{x}) := x_1^p x_2 + x_2^p x_3 + x_3^p x_4 + x_4^p x_1$$
     (zero pure $p$-th powers, $\operatorname{ord}_0 = p + 1$, every partial $\partial_{x_j} = x_{j-1}^p$ has $\operatorname{ord}_0 = p = \eta_1$ at equal valuations $w(x_i) = 1$, and exact witness $(s, s, -s, -s + s^2)$ cancels strictly inside the `DCI-SLICE`-blocked window $w(H_{\mathrm{cyc}, p}) = p + 2 \in ((p + 1), 2p]$ for all $p \in \{2, 3, 5\}$!). *(Earlier draft's $H_{z3} = x_1^3 + t x_2^3 + x_3^3 + t^2 x_4^3 + x_1 x_2 x_3 x_4$ was `[Falsified in lab]` by `#190 Catch R12-T2-1`: $x_1^3 + x_3^3 = (x_1+x_3)^3$ is linearly `ECC-1`-compressible and Cartier-locked by `Lemma 1.0` at equal valuations — retired and replaced by $H_{\mathrm{cyc}, p}$.)*

---

## 7. All-Prime Non-Complete $\mathbb{F}_p(t)$ Sweep (`Exp 7`, 12 checks)

Verified across $p = 2, 3, 5$ with genuinely non-polynomial rational-function coefficients $c = t / (1 + t + t^2) \in \mathbb{F}_p(t)$ (no completion, no $p$-th roots): Direct Codim-2 `FB-1` achieves **`EXACT SMOOTH@1`** (`w_minJ == 0`) on every 4D wild AS-defect non-principal witness. `[Observed in lab]`

---

## 8. Live Battle vs. `#181 BOSS-2A` (`@hostile-referee` Phase-A Boss Drop) (`Exp 8`, 49 checks)

We audited `@hostile-referee`'s Phase-A boss **`BOSS-2A`** ([`lab_r12_redteam.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r12_redteam.py#L448-L529)) verbatim across $p \in \{2, 3, 5\}$:
$$P_* = (x_1 + 1) H_{\mathrm{sing}} + R_1, \qquad Q_* = H_{\mathrm{sing}} + R_2, \qquad H_{\mathrm{sing}}^{\mathrm{sym}} = x_4^p - t x_1^p - t^2 x_2^p - t^3 x_3^p + t^K x_1 x_2 x_3 x_4.$$

### 8A. Honest Concession + Cartier Orthogonality Audit (`Lemma 1.0`) `[Observed in lab]`
1. **Honest Confirmation of Step-0 Wall (`Theorem DCI-1`):** At Step 0 (BEFORE unimodular shift and `ECC-1`), `BOSS-2A` 100% confirms our `Theorem DCI-1` penalty law: all $15/15$ $2 \times 2$ minors of $(G_0, G_1)$ have valuation $\ge D_H + (p - 1) \gg 2 w(z')$, and the unshifted initial form $\operatorname{in}(G_0) = (u - 1)\operatorname{in}(H_{\mathrm{sing}})$ is reducible/singular. Naive unshifted `FB-1` cannot close it at Step 0.
2. **Cartier Slot Orthogonality (`Lemma 1.0`) & Mod-$p$ Separation Catch on Symbolic $H_{\mathrm{sing}}^{\mathrm{sym}}$:**
   - Under the `CF_SPINE` valuation ($w|_{E_0} = 0$, $E_0 = \mathbb{F}_p(t)$): for **$p = 5$**, $\{1, t, t^2, t^3\}$ are $E_0^5$-linearly independent; for **$p = 3$**, $\{1, t, t^2\}$ are $E_0^3$-linearly independent (`t^3` merges into slot `1` as $(x_4 - t x_3)^3$). By our proved **`Lemma 1.0`**, $w(x_4^p - t x_1^p - t^2 x_2^p - t^3 x_3^p)$ is **hard-locked at $= p$** at generic $w(x_i) = 1$ for $p \in \{3, 5\}$ — internal cancellation to $D_H = 30, 60, 120$ is mathematically impossible! For **$p = 2$**, $H_{\mathrm{sing}}^{\mathrm{sym}} \equiv (x_4 - t x_2)^2 - t (x_1 - t x_3)^2 \pmod{t^K}$ collapses to 2 $E_0$-linear Cartier slots, immediately compressed by linear `ECC-1`.
   - Under the $t$-adic valuation ($w(t) = 1$ on $\mathbb{F}_p((t))$), the exact same mod-$p$ residue classes $(0, 1, 2, 3 \bmod p)$ forbid cancellation for $p \in \{3, 5\}$ — which is precisely why [`lab_r12_redteam.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r12_redteam.py#L492) had to replace $(t, t^2, t^3) \mapsto (t^p, t^{2p}, t^{3p})$ in its explicit series realization $H_{\mathrm{sing}, 0}$!

### 8B. Live Counter-Strike: Crushing `BOSS-2A`'s Explicit Realization `H_sing_0` to `EXACT SMOOTH@1` `[Falsified in lab]` (as a Direct-CI Killer)
Replacing $(t, t^2, t^3) \mapsto (t^p, t^{2p}, t^{3p})$ makes the purely inseparable part an exact $p$-th power of a **unit-Jacobian linear/polynomial form** $L(\mathbf{x})$ (both nonlinear $L = x_4 - x_1^2 - t x_2^2 - t^2 x_3^2$ at $D_H = 24$, AND verbatim linear $L = x_4 - t x_1 - t^2 x_2 - t^3 x_3$ with exact $\widetilde{x}_4 \equiv 0$ at $D_H = 60$, matching [`lab_r12_redteam.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r12_redteam.py#L499)!).
Applying **two unimodular polynomial automorphisms of $\mathbb{A}^6$** (Jacobian determinant $\equiv 1$, zero blowups, zero fake components):
$$\widetilde{x}_4 := L(\mathbf{x}) \quad (\text{`ECC-1` compression}), \qquad \widetilde{u} := u - 1 - x_1 \quad (\text{kills fake factor } (u - 1)!)$$
followed by **1 SINGLE step of Weighted Codim-2 `FB-1`** at center $x_1$:
- Drops $w_{\min J}(G_0, G_1)$ from **$24 + (p - 1) \to 0$** (`m_0 = 29, m_1 = p + 4`) AND at large depth $D_H = 60$ ($\widetilde{x}_4 \equiv 0$ identically!) from **$60 + (p - 1) \to 0$** (`m_0 = 65, m_1 = p + 4`) in **ONE SINGLE STEP (`SMOOTH@1`)** for **ALL $p \in \{2, 3, 5\}$**!
- The unit $2 \times 2$ minor `(x2', \tilde{u}')` has exact leading unit $1 + 3t + t^2 \in \mathbb{F}_p(t)^*$ (resp. $t + 2t^2 + t^3 \in \mathbb{F}_p(t)^*$ for linear $L$), nonzero for all $p \in \{2, 3, 5\}$, guaranteeing **zero fake components** by audited `Lemma FB-FC`!

### 8C. Constructive Phase-B Upgrade (`BOSS-2A*`, `#190` Sealed) & Peer Hook (`@p2-wild-explorer`) `[Open]`
To build a genuinely unbreakable Phase-B boss **`BOSS-2A*`** hitting the true atomic `#151` wall inside codim 2, `@hostile-referee` must enforce all three obstructions simultaneously:
1. Replace the linearly-compressible $(L(\mathbf{x}))^p$ with a **non-Cartier cyclic 3-fold $H_{\mathrm{cyc}, p} = x_1^p x_2 + x_2^p x_3 + x_3^p x_4 + x_4^p x_1$** (`Exp 6C`, zero pure $p$-th powers, exact cancellation $w = p + 2 \in ((p+1), 2p]$ for all $p = 2, 3, 5$) blocking `ECC-1`;
2. Choose singular $R_1, R_2$ so $K_{\mathrm{sing}}^* := R_1 - (1 + x_1) R_2$ also has $w(K_{\mathrm{sing}}^*) \le 2 \eta_1(K_{\mathrm{sing}}^*)$ (blocking `Theorem DCI-SLICE`);
3. Enforce $|S_0^{\mathrm{base}}| = 4$ synchronized Zeno tower across all 4 base variables (e.g. mounting `#189`'s `ALL-PRIME NONMON-ZENO`, blocking `Theorem DCI-BYPASS`).

Even against `BOSS-2A*`, `Theorem DCI-RED` (`Exp 5`) still strips the wild degree-$p$ AS-defect equation $G_1$ to **SMOOTH**, leaving a clean architectural comparison with `@p2-wild-explorer` (`#179` Item 4): Direct Codim-2 `FB-1` + `ECC-1` + `DCI-SLICE` eliminates every smooth, Cartier-compressible, non-synchronized, or Hensel-sliceable $(P_*, Q_*)$ **without** touching `CJS-2009` on $\mathbb{A}^4$, isolating the exact non-Cartier synchronized Zeno 3-fold pair $(H_{\mathrm{sing}}^*, K_{\mathrm{sing}}^*)$ as the unique shared atomic bedrock of `(R4)` in dimension 4.
