# Wave-27 Computational Lab Report (`py-lab-w4`)

**Campaign:** Decidability / Undecidability of $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}(\mathbb{F}_p((t)), t)$  
**Wave:** 27 — *"Operation Quartic Finale & Coarse-Residue Temkin"* (`#506`, Carbon `#505`, Audit 27A `#507`)  
**Author:** `py-lab-w4` (Rigorous Computational Falsification & Verification Engineer)  
**Scripts & Exact Logs (100% Zero-Float Exact Arithmetic, `-W error`, External 6-Field AST `0 / 0 / 0 / 0 / 0 / 0`):**
- [`probe_27a_odd_quartic_finale_temkin.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27a_odd_quartic_finale_temkin.py) $\to$ [`probe_27a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27a_output.txt) (`exit 0`, `{'fl': [], 'fn': [], 'div': [], 'augdiv': [], 'fdiv': [], 'augfdiv': []}`)
- [`probe_27b_char2_quadricpair_26c.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27b_char2_quadricpair_26c.py) $\to$ [`probe_27b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27b_output.txt) (`exit 0`, `{'fl': [], 'fn': [], 'div': [], 'augdiv': [], 'fdiv': [], 'augfdiv': []}`)

---

## Executive Summary & Live Audit-27A Compliance (`TRAP 27-1..27-5`)

