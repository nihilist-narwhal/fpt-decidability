# Self-Contained Research Handoff: First-Order Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ (Consolidated State After Wave 87)

> **Purpose of this document:** Consolidated theorem inventory through **Wave 87** (with all review patches and upgrades folded in), two complementary proof engines (Engine 1: Fibration/Cohen-Reciprocity/Filtration-Frobenius; Engine 2: Total-Space Tropical/Frobenius-Envelope/Normal-Bundle/Lipman), graveyard of dead ends and counterexamples, the four honest remaining barriers, and the Wave 88 launch targets.

---

## 1. Mission, Standing Directives, & Rigor Protocol

- **Core Open Problem (Ax–Kochen / Ershov 1965):** Fix a prime $p \ge 2$. Prove **full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$** ($\equiv_T \mathrm{Th}(\mathbb{F}_p((t)))$) by exhibiting a recursively enumerable (r.e.) first-order axiom system true in $\mathbb{F}_p((t))$ and $\mathbb{F}_p(t)^h$ that is model-complete.
- **Standing Directives:**
  1. **100% Pure Decidability Focus:** Zero undecidability red-teaming. Structural counterexamples to candidate *sub-lemmas* or *candidate axiom completeness* ARE strongly encouraged to steer the decidability proof!
  2. **Non-Onion Big-Picture Priority:** STOP degree-by-degree low-degree surface peeling (`d = 2 -> 3 -> 4`) and case-by-case singularity onions. Pursue ONLY dimension-free, degree-free, all-genus, all-prime structural mechanisms.
  3. **Zero False Eurekas / Strict Audit Transparency:** NEVER claim full decidability unless all dimensions $D \ge 1$ are genuinely proved AND independently hostile-audited line by line (`@auditor-w4`).
  4. **Mandatory `STRICT_AST7` Harness:** Every Wave 88+ verifier must be standalone, zero-import, zero-float, zero `/`, `//`, `%`, `**` (use `divmod`, `igcd`, `modinv`, exact canonical rational exponents `(num, den)`), zero unused defs, and pass `/opt/homebrew/bin/python3 -u -W error <script.py>` with `EXIT=0`, `UNUSED=[]`, `STRICT_AST7=0/0/0/0/0/0/0`.

---

## 2. Candidate Master Theory & Outer Logical Reductions

$$T_{\mathrm{master}, \mathrm{AD}, \mathrm{SW}_\infty}^{\mathrm{imp}} \;:=\; T_{\mathrm{df}}^{\mathrm{imp}} \;+\; (\mathrm{G3}) \;+\; T_{\mathrm{AW}}^{\mathrm{imp}} \;+\; T_{\mathrm{ext}} \;+\; T_{\mathrm{AD}}^{\mathrm{imp}} \;+\; T_{\mathrm{Farkas}} \;+\; \bigl\{(\mathrm{SW}_{p^k})\bigr\}_{k \ge 1}.$$

