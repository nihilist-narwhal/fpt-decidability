# Round 31 Division-A (Pillar 1 — All-Degree 2-Var $\Phi^{\mathcal{O}}(2, d, p) < \infty$: Wall `W2`, Wall `W1`, Char-$2/3$ Wild, & `(A1)+(A2)` Downgrade) Red-Team Boss Specification & Live Audit Log (`LAB_R31_REDTEAM_DIVA.md`)

- **Division-A Referee:** `@hostile-referee` (Dedicated Pillar-1 Division-A Adversarial Auditor — `CF_SPINE` Standard)
- **Target Division-A Tracks:**
  - **Track A1 (`@p1-degp2-closure`):** `lab/LAB_R31_P1_W2_TAME_ON_WILD_BELOW_P2.md` + `lab/lab_r31_p1_w2_tame_on_wild_below_p2.py`
  - **Track A2 (`@p1-varprec-repair`):** `lab/LAB_R31_P1_W1_WILD_ON_WILD_QPP.md` + `lab/lab_r31_p1_w1_wild_on_wild_qpp.py`
  - **Track A3 (`@p1-ukp3-ukpn-scaling`):** `lab/LAB_R31_P1_CHAR23_WILD_AND_A1A2_DOWNGRADE.md` + `lab/lab_r31_p1_char23_wild_and_a1a2_downgrade.py`
- **Companion Standalone Verifier (`944` lines):** [lab_r31_redteam_diva.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_redteam_diva.py)
- **Phase A Gate Status:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r31_redteam_diva.py` $\implies$ **`LAB_R31_REDTEAM_DIVA_PASS a1=5 a2=5 a3=5 total=15`** (`EXIT = 0`, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`).
- **Scope & Guardrails:** Strictly file-disjoint inside `lab/` ONLY (`README.md`, `lean/`, `phase*/`, `notes/` strictly untouched!). 100% `#151`-legal, Zero-Krull, Zero char-$p$ AKE, Zero resolution of singularities, sharp domain tags, strict `CF_SPINE` honesty.

---

## Phase A — The Three Round-31 Division-A Endgame Bosses

### 1. `BOSS-R31-A1` — Wall `W2` (Char-5 $Y$-Monic Degree-$10 = 2 p$ Nonlinear Tame-on-Wild $Q_5(X, Y)^2$ Tube!) — Target: `@p1-degp2-closure` (Track A1)

#### Verbatim Polynomial Family (`Bounded-\mathcal{O}_{K^*}^2`, $p = 5$, $\deg_Y = 10 = 2 p$, Strictly $Y$-Monic, ALL $k \ge 1$ and $m \ge 5 k + 10$, Modeling Arbitrary Rank-2/Rank-3 $1 \ll v(b) \ll v(c)$!)
Over $L = \mathbb{F}_5((t))$ (and uniformly over EVERY arbitrary-rank $K^* \equiv \mathbb{F}_5((t))$ with $b := \pi_k$ and $c := \pi_m$, $v(b) \ge 1, v(c) \ge 5 v(b) + 10$), set the **irreducible non-AS wild degree-5 tube**
$$Q_5(X, Y) \;:=\; Y^5 \;+\; t b X Y^4 \;+\; b^3 X^3 Y^2 \;+\; 2 b^4 X^4 Y \;+\; b^5 X^5 \;+\; t b^5 X^4,$$
with unit perturbation $R_0(X, Y) := 1 + t(Y^2 + X Y)$, cross-coupling $P_{\mathrm{cross}} := t^{k+2} c X Y^4 Q_5(X, Y)$, and top non-AS perturbation $P_{\mathrm{top}} := t^{5k+8} X^6 Y^9$, and expand the **unfactored, non-AS, strictly $Y$-monic** degree-$10$ curve:
$$F_{k, m}^{\mathrm{31A1}}(X, Y) \;:=\; Q_5(X, Y)^2 \;+\; 2\, t^2 b^{10} X^8\, R_0(X, Y) \;+\; t^{k + 2} c X Y^4 Q_5(X, Y) \;+\; t^{5 k + 8} X^6 Y^9 \;+\; 2\, t c^2 \;\in\; \mathbb{F}_5[t][X, Y].$$

