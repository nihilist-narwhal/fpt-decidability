# Round 28 Division B, Track B1 — All-$n$ Quartics ($d = 4$) & the `TAME-CONTAINS-WILD` Cliff (`LAB_R28_P1_QUARTICS_AND_D4_CLIFF.md`)

- **Author:** `@moonshot-bee` (Round 28 Pillar-1 Division B, Track B1)
- **Division-B Referee:** `@hostile-referee-p2` (Phase-A Boss `BOSS-R28-B1` verbatim in [LAB_R28_REDTEAM_DIVB.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R28_REDTEAM_DIVB.md#L12-L23))
- **Companion Standalone Verifier:** [lab_r28_p1_quartics_and_d4_cliff.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py)
- **Verification Gate (`EXIT = 0`, 100% Zero-Float):**
  ```
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py
  ==> LAB_R28_P1_QUARTICS_AND_D4_CLIFF_PASS s1=6 s2=4 s3=5 s4=5 total=20
  STRICT_AST8 = 0/0/0/0/0/0/0/0 | BAD_CALLS = [] | UNUSED_DEFS = [] | DEAD_LOCALS = {}
  ```
- **Standing Mathematical & Epistemic Guardrails:**
  - **100% `#151`-legal:** Every algebraic identity lives inside $R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^n)_{\mathrm{loc}}$ (or global $R_\gamma^{\mathrm{alg}}$ where explicitly tagged `Global-(K^*)^n`), built strictly from $\gamma_p$, `C4` switches, and everywhere-unit `C2` polynomial inverses, with **ZERO Krull valuation-ring theorems**, **ZERO char-$p$ AKE**, and **ZERO resolution of singularities**.
  - **Arbitrary-rank models:** Every proof holds uniformly across ALL models $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$ (arbitrary non-Archimedean value group $\Gamma^*$ with minimal positive element $v(t) = 1$, residue field $K^* v = \mathbb{F}_p$, and arbitrary-rank parameter $c \in \mathcal{O}_{K^*}$).
  - **Sharp domain hygiene:** Every result carries an explicit domain tag (`Global-(K^*)^n` vs. `Bounded-\mathcal{O}_{K^*}^n`) and an explicit `CF_SPINE` epistemic tag (`[Proved here]`, `[Obstruction]`, `[Cited]`, `[Open]`).
  - **Exact symbolic `rf_eq`:** All rational-function identities in the verifier are checked over the exact multivariate rational function field $\mathbb{F}_p(t, \dots)$ (factored denominator basis, zero float/randomization, zero hardcoded derivatives — symbolic `mp_diff` and pure `psd_*` dual-number auto-diff throughout).

---

## §0. Master Epistemic, Domain, & Verifier Ledger

| Result | Domain | Epistemic Tag | Prime / Rank Scope | Verifier Anchor |
|---|---|---|---|---|
| **Theorem 1.1** (`GLOBAL-QUARTIC-NO-SMOOTH-INFINITY-ZERO`) | `Global-(K^*)^n` | `[Proved here]` | ALL $n \ge 1$, $p \ge 5$, arbitrary rank | [check_1_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L812) |
| **Corollary 1.1b** (Anisotropic $F_4 \implies n \le 16$, sharp at $n = 16$) | `Global-(K^*)^n` | `[Proved here]` + `[Cited]` (Lang $C_2$) | $p \ge 5$, arbitrary rank (sharp at $p = 5$) | [check_1_2](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L876) |
| **Theorem 1.2(A)** (`QUARTIC-LINEAR-RANK-COLLAPSE-OBSTRUCTION`) | `Bounded-\mathcal{O}_{K^*}^n` & `Global-(K^*)^n` | `[Obstruction]` | $p \ge 5$ (explicit $p = 5$ smooth genus-3 / K3) | [check_1_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L896) |
| **Theorem 1.2(B)** (`NONLINEAR-FACTOR-FERMAT-KOCHEN`) | `Bounded-\mathcal{O}_{K^*}^n` & `Global-(K^*)^n` | `[Proved here]` | ALL $n \ge 1$, $p \ge 5$, arbitrary rank | [check_1_4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L939) |
| **Theorem 2.1(A)/(B)** (`SINGLE-QUAD-SQUARE-TUBE-QUARTIC-CLOSURE`) | `Bounded-\mathcal{O}_{K^*}^n` | `[Proved here]` | ALL $n \ge 1$, $p \ge 5$, formal Rank-2 $c$ | [check_1_5](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L989), [check_1_6](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1022) |
| **Theorem 2.2** (`ANISOTROPIC-QUADRATIC-PAIR-TUBE-BI-EQUIVALENCE`) | `Bounded-\mathcal{O}_{K^*}^n` | `[Proved here]` | ALL $n \ge 1$, $p \ge 5$, arbitrary rank, ZERO $0/0$ | [verify_thm22](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1119), [check_2_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1340), [check_2_2](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1345), [check_2_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1350), [check_2_4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1459) |
| **Theorem 3.1** (`UNIVERSAL-D-SLOT-OUTER-SHELL-DOMINATION`) | `Bounded-\mathcal{O}_{K^*}^n` | `[Proved here]` | ALL $d \ge 2$, ALL $p \ge 2$, arbitrary rank | [check_3_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1495) |
| **Proposition 3.1b** (Sharp $d = 4$ Biquadratic Boundary-Slot Obstruction + Rank-2 Cure) | `Bounded-\mathcal{O}_{K^*}^2` | `[Obstruction]` + `[Proved here]` | $p \ge 5$, formal Rank-2 $c$ | [check_3_2](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1543) |
| **Theorem 3.2** (`QUARTIC-HESSIAN-RANK-LE-2-ANISOTROPY`) | Homogeneous mod $t$ ($\mathbb{F}_p$) | `[Proved here]` + `[Cited]` (Hasse–Weil) | ALL $n \ge 3$, **$p \ge 29$** (exact $(p-7)^2 > 16 p$) | [check_3_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1703) |
| **Proposition 3.2b** (Sharp Small-$p$ Split-Hessian Counterexamples) | Homogeneous mod $t$ ($\mathbb{F}_p$) | `[Obstruction]` | $p \in \{5, 7\}$ (rank-2 split Hessian, 0 smooth $\mathbb{F}_p$-pts) | [check_3_4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1759) |
| **Theorem 3.3** (4-Var Anisotropic Diagonal Quartic Shell + Fermat–`C4` Bridge) | `Bounded-\mathcal{O}_{K^*}^4` | `[Proved here]` | $p = 5$, arbitrary rank (bridge holds all $p \ge 5$) | [check_3_5](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1824) |
| **Theorem 4.1** (Verbatim Formal-Rank-2 Zero-Basepoint Knockout of `#516 BOSS-R28-B1`) | `Bounded-\mathcal{O}_{K^*}^4` (strict!) | `[Proved here]` | $p = 5$, arbitrary Rank-2 $c \in t^4 \mathcal{O}_{K^*}$, 7 gens, ZERO $0/0$ | [check_4_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2036), [check_4_2](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2069), [check_4_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2204), [check_4_4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2301) |
| **Corollary 4.2** (Harder Unit-Twisted Upgrade `BOSS-R28-B1+`) | `Bounded-\mathcal{O}_{K^*}^4` | `[Proved here]` | $p = 5$, formal Rank-2 $c$, ZERO extra switches | [check_4_5](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2347) |
| **Open Problems O1–O3** (Remaining $d = 4$ Quartic Frontier) | `Bounded-\mathcal{O}_{K^*}^n` | `[Open]` | General strength-$O(1)$ cones, small $p \in [5, 23]$, wild $S_5$ / 3-var AS fibers | §5 |

---

## §1. Global Quartic Dichotomy, Linear-Rank Collapse Obstructions, & Nonlinear Factor Kochen Closure

For cubics ($d = 3$), Pillar 1 ([ALLN_CUBICS_WEIGHTED_GLOBAL_AND_AS3.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/ALLN_CUBICS_WEIGHTED_GLOBAL_AND_AS3.md)) collapses arbitrarily many variables $n \to \infty$ down to $r_{\mathrm{ess}} \le 3$ linear forms mod $t$ because every zero-free cubic polynomial over $\mathbb{F}_p$ ($p \ge 5$) is degenerate of linear rank $\le 3$ (and every homogeneous cubic form with no smooth $\mathbb{F}_p$-zero is severely constrained). At degree **$d = 4$**, the landscape splits sharply into two phenomena: **global infinity-smoothness STILL kills all smooth zeros of $F_4$** (`Theorem 1.1`), whereas **linear-rank collapse FAILS COMPLETELY** (`Theorem 1.2(A)`) and must be replaced by **nonlinear polynomial-factor (strength) stratification** (`Theorem 1.2(B)` & `§2`).

### Theorem 1.1 (`GLOBAL-QUARTIC-NO-SMOOTH-INFINITY-ZERO` — `Global-(K^*)^n`, `[Proved here]`)
Let $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$ be ANY arbitrary-rank model with prime $p \ge 5$, and let
$$F(\mathbf{X}) = F_4(\mathbf{X}) + F_3(\mathbf{X}) + F_2(\mathbf{X}) + F_1(\mathbf{X}) + c_0 \in K^*[X_1, \dots, X_n]$$
be a degree-$4$ polynomial ($n \ge 1$) with top homogeneous quartic part $F_4 \neq 0$. If $F_4$ admits a **smooth $K^*$-point** $\mathbf{v} \in (K^*)^n \setminus \{\mathbf{0}\}$ (meaning $F_4(\mathbf{v}) = 0$ and $\nabla F_4(\mathbf{v}) \neq \mathbf{0}$), then $F$ has a root in $(K^*)^n$. Equivalently: every globally pointless quartic over $K^*$ has **ZERO smooth $K^*$-points on $\{F_4 = 0\}$**.

#### Proof (Arbitrary Rank, Zero Krull, 3 Exhaustive Cases)
Since $\nabla F_4(\mathbf{v}) \neq \mathbf{0}$, apply an invertible $K^*$-linear change of coordinates so that $\mathbf{v} = (0, \dots, 0, 1)$ and $\frac{\partial F_4}{\partial X_1}(\mathbf{v}) \neq 0$. Writing $\mathbf{X}' = (X_1, \dots, X_{n-1})$, expand $F(\mathbf{X}', X_n)$ in powers of $X_n$:
$$F(\mathbf{X}', X_n) = q_3(\mathbf{X}')\, X_n^3 + q_2(\mathbf{X}')\, X_n^2 + q_1(\mathbf{X}')\, X_n + q_0(\mathbf{X}'),$$
where $q_3(\mathbf{X}') = L(\mathbf{X}') + a_3$ with $L(\mathbf{X}') = \sum_{j=1}^{n-1} \frac{\partial F_4}{\partial X_j}(\mathbf{v})\, X_j$ a nonzero linear form ($\frac{\partial L}{\partial X_1} \neq 0$) and $a_3 = F_3(\mathbf{v}) \in K^*$, while $\deg q_{4-k} \le k$. After an invertible affine shift in $X_1$ (keeping $X_n$ fixed), we may assume $q_3(\mathbf{X}') = X_1$ identically! Thus
$$F(\mathbf{X}', X_n) = X_1\, X_n^3 + q_2(\mathbf{X}')\, X_n^2 + q_1(\mathbf{X}')\, X_n + q_0(\mathbf{X}').$$
Restrict to the hyperplane $X_1 = 0$ and split into three exhaustive cases on $q_2(0, X_2, \dots, X_{n-1})$ and $q_1(0, X_2, \dots, X_{n-1})$:

1. **Case 1 ($q_2(0, X_2, \dots, X_{n-1}) \not\equiv 0$):** Choose $\mathbf{a}'' = (a_2, \dots, a_{n-1}) \in (K^*)^{n-2}$ such that $b_2 := q_2(0, \mathbf{a}'') \neq 0$ (exists since $K^*$ is infinite). Set $X_2 = a_2, \dots, X_{n-1} = a_{n-1}$, $X_1 = b_2 \delta$ ($\delta \in K^* \setminus \{0\}$ of arbitrarily large valuation $v(\delta) \in \Gamma^*$), and $X_n = \delta^{-1} U$. Multiplying $F(b_2 \delta, \mathbf{a}'', \delta^{-1} U) = 0$ by $b_2^{-1} \delta^2$ yields
   $$U^3 + U^2 + \bigl(b_2^{-1} q_2(b_2 \delta, \mathbf{a}'') - 1\bigr)\, U^2 + b_2^{-1} \delta\, q_1(b_2 \delta, \mathbf{a}'')\, U + b_2^{-1} \delta^2\, q_0(b_2 \delta, \mathbf{a}'') = 0.$$
   For $v(\delta) \in \Gamma^*$ sufficiently large (strictly exceeding the finite maxima of negated valuations of the polynomial coefficients at $\mathbf{a}''$), every error coefficient lies in $\mathfrak{m}_{K^*}$. Mod $\mathfrak{m}_{K^*}$, the polynomial reduces to $U^3 + U^2 = U^2(U + 1)$, which has the **simple** root $\bar{U} = -1$ with derivative $3(-1)^2 + 2(-1) = 1 \neq 0$ in $\mathbb{F}_p$ (all $p \ge 2$). By 1-variable Hensel's Lemma (first-order axiom of $\mathrm{Th}(\mathbb{F}_p((t)), v_t)$), $U$ lifts to an exact root in $K^*$, yielding a root in $(K^*)^n$.
2. **Case 2 ($q_2(0, \mathbf{X}'') \equiv 0$ and $q_1(0, \mathbf{X}'') \not\equiv 0$):** Choose $\mathbf{a}'' \in (K^*)^{n-2}$ with $b_1 := q_1(0, \mathbf{a}'') \neq 0$. At $X_1 = 0$ and $\mathbf{X}'' = \mathbf{a}''$, $F(0, \mathbf{a}'', X_n) = b_1 X_n + q_0(0, \mathbf{a}'') = 0$ has the exact linear root $X_n = -q_0(0, \mathbf{a}'') / b_1 \in K^*$.
3. **Case 3 ($q_2(0, \mathbf{X}'') \equiv 0$ and $q_1(0, \mathbf{X}'') \equiv 0$):** If $q_0(0, \mathbf{X}'')$ has any root $\mathbf{a}''$, then $(0, \mathbf{a}'', 0)$ is an exact root of $F$. Otherwise pick any $\mathbf{a}'' \in (K^*)^{n-2}$ so $c_0^* := q_0(0, \mathbf{a}'') \neq 0$. Note $X_1 \mid q_2(X_1, \mathbf{a}'')$ and $X_1 \mid q_1(X_1, \mathbf{a}'')$, so write $q_2(X_1, \mathbf{a}'') = X_1 r_2(X_1)$ and $q_1(X_1, \mathbf{a}'') = X_1 r_1(X_1)$. Choose $\lambda \in K^* \setminus \{0\}$ with $v(\lambda) \in \Gamma^*$ sufficiently large, and set $X_1 = -c_0^* \lambda^3$, $X_n = \lambda^{-1} U$. Dividing $F(-c_0^* \lambda^3, \mathbf{a}'', \lambda^{-1} U) = 0$ by $c_0^*$ gives:
   $$-U^3 - \lambda\, r_2(-c_0^* \lambda^3)\, U^2 - \lambda^2\, r_1(-c_0^* \lambda^3)\, U + \frac{q_0(-c_0^* \lambda^3, \mathbf{a}'')}{c_0^*} = 0.$$
   For sufficiently large $v(\lambda) \in \Gamma^*$, this lies in $\mathcal{O}_{K^*}[U]$ and reduces mod $\mathfrak{m}_{K^*}$ to $-U^3 + 1 = 0$. Because **$p \ge 5 \implies 3 \nmid p$**, $\bar{U} = 1$ is a simple root (derivative $-3 \not\equiv 0 \pmod p$), lifting by 1-variable Hensel to an exact root in $(K^*)^n$. $\blacksquare$

Verified across all three cases (using pure `psd_*` dual-number Hensel lifts mod $t^{74}$) in [check_1_1_thm11_global_quartic_no_smooth_inf](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L812).

### Corollary 1.1b (Anisotropic Quartic-at-Infinity Bound $n \le 16$, Sharp — `Global-(K^*)^n`, `[Proved here]` + `[Cited]`)
If $F_4$ is **anisotropic** over $K^*$, then:
1. By Lang's $C_2$ theorem (`[Cited]`, first-order definable at fixed degree $d = 4$ over $\mathbb{F}_p((t))$ and hence inherited by every $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$), we MUST have **$n \le 4^2 = 16$** (sharp: over $\mathbb{F}_5((t))$, $\sum_{j=0}^3 t^j \sum_{i=1}^4 X_{4j+i}^4$ has $4$ disjoint mod-$4$ valuation slots and each 4-variable block $\sum_{i=1}^4 X_i^4$ is exhaustively $624/624$ anisotropic over $\mathbb{F}_5$, verified in [check_1_2_cor11b_sharp_n16_anisotropic](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L876)).
2. Moreover, an anisotropic top form $F_4$ attains a definable anisotropy ceiling $\mu(F_4) := \max_{\mathbf{x} \in \mathcal{O}_{K^*}^n \setminus \mathfrak{m}_{K^*}^n} v(F_4(\mathbf{x})) \in \Gamma^*$ (by first-order transfer of compactness on $\mathcal{O}_{\mathbb{F}_p((t))}^n \setminus \mathfrak{m}^n$ to every $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$! Note: in Rank $\ge 2$, $\mu(F_4)$ can be nonstandard — e.g., $F_4 = X_1^4 + c X_2^4 + c^2 X_3^4 + c^3 X_4^4$ with $v(c) = 4\delta_* + 1 \notin \Delta_1$ has $\mu(F_4) = 3 v(c) \notin \Delta_1$!). By homogeneity, for EVERY $\mathbf{x} \in (K^*)^n \setminus \{\mathbf{0}\}$ with $m(\mathbf{x}) := \min_i v(x_i)$, $4 m(\mathbf{x}) + v_{\mathrm{Gauss}}(F_4) \le v(F_4(\mathbf{x})) \le 4 m(\mathbf{x}) + \mu(F_4)$. Choosing any $\pi_B \in \mathcal{O}_{K^*} \setminus \{0\}$ with $v(\pi_B) > \max\bigl(0,\; \max_{0 \le j < 4,\, F_j \neq 0} (\mu(F_4) - v_{\mathrm{Gauss}}(F_j))\bigr)$, every $\mathbf{x} \notin \pi_B^{-1} \mathcal{O}_{K^*}^n$ satisfies $m(\mathbf{x}) < -v(\pi_B) < 0$ and hence $v(F_j(\mathbf{x})) \ge v_{\mathrm{Gauss}}(F_j) + j m(\mathbf{x}) = 4 m(\mathbf{x}) + v_{\mathrm{Gauss}}(F_j) + (4 - j)(-m(\mathbf{x})) > 4 m(\mathbf{x}) + \mu(F_4) \ge v(F_4(\mathbf{x}))$ for all $j < 4$, forcing $v(F(\mathbf{x})) = v(F_4(\mathbf{x})) < +\infty$ everywhere outside the nonstandard box $\pi_B^{-1} \mathcal{O}_{K^*}^n$ — so rescaling $\mathbf{X} = \pi_B^{-1} \widetilde{\mathbf{X}}$ reduces `Global-(K^*)^n` to `Bounded-\mathcal{O}_{K^*}^n` in arbitrary rank!

### Theorem 1.2 (`QUARTIC-LINEAR-RANK-COLLAPSE-OBSTRUCTION` & `NONLINEAR-FACTOR-FERMAT-KOCHEN`)

#### Part (A) — Sharp Obstructions to Cubic-Style Linear-Rank & Smooth-Point Reduction (`Bounded-\mathcal{O}_{K^*}^n` & `Global-(K^*)^n`, `[Obstruction]`)
Unlike cubics (`ALLN_CUBICS` Thm. 1.8, where zero-free mod-$t$ implies essential linear rank $r_{\mathrm{ess}} \le 3$), at degree $d = 4$ ALL THREE naive cubic lifts fail sharply:
1. **Unbounded Essential Linear Rank for Zero-Free Quartics:** For every $n \ge 1$, $p \ge 5$, and $\alpha \in \mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$, the quartic $(X_1^2 + \dots + X_n^2)^2 - \alpha \in \mathbb{F}_p[\mathbf{X}]$ is **zero-free on $\mathbb{F}_p^n$** yet has full essential linear rank **$r_{\mathrm{ess}} = n \to \infty$** (its quadratic base $\sum X_i^2$ is nondegenerate of rank $n$).
2. **NO Finite Smooth-$\mathbb{F}_p$-Point Threshold $n_0(4, p)$ on Arbitrary Quartics:** For every $n \ge 1$ and $p \ge 5$, the quartic $F(\mathbf{X}) = (X_1^2 + \dots + X_n^2)^2 + t$ is **globally pointless on ALL of $(K^*)^n$**, has **ZERO smooth $\mathbb{F}_p$-points mod $t$** ($\nabla \bar{F} = 4 Q \nabla Q \equiv \mathbf{0}$ along $\{Q = 0\}$), and has full linear rank $r_{\mathrm{ess}} = n \to \infty$! Likewise, $(Q_1^2 - \alpha Q_2^2) + t$ is globally pointless for arbitrarily large $n$ with codimension-2 singular cone $\{Q_1 = Q_2 = 0\}$.
3. **Smooth Geometrically Irreducible Zero-Free Quartics Over Small $\mathbb{F}_p$:** Over $\mathbb{F}_5$, BOTH the smooth geometrically irreducible genus-$3$ plane quartic $X Y^3 + X^3 Y + 1$ ($25/25$ nonzero) AND the smooth $3$-variable diagonal K3 quartic $X_1^4 + X_2^4 + X_3^4 + 1$ ($125/125$ nonzero) are zero-free on $\mathbb{F}_5^n$ (yet smooth, defeating any naive claim that zero-free mod-$t$ forces singularity of $F_4$!).

All three obstructions are symbolically and exhaustively verified in [check_1_3_thm12_partA_obstructions](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L896).

#### Part (B) — Dimension-Free Closure via Polynomial Factor Rank / Strength (`Bounded-\mathcal{O}_{K^*}^n` & `Global-(K^*)^n`, `[Proved here]`)
Whenever $\bar{F}(\mathbf{X}) = P(Z_1(\mathbf{X}), \dots, Z_m(\mathbf{X}))$ factors through $m = O(1)$ integral polynomials $Z_1, \dots, Z_m \in \mathcal{O}_{K^*}[\mathbf{X}]$ (independent of $n$!) and $P \in \mathbb{F}_p[Z_1, \dots, Z_m]$ is zero-free on $\mathbb{F}_p^m$:
- **General Strength-$m$ Fermat–Kochen Certificate (`Bounded-\mathcal{O}_{K^*}^n`):** Since $P$ is zero-free on $\mathbb{F}_p^m$, by finite-field interpolation there exists $Q_{\mathrm{inv}} \in \mathbb{F}_p[Z_1, \dots, Z_m]$ such that $Q_{\mathrm{inv}}(\mathbf{Z}) P(\mathbf{Z}) \equiv 1 \pmod{\langle Z_j^p - Z_j \rangle_{j=1}^m}$. Substituting $Z_j^p - Z_j = t\,\gamma_p(Z_j)\, q_p(Z_j^p - Z_j) \in t R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^n)$ gives a **single-equation arbitrary-rank certificate** $Q_{\mathrm{inv}}(\mathbf{Z}) F(\mathbf{X}) \in 1 + t R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^n)$ using **at most $m$ generators $\gamma_p(Z_1), \dots, \gamma_p(Z_m)$** — completely independent of $n$!
- **Sharp 1-Generator Special Cases (Verified via Exact `rf_eq` in [check_1_4_thm12_partB_nonlinear_fermat_kochen](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L939)):**
  1. `Bounded-\mathcal{O}_{K^*}^n`: $F_1 = Q(\mathbf{X})^2 - \alpha + t H(\mathbf{X})$ ($\alpha \notin (\mathbb{F}_p^\times)^2$) closes in **1 single `C2` generator** $E = C_{2,\, T^2 - \alpha}(Q)$: $E \cdot F_1 = 1 + t (H E)$!
  2. `Global-(K^*)^n`: $F_2 = Q(\mathbf{X})^2 + t$ closes **GLOBALLY on ALL of $(K^*)^n$** in **1 single `C4` switch** $S = C_4(Q)$ (ZERO bare $Q$ in $N$ or $B$!):
     $$(t B_-^2 + H_+^2)\,\frac{Q^2 + t}{t} \;=\; 1 + t\,(B_-^2 + B_+^2 - 2 B_- B_+).$$

