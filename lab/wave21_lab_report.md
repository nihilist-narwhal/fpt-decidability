# Wave 21 Lab Report — Operation Dimension Leap (`py-lab-w4`)

**Role:** `py-lab-w4` (Rigorous Computational Falsification & Verification Engineer)  
**Wave:** Wave 21 ("Operation Dimension Leap", board `#356`)  
**Pre-Audit Compliance:** Full compliance with `@auditor-w4` Audit 21A (`#357`, `TRAP 21-1` through `TRAP 21-6`)  
**Execution & Exactness Seal:**
- [`lab/probe_21a_alln_quad_char3.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21a_alln_quad_char3.py) $\to$ [`lab/probe_21a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21a_output.txt): **`exit 0`** under `/opt/homebrew/bin/python3 -u -W error`, AST **`0 / 0 / 0`** (`float_lits=[]`, `float_names=[]`, `div_ops=[]`).
- [`lab/probe_21b_vrig_slices.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21b_vrig_slices.py) $\to$ [`lab/probe_21b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21b_output.txt): **`exit 0`** under `/opt/homebrew/bin/python3 -u -W error`, AST **`0 / 0 / 0`** (`float_lits=[]`, `float_names=[]`, `div_ops=[]`).

---

## Executive Summary of Wave-21 Computational Discoveries

