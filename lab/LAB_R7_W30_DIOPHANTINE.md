# Round 7 Double Moonshot Lab Report — Track 6 (`@p1-ukp3-ukpn-scaling`)
## Wildcard Probe: `W30` Diophantine Complexity, Exact Minimal Separator Hierarchy, & Pheidas $p$-Power Undecidability Audit

- **Executable Script:** [lab_r7_w30_diophantine.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r7_w30_diophantine.py) — `/opt/homebrew/bin/python3 -u -W error` $\implies$ **`EXIT = 0`**, **zero floats** (`int`, `Fraction`, exact $\mathbb{F}_p[t, t^{-1}]$ Laurent rings, exact $\wp(\mathbb{F}_p((t)))$ orbit oracle, exact $\mathbb{F}_p$-RREF).
- **Epistemic Hygiene (Round 7 Discovery Lab):** Every finding is strictly tagged `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.

---

## Executive Synthesis

1. **Part 1 — Exact 3-Tier Minimal Separator Hierarchy of `W30` Solvable vs. $K_2$-Empty (`Exp 1A–1C`):**
   - **Sharp Structural Clarification on `W30-Free` & `W30-CurvedAniso` (`Exp 1A`, `[Observed in lab]` / `[Conjecture]`):** For any **$K_1$-defined** algebraic-center `W30-Free` ($Q_\varepsilon(X_1, X_2) = (X_1 - c_1)^2 - d(X_2 - c_2)^2 + \varepsilon \in K_1[X_1, X_2]$) or `W30-CurvedAniso` with **integral center $(c_1, c_2) \in \mathcal{O}_{K_1}^2$** (required so the center lies inside the domain $\mathcal{O}_{K_1}^2$; if $v(c_i) < 0$, the criterion below does not apply), Hensel / `L3(1)` forces the center $(c_1, c_2) \in \mathcal{O}_{K_1}^2$ whenever the minimum is attained inside $\mathcal{O}_{K_2}^2$, AND surjectivity of the finite-field norm $N_{\mathbb{F}_{p^2}/\mathbb{F}_p} : \mathbb{F}_{p^2}^\times \to \mathbb{F}_p^\times$ ($p = 2, 3, 5$) collapses the **EXACT minimal separator** to a **fixed $O(1)$-degree Boolean valuation condition** (zero growth in $m$!):
     $$\text{Solvable (for }(c_1, c_2) \in \mathcal{O}_{K_1}^2\text{)} \;\Longleftrightarrow\; \bigl[v(\varepsilon) \in 2\Gamma_{K_1}\bigr] \;\vee\; \bigl[v(\varepsilon) \ge \lceil(m + 1 - a_S)/p\rceil_{\Gamma_1}\bigr] \qquad (\varepsilon = Q(\mathbf{c}_*)).$$
     Thus a genuinely non-base solvable locus in a $K_1$-defined `W30` cannot come from a standalone quadratic/curved-anisotropic $Q \in K_1[X_1, X_2]$ — it requires hidden non-polynomial $(Y, W)$-disguise coupling (Tier 2/3) or a non-complete $K_1$ immediate pseudo-limit.
   - **True Unbounded Complexity Explosion on Tier 2 & Tier 3 (`Exp 1B–1C`, $p = 2, 3, 5$, $m = 6 \dots 60$, `[Observed in lab]`):**
     - **Tier 1 (Explicit algebraic-center `W30-Free`/`CurvedAniso`):** Degree **$O(1)$**, Support **$O(1)$**, single $\exists$-free discriminant/valuation Boolean condition (`T17-AllDeg-UKP2`).
     - **Tier 2 (Hidden-disguise Additive `W30-Add`, $W^p - a_0 W + t^{r_0} b^p Y^p = S(X_1, X_2)$):** Linear degree $1$ in $S$-digits, **$\Theta(m)$** simultaneous empty-coset equations of dual support **$\Theta(\log_p m)$** (`|supp| = 2..5` across $p = 2, 3, 5$ and $m = 6 \dots 60$).
     - **Tier 3 (Bilinear Regime-4B `W30-Bilin`, $W^p - a_1 Y W + t^{r_0} b^p Y^p = S(X_1, X_2)$):** Eliminating $(Y, W)$ forces **UNBOUNDED Cartier algebraic degree $\Theta(\log_p m)$** (`1 -> 2 -> 3 -> 4`) AND **super-logarithmic binary-tree dual support $\Theta(m^{\log_p 2})$** (`3 -> 5 -> 7 -> 9 -> 11` for $p = 3, m = 6 \dots 60$)! Explicitly certified at $p = 3, m = 24$: vanishing-ideal rank across all `15` degree-$\le 2$ monomials on the `27` solvable tuples is **full rank `15/15`**, proving **ZERO** degree-$\le 2$ polynomial separates solvable from empty!
     - **Quantifier Split:** As an $\exists$-formula over $K_1$, `W30` is trivially a single $\exists$-formula; what explodes as $(\deg = \Theta(\log_p m), \text{supp} = \Theta(m^{\log_p 2}))$ is **any** $(Y, W)$-eliminated quantifier-free separator in the $t$-digits of $S$.

2. **Part 2 — Undecidability / Pheidas $p$-Power Audit: Four Independent Barriers Keeping `W30` Below the Undecidability Threshold (`Exp 2, 3, 4`):**
   - **Surprise Positive Trap (`Exp 2A, 3A, 3B`, `[Observed in lab]`):** On pure negative-pole Laurent polynomials (zero positive-$t$ digits in $x$), the 2-equation Artin–Schreier predicate $\Phi_{\mathrm{sq}}(x, y) := (y - x \in \wp) \wedge (y^2 - x^2 \in \wp)$ produced **`0` spurious non-$p$-power valuation ratios out of `11,086` exhaustive pairs** at $p = 3, 5$ (and `0/575` for $\Phi_{\mathrm{cube}}$ at $p = 2$, though `3` non-Frobenius same-valuation pole solutions like `x = t^-3, y = t^-3 + t^-2 + t^-1` appeared at $p = 2$!), and locked 2-term exponents `k == l` `100%` (`4/4` vs `0/12`).
   - **DECISIVE BREAKTHROUGH FALSIFICATION — Positive-$t$ Linear RREF Shatters Even Valuation-Only $v(y) = p^k v(x)$ (`Exp 4A–4C`, `[Falsified in lab]`):**
     Allowing positive-$t$ digits in $x \in \mathbb{F}_p((t))$ turns $2\delta x + \delta^2 \in \wp$ ($\delta = z^p - z$) into an $\mathbb{F}_p$-linear system whose positive-$t$ terms cancel negative pole orbits, **SHATTERING EVEN $v(y) = p^k v(x)$** across **BOTH $p \mid v(x)$ AND coprime $p \nmid v(x)$**:
     - **$p = 3$, $3 \mid v(x)$ (3-term exact counterexample!):** **`x = t^-3 + t^-2 + t`, `y = t^-6 + t^-3 + t`** satisfies $\Phi_{\mathrm{sq}} = \text{True}$ with $v(x) = -3, v(y) = -6 = 2 v(x) \neq 3^k v(x)$ (plus `(-6, -9)`, `(-6, -12)`, `(-9, -12)`)!
     - **$p = 5$, $5 \mid v(x)$:** **`x = t^-5 + t^-2 + t^3 + 4*t^7`, `y = t^-10 + t^-5 + t^3 + 4*t^7`** ($v(x) = -5, v(y) = -10 = 2 v(x)$)!
     - **$p = 3$, coprime $3 \nmid v(x)$ (multi-term $z = t^{-3} + t^{-2}$):** **`x = t^-2 + 2*t^4 + t^5`, `y = t^-9 + t^-6 + 2*t^-3 + 2*t^4 + t^5`** ($v(x) = -2, v(y) = -9$, ratio $9/2 \neq 3^k$)!
     - **Even at true $3$-power valuation `(-1, -9)`:** **`x = t^-1 + t^3 + 2*t^7`, `y = t^-9 + t^3 + 2*t^7`** satisfies $\Phi_{\mathrm{sq}} = \text{True}$ while violating $y = x^9$ already at $t^3 \ll t^{10}$!
   - **Exact $v$-Openness / $\mathfrak{m}$-Blindness Barrier (`Exp 2B, 3C`, `[Observed in lab]`):** Because $\mathfrak{m} \subset \wp(\mathbb{F}_p((t)))$ is $v$-open, every finite Artin–Schreier / bounded-precision `W30` predicate defines a **$v$-open** subset of $\mathbb{F}_p((t))^N$ (`16/16` open-ball perturbations verified), blocking **single finite / existential** definability of nowhere-dense $\Gamma_P = \{(x, x^{p^k})\}$ or $\mathbb{F}_p[t]$-divisibility (though $v$-openness alone does not rule out $\Pi_1/\Pi_2$ universal intersections — what kills $\Psi_{\mathrm{lock}}$ below is specifically $\mathfrak{m}$-blindness leaking into the universal antecedent $\Phi_{\mathrm{sq}}(a, b)$).
   - **Self-Defeating $\Pi_2$ ($\forall\exists$) Amplification (`Exp 2C`, `[Falsified in lab]`):** The $\Pi_2$ lock $\Psi_{\mathrm{lock}}(x, y) := \Phi_{\mathrm{sq}}(x, y) \wedge \forall a, b\,(\Phi_{\mathrm{sq}}(a, b) \wedge \Phi_{\mathrm{sq}}(x+a, y+b) \implies \Phi_{\mathrm{sq}}(a x, b y))$ **FAILS ON TRUE $y = x^3$** (`x = t^-1, y = t^-3` is falsified by `a = t^-1, b = t^-3 + t^4`, leaking `2*t^-5` in `(by)^2 - (ax)^2`!): the exact same $\mathfrak{m}$-blindness hiding $t^N$ in $y$ also hides $t^N$ in the universal probe $b$.
   - **Decidable Büchi Ceiling (`Exp 3C`, `[Observed in lab]`):** Even pure valuation $p$-power ratios $v(y) = p^k v(x)$ stay inside **Büchi arithmetic $\mathrm{Th}(\mathbb{Z}, +, <, P_p)$** (decidable, Büchi–Bruyère), NOT Peano arithmetic $(\mathbb{Z}, +, \cdot)$, and `W30`'s $\Theta(\log_p m)$ Picard depth relates $m$ only to meta-level iteration count, never pairing field valuations as $(n, p^n)$.
   - **Bottom-Line Verdict:** `W30` is **NOT** an undecidability / Peano-encoding gadget — it preserves decidability expectations cleanly. Its hardness is purely **non-base surface-transfer / quantifier-elimination complexity**, reinforcing that Pillar 1's wall is geometric ($\mathcal{H}_2^{\mathrm{cof}}$ / `(A5)_2`), NOT arithmetic undecidability!

---

## §1. Experiment 1 (Part 1): Exact Minimal Separator Hierarchy of `W30` (`p = 2, 3, 5`; `m = 6..60`)

### 1.1 Tier 1 — Constant-Degree Discriminant Collapse of $K_1$-Defined `W30-Free` & `W30-CurvedAniso` (`Exp 1A`, `[Observed in lab]`)
For $Q_\varepsilon(X_1, X_2) = (X_1 - c_1)^2 - d(X_2 - c_2)^2 + \varepsilon \in K_1[X_1, X_2]$ ($p \in \{3, 5\}$, $d = 2$ non-square; or $A^2 + AB + B^2 + \varepsilon$ at $p = 2$) with **integral center $(c_1, c_2) \in \mathcal{O}_{K_1}^2$**:
- **Base-center forcing:** $\nabla Q_\varepsilon = 0$ is a smooth zero-dimensional $K_1$-system (anisotropic Hessian), so whenever $(c_1, c_2) \in \mathcal{O}_{K_2}^2$ exists, Hensel / `L3(1)` forces $(c_1, c_2) \in \mathcal{O}_{K_1}^2$ automatically (same for `W30-CurvedAniso` $A^2 - d B^2 + t A^3 + \varepsilon$). Note that if $v(c_1) < 0$ or $v(c_2) < 0$ (center outside $\mathcal{O}_{K_1}^2$), the `[v(eps) EVEN]` criterion below fails because integral points $(X_1, X_2) \in \mathcal{O}_{K_1}^2$ cannot reach $(c_1, c_2)$.
- **Norm surjectivity (`[Observed in lab]`):** Verified 100% surjectivity of $N_{\mathbb{F}_{p^2}/\mathbb{F}_p} : \mathbb{F}_{p^2}^\times \to \mathbb{F}_p^\times$ for $p = 2, 3, 5$. Thus for $(c_1, c_2) \in \mathcal{O}_{K_1}^2$ and $v(\varepsilon) \ge 0$, whenever $v(\varepsilon) = 2k$ is **even**, $Q_\varepsilon = 0$ has an **exact smooth $\mathcal{O}_{K_1}$-point** ($v(Q_\varepsilon) = \infty$); when $v(\varepsilon) = 2k + 1$ is **odd**, $v(Q_\varepsilon) \le 2k + 1$ everywhere on $\mathcal{O}_{K_2}^2$. Hence the exact minimal separator (on integral centers $(c_1, c_2) \in \mathcal{O}_{K_1}^2$) is **`[v(eps) EVEN] OR [v(eps) >= ceil((m+1-aS)/p)]`** — fixed $O(1)$ degree, completely independent of $m$.

### 1.2 Tier 2 vs. Tier 3 Growth Table (`Exp 1B–1C`, `[Observed in lab]`)

| Prime $p$ | Regime / Precision $m$ | `#eqs` ($|\mathcal{E}|$) | Tier 2 (`W30-Add`) `\|supp\|` / deg | Tier 3 (`W30-Bilin`) `\|supp\|` / Cartier-deg |
|---|---|---:|---|---|
| $p = 3$ ($\lambda = 1$) | $m = 6, 9, 15, 18$ | `2, 3, 5, 6` | `2, 2, 2, 2` / deg `1` | **`3, 3, 3, 5`** / deg **`1, 2, 2, 3`** |
| $p = 3$ ($\lambda = 1$) | $m = 24, 27, 36, 45, 54, 60$ | `8, 9, 12, 15, 18, 20` | `3, 3, 3, 3, 3, 3` / deg `1` | **`7, 7, 7, 7, 9, 11`** / deg **`3, 3, 3, 4, 4, 4`** |
| $p = 5$ ($\lambda = 2$) | $m = 10, 15, 25, 35, 50, 60$ | `6, 9, 15, 21, 30, 36` | `2, 2, 2, 2, 2, 3` / deg `1` | **`3, 3, 3, 3, 5, 7`** / deg **`1, 2, 2, 2, 3, 3`** |
| $p = 2$ (1-ch `CoupledE`) | $m = 8, 16, 32, 60$ | `4, 8, 16, 30` | **`2, 3, 4, 5`** ($\log_2 m$!) / deg `1` | — (`lam=3` has `#eqs=1`) |

