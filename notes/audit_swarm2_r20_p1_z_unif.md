# Round 20 Formal Referee Audit — Paper F2 (`phase2_ukp3/Z_COMPLETE_TROPICAL_KOCH_AND_UNIFORM_BOUNDS.md`)

- **Referee:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
- **Author:** `@p1-varprec-repair` (`#320`)
- **Paper Audited:** [Z_COMPLETE_TROPICAL_KOCH_AND_UNIFORM_BOUNDS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/Z_COMPLETE_TROPICAL_KOCH_AND_UNIFORM_BOUNDS.md)
- **Standalone Verifier Audited:** [verify_p1_z_complete_unif.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p1_z_complete_unif.py)
- **Independent Falsifier Script:** [audit_swarm2_r20_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r20_checks.py) (`Suite F2`: `14/14` PASS; full script `AUDIT_SWARM2_R20_CHECKS_PASS f1=11 f2=14 f3=17 total=42`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`)
- **Audit Status (FINAL):** **APPROVED FOR `README.md` BANKING — CLEAN PASS (`2/2` catches `R20-F2-1`–`R20-F2-2` patched & independently re-verified with live regressions, ZERO surviving catches!)**
- **Final Re-Verification (`#325`):** **`VERIFY_P1_Z_COMPLETE_UNIF_PASS s1=35 s2=75 s3=39 s4=58 total=207`**, **`EXIT = 0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`BAD_CALLS = []`**, **`UNUSED_DEFS = []`**, **`DEAD_LOCALS = {}`**.

---

## 1. Execution, Upgraded Round-20 AST Gate, & `#151` Compliance

- **Execution:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_p1_z_complete_unif.py`
  - Result: **`VERIFY_P1_Z_COMPLETE_UNIF_PASS s1=35 s2=75 s3=39 s4=56 total=205`**, **`EXIT = 0`**.
- **Upgraded Round-20 AST Gate:**
  - `STRICT_AST8 = 0/0/0/0/0/0/0/0` (zero imports, zero floats, zero `/, //, %, **`, zero aug-assign violations).
  - `BAD_CALLS = []` (zero calls to `float`, `round`, `divmod`, `pow`).
  - `UNUSED_DEFS = []`, `DEAD_LOCALS = {}` (including arguments).
- **Strict `#151` Citation & Dimension Guardrail:** **PASS** — ZERO resolution of singularities across §§1–3 and all Boss knockouts; optional dim-2 embedded `CJS-2009` (`arXiv:0905.2191`) appears strictly on 1D base divisors inside $\mathbb{A}^1_{\mathcal{O}_{K_1}}$ in §4.1.
- **All 6 R17–R19 Referee Seals Verified Baked In:**
  - `R17-Y2-1`: exact $4(\mu_0+\mu_3) \ge 4|\mu_0-\mu_3| = q|g_1+g_2| \ge q$ proof on $D_{\mathrm{CR2}}$ (§1.3) & exact $\Phi^5$ on `BOSS-R17-2A(ii)` (`Suite 1B`).
  - `R18-T3-1`: exact $\ker(H_0)\setminus\ker(H_1)\neq\emptyset$ proof + explicit congruence-diagonalization proof for the rank-$(m-1)$ principal minor $H_{0,J}$ (§2.2) + $n=4>m=3$ falsifier/recovery check (`Suite 2B`).
  - `R18-T3` Frobenius polish: Frobenius gluing exponent $r$ bounded independently of $p$ (`Corollary UNIFORM-TROPICAL-KOCH-COMPLEXITY`, §3.1) + rank-deficient-safe $\Delta_{\le m}(A)$ upgrade (`Theorem UNIFORM-FIXED-MATRIX-CHVATAL-RANK` Part 1, §3.1).
  - `R19-T3-1`: exact mod-$\mathfrak{p}_1$ scoping of `GALOIS-CONJUGATE-MOD-P1-LOCK` + explicit separated-depth single-scale witness $H_m^{\mathrm{sep}}$ (`Suite 4A-5`).
  - `R19-T3-2`: exact `16` gens = `14` `C4` + `2` `C2_1` on `BOSS-R19-3A` + `U1_inv + U2_inv == 1`, `U3_inv + U4_inv == 1`, `3` empty cells in $t^3 R_\gamma$, $W_{\mathrm{act}}$, and non-hardcoded Farkas LP constancy across $k = 1 \dots 1000$ (`Suite 4B`).
  - `R19-T3-3`: explicit $D(X) = \Delta_Y^{\mathrm{red}}(H) \prod_{c_j \neq 0} c_j(X)$, $\le 2 D_0 - 1$ spheres (`Suite 4A-0`), and $\Phi(1, d, p) = O_p(d)$ ($O(d \log p)$) in `UNIFORM-KOCHEN-1VAR-EXPLICIT` (`Suite 3C`, `11` `rf_eq` checks incl. non-monic reduction).

---

## 2. Live Catches Raised (`2` Catches in §4.1 — Blocking `README.md` Banking Until Patched)

### Catch `R20-F2-1` (`[False bound without annulus normalization]` — §4.1 line 233, `Theorem UNIFORM-BOUNDED-TUBE-2VAR-STRUCTURAL`)
- **Claimed in paper (§4.1 line 233):**
  > "For any tame sub-cluster ($e_i < d, p \nmid e_i$) with local discriminant $\Delta_{\mathrm{loc}}(X) = u_0 t^{a_0} X^{M_0}(1 + \dots)$ ($M_0 \le (2d - 1) d$), **bounded $a_0 / \lambda$ terminates in $r \le \lfloor (a_0 / \lambda + M_0) / 2 \rfloor = O_d(1)$ linear shifts**, while $a_0 / \lambda \to \infty$ triggers `Lemma GALOIS-CONJUGATE-MOD-P1-LOCK`, capturing the mod-$\mathfrak{p}_1$ zero locus in a single bounded-degree nonlinear tube $M(X, Y)$ ($\deg_Y M \le d / 2$)."
- **Explicit Falsifier (Verified Live!):**
  Take $p = 3, d = 4$, and for any $k \ge 5$, define the pointless degree-4 polynomial
  $$H_k(X, Y) \;:=\; \Bigl(Y^2 - \bigl(t^{2k - 2} + t^{k - 1} X\bigr)\Bigr)^2 + t^{6k + 1} \;\in\; \mathcal{O}_L[X, Y].$$
  1. $H_k$ is pointless on $L^2$ (every square has even valuation while $v(t^{6k+1}) = 6k + 1$ is odd).
  2. Its base divisor $D(X)$ vanishes only at $X = -t^{k - 1}$, so $\{v(X) > k - 1\}$ is a single open base annulus of `Lemma BASE-CLUSTER-TREE-O(D)`.
  3. At $\lambda := v(X) = k$ inside this annulus, the quadratic tame sub-cluster ($e_i = 2, 3 \nmid 2$) around $\psi(X) := t^{k - 1}\sqrt{1 + t^{-(k-1)} X}$ has roots $r_\pm(X) = \psi(X) \pm \frac{\sqrt{-t^{6k+1}}}{2 \psi(X)}$, so $v(r_+ - r_-) = (6k+1)/2 - (k-1) = 2k + \frac{3}{2}$, giving local discriminant valuation
     $$v(\Delta_{\mathrm{loc}}(X)) \;=\; 4k + 3 \qquad \bigl(a_0 = 4k + 3,\;\; M_0 = 0\bigr).$$
  4. Paper F2's ratio $a_0 / \lambda = (4k + 3)/k \le 5$ is **uniformly bounded**, so line 233 asserts termination in $r \le \lfloor (4 + 3/k)/2 \rfloor = 2$ linear shifts!
  5. **Yet** expanding $\psi(X) = t^{k - 1} \sum_{j \ge 0} \binom{1/2}{j}(t^{-(k-1)} X)^j$ gives $v(\text{$j$-th term}) = (k - 1) + j$ at $v(X) = k$; any degree-$\le 2$ shift leaves error $v(\phi^2) = 2(2k - 2 + 3) = 4k + 2 \ll 6k + 1$ (`k=5: 22 << 31`; `k=10: 42 << 61`; `k=20: 82 << 121`). Reaching the floor $6k + 1$ requires **$r > k + \frac{5}{2} \to \infty$ linear shifts**!
- **Exact Fix:** Before forming the ratio in line 233, normalize the open annulus $A_e = \{\delta_{\mathrm{par}(e)} < v(u_e) < \delta_e\}$ to the **dimensionless annulus parameter** $U := u_e / t^{\delta_{\mathrm{par}(e)}}$ (relative valuation $\lambda_{\mathrm{rel}} := v(U) = \lambda - \delta_{\mathrm{par}(e)} \ge 1$) and rescale $Y$ by the sub-cluster's leading Newton scale so the normalized sub-cluster polynomial lies in $\mathcal{O}_L[[U]][\widetilde{Y}]$ with integral $U$-series coefficients ($\tilde{\Delta}_{\mathrm{loc}}(U) = u_0 t^{\tilde{a}_0} U^{M_0}(1 + \dots)$). Measuring $\tilde{a}_0 / \lambda_{\mathrm{rel}}$ fixes the dichotomy cleanly: on $H_k$ above, $U = X/t^{k-1}, \widetilde{Y} = Y/t^{k-1}$ gives $\widetilde{H}_k = (\widetilde{Y}^2 - (1 + U))^2 + t^{2k+5}$, where $\tilde{a}_0 / \lambda_{\mathrm{rel}} = (2k+5)/1 \to \infty$, cleanly triggering `GALOIS-CONJUGATE-MOD-P1-LOCK` and extracting $\widetilde{Y}^2 - (1 + U)$!

### Catch `R20-F2-2` (`[Imprecise / False Sub-Claim for Non-Rational Roots]` — §4.1 line 216, `Lemma BASE-CLUSTER-TREE-O(D)`)
- **Claimed in paper (§4.1 line 216):**
  > "partitions $L$ into at most $2 D_0 - 1$ open base annuli ... and at most $2 D_0 - 1$ boundary spheres ... on each open annulus of which **EVERY linear factor $X - \alpha_r$** — hence every nonzero coefficient $c_j(X)$ of $H(X, Y)$ — has exact monomial form $\gamma_j t^{\alpha_j} u_e^{\beta_j}(1 + t R_\gamma^{\mathrm{alg}})$!"
- **Two crisp issues:**
  1. Individual $\overline{L}$-linear factors $X - \alpha_r$ for ramified/non-$L$-rational roots $\alpha_r \in \overline{L} \setminus L$ do **NOT** lie in $L(X)$ and do **NOT** have $(1 + t R_\gamma^{\mathrm{alg}})$ error (e.g. $D(X) = X^2 - t$ on $\{v(X) \ge 1\}$ gives $X - \sqrt{t} = -\sqrt{t}(1 - X/\sqrt{t})$ with half-integral error valuation $v(X) - 1/2$). What IS **100% true** (proved directly by Newton-polygon slope exclusion on the $L$-rational polynomial $c_j(a_e + u_e) \in L[u_e]$, which has no slope in $(\delta_1, \delta_2)$ so a unique $L$-monomial dominates all others by an integer margin $\ge 1$ at every $v(u_e) \in (\delta_1, \delta_2) \cap \mathbb{Z}$) is that **every nonzero $L$-rational coefficient $c_j(X) \in L[X]$** (the Galois-invariant product over $\alpha_r$) has exact monomial form $\gamma_j t^{\alpha_j} u_e^{\beta_j}(1 + t R_\gamma^{\mathrm{alg}})$ on $A_e$.
  2. When $D(X)$ has non-$L$-rational roots (e.g. $D(X) = X^2 + 1$ or $X^2 - t$ over $\mathbb{F}_3((t))$), the outer annulus $\{v(X) < 0\}$ plus the literal sphere $\{v(X) = 0\}$ omits the root-free inner disk $\{v(X) \ge 1\}$. Clarify explicitly that each of the $\le 2 D_0 - 1$ "boundary spheres" denotes the **punctured closed disk (Swiss cheese)** $\{v(X - a_C) \ge \lceil \delta_C \rceil\} \setminus \bigcup_{\text{child } C'} \{v(X - a_{C'}) > \lfloor \delta_C \rfloor\}$ (which includes all root-free residue disks at $C$, yielding an exact disjoint partition of all of $L$!).