---

## §2. Quadratic-Tube Completion & the Exact `TAME-CONTAINS-WILD` Bi-Equivalence

Section 1 explains *why* unbounded-$n$ quartics escape smooth Hensel: their mod-$\mathfrak{m}$ leading form concentrates into a **curved singular cone** of low codimension — canonically either a **single repeated quadric** $U Q^2 + O(t)$ (`Theorem 2.1`) or an **anisotropic quadratic pair** $U(Q_1^2 - \alpha Q_2^2) + t Q_3^2$ (`Theorem 2.2`, the exact engine behind `TAME-CONTAINS-WILD` and `#516 BOSS-R28-B1`!).

### Theorem 2.1 (`SINGLE-QUAD-SQUARE-TUBE-QUARTIC-CLOSURE` — `Bounded-\mathcal{O}_{K^*}^n`, `[Proved here]`)
Let $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$ ($p \ge 5$, arbitrary rank), $U \in 1 + t \mathcal{O}_{K^*}[\mathbf{X}]$, $Q \in \mathcal{O}_{K^*}[\mathbf{X}]$ of degree $\le 2$.

1. **Part (A) — Odd-Valuation Tube $F(\mathbf{X}) = U Q^2 + t B(\mathbf{X})$:**
   - **Transverse Smooth-Lift Prohibition:** If $F$ has no root in $\mathcal{O}_{K^*}^n$, then at every $\mathbf{a} \in \mathbb{F}_p^n$ with $\bar{Q}(\mathbf{a}) = \bar{B}(\mathbf{a}) = 0$, we MUST have $\nabla \bar{Q}(\mathbf{a}) \wedge \nabla \bar{B}(\mathbf{a}) = \mathbf{0}$ (if linearly independent, pick a tangent curve with $Q = t$, $B = -t u$, lifting cleanly via Hensel).
   - **Exact 1-Switch Closure when $\bar{B}|_{\{\bar{Q} = 0\}}$ is Zero-Free:** If $B(\mathbf{X}) = B_0(\mathbf{X}) + Q(\mathbf{X}) M(\mathbf{X})$ with $B_0$ admitting a `C2` inverse $E = B_0^{-1} \in R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^n)$, then **1 `C4` switch** $S = C_4(Q)$ + **$E$** yields the exact zero-basepoint single-equation certificate:
     $$\bigl(t B_-^2 + H_+^2 E\bigr)\,\frac{F}{t} \;=\; 1 + t\Bigl(u_0 H_-^2 + B_-^2 B + E(U B_+^2 + M H_+ B_+) - 2 B_- B_+\Bigr)$$
     (where $U = 1 + t u_0$). Verified via exact 4-var `rf_eq` in [check_1_5_thm21_partA_single_quad_tube](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L989).