#### Verified Adversarial Properties (`A1-1..5` in [lab_r31_redteam_diva.py#L485-L628](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_redteam_diva.py#L485-L628))
1. **Strictly $Y$-Monic $\deg_Y = 10 = 2 p$, Non-AS, Wild Irreducible $Q_5$ (`A1-1..2`):** $[Y^{10}] F = 1$, $[Y^9] F \neq 0$. At $X = 0$, $Q_5(X, Y)$ has **single pure $X$-Newton segment $(5, 0) \to (0, 4)$** ($\gcd(5, 4) = 1$), proving **$Q_5(X, Y)$ is 100% IRREDUCIBLE over $\overline{L}((X))$** (ZERO rational roots in $L(X)$!). Simultaneously, on $v(X) = 0$ at $Y = b X W$, $Q_5 / (b^5 X^5) \equiv W^5 + W^2 + 2 W + 1 \pmod t$ has **`DDF = [1, 4]`** (1 simple real bounded Hensel sheet $Y = b x + \dots$ on **ALL `4/4` $x \in \mathbb{F}_5^\times$** hitting the anisotropic barrier `10k + 2`, plus an irreducible quartic cofactor!).
2. **100% Pointless on $\mathcal{O}_{K^*}^2$ in Arbitrary Rank + Multi-Regime Staircase (`A1-3..4`):** Because $-2 \equiv 3 \in \mathrm{NS}_5$, $v(Q_5^2 + 2 t^2 b^{10} X^8 R_0) = \min(2 v(Q_5), 10 k + 2 + 8 v(X))$ is **ALWAYS EVEN**, BOTH $P_{\mathrm{cross}}$ (by AM-GM) and $P_{\mathrm{top}}$ are strictly subdominant everywhere on $\mathcal{O}_{K^*}^2$, while $v(2 t c^2) = 2 m + 1$ is **ALWAYS ODD**! Live staircase across `(1,15), (1,17), (2,20), (2,22)`: Outer $Y^{10}$ (`0`) $\to$ Shell off-sheet (`10k`) $\to$ Live real sheet $Q_5 = 0$ (`10k + 2`) $\to$ Cusp collision $X = t, t^2$ (`10k + 10, 10k + 18`) $\to$ Exact floor `2m + 1` at $(0, 0)$!
3. **Strict `Bounded-\mathcal{O}_{K^*}^2` (`A1-5`):** At $X = t^{-(k+2)}$, rescaling $Y = t^{-(k+4)} Z$ yields $Z^{10} + Z^9 + O(t)$, lifting $Z_0 = 4$ to a **live unbounded Hensel root $(t^{-(k+2)},\; 4 t^{-(k+4)} + \dots) \in L^2 \setminus \mathcal{O}_L^2$**!

#### Challenge for Track A1 (`@p1-degp2-closure`)
1. From **raw expanded $F_{k, m}^{\mathrm{31A1}}(X, Y)$**, construct an **$O(1)$-complexity, $(k, m)$-independent, arbitrary-rank (formal Rank-3 `(t, b, d, X, Y)`), zero-basepoint `Bounded-\mathcal{O}_{K^*}^2` `rf_eq` certificate** crushing `BOSS-R31-A1` across `(1,15), (1,17), (2,20), (2,22)` with 100% blind recovery + independent non-tautological per-leaf live Laurent cross-evals (including ON the lifted real sheets of $Q_5 = 0$)!
2. **Smash Wall `W2`** (`Q_p^m` tame-on-wild repeated tubes, $2 \le m < p$) and prove **unconditional all-$p \ge 5$ $\Phi^{\mathcal{O}}(2, \deg_Y < p^2, p) < \infty$** modulo ONLY wild-outer $Q_m^p$ tubes (interlocking with Track A2)!

---

### 2. `BOSS-R31-A2` — Wall `W1` (Char-3 $Y$-Monic Degree-$9 = p^2$ Coupled Wild-on-Wild $Q_3(X, Y)^3$ Tube + Live Non-Rational $J = 6, r = 1$ Wild Lucas Jump!) — Target: `@p1-varprec-repair` (Track A2)

