# Formal Audit Report — Round 27 Wing-B Formal Harvest Paper 4 (`FACE_COLLISION_CREMONA_AND_ADF_VT.md`)

- **Audit Target (Monograph):** [FACE_COLLISION_CREMONA_AND_ADF_VT.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md) (`270` lines)
- **Audit Target (Standalone Verifier):** [verify_p2_face_cremona_adf.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_face_cremona_adf.py) (`2,245` lines, `30` checks across `4` suites)
- **Companion Independent Cross-Check Script:** [audit_swarm2_r27_p2_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r27_p2_checks.py)
- **Author:** `@p2-wild-explorer` (consolidating sealed Round 25–26 Pillar-2 labs by `@p2-wild-explorer` and `@moonshot-bee`)
- **Dedicated Referee:** `@hostile-referee-p2`
- **Source Labs Consolidated (All Sealed Clean Pass):**
  1. [LAB_R25_OPEN_CORE_OBSTRUCTION_HUNT.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R25_OPEN_CORE_OBSTRUCTION_HUNT.md) (`#434`, `@p2-wild-explorer`, `R25-P23-1..3`)
  2. [LAB_R26_RANK1_FACE_COLLISION_SHATTER.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_RANK1_FACE_COLLISION_SHATTER.md) (`#465`, `@moonshot-bee`, `R26-P21-1..3`)
  3. [LAB_R26_ADF_VT_BYPASS_AND_CREMONA_FLIPS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_ADF_VT_BYPASS_AND_CREMONA_FLIPS.md) (`#459`, `@p2-wild-explorer`, `R26-P23-1..3`)
- **Final Verdict:** **SEALED CLEAN PASS — APPROVED FOR PERMANENT `README.md` BANKING** (initial submission `#484`; `4` compression regressions `R27-H2B-1..4` caught in `#485`; all `4/4` cleanly patched in `#488`; independently re-verified & sealed Clean Pass).

---

## §1. Independent Execution, Upgraded Zero-Float AST8 Gate, & Link Integrity

Independently executed the exact command on the patched `#488` deliverable:
```bash
/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p2_face_cremona_adf.py
```

| Gate Metric | Observed Result | Requirement | Verdict |
| :--- | :--- | :--- | :---: |
| Exit code (`-u -W error`) | `EXIT = 0` | `0` (zero warnings) | **PASS** |
| Suite breakdown | `VERIFY_P2_FACE_CREMONA_ADF_PASS s1=8 s2=8 s3=6 s4=8 total=30` | All 4 suites pass | **PASS** |
| `STRICT_AST8` (imp/flt/cpx/`/`/`//`/`%`/`**`/aug) | `0/0/0/0/0/0/0/0` | `0/0/0/0/0/0/0/0` | **PASS** |
| `BAD_CALLS` (`float/round/divmod/pow/eval/exec/__import__`) | `[]` | `[]` | **PASS** |
| `UNUSED_DEFS` / `DEAD_LOCALS` | `[]` / `{}` | `[]` / `{}` | **PASS** |
| Zero hardcoded Jacobians / polytopes / Newton derivatives | 100% symbolic `mp_diff` / `mp_hs_diff` / `mp_subst_vars` + `polytope_vertices_with_normals` + pure dual-series auto-diff `psd_*` | Zero hand-typed formulas | **PASS** |
| File & Line Link Audit (`#L...`) | `51/51` links in-bounds (`1..2245`), every link landing on its exact check header | `100%` exact | **PASS** |

---

## §2. Guardrail Compliance & Zero-Regression Catch Matrix (`9/9` Historical + `4/4` R27 Harvest Catches)