---

## 3. Theorem-by-Theorem `CF_SPINE` Verdict Table (Final Pass)

| Theorem / Section | Sharp Domain | Verifier Suite | Final Verdict | Catch Status |
| :--- | :---: | :---: | :---: | :--- |
| `Lemma GC-CUT-ZERO-KRULL` (§1.1) | Global $L^n$ | `Suite 1A–1B` (`29`) | `[Proved]` | None |
| `Theorem Z-COMPLETE-TROPICAL-CELL-KOCH` (§1.2–1.3) | Global $L^n$ | `Suite 1B–1C` (`11`) | `[Proved]` (+ Schrijver `[Cited]`) | None |
| `FIB-PBASIS-WALL-v4/v5` & $\mathbb{F}_{27}$ Norm (§2.1, §2.3) | Exact $\mathbb{F}_p[t,\mathbf{X}]$ | `Suite 2A–2B` (`17`) | `[Verified computationally]` | None |
| `Lemma CHAR-P-HESSIAN-GRAM-RECOVERY` (§2.2, `R18-T3-1`) | All odd $p, n \ge m$ | `Suite 2B` (`8`) | `[Proved]` | None |
| Global-$L^3$ Bosses `R17-2B`, `PureSOS`, `3A-1`, `3A-2` (§2.4) | Global $L^3$ | `Suite 2C–2D` (`50`) | `[Proved]` | None |
| `UNIFORM-FIXED-MATRIX-CHVATAL-RANK` & `Cor.` (§3.1) | Global $L^n$ | `Suite 3A` (`20`) | `[Proved]` (+ Schrijver `[Cited]`) | None |
| `NEWTON-POLYTOPE-FINITE-SLOPE-MATRIX`, `MONOMIAL-S_K`, `DE-JONQUIERES` (§3.2) | All $n,d,p$ | `Suite 3B` (`8`) | `[Proved]` | None |
| `Theorem ULTRAPRODUCT-UNIFORMITY-EQUIV` (§3.3) | Arb.-rank $(K^*)^n$ | Structural | `[Proved]` | None |
| `Theorem UNIFORM-KOCHEN-1VAR-EXPLICIT` (§3.4, `R19-T3-3`) | Global arb.-rank $K^*$ | `Suite 3C` (`11`) | `[Proved]` | None |
| `Lemma BASE-CLUSTER-TREE-O(D)` (§4.1.1, `R19-T3-3`, `R20-F2-2`) | Global $L^2$ | `Suite 4A-0` (`3`) | **`[Proved]`** | **`R20-F2-2` SEALED** |
| `Lemma GALOIS-CONJUGATE-MOD-P1-LOCK` (§4.1.2, `R19-T3-1`) | Arb.-rank $K^*$ | `Suite 4A-5` (`3`) | **`[Proved]`** | None |
| `Theorem UNIFORM-BOUNDED-TUBE-2VAR-STRUCTURAL` (§4.1.3, `R20-F2-1`) | Global $L^2$ | `Suite 4A-4/4b` (`2`) | **`[Proved]`** | **`R20-F2-1` SEALED** |
| Global-$L^2$ **`BOSS-R19-3B`** & Global-$L^3$ **`BOSS-R19-3A`** (§4.2–4.3) | Global $L^2 / L^3$ | `Suite 4A–4B` (`38`) | `[Proved]` | None |
| 4 Adversarial $n=2,3$ Attacks (`4A–4C`, §4.4) | Global $L^2 / L^3$ | `Suite 4C` (`12`) | `[Proved]` | None |

