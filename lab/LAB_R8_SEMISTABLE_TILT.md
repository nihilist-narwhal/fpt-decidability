# Round 8 Track 5 Lab Report: Kato Log-Smoothness / Char-$p$ Semistable Wild-Descent Obstruction & Exact Mixed-Char / Witt-Vector Tilting-Loss Theorem

> **Epistemic Standards (Round 8 Deep Paradigm Pivot YOLO Lab):**
> - Every claim below carries one of `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.
> - **Executable Exact Zero-Float Harness:** [`lab_r8_semistable_tilt.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r8_semistable_tilt.py) — `/opt/homebrew/bin/python3 -u -W error` $\implies$ `EXIT=0`, `FLOAT_COUNT = 0`, **`6/6` suites PASS, `1,972` exact checks** (`e1=1542, e2=33, e3=42, e4=99, e5=235, e6=21`) across **$p = 2, 3, 5$** and rank $\ge 2$.
> - **Scope:** Track 5 of Round 8 (`#120`): (Part 1) testing Kato log-smoothness, radical base-change ($U = \pi_q^p$), Epp's elimination of wild ramification (1973), and Artin–Winters contraction against `#114 Exp 6`'s Rank-2 Multiplicity-$p$ Awakening; and (Part 2) testing boundedly ramified mixed-characteristic tilting $\mathbb{Q}_p(\pi_e)$ ($\pi_e^e = p$) and finite-level Witt vectors $W_2(\mathbb{F}_p[[t]])$ on `W30` to establish the exact **Tilting-Loss Theorem**.

---

## §0. Executive Summary

