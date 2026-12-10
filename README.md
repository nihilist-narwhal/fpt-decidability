# First-Order Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — Master Dashboard

> **Goal:** Prove (or find the exact obstruction to) first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (Ax–Kochen / Ershov 1965) via model-completeness of a recursively enumerable subtheory $T \subseteq \mathrm{Th}(\mathbb{F}_p((t)), t)$ — or via a direct decision procedure.
>
> **Honest Status (2026-12-09):** Full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **OPEN**. The repository has two complementary layers:
> - **`next_phase/` (Dec 8–9 Strategic & Structural Audits — START HERE):** High-level, dimension-free, degree-free structural theorems, exact refutations of dead ends, and the sharpest live open edges (all backed by exact zero-float Python verifiers in `next_phase/scripts/` and the authoritative audit ledger in [`next_phase/SELF_AUDIT_2026-12-08.md`](next_phase/SELF_AUDIT_2026-12-08.md)).
> - **Formal Harvest Canon (`core_spine/`, `phase1_ukp2/`, `phase2_ukp3/`, `phase4_r4_cf_engine/`, `notes/`, `audits/`):** `73,380` exact zero-float `STRICT_AST8 = 0` checks across 41 independent hostile-referee audit reports closing all-degree $\mathrm{UKP}_2$ (`T17`), curve transfer (`T3`), $D$-dim `FracCore`, all-dim discrete/Hahn-discrete `(R4)`, and broad $n=2,3$ families.

---

## 0. Agent Research Prompt & Strategic Field Guide (Start Here)

If you are an AI agent or mathematician pointed at this repository to push toward **full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$** (thinking big — without getting trapped in curve-by-curve or degree-by-degree micro-cases), read this section first.

### Copy-Paste Starter Prompt for Autonomous Agents

```text
You are an autonomous research mathematician attacking the Ax–Kochen / Ershov (1965) open problem:
is Th(F_p((t)), t) decidable?

FIRST READ (in order):
1. README.md §0 (this Strategic Field Guide)
2. next_phase/SELF_AUDIT_2026-12-08.md (authoritative proved/refuted/open ledger, Addenda 1–15)
3. next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md & next_phase/FACEA_VSURF_AND_DENSITY_THRESHOLD.md
4. next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md & next_phase/NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md

OPERATING RULES:
- THINK BIG (dimension-free, degree-free, prime-free mechanisms). Do NOT chase low-degree or
  individual-curve micro-cases.
- DO NOT repeat any of the dead ends listed in README.md §0 ("Where NOT to Go").
- Distinguish strictly between: unconditional results, results conditional on Resolution of
  Singularities over F-finite fields (Theorem M), proved theorems (✅), sketches (🟡),
  refutations (❌), and open problems (❓).
- Keep the p-basis {t} intact and work intrinsically inside K_1 <= K_2 (all perfect-hull
  shortcuts have been provably closed).
- Back every algebraic identity, boundary check, and counterexample with an exact zero-float
  Python script (pure int/Fraction, `python3 -u -W error`, zero float/numpy/sympy).
- Pick ONE of the four live open edges in README.md §0 ("Where to Push") and either prove a
  clean structural theorem or construct an explicit falsifier.
```

### What We KNOW (Proved & Audited)

1. **All $d = 1$ curves are closed (`T3`, `T17-AllDeg-UKP2`, `NC-1`):**
   - Pure curve transfer $C(K_2) \neq \emptyset \implies C(K_1) \neq \emptyset$ holds for all smooth projective curves of all genera over `(A1)+(A5)` ([`next_phase/T3_AUDIT_AND_D2_FRONTIER.md`](next_phase/T3_AUDIT_AND_D2_FRONTIER.md) ✅).
   - All-degree 2-var $\mathrm{UKP}_2$ is 100% closed ([`phase1_ukp2/`](phase1_ukp2/) ✅).
   - Universal $\mathfrak{d}_{L'/K}$-independent, 100% $\lambda$-free polynomial `NC-1` (1-var Artin–Schreier non-covering) is proved with explicit computable constants $(c_0, C_0, B_R)$ across **every** finite extension $L'/K$ ([`next_phase/NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md`](next_phase/NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md) Thms 1.1–1.2 ✅).
2. **Everything without transcendence defect is closed:**
   - By `[Kuh16, Thm 1.3]` + Presburger purity, every extension without transcendence defect satisfies AKE$_\exists$ ([`next_phase/KUHLMANN_REDUCTION.md`](next_phase/KUHLMANN_REDUCTION.md) ✅).
   - By Popescu (2025), every purely transcendental immediate extension satisfies $K_1 \preceq_\exists K_1(X_1^*, \dots, X_r^*)^h$.
3. **All-dimension Dependent Defect Elimination & Immediate Cut Reduction:**
   - In any immediate extension $E^*/K_1^*$ of `(A1)`-fields ($p$-basis $\{t\}$), passing to the $\lambda$-closure $F_\lambda = K_1^*\langle X^* \rangle_\lambda \subseteq E^*$ satisfies $E^* \cap ((F_\lambda^h)^{\mathrm{perf}})^h = F_\lambda^h$, eliminating **100% of dependent defect in all dimensions** and leaving purely **independent Artin–Schreier defect** ([`next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md`](next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md) Thm 2.2 ✅).
   - Smooth polar hypersurfaces ($\nabla \bar{Q}(\bar{x}^*) \neq 0$) and all countable-cofinality cuts ($\Lambda = \mathbb{Z}$, $\Lambda = \gamma_0 + \mathbb{Z}$) are eliminated in all dimensions $r \ge 1$ ([`next_phase/FACE_B_AS_DISSOLUTION.md`](next_phase/FACE_B_AS_DISSOLUTION.md) Thms 1–2' & $\aleph_1$-saturated pairs ✅).
4. **What Resolution of Singularities over F-finite fields (Theorem M) gives immediately (conditional on RoS):**
   - Closes **Pillar 2 (`(R4)_D`)** in all dimensions and decides $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ (ADF Cor. 1.6) + $\mathrm{Th}_{\forall_1\exists}(\mathbb{F}_p((t)), v_t)$ without $t$ ([`next_phase/ROS_TO_FULL_THEORY.md`](next_phase/ROS_TO_FULL_THEORY.md) ✅).
   - Reduces full decidability via `L12` ([`next_phase/ROUTE_A_BRIDGE.md`](next_phase/ROUTE_A_BRIDGE.md)) to **model-completeness of any r.e. $T \subseteq \mathrm{Th}(\mathbb{F}_p((t)), t)$** on **projective regular** varieties (without needing $\mathbb{F}_p(t)^h \models T$).
   - **All-Dimension $\mathrm{Th}_{\forall\exists}$ Transfer & Track 3A(b) Closure (Thm 5):** Uniform F-finite Resolution in $\lambda$-families + compactness of $\mathbb{P}^N(K)$ + density of $\mathbb{F}_p[t]^h$ in every $\lambda$-stratum proves **$\mathrm{Th}_{\forall\exists}(\mathbb{F}_p(t)^h, v_t, t) = \mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), v_t, t)$** in all dimensions and makes **$\mathrm{Th}_{\exists\forall}(\mathbb{F}_p((t)), v_t, t)$ r.e. (semi-decidable)** ([`next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md`](next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md) §4 ✅).
