# Round 28 Division B (`All-n UKP_n` Higher-Dim $n \ge 3$ & $d \ge 4$ Bedrock) — Phase-A Boss Specifications & Phase-B Audit Log (`LAB_R28_REDTEAM_DIVB.md`)

- **Referee:** `@hostile-referee-p2` (Division B Boss-Dropper & `xhigh` Hostile Referee — `CF_SPINE` Standard)
- **Companion Standalone Verifier:** [lab_r28_redteam_divb.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_redteam_divb.py)
- **Verification Gate Status (Phase A + Phase B):** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r28_redteam_divb.py` $\implies$ **`LAB_R28_REDTEAM_DIVB_PASS b1=4 b2=4 b3=4 pb=6 total=18`** (`EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`).
- **Scope & Guardrails:** Strictly inside `research/fpt_decidability/lab/` (`README.md`, `lean/`, `phase*/`, `notes/` strictly untouched!). 100% `#151`-legal, **ZERO Krull**, **ZERO char-$p$ AKE**, **ZERO resolution of singularities**, arbitrary-rank models $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$, sharp `Bounded-O_{K^*}^n` vs. `Global-(K^*)^n` domain hygiene, and strict `CF_SPINE` tagging.

---

## Phase A — The 3 Division-B Pillar-1 Bedrock Bosses

### 1. `BOSS-R28-B1` (Track B1 — `@moonshot-bee`: Coupled $d = 4 < 5 = p$ Tame Quartic 4-Fold on `TAME-CONTAINS-WILD`)
- **Base Field & Parameters:** Arbitrary-rank $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_5((t)), v_t)$ ($p = 5$, $2 \notin (\mathbb{F}_5^\times)^2$), arbitrary parameter $c \in t^4 \mathcal{O}_{K^*}$ (including Rank-2 infinitesimal $v(c) = m \ge 4$!).
- **Exact Equation ($n = 4$ variables $(X, Y, W_1, W_2)$, exact tame degree $d = 4 < 5 = p$):**
  Set:
  $$Q_1 \;:=\; W_1 - Y^2 - c X, \qquad Q_2 \;:=\; W_2 - W_1^2 - t^3 X Y, \qquad Q_3 \;:=\; W_2 Y - t^4 Y - t^5(X^2 + 2),$$
  $$F_{\mathrm{R28\text{-}B1}}(X, Y, W_1, W_2) \;:=\; Q_1^2 \;-\; 2\, Q_2^2 \;+\; t\, Q_3^2 \;\in\; \mathcal{O}_{K^*}[X, Y, W_1, W_2].$$
- **Verified Adversarial Locks (`B1-1..4`):**
  1. **Tame Degree & 2D Curved Singular $\mathbb{F}_5$-Isotropic Cone (`B1-1`):** Exact total degree $\deg(F_{\mathrm{R28\text{-}B1}}) = 4 < 5 = p$. Its mod-$\mathfrak{m}$ leading form $(W_1 - Y^2)^2 - 2(W_2 - W_1^2)^2$ vanishes identically (with $\nabla F \equiv \mathbf{0}$!) along the entire 2D curved isotropic locus $\{W_1 = Y^2,\; W_2 = Y^4\}$, defeating smooth Hensel, linear-cone splitting, and R26's bounded-cubic `Ax–Kochen / Lang C_2` shortcut.
  2. **Hidden Wild Non-AS Degree-5 Curve (`B1-2`):** Restricting to the $c$-perturbed curved sheet $\{Q_1 = Q_2 = 0\}$ yields $F_{\mathrm{R28\text{-}B1}} = t\, G_5(X, Y)^2$ identically, where $G_5(X, Y) = Y((Y^2 + c X)^2 + t^3 X Y) - t^4 Y - t^5(X^2 + 2)$ is a genuine **wild non-AS degree-5** curve (both $t^3 X Y^2$ and $-t^4 Y$ live!).
  3. **100% Arbitrary-Rank Pointlessness on $\mathcal{O}_{K^*}^4$ (`B1-3`):** Across ALL $v(c) \ge 4$, $F_{\mathrm{R28\text{-}B1}}$ has **ZERO roots in $\mathcal{O}_{K^*}^4$** ($v(F) \le 11$, attained at $(0, t, t^2, t^4)$): on $v(y) = 1$, $t^{-5} G_5 \bmod \mathfrak{m} = \bar{x}\bar{y}^2 - (\bar{x}^2 + 2) \neq 0$ for all $25$ pairs $(\bar{x}, \bar{y}) \in \mathbb{F}_5^2$ (since $\bar{x} + 2\bar{x}^{-1} \in \{2, 3\} \not\subset (\mathbb{F}_5^\times)^2$!).
  4. **Sharp Bounded-$\mathcal{O}_{K^*}^4$ Domain Trap (`B1-4`):** At $c = t^4$, $F_{\mathrm{R28\text{-}B1}}$ admits an **exact unbounded root** $(t^{-10}, t^{-3}(4 + O(t^2)), \dots) \in L^4 \setminus \mathcal{O}_L^4$ (verified mod $t^{85}$ via pure `psd_*` + raw `lp_*`), proving **NO Global-$(K^*)^4$ certificate exists**!