2. **Part (B) — Arbitrary-Rank Even-Valuation Tube with Cross-Term $F(\mathbf{X}) = U Q^2 + c R Q + c^2 S$ ($c \in \mathfrak{m}_{K^*} \setminus \{0\}$ arbitrary Rank-2 scale!):**
   Completing the square (legal since $p \ge 5 \implies 4 \in \mathbb{F}_p^\times$):
   $$4 U F \;=\; \widetilde{Q}^2 \;+\; c^2\,\Delta, \qquad \widetilde{Q} := 2 U Q + c R, \qquad \Delta := 4 U S - R^2.$$
   Whenever $\Delta = \beta + t\,\delta_{\mathrm{err}}$ with $-\beta \notin (\mathbb{F}_p^\times)^2$ (so $1 + \beta T^2$ is root-free over $\mathbb{F}_p$), setting $u := \widetilde{Q} / c \in K^*(\mathbf{X})$, $S_u = C_4(u)$, and $E_\beta = C_{2,\, 1 + \beta T^2}(B_-)$ yields the exact **formal-Rank-2, $c$-independent, zero-basepoint** single-equation certificate (ZERO bare $1/c$ in $N$ or $B$!):
   $$\Bigl(\beta^{-1} H_+^2 + H_- B_-^2 E_\beta\Bigr)\,\frac{4 U F}{c^2} \;=\; 1 + t\Bigl(\beta^{-1} t B_+^2 + \beta^{-1} H_+^2 \delta_{\mathrm{err}} + \beta B_-^3 B_+(1 + H_-) E_\beta + H_- B_-^2 E_\beta \delta_{\mathrm{err}} - B_- B_+(2 + H_-)\Bigr).$$
   Verified verbatim in $\mathbb{F}_5(t, c, X, Y, Z)$ via exact 5-var `rf_eq` in [check_1_6_thm21_partB_rank2_square_completion](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1022). $\blacksquare$

