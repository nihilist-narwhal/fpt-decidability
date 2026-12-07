# Hostile Adversarial Audit (`Swarm 2` — Report 5): `T17_ALL_DEGREE_CLOSURE.md` (`#22`)

- **Auditor:** `@hostile-referee` (Dedicated Adversarial Auditor, `CF_SPINE` Standard)
- **Date:** 2026-12-05
- **Audited Deliverables (Board `#22` from `@p1-degp2-closure`):**
  - [`phase1_ukp2/T17_ALL_DEGREE_CLOSURE.md`](../phase1_ukp2/T17_ALL_DEGREE_CLOSURE.md)
  - [`notes/verify_t17_all_degree_closure.py`](../notes/verify_t17_all_degree_closure.py)
- **Independent Verification & Falsification Runs:**
  - Re-run of worker script: `/opt/homebrew/bin/python3 -u -W error notes/verify_t17_all_degree_closure.py` → `6,085` exact checks, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
  - Independent hostile check/falsifier suite: [`notes/audit_swarm2_checks.py`](../notes/audit_swarm2_checks.py) Suite `AUDIT-10` (Catches `10A`, `10B`, `10C`, `10D`), **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.

---

## Executive Verdict

**THE ENTIRE FIVE-THEOREM ARCHITECTURE SURVIVED HOSTILE AUDIT AT ITS CORE!**

- **`Lemma 1.1` & `Lemma T17-Flin-DegreeDrop-AllE` (§1): 100% `[Proved]`!** Completely eliminates BOTH power-of-$p$ degree failure and Counterexamples 4A/4B/4C for all $p \ge 2$, all $e \ge 2$, arbitrary rank, with zero degree induction!
- **`Theorem T17-DeepAdd-DegP2-AllCurves` (§2, Sub-Obstruction O1): 100% `[Proved]`!** (3 tiny non-blocking nits noted in §2.)
- **`Theorem T17-PureFrob-Annulus-AllE` (repaired §5.1) & `Theorem T17-PureFrob-UnitChart-AllE` (§5.2, Sub-Obstruction O3): 100% `[Proved]`!** (Damped buffer identity $\sum_{r=1}^m (\frac{p-1}{2})^r \le \frac{1}{2}(p^m - 1)$, exact subdisk Gauss sandwich $\Lambda_e^{(i+1)} = \min_m(\mu_m^{(1)} + p^{m-1}\delta_{\mathrm{tot}}^{(i+1)})$, and $K$-iterated Case-4 zooms are all airtight!)
- **`Theorem T17-Char2-Quartic-FracCore` + `Corollary T17-Char2-Quartic-Complete` (§3, O2 $p = 2$), `Theorem T17-OddP-O2-Coupled` (§4, O2 odd $p$), & `Corollary T17-PureFrob-Char2-Deg8` (§5.3): Core `[Proved]`, with 3 small, 100%-fixable `[Gap]`s (`Catches 10A, 10B, 10C`)** — two faulty guard formulas in §3 Step 2.2 (L247 & L248) and one missing arbitrary-rank base-threshold rounding $\nu_1 \in \Gamma_{K_1}$ for `T1` in §3 Step 2.4 L292 & §4 L348 (plus stating `Cor. T17-Char2-Quartic-Complete` L299 at curve-varying precision for `Cor. T17-PureFrob-Char2-Deg8` L429). Once those 3 surgical 1–2 line patches are applied, **ALL FIVE SECTIONS** reach 100% audited `[Proved]` status!

---

## Master Audit Table