5. **Exact Face A Compression Mechanism & Phase Transition at $d = 2$:**
   - Wild $\Theta(\log_2 v(a))$-peeling surfaces mod $S_2$, the pure AS Tate genus-change curve $Y^2 + Y = \frac{1}{a(X^2+t)} + 1$, and the 2-var pure AS wild surface $V_a^{\mathrm{surf}} : Y^2 + Y = \frac{1}{a((X_1^2 + t X_1)^2 + t(X_2^2 + t)^2)} + 1$ **all compress** into uniform $O(1)$ bounded-degree `(A1)`-valid existential obstruction certificates ([`next_phase/TRACK3A_AND_FACEA_FALSIFY.md`](next_phase/TRACK3A_AND_FACEA_FALSIFY.md), [`next_phase/FACEA_VSURF_AND_DENSITY_THRESHOLD.md`](next_phase/FACEA_VSURF_AND_DENSITY_THRESHOLD.md) ✅).
   - Compression of $V_a^{\mathrm{surf}}$ (and coupled non-additive $Q_C$) is governed by **critical codimension density $\rho(Q) \le \frac{1}{2}$**, and **breaks sharply at $\rho > \frac{1}{2}$** on $V_a^{(Q_8)}$!

### Where NOT to Go (Provably Dead, Refuted, or Obstructed Routes)

