# Two-Sided Research Campaign on $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — Master Audited Summary (Waves 1–3)

**Status:** Stopped cleanly at the end of Wave 3 per user instruction. All workers terminated; all notes, audits, and `/opt/homebrew/bin/python3 -W error` scripts preserved under `/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/`.

---

## 1. Headline Landmarks Cleared (Zero Remaining Gaps; Hostile-Audited Line by Line)

### LANDMARK A — Unconditional 2-Variable & 1-Variable Decidability Over $\mathbb{F}_p((t))$ (All Primes $p \ge 2$)
Let $T_{\mathrm{base}}$ be the elementary, explicit recursive theory of characteristic-$p$ henselian valued fields with residue field $\mathbb{F}_p$, value group a $\mathbb{Z}$-group with minimal positive element $v(t) = 1$, and $[K : K^p] = p$ ($p$-basis $\{t\}$).

- **Theorem 2A / 3A (Unconditional Transfer — Zero `(R4)` / Resolution of Singularities, 100% Immune to Kuhlmann Defect):**
  For every prime $p \ge 2$ and **every** model $K_2 \models T_{\mathrm{base}}$,
  $$\mathbb{F}_p(t)^h \;\preceq_{\exists_2(\mathcal{L}_{\mathrm{val}}(t)\cup\{\mathrm{Sol}_d\})}\; \mathbb{F}_p((t)) \;\preceq_{\exists_2(\mathcal{L}_{\mathrm{val}}(t)\cup\{\mathrm{Sol}_d\})}\; K_2$$
  (plus the parametric version over $\mathbb{F}_p((t))$ when $K_2 \supseteq \mathbb{F}_p((t))$).
- **Corollary 2B / 3B (Unconditional Decidability):**
  For every prime $p \ge 2$, the following theories are **unconditionally decidable** (recursively axiomatized by $T_{\mathrm{base}}$):
  1. $\mathrm{Th}_{\exists_2(\mathcal{L}_{\mathrm{val}}(t)\cup\{\mathrm{Sol}_d\})}(\mathbb{F}_p((t)), t)$ (arbitrary 2-variable existential formulas with valuation atoms and arbitrary positive/negative $\mathrm{Sol}_d$ atoms);
  2. $\mathrm{Th}_{\exists_2 \forall_1}(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}_{\forall_2 \exists_1}(\mathbb{F}_p((t)), t)$ in pure $\mathcal{L}_{\mathrm{ring}}(t)$ (strictly generalizing $\mathrm{Th}_{\exists_1 \forall_1}$ and $\mathrm{Th}_{\forall_1 \exists_1}$, and bypassing the conditional-`(R4)` barrier of Anscombe–Fehm 2026, *Proc. Edinburgh Math. Soc.* 69:95–124).