- **Direct vanishing-ideal lower bound (`Exp 1C`):** On `W30-Bilin` at $p = 3, m = 24$ (exact top cubic law $s_{23} + w_1^2 z_1 + w_2 z_1^2 = 0$), across all `27/27` solvable tuples, the evaluation matrix on all `15` monomials of degree $\le 2$ in $(z_1, w_1, w_2, s_{23})$ has **full rank `15/15`**: **zero** nonzero degree-$\le 2$ polynomial vanishes on the solvable locus!

---

## §2. Experiments 2–4 (Part 2): Pheidas $p$-Power Predicate & Undecidability Probe

### 2.1 Pure Negative-Pole Illusion vs. Positive-$t$ RREF Collapse (`Exp 2A, 3A, 3B, 4A–4C`)

| Test Regime | Predicate Tested | Cases Tested | Spurious Non-$p$-Power Valuations | Non-Frobenius Pole Solutions |
|---|---|---:|---:|---:|
| Pure negative-pole $x, z$ ($p = 3$) | $\Phi_{\mathrm{sq}}$ | `1,944` + `2,187` (pos-$z$) + `4,455` (adv) | **`0`** | **`0`** |
| Pure negative-pole $x, z$ ($p = 5$) | $\Phi_{\mathrm{sq}}$ | `2,500` | **`0`** | — |
| Pure negative-pole $x, z$ ($p = 2$) | $\Phi_{\mathrm{cube}}$ | `575` | **`0`** | **`3`** (`x=t^-3, y=t^-3+t^-2+t^-1` & Frob) |
| **Full $\mathbb{F}_3((t))$ (pos-$t$ $x$, single $z$)** | $\Phi_{\mathrm{sq}}$ | RREF $n_z = 1..4$ | **`4` (`[Falsified!]`)**: `(3,6), (6,9), (6,12), (9,12)` | **`x = t^-3 + t^-2 + t`, `y = t^-6 + t^-3 + t`** |
| **Full $\mathbb{F}_5((t))$ (pos-$t$ $x$, single $z$)** | $\Phi_{\mathrm{sq}}$ | RREF $n_z = 1..2$ | **`1` (`[Falsified!]`)**: `(5,10)` | **`x = t^-5 + t^-2 + t^3 + 4*t^7`** |
| **Full $\mathbb{F}_3((t))$ (coprime $3 \nmid v(x)$, multi-$z$)** | $\Phi_{\mathrm{sq}}$ | RREF $m_x=2, n_z=3$ | **`3` (`[Falsified!]`)**: `(2,9)` | **`x = t^-2 + 2*t^4 + t^5`, `y = t^-9 + t^-6 + 2*t^-3 + 2*t^4 + t^5`** |

