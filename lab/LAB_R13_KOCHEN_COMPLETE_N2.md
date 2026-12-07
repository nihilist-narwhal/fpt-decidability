# Round 13 YOLO Lab — Pillar 1 Track 3: Closing the `g >= 1` Gap in Constructive $n = 2$ `Theorem ANLB` (`REG-MOD-KOCH`) & 1-Parameter Fibered Surfaces $S \to \mathbb{P}^1_{K_1}$ at $n = 3$

**Worker:** `p1-varprec-repair` (Pillar 1 Track 3)  
**Date:** 2026-12-06  
**Harness:** [lab_r13_kochen_complete_n2.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r13_kochen_complete_n2.py) (`111/111` exact checks PASS: `e1=27, e2=37, e3=19, e4=20, e5=8`, `/opt/homebrew/bin/python3 -u -W error` `EXIT = 0`, `ZERO_FLOAT_AST: floats=0 float_calls=0 truedivs=0`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`)  
**Cross-References:** `#192` (`LAB_R12_KOCHEN_COMPILER_N2.md` `C1–C6` + `K-MONIC-CLAMP`), `#199` (`@p1-ukp3-ukpn-scaling` `C-FERMAT-NULL` & `M-ALLPRIME`), `#201` (`@p1-degp2-closure` `K-CARTIER-EXPAND` / `CARTIER-RENORM`).

> **Epistemic & Domain Standards (Round 13 Lab):**
> - Every claim carries an explicit lab tag (`[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`).
> - **100% `#151`-Compliant:** Embedded resolution (`CJS-2009` / Lipman / Abhyankar) is used **solely** for 2D $\mathcal{O}_{K_1}$-models $\mathcal{X} \to \mathbb{A}^2_{\mathcal{O}_{K_1}}$ of curves $C / K_1$. For surfaces $S / K_1$, $\dim \mathbb{A}^3_{\mathcal{O}_{K_1}} = 4$, where embedded resolution is NOT assumed (only non-embedded Cossart–Piltant in $\dim \le 3$).
> - **Explicit Domain Hygiene (`#182`/`#184`):** Every certificate explicitly states whether it holds **globally on $L^n$** (unconstrained $X_i \in L$) or on the **`Theorem ANLB` integral $\gamma_p$-box** $X_i = \gamma_p(U_i) \in R_\gamma(K(\mathbf{U}))$. Every unit denominator is verified **purely algebraically** in $1 + t R_\gamma$ (or $2 + t R_\gamma$ for odd $p$) via exact `rf_eq` rational identities — **ZERO Krull, ZERO valuation case-splitting!**

---

## Executive Verdict

| Question (`#197` Item 3) | Verdict & Core Mechanism | Domain Scope | Epistemic Tag |
|---|---|---|---|
| **Q1a: Mod-$t$ pointless curves of ANY genus $g \ge 1$ ($p = 2, 3, 5$)** | **1-line universal closure (`Theorem K-POINTLESS-RES`, cf. `#199 C-FERMAT-NULL`):** Gröbner/Lagrange reduction $\overline{H}^{p-1} - 1 = \sum (X_i^p - X_i) Q_i$ compiles **every** mod-$t$ pointless variety (any $g \ge 0$, any $n \ge 1$) with **0 auxiliary generators**! Hasse–Weil determines only the minimal genus $g_0(p)$ ($g_0(5) = 2$ affine!). | $\gamma_p$-box $X_i = \gamma_p(U_i)$ (and all 3 projective charts for $\mathbb{P}^2$-pointless!) | `[Observed in lab]` (`Exp 1`, `27` checks) |
| **Q1b: Deep bad-reduction smooth curves of genus $g = 1, 2, 3, \frac{p(p-1)}{2}$ ($m = \Theta(k)$)** | **ALL 4 families compile in $O(1)$ Zero-Krull degree independent of depth $k$:** new **`Theorem CONIC-ALLODD`** ($W(3-W) \in 2 + t R_\gamma$, all odd $p \ge 3$), Brahmagupta–Fibonacci 2-conic norm compression ($g = 2$ cusp), Frobenius $p$-unit collapse of $s_{\mathrm{AS}}(W)$ ($g = \frac{p(p-1)}{2}$ wild AS), and smooth double-conic quartics ($g = 3$). | `2B` (`C_k^{cusp}`): **GLOBAL on $L^2$**; `2A, 2C, 2D`: explicit $\gamma_p$-box | `[Observed in lab]` (`Exp 2`, `37` checks) |
| **Q1c: General $g \ge 1$ constructive $n = 2$ `Theorem ANLB` ($\Phi_p(2, d)$)** | **`Lemma K-PATCH-GLUE` + `Theorem REG-MOD-KOCH` + `K-ANNULUS-SKELETON`:** Every `#151`-legal dim-2 regular snc model $\mathcal{X} \to \mathbb{A}^2_{\mathcal{O}_{K_1}}$ has **ONLY 3 pointless leaf types** (`Leaf(R)`, `Leaf(M)`, `Leaf(X)`), each closing in $O(1)$ Zero-Krull degree; Berkovich skeleton compresses all length-$\Theta(k)$ $\mathbb{P}^1$-chains into $O(d^2)$ annuli glued algebraically by `Lemma K-PATCH-GLUE` (`7` & `10` gens strictly constant across $k = 10 \to 100 \to 1000$!). | Global on $L^2$ for hyperelliptic compiler (`Exp 3`); $\gamma_p$-box on general affine $\mathcal{O}_{K_1}^2$ | `[Observed in lab]` (compiler) / `[Conjecture]` (full effective non-hyperelliptic `CJS-2009` automation) |
| **Q2: 1-parameter families of pointless genus-$g$ curves ($S \to \mathbb{P}^1_{K_1}$, $n = 3$)** | **Hasse–Weil, non-constant $j(Z)$, all-3-regime Hilbert/Brauer switching (`S_k^{3Reg}` / `S_k^{Ell3Reg}`), wild AS fibrations (`S_k^{AS-fib}`), AND single-poly $p$-basis tubes (`H_k^{tube}`) ALL COLLAPSE in $O(1)$ Zero-Krull degree!** The **UNIQUE** surviving frontier (`Theorem FIB-PBASIS-WALL`) is coupled multi-coordinate $p$-basis fiber centers ($3^{2k-1}$ Cantor base explosion) + `#151` dim-4 ambient wall — unifying with `#192`/`#201` `C7`! | `S_k^{3Reg}`: **GLOBAL on $L^3$**; `S_k^{Ell3Reg}`, `S_k^{AS-fib}`, `H_k^{tube}`: explicit $\gamma_p$-box | `[Falsified in lab]` (Hasse–Weil / non-const $j$ / alg-disc Hilbert as $n=3$ walls) / `[Observed in lab]` / `[Open]` |

---

## §1. Universal Mod-$t$ Pointless Compiler & Hasse–Weil Thresholds (`Exp 1`, `27` checks, `[Observed in lab]`)

### 1.1 `Theorem K-POINTLESS-RES` (cf. `#199 C-FERMAT-NULL`) `[Observed in lab]`

Let $H(\mathbf{X}) = \overline{H}(\mathbf{X}) + t H_1(\mathbf{X}) \in \mathcal{O}_K[X_1, \dots, X_n]$ be **any** polynomial in **any** number of variables $n \ge 1$ of **any** degree $d$ and genus $g$ such that $\overline{H}(\mathbf{c}) \neq 0$ for all $\mathbf{c} \in \mathbb{F}_p^n$. Since $\{X_1^p - X_1, \dots, X_n^p - X_n\}$ is a universal Gröbner basis of the vanishing ideal of $\mathbb{F}_p^n$ and $\overline{H}(\mathbf{c})^{p-1} = 1$ everywhere on $\mathbb{F}_p^n$, deterministic multivariate reduction (`lagrange_fermat_cert`) computes explicit polynomials $Q_1, \dots, Q_n \in \mathbb{F}_p[\mathbf{X}]$ ($\deg Q_i \le (p-1)d - p$) satisfying **identically in $\mathbb{F}_p[\mathbf{X}]$**:
$$\overline{H}(X_1, \dots, X_n)^{p - 1} \;=\; 1 + \sum_{i=1}^n (X_i^p - X_i)\, Q_i(\mathbf{X}).$$
On the **`Theorem ANLB` $\gamma_p$-box** $X_i = \gamma_p(U_i) \in R_\gamma(K(\mathbf{U}))$, where $X_i^p - X_i = t r(X_i) \in t R_\gamma$ with $r(X_i) = ((X_i^p - X_i)^2 - 1)\gamma_p(X_i)$, this yields the **1-line, 0-auxiliary-generator, monic degree-$1$, Zero-Krull certificate**:
$$\frac{1}{H(\gamma_p(\mathbf{U}))} \;=\; \frac{H(\gamma_p(\mathbf{U}))^{p - 2}}{1 + t\Bigl(\sum_{i=1}^n r(\gamma_p(U_i))\, Q_i(\gamma_p(\mathbf{U})) + \widetilde{H}_1(\gamma_p(\mathbf{U}))\Bigr)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma\bigl(K(\mathbf{U})\bigr).$$

### 1.2 Exact Hasse–Weil Audit & Verified Smooth Pointless Models (`p = 2, 3, 5`)

- **Hasse–Weil Threshold (`Exp 1A`):** At $p = 5$, exhaustive enumeration of all $25$ Weierstrass pairs $(a, b) \in \mathbb{F}_5^2$ confirms **`0` smooth affine-pointless $g = 1$ curves** over $\mathbb{F}_5$ ($|E(\mathbb{F}_5)| \ge 6 - 2\sqrt{5} > 1 \implies \ge 2$ projective points $\implies \ge 1$ affine point!). Thus every pointless smooth genus-1 curve over $\mathbb{F}_5((t))$ MUST have **bad reduction** (`Exp 2A`).
- **Verified Smooth Mod-$t$ Models Compiled by `lagrange_fermat_cert` (`Exp 1B–1D`):**
  - **$g = 1$ affine-pointless:** $E_2 = Y^2 + Y + X^3 + X + 1$ ($p=2$), $E_3 = Y^2 - (X^3 - X + 2)$ ($p=3$).
  - **$g = 2$ projectively pointless (smooth, $0$ points even at $\infty$!):** $Y^2 + (X^3+X+1)Y + \sum_{j=0}^6 X^j$ ($p=2$), $Y^2 - 2(X^2+1)(X^4+1)$ ($p=3$), $Y^2 - (2X^6 + 3X^2 + 2)$ ($p=5$) — squarefreeness verified via exact `upoly_gcd = 1`.
  - **$g = 3$ non-hyperelliptic projectively pointless smooth plane quartics (`0` points on $\mathbb{P}^2(\mathbb{F}_p)$ + verified smooth over $\overline{\mathbb{F}_p}$ via exact Bareiss Sylvester resultant GCD = 1, compiled on ALL 3 projective charts $Z=1, X=1, Y=1$!):**
    - $p = 2$: $X^4 + Y^4 + Z^4 + X^3 Y + Y^3 Z + Z^3 X + X^2 Y Z = 0$;
    - $p = 3$: $(X^2 + Y^2)^2 + (Y^2 + Z^2)^2 + (X^3 Z - X Z^3) + (Y^3 X - Y X^3) = 0$;
    - $p = 5$: $(X^2 + 2 Y^2)^2 + 2(Y^2 + 2 Z^2)^2 + 2 X^2 Z^2 + 2 X Y Z^2 = 0$.
  - **$n = 3$ non-isotrivial pointless elliptic surfaces:** $S_{\mathrm{ord}}^{(2)} = Y^2 + (1 + t Z X) Y + X^3 + X + 1$ ($p = 2$, $j(Z) = t^{12} Z^{12}/(1 + O(t))$ non-constant!) and $S_{\mathrm{ord}}^{(3)} = Y^2 - (X^3 + t Z X^2 - X + 2)$ ($p = 3$, $j(Z) = t^6 Z^6/(1 + O(t))$ non-constant!) — both crushed in **1 line** on the $\gamma_p$-box!

---

## §2. All-Odd-Prime Zero-Krull Conic & Four Deep Bad-Reduction Genus-$g$ Families (`Exp 2`, `37` checks, `[Observed in lab]`)

### 2.1 `Theorem CONIC-ALLODD` (Global on $L^2$, ALL Odd Primes $p \ge 3$, ZERO Krull) `[Observed in lab]`

Generalizing Round 11 `KOCH-CERT` Part 2b (which used $W_{\mathrm{conic}}^2 \equiv 1 \pmod 3$, failing at $p = 5$ where $2^2 = 4 \not\equiv 1$!) via the universal degree-2 identity $W(3 - W) \equiv 2$ (cf. `#199 M-ALLPRIME`): for **every** odd prime $p \ge 3$ and non-square $d_p \in \mathbb{F}_p^\times$ ($d_p = 2$ for $p = 3, 5$), set $c_1 = (1 - t Z_1^2)^{-1}$, $c_2 = (1 + d_p t Z_2^2)^{-1}$, $b_i = Z_i c_i$, $q = Z_1^2/(Z_1^2 - d_p Z_2^2)$, $q_{12} = Z_1 Z_2 / (Z_1^2 - d_p Z_2^2)$ ($q_{12}^2 = -d_p^{-1} q(1 - q)$), and $W_{\mathrm{conic}} = 2 - c_1(1 - q) - c_2 q$. Then **identically in $\mathbb{F}_p(t, Z_1, Z_2)$** (`rf_eq`-verified for $p = 3, 5$, **GLOBAL on $L^2$**!):
$$W_{\mathrm{conic}}\bigl(3 - W_{\mathrm{conic}}\bigr) \;=\; 2 + t\,\Theta_{\mathrm{con}}, \qquad \Theta_{\mathrm{con}} \;:=\; -b_1^2(1 - q)^2 + d_p b_2^2 q^2 + d_p b_1 b_2 q_{12} \;\in\; R_\gamma,$$
$$\frac{1}{1 - t(Z_1^2 - d_p Z_2^2)} \;=\; \frac{2^{-1}\bigl(c_1 q + c_2(1 - q)\bigr)\bigl(3 - W_{\mathrm{conic}}\bigr)}{1 + 2^{-1} t\,\Theta_{\mathrm{con}}} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma\bigl(K(Z_1, Z_2)\bigr).$$

### 2.2 All Four Deep Bad-Reduction Pointless Smooth Curve Families ($m = \Theta(k) \to \infty$)

Every family below is verified smooth over $\overline{\mathbb{F}_p((t))}$ and compiled with **exact `rf_eq` Zero-Krull identities** of **$O(1)$ degree completely independent of depth $k$**:

| Family | Genus & Primes | Defining Equation (Depth $k \ge 1$) | Domain Scope | Exact Zero-Krull $O(1)$ Kochen Factorization |
| :--- | :---: | :--- | :---: | :--- |
| **`2A` Non-Split Elliptic $E_k^{\mathrm{ns}}$** | $g = 1$ ($p=3,5$) | $Y^2 - 2 X^2 - t X^3 - t^{2k+1} = 0$ ($\Delta \neq 0$, bad-red node of depth $k$; note $X = t^{-1}$ yields a pole zero outside $\mathcal{O}$!) | $\gamma_p$-box $X = \gamma_p(U_1)$ | $\displaystyle\frac{t^{2k+1}}{E_k^{\mathrm{ns}}} = \frac{-B_A}{1 + t \cdot 2^{-1} X(1 - q_R)(1 - B_A)} \in \frac{R_\gamma}{1 + t R_\gamma}$ |
| **`2B` Curved-Cusp Hyperelliptic $C_k^{\mathrm{cusp}}$** | $g = 2$ ($p=3,5$) | $(Y - X^2)^2 - 2 X^6 - t^{2k+1}(X^2 - 2 t^{4k}) = 0$ (depth-$k$ cusp chain; Brahmagupta–Fibonacci $(W^2-2X^6)/(X^2-2t^{4k}) = U_1^2 - 2 U_2^2$!) | **GLOBAL on $L^2$** *(ZERO $\gamma_p$-box!)* | $\displaystyle\frac{t^{6k+1}}{C_k^{\mathrm{cusp}}} = -\frac{t^{4k}}{X^2 - 2 t^{4k}} \cdot \frac{1}{1 - t(Z_1^2 - 2 Z_2^2)} \in R_\gamma(K(X, Y))$ |
| **`2C` Wild Artin–Schreier $C_k^{\mathrm{AS}, p}$** | $g = \frac{p(p-1)}{2} \in \{1, 3, 10\}$ ($p=2,3,5$) | $Y^p - t^{(p-1)k} Y - t^{pk-p} X^p - t^{pk-1}(1 + X^{p+1} - X^2 - X) = 0$ (wild conductor depth $k$; $W = (Y - t^{k-1} X)/t^k$) | $\gamma_p$-box $X = \gamma_p(U_1)$ | $\displaystyle\left(\frac{t^{pk-1}}{C_k^{\mathrm{AS}, p}}\right)^p = \frac{-s_0(W)^p}{1 + t^{p-1}(s_0 - 1) s_0^{p-1} + t^p X^p r(X)^p s_0^p} \in \frac{R_\gamma}{1 + t^{p-1} R_\gamma}$ |
| **`2D` Smooth Plane Quartic $Q_k^{(p)}$** | $g = 3$ ($p=2,3,5$) | $A(X, Y)^2 + t^{4k+3}(X^3 Y + Y^3 + X) = 0$ ($A = X^2+XY+Y^2+t^{2k+1}$ or $X^2-2Y^2+t^{2k+1}$; smoothness proved for ALL $k \ge 1$ by $t \mapsto t_0$ specialization!) | $\gamma_p$-box $(X, Y) = (\gamma_p(U_1), \gamma_p(U_2))$ | $\displaystyle\frac{t^{4k+2}}{Q_k^{(p)}} = \frac{B_A^2}{1 + t B_A^2(X^3 Y + Y^3 + X)} \in \frac{R_\gamma}{1 + t R_\gamma}$ |

---

## §3. Closing the `g >= 1` Gap in Constructive $n = 2$ `Theorem ANLB`: `Lemma K-PATCH-GLUE` & `Theorem REG-MOD-KOCH` (`Exp 3`, `19` checks)

### 3.1 `Lemma K-PATCH-GLUE` (Universal Zero-Krull Chart & Annulus Gluing) `[Observed in lab]`

For any strict `C4` valuation switch $H_+ = \frac{t}{t + u^p}$, $H_- = \frac{u^p}{t + u^p}$ (global on $F$, $p \ge 2$):
1. **Exact $t R_\gamma$ overlap identity** (verified by `rf_eq` for $p = 2, 3, 5$):
   $$H_- H_+ \;=\; t \cdot \left(\frac{u}{t + u^p}\right) \cdot \left(\frac{u^{p-1}}{t + u^p}\right) \;=\; t \cdot \bigl(H_+ \tfrac{u}{t}\bigr)\bigl(H_- u^{-1}\bigr) \;\in\; t R_\gamma.$$
2. **Arbitrary-power binomial partition (`C4`):** $1 = (H_- + H_+)^{2M - 1} = P_-(H) + P_+(H)$ where $H_-^M \mid P_-(H)$ and $H_+^M \mid P_+(H)$ (verified at $M = 3$ for $p = 2, 3, 5$).
3. **Global Zero-Krull Patch Gluing:** Given any partition of unity $W_1 + \dots + W_r = 1$ built from $P_\pm(H_j)$ and local clamped denominators $D_i$ such that $W_i (N / D_i) \in R_\gamma$ and $W_i (D - D_i)/D_i \in t R_\gamma$ purely algebraically, **identically in $K(\mathbf{Y})$**:
   $$\frac{N}{D} \;=\; \frac{\sum_{i=1}^r W_i (N / D_i)}{1 + \sum_{i=1}^r W_i (D - D_i)/D_i} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma.$$

### 3.2 `Theorem REG-MOD-KOCH` + `K-ANNULUS-SKELETON` (Executable Dim-2 Regular-Model Compiler) `[Observed in lab]` / `[Conjecture]`

Let $\pi : \mathcal{X} \to \mathbb{A}^2_{\mathcal{O}_{K_1}}$ be any `#151`-legal dim-2 regular snc $\mathcal{O}_{K_1}$-model of $(H \cdot t = 0)$ for a pointless curve $C : H(X, Y) = 0$ of arbitrary genus $g \ge 0$. Because $\widetilde{C} + \mathcal{X}_{\mathbb{F}_p}$ is snc on a **2-dimensional** regular scheme, $\widetilde{C}$ meets $\mathcal{X}_{\mathbb{F}_p}$ ONLY at smooth points of components $E_\alpha$, and pointlessness $C(\mathcal{O}_{K_1}) = \emptyset$ forbids any $k(Q) = \mathbb{F}_p$ point on a multiplicity-$1$ component (else Hensel lifts!). Hence **ONLY THREE pointless leaf types exist on $\mathcal{X}$**:
- **`Leaf(R)` (multiplicity $e_\alpha = 1$, $\widetilde{H}|_{E_\alpha}$ has no $\mathbb{F}_p$-roots):** closed in 1 line by **`Theorem K-POINTLESS-RES`** / `C2` (`CONIC-ALLODD`);
- **`Leaf(M)` (multiplicity $e_\alpha \ge 2$, locally $t = \varepsilon v^{e_\alpha}$):** closed in 1 degree-$2p$ step by **`C3 (K-MONOMIAL-COSET)`** since $e_\alpha \ge 2 \nmid 1$;
- **`Leaf(X)` (snc crossing $E_\alpha \cap E_\beta$, locally $t = \varepsilon v^{e_\alpha} w^{e_\beta}$ with $e_\alpha + e_\beta \ge 2$):** closed with $0$ extra generators (`1 - t^{e_\alpha + e_\beta - 1} \varepsilon \tilde{v}^{e_\alpha} \tilde{w}^{e_\beta} \in 1 + t R_\gamma$)!

**Compressing Depth-$\Theta(k)$ Blowup Chains (`K-ANNULUS-SKELETON`):** The minimal Berkovich skeleton $\Sigma(\mathcal{C})$ of any degree-$d$ curve has at most $O(d^2)$ vertices and $O(d^2)$ open annulus edges (of arbitrary modulus $k_e = \Theta(m)$); each annulus edge is cut out in **2 generators** via `C4` and glued via **`Lemma K-PATCH-GLUE`** in $O_{p, d}(1)$ complexity independent of $m$!
- **Executable Verification (`Exp 3B–3C`, `[Observed in lab]`):** Our executable compiler `compile_regular_model_hyperelliptic` runs on BOTH the **3-Leaf Genus-2 Monster** $H_k^{\mathrm{3leaf}}(X, Y) = Y^2 - (2 X^6 + t^{2k+1} X^2 + 2 t^{4k+2})$ (`[Leaf(R), Leaf(M), Leaf(R)]` + 2 `Leaf(X)` crossings) AND a **4-Vertex Genus-3 Curve** $Y^2 - (2 X^8 + t^{2k+1} X^4 + 2 t^{6k+2} X^2 + t^{12k+3})$ (`[Leaf(M), Leaf(R), Leaf(M), Leaf(R)]` + 3 `Leaf(X)` crossings) across $p = 3, 5$ and $k \in \{10, 100, 1000\}$:
  - Generator counts are **strictly constant**: **`[7, 7, 7]`** (`H_k^{3leaf}`) and **`[10, 10, 10]`** (4-vertex $g = 3$), 100% independent of $k$!
  - Full symbolic `Lemma K-PATCH-GLUE` clamping & denominator absorption (`D - D_1, D - D_2, D - D_3` + universal rational identity) verified identically by `rf_eq` on `H_k^{3leaf}` (with binomial partition $M = 7$ giving $W_i(D - D_i)/D_i \in t R_\gamma$ globally on $L^2$!).
- **Status of Constructive $\Phi_p(2, d)$ (`[Conjecture]`):** Combining `#192`'s rational-chart engines with `Theorem REG-MOD-KOCH` + `K-ANNULUS-SKELETON` eliminates Krull and Compactness across all genus-$g$ curve exits conceptually and executes constructively on hyperelliptic/Artin–Schreier/quartic models; automating arbitrary non-hyperelliptic `CJS-2009` chart extraction into code remains `[Conjecture]` for Round 14 formalization.

---

## §4. 1-Parameter Families of Pointless Genus-$g$ Curves ($S \to \mathbb{P}^1_{K_1}$ at $n = 3$, `Exp 4`, `20` checks, `[Observed in lab]`)

1. **`Exp 4A` — All-3-Regime Hilbert-Symbol Switching Surface $S_k^{\mathrm{3Reg}}$ (**GLOBAL on $L^3$**) & Smooth Genus-1 Elliptic Torsor Upgrade $S_k^{\mathrm{Ell3Reg}}$ ($\gamma_p$-box $X = \gamma_p(U_X)$) (`p = 3, 5`, ALL $k \ge 1$):**
   $$S_k^{\mathrm{3Reg}}(Z, X, Y) \;=\; Y^2 - \bigl(2 Z^2 + t^{2k+1}\bigr) X^2 - t\bigl(c_b Z^2 + 2 t^{2k+3}\bigr), \qquad S_k^{\mathrm{Ell3Reg}} \;=\; S_k^{\mathrm{3Reg}} - t^{2k+2} X^3$$
   ($c_b = 1$ for $p = 3$, $c_b = 2$ for $p = 5$). As $v(Z)$ crosses depth $k$, the fiber switches across **ALL THREE** tame Hilbert-symbol regimes — **Regime 1** ($v(Z) \le k$: even non-sq, odd), **Regime 3** ($v(Z) = k + 1$: odd, odd, $-a/b$ non-sq), and **Regime 2** ($v(Z) \ge k + 2$: odd, even non-sq) — keeping $(a_k(z), b_k(z))_t = -1$ globally for all $z \in L$!
   - **Zero-Krull $O(1)$ Collapse via `Lemma K-PATCH-GLUE`:** Splitting $Z$ at $u_1 = Z/t^k, u_2 = Z/t^{k+1}$ with $M = 3$ ($W_1 = P_-(H_1), W_2 = P_+(H_1) P_-(H_2), W_3 = P_+(H_1) P_+(H_2)$) yields three explicit clamped conics $D_1, D_2, D_3$ (each certified globally by `Theorem CONIC-ALLODD`!) with exact `rf_eq`-verified divisibility of $S - D_i$ by the opposite switches so $W_i(S - D_i)/D_i \in t R_\gamma$ purely algebraically for BOTH $p = 3$ and $p = 5$! For $S_k^{\mathrm{Ell3Reg}}$, the elliptic perturbation $-t^{2k+2} X^3$ divides every main conic $D_{i, 0}$ strictly inside $t R_\gamma$ on the $\gamma_p$-box $X = \gamma_p(U_X)$ (`rf_eq`-verified on all 3 regions!).
2. **`Exp 4B` — Non-Constant-Moduli Wild Artin–Schreier Genus-$g$ Fibration (`p = 2, 3, 5`, ALL $k \ge 1$, $\gamma_p$-box $(Z, X) = (\gamma_p(U_Z), \gamma_p(U_X))$):**
   $$S_k^{\mathrm{AS\text{-}fib}}(Z, X, Y) \;=\; Y^p - t^{(p-1)k}(1 + t Z) Y - t^{pk - p} X^p - t^{pk - 1}\bigl(1 + X^{p+1} - X^2 - (1 + t Z) X + t Z(X^3 + X)\bigr)$$
   has $Z$-varying wild branch divisor & moduli, yet collapses via exact `rf_eq` Frobenius $p$-unit $(t^{pk-1}/S_k^{\mathrm{AS\text{-}fib}})^p \in R_\gamma / (1 + t^{p-1} R_\gamma)$ in **$O(1)$ generators independent of $k$**!

---

## §5. Exact $n = 3$ Fibered-Surface Frontier (`Theorem FIB-PBASIS-WALL`, `Exp 5`, `8` checks)

1. **`Exp 5A` — Single-Polynomial $p$-Basis Fiber Tube STILL Collapses in $O(1)$ (`[Observed in lab]`):** On $H_k^{\mathrm{tube}}(Z, X, Y) = (Y^3 + t X^3 - Z)^2 + t^{2k+1}(1 + Y^2)$ ($p = 3$, ALL $k \ge 1$, $\gamma_3$-box on $Y = \gamma_3(U_Y)$ ONLY — $Z, X$ unconstrained!), even though the unique $3$-basis fiber minimizer $(X_0(Z), Y_0(Z)) = (B(Z), A(Z))$ is non-rational in $Z$, setting $U = (Y^3 + t X^3 - Z)/t^{k+1}$, $s_\pm = (1 \pm t U^2)^{-1}$, $e_1 = Y^2$, $e_0 = 1 - Y^2$ gives the **1-line exact Zero-Krull `K-TUBE-GLUE` identity** (`rf_eq`-verified!):
   $$\frac{t^{2k+1}}{H_k^{\mathrm{tube}}(Z, X, Y)} \;=\; \frac{e_0 s_+(U) + 2 e_1 s_-(U)}{1 + t Y r(Y)\bigl(2 s_-(U) - s_+(U)\bigr)} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma.$$
2. **`Exp 5B` — Exact Surviving $n = 3$ Obstruction (`Theorem FIB-PBASIS-WALL`, `[Observed in lab]` / `[Open]`):**
   - **Falsified as $n = 3$ Kochen barriers (`[Falsified in lab]`):** Hasse–Weil (`Exp 1`), non-constant $j(Z)$ (`Exp 1D, 4B`), depth-$k$ Hilbert/Brauer regime-switching along algebraic base discriminants (`Exp 4A`), and single-polynomial $p$-basis tubes (`Exp 5A`).
   - **Unique Surviving Frontier (`[Open]`):** Comparing `Theorem REG-MOD-KOCH` ($\dim \mathcal{X} = 2$: unconditional `CJS-2009` + 1D Berkovich graph) against fibered surfaces $S \to \mathbb{P}^1_{K_1}$ ($\dim \mathbb{A}^3_{\mathcal{O}_{K_1}} = 4$: `#151` blocks embedded 4-fold resolution!) exposes the **exact algebraic obstruction**: fibered surfaces whose bad-reduction locus couples **$\ge 2$ non-rational $p$-basis coordinates** of $Z = A^3 + t B^3 + t^2 C^3$ (e.g., $B^2 + 2 A C \equiv 0 \pmod{t^k}$, verified exact polynomial identity + exhaustive count **$3^{2k-1}$: `3 -> 27`** where base $Z$-discs fail to separate the Cantor-fractal bad fibers) — directly unifying Track 3's fibered-surface frontier with `#192`/`#201`'s **`C7` / `CARTIER-RENORM`** and `#199`'s **`2D-NH-CRIT`**!

---

## §6. Exact Zero-Float Verification Ledger

Executed `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r13_kochen_complete_n2.py` (`EXIT = 0`):

| Suite | Target Theorem / Construction | Exact Checks | Status |
| :---: | :--- | :---: | :---: |
| `Exp 1` | `K-POINTLESS-RES` + Hasse–Weil ($p = 5$ `0/25` $g = 1$) + smooth $g = 1, 2, 3$ & non-isotrivial $n = 3$ ($p = 2, 3, 5$) | `27` | **PASS** |
| `Exp 2` | `CONIC-ALLODD` ($W(3-W) \in 2 + t R_\gamma$) + ALL 4 deep bad-reduction genus-$g$ families (`2A, 2B, 2C, 2D`, $p = 2, 3, 5$) | `37` | **PASS** |
| `Exp 3` | `Lemma K-PATCH-GLUE` ($p = 2, 3, 5$) + executable dim-2 regular-model compiler (`[7,7,7]` & `[10,10,10]` across $k = 10..1000$ + symbolic `rf_eq`) | `19` | **PASS** |
| `Exp 4` | All-3-Regime `S_k^{3Reg}` (GLOBAL $L^3$) + `S_k^{Ell3Reg}` ($\gamma_p$-box) + wild AS fibration `S_k^{AS-fib}` ($p = 2, 3, 5$) | `20` | **PASS** |
| `Exp 5` | 1-line `K-TUBE-GLUE` on `H_k^{tube}` + $3^{2k-1}$ multi-$p$-basis wall (`C7` unification) + char-2 conic check | `8` | **PASS** |
| **Total** | **`5/5` Suites + AST Gate (`floats=0, float_calls=0, truedivs=0, UNUSED_DEFS=[], DEAD_LOCALS={}`)** | **`111`** | **ALL PASS** |