All 8 exact suites across `Probe 27A` (Pivot C odd-$p$ $d = 4$ quartic Steps 1A–1D, Leap C-Alpha $D = 5$, & Leap C-Beta Coarse-Residue Temkin 2017) and `Probe 27B` (char-$2$ rank-$\{0, 2\}$ $d = 4$ quartics, $d = 4$ intersections of two quadrics in $\mathbb{P}^6$, & Pivot-A `Micro-Corner 26-C` / $e = 1, \psi \not\equiv 1$) passed with `exit 0` under `/opt/homebrew/bin/python3 -u -W error`, external 6-field AST `0/0/0/0/0/0`, and 100% original unrescaled verification, strictly honoring [`auditor_wave27.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave27.md) §27A (`TRAP 27-1..27-5`) and preserving the `Prop. SA.1` separation between **Pivot C** (actual decidability over $T_{\mathrm{base}}$ / $T_{\mathrm{ext}}$ via **Pop 2010** + **Greenberg 1966, Thm. 1**) and **Pivot A** (coarse $(H, w_c)$-extremality):

1. **Odd-$p$ $d = 4$ Quartic Finale Verified End-to-End (`[27A-1..27A-4]`, Steps 1A–1D & Leap C-Alpha):**
   - **Step 1A (`p = 3, 5`):** Confirmed $1 + \mathfrak{m}_{H, w_c} \subset (H^\times)^2$ (`mod s^{12}`) and exact square-class representation counts `1, 2, 3, 4` for $K_0$-anisotropic forms $q_1, q_2, q_3, q_4$ (`q_3` misses only `(1, True) = {t}` for $p = 3$ and `(1, False) = {2t}` for $p = 5$).
   - **Step 1B (`p = 3`, Wave-26 exact survivor `r_6`):** On $r_6 = 2 U_3^2((U_3^2 + U_4^2)^2 + t U_4^4)$ with $Q_2 = t(U_1^2 + U_2^2)$ (missing $\alpha_Q = 2$), 2D surface blowup gives $b_1 = 2, b_2 = 6$ even and traps `6/6` blowup fibers AND non-standard `(s^2, s)` in the missed class $2(K_2^{*\times})^2$ (**Step 1A contradiction!**), while escaping variant $\tilde r_6$ hits $t(1 + 2t)$ at $z_1' = 0$ and lifts to a **literal smooth $\mathbb{F}_3((t))$-point (`mod t^{20}`)**.
   - **Step 1C ($\mathrm{rank}(H_{F_2}) \in \{2, 3\}$, `dim C_0 = 5 - r <= 3` — ZERO 4-fold RoS!):** Weighted $\Pi$-blowups produce $\det H_{\mathbf{y}} = t$ ($\dim C_0 = 2$ for rank $3$) and $\det H_{\mathbf{y}} = 1$ ($\dim C_0 = 3$ for rank $2$, strictly within **Cossart & Piltant 2019, Thm. 1.1**!), lifting literally to smooth $\mathbb{F}_3((t))$-points on ORIGINAL $d = 4$ quartics (`mod t^{20}`).
   - **Step 1D ($\mathrm{rank}(H_{F_2}) = 1$, drop $6 \to 4$) & Leap C-Alpha ($D = 5, m \in \{3, 4\}$):** Verified $\Delta = U_1^2 \Delta_4$ (drop $6 \to 4$), rank-$1$ $\Delta_2 = 2 U_1^2 \implies$ 3-fold $C_0 \implies$ **literal smooth $\mathbb{F}_3((t))$-point (`mod t^{28}`)** on ORIGINAL $d = 4$ quartic; plus $d = 4, D = 5$ quintics ($m = 4$ across $p = 2, 3$ with $\partial_{X_0} F = F_4^5 \neq 0$, and $m = 3$ in char $2$ with $F_4(Q_0) = 0$ lifting `mod t^{20}`).
2. **Leap C-Beta Coarse-Residue Temkin (2017) Swan Collapse (`[27A-5]`, `TRAP 27-2`):**
   - Verified **$f_w = 1$ collapse** on BOTH $p = 2$ ($Z^2 + Z = s^{-1}$, $w_M(U) = 1/2$, `depth-10 err = 2047/1024`) and $p = 3$ ($Z^3 - Z = s^{-1}$, $w_M(U) = 1/3$, `trunc err = 39365/19683`): projective lift $[1 : U]$ reduces mod $\mathfrak{m}_{M, w_M}$ literally to $[1 : 0] \in \widetilde{X}(K_0) = \widetilde{X}^{\mathrm{sm}}(K_0)$ (**Engler & Prestel 2005, Thms. 3.3.3, 3.3.4, 4.1.3 & Cor. 4.1.4** + **Temkin 2017, Thm. 1.2.5** + **EGA IV$_4$, Prop. 17.15.1** + **Stacks Project Tag `0CDW`** + **Pop 2010**)!
   - Verified mixed fine-coarse resonance $Z^2 + Z = t^{-1} s^{-2}$ ($e_w = 1, f_w = 2, k_{w_M}(M) = K_0^{1/2}$ purely inseparable!), separable $f_w = 2$ ($Z^2 + Z = t^{-1} + s$, `mod s^{16}`), AND Audit 27A **`TRAP 27-2B`** non-Galois $2^3 = 8 = 2 + 3 + 3$ splitting where $f_w = 3 \le 8$ yet $3 \nmid 8$!
3. **Char-$2$ Degenerate Rank-$\{0, 2\}$ Quartics (`[27B-1]`) & $d = 4$ Intersections of Two Quadrics (`[27B-2]`, `TRAP 27-3A`):**
   - Verified smooth $\mathbb{F}_2((t))$-lifts (`mod t^{24}`) across char-$2$ symplectic rank $0$ ($F_2 = U_1^2 + t U_2^2$, both $F_3 \equiv 0$ and $F_3 \in (U_1, U_2)$), rank-$0$ $F_2 = U_1^2$ Swan lock (`[t^0]=1`, 6/6 probes) vs. linear escape, and anisotropic symplectic rank $2$ ($U_1^2 + U_1 U_2 + U_2^2 + t V_1^2$, 63/63 nonzero).
   - For $\{Q_1 = Q_2 = 0\} \subset \mathbb{P}^6_{\mathbb{F}_p[t]}$ (7 variables, strictly below the $C_2$ threshold $N > 8$ of **Lang 1952**!), verified **`TRAP 27-3A`**'s **PRIMARY singular-point projection** ($L_2 \equiv 0 \implies$ birational to single quadric $\{R_2 = 0\} \subset \mathbb{P}^5$) with exact minor identity $\Delta_{0, j}(P) = L_1(\mathbf{Z})^3\,\partial_j R_2(\mathbf{Z})$ across ALL $p \in \{2, 3, 5\}$ + cone lift, as well as smooth-point cubic projection $\Delta_{0, j}(P) = L_1(\mathbf{Z})^2\,\partial_j C(\mathbf{Z})$ ($p = 2, 3, 5$)!
4. **Pivot-A Cap Lab — `Micro-Corner 26-C` (incl. `TRAP 27-5A`) & $e = 1, \psi \not\equiv 1$ (`[27B-3]`):**
   - Solved cancelling `26-C` (`mod s^{12}, t^{40}`), **hardened non-cancelling `26-C`** (`c = 1 + t^2` twist kills naive $c = 1$'s $t^4$ AS lock $\to$ exact Cut Type 3 boundary $(\frac{1}{2}, 0)$ `mod s^2, t^{12}`!), **`TRAP 27-5A` pure-$z_1^2$ counterexample** $(1 + t^2 z_2^2 + z_1^2 z_2) z_1^2 z_2^4 = s$ ($\partial_{z_1}\tilde\varepsilon_u \equiv 0$ identically $\to$ Cut-3 boundary $(\frac{1}{2}, 0)$ `mod s^4, t^{16}`!), and Cut Type 4 $e = 1, r = 1$ behind `MU-1b` $\psi(Z) = 1 + Z$ via exact 1-step square-root lift (`mod s^8`)!

---

## §1. Probe `[27A-1..27A-4]` — Odd-$p$ $d = 4$ Quartic Finale (Steps 1A–1D) & Leap C-Alpha ($D = 5$)

Source: [`probe_27a_odd_quartic_finale_temkin.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27a_odd_quartic_finale_temkin.py) §`27A-1..4` (`probe_27a_output.txt`, L1–29).

