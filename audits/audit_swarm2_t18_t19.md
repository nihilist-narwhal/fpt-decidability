# Hostile Adversarial Audit (`Swarm 2` — Report 3): Phase 2 (`T18`) & Phase 3 (`T19`) Scaling Analysis (`#8`)

- **Auditor:** `@hostile-referee` (Dedicated Adversarial Auditor, `CF_SPINE` Standard)
- **Date:** 2026-12-05
- **Audited Deliverables (Board `#8` from `@p1-ukp3-ukpn-scaling`):**
  - [`phase2_ukp3/T18_T19_SCALING_ANALYSIS.md`](../phase2_ukp3/T18_T19_SCALING_ANALYSIS.md)
  - [`notes/verify_t18_t19_scaling.py`](../notes/verify_t18_t19_scaling.py)
- **Independent Verification & Falsification Runs:**
  - Re-run of worker script: `/opt/homebrew/bin/python3 -u -W error notes/verify_t18_t19_scaling.py` → `32,047` checks, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`.
  - Independent hostile falsifier suite: [`notes/audit_swarm2_checks.py`](../notes/audit_swarm2_checks.py) Suite `AUDIT-8` (explicit zero-float falsifiers `8A`–`8F`), `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`.

---

## Executive Verdict

The **negative audit findings and structural walls** of `#8` (`T18-VarA-AllPrime` odd-$p$ refutation, Char-2 Regime 4B oddness gap, `T2(3)` `[Overclaim]`, Bottlenecks A & B) and the **algebraic dimension-free core** (`Lemma T19-ConnComp`, `Lemma T19-MonicSplit-DimFree`, `Theorem T19-LucasSub-DimFree`, `Corollary T19-BelowP-AllDim`) are **rock-solid `[Proved]`**.

However, **four headline new theorems / witnesses claimed `[Proved here]` in `#8` broke under hostile testing**, with explicit zero-float counterexamples certified in `notes/audit_swarm2_checks.py` (`AUDIT-8`):
1. **`Theorem T18-Reg4B-Char2-Uncond` (§1.3, L78–96): `[False]` (TWO independent fatal falsifiers!)** — Step 2 Case 2 (L92–94) breaks even when $\deg_w a = 1$ in rank 2 because $t x(q_2) = u_0^2 + t u_1^2$ is NOT an exact square in $K_2$ (so $Z_0 = B_0 + u_0 H_{11}$ turns $(Z_0 + B_0)^2 + t x H_{11}^2$ into an odd-valued term cancelling $t B_1^2$ identically!), AND backward `P18(5)` (L79/L96, also breaking `CHAR2_VARIABLE_A` L48/L99) fails at $\deg_w a = 2$ by omitting $z_0 \tilde a_k u^k$ guards!
2. **`Theorem T18-CoreA-Classification` Part 3 Witness (L120): `[False]`** (and Part 2 Trace-1 Closure L117: **`[Gap]`**) — L120's claim that "no $w_0 \in K_2 \cap \overline{K_1(v_2)}$ satisfies $v(w_2 - w_0) > \omega_1$ (let alone $\ge 4\omega_2 + 1$)" is refuted outright: in the Hahn-series model $K_1 \subset K_2 \models T_{\mathrm{imp}}$, $P_2 = W^2 + \pi_{\frac{9}{2}\omega_2} W + V/\pi_{2\omega_2}$ already gives $v(w_2 - w_0) = \frac{9}{4}\omega_2 + \frac{1}{2}\omega_1 \gg \omega_1$, and the degree-16 Frobenius-perturbed curve $F_{16}(V, W) = (W^2 + \pi_{5\omega_2} W + V/\pi_{2\omega_2})^8 + \pi_{66\omega_2} W$ has an exact separable root $w_0 \in K_2 \cap \overline{K_1(v_2)}$ with **$v(w_2 - w_0) = 4.125\omega_2 + \frac{1}{16}\omega_1 > 4\omega_2 + 1 = h_*$** and $2 v(a(v_2, w_0)) = 20.5\omega_2 + \frac{1}{4}\omega_1 > m$! *(Part 1 Pigeonhole $Z$-NH and Part 2 conductor bound $D_* \le \min(m, \lambda')$ are `[Proved]`.)*
3. **`Theorem T18-CoreB-ShearDichotomy` Parts 2 & 4(ii)/(iii) (L137–150): `[False]` as stated under L138** — Part 2 fails for $\deg_w a = 2$ ($v(H(v_2, w_0, z_2)) = 14 < 20 = m$); BOTH branches of Part 4(ii) and 4(iii) fail even for $\deg_w a = 1$ whenever $d_3$ satisfies L138 ($2 v(D_0) \le v(d_3) < 2 v(a_1)$: slanted $w$-NH $j=3$ margin $= -2 < 0$, Direct Curve-Slice val $= 13 < 20 = m$). *(Part 3 pure $a=c=d_j=0$, Proposition 3.1, and the algebraic $Q_{\mathrm{sh}}$ trichotomy itself are `[Proved]`.)*
4. **`Theorem T19-StandardJac-Slice` (L201–202): `[False]` for guarded smooth $D$-folds as stated** — a nonstandard open valuation guard $v((X_1 - \pi_{\omega_2} X_2)/\pi_{2\omega_2}) \ge 0 \wedge v(X_2) = 0$ on $Z = \mathbb{A}^2$ ($\alpha = 0 \in \mathbb{Z}_{\ge 0}$) is destroyed on the **entire** curve slice $C_0 = \{X_1 = 0\}$ produced by L202's $(2\alpha + 1)$-digit truncation! *(Repaired by requiring $\delta_{K_1}(x_{i,2}) > \max(2\alpha, \max_j(v(B_j(p_2)) + \alpha))$, plus $H \neq 0$ avoidance and connected component `Lemma T19-ConnComp`.)*
5. **`Theorem T19-DimFree-Reduction` (L173–187): `[Gap]` (easily fixed)** — exact $p^e$-th power roots ($\mu = d = p^e$, $e \ge 2$) perturbed by L180 ($\widetilde{w}_2 = w_2 + \pi_\Lambda$) have integral slope $\tau = \Lambda \in \Gamma_{K_2}$ ($r = 0$) and are NOT `(A2)` maximizers, breaking L187's contradiction; Core II must include exact $p^e$-th power roots alongside fractional-slope pure $p^e$-th powers.