Save yourself weeks — **do not** attempt any of the following:
- **❌ Direct port of the perfect-hull fibration proof (`Section 7` / Route B) to $d \ge 2$:** Provably blocked by two independent walls: (1) `NB-1a` is false (`x^q + t y^q + t^2`) and Tate genus change / polar divisors force inseparable marks (`IP-1`), whose hole radius $\mu(a)$ raises $\mathrm{trdeg}$ (`C8`); (2) in purely immediate extensions, $[\Gamma_{A' E_1}:\Gamma_{A'}] = d(A'/A)$ collapses `PU-1` identically into `AM-1` under transcendence defect $1$ ([`next_phase/NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md`](next_phase/NC1_LAMBDA_FREE_AND_ROUTE_B_VERDICT.md)).
- **❌ Algebraic perfect hull $(K_1^*)^{\mathrm{perf}} = \bigcup_{n \in \mathbb{N}} (K_1^*)^{1/p^n}$ as a model of $T_{\mathrm{mc}}$:** Refuted by $\sigma_{\mathrm{peel}} :\equiv \forall x\,\exists y\,(v(x - \wp(y)) \ge -v(t))$ at $x = s^{-1}$ ($v(s) > \mathbb{Z}, p \nmid v(s)$), and its coarsening $((K_1^*)^{\mathrm{perf}}, w)$ is **not** tame ([`next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md`](next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md) Thm 2.1).
- **❌ Elementary ultrapower perfect-hull pair $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$ for descent:** Airtight Catch-22 — even though $F_1^* \preceq F_2^*$, $F_1^* \cap K_2^* = K_1^*$, and $(F_1^*, w)$ is tame, smooth AS curves ($Z^p - \pi^{p-1} Z = t X^p + \pi^p$, $W^2 + W = t(U + t^2 U^3)^2 + 1$) already have $V(\mathcal{O}_{F_1^*}) \neq \emptyset$ while $V(K_1^*) = \emptyset$, and lifting non-elementary $K_1 \subseteq K_2$ to a pair presupposes the transfer sought ([`next_phase/ULTRAPOWER_PAIR_DESCENT_AUDIT.md`](next_phase/ULTRAPOWER_PAIR_DESCENT_AUDIT.md)).
- **❌ `{t}`-Cartier normal form over wildly ramified $L'/K$ ($p \mid e$):** Refuted by $A(x) = t^{2s+1} y x^2$ over $y^2 + y = t^{-(4s+3)}$ (cutoff $s + 1 = \mathfrak{d}/4 \to \infty$ yet exact image dim $= 1$; use Frobenius-power collapse $C_m = \sum c_{p^k m}^{p^{d_m - k}}$ instead; [`next_phase/HOSTILE_AUDIT_DEC09_SWARM.md`](next_phase/HOSTILE_AUDIT_DEC09_SWARM.md)).
- **❌ Pure `(A1)` alone, or constant congruence-ball Hensel covers for Track 3A(a):** `(A1)` alone fails immediate $\exists$-closedness (Kuhlmann 2001); constant Hensel covers fail even when $V_a(K) \neq \emptyset\;\forall a \in R$ (cubic surface $x^3 + t y^3 + t^2 z^3 + t x y z = a$; [`next_phase/TRACK3A_AND_FACEA_FALSIFY.md`](next_phase/TRACK3A_AND_FACEA_FALSIFY.md) Thm 1.1).
- **❌ Direct Christol / Cartier-finiteness or Pheidas height encodings to separate $R_0$ from $R$:** Every infinite $\exists$-definable subset of $K$ in $\mathcal{L}_{\mathrm{val},\lambda}(t)$ has cardinality $2^{\aleph_0}$ ([`next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md`](next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md) Thm 2).
- **❌ Naive Temkin Weil-restriction polydisc descent ($\mathbb{A}^{d p^e}$) or global/stratum-local linear dual multipliers at $d \ge 2$:** Denominator clearing relocates high-$w(J)$ singularities (`TRAP 32-EXCEPTIONAL-POLAR-LOCUS`); linear dual multipliers collapse to $0$ on $V_a^{\mathrm{surf}}$ ([`next_phase/FACEA_VSURF_AND_DENSITY_THRESHOLD.md`](next_phase/FACEA_VSURF_AND_DENSITY_THRESHOLD.md) §2).
- **❌ Coarsening by $\mathbb{Z}$ + naive AKE$_\exists$ for imperfect residue fields, or naive pumping on Frobenius-descent automata (`E2_PUMPING.md`):** Both explicitly refuted.

### Where to Push (The Four Sharpest Live Open Edges)

Every remaining path must work **intrinsically inside $K_1 \subseteq K_2$ with the $p$-basis $\{t\}$ intact**:

1. **Edge 1 — Track 3A(a): Positive r.e.-ness of $\forall a \in \mathbb{F}_p[[t]]\, V_a(\mathbb{F}_p((t))) \neq \emptyset$ under RoS (Closest Landmark Theorem!):**
   - Since **Track 3A(b) is now 100% CLOSED under RoS** ([`next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md`](next_phase/TRACK3A_ALLDIM_FORALL_EXISTS.md) Thm 5), proving positive semi-decidability of $\forall a \in R\, V_a(K) \neq \emptyset$ (for just **one** universal quantifier!) immediately decides **all of $\mathrm{Th}_{\forall\exists}(\mathbb{F}_p((t)), v_t, t)$** (via the 2025 Cambridge Core theorem).
   - Constant Hensel covers fail at singular boundaries (e.g. $x^3 + t y^3 + t^2 z^3 + t x y z = a$), where **definable value-group-coset rescaling** ($a = t^r u^3 \varepsilon$) succeeds. **Sharp question:** Does every true $\forall a \in R\, V_a(K) \neq \emptyset$ admit a finite computable cover by definable rescaling / resolution charts across $\lambda$-stratum boundaries?
2. **Edge 2 — Face A / Face B Fusion: All-$p$ Exact $Y$-Elimination vs. Three Structural Engine Breaks:**
   - **What is now PROVED across all primes $p \ge 2$ & all dimensions $r \ge 1$ ✅:**
     - **Universal Exact $Y$-Elimination & 2nd Cartier Peel** ([`next_phase/ALLP_YELIM_AND_FACEB_FUSION.md`](next_phase/ALLP_YELIM_AND_FACEB_FUSION.md) Thm 1.1 & Cor 1.2 ✅): For **all** $p \ge 2$, **all** $r \ge 1$, and **both $p \nmid d$ and $p \mid d$**, $t$-skew-circulant Cartier splitting ($\det M_Q = Q_{\mathrm{unit}}$) eliminates $Y$ and drops pole depth $p d \to \le pm \to \le m$, fusing with **Upgraded Finite-Gradient Dissolution** (Thm 2.1) to dissolve **all** finite-gradient singular poles ($\nabla \bar Q = 0$ with $v(\partial_{x_i} Q) < (p-1)d$) and variable-separated / subcritical inseparable poles (Thm 2.2).
     - **100% $\exists$-Compression of all three single-anchor / zero-overlap supercritical $d=2$ walls ✅:** $B_{\mathrm{top}}^{(Q_8)}$ ([`FACEA_Q8_NONLINEAR_COMPRESSION.md`](next_phase/FACEA_Q8_NONLINEAR_COMPRESSION.md)), $V_a^{(A_8)}|_{M=1}$ via Zero-Gap Rescaled Fredholm Duality ([`FACEA_A8_M1_CARTIER_COLLAPSE.md`](next_phase/FACEA_A8_M1_CARTIER_COLLAPSE.md)), and $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$ ([`FACEA_B8_K2_BRANCHING_COLLAPSE.md`](next_phase/FACEA_B8_K2_BRANCHING_COLLAPSE.md)), ruling out immediate-extension counterexamples on all three.
   - **Exact surviving structural walls (`FACEA_OVERLAP_NONADD_COUPLED_WALLS.md` & `ALLP_YELIM_AND_FACEB_FUSION.md` Thm 2.2) ❓:**
     1. **Tier 1 (Total 3-Engine Break — Coupled 2-Stage Cubic-Feedback Surface):** $V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$ ($Y_1^2+Y_1 = \frac{1}{a A_8}+1,\; Y_2^2+Y_2 = t^3 Y_1^3 + 1$) keeps unique shell $k = v(B_1)+1$ and empty $\mathcal{L}_1$, yet breaks Exact $Y$-Elimination, doubles precision $8k+3 \to 16k+2$, and injects quadratic negative poles $-(4k-4)$ killing Fredholm duality!
     2. **Tier 2 (Non-Additive Single-AS Break):** $V_a^{(M_8)}|_{M=1}$ ($M_8 = X_1^4 + t X_2^8 + t^3 X_1^2 X_2^4$, $|S_{19}|/|\mathrm{span}| = 7/16$) 100% fools linear-span Fredholm duality (`32/32`) and breaks half-depth anchor localization at constant depth $4$ ($v(A_1)=1$) and depth $k+2$ ($v(A_1)=2k$).
     3. **Tier 3 (Unbounded Multi-Stratum Overlap Break):** $V_a^{(A_8)}|_{M=5}$ (and $M=3$) sustain proved infinite non-open towers with all $0 \le k \le v(C_0)-1$ simultaneously active & overlapping, breaking single-stratum duals.
     4. **Face B Multi-Layer Shift Stall:** $Z^p - Z = H_0/s_0 + \sum_{e\ge 1} H_e^{p^e}/s_e$ stalls single coordinate shifts at $\beta_e \ge p^e\beta_0 - (p^e - p)d_1$ ($Q = X_1^4 + t X_2^4$ with $P = A_0^2$, Round 4 of $B_8^{\mathrm{hom}}$).
3. **Edge 3 — Pure `(A1)+(A2)` vs. Missing Geometric Axioms (`Kuhlmann OP 13`) + Cross-Section `(Q1)`/`(Q2)` on Full $M$:**
   - Even at $r = 1$, pure `(A1)+(A2)` stalls at Boundary 1 on $Z^2 - \pi Z = \pi(u^2 + u^3) + c_0$ (infinite peeling tower degenerating to supersingular $Y^2 + Y = V^3 + V^2 + \bar{c}$; [`next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md`](next_phase/IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md) §1.3). Determine whether `(A1)+(A2)` closes this without `(A5)`, and resolve whether **cross-section** $M = \overline{K_1(\chi(\Gamma_{E_1}))} \cap E_1$ ($\chi(1) = t$) satisfies `(Q1)`/`(Q2)` (completing the reduction of cofinal embeddings to purely immediate extensions).
   - At $r \ge 2$, the core valuation-theoretic wall is **independent Artin–Schreier defect** over $\aleph_1$-saturated immediate pairs $(E^*, K_1^*)$ (after Theorem 2.2 kills all dependent defect).
4. **Edge 4 — Unconditional Existential Decidability (Without Assuming RoS):**
   - Independent of the Bhatt–Kollár Lean RoS audit: the **Minimal-Order Problem `(MO)` / Linear Bound Conjecture `(LBC)`** ([`next_phase/STRATEGY_PIVOT_MO.md`](next_phase/STRATEGY_PIVOT_MO.md), [`next_phase/FROBENIUS_DESCENT_LBC.md`](next_phase/FROBENIUS_DESCENT_LBC.md)) and Pillar 2’s surviving rank-1 $\mathbb{Z}[1/p]$ `INFINITE-UNFOLDING-STALL` ([`phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md`](phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md)).

---

## 1. Where Everything Stands at a Glance (Pillar 1–2 Formal Canon, Referee-Verified Only)

> **Historical Canon Summary (2026-12-07, Swarm 2 Round 32):** `73,380` exact zero-float `STRICT_AST8 = 0` checks across 41 independent hostile-referee audit reports (`0` surviving `[Gap]`/`[False]`/`[Overclaim]`, `100%` `#151`-compliant), closing all-degree $\mathrm{UKP}_2$, $D$-dim `FracCore`, all-dim discrete/Hahn-discrete `(R4)`, and broad $n=2,3$ and Pillar 2 families prior to the Dec 8–9 structural pivot in `next_phase/`.

| Pillar / Phase | Target | Independently Audited `[Proved]` | Exact Remaining Core (`[Open]` / `[False]` Refuted) | Key Entry Doc |
| :--- | :--- | :--- | :--- | :--- |
| **Core Spine & `F4` Bridge** | Foundational axioms `A1–A5`, `L1–L4`, `T1–T16`, `P17–P18`, `F1–F4` | **`F4` `[Proved]`:** `(A1)–(A4)` descend to $(E = K_2 w, \bar v_2)$ (`(A5)` lower-field-only). **`Thm. S1/S2` & `Thm. HP-3` `[Proved]`:** Exact all-dim guard elimination, Non-Cofinal `(R4)` Bridge (**unconditional for $D \le 3$** via CP), and global All-$D$ Bridge $\mathcal{H}_D^{\mathrm{cof}} \iff \mathrm{UKP}_{D+1}$. | `E \|= (A5)` `[Open]`; `(R4)` vacuous on cofinal rank-$\ge 2$ embeddings (`Thm. S2`); `T2(3)` audited `[Overclaim]`. | [`core_spine/CORE_SPINE_T1_TO_T16.md`](core_spine/CORE_SPINE_T1_TO_T16.md) · [`phase2_ukp3/SURFACE_TRANSFER_AND_A5_DIM2.md`](phase2_ukp3/SURFACE_TRANSFER_AND_A5_DIM2.md) · [`phase2_ukp3/HALF_PREC_T1_AND_ALLN_BRIDGE.md`](phase2_ukp3/HALF_PREC_T1_AND_ALLN_BRIDGE.md) |
| **Pillar 1 · Phase 1 (`T17`, $\mathrm{UKP}_2$)** | All-degree 2-var bounded transfer on smooth curves | **100% CLOSED & AUDITED `[Proved]` (`varprec`, `t17_closure`, `r3_alldeg_ukp2`):** **`Master Corollary T17-AllDeg-UKP2`** closes **ALL $d \ge 1$**, **ALL $p \ge 2$**, **ALL smooth curves**, **arbitrary rank** inside $T_{\mathrm{imp}}$. | **NONE — Phase 1 (`T17`, All-Degree $\mathrm{UKP}_2$) is 100% CLOSED!** | [`phase1_ukp2/T17_DEGP2_AND_DEG8_CLOSURE.md`](phase1_ukp2/T17_DEGP2_AND_DEG8_CLOSURE.md) · [`phase1_ukp2/T17_VARPREC_REPAIR.md`](phase1_ukp2/T17_VARPREC_REPAIR.md) |
| **Pillar 1 · Phase 2 (`T18`, $\mathrm{UKP}_3$)** | Conditional $\mathrm{UKP}_2 \implies \mathrm{UKP}_3$ (3-var Artin–Schreier & 2-folds) | **Audited `[Proved]` (R3–R30, & R32 `H1` `39` + `H2` `107` + `8` audit checks = `+154`!):** **UNCONDITIONAL ALL-$p \ge 5$ $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le 2p-1, p) < \infty$** (monic & non-monic, pure `(A1)+(A2)`) + **Wall `W2` smashed through $d \in \{2p, 2p+1\}$ mod ONLY `W1`**; **complete pure `(A1)+(A2)` downgrade** (ZERO $T_p$!) + **UNCONDITIONAL ALL-$p \ge 2$ $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le \max(p, 3), p) < \infty$** (incl. non-monic char-2/3 cubics!); **UNCONDITIONAL ALL-TAME-DEGREE 2-var $\Psi_{\mathrm{box}}^{\mathrm{div}(m)}(2, d < p, p) < \infty$** (all odd $p \ge 3, d < p, p \nmid m$); Toric Catalan-Tower all-tame $1 \le m < p$ arbitrary $D \ge m$; universal all-$p^e$ single-`C4` master + Wall `W1` Tier-1 closure + char-3 $J=6$; plus R30 (`S5`/`S7`, `FS-2`, `(A1)+(A2) |- MIN-MAXVAL`, `(LFT)`), R27, R24–R11 canon. | **Audited Obstructions:** `Prop. 5b` `F_esc3` global escape, `Obs S2` $\omega_1$-chain, naive `LEMMA-I` refutation, `ZERO-AT-INFINITY`, `TAME-CONTAINS-WILD`, `TILT-LOSS`, `R2-MULTP`, `KATO-LOG`, `A6-FALS`, `CE1`/`CE2`. **Exact Final `[Open]` P1 Formal Wall (2-Var):** Coupled wild-on-wild `W1-Obs-1..3` (`W1-Obs-1` & char-2 Regime-I $m_+ = 2$ cracked in R32 `lab/`!), `Obs-W2-Ann` / `Obs-Cat-Wild` ($D \ge 2p+2$, cracked/reduced to All-$p^e$ in R32 `lab/`!), & char-2 Regime-III lacunary deg-4 (`Prop. A3-5(2)`). | [`phase2_ukp3/UNCONDITIONAL_PHI2_2P_SMALLP_AND_WILD_FRONTIER.md`](phase2_ukp3/UNCONDITIONAL_PHI2_2P_SMALLP_AND_WILD_FRONTIER.md) · [`phase2_ukp3/ALLN_LFT_TAME_PSI2_AND_3VAR_CUBICS_QUARTICS.md`](phase2_ukp3/ALLN_LFT_TAME_PSI2_AND_3VAR_CUBICS_QUARTICS.md) · [`phase2_ukp3/SATURATION_LFT_PHI2_P5_AND_QUARTICS.md`](phase2_ukp3/SATURATION_LFT_PHI2_P5_AND_QUARTICS.md) |
| **Pillar 1 · Phase 3 (`T19`, $\mathrm{UKP}_n$)** | Master induction $\mathrm{UKP}_{n-1} \implies \mathrm{UKP}_n$ ($n \ge 3$) | **Audited `[Proved]`:** **All-$n$ `(LFT)` Pigeonhole Cycle-Syzygy** directly inside `(A1)+(A2)` + **`Obs N3-1` Codim-$r$ CI Tubes** (zero-denom Schur/Hessian + lex $(M_0, \dim Z_{\Delta_1})$) + **`Obs N3-2` Projective Singular-Subvariety Tubes** + **`Obs N3-3` Mixed-Cone Hyperplane Tubes** (coset-tracked $-a_2 M_0 \rho$); **UNCONDITIONAL ALL-$Z$-monic 3-var cubics** (all $p \ge 5$, arbitrary $\deg Q$) + unit-lead 3-var quadratic fibers + small-$p \in \{5,7,11,13\}$ ternary quartics; plus R30 (`(A1)+(A2) |- MIN-MAXVAL`, sharp quartics $p \ge 17 / p \ge 7$), R27 (all-$n$ quadratics/cubics), `Thm. D-FracCore` (100% `Core II` ALL $D \ge 1$), & `MULTIVAR-C2-ANISO-INVERSION`. | **Exact Surviving All-$D$ Formal Cliff (`[Open]`):** `Obs CI-N2` & `Obs N3-2b` (smashed in R32 `M3` `lab/`, isolating `Wall T-1` $(n-1)$-var $\Psi$ & `Wall T-2` Whitney-umbrella cascades!), `Prop 3.2` 3-var quartics, & general wild $d \ge p$ in $n \ge 3$ (first 3-var wild $d=p$ bridge + 2D Helly LP-Duality landed in R32 `M4` `lab/`!). | [`phase2_ukp3/ALLN_LFT_TAME_PSI2_AND_3VAR_CUBICS_QUARTICS.md`](phase2_ukp3/ALLN_LFT_TAME_PSI2_AND_3VAR_CUBICS_QUARTICS.md) · [`phase2_ukp3/SATURATION_LFT_PHI2_P5_AND_QUARTICS.md`](phase2_ukp3/SATURATION_LFT_PHI2_P5_AND_QUARTICS.md) · [`phase2_ukp3/CURVE_TUBULAR_AND_DDIM_FRACCORE.md`](phase2_ukp3/CURVE_TUBULAR_AND_DDIM_FRACCORE.md) |
| **Pillar 2 · Phase 4 (`BQ-w` / `(R4)` dim 4 & All-Dim)** | Smooth $d$-fold $W(K_2) \neq \emptyset \implies W(E_0) \neq \emptyset$ (uniform over large $E_0$) | **Audited `[Proved]` (R1–R24, & R27 `H2-A` `82` + `H2-B` `30` + `16` audit checks = `+128`, `100% #151`-compliant!):** **100% of ALL Higher-Rank ($\operatorname{rank} \ge 2$) 4-Folds over EVERY Perfect Large $E_0$ (ZERO exceptions!)**, 100% of $\operatorname{rank} \ge 4$ & $r_0 = 3$ over imperfect $E_0$, `NEWTON-VERTEX-PM-DICHOTOMY`, `PM-TORIC-HENSEL`, `NON-MONOMIAL-CURVE-POLE-SHIFT`, `GLOBAL-KEY-POLY-3FOLD-DESTRUCTION`, `TORIC-TRANSLATION-FACE-SHATTER`, `CARTIER-FACE-LOCUS-UNFOLDING`, 1-var `BALANCED-RAY-HENSEL-FACE-SHATTER`, Fractional Quadric Cremona Shatter, `RATIONAL-INDEPENDENCE-AUTOMATIC-KILL`, `FINITE-T-CARTIER-ORBIT-SUM-BYPASS`, `OUTSIDE-BALL-AS-WINDOW-JUMP`, `WILD-POLE-AS-CURVE-EXIT`, & all `17/17` R24–R26 Bosses; plus R24 `LAYER10_STASIS_SHATTER_AND_ADF_DEFECTLESS.md`, R22 `DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md`, & R11–R20 canon. | **Audited Obstructions:** `DEFECTLESS-ADF-EMBEDDED-DEFECT-OBSTRUCTION`, **`INFINITE-UNFOLDING-STALL`**, `TORIC-MONOMIAL-CREMONA-INVARIANCE`, `GREENBERG-ARCHIMEDEAN-GAP-OBSTRUCTION`, `CARTIER-NONZERO-SLOT-STASIS`, `PERFECT-HULL-DEFECT-CREATION-OBSTRUCTION`, `KAPLANSKY-HENSEL-RIGIDITY`, `MJ-2.3/6.2/5`, `AM-6`, `CR-Fals`, `DCI-DECOUP-CRIT`. **Exact Surviving `[Open]` Formal Bedrock (`#151`-compliant):** Rank-1 non-discrete $\mathbb{Z}[1/p] \subseteq \Gamma_{w_F}$ infinite-unfolding stall + 4 Rank-2 / 1 Rank-3 imperfect-base transcendental-Cartier-noise profiles. | [`phase4_r4_cf_engine/HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md`](phase4_r4_cf_engine/HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md) · [`phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md`](phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md) · [`phase4_r4_cf_engine/LAYER10_STASIS_SHATTER_AND_ADF_DEFECTLESS.md`](phase4_r4_cf_engine/LAYER10_STASIS_SHATTER_AND_ADF_DEFECTLESS.md) |
| **Lean 4 (`CFSpine`)** | Formalization of proved spine (Lean/Mathlib 4.36) | **PAUSED** (10 sorry-free modules built; paused until end-to-end proof path is locked in) | Resume once core path is proved (or formalize standalone All-Degree $\mathrm{UKP}_2$ / $D$-Dim `FracCore` — `PaperLib` in `google-deepmind/formal-papers` has strong reusable primitives) | [`lean/HANDOFF.md`](lean/HANDOFF.md) |

