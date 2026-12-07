# Independent Hostile Referee Report: Phase 1C Master Theorems (`T17-*`) & The `F4` Cofinal Descent Bridge

**Date:** 2026-12-05  
**Scope:** Independent hostile audit of the two load-bearing unrefereed pillars of the $\mathrm{Th}(\mathbb{F}_p((t)), t)$ decidability chain, held to the exact rigor standard of [`CF_SPINE_R4_DIM4.md`](../phase4_r4_cf_engine/CF_SPINE_R4_DIM4.md):
- **Audit Target A (Phase 1C):** [`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`](../phase1_ukp2/ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md), [`ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md`](../phase1_ukp2/ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md), [`ALL_PRIME_MONIC_DEGP_ON_CURVES.md`](../phase1_ukp2/ALL_PRIME_MONIC_DEGP_ON_CURVES.md), and [`notes/verify_core_t17_galois_norm_and_below_p2.py`](../notes/verify_core_t17_galois_norm_and_below_p2.py).
- **Audit Target B (`F4` Descent Bridge):** [`AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md`](../AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md), [`core_spine/LAUNCHPAD_AUDIT.md`](../core_spine/LAUNCHPAD_AUDIT.md), [`core_spine/ADDENDUM_L4_P17_P18.md`](../core_spine/ADDENDUM_L4_P17_P18.md), and the actual `F4` proof in [`phase2_ukp3/SOLVABILITY_TRANSFER_FOLLOWUP.md`](../phase2_ukp3/SOLVABILITY_TRANSFER_FOLLOWUP.md) §4 (lines 127–148).
- **Independent Hostile Falsifier & Verifier:** [`notes/audit_2026_12_05_checks.py`](../notes/audit_2026_12_05_checks.py) (zero floats, exact rank-2/rank-3 $\mathbb{Z}$-group and finite-field arithmetic; `EXIT=0`, 190,446 checks + 4 explicit falsifiers confirmed).

**Strict Status Labels:** `[Proved]`, `[Gap]`, `[False]`, `[Overclaim]`, `[Open]`.

---

## 0. Executive Verdict & Master Summary Table

1. **Target B (`F4` Cofinal Descent Bridge, $E = K_2 w \models \text{(A1)–(A4)}$) SURVIVES HOSTILE AUDIT COMPLETELY.** All four axiom schemes `(A1)`, `(A2)`, `(A3)`, and normalized `(A4)` genuinely descend to $(E = K_2 w, \bar v_2)$ with zero coarse trapping (only one tiny expositional clarification needed in the `(A3)` mixed-box step for intermediate coordinates in $[\eta_1, \eta_0)$). Architectural boundary: `(A5)` is **not** proved to descend to $E$ (`[Open]`), so `F4` remains valid only for transfer theorems invoking `(A5)` solely on the lower field $K_1$, and only for bounded $\mathrm{UKP}_n$ (not $d \neq 0$ inequations).
2. **Target A (Phase 1C) SPLITS SHARPLY:**
   - The **algebraic reduction engines** (`T17-WeightedHensel`, `T17-GaloisNormCollapse`, `T17-OptimalCut-VarPrec`, `T17-NonAddHasse`, and `T17-Monic-DegP` at fixed base precision) are **genuinely powerful and sound at their core**, needing only concrete, cleanly fixable repairs (replacing non-$\sigma$-invariant $R_{\mathrm{norm}}$ by $R_{\mathrm{norm}}^2$ or $J_{\mathrm{norm}}$; passing from reducible/disconnected étale covers $Z'$ to the unique connected component $C' \subseteq Z'$ containing $z_2'$; carrying explicit integrality guards; and supplying the $\mathcal{L}(E)$/Laurent-head justification in `T17-Monic-DegP` Step 3).
   - **HOWEVER, `Theorem T17-VarPrec` (curve-varying precision at $d = p$, non-base $v(Q) \notin \Gamma_{K_1}$) IS BROKEN IN BOTH BRANCH D CASE I AND CASE II**, with explicit rank-2 counterexamples to the proof's Newton–Hensel margin (Case I), linear surviving-valuation law $\alpha + p k \gamma_*$ and Presburger $\gamma_1$-selection (Case II), non-integral $\widehat{W} = U^{k_Q} W$ for $k_Q < 0$, and the floor-vs-ceil formula in `T17-AllDeg-BelowP2` line 100. Moreover, naively importing `T17-Monic-DegP` Step 3's base sub-annulus `(A2)` peel into `T17-VarPrec` **also fails in rank $\ge 2$** when $e_1(U)$ has nonzero slope.
   - **Consequence for `Theorem T17-AllDeg-BelowP2`:** Unconditionally `[Proved]` for **$1 \le d < p$** (which never calls `T17-VarPrec`, once connected-component descent and integrality guards are added), but **`[Overclaim]` / `[Gap]` for $p \le d < p^2$ and $d = p^2$** whenever $v(Q(z_2)) \notin \Gamma_{K_1}$ at the $d = p$ base case.

