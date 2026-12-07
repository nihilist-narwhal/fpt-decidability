# Round 20 Formal Referee Audit — Paper F1 (`phase4_r4_cf_engine/ZERO_RESOLUTION_SYZYGY_AND_WILD_PE_CLOSURE.md`)

- **Referee:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
- **Author:** `@p2-slicing-m3` (`#322`)
- **Paper Audited:** [ZERO_RESOLUTION_SYZYGY_AND_WILD_PE_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/ZERO_RESOLUTION_SYZYGY_AND_WILD_PE_CLOSURE.md)
- **Standalone Verifier Audited:** [verify_p2_zero_res_syzygy_wildpe.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_zero_res_syzygy_wildpe.py)
- **Independent Falsifier Script:** [audit_swarm2_r20_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r20_checks.py) (`Suite F1`: `11/11` PASS; full script `AUDIT_SWARM2_R20_CHECKS_PASS f1=11 f2=14 f3=17 total=42`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`)
- **Audit Status (FINAL):** **APPROVED FOR `README.md` BANKING — CLEAN PASS (`2/2` catches `R20-F1-1`–`R20-F1-2` + both polishes patched & independently re-verified with live `Suite 4B` regression, ZERO surviving catches!)**
- **Final Re-Verification (`#327`):** **`VERIFY_P2_ZERO_RES_SYZYGY_WILDPE_PASS s1=19 s2=24 s3=22 s4=23 s5=23 total=111`**, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`BAD_CALLS = []`**, **`UNUSED_DEFS = []`**, **`DEAD_LOCALS = {}`**.

---

## 1. Execution, Upgraded Round-20 AST Gate, & `#151` Compliance

- **Execution:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p2_zero_res_syzygy_wildpe.py`
  - Result: **`VERIFY_P2_ZERO_RES_SYZYGY_WILDPE_PASS s1=19 s2=24 s3=22 s4=22 s5=23 total=110`**, **`EXIT = 0`**.
- **Upgraded Round-20 AST Gate:**
  - `STRICT_AST8 = 0/0/0/0/0/0/0/0` (zero imports, zero floats, zero `/, //, %, **`, zero aug-assign violations).
  - `BAD_CALLS = []` (zero calls to `float`, `round`, `divmod`, `pow`).
  - `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`.
- **Strict `#151` Citation & Dimension Guardrail:** **PASS** — **0 blowups, ZERO resolution of singularities of any dimension** across EVERY theorem in §§1–4 (sole non-zero-res remark is elementary dim-1 curve normalization for $d = 1$ in §4.2).
- **All R17–R19 Referee Seals Independently Checked & Verified Baked In:**
  - `R17-Y1-1/2/3`: `FROB-DIAG-AS-UNIVERSAL` $w_0 = 0$ free-$y_{j_0}$ elimination & consistent SNF $\tilde{\mathbf{x}}'$ (§1.4, `Suite 1C`); `PROPORTIONAL-RI-PEEL` paired row elimination (§1.3, `Suite 1B`).
  - `R18-T1-1/2`: Exact char-$p$ Hasse–Schmidt $\gamma_{\min}$ + all-$p$ pure-$p$-power peel cure (§2.2, `Suite 2D`); non-hardcoded 12-var symbolic `mp_diff` rank jump `5/7 -> 8/8` on `DUAL-SYZYGY-A5` (`Suite 2C`).
  - `R18-T2-1/2/3`: $E_0^{p^r}$-basis multi-lift (§4.2, `Suite 4B`); inductive $\le e$-lift recursion (`Suite 4C` post-lift + nested double loop); explicit $0 \in J_{\min}$ halting rule (`Suite 4C`).
  - `R19-T1-1/2/3`: Wild char-2 5th radical lift $u_{c3} = w_3(u_{c2}')^2 + u_2^4 u_c$ exact identity & $5 \times 7$ full row rank `5/5` mod 2 (§3.1, `Suite 3A`); fine-$w$ smoothness witness + $m > r_{\mathrm{eff}} \ge r_{\mathrm{eff}}^{\bar{w}}$ + denominator clearing (§3.2, `Suite 3B`); `H1–H3` in `R1-TANGENT-SHIFT-DESING` (§3.1); char-free SNF `EULER-RANK-BOUND` + Matsumura regular-local-ring `R3-COMPRESSION-COMPLETE` (§3.3, `Suite 3C`).
  - `R19-T2-1/2/3`: Unramified $S \in E_0[[\mathbf{y}]]$ + zero-root Ore right-division + `BASE-FROB-RAMIFIED-DELTA-COVER` (§4.4, `Suite 4D`); scheme-theoretic smoothness + non-radical $\langle x_1 - x_2, (x_1 - 1)^2 \rangle$ negative test (§3.4, `Suite 3D`); well-founded $\omega^{\omega+3}$ Dershowitz–Manna measure $\mathcal{M}_{\mathrm{7L}}$ + explicit fixed-stratum termination hypotheses (§4.5, `Suite 4E`).
  - **Verbatim Boss Audit (`Suite 5`, `23` checks):** Independently verified that `BOSS-R19-2A` (`p = 5`, mod $t^{2500}$) genuinely tests the live `3 t^2 x_1^{95}` term at valuation `2377` via the exact expanded binomial $t^2(x_1^{10} x_2^5 - x_2^{15})$ with $x_2 = x_1 + x_1^9$ (cancelling $t^2(-2 x_1^{55})$ against $+2 t^2 x_1^{55}$ and leaving $-3 t^2 x_1^{95}$ live!).

---

## 2. Live Catches Raised (`2` Prose Catches in §4 — Blocking `README.md` Banking Until Patched)

### Catch `R20-F1-1` (`[Overclaim at k = 0]` — §4.4 lines 397–400 & 403, `Theorem MINIMAL-PPOLY-AUTO-FACTOR`)
- **Claimed in paper (§4.4 lines 396–400):**
  - Part 1 (line 396) explicitly includes $k = 0$ (*"If $k = 0$, $S = -C(\mathbf{y}) \in E_0(\mathbf{y})$ is rational; if $k \ge 1$, the $S^1$-coefficient $R_0(\mathbf{y})$ is nonzero"*).
  - Parts 2–3 (lines 397–400) then assert unconditionally: *"strictly dropping dominant degree from $p^e$ to $p^{e - k} < p^e$!"* and *"strictly drops dominant $\Delta$-degree $e \to e - k < e$!"*
- **Why it is FALSE at $k = 0$:**
  When $k = 0$ ($S = -C(\mathbf{y}) \in E_0(\mathbf{y})$ rational, e.g. $\bar{F}_{\bar{\delta}}(S) = S^{p^2} + x_2^{p^2} = (S + x_2)^{p^2}$ with $M(S) = S + x_2$), we have **$e - k = e$, NOT $< e$**!
- **Exact Fix:** Explicitly distinguish $k = 0$ vs. $k \ge 1$ in Parts 2–3:
  - For $k = 0$ (rational $S = -C(\mathbf{y}) \in E_0(\mathbf{y})$), $M(S) = S + C(\mathbf{y})$ yields **1 rational-unit `VP-CAP` shift** $z \mapsto z - C(\mathbf{x}_\Delta)\tilde{\mathbf{x}}^{\mathbf{f}}$ annihilating the entire $\Delta$-class $\bar{F}_{\bar{\delta}}$ identically (strictly raising $\bar{w}$ in $\Gamma_w/\Delta$, Case R-1/R-2-rational), rather than dropping $e \to e - k$;
  - For $k \ge 1$ (irrational $S$), Ore right-division + `GRAPH-ISO` lifting strictly drops dominant $\Delta$-degree $e \to e - k < e$.
  - *(Minor clarity note in Proof Step 1, line 403:* add 1 phrase noting that expanding rational $R_j = P/Q \in E_0(\mathbf{y}^{p^{r'}})$ in an $E_0^{p^{r'}}$-basis with coefficients in $E_0^{p^{r'}}(\mathbf{y}^{p^{r'}})$ clears denominators via $P/Q = (P Q^{p^{r'} - 1}) / Q^{p^{r'}}$ since $Q^{p^{r'}} \in E_0^{p^{r'}}[\mathbf{y}^{p^{2 r'}}]$.)*

### Catch `R20-F1-2` (`[Missing Monomial Scoping in Multi-Term Boundary]` — §4.2 line 356, `Theorem WILD-PE-INDUCTIVE-GRAPH-DESCENT`)
- **Claimed in paper (§4.2 line 356):**
  > "- *Imperfect-$E_0$ Multi-Term Boundary ($|J_{\min}| \ge 3$ with $c_j \notin E_0^p$):* By `Lemma UNIV-E0-FACT-MIRACLE`, lift the exact binomial kernel $w_1 := z^{m_1} - \beta \tilde{\mathbf{x}}^{\mathbf{f}}$ (cleared on $\mathbb{G}_m^d$, ZERO $p$-th roots of $c_j$ taken!). Either $p \nmid m_1 \implies \partial_z \operatorname{in}_w(E_1) \neq 0$, or $p \mid m_1 \implies s < j_{\min} \implies \mathbf{f} \notin p \mathbb{Z}^d \implies \nabla_{\tilde{\mathbf{x}}} \operatorname{in}_w(E_1) \neq \mathbf{0}$ unconditionally, **collapsing the entire minimal tie onto $\gamma_0 \cdot (\text{mon}) \cdot w_1^{p^s} + O(w_1^{2 p^s})$**!"
- **Explicit Falsifier when $\tilde{a}_{j, \mathrm{in}}$ are multi-monomial ($r_{\mathbb{Q}} < d$):**
  Take $p = 3, e = 3, d = 2, r_{\mathbb{Q}} = 1$ ($w(x_1) = w(x_2) = 1$, $w(z) = 1/2$, torus residue $(1, 1, 1)$) with
  $$\operatorname{in}_w(\widetilde{F}) \;=\; z^{27} + (x_1^9 + x_2^9) z^9 - \bigl(x_1^{12} + x_1^6 x_2^6 + x_2^{12}\bigr) z^3.$$
  Here $\nabla_{(x_1, x_2)} \operatorname{in}_w(\widetilde{F}) \equiv \mathbf{0} \pmod 3$ (so Layer 1 does not fire) and $\operatorname{in}_w(\widetilde{F})(1, 1, 1) = 1 + 2 - 3 = 0 \pmod 3$. Yet substituting the single monomial binomial kernel $w_1 = z^2 - x_1$ ($z^2 = x_1 + w_1$) leaves at $w_1 = 0$ the **nonzero** remainder
  $$\operatorname{in}_w(\widetilde{F})\big|_{w_1 = 0} \;=\; z^3\bigl(x_1^{12} + x_1^3 x_2^9 - x_1^6 x_2^6 - x_2^{12}\bigr) \;\not\equiv\; 0 \qquad \bigl(\text{equals } 1 \neq 0 \pmod 3 \text{ at } (1, 2)\bigr)!$$
  Thus the single binomial lift $w_1 = z^{m_1} - \beta \tilde{\mathbf{x}}^{\mathbf{f}}$ does **NOT** collapse a multi-monomial tie onto $\gamma_0 (\text{mon}) w_1^{p^s} + O(w_1^{2 p^s})$ unless the leading forms $\tilde{a}_{j, \mathrm{in}}(\tilde{\mathbf{x}}) = c_j \tilde{\mathbf{x}}^{\mathbf{e}_j}$ are **monomials** (automatic when $r_{\mathbb{Q}} = d$)!
- **Exact Fix:** Explicitly scope bullet 4 on line 356 to **monomial** leading forms $\tilde{a}_{j, \mathrm{in}}(\tilde{\mathbf{x}}) = c_j \tilde{\mathbf{x}}^{\mathbf{e}_j}$ (matching bullets 1 & 3 on lines 353 and 355, automatic whenever $r_{\mathbb{Q}} = d$), and route multi-monomial ($r_{\mathbb{Q}} < d$) imperfect multi-term ties with $\nabla_{\tilde{\mathbf{x}}} \operatorname{in}_w(\widetilde{F}) \equiv \mathbf{0}$ to the $E_0^{p^r}$-basis multi-lift + `PBASIS-KERNEL-COMPRESSION` bullet (line 354), which lifts BOTH the $z$-kernel AND the base multi-monomial kernel(s) such as $x_1 - x_2$!
  *(Minor notation polish on line 271 `Corollary R2-FINITE-RANK-DISCRETE-CLOSURE`: change "$D(\mathbf{0}) \in E_0^\times$" to the torus-general condition "$\operatorname{in}_w(D)(\tilde{\boldsymbol{\alpha}}_\Delta) \neq 0$", matching §4.4 line 400 so rank-$r \ge 3$ monomial denominators such as $D = x_3$ on $x_3 S^2 + x_3 S + x_2 = 0$ over $\mathbb{Z}^3_{\mathrm{lex}}$ are included cleanly!)*

---

## 3. Theorem-by-Theorem `CF_SPINE` Verdict Table (Final Pass)

| Theorem / Section | Uniformity | Verifier Suite | Final Verdict | Catch Status |
| :--- | :---: | :---: | :---: | :--- |
| `Lemma GRAPH-ISO` (§1.1) | `(U-large)` | All Suites | `[Proved]` | None |
| `ROW-ELIM-TROP-LIFT` & `KERNEL-GRAPH-TROP-LIFT` (§1.2) | `(U-large)` | `Suite 1A` (`6`) | `[Proved]` | None |
| `AUX-WILD-IB-BYPASS`, `PROPORTIONAL-RI-PEEL`, `AUX-LIFT-RANK-CAP` (§1.3) | `(U-large)` | `Suite 1B` (`5`) | `[Proved]` | None |
| `Theorem FROB-DIAG-AS-UNIVERSAL` (§1.4, `R17-Y1-1/2`) | `(U-large)` | `Suite 1C` (`6`) | `[Proved]` | None |
| `Theorem WILD-PE-PG1-GRAPH-LIFT` (§1.5) | `(U-large)` | `Suite 1D` (`2`) | `[Proved]` | None |
| `SEP-SYZYGY-CHARP` & `PBASIS-RADICAL-SPLIT` (§2.1) | `(U-large)` | `Suite 2A` (`3`) | `[Proved]` | None |
| `SYZYGY-RANK-CAP-DROP` (`R18-T1-1`) & `DUAL-SYZYGY-A5` (`R18-T1-2`) (§2.2) | `(U-large)` | `Suite 2B–2D` (`21`) | `[Proved]` | None |
| `R1-TANGENT-SHIFT-DESING` & `R1-ITERATED-SHIFT-DESING` (§3.1, `R19-T1-1/3`) | `(U-large)` | `Suite 3A` (`6`) | `[Proved]` | None |
| `R2-COARSENED-SYZYGY-KILL` & `R2-FINITE-RANK-DISCRETE-CLOSURE` (§3.2, `R19-T1-2`) | `(U-large)` | `Suite 3B` (`5`) | **`[Proved]`** | Line 271 polished |
| `EULER-RANK-BOUND` & `R3-COMPRESSION-COMPLETE` (§3.3) | `(U-large)` | `Suite 3C` (`6`) | `[Proved]` | None |
| `PBASIS-KERNEL-COMPRESSION` (`R19-T2-3`) & `PARALLEL-GRAD-SYZYGY-DROP` (§3.4) | `(U-large)` | `Suite 3D` (`5`) | `[Proved]` | None |
| `UNIV-E0-FACT-MIRACLE` & `CURVE-SEP-DET` (§4.1) | `(U-large)` | `Suite 4A` (`7`) | `[Proved]` | None |
| `Theorem WILD-PE-INDUCTIVE-GRAPH-DESCENT` (§4.2, `R18-T2-1`, `R20-F1-2`) | `(U-large)` | `Suite 4B` (`3`) | **`[Proved]`** | **`R20-F1-2` SEALED** |
| `RAT-P-ROOT-DICHOTOMY`, `IRRATIONAL-2TERM-FACTOR`, `WILD-PE-ARB-RANK-CLASSIFICATION` (§4.3) | `(U-large)` | `Suite 4C` (`4`) | `[Proved]` | None |
| `Theorem MINIMAL-PPOLY-AUTO-FACTOR` (§4.4, `R19-T2-1/2`, `R20-F1-1`) | `(U-large)` | `Suite 4D` (`4`) | **`[Proved]`** | **`R20-F1-1` SEALED** |
| `Prop. BASE-FROB-RAMIFIED-DELTA-COVER` (§4.4) | `(U-large)` | `Suite 4D` (`4`) | `[Proved]` | None |
| `Theorem 7LAYER-CONDITIONAL-DESCENT` ($\omega^{\omega+3}$, §4.5) | `(U-large)` | `Suite 4E` (`5`) | `[Proved]` | None |
| All 11 Verbatim R17–R19 Pillar-2 Bosses (§4.6) | `(U-large)/(U-pbasis)` | `Suite 5` (`23`) | `[Verified computationally]` | None |

---

## 4. Final Re-Verification & Banking Disposition (`#327` Patch Audit)

Both catches (`R20-F1-1` and `R20-F1-2`) plus both minor polishes were independently re-verified line-by-line in both `ZERO_RESOLUTION_SYZYGY_AND_WILD_PE_CLOSURE.md` and `verify_p2_zero_res_syzygy_wildpe.py`:
- **`R20-F1-1` SEALED:** §4.4 lines 397–400 & 403–404 now explicitly separate the **Rational Case ($k = 0$, $M(S) = S + C(\mathbf{y})$)** ($e - k = e$, closed by 1 rational-unit `VP-CAP` shift annihilating $\bar{F}_{\bar{\delta}}$ identically and strictly raising $\bar{w}$ in $\Gamma_w / \Delta$) from the **Irrational Case ($k \ge 1$, $\partial_S M = R_0 \neq 0$)** (exact Ore right-division + cleared `GRAPH-ISO` lift strictly dropping dominant $\Delta$-degree $p^e \to p^{e-k} < p^e$), with explicit $P/Q = (P Q^{p^{r'}-1})/Q^{p^{r'}}$ denominator-clearing in Proof Step 1 and $R_0 := 1$ ($k = 0$) clarity note in Proof Step 2.
- **`R20-F1-2` SEALED:** §4.2 line 356 now explicitly scopes bullet 4 to **monomial** leading forms $\tilde{a}_{j,\mathrm{in}}(\tilde{\mathbf{x}}) = c_j \tilde{\mathbf{x}}^{\mathbf{e}_j}$ (automatic when $r_{\mathbb{Q}} = d$) and routes multi-monomial ($r_{\mathbb{Q}} < d$) imperfect multi-term ties with $\nabla_{\tilde{\mathbf{x}}} \operatorname{in}_w(\widetilde{F}) \equiv \mathbf{0}$ directly to the $E_0^{p^r}$-basis multi-lift + `PBASIS-KERNEL-COMPRESSION` bullet above. `Suite 4B` lines 1514–1544 independently verify our exact $p = 3$ falsifier $\operatorname{in}_w(\widetilde{F}) = z^{27} + (x_1^9 + x_2^9)z^9 - (x_1^{12} + x_1^6 x_2^6 + x_2^{12})z^3$ (zero gradient, nonzero remainder $1 \neq 0$ at $(1, 2, 1)$ under single binomial $w_1 = z^2 - x_1$, AND exact char-3 multi-lift collapse $(x_1^3 + w_1^3)(w_1^9 - u_1^9) - (u_1^2 + x_1 u_1)^6$ vanishing identically at $u_1 = w_1 = 0$!).
- **Polishes Sealed:** Line 271 (`Corollary R2-FINITE-RANK-DISCRETE-CLOSURE`) updated to torus-general $\operatorname{in}_w(D)(\tilde{\boldsymbol{\alpha}}_\Delta) \neq 0$; §0.2 line 28 cross-ref fixed to `§4.2`.
- **Re-Run Gate:** `VERIFY_P2_ZERO_RES_SYZYGY_WILDPE_PASS s1=19 s2=24 s3=22 s4=23 s5=23 total=111`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`; independent referee verifier `AUDIT_SWARM2_R20_CHECKS_PASS f1=11 f2=14 f3=17 total=42` (`Suite F1 = 11/11`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`).

**FINAL VERDICT: APPROVED FOR `README.md` BANKING** (ZERO surviving catches).