---

## 2. Clean Directory Map

```text
fpt-decidability/
├── README.md                                  # Master Dashboard + §0 Agent Research Prompt & Strategic Field Guide
├── next_phase/                                # START HERE: Dec 8–9 structural audits, SELF_AUDIT ledger, & scripts/
├── AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md   # Full Pillar 1 spine, §5 Graveyard Rules #1–#13, & Roadmap
├── core_spine/                                # Foundational T1–T16, L4/P17/P18 addendum, & Launchpad Audit
├── phase1_ukp2/                               # COMPLETE Phase 1 (T17) All-Degree UKP_2 proof papers
├── phase2_ukp3/                               # Active Phase 2 (T18) & Phase 3 (T19) scaling proof papers
├── phase4_r4_cf_engine/                       # Active Phase 4 (BQ-w / R4 / HC-J / FB-1 / KDE-1 / CF) papers
├── lean/                                      # Standalone Lake project (CFSpine, Lean 4.36, 0 sorry, PAUSED)
├── notes/                                     # Standalone strict AST-zero Python verifiers, R14–R32 audits & checks
├── audits/                                    # Independent hostile-audit ledgers (22 R1–R11 + 19 R14–R32 in notes/)
├── lab/                                       # Exploratory computational lab scripts & reports (R2, R4–R38)
└── archive/                                   # Wave 1–43 campaign summaries, old handoffs, & chat transcripts
```