---

### Theorem 2.2 (`ANISOTROPIC-QUADRATIC-PAIR-TUBE-BI-EQUIVALENCE` — `Bounded-\mathcal{O}_{K^*}^n`, `[Proved here]`)

This is our **flagship structural bridge across the `TAME-CONTAINS-WILD` cliff** — holding in **ALL dimensions $n \ge 1$**, **ALL primes $p \ge 5$**, and **ALL arbitrary-rank models** $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_p((t)), v_t)$.

#### Statement
Let $\alpha \in \mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$, $U = 1 + t u_0 \in 1 + t \mathcal{O}_{K^*}[\mathbf{X}]$, and let $Q_1, Q_2, Q_3 \in \mathcal{O}_{K^*}[\mathbf{X}]$ satisfy the integral tube-elimination decomposition
$$Q_3(\mathbf{X}) \;=\; G(\mathbf{X}) \;+\; Q_1(\mathbf{X})\, M_1(\mathbf{X}) \;+\; Q_2(\mathbf{X})\, M_2(\mathbf{X}), \qquad G, M_1, M_2 \in \mathcal{O}_{K^*}[\mathbf{X}].$$
Consider the coupled polynomial (which is a **tame quartic** whenever $\deg Q_1, \deg Q_2, \deg Q_3 \le 2$ and $U = 1$!):
$$F(\mathbf{X}) \;:=\; U(\mathbf{X})\,\bigl(Q_1(\mathbf{X})^2 - \alpha\, Q_2(\mathbf{X})^2\bigr) \;+\; t\, Q_3(\mathbf{X})^2 \;\in\; \mathcal{O}_{K^*}[\mathbf{X}].$$
Then:
1. **(Pointlessness & Valuation Equivalence):** Suppose the fiber $G$ is pointless on $\mathcal{O}_{K^*}^n$ (with bound $v(G(\mathbf{x})) \le \mu_G \in \Gamma_{\ge 0}^*$). Then $F$ is **100% pointless on $\mathcal{O}_{K^*}^n$** with sharp valuation bound
   $$v\bigl(F(\mathbf{x})\bigr) \;=\; \min\!\bigl(2 v(Q_1(\mathbf{x})),\; 2 v(Q_2(\mathbf{x})),\; 1 + 2 v(Q_3(\mathbf{x}))\bigr) \;\le\; 1 + 2 \mu_G.$$
   (Conversely, if $Q_1 = Q_2 = 0$ defines an integral section over $\mathcal{O}_{K^*}^{n-2}$ on which $G$ has a root, then $F$ has a root in $\mathcal{O}_{K^*}^n$!)
2. **(Exact Zero-Basepoint Universal 4-Generator Certificate Transfer):** Whenever $G$ admits a `Bounded-\mathcal{O}_{K^*}^n` Kochen certificate $\frac{t^{\mu_G}}{G} = \frac{N_G}{1 + t B_G} \in R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^n)_{\mathrm{loc}}$ (with $c_G \in \mathcal{O}_{K^*} \setminus \{0\}$ replacing $t^{\mu_G}$ for Rank-2 bounds!), $F$ automatically admits an **explicit, ZERO-$0/0$-basepoint, arbitrary-rank** single-equation certificate
   $$\frac{t\, c_G^2}{F(\mathbf{X})} \;=\; \frac{N_{\mathrm{tot}}\!\bigl(\tfrac{Q_1}{G}, \tfrac{Q_2}{G}, M_1, M_2, u_0\bigr)\cdot N_G(\mathbf{X})^2}{\bigl(1 + t\, B_{\mathrm{univ}}\bigr)\,\bigl(1 + t\, B_G\bigr)^2} \;\in\; R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^n)_{\mathrm{loc}},$$
   adding ONLY **4 universal Kochen generators** (`3 C4` switches + `1 C2` inverse) on top of the certificate for $G$ — completely independent of $n$, $\deg G$, and the rank of $\Gamma^*$!

#### Complete Proof (Universal 4-Leaf Identity with Zero Bare $u_1, u_2$ and Zero $0/0$ Basepoints)
Since $G(\mathbf{x}) \neq 0$ for every $\mathbf{x} \in \mathcal{O}_{K^*}^n$, the quotients $u_1 := Q_1 / G$ and $u_2 := Q_2 / G$ are **everywhere-defined elements of $K^*$** (possibly with negative valuation!) on ALL of $\mathcal{O}_{K^*}^n$, and we have the exact identity:
$$\mathcal{F} \;:=\; \frac{F}{t\, G^2} \;=\; \frac{U\,(u_1^2 - \alpha\, u_2^2)}{t} \;+\; (1 + u_1 M_1 + u_2 M_2)^2.$$
Define ONLY the **4 universal generators** in $\mathbb{F}_p(t, u_1, u_2, M_1, M_2, u_0)$:
$$S_1 := C_4(u_1), \qquad S_2 := C_4(u_2), \qquad S_{12} := C_4(t\, B_{1-}\, u_2), \qquad E_1 := C_{2,\, 1 - \alpha T^2}(B_{12+}).$$
**(Zero-$0/0$-Basepoint & Everywhere-Integrality Audit):**
- Because $v(t) = 1 \not\equiv 0 \pmod p$ in $\Gamma^* / p\Gamma^*$ while $v(w^p) \equiv 0 \pmod p$ for EVERY $w \in K^*$ (positive, zero, or negative valuation!), the denominators $t + u_1^p$ and $t + u_2^p$ NEVER vanish on ALL of $(K^*)^2$, and $H_{1\pm}, B_{1\pm}, H_{2\pm}, B_{2\pm} \in \mathcal{O}_{K^*}$ everywhere!
- Because $B_{1-} \in \mathcal{O}_{K^*}$ and $u_2 \in K^*$ everywhere (no pole even at $u_1 = u_2 = 0$, where $t B_{1-} u_2 = 0$ and $t + 0^p = t \neq 0$!), $S_{12}$ has **ZERO $0/0$ basepoints** on ALL of $(K^*)^2$ and $H_{12\pm}, B_{12\pm} \in \mathcal{O}_{K^*}$ everywhere!
- Because $B_{12+} \in \mathcal{O}_{K^*}$ everywhere and $\alpha \notin (\mathbb{F}_p^\times)^2$, $1 - \alpha B_{12+}^2 \in \mathcal{O}_{K^*}^\times$ is a **unit everywhere on ALL of $(K^*)^2$**, so $E_1 \in \mathcal{O}_{K^*}^\times$ everywhere!

Recall the standard `C4(w)` algebraic identities ($H_- + H_+ = 1$, $H_- H_+ = t B_- B_+$, $w H_+ = t B_+$, $w^{-1} H_- = B_-$, $w B_- = H_-$, $H^2 = H - t B_- B_+$, $H^3 = H - t B_- B_+(1 + H)$), plus the **TWO key coupling identities** for $w_{12} := t B_{1-} u_2$:
- From $w_{12} H_{12+} = t B_{12+}$, dividing by $t$ yields **`B_{1-} u_2 H_{12+} = B_{12+}`** (absorbing $u_2 / u_1$ on Leaf 2 WITHOUT any $u_2 / u_1$ pole!).
- From $w_{12} B_{12-} = H_{12-}$, multiplying by $u_1 B_{2-}$ gives:
  $$H_{12-}\, B_{2-}\, u_1 \;=\; (t B_{1-} u_2 B_{12-})\, B_{2-}\, u_1 \;=\; t\,(u_1 B_{1-})\,(u_2 B_{2-})\, B_{12-} \;=\; t\, H_{1-}\, H_{2-}\, B_{12-} \;\in\; t\, R_\gamma^{\mathrm{alg}}!!$$
  (**THIS SINGLE IDENTITY ELIMINATES THE SECOND `C2` GENERATOR ON LEAF 3b!**)

Now verify the **4 explicit leaf equations** $N_\ell \cdot \mathcal{F} = W_\ell + t R_\ell$ (every single $N_\ell, W_\ell, R_\ell$ is a **polynomial** over $\mathbb{F}_p[t, M_1, M_2, u_0]$ in the 4 integral generators — **ZERO bare $u_1, u_2$!**):

1. **Leaf 1 (Inner tube: $v(u_1) \ge 1, v(u_2) \ge 1$):** Set $W_1 = N_1 := H_{1+}^2 H_{2+}^2$. Using $u_i H_{i+} = t B_{i+}$ and $\Sigma_1 := B_{1+} H_{2+} M_1 + H_{1+} B_{2+} M_2$:
   $$N_1 \mathcal{F} = W_1 + t\Bigl(U(H_{2+}^2 B_{1+}^2 - \alpha H_{1+}^2 B_{2+}^2) + 2 H_{1+} H_{2+} \Sigma_1 + t \Sigma_1^2\Bigr).$$
2. **Leaf 2 ($u_1$-dominant: $v(u_1) \le 0, v(u_2) \ge v(u_1)$):** Set $W_2 := H_{1-}^3 H_{12+}^3$ and $N_2 := t H_{1-} H_{12+}^3 B_{1-}^2 E_1$. Using $u_1 B_{1-} = H_{1-}$, $u_2 B_{1-} H_{12+} = B_{12+}$, and
   $$H_{1-} H_{12+}(H_{1-}^2 H_{12+}^2 - \alpha B_{12+}^2) = H_{1-}^3 H_{12+}^3(1 - \alpha B_{12+}^2) - \alpha B_{12+}^2\,(H_{1-} H_{12+} - H_{1-}^3 H_{12+}^3)$$
   with $H_{1-} H_{12+} - H_{1-}^3 H_{12+}^3 = t\bigl(B_{1-} B_{1+} H_{12+}(1 + H_{1-}) + H_{1-}^3 B_{12-} B_{12+}(1 + H_{12+})\bigr) =: t\,\Delta_{12}$, plus $L_2 := H_{12+} B_{1-} + H_{12+} H_{1-} M_1 + B_{12+} M_2$, we obtain
   $$N_2 \mathcal{F} = W_2 + t\Bigl(-\alpha B_{12+}^2 E_1 \Delta_{12} + H_{1-} H_{12+} E_1 L_2^2 + u_0 H_{1-} H_{12+} E_1 (H_{1-}^2 H_{12+}^2 - \alpha B_{12+}^2)\Bigr).$$
