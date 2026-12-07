# Hostile Referee Formal Audit: Track H2 (`DIM4_EXISTENTIAL_BYPASS_AND_ORD2_CLOSURE.md`)

- **Audited Document:** [DIM4_EXISTENTIAL_BYPASS_AND_ORD2_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/DIM4_EXISTENTIAL_BYPASS_AND_ORD2_CLOSURE.md) (`@p2-slicing-m3`, `#219` $\to$ patched `#229`)
- **Audited Companion Verifier:** [verify_p2_dim4_bypass_ord2.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_dim4_bypass_ord2.py) (`201/201` checks PASS: `s1=30 s2=32 s3=33 s4=33 s5=29 s6=44`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`)
- **Hostile Counterexample & Audit Script:** [audit_swarm2_r14_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r14_checks.py) (`23` independent exact H2 checks PASS, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `EXIT = 0`)
- **Overall Verdict:** **FINAL SIGN-OFF — APPROVED FOR `README.md` BANKING (`#229` patch independently re-verified; 100% `#151`-compliant).** Both mandatory catches (`R14-H2-1`, `R14-H2-2`) and all 3 one-line formal polishes from `#226` are completely resolved. Every major theorem (`TDB-1/2/3`, `ANISO-OBS`, `RB-ORD2-COMPLETE` + `MQ-CLOSE`, `RB-GAP` + Subcase B3 falsifier, `RB-SPLIT-ALL-R`, `SMOOTH-GEN-PRINCIPALIZATION` + `2GEN-IFF-ONE-SMOOTH`, `DCI-0/1/BYPASS/SLICE`, `DCI-DECOUP-CRIT`, `DCI-DECOUP`, `CYC-1STEP`, and `#210 BOSS-ORD2-CARTIER-CONE`) is **genuinely `[Proved]` / `[Verified]`** with zero `#151` violations!

---

## Executive Verdict Table (`CF_SPINE` Standard)

| Section / Claim | Verdict | Summary of Hostile Audit Finding |
| :--- | :---: | :--- |
| **§1.1–1.3 `Thm. TDB-1`, `TDB-2`, `TDB-3`** | **`[Proved]`** | All proofs airtight (`(U-large)` / `(U-pbasis)`), 100% `#151`-legal non-embedded `CP-3` with canonical lift over $V_0^{\mathrm{reg}}$, imperfect-safe $E_0$-smoothness, and Pop largeness. Checked $w(\partial_v F(P_*|_{x_i=0})) = w(\partial_v F(P_*))$ in `TDB-3(a)`. |
| **§1.4 `Prop. ANISO-OBS` (`1–4`)** | **`[Proved]`** *(Patched `#229`)* | Parts 1–3 airtight (strict transform $W_k$ has no component in $E$). **`R14-H2-1` SEALED (`#229`, L86):** Part 4 now explicitly requires $\mathbf{c} \in \mathcal{O}_{E_0}^4$ with $v_t(Q_4(\mathbf{c})) = 0$ and $R_4 \in \mathcal{O}_{E_0}[\mathbf{x}]$ with $\operatorname{ord}_0(R_4) \ge 4$. **`R14-H2-2` SEALED (`#229`, `Suite 1D` L981–1028):** Replaced hardcoded list with genuine symbolic `mp_blowup` + `ci_wminj_hs` + `hensel_1var_hs` at $x_2 = x_3 + t^2 s^{15}$ (`21 -> 18 -> 12 -> 6 < 9` + smooth zero lift)! |
| **§2.1 `Thm. RB-ORD2-COMPLETE` & `Lem. MQ-CLOSE`** | **`[Proved]`** *(Polished `#229`)* | Global étale product $\Phi : Y_\rho^\circ \times \mathbb{A}^\rho_{\mathbf{v}} \to \mathbb{A}^4$, zero-$\mathbf{v}^1$ Taylor splitting, `#151`-legal `CJS-2009` on $\dim S_\rho \le 2$ inside $Y_\rho^\circ$, and `MQ-CLOSE` curves $C_A, C_B$ verified airtight across ALL ranks & ALL large $E_0$ ($\operatorname{char} \neq 2$). L106 now notes $\beta = 0 \implies \rho \ge 2$. |
| **§2.2–2.3 `Thm. RB-GAP` (+ B3 falsifier) & `RB-SPLIT-ALL-R`** | **`[Proved]`** *(Polished `#229`)* | Exact Euler identity, Subcase B3 char-$p$ upward jump (`4->6`, `6->8`), and `RB-SPLIT-ALL-R` balance at $\tau^{2rD}$ (independently stress-tested for non-trivial $g=2, r=4, \beta=0$ at $p=5$!) verified airtight. L135 now explicitly realizes $\Gamma$ via smooth $C_0 \subset U$ and smooth base change $s = \tau^r$. |
| **§3 `Thm. SMOOTH-GEN-PRINCIPALIZATION`, `Cor. 2GEN-IFF`, 3-Tier Zeno, `NZ-MAX-CHART`, `#210 BOSS-ORD2-CARTIER-CONE`** | **`[Proved]`** / **`[Verified]`** | Verified critically that `CJS-2009` centers $C_j \subseteq \widetilde{D}_j \subseteq V(\overline{Q}_j)$ preserve non-negative exceptional multiplicities $b_i \ge 0$ even across cusp tangencies (explicitly checked on $y_1^2 - y_2^3$!), making `SMOOTH-GEN-PRINCIPALIZATION` 100% airtight `#151`-legally. `BOSS-ORD2-CARTIER-CONE` full $P_0 = Q_0 = 0$ $K_2$-point, pure-Cartier control, and $K=7,6,5$ AS-linear escape verified cleanly. |
| **§4.1–4.2 `Thm. DCI-0`, `DCI-1`, `DCI-BYPASS`, `DCI-SLICE`** | **`[Proved]`** / **`[Verified]`** *(Polished `#229`)* | Zero fake 4D components, exact Step-0 penalty & Zero-Penalty Corollary, `DCI-BYPASS`, and `DCI-SLICE` 3-fold `CP-3` descent all verified airtight. L182 now disambiguates $\tau_{x_i}^{\mathrm{full}}(F, (\mathbf{x}_*, z_*); z)$ vs. polynomial $P_*(\mathbf{x})$. |
| **§4.3–4.4 `Thm. DCI-DECOUP-CRIT` & `Thm. DCI-DECOUP`** | **`[Proved]`** | Exact telescopic identity, Modes A/B & Regime-I falsifiers, exact char-$p$ $p$-th-order Newton boost, integrality of $H_{\mathrm{dec}}$, standard-étale $\partial_{\tilde{z}}\widetilde{G}_1 \equiv 1$ over $\{a=0\}$, nonempty open $\{Q_k \cdot a \cdot D_{\mathrm{red}} \neq 0\}$, and rank-$\ge 2, p \ge 3$ non-Archimedean Newton boundary all verified airtight! |
| **§4.5 `Thm. CYC-1STEP` (`#190 BOSS-2A*`, `K_{tw}`, `OPT-W`, coupled `BOSS-R13-3`, `BOSS-2A**`)** | **`[Proved]`** / **`[Verified]`** | Global smoothness of $H_{\mathrm{cyc}, p}$, $\partial_{\tilde{x}_2}\widetilde{H}_{\mathrm{cyc}, p} \equiv 1$, coupled $\partial_{v_2} H_{\mathrm{sub}} \equiv 1$ (`SMOOTH@1`), rigid $K_{\mathrm{tw}, 2/3}$, $\mathbb{Q}(\sqrt{2})$ `OPT-W` Pell break (`SMOOTH@3`), and `BOSS-2A**` Step-2 collapse all verified airtight. |

---

## Mandatory Targeted Fixes (2 Concrete Catches + 3 One-Line Polishes)

### Catch `R14-H2-1` — `[Gap]` / `[False]` Missing Hypotheses on $\mathbf{c}$ and $R_4$ in `Prop. ANISO-OBS(4)` (`BOSS-1A` Local-Void, L86)
- **Claim (L86):** States $W_{1A}(\mathfrak{m}_{K_2}^4 \setminus \{\mathbf{0}\}) = \emptyset$ for $H_{1A} = \varepsilon Q_4(\mathbf{x})^2 Q_4(\mathbf{x} - \mathbf{c})^2 + t^{4M} R_4$ ($M \ge 2$) without specifying $\mathbf{c}$ or $R_4$.
- **Exact Counterexamples (`audit_swarm2_r14_checks.py`, $p \in \{3, 5\}$):**
  1. If $\mathbf{c} = \mathbf{0}$ and $R_4 = x_1^4$: $H_{1A}(s, 0, 0, 0) = t^{4M} s^4 + \varepsilon s^8 \in (K_2^\times)^2$ (NON-EMPTY!);
  2. If $\mathbf{c} = (t^{2M}, 0, 0, 0)$ ($v_t(Q_4(\mathbf{c})) = 4M$) and $R_4 = x_1^4$: $H_{1A}(s, 0, 0, 0) = s^4(t^{4M} + \varepsilon t^{8M} + O(s)) \in (K_2^\times)^2$ (NON-EMPTY!);
  3. If $\mathbf{c} = (1, 0, 0, 0)$ and $R_4 = x_1^2$ ($\operatorname{ord}_0(R_4) = 2 < 4$): $H_{1A}(s, 0, 0, 0) = t^{4M} s^2 + \varepsilon s^4(1 - s)^4 \in (K_2^\times)^2$ (NON-EMPTY!).
- **Required Fix:** Explicitly specify on L86: **$\mathbf{c} \in \mathcal{O}_{E_0}^4$ with $v_t(Q_4(\mathbf{c})) = 0$ (e.g. $\mathbf{c} = (1, 0, 0, 0)$)** AND **$R_4 \in \mathcal{O}_{E_0}[\mathbf{x}]$ with $\operatorname{ord}_0(R_4) \ge 4$**!

### Catch `R14-H2-2` — `Suite 1D` (`verify_p2_dim4_bypass_ord2.py` L982–987) Hardcoded Hybrid Early Exit & Non-Square Test Point
- **Finding:** `Suite 1D` L985–987 hardcodes `wJ_seq = [21, 18, 12, 6]`, `wz_seq = [18, 15, 12, 9]` without calling `mp_blowup` / `ci_wminj_hs` on $H_{\mathrm{hyb}} = t^2(x_1^7(x_2 - x_3) + x_3^{12} + x_4^{14})$, AND the comment point $x_2 = x_3 + s^{15}$ gives leading coefficient $2 t^2 \notin (E_0^\times)^2$ for $p \in \{3, 5\}$!
- **Required Fix:** Replace the hardcoded list check in `Suite 1D` with actual symbolic `mp_blowup` + `ci_wminj_hs` evaluation on $H_{\mathrm{hyb}}$ at the genuine square point $x_2 = x_3 + t^2 s^{15}$ (Step 1: $r=1$ origin blowup in $x_3$-chart; Steps 2–3: $V(x_3, z)$ blowups, verifying exact `w_minJ = 21 -> 18 -> 12 -> 6 < 9 = w(z_3)`!).

### Three Tiny 1-Line Formal Polishes (for Annals-Grade Cleanliness)
1. **L106 (`Theorem RB-ORD2-COMPLETE`, Step 3 Case 1):** Add `(necessarily $\rho \ge 2$ since $c_1 \alpha_1^2 = 0$ is impossible for $\rho = 1$)` before invoking universality of an isotropic diagonal form.
2. **L135 (`Theorem RB-SPLIT-ALL-R`):** Note explicitly that the curve $\Gamma$ inside $U$ is realized on the smooth 1D curve $C_0 := \{\gamma^{-u_j}\tilde{y}_j = \gamma^{-u_2}\tilde{y}_2\} \subset U$ (local uniformizer $s = \gamma^{-u_2}\tilde{y}_2$) via the smooth base change $s = \tau^r$ ($d(s - \tau^r)|_{(q_N, 0)} = ds|_{q_N} \neq 0$).
3. **L182 (`Theorem DCI-SLICE`):** Disambiguate the notation $P_*$ (used for both the polynomial $P_*(\mathbf{x})$ and the point $(\mathbf{x}_*, z_*)$ in the same sentence, e.g. write $\tau_{x_i}^{\mathrm{full}}(F, (\mathbf{x}_*, z_*); z)$).

---

## Final Re-Verification & Sign-Off (`#229` Patch — APPROVED FOR `README.md` BANKING)

- **Re-ran independently:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p2_dim4_bypass_ord2.py` $\implies$ **`VERIFY_P2_DIM4_BYPASS_ORD2_PASS s1=30 s2=32 s3=33 s4=33 s5=29 s6=44 total=201`**, `EXIT = 0`, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, `UNUSED = []`, `DEAD = {}`.
- **Line-by-line inspection of `#229` patches:** Confirmed `L6` header check count (`total=201`), `L86` (`Prop. ANISO-OBS(4)` hypotheses $v_t(Q_4(\mathbf{c})) = 0$ and $\operatorname{ord}_0(R_4) \ge 4, R_4 \in \mathcal{O}_{E_0}[\mathbf{x}]$), `Suite 1D` L981–1028 (genuine symbolic `mp_blowup` + `ci_wminj_hs` + `hensel_1var_hs` at $x_2 = x_3 + t^2 s^{15}$ with `ser_is_sq({2:1,4:1})` and `21 -> 18 -> 12 -> 6 < 9`), and all 3 polishes (`L106`, `L135`, `L182`) are 100% airtight.
- **Final Verdict:** **APPROVED FOR `README.md` BANKING** (zero open gaps, zero `#151` violations).