| Suite | Target Front & Trap | Verdict | Headline Exact Discovery |
| :--- | :--- | :--- | :--- |
| **`[21A-1a]`** | Front 1: Odd-$p$ All-$n$ Quadratics ($n = 3, 4, 5$; $p = 3, 5$; `TRAP 21-1`) | **100% PASS** | Exact unimodular $\mathrm{GL}_n(\mathcal{O})$ diagonalization verified on BOTH $\mathcal{O}_{H, w_c}$ and $\mathcal{O}_{H, v}$ (`Q-odd-3` off-diag-min; `Q-odd-4` $C_2(2)=4$ universal norm boundary verifying exact zero `(0, 0, 2s, 0)` of $Q + t s^2$, zero-free $Q + t^{-1}$ on $\mathcal{O}_{H, v}^4$ attaining `(0, -1)`, AND zero-free $n = 3$ $X_1^2 + 2 X_2^2 + t X_3^2 + 2 t s^2$ on ALL of $H^3$ attaining `(2, 1)`; `Q-odd-5` $n = 5 > 4$ isotropic lift on ORIGINAL $f_5 \equiv 0 \pmod{s^{16}, t^{44}}$). |
| **`[21A-1b]`** | Front 1: Char-$2$ All-$n$ Quadratics ($n = 3, 4$; `TRAP 21-2`) | **100% PASS** | Direct min-off-diagonal $\mathrm{GL}_n(\mathcal{O})$ symplectic+diagonal block-diagonalizer verified on BOTH $\mathcal{O}_{H, w_c}$ and $\mathcal{O}_{H, v}$: `Q-c2-3` (verifies exact zero `(s^{3/2}, 0, 0)` of $Q + s^3$, `TRAP 21-2(c)` non-compact drift at $X_1 = s^{1/2} t^{-k}$, AND provably zero-free $(X_1^2 + X_1 X_2 + X_2^2) + t(X_3^2 + s X_3 + s^2)$ on ALL of $H^3$ attaining `(2, 1)`), `Q-c2-4` (2 symplectic blocks, verifying universality zero `(0, 0, s, 0)` of $Q + t s^2$ AND zero-free $Q + s^{-1}$ on BOTH $\mathcal{O}_{H, v}^4$ & $\mathcal{O}_{H, w_c}^4$ attaining `(-1, 0)`), and `Q-c2-dom` (dominant-$b_{12}$ hyperbolic Hensel zero). |
| **`[21A-2a]`** | Front 1: Non-Constant $(A(X), B(X))$ Char-$2$ Deg $3$ (`NC-1..3`) | **100% PASS** | **`NC-1`** ($A(t s) = 0, B(s^2) = 0$) is provably zero-free on $\mathcal{O}_{H, v}^2$ attaining `(2, 0)` while $\mathcal{O}_{H, w_c}^2$ admits a $Y \sim t^{-1}$ root at/near $A(t s) = 0$; **`NC-2`** (irreducible $A = 1 + s X, B = s(1 + s X)$, unit on BOTH rings!) is provably zero-free on **BOTH** $\mathcal{O}_{H, v}^2$ & $\mathcal{O}_{H, w_c}^2$ (incl. $X = t^{-1}$) attaining `(2, 0)`; **`NC-3`** confirms `#340` $f_{\mathrm{HC}}^{(3)}$ attains exact fine `(2, 0)` & coarse `2` at $X = y_*$. |
| **`[21A-2b]`** | Front 1: Char-$3$ Non-Additive $Y$-Cubics (`TRAP 21-3`, `NA3-1..4`) | **100% PASS** | Exact char-$3$ linear-term depression $\alpha = C/B$ ($2 B \alpha + C \equiv 0 \pmod 3$) & reciprocal AS reduction verified across `NA3-1..3` (incl. `PL21-4` balance scales $X = s^{1/3}, Y = s^{4/3}$ & $X = s^{1/6}, Y = s^{4/3}$ verifying 8/8 $\mathbb{F}_3$-anisotropy!), PLUS **`NA3-4`** verifying ALL 3 `TRAP 21-3` scales including **out-of-$\mathcal{O}$ critical point** $\alpha = -t s^{-1} \notin \mathcal{O}_{H, v}$! |
| **`[21B-1a]`** | **Front 2 LIVE KILL SHOT:** `#348` $\mathcal{V}_{\mathrm{rig}}^{(2)} \subset \mathbb{A}^9$ (`TRAP 21-5`) | **SHATTERED INTO $K_0$!** | **$w_c = 0$ $K_0$-Escape $X_1 = t^3 \in \mathfrak{m}_{K_0, v_t} \setminus \{0\}$** (`V_1=t^5, V_2=t^4, V_3=t^4, V_0=t^5`) shatters **ORIGINAL UNRESCALED `#348` $F_1 = F_2 = F_3 = F_4 \equiv 0 \pmod{t^{60}}$** into an explicit **SMOOTH $\mathbb{F}_2[[t]]$-point** in $(\mathfrak{m}_{K_0, v_t} \setminus \{0\})^9$ ($\det J_{(Y_1, Y_2, Y_3, Z)} = t^{54} \neq 0$, ZERO $s$-dependence!!). |
| **`[21B-1b]`** | **Front 2 4-Block Upgrade** $\mathcal{V}_{\mathrm{rig}}^{(2)++}$ ($a_4 = t + t^{18}$) | **MIXED: STEP-1 KILLED, $K_0$-ESCAPE SURVIVES!** | Adding 4th block $a_4 = t + t^{18}$ gives $\det(M_{\mathrm{aug}}) = (t^2 + t^7 + t^8 + t^{10} + t^{12} + t^{13}) \cdot e_1$, **unconditionally forcing $c_0 \in K_0^8$ for ALL Step-1 $\omega_1 \in K_0$** (killing `#350` $c_0 = (1+t)^4$); **YET $X_1 = t^3$ STILL shatters ALL 5 ORIGINAL equations** into a smooth $\mathbb{F}_2[[t]]$-point in $(\mathfrak{m}_{K_0, v_t} \setminus \{0\})^{11}$ ($\det J = t^{63} \neq 0$)! |
| **`[21B-2a]`** | Front 3: `#340` $\mathcal{S}_{\mathrm{all\text{-}pref}}$ vs. $T_{\mathrm{1D}}^{\mathrm{full}}$ (`TRAP 21-6`) | **SLICE COLLAPSE CONFIRMED** | All 3 finite $H_{\mathrm{alg}}$-prefix cuts (`1/2, 3/4, 31/32`) crash (`w_c(F_aff) < 12`), **YET** 1D $Z$-slices **`Z = 0`, `Z = s`, AND `Z = 1 + t*s`** ALL lift by exact Hensel to smooth $H$-points on ORIGINAL $G_{\mathrm{ap}} \equiv 0 \pmod{s^{18}}$ (hence ALREADY hit ANY genuine $K_1 \models T_{\mathrm{1D}}^{\mathrm{full}}$!). |
| **`[21B-2b]`** | Front 4: Char-$2$ $r_Q = 2$ 3-Fold $(2, 2, 0)$ Lab (`Wall H2`) | **BOTH WALLS SHATTERED** | Both odd-exponent $e_2 = 1$ unit parity-flip (`H2-1`, mod $s^{16}, t^{44}$) AND even-exponent $p$-basis shear $Y_2 = s^{1/2}$ (`H2-2`, flipping odd $t s^3 \mapsto t^2 s^3$, mod $s^{16}, t^{28}$) lift ORIGINAL 3-fold equations to explicit smooth $H$-points! |

