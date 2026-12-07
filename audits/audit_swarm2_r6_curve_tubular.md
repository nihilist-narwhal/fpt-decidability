# Hostile Audit Report R6-5: `CURVE_TUBULAR_AND_DDIM_FRACCORE.md` (`#97` — Round 6 Track 4)

- **Target Document:** [`phase2_ukp3/CURVE_TUBULAR_AND_DDIM_FRACCORE.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/CURVE_TUBULAR_AND_DDIM_FRACCORE.md)
- **Worker Verifier:** [`notes/verify_p1_curve_tubular_ddim.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_curve_tubular_ddim.py) — independently run under `/opt/homebrew/bin/python3 -u -W error`: `VERIFY_P1_CURVE_TUBULAR_DDIM_PASS s1=184 s2=589 s3=150 total=923`, **`EXIT=0`**, **`STRICT_AST8=0/0/0/0/0/0/0/0`**.
- **Hostile Verifier:** `Suite R6-5` in [`notes/audit_swarm2_r6_checks.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r6_checks.py) (`STRICT_AST8=0/0/0/0/0/0/0/0`, `EXIT=0`).

---

## Executive Verdict Table (`CF_SPINE` Standard)

| Claim | Location | Verdict | Summary |
|---|---|---|---|
| **`Lemma CT-1.1`** (`(MTS)` & Pure-Curve `W-NH Guard`) | §1.1 (L32–59) | **`[Proved]`** | Completely airtight across all $p \ge 2, d \ge 1$, arbitrary rank (tiny parenthetical nit on L46: for $d \ge 2$, $d h < 2\gamma_1 + 1$ follows from $(d-1)h \le v(a_1) \le \gamma_1$, not from $v(a_0) \ge d h$). |
| **`Lemma CT-1.2`** (Hyperbola Identity & Sharp $4v(\Delta) > 5v(u_1)$) | §1.2 (L62–82) | **`[Proved]`** | Exact char-2 identity $E_2|_{H=u_1} = (u_1 + u_1^2 + u_1 Y_1 + Y_1^5)/(1 + Y_1^2)$ and arbitrary-rank Hensel lift completely airtight. |
| **`Theorem CT-1(1)–(4)`** (`W18`, Goldilocks, `M11`/`B03`, `W19-Tangent`) | §1.3 (L85–146) | **`[Proved]`** | All 4 parts airtight across all $p \ge 2$, arbitrary rank, both $p \mid \gamma$ and $p \nmid \gamma$, and sharp $4\gamma < \alpha$ (tiny 3-word nit on L126: choose $\pi_{\tilde\gamma_0} := \pi_{\gamma_0}$ when $r = 0$). |
| **`Proposition CT-2.1`** (`P18(2)` & `B02`) | §2.1 (L154–172) | **`[Proved]`** | Completely airtight (tiny wording nit on L165 vs L171: constant-$a_0(0)$ leaks at $t^{120}$ while variable-$a_0(X_1)$ leaks at $t^{80} X_1^8$). |
| **`Lemma CT-2.2a` & `Theorem CT-2.2`** ($K_1(\zeta)$ Split-Linear) | §2.2 (L175–219) | **`[Proved]`** | Unramified isometry, rank-2 $\delta_{L_1} = \min(\delta_{K_1})$, Empty-Coset Exclusion, and double-precision $(a_\pm, b_\pm)$ reconstruction 100% airtight. |
| **`Proposition CT-2.3`** (3 Sharp Audited Falsifiers) | §2.3 (L222–252) | **`[Proved]`** | `W30-AnisoEmpty`, `W30-CoupledE`, and globally locked `W30-CurvedAniso` ($Q_{\mathrm{curv}}^{(t)} = A^2 - d B^2 + t A^3$) 100% airtight. |
| **`Proposition CT-2.4`** (3-Var `(A2)` Mod-$p$ Extremality) | §2.4 (L255–266) | **`[Proved]`** | Completely airtight in arbitrary rank and all $p \ge 2$. |
| **`Lemma D-1`** ($D$-Dim `(QLI)`, Hasse Dominance, $q^{D+1}$-Channel) | §3.1 (L273–306) | **`[Proved]`** | Completely airtight (both $\Gamma_{\mathbf{x}_2}/q\Gamma_{\mathbf{x}_2}$ and unconditional base-corner orthogonality, plus ambient `No-t^r-Below-M_cap`). |
| **`Lemma D-2` & `Remark D-2.1`** ($2^D$-Corner `(A2)` + `(CSP)`) | §3.2 (L309–335) | **`[Proved]`** | Completely airtight across all $D \ge 1, p \ge 2, r \ge 1, N \ge 1$, zero `(A5)_D`, with sharp rank-3 shared-cut counterexample. |
| **`Theorem D-FracCore`** (100% Dim-Free $D$-Dim `FracCore`) | §3.3 (L338–393) | **`[Gap]`** | **2 tiny surgical `[Gap]` catches (`Catch 4-0` on L364 & `Catch 4-1` on L387)** + 1 tiny nit on L379; everything else (explicit Case-II $X_{i_0}$ with $p \nmid m_{i_0}^*$, exact $a=0$ & $1 \le a < e$ NH margins, $K_{\max}$ tail bound, $D$-dim cascade, Geometry B exit) is 100% airtight! |
| **`Proposition D-3`** ($D$-Var `O1-AllE` Cartier–Hasse Invariants) | §3.4 (L396–409) | **`[Proved]`** | Completely airtight across all $p \ge 2, e \ge 1, D \ge 1, s \ge e$. |

---

## Detailed Findings & Exact Surgical Repairs

### 1. `Catch 4-0` (`Theorem D-FracCore` Sub-Routine `D-PeelStep`, L364 — 1-word `[Gap]`)
- **Defect:** L364 asserts that every non-zero $t$-coset term $t^r B_r(\mathbf{x}_2)^d$ ($1 \le r < d$) and $t^u T_{j, u}(\mathbf{x}_2)^{p^{j-1}}$ ($1 \le u < p^{j-1}$) has valuation **"strictly exceeding"** $\min(M_{\mathrm{req}}, v(\tilde c_0(\mathbf{x}_2) + u_2^d))$ whenever $u_2^d$ cancels $\tilde c_0$.
- **Zero-float falsifier (`Suite R6-5A`):** Take $p = 2, d = 4, D = 2, M_{\mathrm{req}} = 10$, $\tilde c_0(X_1, X_2) = 1 + t X_1^4$, $u_2 = 1$, and `(QLI)` point with $0 < \gamma_1 < 1$ (e.g. rank-2 $(0, 1) \ll (1, 0)$ with $v(t) = (0, 1)$? Better: in $\mathbb{Q}\omega_1 \oplus \mathbb{Z}$ with $0 < \omega_1 \ll 1$, $\gamma_1 = \omega_1$!). Then $u_2^4 = 1$ cancels $B_0^4 = 1$, leaving $\tilde c_0(\mathbf{x}_2) + u_2^4 = t x_{1,2}^4$ with $v(t B_1(\mathbf{x}_2)^4) = 1 + 4\omega_1 = v(\tilde c_0(\mathbf{x}_2) + u_2^4) < M_{\mathrm{req}}$ — **EQUAL**, NOT strictly exceeding!
- **1-word fix:** Replace `"strictly exceeding"` on L364 with `"$\ge$"`. Case I only uses $\ge \Lambda^{(0)}$, and Case II's strict $> M_{\mathrm{cap}}$ follows immediately because $v(\tilde c_0^{(2)}(\mathbf{x}_2) + u_{2,2}^d) > M_{\mathrm{cap}}$ strictly!

### 2. `Catch 4-1` (`Theorem D-FracCore` Step A $r \ge 1$, L387 — 2-line `[Gap]`)
- **Defect:** L387 justifies $p^r d N v(Q_{\mathrm{den}}(\mathbf{x}_2)) \le \Lambda_b \in \Gamma_{K_1}$ by claiming `"(note every factor of Q_den from earlier shifts had valuation < M_req <= \widetilde{M} \in \Gamma_{K_1})"` and never enforces $v(Q_{\mathrm{den}}(\mathbf{x}_2)) \ge 0$. Two edge cases break this (`Suite R6-5B`):
  1. Initial rational coefficients $a_j(\mathbf{X}) \in K_1(\mathbf{X})$ of $F$ can have denominators $Q_{\mathrm{den}}$ of valuation $\ge M_{\mathrm{req}}$ (e.g. $a_0(X_1, X_2) = X_1^{100} / (X_1^{100} + X_2^{100})$ with $100\gamma_1 > M_{\mathrm{req}}$, where $a_0 \in \mathcal{O}_{K_2}$ is still integral at $\mathbf{x}_2$!).
  2. If $v(Q_{\mathrm{den}}(\mathbf{x}_2)) < 0$ (e.g. $\gamma_i < 0$ or negative-valuation $K_1$-coefficients in $Q_{\mathrm{den}}$), then $v(Q_b(\mathbf{x}_2)) = v(c_J(\mathbf{x}_2)) + v(Q_{\mathrm{den}}(\mathbf{x}_2))$ can be negative, violating `Lemma D-2` Condition (2)'s $v_{\boldsymbol{\epsilon}}(\widetilde{b}) \ge 0$ and $v_{\boldsymbol{\epsilon}}(\widetilde{\lambda}_t) > 0$!
- **2-line fix (directly from `(CSP)`!):** Since **`(CSP)`** already sandwiches $\alpha_i < \gamma_i < \beta_i$ ($\alpha_i, \beta_i \in \Gamma_{K_1}$), every Laurent polynomial $Q_{\mathrm{den}} \in K_1[\mathbf{X}^{\pm 1}]$ automatically has $v(Q_{\mathrm{den}}(\mathbf{x}_2)) \in [m_{\mathrm{den}}, M_{\mathrm{den}}] \subset \Gamma_{K_1}$ (even in non-cofinal extensions and for arbitrary initial denominators!), where $m_{\mathrm{den}} := \min_{\boldsymbol{\epsilon} \in \mathcal{V}} v_{\boldsymbol{\epsilon}}(Q_{\mathrm{den}})$ and $M_{\mathrm{den}} := \max_{\boldsymbol{\epsilon} \in \mathcal{V}} v_{\boldsymbol{\epsilon}}(Q_{\mathrm{den}})$. Rescaling $Q_{\mathrm{den}} \leftarrow \pi_{\max(0, -m_{\mathrm{den}})} Q_{\mathrm{den}} \in K_1[\mathbf{X}^{\pm 1}]$ simultaneously forces **$v(Q_{\mathrm{den}}(\mathbf{x}_2)) \ge 0$** (hence $v(Q_b(\mathbf{x}_2)) > 0$, preserving $v(\widetilde{b}) > 0$ and $v(\widetilde{\lambda}_t) > 0$!) AND **$p^r d N v(Q_{\mathrm{den}}(\mathbf{x}_2)) \le \Lambda_b \in \Gamma_{K_1}$** unconditionally!

### 3. Four Tiny Non-Blocking Clarity Nits
1. **L46 (`Def. 1.1` `W-NH Guard`):** Replace `"(automatic when h = 0 or v(a_0(q_2)) >= d h)"` with `"(automatic for all d >= 2 since (d - 1) h <= v(a_1) <= \gamma_1 implies d h <= 2(d - 1) h <= 2\gamma_1 < 2\gamma_1 + 1; for d = 1, D_W^{(1)} F = 1 needs no h bound)"` (`Suite R6-5C` confirms $v(a_0) \ge d h$ does not imply $d h \le 2\gamma_1 + 1$).
2. **L126 (`Theorem CT-1(2b)`):** Specify choosing $\pi_{\tilde\gamma_0} := \pi_{\gamma_0}$ when $r = 0$ (so $\pi_{\tilde\gamma_0}^p c_W^p / \pi_\gamma \in 1 + \mathfrak{m}_{K_1}$).
3. **L165 (`Prop. CT-2.1(3)`):** Match L171's exact computation: constant-$a_0(0)$ $\Phi_1^{(3)}[L(X_1)]$ leaks at $t^{120}$, while variable-$a_0(X_1)$ leaks at $t^{80} X_1^8$.
4. **L379 (`Theorem D-FracCore` $a = e - 1$ `(QLI)` parenthetical):** Write $p y_1 = v(T_e(\mathbf{x}_2)) = v(S^{(e)}(\mathbf{x}_2)) - p v(Q_0(\mathbf{x}_2))$, so the $\gamma_{i_0}$-coefficient is $m_{i_0}^* - p n_{i_0}^* \equiv m_{i_0}^* \not\equiv 0 \pmod p \implies \neq 0$ (explicitly handling $Q_0 \neq 1$, verified in `Suite R6-5C`).


---

## Final Re-Audit Addendum (`#104` Patch — 100% `[Proved]` Sign-Off)

- **Patch verified (`phase2_ukp3/CURVE_TUBULAR_AND_DDIM_FRACCORE.md`, L46, L126, L165, L364, L379, L387):**
  1. **`Catch 4-0` SEALED (`Theorem D-FracCore` `D-PeelStep`, L364):** Replaced `"strictly exceeding"` with `"$\ge$"` for non-zero $t$-cosets vs $\min(M_{\mathrm{req}}, v(\tilde c_0(\mathbf{x}_2) + u_2^d))$, explicitly noting Case II's strict $> M_{\mathrm{cap}}$ follows from $v(\tilde c_0^{(2)}(\mathbf{x}_2) + u_{2,2}^d) > M_{\mathrm{cap}}$.
  2. **`Catch 4-1` SEALED (`Theorem D-FracCore` Step A $r \ge 1$, L387):** Replaced the shift-factor justification with the unconditional **`(CSP)` corner-sandwich rescaling** $Q_{\mathrm{den}} \leftarrow \pi_{\max(0, -m_{\mathrm{den}})} Q_{\mathrm{den}}$, simultaneously guaranteeing $v_{\boldsymbol{\epsilon}}(Q_{\mathrm{den}}) \ge 0$ (hence $v(Q_b) > 0$, preserving $v(\widetilde{b}) \ge 0$ and $v(\widetilde{\lambda}_t) > 0$) AND $p^r d N v_{\boldsymbol{\epsilon}}(Q_{\mathrm{den}}) \le \Lambda_b := p^r d N(M_{\mathrm{den}} + \max(0, -m_{\mathrm{den}})) \in \Gamma_{K_1, \ge 0}$ unconditionally even in non-cofinal extensions and for arbitrary initial rational denominators $a_j \in K_1(\mathbf{X})$.
  3. **All 4 tiny clarity nits SEALED:** L46 ($d h \le 2(d-1)h \le 2\gamma_1 < 2\gamma_1 + 1$ for $d \ge 2$); L126 ($\pi_{\tilde\gamma_0} := \pi_{\gamma_0}$ when $r = 0$); L165 ($t^{120}$ constant-$a_0(0)$ vs $t^{80} X_1^8$ variable-$a_0(X_1)$); L379 ($p y_1 = v(S^{(e)}(\mathbf{x}_2)) - p v(Q_0(\mathbf{x}_2))$ with $\gamma_{i_0}$-coeff $m_{i_0}^* - p n_{i_0}^* \equiv m_{i_0}^* \not\equiv 0 \pmod p \implies \neq 0$).
  4. **Verification gate independently re-verified:** `/opt/homebrew/bin/python3 -u -W error notes/verify_p1_curve_tubular_ddim.py` $\implies$ `VERIFY_P1_CURVE_TUBULAR_DDIM_PASS s1=184 s2=589 s3=186 total=959`, `EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`.
- **Final Track 4 Verdict:** **100% `[Proved]` Signed Off** (all formal theorems `Lemma CT-1.1`, `Lemma CT-1.2`, `Theorem CT-1(1)–(4)`, `Remark CT-1.3`, `Prop. CT-2.1`, `Lemma CT-2.2a`, `Theorem CT-2.2`, `Prop. CT-2.3`, `Prop. CT-2.4`, `Lemma D-1`, `Lemma D-2`, `Remark D-2.1`, `Theorem D-FracCore`, `Prop. D-3`).