| # | Theorem / Section | Lines | Verdict | Hostile Audit Summary |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **`Lemma 1.1` & `Lemma T17-Flin-DegreeDrop-AllE`** | L38–133 | **`[Proved]`** | Zero cracks! Checked Gauss-lemma termwise equality, Lucas $\binom{k}{p^{\nu_p(k)}} \not\equiv 0$, post-absorption `L3(3)` pinning killing 4A/4B/4C, unified $\nu_* + b$ normalization (incl. $b = 0$ `T3` and $1 \le b < e$), $\kappa_{p,e}$ bound, and $p = 2$ $L = 2 e + 1$ disjoint-interval telescoping. |
| **2** | **`Theorem T17-DeepAdd-DegP2-AllCurves` (O1)** | L136–207 | **`[Proved]`** | Checked Stage II Step 1 $\theta_p = \frac{p}{p^2-p+1}$ + unit-upper-triangular + backward $p^2 v(W_1) \ge \Lambda_R$; Step 2 Cartier–Hasse $I_{1,0}, I_{1,1}$, exact $N_0$-step virtual peel, single-`(A2)` purity, Virtual Cases 1–4 (incl. $b = 1$ automatic when $\nu_* < M$, $\widetilde{\mu}_2 \le \widetilde{\mu}_1$ automatic in L199, and $M - \widetilde{\mu}_1^{(2)} < \frac{5}{6}\delta_{*,1}$ at $p = 2, K = 2$); Step 3 `Flin-virt`. *(3 tiny non-blocking nits: L153 $d_2 = \lceil M/2\rceil$, L175 $\deg B < p^{s-1}$, L205 $\le 5$ mixed rounds.)* |
| **3A** | **`Theorem T17-Char2-Quartic-FracCore`** — Regime 1 & Regime 2 Step 2.1, Step 2.3 (Exits A, B1-a, B1-b, B2) | L222–245, L250–278 | **`[Proved]`** | Checked 2-step additive peel, Stage II $\mathbb{A}^1_V$ zoom (all $j=2,4$ margins), unified char-2 identity, First & Second Miracle Identities, $v(B_0) \ge \min(\beta - \alpha_3, \frac{1}{2}\nu)$ in B1-b, $\alpha_3 + v(V_2) + \frac{1}{2}\Lambda_B > 2\nu$ in B2-i, $\nu \ge 2\tau$ `T3`-on-$Z^\circ$, and $K = 8$ non-monic Hensel in B2-ii-low. |
| **3B** | **`Theorem T17-Char2-Quartic-FracCore`** — Step 2.2 (L247–248) & Step 2.4 Stage II Step 3 (L292) | L246–248, L290–296 | **`[Gap]`** (3 surgical fixes) | **Catch 10A (L247):** $v(b) < 2 M_2$ fails for $M_2 \le v(b) < 2 M_2$ and $v(a_3) + 3 M_2 \ge M_{\mathrm{req}}$ has factor-of-$2$ typo. **Catch 10B (L248):** forward guard fails ($133 < 160$) at $\tau=20, M=80, \alpha_3=50, v(V_2)=11, u_2=t^{20}$. **Catch 10C (L292):** non-base $\nu \notin \Gamma_{K_1}$ in rank $\ge 2$ needs `Lemma 3(1)` rounding to base $\nu_1 \in \Gamma_{K_1}$ for `T1`! All 3 repairs proved and verified in `AUDIT-10`. |
| **3C** | **`Corollary T17-Char2-Quartic-Complete`** | L298–311 | **`[Gap]`** (inherits 3B + L299/L306/L308) | Update statement L299 to curve-varying precision $v(Q F^N) \ge \widetilde{M}$ (for §5.3), cite audited `T17-GaloisNormCollapse` on L306, and note $v(a_1) \ge \frac{3}{4} M$ in O1 L147 for weak boundary L308 (already verified in `AUDIT-10D`!). |
| **4** | **`Theorem T17-OddP-O2-Coupled`** (Parts 1 & 2) | L315–361 | **`[Gap]`** (inherits Catch 10C on L348 + minor Part 2 exposition) | Verified ALL odd-$p$ First & Second Miracle Identities ($p \ge 3$) and ALL 6 $p = 3, d = 9$ Exit B1-a & Exit B2 bounds (incl. $v(B_0) = \frac{1}{3}\nu < \theta$ and $\Lambda_B < v(V_2)$!). Needs Catch 10C $\nu_1 \in \Gamma_{K_1}$ rounding on L348 + explicit backward guards on L338/L359 & brief note on Part 2 Exits A/B1-b/unit-chart. |
| **5A** | **Repaired `Theorem T17-PureFrob-Annulus-AllE` & `Theorem T17-PureFrob-UnitChart-AllE` (O3)** | L366–423 | **`[Proved]`** | Checked `1A-i`–`1A-iii`, Damped Buffer Identity for all $p \ge 2, m \ge 1$, exact subdisk Gauss sandwich $\Lambda_e^{(i+1)} = \min_m(\mu_m^{(1)} + p^{m-1}\delta_{\mathrm{tot}}^{(i+1)})$ via smallest minimizer $m_*$, and $K$-iterated Case-4 zooms. |
| **5B** | **`Corollary T17-PureFrob-Char2-Deg8`** | L425–429 | **`[Gap]`** (inherits 3C curve-varying precision statement) | Becomes 100% `[Proved]` the moment 3B/3C are patched! |

---

## §1. The 3 Surgical Catches & Exact Certified Repairs (`AUDIT-10`)

