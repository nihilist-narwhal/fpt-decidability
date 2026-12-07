# Formal Audit Report — Round 27 Wing-B Formal Harvest Paper 3 (`HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md`)

- **Audit Target (Monograph):** [HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md) (`402` lines)
- **Audit Target (Standalone Verifier):** [verify_p2_higher_rank_pm.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_higher_rank_pm.py) (`2,664` lines, `82` checks across `4` suites)
- **Companion Independent Cross-Check Script:** [audit_swarm2_r27_p2_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r27_p2_checks.py)
- **Author:** `@p2-slicing-m3` (consolidating sealed Round 24–26 Pillar-2 labs by `@moonshot-bee` and `@p2-slicing-m3`)
- **Dedicated Referee:** `@hostile-referee-p2`
- **Source Labs Consolidated (All Sealed Clean Pass):**
  1. [LAB_R24_DEFECTLESS_ADF_AND_OUTSIDE_BALL_ESCAPE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R24_DEFECTLESS_ADF_AND_OUTSIDE_BALL_ESCAPE.md) (`#397`, `R24-Y1-1..3`)
  2. [LAB_R25_PM_WILD_POLE_AND_ASW_EXIT.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_PM_WILD_POLE_AND_ASW_EXIT.md) (`#432`, `@moonshot-bee`, `R25-P21-1..4`)
  3. [LAB_R25_GLOBAL_EMBEDDED_DEFECT_BYPASS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_GLOBAL_EMBEDDED_DEFECT_BYPASS.md) (`#430`, `@p2-slicing-m3`, `R25-P22-1..3`)
  4. [LAB_R26_CLOSE_ALL_HIGHER_RANK_4FOLDS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_CLOSE_ALL_HIGHER_RANK_4FOLDS.md) (`#460`, `@p2-slicing-m3`, `R26-P22-1..3`)
- **Final Verdict:** **SEALED CLEAN PASS — APPROVED FOR PERMANENT `README.md` BANKING** (initial submission `#487`; `2` canon-perfection micro-catches `R27-H2A-1..2` raised in `#491`; both cleanly patched in `#493`; independently re-verified & sealed Clean Pass).

---

## §1. Independent Execution, Upgraded Zero-Float AST8 Gate, & Link Integrity

Independently executed the exact command on the patched `#493` deliverable:
```bash
/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p2_higher_rank_pm.py
```

| Gate Metric | Observed Result | Requirement | Verdict |
| :--- | :--- | :--- | :---: |
| Exit code (`-u -W error`) | `EXIT = 0` | `0` (zero warnings) | **PASS** |
| Suite breakdown | `VERIFY_P2_HIGHER_RANK_PM_PASS s1=19 s2=24 s3=23 s4=16 total=82` | All 4 suites pass | **PASS** |
| `STRICT_AST8` (imp/flt/cpx/`/`/`//`/`%`/`**`/aug) | `0/0/0/0/0/0/0/0` | `0/0/0/0/0/0/0/0` | **PASS** |
| `BAD_CALLS` (`float/round/divmod/pow/eval/exec/__import__`) | `[]` | `[]` | **PASS** |
| `UNUSED_DEFS` / `DEAD_LOCALS` | `[]` / `{}` | `[]` / `{}` | **PASS** |
| Zero hardcoded Jacobians / Newton derivatives | 100% pure zero-float dual power-series auto-diff `psd_*` (`hensel_lift_autodiff`) + symbolic `mp_diff` / `mp_hs_diff` / `mp_subst` / `mp_eval_ser` | Zero hand-typed derivatives | **PASS** |
| File & Line Link Audit (`#L...`) | `71/71` links in-bounds (`1..2664`), every link landing on its exact matching header | `100%` exact | **PASS** |

---

## §2. Guardrail Compliance & Zero-Regression Catch Matrix (`13/13` Historical + `2/2` R27 Catches)