---

## 3. Active Verification Suite (`notes/`, All `STRICT_AST8 = 0`, `EXIT = 0`, Total = `73,380`)

- **Swarm 2 Round 32 Pillar-1 Grand R30–R31 Audited Formal Harvest Verifiers (`154` exact zero-float checks — 2/2 Permanent Monographs Signed Off, 5/5 Harvest Catches Sealed, 0 Regressions across 35 Historical Catches & 10 Sealed Labs):**
  - **Phase 2–3 Paper 1 (Unconditional All-$p \ge 5$ $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le 2p-1, p) < \infty$, Wall `W2` Smashed Through $2p+1$ Mod `W1`, Complete `(A1)+(A2)` Downgrade + All-$p \ge 2$ $\deg_Y \le \max(p, 3)$, Toric Catalan-Tower All-Tame, Universal All-$p^e$ Single-`C4` Master, & Wall `W1` Tier-1):** [`verify_p1_phi2_2p_smallp_wild.py`](notes/verify_p1_phi2_2p_smallp_wild.py) (`39`, audit: [`audit_swarm2_r32_p1_phi2_2p_smallp.md`](notes/audit_swarm2_r32_p1_phi2_2p_smallp.md))
  - **Round 32 Division-A Hostile Audit Suite:** [`audit_swarm2_r32_diva_checks.py`](notes/audit_swarm2_r32_diva_checks.py) (`4` independent catch regressions & raw Boss root checks across `H1`)
  - **Phase 2–3 Paper 2 (Unconditional All-Tame 2-Var $\Psi_{\mathrm{box}}^{\mathrm{div}(m)}(2, d < p, p) < \infty$, All-$n$ `(LFT)` Pigeonhole Cycle-Syzygy + `Obs N3-1..3` Smashed, Unconditional All-$Z$-Monic 3-Var Cubics, & Small-$p$ Ternary Quartics):** [`verify_p1_alln_lft_psi2_3var.py`](notes/verify_p1_alln_lft_psi2_3var.py) (`107`, audit: [`audit_swarm2_r32_p1_alln_lft_3var.md`](notes/audit_swarm2_r32_p1_alln_lft_3var.md))
  - **Round 32 Division-B Hostile Audit Suite:** [`audit_swarm2_r32_divb_checks.py`](notes/audit_swarm2_r32_divb_checks.py) (`4` independent catch regressions & falsifiers across `H2`)