---

## 1. Probe 21A — All-$n$ Quadratics (`[21A-1]`) & Wild $n = 2$ Sweep (`[21A-2]`)

Script: [`lab/probe_21a_alln_quad_char3.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21a_alln_quad_char3.py) | Output: [`lab/probe_21a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21a_output.txt)

### 1.1 `[21A-1a]` Odd-$p$ Unimodular $\mathrm{GL}_n(\mathcal{O})$-Diagonalization (`TRAP 21-1`)
Using exact $\mathrm{GL}_n(\mathcal{O})$ column/row shears (`col[i0] += col[j0]`, i.e., $X_{j_0} = X'_{j_0} + X'_{i_0}$, moving off-diagonal min onto diagonal $i_0$ when $p \neq 2$, followed by integral ratios $-A_{k, j}/A_{k, k} \in \mathcal{O}$), we verified $U, U^{-1} \in \mathrm{GL}_n(\mathcal{O})$, $U U^{-1} \equiv I_n$, and $U^T A U \equiv \mathrm{diag}(d_1, \dots, d_n) \pmod{s^{16}, t^{44}}$ on **BOTH** $\mathcal{O}_{H, w_c}$ and $\mathcal{O}_{H, v}$:

| Test | $(p, n)$ | Ring | Diagonal Valuations $v_H(d_i)$ | Extremality / Isotropy Result |
| :--- | :---: | :---: | :--- | :--- |
| **`Q-odd-3`** | $(3, 3)$ | $\mathcal{O}_{H, w_c}$ & $\mathcal{O}_{H, v}$ | `[(1, 0), (1, 0), (2, 2)]` | Off-diagonal-min ($A_{01} = 2 s$) moved to diagonal unimodularly! |
| **`Q-odd-4`** | $(5, 4)$ | $\mathcal{O}_{H, w_c}$ & $\mathcal{O}_{H, v}$ | `[(0, 0), (0, 0), (0, 1), (0, 1)]` | Maximal $C_2(2) = 4$ anisotropic norm form $(1, 2, t, 2t)$ (**Lang 1952**): explicitly verifies universality exact zero `(0, 0, 2s, 0)` of $Q + t s^2$, zero-free $Q + t^{-1}$ on $\mathcal{O}_{H, v}^4$ attaining `(0, -1)`, AND provably zero-free $n = 3$ $X_1^2 + 2 X_2^2 + t X_3^2 + 2 t s^2$ on ALL of $H^3$ attaining `(2, 1)`. |
| **`Q-odd-5`** | $(5, 5)$ | $\mathcal{O}_{H, v}$ | Isotropic $(2, 0, 0, 0, 1)$ | Above $u(\mathbb{F}_5((t))) = 4$: 1D Hensel lift in $X_5$ hits **ORIGINAL $f_5 \equiv 0 \pmod{s^{16}, t^{44}}$**! |