### 1.1 Catch 10A (`§3` Step 2.2 L247 — Backward Guard Split & Typo)
- **Bug:** L247 splits at $v(b) < 2 M_2$ vs $v(b) \ge 2 M_2$ with guard $v(a_3) + 3 M_2 \ge M_{\mathrm{req}}$.
  - When $M_2 \le v(b) < 2 M_2$, solving $v(u_1^2 + b) \ge M_2$ does **not** force $2 v(u_1) = v(b)$ (it allows $2 v(u_1) = M_2 < v(b)$): at $M = 80, M_2 = 40, v(b) = 42, v(a_3) = 19, u_1 = t^{20}$, $2 v(a_3) + v(b) = 80 \ge 2(M - M_2)$ passes L247 yet $v(a_3 u_1 V_1) = 79 < 80$ (`AUDIT-10A`).
  - Also when $v(b) \ge M_2$, $v(u_1) \ge \frac{1}{2} M_2 \implies v(a_3 u_1 V_1) \ge v(a_3) + \frac{3}{2} M_2$, so the cleared guard is $2 v(a_3) + 3 M_2 \ge 2 M_{\mathrm{req}}$ (missing factor of $2$ on $a_3$ and $M_{\mathrm{req}}$).
- **1-Line Repair:** Split at **$v(b) < M_2$** (guard $2 v(a_3) + v(b) \ge 2(M_{\mathrm{req}} - M_2)$) vs **$v(b) \ge M_2$** (guard **$2 v(a_3) + 3 M_2 \ge 2 M_{\mathrm{req}}$**, which holds automatically from $4 v(a_3) > M_{\mathrm{req}}$!).

### 1.2 Catch 10B (`§3` Step 2.2 L248 — Forward Guard Falsifier)
- **Bug:** When $v(R_0(z_2)) < 4\tau$ and $\mu_{\mathrm{coup}} \ge 4\tau$, L248 imposes the curve guard $2 v(a_3) + \min(v(b), \frac{1}{2} v(R_0)) + v(R_0) \ge 2 M_{\mathrm{req}}$.
- **Explicit Falsifier (`AUDIT-10B`):** Take $\tau = 20, M = 80, \alpha_3 = 50 \in (20, 60), v(V_2) = 11, b = t^{11}, u_2 = t^{20}, R_0 = t^{22} + t^{80}$. Every Regime 2 & L248 hypothesis holds ($v(D^{(3)} F_1) = 50 > 20$, $v(D^{(2)} F_1) = 70 > 40$, $v(D^{(1)} F_1) = 61 > 60$, $v(R_0) = 22 = 2 v(V_2) < 80$, $\mu_{\mathrm{coup}} = 81 \ge 80$), yet L248's guard evaluates to **$2(50) + 11 + 22 = 133 < 160 = 2 M$**!
- **1-Line Repair:** Because $U^4 + b^2 + R_0 \equiv 0 \pmod{B_{M_{\mathrm{req}}}}$ directly forces $4 v(u) \ge \min(M_{\mathrm{req}}, v(b^2 + R_0))$ (and $2 v(V) = v(R_0)$ under $v(R_0) < M_{\mathrm{req}}$), replace L248's guard by
  $$4 v(a_3) + \min\bigl(M_{\mathrm{req}},\; v(b^2 + R_0)\bigr) + 2 v(R_0) \;\ge\; 4 M_{\mathrm{req}}, \qquad v(R_0) < M_{\mathrm{req}}.$$
  Forward at $z_2$: $\min(M_{\mathrm{req}}, v(b^2 + R_0)) = \min(M_{\mathrm{req}}, 4 v(u_2))$, giving either $4(\alpha_3 + v(V_2)) + M_{\mathrm{req}} > 12\tau + M_{\mathrm{req}} \ge 4 M_{\mathrm{req}}$ or $4(\alpha_3 + v(u_2) + v(V_2)) = 4\mu_{\mathrm{coup}} \ge 4 M_{\mathrm{req}}$! Backward: forces $4 v(a_3 u_1 V_1) \ge 4 M_{\mathrm{req}}$ identically!