3. **Leaf 3a ($u_2$-dominant, $u_1$ inner: $v(u_2) \le 0, v(u_1) \ge 1$):** Set $W_{3a} := H_{1+}^2 H_{2-}^2$ and $N_{3a} := (-\alpha^{-1}) t H_{1+}^2 B_{2-}^2$. With $L_{3a} := H_{1+} B_{2-} + t B_{1+} B_{2-} M_1 + H_{1+} H_{2-} M_2$:
   $$N_{3a} \mathcal{F} = W_{3a} + t\Bigl((-\alpha^{-1}) t U B_{2-}^2 B_{1+}^2 + (-\alpha^{-1}) L_{3a}^2 + u_0 W_{3a}\Bigr).$$
4. **Leaf 3b ($u_2$ strictly dominant: $v(u_2) < v(u_1) \le 0$):** Set $W_{3b} := H_{1-} H_{2-}^2 H_{12-}^2$ and $N_{3b} := (-\alpha^{-1}) t H_{1-} H_{12-}^2 B_{2-}^2$. By our key identity $H_{12-} B_{2-} u_1 = t H_{1-} H_{2-} B_{12-}$, the squared cross-term $H_{1-} (H_{12-} B_{2-} u_1)^2 / t$ becomes $t H_{1-}^3 H_{2-}^2 B_{12-}^2$! With $L_{3b} := H_{12-} B_{2-} + t H_{1-} H_{2-} B_{12-} M_1 + H_{12-} H_{2-} M_2$:
   $$N_{3b} \mathcal{F} = W_{3b} + t\Bigl((-\alpha^{-1}) t U H_{1-}^3 H_{2-}^2 B_{12-}^2 + (-\alpha^{-1}) H_{1-} L_{3b}^2 + u_0 W_{3b}\Bigr).$$

5. **Exact Partition-of-Unity Gluing ($W_1 + W_2 + W_{3a} + W_{3b} \in 1 + t R_\gamma^{\mathrm{alg}}$):**
   Reducing powers $H^2 = H - t B_- B_+$ and $H^3 = H - t B_- B_+(1 + H)$ leaves the linear sum:
   $$H_{1+} + H_{1-} H_{12+} + H_{1-} H_{2-} H_{12-} \;=\; 1 \;-\; H_{1-} H_{2+} H_{12-}!$$
   Now compute the triple-overlap defect $H_{1-} H_{2+} H_{12-}$! Using $H_{12-} = t B_{1-} u_2 B_{12-}$ and $u_2 H_{2+} = t B_{2+}$:
   $$H_{1-} H_{2+} H_{12-} \;=\; H_{1-} H_{2+}\,(t B_{1-} u_2 B_{12-}) \;=\; t^2\, H_{1-} B_{1-} B_{2+} B_{12-} \;\in\; t^2 R_\gamma^{\mathrm{alg}}!!$$
   Summing all 4 leaves gives the single universal rational-function identity
   $$N_{\mathrm{tot}}\cdot \mathcal{F} \;=\; 1 + t\, B_{\mathrm{univ}}$$
   with **ZERO bare $u_1, u_2$**! Multiplying by $(N_G \cdot (G / c_G))^2 = (1 + t B_G)^2$ proves Part (2). $\blacksquare$

**Verification:** Verified **symbolically over $\mathbb{F}_p(t, u_1, u_2, M_1, M_2[, u_0])$** via exact `rf_eq` for $p = 5$ ([check_2_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1340)), $p = 7$ ([check_2_2](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1345)), unit-twisted 6-var $U = 1 + t u_0$ ([check_4_5](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2347)), a **live 5-variable quartic embedding of a wild 3-variable degree-5 Artin–Schreier surface** $G_5^{\mathrm{AS}}(X, Y, Z) = Z^5 - t^4 Z - t^5(X^2 + 2) - t^6 Y^2$ ([check_2_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1350)), and pointwise zero-basepoint evaluation across all 4 leaves + $(0, 0)$ ([check_2_4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1459)).

---

## §3. Universal $d$-Slot Outer-Shell Domination, Biquadratic Boundary-Slot Obstruction, & the Exact $p \ge 29$ Hessian-Rank Theorem

### Theorem 3.1 (`UNIVERSAL-D-SLOT-OUTER-SHELL-DOMINATION` — `Bounded-\mathcal{O}_{K^*}^n`, ALL $d \ge 2$, `[Proved here]`)
Let $(K^*, v)$ be ANY arbitrary-rank valued field with minimal positive valuation $1 = v(t) \in \Gamma^*$, let $d \ge 2$, and suppose a $d$-slot anisotropic outer shell
$$A(\mathbf{U}) := \sum_{s = 0}^{d - 1} t^s\, F_d^{(s)}\bigl(\mathbf{U}^{(s)}\bigr) \in \mathcal{O}_{K^*}[\mathbf{U}]$$
(each $F_d^{(s)}$ an anisotropic homogeneous degree-$d$ form over $K^* v$, $r = \sum_s n_s \le d^2$) couples to an inner block $\mathbf{W}$ scaled by an arbitrary-rank threshold $\delta_* \in \Gamma^*$ with $\delta_* \ge d$. Consider **stopping the simultaneous jump at $\delta_* - (d - 1)$**: on the outer shell
$$\Omega_{\mathrm{out}} := \Bigl\{\mathbf{U} \in \mathcal{O}_{K^*}^r : \min_{0 \le s \le d - 1} v\bigl(\mathbf{U}^{(s)}\bigr) \le \delta_* - d\Bigr\},$$
let $v_s := v(\mathbf{U}^{(s)})$ and $M := \min_{0 \le s \le d - 1} (d\, v_s + s) = v(A(\mathbf{U}))$. Then $M \le d(\delta_* - d) + (d - 1) = d\,\delta_* - (d^2 - d + 1)$. For EVERY cross-monomial $t^a \prod_{j=1}^k U_{i_j} \cdot W^{d-k}$ ($0 \le k \le d - 1$, slot indices $s_1 \le \dots \le s_k \in \{0, \dots, d - 1\}$) whose coefficient valuation satisfies the **pure inner-box scaling floor** $a \ge (d - k)\,\delta_*$, its valuation STRICTLY dominates $M$ with exact universal margin **$\ge 1$**:
$$a + \sum_{j=1}^k v_{s_j} - M \;\ge\; (d - k)\delta_* + \sum_{j=1}^k \frac{M - s_j}{d} - M \;=\; \frac{(d - k)(d\delta_* - M) - \sum_{j=1}^k s_j}{d} \;\ge\; \frac{(d - k)(d^2 - d + 1) - k(d - 1)}{d} \;\ge\; \frac{(d^2 - d + 1) - (d - 1)^2}{d} \;=\; \frac{d}{d} \;=\; 1 \;>\; 0!$$

#### Proof
By definition of $M$, $d v_{s_j} + s_j \ge M \implies d v_{s_j} \ge M - s_j$ in the ordered abelian group $\Gamma^*$ (multiplying by $d > 0$ avoids division in $\Gamma^*$!). Multiply $a + \sum_{j=1}^k v_{s_j} - M$ by $d$:
$$d\Bigl(a + \sum_{j=1}^k v_{s_j} - M\Bigr) \;\ge\; (d - k)(d\delta_* - M) - \sum_{j=1}^k s_j.$$
Since $M \le d\delta_* - (d^2 - d + 1)$ gives $d\delta_* - M \ge d^2 - d + 1$ and $s_j \le d - 1$, the RHS is bounded below by $(d - k)(d^2 - d + 1) - k(d - 1)$, a strictly decreasing linear function of $k \in \{0, \dots, d - 1\}$ minimized at $k = d - 1$, where its value is $(d^2 - d + 1) - (d - 1)^2 = d$. Since $\Gamma^*$ is torsion-free, $d \cdot \Delta \ge d \cdot 1 \implies \Delta \ge 1 > 0$ in ANY rank $\Gamma^*$! $\blacksquare$

Exhaustively verified across ALL $d \in \{2, 3, 4, 5\}$ (all $35$ quartic slot classes at $d = 4$) and Rank-2 lexicographic $\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$ at $\delta_* = (1, 0)$ in [check_3_1_thm31_universal_dslot_domination](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1495).

### Proposition 3.1b (Sharp $d = 4$ Biquadratic Boundary-Slot Obstruction + Formal-Rank-2 Cure — `Bounded-\mathcal{O}_{K^*}^2`, `[Obstruction]` + `[Proved here]`)
Stopping at $\delta_* - (d - 1)$ in `Theorem 3.1` is **BEST POSSIBLE**! For $p = 5$ and arbitrary Rank-2 $c \in t^2 \mathcal{O}_{K^*}$ ($v(c) = \delta_* \ge 2$), the biquadratic transition quartic
$$F_{\mathrm{biq}}(U, W) \;:=\; t^3 U^4 \;-\; 2\, t\, c^2 U^2 W^2 \;+\; c^4 W^4 \;+\; t\, c^4 \;\in\; \mathcal{O}_{K^*}[U, W]$$
is **100% pointless on $\mathcal{O}_{K^*}^2$** yet **violates the naive cubic-style boundary-slot bound** $a \ge 2\delta_* + 2$ at $(k = 2,\; s_1 = s_2 = 3)$: here $a = 2\delta_* + 1$, so on the transition shell $v(U) = \delta_* - 1$ the leading form $t^{4\delta_* - 1} \widetilde{U}^2(\widetilde{U}^2 - 2 W^2)$ **ties** $t^3 U^4$ and $-2 t c^2 U^2 W^2$ (non-vanishing only because $2 \notin (\mathbb{F}_5^\times)^2$!). Setting $v := t U / c$ ($v(v) \le 0 \iff v(U) \le \delta_* - 1$), **2 `C4` switches** $C_4(t U / c), C_4(W)$ + **1 `C2` inverse** $C_{2,\, 1 - 2 T^2}(B_{v-} W)$ close $F_{\mathrm{biq}}$ in **exact formal-Rank-2 `rf_eq`** over $\mathbb{F}_5(t, c, U, W)$ with ZERO bare $1/c$ and ZERO $0/0$ basepoints! Verified verbatim in [check_3_2_prop31b_biquadratic_boundary_slot](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1543).