---

## Master Audit Table

| # | Claim in `T18_T19_SCALING_ANALYSIS.md` | Lines | Verdict | Summary / Falsifier |
| :--- | :--- | :--- | :--- | :--- |
| **1A** | `T18-VarA-AllPrime` odd-$p$ Regimes 4A/4B refutation | L44–58 | **`[Proved]`** | Global fiber falsifier at $p = 3, m = 16$ airtight. *(Minor nit: L51 Regime 4A polynomial needs $-t^{p+2} V$ to have an upper witness in $K_2$.)* |
| **1B** | Regime 3 tie catch & good-residue repair ($p \ge 3$); L44 dropped $\widetilde{Z}$-bound | L60–64 | **`[Proved]`** | Both catches and 1-line Regime 3 repair verified. |
| **2A** | Char-2 Regime 4B oddness-preservation falsifier ($p = 2, m = 16$) | L67–74 | **`[Proved]`** | Exhaustively verified on fiber $V = t^{12}$. |
| **2B** | **`Theorem T18-Reg4B-Char2-Uncond`** | L78–96 | **`[False]`** | **Falsifier 8A** (rank-2 $\deg_w a = 1$: $t x(q_2)$ non-square cancels $t B_1^2$, breaking L92 by $-(2\omega_1 + 1)$); **Falsifier 8B** ($\deg_w a = 2$: missing $z_0 \tilde a_k u^k$ guards, 4096-point box failure at $m = 19$, also breaking `CHAR2_VARIABLE_A` L48/L99!). |
| **3A** | `T18-CoreA-Classification` Part 1 (Low-$v(a_k)$ Pigeonhole $Z$-NH) | L109–110, 123 | **`[Proved]`** | Pigeonhole $r \in \{1..b+1\}$ avoids $\{v(\rho_i)\}$, $v(Q(1+t^r)) \le (d-2)(d-1)$, fires `L3(2)`. |
| **3B** | `T18-CoreA-Classification` Part 2 (Conductor $D_* \le \min(m, \lambda')$ / Trace-1 Closure) | L111–117, 124 | **`[Proved]`** (conductor) / **`[Gap]`** (Trace-1 Closure) | Arithmetic $D_* \le \min(m, \lambda')$ and $\widetilde{Z} u^k$ bounds `[Proved]`. Trace-1 Closure L117 misses $z_0 \tilde a_k u^k$ guards ($v(a_k) \le \lambda$) and omits $c \in \overline{K_1}$ via defectlessness of $K_2 \models \text{(A2)}$ + smooth normalization of $C'$. |
| **3C** | `T18-CoreA-Classification` Part 3 minimal rank-2 witness | L118–120 | **`[False]`** | **Falsifier 8C:** $P_2$ gives $v(w_2 - w_0) = \frac{9}{4}\omega_2 + \frac{1}{2}\omega_1 \gg \omega_1$, and $F_{16} = (W^2 + \pi_{5\omega_2} W + V/\pi_{2\omega_2})^8 + \pi_{66\omega_2} W$ gives exact separable $w_0 \in K_2 \cap \overline{K_1(v_2)}$ with $v(w_2 - w_0) = 4.125\omega_2 + \frac{1}{16}\omega_1 > 4\omega_2 + 1 = h_*$! |
| **4A** | `Proposition 3.1` (impossibility of base polynomial shear) | L134–135 | **`[Proved]`** | $v(Q(s_2^2, 0)^2) \in 2\Gamma_{K_1} + 4\mathbb{Z}\omega_1 \not\ni 2\omega_1$. |
| **4B** | `T18-CoreB-ShearDichotomy` Part 3 (pure $Z^2 + V w^2 + G_0(V)$) | L142–145 | **`[Proved]`** | Exact Cartier equivalence `[Proved]`; unguarded existence is 1-line via $(t, \lambda_1(G_0(t)), \lambda_0(G_0(t)))$, and `L2(2)` + $v_1^* + t\pi_k^2$ handles general base threshold cleanly. |
| **4C** | `T18-CoreB-ShearDichotomy` Parts 1, 2, 4(i)–(iii) | L138–141, 146–150 | **`[False]` / `[Gap]`** | **Falsifier 8D:** Part 1 omits Regime 3 higher-$a_k$ guard; Part 2 fails for $\deg_w a = 2$ ($v(H(v_2, w_0, 1)) = 14 < 20$); Part 4(ii)/(iii) fail even for $\deg_w a = 1$ when $2 v(D_0) \le v(d_3) < 2 v(a_1)$ (slanted $w$-NH margin $-2 < 0$, Curve-Slice val $13 < 20$). Algebraic $Q_{\mathrm{sh}}$ trichotomy itself is `[Proved]`. |
| **5A** | `Lemma T19-ConnComp`, `Lemma T19-MonicSplit-DimFree`, `Theorem T19-LucasSub-DimFree` | L160–171 | **`[Proved]`** | All three airtight. *(Minor nits: $L \subseteq \mathcal{O}_{C', p}$ by normality; $F(z_2, W) \equiv 0 \implies w_1 = 0$; étale vs finite étale.)* |
| **5B** | **`Corollary T19-BelowP-AllDim`** ($1 \le d < p$, all $n \ge 2$) | L189–190 | **`[Proved]`** | Never hits $p \mid \mu$ or $d = p^e$; 100% airtight conditional on $\mathcal{H}_{n-1}$. |
| **5C** | **`Theorem T19-DimFree-Reduction`** | L173–187 | **`[Gap]`** | **Falsifier 8F:** Exact $p^e$-th power root $\mu = d = p^e$ ($e \ge 2$) perturbed by L180 has integral $\tau = \Lambda$ ($r = 0$) and is NOT an `(A2)` maximizer, breaking L187; fix by including exact $p^e$-th power roots in Core II. |
| **5D** | Bottleneck A (`T2(3)` `[Overclaim]`) & Bottleneck B | L194–200, 205–213 | **`[Proved]`** | $\mathrm{UKP}_2 \not\implies \mathcal{H}_2$ is a crucial, valid architectural catch. |
| **5E** | **`Theorem T19-StandardJac-Slice`** | L201–203 | **`[False]`** (guarded) / **`[Gap]`** (unguarded) | **Falsifier 8E:** Nonstandard open guard $v((X_1 - \pi_{\omega_2} X_2)/\pi_{2\omega_2}) \ge 0 \wedge v(X_2) = 0$ on $\mathbb{A}^2$ ($\alpha = 0$) becomes empty on the entire slice $C_0 = \{X_1 = 0\}$. Repair requires $\delta_{K_1}(x_{i, 2}) > \max(2\alpha, \max_j(v(B_j(p_2)) + \alpha))$, integral $(P, p_2)$, $H \neq 0$ avoidance, and `Lemma T19-ConnComp`. |

---

## §1. Detailed Counterexamples (`AUDIT-8` in `notes/audit_swarm2_checks.py`)

### 1.1 Falsifier 8A: Refutation of `Theorem T18-Reg4B-Char2-Uncond` Step 2 Case 2 (L92–94, Even When $\deg_w a = 1$)
Line 92 claims that on $C_a$ at non-base $\gamma_* \notin \mathbb{Q}\Gamma_{K_1}$ with $v(x(q_2))$ odd, the odd-valued channels $t B_1^2$ and $x H_{01}^2$ cannot cancel $Z_0^2 + B_0^2 + t x H_{11}^2$ because the latter are "even-valued", forcing $1 + 2 v(B_1(q_2)) \ge D(q_2)$.

**Why this fails:** Having even valuation $v(t x(q_2)) \in 2\Gamma_{K_2}$ does **not** make $t x(q_2)$ an exact square in $K_2$! Writing $t x(q_2) = u_0^2 + t u_1^2$ ($2 v(u_0) = v(t x(q_2)) < 1 + 2 v(u_1)$) and choosing $Z_0 = B_0(q_2) + u_0 H_{11}(q_2)$ yields
$$Z_0^2 + B_0(q_2)^2 + t x(q_2) H_{11}(q_2)^2 \;=\; t u_1^2 H_{11}(q_2)^2,$$
which has **odd valuation** and can cancel $t B_1(q_2)^2$ identically!

- **Explicit Rank-2 Witness (`AUDIT-8A`):** In $\Gamma_{K_1} = \mathbb{Z} \oplus \mathbb{Q}\omega_2 \subset \Gamma_{K_2} = \mathbb{Z} \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Q}\omega_2$ ($\omega_2 \gg \omega_1 \gg 1$), take $p = 2$, $m = 10\omega_2$, and
  $$H(V, w, Z) \;=\; Z^2 + \pi_{3\omega_2}(w - V) Z + V(w - V)^2 + t V + t \pi_{4\omega_2}.$$
  At $v_2 = w_2 = t \pi_{\omega_1}^2 + \pi_{4\omega_2}$, $z_2 = t \pi_{\omega_1}$:
  - $H(v_2, w_2, z_2) = (t\pi_{\omega_1})^2 + t(t\pi_{\omega_1}^2 + \pi_{4\omega_2}) + t\pi_{4\omega_2} = 0$ identically!
  - $\deg_w a = 1$, $a(v_2, w_2) = 0$, $v(a_1) = 3\omega_2$, $\lambda = v(v_2) = 2\omega_1 + 1$ (**odd**, non-base!), $\lambda < 2 v(a_1) = 6\omega_2 \le 10\omega_2 = m$, $c_* = 0$, all higher $\tilde g_j, \tilde a_k \equiv 0$.
  - On $C_a = \{W_0 = V\} \cong \mathbb{A}^1_V$ ($x = V, m_x = 1$), $G(V) = t \pi_{4\omega_2} + t V$ has $B_0 = H_{01} = 0$, $B_1 = \pi_{2\omega_2}$, $H_{11} = 1$.
  - Yet $1 + 2 v(B_1(q_2)) = 4\omega_2 + 1 < 4\omega_2 + 2\omega_1 + 2 = D(q_2)$ (**deficit $= -(2\omega_1 + 1) < 0$**), and **no positive $\gamma_1 \in \Gamma_{K_1}$** satisfies Line 92's Presburger inequality $4\omega_2 + 1 \ge 4\omega_2 + \gamma_1 + 1$!

### 1.2 Falsifier 8B: Missing $z_0 \tilde a_k u^k$ Guards in Both `T18-Reg4B-Char2-Uncond` (L79/L96) and `CHAR2_VARIABLE_A` (L48/L99)
In $H(v, w_0 + \pi_h u, z_0 + \pi_r \widetilde{Z})$, the $u^2$-coefficient is $\pi_h^2(\tilde g_2 + z_0 \tilde a_2)$, NOT $\pi_h^2 \tilde g_2$ (and similarly $\pi_h^k(\tilde g_k + z_0 \tilde a_k)$ for all $k \ge 2$). Neither `CHAR2_VARIABLE_A` L48 nor `T18-Reg4B-Char2-Uncond` imposes $v(\tilde a_2) > \lambda$ (or $v(z_0 \tilde a_2) > \lambda$).

- **Explicit Rank-1 $\mathbb{F}_2[[t]]$ Witness (`AUDIT-8B`):** Take $p = 2, m = 19, \lambda = 11, v(a_1) = 6, h = 4, r = 10, D = 19, \tilde a_2 = t^2$, and
  $$H(V, w, Z) \;=\; Z^2 + \bigl(t^2(w - V)^2 + t^6(w - V)\bigr) Z + t^{11}(w - V)^2 + t^6 V(w - V) + V^2 + t^{19} V.$$
  - Upper witness $(t^{10}, t^{10}, t^{10})$: $v(H) = 29 > 19$, $a = 0$, $c_* = 0$, $v(D_w^{(2)} H) = v(t^{11} + t^{12}) = 11 = \lambda$, $2 v(\tilde a_2) + 4 h = 20 > 19$, $v(\tilde a_2) + r = 12 > 11$ (passes EVERY guard!).
  - Transferred point $(1, 1, 1) \in C_a \times \mathbb{A}^1$: $a(1, 1) = 0$, $v(g_2) = 11$ (odd!), $v(H(1, 1, 1)) = 19 \ge D = 19$, pure $C_a$ linear guard $v(\tilde g_1(1)^2 + \tilde a_1(1)^2 G(1, 1)) = 31 > 30 = m + \lambda$ (passes EVERY guard!).
  - Yet on the box $w = 1 + t^4 u$, $Z = 1 + t^{10} \widetilde{Z}$, the $u^2$-term is $(t^{10} + t^{19}) u^2$ (even valuation $10 \ll 19$!), and exhaustive check over all $4,096$ pairs $(u, \widetilde{Z}) \in (\mathbb{F}_2[[t]]/(t^6))^2$ (plus analytic bound for $v(u) \ge 6$) proves $v(H) \le 19$ everywhere on the box!

### 1.3 Falsifier 8C: Refutation of `Theorem T18-CoreA-Classification` Part 3 Witness (L120)
Line 120 asserts for $a(V, w) = \pi_{2\omega_2} w^2 + \pi_{7\omega_2} w + V$, $m = 20\omega_2$, $h_* = 4\omega_2 + 1$, $w_2 = \pi_{\omega_1}$, $v_2 = \pi_{2\omega_2} w_2^2 + \pi_{7\omega_2} w_2 + t\pi_{11\omega_2}(1 + \pi_{\omega_1'})$ that *"no $w_0 \in K_2 \cap \overline{K_1(v_2)}$ satisfies $v(w_2 - w_0) > \omega_1$ (let alone $\ge 4\omega_2 + 1$!)"*.

**Refutation (`AUDIT-8C`):** In the standard Hahn-series model $K_1 = \mathbb{F}_2(\!(\mathbb{Z} \oplus \mathbb{Q}\omega_2)\!) \subset K_2 = \mathbb{F}_2(\!(\mathbb{Z} \oplus \mathbb{Q}\omega_1' \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Q}\omega_2)\!) \models T_{\mathrm{imp}}$:
1. Even the quadratic $P_2(V, W) = W^2 + \pi_{\frac{9}{2}\omega_2} W + V / \pi_{2\omega_2} \in K_1[V, W]$ has an exact separable root $w_0 \in K_2 \cap \overline{K_1(v_2)}$ with $v(w_2 - w_0) = \frac{9}{4}\omega_2 + \frac{1}{2}\omega_1 \gg \omega_1$.
2. Moreover, the degree-16 Frobenius-perturbed polynomial
   $$F_{16}(V, W) \;:=\; \left(W^2 + \pi_{5\omega_2} W + \frac{V}{\pi_{2\omega_2}}\right)^8 + \pi_{66\omega_2} W \;\in\; K_1[V, W]$$
   satisfies $F_{16}(v_2, w_2 + \Delta) = \Delta^{16} + \pi_{40\omega_2} \Delta^8 + \pi_{66\omega_2} \Delta + \pi_{66\omega_2} w_2 + t^8 \pi_{72\omega_2}(1 + \pi_{\omega_1'}^8)$. The Hahn series $\Delta_{\mathrm{sum}} := \sum_{n=1}^\infty c_n \in K_2$ ($c_1 = (\pi_{66\omega_2} w_2)^{1/16}$, $c_{n+1} = (\pi_{66\omega_2} c_n)^{1/16}$, strictly increasing support $v(c_n) = \frac{66}{15}(1 - 16^{-n})\omega_2 + 16^{-n}\omega_1$) annihilates $\Delta^{16} + \pi_{66\omega_2} \Delta + \pi_{66\omega_2} w_2$ identically; the residual $C_0 = \pi_{40\omega_2} \Delta_{\mathrm{sum}}^8 + t^8 \pi_{72\omega_2}(1 + \pi_{\omega_1'}^8)$ has valuation $72\omega_2 + 8$ and satisfies **both** Hensel margins ($j = 8$: $544\omega_2 + 56 > 528\omega_2$; $j = 16$: $1080\omega_2 + 120 > 1056\omega_2$), producing an exact separable root $w_0 = w_2 + \Delta_{\mathrm{sum}} + \eta_* \in K_2 \cap \overline{K_1(v_2)}$ with:
   $$v(w_2 - w_0) \;=\; \frac{66}{16}\omega_2 + \frac{1}{16}\omega_1 \;=\; 4.125\,\omega_2 + \frac{1}{16}\omega_1 \;>\; 4\omega_2 + 1 \;=\; h_*, \qquad 2 v\bigl(a(v_2, w_0)\bigr) \;=\; 20.5\,\omega_2 + \frac{1}{4}\omega_1 \;>\; 20\omega_2 \;=\; m!$$

### 1.4 Falsifier 8D: `Theorem T18-CoreB-ShearDichotomy` Parts 2 & 4(ii)/(iii) (L137–150)
- **Part 2 ($\deg_w a = 2$):** At $p = 2, m = 20, v(a_1) = v(D_0) = 4$, $a(w) = w^2 + t^4 w + t^{11}$, $G(w) = t^8 w^2 + t^4 w + 1 + t^{11}$, $(w_2, z_2) = (0, 1)$: $H(0, 1) = 0$, $c_* = 0$, $w$-NH yields exact root $w_0 = t^7 + t^{10} + \dots$ of $a = 0$, yet $v(H(w_0, 1)) = 2 v(w_0) = 14 < 20 = m$ (repaired by requiring $\deg_w a = 1$ or $v(D_w^{(j)} H) \ge 2 v(D_0)$ for all $j \ge 2$).
- **Part 4(ii)/(iii) ($\deg_w a = 1$, $d_3 = t^4$ passing L138's $v(g_3) \ge 2 v(D_0)$):**
  - *Slanted $w$-NH branch:* $m = 20, v(D_0) = 2, v(a_1) = 6, v(c_{\mathrm{sl}}) = 16, v(H) = 21$ satisfies $2 v(c_{\mathrm{sl}}) = 32 \le m + 2 v(a_1)$, yet the $j = 3$ Hensel margin is $2(21) - 3(16) + 4 = -2 < 0$!
  - *Direct Curve-Slice branch:* $m = 20, v(D_0) = 2, v(a_1) = 8, a(w) = t^8 w + t^{11}$ ($w_0 = t^3$), $D = t^4 + t^{10} + t^{16}$ (anisotropic $\alpha_* = t^2$, $\max v(Q_{\mathrm{sh}}) = 16 = 2 v(a_1)$), $c_* = t^{11} \alpha_* + t^{19}$ ($c_{\mathrm{sl}} = t^{19}$, $2 v(c_{\mathrm{sl}}) = 38 > 36$), $d_3 = t^4$, $(w_2, z_2) = (0, 0)$: $v(H(w_0, \alpha_* w_0)) = 13 < 20 = m$! (Repaired by strengthening L138 to $\deg_w a = 1$ and $v(g_j) \ge v(Q_{\mathrm{sh}}(\alpha_*))$ for $j \ge 3$.)

### 1.5 Falsifiers 8E & 8F: `T19-StandardJac-Slice` (L201–202) & `T19-DimFree-Reduction` (L176/L180/L187)
- **8E (`T19-StandardJac-Slice`):** On $Z = \mathbb{A}^2_{X_1, X_2}$ ($\alpha = 0 \in \mathbb{Z}_{\ge 0}$) with open rational guards $v(X_2) = 0$ and $v((X_1 - \pi_{\omega_2} X_2)/\pi_{2\omega_2}) \ge 0$, at $p_2 = (\pi_{\omega_2}(1 + \pi_{\omega_1}), 1 + \pi_{\omega_1})$, L202's $(2\alpha + 1) = 1$-digit truncation gives $x_{1, 1} = 0$, on which $C_0 = \{X_1 = 0\}$ has **zero** points satisfying both guards ($v(-\pi_{\omega_2} X_2) = \omega_2 < 2\omega_2$ whenever $v(X_2) = 0$). Repair: require integral $(P, p_2)$, $\delta_{K_1}(x_{i, 2}) > \max(2\alpha, \max_j(v(B_j(p_2)) + \alpha))$, avoid $H = 0$, and pass to the smooth geometrically integral component $C' \ni p_2'$ via `Lemma T19-ConnComp`.
- **8F (`T19-DimFree-Reduction` Core II):** For exact $p^e$-th power roots $F(z_2, W) = (W - w_2)^{p^e}$ ($e \ge 2$), L180's perturbation $\widetilde{w}_2 = w_2 + \pi_\Lambda$ has integral root distance $\tau = \Lambda \in \Gamma_{K_2}$ ($r = 0$) and is NOT an `(A2)` maximizer, breaking L187's contradiction. Fix by enlarging Core II to include exact $p^e$-th power roots ($\tau = \infty$) alongside fractional-slope pure $p^e$-th powers ($1 \le r \le e$).

---

## §2. Re-Audit Addendum of Patched `#18` (`phase2_ukp3/T18_T19_SCALING_ANALYSIS.md`)

- **Re-Audit Date:** 2026-12-05
- **Independent Re-Run of Patched `notes/verify_t18_t19_scaling.py`:** `32,130` exact checks, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
- **Verdict on ALL 6 Patches in `#18`: 100% `[Proved]`!**
  1. **`Theorem T18-Reg4B-Char2-Base` (`AUDIT-8A`/`8B`):** `[Proved]` (retracted odd-$n_g$ exact-square proof to `[Open]`, kept even-$n_g$ reduction via audited `[Proved]` `T17-VarPrec` where $v(a_1^2/(t g_2)) = 2 v(a_1) - \lambda - 1 \ge 0$, added exact $z_0 \tilde a_k u^k$ guards blocking `AUDIT-8B`, and fixed §1.1 `-t^{p+2} V`).
  2. **`Theorem T18-CoreA-Classification` (`AUDIT-8C`):** `[Proved]` (Parts 1–2) / `[Open]` (Part 3) (retracted false L120 claim citing `AUDIT-8C`'s $F_{16}$ discovery, added $z_0 \tilde a_k u^k$ guards + defectlessness justification for $c \in \mathcal{O}_{K_2(\xi)} \cap \overline{K_1}$ + smooth normalization of $C'$; tiny non-blocking typo on L108: defectlessness comes from `(A2)` rather than `(A1)` alone).
  3. **`Theorem T18-CoreB-ShearDichotomy` (`AUDIT-8D`):** `[Proved]` (Parts 1–4(ii)) / `[Open]` (Part 4(iii) $\lambda_{\max}$ upper-bound transfer) (restricted to $\deg_w a \le 1$ and strengthened $v(g_j) \ge 2 v(a_1)$ / $\ge \lambda_{\max}$ for $j \ge 3$).
  4. **`Theorem T19-DimFree-Reduction` (`AUDIT-8F`):** `[Proved]` (enlarged Core II to Core IIa + Core IIb exact $p^e$-th power roots without perturbing away from `(A2)`-maximality; added normality $L \subseteq \mathcal{O}_{C', p}$, $F(z_2, W) \equiv 0$, and open-étale fixes).
  5. **`Theorem T19-StandardJac-Slice` (`AUDIT-8E`):** `[Proved]` (cofinality `F4` integral chart, exact guard-preserving threshold $\rho_* = \max(2\alpha, \beta_H + \alpha, \max_j(\beta_j + \alpha))$, strict guards via $t B_j$, and `Lemma T19-ConnComp`).