**Self-Contained Proof Ingredients (All Independently Audited in `audits/auditor_wave1.md`–`auditor_wave3.md`):**
1. **Quantitative Haar-Measure Decay (`Theorem 4A` + `Cor. 2.4` + `Lemma 4B` + `Thm. 4C` + Wronskian Conductor Bound):**
   For every polynomial / regular rational function $f$ of degree $\le d$ over any finite separable $L'/\mathbb{F}_p((t))$ of trace conductor $c$,
   $$\mu_{\mathrm{Haar}}\bigl(\{W \in \mathbb{F}_p[[t]] : f(W) \in \wp(L')\}\bigr) \le C(d, p)\, p^{-c(d, p)(M_{\mathrm{lock}}(f) - C_0(d, p) c)}.$$
2. **Coarsening-$w$ Pro-$p$ Inertia Reduction (`Lemmas 1.1–1.2`):** Coarsening $v_{K_2}$ by $\mathbb{Z}\cdot v(t)$ makes $(K_2, w)$ and $(k_w, \bar v)$ both henselian with $G_{\mathbb{F}_p((t))} \xrightarrow{\sim} G_{k_w} \xrightarrow{\sim} G_{\mathbb{F}_p(t)^h}$, $I_w$ a pro-$p$ group (even with arbitrary Kuhlmann defect), standard finite conductor $c \in \mathbb{Z}$, and $w$-centers automatically smooth over $\mathbb{F}_p((t))$ (bypassing Tate genus change).
3. **Self-Contained Imperfect Surface Artin–Schreier Stabilization & Blow-Up-Invariant Clean Class $\mathcal{C}$ (`Lemma 3.1`–`Thm. 3.6`, ZERO Black-Box Citation to Kato 1994):**
   - Exact SNC free rank-$p$ normalization over imperfect $M_1$ (`Lemma 3.1`, patched via `red-team` `#27` & `auditor` `#29`);
   - Euler-characteristic stabilization $\chi(\mathcal{O}_{\mathcal{Y}_k}) - \chi(\mathcal{O}_{\mathcal{Y}_{k+1}}) = \sum_{i=1}^{p-1} \frac{c_i(c_i-1)}{2} \ge 0$ (`Prop. 3.2`);
   - Blow-up-invariant 5-type local class $\mathcal{C}$ eliminating ping-pong (`Thm. 3.3`, absorbing `py-lab` Probe 3B's odd-pole edge case and `red-team` Thm. 3B.1's $P_{5r}$ recurrence as Type II-B$^*$);
   - Unconditional finite-step entry into $\mathcal{C}$ for all $p \ge 2$ (`Prop. 3.4A` + `Thm. 3.4`);
   - $D_s/D_t$ chain-rule Haar-null lemma (`Lemma 3.5`) + simultaneous avoidance on $E_{K+1}$ via $S_{\mathrm{split}}(E) = \emptyset$ + Theorem 2A (`Thm. 3.6`).

*(Cosmetic manuscript polishes logged in `auditor_wave3.md`: Prop. 3.4A line 178 label Type II-B$^*$; Lemma 3.5 explicit $p^{-m}$ coset statement; LNM 2270 for Cossart–Jannsen–Saito 2020.)*

---

### LANDMARK B — Exact Upper Quantifier Boundary of $T_{\mathrm{base}}$ (`red-team` Thms. 3.1 & 3B.2)
On the explicit defective Puiseux-union model $K_2 := \bigcup_{N \ge 1} \mathbb{F}_p((t))((s^{1/N})) \models T_{\mathrm{base}}$:
- **Valuation language:** Separated from $\mathbb{F}_p((t))$ immediately at **$\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))$** via $\sigma_{\mathrm{def}, p}$ (witnessed at $x = s$, `Wave 2 Thm. 3.1`).
- **Pure ring language:** Separated from $\mathbb{F}_p((t))$ at **$\exists_1 \forall_3(\mathcal{L}_{\mathrm{ring}}(t))$** via $\sigma_{\mathrm{def}, p}^{\mathrm{ring}}$ (`Wave 3 Thm. 3B.2`).
- **Squeeze on $T_{\mathrm{base}}$ in pure $\mathcal{L}_{\mathrm{ring}}(t)$:** $\exists_2 \forall_1$ **PROVED** vs. $\exists_1 \forall_3$ **DISPROVED**.

---

### LANDMARK C — Sharp Structural Map of Both Sides (Positive Frontier & Negative Obstructions)
1. **Rung 1 ($N = 0$) Existential Theory $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$:** Unconditionally decidable for **$d \le 3$** (coarsening $w$ + ADF 2023 + Lipman 1978 + Cossart–Piltant 2019). Only **$d \ge 4$** remains open.
2. **$d = 3$ with $N \ge 1$ Covers:** `Theorem 2C` (all $d \ge 1$) + `Theorem 2D` (Regimes 1–3 for $d = 3$, with rank-$\ge 2$ patch) + all-dimension Cohen–Macaulay normalization (`Lemma 3.1`) cleared. $d = 3, m = 1$ ($p \ge 3$) is an immediate lead; $d = 3, m = 0$ remains open ($\chi$ loses monotonicity in dim 3).
3. **Wall 1 Finite-Conductor Barycenter & Infinite-Conductor Wall:**
   - Sharp contraction threshold is **$\delta_0 > \frac{2m}{p}$** (`Thm. 1A`, verified computationally for $p = 2, 3, 5$); sharp at $p = 2$ via Brauer–Severi conics $[t^{-m}, 1+t^m)$; $p = 3$ exhibits Boundary Rigidity at $\delta_0 = 2m/3$ (`py-lab` Probe 2B).
   - Over bases of dim $\ge 1$, $c(p_A) > \mathbb{Z}$ is inevitable even with zero defect (`Thm. 1B`, witnessed by conic bundle Counterexample 1B on $0 < \delta < \gamma/2$).
   - Imperfect Cartier invariance $\mathcal{P}_{0,0}(L(H)(K)) \subseteq L(H)(K)$ repaired and cleared (`Prop. 0.2`).
   - Claim #1 ($\overline{\mathcal{M}}_{g,n}$ pullback) falsified at $d = 1$ by Tate genus-change curves $y^p = x^{p+1} + t$.
4. **Negative Side — Hahn-Field Obstruction & Sidon-Subspace Criterion / No-Go:**
   - **Hahn Automorphism Obstruction (`Thms. 2.3–2.4`):** $H = \mathbb{F}_p((t))((s^{\mathbb{Q}})) \cong \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}}))$ matches every known local invariant of $\mathbb{F}_p((t))$ (including $\mathrm{Br}(H)[\ell^r] \cong \mathbb{Z}/\ell^r\mathbb{Z}$, Schmid–Witt pairing, 1-var extremality `Prop. 3A.2`, and three-fold extremality survival `Thm. 3A.3`), yet $\sigma_\alpha(s^q) = s^{\alpha q} \in \mathrm{Aut}(H/\mathbb{F}_p((t)))$ kills all valuation-based undecidability predicates ($P_p$, cross-sections, $\Gamma$-multiplication) **if** $H \equiv \mathbb{F}_p((t))$. Full multivariable extremality of $(H, v)$ and $H \equiv \mathbb{F}_p((t))$ remain open.
   - **Zero Algebraic Defect in $\mathbb{F}_p((t))^{\mathcal{U}}$ (`Prop. 1.2(4)`):** Every coarsening and residue field of an ultrapower of $\mathbb{F}_p((t))$ is algebraically defectless; independent AS defect cannot survive in any defectless model of $T_{\mathrm{base}}$.
   - **Sidon-Subspace Criterion (`Thm. 2.1`, repaired) & $\mathcal{R}$-Operator No-Go (`Thms. 3C.1–3C.2`, `Prop. 2.2`, `Prop. 3C.3`):** Unbounded-dim $\mu_F$-injective definable subspaces $U_{\bar p} \subseteq \mathcal{O}_K/z\mathcal{O}_K$ would prove both $\mathrm{Th}(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}(H, t)$ undecidable without touching $\Gamma$; however, all kernels and images of bounded-depth $\mathcal{R} = \langle M_a, F, \lambda_i \rangle$ operators are unconditionally obstructed (Uniform Bézout Rigidity $\dim \le p^E(S+E)$ + Valuation-Gap No-Go $d = O_{p,E,S}(1)$ + Inverse-Hull Head-Before-Tail barrier).