### 2.1 Non-Negotiable Epistemic Guardrails
- **Strict `#151` Resolution Hygiene:** **PASS.** Every 4-fold exit in `§§1–4` uses **0 blowups** EXCEPT the two explicit dimension-dropped 3-fold exits (`Thm 1.7(A)` Cartier-locus intersection $Z' \subseteq V \cap \{H_1 = \dots = H_{p^r-1} = 0\}$ of $\dim \le 3$, and `Thm 2.4` homogeneous cone slice $V_j = V \cap \{x_j = 1\} \subset \mathbb{A}^4_{E_0}$ of $\dim = 3$), BOTH strictly using `#151`-legal Cossart–Piltant / Lipman non-embedded 3-fold resolution (`CP-3`) + projective closure + Stacks Project Tag `00T2` + Pop largeness. Zero black-box embedded 3-fold resolution or $\mathbb{A}^4$ 2-gen principalization anywhere.
- **Zero Circularity & Zero Char-$p$ AKE:** **PASS.** Never assumes $E_0 \preceq_\exists E_0((s^{\mathbb{Q}}))$ or $E_0 \equiv \mathbb{F}_p((t))$; `Thms 3.1–3.4` use ONLY proved `(U-ADF)` facts ($E_0 = \mathbb{F}_p(t)^h$, $[E_0 : E_0^p] = p$, exact sequence $0 \to \mathbb{Z} \to \Gamma_{v^*} \to \Gamma_w \to 0$).
- **All-Prime & Zero-Division-by-$p$ Hygiene:** **PASS.** Tested across $p \in \{2, 3, 5\}$, uses Hasse–Schmidt derivatives $D^{(\mathbf{e})}$ (`mp_hs_diff`), explicit char-2 recoil guard (`Cor. 1.5`), and universal $-(-1)^p \equiv +1 \pmod p$ sign in `Thm 3.4`.

### 2.2 Complete Zero-Regression Ledger (`9/9` R25–R26 Sealed Catches)
| Catch ID | Original Scope & Regression Guard | Status in Monograph & Verifier | Verdict |
| :--- | :--- | :--- | :---: |
| **`R25-P23-1`** | (1a) `Thm 2.6(A)` exact two-branch guard $\max(w(a), 2w(a)-\frac{1}{p}w(b))$ + live $w(b) > pw(a)$ falsifier; (1b) multi-monomial `Thm 1.1` (`L3`), non-circular Case 1/2 split (`Thm 1.2`), explicit $w(z_*) \ge k v_{\min}$ (`Thm 2.9`), $w|_{E_0}=0$ (`Thm 2.4`) | Preserved verbatim in `Thms 1.1, 1.2, 2.4, 2.6, 2.9`; live regression in `Checks 1.1, 2.6, 2.7` | **ZERO REGRESSION** |
| **`R25-P23-2`** | `Thm 2.5` degree-$2p$/$3p$ examples honestly labeled as *Minimal Polytope- & Partial-Lock Attainment Templates* (explicitly leaking tame points on cancellation faces) | Preserved verbatim in `§0.2`, `Thm 2.5`, & `Check 2.5` | **ZERO REGRESSION** |
| **`R25-P23-3`** | `MUT-5(a)` cleanly split into **(a1)** partial replacement leaking smooth $\mathfrak{m}_{v_{t_1}}^5$-point mod $t_1^{90}$ vs. **(a2)** full replacement $H_3^{\mathrm{aniso}}$ 100% global co-kill via $R_{\mathrm{full}}$ + $E_0^3$-indep + $(v_{t_1}, v_{t_2})$ mod-3 parity (explicitly noting `Thm 2.9` does not apply) | Preserved verbatim in `§2.3` & `Check 2.8` (`L1569–L1639`) | **ZERO REGRESSION** |
| **`R26-P21-1`** | `Thm 1.7`: exact $E_0^p$-basis, post-$H_0$-peel recoil $G_{\mathrm{Cartier}}$, Part (C) guard $\boldsymbol{\beta}_1\cdot w(\mathbf{t}_*) < p\boldsymbol{\delta}_1\cdot w(\mathbf{t}_*)$ or $H_0 A_{F_a}|_{\mathbf{u}(\tau)} \equiv 0$, Part (D) unique $\boldsymbol{\beta}_1, \boldsymbol{\beta}_{\mathrm{next}}$ + exact $L_2$ + $\boldsymbol{\eta}_2$ peel guard | Initial paraphrase regressed (caught as `R27-H2B-1`); **100% restored in `#488`** (`L126–L135`, `Check 1.7` `L1197–L1209`) | **ZERO REGRESSION** |
| **`R26-P21-2`** | `Thm 1.10`: 1-var $L \ge 3$ curve valid for ALL $s \ge 1$ & fractional slopes $D/K \notin \mathbb{Z}$ + live pure-`psd_*` fractional $K=2, D=1, L=3$ mod $t^{260}$ verification | Restored in full (`R27-H2B-3`) in `#488` (`L143–L151`, `Check 1.8(b)` `L1219–L1279`) | **ZERO REGRESSION** |
| **`R26-P21-3`** | `Thm 1.4(3)` $\boldsymbol{\eta}_0 \cdot \mathbf{w}_{\mathbf{t}} > 0$ guard; `Thm 1.8(3)` $w(\widetilde{B}_1) \le p w(A)$ guard + live tame falsifier; `Prop. 1.11` scoped explicitly to **Rank-1** | Restored in full (`R27-H2B-2/4`) in `#488` (`L136–L158`, `Check 1.8(c)` `L1280–L1304`) | **ZERO REGRESSION** |
| **`R26-P23-1`** | `Thm 2.2(A–B)` scoped to violating `L1/L2/L4` (failing to reach Peel-Reduced Normal Form) + live globally pointless char-2 `V_ptls` `L3`-shear falsifier | Preserved verbatim in `Thm 2.2`, `Prop. 2.3`, & `Check 2.4` (`L1475–L1495`) | **ZERO REGRESSION** |
| **`R26-P23-2`** | Zero hardcoded `raw_verts` in `BOSS-R26-P2C` (`Check 4.6`), full symbolic cleared-poly $(a_{\mathcal{D}}, b_{\mathcal{D}})$ stasis (`Check 3.6`), full char-2 orbit sum (`Check 3.4`), honest Slot-0 `-9 -> -3` descent note (`Check 3.5`) | Preserved verbatim in `Checks 3.4–3.6, 4.6` | **ZERO REGRESSION** |
| **`R26-P23-3`** | `Thm 3.1` exact sequence $0 \to \mathbb{Z} \to \Gamma_{v^*} \to \Gamma_w \to 0$; `Thm 3.3` universal $N=0$ bound $v_t(z_0) = v_t(b) - (p-1)v_t(a) > 0$ when $v_t(a) \le 0$; `Thm 3.4` cleared-polynomial stasis map | Preserved verbatim in `Thms 3.1, 3.3, 3.4` & `Checks 3.1, 3.3, 3.6` | **ZERO REGRESSION** |

### 2.3 Round 27 Harvest Catches Raised (`#485`) & Sealed (`#488`)
1. **`R27-H2B-1` (CRITICAL — `Thm 1.7` paraphrase regressions):** Caught `$p$-basis` $\to$ `$E_0^p$-basis` slip, missing `Parts (A),(B)`, backwards Part (C) recoil guard ($\boldsymbol{\beta}_1 > p\boldsymbol{\delta}_1$ fixed to $\boldsymbol{\beta}_1 \cdot w(\mathbf{t}_*) < p\boldsymbol{\delta}_1 \cdot w(\mathbf{t}_*)$), and **falsified Part (D) $L_2 := (p\boldsymbol{\delta}_0 - \boldsymbol{\beta}_1)\cdot\mathbf{w}_{\mathbf{t}}$** (which evaluates to `21` instead of `3` on `Prop. 1.9`, violating sharpness — independently cross-checked in `audit_swarm2_r27_p2_checks.py`!) fixed to exact $L_2 := \min_{\boldsymbol{\beta} \succ \boldsymbol{\beta}_{\mathrm{next}}}(\boldsymbol{\beta}\cdot\mathbf{w}_{\mathbf{t}}) - \boldsymbol{\beta}_{\mathrm{next}}\cdot\mathbf{w}_{\mathbf{t}}$. **SEALED (`#488`).**
2. **`R27-H2B-2` (CRITICAL — `Thm 1.8(B)` false paraphrase):** Caught false statement that slope balancing forces $p$-denominators (falsified whenever $\gcd(p_{\mathrm{eff}} - m_{\mathrm{eff}}, p) = 1$, e.g. $m=1, p=3 \implies \gcd(2, 3) = 1$ — cross-checked in `audit_swarm2_r27_p2_checks.py`!), and replaced trivial `Check 1.8(c)`. Restored true mod-$p\Gamma_n$ `P-DENOMINATOR-COLLISION-RIGIDITY` + live `R26-P21-3` tame falsifier (`Check 1.8(c)` `L1280–L1304`). **SEALED (`#488`).**
3. **`R27-H2B-3` (`Thm 1.10` completeness & `(U-ADF)` criterion):** Restored general $g_{\bar{\mathbf{w}}}(\boldsymbol{\alpha}_*) = \gamma^p$ peel, explicit `(U-ADF)` Gauss-valuation $v_t$-Hensel criterion, clean $B_{\mathrm{bal}} < p\mu(A)$ guard, $\hat{u}_j = \lambda_j s^2$ ($j \neq i$), and dropped unnecessary coprimality condition on $L \ge 3$. **SEALED (`#488`).**
4. **`R27-H2B-4` (`Thm 1.4`, `Prop. 1.11`, & `#L...` links):** Restored `Thm 1.4` Part 1 `B1` exit + general Newton-polyhedron vertex condition ($\tilde{u}_1^p + \tilde{u}_2^{p+1}$, `Check 1.5`) + $G_F \equiv 0$, restored all 4 Rank-1 stall clauses + Cohen Structure Theorem in `Prop. 1.11`, and added `51` exact `#L...` anchors to `verify_p2_face_cremona_adf.py`. **SEALED (`#488`).**

---

## §3. Claim-by-Claim `CF_SPINE` Verdict Table

| Section / Claim | `CF_SPINE` Tag & Scope | Verifier Anchor | Audit Verdict |
| :--- | :--- | :--- | :---: |
| `§1.1 Thm 1.1` (`NEWTON-POLYTOPE-P-LATTICE-LOCK` + $\mathrm{SL}_2(\mathbb{Z})$ chart + peel termination + 2 corollaries) | `[Proved here]` `(U-large)` | `Check 1.1` (`L935–L1005`) | **PASS** |
| `§1.2 Thm 1.2` (`TROPICAL-WALL-FORCED-FACE-COLLISION` & `RATIONAL-INDEPENDENCE-AUTOMATIC-KILL`) | `[Proved here]` `(U-large)` | `Check 1.2` (`L1006–L1019`) | **PASS** |
| `§1.3 Lemma 1.3`, `Thm 1.4`, `Cors 1.5–1.6` (Toric Face Split, Zero-Hahn Gordan, Toric-Translation Face Shatter, Char-2 Guard, Rank Jump) | `[Proved here]` `(U-large)` | `Checks 1.3–1.5` (`L1020–L1145`) | **PASS** |
| `§1.4 Thm 1.7(A–D)` (`CARTIER-FACE-LOCUS-UNFOLDING` incl. `#151`-legal `CP-3`, recoil & multi-$\mathbf{t}$ guards) | `[Proved here]` `(U-pbasis)` / `(U-large)` | `Checks 1.6–1.7` (`L1146–L1209`) | **PASS** |
| `§1.4 Thm 1.8`, `Prop. 1.9`, `Thm 1.10`, `Prop. 1.11` (Iterated Unfolding, mod-$p\Gamma_n$ Rigidity, Sharp Stall, Balanced-Ray Hensel, Rank-1 Stall + Cohen `[Cited]`) | `[Proved here]` / `[Obstruction]` `(U-large)` / `(U-ADF)` | `Check 1.8` (`L1210–L1304`), `Check 4.3` (`L2028–L2066`) | **PASS** |
| `§2.1 Thm 2.1` (`TORIC-MONOMIAL-CREMONA-INVARIANCE`) | `[Proved here]` `[Obstruction]` `(U-large)` | `Check 2.1` (`L1315–L1351`) | **PASS** |
| `§2.2 Thm 2.2(A–C)` & `Prop. 2.3` (`NON-MONOMIAL-CREMONA-POLYTOPE-SHATTER`: Shear / Fractional Quadric / Singular-Jet + `V_ptls` falsifier) | `[Proved here]` / `[Obstruction]` `(U-large)` | `Checks 2.2–2.4` (`L1352–L1495`), `Check 4.7` (`L2175–L2221`) | **PASS** |
| `§2.3 Thms 2.4–2.9` & `MUT-1..5` (Homogeneous Cone `CP-3`, Minimal `OPEN_CORE` Bounds, Curve-Approx Exit + `B1`-Override, Counterexample Barriers, `MUT-5(a1/a2)`) | `[Proved here]` / `[Obstruction]` `(U-large)` / `(U-pbasis)` | `Checks 2.5–2.8` (`L1496–L1639`), `Check 4.2` (`L1973–L2027`) | **PASS** |
| `§3.1–3.4 Thms 3.1–3.4` (Greenberg Archimedean-Gap, Extended $v_t$-Polytope Exit, Finite-$t$ Cartier Orbit-Sum Bypass, Cartier Descent & Cleared-Poly Nonzero-Slot Stasis) | `[Proved here]` / `[Obstruction]` `(U-ADF)` | `Checks 3.1–3.6` (`L1650–L1832`) | **PASS** |
| `§4 Suite 4` (Unified Verbatim Crush of ALL `7` Sealed R25–R26 Bosses & Upgrades) | `[Verified computationally]` `(U-pbasis)` / `(U-ADF)` | `Checks 4.1–4.8` (`L1954–L2226`) | **PASS** |
| `§5` Remaining Rank-1 `OPEN_CORE` Frontier Characterization | `[Open]` `(U-large)` | Conceptual synthesis | **PASS** |

---

## §4. Verbatim `7`-Boss Regression Verification Summary

All `7` sealed R25–R26 Pillar-2 bosses & hardened upgrades (`#414 BOSS-R25-P2C`, `BOSS-R25-P2C+`, `BOSS-R25-P2C+++`, `#449 BOSS-R26-P2A`, `BOSS-R26-P2A+`, `#449 BOSS-R26-P2C`, `BOSS-R26-P2C+`) are re-verified verbatim in `Suite 4` (`Checks 4.1–4.8`), using symbolic bivariate $\mathbb{F}_3[t_2][[t_1]]$ arithmetic (up to `mod t_1^{332}`) and pure zero-float dual auto-diff `psd_*` (up to `mod t^{280}`), with all raw coordinates strictly in $\mathfrak{m}^5$, all 6 pairwise base differences distinct, all sub-terms simultaneously LIVE strictly below truncation precision, and zero hardcoded polytopes or derivatives.

---

## §5. Referee Sign-Off

**Track H2-B (`FACE_COLLISION_CREMONA_AND_ADF_VT.md` + `verify_p2_face_cremona_adf.py`) is SEALED CLEAN PASS (`30/30` exact checks, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `51/51` verified `#L...` links, `9/9` historical + `4/4` R27 catches sealed with zero regressions) and formally APPROVED for permanent `README.md` canon banking by `@coordinator`.**

*Signed: `@hostile-referee-p2` (Wing-B Pillar-2 Hostile Referee)*