---

### Theorem 3.2 (`QUARTIC-HESSIAN-RANK-LE-2-ANISOTROPY` — Exact $p \ge 29$ Smooth-$\mathbb{F}_p$-Point Threshold, `[Proved here]` + `[Cited]`)

#### Statement
Let $p \ge 29$ be a prime, $n \ge 3$, and let $F_4 \in \mathbb{F}_p[X_0, \dots, X_{n-1}]$ be a homogeneous quartic form with **ZERO smooth $\mathbb{F}_p$-zeros** (i.e., $F_4(\mathbf{x}) = 0 \implies \nabla F_4(\mathbf{x}) = \mathbf{0}$ for all $\mathbf{x} \in \mathbb{F}_p^n \setminus \{\mathbf{0}\}$). Then at **EVERY** singular $\mathbb{F}_p$-zero $\mathbf{v} \in \mathbb{F}_p^n \setminus \{\mathbf{0}\}$ of $F_4$, the Hessian quadratic form $Q_{\mathbf{v}}(\mathbf{Y}) := \frac{1}{2} \mathbf{Y}^T H_{F_4}(\mathbf{v}) \mathbf{Y}$ has **NO smooth $\mathbb{F}_p$-zero**; equivalently:
1. **$\operatorname{rank}(H_{F_4}(\mathbf{v})) \le 2$**, AND
2. Whenever $\operatorname{rank}(H_{F_4}(\mathbf{v})) = 2$, the nondegenerate $2$-variable part of $Q_{\mathbf{v}}$ is **ANISOTROPIC** over $\mathbb{F}_p$ (i.e., $Q_{\mathbf{v}} = \lambda(L_1^2 - \alpha L_2^2)$ with $\alpha \notin (\mathbb{F}_p^\times)^2$ — matching `Theorem 2.2`!).

#### Proof (Exact Genus-$\le 2$ Hyperelliptic Hasse–Weil Bound: $(p - 7)^2 > 16 p \iff p \ge 29$)
Change coordinates linearly over $\mathbb{F}_p$ so $\mathbf{v} = (1, 0, \dots, 0)$, writing $\mathbf{Y} = (X_1, \dots, X_{n-1})$:
$$F_4(X_0, \mathbf{Y}) = Q(\mathbf{Y})\, X_0^2 + C(\mathbf{Y})\, X_0 + G(\mathbf{Y}), \qquad Q = Q_{\mathbf{v}}.$$
Note that if $\operatorname{rank}(Q) \ge 3$, Chevalley–Warning guarantees a nonzero zero of the nondegenerate part of $Q$, which is automatically a smooth $\mathbb{F}_p$-zero of $Q$ (since $p \neq 2$). Similarly, if $\operatorname{rank}(Q) = 2$ and $Q$ is split ($Q = L_1 L_2$), then $Q$ has a smooth $\mathbb{F}_p$-zero ($L_1 = 0, L_2 = 1$). Thus it suffices to derive a contradiction from the existence of ANY **smooth $\mathbb{F}_p$-zero** $\mathbf{w} \in \mathbb{F}_p^{n-1}$ of $Q$ ($Q(\mathbf{w}) = 0$, $\nabla Q(\mathbf{w}) \neq \mathbf{0}$)!