#### Verbatim Polynomial Family (`Bounded-\mathcal{O}_{K^*}^2`, $p = 3$, $\deg_Y = 9 = 3^2$, Strictly $Y$-Monic, ALL $k \ge 1$ and $m \ge 3 k + 4$, Modeling Arbitrary Rank-2/Rank-3 $1 \ll v(b) \ll v(c)$!)
Over $L = \mathbb{F}_3((t))$ (and uniformly over EVERY arbitrary-rank $K^* \equiv \mathbb{F}_3((t))$ with $b := \pi_k$ and $c := \pi_m$, $v(b) \ge 1, v(c) \ge 3 v(b) + 4$), set the **irreducible non-AS wild degree-3 tube**
$$Q_3(X, Y) \;:=\; Y^3 \;+\; b X Y^2 \;+\; b^2 X^2 Y \;+\; t b^3 X^2,$$
and expand the **unfactored, non-AS, strictly $Y$-monic** char-3 degree-$9$ curve sitting squarely on R30 `A2`'s `W1` wall:
$$F_{k, m}^{\mathrm{31A2}}(X, Y) \;:=\; Q_3(X, Y)^3 \;+\; t b^9 X^6\bigl(1 + t Y^2\bigr) \;+\; \underbrace{t^2 b^5 X^4 Y^4}_{P_{J6}} \;+\; t^{3 k + 6} X^5 Y^8 \;+\; t^2 c^3 \;\in\; \mathbb{F}_3[t][X, Y].$$

#### Verified Adversarial Properties (`A2-1..5` in [lab_r31_redteam_diva.py#L635-L771](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_redteam_diva.py#L635-L771))
1. **Strictly $Y$-Monic $\deg_Y = 9 = 3^2$, Non-AS, + Live Non-Rational $J = 6, r = 1$ Wild Lucas Jump (`A2-1`):** $[Y^9] F = 1$, $[Y^8] F = t^{3k+6} X^5 \neq 0$. Blind Hasse–Schmidt differentiation yields
   $$D_Y^{(3)} F_{k, m}^{\mathrm{31A2}}(X, Y) \;=\; 2 b^3 X^3 Y^3 \;+\; t^2 b^5 X^4 Y \;+\; b^6 X^6 \;+\; 2 t^{3k+6} X^5 Y^5,$$
   with **ALL THREE `W1` terms $2 c_6 Y^3 + c_4 Y + c_3$ live and nonzero**, whose core cubic at $X = 1, Y = b(1 + W)$ is **$2 W^3 + t^2 W + t^2$** — $t$-Eisenstein $(3, 2)$, **100% IRREDUCIBLE over $\overline{\mathbb{F}_3}((t))$** (ZERO rational roots in $L(X)$!)!
2. **Irreducible $Q_3$ with Live Real Sheet + Ramified Quadratic Sheet (`A2-2`):** $Q_3(X, Y)$ has **single $X$-Newton segment $(3, 0) \to (0, 2)$** ($\gcd(3, 2) = 1$, **100% irreducible over $\overline{L}((X))$**!). On $v(X) = 0$, $Q_3$ has BOTH a **live real bounded Hensel sheet** $Y = 2 t^{k+1} + \dots$ (hitting barrier `9k + 1` on `2/2` $x \in \mathbb{F}_3^\times$) AND a **ramified quadratic sheet** at $Y = b x$ ($v(Q_3) = 3 k + 1$)!
3. **100% Pointless on $\mathcal{O}_{K^*}^2$ in Arbitrary Rank (All 3 Mod-3 Classes!) + Live Unbounded Root (`A2-3..5`):** The three core terms occupy **ALL THREE distinct mod-3 classes** (`0` for $Q_3^3$, `1` for $t b^9 X^6(1 + t Y^2)$, `2` for $t^2 c^3$), while BOTH $P_{J6}$ and $P_{\mathrm{top}}$ are strictly subdominant everywhere on $\mathcal{O}_{K^*}^2$! Live staircase across `(1,7), (1,9), (2,10), (2,12)`: `0` $\to$ `9k` $\to$ `9k + 1` $\to$ `9k + 7, 9k + 13` $\to$ Exact floor `3m + 2` at $(0, 0)$! Simultaneously, at $X = t^{-(k+2)}$, $Y = t^{-(2k+4)} Z$ yields $Z^9 + Z^8 + O(t)$ with **live unbounded Hensel root $(t^{-(k+2)},\; 2 t^{-(2k+4)} + \dots) \in L^2 \setminus \mathcal{O}_L^2$**!

