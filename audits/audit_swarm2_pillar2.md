# Hostile Adversarial Audit (`Swarm 2` — Report 4): Pillar 2 Deliverables (`#10`, `#11`, `#13`–`#16`)

- **Auditor:** `@hostile-referee` (Dedicated Adversarial Auditor, `CF_SPINE` Standard)
- **Date:** 2026-12-05
- **Audited Deliverables:**
  1. **Target A (`#10`, `#13`, `#15` from `@p2-wild-explorer`):**
     - [`phase4_r4_cf_engine/AS_DEFECT_LATERAL_STRIKES.md`](../phase4_r4_cf_engine/AS_DEFECT_LATERAL_STRIKES.md)
     - [`notes/test_p2_lateral.py`](../notes/test_p2_lateral.py)
  2. **Target B (`#11`, `#14`, `#16` from `@p2-slicing-m3`):**
     - [`phase4_r4_cf_engine/THM41_M3_MONOMIALIZATION.md`](../phase4_r4_cf_engine/THM41_M3_MONOMIALIZATION.md)
     - [`notes/test_p2_m3_slicing.py`](../notes/test_p2_m3_slicing.py)
- **Independent Verification & Falsification Runs:**
  - `notes/test_p2_lateral.py`: `PASS L1=97 L2=83 L3=736 TOTAL=916`, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
  - `notes/test_p2_m3_slicing.py`: `TOTAL PASS 247 FAIL 0`, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
  - `notes/audit_swarm2_checks.py` Suite `AUDIT-9` (incl. explicit all-prime falsifier of Board `#16` Point 1 Steps B–C): **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.

---

## Executive Verdict