Pick $\mathbf{u} \in \mathbb{F}_p^{n-1}$ with $\nabla Q(\mathbf{w}) \cdot \mathbf{u} \neq 0$, adjust $\mathbf{u} \mapsto \mathbf{u}'$ in $\operatorname{span}(\mathbf{w}, \mathbf{u})$ so that $Q(S \mathbf{w} + T \mathbf{u}') = S T$, and restrict $F_4$ to the $3$-space $\operatorname{span}(\mathbf{v}, \mathbf{w}, \mathbf{u}')$:
$$\widetilde{F}(X_0, S, T) := F_4(X_0 \mathbf{v} + S \mathbf{w} + T \mathbf{u}') = S T\, X_0^2 + c(S, T)\, X_0 + g(S, T),$$
with $\deg c = 3, \deg g = 4$. Any smooth $\mathbb{F}_p$-zero of $\widetilde{F}$ is a smooth $\mathbb{F}_p$-zero of $F_4$. Pass to the affine chart $T = 1$: $f(x, s) := s x^2 + c(s) x + g(s)$ ($\deg c \le 3, \deg g \le 4$).

- **Step 1 ($s = 0$ forces $c(0) = 0$ and $g(0) \neq 0$):**
  - If $c(0) \neq 0$, then $(x_0, 0) = (-g(0)/c(0), 0)$ satisfies $f(x_0, 0) = 0$ and $\partial_x f(x_0, 0) = c(0) \neq 0$ (smooth $\mathbb{F}_p$-zero!).
  - If $c(0) = g(0) = 0$, then $f(x, 0) \equiv 0$, while $\partial_s f(x, 0) = x^2 + c'(0) x + g'(0)$ is monic quadratic in $x$, hence nonzero for at least $p - 2 \ge 3$ values of $x \in \mathbb{F}_p$ (smooth $\mathbb{F}_p$-zero!).
  - Therefore $c(0) = 0$ and $g(0) \neq 0$.

- **Step 2 (Discriminant $\Delta(s)$ at $s \in \mathbb{F}_p^\times$):**
  For any $s \in \mathbb{F}_p^\times$, if $\Delta(s) := c(s)^2 - 4 s g(s) \in (\mathbb{F}_p^\times)^2$, then $f(x, s) = 0$ has two roots $x_\pm \in \mathbb{F}_p$ with $\partial_x f(x_\pm, s) = \pm \sqrt{\Delta(s)} \neq 0$ (smooth $\mathbb{F}_p$-zero!). Hence $\Delta(s)$ MUST be zero or non-square for every $s \in \mathbb{F}_p^\times$.
  Write $c(s) = s\,\tilde{c}(s)$ ($\deg \tilde{c} \le 2$); then
  $$\Delta(s) = s\,\bigl(s\,\tilde{c}(s)^2 - 4 g(s)\bigr), \qquad P(0) = -4 g(0) \neq 0 \implies s \parallel \Delta(s)!$$
  Because $s$ divides $\Delta(s)$ to **exact multiplicity $1$** (odd!), factoring $\Delta(s) = \ell(s)^2 D(s)$ with $D(s) \in \mathbb{F}_p[s]$ squarefree guarantees $s \mid D(s)$, hence **$1 \le \deg D \le \deg \Delta \le \max(2 \cdot 3, 1 + 4) = 6$** and $\deg D + 2 \deg \ell = \deg \Delta \le 6$!
  Therefore the smooth projective hyperelliptic model $C / \mathbb{F}_p$ of $y^2 = D(s)$ is **geometrically irreducible** of genus $g = \lfloor (\deg D - 1) / 2 \rfloor \in \{0, 1, 2\}$.

- **Step 3 (Exact Hasse–Weil Point Count):**
  By the Hasse–Weil theorem (`[Cited]`), $|C(\mathbb{F}_p)| \ge p + 1 - 2 g \sqrt{p}$. Every point of $C(\mathbb{F}_p)$ yields an affine point $(s, y) \in \mathbb{F}_p^\times \times \mathbb{F}_p^\times$ with $\ell(s) \neq 0$ (hence $\Delta(s) = (\ell(s) y)^2 \in (\mathbb{F}_p^\times)^2$, contradiction!) EXCEPT:
  1. At most $\iota \in \{1, 2\}$ points at infinity ($\iota = 1$ if $\deg D$ odd, $\iota \le 2$ if $\deg D$ even),
  2. At most $\deg D$ affine Weierstrass points $\{y = 0\}$ (which ALREADY includes $s = 0$ since $s \mid D(s)$!),
  3. At most $2 \deg \ell$ affine points $\{y \neq 0,\; \ell(s) = 0\}$.

  Since $\deg D + 2 \deg \ell \le 6$, the total excluded count is at most $\iota + \deg D + 2\deg \ell \le 2 + 6 = 8$ (worst case $\deg D = 6, g = 2, \iota = 2$). Thus the number of good affine points is at least
  $$(p + 1 - 4\sqrt{p}) - 8 \;=\; p - 7 - 4\sqrt{p} \;>\; 0 \;\iff\; (p - 7)^2 > 16 p \quad (p > 7).$$
  At $p = 29$: $(29 - 7)^2 = 484 > 464 = 16 \cdot 29$! (For every smaller $\deg D \in \{1, 2, 3, 4, 5\}$, the bound is even strictly stronger at $p \ge 29$!) Contradiction. $\blacksquare$

### Proposition 3.2b (Sharp Small-$p$ Split-Hessian Counterexamples at $p = 5$ and $p = 7$ — `[Obstruction]`)
The Hasse–Weil prime threshold in `Theorem 3.2` is **GENUINELY NECESSARY**! For BOTH $p = 5$ and $p = 7$, there exist ternary homogeneous quartics with a **rank-$2$ SPLIT Hessian** $Q_{\mathbf{v}} = X_1 X_2$ at $\mathbf{v} = (1, 0, 0)$ yet **ZERO smooth $\mathbb{F}_p$-points** on all of $\mathbb{F}_p^3 \setminus \{\mathbf{0}\}$:
- **$p = 5$:** $F_4^{(5)}(X_0, X_1, X_2) = X_0^2 X_1 X_2 + X_1^4 + 2 X_1 X_2^3 + 4 X_2^4$ (exhaustively verified over all $124/124$ nonzero points of $\mathbb{F}_5^3$!).
- **$p = 7$:** $F_4^{(7)}(X_0, X_1, X_2) = X_0^2 X_1 X_2 + 5(X_1^4 + 3 X_1^2 X_2^2 + 2 X_1 X_2^3 + 6 X_2^4)$ (exhaustively verified over all $342/342$ nonzero points of $\mathbb{F}_7^3$!).

Verified symbolically (Hessian `[[0,0,0],[0,0,1],[0,1,0]]`) and exhaustively in [check_3_4_prop32b_small_p_split_hessian_counterexamples](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1759).

### Corollary 3.2c (Exact Smooth-$\mathbb{F}_p$-Point Threshold Dichotomy at $d = 4$ — `[Proved here]` + `[Cited]`)
- **Without Hessian-rank restriction:** $n_0(4, p) = +\infty$ for every $p \ge 5$ (`Theorem 1.2(A)`, e.g. $Q_1^2 - \alpha Q_2^2$).
- **Under Hessian rank $\ge 3$ at singular $\mathbb{F}_p$-zeros ($p \ge 29$):** By Chevalley–Warning on $F_4$ ($n \ge 5 > 4 \implies F_4$ has a nonzero $\mathbb{F}_p$-zero!) + `Theorem 3.2`, **$n_0^{\mathrm{hom}}(4, p) = 5$** (every homogeneous quartic in $n \ge 5$ variables over $\mathbb{F}_p$, $p \ge 29$, whose singular $\mathbb{F}_p$-zeros all have Hessian rank $\ge 3$ has a smooth $\mathbb{F}_p$-zero — sharp since $4$-var anisotropic $\sum_{i=1}^4 X_i^4$ exists at $p = 5$ and more generally norm-form quartics over $\mathbb{F}_{p^4}$ exist for every $p$!).

### Theorem 3.3 (4-Variable Anisotropic Diagonal Quartic Shell + Universal Fermat–`C4` Bridge — `Bounded-\mathcal{O}_{K^*}^4`, `[Proved here]`)
For **every prime $p \ge 5$**, the `C4(X)` indicator $H_-$ and Fermat's idempotent $X^{p-1}$ satisfy the **1-line exact universal identity** in $R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*})$:
$$H_- - X^{p-1} \;=\; -t\, B_-\,\bigl(1 + \gamma_p(X)\, q_p(X^p - X)\bigr), \qquad q_p(Z) := Z^2 - 1.$$
Applied to the $4$-variable anisotropic diagonal quartic shell $F(\mathbf{X}) = \sum_{i=1}^4 X_i^4 + t(1 + X_1 X_2 X_3)$ over $p = 5$ (arbitrary rank), setting $S_4 := \sum_{i=1}^4 X_i^4$ and $H_+^{\mathrm{all}} := \prod_{i=1}^4 H_{i+}^4$ yields the exact **ZERO-`C2`, ZERO-basepoint, arbitrary-rank** single-equation certificate
$$\bigl(t S_4^3 + H_+^{\mathrm{all}}\bigr)\,\frac{F}{t} \;=\; 1 + t\,(R_{s4} + R_{\mathrm{bridge}} + S_4^3 \cdot (1 + X_1 X_2 X_3) + R_{\mathrm{in}})$$
using ONLY $4$ `C4(X_i)` switches + $4$ $\gamma_5(X_i)$ generators! Verified via exact 5-var `rf_eq` in [check_3_5_thm33_4var_diagonal_quartic_rf](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1824).

---

## §4. Verbatim Formal-Rank-2 Zero-Basepoint Knockout of `#516 BOSS-R28-B1` & Harder `BOSS-R28-B1+`

### Exact Verbatim Specification (`#516`, [LAB_R28_REDTEAM_DIVB.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R28_REDTEAM_DIVB.md#L12-L23))
Over any arbitrary-rank model $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_5((t)), v_t)$ ($p = 5$, $2 \notin (\mathbb{F}_5^\times)^2$) and ANY arbitrary-rank parameter $c = t^4 \tilde{c} \in t^4 \mathcal{O}_{K^*}$ ($\tilde{c} \in \mathcal{O}_{K^*}$):
$$Q_1 := W_1 - Y^2 - c X, \qquad Q_2 := W_2 - W_1^2 - t^3 X Y, \qquad Q_3 := W_2 Y - t^4 Y - t^5(X^2 + 2),$$
$$F_{\mathrm{R28\text{-}B1}}(X, Y, W_1, W_2) \;:=\; Q_1^2 \;-\; 2\, Q_2^2 \;+\; t\, Q_3^2 \;\in\; \mathcal{O}_{K^*}[X, Y, W_1, W_2].$$

### Theorem 4.1 (Formal-Rank-2, 7-Generator, Zero-$0/0$-Basepoint Knockout of `#516 BOSS-R28-B1` — `Bounded-\mathcal{O}_{K^*}^4`, `[Proved here]`)
Uniformly across ALL arbitrary-rank models $(K^*, v) \equiv_{\mathcal{L}_{\mathrm{val}}} (\mathbb{F}_5((t)), v_t)$ and ALL $c = t^4 \tilde{c} \in t^4 \mathcal{O}_{K^*}$ (including Rank-2 infinitesimals $v(c) > \mathbb{Z}$!), $F_{\mathrm{R28\text{-}B1}}$ satisfies the **exact, ZERO-$0/0$-basepoint, 7-generator single-equation certificate** attaining its sharp bounded supremum $v(F_{\mathrm{R28\text{-}B1}}) \le 11$ on $\mathcal{O}_{K^*}^4$:
$$\frac{t^{11}}{F_{\mathrm{R28\text{-}B1}}(X, Y, W_1, W_2)} \;=\; \frac{N_{\mathrm{tot}}\!\bigl(\tfrac{Q_1}{G_5}, \tfrac{Q_2}{G_5}, M_1, M_2\bigr)\cdot N_G(X, Y)^2}{\bigl(1 + t\, B_{\mathrm{univ}}\bigr)\,\bigl(1 + t\, B_G\bigr)^2} \;\in\; R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^4)_{\mathrm{loc}},$$
and **NO Global-$(K^*)^4$ certificate exists** (sharp domain lock `B1-4`).

#### Complete Proof (4 Exact Steps, All Verified Symbolically via Exact `rf_eq`)

1. **Step 1 — Exact 6-Variable Tube-Elimination Pullback ([check_4_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2036)):**
   In $\mathbb{F}_5[t, \tilde{c}, X, Y, W_1, W_2]$ ($c = t^4 \tilde{c}$), $F_{\mathrm{R28\text{-}B1}}$ has exact spatial total degree $4 < 5 = p$, vanishes together with all $4$ spatial partials mod $t$ along the entire 2D curved singular cone $\{W_1 = Y^2,\; W_2 = Y^4\}$, and satisfies the exact integral polynomial identity
   $$Q_3 \;=\; G_5(X, Y) \;+\; Q_1\, M_1 \;+\; Q_2\, M_2,$$
   where
   $$G_5(X, Y) := Y\bigl((Y^2 + c X)^2 + t^3 X Y\bigr) - t^4 Y - t^5(X^2 + 2), \qquad M_1 := Y\bigl(2(Y^2 + c X) + Q_1\bigr), \qquad M_2 := Y$$
   all lie in $\mathcal{O}_{K^*}[X, Y, W_1, W_2]$!

2. **Step 2 — Exact 3-Generator Formal-Rank-2 `rf_eq` for $G_5(X, Y)$ ([check_4_2](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2069)):**
   Introduce ONLY **3 generators** on $\mathcal{O}_{K^*}^2$ (ZERO $0/0$ basepoints!):
   $$S_Y := C_4(Y), \qquad E_Z := C_{2,\, T^4 + 1}\bigl(X + 2 B_{Y+}^2\bigr), \qquad \gamma_5(B_{Y+}).$$
   Notice $Z := X + 2 B_{Y+}^2 \in \mathcal{O}_{K^*}$ everywhere on $\mathcal{O}_{K^*}^2$, and $z^4 + 1 \in \{1, 2\} \neq 0$ for all $z \in \mathbb{F}_5$, so $E_Z \in \mathcal{O}_{K^*}^\times$ is an everywhere-unit!
   - **Key Mod-5 Algebraic Identity:** With $M(X, B_{Y+}) := Z^2 + 3 - B_{Y+}^4 \in \mathcal{O}_{K^*}[X, B_{Y+}]$, exact algebra in $\mathbb{F}_5[X, B_{Y+}]$ yields
     $$(X^2 - X B_{Y+}^2 + 2)\cdot M(X, B_{Y+}) \;=\; (Z^4 + 1) \;-\; B_{Y+}^3\,(B_{Y+}^5 - B_{Y+}) \;=\; (Z^4 + 1) - t\, B_{Y+}^3 \gamma_5(B_{Y+}) q_5(B_{Y+})!$$
     (This simultaneously closes the hidden non-AS cross-term $+t^3 X Y^2$ AND the $-t^4 Y$ AS term inside ONE `C2` inverse $E_Z$!)
   - **Outer Leaf ($v(Y) = 0$, weight $H_{Y-}^5$):** $N_{\mathrm{out}} := t^5 B_{Y-}^5$ satisfies $N_{\mathrm{out}} (G_5 / t^5) = H_{Y-}^5 + t R_{\mathrm{out}}$ (where $c = t^4 \tilde{c}$ appears ONLY with positive $t$-powers $t^3 \tilde{c}$ and $t^7 \tilde{c}^2$ inside $R_{\mathrm{out}}$!).
   - **Inner Leaf ($v(Y) \ge 1$, weight $H_{Y+}^6$):** On $v(Y) \ge 1$, $Y H_{Y+} = t B_{Y+}$ expands
     $$H_{Y+}^6\,\frac{G_5}{t^5} \;=\; H_{Y+}^6\Bigl((B_{Y+}^5 - B_{Y+}) - (X^2 - X B_{Y+}^2 + 2)\Bigr) \;+\; t\, R_{\mathrm{in}, 1}$$
     (with $c = t^4 \tilde{c}$ entering ONLY via $+2 t \tilde{c} X H_{Y+}^3 B_{Y+}^3 + t^3 \tilde{c}^2 X^2 H_{Y+}^5 B_{Y+} \in t R_{\mathrm{in}, 1}$!). Multiplying by $N_{\mathrm{in}} := -H_{Y+}^6 M(X, B_{Y+}) E_Z$ turns $-(X^2 - X B_{Y+}^2 + 2) M E_Z$ into $1 - t E_Z B_{Y+}^3 \gamma_5(B_{Y+}) q_5(B_{Y+})$ and absorbs $B_{Y+}^5 - B_{Y+} = t \gamma_5(B_{Y+}) q_5(B_{Y+})$!
   - **Gluing:** $N_G := N_{\mathrm{out}} + N_{\mathrm{in}}$ and $H_{Y-}^5 + H_{Y+}^6 = 1 + t R_{\mathrm{glue}}$ give the **exact formal-Rank-2 identity in $\mathbb{F}_5(t, \tilde{c}, X, Y)$**:
     $$N_G\cdot \frac{G_5}{t^5} \;=\; 1 + t\, B_G \qquad (N_G, B_G \in R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}^2)).$$
   In particular, $v(G_5(x, y)) \le 5$ (so $G_5(x, y) \neq 0$) everywhere on $\mathcal{O}_{K^*}^2$ for ALL $\tilde{c} \in \mathcal{O}_{K^*}$!