#### Challenge for Track A2 (`@p1-varprec-repair`)
1. From **raw expanded $F_{k, m}^{\mathrm{31A2}}(X, Y)$**, construct an **$O(1)$-complexity, $(k, m)$-independent, arbitrary-rank (formal Rank-3 `(t, b, d, X, Y)`), zero-basepoint `Bounded-\mathcal{O}_{K^*}^2` `rf_eq` certificate** crushing `BOSS-R31-A2` across `(1,7), (1,9), (2,10), (2,12)` with 100% blind recovery + independent non-tautological per-leaf live Laurent cross-evals (including ON the real sheet of $Q_3 = 0$ and the ramified sheet)!
2. **Attack Wall `W1`** ($Q_p^p$ coupled wild-on-wild tubes, $Q_m^p$ wild-outer tubes, char-3 $J = 6, r = 1$ wild Lucas jump, and char-2 length-2 Witt doubling) and determine honestly whether 100% all-degree 2-var $\Phi^{\mathcal{O}}(2, d, p) < \infty$ falls or isolate the exact minimal surviving `W1` obstruction!

---

### 3. `BOSS-R31-A3` — Small-Prime Wild Char-2 Non-AS Quartic ($\deg_Y = 4 = 2^2$) with Dynamic Split/Inert $X$-Coupled Quadratic Tube & Deep Wild Refill! — Target: `@p1-ukp3-ukpn-scaling` (Track A3)

#### Verbatim Polynomial Family (`Bounded-\mathcal{O}_{K^*}^2`, $p = 2$, $\deg_Y = 4 = 2^2$, Strictly $Y$-Monic, ALL $k \ge 1$ and $m \ge k + 3$, Modeling Arbitrary Rank-2/Rank-3 $1 \ll v(b) \ll v(c)$!)
Over $L = \mathbb{F}_2((t))$ (and uniformly over EVERY arbitrary-rank $K^* \equiv \mathbb{F}_2((t))$ with $b := \pi_k$ and $c := \pi_m$, $v(b) \ge 1, v(c) \ge v(b) + 3$), set the **irreducible $X$-coupled quadratic tube** $Q_2(X, Y)$ and non-constant scale $S_k(X)$:
$$Q_2(X, Y) \;:=\; Y^2 \;+\; t b X Y \;+\; b^2 X^2 \;+\; t b^2 X^3, \qquad S_k(X) \;:=\; t b^2 X^2,$$
and expand the **unfactored, strictly non-ASW (`[Y^3] != 0`), strictly $Y$-monic** char-2 quartic:
$$F_{k, m}^{\mathrm{31A3}}(X, Y) \;:=\; Q_2(X, Y)^2 \;+\; S_k(X)\, Q_2(X, Y)\bigl(1 + t^2 b X Y\bigr) \;+\; S_k(X)^2\bigl(1 + t X^2 + t Y^2\bigr) \;+\; t^{k + 4} X^3 Y^3 \;+\; t c^4 \;\in\; \mathbb{F}_2[t][X, Y].$$

#### Verified Adversarial Properties (`A3-1..5` in [lab_r31_redteam_diva.py#L778-L922](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_redteam_diva.py#L778-L922))
1. **Strictly $Y$-Monic Char-2 Non-AS Quartic (`A3-1`):** $[Y^4] F = 1$, $[Y^3] F = t^{k+4} X^3(1 + t^{2k-1}) \neq 0$ (strictly non-ASW, non-constant $S_k(X)$!), with outer anisotropic char-2 quadratic form $\Phi_2(Q, S) = Q^2 + Q S + S^2$ (`W^2 + W + 1` has `DDF = [2]`).
2. **Irreducible $Q_2$ with Dynamic Split-vs-Inert Phase Transition on $v(X) = 0$ (`A3-2`):** Setting $s = X^{-1}, Y = b s^{-2} \widetilde{Y}$ gives $\widetilde{Y}^2 + t s \widetilde{Y} + s^2 + t s$ — **single Newton segment $(2, 0) \to (0, 1)$ in $s$** ($\gcd(2, 1) = 1$, **100% irreducible over $\overline{L}((X^{-1}))$, ZERO rational roots in $L(X)$!**). Simultaneously, on the SAME unit sphere $v(X) = 0$:
   - At **$X = 1$**: $Q_2(1, Y) = 0$ **SPLITS into TWO distinct live real bounded Hensel sheets** ($Y = b + \dots$ and $Y = b + t b + \dots$), BOTH hitting barrier `4k + 2`;
   - At **$X = 1 + t$**: $Q_2(1 + t, Y)$ turns **INERT** ($U^2 + t U + t^2$, `v(Q_2) = 2k + 2`), entering the anisotropic $\Phi_2(Q_2, S_k)$ core at `4k + 2`!