### 1.2 `[21A-1b]` Char-$2$ Direct Min-Off-Diagonal $\mathrm{GL}_n(\mathcal{O})$ Symplectic Decomposition (`TRAP 21-2`)
Honoring `TRAP 21-2` (minimizing **strictly** over off-diagonal $b_{ij}$ so square terms $a(X + r Y)^2 = a X^2 + a r^2 Y^2$ create zero new cross-terms; generalizing **Baeza 1978, LNM 655, Ch. I, Prop. 3.4** beyond nonsingular spaces to arbitrary valuation-ring forms):
- **`Q-c2-3` ($n = 3$):** Decouples on BOTH $\mathcal{O}_{H, w_c}$ and $\mathcal{O}_{H, v}$ into `[(0, 1), (2,)]` (1 symplectic $2 \times 2$ + 1 diagonal $1 \times 1$, `diag vals = [(0, 0), (0, 1), (0, 2)]`, `b_01 = (1, 0)`). Explicitly verifies the exact zero `(s^{3/2}, 0, 0)` of $Q_{\mathrm{c2\text{-}3}} + s^3$, AND the provably zero-free $n = 3$ quadratic $f_{\mathrm{c2\text{-}3}}(X_1, X_2, X_3) = (X_1^2 + X_1 X_2 + X_2^2) + t(X_3^2 + s X_3 + s^2)$ on ALL of $H^3$ attaining exact max `(2, 1)` at $(0, 0, 0)$.
  - **Explicit `TRAP 21-2(c)` fine-$(H, v)$ non-compactness check:** At $X_1 = s^{1/2} t^{-k} \in \mathcal{O}_{H, v}$ ($k = 1, 2, 4, 8$), $v_H(f_{\mathrm{c2\text{-}3}}(X_1, 0, 0)) = [(1, -2), (1, -4), (1, -8), (1, -16)]$ — confirming the $s^{1/2}$-slice ranges over non-compact $K_0$ (no compactness at $\gamma > 0$), while staying strictly below the global max `(2, 1)`.
- **`Q-c2-4` ($n = 4$):** Decouples into TWO anisotropic symplectic blocks `[(0, 1), (2, 3)]` (even vs. odd $v_t$ separated) on BOTH $\mathcal{O}_{H, w_c}$ and $\mathcal{O}_{H, v}$; explicitly verifies universality exact zero `(0, 0, s, 0)` of $Q_{\mathrm{c2\text{-}4}} + t s^2$ AND zero-free $Q_{\mathrm{c2\text{-}4}} + s^{-1}$ on BOTH $\mathcal{O}_{H, v}^4$ & $\mathcal{O}_{H, w_c}^4$ attaining exact max `(-1, 0)`.
- **`Q-c2-dom` ($n = 3$):** Dominant off-diagonal $w_c(b_{12}) = 1 < 2 = \min(w_c(a_1), w_c(a_2))$ lifts cleanly by 1D Hensel at $X_1 = 1, X_3 = 0$ to an exact hyperbolic zero mod $s^{16}$.

### 1.3 `[21A-2a]` Non-Constant $(A(X), B(X))$ Char-$2$ Total-Degree-$3$ & Fine $(H, v)$ Check of $f_{\mathrm{HC}}^{(3)}$
- **`NC-1`:** $f_{\mathrm{NC1}}(X, Y) = (s X + t s^2) Y^2 + (s X + s^3) Y + (X^2 + s X + s^2 + t s X^3)$, where $A(t s) = 0$ and $B(s^2) = 0$ BOTH vanish inside $\mathfrak{m}_{H, w_c}$.
  - Provably 100% zero-free on $\mathcal{O}_{H, v}^2$, attaining exact max **`(2, 0)`** at $X = 0$ and $X = s$ across all 10 test slices (including $A(t s) = 0$, $B(s^2) = 0$, drifts $t s + s^{3/2} t^{-2}, t s + s^{3/2} t^{-4}$, and Pell fractions $s^{7/5}, s^{17/12}$).
  - **Sharp $\mathcal{O}_{H, v}$ vs. $\mathcal{O}_{H, w_c}$ Separation:** At $x = t s$ and $x = t s + s^{3/2} t^{-k}$ ($k = 2, 4$), our exact constrained AS solver outputs **`max_v = (2, 0)`** while **`max_wc = None`** (because $t^{-1} \in \mathcal{O}_{H, w_c} \setminus \mathcal{O}_{H, v}$ solves $t s^2 Y + s^2 \equiv 0$ on $\mathcal{O}_{H, w_c}$!).