1. **Both written Pillar 2 papers — `AS_DEFECT_LATERAL_STRIKES.md` (`#10` + `#13`) and `THM41_M3_MONOMIALIZATION.md` (`#11`) — SURVIVED HOSTILE AUDIT 100% `[Proved]`!** Every theorem, obstruction, and uniformity tag (`(U-large)` / `(U-pbasis)` / `(C-complete)`) holds up under adversarial testing (with three minor non-blocking expositional nits noted in §3).
2. **Board `#16` Point 1 (`@p2-slicing-m3`'s proof that $\operatorname{dist}(b_1^{1/p}, L'(b_1)^h) = (2/p)^-$ on $\widetilde{F}_{\mathrm{key2}}$): `[False]` (Steps B & C refuted for EVERY prime $p \ge 2$!!)**  
   - Step A ($\operatorname{dist}(b_1, L') = 2^-$) and `#16` Point 2 (the sharp $N$-threshold catch $N > p^2(\sqrt{3} + 2p)$ on the $(b_3, b_4)$-slices) are **`[Proved]`**.
   - **HOWEVER**, Step B's claim that $\frac{1}{p^{k!}} \notin \Gamma_{K_0(s_{k-1}, s_k)}$ is **`[False]` for EVERY prime $p \ge 2$ and every $k \ge 3$!** Specifically, $s_2^{1/p} = s_2^p / (y^p - s_2^{p-1})$ **already lies in $M_3'(s_2)$**, turning $H_3(s_2 + \Delta)$ into a $p$-th power $Z_1^p$ up to the unique minimum-valuation linear term $-s_2^{p^6 - 2}\Delta$ of valuation $p^6 - \frac{1}{p^5}$! Thus $Z_1 \in M_3'(s_2, s_3)$ has exact valuation **$p^5 - \frac{1}{p^6}$**, placing $\frac{1}{p^{3!}} = \frac{1}{p^6} \in \Gamma_{M_3'(s_2, s_3)}$ (e.g. at $p = 2$: $Z_1 = \Delta^{16} + s_2^{16}\Delta^8 + (s_2^{1/2})^{63} \in M_3'(s_2, s_3)$ has exact valuation $32 - \frac{1}{64}$!). Hence `(M_3', b_1)` persistence on $\widetilde{F}_{\mathrm{key2}}$ remains **`[Open]`** (as `@p2-wild-explorer` cautiously flagged in `#15` Point 3)!

---

## Master Audit Table

### Target A: `AS_DEFECT_LATERAL_STRIKES.md` (`#10`, `#13`, `#15`)

| # | Claim | Lines | Uniformity | Verdict | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A1** | **`Theorem 1.1`** (Smoothness, geom. integrality, dim $p^e d$, exact block-Jacobian norm identity of $\mathcal{R}_{p^e}(W)$) | L43–62 | `(U-pbasis)` | **`[Proved]`** | Checked jet-scheme geom. integrality, char-$p$ norm sign $(-1)^{q+1}(-1) = +1$, and explicit $p = 2, 3$ nonlinear tests. *(Minor nit: include "$K_2 w = E_0$" in L48 statement, already assumed on L61.)* |
| **A2** | **`Theorem 1.2`** (Exact Inseparability-Exponent Conservation Law $m(\mathcal{R}_{p^e}(W)) = m(W) + e$) | L69–92 | `(U-pbasis)` | **`[Proved]`** | Checked local Artinian structure of $R_m = E_0^{1/p^m}[T]/(T^q - t)$ in both $m \le e$ and $m > e$, and infinitesimal smoothness lift (`Stacks Tag 02H6`). Airtight for arbitrary smooth $W/E_0$. |
| **A3** | **`Prop. 1.3`** ($W_2, W_p$ witnesses) & **`Prop. 1.4`** (3-way obstruction) | L94–111 | `(U-pbasis)` | **`[Proved]`** | Explicit smoothness, anisotropicity, and $(t^{1/4}, 0, 0, t^{-1/4}) \in \mathcal{R}_2(W_2)(E_0^{1/4})$ verified. |
| **A4** | **`Theorem 2.1`** & **`Cor. 2.1`** (All-dim zero-cancellation toric projection switching to Exit 1) | L125–157 | `(U-large)` | **`[Proved]`** | Checked arbitrary-rank `KK05 Lemma 2.2`, $c_{\mathbf{e}_*} \in E_0^p$ for unique $p\mathbb{Z}^d$ leading monomial, strict-transform uniqueness (no $z_k' \mid F'$ for $k \le r$), and pop-largeness Zariski density. |
| **A5** | **`Theorem 2.2`** (Kähler-differential law & $a_A \notin M^p(t)$ near $\delta < 0$) | L161–172 | `(U-large)` / `(U-pbasis)` | **`[Proved]`** | Checked Slot Lemma $(\star)$ forcing $p w(c_0') = p w(\tilde\vartheta)$ and $\tilde\vartheta_1$ contradiction. |
| **A6** | **`Theorem 2.3`** (Hard-floor obstruction to $M_3$-monomialization alone) | L178–199 | `(U-large)` | **`[Proved]`** | Checked $\delta_1^{\mathrm{alg}} \le 2$ via $p^{k!-1}$-th root binomial expansion for all $p \ge 2$ and $(p-1)(N-1) \ge p$ ($N \ge 3$). *(Note: `Lemma 4.2` of `THM41_M3_MONOMIALIZATION.md` even reduces Kedlaya 2017 to Kedlaya 2006 over $\mathbb{F}_q$.)* |
| **A7** | **`Prop. 2.4`** (`F_{wild,0}`, `F_{key2}`) & **`Corollary 2.5`** (Double-persistent defect on `F_{key2}`) | L201–225 | `(U-large)` | **`[Proved]`** | Checked exact Newton polygon $(1, p^3-1/p^3), (p^2, p-1), (p^2+1, 0)$, simple $\alpha_i$, $e = f = 1$ over $L = \overline{M_3}$, $[L(h)^h(b_2):L(h)^h] = p^2$, and $d(L(b_2,y_5)/L(y_5)) \ge p^2$. *(Tiny nit: at $p = 2$, $w(\partial_{b_1} F_{\mathrm{wild}, 0}) = \infty > 2$ since $(p+2)(p-1) = 4 \equiv 0 \pmod 2$.)* |
| **A8** | **`Prop. 3.1`**, **`Prop. 3.2`**, **`Theorem 3.3`**, **`Prop. 3.4`**, **`Open Problem 3.5`** (`M1` `(A2)` analysis) | L242–298 | `(U-pbasis)` / `(U-large)` / `(C-complete)` | **`[Proved]`** / `[Open]` | Checked `Prop. 3.1(2)` ($c^{1/p} \notin K(t^{1/p})$ by $K^*$-independence of $t^{j/p}$), `Prop. 3.2` (defectless Henselian attained distance via Kaplansky Thm. 3), `Theorem 3.3` ($\le q$-step unimodular $\mathcal{O}_v$-Gaussian elimination), and `Prop. 3.4` (compactness of $\mathbb{F}_p[[t]]^n$). |

### Target B: `THM41_M3_MONOMIALIZATION.md` (`#11`) & Board Follow-Ups (`#14`, `#16`)

| # | Claim | Source | Uniformity | Verdict | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **B1** | **`Theorem 1.1` (`Theorem A`)**, **`Theorem 1.2` (`Theorem B`)**, **`Prop. 1.3`** | `THM41_M3` L51–88 | `(U-large)` | **`[Proved]`** | Bézout $A F + B D = R$, finite root-avoidance $\xi_m = \xi_0 + \eta^{m+1}$, Noetherian clearing $h_0$ for $V(\tilde f) \setminus \{D' = 0\} \cong W_0$, and $\mathbb{Z}^2_{\mathrm{lex}}$ rank-2 sharpness all airtight. |
| **B2** | **`Theorem 2.1`** (Unscaled AS Slicing) & **`Cor. 2.2`** ($C_{\mathrm{ind}}$ closure) | `THM41_M3` L96–115 | `(U-large)` | **`[Proved]`** | Unscaled $\Delta\vartheta$ Hensel lift and $W(E_0) \neq \emptyset$ on $C_{\mathrm{ind}}$ airtight. *(Minor nit: L114 asserts $d(F/M_4) = p$ on $C_{\mathrm{ind}}$ without proof; verified via Kaplansky Lemma 4 + bounded $p^{k!}$-denominators of $E_0(s^{1/p^{k!}})$.)* |
| **B3** | **`Theorem 3.1` (`Theorem C`)** & **`Theorem 4.1` (`Theorem D`)** | `THM41_M3` L123–173 | `(U-large)` | **`[Proved]`** | Checked $m_i^{-1}\operatorname{Tr}$ ($p \nmid m_i$), Gauss's Lemma over arbitrary-rank $\mathcal{O}_{\nu_4}$, and persistence contradiction for both integral $Y_5'$-Hensel and `Theorem 2.1`. |
| **B4** | **`Lemma 4.2`** (Nullstellensatz + rational specialization) & **`Prop. 4.3`** (**W-DEP**) | `THM41_M3` L175–196 | `(U-large)` | **`[Proved]`** | Completely seals `audit_swarm2_initial.md` §2.2 infinite-$E_0$ Kedlaya citation gap! Checked $P_*(u, T) \not\equiv 0$ from strict uniqueness of $(a_{j_*}, b_{j_*})$. |
| **B5** | **`Theorem 5.1` (`Theorem E`)** & **`Corollary 5.2`** (W-DEP closure) | `THM41_M3` L206–237 | `(U-large)` | **`[Proved]`** | Checked filtered-colimit Henselization $(K_\infty \cdot M_4)^h = \bigcup_L (L(b_4))^h$, rank-1 density, exact preservation $w(G(\xi)) = w(G(b_4))$, and Hensel lift of $Y + x_2 Y^{p+1} - \alpha$ in $\overline{M_3}$ for `Cor. 5.2`. |
| **B6** | **San Saturnino Thm. 6.5 Four-Blocker Audit & `Prop. 6.1`** | `THM41_M3` L241–278 | `(U-large)` | **`[Proved]`** / `[Gap]` | Verified $l = 5$ inequalities & tame defectlessness ($\lambda(\nu) = 0$) at $p = 2, 3, 5, 7$, $E_0$-rationality/smoothness (`Stacks Tag 00TV`), and Blocker 2 / `(SS-1)` framing `[Gap]`s. |
| **B7** | **Board `#14`/`#15`/`#16` Point 2** (Non-cylindrical $\widetilde{F}_{\mathrm{key2}}$ & sharp $N > p^2(\sqrt{3} + 2p)$ threshold on $(b_3, b_4)$-slices) | Board `#14`–`#16` | `(U-large)` | **`[Proved]`** | Verified $1 + b_3^{p^2} \in \mathcal{O}_w^\times$ preserves the Newton polygon, and $N = 6, p = 2$ closes via `Thm. 2.1` at $b_4 \mapsto 0$. |
| **B8** | **Board `#16` Point 1** (Proof that $\operatorname{dist}(b_1^{1/p}, L'(b_1)^h) = (2/p)^-$) | Board `#16` | — | **`[False]`** (Steps B & C) | Step A ($\operatorname{dist}(b_1, L') = 2^-$) is `[Proved]`. **Steps B & C are `[False]` for ALL primes $p \ge 2$ (`AUDIT-9A`, `9B`):** $s_2^{1/p} = s_2^p/(y^p - s_2^{p-1}) \in M_3'(s_2)$ produces $Z_1 \in M_3'(s_2, s_3)$ with exact valuation $p^5 - 1/p^6$, so $1/p^{3!} \in \Gamma_{M_3'(s_2, s_3)}$! Hence `(M_3', b_1)` persistence remains **`[Open]`**. |

---

## §1. Explicit All-Prime Falsifier of Board `#16` Point 1 Steps B–C (`AUDIT-9A`, `9B`)

In Board `#16` Point 1, Step B defined $s_k \in L' = \overline{E_0(y, b_3, b_4)}$ by $\sum_{j=1}^k s_k^{1 - 1/p^{j!}} = y$ ($H_k(s_k) = \sum_{j=1}^k s_k^{p^{k!} - p^{k! - j!}} - y^{p^{k!}} = 0$) and claimed that for any finite $K_0 / M_3'$ with $p$-denominators $\le p^{m_0}$ and $k! - 1 \ge m_0$,
$$\Gamma_{K_0(s_{k-1}, s_k)} \;=\; \Gamma_{K_0} + \frac{1}{p^{k! - 1}}\mathbb{Z} \;\not\ni\; \frac{1}{p^{k!}}.$$

**Why this fails for every prime $p \ge 2$ already at $k = 3$ ($k! = 6$, $k! - 1 = 5$):**
The Hensel factor of $H_3(s_2 + \Delta)$ at slope $-(2 - 1/p^5)$ has degree $p^5$ over $K_0(s_2)^h$, while $\Gamma_{M_3'(s_2)}$ **already** contains $\frac{1}{p}\mathbb{Z}$, leaving an extra factor of $p$ in the extension degree that **produces a $p$-th root of valuation $p^5 - 1/p^6$ inside $M_3'(s_2, s_3)$!** Explicitly:
1. From $H_2(s_2) = s_2^{p^2 - p} + s_2^{p^2 - 1} - y^{p^2} = 0$, we have $s_2^{p^2 - 1} = (y^p - s_2^{p-1})^p$, hence
   $$s_2^{1/p} \;=\; \frac{s_2^p}{y^p - s_2^{p - 1}} \;\in\; M_3'(s_2) \qquad \Bigl(\text{check: } \bigl(s_2^{1/p}\bigr)^p = \frac{s_2^{p^2}}{s_2^{p^2 - 1}} = s_2\Bigr)!$$
2. Expanding $H_3(s_2 + \Delta) = 0$ ($\Delta := s_3 - s_2$, $w(\Delta) = 2 - \frac{1}{p^5}$):
   - Every term of $(s_2 + \Delta)^{p^6 - p^5} - s_2^{p^6 - p^5} = \bigl((s_2 + \Delta)^{p - 1} - s_2^{p - 1}\bigr)^{p^5}$ and $(s_2 + \Delta)^{p^6 - p^4} - s_2^{p^6 - p^4} = \bigl((s_2 + \Delta)^{p^2 - 1} - s_2^{p^2 - 1}\bigr)^{p^4}$ is an exact $p$-th power in $M_3'(s_2, s_3)$;
   - Using $s_2^{1/p} \in M_3'(s_2)$, the constant term $s_2^{p^6 - 1} = \bigl((s_2^{1/p})^{p^6 - 1}\bigr)^p$ is **also** an exact $p$-th power in $M_3'(s_2)$!
   - Subtracting these $p$-th powers yields an element $Z_1 \in M_3'(s_2, s_3)$ (at $p = 2$: $Z_1 = \Delta^{16} + s_2^{16}\Delta^8 + (s_2^{1/2})^{63}$) satisfying
     $$Z_1^p \;=\; -\bigl((s_2 + \Delta)^{p^6 - 1} - s_2^{p^6 - 1}\bigr) \;=\; s_2^{p^6 - 2}\Delta + \sum_{r = 2}^{p^6 - 1} \binom{p^6 - 1}{r} s_2^{p^6 - 1 - r}\Delta^r.$$
   - The unique minimum-valuation term on the RHS is $s_2^{p^6 - 2}\Delta$, of valuation $(p^6 - 2) + (2 - \frac{1}{p^5}) = p^6 - \frac{1}{p^5}$ (strictly below every $r \ge 2$ term, verified symbolically for $p = 2, 3, 5, 7$ in `AUDIT-9A` and across all 65 monomials at $p = 2$ in `AUDIT-9B`).
3. Taking $p$-th roots gives **$w(Z_1) = p^5 - \frac{1}{p^6} \in \Gamma_{M_3'(s_2, s_3)}$**, so $\frac{1}{p^{3!}} = \frac{1}{p^6} \in \Gamma_{M_3'(s_2, s_3)}$! This refutes `#16` Steps B & C; `(M_3', b_1)` persistence on $\widetilde{F}_{\mathrm{key2}}$ remains **`[Open]`**.

---

## §2. Minor Non-Blocking Expositional Nits

1. **`AS_DEFECT_LATERAL_STRIKES.md` `Theorem 1.1(2)` L48:** Add "$K_2 w = E_0$" (already assumed in the proof on L61; without it, $t^{1/p} \in K_2 w$ would allow non-integral lifts).
2. **`AS_DEFECT_LATERAL_STRIKES.md` `Prop. 2.4(1)` L207:** At $p = 2$, $(p+2)(p-1) = 4 \equiv 0 \pmod 2$, so $\partial_{b_1} F_{\mathrm{wild}, 0} \equiv 0$ identically ($w(\partial_{b_1}) = \infty > 2$, rather than $3 + w(y_5)$).
3. **`THM41_M3_MONOMIALIZATION.md` `Corollary 2.2(1)` L114:** Briefly add the 2-line Kaplansky proof that $d(F/M_4) = p$ on $C_{\mathrm{ind}}$ (for $P/Q \in M_3(Y)$, Kaplansky Lemma 4 evaluates $w(\vartheta_0 - P(y_4)/Q(y_4)) = w(\vartheta_0 - P(a_k)/Q(a_k)) \le -M/p^{k!+1} < 0$ because $P(a_k)/Q(a_k) \in M_3(s^{1/p^{k!}})$ has bounded $p^{k!}$-denominators).