---

## 2. Complete Artifact & Verification Index
- **Notes (Positive):** `notes/dreamer_wave1.md`, `notes/dreamer_wave2.md`, `notes/dreamer_wave3.md`
- **Notes (Adversarial / Undecidability):** `notes/red_team_wave1.md`, `notes/red_team_wave2.md`, `notes/red_team_wave3.md`
- **Hostile Audits & Verified Citation Ledgers:** `audits/auditor_wave1.md`, `audits/auditor_wave2.md`, `audits/auditor_wave3.md`
- **Computational Labs (100% pass under `/opt/homebrew/bin/python3 -W error`, exact arithmetic):**
  - `lab/wave1_lab_report.md` (`probe_0a_haar.py`, `probe_0b_cp_quotient.py`, `probe_0c_symbol.py`)
  - `lab/wave2_lab_report.md` (`probe_wave2_0a.py`, `probe_wave2_0b.py`)
  - `lab/wave2_part2_report.md` (`probe_2a_multicover.py`, `probe_2b_wild_ss.py`, `probe_2c_hahn.py`)
  - `lab/wave3_lab_report.md` (`probe_3a_hahn_extremality.py`, `probe_3b_kato_clean.py`, `probe_3c_sidon_rank.py`)

## 3. Recommended Next Steps Whenever Resumed
1. **Cross-Family Audit Gate (Once Claude Opus Quota Resets):** Run a single independent Claude Opus audit pass over the 3-wave DAG (`Thm. 4A`, `Thm. 2A/2B`, `Thm. 3A/3B`, `Thm. 3B.2`, `Thm. 2.3–2.4`, `Thm. 3C.1–3C.2`) before drafting a standalone paper on **Unconditional Decidability of $\mathrm{Th}_{\exists_2 \forall_1}(\mathbb{F}_p((t)), t)$ and Quantitative Artin–Schreier Haar Decay**.
2. **Wave-4 Research Leads (If Pushing Further):** (a) $d = 3, m = 1$ ($p \ge 3$) via the already-proved all-dimension Lemma 3.1 + Prop. 3.2; (b) $\exists_1 \forall_2$ in pure $\mathcal{L}_{\mathrm{ring}}(t)$ (the single remaining gap between $\exists_2 \forall_1$ proved and $\exists_1 \forall_3$ disproved over $T_{\mathrm{base}}$); (c) $n \ge 4$ extremality of $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$.