| Engine / Mechanism Tested | Verdict | Epistemic Tag | Exact Harness Suite |
|---|---|---|---|
| **Part 1A — Kato Log-Smoothness Criterion** on DVR monomial charts $U = u_1^{m_1} u_2^{m_2} u_3^{m_3}(1 + t R)$ | Exact equivalence: $\operatorname{coker}(\mathbb{Z} \xrightarrow{(m_1, m_2, m_3)} \mathbb{Z}^3) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/g\mathbb{Z}$ ($g = \gcd(m_1, m_2, m_3)$). **Kato log-smooth $\iff p \nmid g \iff$ `Theorem ALT-2(3a)` transfer holds!** Wild multiplicity-$p$ charts (`#114 Exp 6`, $g = p$) fail Kato log-smoothness via $\mathbb{Z}/p\mathbb{Z}$-torsion. | `[Observed in lab]` | `Exp 1` (`1,542` checks, $p = 2, 3, 5$) |
| **Part 1B — Radical Base-Change ($U = \pi_q^p$) + Normalization** $\widetilde{\mathcal{S}} = \{\pi_q = u_1 u_2 u_3(1 + w),\; G = w^p - t R = 0\}$ | **Dichotomy:** (i) ALL four logarithmic derivatives $(\partial_w G,\; u_1\partial_{u_1} G,\; u_2\partial_{u_2} G,\; u_3\partial_{u_3} G)$ vanish **identically** at $(0,0,0,0)$ $\implies$ radical base-change + normalization **STILL fails Kato log-smoothness**! (ii) **Positive Partial Cure:** When $R$ carries a dominant $p$-free linear term (like `#114 Exp 6`'s $R_{\mathrm{lin}} = t^4 u_1 + u_2^2 + u_3^3$), eliminating $u_1$ yields a unit-Jacobian tropical initial form $U_2 U_3 W^p - 1 = 0$ (`T4` / Hensel lifts straight into incomplete $\mathbb{F}_p(t)^h((u^{\mathbb{Q}}))$!). | `[Observed in lab]` / `[Falsified in lab]` *(fails log-smoothness)* | `Exp 2` (`33` checks, $p = 2, 3, 5$) |
| **Part 1C — Inseparable Wild-Epp Boss** $S_{\mathrm{Epp}}$ / $S_{\mathrm{Epp\text{-}W30}}$ & Epp's Elimination of Wild Ramification (1973) | On everywhere-smooth $S_{\mathrm{Epp}}$ / $S_{\mathrm{Epp\text{-}W30}}$ (1-chart **everywhere regular** over $E_0[[U]]$, **non-vacuous** rank-2 points in the awakened multiplicity-$p$ stratum!), radical base-change + origin blowup yields the **exact self-similar purely inseparable strict transform** $\hat w^p = t \hat u_2^p + t^{2p+1} u_1^{p+1}(\hat u_2 - t)^p \tilde u_3$ (and nonlinear Artin–Schreier `W30` on $S_{\mathrm{Epp\text{-}W30}}$). Eliminating wild ramification via Epp (1973) **forces $E_0 \subsetneq E_0(t^{1/p})$**, destroying "$v(t) = 1$ minimal positive" of `(A1)`! | `[Falsified in lab]` *(Epp breaks `(A1)`)* | `Exp 3` (`42` checks, $p = 2, 3, 5$) |
| **Part 2A — Boundedly Ramified Mixed-Char $\mathbb{Q}_p(\pi_e)$ ($\pi_e^e = p$)** on `W30` $Q_m^{\mathrm{W30}}$ | **Exact Sharp Phase Transition (`m_break(p, e) = (p / (p - 1)) * e`):** For ALL $p \in \{2, 3, 5\}$, $e \ge 1$, $p \nmid m$: (i) $m < e$ preserves emptiness via $\mathbb{Z}_p[\pi_e]/(\pi_e^{m+1}) \cong \mathbb{F}_p[[t]]/(t^{m+1})$; (ii) even the intermediate band **$e \le m < \frac{p}{p-1} e$** preserves emptiness via a single non-integral Newton segment of slope $-m/p \notin \mathbb{Z}$; (iii) the **exact instant $m > \frac{p}{p-1} e$**, mixed-char cross-term $p U = \pi_e^e U$ breaks the Newton polygon at $(1, e)$ and rescaled Hensel lifts an **EXACT ZERO** in $\mathbb{Z}_p[\pi_e]$, 100% destroying char-$p$ emptiness! | `[Observed in lab]` / `[Falsified in lab]` *(breaks at $\frac{p}{p-1} e$)* | `Exp 4` (`99` checks, $p = 2, 3, 5$) |
| **Part 2B — Finite-Level Witt Vectors $W_2(\mathbb{F}_p[[t]])$** | Preserves emptiness at ALL $m$ via $\pi_0 : W_2 \twoheadrightarrow \mathbb{F}_p[[t]]$, **YET universally fails solvability transfer!** Term-by-term lift $W^p - [1] - [t]^p \equiv 0 \pmod{[t]^{p+1}}$ fails via Witt ghost carry (`Exp 5C`; single Teichmüller $[1+t^p]$ DOES admit root $[1+t]$, per `#128`), AND **representation-independent** pure-single-Teichmüller Euler obstruction $X_1^{p(p-1)} + \dots + X_{p-1}^{p(p-1)} + [1]$ (plus `#128`'s $\mathbb{Z}$-lifts) has exact $\mathbb{F}_p$-zero $(1,\dots,1)$ yet **ZERO solutions in ALL of $W_2(\mathbb{F}_p[[t]])^{p-1}$** for EVERY prime $p \ge 2$ (`Exp 5E`)! | `[Falsified in lab]` | `Exp 5` (`235` checks, $p = 2, 3, 5$) |
| **Part 2C — Rank-2 Nonstandard Horizon & Jahnke–Kartas Ultraproduct Direction** | Any standard $e \in \mathbb{Z}_{\ge 1}$ collapses at every nonstandard $m = (q, n)$ ($q > 0$); cofinal $e_* = \omega_2$ STILL collapses at $m = 3\omega_2 + 1 > \frac{p}{p-1}\omega_2$; preventing collapse across all $m \in \Gamma_{K^*}$ forces non-cofinal $e_* > \Gamma_{K^*}$, where the mod-$p$ coarsening residue field **IS** equal-char-$p$ $K^* \equiv \mathbb{F}_p((t))$ itself (Jahnke–Kartas 2023 reduces mixed-char **TO** $\mathbb{F}_p((t))$, never away from it!). | `[Observed in lab]` / `[Falsified in lab]` | `Exp 6` (`21` checks, $p = 2, 3, 5$) |

---

## §1. Part 1 — Kato Log-Smoothness, Radical Base-Change, & The Epp Wild-Descent Obstruction (`Exp 1–3`)

We directly attack `#114 Exp 6`'s rank-2 multiplicity-$p$ awakening phenomenon on an everywhere-smooth surface $S / K_1 = E_0((u^{\mathbb{Q}}))$ ($E_0 = \mathbb{F}_p((t))$, $U = u = \pi_q^p$) admitting a 1-chart regular Cossart–Piltant model $\mathcal{S} : U = u_1^{m_1} u_2^{m_2} u_3^{m_3}(1 + t R)$ over the rank-1 excellent DVR $E_0[[U]]$.

### 1.1 Exact Kato Log-Smoothness Torsion Dichotomy (`Exp 1`, `[Observed in lab]`)
Equip $\operatorname{Spec} E_0[[U]]$ with the standard divisorial log structure $P = \mathbb{N} \cdot U$ and $\mathcal{S}$ with $Q = \mathbb{N} u_1 \oplus \mathbb{N} u_2 \oplus \mathbb{N} u_3$, so the chart map induces $P^{\mathrm{gp}} = \mathbb{Z} \xrightarrow{(m_1, m_2, m_3)} \mathbb{Z}^3 = Q^{\mathrm{gp}}$. By Kato's Log-Smoothness Criterion (Kato 1989, Thm. 3.5):
$$\operatorname{coker}\bigl(\mathbb{Z} \xrightarrow{(m_1, m_2, m_3)} \mathbb{Z}^3\bigr) \;\cong\; \mathbb{Z}^2 \;\oplus\; \mathbb{Z}/g\mathbb{Z}, \qquad g := \gcd(m_1, m_2, m_3).$$
The torsion group $\mathbb{Z}/g\mathbb{Z}$ has order invertible in characteristic $p$ **if and only if $p \nmid g$** (verified across all $8^3 = 512$ exponent triples per prime $p \in \{2, 3, 5\}$, `1,542` checks). This matches **`Theorem ALT-2(3a)` (`#95`) 100% identically**:
- **$p \nmid g$ (Kato log-smooth):** transfers unconditionally in arbitrary rank (at least one $m_i$ is prime to $p$, unlocking multivariate Hensel + linear valuation solving).
- **$p \mid g$ (wild non-log-smooth, `#114 Exp 6`):** fails Kato log-smoothness via $p$-torsion $\mathbb{Z}/p\mathbb{Z}$.

### 1.2 Radical Base-Change ($U = \pi_q^p$) + Normalization: Exact Log-Jacobian Collapse vs. Linear-$R$ Partial Cure (`Exp 2`, `[Observed in lab]` / `[Falsified in lab]`)
Performing the radical base-change $U = \pi_q^p$ (already legal inside $K_1 = E_0((u^{\mathbb{Q}}))$ since $\pi_q = u^{1/p} \in K_1$!) and normalizing via the integral element $w := \frac{\pi_q}{u_1 u_2 u_3} - 1$ converts the chart into:
$$\widetilde{\mathcal{S}} \;=\; \operatorname{Spec} \frac{E_0[[\pi_q]][u_1, u_2, u_3, w]}{\bigl(\pi_q - u_1 u_2 u_3(1 + w),\;\; G(u_1, u_2, u_3, w)\bigr)}, \qquad G \;:=\; w^p - t R(u_1, u_2, u_3).$$
1. **Universal Log-Jacobian Vanishing (`Exp 2A`, `[Falsified in lab]`):** Although the monoid map drops from $(p, p, p)$ to $(1, 1, 1)$ (torsion-free!), Kato log-smoothness of $\widetilde{\mathcal{S}}$ over $(E_0[[\pi_q]], \pi_q)$ requires the **logarithmic differential** $d_{\log} G = (\partial_w G,\; u_1\partial_{u_1} G,\; u_2\partial_{u_2} G,\; u_3\partial_{u_3} G)$ to be nonvanishing. In `MPolyFpT` (`p = 2, 3, 5`), $\partial_w G \equiv 0$ identically in characteristic $p$, AND $u_i \partial_{u_i} G = -t u_i \partial_{u_i} R$ vanishes **identically** at the triple intersection $u_1 = u_2 = u_3 = w = 0$ for EVERY $R$! Thus **radical base-change + normalization NEVER yields a Kato log-smooth model** at the awakened stratum!
2. **Positive Partial Cure for Dominant $p$-Free Linear-$R$ (`Exp 2B`, `[Observed in lab]`):** On `#114 Exp 6`'s original linear-$R$ model $R_{\mathrm{lin}} = t^4 u_1 + u_2^2 + u_3^3$, eliminating $u_1 = \pi_q / (u_2 u_3(1 + w))$ from $G = 0$ produces $H(u_2, u_3, w) = u_2 u_3(1 + w)(w^p - t(u_2^2 + u_3^3)) - t^5 \pi_q = 0$. Choosing coarse valuations $(a_2, a_3, a_w) = (\frac{1}{3p}, \frac{1}{3p}, \frac{1}{3p^2})$ satisfies $a_2 + a_3 + p a_w = \frac{1}{p}$ and $p a_w < \min(2 a_2, 3 a_3)$, yielding the smooth tropical initial form $U_2 U_3 W^p - 1 = 0$ ($\partial_{U_2} = U_3 W^p = 1$ unit at $(1,1,1)$!), which lifts via `T4`/Hensel straight into **incomplete** $\mathbb{F}_p(t)^h((u^{\mathbb{Q}}))$ for all $p \in \{2, 3, 5\}$!

### 1.3 The Inseparable Wild-Epp Boss & Self-Similar Blowup Persistence (`Exp 3`, `[Falsified in lab]`)
To seal off the linear-$R$ escape completely, define for every $p \in \{2, 3, 5\}$:
$$S_{\mathrm{Epp}} \;:\; u_1^p u_2^p u_3^p \bigl(1 + t R_{\mathrm{Epp}}\bigr) - U = 0, \qquad R_{\mathrm{Epp}} := t^p u_1^p + u_2^p + t^{p-1} u_3^p + t^{2p} u_1^p u_2^p u_3,$$
and its nonlinear Artin–Schreier upgrade $S_{\mathrm{Epp\text{-}W30}}$ replacing $t^{2p} u_1^p u_2^p u_3$ by $t^{2p} u_1^p u_2^p(u_3^p - t^2 u_3)$:
1. **Regularity, Smoothness, & Non-Vacuity (`Exp 3A, 3C`):** Both models have $\partial_U F = -1$ (**1-chart everywhere regular** over $E_0[[U]]$), nowhere-vanishing $\partial_{u_3} F$ on $S$ (**everywhere smooth** over $K_1$), AND **explicit integral rank-2 points** inside the awakened multiplicity-$p$ stratum (with $(a_1, a_2, a_3) = (\frac{1}{4p}, \frac{1}{4p}, \frac{1}{2p})$, $t$-exponents $(a_{\mathrm{exp}}, a_{\mathrm{exp}}+1, b_{\mathrm{exp}}) = (-p, 1-p, 2p-1)$ satisfying $2 a_{\mathrm{exp}} + 1 + b_{\mathrm{exp}} = 0$ and $(2p+1) + p a_{\mathrm{exp}} + p(a_{\mathrm{exp}}+1) + b_{\mathrm{exp}} \equiv 0 \pmod p$ for ALL $p \in \{2, 3, 5\}$!).
2. **Exact Self-Similar Purely Inseparable Blowup Persistence (`Exp 3B`):** Applying origin blowup $(u_2 = u_1 \tilde u_2, u_3 = u_1 \tilde u_3, w = u_1 \tilde w)$, dividing by $u_1^p$, and shifting $\tilde w = \hat w + t \tilde u_3$, $\tilde u_2 = \hat u_2 - t$ yields the **exact symbolic identity** (`MPolyFpT`, $p = 2, 3, 5$):
   $$G_{\mathrm{shifted}} \;=\; \hat w^p - t \hat u_2^p - t^{2p+1} u_1^{p+1}(\hat u_2 - t)^p \tilde u_3 \qquad \bigl(\text{and nonlinear } \tilde u_3^p - t^2 \tilde u_3 \text{ on } S_{\mathrm{Epp\text{-}W30}}\bigr).$$
   Its special fiber $u_1 = 0$ is $\hat w^p = t \hat u_2^p$ — **zero Jacobian everywhere**, **empty in $E_0^\times$** (since $0 \not\equiv 1 \pmod p$), and on $p = 3$ the $\pi_q$-equation $\pi_q = u_1^3 \tilde u_2 \tilde u_3(1 + u_1 \tilde w)$ even **recreates multiplicity $p = 3$ on $u_1^3$**!
3. **Why Epp (1973) & Char-$p$ Semistable Contraction Fail `(A1)` (`Exp 3B`):** Over the DVR $E_0[[U]]$ with **imperfect** residue field $E_0 = \mathbb{F}_p((t))$, Epp's Elimination of Wild Ramification (1973) eliminates $\hat w^p = t \hat u_2^p$ **only** by adjoining $t^{1/p}$ to $E_0$ ($E_0' = \mathbb{F}_p((t^{1/p}))$). That inserts $v(t^{1/p}) = \frac{1}{p} \in (0, 1)$, **destroying "$v(t) = 1$ minimal positive" of `(A1)`**! Thus char-$p$ semistable reduction / Epp's theorem **cannot** produce a rank-$\ge 2$-valid lower-field-only `(A5)_2^{\mathrm{ss}}` inside $K_1$.

---

## §2. Part 2 — The Exact Tilting-Loss Theorem: Mixed-Char Horizon $m_{\mathrm{break}} = \frac{p}{p-1} e$ & $W_2(\mathbb{F}_p[[t]])$ Carry Obstruction (`Exp 4–6`)

### 2.1 Sharp Mixed-Char Tilting Horizon $m_{\mathrm{break}}(p, e) = \frac{p}{p-1} e$ in $\mathbb{Q}_p(\pi_e)$ (`Exp 4`, `[Observed in lab]` / `[Falsified in lab]`)
Consider the 100% $\mathbb{F}_p[[t]]$-empty `W30` family ($p \in \{2, 3, 5\}$, $p \nmid m$):
$$Q_m^{\mathrm{W30}}(X_1, X_2, W) \;:=\; W^p - t^{m+1} W - \bigl(Q_{\mathrm{aniso}}(X_1, X_2) + 1\bigr)^p - t^m,$$
where $Q_{\mathrm{aniso}}$ is $X_1^2 + X_1 X_2 + X_2^2$ ($p = 2$), $X_1^2 + X_2^2$ ($p = 3$), or $X_1^2 + 2 X_2^2$ ($p = 5$). In characteristic $p$, writing $W = (Q_{\mathrm{aniso}} + 1) + U$ gives $U^p - t^{m+1}(Q_{\mathrm{aniso}} + 1 + U) - t^m$, which has valuation $\le m$ everywhere in $\mathbb{F}_p[[t]]^3$ since $p \nmid m$ (`Exp 4A`).

Now lift $\widehat{Q}_m^{\mathrm{W30}}$ term-by-term to the boundedly ramified mixed-characteristic ring $\mathbb{Z}_p[\pi_e]$ ($\pi_e^e = p$) via exact Eisenstein arithmetic `ZpPiMod`:
1. **Exact Preservation Below $e$ (`Exp 4B`):** Whenever $m < e$, the Deligne–Kazhdan truncated isomorphism $\mathbb{Z}_p[\pi_e]/(\pi_e^{m+1}) \cong \mathbb{F}_p[[t]]/(t^{m+1})$ preserves emptiness 100% faithfully (exhaustively verified for `(p, e, m) = (2,3,1), (3,3,2), (3,4,2), (5,3,2)`).
2. **Exact Preservation in the Intermediate Band $e \le m < \frac{p}{p-1} e$ (`Exp 4D`):** Even after the ring isomorphism breaks at $m \ge e$, the Newton polygon of $\widehat{Q}_m^{\mathrm{W30}}(0, 0, 1 + U) = U^p + \dots + \pi_e^e U - \pi_e^m - \pi_e^{m+1}(1 + U)$ has vertices $(0, m), (1, e), (p, 0)$, whose lower convex hull remains a **single non-integral segment of slope $-m/p \notin \mathbb{Z}$** as long as $m - e < \frac{e}{p-1} \iff m < \frac{p}{p-1} e$ (exhaustively verified ZERO solutions mod $\pi_e^{m+1}$ for `(p, e, m) = (2,3,5), (2,4,5), (2,4,7), (3,4,5)`!).
3. **Exact Hensel Collapse Strictly Above $m_{\mathrm{break}}(p, e) = \frac{p}{p-1} e$ (`Exp 4C`):** The **exact instant $m > \frac{p}{p-1} e$**, the Newton polygon breaks at $(1, e)$! Setting $U = \pi_e^{m - e} V$ and dividing by $\pi_e^m$ gives $V + \pi_e^{(p-1)m - pe} V^p + \dots - 1 = 0 \equiv V - 1 \pmod{\pi_e}$ — a **simple unit-Jacobian Hensel root**! Across **all 12 pairs** $(p, e) \in \{2, 3, 5\} \times \{1, 2, 3, 4\}$, exact rescaled Newton–Hensel iteration in `ZpPiMod` lifts $W_0 = 1 + \pi_e^{m - e}$ to an **EXACT ZERO** mod $\pi_e^{m + 20 - e}$ certifying $v_{\pi_e}(f(W^*)) > 2 v_{\pi_e}(f'(W^*))$ — **100% destroying char-$p$ emptiness!**

### 2.2 Universal Carry Obstruction in Finite-Level Witt Vectors $W_2(\mathbb{F}_p[[t]])$ (`Exp 5`, `[Falsified in lab]`)
Using exact length-2 Witt arithmetic `Witt2FpT` (verifying associativity, distributivity, and $p(a_0, a_1) = (0, a_0^p)$ for $p = 2, 3, 5$, `Exp 5A`):
- While $\pi_0 : W_2(\mathbb{F}_p[[t]]) \twoheadrightarrow \mathbb{F}_p[[t]]$ preserves emptiness at all $m$, **solvability transfer fails universally already at 1 variable and the VERY FIRST nontrivial modulus $k = p + 1$**!
- Specifically, on the trivial char-$p$-solvable polynomial $P(W) = W^p - 1 - t^p$ (exact zero $W = 1 + t \in \mathbb{F}_p[[t]]$):
  1. For EVERY $\widehat{W} = (w_0, w_1) \in W_2(\mathbb{F}_p[[t]])$, $\widehat{W}^p = (w_0^p, \mathbf{0})$ annihilates $w_1$ identically (`Exp 5B`);
  2. The Teichmüller sum $[1] + [t]^p = \bigl(1 + t^p,\; -\sum_{j=1}^{p-1} \frac{1}{p}\binom{p}{j} t^{jp}\bigr)$ carries a nonzero Witt ghost term of **exact valuation $p$**;
  3. Meanwhile, membership in the ideal $([t]^{p+1}) \subset W_2(\mathbb{F}_p[[t]])$ requires $t^{p+1} \mid a_0$ AND **$t^{p(p+1)} \mid a_1$**!
  4. Since $p < p(p+1)$, the **term-by-term lift** $\widehat{W}^p - [1] - [t]^p \equiv 0 \pmod{[t]^{p+1}}$ has **ZERO solutions in ALL of $W_2(\mathbb{F}_p[[t]])$** for every $p \in \{2, 3, 5\}$ (`Exp 5C`).
- **Sealing `#128` Surgical Catch (`Exp 5E`, Representation-Independent Universal Obstruction):** As `@hostile-referee` caught in `#128`, `Exp 5C`'s $W^p - [1] - [t]^p$ fails only because $[1] + [t]^p \neq [1 + t^p]$ — the **single** Teichmüller lift $W^p - [1 + t^p]$ *does* admit the exact root $[1 + t]$ (`Exp 5E`). To kill $W_2(\mathbb{F}_p[[t]])$ **independently of polynomial representation AND even under pure single-Teichmüller lifting** (every coefficient literally $[1] = 1$!), consider for **every prime $p \ge 2$**:
  $$P_{\mathrm{univ}, p}(X_1, \dots, X_{p-1}) \;:=\; X_1^{p(p-1)} + X_2^{p(p-1)} + \dots + X_{p-1}^{p(p-1)} + [1].$$
  - Over $\mathbb{F}_p$ (hence $\mathbb{F}_p[[t]]$): $(1, \dots, 1)$ is an **exact zero** ($(p - 1) + 1 = p \equiv 0 \pmod p$).
  - Over $W_2(\mathbb{F}_p[[t]])/(t) \cong \mathbb{Z}/p^2\mathbb{Z}$: by Euler's theorem ($\phi(p^2) = p(p-1)$), $x^{p(p-1)} \in \{0, 1\} \pmod{p^2}$ for every $x$, so $P_{\mathrm{univ}, p} \in \{1, 2, \dots, p\} \pmod{p^2}$ — **ZERO solutions in ALL of $W_2(\mathbb{F}_p[[t]])^{p-1}$ for EVERY prime $p \ge 2$**! Certified in `Exp 5E` alongside `#128`'s canonical $\mathbb{Z}$-lifts (`p=2`: $W^2+X^2+1$ `0/16` mod 4; `p=3`: $W^3+X^3+Y^3-4$ `0/729` mod 9; `p=5`: $W^5+X^5-3$ `0/625` mod 25).

### 2.3 Rank-2 Nonstandard Horizon & Jahnke–Kartas Ultraproduct Direction (`Exp 6`, `[Observed in lab]` / `[Falsified in lab]`)
Synthesizing all three mixed-char regimes yields the **Complete Tilting-Loss Theorem**:
1. **Perfectoid Tilt ($\mathbb{F}_p((t^{1/p^\infty}))$):** destroys $[K : K^p] = p$ and loses `W30-AnisoEmpty` (`#93`).
2. **Boundedly Ramified $\mathbb{Q}_p(\pi_e)$:** breaks identically at $m_{\mathrm{break}} = \frac{p}{p-1} e$ (`Exp 4`); in rank $\ge 2$, EVERY standard $e \in \mathbb{Z}_{\ge 1}$ breaks at every nonstandard $m = (q, n)$ ($q > 0$), AND even cofinal nonstandard ramification $e_* = \omega_2$ STILL breaks at $m = 3\omega_2 + 1 > \frac{p}{p-1}\omega_2$ (`Exp 6`).
3. **Infinite Non-Cofinal Ramification ($e_* > \Gamma_{K^*}$, Jahnke–Kartas 2023):** the ONLY way to protect all $m \in \Gamma_{K^*}$ is $v(p) = e_* > \Gamma_{K^*}$, where the mod-$p$ coarsening residue field **IS** the equal-char-$p$ field $K^* \equiv \mathbb{F}_p((t))$ itself — so Jahnke–Kartas mixed-char AKE reduces mixed-char **TO** $\mathrm{Th}(\mathbb{F}_p((t)))$, never offering an independent mixed-char bridge back to $\mathbb{F}_p((t))$!
4. **Finite-Level Witt Vectors $W_n(\mathbb{F}_p[[t]])$ ($n \ge 2$):** destroys solvability already at $n = 2$, $1$ variable, $k = p + 1$ (`Exp 5`).

---

## §3. Exact Zero-Float Verification Ledger (`lab_r8_semistable_tilt.py`)

Executed `/opt/homebrew/bin/python3 -u -W error lab/lab_r8_semistable_tilt.py` (`EXIT=0`, `FLOAT_COUNT = 0`):
```text
[PASS EXP 1] Kato Log-Smoothness torsion dichotomy (p=2,3,5): 1542 checks
[PASS EXP 2] Radical base-change log-Jacobian collapse + linear-R partial cure: 33 checks
[PASS EXP 3] Inseparable Wild-Epp Boss & self-similar blowup persistence (p=2,3,5): 42 checks
[PASS EXP 4] Exact mixed-char horizon m_break = (p/(p-1))*e in Z_p[pi_e] (p=2,3,5): 99 checks
[PASS EXP 5] Exact W_2(F_p[[t]]) ring axioms + universal carry obstruction (p=2,3,5): 235 checks
[PASS EXP 6] Rank-2 nonstandard tilting horizon & Jahnke-Kartas direction (p=2,3,5): 21 checks
[ALL PASS R8-T5] 6/6 experiments passed (e1=1542, e2=33, e3=42, e4=99, e5=235, e6=21, total=1972)
FLOAT_COUNT = 0
```