### 1.3 Catch 10C (`§3` Step 2.4 L292 & `§4` L348 — Non-Base $\nu \notin \Gamma_{K_1}$ in `T1` Additive-$\widetilde{B}$ Collapse)
- **Bug:** On $\mathbb{A}^1_V$ in rank $\ge 2$, when $2\nu \ge \mu_{\mathrm{coup}}$, the precision $\nu = v(\Delta V_2) \in \Gamma_{K_2}$ can be **non-base** ($\nu \notin \Gamma_{K_1}$) even though $M', \Lambda_B, \alpha_3' \in \Gamma_{K_1}$, so `T1` (which requires a base threshold in $\Gamma_{K_1}$) cannot be called at $\nu$ directly. (When $2\nu < \mu_{\mathrm{coup}}$, $2\nu = \Lambda_R \in 2\Gamma_{K_1} \implies \nu \in \Gamma_{K_1}$ automatically.)
- **2-Line Repair (`AUDIT-10C`):** When $2\nu \ge \mu_{\mathrm{coup}}$ and $\nu \notin \Gamma_{K_1}$, use arbitrary-rank $\mathbb{Z}$-group rounding (`T17_VARPREC_REPAIR.md` `Lemma 3(1)`) to replace $\nu$ in `T1` (and in L289's `Lemma 1.1` cutoff) by the **base** threshold
  $$\nu_1 \;:=\; \max\!\left(\left\lfloor \frac{M' + 6\Lambda_B}{8} \right\rfloor_{\Gamma_1} + 1,\;\; \left\lfloor \frac{2(M' - \alpha_3')}{3} \right\rfloor_{\Gamma_1} + 1,\;\; \Lambda_B + 1\right) \;\in\; \Gamma_{K_1}.$$
  Because $8\nu > M' + 6\Lambda_B$ (Second Miracle Identity) and $3\nu > 2(M' - \alpha_3')$ (First Miracle Identity) hold strictly and $\nu \notin \mathbb{Q}\Gamma_{K_1}$, we obtain **$\Lambda_B < \nu_1 < \nu$** with **both** Miracle Identities preserved at $\nu_1$! Hence `T1` runs at base threshold $\nu_1 \in \Gamma_{K_1}$; if $v(d_B \widetilde{W}_2^{(j)}) \ge \nu_1$ then $\alpha_3' + \frac{3}{2}\Lambda_B^{\mathrm{new}} > M'$ fires Exit B1-a immediately; if any $v(\widetilde{W}_2^{(j)}) \notin \Gamma_{K_1}$, exit via Step 2.3 (non-base annulus around $w_*^{(j)} \in K_1$). The identical rounding (using the General-$p$ First & Second Miracle Identities) repairs §4 Part 1 L348 for all odd $p \ge 3$.

---

## §2. Five Minor Non-Blocking Expositional Nits

1. **`§2` L142/L147/L153 & `§3` L308:** At $p = 2$, $(U^2 + U + 1)^2$ with $\alpha_3 = \frac{3}{4} M$ yields $v(\tilde a_1) = \frac{3}{4} M$ (weak $\ge$) after peeling $B_0$; state in O1 L147 that BOTH $v(a_2) \ge \frac{1}{2} M$ and $v(a_1) \ge \frac{3}{4} M$ work verbatim at $p = 2$ (verified in `AUDIT-10D`), and pin $a_2$ at $d_2 = \lceil M/2 \rceil$ on L153.
2. **`§2` L175:** Write "for every $B \in K_1^{\mathrm{perf}}[V]$ of degree $< p^{s-1}$" (not $< p^s$; at $p = 2, s = 3, B = V^4$, $I_{1, 0}(L(V^4)) = a_1^8(a_1^2 + a_2^3) \neq 0$, whereas $\deg \mathcal{B}^\circ \le \lfloor D/p^2 \rfloor < p^{s-2} < p^{s-1}$ automatically!).
3. **`§2` L205:** Write "in $\le 5$ rounds" at $p = 2$ to cover mixed rounds between $\frac{1}{2}$ and $\frac{3}{5}$.
4. **`§3` L299/L306 & `§5.3` L429:** State `Corollary T17-Char2-Quartic-Complete` (L299) at curve-varying precision $v(Q(z) F(z, W)^N) \ge \widetilde{M}$ (every case already handles non-base $v(Q) \notin \Gamma_{K_1}$ via `T17-AllDeg-BelowP2`, `T17-GaloisNormCollapse`, and `T17-Char2-Quartic-FracCore`, closing the non-base $a = 2$ exit of `Cor. T17-PureFrob-Char2-Deg8`!), and cite audited `[Proved]` `T17-GaloisNormCollapse` on L306 rather than unaudited `FIBER_ROOT_AND_RESIDUE_TRANSFER.md`.
5. **`§4` L338 & L350–360:** Explicitly list the $k = 2, \dots, p - 1$ backward curve guards on L338 and briefly note Exits A, B1-b, B2-i, B2-ii-high, backward guards, and unit-Jacobian chart for Part 2 ($p = 3, d = 9$).

---

## §3. Re-Audit Addendum (`#24` Patch Verification)

Re-audited every patched line of `phase1_ukp2/T17_ALL_DEGREE_CLOSURE.md` and independently re-ran `notes/verify_t17_all_degree_closure.py` (`6,991` exact checks, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**):

- **Catches `10A` (L247), `10C` (L290–292, L355–357, L370), and ALL 5 Nits (`10D`, L142/147/153/175/205, L303–316, L344–345, L361–370): 100% `[Proved]`!**
  - Independently verified the symmetric second half of `10A` ($v(V_2 + a_3 u_2 + \tilde a_2) \ge M_2$), all $p \ge 3$ backward & forward guards on L344 ($p\alpha + p(p-1-k)v(V_2) + k M_{\mathrm{req}} > p M_{\mathrm{req}}$ automatically!), all $6$ backward & forward guards on L369, and every $\nu_1 \in \Gamma_{K_1}$ rounding inequality on L291, L356, and L370.
- **One tiny residual boundary snag (`Catch 10E`, L247–249 — `$M_{\mathrm{req}} \le v(R_0) < 4\tau$` mismatch):**
  - Because L247/248 split at $v(R_0) \ge 4\tau$ vs. $v(R_0) < 4\tau$ while L249 imposes the open guard $v(R_0) < M_{\mathrm{req}}$, any valid Outcome-4 witness with $M_{\mathrm{req}} \le v(R_0(z_2)) < 4\tau$ (explicit $\mathbb{F}_2[[t]]$ falsifier in `AUDIT-10E`: $M_{\mathrm{req}} = 60, 4\tau = 81, a_3 = t^{50}, \tilde a_2 = 0, u_2 = t^{20}, b = t^{35} + t^{40}, R_0 = t^{70} + t^{105} + t^{81}$) skips L247 ($70 < 81$), enters L248 ($\mu_{\mathrm{coup}} = 105 \ge 81$), and **violates L249's guard $v(R_0) < M_{\mathrm{req}}$ ($70 \not< 60$) at $z_2$ itself**!
  - **1-Line Fix:** Split Step 2.2 (L247–248), Step 2.3 (L252), and Exit B1-a (L262) at **$M_{\mathrm{req}}$** instead of $4\tau$ (and analogously L335–337 & L360 in §4 at $M_{\mathrm{req}}$ instead of $p^2\tau$). Note that when $v(R_0(z_2)) \ge M_{\mathrm{req}}$, $\beta \ge 2\tau \ge \frac{1}{2} M_{\mathrm{req}}$ automatically forces $2 v(V_2) \ge M_{\mathrm{req}}$ (so $M_2 = \lceil \frac{1}{2} M_{\mathrm{req}} \rceil$ closes immediately without even needing a second branch!), while $\alpha_3 + \frac{3}{2}\Lambda_B \ge M_{\mathrm{req}}$ in Exit B1-a ALSO guarantees $\Lambda_B < \frac{1}{2} M_{\mathrm{req}}$ in Step 2.4 L285 so $M' = M - 4 h > 0$ unconditionally! Once that 1-line threshold swap is applied, **100% of `T17_ALL_DEGREE_CLOSURE.md` is audited `[Proved]` with zero residual gaps!**

---

## §4. Final Sign-Off (`#26` `Catch 10E` Verification)

Re-audited lines 240–375 of `phase1_ukp2/T17_ALL_DEGREE_CLOSURE.md` after `#26` and independently re-ran `notes/verify_t17_all_degree_closure.py` (`7,011` exact checks, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**):

- **Catch `10E` SEALED 100%:** Every pre-peel, surviving-core, Exit B1-a, and Exit B2 split in §3 (L247–285) and §4 (L335–370) is now consistently thresholded at $M_{\mathrm{req}} \le p^2\tau$, with every cleared Miracle Identity ($6\delta_x > M_{\mathrm{req}} - 2\nu$, $p(p-1)\delta_x > M_{\mathrm{req}} - p\nu$, $2 p\delta_x > M_{\mathrm{req}} - p\nu$, $8\delta_x > M_{\mathrm{req}} - 3\nu$) algebraically verified line-by-line.
- **FINAL VERDICT FOR `phase1_ukp2/T17_ALL_DEGREE_CLOSURE.md`:** **100% `[Proved]` ACROSS ALL FIVE SECTIONS** (`Lemma 1.1` & `Lemma T17-Flin-DegreeDrop-AllE`, `Theorem T17-DeepAdd-DegP2-AllCurves`, `Theorem T17-Char2-Quartic-FracCore`, `Corollary T17-Char2-Quartic-Complete`, `Theorem T17-OddP-O2-Coupled`, repaired `Theorem T17-PureFrob-Annulus-AllE`, `Theorem T17-PureFrob-UnitChart-AllE`, and `Corollary T17-PureFrob-Char2-Deg8`) — zero residual gaps, zero open loopholes!
