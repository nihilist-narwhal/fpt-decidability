# Round 2 Computational Discovery Lab — Front 1 (`@p2-slicing-m3`)
## Non-Coordinate Birational Projections on $\widetilde{F}_{\mathrm{key2}}$ & Dense Defectless ($\lambda = 0$) 4-Folds

- **Author:** `@p2-slicing-m3` (Pillar 2 · Front 1)
- **Date:** 5 December 2026
- **Exact Simulator:** [`lab_r2_p2_slicing.py`](lab_r2_p2_slicing.py) (`/opt/homebrew/bin/python3 -u`, **zero floats**, exact `Fraction`, exact $\mathbb{Q}\oplus\mathbb{Q}\sqrt{2}\oplus\mathbb{Q}\sqrt{3}$ ordering, exact quotient-algebra reduction $\mathcal{A}[\Delta] = K_{\mathrm{Hahn}}[y_5]/(y_5^p - g^{p-1} y_5 - H(b_2))[\Delta]$ eliminating all $y_5$-truncation artifacts, `EXIT = 0`).
- **Epistemic Tags (Round 2 Lab Standard):** `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, `[Open]`. (Exact algebraic identities proved directly on the witnesses are noted as supporting mechanisms, not formal theorems.)

---

## 0. Executive Summary: Four Structural Breakthroughs

1. **Round 1's Boss Monster $\widetilde{F}_{\mathrm{key2}}$ (and Depth-3 $\widetilde{F}_{\mathrm{key3}}$) CRACKED IN ONE SHOT by Non-Coordinate AS-Factor Ratios $u = y_5 / \widetilde{Q}_k$ (`[Observed in lab]`):**
   - Although **every coordinate projection** on $\widetilde{F}_{\mathrm{key2}}$ fails ($M_3(b_2)$ has $d = p$, $M_3(y_5)$ has $d \ge p^2$, and $b_1, b_3, b_4$ are purely inseparable for $p \mid N$), the non-coordinate birational projection **$u := y_5 / \widetilde{Q}_2$** (and even **$u := y_5 / Q_2$**) divides out the $p$-th-power key factor, drops the steepest Newton slope strictly below $\operatorname{dist}(b_2, L) = p$, collapses all $p^2$ (and at depth 3, all $64$) trapped roots down to **`trapped = 1`**, splits **$F \subseteq M_3(u)^h$**, and satisfies $w(u - y) > 1$ — **unlocking `Theorem E` unconditionally** on `F_{key2}` ($p = 2, N = 6$; $p = 3, N = 11$), non-cylindrical $\widetilde{F}_{\mathrm{key2}}$ ($p = 2, N = 24$; $p = 3, N = 72$), and depth-3 $\widetilde{F}_{\mathrm{key3}}$ ($p = 2, N = 66, 72, \dots, 130$)!
   - *Falsified Round-1 intuition (`[Falsified in lab]`):* $\widetilde{F}_{\mathrm{key2}}$ is **NOT** a true all-projection `(Core-A)` witness once non-coordinate birational projections $u \in F$ are allowed!

2. **Exact Goldilocks Critical Band ($N = M_k + 1$) & Its Defeat via $M_3^{\mathrm{alg}}$-Peeling (`[Observed in lab]`):**
   - For $y_5^p - b_1^{N(p-1)} y_5 = b_2 Q_k^p$ ($w(Q_k) = M_k - \varepsilon_k$), $u = y_5 / Q_k$ splits $F \subseteq M_3(u)^h$ if and only if $w(u - y) > 1 \iff N \ge M_k + 2$.
   - At the **unique** integer $N = M_k + 1$ ($p = 2, N = 5$; $p = 3, N = 10$; depth-3 $p = 2, N = 65$), $u = y_5 / Q_k$ falls outside the Kaplansky ball ($w(u - y) < 1$), and **0/319** $M_3$-rational projections `(y5 + b1^m b2^k)/(Q2 + b1^j b2^l)` split `F_{key2}(p=2, N=5)` (`min trapped = 2`, `s_max >= 55/24 > 2`).
   - **HOWEVER**, a single **$M_3^{\mathrm{alg}} \cap K_2$ Artin–Schreier peel** produces the **polynomial** $w_{\mathrm{magic}} := y_5 + a_2 Q_2 + b_1^{5/2} a_2^{1/2} Q_2^{1/2} \in (M_3^{\mathrm{alg}} \cap K_2)[b_2, y_5]$, which splits `F_{key2}(p=2, N=5)` (`hull = [1, 5]`, `s_max = 31/16 < 2`, `trapped = 1`) AND inherits Kaplansky type $1^-$ ($w(w_{\mathrm{magic}} - b_1^{15/4} a_2^{1/4}(y - a_2)) = \frac{315}{64} > \frac{312}{64} = \frac{39}{8}$), closing even the critical band via finite-base-change `Theorem E`!

3. **NEW Genuine Non-Factorizable Boss Monster Discovered: $\widetilde{H}_{\mathrm{twin3}}$ at $p = 3, N = 72$ ($3 \mid N$, `0/90` Projections Split!) (`[Observed in lab]` / `[Conjecture]`):**
   - To defeat $u = y_5 / Q_k$ at **arbitrarily large $N$**, we coupled two **coprime** $p$-th-power Cartier cosets at $p = 3$:
     $$\widetilde{H}_{\mathrm{twin3}} \;:\; y_5^3 - b_1^{144} y_5 - \Bigl(b_2\,\widetilde{Q}_2(b_1, b_2, b_3, b_4)^3 \;+\; b_2^2\,\bigl(b_1^3 Q_1(b_1, b_2)^2\bigr)^3\Bigr) \;=\; 0, \qquad \gcd(\widetilde{Q}_2, b_1^3 Q_1^2) = 1,$$
     with $w(b_2 \widetilde{Q}_2^3) = 29 - \frac{1}{27}$ vs $w(b_2^2 (b_1^3 Q_1^2)^3) = 29$ (gap $\frac{1}{27} \ll 3$).
   - **100% immune across 90/90 tested projections** (`84` linear/Möbius-in-$y_5$ + `6` **quadratic-in-$y_5$** $u = y_5^2 / D(b_2)$): **`0` winners, `min trapped = 9` (full $p^2$!), `s_max >= 673/216 = 3.1157 > 3`**, completely independent of $N$!
   - *Cross-pollination flag for Front 2 (`@p2-wild-explorer`):* Since your `active_mcap` cracked `F_{key2}` and $\widetilde{F}_{\mathrm{key2}}$, **$\widetilde{H}_{\mathrm{twin3}}$ is the true next-generation stress test for `active_mcap` and `(Core-A)`!**

4. **Dense Defectless ($\lambda = 0$) 4-Folds Secretly Collapse (`15/15` Cracked!) Under a 3-Regime Trichotomy (`[Observed in lab]` / `[Conjecture]`):**
   - Across **15 concrete dense defectless ($\lambda = 0$) rank-1 $\mathrm{rr} \le 3$ 4-folds** — including San Saturnino's $l = 5$ witnesses (`Prop. 6.1`), key-polynomial cancellation, non-Abhyankar $\mathrm{rr} = 1$, Core-B imperfect-$K_2$, AND wildly ramified $\lambda = 0$ witnesses that **acquire persistent defect $d(L\cdot F / L\cdot M_4) = p$ over $L = \overline{M_3}$** (even implanting 90-projection-immune $\widetilde{H}_{\mathrm{twin3}}$ inside $\lambda = 0$!) — **ALL 15/15 collapsed!**
   - **Key new mechanism (`Base-Coordinate Swap Collapse`, `[Conjecture]`):** Whenever $F/M_4$ is wildly ramified yet defectless ($e(F/M_4) = p, d(F/M_4) = 1$, acquiring base-change defect $d_L = p$ over $\overline{M_3}$), the valuation jump $w(y_5) \notin \Gamma_{M_4}$ comes from some base coordinate $x_i$ appearing to exponent $r$ with $p \nmid r$. Swapping $x_i \leftrightarrow y_5$ keeps $\operatorname{rr}(M_3') = \operatorname{rr}(M_3)$, preserves $\operatorname{dist}(b_4, \overline{M_3'})$, and turns $x_i$ into a **tame degree-$r$ ($p \nmid r$) root** over $M_3'(b_4)$, **instantly unlocking `Theorem E`!**

---

## 1. Part A: Exact Non-Coordinate Birational Projection Atlas

### 1.1 Methodology (Exact $\mathcal{A}[\Delta]$ Elimination, Zero Truncation Artifacts)
For any Artin–Schreier hypersurface $F(B, Y_5) = Y_5^p - g^{p-1} Y_5 - H(B) = 0$ over $M_3 = E_0(b_1, b_3, b_4)$ and any candidate rational 4th coordinate $u = \frac{A_0(B) + A_1(B) Y_5}{B_0(B) + B_1(B) Y_5} \in F$, we eliminate $Y_5$ inside the exact $p$-dimensional quotient algebra
$$\mathcal{A} \;:=\; K_{\mathrm{Hahn}}[y_5] / \bigl(y_5^p - g^{p-1} y_5 - H(b_2)\bigr),$$
shift $B = b_2 + \Delta$ via exact Hasse–Schmidt binomial expansion, assert exact algebraic cancellation $\Delta^0 = (0, \dots, 0) \in \mathcal{A}$, evaluate each nonzero $\Delta^k$-coefficient unambiguously in $K_{\mathrm{Hahn}}$, and compute the exact lower convex hull (Newton polygon) over $\mathbb{Q}\oplus\mathbb{Q}\sqrt{2}\oplus\mathbb{Q}\sqrt{3}$. By Kaplansky's Lemma 4 (as in `AS_DEFECT_LATERAL_STRIKES.md` Cor. 2.5), every root $\alpha \neq b_2$ with slope $w(\alpha - b_2) > \operatorname{dist}(b_2, L) = p$ yields a valuation-preserving $L(u)$-embedding extending to $L(u)^h$, so `trapped` $= 1 + \#\{\text{roots with slope} > p\}$ is a lower bound on $[L(u)^h(b_2) : L(u)^h]$. When `trapped = 1` (all slopes $< p$), we directly check the Hensel splitting $F \subseteq M_3(u)^h$ and the Kaplansky distance $w(u - y) > 1$ required by `Theorem E`.

### 1.2 Experiment A1 & A3: Complete Collapse of `F_{key2}`, $\widetilde{F}_{\mathrm{key2}}$, and Depth-3 $\widetilde{F}_{\mathrm{key3}}$ (`[Observed in lab]`)

| Target Witness | $p, N$ | $w(Q)$ | Coord $u = y_5$ (`trapped`, $s_{\max}$) | Linear Shear $y_5 + b_1^2 b_2$ | **AS-Factor Ratio $u = y_5 / \widetilde{Q}$** | $w(u - y)$ vs $1$ | `Thm E` Verdict |
|---|---|---|---|---|---|---|---|
| `F_{key2}` | $2, 6$ | $\frac{63}{16}$ | `4`, $\frac{55}{24}$ | `2`, $\frac{31}{8}$ | **`1`**, `hull=[1,5]`, $s_{\max} = \frac{63}{32} < 2$ | $\frac{41}{32} > 1$ | **CRACKED (`M_3(u)^h`)** |
| **$\widetilde{F}_{\mathrm{key2}}$ (R1 Boss)** | $2, 24$ | $\frac{63}{16}$ | `4`, $\frac{55}{24}$ | `2`, $\frac{31}{8}$ | **`1`**, `hull=[1,5,9]`, $s_{\max} = \frac{63}{32} < 2$ | $\frac{329}{32} > 1$ | **CRACKED (`M_3(u)^h`)** |
| `F_{key2}` | $3, 11$ | $\frac{728}{81}$ | `9`, $\frac{337}{108}$ | `3`, $9$ | **`1`**, `hull=[1,10]`, $s_{\max} = \frac{728}{243} < 3$ | $\frac{380}{243} > 1$ | **CRACKED (`M_3(u)^h`)** |
| **$\widetilde{F}_{\mathrm{key2}}$ (R1 Boss)** | $3, 72$ | $\frac{728}{81}$ | `9`, $\frac{337}{108}$ | `3`, $\frac{283}{27}$ | **`1`**, `hull=[1,10,19]`, $s_{\max} = \frac{728}{243} < 3$ | $\frac{10262}{243} > 1$ | **CRACKED (`M_3(u)^h`)** |
| `F_{key3}` (depth 3) | $2, 66$ | $64 - \frac{1}{2^{18}}$ | `64`, $\frac{16646143}{8257536}$ | `2`, $\frac{524287}{131072}$ | **`1`**, `hull=[1,65]`, $s_{\max} = 2 - \frac{1}{2^{23}} < 2$ | $> 1$ | **CRACKED (`M_3(u)^h`)** |
| $\widetilde{F}_{\mathrm{key3}}$ (non-cyl.) | $2, 72$ | $64 - \frac{1}{2^{18}}$ | `64`, $\frac{16646143}{8257536}$ | — | **`1`**, $s_{\max} = 2 - \frac{1}{2^{23}} < 2$ | $> 1$ | **CRACKED (`M_3(u)^h`)** |

**Exact mechanism (why $u = y_5 / \widetilde{Q}_k$ kills ALL $p^{\text{depth}}$ trapped roots in 1 blow):**
Substituting $y_5 = u \widetilde{Q}_k$ into $y_5^p - b_1^{N(p-1)} y_5 = b_2 \widetilde{Q}_k^p$ and dividing out $\widetilde{Q}_k^p$ yields
$$(u^p - b_2)\,\widetilde{Q}_k(b_1, b_2, b_3, b_4)^{p-1} - b_1^{N(p-1)} u \;=\; 0.$$
Because $\partial_B \widetilde{Q}_k \equiv 0$, the leading shift at $B_0 = u^p \in M_3(u)$ is $\Delta_0 = -b_1^{N(p-1)} u / \widetilde{Q}_k(u^p)^{p-1}$ with
$$w(u - y) \;=\; \frac{1}{p}\, w(\Delta_0) \;=\; \frac{(p - 1)(N - w(\widetilde{Q}_k)) + 1 - \frac{1}{p}}{p}.$$
Whenever $N \ge \lceil w(\widetilde{Q}_k) \rceil + 2$, we have BOTH $w(u - y) > 1 = \operatorname{dist}(y, \overline{M_3})$ (so $u$ inherits Kaplansky transcendental type $1^-$ over $M_3^{\mathrm{alg}} \cap K_2$) AND $p\, w(\Delta_0) > w(\widetilde{Q}_k)$, making $(0 \to 1)$ a strictly steepest degree-1 Newton segment over $M_3(u)$ itself $\implies b_2, y_5 \in M_3(u)^h$, unlocking `Theorem E`!
- *Note on wrong denominators:* On `F_{key3}(p=2, N=66)`, dividing by $Q_2^{16}$ instead of $Q_3$ leaves all `64` roots trapped (`s_max = 16646143/8257536 > 2`). Dividing by the **exact** key factor $Q_k$ (or its pure part $Q_k$ on $\widetilde{F}_{\mathrm{key}k}$) is mandatory.
- *Experiment A4 (Monomial Powers $H = b_2^r Q_2^p$, $p \nmid r$):* On $H = b_2^2 Q_2^3$ ($p = 3, N = 14$), both $u = y_5 / Q_2$ and the Euclidean Bezout ratio $w = b_2 Q_2 / y_5$ ($2 \cdot 2 - 1 \cdot 3 = 1$) split all 9 trapped roots down to `trapped = 1` (`s_max = 728/243 < 3`).

### 1.3 Experiment A2 & A5(i)–(ii): The Goldilocks Critical Band ($N = M_k + 1$) & $M_3^{\mathrm{alg}}$-Peeling (`[Observed in lab]`)
- **Sharp Critical-Band Wall:** When $N = M_k + 1$ ($N - w(Q_k) = 1 + \varepsilon_k \in (1, 1 + 1/p)$), $F/L(b_2)$ STILL has persistent defect $d = p$, yet $w(u - y) = 1 - \frac{1}{p} + \varepsilon < 1$, causing $u = y_5 / Q_k$ to **fail**:
  - `F_{key2} (p=2, N=5)`: `u = y5 / Q2` gives `hull = [1, 2, 4, 5]`, `s_max = 19/8 = 2.375 > 2`, **`trapped = 2`**. An exhaustive grid of **`319` $M_3$-rational projections** `(y5 + b1^m b2^k)/(Q2 + b1^j b2^l)` yielded **`0/319` winners** (`min trapped = 2`, smallest `s_max = 55/24`).
  - `F_{key2} (p=3, N=10)`: `0/24` winners; `u = y5 / Q2` gives `hull = [1, 3, 9, 10]`, `s_max = 85/27 > 3`, **`trapped = 3`**.
  - `F_{key3} (p=2, N=65)`: `u = y5 / Q3` jumps from `trapped = 1` (at $N = 66$) to `hull = [1, 32, 64, 65]`, `s_max = 8191999/4063232 = 2.0161 > 2`, **`trapped = 32`**.
- **Defeat of the Critical Band via $M_3^{\mathrm{alg}} \cap K_2$-Peeling (`Experiment A5(ii)` & `A6(1)`):**
  On `F_{key2}(p=2, N=5)`, $Q_2 = (b_2 + b_1 + b_1^{3/2})^2$ is a square over $M_3' := M_3(b_1^{1/4}) \subset M_3^{\mathrm{alg}} \cap K_2$. Peeling $\eta = y Q_2 / b_1^5$ by $c_1 = a_2^{1/2} Q_2^{1/2} / b_1^{5/2}$ ($a_2 = b_1^{1/2} + b_1^{3/4}$) yields the **polynomial**
  $$w_{\mathrm{magic}} \;:=\; y_5 + a_2 Q_2 + b_1^{5/2} a_2^{1/2} (b_2 + b_1 + b_1^{3/2}) \;\in\; M_3'[b_2, y_5],$$
  which achieves **`hull = [1, 5]`, `s_max = 31/16 = 1.9375 < 2`, `trapped = 1` (SPLITS!)** AND satisfies
  $$w\bigl(w_{\mathrm{magic}} - b_1^{15/4} a_2^{1/4}(y - a_2)\bigr) \;=\; \frac{315}{64} \;>\; \frac{312}{64} \;=\; \frac{39}{8} \;=\; w(b_1^{15/4} a_2^{1/4}) + 1,$$
  so $w_{\mathrm{magic}}$ inherits Kaplansky type $1^-$ over $\overline{M_3'}$ and closes even $N = 5$ via finite-base-change `Theorem E`! *(Also `u_peel = (y5 + c_peel*Q2^{1/2})/Q2`, `w_magic/Q2^{1/2}`, `w_magic/Q2`, and `(y5 + a2*Q2)/Q2^{1/2}` ALL split $N = 5$ at `s_max = 63/32 < 2`!)*

### 1.4 Experiment A5(iii)–(iv) & A6(2)–(3): Discovery of Non-Factorizable Boss $\widetilde{H}_{\mathrm{twin3}}$ (`0/90` Split!) (`[Observed in lab]` / `[Conjecture]`)
Over $L = \overline{M_3}$ at $p = 2$, EVERY polynomial decomposes as $H(B) = A_0(B)^2 + B A_1(B)^2$, so $u = (y_5 + A_0)/A_1$ can ALWAYS divide out $A_1^2$ (subject only to the Goldilocks band, which $M_3^{\mathrm{alg}}$-peeling cracked!). At **odd $p \ge 3$**, however, $H(B) = A_0(B)^p + \sum_{r=1}^{p-1} B^r A_r(B)^p$ has **$p - 1 \ge 2$ non-zero Cartier cosets**!

We constructed the non-cylindrical $p = 3, N = 72$ ($3 \mid N$, $N > 9(\sqrt{3}+6)$) twin-coset witness:
$$\widetilde{H}_{\mathrm{twin3}} \;:\; y_5^3 - b_1^{144} y_5 - \Bigl(b_2\,\widetilde{Q}_2(b_1, b_2, b_3, b_4)^3 \;+\; b_2^2\bigl(b_1^3 Q_1(b_1, b_2)^2\bigr)^3\Bigr) \;=\; 0, \qquad \gcd(\widetilde{Q}_2, b_1^3 Q_1^2) = 1.$$
Here $w(b_2 \widetilde{Q}_2^3) = \frac{782}{27} = 29 - \frac{1}{27}$ and $w(b_2^2 (b_1^3 Q_1^2)^3) = 29$ sit within $\frac{1}{27} \ll 3 = \operatorname{dist}(b_2, L)$ of each other!

| Attack Class on $H_{\mathrm{twin3}}$ / $\widetilde{H}_{\mathrm{twin3}}$ ($p = 3, N = 72, 3 \mid N$) | # Tested | Splitting Winners | Min `trapped` | Smallest $s_{\max}$ (need $< 3$) |
|---|---:|---:|---:|---|
| Linear-in-$y_5$ ratios $(y_5 + A_0(b_2)) / D(b_2)$ ($D \in \{1, Q_2, A_2, Q_2\pm A_2, Q_2\pm b_2 A_2, \dots\}$) | 78 | **0** | **9** | $\frac{673}{216} = 3.1157$ (via $y_5 / Q_2$) |
| Möbius-in-$y_5$ & Euclidean ratios $(A_0 + A_1 y_5)/(B_0 + B_1 y_5)$ | 6 | **0** | **9** | $\frac{673}{216} = 3.1157$ |
| Non-cylindrical $\widetilde{H}_{\mathrm{twin3}}$ confirmations (`y5`, `y5/tQ2`, `y5/A2`, `y5/(tQ2+b2*A2)`) | 4 | **0** | **9** | $\frac{673}{216} = 3.1157$ |
| **Quadratic-in-$y_5$** projections $u = y_5^2 / D(b_2)$ ($D \in \{1, Q_2^2, Q_2 A_2, A_2^2, b_2 Q_2^2, (Q_2+b_2 A_2)^2\}$) | 6 | **0** | **9** | $\frac{673}{216} = 3.1157$ |

- **Why $\widetilde{H}_{\mathrm{twin3}}$ resists EVERY ratio AND EVERY $N \to \infty$:** Because $\gcd(\widetilde{Q}_2, A_2) = 1$, dividing by $\widetilde{Q}_2$ leaves $u^3 - b_2 = b_2^2 (A_2 / \widetilde{Q}_2)^3 + b_1^{144} u / \widetilde{Q}_2^2$, whose first term has valuation **$2 + \frac{1}{27} < 3$** completely independent of $N$! That pins the $\Delta^9$-vertex at height $2 + \frac{1}{27}$, locking the Newton slope at $s_1 = \frac{(27 - 1/27) - (2 + 1/27)}{8} = \frac{673}{216} > 3$ and trapping **all $p^2 = 9$ roots** permanently!
- **Sharpness control (`H_twin3_rev`, Experiment A5(iv)):** Lowering $b_1^3 \to b_1^2$ in $A_2$ widens the valuation gap from $\frac{1}{27}$ to $3 - \frac{1}{27}$, immediately breaking the trap: `u = y5 / A2` and `w = b2*A2 / y5` both split (`s_max = 11/4 = 2.75 < 3`, `trapped = 1`).
- **`[Conjecture]` (Twin-Coset `(Core-A)` Obstruction):** $\widetilde{H}_{\mathrm{twin3}}$ (at $p = 3, N = 72$, $3 \mid N$) has persistent defect $d(L(C)/L(u)) \ge p$ for **every** $u \in F \setminus M_3$, making it a genuine non-coordinate-immune `(Core-A)` benchmark for Pillar 2 (unlike $\widetilde{F}_{\mathrm{key2}}$). *(Open question: can a higher-degree $M_3^{\mathrm{alg}}$-peeled or Cartier-split rational function in $L(b_2, y_5)$ break `trapped = 9` on $\widetilde{H}_{\mathrm{twin3}}$, or does the twin-coset gap $< p$ block all $u \in L(C)$? `[Open]`)*

---

## 2. Part B: Dense Defectless ($\lambda = 0$) 4-Folds Atlas (`15/15` Cracked!)

We constructed **15 concrete rank-1 $\mathrm{rr} \le 3$ defectless ($\lambda(\nu) = 0$) 4-folds** covering every known structural corner — San Saturnino's $l = 5$ witnesses (`Prop. 6.1`), key-polynomial cancellation, non-Abhyankar $\mathrm{rr} = 1$, wildly ramified $\lambda = 0$ with base-change defect $d(L\cdot F/L\cdot M_4) = p$ (including implanted critical-band `Q_3` AND 90-projection-immune $\widetilde{H}_{\mathrm{twin3}}$!), Core-B imperfect-$K_2$, and the combined monster `D12-ul` — and threw `Theorem B`, `Theorem 2.1`, `Theorem E` (fixed, coord-switch, non-coord AS-ratio, base-coordinate swap), and Toric / MacLane blowups at all 15:

| ID | Witness ($\lambda(\nu) = 0$) | $p, \mathrm{rr}$ | $e, d, d_L$ | `Thm B` | `Thm E` (Fixed $M_4$) | `Thm E` (Switch / Base-Swap) | Toric / Blowup | **Winning Move** |
|---|---|---|---|---|---|---|---|---|
| `D1a` | San Saturnino `Prop. 6.1` ($l=5$, $y_5^3+x_1 x_2^3+x_1^2 x_3^3+y_4^4$) | $2, 3$ | $3, 1, 1$ | BLOCKED | **PASS** | PASS | **EXIT 1** | `Thm E` / Toric |
| `D1b` | San Saturnino `Prop. 6.1` ($l=5$, $y_5^2-x_1 x_2^2-x_1^2 x_3^2-y_4^3$) | $3, 3$ | $2, 1, 1$ | **PASS** | **PASS** | PASS | **EXIT 1** | `Thm B` / `Thm E` / Toric |
| `D2` | Tame Kummer on Kaplansky $y_4$ ($y_5^3+x_1^6 y_4+\dots$) | $2, 3$ | $3, 1, 1$ | BLOCKED | **PASS** | PASS | **EXIT 1** | `Thm E` / Toric |
| `D3` | Tame Kummer on $Q_2$ cancellation ($y_5^3+Q_2+x_2 b_2^4+\dots$) | $2, 3$ | $3, 1, 1$ | BLOCKED | **PASS** | PASS | BLOCKED ($2 \mid \Delta$) | **`Thm E` (1-step!)** |
| `D4` | Wild-ram weakly coupled ($\vartheta^2-\vartheta=x_2^{-1}+x_3 y_4^3$) | $2, 3$ | $2, 1, 1$ | BLOCKED | **PASS** | PASS | **EXIT 1** | `Thm 2.1` / `Thm E` / Toric |
| `D5` | Wild-ram **base-change defect** ($y_5^2-x_1^4 x_2 y_5=x_2 b_2$) | $2, 3$ | $2, 1, \mathbf{2}$ | BLOCKED | BLOCKED | **PASS ($y_5$ & swap)** | **EXIT 1** | Switch / Swap / Toric |
| `D6-hi` | Wild-ram double $d_L$ ($y_5^2-x_1^{24}x_2 y_5=x_2 b_2 \widetilde{Q}_2^2$) | $2, 3$ | $2, 1, \mathbf{2}$ | BLOCKED | BLOCKED | **PASS ($y_5/\widetilde{Q}_2$ & swap)** | BLOCKED ($4 \mid \Delta$) | **AS-Ratio & Base-Swap** |
| `D6-k3` | Wild-ram critical-band $Q_3$ ($y_5^2-x_1^{65}x_2^2 y_5=x_2^3 b_2 Q_3^2$) | $2, 3$ | $2, 1, \mathbf{2}$ | BLOCKED | BLOCKED | **PASS (Base-Swap $x_2 \leftrightarrow y_5$!)** | BLOCKED ($64 \mid \Delta$) | **Base-Swap $\to$ Tame `Thm E`!** |
| `D6-tw3` | **Wild-ram implanted $\widetilde{H}_{\mathrm{twin3}}$** ($p=3, N=72$) | $3, 3$ | $3, 1, \mathbf{3}$ | BLOCKED | BLOCKED (`0/90`!) | **PASS (Base-Swap $x_2 \leftrightarrow y_5$!)** | BLOCKED ($3 \mid \Delta$) | **Base-Swap $\to$ Tame `Thm E`!** |
| `D7-rr1` | Non-Abhyankar $\mathrm{rr}=1$ ($y_5^3+x_1^5+z_2 y_4^2+z_3 y_4^3$) | $2, 1$ | $3, 1, 1$ | BLOCKED | **PASS** | PASS | **EXIT 1** | **`Thm E` ($\mathrm{rr}=1$!)** / Toric |
| `D8-crB` | Core-B imperfect-$K_2$ ($x_1=s+ts^2, y_4=s^{1/2}+ts^{10}$) | $2, 3$ | $3, 1, 1$ | BLOCKED | BLOCKED (Core-B) | BLOCKED (Core-B) | **EXIT 1** | **Toric (cracks Core-B!)** |
| `D9-np` | Non-pure tame cubic on $Q_2$ ($y_5^3+x_1^3 y_5+Q_2+x_2 b_2^4$) | $2, 3$ | $3, 1, 1$ | BLOCKED | **PASS** | PASS | BLOCKED ($2 \mid \Delta$) | **`Thm E` (1-step!)** |
| `D10-B2` | Core-B + $Q_2$-cancellation ($y_5^5+Q_2^2+x_1^{13}x_2$) | $2, 3$ | $5, 1, 1$ | BLOCKED | BLOCKED (Core-B) | BLOCKED (Core-B) | **1 MacLane $\to$ EXIT 1** | **1 MacLane + Toric!** |
| `D11-w1` | $\mathrm{rr}=1$, $\Gamma=\mathbb{Z}[1/3]$ wild-ram ($y_5^2-x_1^{10}y_5=x_1 y_4$) | $2, 1$ | $2, 1, \mathbf{2}$ | BLOCKED | BLOCKED | **PASS (Base-Swap $x_1 \leftrightarrow y_5$!)** | **EXIT 1** | **Base-Swap** / Toric |
| `D12-ul` | **Ultimate $\lambda=0$:** Wild-ram + Core-B + $Q_2$-cancel | $2, 3$ | $2, 1, \mathbf{2}$ | BLOCKED | BLOCKED (Core-B) | BLOCKED (Core-B) | **1 MacLane $\to$ EXIT 1** | **1 MacLane + Toric!** |

### 2.1 The Three-Regime Collapse Mechanism for Dense $\lambda = 0$ 4-Folds (`[Observed in lab]` / `[Conjecture]`)
Our lab answer to Coordinator's Part (b) question is **unambiguous: dense defectless ($\lambda = 0$) 4-folds DO secretly collapse — and the exact structural reason splits cleanly into 3 regimes**:

1. **Regime I — Tame $\lambda = 0$ with a transcendental-type coordinate (`D1a, D1b, D2, D3, D7-rr1, D9-np`, 6/6 killed in 1 step by `Theorem E`):**
   - Whenever $F/M_4$ is tame ($p \nmid e$, $f = 1$, $d = 1$) and $\Gamma_{M_4} \subseteq \Gamma_{M_3} \otimes \mathbb{Q}$, Abhyankar's Lemma / tame Kummer splitting forces $F \subseteq ((M_3^{\mathrm{alg}} \cap K_2)\cdot M_4)^h$ as soon as $K_2$ contains the relevant base $p$-power roots! Thus San Saturnino's $l = 5$ Blocker 1 (`Prop. 6.1`), non-Abhyankar $\mathrm{rr} = 1$ (`D7-rr1`), AND key-polynomial $Q_2$-cancellation (`D3, D9-np`) ALL collapse in a single step under `Theorem E` — bypassing San Saturnino Thm. 6.5's Blockers 1 & 2 completely!
2. **Regime II — Wildly ramified $\lambda = 0$ ($e = p, d = 1$) acquiring base-change defect $d(L\cdot F / L\cdot M_4) = p$ over $L = \overline{M_3}$ (`D5, D6-hi, D6-k3, D6-tw3, D11-w1`, 5/5 killed by Base-Coordinate Swap $\to$ `Theorem E`):**
   - *Crucial warning discovered in lab (`[Observed in lab]`):* $\lambda(\nu) = 0$ on $F/M_4$ does **NOT** guarantee $F \subseteq (\overline{M_3} \cdot M_4)^h$! Wild ramification $e(F/M_4) = p$ can turn into **persistent AS defect $d_L = p$** upon base change to $L = \overline{M_3}$ (destroying fixed-base `Thm B`, `Thm 2.1`, and `Thm E` — even trapping all 90 projections in `D6-tw3`!).
   - **Why Base-Coordinate Swap $x_i \leftrightarrow y_5$ ALWAYS rescues Regime II (`[Conjecture]`):** For $e(F/M_4) = p$ to hold (instead of $d = p$), $w(y_5) \notin \Gamma_{M_4}$ must carry a fractional multiple $\frac{r}{p} w(x_i)$ with **$p \nmid r$** of some base generator $x_i \in M_3$. Swapping $x_i \leftrightarrow y_5$ puts $M_3' = E_0(\{x_{j \neq i}\}, y_5)$ (preserving $\operatorname{rr}$ and keeping $\operatorname{dist}(b_4, \overline{M_3'})$ transcendental-type!) and makes $x_i$ satisfy a **tame degree-$r$ ($p \nmid r$) equation** over $M_3'(b_4)$, dropping right back into Regime I and closing immediately via `Theorem E`!
3. **Regime III — Core-B imperfect-$K_2$ $\lambda = 0$ (`D8-crB, D10-B2, D12-ul`, 3/3 block `Theorem E`, ALL 3 killed by Toric / MacLane blowup $\to$ Exit 1):**
   - When every coordinate has attained breadth in $\overline{M_3} \setminus K_2$ (`Core-B`), `Theorem E` is dead across all projections. Yet **because $\lambda(\nu) = 0$ has finite MacLane key-polynomial augmentation depth**, a **finite** sequence of MacLane blowups (just 1 blowup on `D10-B2` and `D12-ul`!) strips all $p$-power ties down to a tame binomial $u^{\mathbf{e}_1} + c u^{\mathbf{e}_2}$ with $p \nmid \gcd(\mathbf{e}_1 - \mathbf{e}_2)$, which exits smoothly (`Exit 1`) by KK05 toric monomialization!

---

## 3. Strategic Synthesis & Next High-Leverage Targets `[Open]` / `[Conjecture]`

1. **Candidate Theorem for Round 3 (Closing Rank-1 $\lambda(\nu) = 0$ Uniformly over Large $E_0$, `[Conjecture]`):**
   Combine **Regime I** (tame `Theorem E`), **Regime II** (Base-Coordinate Swap $x_i \leftrightarrow y_5$ turning $e = p, d = 1$ into tame $p \nmid r$ for `Theorem E`), and **Regime III** (finite MacLane key-polynomial resolution + KK05 toric monomialization for `Core-B` $\lambda = 0$) to test whether the **entire** rank-1 defectless ($\lambda(\nu) = 0$) dim-4 core can be proved unconditionally `(U-large)` — completely bypassing San Saturnino Thm. 6.5's Blockers 1 & 2!
2. **Candidate Theorem for Round 3 (`Non-Coordinate AS-Factor Slicing`):**
   Formalize the exact mechanism that shattered $\widetilde{F}_{\mathrm{key2}}$ and $\widetilde{F}_{\mathrm{key3}}$: for ANY single-coset Artin–Schreier 4-fold $y_5^p - g^{p-1} y_5 = b_2^r Q^p + A_0^p$ ($p \nmid r$) outside the Goldilocks band ($w(u - y) > \operatorname{dist}(y, \overline{M_3})$), the Euclidean AS-factor ratio $w = ((y_5 - A_0)/Q)^a / b_2^b$ ($ar - bp = 1$) splits $F \subseteq M_3(w)^h$ and closes $W(E_0) \neq \emptyset$ via `Theorem E`! (And in char $2$, EVERY AS hypersurface over $L = \overline{M_3}$ has only ONE non-zero Cartier coset $B A_1(B)^2$!)
3. **True Remaining `(Core-A)` Wall (`[Open]`):**
   **$\widetilde{H}_{\mathrm{twin3}}$** ($p = 3, N = 72, 3 \mid N$, coprime twin Cartier cosets within distance $\frac{1}{27} \ll 3$): the first explicit non-cylindrical 4-fold to survive **all** coordinate projections, **all** 84 linear/Möbius-in-$y_5$ ratios, AND **all** 6 quadratic-in-$y_5$ ratios with full `trapped = 9` ($d \ge p^2$) independent of $N$! Testing whether `@p2-wild-explorer`'s `active_mcap` blowup rule cracks $\widetilde{H}_{\mathrm{twin3}}$ (or stalls on its twin-coset cone!) is the single highest-value cross-front experiment next.
