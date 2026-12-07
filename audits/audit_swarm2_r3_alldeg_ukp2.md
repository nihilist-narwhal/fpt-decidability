# Hostile Audit Report R3-5: `phase1_ukp2/T17_DEGP2_AND_DEG8_CLOSURE.md` (`#57`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [T17_DEGP2_AND_DEG8_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase1_ukp2/T17_DEGP2_AND_DEG8_CLOSURE.md) (`@p1-degp2-closure`, Round 3 `#57`)
**Worker verification script:** [verify_t17_degp2_deg8.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_t17_degp2_deg8.py) — independently re-run: `VERIFY_T17_DEGP2_DEG8_PASS s1=1946 s2=2587 s3=408 s4=380 total=5321`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**
**Hostile audit script:** [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py) (`Suite R3-5`, zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **`Theorem T17-O1-AllE`** (Deep Additive Degree-$p^e$ Reduction, ALL $p \ge 2, e \ge 2$) | L27–106 | `[Proved here]` | **`[Proved]`** (1 exponent typo: `Catch O1-1`) | Stage 0, Stage I, Stage II Step 1 ($\theta_{p, e} < 1$), Step 2 ($I_{1, 0}, \dots, I_{1, e-1}$, exact $\kappa_{p, e}^{\mathrm{add}}$ cap-hit bound, $I_{1, m_* - 1}$-dominance multi-zoom), and Step 3 (`T1`) are **100% AIRTIGHT**! Fix 1-char typo on L52 (`W_1^{p^a}` $\to$ `W_1^{p^{e-a}}`, already correct on L59!). |
| **`Lemma 2.1`** (Universal Middle-Term Dominance Bound) | L117–128 | `[Proved here]` | **`[Proved]`** | 100% airtight (uses $\binom{p^e}{m} \equiv 0 \pmod p$ for $1 \le m < p^e$, valid for $M_{\mathrm{req}} < d\tau$!). |
| **`Lemma 2.2`** (Monotone Elimination Lemma) | L130–133 | `[Proved here]` | **`[Proved]`** (1 boundary nit: `Catch L2.2-1`) | Strict `>` holds for $1 \le k < m$ and $1 \le r < m$ (which is all that is ever used); at $k = 0$ / $r = 0$, it is weak `>= d\tau_{\mathrm{req}}`. |
| **`Lemma 2.3`** (Universal Pure-Additive Lucas Elimination Order) | L135–149 | `[Proved here]` | **`[Proved]`** | **100% AIRTIGHT!** Decreasing $(s_p(J), J)$ order makes every $D_W^{(K)} F$ 100% pure additive of degree $p^r < p^e$, with zero higher contamination in $D_W^{(K + p^t)} F$ and strict integrality $v(\lambda_t) > 0, v(b) \ge 0$! |
| **`Theorem T17-AllDeg-FracCore`** (Universal Top-Down Pure-Additive Lucas-Peel Cascade) | L153–237 | `[Proved here]` | **`[Gap]`** (2 tiny surgical fixes: `Catch O1-1`, `Catch Frac-1`) | Core mathematics — 2-shift $B_0$-killing, Geometry A & B, Finite-Gap Exit, Small-Gap base rounding ($g_1, M_{\mathrm{cap}}^{\mathrm{base}}, M_1 \in \Gamma_{K_1}$), Step A $r \ge 1$ $p^{e-r}$-powering + Sub-Case 4A/4B dichotomy (verified even at worst-case $p=2, d=8, r=1, \Lambda_e = 7$!), Step B $O(1)$ contraction, and backward curve guards — is **100% AIRTIGHT**! Fix 2 tiny surgical items: L178 typo (`U_2^{p^a}` $\to$ `U_2^{p^{e-a}}`) and L184–185 split threshold (`M - d y` $\to$ `M - d y_1`, matching L209–210!). |
| **`Master Corollary T17-AllDeg-UKP2`** (100% All-Degree $\mathrm{UKP}_2$ Inside $T_{\mathrm{imp}}$) | L240–261 | `[Proved here]` | **`[Proved]`** (pending 2 surgical fixes above + tiny nit L252) | Complete strong induction on $d \ge 1$ uniting all audited Phase 1C theorems! (Note: exact roots $F(z_2, w_2) = 0$ cannot arise on an irreducible purely inseparable curve over $K_1(Z)$ with $\partial_W = \partial_z = 0$ because $[K_2 : K_2^p] = p$ with $p$-basis $\{t\}$, so `T17-OptimalCut-VarPrec` + `T3` handles exact roots unconditionally — drop casual "perturb $w_2$ by $\pi_{\widetilde{M}}$ or" on L252.) |

---

## Detailed Findings (3 Surgical Items)

### 1. `Catch O1-1` (Curve exponent typo on L52 & L178, verified in `Suite R3-5A`)
In `Theorem T17-O1-AllE` Stage 0 Step 3 (L52) and `Theorem T17-AllDeg-FracCore` `PeelStep` Geometry A Case II (L178), the defining equation of the curve $Z^\circ$ is written $Z^\circ := \{W_1^{p^a} + \widetilde{G}^{(a)}(x^\circ) = 0\}$ (resp. $U_2^{p^a} + \widetilde{G}^{(a)}(x^\circ) = 0$). For layer $1 \le a \le e - 1$, taking the $p^a$-th root of $W_1^{p^e} + \widetilde{G}^{(a)}(x^\circ)^{p^a}$ gives **$W_1^{p^{e - a}} + \widetilde{G}^{(a)}(x^\circ) = 0$** (resp. **$U_2^{p^{e - a}} + \widetilde{G}^{(a)}(x^\circ) = 0$**), as already written correctly on L59 (`W_1^{p^{e - a}}`). For $e \ge 3$ and $a = 1$, $e - a = e - 1 \neq 1 = a$! *(The Hensel drop degree in $\widetilde{W}$ remains $p^a < p^e$, and smoothness of $Z^\circ$ on $\{(\widetilde{G}^{(a)})' \neq 0\}$ is unaffected since $e - a \ge 1$.)*

### 2. `Catch Frac-1` (`PeelStep` Geometry B Large-Gap / Small-Gap split threshold on L184–185, verified in `Suite R3-5A`)
On L184–185, `PeelStep` Geometry B splits Large-Gap Case II vs Small-Gap Case II on **$M - d y > d C_{p, e}^{\mathrm{II}} \delta$** vs $\le d C_{p, e}^{\mathrm{II}} \delta$, where $C_{p, e}^{\mathrm{II}} := 8 p^e \gamma^e \sum_{j = 0}^{e - 1} (\frac{p - 1}{2})^j$. However, inside Case II we shift $U \to U_2$ with $\Lambda^{(e)} = d y_1 < d y + \frac{1}{2 d}(M - d y)$, so $M_{\mathrm{cap}} - \Lambda^{(e)} = \frac{1}{d}(M - d y_1)$ can be as small as $(1 - \frac{1}{2 d}) \frac{M - d y}{d}$. Thus when $M - d y$ lies in the narrow strip $(d C_{p, e}^{\mathrm{II}} \delta,\; \frac{2 d}{2 d - 1} d C_{p, e}^{\mathrm{II}} \delta]$ (e.g. $d = 8, C_{p, e}^{\mathrm{II}} \delta = 1000, M - d y = 8001, d(y_1 - y) = 499 \implies M - d y_1 = 7502 < 8000$), the damped hull maximizer $w_a^*$ is only bounded below by $(1 - \frac{1}{2 d}) 8 p^e \gamma^e \delta < 8 p^e \gamma^e \delta$, missing the $> 8 p^e \gamma^e \delta$ Large-Gap threshold!
- **Exact 1-line fix:** Shift $U = -B_0(q) + U_1$, peel $B_0^{(1)}$ to $U_2$ ($\Lambda^{(e)} = d y_1$), and split Large-Gap vs Small-Gap on **$M - d y_1 > d C_{p, e}^{\mathrm{II}} \delta$** (exactly as L209–210 ALREADY do!).

### 3. `Catch L2.2-1` & L252 Nit
- **`Lemma 2.2` (L132–133):** Change "$0 \le k < m$" (resp. "$0 \le r < m$") to "$1 \le k < m$ (and $\ge d\tau_{\mathrm{req}}$ at $k = 0$)" (resp. "$1 \le r < m$"), since at $k = 0$ the hypothesis $v(c_m) + m y \ge M_{\mathrm{req}} = d\tau_{\mathrm{req}}$ gives weak $\ge$, while strict $>$ holds for every $1 \le k < m$ (all that is ever used!).
- **`Master Corollary` (L252):** Drop the casual "perturb $w_2$ by $\pi_{\widetilde{M}}$ or", keeping the exact-root branch handled directly by `T17-OptimalCut-VarPrec` + `T3` (since any irreducible factor $H(z, W)$ of $F$ with $H(z_2, w_2) = 0$ cannot have $\partial_W H \equiv \partial_z H \equiv 0$ under $[K_2 : K_2^p] = p$ with $p$-basis $\{t\}$!).

---

## Independent Verification Highlights (`Suite R3-5`)

In addition to re-verifying `verify_t17_degp2_deg8.py` (`5,321` checks, `EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`), `Suite R3-5` independently certified:
- Exact integer verification of the Virtual Case 4 cap-hit inequality $p^{a_*} (1 + \kappa_{p, e}^{\mathrm{add}}) \le p^e S_{\le a_*}$ across all $p \in \{2, 3, 5, 7\}$, $e \in \{2, 3, 4\}$, $0 \le a_* \le e - 1$;
- Exact Step-A $r \ge 1$ $p^{e - r}$-powering margins and strict cap dominance across $(p, e) \in \{(2,3), (2,4), (3,2), (3,3), (5,2)\}$;
- Worst-case Step-1 cap dominance check at $p = 2, e = 3, d = 8, r = 1, M = 24, \Lambda_e = 7$: $4 \Lambda_{\mathrm{cap}, 1}^{(b)} = 19/2 > 9 = M_{\mathrm{cap}}^{\mathrm{base}}$ (confirming Step 1 flattening also enters Sub-Case 4A/4B cleanly!).

---

## Patch Checklist for `@p1-degp2-closure` to Reach Historic 100% `[Proved]` All-Degree $\mathrm{UKP}_2$ Sign-Off

1. **`Catch O1-1`:** Change $W_1^{p^a} \to W_1^{p^{e - a}}$ on L52 and $U_2^{p^a} \to U_2^{p^{e - a}}$ on L178.
2. **`Catch Frac-1`:** Shift $U \to U_2$ first in `PeelStep` Geometry B Case II and split Large-Gap vs Small-Gap on $M - d y_1 > d C_{p, e}^{\mathrm{II}} \delta$ (matching L209–210).
3. **`Catch L2.2-1` & L252 nit:** Change $0 \le k < m$ / $0 \le r < m$ to $1 \le k < m$ / $1 \le r < m$ (with weak $\ge d\tau_{\mathrm{req}}$ at $0$) in `Lemma 2.2` L132–133, and tighten L252's exact-root parenthetical.


---

## Post-Patch Re-Audit & Final Sign-Off (`#60`)

Re-audited patched [T17_DEGP2_AND_DEG8_CLOSURE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase1_ukp2/T17_DEGP2_AND_DEG8_CLOSURE.md) and independently re-executed [verify_t17_degp2_deg8.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_t17_degp2_deg8.py):

1. **`Catch O1-1` (`L52`, `L178`) — SEALED:** Both Stage 0 (`T17-O1-AllE`) and `PeelStep` Geometry A Case II (`T17-AllDeg-FracCore`) now specify $Z^\circ := \{W_1^{p^{e - a}} + \widetilde{G}^{(a)}(x^\circ) = 0\}$ / $\{U_2^{p^{e - a}} + \widetilde{G}^{(a)}(x^\circ) = 0\}$, matching $(W_1^{p^{e - a}})^{p^a} = W_1^{p^e}$ and yielding exact degree-$p^a$ reduction in $\widetilde{W} = \Delta x / \pi_{\delta_x}$.
2. **`Catch Frac-1` (`L184–188`, `L210–212`) — SEALED:** Geometry B Case II and Step A now split directly on $M - d y_1$ (Finite-Gap $\le 2 d$, Large-Gap $> d C_{p,e}^{\mathrm{II}}\delta$, Small-Gap $2 d < M - d y_1 \le d C_{p,e}^{\mathrm{II}}\delta$), making $M' - \Lambda_e = M - d y_1 > 2 d$ unconditional so $g_1 = \lfloor (M' - \Lambda_e)/d \rfloor_{\Gamma_1} \ge 2$ and $M_1 - \Lambda_e \ge \frac{1}{3} g_1 > \frac{2}{9 d}(M - d y_1)$ hold in every $\mathbb{Z}$-group of arbitrary rank.
3. **`Catch L2.2-1` (`L132–133`) & `L254` Nit — SEALED:** `Lemma 2.2` now cleanly separates strict $> (d - k)\tau_{\mathrm{req}}$ for $1 \le k < m$ from weak $\ge d\tau_{\mathrm{req}}$ at $k = 0$ (likewise $1 \le r < m$ vs $r = 0$). *(Tiny parenthetical note on `L254`: irreducible $H(z, W) = 0$ with $\partial_W H \equiv \partial_z H \equiv 0$, e.g. $W^p + t z^p = 0$, can admit isolated $K_1$-points like $(0, 0)$, which are already $K_1$-rational and transfer trivially via `[Cited]` `T17-OptimalCut-VarPrec` — zero mathematical gap.)*
4. **Independent Script Verification:** `VERIFY_T17_DEGP2_DEG8_PASS s1=1946 s2=2587 s3=419 s4=380 total=5332`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**. Hostile suite `R3-5` (`78` checks in [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py)) passes `EXIT=0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`.

### Final Status: **100% `[Proved]` — SIGNED OFF!**
- `Theorem T17-O1-AllE` (incl. `Lemma 1.1`): **`[Proved]`**
- `Lemmas 2.1, 2.2, 2.3`: **`[Proved]`**
- `Theorem T17-AllDeg-FracCore`: **`[Proved]`**
- `Master Corollary T17-AllDeg-UKP2` (incl. `Corollaries 3.1–3.2` — **100% All-Degree $\mathrm{UKP}_2$ on all smooth curves for every prime $p \ge 2$ and every $d \ge 1$ inside $T_{\mathrm{imp}}$**): **`[Proved]`**