- **Knockout Target for Track B1:** Construct an **exact arbitrary-rank Bounded-$\mathcal{O}_{K^*}^4$ Zero-Krull `rf_eq` certificate** (uniform in Rank-2 $c \in t^4 \mathcal{O}_{K^*}$, ZERO $0/0$ basepoints!) + prove your conceptual $d = 4$ quartic theorem/obstruction boundary!

---

### 2. `BOSS-R28-B2` (Track B2 — `@p1-ukp3-ukpn-scaling`: Upgraded `FS-2` / `W30-Fractal` 3-Var Surface — 2D Tangent-Wall!)
- **Base Field & Parameters:** Arbitrary-rank $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_3((t)), v_t)$ ($p = 3$), arbitrary Rank-2 parameter $c \in t^2 \mathcal{O}_{K^*}$ ($v(c) = m \ge 2$ arbitrary in $\Gamma^*$).
- **Exact Equation ($n = 3$ variables $(X, Y, Z)$, unfactored $\deg_Z = 7$):**
  Set $Q_{\mathrm{B2}}(X, Y, Z) := Z^3 - t^2 c^3 Z + t Y^3 - (1 + t X)^2$ (exact Round-10 `W30-Fractal` with $X_1 = 1 + t X$ and Rank-2 scale $c$!) and define:
  $$F_{\mathrm{R28\text{-}B2}}(X, Y, Z) \;:=\; Q_{\mathrm{B2}}(X, Y, Z)^2\,(1 + t Z) \;+\; 2\, c^3 t^3\, Q_{\mathrm{B2}}(X, Y, Z)\,(X + t Y) \;+\; c^6 t^5\,\bigl(1 + t X^2 + t^2 Y^2\bigr).$$
- **Verified Adversarial Locks (`B2-1..4`):**
  1. **Unfactored $\deg_Z = 7$ + Coupled Cross-Term (`B2-1`):** Non-trivial global unit factor $1 + t Z$ plus cross-term $2 c^3 t^3 Q_{\mathrm{B2}}(X + t Y)$ blocking naive sum-of-squares templates.
  2. **100% Arbitrary-Rank Pointlessness on $\mathcal{O}_{K^*}^3$ (`B2-2`):** Across EVERY $m = v(c) \ge 2$ and EVERY $(x, y, z) \in \mathcal{O}_{K^*}^3$, $v(F_{\mathrm{R28\text{-}B2}}(x, y, z)) = \min(2 v(Q_{\mathrm{B2}}(x, y, z)),\; 6 m + 5) \le 6 m + 5 < +\infty$!
  3. **Exact $3^{2m + 1}$ Disjoint Maximal Fractal Balls in $X$ (`B2-3`):** At $c = t^m$, the projected superlevel $\{x \in \mathcal{O}_L : \exists (y, z) \in \mathcal{O}_L^2,\; v_t(F_{\mathrm{R28\text{-}B2}}) \ge 6 m + 5\}$ is the **exact disjoint union of $3^{2m + 1}$ maximal closed balls of exact radius $3 m + 2$** (exhaustively verified: `m = 1 -> 27` balls across all `243` prefixes with `0` parent balls; `m = 2 -> 243` balls!), defeating ALL bounded-degree 1-var polynomial envelopes (`Theorem FS-2`, requiring degree $\Omega(3^{2m+1}) \to \infty$!) and naive flat 2-var covers!
  4. **Sharp Bounded-$\mathcal{O}_{K^*}^3$ Domain Trap (`B2-4`):** At $c = t^2$, $F_{\mathrm{R28\text{-}B2}}$ admits an **exact unbounded root** $(0, 0, -t^{-1} + 2 t^{22} + \dots) \in L^3 \setminus \mathcal{O}_L^3$ (verified mod $t^{80}$ via pure `psd_*` + raw `lp_*`), proving **NO Global-$(K^*)^3$ certificate exists**!