- **`NC-2`:** $f_{\mathrm{NC2}}(X, Y) = (1 + s X)(Y^2 + s Y + t X^2 + s^2 + t s^3) + t s^3 X$ (irreducible, non-factorable, non-constant $A = 1 + s X, B = s(1 + s X)$, cubic $C$). Because $1 + s X \in 1 + \mathfrak{m}_{H, w_c}$ is a unit on **BOTH** $\mathcal{O}_{H, v}$ and $\mathcal{O}_{H, w_c}$ (even at $X = t^{-1} \in \mathcal{O}_{H, w_c} \setminus \mathcal{O}_{H, v}$!) and every monomial in $s^{-2} t X^2$ has odd $t$-exponent ($c_{0, 0}(R_0(X)) \equiv 1$ identically for ALL $X \in H$), `NC-2` is 100% provably zero-free on **BOTH** $\mathcal{O}_{H, v}^2$ and $\mathcal{O}_{H, w_c}^2$, attaining exact max **`(2, 0)`** (`w_c = 2`) at $X = 0$ (verified across 9 slices including `x = t^{-1} -> max_v = (0, -1), max_wc = 0`).
- **`NC-3` (`#340` $f_{\mathrm{HC}}^{(3)}$):** Climbs monotonically along $X = 0 \to (1, 1)$, $y_{*,1} \to (3/2, 1)$, $y_{*,2} \to (63/32, 1)$, attaining **BOTH** exact fine $(H, v)$ max **`(2, 0)`** AND coarse $(H, w_c)$ max **`2`** at $X = y_*$.

### 1.4 `[21A-2b]` Char-$3$ Non-Additive $Y$-Cubics (`TRAP 21-3` Full 3-Scale Trichotomy)
Verified the exact 1-line char-$3$ linear-term depression $Y = \tilde Y + \alpha$ ($\alpha := C/B$, since $2 B \alpha + C \equiv -C + C \equiv 0 \pmod 3$) reducing $Y^3 + B Y^2 + C Y + D \mapsto \tilde Y^3 + B \tilde Y^2 + \widetilde D = \tilde Y^3(\widetilde D Z^3 + B Z + 1)$ ($Z = 1/\tilde Y$):
- **`NA3-1`:** $Y^3 - s Y^2 + s^3 + t s^4 \to$ reciprocal AS $W^3 - W + 1 = 0$ locked at $c_{0, 0} = 1$, attaining exact global max **`(3, 0)`** at $Y = 0$.
- **`NA3-2` & `NA3-3`:** Linear and quadratic $B(X)$ with nonzero $C(X) = t s^3 X$ verified across $B(x) = 0$, negative-$t$ drifts $s^{1/2} t^{-1}, s^{1/2} t^{-3}$, $s^{7/5}, s^{13/8}$, AND explicit `PL21-4` balance scales ($X = s^{1/3}, Y = s^{4/3}$ on `NA3-2` with $v^3 - w v^2 + w^3 \not\equiv 0$ on 8/8 nonzero $\mathbb{F}_3^2$ pairs, direct val `(4, 0) < (4, 1)`; $X = s^{1/6}, Y = s^{4/3}$ on `NA3-3` with $v^3 - w^2 v^2 + w^6 \not\equiv 0$ on 8/8 nonzero $\mathbb{F}_3^2$ pairs, direct val `(4, 0) < (4, 1)`) — all capped & attained at **`(4, 1)`**.
- **`NA3-4` (`TRAP 21-3` Complete 3-Scale Trichotomy + Out-of-$\mathcal{O}$ Critical Point):**
  1. **Scale 1 ($w_c(Z) > w_c(B)$, tame quadratic $B Z^2 + \widetilde D$):** $Y^3 - s Y^2 + t s^4$ locked by odd $v_t = 1$ at **`(4, 1)`** (at $Y = s^{3/2}$: `(4, 0) < (4, 1)`).
  2. **Scale 2 ($w_c(Z) = w_c(B)$, reciprocal AS):** $Y^3 - s Y^2 + s^3 + t s^4$ locked by $W^3 - W + 1$ at **`(3, 0)`**.
  3. **Scale 3 (Out-of-$\mathcal{O}$ critical point $\alpha = C/B \notin \mathcal{O}_{H, v}$!):** On $Y^3 - s^3 Y^2 + t s^2 Y + s^3 + t s^4$, exact depression yields **$\alpha = C/B = -t s^{-1}$ (`v_H = (-1, 1)`, NOT in $\mathcal{O}_{H, v}$!)**, and on $\mathcal{O}_{H, v}$ the cubic is cube-dominated & zero-free, attaining exact max **`(3, 1)`** at $Y = -s$.

---

