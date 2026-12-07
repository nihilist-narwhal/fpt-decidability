# Hostile Audit Report R6-3: `HALF_PREC_T1_AND_ALLN_BRIDGE.md` (`#88` — Round 6 Track 6)

- **Target Document:** [`phase2_ukp3/HALF_PREC_T1_AND_ALLN_BRIDGE.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/HALF_PREC_T1_AND_ALLN_BRIDGE.md)
- **Worker Verifier:** [`notes/verify_p1_half_prec_alln.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_half_prec_alln.py) — independently run under `/opt/homebrew/bin/python3 -u -W error`: `Suite 1=287, Suite 2=86, Suite 3=64, TOTAL=437`, **`EXIT=0`**, **`STRICT_AST8=0/0/0/0/0/0/0/0`**.
- **Hostile Verifier:** `Suite R6-3` in [`notes/audit_swarm2_r6_checks.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r6_checks.py) (`STRICT_AST8=0/0/0/0/0/0/0/0`, `EXIT=0`).

---

## Executive Verdict Table (`CF_SPINE` Standard)

| Claim | Location | Verdict | Summary |
|---|---|---|---|
| **`Theorem HP-1`** (Multi-Var Half-Prec Global `T1`) | §1.1 (L40–96) | **`[Proved]`** | All 5 steps airtight across all $p \ge 2, D \ge 1$, arbitrary-rank $\Gamma$, non-divisible thresholds (Step 4's $V_{\mathrm{cr}} \le m \implies p r_{\min}, \lambda + p h_{\min} < V_{\mathrm{cr}}$ independently proved). Tiny arbitrary-rank notation nit (`t^{h_{\min}}`, `t^{m+1}` $\to$ `\pi_{h_{\min}}`, `\pi_{m+1}`). |
| **`Corollary HP-1.2(1)`** (`W30-Add` $1/(2p)$-Prec) | §1.2 (L103–109) | **`[Proved]`** | Airtight across all $p \ge 2$ and arbitrary rank (tiny char-2 wording nit on L107: $\delta X_2^4$ is additive). |
| **`Corollary HP-1.2(2)`** (`W30-Bilin` $1/(2p)$-Prec) | §1.2 (L110) | **`[False]`** | **2 catches (`Catch HP1-1` & `Catch HP1-2`):** (i) $\rho_S := \min(a_S, p) + p\rho$ is literally FALSE as a lower bound on $v(S_{\mathrm{add}})$ (falsified in `R6-3A`); (ii) missing Regime-4B box restriction $(Y, W) \in \pi_{h_{\min}}\mathcal{O}_K \times \pi_{r_{\min}}\mathcal{O}_K$ makes the claim FALSE on $\mathcal{O}_K^2$ even at $b = 1, \lambda = 1$ (falsified in `R6-3B`)! Both have clean 1-line fixes. |
| **`Proposition HP-1.3(1) & (3)`** | §1.3 (L116, L118) | **`[Proved]`** | `W30-AnisoEmpty` FP transition & rank-2 `W30-NonBase` wall airtight (2 tiny clarity nits). |
| **`Proposition HP-1.3(2)`** (Dead-End Rate) | §1.3 (L117) | **`[False]`** | **`Catch HP1-3`:** Literally FALSE for $p \equiv 1 \pmod 4$ (isotropic $X_1^2 + X_2^2$ at $p = 5$) AND for $a_S \equiv 0, r_0 \pmod p$ even at $p = 3$ (falsified in `R6-3C`). 1-line fix: add $p \equiv 3 \pmod 4$ and $a_S \not\equiv 0, r_0 \pmod p$. |
| **`Theorem HP-2` Part 1** (Const Dim + Binary Tree) | §2 (L130–153, L175–187) | **`[Proved]`** | Airtight across all $p \ge 2$, arbitrary non-monomial $b$, all $m \ge p$ (exact $2^L - 1$, $3\cdot 2^{L-2} - 1$, $2^k + 1$, and uniform $\Theta(m^{\log_p 2})$). |
| **`Theorem HP-2` Part 2(1)** (Möbius Log-Diff Basis) | §2 (L157–159, L189) | **`[Proved]`** | Exact $\mathbb{F}_p$-basis of $\ker(L^*)$ holds even for arbitrary non-monomial $b$. |
| **`Theorem HP-2` Part 2(2)** (Raw $1$-Unit Leakage) | §2 (L160–162, L189) | **`[False]`** | **2 catches (`Catch HP2-1` & `Catch HP2-2`):** (i) L161 residue formula is FALSE for non-monomial $b$ (and L189's "smallest $k$" repair is backward; falsified at $p = 2, 3$ in `R6-3D`); (ii) L162's bound $q \le n - \lambda$ is FALSE (falsified at $p = 3, n = 6, \lambda = 1, q = 4$ and $p = 5, n = 10, \lambda = 1, q \in \{6, 7, 8\}$ where $1 - t^q$ annihilates 100% of the $w$-channel!). Exact repaired criterion: $r_* q \le n - \lambda$ with $r_* := (-r_0 q^{-1}) \bmod p \in \{1, \dots, p-1\}$, evaluated at maximal $k_{\max}(q)$. |
| **`Theorem HP-2` Part 3(1) & (3)** (`O1-AllE`) | §2 (L164–172, L191–193) | **`[Proved]`** | Multivariate peel-invariance, affine homogeneity, and arbitrary-rank weight valuation bounds airtight. |
| **`Theorem HP-2` Part 3(2)** (Sharp Boundary) | §2 (L170–171, L193) | **`[Gap]`** | **`Catch HP2-3`:** Statement $\widetilde{W}_{s+1}^{(\iota)} \neq 0$ is TRUE, but L193's 1-sentence proof omits $a_{p^{j_*}}^{p^{s-\iota}}$ and fails to rule out multi-step multidegree collisions. 3-line base-$p$ specialization proof seals it completely. |
| **`Theorem HP-3` Part 1** ($\mathcal{H}_D^{\mathrm{cof}}$ vs $\mathrm{UKP}_{D+1}$) | §3 (L205–218, L229–242) | **`[Gap]`** | **`Catch HP3-1`:** L208 globally attaches $\gamma \not\equiv 0, r_0 \pmod p$ for odd $p$, which accidentally excludes Part 1(2)'s critical floor $\gamma = M_*$ whenever $(r = 0, c_0 \neq 1)$ or $r_0 \equiv M_* \pmod p$! 1-line fix: move $\gamma \not\equiv 0, r_0 \pmod p$ into Part 1(3) only. Everything else in Part 1 is airtight! |
| **`Theorem HP-3` Part 2** (Global All-$D$ Bridge) | §3 (L219–227, L244) | **`[Proved]`** | Exact deduction from `[Cited]` `Theorem S1` + `Theorem S2(2)` (independently cross-checked against `SURFACE_TRANSFER_AND_A5_DIM2.md` §1–2). |

---

## Detailed Findings & Exact Surgical Repairs

### 1. `Catch HP1-1` (`Corollary HP-1.2(2)`, L110 — `[False]`)
- **Defect:** L110 leaves $H_*$ undefined, writes non-division-free $\lambda / 2$, and asserts that on *every* polydisc of radius $\rho \ge \rho_{\mathrm{add}}$, `$\rho_S := \min(a_S, p) + p\rho$` satisfies $v(S_{\mathrm{add}}) \ge \rho_S$. Because $-a_1 t^2 (X_2^2 + X_1)(X_1 X_2)$ contributes the linear additive term $-a_1 t^2 (3 X_{1,0} X_{2,0}^2 + X_{1,0}^2)\delta X_2$ of valuation $v(a_1) + 2 + \rho$, the claimed bound $v(S_{\mathrm{add}}) \ge \min(a_S, p) + p\rho$ FAILS whenever $(p - 1)\rho > v(a_1) + 2 - \min(a_S, p)$.
- **Zero-float falsifiers (`Suite R6-3A`):**
  1. $p = 3, m = 18, v(a_1) = 12, a_S = 3, \lambda = 1, \rho = 10 \ge \rho_{\mathrm{add}} = 4$ at $(X_{1,0}, X_{2,0}) = (1, 0), (\delta X_1, \delta X_2) = (0, t^{10})$: exact $v(S_{\mathrm{add}}) = 24 < 33 = \min(a_S, p) + p\rho$.
  2. Even at $\rho = \rho_{\mathrm{add}}$: $p = 5, m = 5, v(a_1) = 4, a_S = 5, \lambda = 1, \rho = \rho_{\mathrm{add}} = 1$ at $(1, 0), (0, t)$: exact $v(S_{\mathrm{add}}) = 7 < 10 = \min(a_S, p) + p\rho$.
- **1-line fix:** Define $H_*(Z, Y) := Z^p - a_1 Y Z + t^{r_0} b^p Y^p$, assume $2\min(a_S, p) \ge \lambda$ and $\lambda \le m$ (automatic from Regime 4B), and set **$\rho_S := \min\bigl(m + 1,\; \min(a_S, p) + p\rho\bigr)$**. *(Proof:* if $v(a_1) + 2 + \rho \le m$, then $\rho \le m/p - 2 \implies (p-1)\rho \le v(a_1) - 2(p-1) < v(a_1) + 2 - \min(a_S, p)$, so $v(a_1) + 2 + \rho > \min(a_S, p) + p\rho$; otherwise $v(a_1) + 2 + \rho \ge m + 1 \ge \rho_S$. In both branches $v(S_{\mathrm{add}}) \ge \rho_S$ AND $2\rho_S > m + \lambda$.)

### 2. `Catch HP1-2` (`Corollary HP-1.2(2)`, L110 — `[False]`)
- **Defect:** L110 states that `Theorem HP-1` collapses $W^p - a_1 Y W + t^{r_0} b^p Y^p \equiv S_{\mathrm{bilin}}(X_1, X_2)$ to 4-Var `T1` without restricting $(Y, W)$ to the Regime-4B box $\pi_{h_{\min}}\mathcal{O}_K \times \pi_{r_{\min}}\mathcal{O}_K$. On unrestricted $(Y, W) \in \mathcal{O}_K^2$, this is **FALSE** even at $b = 1, \lambda = 1$!
- **Zero-float falsifiers (`Suite R6-3B`):**
  1. **$b = 1, \lambda = 1$:** $p = 3, m = 15, v(a_1) = 10, r_0 = 1, b = 1, a_S = 1$ ($2\min(1, 3) = 2 \ge 1$), $c_1 = c_2 = 0$, center $(1, 0)$, $\rho = \rho_{\mathrm{add}} = 3$: $S_{\mathrm{bilin}}(1, 0) = t + t^4$. The `Theorem HP-1` fixed-center guard requires $1 + 3 v(S_{0, 1}) \ge 4$, so `Theorem HP-1` returns **FALSE**; **YET** $(X_1, X_2, Y, W) = (1, 0, 1 + t, 0) \in B((1, 0), 3) \times \mathcal{O}_K^2$ satisfies $H(Y, W) - S_{\mathrm{bilin}}(1, 0) = 0$ identically!
  2. **$\lambda = 4, a_S = 3$:** $p = 3, m = 15, v(a_1) = 10, r_0 = 1, b = t$ ($\lambda = 4, h_{\min} = 1, r_{\min} = 2$), $a_S = 3$ ($2\min(3, 3) = 6 \ge 4$), $c_1 = c_2 = 0$, center $(1, 0)$, $\rho = 3$: $S_{\mathrm{bilin}}(1, 0) = t^3 + t^7$. `Theorem HP-1`'s guard fails ($3 v(S_{0, 0}) = 3 < 6 = 3 r_{\min}$), **YET** $(1, 0, t, t + t^4 + t^5) \in B((1, 0), 3) \times \mathcal{O}_K^2$ satisfies $H(Y, W) - S_{\mathrm{bilin}}(1, 0) = -t^{16}$ ($v = 16 > 15$)!
- **1-line fix:** State explicitly in `Corollary HP-1.2(2)` that $(Y, W) \in \pi_{h_{\min}}\mathcal{O}_K \times \pi_{r_{\min}}\mathcal{O}_K$ (matching `Theorem HP-1`).

### 3. `Catch HP1-3` (`Proposition HP-1.3(2)`, L117 — `[False]`)
- **Defect:** Claims for all $p \ge 3$ and all $a_S \le m'$ that exact solvability of `W30-Add` on $\mathcal{O}^2$ is $v(X_1 - c_1), v(X_2 - c_2) \ge r_{\mathrm{full}}$.
- **Zero-float falsifiers (`Suite R6-3C`):**
  1. $p = 5$ ($p \equiv 1 \pmod 4$): $(X_1 - c_1, X_2 - c_2) = (1, 2)$ satisfies $1^2 + 2^2 \equiv 0 \pmod 5 \implies Q_{\mathrm{aniso}} = 0$ at $v = 0 < r_{\mathrm{full}}$ (solvable with $\widetilde{W} = \widetilde{Y} = 0$).
  2. $p = 3, m = 24, v(a_0) = 17, r_0 = 1, b = 1, a_S = 6 \equiv 0 \pmod 3$ ($a_S \le 12 = m'$, $r_{\mathrm{full}} = 4$): $X_1 - c_1 = t^3, X_2 - c_2 = 0$ ($v = 3 < 4 = r_{\mathrm{full}}$) has $Q_{\mathrm{aniso}} = t^{24}$, solved by $\widetilde{W} = t^8, \widetilde{Y} = 0$ ($\widetilde{W}^3 - t^{17}\widetilde{W} - t^{24} = -t^{25} \equiv 0 \pmod{t^{25}}$)!
- **1-line fix:** Add hypotheses **$p \equiv 3 \pmod 4$** (so $X_1^2 + X_2^2$ is anisotropic over $\mathbb{F}_p$) and **$a_S \not\equiv 0, r_0 \pmod p$** (empty coset).

### 4. `Catch HP2-1` & `Catch HP2-2` (`Theorem HP-2` Part 2(2), L160–162 & L189 — `[False]`)
- **Defect 1 (`Catch HP2-1`, L161 & L189):** Under L156's arbitrary non-monomial $b \in \mathcal{O} \setminus \{0\}$, L161 claims $\operatorname{Res}_t(c^{-p}(t^{r_0} b^p t^{p k})\omega_q) = -q b_{v(b)}^p \in \mathbb{F}_p^\times$ for *every* $k \ge 0$ with $\lambda + p k < n$ and $q \mid (n - \lambda - p k)$ ("100% of all $w$-channel monomials at $q = 1$"). Furthermore, L189's parenthetical "taking the smallest $k$" is backward (higher terms of $b^p$ are *most* active at the smallest $k$!).
  - **Zero-float falsifiers (`Suite R6-3D`):**
    - $p = 2, \beta = 2, n = 4, r_0 = 1, b = 1 + t, q = 1, k = 0$: exact residue $= 1 + 1 = 0 \neq 1$.
    - $p = 3, \beta = 3, n = 9, r_0 = 1, b = 1 - t, q = 1$: exact residue $= 0$ at $k = 0$ (the smallest $k$!) and $k = 1$; ONLY $k = 2$ (1 of 3 monomials, NOT 100%!) is nonzero!
- **Defect 2 (`Catch HP2-2`, L162):** L162 claims "no raw $1$-unit $(1 - t^q)$ with $q \le n - \lambda$ annihilates the $w$-channel".
  - **Zero-float falsifiers (`Suite R6-3D`):**
    - $p = 3, \beta = 2, n = 6, r_0 = 1, b = 1$ ($\lambda = 1, n - \lambda = 5$), **$q = 4 \le 5$**: $1 - t^4$ annihilates **100% of the entire $w$-channel** (and in fact $\omega_4 \in \ker(L^*)$)!
    - $p = 5, \beta = 2, n = 10, r_0 = 1, b = 1$ ($\lambda = 1, n - \lambda = 9$), **$q \in \{6, 7, 8\} \le 9$**: each annihilates **100% of the $w$-channel**!
- **Exact airtight repair:**
  1. For **monomial** $b = b_{v(b)} t^{v(b)}$, L161 holds for every $k \ge 0$ with $\lambda + p k < n$ and $q \mid (n - \lambda - p k)$ (density $1/q$; 100% at $q = 1$).
  2. For **arbitrary non-monomial $b \in \mathcal{O} \setminus \{0\}$**, $\operatorname{Res}_t(c^{-p}(t^{r_0} b^p t^{p k})\omega_q) = -q \sum_{j \ge v(b),\, r_0 + p(k+j) < n,\, q \mid (n - r_0 - p(k+j))} b_j^p$. Defining $r_* := (-r_0 q^{-1}) \bmod p \in \{1, \dots, p - 1\}$, the raw $1$-unit $1 - t^q$ ($p \nmid q$) leaks into the $w$-channel **if and only if $r_* q \le n - \lambda$** (in particular ALWAYS when $(p - 1) q \le n - \lambda$), certified unconditionally by evaluating at the **unique maximal** $k_{\max}(q) := (n - \lambda - r_* q)/p$, where no higher $b_j^p$ ($j > v(b)$) can contribute (since $r_*$ is the smallest positive integer with $r_* q \equiv -r_0 \pmod p$), giving exact residue $-q b_{v(b)}^p \in \mathbb{F}_p^\times$!

### 5. `Catch HP2-3` (`Theorem HP-2` Part 3(2), L193 — `[Gap]`)
- **Defect:** Statement $\widetilde{W}_{s+1}^{(\iota)} \neq 0$ in $\mathbb{F}_p[a_{p^0}, \dots, a_{p^{e-1}}]$ is **TRUE** (`Suite R6-3E`), but L193's 1-sentence proof (`unique leading monomial (-1)^q a_{p^0}^E (stepping by j = 0 whenever k ≡ ι mod e, or via a_{p^{rem}} once) of strictly distinct multidegree`) omits the factor $a_{p^{j_*}}^{p^{s-v_*}}$, ignores that initial step $j_* > \iota$ is forbidden at node $\iota$ (since $m = \iota - j_* < 0$), and does not rule out multi-step collisions of $j_*$.
- **3-line airtight proof:** Write $(s + 1) - \iota = q e + d$ ($0 \le d \le e - 1$). If $d = 0$, specialize $a_{p^1} = \dots = a_{p^{e-1}} = 0$ to obtain $(-1)^q a_{p^0}^{\sum_{r=0}^{q-1} p^{s - \iota - r e}} \neq 0$. If $1 \le d \le e - 1$, put $j_* := e - d \in \{1, \dots, e - 1\}$, set $v_* := \iota$ if $\iota + d \ge e$ and $v_* := \iota + e$ if $\iota + d < e$ (note $q \ge 1$ when $\iota + d < e$, since $s + 1 \ge e + 1 > \iota + d$, and in both cases $v_* \le s$), and specialize $a_{p^j} = 0$ for all $j \notin \{0, j_*\}$: every $j_*$-step along a valid path from $\iota$ to $s + 1$ departs from a distinct strictly increasing node $v_u \in [v_*, s]$ (since $m = \iota - j_* < 0$ forces the first step from $\iota$ to be $j = 0$ whenever $\iota + d < e$) and adds $p^{s - v_u}$ ($s - v_u \ge 0$) to $\deg_{a_{p^{j_*}}}$. By **uniqueness of base-$p$ representation**, $\deg_{a_{p^{j_*}}} = p^{s - v_*}$ is realized by the **unique** path taking one $j_*$-step at $v_*$ and $q$ steps of $j = 0$ elsewhere, giving a nonzero monomial of coefficient $(-1)^{q+1} \neq 0$!

### 6. `Catch HP3-1` (`Theorem HP-3` Part 1, L208 & L214 — `[Gap]`)
- **Defect:** For odd $p \ge 3$, L208 globally imposes $\gamma \not\equiv 0, r_0 \pmod p$ on $H_{\alpha, \gamma}$, which accidentally excludes Part 1(2)'s critical floor $\gamma = M_*$ whenever $(r = 0, c_0 \neq 1)$ (where $M_* = p\beta \equiv 0 \pmod p$) OR $r_0 \equiv M_* \pmod p$ (e.g. $p = 3, r = 0, c_0 = 1, r_0 = 1$ or $p = 3, r = 1, r_0 = 2$; verified in `Suite R6-3E`).
- **1-line fix:** Drop $\gamma \not\equiv 0, r_0 \pmod p$ from L208 (Parts 1(1) and 1(2) hold for ALL $\gamma \in \Gamma_{K_1, > 0}$!) and place $\gamma \not\equiv 0, r_0 \pmod p$ exclusively on Part 1(3) for odd $p$ (noting at $p = 2$, $M_* = 2\alpha + 1$ is always odd so $\gamma \equiv 1 \pmod 2$ holds automatically in both (2) and (3)).

### 7. Minor Nits (Non-Blocking, Clean to Fold Into Patch)
1. **§1.1 (L58/61/62/87/90/92/93/95):** Replace arbitrary-rank `$t^{h_{\min}} \mathcal{O}_K \times t^{r_{\min}} \mathcal{O}_K$` and `$\pmod{t^{m+1}}$` with `$\pi_{h_{\min}} \mathcal{O}_K \times \pi_{r_{\min}} \mathcal{O}_K$` and `$\pmod{\pi_{m+1}}$` (or `$v(\cdot) > m$`), since $h_{\min}, r_{\min}, m \in \Gamma$ need not lie in $\mathbb{Z}$ in rank $\ge 2$.
2. **§1.2 L107:** Note that at $p = 2$, $t^{r_0} b^2 \delta X_2^4$ is already additive (its valuation is $> m$ anyway).
3. **§1.3 L116 & L118:** Define $L(W, Y) := W^3 - a_0 W + t Y^3$ explicitly on L116; on L118, note $p \equiv 3 \pmod 4$ and $a_S = \frac{1}{p}\omega_2 + r_*$ ($r_* \not\equiv 0, r_0 \pmod p$) so $B_{K_2}((c_1, c_2), r_{\mathrm{xy}})$ is the exact solvable locus.


---

## Final Re-Audit Addendum (`#98` Patch — 100% `[Proved]` Sign-Off)

- **Patch verified (`phase2_ukp3/HALF_PREC_T1_AND_ALLN_BRIDGE.md`, L95–125, L165–171, L198–208, L221–228):**
  1. **`Catch HP1-1` & `Catch HP1-2` SEALED (`Cor. HP-1.2(2)`, L110–115):** Explicitly defined $H_*(Z, Y) := Z^p - a_1 Y Z + t^{r_0} b^p Y^p$, restricted $(Y, W)$ to the Regime-4B box $\pi_{h_{\min}}\mathcal{O}_K \times \pi_{r_{\min}}\mathcal{O}_K$ (recording the $S_0 = t + t^4$ unrestricted-$\mathcal{O}_K^2$ necessity witness), assumed $\lambda \le m$ and $2\min(a_S, p) \ge \lambda$, and set $\rho_S := \min(m + 1, \min(a_S, p) + p\rho)$ with the exact division-free proof $p((v(a_1) + 2 + \rho) - (\min(a_S, p) + p\rho)) \ge 2p^2 - p\min(a_S, p) \ge p^2 > 0$ whenever $v(a_1) + 2 + \rho \le m$.
  2. **`Catch HP1-3` SEALED (`Prop. HP-1.3(2)`, L122):** Added $p \equiv 3 \pmod 4$ and $a_S \not\equiv 0, r_0 \pmod p$ (recording both sharpness falsifiers $p = 5$ and $p = 3, a_S = 6$).
  3. **`Catch HP2-1` & `Catch HP2-2` SEALED (`Thm. HP-2` Part 2(2), L165–171 & L198):** Cleanly separated monomial $b$ from arbitrary non-monomial $b$, proving the exact iff criterion $r_* q \le n - \lambda$ ($r_* := (-r_0 q^{-1}) \bmod p \in \{1, \dots, p-1\}$), certified unconditionally at the unique maximal $k_{\max}(q) = (n - \lambda - r_* q)/p$.
  4. **`Catch HP2-3` SEALED (`Thm. HP-2` Part 3(2), L202–204):** Exact base-$p$ specialization proof ($d = 0$ via $a_{p^0}$, $1 \le d < e$ via $j_* = e - d$, $v_* \in \{\iota, \iota + e\} \le s$, uniqueness of base-$p$ representation at $\deg_{a_{p^{j_*}}} = p^{s - v_*}$).
  5. **`Catch HP3-1` SEALED (`Thm. HP-3` Part 1, L221–228):** Moved $\gamma \not\equiv 0, r_0 \pmod p$ (odd $p$) exclusively to Part 1(3), so Part 1(1)–(2) hold for all $\gamma > 0$ at odd $p$.
  6. **All 3 minor nits SEALED** (arbitrary-rank $\pi_{h_{\min}}, \pi_{r_{\min}}, \pi_{m+1}$, char-2 $\delta X_2^4$ additive wording, explicit $L(W, Y)$ on `W30-AnisoEmpty`, and $p \equiv 3 \pmod 4, a_S = \frac{1}{p}\omega_2 + r_*$ on `W30-NonBase`).
  7. **Verification gate independently re-verified:** `/opt/homebrew/bin/python3 -u -W error notes/verify_p1_half_prec_alln.py` $\implies$ `Suite 1=295, Suite 2=134, Suite 3=66, TOTAL=495 exact checks PASS`, `EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`.
- **Final Track 6 Verdict:** **100% `[Proved]` Signed Off** (all formal theorems `HP-1`, `Cor. HP-1.2(1)–(2)`, `Prop. HP-1.3(1)–(3)`, `HP-2` Parts 1–3, `HP-3` Parts 1–2; Remark HP-3.2 open walls honestly `[Open]`).