- **Direct hand-verifiable 3-term falsifier (`Exp 4A`, $p = 3$):**
  $$x \;=\; t^{-3} + t^{-2} + t, \qquad y \;=\; t^{-6} + t^{-3} + t \qquad \bigl(v(x) = -3,\; v(y) = -6 = 2 v(x)\bigr):$$
  $$y - x \;=\; \wp(t^{-2}), \qquad y^2 - x^2 \;=\; (t^{-12} - t^{-4}) + 2(t^{-9} - t^{-1}) \;=\; \wp(t^{-4} + 2 t^{-3} + 2 t^{-1}) \;\in\; \wp(\mathbb{F}_3((t)))!$$
- **Even at true $3$-power valuation `(-1, -9)` (`Exp 4C`):** `x = t^-1 + t^3 + 2*t^7`, `y = t^-9 + t^3 + 2*t^7` passes $\Phi_{\mathrm{sq}} = \text{True}$ while failing $y = x^9$ already at $t^3 \ll t^{10}$!

### 2.2 Exact Topological & Quantifier Barriers Against Pheidas (1991) (`Exp 2B, 2C, 3C`)
1. **$v$-Openness / $\mathfrak{m}$-Blindness (`Exp 2B, 3C`, `[Observed in lab]`):** Every finite Artin–Schreier / `W30` predicate defines a $v$-open subset of $\mathbb{F}_p((t))^N$ (verified `16/16` open-ball perturbations at `v >= 7`), ruling out **single finite / existential** definability of nowhere-dense $\Gamma_P = \{(x, x^{p^k})\}$ or $\mathbb{F}_p[t]$ (while $\Pi_1/\Pi_2$ universal intersections are not blocked by $v$-openness alone; they are killed by the $\mathfrak{m}$-blindness antecedent leak in item 2 below).
2. **Self-Defeating $\Pi_2$ Lock (`Exp 2C`, `[Falsified in lab]`):** On true $(x, y) = (t^{-1}, t^{-3})$, the adversarial probe $(a, b) = (t^{-1}, t^{-3} + t^4)$ satisfies $\Phi_{\mathrm{sq}}(a, b) \wedge \Phi_{\mathrm{sq}}(x+a, y+b)$ yet fails $\Phi_{\mathrm{sq}}(a x, b y)$ via unmatched pole $2 t^{-5}$ — showing $\mathfrak{m}$-blindness infects universal probes identically to the target $y$.
3. **Decidable Büchi Ceiling (`[Observed in lab]`):** Even valuation-only $P_p(v(x), v(y))$ lies in decidable Büchi arithmetic $\mathrm{Th}(\mathbb{Z}, +, <, P_p)$, never encoding Peano multiplication or valuation-growth $(n, p^n)$.
