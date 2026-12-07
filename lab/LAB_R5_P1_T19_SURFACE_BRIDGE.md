# Round 5 Moonshot Lab Report — Front 7 (`@p1-ukp3-ukpn-scaling`)
## Multi-Var $1/(2p)$-Precision `T1` on `W30` & the Minimal Missing Principle for All-$n$ $\mathrm{UKP}_n$

- **Executable Script:** [lab_r5_p1_t19_surface_bridge.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p1_t19_surface_bridge.py) (`/opt/homebrew/bin/python3 -u`, **zero floats**, `EXIT = 0`, exact $\mathbb{F}_p[[t]]/(t^{m+1})$ RREF + exact rank-4 Hahn $\Gamma = \mathbb{Q}\omega_4 \oplus \mathbb{Q}\omega_3 \oplus \mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Z}$ + exact symbolic $\mathbb{F}_2[a_1, a_2, X_1, X_2]$).
- **Epistemic Hygiene (Round 5 Discovery Lab):** Every finding below is strictly labeled `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`.

---

## Executive Synthesis

1. **Part (a) — Multi-Var $1/(2p)$-Precision `T1` on `W30-EllT18-AnisoCube-Boss` (`Exp 1`):**
   - `[Observed in lab]` / `[Conjecture]` On both additive `W30-Add` (anisotropic cube $t^{a_S}((X_1 - c_1)^2 + (X_2 - c_2)^2)^3$ coupled with nonlinear $Z_* = X_1 X_2$ and elliptic $E_* = X_2^2 + X_2 + X_1^3 + X_1$) AND Regime-4B bilinear `W30-Bilin` ($W^3 - t^{v(a_1)} Y W + t Y^3 = S(X_1, X_2)$), ALL FOUR non-additive obstructions simultaneously vanish modulo $t^{m+1}$ on any polydisc $B((X_{1,0}, X_{2,0}), \rho)$ of radius
     $$\rho_{\mathrm{add}} \;=\; \max\!\left(\left\lfloor\frac{m - a_S}{2p}\right\rfloor + 1,\;\left\lfloor\frac{m}{2p}\right\rfloor + 1\right) \qquad (p = 3 \implies \text{exact } \mathbf{1/6}\text{-precision!}).$$
     Across all 6 `W30` benchmarks, **1 call of Global 4-Var `T1` (`(A3)` in $(\delta X_1, \delta X_2, \widetilde{Y}, \widetilde{W})$)** achieves **100% accuracy (`FP = 0, FN = 0`)** for all $\rho \ge \rho_{\mathrm{add}}$ (`Exp 1A`).
   - `[Observed in lab]` On globally unsolvable `W30-AnisoEmpty` ($t^2((X_1-c_1)^2 + (X_2-c_2)^2 + t^3)^3$, $p = 3, m = 18, r_{\mathrm{xy}} = 3$), linearized 4-var `T1` exhibits a **sharp `FP` phase transition**: **`FP(WRONG!)` at `rho = 0, 1`**, snapping cleanly to **`OK(False)` for `rho = 2, 3, 4`** (`Exp 1A-bis`).
   - `[Falsified in lab]` **Half-precision center-finding fails dramatically on `W30`:** On `W30-Add(m=24, aS=8)` ($r_{\mathrm{half}} = 1, r_{\mathrm{full}} = 3$), **`80/81` (`98.8%`)** of half-precision ($m' = 12$) polydiscs are dead ends that fail to lift to $m = 24$ (`Exp 1B`).
   - `[Observed in lab]` **Exact surviving wall (`W30-NonBase`):** In rank-2 $\Gamma = \mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Z}$ with $m = \omega_2, a_S = \frac{1}{3}\omega_2$, the center-lock radius $r_{\mathrm{xy}} = \frac{1}{9}\omega_2 \gg \omega_1 = \delta_{K_1}(c_1, c_2)$, so EVERY $K_1$-centered polydisc of radius $\rho_{\mathrm{add}}$ misses $(c_1, c_2)$ completely. Thus Multi-Var $1/(2p)$-Precision `T1` closes **100% of base-centered `W30`** ($\delta_{K_1}(c_1, c_2) \ge \rho_{\mathrm{add}}$), while the exact surviving wall is **non-base shrinking-ball centers** ($\delta_{K_1}(c_1, c_2) < \rho_{\mathrm{add}}$).