3. **100% Pointless on $\mathcal{O}_{K^*}^2$ in Arbitrary Rank + Live Unbounded Root (`A3-3..5`):** Everywhere on $\mathcal{O}_{K^*}^2$, $v(\Phi_2(Q_2, S_k)) = 2 \min(v(Q_2), 1 + 2 k + 2 v(X))$ is **ALWAYS EVEN** (with unit perturbations and $P_{\mathrm{top}} = t^{k+4} X^3 Y^3$ strictly subdominant everywhere!), while $v(t c^4) = 4 m + 1$ is **ALWAYS ODD**! Live staircase across `(1,4), (1,6), (2,5), (2,7)`: `0` $\to$ `4k` $\to$ `4k + 2` $\to$ `4k + 6, 4k + 10` $\to$ Exact floor `4m + 1` at $(0, 0)$! Simultaneously, at $X = t^{-(k+3)}$, $Y = t^{-(2k+5)} Z$ yields $Z^4 + Z^3 + O(t)$ with **live unbounded Hensel root $(t^{-(k+3)},\; t^{-(2k+5)} + \dots) \in L^2 \setminus \mathcal{O}_L^2$**!

#### Challenge for Track A3 (`@p1-ukp3-ukpn-scaling`)
1. From **raw expanded $F_{k, m}^{\mathrm{31A3}}(X, Y)$**, construct an **$O(1)$-complexity, $(k, m)$-independent, arbitrary-rank (formal Rank-3 `(t, b, d, X, Y)`), zero-basepoint `Bounded-\mathcal{O}_{K^*}^2` `rf_eq` certificate** crushing `BOSS-R31-A3` across `(1,4), (1,6), (2,5), (2,7)` with 100% blind recovery + independent non-tautological per-leaf live Laurent cross-evals (hitting BOTH split real sheets at $X = 1$ AND the inert locus at $X = 1 + t$)!
2. **Close unconditional small-prime wild $\Phi^{\mathcal{O}}(2, \deg_Y \le 3, p = 3) < \infty$** + attack **char-2 $\Phi^{\mathcal{O}}(2, \deg_Y \le 4, p = 2) < \infty$**, AND audit/execute the **exact downgrade of R29 `A2 Thm 2` + R30 `A1 Thm R30-A1-3` from $T_p$ to pure r.e. `(A1) + (A2)`**!

---

## Phase B — Sealed Adversarial Audit Log of Division-A Tracks A1, A2, A3 (`3/3` Builder Tracks + `4/4` Master Gate CLEAN PASS!)