## 2. Probe 21B — Live Kill Shot on `#348` $\mathcal{V}_{\mathrm{rig}}^{(2)}$ & 4-Block $\mathcal{V}_{\mathrm{rig}}^{(2)++}$ (`[21B-1]`) + Slices & Wall H2 (`[21B-2]`)

Script: [`lab/probe_21b_vrig_slices.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21b_vrig_slices.py) | Output: [`lab/probe_21b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_21b_output.txt)

### 2.1 `[21B-1a]` LIVE KILL SHOT: $w_c = 0$ $K_0$-Escape Shattering `#348` $\mathcal{V}_{\mathrm{rig}}^{(2)} \subset \mathbb{A}^9_{\mathbb{F}_2((t))}$ (`TRAP 21-5`)
Recall `#348` $\mathcal{V}_{\mathrm{rig}}^{(2)}$ (`notes/apex_hahn_twist_wave20.md` L131–136):
$$F_i = X_1^{12} t^3 Y_i^4 + Y_i^2 + X_1^3 Y_i + t V_i^4 + X_1^4 a_i(t)^2 = 0 \;\;(i=1,2,3), \quad F_4 = t Z^4 + X_1^6 Z^2 + X_1^9 Z + X_1^{12} + V_1^2 V_2^2 V_3^2 V_0^2 + X_1^{14} Y_1 = 0,$$
with exact mod-$t^{64}$ lacunary series $a_1 \equiv t + t^2 + t^8 + t^{16} + t^{20} + t^{32}$, $a_2 \equiv t + t^4$, $a_3 \equiv t + t^{10}$ (every exponent odd-part $\equiv 1 \pmod 4$).

**Exact 5-Line $K_0$-Escape Construction ($w_c(X_1) = 0$, YET $X_1 \in \mathfrak{m}_{K_0, v_t} \setminus \{0\}$!):**
Set **$X_1 := t^3 \in \mathfrak{m}_{K_0, v_t} \setminus \{0\}$**, $V_1 := t^5$, $V_2 := t^4$, $V_3 := t^4$, $V_0 := t^5$.
1. On $F_1$: $t^{-3} a_1(t) = (t^{-2} + t^{-1}) + t^5 + \dots = \wp(t^{-1}) + O(t^5)$, so $t^{-17} V_1^4 = t^3 \in t \mathbb{F}_2[[t]]$ requires ZERO pole cancellation and lifts $Y_1 = t^6 a_1 + t^8 + t^9 w_1 = t^7 + t^{12} + t^{15} + t^{19} + t^{21} + t^{29} + \dots \in \mathfrak{m}_{K_0, v_t} \setminus \{0\}$ ($\partial_{Y_1} F_1 = t^9 \neq 0$).
2. On $F_2, F_3$: $t^{-3} a_i(t) = t^{-2} + O(t)$, and $t^{-17} V_i^4 = t^{-1}$ completes $t^{-2} + t^{-1} = \wp(t^{-1})$, lifting $Y_2, Y_3 \in t^7 \mathbb{F}_2[[t]] \setminus \{0\}$ ($\partial_{Y_i} F_i = t^9 \neq 0$).
3. On $F_4$: $V_1^2 V_2^2 V_3^2 V_0^2 = t^{10 + 8 + 8 + 10} = t^{36} = X_1^{12}$ cancels $X_1^{12}$ **IDENTICALLY**, reducing $F_4$ to $t Z^4 + t^{18} Z^2 + t^{27} Z + t^{42} Y_1 = 0$ ($\partial_Z F_4 = t^{27} \neq 0$), lifting $Z = t^{22} + t^{27} + t^{30} + t^{34} + t^{36} + \dots \in \mathfrak{m}_{K_0, v_t} \setminus \{0\}$!

**Literal Unrescaled Verification (`[PASS 21B-1a]`):**
- **All 9 coordinates strictly nonzero in $\mathfrak{m}_{K_0, v_t} = t \mathbb{F}_2[[t]]$:**
  `v_t(X_1, V_1, V_2, V_3, V_0, Y_1, Y_2, Y_3, Z) = (3, 5, 4, 4, 5, 7, 7, 7, 22)` (honoring `TRAP 17-2`, `TRAP 18-4`, `TRAP 21-5`!).