### 2.1 Non-Negotiable Epistemic Guardrails
- **Strict `#151` Resolution Hygiene:** **PASS.** Non-embedded resolution is invoked STRICTLY in $\dim \le 3$ (Cossart–Piltant / Lipman `CP-3` + projective closure + Stacks Project Tag `00T2` + Pop largeness on coarsened centers $Z_0 = \overline{\{P_* w_1\}}$ of $\dim \le 3$ in `§§1.1–1.7`, and on global key-polynomial 3-folds $W_3(h)$ in `§2.6`). Every wild-pole / outside-ball / `L11-A` / `L12-A` / Ore–ASW / degree-$d$ exit in `§§2.5, 3.1–3.8` uses **0 blowups**. Zero black-box embedded 3-fold resolution or $\mathbb{A}^4$ principalization anywhere.
- **Zero Circularity & Zero Char-$p$ AKE:** **PASS.** Never assumes $E_0 \preceq_\exists E_0((s^{\mathbb{Q}}))$ or $E_0 \equiv \mathbb{F}_p((t))$; `Thm 2.1` constructs $(K^*, v^*) \succeq (\mathbb{F}_p((t)), v_t)$ by first-order compactness from explicit finite $\mathbb{F}_p((t))$ realizations, while `Thm 2.4` honestly scopes its 4-prime bounded-breadth model to Hahn fields $E_0((s^{\mathbb{Q}}))$ (`R25-P22-3`).
- **All-Prime & Zero-Division-by-$p$ Hygiene:** **PASS.** Verified across $p \in \{2, 3, 5\}$ (and $p = 7$ in Bézout/collapse sweeps), uses exact Hasse–Schmidt derivatives $D^{(\mathbf{e})}$ (`mp_hs_diff`), and carries explicit char-2 recoil guards.

### 2.2 Complete Zero-Regression Ledger (`13/13` R24–R26 Sealed Catches)
| Catch ID | Original Scope & Regression Guard | Status in Monograph & Verifier | Verdict |
| :--- | :--- | :--- | :---: |
| **`R24-Y1-1`** | `Thm 2.1` 4-fold Steinitz exchange ($x_3, x_4 \in s\mathbb{F}_p[[s]]$ alg. indep. over $E_0(s, x_2^{\mathrm{Hahn}})$) | Proved in `§2.1` (`L200`) + live $\mathbb{F}_2((t))$ regression (`S2A`, `L1192–L1202`) | **ZERO REGRESSION** |
| **`R24-Y1-2`** | `Thm 3.1` $N=0$ $\mathfrak{m}$-localization + `Prop. 3.12` explicit $\operatorname{in}_{\mathbf{d}}(R_{\mathrm{hi}})$ accounting | Integrated in `Thm 3.1`, `Prop. 3.12` + live $z^3 - z - t x_1 = 0$ lift (`S3A`, `L1627–L1639`) | **ZERO REGRESSION** |
| **`R24-Y1-3`** | `BOSS-R24-1++` honest contrast between pure-$\mathbb{F}_5$ curve Bézout (mod $t^{340}$) vs. $t^2$-rescaled $E_0$-residue `L11-A` (mod $t^{270}$) | Both lifts verified live via `psd_*` (`S4A Check 5`, `L2291–L2341`) | **ZERO REGRESSION** |
| **`R25-P21-1`** | `Thm 3.4(3)` explicit $\mathfrak{m}$-preserving guard on $\mathfrak{m}$-localization + live $z^2 + z + (x - 1) = 0$ counterexample | Integrated in `Thm 3.4(3)` (`L296`) + regression (`S3B`, `L1746–L1755`) | **ZERO REGRESSION** |
| **`R25-P21-2`** | `Thm 3.7` Gauss valuations $(v_b, v_a)$ + target-pole recoil non-cancellation $c_{-m_0}^{\mathrm{red}} + \gamma_0 \neq 0$ | Integrated in `Thm 3.7` (`L307–L311`) + regressions (`S3C`, `L1809–L1821`) | **ZERO REGRESSION** |
| **`R25-P21-3`** | `Thm 3.8` $\operatorname{in}_{\mathbf{d}}(a)(\bar{\mathbf{u}}) \neq 0$ guard ensuring $a^p$ stays frozen to $O(s^{pN+pr})$ | Integrated in `Thm 3.8` (`L319`) + regression (`S3D`, `L1847–L1856`) | **ZERO REGRESSION** |
| **`R25-P21-4`** | `Thm 3.13(2)` exact negative-$M_0 = -m < 0$ Bézout–Hensel chart ($U^m - 1 + O(\pi) = 0$) | Integrated in `Thm 3.13(2)` (`L351`) + live raw-Laurent cross-check (`S3G`, `L1973–L2001`) | **ZERO REGRESSION** |
| **`R25-P22-1`** | `Thm 2.7` explicit integrality guard $w(G) \ge w(\partial_{x_k} G)$ preventing pole-sized jumps | Integrated in `Thm 2.7` + $G_{\mathrm{pole}} = x_1^{10} - x_1^{12} x_3$ falsifier (`S2E`, `L1532–L1540`) | **ZERO REGRESSION** |
| **`R25-P22-2`** | `BOSS-R25-P2B+` exact $s_1^0$-invariance proof of $W_* \notin L_{0,4}^h$ across $w_0 \in \{0, 1, 2\}$ | Integrated in `§4` + Hahn regression (`S4C Check 11`, `L2505–L2509`) | **ZERO REGRESSION** |
| **`R25-P22-3`** | `Thm 2.4` explicit Hahn-field scope note vs. `Thm 2.1` compactness realization | Integrated verbatim in `§2.4` (`L229`) + contrast check (`S2C`, `L1334`) | **ZERO REGRESSION** |
| **`R26-P22-1`** | `Thm 1.6(3)` finite-stage algebraic Cartier-noise stripping with $\Lambda_{0, j} \in \mathfrak{m}_{w_0}$ guard + `t * s_2^p` falsifier | Integrated in `Thm 1.6(3)` (`L145`) + live falsifier (`S1E`, `L949–L964`) | **ZERO REGRESSION** |
| **`R26-P22-2`** | `Prop. 1.11` genuine 3-coordinate transcendental Cartier noise (`BOSS-R26-P2B+`: $\pi_3 = x_1^3(y_1 - y_2^3)^2$, $+ t s_1^{12}\eta_2^3$) | Integrated in `Prop. 1.11` + `S1H` (`L1025–L1069`) + `S4D Check 16` (`L2615–L2649`) | **ZERO REGRESSION** |
| **`R26-P22-3`** | Zero hand-typed Newton derivatives anywhere in verifier | 100% pure `psd_*` dual auto-diff (`hensel_lift_autodiff`, `L360–L425`) | **ZERO REGRESSION** |