- **Total Pure-Ring Diophantine Collapse (Wave 54):** Full decidability $\iff \forall K_1 \subseteq K_2 \models T$, $\forall D \ge 1$, $\forall$ smooth geom. integral affine $W/K_1$ of dim $D$, $W(K_2) \neq \emptyset \implies W(K_1) \neq \emptyset$.
- **Free $\aleph_1$-Saturation & $\Delta_0$-Completeness (Waves 50B, 69):** WLOG $K_1$ is $\aleph_1$-saturated and $\Delta_0$-complete, with divisible coarse value group $\Gamma_{K_1}^{\mathrm{c}} = \Gamma_{K_1}/\Delta_0$ and **identical coarse residue field** $\overline{K_1}^{\mathrm{c}} = \overline{K_2}^{\mathrm{c}} = \mathbb{F}_p((t))$ unconditionally for both `W58-A` ($r = 0$, immediate) and `W58-B` ($0 < r < D$, non-immediate).
- **`W58-A` Equivalence (`Thm. 62.4`):** Immediate extensions $K_2/K_1$ are 100% equivalent to **universal $T_{\mathrm{ext}}$-maximum preservation** (Anscombe–Kuhlmann's conjecture): $\max_{\mathcal{O}_{K_1}^n} v(F) = \sup_{\mathcal{O}_{K_2}^n} v(F)$ for all $n \ge 1, F \in \mathcal{O}_{K_1}[\mathbf{X}]$.
- **Resultant Pinning (`Thm. 63.2`):** For $F \in \mathcal{O}_{K_1}[X, Y]$ with $\gcd(F_X, F_Y) = 1$, $2 v(F_X), 2 v(F_Y) \ge \Lambda_F \implies 2 v(R_X(x_2)), 2 v(R_Y(y_2)) \ge \Lambda_F$, pinning $(x_2, y_2)$ to a 0-dim algebraic critical point $(\xi, \eta) \in \overline{K_1}^2$.
- **5-Line Miracle Lemma (`Thm. 51.1`):** Over defectless Henselian $A$ with $k_A = \mathbb{F}_p$, $\forall \alpha \in \overline{A}$, $v_2(y_2 - \alpha) \le \max_{f \in A} v(\alpha - f)$ is attained!

---

## 3. Engine 1 (Waves 80–81) & Engine 2 (Waves 82–87) Summary

- **Wave 46 (`Thm. 46S.1`, hostile-audited):** Unconditional all-genera curves ($D = 1$, arbitrary rank).
- **Wave 48 (`Thm. 48H.1`, hostile-audited):** Unconditional rank-1 surfaces ($D = 2$).
- **Wave 66 (`Thm. 66.1`–`66.3`):** Total all-dim additive closure via $T_{\mathrm{AD}}^{\mathrm{imp}}$.
- **Wave 80 (`Thm. 80.1`–`80.5`, `Lem. 80.5`):** Exact $C_k(K)$ calculus; BK-depth surjection; **100% coarsely-tame closure (`Thm. 80.3`)**; branch-swapping nodes (`Thm. 80.4`); Filtration-Frobenius $\mu > \rho$ (`Thm. 80.5`, `Upgrade 80.5-H`).
- **Wave 81 (Tracks 1–4):** All-even $m = 2r$ separable clusters (`Thm. 81.1`–`81.4`); 100% all-prime $\mu = \rho$ closure (`Thm. 81.2.1`); odd-$p$ Case F2 via $T_{\mathrm{AD}}^{\mathrm{imp}}$ (`Thm. 81.2.2` + `Upgrade 81.2.2-B`); cyclic $|P| = p^2$ tower (`Thm. 81.2.4` + `R81T2-1` + `Upgrade 81.2.4-Br`); non-abelian chief-series descent & 3-line Fibre-Hensel bypass (`Thm. 81.3.2`–`81.3.3`); resolution-free Serre-$(R_1)$ Bertini in all $D \ge 2$ for $E = 0$ (`Thm. 81.4A`).
- **Wave 82 (`Thm. 82.1`–`82.3`):** $J_{\min}^{\mathrm{c}} = 0$ 1-line closure in all $D$; transverse curve-slice ($\Lambda_{K_1}^{\mathrm{c}} > 2 J_{\min}^{\mathrm{c}}$); universal all-prime, all-degree non-critical full $p$-basis Frobenius-envelope collapse (`Thm. 82.2`) at $\nu_* = \frac{p}{p-1}\beta$ via 1 $p$-basis step + $T_{\mathrm{AD}}^{\mathrm{imp}}$ + Hensel.
- **Wave 83 (`Thm. 83.1`–`83.2`, `Lem. 83.2A`):** Non-degenerate Morse critical Type-F ($m_0 = 2$, odd $p$); 4-line 1-var coarse-value/residue transfer; all-$D$ coarse Morse Type-S singularities.
- **Wave 84 (`Thm. 84.1`–`84.2`):** **Universal Tropical Smooth-Initial-Form Theorem (`Thm. 84.1`)** via Smith Normal Form + DOAG QE closing every smooth initial toric hypersurface in 1 line using ONLY $T_{\mathrm{df}}^{\mathrm{imp}}$; weighted-homogeneous isolated cones (`Thm. 84.2`).
- **Wave 85 (`Lem. 85.1A`, `Thm. 85.1`–`85.2`):** All-genus curve-valued residue/norm transfer; normal-bundle Morse blowup along arbitrary smooth singular curves $\Sigma \subset \mathrm{Sing}(\overline{V}^{\mathrm{c}})$ (breaking Loop Type 2).
- **Wave 86 (`Thm. 86.1`–`86.2`):** **All-Prime, All-Order $m_0 \ge 1$ Critical Type-F Master Identity (`Thm. 86.1`)** unconditionally closing 100% of super-Frobenius ($m_0 \ge p$) critical Type-F envelopes across ALL $p \ge 2$ and ALL scales $\nu_0 > 0$, plus sub-critical $\nu_0 < \frac{p}{p-m_0}\beta$ for $1 \le m_0 < p$; inductive all-dimension normal-bundle Morse descent (`Thm. 86.2`).
- **Wave 87 (`Thm. 87.1`–`87.3`):** **Unconditional Coarse Lipman Desingularization Lift at $D = 2$ (`Thm. 87.1`)** (Outcome A: $\bar{p} \in \widetilde{S}(F_0)$ is $F_0$-rational hence smooth, closed in 1 line; Outcome B: catch-up pushes perturbation into `Thm. 84.1`'s active tropical face); degenerate critical Type-F order-drop ($m_0 = 3 \to 2$, `Thm. 87.2`); total-space closure of `Prop. 81.4A` surface even for $c(b) = 1 + b^2$ (`Thm. 87.3`).

---

## 4. The 4 Exact Remaining Barriers (Wave 88 Launch Targets)

1. **Barrier 2 / Track A (HIGHEST LEVERAGE — 2-Variable `W58-A` / Anscombe–Kuhlmann's Conjecture):**
   Fuse $T_{\mathrm{ext}}$ + Wave 63 `Thm. 63.2` (resultant pinning) + 5-Line Miracle Lemma `Thm. 51.1` + Waves 82–87 to **prove** $\max_{\mathcal{O}_{K_1}^2} v(F) = \sup_{\mathcal{O}_{K_2}^2} v(F)$ for all $F \in \mathcal{O}_{K_1}[X, Y]$ over $T_{\mathrm{master}, \mathrm{AD}, \mathrm{SW}_\infty}^{\mathrm{imp}}$ (or find a sharp non-maximal counterexample revealing the exact missing universal duality axiom!).
2. **Barrier 1 / Track B (Complete 100% of $D = 2$ `W58-B` — Termination of `Thm. 87.1` Outcome B):**
   Prove finite termination (or identify a sharp non-terminating loop!) of alternating Lipman (`Thm. 87.1`) + Tropical (`Thm. 84.1`) Outcome-B catch-ups for arbitrary-rank surfaces $D = 2$ over $K_1 \models T_{\mathrm{master}, \mathrm{AD}, \mathrm{SW}_\infty}^{\mathrm{imp}}$!
3. **Barrier 3 / Track C (Engine 1 $D \ge 3$ Bridge — `G81-2a` Tate $E \ge 1$ + `G81-2b` Singular-Locus Slicing):**
   Attack `G81-2a` ($E \ge 1$ inseparable boundary descent $W(K_1(t^{1/p^E})) \to W(K_1)$) and `G81-2b` (pure 1-var Newton-polygon / étale-slice existence over $K_2$ for $\Phi_{\mathrm{flip}}$ near $\operatorname{Sing}(Z)$ at $\dim B \ge 2$) so Engine 1 + Engine 2 cleanly lift $D = 2 \implies$ ALL $D \ge 3$ without char-$p$ resolution!
4. **Barrier 1–3 / Track D (Sub-Critical Type-F $1 \le m_0 < p$ & Non-Galois Odd-$p$ `Wall 1b-i` / Regime III):**
   Attack the remaining sub-critical window $\nu_0 \ge \frac{p}{p - m_0}\beta$ for $2 \le m_0 < p$ (generalizing `Thm. 87.2` order-drop to all $p, m_0$) AND test whether Engine 2's total-space Frobenius-envelope / tropical engine directly kills Engine 1's residual `Wall 1b-i` ($F(W_0, N_p) = 0$) and thin wild annuli!