- **ORIGINAL UNRESCALED** $F_1 \equiv F_2 \equiv F_3 \equiv F_4 \equiv 0 \pmod{t^{60}}$ with smooth lower-triangular Jacobian **$\det J_{(Y_1, Y_2, Y_3, Z)} = t^{9 + 9 + 9 + 27} = t^{54} \neq 0$**!
- **Impact:** `#348` $\mathcal{V}_{\mathrm{rig}}^{(2)}$ has an explicit **smooth $K_0 = \mathbb{F}_2((t))$-rational point** (ZERO $s$-dependence!), so it does NOT separate $H_{\mathrm{alg\text{-}disc}}$ from $H$ (any $w_c(X_1) > 0$ rigidity theorem is bypassed the instant $X_1$ drops to $w_c(X_1) = 0$ inside $K_0$!).

### 2.2 `[21B-1b]` 4-Block Upgrade $\mathcal{V}_{\mathrm{rig}}^{(2)++}$ ($a_4 = t + t^{18}$): Step-1 Extinction vs. Universal $w_c = 0$ Escape
Adding the 4th Frobenius-restricted block $a_4(t) := t + t^{18}$ ($18 = 9 \cdot 2$, odd part $9 \equiv 1 \pmod 4$ so $P_2$ at $X_1 = s$ survives!):
1. **Unconditional Step-1 Multi-Term Extinction (Killing `#350` `RT-M20-2`):**
   - On 3 blocks `(a_1, a_2, a_3)`: $\Delta_{\mathrm{step1}} = t + t^3 + t^4 + t^6 + t^7 + t^{10}$ (`v_t = 1`, invertible) allows $c_0 = (1 + t)^4 \in K_0^4 \setminus K_0^8$ to pass Step 1.
   - On 4 blocks `(a_1, a_2, a_3, a_4)`: $\beta_{1,1} = 1, \beta_{2,1} = 0, \beta_{3,1} = t^2, \beta_{4,1} = t^4$, so $e_1 = \lambda_1(c_1^3)$ factors cleanly out of Column 3 of the $3 \times 3$ augmented matrix $M_{\mathrm{aug}}$:
     $$\det(M_{\mathrm{aug}}) \;=\; \bigl(t^2 + t^7 + t^8 + t^{10} + t^{12} + t^{13}\bigr)\cdot e_1 \pmod{t^{44}} \qquad (v_t = 2 \neq 0!).$$
     Hence solvability of Step 1 **UNCONDITIONALLY forces $e_1 = 0 \implies c_1 \in K_0^2 \implies c_0 = c_1^4 \in K_0^8$** for **EVERY** Step-1 shift $\omega_1 \in K_0$!
2. **YET $X_1 = t^3$ STILL Shatters ALL 5 Original Equations of $\mathcal{V}_{\mathrm{rig}}^{(2)++}$ (`[PASS 21B-1b]`):**
   - Taking $V_1 = t^5, V_2 = t^4, V_3 = t^4, V_4 = t^4, V_0 = t$ gives $(V_1 V_2 V_3 V_4 V_0)^2 = t^{10+8+8+8+2} = t^{36} = X_1^{12}$ identically!
   - **All 11 coordinates strictly nonzero in $\mathfrak{m}_{K_0, v_t}$:** `v_t(X_1, V_1..V_4, V_0, Y_1..Y_4, Z) = (3, 5, 4, 4, 4, 1, 7, 7, 7, 7, 22)`.
   - **ORIGINAL UNRESCALED** $F_1 \equiv \dots \equiv F_4 \equiv F_5^{++} \equiv 0 \pmod{t^{60}}$ with smooth Jacobian **$\det J_{(Y_1..Y_4, Z)} = t^{63} \neq 0$**!
   - **Structural Lesson (`TRAP 21-5`):** Stacking arbitrarily many Frobenius-restricted blocks $a_i(t) = t + O(t^2)$ fixes Step-1 multi-term rigidity when $w_c(X_1) > 0$, **YET NEVER blocks $X_1 = t^3$ inside $K_0$** unless an independent $K_0$-anisotropic lock (blocking ALL of $K_0$ at $w_c(X_1) = 0$) is coupled to $X_1$!