2. **Part (b) — The Exact Minimal Missing Principle for All-$n$ $\mathrm{UKP}_n$ (`Exp 2` & `Exp 3`):**
   - `[Observed in lab]` / `[Conjecture]` **EVERY piece of `T17-AllDeg-FracCore` (Round 3's `All-Degree UKP_2` engine) lifts 100% DIMENSION-FREE to $D = 2, 3, \dots$ on Geometry A (polyannulus, $\mathrm{rr} = D$) and Geometry B (macroscopic curve-tubular foliation) with ZERO `(A5)_D`:**
     - `Exp 2A`: $D$-Dim Polyannulus $p^{D+1}$-Channel Orthogonality verified **100%** for $D = 2, 3$ and $p = 2, 3, 5$ (up to $625/625$ pairwise-orthogonal mod-$p\Gamma$ channels and $216$ zero-cancellation monomials at $D = 3, p = 5$!).
     - `Exp 2B`: Exact `Lemmas 2.1(1), 2.2, 2.3` + `PeelStep` Lucas-Peel Cascade verified with **0 stalls and 0 `(A5)_D`** across **6 concrete $D = 2, 3$ degree-$p^e$ witnesses** (`d = 4, 8, 9`, including `S3-d4-p2-poly` and `S3-d9-p3-poly` for **4-variable $\mathrm{UKP}_4$**!), plus `S2-d4-p2-ell` (Geometry B near an elliptic curve $E(X_1, X_2) = 0$) escaping cleanly via Curve-Tubular slicing into proved `T17-AllDeg-UKP2`!
     - `Exp 3A`: Bivariate degree-$4$ ($p = 2, e = 2, s = 4$) **`O1-AllE` Stage II Cartier–Hasse invariants $I_{1, 0}, I_{1, 1}$** are **100% identically invariant** under arbitrary bivariate additive perturbations $L(B_0(X_1, X_2))$ ($\deg B_0 = 5 < 2^{s-e+1} = 8$) along BOTH $X_1$ and $X_2$.
   - `[Observed in lab]` **SHARP ARCHITECTURAL CATCH (`Exp 3B`) — $\mathcal{H}_2^{\mathrm{cof}}$ ALONE does NOT directly close interior $\mathrm{UKP}_3$!**
     On $H(V, w, Z) = Z^3 - t^\alpha Z + t w^3 - t^{17}$ at $m = 16$ ($p = 3$):
     - At the Regime-4 critical floor ($\alpha = 11 \implies M_{\mathrm{crit}} = \lfloor 3 \cdot 11 / 2 \rfloor + 1 = 17 = m + 1$), `UKP_3(mod t^17) = True` AND exact smooth 2-fold $\{H = 0\}$ LIFTS (`mod t^40 = True`, by `Theorem S4`).
     - **Strictly inside Regime 4** ($\alpha = 15 \implies M_{\mathrm{crit}} = 23 > 17 = m + 1$), `UKP_3(mod t^17) = True`, **YET the exact smooth 2-fold $\{H = 0\}$ is 100% EMPTY over $\mathbb{F}_3((t))$ (`mod t^23 = False`)!**
   - **Exact Minimal Missing Principle Verdict (`[Conjecture]` / `[Open]`):**
     - For a fixed dimension $D$, `T19-DimFree-Reduction` + $D$-dim `FracCore` (`Lemmas 2.1–2.3`) + $D$-dim Sloped-Norm `(A2)` + Curve-Tubular Slicing + Multi-Var $1/(2p)$-Precision `T1` + Multi-Var `O1-AllE` reduce all-degree $\mathrm{UKP}_{D+1}$ **WITHOUT `(A5)_D`** to exactly TWO coupled non-base Geometry-C bottlenecks:
       1. **Cofinal Smooth $D$-Fold Transfer $\mathcal{H}_D^{\mathrm{cof}}$** (closing exact smooth $D$-fold exits from `FracCore`/`O1-AllE` AND critical-floor $d = p$ surfaces where $m + 1 = M_{\mathrm{crit}}$); AND
       2. **Non-Base Below-$1/(2p)$-Precision Ball Transfer at Interior Precision $m + 1 < M_{\mathrm{crit}}$** (where $v(H) > m$ does NOT lift to $H = 0$, hence does NOT directly reduce to $\mathcal{H}_D^{\mathrm{cof}}$ — it embeds via `Theorem S1` into $\mathcal{H}_{D+1}^{\mathrm{cof}}$, one dimension higher!).
     - **Crucial Global Collapse Corollary:** If one proves **All-Dimension Cofinal Smooth $D$-Fold Transfer $\{\mathcal{H}_D^{\mathrm{cof}}\}_{D \ge 1}$** directly (e.g., via `(R4)` + `Theorem S2`!), then **`Theorem S1` (Guard Elimination) + `Theorem S2` IMMEDIATELY IMPLY ALL-$n$ $\mathrm{UKP}_n$ IN ONE LINE** ($v(P(\mathbf{X})) > m \iff \exists T : T^\ell = 1 + t(P/\pi_{m+1})^\ell$ is a smooth $n$-fold $\implies \mathcal{H}_n^{\mathrm{cof}}$ closes $\mathrm{UKP}_n$ without even requiring an interior $m+1 < M_{\mathrm{crit}}$ reduction!). Conversely, if one seeks **$\mathrm{UKP}_3$ from ONLY $\mathcal{H}_2^{\mathrm{cof}}$** (staying at $\dim = 2$ without $\mathcal{H}_3^{\mathrm{cof}}$), closing the interior $m + 1 < M_{\mathrm{crit}}$ non-base ball wall (`W30-NonBase`) is the exact minimal missing lemma.

---

## §1. Experiment 1 (Part a): Multi-Var $1/(2p)$-Precision `T1` on `W30-EllT18-AnisoCube-Boss`

### 1.1 Setup & Exact $1/(2p)$-Precision Linearization Threshold

We test two `W30` surface bosses at $p = 3$ ([lines 262–355](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p1_t19_surface_bridge.py#L262-L355)):
- **`W30-Add` (`B04`):** $W^3 - t^{v(a_0)} W + t Y^3 = S_{\mathrm{add}}(X_1, X_2) \pmod{t^{m+1}}$, where
  $$S_{\mathrm{add}}(X_1, X_2) = t^{a_S}\big((X_1 - c_1)^2 + (X_2 - c_2)^2\big)^3 + (Z_*^3 - t^{v(a_0)} Z_* + t E_*^3),$$
  with nonlinear $Z_* = X_1 X_2$ and elliptic $E_* = X_2^2 + X_2 + X_1^3 + X_1$.
- **`W30-Bilin` (Regime 4B):** $W^3 - t^{v(a_1)} Y W + t Y^3 = S_{\mathrm{bilin}}(X_1, X_2) \pmod{t^{m+1}}$ with $v(a_1) = \lfloor 2m/3 \rfloor$, $Q_{\mathrm{aniso}} = t^{a_S}((X_1 - c_1)^2 + (X_2 - c_2)^2)^3$, and planted bilinear solution $(t X_1 X_2,\, t(X_2^2 + X_1))$.

On any polydisc $B((X_{1,0}, X_{2,0}), \rho)$ ($X_i = X_{i,0} + \delta X_i$, $v(\delta X_i) \ge \rho$), expand all non-additive cross-terms:
- $Q_{\mathrm{aniso}}$ contributes $t^{a_S}(\delta X_1^6 + \delta X_2^6)$ of valuation $\ge a_S + 6\rho$, plus additive jet $2 t^{a_S}((X_{1,0}-c_1)^3 \delta X_1^3 + (X_{2,0}-c_2)^3 \delta X_2^3)$;
- $t E_*^3$ contributes $t \delta X_2^6$ of valuation $\ge 1 + 6\rho$;
- $Z_*^3 - t^{v(a_0)} Z_*$ contributes $\delta X_1^3 \delta X_2^3 - t^{v(a_0)} \delta X_1 \delta X_2$ of valuation $\ge \min(6\rho, v(a_0) + 2\rho)$;
- Regime-4B $t^{v(a_1)} \widetilde{Y}\widetilde{W}$ vanishes identically modulo $t^{m+1}$ by `Theorem L-4B` (`TWO_VAR_LOGM_JUMP_ANALYSIS.md`).

Therefore ALL non-additive terms vanish modulo $t^{m+1}$ simultaneously as soon as
$$\rho \;\ge\; \rho_{\mathrm{add}} \;=\; \max\!\left(\left\lfloor\frac{m - a_S}{6}\right\rfloor + 1,\;\left\lfloor\frac{m}{6}\right\rfloor + 1\right).$$
Once $\rho \ge \rho_{\mathrm{add}}$, the entire 4-variable problem $(X_1, X_2, Y, W) \in B((X_{1,0}, X_{2,0}), \rho) \times \mathcal{O}^2$ collapses to **1 exact call of Global 4-Var `T1` (`(A3)` in $(\delta X_1, \delta X_2, \widetilde{Y}, \widetilde{W})$)**.

### 1.2 Verified Scoreboard (`Exp 1A`, `1A-bis`, `1B`) `[Observed in lab]` / `[Falsified in lab]`

| Benchmark | Parameters | $r_{\mathrm{xy}}$ | $\rho_{\mathrm{add}}$ | Result across $\rho$ | Finding |
|---|---|---:|---:|---|---|
| `W30-Add(m=18,aS=14)` | $v(a_0)=13$ | 1 | 4 | `rho=0..5`: **100%** (`FP=0, FN=0`) | `[Observed in lab]` Exact 4-var `T1` collapse |
| `W30-Add(m=18,aS=2)` | $v(a_0)=13$ | 3 | 4 | `rho=0..5`: **100%** (`FP=0, FN=0`) | `[Observed in lab]` Exact 4-var `T1` collapse |
| `W30-Add(m=24,aS=20)` | $v(a_0)=17$ | 1 | 5 | `rho=0..6`: **100%** (`FP=0, FN=0`) | `[Observed in lab]` Exact 4-var `T1` collapse |
| `W30-Add(m=24,aS=2)` | $v(a_0)=17$ | 4 | 5 | `rho=0..6`: **100%** (`FP=0, FN=0`) | `[Observed in lab]` Exact 4-var `T1` collapse |
| `W30-Bilin(m=18,aS=8)` | $v(a_1)=12$ | 2 | 4 | `rho=0..5`: **100%** (`FP=0, FN=0`) | `[Observed in lab]` `L-4B` + 4-var `T1` compose cleanly |
| `W30-Bilin(m=24,aS=8)` | $v(a_1)=16$ | 3 | 5 | `rho=0..6`: **100%** (`FP=0, FN=0`) | `[Observed in lab]` `L-4B` + 4-var `T1` compose cleanly |
| `W30-AnisoEmpty` (`1A-bis`) | $m=18, a_S=2$, $+t^3$ lock | 3 | 4 | `rho=0,1`: **`FP(WRONG!)`**; `rho=2,3,4`: **`OK(False)`** | `[Observed in lab]` Sharp `FP` phase transition below $r_{\mathrm{xy}}$! |
| `W30-Add(m=24,aS=8)` (`1B`) | Half-prec $m'=12$ | $r_{\mathrm{half}}=1 \to r_{\mathrm{full}}=3$ | 5 | Only **`1/81`** lifts (**`80/81 = 98.8%` dead ends**) | `[Falsified in lab]` Half-precision center-finding fails |
| `W30-NonBase` (`1B`) | Rank-2 $\Gamma = \mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Z}$ | $r_{\mathrm{xy}} = \frac{1}{9}\omega_2$ | $\frac{1}{6}\omega_2$ | $\delta_{K_1}(c_1,c_2) = \omega_1 < \frac{1}{9}\omega_2$ | `[Observed in lab]` Every $K_1$-ball of radius $\rho_{\mathrm{add}}$ misses $(c_1,c_2)$ |

**Mechanism of `1A-bis` (`W30-AnisoEmpty`):** Adding $+t^3$ inside the cube yields $t^2((X_1-c_1)^2 + (X_2-c_2)^2 + t^3)^3$; because odd $v(t^3) = 3$ cannot cancel even $v(d_1^2 + d_2^2)$, the inner valuation is always $\le 3$, forcing an uncancelled coset-$2 \pmod 3$ term of valuation $\le 2 + 9 = 11 \le 18$ (**100% globally unsolvable**). At $X_{1,0} = c_1 + t, X_{2,0} = c_2$, dropping $t^2 (\delta X_1)^6$ when $\rho \le 1$ allows the linearized jet $2 t^2 d_1^3 (\delta X_1)^3$ (at $\delta X_1 = t^2$? Wait: at $v(\delta X_1) = 1$, $2 + 3 + 3 = 8$, and at $\delta X_1 = t^2$, $2 + 3 + 6 = 11$!) to falsely cancel $t^{11}$ (`FP`), whereas for $\rho \ge 2$ the linearized jet cannot match both $t^8$ and $t^{11}$ cleanly (`OK(False)`).

---

## §2. Experiment 2 (Part b): Dimension-Free $D = 2, 3$ Degree-$p^e$ Lucas-Peel Cascade + $D$-Dim Sloped-Norm `(A2)` (Zero `(A5)_D`!)

### 2.1 $D$-Dim Polyannulus $p^{D+1}$-Channel Orthogonality (`Exp 2A`) `[Observed in lab]` / `[Conjecture]`

On a smooth $D$-fold $Z/K_1$ at a **Geometry A (polyannulus, $\mathrm{rr}(Z) = D$)** point with $D$ $\mathbb{Q}$-independent non-base valuations $\gamma_1, \dots, \gamma_D$ modulo $\Gamma_{K_1}$, the $p^{D+1}$ cosets $(r\cdot 1 + \sum_{i=1}^D s_i \gamma_i) \pmod{p\Gamma}$ ($0 \le r, s_i < p$) are **pairwise distinct**, and monomials $c_{\mathbf{e}} x_1^{e_1} \cdots x_D^{e_D}$ ($c_{\mathbf{e}} \in K_1$, $0 \le e_i \le p$) exhibit **zero cross-monomial valuation cancellation** ([lines 493–525](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p1_t19_surface_bridge.py#L493-L525)):

| Dimension $D$ | Prime $p$ | Orthogonal Channels Mod $p\Gamma$ | Zero-Cancellation Monomials | `(A5)_D` Needed? |
|---:|---:|---:|---:|:---:|
| 2 (`UKP_3`) | 2 | `8 / 8` | `9` | **NO** |
| 2 (`UKP_3`) | 3 | `27 / 27` | `16` | **NO** |
| 2 (`UKP_3`) | 5 | `125 / 125` | `36` | **NO** |
| **3 (`UKP_4`)** | 2 | **`16 / 16`** | `27` | **NO** |
| **3 (`UKP_4`)** | 3 | **`81 / 81`** | `64` | **NO** |
| **3 (`UKP_4`)** | 5 | **`625 / 625`** | `216` | **NO** |

Hence the **Sloped-Norm `(A2)` PeelStep** of `T17-AllDeg-FracCore` generalizes **verbatim and dimension-free** from $p^2$ channels on curves ($D = 1$) to **$p^{D+1}$ orthogonal channels on $D$-dimensional polyannuli ($D \ge 2$)** using ONLY $K_1$-valued `(A2)`!

### 2.2 Exact `Lemmas 2.1–2.3` + `PeelStep` Cascade on $D = 2, 3$ Degree-$p^e$ Witnesses (`Exp 2B`) `[Observed in lab]`

Because `Lemmas 2.1(1), 2.2, 2.3` of `T17-AllDeg-FracCore` (`phase1_ukp2/T17_DEGP2_AND_DEG8_CLOSURE.md`) depend ONLY on Lucas's theorem in $W$ and valuation inequalities in $\Gamma$, they are **100% independent of $\dim Z$**. Tested across 6 concrete $D = 2$ and $D = 3$ witnesses in rank-4 $\Gamma = \mathbb{Q}\omega_4 \oplus \mathbb{Q}\omega_3 \oplus \mathbb{Q}\omega_2 \oplus \mathbb{Q}\omega_1 \oplus \mathbb{Z}$ ([lines 531–657](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p1_t19_surface_bridge.py#L531-L657)):

| Witness | Dim $D$ | $p$ | $d = p^e$ | Geometry | Lucas Order Len | Active Drops | Degree Drop | Stalls / `(A5)_D` |
|---|---:|---:|---:|---|---:|---:|:---:|:---:|
| `S2-d4-p2-poly` | 2 | 2 | 4 | A (2D polyannulus) | 1 | 1 | $4 \to 1$ | **0 / 0** |
| `S2-d9-p3-boss` | 2 | 3 | 9 | A (2D polyannulus, 4-term boss) | 6 | 6 | $9 \to 1$ | **0 / 0** |
| `S2-d8-p2-octic` | 2 | 2 | 8 | A (2D polyannulus, $e=3$) | 4 | 4 | $8 \to 1$ | **0 / 0** |
| `S3-d4-p2-poly` | **3 (`UKP_4`)** | 2 | 4 | A (3D polyannulus) | 1 | 1 | $4 \to 1$ | **0 / 0** |
| `S3-d9-p3-poly` | **3 (`UKP_4`)** | 3 | 9 | A (3D polyannulus) | 6 | 5 | $9 \to 1$ | **0 / 0** |
| `S2-d4-p2-ell` | 2 | 2 | 4 | B (near elliptic $E(X_1,X_2)=0$) | — | — | Curve-Tubular slice $v(u_1)=6$ kills $t E^8$ ($49>40$) | **0 / 0** (hits proved `T17-AllDeg-UKP2`!) |

**Takeaway (`[Conjecture]`):** On Geometry A ($\mathrm{rr} = D$) and Geometry B (macroscopic curve-tubular foliation), the ENTIRE degree-$p^e$ ($e \ge 2$) non-pure fractional core reduces dimension-free to $d = p$ (or proved lower-dim $\mathrm{UKP}_D$) with **zero higher-dimensional `(A5)_D`**!

---

## §3. Experiment 3 (Part b): 2-Var `O1-AllE` Invariants & the Sharp $\mathcal{H}_2^{\mathrm{cof}}$ vs $\mathrm{UKP}_3$ Architectural Catch

### 3.1 Exact Symbolic 2-Var `O1-AllE` Invariants (`Exp 3A`) `[Observed in lab]`

For $L(W) = W^4 + a_2 W^2 + a_1 W$ ($p = 2, e = 2, s = 4$) over $\mathbb{F}_2[a_1, a_2, X_1, X_2]$, the Stage-II Cartier–Hasse invariants
$$I_{1,\iota}^{(X_r)}(b) \;=\; \sum_{k=0}^{s} W_k^{(\iota)}\,\big(D_{X_r}^{(2^k)} b\big)^{2^{s-k}} \qquad (\iota \in \{0, 1\},\; r \in \{1, 2\})$$
with $W_{m+2} = a_1^{2^{s-m}} W_m + a_2^{2^{s-m-1}} W_{m+1}$ were evaluated symbolically on $L(B_0(X_1, X_2))$ for a dense degree-$5$ bivariate polynomial $B_0(X_1, X_2)$ ($5 < 2^{s-e+1} = 8$) ([lines 716–757](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p1_t19_surface_bridge.py#L716-L757)):
- **`[PASS]`:** Both $I_{1, 0}$ and $I_{1, 1}$ vanish **100% identically** along **BOTH $X_1$ and $X_2$**!
- **Note on degree cutoff:** During lab testing, $s = 3$ failed on $\deg B_0 = 5$ because $2^{s-e+1} = 4 \le 5$; raising to $s = 4$ ($2^{4-2+1} = 8 > 5$) restored 100% exact vanishing — confirming the exact $D$-variable degree bound $\deg_{X_r} B_0 < p^{s - e + 1}$.

### 3.2 Sharp Architectural Catch: $\mathcal{H}_2^{\mathrm{cof}}$ vs $\mathrm{UKP}_3$ (`Exp 3B`) `[Observed in lab]`

Consider the Artin–Schreier surface congruence at $p = 3, m = 16$ ([lines 759–776](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r5_p1_t19_surface_bridge.py#L759-L776)):
$$H(V, w, Z) \;=\; Z^3 - t^\alpha Z + t w^3 - t^{17} \;\equiv\; 0 \pmod{t^{17}}.$$

| Case | $\alpha = v(a_0)$ | $M_{\mathrm{crit}} = \lfloor \frac{3\alpha}{2} \rfloor + 1$ | `UKP_3` ($\bmod\, t^{17}$) | Exact Smooth 2-Fold $\{H = 0\}$ over $\mathbb{F}_3((t))$ |
|---|---:|---:|:---:|:---:|
| **Case 1 (Critical Floor)** | `11` | `17 == m + 1` | **`True`** | **`True` (lifts $\bmod\, t^{40}$ via `Theorem S4`!)** |
| **Case 2 (Interior Regime 4)** | `15` | `23 > 17 = m + 1` | **`True`** ($Z=w=0$) | **`False` (100% EMPTY already $\bmod\, t^{23}$!)** |

**Why this catch matters critically for Pillar 1 scaling:**
- At the critical floor ($m + 1 = M_{\mathrm{crit}}$), every approximate solution lifts to an exact point on the smooth 2-fold $\{H = 0\}$, so **$\mathcal{H}_2^{\mathrm{cof}}$ closes critical-floor $\mathrm{UKP}_3$ directly**.
- Strictly inside Regime 4 ($m + 1 < M_{\mathrm{crit}}$), `UKP_3` can be **solvable** while $\{H = 0\}$ is **empty**! Therefore $\mathcal{H}_2^{\mathrm{cof}}$ **alone** does NOT directly transfer interior $\mathrm{UKP}_3$ — `Theorem S1` (Guard Elimination) turns $v(H(V, w, Z)) > m$ into the **3-fold** $\{T^\ell = 1 + t (H/\pi_{m+1})^\ell\}$, which requires **$\mathcal{H}_3^{\mathrm{cof}}$** (dimension $D + 1$), NOT $\mathcal{H}_2^{\mathrm{cof}}$!

---

## §4. Exact Minimal Missing Principle Map for All-$n$ $\mathrm{UKP}_n$

Combining Round 1–3 `[Proved]` theorems with Round 5 `[Observed in lab]` / `[Conjecture]` discoveries gives the sharp minimal decomposition of All-$n$ $\mathrm{UKP}_n$:

| Component of All-$n$ $\mathrm{UKP}_n$ ($D = n - 1 \ge 2$) | Status | Needs `(A5)_D`? | Exact Reduction / Wall |
|---|---|---:|---|
| General degree $d \to$ monic $d = p$ & fractional pure-power $d = p^e$ (`T19-DimFree-Reduction`) | `[Proved]` (R1) | **NO** | Dimension-free finite étale covers + guards |
| Geometry A ($\mathrm{rr} = D$ polyannulus) fractional $d = p^e$ (`Lemmas 2.1–2.3` + $p^{D+1}$-channel `(A2)`) | `[Observed in lab]` (`Exp 2A–2B`) | **NO** | Drops $d = p^e \to d = p$ on $D = 2, 3$ with 0 stalls |
| Geometry B (macroscopic curve-tubular foliation near $E = 0$) | `[Observed in lab]` (`Exp 2B`) | **NO** | Slicing hits proved $\mathrm{UKP}_D$ (`T17-AllDeg-UKP2`) |
| Geometry C, **Base-Centered** ($\delta_{K_1}(\mathbf{c}) \ge \rho_{\mathrm{add}} \approx \frac{m}{2p}$) (`W30-Add`, `W30-Bilin`) | `[Observed in lab]` (`Exp 1A`) | **NO** | Collapses to 1 call of Global $(D+2)$-Var `T1` (`(A3)`) |
| Multi-Var `O1-AllE` Stage II Cartier–Hasse invariants $I_{1,\iota}^{(X_r)}$ | `[Observed in lab]` (`Exp 3A`) | **NO** | 100% invariant along every coordinate $X_r$ |
| **Wall 1:** Smooth $D$-fold exits from `FracCore`/`O1-AllE` + critical-floor $d = p$ ($m + 1 = M_{\mathrm{crit}}$) | **`[Open]`** | **YES ($\mathcal{H}_D^{\mathrm{cof}}$)** | Exact minimal principle #1: **Cofinal Smooth $D$-Fold Transfer $\mathcal{H}_D^{\mathrm{cof}}$** |
| **Wall 2:** Geometry C, **Non-Base Below-$1/(2p)$-Precision** ($\delta_{K_1}(\mathbf{c}) < \rho_{\mathrm{add}}$) at **Interior Precision** ($m + 1 < M_{\mathrm{crit}}$, `W30-NonBase` + `Exp 3B` Case 2) | **`[Open]`** | **YES ($\mathcal{H}_{D+1}^{\mathrm{cof}}$ via `S1`, or new interior reduction)** | Exact minimal principle #2 (bypassed automatically if **ALL-$D$ $\mathcal{H}_D^{\mathrm{cof}}$** holds, since `S1` + `S2` + $\mathcal{H}_n^{\mathrm{cof}} \implies \mathrm{UKP}_n$ in 1 line!) |

### Bottom-Line Strategic Recommendation for Round 6
1. **Unconditional `T19` Proof Target (Zero `(A5)_D`):** Formally prove (and `STRICT_AST8`-verify) **`T19-Polyannulus-FracCore`** ($D$-dim $p^{D+1}$-channel `(A2)` + `Lemmas 2.1–2.3` reducing all Geometry-A $d = p^e$ to $d = p$ in ALL dimensions $D \ge 2$) + **`T18-MultiVar-HalfPrec-T1`** (exact $1/(2p)$-precision collapse of base-centered `W30` into Global $(D+2)$-Var `T1`).
2. **All-$n$ $\mathrm{UKP}_n$ Endgame Target:** Because `Exp 3B` proves that interior $\mathrm{UKP}_{D+1}$ does NOT factor directly through $\mathcal{H}_D^{\mathrm{cof}}$ (only through $\mathcal{H}_{D+1}^{\mathrm{cof}}$ via `Theorem S1`), the cleanest global bridge to **all-$n$ $\mathrm{UKP}_n$** is attacking **All-$D$ Cofinal Smooth $D$-Fold Transfer $\mathcal{H}_D^{\mathrm{cof}}$** directly (connecting with Pillar 2/3's `(R4)` / semistable / Henselian surface fronts), OR discovering an interior-precision reduction that lifts $m + 1 < M_{\mathrm{crit}}$ balls down to $M_{\mathrm{crit}}$ without crossing dimension $D \to D + 1$.