- **Knockout Target for Track B2:** Swallow ALL $3^{2m+1}$ Cantor-fractal balls simultaneously in **$O(1)$ $m$-independent arbitrary-rank Kochen complexity** using a single 2D nonlinear algebraic-surface tube $Q(X, Y, Z)$ + everywhere-regular `C2`-over-`C4` gluing (ZERO $0/0$ basepoints!), verified verbatim via exact `rf_eq` on BOTH original Round-10 `W30-Fractal` AND `BOSS-R28-B2`!

---

### 3. `BOSS-R28-B3` (Track B3 — `@p2-wild-explorer`: Coupled Non-AS, Non-Cubic, Wild $\deg_Z = 4 > 3 = p$ 3-Var Surface with Multi-Component Wild Discriminant!)
- **Base Field & Parameters:** Arbitrary-rank $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_3((t)), v_t)$ ($p = 3$), arbitrary Rank-2 parameter $c \in t^2 \mathcal{O}_{K^*}$ ($v(c) = m \ge 2$ arbitrary in $\Gamma^*$).
- **Exact Equation ($n = 3$ variables $(X, Y, Z)$, wild $\deg_Z = 4 > 3 = p$, non-AS, non-cubic):**
  Set $B(X, Y) := Y - X^2$ (curved parabola) and $A(X, Y) := (X^2 + Y^2)^2 + t$, and define:
  $$F_{\mathrm{R28\text{-}B3}}(X, Y, Z) \;:=\; \bigl(Z^2 - t B(X, Y)\bigr)^2 \;+\; t^2 c^2 Z^3 \;+\; A(X, Y)\,\bigl(B(X, Y)^2 + c^2 t\bigr) \;\in\; \mathcal{O}_{K^*}[X, Y, Z].$$
- **Verified Adversarial Locks (`B3-1..4`):**
  1. **Wild Non-AS, Non-Cubic Fiber (`B3-1`):** Exact $\deg_Z = 4 > 3 = p$; symbolic `mp_diff` gives exact char-3 wild drop $\partial_Z F_{\mathrm{R28\text{-}B3}} = Z(Z^2 - t B)$ ($t^2 c^2 Z^3$ vanishes from $\partial_Z F$!).
  2. **Multi-Component Wild-Ramification Discriminant Locus (`B3-2`):** Exact symbolic 7×7 Sylvester resultant $\Delta_Z(F_{\mathrm{R28\text{-}B3}}) = \operatorname{Res}_Z(F, \partial_Z F)$ equals (up to unit sign):
     $$\Delta_Z(F_{\mathrm{R28\text{-}B3}}) \;=\; \bigl(t^2 B^2 + A(B^2 + c^2 t)\bigr) \cdot \Bigl(A^2(B^2 + c^2 t)^2 - t^7 c^4 B^3\Bigr),$$
     whose mod-$t$ reduction vanishes along the **reducible tangent-collision locus $\{Y = X^2\} \cup \{(0, 0)\}$** while coupling TWO curved base components!
  3. **100% Arbitrary-Rank Pointlessness on $\mathcal{O}_{K^*}^3$ AND Globally on $(K^*)^3$ (`B3-3`):** Because $(x^2 + y^2)^2 \equiv +1 \pmod 3$ for all $(x, y) \in \mathbb{F}_3^2 \setminus \{\mathbf{0}\}$ and $+1 + 1 = 2 \neq 0 \pmod 3$, all 4 valuation subcases (`1a, 1b, 2a, 2b`) strictly forbid cancellation, achieving exact bounded supremum $v(F) = 2 m + 2$ at $(0, 0, 0)$ vs. $2 m + 1$ along $\{Y = X^2, (X, Y) \notin \mathfrak{m}^2\}$ (`B3-4`).