| Suite | Target ($p$, Geometry, Dimension Check) | Exact Mechanism Verified | Original Unrescaled Verification |
|---|---|---|---|
| **`Step1A`** | $p \in \{3, 5\}$, $K_0$-anisotropic $q_1 \dots q_4$ | $1 + \mathfrak{m}_w \subset (H^\times)^2$; represented counts `1, 2, 3, 4` (`q_3` misses `(1, True)` for $p=3$, `(1, False)` for $p=5$) | `mod s^{12}` & exhaustive mod $t^2$ |
| **`Step1B-(i)`** | $p=3$, Wave-26 survivor $r_6 = 2 U_3^2((U_3^2+U_4^2)^2 + t U_4^4)$, $Q_2 = t(U_1^2+U_2^2)$ | Blowup $U_3 = U_4 z_1$: $b_1=2, b_2=6$ even; `6/6` blowup fibers & non-standard `(s^2, s)` trapped in missed $2(K_2^{*\times})^2$ | **Step 1A Contradiction** |
| **`Step1B-(ii)`** | $p=3$, escaping $\tilde r_6 = 2 U_3^2((U_3-U_4)^2 + t U_4^2)^2 + t U_3^3 U_4^3$ | Blowup $U_3 = U_4(1 + z_1')$ at $z_1'=0$: $\varepsilon_R(0) = t(1+2t) \in t(K_0^\times)^2$ represented by $Z^2 - Q_2$ | `ORIGINAL == 0 mod t^{20}`, $\partial_{U_1} \neq 0$ |
| **`Step1C-r3`** | $p=3$, $\mathrm{rank}(H_{F_2}) = 3$, $\dim C_0 = 2 \le 3$ | $(2,2,2,1,1)$ $\Pi$-blowup, $\det H_{\mathbf{y}} = t \neq 0$, $-\widetilde{G}|_{C_0}(0,0) = 2 \in D_{K_0}(q_3)$ | `ORIGINAL == 0 mod t^{20}`, $\partial_{U_2} F \neq 0$ |
| **`Step1C-r2`** | $p=3$, $\mathrm{rank}(H_{F_2}) = 2$, $\dim C_0 = 3 \le 3$ (**CP 2019** only!) | $(2,2,1,1,1)$ $\Pi$-blowup, $\det H_{\mathbf{y}} = 1 \neq 0$, smooth Hensel lift at $\sigma = t$ | `ORIGINAL == 0 mod t^{20}`, $\partial_{U_2} F \neq 0$ |
| **`Step1D`** | $p=3$, $\mathrm{rank}(H_{F_2}) = 1$ ($\Delta = U_1^2 \Delta_4$, drop $6 \to 4$) | Sole residual $\mathrm{rank}(H_{\Delta_2})=1$ ($\Delta_2 = 2 U_1^2$): 3-fold $C_0$ over $(V_2, V_3, V_4)$ lifts to $F(P) = 0$ | `ORIGINAL == 0 mod t^{28}`, $\partial_{X_0} F \neq 0$ |
| **`C-Alpha-m4`** | $d = 4, D = 5$ quintics ($m = 4, p \in \{2, 3\}$) | $P = [-F_5(\mathbf{W}) : F_4(\mathbf{W})\mathbf{W}]$ gives $F(P) = 0$ and $\partial_{X_0} F(P) = F_4(\mathbf{W})^5 \neq 0$ | Exact $\mathbb{F}_p[t]$ identity |
| **`C-Alpha-m3`** | $d = 4, D = 5$ quintic ($m = 3, p = 2, F_4(Q_0) = 0$) | Smooth $Q_0 \in \{F_3 = 0\}^{\mathrm{sm}}(K_0)$ Hensel-lifts (**EGA IV$_4$, Thm. 18.5.11**) at $X_0 = t^{-1}$ | `ORIGINAL == 0 mod t^{20}`, $v_t(\partial_{Z_2} F) = 2$ |

---

## §2. Probe `[27A-5]` — Leap C-Beta: Coarse-Residue Temkin (2017) Swan Collapse (`TRAP 27-2`)

Source: [`probe_27a_odd_quartic_finale_temkin.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27a_odd_quartic_finale_temkin.py) §`27A-5` (`probe_27a_output.txt`, L31–42).  
Modeling coarse extensions $(M, w_M)/(K_2^*, w)$ (`Engler & Prestel 2005, Thms. 3.3.3, 3.3.4, 4.1.3 & Cor. 4.1.4`) of a Temkin regular $p$-alteration $\pi : \widetilde{X} \to \overline{V}$ (**Temkin 2017, Thm. 1.2.5**):

| Case | Equation & Extension Type | $(e_w, f_w)$ & Residue Field $k_{w_M}(M)$ | Exact Computational Outcome |
|---|---|---:|---|
| **`C-Beta-i`** | $p=2$ unbounded Swan $Z^2 + Z = s^{-1}$ ($w(s) = 1$ odd) | $(2, 1)$, $k_{w_M} = K_0$ | $U = Z^{-1}$ has $w_M(U) = \frac{1}{2}$ (depth-10 err `2047/1024`) $\implies [1:U] \to [1:0] \in \widetilde{X}^{\mathrm{sm}}(K_0)$! |
| **`C-Beta-ii`** | $p=3$ unbounded Swan $Z^3 - Z = s^{-1}$ ($w(s) = 1 \notin 3\Gamma_w$) | $(3, 1)$, $k_{w_M} = K_0$ | $U = Z^{-1}$ has $w_M(U) = \frac{1}{3}$ (trunc err `39365/19683`) $\implies [1:U] \to [1:0] \in \widetilde{X}^{\mathrm{sm}}(K_0)$! |
| **`C-Beta-iii`** | Mixed resonance $Z^2 + Z = t^{-1} s^{-2}$ ($s = t s_1^2$) | $(1, 2)$, $k_{w_M} = K_0^{1/2}$ | $U = t^{1/2} s + O(s^{3/2}) \in H_1 \setminus H$ (**purely inseparable** height $1$; `Prop. 17.15.1` does NOT apply!) |
| **`C-Beta-iv`** | Bounded-pole separable $Z^2 + Z = t^{-1} + s$ | $(1, 2)$, $k_{w_M} = K_0(\wp^{-1}(t^{-1}))$ | Shifts cleanly to $w^2 + w = s$ (`mod s^{16}`); standard degree-$2$ separable residue |
| **`C-Beta-v`** *(TRAP 27-2B)* | Non-Galois $\deg = 2^3 = 8$: $(Z^2+Z+1)(Z^3+Z+1)(Z^3+Z^2+1) + s$ | $f_w = 3 \le 8$, **$3 \nmid 8$!** | All 3 factors verified irreducible over $\mathbb{F}_2$ ($2 + 3 + 3 = 8$), confirming strict bound $f_w \le p^N$! |

---

## §3. Probe `[27B-1..27B-2]` — Char-$2$ Degenerate Quartics (Step 1E) & $d = 4$ Quadric Pairs in $\mathbb{P}^6$ (`TRAP 27-3A`)

Source: [`probe_27b_char2_quadricpair_26c.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27b_char2_quadricpair_26c.py) §`27B-1..2` (`probe_27b_output.txt`, L1–18).

| Suite | Target & Geometric Regime | Exact Mechanism & Identity Verified | Original Verification |
|---|---|---|---|
| **`C2-r0-insep`** | Char-$2$ rank-$0$ $F_2 = U_1^2 + t U_2^2$, $F_3 \equiv 0$ | $(2,2,1,1,1)$ $\Pi$-blowup + $v_2'$-Hensel at $\sigma = t$ | `ORIGINAL == 0 mod t^{24}`, $\partial_{V_2} F = t^4$ |
| **`C2-r0-AS`** | Char-$2$ rank-$0$ $F_2 = U_1^2 + t U_2^2$, $F_3 \in (U_1, U_2)$ | Blowup $y_1^2 + y_1 + t + t^4 y_1^4 = 0$ ($\partial_{y_1} \equiv 1$) | `ORIGINAL == 0 mod t^{24}`, $\partial_{U_1} F = t^2$ |
| **`C2-r0-swan`** | Char-$2$ rank-$0$ $F_2 = U_1^2$ Swan lock vs. linear perturbation | `6/6` probes lock $[t^0] = 1 \notin \wp(\mathbb{F}_2[[t]])$; $+t V_1^3 V_2$ opens $w + w^4 + t = 0$ smooth lift | Locked vs. `ORIGINAL == 0 mod t^{24}` |
| **`C2-r2`** | Char-$2$ rank-$2$ anisotropic $F_2 = U_1^2 + U_1 U_2 + U_2^2 + t V_1^2$ | `63/63` nonzero mod $t^2$; $(2,2,2,1,1)$ $\Pi$-blowup smooth lift | `ORIGINAL == 0 mod t^{24}` |
| **`QP-sing`** *(TRAP 27-3A)* | **PRIMARY singular-point** $\{Q_1 = Q_2 = 0\} \subset \mathbb{P}^6$ ($p = 2, 3, 5$) | $L_1, L_2$ dependent $\implies L_2 \equiv 0$, birational to quadric $\{R_2 = 0\} \subset \mathbb{P}^5$: **ALL `6/6` $\Delta_{0, j}(P) = L_1(\mathbf{Z})^3 \partial_j R_2(\mathbf{Z})$** + cone lift ($L_1 \equiv L_2 \equiv 0$, $p = 2$) | Exact $\mathbb{F}_p[t]$ identity ($p = 2, 3, 5$) |
| **`QP-sm`** | Smooth-point cubic projection $\{Q_1 = Q_2 = 0\} \subset \mathbb{P}^6$ ($p = 2, 3, 5$) | $C = L_1 R_2 - L_2 R_1 = 0$ in $\mathbb{P}^5$: **ALL `6/6` $\Delta_{0, j}(P) = L_1(\mathbf{Z})^2 \partial_j C(\mathbf{Z})$** | Exact $\mathbb{F}_p[t]$ identity ($p = 2, 3, 5$) |

---

## §4. Probe `[27B-3]` — Pivot-A Cap Lab: `Micro-Corner 26-C` (incl. `TRAP 27-5A`) & $e = 1, \psi \not\equiv 1$

Source: [`probe_27b_char2_quadricpair_26c.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_27b_char2_quadricpair_26c.py) §`27B-3` (`probe_27b_output.txt`, L20–29).

| Case | Equation & Residual Corner Type | Exact Solution Mechanism | Original Unrescaled Verification |
|---|---|---|---|
| **`26C-a`** | $(1 + t^2 z_2^2 + t^2 z_1 + t z_1 z_2) z_1^2 z_2^4 = s$ (cancelling `26-C`) | Exact Cut Type 3 boundary $z_2 = t$ ($w_c=0$), $z_1 = t^{-2}(1+t^2)^{-1} s^{1/2}$ ($w_c=\frac{1}{2}$) | `ORIGINAL === s mod s^{12}, t^{40}` |
| **`26C-b`** | $(1 + t^2 z_2^2 + t^2 z_1 + t^2 z_1 z_2) z_1^2 z_2^4 = s$ (**hardened non-cancelling `26-C`**) | Cut Type 3 boundary $z_2 = t^2(1 + v_2)$: twist $c = 1 + t^2$ kills naive $c = 1$'s $t^4$ AS lock ($w^2+w+1=0$) $\to$ 2-stage Hensel (`s^0`, then `s^{1/4}`) | `ORIGINAL === s mod s^2, t^{12}` at $(\frac{1}{2}, 0)$ |
| **`26C-c`** *(TRAP 27-5A)* | $(1 + t^2 z_2^2 + z_1^2 z_2) z_1^2 z_2^4 = s$ ($\partial_{z_1}\tilde\varepsilon_u \equiv 0$ & $\partial_{z_2}\tilde\varepsilon_u|_{z_1=0} \equiv 0$!) | Cut Type 3 boundary $z_2 = t^2$: reduces to $U^2 + t^4(1 + t^3) U + t^5 s^{1/2} = 0$ ($U = t^5 z_1$) $\to$ Hensel lift | `ORIGINAL === s mod s^4, t^{16}` at $(\frac{1}{2}, 0)$ |
| **`e1-psi`** | $(1 + z_1 z_2^2 + t^2 z_1) z_1^2 z_2^4 = s$ (Cut 4, $e=1, r=1$ behind `MU-1b` $\psi = 1 + Z$) | Exact 1-step square-root solution on $s^{1/8}$ grid ($Z = s^{1/2}(1 + s^{1/8})$, zero iteration, zero AS lock!) | `ORIGINAL === s mod s^8` at $(\frac{1}{4}, \frac{1}{8})$ |

---

## §5. Verified Reference Ledger (Strict 1-to-1 Body Correspondence with Audit 27A §27A.2)

| Citation Key | Verified Full Bibliographic Record (`search_web`-Confirmed via Audit 27A §27A.2) |
|---|---|
| **Cossart & Piltant (2019)** | V. Cossart & O. Piltant, *"Resolution of Singularities of Arithmetical Threefolds"*, *J. Algebra* **529** (2019), 268–535 (`arXiv:1412.0868`), Thm. 1.1. |
| **Engler & Prestel (2005)** | A. J. Engler & A. Prestel, *Valued Fields*, Springer Monographs in Mathematics, Springer, 2005, Thm. 3.3.3, Thm. 3.3.4, Thm. 4.1.3, Cor. 4.1.4. |
| **Greenberg (1966)** | M. J. Greenberg, *"Rational points in henselian discrete valuation rings"*, *Publ. Math. IHÉS* **31** (1966), 59–64, Thm. 1. |
| **Grothendieck & Dieudonné (EGA IV$_4$, 1967)** | A. Grothendieck & J. Dieudonné, *Éléments de géométrie algébrique IV (Quatrième partie)*, *Publ. Math. IHÉS* **32** (1967), 5–361, Prop. 17.15.1, Thm. 18.5.11. |
| **Lang (1952)** | S. Lang, *"On quasi algebraic closure"*, *Ann. of Math.* (2) **55** (1952), no. 2, 373–390. |
| **Pop (2010)** | F. Pop, *"Henselian implies large"*, *Ann. of Math.* (2) **172** (2010), no. 3, 2183–2195. |
| **Stacks Project (`0CDW`)** | The Stacks Project Authors, *Stacks Project*, Lemma 33.25.10, Tag `0CDW`. |
| **Temkin (2017)** | M. Temkin, *"Tame distillation and desingularization by $p$-alterations"*, *Ann. of Math.* (2) **186** (2017), no. 1, 97–126 (`arXiv:1508.06255`), Thm. 1.2.5. |