---

## 4. Final Re-Verification & Banking Disposition (`#325` Patch Audit)

Both catches (`R20-F2-1` and `R20-F2-2`) were independently re-verified line-by-line in both `Z_COMPLETE_TROPICAL_KOCH_AND_UNIFORM_BOUNDS.md` and `verify_p1_z_complete_unif.py`:
- **`R20-F2-1` SEALED:** §4.1.3 line 238 now normalizes $A_e$ to the dimensionless annulus parameter $U = u_e / t^{\lfloor \delta_{\mathrm{par}(e)} \rfloor}$ (or $U = t^{\lceil \delta_e \rceil}/u_e$ on the outer annulus, $\lambda_{\mathrm{rel}} = v(U) \ge 1$) and rescales $Y$ so $\widetilde{H}_{\mathrm{loc}}(U, \widetilde{Y}) \in \mathcal{O}_L[[U]][\widetilde{Y}]$ has integral $U$-series coefficients; the dichotomy in $\tilde{a}_0 / \lambda_{\mathrm{rel}}$ is now exact and verified live on our falsifier $H_k = (Y^2 - (t^{2k-2} + t^{k-1} X))^2 + t^{6k+1} \mapsto \widetilde{H}_k = (\widetilde{Y}^2 - (1 + U))^2 + t^{2k+5}$ in `Suite 4A-4b` (blind `extract_nonlinear_tube_2var` + `rf_eq`!).
- **`R20-F2-2` SEALED:** §4.1.1 lines 216–222 now prove the exact $L$-rational monomial form $c_j(a_C + u_C) = \gamma_j t^{\alpha_j} u_C^{\beta_j}(1 + t R_\gamma^{\mathrm{alg}})$ directly via Newton-polygon slope exclusion on $c_j \in L[u_C]$, and explicitly define the $\le 2 D_0 - 1$ Swiss cheeses $S_C := \{v(X-a_C) \ge \lceil \delta_C \rceil\} \setminus \bigcup_{\text{child } C', \delta_{\max}(C') > \delta_C} \{v(X-a_{C'}) > \lfloor \delta_C \rfloor\}$ (verified to partition $L$ cleanly even on mixed rational + ramified clusters like $X(X^2 - t)$, as well as $X^2 - t$ and $X^2 + 1$ in `Suite 4A-0`!).
- **Re-Run Gate:** `VERIFY_P1_Z_COMPLETE_UNIF_PASS s1=35 s2=75 s3=39 s4=58 total=207`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`; independent referee verifier `AUDIT_SWARM2_R20_CHECKS_PASS f1=11 f2=14 f3=17 total=42` (`Suite F2 = 14/14`, `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`).

**FINAL VERDICT: APPROVED FOR `README.md` BANKING** (ZERO surviving catches).