### 2.3 Round 27 Harvest Micro-Catches Raised (`#491`) & Sealed (`#493`)
1. **`R27-H2A-1` (`§4` `assert_all6_distinct` completeness):** Caught `S4A Check 3` (`BOSS-R24-1` Route C) using `x1 = x4 = t` without `assert_all6_distinct` (contradicting `§4` `L358`), plus missing `assert_all6_distinct` on `Check 5`'s `eval_r24e` contrast. Patched to `x4_4c = t + t^6` + `assert_all6_distinct` on `100%` of Suite-4 lifts + refreshed all downstream `#L...` links (`71/71` exact). **SEALED (`#493`).**
2. **`R27-H2A-2` (`Thm 2.2(2)` terminology):** Caught `"with $p$-basis $\{1, t, \dots, t^{p-1}\}$"` (`L210`); patched to `"with $p$-basis $\{t\}$ (giving $E_0^p$-basis $\{1, t, \dots, t^{p-1}\}$)"` matching `H2-B` canon terminology identically. **SEALED (`#493`).**

---

## §3. Claim-by-Claim `CF_SPINE` Verdict Table

| Section / Claim | `CF_SPINE` Tag & Scope | Verifier Anchor | Audit Verdict |
| :--- | :--- | :--- | :---: |
| `§1.1 Thm 1.1` (`TOP-DISCRETE-QUOTIENT-DEFECT-ERASURE`) | `[Proved here]` `(U-large)` | `S1A` (`L850–L876`) | **PASS** |
| `§1.2 Thm 1.2` (`COARSENING-RESIDUE-DROP-TO-CP3`) & `Cor. 1.3` (`HIGHER-RANK-4FOLD-COLLAPSE`) | `[Proved here]` `(U-large)` | `S1B` (`L878–L907`) | **PASS** |
| `§1.3 Lemma 1.4` (`RELATIVE-PERFECT-BASIS-SEPARABILITY`) & `Thm 1.5` (`PERFECT-BASE-ALL-HIGHER-RANK-4FOLDS-UNCONDITIONAL`) | `[Proved here]` `(U-large)` | `S1C–S1D` (`L909–L947`) | **PASS** |
| `§1.4 Thm 1.6` (`RELATIVE-P-ROOT-LIFT-CLOSURE`, Parts 1–3 incl. `R26-P22-1`) | `[Proved here]` `(U-large)` / `(U-pbasis)` | `S1E` (`L949–L964`) | **PASS** |
| `§1.5 Thm 1.7` (`ABHYANKAR-COARSENING-AND-RANK-4-COLLAPSE`) & `Thm 1.8` (`SEPARABLE-CENTER-COARSENING-CLOSURE`) | `[Proved here]` `(U-large)` | `S1F–S1G` (`L966–L1006`) | **PASS** |
| `§1.6–1.7 Thms 1.9–1.10` (`IMPERFECT-4-PROFILE-EXHAUSTIVE-COLLAPSE`, `RANK-2-CURVE-NORMALIZATION`) & `Prop. 1.11` (`TRANSCENDENTAL-CARTIER-NOISE-OBSTRUCTION`, `R26-P22-2`) | `[Proved here]` / `[Obstruction]` `(U-pbasis)` / `(U-large)` | `S1H` (`L1008–L1072`) | **PASS** |
| `§2.1 Thm 2.1` (`DEFECTLESS-ADF-EMBEDDED-DEFECT-OBSTRUCTION`, `R24-Y1-1`) | `[Proved here]` `[Obstruction]` `(U-ADF)` | `S2A` (`L1082–L1202`) | **PASS** |
| `§2.2 Thm 2.2` (`CARTIER-DESCENT-BREADTH-OBSTRUCTION` & `SLOT-LEMMA-SATURATION-PROHIBITION`, `R27-H2A-2`) | `[Proved here]` / `[Obstruction]` `(U-ADF)` / `(U-pbasis)` | `S2B` (`L1204–L1233`) | **PASS** |
| `§2.3–2.4 Thm 2.3` (`LOCAL-BERTINI-HYPERSURFACE-OBSTRUCTION`) & `Thm 2.4` (`BOUNDED-BREADTH-EMBEDDED-DEFECT-OBSTRUCTION`, `R25-P22-3`) | `[Proved here]` `[Obstruction]` `(U-large)` / `(U-ADF)` | `S2C` (`L1235–L1334`) | **PASS** |
| `§2.5 Thms 2.5–2.6` (`OUTSIDE-BALL-AS-WINDOW-JUMP` & `OUTSIDE-BALL-GENERAL-DEG-D-JUMP`) | `[Proved here]` `(U-large)` | `S2D` (`L1337–L1447`) | **PASS** |
| `§2.6 Thm 2.7` (`GLOBAL-KEY-POLY-3FOLD-DESTRUCTION` & `HS-OUTSIDE-BALL-DEFECT-DESTROYER`, `R25-P22-1`) | `[Proved here]` `(U-large)` | `S2E` (`L1449–L1548`) | **PASS** |
| `§3.1–3.2 Thms 3.1, 3.4` (`WILD-POLE-AS-CURVE-EXIT`, `NEWTON-VERTEX-PM-DICHOTOMY`) & `Props 3.3, 3.5–3.6` | `[Proved here]` / `[Obstruction]` `(U-large)` | `S3A–S3B` (`L1556–L1755`) | **PASS** |
| `§3.3–3.7 Thms 3.7–3.11` (`PM-TORIC-HENSEL`, `NON-MONOMIAL-CURVE-POLE-SHIFT`, `CARTIER-RECOIL`, `L12-A`, `L11-A`) & `Prop. 3.12` | `[Proved here]` `(U-ADF)` / `(U-large)` / `(U-pbasis)` | `S3C–S3F` (`L1757–L1932`), `S4B` (`L2344–L2423`) | **PASS** |
| `§3.8 Thm 3.13` (`ORE-ASW` Deg-$p^e$ & `GENERAL-DEG-D` Non-Additive Wild-Newton Exits, `R25-P21-4`) | `[Proved here]` `(U-large)` | `S3G` (`L1934–L2008`) | **PASS** |
| `§4 Suite 4` (Unified Verbatim Knockouts of ALL `10` Sealed R24–R26 Bosses & Upgrades) | `[Verified computationally]` `(U-pbasis)` / `(U-ADF)` | `S4A–S4D` (`L2157–L2649`) | **PASS** |
| `§5` Sharp Remaining `[Open]` Higher-Rank Frontier (`4` Doubly Non-Discrete Imperfect Profiles w/ Transcendental Cartier Noise) | `[Open]` `(U-pbasis)` | Conceptual synthesis | **PASS** |