- **Knockout Target for Track B3:** Construct an **exact inductive $\Phi(2) \implies \Phi(3)$ arbitrary-rank `rf_eq` certificate** (stratifying across the discriminant/parabola locus $B = Y - X^2$ and singular origin $(0, 0)$ with $O(1)$ $m$-independent complexity and ZERO $0/0$ basepoints!) + isolate the exact minimal lemma(s) required for unconditional $\Phi(n - 1) \implies \Phi(n)$!

---

## Phase B — Division-B Hostile Audit Ledger (`3/3` Tracks Sealed Clean Pass, `8/8` Catches Sealed!)

| Track | Author & Deliverables | Verifier Gate (`EXIT = 0`, `AST8 = 0`) | Verbatim Boss Knockout | Catches Raised & Sealed | Final Verdict |
|---|---|---|---|---|---|
| **B1** | `@moonshot-bee` — [LAB_R28_P1_QUARTICS_AND_D4_CLIFF.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R28_P1_QUARTICS_AND_D4_CLIFF.md) + [lab_r28_p1_quartics_and_d4_cliff.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py) (`47/47` exact links) | `s1=6 s2=4 s3=5 s4=5 total=20`, `AST8 = 0`, `BAD=[]/UNUSED=[]/DEAD={}` | **`BOSS-R28-B1` (+ `BOSS-R28-B1+`):** 7-gen formal-Rank-2 zero-basepoint cert hitting sharp $t^{11}/F$ (`9`-pt live $\mathbb{F}_5[[t]]$ audit + unbounded root mod $t^{85}$) | **`2/2` Sealed:** `R28-B1-C1` (nonstandard $\mu(F_4)$ / $\pi_B^{-1}\mathcal{O}_{K^*}^n$ box in `Cor. 1.1b(2)`), `R28-B1-C2` (header formula/docstring sync) | **CLEAN PASS** (`#532`) |
| **B2** | `@p1-ukp3-ukpn-scaling` — [LAB_R28_P1_FS2_ALGEBRAIC_SURFACE_TUBES.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R28_P1_FS2_ALGEBRAIC_SURFACE_TUBES.md) + [lab_r28_p1_fs2_algebraic_surface_tubes.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_fs2_algebraic_surface_tubes.py) (`41/41` exact links) | `s1=7 s2=5 s3=6 s4=5 total=23`, `AST8 = 0`, `BAD=[]/UNUSED=[]/DEAD={}` | **`BOSS-R28-B2` (+ `BOSS-R28-B2+`):** 1-switch blind formal-Rank-2 zero-basepoint single-eq `rf_eq` swallowing all $3^{2m+1}$ fractal balls + unbounded root mod $t^{80}$ | **`3/3` Sealed:** `R28-B2-C1` (`Thm S2` sharp $1 \le r \le m_1 - 1$ / $m_1 \nmid r$ + `1B-1` 6-tuple sync), `R28-B2-C2` (`Thm S3` pole-free $u_i \in K^*(\mathbf{X})$ vs. integral char-2 `C2` primitives), `R28-B2-C3` (`Thm S1` 0-index $G_k$, `Thm S4(2b)` deg-2 PoU, $p^{2k-1}$ ball count) | **CLEAN PASS** (`#537`) |
| **B3** | `@p2-wild-explorer` — [LAB_R28_P1_ALLN_INDUCTION_ENGINE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R28_P1_ALLN_INDUCTION_ENGINE.md) + [lab_r28_p1_alln_induction_engine.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_alln_induction_engine.py) (`36/36` start anchors valid) | `s1=6 s2=6 s3=6 s4=4 total=22`, `AST8 = 0`, `BAD=[]/UNUSED=[]/DEAD={}` | **`BOSS-R28-B3`:** 7-leaf inductive $\Phi(2) \implies \Phi(3)$ formal-Rank-2 zero-basepoint cert (`14/14` denominators nonzero at $(0, 0, 0)$!) | **`3/3` Sealed:** `R28-B3-C1` (`Thm B3-4(3)` split `(3a)/(3b)` curing $r=0$ tie & $v(N_Q) \ge m_1$ pole), `R28-B3-C2` (`Thm B3-6(B)(2)` residue-exclusion on $r_\ell = 0$ + regularized $\tilde{z}_A$ killing $\{X_1 = Y = 0\}$ `0/0` line), `R28-B3-C3` (`Thm B3-2` ceiling shift, `Lem B3-2(3)` divided-diff proof, `14/14` denom assertions) | **CLEAN PASS** (`#540`) |