| # | Audited Claim / Theorem | Source | Label | Key Finding / Repair or Counterexample |
|---|---|---|---|---|
| **A1a** | `T17-WeightedHensel` (monic, arbitrary-rank $\mathbb{Z}$-group) | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` §1 | **`[Proved]`** | Arbitrary-rank $\delta_s = \lfloor s\mu/p^r\rfloor_{\Gamma_K}$ and $\Delta(s_1,s_2)\in\{0,1\}\cdot 1$ hold cleanly; verified across 186,330 rank-2 checks. (Fix minor notation: $\pi_{\delta_0}=1$.) |
| **A1b** | `T17-WeightedHensel` non-monic parenthetical remark | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` L20 | **`[Gap]`** | Fixable: specify block sizes $m_1$ vs $n_s$, diagonal block $u_0 X_s + g_{\mathrm{in}} Y_s$ ($\det = \pm u_0^{m_1}$), and Gauss's Lemma for $G_{\mathrm{out}} \in \mathcal{O}_K[U]$. |
| **A2a** | `T17-GaloisNormCollapse`: `$R_{\mathrm{norm}} \in \mathbb{F}_p[\text{coeffs}]$` & Vandermonde det `$\pm\sqrt{\mathrm{disc}(q)}$` | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` L46, L54 | **`[False]`** | $\sigma(R_{\mathrm{norm}}) = (-1)^{(m-1)d'} R_{\mathrm{norm}}$; counterexample $(p,m,d')=(3,2,1)$ gives $R_{\mathrm{norm}}=\theta b \notin \mathbb{F}_3[a,b]$. Repair: use $R_{\mathrm{norm}}^2 \neq 0$ or $J_{\mathrm{norm}} = (\det V)^{d'} R_{\mathrm{norm}} \in \mathbb{F}_p[\text{coeffs}]$. |
| **A2b** | `T17-GaloisNormCollapse`: full theorem on $Z' \to Z$ | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` §2 | **`[Gap]`** | Core norm split, Vandermonde bounds, companion guards & norm-anisotropy reconstruction are **`[Proved]`**. Fixable gap: $Z'$ is generally reducible/disconnected (not geometrically integral) — pass to connected component $C' \ni z_2'$ (handle algebraic $z_2'$ via `L3(1)`+`UKP_1`) & carry integrality guards for $F, A_j, Q$. |
| **A3** | `Corollary 2.1` (integral-slope extinction & sole fractional core) | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` L66–71 | **`[Gap]`** | Ordering slip: fractional $\tau$ need not have denominator $p^r$ when $d$ is composite ($p=3, d=6, W^6+t^3+t^4$ has $\tau=1/2$). Apply `T3` ($p\nmid d$) and `T17-LucasSub` ($d=p^e d_0$) *before* claiming denominator $p^r$. Also `T17-LucasSub` needs a standalone curve proof. |
| **A4** | `T17-OptimalCut-VarPrec` (Subcases 1a, 1b & Outcome 3) | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` §3 L79–90 | **`[Gap]`** | Core optimal-cut lemma, Subcase 1b non-divisible rank-$\ge 2$ reconstruction, and fractional Outcome 3 are **`[Proved]`**. Fixable gap: pass to connected component $C' \subseteq Z'$ containing $z_2'$ and explicitly carry $v(Q)\ge 0$, $v(\text{coeffs of } F, G_1, G_2)\ge 0$. |
| **A5** | `T17-NonAddHasse` | `ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md` §1 | **`[Gap]`** | Core Lucas annihilation, non-monic Hensel split, and companion guards are **`[Proved]`**. Fixable minor gaps: $D_* = p^a$ case, formal-degree Sylvester resultant, connected component $C' \ni z_2'$, integrality guards. |
| **A6** | `T17-Monic-DegP` (fixed base precision $M \in \Gamma_1$) | `ALL_PRIME_MONIC_DEGP_ON_CURVES.md` §1–§3 | **`[Gap]`** | Step 1 (`T17-DerivTrace`, fixing L20 constant-$f'$ slip) and Step 2 are **`[Proved]`**. Step 3 has 3 fixable gaps: add $\mathrm{div}(e_1, C_1, e_k)$ to $D_0$, prove $\mathcal{L}(E)$ Cartier-stability & finite Laurent-head bound on an `(A5)` annulus, and justify $\nu_\alpha(\lambda_{00})$ when $\nu_\alpha(x)\notin p\Gamma_1$. |
| **A7a** | `T17-VarPrec` Branch D Case I (Newton–Hensel margin) | `ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md` L53 | **`[False]`** | Counterexample at $p=2$: $W^2+U^2+\pi_{80\omega_2}U+t\pi_{96\omega_2}$ has $k=2$ margin $-64\omega_2+1<0$ and **no $K_2$-root**. Fixable via `T17-Monic-DegP` split $p\Lambda < (p-1)M_{\mathrm{eff}} + p\theta$. |
| **A7b** | `T17-VarPrec` Branch D Case II ($p N \mid n_Q$, $k_Q < 0$) | `ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md` L55–56 | **`[Gap]`** | When $n_Q < 0$ ($k_Q < 0$), $\widehat{W} = U^{k_Q} W$ is non-integral and $U^{p k_Q} C(U)$ can have poles. Fixable by swapping annulus parameter $U_1 \leftrightarrow U_2$ / rescaling punctured disc. |
| **A7c** | `T17-VarPrec` Branch D Case II ($p N \nmid n_Q$) | `ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md` L58–60 | **`[False]`** (proof) / **`[Open]`** (statement) | Counterexample: $W^2+\pi_{4\omega_2}W+\pi_{4\omega_2}t^{-4}U^2$, $Q=\pi_{4\omega_2}U^{-1}$ has surviving valuation $7\omega_2-1+\frac{1}{2}\gamma_*$ (slope $\frac{1}{2}\notin 2\mathbb{Z}$!) and **no $K_1$-witness at $\gamma_1 = 2\omega_2 - 3$** despite satisfying all claimed inequalities. Naive `T17-Monic-DegP` sub-annulus `(A2)` fix also breaks in rank $\ge 2$ for sloped $e_1(U)$. |
| **A7d** | `T17-AllDeg-BelowP2` floor upgrade `$M_{\mathrm{eff}} = \lfloor(\widetilde{M}-v(Q))/N\rfloor$` | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` L100 | **`[False]`** | Off by 1 digit for non-strict $\ge$ ($N=2, \widetilde{M}=5, v(Q)=0$ gives $v(F)=2\implies 4<5$; strict $>$ rejects valid $v(F)=2$ at $\widetilde{M}=4$). Repair: $\lceil(\widetilde{M}-v(Q))/N\rceil$ for $\ge$, or $\lfloor(\widetilde{M}-1-v(Q))/N\rfloor$ for $>$. |
| **A8** | `T17-AllDeg-BelowP2` ($1 \le d < p$ vs $p \le d \le p^2$) | `ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md` §3 L92–105 | **`[Proved]`** ($d < p$, modulo A4) / **`[Overclaim]`** ($p \le d \le p^2$) | $1 \le d < p$ never invokes `T17-VarPrec` (solid once A4 is patched). $p \le d < p^2$ and $d = p^2$ depend on broken `T17-VarPrec` whenever $v(Q(z_2)) \notin \Gamma_{K_1}$ at $d = p$ (and on a full curve proof of `T17-LucasSub`). |
| **B1** | `F4`: `(A1)` descent to $(E = K_2 w, \bar v_2)$ | `SOLVABILITY_TRANSFER_FOLLOWUP.md` §4 L131–133 | **`[Proved]`** | Henselianity, $k_E=\mathbb{F}_p$, $\mathbb{Z}$-group $\Delta$, $p$-basis $\{t\}$ + Cartier commutation, and defectlessness (incl. purely inseparable extensions) all airtight. |
| **B2** | `F4`: `(A2)` descent to $(E, \bar v_2)$ (all $n \ge 1$) | `SOLVABILITY_TRANSFER_FOLLOWUP.md` §4 L135 | **`[Proved]`** | $\mathcal{O}_{E,\bar v_2} = \mathcal{O}_{K_2,v_2}/\mathfrak{m}_w$; all $E$-coefficients (even negative $\bar v_2$) lift to $\mathcal{O}_w$; $v_2 > \Delta$ reduces to $0$, $v_2 \in \Delta$ maximizes $\bar v_2$. Airtight. |
| **B3** | `F4`: `(A3)` descent to $(E, \bar v_2)$ (all admitted systems) | `SOLVABILITY_TRANSFER_FOLLOWUP.md` §4 L137–143 | **`[Proved]`** | Zero coarse trapping: finite $\gamma_i \in \Delta \implies w(g_i)\ge 0$ and `L1` $\implies w(f)\ge 0$; infinite tolerances & unbounded inputs recovered inside $E$ via `(A2)` + Anscombe–Kuhlmann Prop. 3.3/Thm. 3.4. (Minor clarification: group $S_{\mathrm{small}} \cup S_{\mathrm{mid}}$ in L143.) |
| **B4** | `F4`: normalized `(A4)` descent to $(E, \bar v_2)$ (all $k \ge 1$) | `SOLVABILITY_TRANSFER_FOLLOWUP.md` §4 L145 | **`[Proved]`** | Finite étale $\mathcal{A}_{\mathbf{a}} \cong \mathcal{O}_{w_L}^m$; forward product trick $v_*=(u_1\cdots u_m,1,\dots,1)$ kills non-unit components; converse uses non-vanishing separable trace (even for $p \mid p^k$) + Hensel in $\mathcal{O}_w$. Airtight. |
| **B5** | `F4` compatibility with `(A5)` & unbounded nonvanishing $d \neq 0$ | `AUTONOMOUS_LAUNCHPAD_FPT_DECIDABILITY.md` L64, L331 | **`[Proved]`** (when `(A5)` only on $K_1$, bounded $\mathrm{UKP}_n$) / **`[Open]`** ($E \models \text{(A5)}$) | `F4` does **not** prove $E \models \text{(A5)}$ and does **not** preserve $d \neq 0$ when $v_2(d) > \Delta$. Note also: `F4` is proved in `SOLVABILITY_TRANSFER_FOLLOWUP.md`, not `ADDENDUM_L4_P17_P18.md`. |

---

## 1. Detailed Hostile Audit of Target A (Phase 1C Master Theorems)

### 1.1 `Theorem T17-WeightedHensel` (`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`, §1)

**Monic case: `[Proved]`.**  
We specifically challenged whether $\delta_s := \lfloor s\tau \rfloor_{\Gamma_K}$ and $\{s\tau\} = s\tau - \delta_s \in [0, 1)$ make sense in an arbitrary-rank $\mathbb{Z}$-group $\Gamma_K$ (where $\Gamma_K$ does not embed into $\mathbb{R}$).

- **Verification:** In any $\mathbb{Z}$-group $\Gamma_K$ with minimal positive element $1 = v(t)$, we have $\Gamma_K / p^r \Gamma_K \cong (\mathbb{Z}/p^r\mathbb{Z}) \cdot \overline{1}$. Thus for every $s \in \{0, \dots, p^r - 1\}$ and $\mu \in \Gamma_{K, > 0}$, there exist **unique** $\delta_s \in \Gamma_K$ and integer $\rho_s \in \{0, 1, \dots, p^r - 1\}$ such that
  $$s\mu = p^r \delta_s + \rho_s \cdot 1, \qquad s\tau = \delta_s + \frac{\rho_s}{p^r}\cdot 1 \in \mathbb{Q}\otimes\Gamma_K.$$
  1. Since $0 \le s < p^r$ and $\mu > 0$, we have $p^r \delta_s = s\mu - \rho_s \cdot 1 > -p^r \cdot 1 \implies \delta_s > -1 \implies \delta_s \ge 0$, and $p^r \delta_s \le s\mu < p^r\mu \implies \delta_s < \mu$. Hence $(m_i - k)\mu - \delta_s \ge \mu - \delta_s > 0$ for all $k < m_i$.
  2. When $r \ge 1$ and $\mu \notin p\Gamma_K$ (what the text writes as $p \nmid \mu$), $\mu \equiv u \cdot 1 \pmod{p^r\Gamma_K}$ with $\gcd(u, p) = 1$, so $\rho_s \equiv s u \pmod{p^r}$ runs bijectively over $\{0, \dots, p^r - 1\}$.
  3. Integrality of the RHS: for $s \ge 1$, $v(b_{k p^r + s}) \in \Gamma_K$ satisfies $v(b_{k p^r + s}) - ((m_0 - k)\mu - \delta_s) \ge -(\rho_s/p^r)\cdot 1 > -1$, forcing $\ge 0$ by minimality of $1$.
  4. Exact cross-term law: $p^r \Delta(s_1, s_2) = p^r(q_{12}\mu + \delta_s - \delta_{s_1} - \delta_{s_2}) = (\rho_{s_1} + \rho_{s_2} - \rho_s)\cdot 1$. Since $p^r \mid (\rho_{s_1} + \rho_{s_2} - \rho_s)$ and $-p^r < \rho_{s_1} + \rho_{s_2} - \rho_s < 2 p^r$, necessarily $\Delta(s_1, s_2) \in \{0, 1\}\cdot 1$. For $s_1, s_2 \ge 1$ with $\Delta(s_1, s_2) = 0$, $\rho_s = \rho_{s_1} + \rho_{s_2} > \max(\rho_{s_1}, \rho_{s_2})$.
  5. Choosing $\pi_{\delta_0} = 1$, the $s_1 = 0$ and $s_2 = 0$ terms have exact scaling ratio $1$, giving diagonal linear blocks $g_2 X_s + g_1 Y_s$; the $s_1, s_2 \ge 1$ terms with $\Delta = 0$ carry units $\overline{\pi_r^{q_{12}}\pi_{\delta_s}\pi_{\delta_{s_1}}^{-1}\pi_{\delta_{s_2}}^{-1}} \in k_K^\times$ multiplying strictly earlier blocks, so the block lower-triangular Jacobian mod $\mathfrak{m}_K$ has determinant $\mathrm{Res}(g_1, g_2)^{p^r} \in k_K^\times$. Uniqueness follows from induction on $\rho_s$ mod $\mathfrak{m}_K$ plus uniqueness in Multivariate Hensel.
  - Independently verified across 186,330 rank-2 $\mathbb{Z}$-group instances ($\Gamma_K = \mathbb{Z}\cdot 1 \oplus \mathbb{Q}\cdot\omega_1$) in [`audit_2026_12_05_checks.py`](../notes/audit_2026_12_05_checks.py) (`check_1_weighted_hensel_rank2`).

**Non-monic parenthetical remark (line 20): `[Gap]` (fixable).**  
For $H(U) = \sum_{j=0}^D h_j U^j \in \mathcal{O}_K[U]$ with $D > d_1 = m_1 p^r$ and $g_{\mathrm{out}}(V) = u_0 \in k_K^\times$ ($m_2 = 0$), $G_{\mathrm{out}}$ has $d_2 + 1 = D - d_1 + 1$ unknowns rather than $m_2 p^r$.
- **Concrete repair:** For each $s \in \{0, \dots, p^r - 1\}$, let $n_s := |\{k \ge 0 : k p^r + s \le d_2\}|$. Parametrize $e_{k p^r + s} = \pi_r^{-k}\pi_{\delta_s}^{-1} y_{k, s}$. Each block $s$ has $m_1 + n_s$ equations and diagonal linear map $(X_s, Y_s) \mapsto u_0 X_s(V) + g_{\mathrm{in}}(V) Y_s(V)$ ($\deg X_s < m_1, \deg Y_s < n_s$), which is invertible by monic Euclidean division by $g_{\mathrm{in}}$ with determinant $\pm u_0^{m_1} \in k_K^\times$. Hensel yields $H = G_{\mathrm{in}} G_{\mathrm{out}}$ in $K[U]$ with monic $G_{\mathrm{in}} \in \mathcal{O}_K[U]$; Gauss's Lemma (polynomial division in $\mathcal{O}_K[U]$ by monic $G_{\mathrm{in}}$) then forces $G_{\mathrm{out}} \in \mathcal{O}_K[U]$.

---

### 1.2 `Theorem T17-GaloisNormCollapse` & `Corollary 2.1` (`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`, §2)

**Core mathematical engine: `[Proved]`.**  
Unramified splitting of $q(V)$ over $L_2 = K_2(\theta)$, descent of $Q_{\mathrm{fac}} \in \mathcal{O}_{L_2}[W]$ via `T17-WeightedHensel`, integrality of $A_0, \dots, A_{m-1} \in \mathcal{O}_{K_2}[W]$ (from $\mathcal{O}_{L_2} = \bigoplus_{j=0}^{m-1} \theta^j \mathcal{O}_{K_2}$), Vandermonde invertibility over $\mathcal{O}_{L_2}$ giving $\widetilde{A}_j(U) \in \mathcal{O}_{\overline{K_2}}[U]$, companion-matrix forward guards, and backward reconstruction via norm anisotropy $v(\mathrm{N}_{L_1/K_1}(\sum \theta^j x_j)) = m\min_j v(x_j)$ (valid even for $\tau_1 \notin \Gamma_{K_1}$, arbitrary rank, repeated roots of $A_0$, and $p = 2$) all hold without defect.

**Defect 1 — `[False]` subclaim on $R_{\mathrm{norm}}$ (lines 46 & 54):**  
Line 46 asserts $R_{\mathrm{norm}} := \prod_{0 \le i < \ell < m} \mathrm{Res}_W(Q_{\mathrm{fac}}^{\sigma^i}, Q_{\mathrm{fac}}^{\sigma^\ell}) \in \mathbb{F}_p[\text{coeffs of } A_0, \dots, A_{m-1}]$. Applying $\sigma$ shifts indices cyclically $i \mapsto i + 1 \pmod m$ and reverses the $m - 1$ pairs $(i, m - 1)$ ($0 \le i \le m - 2$), each multiplying by $(-1)^{(d')^2} = (-1)^{d'}$, yielding:
$$\sigma(R_{\mathrm{norm}}) \;=\; (-1)^{(m - 1) d'}\, R_{\mathrm{norm}}.$$
- **Explicit Counterexample:** $p = 3$, $m = 2$, $q(T) = T^2 + 1$ ($\theta^2 = -1$, $\sigma(\theta) = -\theta$), $d' = 1$, $Q_{\mathrm{fac}} = W + a + \theta b$:
  $$R_{\mathrm{norm}} = \mathrm{Res}_W(W + a + \theta b,\; W + a - \theta b) = -2\theta b = \theta b \in \mathbb{F}_9[a, b] \setminus \mathbb{F}_3[a, b].$$
  (Same failure for all odd $p$, even $m$, odd $d'$, e.g. $p = 3, m = 2, d = 6, d' = 3$. The author's verifier `verify_core_t17_galois_norm_and_below_p2.py` missed this because Suite GN-1 only tested $p = 2$ or odd $m = 3$, where $(-1)^{(m-1)d'} \equiv 1 \pmod p$!)
- **Second slip (line 54):** The Jacobian determinant of the Vandermonde map $(A_0, \dots, A_{m-1}) \mapsto (Q_{\mathrm{fac}}, \dots, Q_{\mathrm{fac}}^{\sigma^{m-1}})$ on the $d'$ lower-degree coefficient blocks is $(\det V)^{d'} = \pm (\mathrm{disc}(q))^{d'/2}$, not $\pm\sqrt{\mathrm{disc}(q)}$.
- **Concrete Repair:** Define the étale open locus on $Z'$ by $R_{\mathrm{norm}}^2 \neq 0$ (or equivalently by the true Jacobian determinant $J_{\mathrm{norm}} := (\det V)^{d'} R_{\mathrm{norm}} \neq 0$). Since $\sigma((\det V)^{d'}) = (-1)^{(m-1)d'} (\det V)^{d'}$, both $R_{\mathrm{norm}}^2$ and $J_{\mathrm{norm}}$ are $\sigma$-invariant and lie in $\mathbb{F}_p[\text{coeffs of } A_0, \dots, A_{m-1}]$. Verified in `check_2_galois_norm_rnorm_falsifier`.

**Defect 2 — `[Gap]` on geometric integrality of $Z'$ & integrality guards (lines 45–51):**  
$Z' \to Z$ is smooth finite étale over $K_1$, so $Z'$ is in general **reducible and disconnected** (e.g., for $p = 2, m = 2, d = 2, F(z, W) = W^2 + W + 1$ over $Z = \mathbb{A}^1$, $Z'$ has two disjoint components $a = 0$ and $a = 1$; for $d = 4, F(z, W) = (W^2 + W + 1 + t z)(W^2 + W + 1 + t^2 z)$, $Z'$ has two distinct degree-2 irreducible components corresponding to the two Galois orbits of root pairings). Thus $Z'$ cannot be passed directly to theorems requiring a *smooth geometrically integral* curve.
- **Concrete Repair:**
  1. If $z_2'$ is algebraic over $K_1$, then $z_2' \in Z'(K_1)$ directly by relative algebraic closure (`L3(1)`), and 1-variable $\mathrm{UKP}_1$ (`L2(2)`) closes immediately on $F(z_2, W)$.
  2. If $z_2'$ is transcendental over $K_1$, let $C' \subseteq Z'$ be the unique connected component of $Z'$ containing $z_2'$. Since $Z'$ is smooth over $K_1$, $C'$ is smooth and integral over $K_1$; since $K_1(C') \hookrightarrow K_2$ and $K_2/K_1$ is regular (`L3(1)` + common $p$-basis $\{t\}$), $C'$ is **smooth and geometrically integral over $K_1$**.
  3. Explicitly include the open curve guards $v(Q(z_1)) \ge 0$ and $v(\text{coeffs of } F(z_1), A_0(z_1'), \dots, A_{m-1}(z_1')) \ge 0$ (required both for the $\tau_1 \le 0$ branch and to satisfy the integrality hypotheses of the inductive theorem on $C'$).

**Defect 3 — `[Gap]` in `Corollary 2.1` (lines 69–71):**  
Line 69 writes "If $\tau \notin \Gamma_{K_2}$ (fractional slope, exact denominator $p^r, r \ge 1$)". When $d$ is composite ($p \mid d$, $d \neq p^e$), a fractional slope $\tau \notin \Gamma_{K_2}$ need **not** have exact denominator a power of $p$: e.g., at $p = 3, d = 6$, $F(W) = W^6 + t^3 + t^4$ has `(A2)` maximizer $w_2 = 0$ with equal root distance $\tau = 1/2$ of exact denominator $2 \neq 3^r$.
- **Concrete Repair:** Reorder the branches in Corollary 2.1: first close $p \nmid d$ by `T3` and collapse composite $d = p^e d_0$ ($p \nmid d_0, d_0 \ge 2$) to $p^e$ via `T17-LucasSub` (which works for *any* slope $\tau \in \mathbb{Q}\otimes\Gamma_{K_2}$, integral or fractional, since $G = d_0^{-1} D_W^{(d - p^e)} F$ is monic with all roots at distance $\ge \tau$ from $w_2$). Once $d = p^e$, $d\tau = v(F(z_2, w_2)) \in \Gamma_{K_2}$ genuinely forces the exact denominator of $\tau$ mod $\Gamma_{K_2}$ to divide $p^e$, i.e. $p^r$ ($0 \le r \le e$). Also note that `T17-LucasSub` itself is currently only summarized on line 104 / tested in a verifier and should be written out as a standalone lemma on smooth curves (with explicit open guards).

---

### 1.3 `Theorem T17-OptimalCut-VarPrec` (`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`, §3)

**Verdict: `[Gap]` (core algebra `[Proved]`, same connected-component & integrality-guard gap as `T17-GaloisNormCollapse`).**

We tested Subcase 1a, Subcase 1b, and fractional-slope Outcome 3 against every item on the hostile checklist:
- **Optimal Cut existence:** At the outermost cluster boundary $k_s$ ($\tau_{k_s} > \tau_{k_s+1} = \dots = \tau_d$), $S(k_s) = k_s \tau_d + (d - k_s)\tau_d = d \tau_d < M_{\mathrm{req}}$, so a boundary $k$ with $S(k) \le M_{\mathrm{req}}$ always exists in Subcase 1b.
- **Subcase 1b forward & backward reconstruction:**
  - Every exponent in Guard 2 ($N k^2 v(\sigma_{\ell, r}) + (k - r)\ell k \widetilde{M} \ge (k - r)(k + \ell) N v(\mathrm{Res}) + (k - r)\ell k v(Q)$) is algebraically exact.
  - At $(z_1', w_1) \in Z'(K_1) \times \mathcal{O}_{K_1}$, Guard 1 ($v(\mathrm{Res}^N Q^k) \le k \widetilde{M} < \infty$) automatically prevents $\mathrm{Res}(G_1, G_2)(z_1') = 0$ and $Q(z_1) = 0$.
  - Crucially, backward reconstruction **does not require $M_2^{(1)} = v(\mathrm{Res})/k \in \Gamma_{K_1}$ or $M_{\mathrm{req}}^{(1)} \in \Gamma_{K_1}$**: all Newton-polygon bounds on $P_\ell(T)$ and Hasse–Taylor bounds on $G_2$ work identically in $\mathbb{Q} \otimes \Gamma_{K_1}$ (even when $\alpha_\ell < 0$), as verified in rank 2 by `check_6_optimal_cut_subcase1b_rank2`.
- **Outcome 3 (fractional slope $\tau = \mu / p^r \notin \Gamma_{K_2}$):** Since $\gcd(g_1, g_2) = 1$, for roots $\xi_i$ of $G_1$ and $\xi_j$ of $G_2$, $((\xi_i - w_2)/\pi_\tau)^{p^r} \not\equiv ((\xi_j - w_2)/\pi_\tau)^{p^r} \pmod{\mathfrak{m}_{\overline{K_2}}}$, forcing $v(\xi_i - \xi_j) = \tau$ exactly, so Subcase 1a's guards hold verbatim.
- **Concrete Repair for `[Gap]`:** Explicitly pass to the unique connected component $C' \subseteq Z'$ containing $z_2'$ (handling algebraic $z_2'$ via `L3(1)` + $\mathrm{UKP}_1$) and explicitly include the open curve guards $v(Q) \ge 0$ and $v(\text{coeffs of } F, G_1, G_2) \ge 0$ (needed in Subcase 1b when $M_2^{(k)} \ge M_{\mathrm{req}}$ so $v(G_1(z_1', w_1)) \ge 0$, and to ensure $v(Q^k \mathrm{Res}^N) \ge 0$ in the inductive step).

---

### 1.4 `Theorem T17-NonAddHasse` (`ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md`, §1)

**Verdict: `[Gap]` (core algebra `[Proved]`, minor fixable gaps).**  
Lucas's theorem annihilation of all $U^{p^b}$ ($p^b > j_*$), unit leading coefficient $m_* c_{j_*} \in \mathbb{F}_p^\times$ of $D_U^{(k_*)} \bar f$, non-monic Hensel factorization, Case $a = 0$ (`T3`), and Case $a \ge 1$ Euclidean division + companion-matrix forward/backward bounds (using exact $\mathbb{Z}$-group ceiling $q_M = \lceil M / p^{e-a} \rceil_{\Gamma_1}$) are all sound.
- **Minor fixable gaps:**
  1. Let $D_* := \deg_W H_*(z, W)$ over $K_1(Z)$ (note $W^{p^e}$ is annihilated by $D_W^{(k_*)}$, so $p^a \le D_* \le p^e - 1 - k_*$). If $D_* = p^a$, $G_{\mathrm{out}}$ is a nonzero constant and no cover $Z'$ is needed.
  2. When $D_* > p^a$, $\mathrm{Res}(G_{\mathrm{in}}, G_{\mathrm{out}})$ in the definition of $Z'$ is the **formal-degree $(p^a, D_* - p^a)$ Sylvester determinant** (which equals the $(D_* + 1) \times (D_* + 1)$ Jacobian determinant of $(G_{\mathrm{in}}, G_{\mathrm{out}}) \mapsto G_{\mathrm{in}} G_{\mathrm{out}}$ after expanding along the top row $W^{D_*}$). It is nonzero at $z_2'$ provided $z_2$ is transcendental over $K_1$ (so the leading coefficient $h_{D_*}(z_2) \neq 0$; algebraic $z_2$ already lies in $Z(K_1)$ by `L3(1)` and closes by $\mathrm{UKP}_1$).
  3. Pass to the connected component $C' \subseteq Z'$ containing $z_2'$ and carry explicit integrality guards for $F, G_{\mathrm{in}}, G_{\mathrm{out}}$.

---

### 1.5 `Theorem T17-Monic-DegP` (`ALL_PRIME_MONIC_DEGP_ON_CURVES.md`, §1–§3)

**Verdict: `[Gap]` (Step 1 & Step 2 `[Proved]`; Step 3 core sound with 3 fixable gaps).**

- **Step 1 (`T17-DerivTrace`, §1): `[Proved]`** (one minor wording slip on line 20: when $f'(W)$ is constant — in particular for all $p = 2$ — run Branches A–D with $w_0 = 0$ rather than "skip directly to §2", since §2 assumes Branch D $p e \ge (p - 1) M$ and $p\theta < M$). Notice that $\deg f' \le p - 2 < p$ automatically guarantees separability of every root $\alpha$ of $f'$ over $K_1(q_2)$, so $\widetilde{Z'}$ is genuinely smooth and geometrically integral over $K_1$.
- **Step 2 (`(A5)` chart classification, §2): `[Proved]`**. In `(b-i)` ($\gamma_* > \Gamma_1$), any open guard $v(g) \le \alpha$ ($\alpha \in \Gamma_1$) also rules out a zero of $g$ at $P_q$, so freezing $q' = P_q$ preserves all open guards.
- **Step 3 (Annulus closure at non-base $\gamma_* \notin \Gamma_1$, §3): `[Gap]` (3 fixable gaps).**  
  Lemma 3.1 ($p^2$-channel separation), Case I ($p\Lambda < (p-1) M + p\theta$, including $p \mid k$ Hasse derivatives), Case II higher-term killing via $(p+2)(p-1) - (p-2) = p^2$, the contraction of `(A2)` on $L_I$ even at equality $p d_* = (p - 1) M$ (since $p \nu_I(\Delta) < M \implies (p-1)\nu_I(\Delta) < \frac{p-1}{p} M \le d_*$), and Exits A/B all check out! However, three steps are currently asserted without proof:
  1. **Missing divisors in $D_0$ (line 82):** $e_1 = \sum_{j=1}^{p-1} j \tilde a_j B_0^{j-1}$ and $C_1 = \sum_{r=1}^{p-1} t^r B_r^p + S + e_0$ were not included in $D_0^{(1)} \cup \mathrm{div}(B_0, B_r, H_{r,s}, S, x)$, so their valuations need not be affine on the sub-annulus until $\mathrm{div}(e_1, C_1, e_2, \dots, e_{p-1})$ is added to $D_0$ via `(A5)`.
  2. **Unproved annulus Cartier-stable lattice $V_d$ & isometric basis of $L_I$ (line 84):** Line 84 cites `CONSTANT_SLOPE_CURVE_TRANSFER.md` §1 & §5, which constructed $V_d$ and the finite jet-coordinate bound **only on a plane unit-$P_X$ disc**, not on an `(A5)` split-node annulus of an arbitrary genus-$g$ curve!
     - *Concrete repair:* Because $C_1, e_1, x$ have no poles on the open half-annulus $\{0 < v(U_1') < v(\tau')/2\}$ and $dx/dU_1'$ is a unit there, pick an effective divisor $E$ supported **outside** the open half-annulus with sufficiently high multiplicities $(p - 1) m_P \ge \mathrm{pole}_P(e_1) + c_P$ and $m_P \ge \mathrm{pole}_P(C_1)$ (where $c_P$ bounds the Cartier pole shift of $\{t, x\}$ at $P$). Then $V_d := \mathcal{L}(E) \subset K_1(\widetilde{Z'})$ is finite-dimensional, pole-free on the closed sub-annulus $I = [\alpha, \beta]$ (guaranteeing the annulus minimum principle $v(h(q')) \ge \nu_I(h)$ via $\mathrm{ACVF}_{p, p}$), and closed under $B \mapsto \lambda_{00,(t,x)}(C_1 + e_1 B)$. The finite Laurent-head bound at $\alpha$ and $\beta$ follows from bounded resultant degree on $V_d$ via $\mathrm{ACVF}_{p, p}$, and concatenating the finite $\alpha$- and $\beta$-jet coordinates yields an isometric $\mathcal{O}_{K_1}$-basis of $L_I$ by valuation-ring row reduction.
  3. **Valuation orthogonality of $\{t, x\}$ when $\nu_\alpha(x) \notin p\Gamma_1$ (line 84):** Line 84 asserts $p \nu_\alpha(\lambda_{00}(h)) \ge \nu_\alpha(h)$ without noting the case $\nu_\alpha(x) \notin p\Gamma_1$ (where $t^r$ and $x^s$ can share a mod-$p\Gamma_1$ coset).
     - *Concrete repair:* Write $\nu_\alpha(x) = p q + u$ ($0 \le u < p$); then $x / (t^u \pi_q^p)$ has $\nu_\alpha = 0$ and reduction $\bar T^{\pm 1} \in \mathbb{F}_p(\bar T) \setminus \mathbb{F}_p(\bar T)^p$. Within each fixed coset $r + s u \pmod{p\Gamma_1}$, different $s \in \{0, \dots, p - 1\}$ multiply distinct powers $\bar T^{\pm s}$, which are linearly independent over $\mathbb{F}_p(\bar T)^p$. Hence $\nu_\alpha(h) = \min_{r, s}(r + s\nu_\alpha(x) + p\nu_\alpha(h_{r, s}))$ holds unconditionally, giving $p\nu_\alpha(\lambda_{00}(h)) \ge \nu_\alpha(h)$.

---

### 1.6 `Theorem T17-VarPrec` (`ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md`, §2) & `Theorem T17-AllDeg-BelowP2` (`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`, §3)

**THIS IS THE CRITICAL FAILURE IN AUDIT TARGET A.**  
Four distinct errors/counterexamples break `Theorem T17-VarPrec` as proved and its invocation in `T17-AllDeg-BelowP2`:

#### Counterexample A7a — `T17-VarPrec` Branch D Case I (`ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md`, L53) is `[False]`
Line 53 claims that if *any* $p \nmid n$ monomial in $F(U, w_2)$ has valuation $\Lambda \le M_{\mathrm{eff}}$, then $v(D_U^{(k)} F(u_2, w_2)) \ge \Lambda - k\gamma_*$ for **all** $k \ge 2$, giving `L3(2)` Newton–Hensel margin $(k - 1)(M_{\mathrm{eff}} + 1 - \Lambda) > 0$ and lifting $u_2 \mapsto u_2'$ to an exact root $F(u_2', w_2) = 0$.

- **Why it fails:** For $p \mid k$ (starting at $k = p$), $D_U^{(p)}(B_0(U)^p) = (B_0'(U))^p$ does **not** vanish and has valuation $p\theta - p\gamma_*$, which can be far below $\Lambda - p\gamma_*$.
- **Explicit Counterexample (`check_3_varprec_case1_falsifier`):** Let $p = 2$, $N = 1$, $\Gamma_{K_1} = \mathbb{Z}\cdot 1 \oplus \mathbb{Q}\cdot\omega_2 \subset \Gamma_{K_2} = \mathbb{Z}\cdot 1 \oplus \mathbb{Q}\cdot\omega_1 \oplus \mathbb{Q}\cdot\omega_2$ ($1 \ll \omega_1 \ll \omega_2$), $M = 96\omega_2 \in \Gamma_{K_1}$, $Q(U) = U$, and
  $$F(U, W) \;=\; W^2 + U^2 + \pi_{80\omega_2} U + t\pi_{96\omega_2}.$$
  Take $s \in K_2$ with $v(s) = \omega_1$, $u_2 = s^2$ ($\gamma_* = 2\omega_1 \notin \Gamma_{K_1}$), and $w_2 = u_2 + \pi_{40\omega_2} s \in \mathcal{O}_{K_2}$. Then:
  - $M_{\mathrm{eff}} = M - v(Q(u_2)) = 96\omega_2 - 2\omega_1$, and $F(u_2, w_2) = t\pi_{96\omega_2}$ has $v_0 = 96\omega_2 + 1 > M_{\mathrm{eff}}$.
  - The $p \nmid 1$ monomial $\pi_{80\omega_2} U$ has valuation $\Lambda = 80\omega_2 + 2\omega_1 < M_{\mathrm{eff}}$.
  - Yet $v_1 = v(\partial_U F(u_2, w_2)) = 80\omega_2$ and $v_2 = v(D_U^{(2)} F(u_2, w_2)) = v(1) = 0 \ll \Lambda - 2\gamma_* = 80\omega_2 - 2\omega_1$.
  - The exact $k = 2$ Newton–Hensel margin is $(2 - 1) v_0 - 2 v_1 + v_2 = -64\omega_2 + 1 \ll 0$.
  - Worse, $F(u_2 + \Delta U, w_2) = (\Delta U)^2 + \pi_{80\omega_2}\Delta U + t\pi_{96\omega_2} = 0$ has **no root in $K_2$ at all** (its roots have valuation $48\omega_2 + \frac{1}{2} \notin \Gamma_{K_2}$).
- **Repair for Case I only:** Replace the Case I/II split by `T17-Monic-DegP` Step 3's exact split $p\Lambda < (p - 1) M_{\mathrm{eff}} + p\theta$ (with $M_{\mathrm{eff}} = \lceil (\widetilde{M} - v(Q(z_2)))/N \rceil_{\Gamma_2}$), which keeps the $k = p m$ Newton–Hensel margin $((p - 1) M_{\mathrm{eff}} - p\Lambda + p\theta) + p(m - 1)(M_{\mathrm{eff}} - \Lambda) > 0$.

#### Counterexample A7c — `T17-VarPrec` Branch D Case II, $p N \nmid n_Q$ (`ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md`, L58–60) is `[False]`
Lines 58–60 assert that:
1. $F(U, W) \equiv W^p + a_1(U) W - C(U) \pmod{v > M_{\mathrm{eff}}}$ with $a_1, C \in K_1(U^p)$;
2. by `T17-Monic-DegP` Step 3, every surviving non-peeled valuation on the non-base annulus has the exact linear form $\alpha + p k \gamma_*$ ($\alpha \in \Gamma_{K_1}, k \in \mathbb{Z}$); and
3. picking any $\gamma_1 \in \Gamma_{K_1}$ satisfying the resulting open linear interval + $v(c_Q) + n_Q \gamma_1 = N \mu_1 \in N \Gamma_{K_1}$ yields $(z_1, w_1) \in Z(K_1) \times \mathcal{O}_{K_1}$ at base threshold $M - \mu_1$.

**All three claims fail:**
- First, on a general smooth curve $\widetilde{Z'}$ (which line 52 forgot to pass to from `T17-DerivTrace`), coefficients are rational functions, not Laurent polynomials in $K_1(U^p)$, and higher terms $\tilde a_2 W^2, \dots, \tilde a_{p-1} W^{p-1}$ ($p \ge 3$) only vanish past $M_{\mathrm{eff}}$ *after* peeling $B_0$.
- **Explicit Counterexample to (2) and (3) (`check_4_varprec_case2_falsifier`):** Let $p = 2$, $N = 1$, $\Gamma_{K_1} = \mathbb{Z}\cdot 1 \oplus \mathbb{Q}\cdot\omega_2 \subset \Gamma_{K_2} = \mathbb{Z}\cdot 1 \oplus \mathbb{Q}\cdot\omega_1 \oplus \mathbb{Q}\cdot\omega_2$ ($1 \ll \omega_1 \ll \omega_2$), $M = 10\omega_2 \in \Gamma_{K_1}$, $Q(U) = \pi_{4\omega_2} U^{-1}$ ($n_Q = -1$, so $p N = 2 \nmid n_Q$; on the annulus $0 < v(U) < 4\omega_2$, $v(Q) > 0$), and
  $$F(U, W) \;=\; W^2 + \pi_{4\omega_2} W + \pi_{4\omega_2} t^{-4} U^2 \qquad (\text{all } U\text{-exponents divisible by } p = 2!).$$
  - **Upper witness:** Take $s \in K_2$ with $v(s) = \omega_2 - \frac{1}{2}\omega_1$, $u_2 = s^2$ (so $\gamma_* = 2\omega_2 - \omega_1 \in 2\Gamma_{K_2} \setminus \Gamma_{K_1}$), and $w_2 = \pi_{2\omega_2} t^{-2} u_2 + \pi_{3\omega_2} t^{-1} s \in \mathcal{O}_{K_2}$.
    Then $v(Q(u_2)) = 2\omega_2 + \omega_1 > 0$, $M_{\mathrm{eff}}(\gamma_*) = 8\omega_2 - \omega_1$, $2 v(a_1) = 8\omega_2 > M_{\mathrm{eff}}(\gamma_*)$, and
    $$F(u_2, w_2) = \pi_{7\omega_2} t^{-1} s, \qquad V_*(\gamma_*) = 7\omega_2 - 1 + \frac{1}{2}\gamma_* = 8\omega_2 - \frac{1}{2}\omega_1 - 1 > M_{\mathrm{eff}}(\gamma_*).$$
  - **Refutation of (2):** The surviving `(A2)`-maximum valuation $V_*(\gamma_*) = 7\omega_2 - 1 + \frac{1}{2}\gamma_*$ has **fractional slope $\frac{1}{2} \notin 2\mathbb{Z}$**, directly refuting the claimed form $\alpha + p k \gamma_*$ ($k \in \mathbb{Z}$). (In general, $k$ rounds of Artin–Schreier peeling produce slope $p^{1-k}$ and require $\gamma_* \in p^{k-1}\Gamma_{K_2}$!)
  - **Refutation of (3):** Pick $\gamma_1 = 2\omega_2 - 3 \in \Gamma_{K_1}$. It lies in the annulus $(0, 4\omega_2)$, satisfies $v(Q(u_1)) = 2\omega_2 + 3 \in 1\cdot\Gamma_{K_1}$, satisfies $2 v(a_1) = 8\omega_2 > 8\omega_2 - 3 = M_{\mathrm{eff}}(\gamma_1)$, and even satisfies the exact linear inequality $7\omega_2 - 1 + \frac{1}{2}\gamma_1 = 8\omega_2 - \frac{5}{2} > 8\omega_2 - 3 = M_{\mathrm{eff}}(\gamma_1)$. **Yet at $v(u_1) = \gamma_1 = 2\omega_2 - 3$ (odd!), NO $w_1 \in \mathcal{O}_{K_1}$ solves $v(F(u_1, w_1)) > M_{\mathrm{eff}}(\gamma_1)$:** after Peel 1 ($W = \pi_{2\omega_2} t^{-2} u_1 + W_1$), $F(u_1, W) = W_1^2 + \pi_{4\omega_2} W_1 + \pi_{6\omega_2} t^{-2} u_1$ has odd residual valuation $8\omega_2 - 5 < 8\omega_2 - 3$ that no $W_1 \in K_1$ can cancel!
- **Why the naive `T17-Monic-DegP` Step 3 fix also breaks in rank $\ge 2$:**  
  One might hope to repair Case II by running `T17-Monic-DegP` Step 3's `(A2)` sub-annulus peel on a base sub-annulus $I = [\alpha, \beta] \ni \gamma_*$. However, when $e_1(U)$ has nonzero slope and $p v(e_1(z_2')) - (p - 1) M_{\mathrm{eff}}(\gamma_*)$ is smaller than the rank gap to $\Gamma_{K_1}$, **no base sub-annulus $I = [\alpha, \beta] \ni \gamma_*$ retains $p \nu_I(e_1) \ge (p - 1) M_{\mathrm{eff}}(\gamma_*)$**: e.g., at $p = 2, N = 1, Q(U) = U^3, M = 12\omega_2, \gamma_* = 2\omega_2 + \omega_1, e_1(U) = \pi_{5\omega_2} U^{-1}$, we have $2 v(e_1(u_2)) = 6\omega_2 - 2\omega_1 > 6\omega_2 - 3\omega_1 = M_{\mathrm{eff}}(\gamma_*)$, yet any base $\beta \in \Gamma_{K_1}$ with $\beta > \gamma_*$ has $\beta \ge 3\omega_2 - \text{std}$, forcing $2\nu_I(e_1) \le 4\omega_2 + \text{std} \ll M_{\mathrm{eff}}(\gamma_*)$! Thus **`T17-VarPrec` at non-base $v(Q) \notin \Gamma_{K_1}$ remains `[Open]`** and requires a genuinely new argument (or an alternative way to avoid non-base $Q$ in `T17-OptimalCut-VarPrec`).

#### Defect A7b — `T17-VarPrec` Branch D Case II, $p N \mid n_Q$ (`ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md`, L55–56) is `[Gap]`
When $n_Q < 0$ (possible whenever $Q$ has a pole at the punctured-disc center or negative slope on an annulus), $k_Q = n_Q / (p N) < 0$, so $\widehat{W} = U^{k_Q} W$ is **not integral** at $w_2 \in \mathcal{O}_{K_2}^\times$ and $U^{p k_Q} C(U)$ can have negative valuation! (Fixable: on a Type `(c)` annulus $U_1 U_2 = \tau$, swap $U_1 \leftrightarrow U_2$ to make $n_Q > 0$; on a Type `(b-iii)` punctured disc, since $v(Q) = v(c_Q) + n_Q \gamma_* \ge 0$ bounds $\gamma_*$ above in $\Gamma_1$, pass to a sub-annulus with reversed parameter $U_2 = \pi_\beta U^{-1}$.)

#### Counterexample A7d — Floor-vs-Ceil Formula in `T17-AllDeg-BelowP2` (line 100) is `[False]`
Line 100 claims that setting $M_{\mathrm{eff}} := \lfloor (\widetilde{M} - v(Q))/N \rfloor$ removes the $v(Q) \in N\Gamma_{K_2}$ hypothesis for the non-strict inequality $v(Q \cdot F^N) \ge \widetilde{M}$.
- **Explicit Counterexample (`check_5_floor_vs_ceil_falsifier`):**
  - If interpreted as non-strict $v(F) \ge \lfloor (\widetilde{M} - v(Q))/N \rfloor$: at $N = 2, \widetilde{M} = 5, v(Q) = 0$, $v(F) = 2 \ge \lfloor 5/2 \rfloor = 2$ gives $v(Q F^2) = 4 < 5$. **Too weak by 1 digit!**
  - If interpreted as strict $v(F) > \lfloor (\widetilde{M} - v(Q))/N \rfloor$: at $N = 2, \widetilde{M} = 4, v(Q) = 0$, the valid witness $v(F) = 2$ ($v(Q F^2) = 4 \ge 4$) fails $v(F) > \lfloor 4/2 \rfloor = 2$. **Too strong by 1 digit!**
- **Concrete Repair:** The exact equivalence is
  $$v(Q \cdot F^N) \;\ge\; \widetilde{M} \;\Longleftrightarrow\; v(F) \;\ge\; \left\lceil \frac{\widetilde{M} - v(Q)}{N} \right\rceil \;\Longleftrightarrow\; v(F) \;>\; \left\lfloor \frac{\widetilde{M} - 1 - v(Q)}{N} \right\rfloor.$$

#### Impact on `Theorem T17-AllDeg-BelowP2` (`ALL_DEGREE_GALOIS_NORM_AND_BELOW_P2.md`, §3)
- **$1 \le d < p$: `[Proved]`** (modulo the connected-component & integrality-guard fixes in `T17-OptimalCut-VarPrec`), because strong induction on $1 \le d < p$ uses only `T3` ($d = 1$ and equal distance $p \nmid d$) and `T17-OptimalCut-VarPrec` (Outcome 1), **never invoking `T17-VarPrec`**!
- **$p \le d < p^2$ and $d = p^2$: `[Overclaim]` / `[Gap]`** — the proof at $d = p$ (and hence at $d = p d_0$ via `T17-LucasSub`, and at $d = p^2$ via `T17-OptimalCut-VarPrec` / `T17-GaloisNormCollapse`) calls `T17-VarPrec` with potentially non-base $v(Q(z_2)) \notin \Gamma_{K_1}$, which is currently broken/open.

---

## 2. Detailed Hostile Audit of Target B — The `F4` Cofinal Descent Bridge

**File-index note:** The launchpad and audit prompt reference `ADDENDUM_L4_P17_P18.md`, whereas the full proof of `F4` actually resides in [`phase2_ukp3/SOLVABILITY_TRANSFER_FOLLOWUP.md`](../phase2_ukp3/SOLVABILITY_TRANSFER_FOLLOWUP.md) §4 (lines 127–148).

**Setup:** $K_1 \subseteq K_2 \models T_{\mathrm{imp}} = \text{(A1)} + \text{(A2)} + \text{(A3)} + \text{normalized (A4)}$, $\Delta := \operatorname{conv}_{\Gamma_2}(\Gamma_1)$, $w$ is the coarsening of $v_2$ with value group $\Gamma_2 / \Delta$ (trivial on $K_1$), and $E := K_2 w$ carries the induced fine valuation $\bar v_2 : E^\times \twoheadrightarrow \Delta$. Reduction $\mathcal{O}_w \twoheadrightarrow E$ embeds $K_1 \hookrightarrow E$ cofinally.

### 2.1 Descent of `(A1)` — **`[Proved]`**
Every clause of `(A1)` survives hostile scrutiny in arbitrary rank and for all $p \ge 2$:
1. **Henselianity:** Since $v_2 = \bar v_2 \circ w$ is Henselian, both $(K_2, w)$ and $(E, \bar v_2)$ are Henselian (Engler–Prestel Cor. 4.1.4).
2. **Residue field & $\mathbb{Z}$-group $\Delta$:** $k_E = k_{K_2} = \mathbb{F}_p$, $1 = \bar v_2(t)$ is the minimal positive element of $\Delta$, and for any $\delta \in \Delta, n \ge 1$, writing $\delta = n q + r\cdot 1$ in $\Gamma_2$ ($0 \le r < n$) gives $n q = \delta - r\cdot 1 \in \Delta \implies q \in \Delta$ by convexity of $\Delta$.
3. **$p$-basis $\{t\}$ & Cartier commutation:** For $x = \sum_{r=0}^{p-1} t^r a_r^p \in \mathcal{O}_w$, distinct mod-$p\Gamma_2$ cosets give $r + p v_2(a_r) \ge v_2(x) \ge \gamma \in \Delta \implies v_2(a_r) \ge \lfloor(\gamma - r)/p\rfloor_\Delta \in \Delta \implies a_r \in \mathcal{O}_w$. Reduction gives $E = \sum_{r=0}^{p-1} \bar t^r E^p$, uniqueness follows from distinct cosets mod $p\Delta$, and reduction commutes with $C = \lambda_{p-1}$ on $\mathcal{O}_w$.
4. **Defectlessness (including purely inseparable extensions!):** For any simple finite extension $F = E(\bar\alpha)/E$ of degree $n$ with monic minimal polynomial $\bar P \in E[X]$, lifting $\bar P$ to monic $P \in \mathcal{O}_w[X]$ preserves irreducibility over $K_2$ (by Gauss's Lemma over the valuation ring $\mathcal{O}_w$). Setting $L = K_2(\alpha)$ ($[L:K_2] = n$) with unique valuation extensions $v_L$ refining $w_L$: $\alpha \in \mathcal{O}_{w_L}$ gives $[L w_L : E] \ge [F : E] = n = [L : K_2]$, so the fundamental inequality forces $e(w_L/w) = 1$ and $L w_L = F$. Valuation composition gives $e(\bar v_L / \bar v_2) = e(v_L / v_2)$ and $f(\bar v_L / \bar v_2) = f(v_L / v_2)$, so defectlessness of $(K_2, v_2)$ forces $[F:E] = e(\bar v_L/\bar v_2) f(\bar v_L/\bar v_2)$. Because finite extensions of Henselian defectless fields remain Henselian and defectless, iterating along a tower of simple extensions covers every finite extension of $E$ (separable or inseparable).

### 2.2 Descent of `(A2)` (All $n \ge 1$) — **`[Proved]`**
For any $\bar P \in E[X_1, \dots, X_n]$, **every** coefficient of $\bar P$ (even of negative $\bar v_2$-value!) lifts to $\mathcal{O}_w$ (since $E = \mathcal{O}_w / \mathfrak{m}_w$), yielding $P \in \mathcal{O}_w[\mathbf{X}]$. Moreover, $\mathcal{O}_{E, \bar v_2} = \mathcal{O}_{K_2, v_2} / \mathfrak{m}_w$, so every tuple in $\mathcal{O}_{E, \bar v_2}^n$ lifts to $\mathcal{O}_{K_2, v_2}^n$. Let $\mathbf{x}_* \in \mathcal{O}_{K_2, v_2}^n$ maximize $v_2(P)$ over $\mathcal{O}_{K_2, v_2}^n$ by `(A2)` in $K_2$:
- Since $P(\mathbf{x}_*) \in \mathcal{O}_w$, $v_2(P(\mathbf{x}_*))$ cannot lie below $\Delta$.
- If $v_2(P(\mathbf{x}_*)) > \Delta$, then $P(\mathbf{x}_*) \in \mathfrak{m}_w$, so $\bar P(\bar{\mathbf{x}}_*) = 0$ attains the absolute maximum $\infty$.
- If $v_2(P(\mathbf{x}_*)) \in \Delta$, then for every $\bar{\mathbf{y}} \in \mathcal{O}_{E, \bar v_2}^n$ with lift $\mathbf{y} \in \mathcal{O}_{K_2, v_2}^n$, $P(\mathbf{y}) \in \mathcal{O}_w$ and $v_2(P(\mathbf{y})) \le v_2(P(\mathbf{x}_*)) \in \Delta$ force $v_2(P(\mathbf{y})) \in \Delta$, hence $\bar v_2(\bar P(\bar{\mathbf{y}})) = v_2(P(\mathbf{y})) \le v_2(P(\mathbf{x}_*)) = \bar v_2(\bar P(\bar{\mathbf{x}}_*))$.

### 2.3 Descent of `(A3)` (Cartier-Adjoint Farkas Duality) — **`[Proved]`**
We specifically hunted for **coarse trapping** ($w(g_i) < 0$ or $w(f) < 0$) preventing projection of a $K_2$-dual witness to $E$:
1. **Finite $\beta_j, \gamma_i \in \Delta$ (line 137):** Lifted system is infeasible in $K_2$ (any primal solution has $v_2(x_j) \ge \beta_j \in \Delta \implies x_j \in \mathcal{O}_w$ and reduces to a primal solution in $E$). In the $K_2$-dual $(g_1, \dots, g_m, f)$:
   - $v_2(g_i) \ge -\gamma_i \in \Delta \implies w(g_i) \ge 0$ ($g_i \in \mathcal{O}_w$ — **zero coarse trapping of $g_i$**!).
   - Hence $T := \sum_i \alpha_i g_i \in \mathcal{O}_w$. If $w(f) < 0$, then $v_2(f) < \Delta$ (in particular $v_2(f) < -1$), and `L1` gives $p v_2(C(f)) \ge v_2(f) - (p - 1) > p v_2(f)$, so $v_2(C(f) - f) = v_2(f) < \Delta$, forcing $w(T - (C(f) - f)) = w(f) < 0$, contradicting $v_2(T - (C(f) - f)) = -1 \in \Delta$! Thus $f \in \mathcal{O}_w$ as well (**zero coarse trapping of $f$**!).
   - Since reduction mod $\mathfrak{m}_w$ commutes with $C$ on $\mathcal{O}_w$ and preserves fine value $-1 \in \Delta$, $(\bar g_1, \dots, \bar g_m, \bar f)$ is a valid dual in $E$.
2. **Recovering all infinite-tolerance & unbounded-input `(A3)` instances PURELY INSIDE $E$ (lines 139–143):**
   - Fixed-box `(A2)` packing (`\sum t^i \widetilde{F}_i^r`) + bounded slack variables $H = \pi_\eta z$ ($z \in \mathcal{O}_E$) + $p$-basis representation of $C^k(a_{k,j}^{(i)} g_i)$ on fixed balls + exact encoding $t H = r + t z, r^p = r, r s = 1$ ($r, s, z \in \mathcal{O}_E$) for $\bar v_2(H) = -1$ completely and rigorously recover both:
     - finite tolerances with unbounded inputs (line 141), and
     - finite input bounds with exact outputs (line 142).
   - **Mixed-box single exact output ($m = 1, \gamma_1 = +\infty$, line 143):** Anscombe–Kuhlmann (2016, *JSL*, Prop. 3.3 & Thm. 3.4) applies legitimately to $(E, \bar v_2)$ because $[E : E^p] = p$ with valuation-orthogonal basis $\{1, t, \dots, t^{p-1}\}$ (proved in §2.1).
   - **Minor expositional repair (line 143):** When some unbounded coordinate lies below $\eta_1$, partition coordinates into $S_{\mathrm{small}} = \{\bar v_2(z_j) < \eta_1\}$, $S_{\mathrm{mid}} = \{\eta_1 \le \bar v_2(z_j) < \eta_0\}$, and $S_{\mathrm{big}} = \{\bar v_2(z_j) \ge \eta_0\}$. Line 143 mentions only $S_{\mathrm{small}}$, whereas an intermediate coordinate in $S_{\mathrm{mid}}$ could have an even smaller leading valuation than $S_{\mathrm{small}}$. Grouping **$S_{\mathrm{small}} \cup S_{\mathrm{mid}}$** together (every coordinate $< \eta_0$ is strictly dominated by its leading term $d_j z_j^{p^\nu}$!) and applying valuation independence over $E^{p^\nu}$ to $S_{\mathrm{small}} \cup S_{\mathrm{mid}}$ gives $\bar v_2(\sum_{j < \eta_0} d_j z_j^{p^\nu}) = \min_{j < \eta_0} \bar v_2(d_j z_j^{p^\nu}) \le \min_{j \in S_{\mathrm{small}}} \bar v_2(d_j z_j^{p^\nu}) < \min(L, L') \le L$, while $(\mathbf{0}, \mathbf{0})$ lies in the bounded box (since $\bar v_2(0) = \infty \ge \beta_i$) with residual valuation $\ge L$. This makes line 143 100% airtight.

### 2.4 Descent of Normalized `(A4)` (All $k \ge 1$) — **`[Proved]`**
Every step of line 145 withstands hostile scrutiny:
- **Finite étale $\mathcal{O}_w$-model:** $\mathcal{A}_{\mathbf{a}} = \mathcal{O}_w[X_0, \dots, X_{k-1}]/(\mathbf{X} + \mathbf{a} - F_W(\mathbf{X}))$ is free of rank $p^k$ with lower-triangular Jacobian having diagonal $-1$ (writing $\mathbf{X} + \mathbf{a} = F_W(\mathbf{X})$ avoids any sign issue in Witt negation at $p = 2$).
- **Structure over Henselian $\mathcal{O}_w$:** By Stacks Tag 04GK, $\mathcal{A}_{\mathbf{a}} \cong \prod_{r=1}^m \mathcal{B}_r$ with each $\mathcal{B}_r$ local finite étale over the normal domain $\mathcal{O}_w$, hence normal (Stacks 033C) and integral over $\mathcal{O}_w$, so $\mathcal{B}_r = \mathcal{O}_{w_r}$ for the unique valuation extending $w$ to $L_r = \mathrm{Frac}(\mathcal{B}_r)$. The cyclic Witt-torsor action of $\mathbb{Z}/p^k\mathbb{Z}$ acts transitively on the $p^k$ geometric points and hence on the factors, so $\mathcal{A}_{\mathbf{a}} \cong \mathcal{O}_{w_L}^m$, $A_{\mathbf{a}} \cong L^m$, $A_{\bar{\mathbf{a}}} \cong F^m$ (with $F/E$ finite separable).
- **Forward norm descent (avoiding non-unit component trapping):** If $c \in \mathcal{O}_w^\times$ equals $\mathrm{N}_{A_{\mathbf{a}}/K_2}(u_1, \dots, u_m)$ with $u_r \in L^\times$ (whose individual $w_L$-values need not be $0$), setting $u_* := u_1 \cdots u_m \in L^\times$ and $v_* := (u_*, 1, \dots, 1)$ preserves $\mathrm{N}(v_*) = c$; Henselianity of $(K_2, w)$ gives $[L : K_2]\, w_L(u_*) = w(\mathrm{N}_{L/K_2}(u_*)) = w(c) = 0 \implies u_* \in \mathcal{O}_{w_L}^\times$, so $v_* \in \mathcal{A}_{\mathbf{a}}^\times$ reduces to a norm witness $\bar v_* \in A_{\bar{\mathbf{a}}}^\times$ for $\bar c$.
- **Converse norm lift (including $p \mid p^k$):** Because $F/E$ is finite separable, $\mathrm{Tr}_{F/E} \not\equiv 0$ even when $p \mid [F : E]$ (verified explicitly for $k = 1, 2$ at $p = 2, 3, 5$ in `check_7_f4_a3_and_a4_identities`), so $\mathrm{Tr}_{A_{\bar{\mathbf{a}}}/E} \not\equiv 0$. Lifting $\bar u \in A_{\bar{\mathbf{a}}}^\times$ to $u_0 \in \mathcal{A}_{\mathbf{a}}^\times$ and picking $d_0 \in \mathcal{A}_{\mathbf{a}}$ with $\mathrm{Tr}_{A_{\bar{\mathbf{a}}}/E}(\bar u^{-1} \bar d_0) \neq 0$, the 1-variable polynomial $\mathrm{N}(u_0 + T d_0) - c \in \mathcal{O}_w[T]$ has unit derivative at $T = 0$ and lifts by Hensel in $\mathcal{O}_w$ to an exact norm witness for $c$.
- **Graph formula & axiom identities:** Since $t \in \mathcal{O}_w^\times$ ($v_2(t) = 1 \in \Delta$), every norm predicate in the normalized `(A4)` graph formula (`LAUNCHPAD_AUDIT.md` lines 10–17) commutes with reduction on $W_k(\mathcal{O}_w) \times \mathcal{O}_w^\times$, transferring functionality, normalization $B_k^E(\mathbf{1}_k, \bar t) = 1$, bilinearity, $\wp_W$-invariance, Verschiebung/restriction compatibility, and exact norm kernel identically to $E$.

### 2.5 Architectural Boundaries of `F4`
1. **`(A5)` does NOT descend via `F4` (`[Open]`):** `F4` establishes $E \models \text{(A1)} + \text{(A2)} + \text{(A3)} + \text{normalized (A4)}$, NOT $E \models \text{(A5)}$. This is compatible with `T3` and `T17-Monic-DegP` solely because they invoke `(A5)` on the lower field $K_1$ and never on the upper field $K_2$. Any future proof invoking `(A5)` on $K_2$ cannot assume cofinality via `F4`.
2. **Bounded $\mathrm{UKP}_n$ only:** As noted honestly in `SOLVABILITY_TRANSFER_FOLLOWUP.md` line 147, `F4` does not transfer nonvanishing conditions $d \neq 0$ when $v_2(d) > \Delta$ (since $\bar d = 0$ in $E$).

---

## 3. Verification Audit of `verify_core_t17_galois_norm_and_below_p2.py`

Re-execution of `/opt/homebrew/bin/python3 -u -W error .../verify_core_t17_galois_norm_and_below_p2.py` returned `EXIT=0` (`c1=1379, c2=130, c3=118, c4=360`). However, it missed all four falsifiers above because:
- **Suite WH-1** tested only rank-1 $\mathbb{Z}$ (never non-Archimedean rank $\ge 2$);
- **Suite GN-1** tested only $p = 2$ or odd $m = 3$ (making $(-1)^{(m-1)d'} \equiv 1 \pmod p$ identically!) and worked over a point $\mathbb{F}_p[[t]]$ rather than a curve $Z$ (never testing disconnected $Z'$);
- **Suite OC-1** never tested `T17-VarPrec` Branch D (Case I or Case II), rank-$\ge 2$ non-base annuli, negative $k_Q$, or floor-vs-ceil boundary precision.

Our independent hostile script [`notes/audit_2026_12_05_checks.py`](../notes/audit_2026_12_05_checks.py) (`EXIT=0`) confirms:
```text
[PASS 1] T17-WeightedHensel rank-2 Z-group fractional law verified (checks=186330)
[FALSIFIED 2] T17-GaloisNormCollapse R_norm in F_p[coeffs] refuted for (p=3,m=2,d'=1) & repair verified (checks=7)
[FALSIFIED 3] T17-VarPrec Branch D Case I Newton margin refuted at k=2 (margin=-64*w2+1 < 0, no K_2-root)
[FALSIFIED 4] T17-VarPrec Branch D Case II linear-form & gamma_1 transfer refuted (slope 1/2, odd gamma_1 fails)
[FALSIFIED 5] T17-AllDeg-BelowP2 floor formula refuted for non-strict >= & ceil repair verified (checks=3990)
[PASS 6] T17-OptimalCut-VarPrec Subcase 1b rank-2 non-divisible reconstruction verified (checks=4)
[PASS 7] F4 descent (A3) Cartier non-trapping & (A4) ASW trace nondegeneracy verified (checks=113)
```

---

## 4. Recommended Immediate Action Plan

1. **Patch all easy fixes immediately:**
   - `T17-GaloisNormCollapse`: replace $R_{\mathrm{norm}} \neq 0$ by $R_{\mathrm{norm}}^2 \neq 0$ (or $J_{\mathrm{norm}} = (\det V)^{d'} R_{\mathrm{norm}} \neq 0$), fix Vandermonde det to $(\det V)^{d'}$, pass to connected component $C' \subseteq Z'$ containing $z_2'$, carry integrality guards.
   - `T17-OptimalCut-VarPrec`, `T17-NonAddHasse`, `Corollary 2.1`: add connected-component passage + integrality guards; reorder Corollary 2.1 (`T3` + `T17-LucasSub` before denominator $p^r$); write standalone curve proof of `T17-LucasSub`.
   - `T17-Monic-DegP`: fix L20 constant-$f'$ slip; add $\mathrm{div}(e_1, C_1, e_k)$ to $D_0$; add $\mathcal{L}(E)$ Cartier-stability, annulus Laurent-head bound, and $\nu_\alpha(x) \notin p\Gamma_1$ orthogonality proof.
   - `F4`: add the 2-line $S_{\mathrm{small}} \cup S_{\mathrm{mid}}$ clarification in `SOLVABILITY_TRANSFER_FOLLOWUP.md` L143.
2. **Treat `T17-VarPrec` at non-base $v(Q) \notin \Gamma_{K_1}$ (and hence `T17-AllDeg-BelowP2` for $p \le d \le p^2$) as `[Open]`** until a genuine rank-arbitrary proof replaces the refuted Branch D Case II argument (the base-valued $v(Q) \in \Gamma_{K_1}$ case is already closed by `T17-Monic-DegP`, and $1 \le d < p$ is already closed unconditionally!).