- **Swarm 2 Round 30 Pillar-1 Grand R27–R29 Audited Formal Harvest Verifiers (`83` exact zero-float checks — 2/2 Permanent Monographs Signed Off, 6/6 Harvest Catches Sealed, 0 Regressions across 35+ Historical Catches & 13 Sealed Labs):**
  - **Phase 2–3 Paper 1 (Algebraic Weierstrass Tubes $m_Q = 1, 2, 3$, Non-Birational $S_5 / S_7$ 2-Var & 3-Var Closure, & `FS-2` / `W30-Fractal` 1-Switch 2D Surface Closure):** [`verify_p1_tubes_s5_fs2.py`](notes/verify_p1_tubes_s5_fs2.py) (`24`, audit: [`audit_swarm2_r30_p1_tubes_s5_fs2.md`](notes/audit_swarm2_r30_p1_tubes_s5_fs2.md))
  - **Round 30 Division-A Hostile Audit Suite:** [`audit_swarm2_r30_diva_checks.py`](notes/audit_swarm2_r30_diva_checks.py) (`9` independent checks & catch regressions across `H1`, `A1`, `A2`)
  - **Phase 2–3 Paper 2 ($\aleph_1$-Saturation `(LFT)` & `(A1)+(A2) |- MIN-MAXVAL` `F4`-Descent, Unconditional $\Phi^{\mathcal{O}}_{\mathrm{monic}}(2, 5, 5) < \infty$, 1-Var $\Psi_{\mathrm{box}}^{\mathrm{div}(m)}$ & Depressed Cubics, All-$n$ Induction `LEMMA-I..III`, & Sharp Quartics $p \ge 17 / p \ge 7$ + $\deg_Y = 4$ Lift):** [`verify_p1_lft_phi2_p5_quartics.py`](notes/verify_p1_lft_phi2_p5_quartics.py) (`46`, audit: [`audit_swarm2_r30_p1_lft_phi2_p5_quartics.md`](notes/audit_swarm2_r30_p1_lft_phi2_p5_quartics.md))
  - **Round 30 Division-B Hostile Audit Suite:** [`audit_swarm2_r30_divb_checks.py`](notes/audit_swarm2_r30_divb_checks.py) (`4` independent catch regressions & falsifiers across `H2`)

- **Swarm 2 Round 27 Grand R24–R26 Audited Formal Harvest Verifiers (`364` exact zero-float checks — 4/4 Permanent Monographs Signed Off, 12/12 Harvest Catches Sealed, 0 Regressions across 43 Historical Catches):**
  - **Phase 2–3 Paper 1 (Unconditional $\Phi(2, d, p) < \infty$ for Tame, All AS, $\deg_Y \le 2$, & Deg-3 Curves; All-$p$ Anisotropic Forms; Non-Const-$S$ ASW):** [`verify_p1_uncond_phi2_asw.py`](notes/verify_p1_uncond_phi2_asw.py) (`176`, audit: [`audit_swarm2_r27_p1_uncond_phi2.md`](notes/audit_swarm2_r27_p1_uncond_phi2.md))
  - **Phase 2–3 Paper 2 (Dimension-Free All-$n$ Quadratics, Global & Bounded Cubics, Weighted-Global $R_\gamma[\mathbf{X}]$, & Cubic-Base 3-Var Wild AS):** [`verify_p1_alln_cubics_as3.py`](notes/verify_p1_alln_cubics_as3.py) (`52`, audit: [`audit_swarm2_r27_p1_alln_cubics_as3.md`](notes/audit_swarm2_r27_p1_alln_cubics_as3.md))
  - **Round 27 Wing-A Hostile Formal Audit Suite:** [`audit_swarm2_r27_p1_checks.py`](notes/audit_swarm2_r27_p1_checks.py) (`8` independent checks & falsifiers across `H1-A` & `H1-B`)
  - **Phase 4 Paper 3 (100% Perfect-Base Higher-Rank 4-Folds, Imperfect Rank Reduction, $p \mid m$ Toric Hensel, & Global Key-Poly Exit):** [`verify_p2_higher_rank_pm.py`](notes/verify_p2_higher_rank_pm.py) (`82`, audit: [`audit_swarm2_r27_p2_higher_rank_and_pm.md`](notes/audit_swarm2_r27_p2_higher_rank_and_pm.md))
  - **Phase 4 Paper 4 (Face-Collision Unfolding, Fractional Quadric Cremona Shatter, Rational-Independence Kill, & ADF $v_t$-Cartier Bypass):** [`verify_p2_face_cremona_adf.py`](notes/verify_p2_face_cremona_adf.py) (`30`, audit: [`audit_swarm2_r27_p2_face_cremona_adf.md`](notes/audit_swarm2_r27_p2_face_cremona_adf.md))
  - **Round 27 Wing-B Hostile Formal Audit Suite:** [`audit_swarm2_r27_p2_checks.py`](notes/audit_swarm2_r27_p2_checks.py) (`16` independent checks & falsifiers across `H2-A` & `H2-B`)

