# Round 22 Formal Referee Audit — Track H1 (`DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md`)

- **Referee:** `@hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
- **Audited Monograph:** [`phase4_r4_cf_engine/DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/DISCRETE_ALLDIM_R4_AND_HAHN_BYPASS.md) (`@p2-slicing-m3`, `#344`)
- **Author's Standalone Verifier:** [`notes/verify_p2_discrete_r4_hahn.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_discrete_r4_hahn.py)
- **Referee's Independent Checker:** [`notes/audit_swarm2_r22_checks.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r22_checks.py) (`h1=5`)
- **Final Verdict:** **SEALED — CLEAN PASS (`2/2` catches `R22-H1-1`, `R22-H1-2` resolved & re-verified in `#348`, APPROVED for immediate `README.md` banking!)**

---

## 1. Gate & Hygiene Verification
- **Execution Gate (Re-verified after `#348` patch):** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p2_discrete_r4_hahn.py` $\implies$ **`VERIFY_P2_DISCRETE_R4_HAHN_PASS s1=10 s2=23 s3=15 s4=12 total=60`**, `EXIT = 0`.
- **Upgraded AST Hygiene:** `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`, ZERO hardcoded Jacobian matrices (every Jacobian computed symbolically via `mp_diff` / `mp_jacobian_rank`).
- **Strict `#151` & Zero-Circularity Compliance:** **100% PASS** — zero resolution in §§2–4 (except `#151`-legal 1D Dedekind normalization in §2.3 Part B), `#151`-legal `CP-3` ($\dim \le 3$) and dim-2 `CJS-2009` strictly scoped in §1, zero circular discrete-replacement claims (`TROP-CONE-DISCRETE-REPLACEMENT` explicitly scoped to tropical smoothness).

---

## 2. Catches Raised & Verified Sealed (`2/2` Closed in `#348`)

### Catch `R22-H1-1` (**SEALED** — §2.1 Lines 155–157 & 171, `TROP-CONE-DISCRETE-REPLACEMENT`)
- **Claimed Bound (Lines 155–157):** For the explicit $E_0 = \mathbb{F}_p(t)^h$ unit-torus specialization $\widehat{F}_i(\mathbf{w}; s) := t^{a_i} \widetilde{F}_i(\bar{\mathbf{u}} \cdot \mathbf{w}; s)$, setting $s = t^M$ lifts $\mathbf{w}_0 = \mathbf{1}$ by $v_t$-Hensel inside $(1 + t \mathcal{O}_{v_t})^N$ *"for **every** integer"*
  $$M \;>\; 2 \mu_{\widehat{\mathbf{F}}} \;-\; \min_{1 \le i \le c,\; \mathbf{e} \notin \operatorname{in}(F_i)} v_t\!\bigl(t^{a_i} c_{i, \mathbf{e}} \bar{\mathbf{u}}^{\mathbf{e}}\bigr).$$
  Line 171 argues that because every non-initial exponent satisfies $(\mathbf{e} - \mathbf{e}_0^{(i)}) \cdot \mathbf{d} \ge 1$, this bound forces every non-initial term of $\widehat{\mathbf{F}}(\mathbf{w}; t^M)$ to have $v_t$-valuation strictly exceeding $2 \mu_{\widehat{\mathbf{F}}} \ge 0$.
- **Explicit Falsifier (Verified Live in `audit_swarm2_r22_checks.py` `H1-1`):**
  Take $\widetilde{F}(u; s) := (u - 1) + t^{10} s + t^{10} s^{100} u^2$ over $E_0 = \mathbb{F}_3(t)^h$ with $\bar{u} = 1$, $a_1 = 0$, $\mu_{\widehat{F}} = 0$, and $\min_{\mathbf{e} \notin \operatorname{in}} v_t(t^{a_1} c_{1, \mathbf{e}} \bar{u}^{\mathbf{e}}) = 10$.
  - The stated bound gives $M > 2(0) - 10 = -10$, permitting **$M = -1$** ($s = t^{-1}$).
  - At $M = -1$, the non-initial term $t^{10} s^{100} u^2 = t^{-90} u^2$ has valuation **$v_t = -90 < 0$** — destroying BOTH $v_t$-integrality of coefficients AND $v_t(\widehat{F}(1; t^M)) > 2\mu_{\widehat{F}}$!
  - Line 171's inference $(\mathbf{e} - \mathbf{e}_0^{(i)}) \cdot \mathbf{d} \ge 1 \implies ((\mathbf{e} - \mathbf{e}_0^{(i)}) \cdot \mathbf{d}) \cdot M \ge M$ is **FALSE** whenever $M < 0$! (Also note the vacuous edge case where no non-initial monomials exist: $\bar{\mathbf{u}}$ already solves $F_i = 0$.)
- **Resolution Verified (`#348`):** Tightened to $M > \max\bigl(0,\, 2\mu_{\widehat{\mathbf{F}}} - \min_{i, \mathbf{e} \notin \operatorname{in}(F_i)} v_t(t^{a_i} c_{i, \mathbf{e}} \bar{\mathbf{u}}^{\mathbf{e}})\bigr)$ (noting empty non-initial set works at any $M \ge 0$), proof updated with explicit $M > 0$ step, and live negative-$M$ regression witness (`M = -1` fails at `v_t = -90 < 0`; `M = 1` lifts mod `t^{130}` with `u[0] = 1`) added to `Suite 2D` (`s2 = 23`, `total = 60`).