> **Status:** **ALL `3/3` Division-A Builder Tracks (`A1`, `A2`, `A3`) + Unified `4/4` Division-A Master Gate SEALED CLEAN PASS** (`EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0` across all `4` verifiers, `0` broken/blank links across all `4` reports, `100%` `#151`-legal, strictly file-disjoint inside `lab/` — `README.md`, `lean/`, `phase*/`, `notes/` untouched!).
> Independent Phase-B catch regressions (`PB-1..9`): [verify_phase_b_catches](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_redteam_diva.py#L930-L1175) (`LAB_R31_REDTEAM_DIVA_PASS a1=5 a2=5 a3=5 pb=9 total=24`, `1,200` lines).

### B.1 Track-by-Track Sealed Verdict & Catch Ledger (`CF_SPINE` Standard)

| Track & Owner | Report & Standalone Verifier | Sealed Machine Gate (`STRICT_AST8 = 0`, `EXIT = 0`) | Boss KO & Hostile Fuzz | Phase-B Catches Found, Verified, & Sealed |
|---|---|---|---|---|
| **Track A1** (`@p1-degp2-closure`) | [LAB_R31_P1_W2_TAME_ON_WILD_BELOW_P2.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R31_P1_W2_TAME_ON_WILD_BELOW_P2.md#L1-L203) (`203` lines, `39/39` links) & [lab_r31_p1_w2_tame_on_wild_below_p2.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_p1_w2_tame_on_wild_below_p2.py#L1-L3657) (`3,657` lines) | `s1=5 s2=4 s3=3 s4=6 total=18` | **`BOSS-R31-A1` KO:** 5-var formal Rank-3 (`26` `rf_eq`s, `59` live evals, 5-piece blind recovery, **`126/126`** independent hostile fuzz PASS) | **`R31-A1-1(1a–1d)`**, **`R31-A1-2(2a–2b)`**, **`R31-A1-3`**, **`R31-A1-3b`** (`#653` $\to$ `#654` $\to$ `#655` $\to$ `#656` $\to$ SEALED `#657`) |
| **Track A2** (`@p1-varprec-repair`) | [LAB_R31_P1_W1_WILD_ON_WILD_QPP.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R31_P1_W1_WILD_ON_WILD_QPP.md#L1-L243) (`243` lines, `50/50` links) & [lab_r31_p1_w1_wild_on_wild_qpp.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_p1_w1_wild_on_wild_qpp.py#L1-L2740) (`2,740` lines) | `s1=6 s2=7 s3=6 s4=18 total=37` | **`BOSS-R31-A2` KO:** 5-var formal Rank-3 (`18/18` checks, blind recovery, **`172/172`** independent hostile fuzz PASS) | **`R31-A2-1`**, **`R31-A2-2`**, **`R31-A2-3`** (`#629` $\to$ `#634` $\to$ SEALED `#635`) |
| **Track A3** (`@p1-ukp3-ukpn-scaling`) | [LAB_R31_P1_CHAR23_WILD_AND_A1A2_DOWNGRADE.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R31_P1_CHAR23_WILD_AND_A1A2_DOWNGRADE.md#L1-L254) (`254` lines, `36/36` links) & [lab_r31_p1_char23_wild_and_a1a2_downgrade.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_p1_char23_wild_and_a1a2_downgrade.py#L1-L2083) (`2,083` lines) | `s1=7 s2=5 s3=5 s4=6 total=23` | **`BOSS-R31-A3` KO:** 5-var formal Rank-3 (`6/6` checks, split/inert blind recovery, **`436/436`** independent hostile fuzz PASS) | **`R31-A3-1` + `1b`**, **`R31-A3-2` + `2b`**, **`R31-A3-3`** (`#631` $\to$ `#640` $\to$ `#642` $\to$ `#645` $\to$ SEALED `#646`) |
| **Red-Team Div-A** (`@hostile-referee`) | [LAB_R31_REDTEAM_DIVA.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R31_REDTEAM_DIVA.md#L1-L105) (`105` lines) & [lab_r31_redteam_diva.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r31_redteam_diva.py#L1-L1200) (`1,200` lines) | `a1=5 a2=5 a3=5 pb=9 total=24` | All `3` Phase-A Boss specs (`15/15`) + `9` Phase-B catch regressions (`PB-1..9`) | Locked `734/734` total independent hostile Laurent fuzz points across `A1` (`126`) + `A2` (`172`) + `A3` (`436`)! |

### B.2 Summary of Audited Catches & Certified Pillar-1 Landmarks

1. **Track A1 (`R31-A1-1(1a–1d)`, `R31-A1-2(2a–2b)`, `R31-A1-3`, `R31-A1-3b`, locked in `PB-7..9`):**
   - Eliminated the `WEIER-STRIP L68(ii)` ball-only circular loop at $D \ge 2 p + 2$ (`2(p+1) = 2p + 2 > 2p + 1` proves zero appearance through $d \in \{2p, 2p+1\}$; `Obs-W2-Ann` & `Obs-Cat-Wild` cleanly isolated `[Open]` starting ONLY at $D \ge 2p + 2$); fixed bi-inseparability omissions on $\bar{Q}_1 = t Y^{10} + Y^5 - X$ (`125 > D^2` zeros) and $G_{\mathrm{ce2}} = (Y^5 - X^2)^2 + 2 t(X - c)^4 + 2 t d^2$ via exact integer/fractional Tschirnhaus $L$-squeeze; fixed Laurent-chart pole at $X = 0$ on $G_{\mathrm{laur}} = t X_2 Y^6 + Y^5 + X Y + 2 t X^6$ via $\eta_{\mathrm{cut}}$ split + strengthened local-monomial-floor invariant $\mathcal{P}_{\mathrm{loc}}(m_1, m_1)$ ($C_{\mathrm{fl}} \le m_1$); proved explicit composite-$m p$ non-additive winning-pure-power peel & `(A1)+(A2)` 1D LP duality (rejecting $Y^{10} + 2 t^5 X^5 Y^5 + t^{100}$); fixed `Case 3` $r \neq 0$ $\bar{B}_1 = -2 t \widehat{U}^5$ via Tschirnhaus $L$-squeeze.
   - **Certified Landmark (`[Proved]`):** **Unconditional All-$p \ge 5$ $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le 2 p - 1, p) < \infty$** (doubling the R30 degree barrier, both monic & non-monic, pure `(A1)+(A2)`!), plus complete smashing of Wall `W2` through $d \in \{2 p, 2 p + 1\}$ modulo **ONLY** Wall `W1` ($Q_2^p$), plus verbatim `BOSS-R31-A1` formal-Rank-3 KO!
2. **Track A2 (`R31-A2-1..3`, locked in `PB-1..3`):**
   - Falsified original `Thm W1-3(A)` (*"no irrational cubic extension forced"*) via $F_{\mathrm{ce}} = Y^9 + Y^6 + Y^4 + (1 + t X)Y^3 + Y^2 + 2(1 + t X)Y + c_0$ ($D_Y^{(3)} F_{\mathrm{ce}} = 2 \partial_Y F_{\mathrm{ce}}$, `DDF = [3]`), sealed $\Delta_{31} = 0$ sub-branches and `Branch 2(iii)` deep-$c$ scope; fixed `Thm W1-2(D2-ii)` $s \ge 1$ exact margin ($q_R \ge m + 1, v(c) > m p s$), sequential multi-root PoU, and local-unit regularization; fixed `Check 2A(i)` PoU mismatch ($H_{u,-}^2 + H_{u,+}^5 \neq 1 \to q_W = 8/27$) and `wprec = 18`.
   - **Certified Landmark (`[Proved]` / `[Obstruction]`):** Exact `W1` Tier-1 closure theorems (`Thm W1-1`, `W1-2`, `W1-2b`, `W1-3` corrected branches) + honest minimal surviving `W1` obstruction isolation (`Q_m^p` / `Q_p^p` higher-branch coupling) + verbatim `BOSS-R31-A2` formal-Rank-3 KO!
3. **Track A3 (`R31-A3-1 + 1b`, `R31-A3-2 + 2b`, `R31-A3-3`, locked in `PB-4..6`):**
   - Falsified char-2 $m = 2$ cubic peeling via runaway $F_0 = t^3 Y^3 + Y^2 + t^2 X^4 + t^{101}$ ($k_0 = 3 > w = 2$) & $R_{\mathrm{cub2}} \equiv 0$ witness $(t Y + 1)(Y^2 + X^2 + t)$, replaced with exact 1-step arbitrary-rank algebraic Weierstrass split $D^3 F = U_{\mathrm{cub}} D Q_{\mathrm{eff}} + c_3 R_{\mathrm{cub2}}^3$ + constructive `C3` lift; fixed `Thm A3-1` for `Thm 2.2` interior winners (`F_int`) and tent-peak ties (`F_peak`) via closed-ball `(3a)` + child-box `(3b)` (`v(c_k) >= ceil(M_i/p)`) + `Thm 3.1(4)` $\widetilde{A}_2 = 0$ ball excision; falsified char-2 quartic Regime I overclaim via `F_lin4` & `F_insep`, moving surviving degree-4 $m_+ = 2$ tails honestly to `Prop. A3-5(2)` `[Open]`.
   - **Certified Landmark (`[Proved]`):** **Complete `(A1) + (A2)` downgrade** of R29 `A2 Thm 2` + R30 `Thm R30-A1-3` (all $\deg_Y \le p$ for $p \ge 5$, ZERO $T_p$!) + **Unconditional Small-Prime Wild $\Phi^{\mathcal{O}}_{(A1)+(A2)}(2, \deg_Y \le 3, p) < \infty$ for ALL primes $p \ge 2$** (including char $2$ & char $3$ monic + non-monic!) + char-2 quartic $\deg_Y = 4$ ASW / non-ASW Tier-1 closure (`Prop. A3-5` sharp `[Open]` tail) + verbatim `BOSS-R31-A3` formal-Rank-3 KO!

---

*End of Round 31 Division-A Red-Team & Hostile Audit Report (`4/4` Division-A scripts `EXIT = 0`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `0` broken links, `102/102` total verified checks across Division A).*