- **Swarm 2 Round 24 Unified R22+R23 Audited Formal Harvest Verifiers (`206` exact zero-float checks — 2/2 Clean Sign-Off, 4/4 catches sealed):**
  - **Phase 4 (Layer-10 Stasis Shatter, Defectless ADF Coarsenings, Selective Cartier Drop, & All-Rank Sharp Hensel Window):** [`verify_p2_layer10_adf.py`](notes/verify_p2_layer10_adf.py) (`66`, audit: [`audit_swarm2_r24_p2_layer10_adf.md`](notes/audit_swarm2_r24_p2_layer10_adf.md) — `0` catches on first audit!)
  - **Phase 2–3 (Case Z2 Uniformity, `Non-Peelable Anchor Drop`, All-Dim Multivariate `C2` Inversion, & Non-Quadratic $n = 3$ Surfaces):** [`verify_p1_casez2_multivar_c2.py`](notes/verify_p1_casez2_multivar_c2.py) (`123`, audit: [`audit_swarm2_r24_p1_casez2_multivar.md`](notes/audit_swarm2_r24_p1_casez2_multivar.md))
  - **Round 24 Hostile Formal Audit Suite:** [`audit_swarm2_r24_checks.py`](notes/audit_swarm2_r24_checks.py) (`17` hostile checks & exhaustive `3,011`-case `Non-Peelable Anchor Drop` verification across `H1` & `H2`)

- **Swarm 2 Round 22 Audited Formal Harvest Verifiers (`162` exact zero-float checks — 2/2 Clean Sign-Off, 2/2 catches sealed):**
  - **Phase 4 (All-Dim Discrete & Hahn-Discrete `(R4)` Closure, Tropical Cone Replacement, & 8-Layer Hybrid Engine):** [`verify_p2_discrete_r4_hahn.py`](notes/verify_p2_discrete_r4_hahn.py) (`60`, audit: [`audit_swarm2_r22_p2_discrete_r4.md`](notes/audit_swarm2_r22_p2_discrete_r4.md))
  - **Phase 2–3 (Zero-AKE Coarsening Inheritance, 1-Var Uniformity Across Coarsenings, & Conjugate Trace-Norm Split):** [`verify_p1_coarsening_conj_split.py`](notes/verify_p1_coarsening_conj_split.py) (`92`, audit: [`audit_swarm2_r22_p1_coarsening_conj.md`](notes/audit_swarm2_r22_p1_coarsening_conj.md) — `0` catches on first audit!)
  - **Round 22 Hostile Formal Audit Suite:** [`audit_swarm2_r22_checks.py`](notes/audit_swarm2_r22_checks.py) (`10` hostile checks & falsifiers across `H1` & `H2`)

- **Swarm 2 Round 20 Grand Formal Harvest Verifiers (`503` exact zero-float checks — 3/3 Clean Sign-Off, 8/8 catches sealed):**
  - **Phase 4 (Zero-Resolution Syzygy Rank-Cap, R1–R3, & Arbitrary-$e$/Rank Wild $p^e$):** [`verify_p2_zero_res_syzygy_wildpe.py`](notes/verify_p2_zero_res_syzygy_wildpe.py) (`111`, audit: [`audit_swarm2_r20_p2_zero_res.md`](notes/audit_swarm2_r20_p2_zero_res.md))
  - **Phase 2–3 ($\mathbb{Z}$-Complete Tropical Kochen Gluing, Ternary+ Extraction & Uniform Bounds):** [`verify_p1_z_complete_unif.py`](notes/verify_p1_z_complete_unif.py) (`207`, audit: [`audit_swarm2_r20_p1_z_unif.md`](notes/audit_swarm2_r20_p1_z_unif.md))
  - **Phase 2–3 (Complete 1-Var/2-Var MacLane–Vaquié Compiler & Global-$L^3$ $S_4$/MV2 Fibrations):** [`verify_p1_maclane_s4_mv2.py`](notes/verify_p1_maclane_s4_mv2.py) (`143`, audit: [`audit_swarm2_r20_p1_maclane.md`](notes/audit_swarm2_r20_p1_maclane.md))
  - **Round 20 Hostile Formal Audit Suite:** [`audit_swarm2_r20_checks.py`](notes/audit_swarm2_r20_checks.py) (`42` hostile checks & falsifiers across `F1`, `F2`, `F3`)

- **Swarm 2 Round 17 Audited Formal Harvest Verifiers (`398` exact zero-float checks — 2/2 Clean Sign-Off, 10/10 catches sealed):**
  - **Phase 4 (All-Dim Tropical Transversality, Universal Wild AS/$p^e$, & Quartic/Char-2):** [`verify_p2_alldim_trop_wild.py`](notes/verify_p2_alldim_trop_wild.py) (`166`, audit: [`audit_swarm2_r17_p2_alldim_trop.md`](notes/audit_swarm2_r17_p2_alldim_trop.md))
  - **Phase 2–3 (Dimension-Free Tropical Kochen Gluing & Full Non-Hyp/Wild-$p^e$/$S_3$ Curves):** [`verify_p1_tropical_nonhyp.py`](notes/verify_p1_tropical_nonhyp.py) (`204`, audit: [`audit_swarm2_r17_p1_tropical_nonhyp.md`](notes/audit_swarm2_r17_p1_tropical_nonhyp.md))
  - **Round 17 Hostile Formal Audit Suite:** [`audit_swarm2_r17_checks.py`](notes/audit_swarm2_r17_checks.py) (`28` hostile checks & falsifiers across `H1` & `H2`)

- **Swarm 2 Round 14 Audited Formal Harvest Verifiers (`427` exact zero-float checks — 2/2 Clean Sign-Off, 7/7 catches sealed):**
  - **Phase 2–3 (Constructive Kochen Compiler & Hyperelliptic `REG-MOD-KOCH`):** [`verify_p1_kochen_compiler.py`](notes/verify_p1_kochen_compiler.py) (`174`, audit: [`audit_swarm2_r14_p1_kochen.md`](notes/audit_swarm2_r14_p1_kochen.md))
  - **Phase 4 (Dim-4 Existential Bypass, `RB-ORD2-COMPLETE`, & `DCI-DECOUP`):** [`verify_p2_dim4_bypass_ord2.py`](notes/verify_p2_dim4_bypass_ord2.py) (`201`, audit: [`audit_swarm2_r14_p2_dim4_bypass.md`](notes/audit_swarm2_r14_p2_dim4_bypass.md))
  - **Round 14 Hostile Formal Audit Suite:** [`audit_swarm2_r14_checks.py`](notes/audit_swarm2_r14_checks.py) (`52` hostile checks & falsifiers across `H1` & `H2`)