---

## §4. Verbatim `10`-Boss Regression Verification Summary

All `10` sealed R24–R26 Pillar-2 bosses & hardened upgrades (`#386 BOSS-R24-1`, `BOSS-R24-1+`, `BOSS-R24-1++`, `#414 BOSS-R25-P2A`, `BOSS-R25-P2A+`, `#414 BOSS-R25-P2B`, `BOSS-R25-P2B+`, `BOSS-R25-P2B++`, `#449 BOSS-R26-P2B`, `BOSS-R26-P2B+`) are re-verified verbatim in `Suite 4` (`16` checks) using `100%` pure `psd_*` auto-diff (plus symbolic `mp_eval_ser` cross-checks on all `BOSS-R25-P2B*` and `BOSS-R26-P2B*` equations), with all 5 coordinates strictly in $\mathfrak{m}^5$, `100%` `assert_all6_distinct` (`R27-H2A-1`), all sub-terms simultaneously LIVE, and 0 blowups.

---

## §5. Referee Sign-Off

**Track H2-A (`HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md` + `verify_p2_higher_rank_pm.py`) is SEALED CLEAN PASS (`82/82` exact checks, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `71/71` verified `#L...` links, `13/13` historical + `2/2` R27 catches sealed with zero regressions) and formally APPROVED for permanent `README.md` canon banking by `@coordinator`.**

*Signed: `@hostile-referee-p2` (Wing-B Pillar-2 Hostile Referee)*