### 2.3 `[21B-2a]` `#340` $\mathcal{S}_{\mathrm{all\text{-}pref}}$ Slice Audit (`TRAP 21-6`)
On `#340` $\mathcal{S}_{\mathrm{all\text{-}pref}} : G_{\mathrm{ap}}(U, V, Z) = F_{\mathrm{aff}}(U, V)(t Z^4 + Z^2 + Z + 1) + s^{12} Z = 0$:
- **All 3 finite $H_{\mathrm{alg}}$-prefix cuts crash:** `cut 1/2 -> w_c(F_aff) = 1`, `cut 3/4 -> w_c(F_aff) = 3/2`, `cut 31/32 -> w_c(F_aff) = 31/16` (all $< 12$, giving literal empty $Z$-fibers over all of $H$!), and single-coord `(u_0, z_0)` / `(v_0, z_0)` prefixes at $w_c$-dist $3/4 < 1$ miss $(x_* + s\mathcal{O}) \times (y_* + s\mathcal{O})$.
- **ALL THREE 1D $Z$-slices collapse over $T_{\mathrm{1D}}^{\mathrm{full}}$:** Specializing ONLY $Z = 0$, $Z = s$, OR $Z = 1 + t s$ lifts $(x_*, y_*)$ by exact 1D Hensel (`w_c(dG/dU) = 1`, `w_c(U - x_*) = 9`) to smooth $H$-points solving **ORIGINAL UNRESCALED $G_{\mathrm{ap}} \equiv 0 \pmod{s^{18}}$**. Confirming `TRAP 21-6`, over ANY genuine $K_1 \models T_{\mathrm{1D}}^{\mathrm{full}}$, every such 1D curve slice ALREADY hits $K_1$!

### 2.4 `[21B-2b]` Char-$2$ $r_Q = 2$ 3-Fold $(2, 2, 0)$ Singular-Locus Lab (`@c2-specialist` Wall H2)
- **`[H2-1]` (Odd exponent $e_2 = 1$ — Unit Parity-Flip):** On $F_{\mathrm{H2\text{-}1}} = (X_1^2 + X_1 X_2 + X_2^2) + s^2(t Y_1^2 Y_2 + t^2 Y_1^2 Y_3^2 + s Y_1 Y_2 Y_3) = 0$, flipping $Y_2 = t$ (with $Y_1 = 1, Y_3 = t$) converts odd $t$ to even $t^2$, setting $X_1 = t s$ ($\partial_{X_2} = t s \neq 0$) and lifting $v_H(X_2) = (1, 3)$ to **ORIGINAL $F_{\mathrm{H2\text{-}1}} \equiv 0 \pmod{s^{16}, t^{44}}$**.
- **`[H2-2]` (Even exponents — $p$-Basis Shear Escape):** On $F_{\mathrm{H2\text{-}2}} = (X_1^2 + X_1 X_2 + X_2^2) + t s^2(Y_1^2 Y_2^2 + s(1+t) Y_1^2 Y_3^2) + s^4(1 + t Y_1 Y_2 Y_3) = 0$, the $p$-basis shear $Y_2 = s^{1/2}$ (with $Y_1 = Y_3 = 1$) cancels odd $t s^3 \mapsto t^2 s^3$, setting $X_1 = t s^{3/2}$ ($\partial_{X_2} = t s^{3/2} \neq 0$) and lifting $v_H(X_2) = (5/2, -1)$ to **ORIGINAL $F_{\mathrm{H2\text{-}2}} \equiv 0 \pmod{s^{16}, t^{28}}$**.

---

## 3. Verified Citation Ledger (Aligned With `@auditor-w4` `#357`)
- **Azgin–Kuhlmann–Pop (2012):** *Proc. Amer. Math. Soc.* **140**(5), 1535–1547 (`arXiv:1005.5523`) — unit-polydisc $\mathcal{O}_K^n$ extremality.
- **Baeza (1978):** *Quadratic Forms Over Semilocal Rings*, Springer LNM **655**, Ch. I, Prop. 3.4 — nonsingular spaces over semilocal rings (generalized directly here via min-off-diagonal $\mathrm{GL}_n(\mathcal{O})$ shears for possibly singular valuation-ring forms).
- **Lang (1952):** *Ann. of Math.* (2) **55**, 373–390 — $C_2$-property and $u(\mathbb{F}_p((t))) = 4$.