- **Swarm 2 Round 11 Audited Verifiers (`1,555` exact zero-float checks — 6/6 Clean Sweep, 9 catches sealed):**
  - **Phase 4 (`HC-J`/`SZ4`, `FB-1`/`CR`/`ECC-1`, `FR-DD`/`KDE-1`):** [`verify_p2_hcj_sz4.py`](notes/verify_p2_hcj_sz4.py) (`117`) · [`verify_p2_fb1_cr_tau.py`](notes/verify_p2_fb1_cr_tau.py) (`180`) · [`verify_p2_formal_kde1.py`](notes/verify_p2_formal_kde1.py) (`616`)
  - **Phases 2–3 (Non-Hahn Mirrors, `K-Hull`/Tilt/Surface, $O(1)$ Kochen Certs):** [`verify_p1_nonhahn_mirrors.py`](notes/verify_p1_nonhahn_mirrors.py) (`174`) · [`verify_p1_hull_tilt_surface.py`](notes/verify_p1_hull_tilt_surface.py) (`227`) · [`verify_p1_kochen_w30.py`](notes/verify_p1_kochen_w30.py) (`156`)
  - **Round 11 Hostile Audit Suite:** [`audit_swarm2_r11_checks.py`](notes/audit_swarm2_r11_checks.py) (`85` hostile checks & falsifiers across `R11-1`–`R11-6`)
- **Swarm 2 Round 6 Audited Verifiers (`4,493` checks — 5/5 Clean Sweep):** [`verify_p2_alldim_dchi.py`](notes/verify_p2_alldim_dchi.py) (`72`) · [`verify_p2_pure_k1_alldim.py`](notes/verify_p2_pure_k1_alldim.py) (`766`) · [`verify_p1_curve_tubular_ddim.py`](notes/verify_p1_curve_tubular_ddim.py) (`959`) · [`verify_p1_galois_alt_w19.py`](notes/verify_p1_galois_alt_w19.py) (`620`) · [`verify_p1_half_prec_alln.py`](notes/verify_p1_half_prec_alln.py) (`495`) · [`audit_swarm2_r6_checks.py`](notes/audit_swarm2_r6_checks.py) (`1,581`)
- **Swarm 2 Round 3 Audited Verifiers (`11,597` checks — 6/6 Clean Sweep):** [`verify_t17_degp2_deg8.py`](notes/verify_t17_degp2_deg8.py) (`5,332`) · [`verify_surface_transfer_a5_dim2.py`](notes/verify_surface_transfer_a5_dim2.py) (`1,546`) · [`verify_two_var_logm_jump.py`](notes/verify_two_var_logm_jump.py) (`2,901`) · [`verify_moonshot_min_jac.py`](notes/verify_moonshot_min_jac.py) (`519`) · [`verify_p2_defectless_dim4.py`](notes/verify_p2_defectless_dim4.py) (`128`) · [`verify_p2_active_mcap.py`](notes/verify_p2_active_mcap.py) (`824`) · [`audit_swarm2_r3_checks.py`](notes/audit_swarm2_r3_checks.py) (`347`)
- **Swarm 2 Round 1 Audited Verifiers (`53,438` checks):** [`verify_t17_varprec_repair.py`](notes/verify_t17_varprec_repair.py) (`2,669`) · [`verify_t17_all_degree_closure.py`](notes/verify_t17_all_degree_closure.py) (`7,011`) · [`verify_t18_t19_scaling.py`](notes/verify_t18_t19_scaling.py) (`32,130`) · [`test_p2_m3_slicing.py`](notes/test_p2_m3_slicing.py) (`261`) · [`test_p2_lateral.py`](notes/test_p2_lateral.py) (`916`) · [`audit_swarm2_checks.py`](notes/audit_swarm2_checks.py) (`10,451`)

---

## 4. Exact Formal Frontier After Round 32 Grand Harvest (`73,380` Audited Checks)

1. **Completed Standalone Paper-Worthy Milestones (100% Audited `[Proved]`):** **All-Degree $\mathrm{UKP}_2$ (`T17`)**, **UNCONDITIONAL All-$p \ge 5$ $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le 2p-1, p) < \infty$ (and $\le 2p+1$ Mod ONLY `W1`)**, **Complete Pure `(A1)+(A2)` Downgrade (ZERO $T_p$!) + UNCONDITIONAL All-$p \ge 2$ $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le \max(p, 3), p) < \infty$ (Incl. Non-Monic Char-2/3 Cubics!)**, **UNCONDITIONAL All-Tame 2-Var $\Psi_{\mathrm{box}}^{\mathrm{div}(m)}(2, d < p, p) < \infty$**, **All-$n$ `(LFT)` Pigeonhole Cycle-Syzygy + `Obs N3-1/2/3` Closure**, **UNCONDITIONAL All-$Z$-Monic 3-Var Cubics ($p \ge 5$) + All-$n$ Quadratics/Cubics**, **Demolition of `GALOIS-S5-BIRATIONAL-OBSTRUCTION` ($S_5/S_7$ Closure) & Round-10 `FS-2` / `W30-Fractal` Closure**, **Zero-New-Axiom `(A1)+(A2) |- MIN-MAXVAL_{n,d,r}` + Full `F4`-Descent**, **100% of ALL Higher-Rank 4-Folds over EVERY Perfect Large $E_0$**, **Unconditional All-Dim Discrete & Hahn-Discrete `(R4)` Closure**, and **Dimension-Free $D$-Dim `FracCore`**.
2. **Pillar 1 Exact Remaining Wall (Post-R32 Formal + R32 `lab/` Frontier):**
   - **2-Var All-Degree:** `W1(e)` coupled wild-on-wild (branch-locus/non-monic $Q_2^p$, dynamic-$\beta_k$ `W1-Obs-2`, unbounded $p^k$ towers `W1-Obs-3`), `Obs-W2-Ghost`, `Obs-Cat-Mixed`, & char-2 Regime-III lacunary deg-4 (`M1-Res-1`).
   - **All-$n$ Tame (`n >= 3, d < p`):** `Wall T-1` ($(n-1)$-var $\Psi_{\mathrm{box}}^{\mathrm{div}(m)}$ at $n \ge 4$) & `Wall T-2` (`Obs PR-Mix` weighted-face-singular cascades) + `Prop Q4-5` (3-var quartic irrational critical branches).
   - **All-$n$ Wild (`n >= 3, d >= p`):** `Obs W3-1..3` (first multivariate wild cliff at $\deg A_0 = p + 1$ & non-constant $A_1$) + gluing All-$p^e$ 2-var wild peeling onto All-$n$ `(LFT)` + $n$-D Helly LP-Duality.
3. **Pillar 2 Exact Remaining Wall:** Rank-1 non-discrete $\mathbb{Z}[1/p] \subseteq \Gamma_{w_F}$ transcendental pseudo-limits + 4 Rank-2 / 1 Rank-3 imperfect-base `(O1)/(O2)` profiles. *(External Dec 6, 2026 anonymous 4.5M-line Lean 4 resolution-of-singularities announcement hosted by Bhatt & Kollár at IAS remains pending community statement/axiom verification.)*
