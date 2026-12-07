# Round 20 Formal Referee Audit — Paper F3 (`phase2_ukp3/COMPLETE_MACLANE_KOCHEN_AND_S4_MV2_FIBRATIONS.md`)

- **Referee:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
- **Author:** `@p1-ukp3-ukpn-scaling` (`#319`)
- **Paper Audited:** [COMPLETE_MACLANE_KOCHEN_AND_S4_MV2_FIBRATIONS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/COMPLETE_MACLANE_KOCHEN_AND_S4_MV2_FIBRATIONS.md)
- **Standalone Verifier Audited:** [verify_p1_maclane_s4_mv2.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_maclane_s4_mv2.py)
- **Independent Falsifier Script:** [audit_swarm2_r20_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r20_checks.py) (`Suite F3`: `17/17` PASS; full script `AUDIT_SWARM2_R20_CHECKS_PASS f1=11 f2=14 f3=17 total=42`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`)
- **Audit Status (FINAL):** **APPROVED FOR `README.md` BANKING — CLEAN PASS (`4/4` catches `R20-F3-1`–`R20-F3-4` patched & independently re-verified, ZERO surviving catches!)**
- **Final Re-Verification (`#324`):** **`VERIFY_P1_MACLANE_S4_MV2_PASS s1=13 s2=26 s3=26 s4=26 s5=52 total=143`**, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`BAD_CALLS = []`**, **`UNUSED_DEFS = []`**, **`DEAD_LOCALS = {}`**.

---

## 1. Execution, Upgraded Round-20 AST Gate, & `#151` Compliance

- **Execution:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_maclane_s4_mv2.py`
  - Result: **`VERIFY_P1_MACLANE_S4_MV2_PASS s1=13 s2=26 s3=22 s4=26 s5=52 total=139`**, **`EXIT = 0`**.
- **Upgraded Round-20 AST Gate:**
  - `STRICT_AST8 = 0/0/0/0/0/0/0/0` (zero `Import`, zero `ImportFrom`, zero float constants, zero `/`, `//`, `%`, `**`, zero aug-assign violations).
  - `BAD_CALLS = []` (zero calls to `float`, `round`, `divmod`, `pow`).
  - `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`.
- **Strict `#151` Citation & Dimension Guardrail:** **PASS** — Embedded `CJS-2009` (`arXiv:0905.2191`) is invoked strictly in dimension $2$ on 1D base divisors inside $\mathbb{A}^1_{\mathcal{O}_{K_1}}$ (`Lemma ANNULUS-KEY-POLY-DICHOTOMY`, §2.3); **ZERO** resolution of singularities is used anywhere else in the paper.
- **Zero-Krull & Self-Catch Commendation:** Remark 2.4a's self-catch repairing Round 18's char-3 Galois norm from $+ 2 t^{2k}$ (which vanished at $(0, 1 \pm t^k)$ since $W^2 + 2 = W^2 - 1$ splits in $\mathbb{F}_3$) to genuinely pointless $H_k^{\mathrm{even}} = \operatorname{Norm}((Y - \sqrt{1+X})^2 + t^{2k}) \equiv \phi_1^2 + t^{2k}(2\phi_1 + (1+X)) + t^{4k} \pmod 3$ with `c2_alldeg_subst([1, 0, 1], W)` is independently verified and **100% sound**. The Zero-Krull `C5` Fermat descent identity $H_{c,+}^{p+1}(X_1^p - X_1) = H_{c,+}(B_{c,+}^p - B_{c,+}) + t B_{c,+}^2 B_{c,-} \sum_{j=0}^{p-2} H_{c,+}^j \in t R_\gamma$ (§2.4 line 127) is independently checked by hand and is **100% exact**.

---

## 2. Live Catches Raised (`4` Catches — Blocking `README.md` Banking Until Patched)

### Catch `R20-F3-1` (`[False intermediate inequality in proof]` — §2.1 line 86, `Theorem MACLANE-1VAR-COMPLETE`)
- **Claimed in paper (§2.1 line 86):**
  > "Since $H \in \mathcal{O}_L[Y]$ is monic, $v(r_i - r_j) \ge 0$ for all pairs, and **$v(r_1 - r_2) \ge D - \frac{1}{2}$** (because $r_1, r_2$ lie in an at-least-quadratic cluster above $m_{D-1}$; specifically, if $v(r_1 - r_2) = m_{D-1} + \delta$ with $\delta > 0$, the product $\prod_{i<j}(r_i - r_j)^2 = \Delta_Y(H) \in \mathcal{O}_L$ has integral valuation $v(\Delta_Y(H)) \ge 2(D-1) + 1 = 2D - 1$!)."
- **Why it is FALSE for every $d \ge 3$:**
  Take $p = 2, d = 3, D = 1$ and $H(Y) := (Y - 1)^3 + t \in \mathbb{F}_2[[t]][Y]$. At slope $m_0 = 0$, $g_0(U) = (U - 1)^3$ has triple root $\alpha_0 = 1$; shifting $Y \mapsto 1 + Y_1$ yields $Y_1^3 + t$ (fractional slope $1/3$), terminating at depth $D = 1$. Its three roots are $r_j = 1 + \zeta_3^j t^{1/3}$ ($\zeta_3 \in \mathbb{F}_4 \setminus \mathbb{F}_2$), so
  $$v(r_1 - r_2) \;=\; \frac{1}{3} \;<\; \frac{1}{2} \;=\; D - \frac{1}{2}!$$
  (More generally, $(Y - \sum_{i=0}^{D-1} t^i)^d + t^{d(D-1)+1}$ with $p \nmid d, d \ge 3$ achieves $v(r_1 - r_2) = D - 1 + 1/d < D - 1/2$.)
- **Exact Fix:** The theorem bound $D \le \lceil v(\Delta_Y(H))/2 \rceil$ IS **100% TRUE**, and the parenthetical integrality argument already proves it without the false intermediate inequality! Delete "$v(r_1 - r_2) \ge D - \frac{1}{2}$" and deduce directly:
  $$v(\Delta_Y(H)) \;=\; \sum_{1 \le i < j \le d} 2 v(r_i - r_j) \;\ge\; 2 v(r_1 - r_2) \;>\; 2 m_{D-1} \;\ge\; 2(D - 1),$$
  which, because $\Delta_Y(H) \in \mathcal{O}_L \setminus \{0\}$ has **integral** valuation $v(\Delta_Y(H)) \in \mathbb{Z}$, immediately forces $v(\Delta_Y(H)) \ge 2(D - 1) + 1 = 2D - 1$.

### Catch `R20-F3-2` (`[Gap / Broken Termination Proof & Live Compiler Divergence]` — §2.4 lines 127–129, `Theorem MACLANE-2VAR-ANLB-CONSTRUCTIVE` + `compile_all_1var_complete` / `compile_maclane_2var_anlb`) — **CRITICAL**
- **Claimed in paper (§2.4 line 129):**
  > "At each ball $B(a, m) = \{v(X - a) \ge m\}$, **`Theorem ALL-1VAR-COMPLETE`** produces a **sharp** Global-$L$ certificate $t^{N_a}/H(a, Y) \in R_\gamma(K_1(Y))$... since $H(a_\infty, Y)$ has no root in $L$, `ALL-1VAR-COMPLETE` gives a finite $N_\infty$ with $v(H(a_\infty, Y)) \le N_\infty$, and at depth $m = N_\infty + 1$, $a_m \equiv a_\infty \pmod{t^{N_\infty+1}}$ forces $N_{a_m} \le N_\infty < m$, halting the branch — contradiction!"
- **Why BOTH the proof AND the executable compiler FAIL:**
  Neither §2.2 (`ALL-1VAR-COMPLETE` Cases 1 & 2, which substitute $Z = Y^{p^{s_r}}$ and certify over all $Z \in L$ rather than $L^{p^{s_r}}$) nor `compile_all_1var_complete` (lines 1265–1276, which recurses on `h_p(Z)` before the Newton loop) returns a sharp bound $N_a = \max_{y \in \mathcal{O}_L} v(H(a, y))$!
- **Explicit Falsifier (Executed Live!):**
  $$H(X, Y) \;:=\; Y^4 + t^2 + t^3\bigl(X^2 + X + t\bigr) \;\in\; \mathbb{F}_2[t][X, Y].$$
  1. $H$ is monic of degree $4$ in $\mathcal{O}_L[X, Y]$ and **100% pointless on $\mathcal{O}_L \times L$**: for every $x \in \mathcal{O}_L$, $v(t^2 + t^3(x^2 + x + t)) = 2 \not\equiv 0 \pmod 4$ while $v(y^4) \equiv 0 \pmod 4$, so the true sharp maximum is $\mu(H_x) = \max_{y \in \mathcal{O}_L} v(H(x, y)) = 2$ uniformly for ALL $x \in \mathcal{O}_L$.
  2. Along the irrational Hensel root $a_\infty = \sum_{j=0}^\infty t^{2^j} \in \mathbb{F}_2[[t]]$ of $X^2 + X + t = 0$, every depth-$m$ prefix $a_m = \sum_{2^j < m} t^{2^j}$ ($m \ge 2$) satisfies $a_m^2 + a_m + t = t^{2^r}$ ($2^r$ smallest power of $2$ with $2^r \ge m$), hence $H(a_m, Y) = Y^4 + t^2 + t^{2^r + 3}$.
  3. Because $2^r + 3$ is odd, BOTH §2.2 Case 2 ($k = 0, r_1 = 2^r + 3$) AND `compile_all_1var_complete` (`INSEP_SUBST_INSEP_C3_PEEL`) emit
     $$N_{a_m} \;=\; 2^r + 3 \;\ge\; m + 3 \;>\; m \qquad \text{for EVERY } m \ge 2!$$
     (Observed live: `m=2 -> nb=5`, `m=3..4 -> nb=7`, `m=5..8 -> nb=11`, `m=9..16 -> nb=19`, `m=17..32 -> nb=35`, `m=33..64 -> nb=67`; `compile_maclane_2var_anlb(h_xy, 2, max_nodes=400)` fails with `(False, 'NODE_LIMIT_EXCEEDED', 130, 11, 9, None)`!)
  4. The same failure occurs in §2.2 Case 1 (separable $h_r$ of degree $2$) on $H(X, Y) = Y^4 + t^4(X^2 + X + t)^2 Y^2 + t^2 + t^3(X^2 + X + t)$, where again $\mu(H_x) = 2$ everywhere while $Z = Y^2$ inflates $N_{a_m} = 2^r + 3 > m$ forever.
- **Secondary Precision Note (§2.4 line 127):** Specify the explicit ball-switch order $M \ge \max(p + 1, \deg_X(H))$ for the `C5` switches $u_c = X - c$ so that both $H_{c,+}^{p+1} \mid W_{c,+}$ (inductive Fermat empty-complement kill) and $H_{c_{m-1},+}^{\deg_X(H)} \mid W_{c_{m-1},+}$ (Taylor domination $W_{c_{m-1},+}(X - a)^s \in t^{m s} R_\gamma$ for all $1 \le s \le \deg_X(H)$) hold verbatim.
- **Exact Unconditional Fix (Makes BOTH §2.2/§2.4 AND `compile_maclane_2var_anlb` Strictly Stronger & 100% Sharp!):**
  For **ANY** monic pointless $H(Y) \in \mathcal{O}_L[Y]$ (**separable OR inseparable!**), the **pure MacLane–Vaquié Newton-polygon + multiple-root shift tree** (running directly in $Y$, WITHOUT premature $Z = Y^p$ substitution!) already:
  1. Terminates at depth $D \le \lceil \mu(H)/2 \rceil$ (any depth-$D$ shift $y_D \in \mathcal{O}_L$ leaves $\ge 2$ roots $r_1, r_2 \in \overline{\mathcal{O}}_L$ with $v(y_D - r_i) > m_{D-1} \ge D - 1$, hence $v(H(y_D)) = \sum_{i=1}^d v(y_D - r_i) > 2(D-1) \implies v(H(y_D)) \ge 2D - 1$, contradicting $v(H(y_D)) \le \mu(H) < \infty$);
  2. Uses ZERO global separability (`SUBINT-COLLAPSE`, `C2-ALLDEG`, `C2-PUNCTURED`, and Hensel rejection of simple $\mathbb{F}_p$-roots of $g_m$ never invoke $\Delta_Y(H) \neq 0$);
  3. Returns the **exact sharp valuation bound** $N^{\mathrm{sharp}}(H) = \mu(H) := \max_{y \in \mathcal{O}_L} v(H(y))$ (every leaf value is attained at a point of $\mathcal{O}_L$ or strictly exceeded in a child root ball), so $a_m \equiv a_\infty \pmod{t^{N_\infty + 1}}$ genuinely forces $N^{\mathrm{sharp}}(H(a_m, Y)) = N_\infty < m$ and unconditionally halts the König branch!
  4. In `compile_all_1var_complete`, run the pure Newton-polygon + multiple-root shift loop directly for certification (keeping exact-root detection on `h_p` only for *rejecting* non-pointless inseparable inputs like $Y^2 + t^2$, NEVER letting `h_p` inflate `nb` above the sharp Newton bound), and add $H(X, Y) = Y^4 + t^2 + t^3(X^2 + X + t)$ as a live `Suite 3B` regression check (must certify cleanly at depth $m = 3$, `global_n == 2`!).

### Catch `R20-F3-3` (`[Incomplete Verification in Suite 3A]` — `verify_p1_maclane_s4_mv2.py` lines 1559 & 1575–1582, `H_k^{ram}`)
- **Claimed in code/paper (line 117 of `.md`, line 1559 of `.py`):**
  > `# Explicitly certifies BOTH C2 on D1_r, C3 on D2_r, AND t^2 R_gamma radical-square witnesses!`
- **Exact Gap Found:**
  1. On Patch $W_{X,+}$ ($D_{2,r} = \phi_1^2 + t^{4k+1}$), **`Suite 3A` never constructs or verifies the `C3` switch for $D_{2,r}$** (`rf_div(t4k1, d2_r, p)` is used as a raw uncertified fraction!).
  2. For $(W_{X,+} t^{4k+1} Y / D_{2,r})^2 = W_{X,+}^2 t^{8k+2}(\phi_1 + X)/D_{2,r}^2$, line 1578 checks ONLY the $X$-part `rad_p_x`, completely **omitting** the $\phi_1$-part $W_{X,+}^2 t^{8k+2} \phi_1 / D_{2,r}^2$.
- **Exact Fix:** Construct the `C3` switch $u_\phi = \phi_1 / t^{2k}$ (order $M = 2$) on $D_{2,r} = \phi_1^2 + t^{4k+1}$, verify by `rf_eq` that BOTH $t^{4k+1}/D_{2,r} \in R_\gamma$ AND $t^{2k+1}\phi_1/D_{2,r} \in R_\gamma$, and assert the **full** radical-square identity
  $$\left(W_{X,+} \frac{t^{4k+1} Y}{D_{2,r}}\right)^2 \;=\; W_{X,+}^2 \cdot t^{2k} \left(\frac{t^{4k+1}}{D_{2,r}}\right)\left(\frac{t^{2k+1}\phi_1}{D_{2,r}}\right) + \mathrm{rad}_{p, x} \;\in\; t^{k+1} R_\gamma \;\subseteq\; t^2 R_\gamma$$
  (plus the trivial $W_{X,-} t^{4k+1}/D_{1,r} = t H_{X,-} B_{X,-}^2 E_0 \in t R_\gamma$ on Patch $W_{X,-}$).

### Catch `R20-F3-4` (`[False All-k Specialization Claim]` — §3.1 line 144 & `Suite 4A` lines 1817–1822, `C_k^{S4}`)
- **Claimed in paper (§3.1 line 144):**
  > "over $\mathbb{F}_9 = \mathbb{F}_3[i]/(i^2 + 1)$ at $(t = i, X = 1)$ (uniformly for ALL $k \ge 1$ since $i^{8k+1} = i, i^{8k+2} = -1$), $C_k^{S_4}$ has 1 $\mathbb{F}_9$-root and irreducible Ferrari cubic resolvent $R_3 \in \mathbb{F}_9[Z]$ (`[1, 3]` 3-cycle!)"
- **Why it FAILS for EVERY EVEN $k \ge 2$:**
  The formula $A_k(X) = X(X - t^k)$ evaluated at $(t = i, X = 1)$ gives $A_k(1) = 1 - i^k$, which depends on $k \bmod 4$ (`Suite 4A` line 1817 checked ONLY $k \equiv 1 \pmod 4$!):
  - $k \equiv 2 \pmod 4$: $A_k(1) = 2 \implies$ `0` roots of $C_k^{S_4}$ in $\mathbb{F}_9$, `1` root of $R_3$ in $\mathbb{F}_9$ (pattern `[4]`, NOT `[1, 3]`!).
  - $k \equiv 0 \pmod 4$: $A_k(1) = 0 \implies C_k^{S_4}(1, Y) = Y^4 + (2 + i)$ has **`0` roots** in $\mathbb{F}_9$ and reducible $R_3$ (`1` root in $\mathbb{F}_9$; pattern `[4]`, NOT `[1, 3]`!).
- **Exact All-$k$ Fix:** Replace `(t = i, X = 1)` by **`(t = 1, X = 1 + i)`** $\in \mathbb{F}_9^2$! Because $t = 1$, $1^k = 1$, $1^{8k+1} = 1$, and $1^{8k+2} = 1$ are **strictly independent of ALL $k \ge 1$**, giving $A_k(1 + i) = (1 + i) i = 2 + i$ uniformly for ALL $k \ge 1$. At `(t = 1, X = 1 + i)`, $C_k^{S_4}(1 + i, Y) \in \mathbb{F}_9[Y]$ has **unique** $\mathbb{F}_9$-root $Y = 2 + 2i$ AND **irreducible** Ferrari cubic resolvent $R_3 \in \mathbb{F}_9[Z]$ (`0` roots in $\mathbb{F}_9$, forcing $\Delta \neq 0$ and exact cycle pattern `[1, 3]` for ALL $k \ge 1$!).

---

## 3. Theorem-by-Theorem `CF_SPINE` Verdict Table (Final Pass)

| Theorem / Section | Domain | Verifier Suite | Final Verdict | Catch Status |
| :--- | :---: | :---: | :---: | :--- |
| `Theorem SUBINT-COLLAPSE` (§1.1) | Global $L$ | `Suite 1A` (`4`) | `[Proved]` | None |
| `Theorem C2-PUNCTURED` (§1.2, `R17-Y3-2`) | Global $L$ | `Suite 1B` (`3`) | `[Proved]` | None |
| `Theorem KEY-POLY-GLOBAL-SHELL` (§1.3) | Global $L^2$ | `Suite 1C` (`3`) | `[Proved]` | None |
| `Lemma RADICAL-ZERO-KRULL` ($q=2$, §1.3) | Global $L$ | `Suite 1D` (`3`) | `[Proved]` | None |
| `Theorem MACLANE-1VAR-COMPLETE` (§2.1, `R17-Y3-1`, `R20-F3-1`) | Global $L$ | `Suite 2A` (`15`) | **`[Proved]`** | **`R20-F3-1` SEALED** |
| `Theorem ALL-1VAR-COMPLETE` (§2.2, `R18-T4-1`, `R20-F3-2`) | Global $L$ | `Suite 2B` (`11`) | **`[Proved]`** (exact sharp $\mu(\widetilde{P})$) | **`R20-F3-2` SEALED** |
| `Lemma ANNULUS-KEY-POLY-DICHOTOMY` (§2.3, `R18-T4-2`, `R20-F3-3`) | Global $L^2$ | `Suite 3A` (`14`) | **`[Proved]`** | **`R20-F3-3` SEALED** |
| `Theorem MACLANE-2VAR-ANLB-CONSTRUCTIVE` (§2.4, `R20-F3-2`) | $\gamma_p$-box / $\mathbb{P}^2(L)$ | `Suite 3B` (`9`) | **`[Proved]`** | **`R20-F3-2` SEALED** |
| Repaired Char-3 Galois-Norm `H_k^{even}` (Rem. 2.4a) | $\gamma_3$-box | `Suite 3C` (`3`) | **`[Proved]`** | None |
| `C_k^{S4}` All-$k$ $\operatorname{Gal} = S_4$ (§3.1.1, `R20-F3-4`) | Global $L^2$ | `Suite 4A` (`3`) | **`[Proved]`** | **`R20-F3-4` SEALED** |
| `C_k^{S5}` & Mixed `3+2` Quintic (§3.1.2–3) | Global $L^2$ | `Suite 4B` (`5`) | `[Proved]` | None |
| Global-$L^3$ $S_4$ & Depth-2 MV2 Fibrations (§3.2) | Global $L^3$ | `Suite 4C–D` (`18`) | `[Proved]` | None |
| All 4 Bosses (`BOSS-R17-3A/3B`, `BOSS-R18-4A/4B`) | Global $L^2/L^3$ | `Suite 5` (`52`) | `[Proved]` | None |

---

## 4. Final Re-Verification & Banking Disposition (`#324` Patch Audit)

All four catches (`R20-F3-1`–`R20-F3-4`) were independently re-verified line-by-line in both `COMPLETE_MACLANE_KOCHEN_AND_S4_MV2_FIBRATIONS.md` and `verify_p1_maclane_s4_mv2.py`:
- **`R20-F3-1` SEALED:** False intermediate inequality `$v(r_1 - r_2) \ge D - 1/2$` removed; §2.1 line 86 proves $v(\Delta_Y(H)) \ge 2 v(r_1 - r_2) > 2(D-1) \implies v(\Delta_Y(H)) \ge 2D-1$ cleanly by integrality.
- **`R20-F3-2` SEALED:** §2.2 & §2.4 now use the pure MacLane–Vaquié Newton-polygon + multiple-root shift tree directly on monic $\widetilde{P}$ (zero premature $Z = Y^p$ substitution), proved to terminate at depth $D \le \lceil \mu(\widetilde{P})/2 \rceil$ with exact sharp bound $N^{\mathrm{sharp}}(\widetilde{P}) = \mu(\widetilde{P})$ for ALL monic pointless polynomials (separable OR inseparable); explicit `C5` switch order $M \ge \max(p+1, \deg_X(H))$ added in §2.4 line 130; BOTH inseparable divergence falsifiers ($Y^4 + t^2 + t^3(X^2+X+t)$ and $Y^4 + t^4(X^2+X+t)^2 Y^2 + t^2 + t^3(X^2+X+t)$) pass live in `Suite 3B` (`md=3, nb=8, global_n=2`).
- **`R20-F3-3` SEALED:** `Suite 3A` lines 1568–1583 explicitly construct the `C3` switch $u_\phi = \phi_1/t^{2k}$ ($M=2$), verify BOTH $t^{4k+1}/D_{2,r}$ and $t^{2k+1}\phi_1/D_{2,r}$ by `rf_eq`, and assert the complete radical-square identity `rad_p_phi + rad_p_x == (W_{X,+} t^{4k+1} Y / D_{2,r})^2` in $t^2 R_\gamma$ for $k = 1, 2$.
- **`R20-F3-4` SEALED:** §3.1.1 line 148 & `Suite 4A` lines 1830–1840 now specialize $C_k^{S_4}$ at the genuinely $k$-independent point $(t = 1, X = 1 + i) \in \mathbb{F}_9^2$ ($A_k(1+i) = 2+i$, unique $\mathbb{F}_9$-root $Y = 2+2i$, irreducible Ferrari $R_3 \in \mathbb{F}_9[Z]$ for ALL $k \ge 1$).
- **Re-Run Gate:** `VERIFY_P1_MACLANE_S4_MV2_PASS s1=13 s2=26 s3=26 s4=26 s5=52 total=143`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`; independent referee verifier `AUDIT_SWARM2_R20_CHECKS_PASS f1=11 f2=14 f3=17 total=42` (`Suite F3 = 17/17`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`).

**FINAL VERDICT: APPROVED FOR `README.md` BANKING** (ZERO surviving catches).