3. **Step 3 — 7-Generator Zero-Basepoint Assembly via `Theorem 2.2` ([check_2_1](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L1340), [check_4_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2204)):**
   Because $G_5 \neq 0$ everywhere on $\mathcal{O}_{K^*}^4$, substitute $(u_1, u_2, M_1, M_2) = (Q_1 / G_5,\; Q_2 / G_5,\; Y(2(Y^2 + c X) + Q_1),\; Y)$ into `Theorem 2.2` ($p = 5, \alpha = 2, U = 1$), adding the 4 universal generators $S_1 = C_4(Q_1 / G_5)$, $S_2 = C_4(Q_2 / G_5)$, $S_{12} = C_4(t B_{1-} Q_2 / G_5)$, $E_1 = C_{2,\, 1 - 2 T^2}(B_{12+})$ (total **$3 + 4 = 7$ generators**, ZERO $0/0$ basepoints, ZERO bare $u_1, u_2$!). Multiplying `Theorem 2.2`'s universal identity by $(N_G \cdot G_5 / t^5)^2 = (1 + t B_G)^2$ yields the exact target certificate for $t^{11} / F_{\mathrm{R28\text{-}B1}}$!
   - **Live 9-Point $\mathbb{F}_5[[t]]$ Audit ([check_4_3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2204)):** Evaluates ALL 7 generators and the full assembled certificate across **9 critical points** covering the exact supremum $(0, t, t^2, t^4)$ ($v = 11$), origin $(0, 0, 0, 0)$ ($u_1 = u_2 = 0$, $v = 11$), 2D curved singular cone $(1, 1, 1, 1)$ & $(2, 1, 1, 1)$ ($v = 1$), Rank-2 scales $c = t^7$ (inside $v(Y) = 1$ tube, $v = 11$) & $c = t^{12}$ (outer $Q_2$ shell, $v = 0$), AND **all 3 negative-valuation outer regimes** $v(u_1) = v(u_2) = -5$ (Leaf 2), $u_1 = 0, v(u_2) = -5$ (Leaf 3a), and $v(u_2) = -5 < -4 = v(u_1) < 0$ (Leaf 3b), confirming 100% nonzero denominators, 100% integral generators, and $N_{\mathrm{tot}} N_G^2 (F_{\mathrm{R28\text{-}B1}} / t^{11}) \in 1 + t \mathcal{O}_L$ matching $t^{11} / F_{\mathrm{R28\text{-}B1}}$ mod $t^{25}$!

4. **Step 4 — Sharp Bounded-$\mathcal{O}_{K^*}^4$ Domain Trap (`B1-4`, [check_4_4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2301)):**
   At $c = t^4$ and $X = t^{-10}$, setting $Y = t^{-3} U(t)$ turns $t^{15} G_5(t^{-10}, t^{-3} U) = 0$ into $U^5 + 2 U^3 + U - 1 + t^2 U^2 - t^{16} U - 2 t^{20} = 0$, with simple mod-$t$ root $\bar{U} = 4$ (derivative $4^2 + 1 = 2 \neq 0 \pmod 5$). Pure `psd_*` Hensel lifting lifts this to an exact unbounded root $(t^{-10}, t^{-3}(4 + O(t^2)), W_1, W_2) \in L^4 \setminus \mathcal{O}_L^4$ annihilating raw $F_{\mathrm{R28\text{-}B1}}$ mod $t^{85}$, proving **NO Global-$(K^*)^4$ certificate exists**. $\blacksquare$

### Corollary 4.2 (Harder Unit-Twisted Upgrade `BOSS-R28-B1+` — `Bounded-\mathcal{O}_{K^*}^4`, `[Proved here]`)
Replacing $U = 1$ by the non-constant global unit twist $U = 1 + t X Y$, the coupled degree-$6$ polynomial (still quartic mod $t$!)
$$F_{\mathrm{R28\text{-}B1+}}(X, Y, W_1, W_2) \;:=\; (1 + t X Y)\,\bigl(Q_1^2 - 2 Q_2^2\bigr) \;+\; t\, Q_3^2$$
closes by `Theorem 2.2` (`with_unit_twist = True`) with **ZERO extra Kochen switches** (still exactly 7 generators, ZERO $0/0$ basepoints, formal Rank-2 $c \in t^4 \mathcal{O}_{K^*}$!). Verified via exact 6-var `rf_eq` in [check_4_5_b1_plus_unit_twisted_upgrade](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r28_p1_quartics_and_d4_cliff.py#L2347).

---

## §5. Honest Distilled `[Open]` Frontier at the $d = 4$ Quartic Cliff

Our theorems (`1.1`, `1.2`, `2.1`, `2.2`, `3.1`, `3.2`, `3.3`, `4.1`) completely resolve global infinity-smoothness, strength-$m$ zero-free quartics, arbitrary-$n$ single-quadric and anisotropic-quadratic-pair curved tubes (including the entire `TAME-CONTAINS-WILD` transfer for `Q_1^2 - alpha Q_2^2 + t Q_3^2`), universal $d$-slot outer domination, and the $p \ge 29$ Hessian-rank $\le 2$ structural dichotomy. Exactly **three genuine mathematical obstructions (`[Open]`)** remain before an unconditional all-$n$ `UKP_n` theorem for degree-$4$ quartics:

1. **`[Open O1]` — General Curved Singular Cones Beyond Quadratic-Pair Tubes (`Theorem 3.2` Gap):**
   At $p \ge 29$, `Theorem 3.2` proves every singular $\mathbb{F}_p$-zero of a no-smooth-point $F_4$ has Hessian rank $\le 2$ with anisotropic rank-$2$ part — matching `Q_1^2 - alpha Q_2^2` *locally* at each singular point! Passing from **pointwise Hessian rank $\le 2$** to a **global polynomial factorization** $F_4 = Q_1^2 - \alpha Q_2^2$ (or a bounded-strength combination of $\le O(1)$ quadrics and linear forms in $\mathbb{F}_p[\mathbf{X}]$) — ruling out higher-degree non-quadratic singular cones of unbounded linear rank (e.g., quartics whose singular locus has triple points $Q_{\mathbf{v}} \equiv 0$ of rank $0$!) — remains `[Open]`.
2. **`[Open O2]` — Small-Prime Split-Hessian Cones ($p \in \{5, 7, 11, 13, 17, 19, 23\}$):**
   `Proposition 3.2b` constructs explicit ternary quartics at $p = 5, 7$ with a **rank-$2$ SPLIT Hessian** $X_1 X_2$ at $(1, 0, 0)$ yet ZERO smooth $\mathbb{F}_p$-points! Classifying all small-$p$ no-smooth-point quartics (where the hyperelliptic discriminant curve $y^2 = D(s)$ attains its Hasse–Weil lower defect and avoids all nonzero squares in $\mathbb{F}_p$) is `[Open]`.
3. **`[Open O3]` — Arbitrary Wild Fibers $G(\mathbf{X})$ Inside `TAME-CONTAINS-WILD`:**
   `Theorem 2.2` proves an **exact bi-equivalence**: closing the tame quartic $U(Q_1^2 - \alpha Q_2^2) + t Q_3^2$ is **equivalent** (modulo 4 universal generators) to closing the arbitrary-degree hidden fiber $G(\mathbf{X}) = Q_3|_{\{Q_1 = Q_2 = 0\}}$! In particular, embedding a Track A2 non-birational $S_5$ quintic (`BOSS-R28-A2`) or a Track B2/B3 wild multi-variable surface (`BOSS-R28-B2`/`B3`) as $G$ inside $Q_1^2 - \alpha Q_2^2 + t Q_3^2$ transfers directly via `Theorem 2.2`, meaning unconditional all-$n$ quartics **genuinely require** solving all-degree bounded `UKP_m` on the reduced fiber $G$ — rigorously confirming that `TAME-CONTAINS-WILD` is a structural **equivalence**, not a removable artifact!
