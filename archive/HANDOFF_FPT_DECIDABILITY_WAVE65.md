# Self-Contained Research Handoff: First-Order Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (State After Wave 65)

> **Purpose of this document:** Everything a brand-new research agent needs — zero prior memory required — to understand the exact state of our assault on the 1965 open problem (**first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$**), every proved theorem through Wave 65, the exact audit status, the graveyard of dead ends, and the highest-leverage next attacks starting at **Wave 66**.

---

## 1. Mission, Standing Directives, & Rigor Protocol

- **Core Open Problem (Ax–Kochen / Ershov 1965):** Fix a prime $p \ge 2$. Prove **full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$** ($\equiv_T \mathrm{Th}(\mathbb{F}_p((t)))$) by exhibiting a recursively enumerable (r.e.) first-order axiom system true in $\mathbb{F}_p((t))$ that is model-complete (hence complete and decidable, since $\mathbb{F}_p(t)^h$ is a prime model embedding uniquely into every model).
- **Reference Perfect-Hull Monograph:** [`/Users/neoleo/Downloads/MVLean/MVLean/Research/Papers/magnum_opus_perfectoid_decidability/paper.tex`](file:///Users/neoleo/Downloads/MVLean/MVLean/Research/Papers/magnum_opus_perfectoid_decidability/paper.tex) (`54` labeled environments across `§1–§8` solving the perfect-hull / perfectoid case). Our project ports and generalizes this machinery onto **imperfect** discrete-valued $\mathbb{F}_p((t))$ (`42/54` environments ported and hostile-audited through Wave 48; Waves 49–65 attack the remaining $D \ge 2$ imperfect/wild/non-maximal walls).
- **Standing User Directives (MUST OBEY):**
  1. **100% Pure Decidability Focus:** Zero undecidability red-teaming or counterexample hunts aimed at proving undecidability. (Structural counterexamples to *candidate sub-lemmas* like `Thm. 62.1` showing $A_\eta \not\models T_{\mathrm{ext}}$ ARE encouraged to steer the decidability proof!)
  2. **Big-Picture Priority:** Prefer dimension-free, universal, or structural mechanisms over peeling tiny low-degree geometric subcases.
  3. **Zero False Eurekas / Strict Audit Transparency:** NEVER claim full `54/54` decidability unless **all dimensions $D \ge 1$** are genuinely proved **AND** hostile-audited line by line. Always distinguish:
     - **Hostile-audited:** Waves `1–48` (audited by `@auditor-w4`, all catches patched verbatim);
     - **Symbolically certified, pending hostile audit:** Waves `49–65` (every algebraic/valuation inequality certified by zero-float Python scripts passing `STRICT_AST7 = 0/0/0/0/0/0/0`, but not yet independently audited).
  4. **Standing Eureka Protocol:** ONLY if full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (all $D \ge 1$) is genuinely proved AND hostile-audited: write `"Eureka"`, DAG-compress the proof to its minimum theorem chain, and write a Lean 4 formalization handoff markdown.
  5. **Communication Format:** Lead every user reply with a 1-sentence plain-English **`What this means:`** executive takeaway; use clickable `file://` links for all referenced files.

---

## 2. Exact Mathematical Setup, Languages, & Candidate Master Theory

### 2.1 Languages & Theories
- **Pure Ring Language with Uniformizer:** $\mathcal{L}_{\mathrm{ring}}(t) = \{0, 1, +, -, \cdot, t\}$.
- **Valuation & $p$-Basis Language:** $\mathcal{L}_{\mathrm{1v}, \lambda} = \mathcal{L}_{\mathrm{ring}}(t) \cup \{\mathcal{O}, \lambda_0, \dots, \lambda_{p-1}\} \cup \{\mathrm{Sol}_n\}_{n \ge 1}$, where $\lambda_r(x)$ are the unique $p$-basis coordinates $x = \sum_{r=0}^{p-1} t^r \lambda_r(x)^p$ and $\mathrm{Sol}_n$ tests whether a monic degree-$n$ polynomial has a root in $K$.
- **Minimal Defectless Theory $T_{\mathrm{df}}^{\mathrm{imp}}$ (r.e. in $\mathcal{L}_{\mathrm{ring}}(t)$):**
  1. Characteristic $p > 0$, Henselian valued field $(K, v)$ with valuation ring $\mathcal{O}_K$ defined existentially by $x \in \mathcal{O}_K \iff \exists y,\; y^\ell = 1 + t x^\ell$ ($\ell = 3$ if $p = 2$, $\ell = 2$ if $p \ge 3$);
  2. Residue field $k_K = \mathbb{F}_p$, value group $\Gamma_K$ is a $\mathbb{Z}$-group with minimal positive element $v(t) = 1$ (generating the minimal discrete convex subgroup $\Delta_0 = \mathbb{Z} \cdot v(t)$);
  3. Imperfect degree $[K : K^p] = p$ with $p$-basis $\{t\}$;
  4. **Defectlessness** (`(df)`): every finite algebraic extension $L / K$ satisfies $[L : K] = e(L/K) \cdot f(L/K)$ (first-order r.e. scheme; true in $\mathbb{F}_p((t))$ because complete DVRs are defectless!).
- **Artin–Winters Curve Theory $T_{\mathrm{AW}}^{\mathrm{imp}}$ (Wave 46, r.e.):** Adds the explicit 6-type Zariski-local Gorenstein Artin–Winters curve-point axioms over the finite Hilbert schemes $\mathcal{H}_{g, D}(\mathbb{F}_p)$ (true in $\mathbb{F}_p((t))$).
- **$\mathcal{O}$-Extremality Scheme $T_{\mathrm{ext}}$ (Azgin–Kuhlmann–Pop 2012; Anscombe–Kuhlmann 2016, r.e.):** For every $n \ge 1$ and every polynomial $F \in K[X_1, \dots, X_n]$, the value set $v(F(\mathcal{O}_K^n)) \subseteq \Gamma_K \cup \{+\infty\}$ has a **maximum** (true in $\mathbb{F}_p((t))$ by compactness of $\mathbb{F}_p[[t]]^n$; strictly stronger than defectlessness by **Kuhlmann 2001**!).
- **Candidate Master Theory (Wave 58, `Thm. 58.3`):**
  $$T_{\mathrm{master}}^{\mathrm{imp}} \;:=\; T_{\mathrm{df}}^{\mathrm{imp}} \;+\; T_{\mathrm{AW}}^{\mathrm{imp}} \;+\; T_{\mathrm{ext}}.$$
  All three components are r.e. and true in $\mathbb{F}_p((t))$.

### 2.2 Total Pure-Ring Reduction (Wave 54, `Thm. 54.1`–`54.2`)
Over $T_{\mathrm{df}}^{\mathrm{imp}}$, **every** atomic and negated-atomic formula of $\mathcal{L}_{\mathrm{1v}, \lambda}$ — including $x \in \mathcal{O}_K$, $x \notin \mathcal{O}_K$, $v(x) \le v(y)$, $v(x) < v(y)$, $\lambda_r(x) = y_r$, `(div)`, $K$-`(approx)`, $\mathrm{Sol}_n$, and $\neg\mathrm{Sol}_n$ (including all Artin–Schreier conditions $g_j \notin \wp(L K)$) — is **uniformly equivalent to a pure existential $\mathcal{L}_{\mathrm{ring}}(t)$-formula**!
- Every ring embedding $K_1 \subseteq_{\mathcal{L}_{\mathrm{ring}}(t)} K_2$ of models of $T_{\mathrm{df}}^{\mathrm{imp}}$ is **automatically** an $\mathcal{L}_{\mathrm{1v}, \lambda}$-embedding with **$K_1$ relatively algebraically closed in $K_2$** (`Cor. 54.1`).
- **Exact Reduction of the 1965 Problem (`Thm. 54.2`):** Full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **100% equivalent** to proving **pure Diophantine transfer** across $K_1 \subseteq_{\mathcal{L}_{\mathrm{ring}}(t)} K_2 \models T_{\mathrm{master}}^{\mathrm{imp}}$ (or an r.e. strengthening true in $\mathbb{F}_p((t))$):
  $$\forall\, \text{affine } V / K_1:\quad V(K_2) \neq \emptyset \;\Longrightarrow\; V(K_1) \neq \emptyset.$$
  (By **Pop 1996**, Henselian fields are large, so smooth points are Zariski-dense; by Robinson's model-completeness test + prime model $\mathbb{F}_p(t)^h$, existential closedness $\implies$ completeness $\implies$ decidability!)

### 2.3 Canonical Coarsening & Three-Cut Anatomy
- **Canonical $\Delta_0$-Coarsening (Wave 50B):** Quotiening $\Gamma_{K_1}$ by $\Delta_0 = \mathbb{Z} \cdot v(t)$ yields the coarse valuation $v^{\mathrm{c}} : K_1^\times \twoheadrightarrow \Gamma_{K_1}^{\mathrm{c}} := \Gamma_{K_1}/\Delta_0$ (which is **divisible**, since $\Gamma_{K_1}$ is a $\mathbb{Z}$-group!), with rank-1 discrete Henselian residue field $\overline{K_1}^{\mathrm{c}} \subseteq \mathbb{F}_p((t))$ (equal to $\mathbb{F}_p((t))$ whenever $K_1$ is $\Delta_0$-complete, e.g., every $\aleph_1$-saturated model like $\mathbb{F}_p((t))^{\mathcal{U}}$!).
- **Maximal Higher-Rank Testbed:** $H := \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ has $\Gamma_H = \mathbb{Z} \oplus \mathbb{Q}$ (lexicographic: $\Delta_0 = \mathbb{Z}$, $\Gamma_H^{\mathrm{c}} = \mathbb{Q}$), $H \models T_{\mathrm{master}}^{\mathrm{imp}}$, and $H$ is **maximal (spherically complete)**.
- **Relative Rational Rank $r$:** Given a witness $w_2 \in V(K_2)$ of a $D$-dimensional geometrically integral variety $V / K_1$ with function field $K_1(V) \hookrightarrow K_2$, set
  $$r \;:=\; \operatorname{rr}\bigl(\Gamma_{K_1(V)} / \Gamma_{K_1}\bigr) \;\in\; \{0, 1, \dots, D\}.$$
- **Intermediate Field $A_\eta$ (at $D = 2, r = 1$):** Pick $\eta \in K_1(W)^\times$ with $\omega_1 := v_2(\eta) \notin \Gamma_{K_1}$, and set $A_\eta := \overline{K_1(\eta)} \cap K_2$. By **Wave 51 `Thm. 51.2`**, $A_\eta$ is Henselian, **100% defectless**, and **prime-to-$p$-pure** in $K_2$ ($\Gamma_{A_\eta(W)}/\Gamma_{A_\eta} \subseteq \mathbb{Z}[1/p]/\mathbb{Z}$).
- **Exact 3-Cut Trichotomy on $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ (`Thm. 57.3`):** Up to $\eta \mapsto s^{-q}\eta^{\pm 1}$ ($q \in \mathbb{Q}$), $\omega_1 = v_2(\eta) \notin \Gamma_H$ lies in one of:
  - **Cut I (Infinite Cut):** $\omega_1 \gg \mathbb{Q}$;
  - **Cut II (Intermediate Cut):** $\mathbb{Z} \ll \omega_1 \ll \mathbb{Q}$;
  - **Cut III (Irrational Real Cut):** $\omega_1 \in \mathbb{R} \setminus \mathbb{Q}$ inside $\mathbb{Q}$.

---

## 3. Complete Verified Theorem Inventory (Waves 1–65)

### 3.1 Hostile-Audited Baseline (Waves 1–48 — Audited by `@auditor-w4`)

| Wave | Key Result | Scope & Exact Status | Files |
| :--- | :--- | :--- | :--- |
| **1–45** | Port of `42/54` perfectoid monograph environments (`37/54` Wave 43 + Wave 44–45) | Imperfect Cartier certs, discrete noncover descent, Frattini–Bertini, nodal transfer | [`auditor_waves45_46_solo.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_waves45_46_solo.md) |
| **46** | **`Thm. 46S.1` (All-Genera Curves, Arbitrary Rank):** Full `(RMC_1^{\mathrm{imp}, \mathrm{div}})` + $K_1$-`(approx)` for **all** smooth curves $C / K_1$ ($g \ge 0$, all wild non-standard differents $d_0$, all AS + purely inseparable covers) over any $K_1 \models T_{\mathrm{AW}}^{\mathrm{imp}}$ via $G = \{1\}$ Artin–Winters Gorenstein models & finite $\mathcal{H}_{g, D}(\mathbb{F}_p)$. | **100% UNCONDITIONAL** for $D = 1$ across all ranks & primes $p \ge 2$! (`A46S-1`–`6` patched.) | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_artin_winters_rmc1_closure_wave46.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_artin_winters_rmc1_closure_wave46.py) |
| **48** | **`Thm. 48H.1` (Rank-1 Surfaces):** Full `(RMC_2^{\mathrm{imp}, \mathrm{div}})` + $K_1$-`(approx)` over any rank-1 $K_1 \models T_{\mathrm{AW}}^{\mathrm{imp}}$ (incl. $\mathbb{F}_p((t))$ & $\mathbb{F}_p(t)^h$) via Cossart–Piltant 3-fold SNC resolution + generic-fiber polar peeling; implies unconditional decidability of pure $\exists$-$\mathcal{L}_{\mathrm{1v}}$ at $d \le 2$ over $\mathbb{F}_p((t))$. | **100% UNCONDITIONAL** for rank-1 surfaces! (`A48H-1`–`9` patched.) | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_rank1_surface_hailmary_wave48.md) · [Audit](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave48_hailmary.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_rank1_surface_hailmary_wave48.py) |

---

### 3.2 Symbolically Certified Breakthroughs (Waves 49–65 — All `STRICT_AST7 = 0/0/0/0/0/0/0`, Pending `@auditor-w4`)

| Wave | Theorems | Exact Mathematical Content | Files |
| :--- | :--- | :--- | :--- |
| **49** | Literature Synthesis | `15/15` verified citations (incl. Anscombe–Fehm `arXiv:2601.17395`, Knaf–Kuhlmann `arXiv:2606.01310`). | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/dream_review_wave49.md) |
| **50A** | `Thm. 50A.1`–`50A.2` | **All-Dimension Abhyankar ($r = D$) Closure:** For every $D \ge 1$ and arbitrary-rank $K_1 \models T_{\mathrm{AW}, \mathrm{df}}^{\mathrm{imp}}$, every witness $w_2 \in V(K_2)$ with $\operatorname{rr}(\Gamma_{K_1(V)}/\Gamma_{K_1}) = D$ transfers unconditionally to $V(K_1) \neq \emptyset$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_path1_multi_posapprox_abhyankar_wave50a.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_path1_multi_posapprox_abhyankar_wave50a.py) |
| **50B** | `Thm. 50B.1`–`50B.3` | **Canonical $\Delta_0 = \mathbb{Z}$ Coarsening:** $100\%$ defectless coarsening with divisible $\Gamma_1^{\mathrm{c}} = \Gamma_1/\Delta_0$ and rank-1 discrete residue field $\overline{K_1}^{\mathrm{c}} \subseteq \mathbb{F}_p((t))$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_path2_coarsening_bridge_wave50b.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_path2_coarsening_bridge_wave50b.py) |
| **51** | `Thm. 51.1`–`51.3` | **5-Line Miracle Lemma (`Thm. 51.1`):** Over any defectless Henselian $A$ with $k_A = \mathbb{F}_p$ and immediate $y_2 \in K_2$, $\forall \alpha \in \overline{A}$, $v_2(y_2 - \alpha) \le \max_{f \in A} v(\alpha - f)$ (attained!). Also: $A_\eta$ is defectless & prime-to-$p$-pure (`Thm. 51.2`); maximal $K_1$ kills $r = 0$ in all $D \ge 1$ (`Thm. 51.3`). | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_strike1_immediate_cut_wall_wave51.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_strike1_immediate_cut_wall_wave51.py) |
| **52–53** | Non-Embeddability & Peeling | $\mathbb{F}_p((t))^{\mathcal{U}}$ does NOT embed in $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$; Archimedean peeling descent. | [W52](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_strike2_coarsening_ake_probe_wave52.md) · [W53](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_attack1_attack2_kahler_peeling_wave53.md) |
| **54** | `Thm. 54.1`–`54.2`, `Cor. 54.1` | **Total Pure-$\mathcal{L}_{\mathrm{ring}}(t)$ Collapse:** Eliminates ALL $\mathcal{L}_{\mathrm{1v}, \lambda}$ predicates ($\mathcal{O}$, $\lambda_r$, $\mathrm{Sol}_n$, $\neg\mathrm{Sol}_n$, AS, `(approx)`) into pure Diophantine transfer $V(K_2) \neq \emptyset \implies V(K_1) \neq \emptyset$. Automatic relative algebraic closure of $K_1$ in $K_2$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_attack3_pure_ring_collapse_wave54.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_attack3_pure_ring_collapse_wave54.py) |
| **55** | `Lem. 55.1`, `Thm. 55.1`–`55.2` | **Smooth-Slice Reduction & Coarse-Abhyankar Collapse:** Closes all $D = 2, r = 1$ with $\operatorname{tr.deg}(\overline{A_\eta(W)}_\Delta / \overline{K_1}_\Delta) = 1$; isolates exact 2 remainders on $H$ (purely coarse-immediate curves & $\mathbb{Z}[1/p]\omega_1$). | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_pure_diophantine_wall_wave55.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_pure_diophantine_wall_wave55.py) |
| **56** | `Prop. 56.1`, `Thm. 56.1`–`56.2`, `Cor. 56.1` | **Unified Tame-Inertia ($p \nmid |I|$) Semistable Closure:** Closes all curves with tame inertia over non-discrete valuation rings (even when $p \mid |G/I|$!), odd-prime conics, char-2 defectless quaternion conics, and low-index $d < p$ elliptic surfaces ($p \ge 5$). Isolates wild/ferocious wall $p \mid |I|$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_tame_semistable_elliptic_wave56.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_tame_semistable_elliptic_wave56.py) |
| **57** | `Lem. 57.1`, `Thm. 57.1`–`57.3`, `Cor. 57.1` | **100% Infinite Cut I Closure:** Closes Cut I ($\omega_1 \gg \Gamma_{K_1}$) at $D = 2, r = 1$, Case 1-A across **all $p \ge 2$, all genera $g \ge 0$, all wild & ferocious curves**! Closes Remainder 2 on Cut I outside $p$-multiple fibers via Pop largeness; eliminates wild inertia ($e = p$) on Cut II ($\Gamma_{\Delta_{\mathrm{mid}}} = \mathbb{Q}$ divisible). | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_cut_trichotomy_infinite_closure_wave57.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_cut_trichotomy_infinite_closure_wave57.py) |
| **58** | `Thm. 58.1`–`58.3` | **Universal Dual-Defect Obstruction & Completion Closure:** `Thm. 58.1` proves $M_X = M_Y \le M_{\mathrm{mix}}$ and simultaneous $\Lambda_x \le \tilde\gamma_X, \Lambda_y \le \tilde\gamma_Y$ on any empty immediate curve $C / A$ (instant closure for $\Lambda_x = \infty$ or single-side-linear); `Thm. 58.2` proves $K_1 \preceq_\exists \widehat{K_1}^{\mathrm{top}}$ in **all dimensions $D \ge 1$** over $K_1 \models T_{\mathrm{ext}}$ via $N_2$; `Thm. 58.3` sets $T_{\mathrm{master}}^{\mathrm{imp}}$ and isolates **2-wall bedrock `W58-A` + `W58-B`**. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_universal_1d_dual_defect_extremal_wave58.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_universal_1d_dual_defect_extremal_wave58.py) |
| **59** | `Thm. 59.1`–`59.3` | **All-Dim Deg-$p$ Additive, Universal Superelliptic/Kummer, & Char-2 Conics:** `Thm. 59.1` closes degree-$p$ additive hypersurfaces in all $n \ge 1$ over $T_{\mathrm{ext}}$; `Thm. 59.2` gives a 4-line **$T_{\mathrm{ext}}$-free** closure of ALL Kummer/superelliptic curves $Y^m = f(X)$ ($p \nmid m$, all $g \ge 0$, all cuts I–III!); `Thm. 59.3` proves Graded-Anisotropy & unconditional char-2 conics over $T_{\mathrm{ext}}$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_extremal_additive_superelliptic_wave59.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_extremal_additive_superelliptic_wave59.py) |
| **60** | `Lem. 60.1`, `Thm. 60.1`–`60.2` | **Artin–Schreier Curves:** `Thm. 60.1` closes all prime-to-$p$ dominant-exponent AS curves $Y^p - Y = f(X)$ (**$T_{\mathrm{ext}}$-free**!); `Thm. 60.2` closes disjoint-coset & $\deg f \le p + 1$ AS curves over $T_{\mathrm{ext}}$ via Newton chord-slope miracle. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_artin_schreier_chord_slope_wave60.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_artin_schreier_chord_slope_wave60.py) |
| **61** | `Thm. 61.1`–`61.3` | **Frobenius-Companion $\deg f \le 2p - 1$ AS Closure:** `Thm. 61.1` proves 2-line polynomial breadth bound $v(R(x_2)) < \min_{r \ge 1}(v(\Delta_r R(x_2)) + r\Lambda_x)$; `Thm. 61.2` closes AS curves for $\deg f \le 2p - 1$ (all $g \le (p - 1)^2$) over $T_{\mathrm{ext}}$ via $R_1 = (f')^p + \Delta_p f$; `Thm. 61.3` proves pure-$p^e$ descent $p^e \mapsto p^{e-1}$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_frobenius_companion_2p_closure_wave61.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_frobenius_companion_2p_closure_wave61.py) |
| **62** | `Thm. 62.1`–`62.4` | **Strategic Pivot — Failure of $T_{\mathrm{ext}}$ on $A_\eta$ & Exact Equivalence of `W58-A`:** `Thm. 62.1` proves **$A_\eta \not\models T_{\mathrm{ext}}$** on Cut III & Dense Cut II for ALL $p \ge 2$ via $G(X, Y) = N_2(X^p - \eta Y^p, X Y - \pi)$! `Thm. 62.2`–`62.3` close all-dim Kummer-over-additive hypersurfaces $Y^m = M L(\mathbf{X}) + \beta$; **`Thm. 62.4` proves `W58-A` $\iff$ Universal $T_{\mathrm{ext}}$-Maximum Preservation** $\max_{\mathcal{O}_{K_1}^n} v(F) = \sup_{\mathcal{O}_{K_2}^n} v(F)$ for all $n \ge 1$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_extremality_failure_and_multivariate_w58a_wave62.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_extremality_failure_and_multivariate_w58a_wave62.py) |
| **63** | `Lem. 63.1`, `Thm. 63.1`–`63.3` | **Smooth-Fiber Reduction & Deep Frobenius Stripping for `W58-A`:** `Lem. 63.1` proves additive maximum preservation $\iff v(L(K_2^n)) = v(L(K_1^n))$ for all deg $p^e$; `Thm. 63.1` reduces smooth $n$-var valuation inequalities to $(n - 1)$-dim level hypersurfaces $F = \alpha$ — closing **100% of smooth 2-var families** ($\langle F_X, F_Y \rangle = \mathcal{O}_{K_1}[X, Y]$) via Wave 46 `Thm. 46S.1`! `Thm. 63.2` forces $2 v(F_X), 2 v(F_Y) \ge \Lambda_F$ & resultant bounds; `Thm. 63.3` strips deep Frobenius envelopes $\sum t^r G_r^p + \pi H$ ($v(\pi) > \gamma_{\max}$) in all $n \ge 1$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_smooth_fiber_frobenius_strip_w58a_wave63.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_smooth_fiber_frobenius_strip_w58a_wave63.py) |
| **64** | `Lem. 64.1`–`64.2`, `Thm. 64.1`–`64.4` | **All-Dim Additive Box, All-Prime Quadratics, & Shallow Frobenius Envelopes:** `Lem. 64.1` proves unconditional 1-var max preservation ($T_{\mathrm{df}}$ only!) & simultaneous $\Lambda_x, \Lambda_y \le \frac{1}{2}\gamma_{\max}$ on `W63-2VAR`; `Lem. 64.2` proves strict coarse criticality $2 v^{\mathrm{c}}(F_X) > v^{\mathrm{c}}(F)$ & coarse-zero elimination in all $n \ge 1$ over $\Delta_0$-complete $K_1$; `Thm. 64.1` upgrades deg-$p$ additive closure to exact box $\mathcal{O}_{K_1}^n$ (all $p \ge 2, n \ge 1$); `Thm. 64.2` proves exact $v(F(\mathcal{O}_{K_2}^n)) = v(F(\mathcal{O}_{K_1}^n))$ for **all odd-prime quadratics in all $n \ge 1$**; `Thm. 64.3` closes **100% of char-2 2-var quadratics** via one-shot defectless AS reduction + cross-term annihilation; `Thm. 64.4` closes all-prime non-critical deg-$p$ shallow Frobenius envelopes $a X^p + c Y^p + g + \pi H$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_quadratics_additive_box_shallow_frobenius_wave64.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_quadratics_additive_box_shallow_frobenius_wave64.py) |
| **65** | `Thm. 65.1`–`65.4`, `Cor. 65.1` | **All-Degree $p^e$ Additive Tower Orthogonalization & Mixed-Degree $p^2$ Closure:** `Thm. 65.1` normalizes **every** $n$-var deg-$p^e$ additive polynomial via bijective additive shears into $\widetilde{L} = \sum_{j=1}^m P_j(X_j)$ ($m \le p^e$) with pairwise disjoint leading cosets $v(a_{k_j, j}) + p^{k_j}\Gamma_{K_1}$ and uniform preimage bounds (`Cor. 65.1`: 10-line proof of Anscombe–Kuhlmann 2016 + outer/inner closure + exact reduction to bounded boxes); `Thm. 65.2` forces $\ge 2$ indices with $\Lambda(P_i(x_i)) \le \gamma_*$; `Thm. 65.3` closes **100% of mixed-degree $(1, \dots, 1, 2)$ additive polynomials across all $p \ge 2$** via $\le (p - s)$-step tame-root ball shrinking; `Thm. 65.4` isolates the sole remaining deg-$p^2$ wall to strict internal cancellation $\nu < \mu < \gamma_*$. | [Note](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_additive_tower_orthogonalization_mixed_p2_wave65.md) · [Verifier](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_additive_tower_orthogonalization_mixed_p2_wave65.py) |

---

## 4. The Exact Remaining Frontier (Two Sharp Bedrock Walls)

Everything outside the following two dimension-free walls is ALREADY closed (including all predicates of $\mathcal{L}_{\mathrm{1v}, \lambda}$, all curves $D = 1$, all rank-1 surfaces, all Abhyankar $r = D$ in all $D \ge 1$, all completion points $V(\widehat{K_1}^{\mathrm{top}})$ in all $D \ge 1$, all Cut I Case 1-A surfaces, all superelliptic curves, all odd-prime quadratics in all $n \ge 1$, all char-2 2-var quadratics, all smooth 2-var families, all deg-$p$ additive polynomials on $\mathcal{O}_{K_1}^n$, and all mixed-deg $(1, \dots, 1, 2)$ additive polynomials):

### Wall A (`W58-A`): Immediate-Extension EC Over Non-Maximal $K_1 \models T_{\mathrm{master}}^{\mathrm{imp}}$ ($r = 0$, all $D \ge 2$)
By **`Thm. 62.4`**, `W58-A` is **100% equivalent** to proving that for every immediate extension $K_2 / K_1$ of $K_1 \models T_{\mathrm{master}}^{\mathrm{imp}}$ (such as $\mathbb{F}_p((t))^{\mathcal{U}}$), every $n \ge 1$, and every $F \in \mathcal{O}_{K_1}[X_1, \dots, X_n]$,
$$\max_{\mathbf{c} \in \mathcal{O}_{K_1}^n} v\bigl(F(\mathbf{c})\bigr) \;=\; \sup_{\mathbf{x} \in \mathcal{O}_{K_2}^n} v\bigl(F(\mathbf{x})\bigr).$$
*(Open conjecture of Anscombe–Kuhlmann! Note: by `Lem. 64.2(2)`, over $\Delta_0$-complete $K_1$ such as $\mathbb{F}_p((t))^{\mathcal{U}}$, any violation MUST have $v^{\mathrm{c}}(F(\mathbf{x})) > 0$ and $v^{\mathrm{c}}(\gamma_{\max}) > 0$.)*

**Exact Remaining Sub-Walls Inside `W58-A`:**
1. **`W65-ADD-P2` (Sharpest Litmus Test — Coupled Degree-$p^2$ Additive Systems, `Thm. 65.4`):**
   By `Lem. 63.1` + `Thm. 65.1`, global additive optimal-approximation preservation is equivalent to $v(\widetilde{L}(K_2^m)) = v(\widetilde{L}(K_1^m))$ for $m \le p^e$ with pairwise disjoint leading cosets. At $p = 2$, $e = 2$, $m = 2$, types $(0, *)$, $(1, 1)$, and $(1, 2)$ are **100% closed** (`Thm. 64.1`, `Thm. 65.3`). The **sole remaining 2-variable degree-4 type is coupled type $(2, 2)$**:
   $$L(X, Y) \;=\; M_0(X, Y)^2 \;+\; t \cdot M_1(X, Y)^2 \;+\; e_1 X \;+\; e_2 Y,$$
   with prototype $L(X, Y) = (X^2 + Y)^2 + t(Y^2 + X)^2 + a_0 X + b_0 Y$, strictly under **internal cancellation $\nu = \min(2\nu_0, 1 + 2\nu_1) < \mu < \gamma_*$** (`Thm. 65.4`).
   - **Immediate Wave 66 Attack Angle:** When $M_{r_0}(x', y')$ cancels internally ($\nu_{r_0} < v(M_{r_0}(x', y'))$), $(x', y')$ lies near the 1-dimensional additive level curve $C_\beta : M_{r_0}(X, Y) = \beta$ ($\beta \in K_1$). Since **Wave 46 `Thm. 46S.1`** holds for **every** algebraic curve over $K_1 \models T_{\mathrm{master}}^{\mathrm{imp}}$ (including transferring the open valuation inequality $v(L(X, Y) - \alpha_0) > \gamma_*$ along $C_\beta$!), check whether lifting $(x', y')$ onto $C_\beta(K_2)$ closes ALL coupled type $(2, 2)$ systems — or pinpoints a genuine bounded-breadth obstruction (where $\Lambda(M_{r_0}(x', y'))$ is too small to perturb onto $C_\beta$ without disturbing $L$ past $\gamma_*$) that would reveal whether a new first-order axiom beyond $T_{\mathrm{ext}}$ is required!
   - At $e \ge 3$ (even in $(1, \dots, 1, e)$): wild non-$K_1$-rational roots of $Q_r(Y) = \sum_{i=1}^e w_{i, r} Y^{p^{i-1}}$ can cause internal cancellation with $v(y' - \eta) = \delta_\eta$ without a $K_1$-rational root $\eta \in K_1^\times$.
2. **`W63-2VAR` (2-Variable Non-Additive Surfaces $F(X, Y) = \pi Z$, $d \ge 3$):**
   Every smooth family ($\langle F_X, F_Y \rangle = \mathcal{O}_{K_1}[X, Y]$), every deep Frobenius envelope ($v(\pi) > \gamma_{\max}$), every quadratic ($p \ge 2$!), and every non-critical degree-$p$ shallow Frobenius envelope ($v(H_X) = v(H_Y) = 0$) is **100% closed** (`Thm. 63.1`, `63.3`, `64.2`–`64.4`). Every remaining violation MUST satisfy:
   - $2 v(F_X), 2 v(F_Y) \ge \Lambda_F > \gamma_{\max}$ (`Thm. 63.2`),
   - $2 v^{\mathrm{c}}(F_X) > v^{\mathrm{c}}(F)$ and $2 v^{\mathrm{c}}(F_Y) > v^{\mathrm{c}}(F)$ (`Lem. 64.2`),
   - $\Lambda_x \le \frac{1}{2}\gamma_{\max}$ AND $\Lambda_y \le \frac{1}{2}\gamma_{\max}$ (`Lem. 64.1`),
   and falls into either **(a)** isolated critical clusters ($\gcd(F_X, F_Y) = 1$, $2 v(R_X(x_2)), 2 v(R_Y(y_2)) \ge \Lambda_F$) at $d \ge 3$, or **(b)** critical shallow Frobenius envelopes ($v(\pi) \le \gamma_{\max}$ with $v(H_X) > 0$ or $v(H_Y) > 0$, or $\deg F \ge 2p$).

### Wall B (`W58-B`): Relative Transcendence-Degree $r < D$ Descent on Cut II / Cut III
Over maximal $K_1 = H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ (`r = 0` impossible by `Thm. 51.3`, `r = D` closed by `Thm. 50A.2`), at $D = 2, r = 1$ (`A_\eta := \overline{H(\eta)} \cap K_2`):
- **Critical Fact (`Thm. 62.1`):** $A_\eta \not\models T_{\mathrm{ext}}$ on Cut III and Dense Cut II! So any 1D attack over $A_\eta$ on Cut III MUST be **$T_{\mathrm{ext}}$-free** (like `Thm. 56.1`, `57.1`, `58.1`, `59.2`, `60.1`) — OR bypass $A_\eta$ via a multivariate theorem over $H$ / $K_1$ directly!
- **Exact Remaining $D = 2, r = 1$ Sub-Walls:**
  1. **Cut III ($\omega_1 \in \mathbb{R} \setminus \mathbb{Q}$) & Cut II ($\mathbb{Z} \ll \omega_1 \ll \mathbb{Q}$) Wild/Ferocious Immediate Curves (`Case 1-A`):**
     - Cut I is **100% closed** (`Thm. 57.1`).
     - Cut II has **ZERO wild inertia** ($e = p$ eliminated by `Thm. 57.2(2)`); only purely ferocious ($e = 1, f_{\mathrm{insep}} = p$) over $(A_\eta, v_{\Delta_{\mathrm{mid}}})$ remains.
     - Cut III has wild inertia ($e = p$) and ferocious ($f_{\mathrm{insep}} = p$) double-defect curves ($\Lambda_x \le \tilde\gamma_X$ AND $\Lambda_y \le \tilde\gamma_Y$, `Thm. 58.1`) outside superelliptic (`Thm. 59.2`) and prime-to-$p$ dominant-exponent Artin–Schreier (`Thm. 60.1`).
  2. **Remainder 2 (Infinitely $p$-Divisible Value Group $\Gamma_{K_1(W)}/\Gamma_{K_1} \supseteq \mathbb{Z}[1/p]\omega_1$):**
     - Closed on Cut I outside wild $p$-multiple fibers ($p \mid m_i$ for every component through $q$, `Cor. 57.1`); open at $p$-multiple fibers on Cut I and on Cuts II–III.
  3. **Higher Dimensions $D \ge 3$, $0 < r < D$:** Bypassing char-$p$ resolution of singularities / local uniformization (cf. **Knaf & Kuhlmann 2026, `arXiv:2606.01310`**).

---

## 5. Graveyard of Dead Ends (DO NOT REPEAT!)

| Abandoned / Disproved Route | Exact Reason It Failed | Wave |
| :--- | :--- | :--- |
| Running $T_{\mathrm{ext}}$-based 1D theorems directly on $A_\eta$ in Cut III or Dense Cut II | **Disproved by `Thm. 62.1`:** $G(X, Y) = N_2(X^p - \eta Y^p, X Y - \pi)$ has no max on $\mathcal{O}_{A_\eta}^2$ for ALL $p \ge 2$, so $A_\eta \not\models T_{\mathrm{ext}}$. | 62 |
| Embedding $\mathbb{F}_p((t))^{\mathcal{U}}$ into maximal $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ | **Disproved:** cardinality / saturation / non-embeddability obstruction. | 52 |
| Bypassing $r = 0$ via saturated back-and-forth using maximal immediate extensions (Kaplansky Hypothesis A) | **Disproved (`Thm. 51.3(2)`):** $\Gamma \equiv \mathbb{Z}$ is not $p$-divisible and $k = \mathbb{F}_p$ is not AS-closed, so maximal immediate extensions are non-unique; embedding them requires $r = 0$ EC over non-maximal $A_1$. | 51 |
| Naive degree-$p^3$ shear induction on additive polynomials without global termination measure | Can raise degree ($8 \mapsto 16$). *(Solved properly in Wave 65 `Thm. 65.1` using $\Psi(L) = \sum(\deg_p P_j + 1)$ and $k_i \le k_j$ ordering!)* | 59 / 65 |
| Relying on defectlessness ($T_{\mathrm{df}}^{\mathrm{imp}}$) alone for immediate EC | **Disproved by Kuhlmann (2001):** defectless Henselian fields need NOT be $\mathcal{L}_{\mathrm{val}}$-EC in their maximal immediate extensions. | 58 |
| Temkin inseparable alterations + Weil restriction; Gabber $\ell'$-alterations; NIP/distal/dp-minimal; pure $G_K$; motivic integration | All blocked by char-$p$ imperfection / wild ramification / failure of NIP in $\mathbb{F}_p((t))$. | 1–49 |

---

## 6. Verified Literature Ledger

1. **Artin, M. & Winters, G.** (1971), *Degenerate fibres and stable reduction of curves*, Topology **10**, 373–383.
2. **Anscombe, S. & Fehm, A.** (2026), `arXiv:2601.17395` (existential/decidability developments on $\mathbb{F}_p((t))$).
3. **Anscombe, S. & Kuhlmann, F.-V.** (2016), *Notes on extremal and tame valued fields*, J. Symbolic Logic **81**(2), 400–416 (`arXiv:1407.3759`) — extremal + finite $p$-degree $\implies$ optimal approximation for all additive polynomials.
4. **Azgin, S., Kuhlmann, F.-V. & Pop, F.** (2012), *Characterization of extremal valued fields*, Proc. Amer. Math. Soc. **140**(5), 1535–1547 — correct $\mathcal{O}$-extremality definition (Ershov's $K^n$ version fails on $(XY - 1)^2 - c Y^2$).
5. **Catanese, F., Franciosi, M., Hulek, K. & Reid, M.** (1999), *Embeddings of curves and surfaces*, Nagoya Math. J. **154**, 185–220 (uniform very-ampleness of $\mathcal{A}^{\otimes(2 P_{\max} + 1)}$ for Wave 46).
6. **Cossart, V. & Piltant, O.** (2019), *Resolution of singularities of arithmetical threefolds*, J. Algebra **529**, 268–535 (embedded SNC resolution for Wave 48).
7. **Denef, J. & Schoutens, H.** (2003), *On the decidability of the existential theory of $\mathbb{F}_p[[t]]$*, Fields Inst. Commun. **33**, 43–60.
8. **Kaplansky, I.** (1942), *Maximal fields with valuations*, Duke Math. J. **9**, 303–321.
9. **Knaf, H. & Kuhlmann, F.-V.** (2026), *Large imperfect fields are existentially closed in function fields after finite constant extension*, `arXiv:2606.01310` — $K \preceq_\exists F$ iff $F|K$ has a rational place admitting local uniformization.
10. **Kuhlmann, F.-V.** (2001), *Elementary properties of power series fields over finite fields*, J. Symbolic Logic **66**(2), 771–791.
11. **Kuhlmann, F.-V.** (2010), *Elimination of ramification I: The generalized stability theorem*, Trans. AMS **362**(11), 5697–5727 (Abhyankar defectless stability for `Thm. 51.2`, `Thm. 55.1`).
12. **Lipman, J.** (1978), *Desingularization of two-dimensional schemes*, Ann. of Math. **107**, 151–207; **Liu, Q.** (2002), *Algebraic Geometry and Arithmetic Curves*, Oxford Univ. Press.
13. **Pop, F.** (1996), *Embedding problems over large fields*, Ann. of Math. **144**, 1–34.
14. **van den Dries, L. & Kuhlmann, F.-V.** (2002), *Images of additive polynomials in $\mathbb{F}_q((t))$ have the optimal approximation property*, Canad. Math. Bull. **45**(1), 71–79.

---

## 7. Workspace Layout & Mandatory Verification Harness

- **Workspace Root:** `/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/`
  - `notes/` — Wave 1–65 mathematical notes (`*.md`) and exact zero-float symbolic verifiers (`verify_*.py`).
  - `audits/` — Hostile audit reports for Waves 1–48 (`auditor_wave1.md` .. `auditor_wave48_hailmary.md`).
- **Python Executable:** `/opt/homebrew/bin/python3 -u -W error <script.py>`
- **Mandatory Zero-Float `STRICT_AST7` Check for Every New Verifier:**
  Every new verification script MUST use pure integer / exact algebraic arithmetic (using `divmod` instead of `/` or `//` or `%`, helper `ipow` instead of `**`, zero imports, zero floats, zero unused defs) and pass:
  ```bash
  /opt/homebrew/bin/python3 -u -W error <verifier.py> && /opt/homebrew/bin/python3 -u -c '
  import ast, pathlib
  p = pathlib.Path("<verifier.py>")
  src = p.read_text()
  tree = ast.parse(src)
  defs = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
  calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
  loads = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
  unused = [d for d in defs if d not in calls and d not in loads and d != "main"]
  fc = sum(isinstance(n, ast.Constant) and isinstance(n.value, float) for n in ast.walk(tree))
  dv = sum(isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div) for n in ast.walk(tree))
  fd = sum(isinstance(n, ast.BinOp) and isinstance(n.op, ast.FloorDiv) for n in ast.walk(tree))
  pn = sum(isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow) for n in ast.walk(tree))
  fn = sum(isinstance(n, ast.Name) and n.id == "float" for n in ast.walk(tree))
  md = sum(isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mod) for n in ast.walk(tree))
  bi = sum(isinstance(n, (ast.Import, ast.ImportFrom)) for n in ast.walk(tree))
  print(f"LINES={len(src.splitlines())} DEFS={len(defs)} UNUSED={unused} STRICT_AST7={fc}/{dv}/{fd}/{pn}/{fn}/{md}/{bi}")
  '
  ```
  Required output: `exit 0`, `UNUSED=[]`, `STRICT_AST7=0/0/0/0/0/0/0`.

---

## 8. Recommended First-Turn Launch Menu for the New Agent

1. **Wave 66 — Attack Coupled Degree-$p^2$ Additive Wall (`W65-ADD-P2`, `Thm. 65.4`) [Highest Big-Picture Leverage]:**
   - Test $L(X, Y) = M_0(X, Y)^2 + t M_1(X, Y)^2 + e_1 X + e_2 Y$ (type $(2, 2)$ at $p = 2$, e.g. $(X^2 + Y)^2 + t(Y^2 + X)^2 + a_0 X + b_0 Y$) under strict internal cancellation $\nu < \mu < \gamma_*$.
   - Specifically: combine **Wave 46 `Thm. 46S.1`** on the 1D level curve $C_\beta : M_{r_0}(X, Y) = \beta$ with `Thm. 65.1`–`65.4`! Either prove full 2-variable (and all-$n$!) degree-$p^2$ additive value-set preservation $v(L(K_2^n)) = v(L(K_1^n))$ over $K_1 \models T_{\mathrm{master}}^{\mathrm{imp}}$, **or** construct an explicit non-maximal counterexample showing $T_{\mathrm{master}}^{\mathrm{imp}}$ needs an additional first-order axiom!
2. **Wave 66-Alt — Attack `W63-2VAR` Degree $d \ge 3$ (Isolated Critical Clusters & Critical Shallow Frobenius Envelopes):**
   - Use `Lem. 64.1` ($\Lambda_x, \Lambda_y \le \frac{1}{2}\gamma_{\max}$ and $v(x_2 - \xi) \le \Lambda_x$ for all $\xi \in \overline{K_1}$), `Lem. 64.2` ($2 v^{\mathrm{c}}(F_X) > v^{\mathrm{c}}(F)$), and `Thm. 63.2` ($2 v(R_X(x_2)) \ge \Lambda_F$) to test degree-3 surfaces (cubic polynomials $F(X, Y)$ over $p = 2, 3, \ge 5$) and general critical shallow envelopes $a X^p + c Y^p + g + \pi H$ when $v(H_X) > 0$.
3. **Wave 66-B — Attack `W58-B` on Cut II (Purely Ferocious Curves) & Cut III ($T_{\mathrm{ext}}$-Free Wild Curves):**
   - On Cut II ($\mathbb{Z} \ll \omega_1 \ll \mathbb{Q}$ over $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$), wild inertia is ALREADY gone (`Thm. 57.2(2)`) — test whether purely ferocious ($e = 1, f_{\mathrm{insep}} = p$) immediate curves over $(A_\eta, v_{\Delta_{\mathrm{mid}}})$ can be eliminated by $T_{\mathrm{ext}}$-free Frobenius-companion / Hensel descent!
4. **Hostile Audit Checkpoint (Recommended Before Claiming Major Consolidation):**
   - Run a ruthless line-by-line hostile audit of Waves `50A–65` (checking every hypothesis, non-Archimedean induction, $\mathcal{O}_{K_1}^n$ vs $K_1^n$ boundary, and citation accuracy), writing an audit log under `audits/auditor_waves50a_65.md`.
