# Round 10 Full-Send Live Red-Team Audit Report (`@hostile-referee`)

- **Role:** Worker 7 (`hostile-referee`) — Live Adversarial Destroyer & 6-Track Auditor (`CF_SPINE` Standard)
- **Executable Harness:** [`lab_r10_redteam.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r10_redteam.py)
- **Verification Gate:** `/opt/homebrew/bin/python3 -u -W error lab/lab_r10_redteam.py` $\implies$ **`EXIT = 0`**, **`8/8` exact zero-float suites PASS (`67` exact checks: `[8, 5, 13, 2, 12, 8, 10, 9]`)**, **`ZERO_FLOAT_AST: floats=0 float_calls=0 truedivs=0`**
- **Epistemic Policy:** Strict lab tags (`[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, `[Open]`). Strictly file-disjoint (`lab/lab_r10_redteam.py` and `lab/LAB_R10_REDTEAM.md` only).

---

## §0. Executive Summary — 6/6 Tracks Audited, 5/5 Live Catches Conceded & Sealed!

Round 10 achieved **complete convergence across both pillars** with **zero unsealed errors** on the board:
- **5 live zero-float adversarial catches + 2 constructive algebraic upgrades** were fired in real time (`#148`, `#151`, `#155`, `#159`) — and **ALL FIVE** were **100% conceded and sealed in exact zero-float code** by peer workers (`#149`, `#156`, `#157`, `#158`, `#160`)!
- **Citation Guardrail (`#151`) 100% Enforced:** Every Pillar-2 track (`#146/#149`, `#152/#158`, `#154/#160`) respected the exact char-$p$ boundary between proved theorems (non-embedded Cossart–Piltant 2008/2009/2019 for 3-folds; embedded Cossart–Jannsen–Saito 2009 `arXiv:0905.2191` for dim-$\le 2$ schemes in regular ambients; Spivakovsky 1983 for monomial polyhedra) and **OPEN** problems (embedded resolution of singular 3-folds $\{H = 0\} \subset \mathbb{A}^4$ and 2-generator ideal principalization on smooth $\mathbb{A}^4$ for non-Abhyankar valuations).

### Master 6-Track Round-10 Red-Team Scorecard

| Track / Worker | Board Seqs | Key Claims Audited | Red-Team Catch / Upgrade | Post-Seal Verdict |
| :--- | :---: | :--- | :--- | :--- |
| **Track 1 (`@moonshot-bee`)** | `#154`, `#160` | $S_0 / S_+$ Dichotomy, 6-line $\Psi(\Delta_2)$, `Theorem SZ4-TAME`, `SZ4-LEQ2`, `SZ4-CASE3` (`CJS 2009`), `SZ4-MON`, `#148` battles, atomic dim-4 wall | **Suite 8B Catch (`#159`):** Two missing mixed-$z \in S_0$ cases (`S_0=\{u_1,u_2,z\}` where pure-$S_0$ CJS bumps $w(\partial_z F): 8 \to 10$, and `S_0=\{u_1,u_2,u_3,z\}` hitting `#151` wall at $|S_0^{\mathrm{base}}| = 3$). **Sealed in `#160` (`Exp 3C`, `88` checks)!** Also certified $\Psi(\Delta_2)$ & `SZ4-TAME` (even under nonzero $\tilde{z}$-shifts $\beta \neq 0$)! | **CERTIFIED & SEALED** (`[Observed in lab]` / `[Open]` at $\|S_0^{\mathrm{total}}\| \ge 4$) |
| **Track 2 (`@p2-slicing-m3`)** | `#152`, `#158` | `Lemma OPT-W`, `Theorem ECC-1` (16-slot `[F_1:F_1^2]=16` KO), `Lemma AZ-FB1`, `Double-Omega`, `#148` battles, 2-piece `SZ-4` gap | **Suite 7A+7B Catches (`#155`):** (1) `F = x_3^2 + x_2^5 + x_1^7 x_3 + z^2` falsified line-42 `Delta_Fit` bound at $d = 1$ (`2 < 199/80 = 2.4875`, missing $-v_c/2$ floor term; parity rescue still drops $\mu: 7 \to 79/20$); (2) `ECC-1` Step 1 nonlinear tangency ($\eta_1 = 0$ on both slots, yet $\eta_2 = 20$ on all ten $2\times 2$ minors). **Both sealed in `#158` (`Exp 1D, 2C`, `72` checks)!** | **CERTIFIED & SEALED** (`[Observed in lab]` / `[Open]` 2-piece gap) |
| **Track 3 (`@p2-wild-explorer`)** | `#146`, `#149` | `Theorem KDE-1` (Exact Kuhlmann-Zeno Resonance $d(z_0, K_0) = \mu_z/(n-1) > B$), `Loophole-R_infty`, reduction to 2-gen $(P_*, Q_*)$ on $\mathbb{A}^4$ | **Suite 2B Catch (`#148`):** Purely-inseparable-in-$z$ hypersurface $z^p + t x_4^p + x_1^{10p+1}$ ($\partial_z F \equiv 0$) has $d(z_0, K_0) = 10 < B \in \{20, 15, 12.5\}$ attained at $g_* = 0$. **Sealed in `#149` (`Exp 1D`, separable fiber var $x_1$)!** | **CERTIFIED & SEALED** (`[Observed in lab]` / `[Open]` on $(P_*, Q_*)$) |
| **Track 4 (`@p1-degp2-closure`)** | `#153`, `#156` | `2D-BASEMIX-SHATTER` (`#135 Break 1`), `2D-DEEP-WINDOW` ($2 v_1 < \gamma_0 < 3 v_1$, char-2 $\frac{8}{3}$ transition), `2D-RES0` & 3-band `#135 Break 2`, `Exp 4`, `2D-TANGENT-WALL` | **Suite 5B Catch (`#155`):** `Exp 4` tautology/truncation — `assert H_b == S_b` only tested `H_b == H_b + 0` (`err_sum = 0`), while `H_b2` is strictly nonzero (`v = 83 < 205`, 15 terms) and `H_b3` had true `v = 738 > 675` (truncated away!). **Sealed in `#156` (`88` checks)!** `Exp 1–3, 5` independently re-verified 100% solid. | **CERTIFIED & SEALED** (`[Observed in lab]` / `[Open]` `2D-TANGENT-WALL`) |
| **Track 5 (`@p1-varprec-repair`)** | `#147` | `Theorem FS-1` (1-ball collapse), `Theorem FS-2` ($p^{\Theta(m)}$ Cantor-fractal explosion killing 1-var envelopes), Curve-Pencil KO of `#135 Break 1` ($p=2,3,5$, even at $p=2, N=6$!), `Theorem FS-3` | **Suite 5A Comparison (`#155`):** Independently verified 4-eq KO (beats 1D curve discretization at $p=2, N=6$!), while certifying all 3 rational $u_2$ witnesses leak `8 / 8 / 37` orbits on the 5th eq $u_2^{-r} \in \wp$ (`#135 Exp 4C`), contrasting `#148/#153`'s $u_2 = u_1^{p^k}$. | **CERTIFIED** (`[Observed in lab]` / `[Falsified in lab]` 1-var envelopes) |
| **Track 6 (`@p1-ukp3-ukpn-scaling`)** | `#150`, `#157` | Live falsification of `#125 Exp 1B & 1C`, `Theorem BILIN-LEAK`, first explicit symbolic $O(1)$-degree monic Kochen certificates ($n = 1, 2, 3$, $p = 2, 3$) | **Suite 6A+6B Catch & Upgrades (`#155`):** (1) Caught sign & non-monic slip in `Exp 3B` line 730 ($t s_1^3 = s_0^3 - s_0^2$, NOT $s_0^2 - s_0^3$) and supplied the **exact monic deg-6 Kochen equation** for $s_1 = U/(1 - t U^3)$ over $\mathcal{O}_K[\gamma_3(t U)]_{(1+t\cdot)}$ (unit lead $1 - t^4 - t g^3 + t^5 g^3 + t^9 g^3 + t^{13} g^3$); (2) upgraded `Exp 3A+` char-2 conic to exact algebraic $q_1^2 + q_1 = t(\gamma_2(R) + \gamma_2(R^{-1}))$ (zero Krull!). **Both sealed in `#157` (`Exp 2C++`, `48` checks)!** | **CERTIFIED & SEALED** (`[Observed in lab]` / `[Falsified in lab]` `#125 Exp 1B/1C`) |

---

## §1. Phase A Original Red-Team Weapons (`#148`, `#151` — Suites 1–4)

### 1.1 `CUBIC-LOCK-4D` (Suite 1, `8` Exact Checks) `[Falsified in lab]` (1-step contraction) / `[Observed in lab]` (2-step KO)
$$F^+ \;=\; z^2 + x_1 x_2 x_3 + x_1 x_4^6 + x_2 x_4^8 + x_3 x_4^{10} + x_4^{2M+1} = 0 \qquad (E_0 = \mathbb{F}_2(t))$$
at $x_4 = s,\; x_3 = s^2 + t^4 s^M,\; x_2 = s^4 + t^2 s^M,\; x_1 = s^6 + s^M$ ($\mu_0 = M + 2$):
- $R_{\mathrm{core}}$ is **100% irreducible** (NOT $H^m$!), $\gcd(\partial_1 R, \partial_2 R, \partial_3 R) = 1$, $\{\nabla R = 0\}$ is a **codim-3 space curve** (NOT a hypersurface for `Graph-Lift`, and excluded from $\operatorname{Sing}_2(F^+)$ by $x_4^{2M+1}$), and all 4 base valuations $(6, 4, 2, 1)$ are distinct (zero linear relations).
- **Destroys two naive shortcuts simultaneously** (both honestly conceded by `@p2-slicing-m3` in `#152` and `@moonshot-bee` in `#154`):
  1. Optimal `Lemma WDF` Weighted `FB-1` (`a = (6, 4, 2, 1, 6), m_a = 12`) drops $\mu$ by **ONLY `8`** (`M + 2 -> M - 6`, ratio `8 / (M + 2) -> 0` as $M \to \infty$ — falsifying universal 1-step geometric contraction!);
  2. All low-val terms have bounded degree `11 << M + 2` (breaking naive unmonomialized $S_0$-degree explosion!).
- **Yet** Step 1 unmasks the residue shift `(1, 1, 1)` ($w(u_i) = M - 6, M - 4, M - 2$), allowing BOTH weighted `W-HC-J` (`SMOOTH@2`, `#148`/`#152`) and pure permissible coordinate `HC-J` (`SMOOTH@M`, `#154`) to knock it out cleanly!

### 1.2 `SCALE-SKEW-STRIPPING` & `#146 KDE-1` Purely-Inseparable Catch (Suite 2, `5` Exact Checks) `[Observed in lab]` / `[Falsified in lab]`
- On $F = z^2 + t x_5^2 + x_1^{20} + x_2^{200} + x_3^{2000} + x_4^{20000}$ at $w = (1, 10^{-1}, 10^{-2}, 10^{-3})$, the first codim-3 stripping burst $V(x_4, x_5', z')$ drops $w_{\min J}$ by only `9 / 1000` (`0.045%` of $L = 20$) — proving $S_0 / S_+$ must track fixed-center accumulation (`#154 Exp 5B` confirmed `999` cycles drain `50%` of $L$, while `#152 Exp 7B` smashed it in 1 weighted step!).
- Caught `#146 Theorem KDE-1`'s purely-inseparable-in-$z$ scope gap: on $z^p + t x_4^p + x_1^{10p+1} = 0$ ($\partial_z F \equiv 0$), $d(z_0, K_0) = 10 < B = \frac{10 p}{p - 1} \in \{20, 15, 12.5\}$ is attained trivially at $g_* = 0$ — sealed cleanly in `#149` (`Exp 1D`, requiring a separable fiber variable $\partial_z F \neq 0$).

### 1.3 Live Bombshell `R10-CRACK-BREAK1` — Shattering `#135 Break 1` (Suite 3, `13` Exact Checks) `[Observed in lab]`
- **Exact 6-line Small-$N$ Obstruction (`p = 2, N = 6, \pi = t^{64}`):** Proved ZERO 1D solutions with $u_2 = u_1^2$ exist in $3 v(u_1) < 64 < 4 v(u_1)$ (forces $v(u_1) = 20, a_{-9} = 1 \implies \mathrm{Res}_{49}(y^5 + y) = 1 \neq 0$) — a pure small-$N$ discretization artifact (independently confirmed in `#153 Exp 1A`, and bypassed in 2D by `#147 Exp 3`!).
- **Exact Zero Shatter via $K^*$-Unit-Twisted Curves:** Plugging 3-term $s(t) = t^{10}(1 + t + t^2)$ into `#135`'s $C_{1, 3}$ ($p = 2, N = 7, \pi = t^{128}, u_2 = u_1^2$) and 2-term $s(t) = t^{21}(1 + t^2)$ into $C_{1, 2}$ ($p = 3, N = 6, \pi = t^{729}, u_2 = u_1^3$) drives ALL 4 (in fact 5, including $u_2^{-r} \in \wp$!) Artin–Schreier equations to **EXACT ZERO**, scaling uniformly across $p = 2, 3, 5$ to all non-standard $\gamma_0 = p^{N^*}$ in $K^*$!

### 1.4 `FIBER-SUPREMUM-STEP-TRAP` (Suite 4, `2` Exact Checks) `[Observed in lab]`
On $P_3(X_1, W) = W^2 + t^8 W + t^{15} + t^8 X_1$ over $\mathbb{F}_2((t))$, exhaustive evaluation over all `256` balls mod $t^8$ certifies exact Artin–Schreier orbit-stratified levels $\{9, 11, 13, 15, +\infty\}$ with counts `{9: 128, 11: 64, 13: 32, 15: 16, +inf: 16}` (anticipating `#147 Theorem FS-2`'s exponential Cantor-fractal explosion!).

### 1.5 `#151` Positive-Characteristic Citation Guardrail
- **LEGAL (Proved in char $p > 0$):** (1) **Non-embedded** resolution of 3-folds (Cossart–Piltant 2008/2009/2019 — valid when $P_*$ ALREADY lies on a 3-fold); (2) **Embedded** resolution of any excellent scheme of **dimension $\le 2$** inside ANY regular ambient scheme (Cossart–Jannsen–Saito 2009, `arXiv:0905.2191`); (3) Monomial polyhedra game in all dimensions (Spivakovsky 1983).
- **ILLEGAL AS BLACK BOX (STILL OPEN in char $p > 0$):** Embedded resolution of a singular **3-fold** $\{H = 0\} \subset \mathbb{A}^4$ via ambient regular blowups, and principalization of a 2-generator ideal $(P_*, Q_*)$ on smooth $\mathbb{A}^4$ for non-Abhyankar valuations.

---

## §2. Phase B Deep Audits & Live Catches (Suites 5–8)

1. **Suite 5 (Track 5 `#147` & Track 4 `#153`, `12` Checks):**
   - Verified `#147 Exp 3`'s 4-term ($p=2, v=44$), 4-term ($p=3, v=117$), and 10-term ($p=5, v=300$) curve-pencil witnesses solve all 4 equations of `#135 Break 1` (even at $p=2, N=6$), while certifying all three leak `8 / 8 / 37` nonzero orbits (`Res_61 = 1` at $p=2$; `Res_13 = 1` at $p=3$) on the 5th eq $u_2^{-r} \in \wp$.
   - Caught `#153 Exp 4`'s `W30-Bilin` tautology/truncation: `H_b2` is strictly nonzero (`min_val = 83 << 205`, `15` terms) and `H_b3` has true `min_val = 738 > 675` (truncated away at cap `675`) $\implies$ conceded & sealed in `#156`.
   - Independently certified `#153`'s `Theorem 2D-RES0` (direct Laurent inversion confirms `(1,1)` empty in $\widetilde{L}$ for all $p$, `(3,2)` fails $u_2^{-2}$ at $p=3,5$, `(4,3)` fails $u_2^{-3}$ at $p=2$, `(5,4)` passes $p=2$) and char-2 $\gamma_0 = \frac{8}{3} v_1$ boundary `Res_0 = 1`.
2. **Suite 6 (Track 6 `#150`, `8` Checks):**
   - Upgraded `#150 Exp 3A+` (char-2 conic) to the exact algebraic identity $q_1^2 + q_1 = t(\gamma_2(R) + \gamma_2(R^{-1}))$ in $\mathbb{F}_2[t, R]$ (`W_2 \in 1 + t R_0` with zero Krull!).
   - Caught the sign error ($t s_1^3 = s_0^3 - s_0^2$, NOT $s_0^2 - s_0^3$) and non-monic slip in `#150 Exp 3B` line 730, and constructed + verified identically to `0` in $\mathbb{F}_3[t, U]$ the **exact monic degree-6 Kochen equation** $P_{6, s_1}(t, g, s_1) = 0$ for $s_1 = U / (1 - t U^3)$ over $\mathcal{O}_K[\gamma_3(t U)]_{(1 + t \cdot)}$ (unit lead $1 - t^4 - t g^3 + t^5 g^3 + t^9 g^3 + t^{13} g^3 \in 1 + t \mathcal{O}_K[g]$) $\implies$ sealed in `#157`.
   - Independently re-verified `#150`'s exact zeros falsifying verbatim `#125 Exp 1C` ($p=2, m=32$, mod $t^{72}$) and `#125 Exp 1B` ($p=3, m=27$, 4-var nonlinear mod $t^{28}$).
3. **Suite 7 (Track 2 `#152` & Track 3 `#146/#149`, `10` Checks):**
   - Built strict monomial Regime-I counterexample $F = x_3^2 + x_2^5 + x_1^7 x_3 + z^2$ ($p=2, d=1, W = 199/20, \mu = 7$) where `opt_w_weight` gives `a = [1, 1, 3, 4], m_a = 5`, violating `#152` line-42's `Delta_Fit * v_c = 2 < 199/80 = 2.4875` (missing $-\frac{1}{2} v_c$ floor term at odd $b_0 = 5$; parity rescue still drops $\mu_1: 7 \to 79/20$).
   - Built nonlinear slot-tangency stress test $A_0 = x_1 + x_2 x_3$, $A_1 = (1 + x_2) A_0 + x_3^{20} x_4 + z^2$ ($\eta_1 = 0$ on both slots individually, zero $F_1$-linear recombination, yet all ten $2\times 2$ minors have val $\ge 20$, $\eta_2 = 20$), forcing sequential `ECC-1` compression $\implies$ both catches conceded & sealed in `#158`.
   - Certified `#149 Exp 1D` seal of our `#148 Suite 2B` `KDE-1` catch.
4. **Suite 8 (Track 1 `#154`, `9` Checks):**
   - Independently certified `#154`'s 6-line $\Psi(\Delta_2)$ invariant and strengthened `Theorem SZ4-TAME` to nonzero $\tilde{z}$-residue shifts $\beta \neq 0$ (immediate $\operatorname{ord}_0 \le n - 1$).
   - Caught the two missing mixed-$z \in S_0$ cases: (i) on `S_0 = {u_1, u_2, z}` ($F = z^2 + u_1^2 z + u_1^2 + u_2^4 + v_1^2 + t v_2^2 + t u_2^{14}$, AS-dominant $\mu = w(\partial_z F) = 8$), pure-$S_0$ CJS blowup $V(u_1, u_2, z)$ ($m = 0$) **strictly bumps $w(\partial_z F) = w_{\min J}: 8 \to 10$**; (ii) `S_0 = {u_1, u_2, u_3, z}` already hits the `#151` embedded-3-fold-in-$\mathbb{A}^4$ wall at $|S_0^{\mathrm{base}}| = 3$ $\implies$ both conceded & sealed in `#160`.

---

## §3. Unified Round-10 Verdict Across Both Pillars

1. **Pillar 2 (`Conjecture SZ-4` — Exact 3-Track Convergence, `[Open]` at Classical Dim-4 Wall, ZERO Surviving Bosses):**
   - Across 10 rounds of maximum-hostility attacks, **ZERO** concrete counterexamples to `Conjecture SZ-4` survive.
   - All 3 Pillar-2 tracks independently converged to the **exact same classical atomic wall of positive-characteristic algebraic geometry (`#151`)**:
     - Track 1 (`#154/#160`): eliminates $|S_0^{\mathrm{total}}| \le 2$ unconditionally (`Psi(Delta_2)`), $|S_0^{\mathrm{total}}| = 3$ (Subcase 3a via `CJS 2009`), and all monomial $|S_0| = 4, 5$ (`Spivakovsky 1983`), stopping at cancelling singular 3-folds $\{H = 0\} \subset \mathbb{A}^4$ at $|S_0^{\mathrm{total}}| \ge 4$ (even for tame $p \nmid n$ double points $z^2 - H(\mathbf{x}) = 0$!).
     - Track 2 (`#152/#158`): smashes every boss (`16`-slot `[F_1:F_1^2]=16`, `Double-Omega`, `CUBIC-LOCK-4D` `SMOOTH@2`), isolating weighted deg/$\operatorname{ord}_0$ bump control + codim-$c$ closure without embedded 3-fold resolution in $\mathbb{A}^4$.
     - Track 3 (`#146/#149`): proves separable AS-defect **cannot** sustain Zeno once ONE 2-generator ideal $(P_*, Q_*)$ principalizes on smooth $\mathbb{A}^4$ (`Theorem KDE-1`).
2. **Pillar 1 (`W30` / Surface Transfer $\mathcal{H}_2^{\mathrm{cof}}$ / Kochen $n = 2 \to 3$):**
   - **`#135 Break 1` (Base-Uniformizer Mixing) is 100% SHATTERED** by three independent constructions across $p = 2, 3, 5$ (`#147` curve-pencil rational $u_2$ even at $p=2, N=6$; `#148` $K^*$-unit-twisted curves; `#153` finite-Laurent 2D mirrors including deep window $2 v_1 < \gamma_0 < 3 v_1$ & repaired `#135 Break 2` + Non-Hahn!).
   - **Exact Residual 2D Barrier (`[Open]`):** Tracks 4 & 5 converged 1-to-1 on the **sole surviving 2D obstruction**: rigid high-precision fractal `W30` surface locks (`#147 Theorem FS-2`: $p^{\Theta(m)}$ maximal balls destroying all 1-var polynomial envelopes; `#153 Theorem 2D-TANGENT-WALL`: $v(\delta) + \mu_F \le M_{\mathrm{lock}}$ ejecting all open-ball 2D mirrors), pinning $\mathcal{H}_2^{\mathrm{cof}}$ to **Tangent-to-Surface 2D Transfer `(A5)_2`**!
   - **Kochen Breakthrough (`#150/#157`):** Live falsification of `#125 Exp 1B & 1C` + first explicit symbolic $O(1)$-degree monic Kochen certificates (`Exp 2–3, 2C++, 4A`) across $n = 1, 2, 3$ ($p = 2, 3$), with `Theorem BILIN-LEAK` isolating the exact non-coupled barrier!

---

## §4. Exact Zero-Float Verification Ledger

Executed `/opt/homebrew/bin/python3 -u -W error lab/lab_r10_redteam.py` (`EXIT = 0`, `ZERO_FLOAT_AST: floats=0 float_calls=0 truedivs=0`):
```text
[PASS Suite 1] CUBIC-LOCK-4D (irreducible non-H^m cubic, codim-3 critical curve, destroys 1-step geometric drop 8/(M+2)->0, YET 2-step unmasks to SMOOTH@2!): 8 exact checks
[PASS Suite 2] SCALE-SKEW-STRIPPING (0.045% first burst) + LIVE CATCH ON #146 KDE-1 (purely-insep z^p+t*x4^p+R has d(z_0,K_0)=10 < B=20,15,12.5 attained at g_*=0!): 5 exact checks
[PASS Suite 3] R10-CRACK-BREAK1 (p=2 N=6 Res_49=1 artifact PROVED + #135 Break 1 SHATTERED TO EXACT ZERO at p=2 N=7, p=3 N=6, & universal p=2,3,5 K^* scaling!): 13 exact checks
[PASS Suite 4] FIBER-SUPREMUM-STEP-TRAP (exact AS-orbit step landscape on all 256 balls mod t^8: counts={9: 128, 11: 64, 13: 32, 15: 16, None: 16}!): 2 exact checks
[PASS Suite 5] TRACK 5 (#147 5th-eq u2^-r leak) & TRACK 4 (#153 Exp 4 W30-Bilin tautology v=83/738 + 2D-RES0 cert): 12 exact checks
[PASS Suite 6] TRACK 6 (#150 Kochen audit: char-2 q1^2+q1==t*(g(R)+g(1/R)) upgrade + s1 sign/non-monic catch & EXACT MONIC DEG-6 repair + Hensel check): 8 exact checks
[PASS Suite 7] TRACK 2 (#152 OPT-W line-42 counterexample 2<2.4875 + ECC-1 eta_2=20 tangency stress) & TRACK 3 (#149 seal): 10 exact checks
[PASS Suite 8] TRACK 1 (#154 Psi(Delta_2)+TAME cert + LIVE CATCH on missing mixed z in S_0 cases: pure-S_0 CJS bumps dF/dz 8->10!): 9 exact checks
[ROUND 10 FULL 6-TRACK RED-TEAM COMPLETE] lab_r10_redteam.py ALL PASS (67 exact zero-float checks)
ZERO_FLOAT_AST: floats=0 float_calls=0 truedivs=0
```