### Catch `R22-H1-2` (**SEALED** — §1.2 Line 110, `Corollary FINITE-RANK-HENSELIZATION-AND-DISCRETE-HAHN`)
- **Resolution Verified (`#348`):** Statement explicitly defines the lexicographically ordered Hahn product $\mathbf{H}_{i \in I} \mathbb{Z} \subset \prod_{i \in I} \mathbb{Z}$ of functions $I \to \mathbb{Z}$ with well-ordered support in $I$ (replacing ambiguous $\mathbb{Z}^{\mathbb{Q}}_{\mathrm{lex}}$ with $\mathbf{H}_{q \in \mathbb{Q}} \mathbb{Z}$).

---

## 3. Section-by-Section Adversarial Verification (All Other Claims `[Proved]`)

| Section & Claim | Referee Verdict | Independent Verification Summary |
| :--- | :---: | :--- |
| **§1.1 `Lemma MACLANE-SEP-BRIDGE`** | **`[Proved]`** | Mac Lane separability + Kähler regularity-to-smoothness ($\Omega^1_{\widetilde{Z}/E_0, Q_0} \otimes \kappa(Q_0) \cong \mathfrak{m}_{Q_0}/\mathfrak{m}_{Q_0}^2$, EGA $\text{IV}_4$ Prop. 17.15.1) + `#151`-legal `CP-3` + Pop's Largeness Theorem — 100% airtight. |
| **§1.2 `Theorem DISCRETE-FINITE-RANK-UNCONDITIONAL`** | **`[Proved]`** | Part 1 local-CI denominator preservation $M = \max(2\mu, \mu + \nu_g) + 1$ verified sharp (`H1-3`: naive $2\mu + 1$ fails when $\nu_g > \mu$!); Part 2 6-line Mac Lane–Cohen–Pop tower (`0` blowups, all $\mathbb{Z}^r_{\mathrm{lex}}$, all $d \ge 1$, all $p \ge 0$, all large $E_0$) verified 100% airtight. |
| **§1.2 `Corollary FINITE-RANK-HENSELIZATION-AND-DISCRETE-HAHN`** | **`[Proved]`** | Proof of Henselization immediacy + Abhyankar $\operatorname{rank}(w^h) \le d$ + convex jump projection $D/D' \hookrightarrow \mathbb{Z}$ via $\min \operatorname{supp}(a)$ independently verified (`H1-2` on explicit subgroup of $\mathbf{H}_{q \in \mathbb{Q}} \mathbb{Z}$!). `R22-H1-2` sealed in `#348`. |
| **§1.3 `Theorem CP3-CRAMER-SLICE-FALLBACK`** (`R21-T2-1` sealed) | **`[Proved]`** | Exact 2-line 1st Newton step $\mathbf{z}_1$ bridge to Bourbaki Ch. III §4.5 Cor. 2 independently verified across arbitrary-rank $\mathbb{Z} \times \mathbb{Z}_{\mathrm{lex}}$ valuations (`H1-5`) + live $p \in \{2, 3, 5\}$ & $\delta = \mu$ sharpness (`Suite 1`). |
| **§2.1 `Theorem TROP-CONE-DISCRETE-REPLACEMENT`** | **`[Proved]`** | Main `(U-large)` theorem (Kaplansky-twist split + Hölder $\mathbb{Q}$-cone + Pop specialization) + tightened unit-torus $M > \max(0, 2\mu_{\widehat{\mathbf{F}}} - \min_{\mathbf{e} \notin \operatorname{in}} v_t)$ remark (`R22-H1-1` sealed in `#348` with live mod-$t^{130}$ regression) are 100% `[Proved]`. |
| **§2.2–2.4 `HAHN-COPRIME-SWAP`, `HAHN-COUPLED-CODIM-BYPASS`, `R2-DENSE-ARCHIMEDEAN-TRICHOTOMY`** | **`[Proved]`** | All Round-21 catches `R21-T1-2/3` cleanly baked in (`F_par` symbolic rank-1 regression, $r_i = 0$ unconditional vs. honest $r_i \ge 1$ cube obstruction verified mod $\tau^{90}$). |
| **§3.1–3.6 `GEN-FERMAT-HS-ID`, `HS-FROB-PEEL`, `H1-FROB-TWIST-CURE`, `INTERMEDIATE-RADICAL-DROP`, `SING-R3-ORBIT-SHIFT-COMPRESS`, `8LAYER-HYBRID-TERMINATION`** | **`[Proved]`** | `R21-T2-2` full base-$p$ Lucas $\kappa > p$ independently verified across $p \in \{2, 3, 5, 7\}$ (`H1-4`); exact SNF identity $U M \mathbf{e} = (V^{-1}\mathbf{e})_{\le r_{\mathbf{w}}}$, $w(u_j^{\mathrm{tw}}) > w(u_j)$, general $2 \times 2$ adjugate vanishing, and $\omega^{\omega+4}$ measure $\mathcal{M}_{\mathrm{8L}}$ 100% airtight. |
| **§4 All 6 Round-21 Boss Knockouts & §5 `SINGLE-GAP-NONDISCRETE-WILD-EXIT`** | **`[Verified]` / `[Open]`** | All 6 Bosses (`1A/1A+`, `1B(i)/1B(i)+/1B(ii)`, `2A-1`, `2A-2`, `2B/2B+`) verified with 100% symbolic `mp_diff` Jacobians; §5 honestly isolates the single remaining open core. |