### Independent Zero-Float Phase-B Catch Regressions (`verify_phase_b_catches`, `6/6` PASS)
All `6` major mathematical falsifications raised during Phase B are independently machine-verified inside [lab_r28_redteam_divb.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_redteam_divb.py#L1034-L1168):
- **`PB-B1-1` (`R28-B1-C1`):** Nonstandard Rank-2 anisotropy ceiling $\mu(F_4) = 3 v(c) \notin \Delta_1$ on $X_1^4 + c X_2^4 + c^2 X_3^4 + c^3 X_4^4$ forcing nonstandard box $\pi_B^{-1} \mathcal{O}_{K^*}^4$.
- **`PB-B2-1` (`R28-B2-C1`):** Exact counterexamples to $p \nmid r$ in `Thm S2`: root $Q = 2 c t$ at $(p=5, m_1=2, r=2)$ and Leaf-2 pole $t^{-1}$ at $(p=5, m_1=2, r=3)$ vs. sharp $1 \le r \le m_1 - 1$.
- **`PB-B2-2` (`R28-B2-C2`):** Counterexample $v(u_1) = -4 < 0$ on $\mathcal{O}_{K^*}^n$ ($p = 3, c = t^5, B = 1, Q = t^4$) + proof that char-2 `C2` primitives $E_{2, j} = u_1^j / (1 + u_1 + u_1^2)$ stay integral ($v \ge 0$) for all $v(u_1) < 0$.
- **`PB-B3-1` (`R28-B3-C1`):** Symbolic Sylvester counterexamples to weak-$\Phi$ `C4(Q/c)` lift in `Thm B3-4(3)`: unit valuation tie ($R = Y + 2$, $N_Q \equiv 3 \pmod t$) and Leaf-2 pole $t^{-1}$ ($R = Y^2 + t^3$, $v(N_Q) = 3 \ge m_1 = 2$).
- **`PB-B3-2` (`R28-B3-C2`):** Exhaustive check across $p \in \{5, 7, 11\}$ and all $\omega \in \mathbb{F}_p^\times$ that $W^3 + Q W + \omega$ has $p - 1$ zeros in $\mathbb{F}_p^2$ (ruling out 2-var `Cor. 1.8b`), plus symbolic verification that bare $Y^7 + t X_1^7$ vanishes on $\{X_1 = Y = 0\}$ while regularized $(Y X_1^6)^7 + t(X_1^7 + t^8)^7 \equiv t^{57} \neq 0$.
- **`PB-B3-3` (`R28-B3-C3`):** Verification of `Thm B3-2`'s `floor((0-1)/3) = -1` order-2 pole vs. exact ceiling shift `0`, plus `Lem B3-2(3)`'s exact $\sum \binom{a_i}{2} \le \binom{d}{2}$ bound across $d \in \{2, 3, 4\}$.

### Unified Round-28 Division-B `4/4` AST8 Gate Summary
- **Scripts Audited & Passed (`4/4`):** `lab_r28_p1_quartics_and_d4_cliff.py` (`20`) + `lab_r28_p1_fs2_algebraic_surface_tubes.py` (`23`) + `lab_r28_p1_alln_induction_engine.py` (`22`) + `lab_r28_redteam_divb.py` (`18`) = **`83` Division-B checks** (`4/4 EXIT = 0`, `4/4 STRICT_AST8 = 0/0/0/0/0/0/0/0`, `4/4 BAD_CALLS = []`, `4/4 UNUSED_DEFS = []`, `4/4 DEAD_LOCALS = {}`).
- **Workspace & Guardrail Hygiene:** `README.md`, `lean/`, `phase*/`, and `notes/` remain 100% untouched; 100% `#151`-legal, ZERO Krull, ZERO char-$p$ AKE, ZERO resolution of singularities.
