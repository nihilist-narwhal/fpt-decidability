# Wave-26 Computational Lab Report (`py-lab-w4`)

**Campaign:** Decidability / Undecidability of $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}(\mathbb{F}_p((t)), t)$  
**Wave:** 26 — *"Operation Clean Sweep"* (`#479`, Carbon `#478`, Audit 26A `#480`)  
**Author:** `py-lab-w4` (Rigorous Computational Falsification & Verification Engineer)  
**Scripts & Exact Logs (100% Zero-Float Exact Arithmetic, `-W error`, External 6-Field AST `0 / 0 / 0 / 0 / 0 / 0`):**
- [`probe_26a_perron_tschirnhausen_class1.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26a_perron_tschirnhausen_class1.py) $\to$ [`probe_26a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26a_output.txt) (`exit 0`, `{'fl': [], 'fn': [], 'div': [], 'augdiv': [], 'fdiv': [], 'augfdiv': []}`)
- [`probe_26b_d4_quartics_class2_dn.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26b_d4_quartics_class2_dn.py) $\to$ [`probe_26b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26b_output.txt) (`exit 0`, `{'fl': [], 'fn': [], 'div': [], 'augdiv': [], 'fdiv': [], 'augfdiv': []}`)

---

## Executive Summary & Live Audit-26A Compliance (`TRAP 26-1..26-5`)

All 7 exact suites across `Probe 26A` (Pivot A final §5.2 wild corners + Class-I $n = 3$ `f_couple`) and `Probe 26B` (Pivot C all-$d$ cubics, $d = 4$ quartic double fourfolds, depth-$2$ radical descent, & doubly-nonlinear Class-II $n = 3$ $\Phi$-gluing) passed with `exit 0` under `/opt/homebrew/bin/python3 -u -W error`, 6-field AST `0/0/0/0/0/0`, and 100% original unrescaled verification. Every guardrail from [`auditor_wave26.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave26.md) §26A (`TRAP 26-1..26-5`) is tested live:

1. **Pivot A Clean Sweep Verified (`[26A-1..26A-3]` — Class-I $n = 2$ Extremality of $(H, w_c)$, Azğın, Kuhlmann & Pop 2012 / Anscombe & Kuhlmann 2016):**
   - **Tool A1 (`Zariski 1940` combinatorial monomial blowups):** Exact algebraic rank-$2$ tests in $\mathbb{Q}(\sqrt{2})$ (Cut Type 4) and $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$ (Cut Type 3) confirm finite $|I| = 3 \to 2$ termination (`2` & `5` steps in Cut Type 4 ending with irrational ratio; `6`, `3`, & `4` steps in Cut Type 3 explicitly confirming `TRAP 26-1(1B)` $I_{\mathrm{std}} \to I_{\mathrm{inf}}$ migration, forced $a_{\mathrm{inf}} > 0$, and $b_1/a_1 > b_2/a_2 \implies U_{\mathrm{pos}} = \emptyset$), plus active $z_3$-cancellation elimination.
   - **Tool A2 (Exact Mod-$p^\nu$ Witness Coset Rigidity & 2-Variable $P_{\mathrm{pow}}(\lambda)^2$-Absorption):** Proves all three Wave-25 §5.1 sharpness examples (`(1+t z_1)z_1^2 z_2^4=s`, `1+t z_2^2+t z_2^3+t z_2^4`, tie-face `R(\lambda)`) are **dead in $H^*$ too**; verifies Audit 26A `TRAP 26-2(2A)` (`\nu = 1 < e = 2` forces $(K_0^\times)^2$, *not* $(K_0^\times)^4$, via literal closed-form solution of `(1+t^2 z_1^2)z_1^4 z_2^4 = s` `mod s^{12}`); and solves `(1+t^2 z_1^2 + t z_1 z_2 + t^4 z_2^2) z_1^2 z_2^4 = s` (where BOTH $M_{\max} = 2$ and $M_{\min} = -4$ are even!) via 2-variable simultaneous $P_{\mathrm{pow}}$-absorption (`1+v_2 = (1+W)^3`, `d/dW === 1`) to `ORIGINAL === s mod s^6, t^{36}`!
   - **Tool A3 (Simultaneous Tschirnhausen $W$-Peeling & `TRAP 26-2(2B)` Live Proof):** Confirms Audit 26A's critical catch on `(1+t^2 z_1) z_1^2 z_2^4 = s`: fixing $z_2 = t s^{1/8}$ collapses to Wave-25 `MU-1b` ($W^2 + W + 1 = 0$ at $s^{3/2}$, zero solutions in $H$!), whereas simultaneous rescue $z_1 = t^{-2} s^{1/4},\; z_2 = t s^{1/8}(1 + s^{1/16})^{-1}$ solves `ORIGINAL === s mod s^{12}` literally! Depth-$2$ peeling (`r = 2`), pure $\mathbb{Z}\tilde{\mathbf{m}}$ dichotomy (`(1+t^2 Z+t^4 Z^2)Z^2 = s` dead in $H^*$ at odd $v_t = 3$ vs. `(1+t^2 Z^2+t^4 Z^4)Z^2 = s` literal zero `mod s^8`), and active $z_3$-peel (`mod s^{12}`) all verified literally.
2. **Class-I $n = 3$ `f_couple` Crushed by 1 SNC Base Shift (`[26A-4]`):** Wave-24's $\omega$-tower `f_couple` collapses to a **literal exact zero in $\mathcal{O}_{H, v}^3$ (`mod s^{28}`)** after ONE base shift $V_1 = V + s T$ + ONE $Y$-peel + $V_1$-Hensel; even the AS-threshold variant $s^6 V T + s^{12}$ escapes at $T = 1$ (`mod s^{24}`), while our hardened $s^{14} t V T$ benchmark is provably zero-free on all of $\mathcal{O}_{H, w_c}^3$ (`w_c = 20`, 4/4 probes).
3. **Pivot C All-$d$ Cubics, $d = 4$ Quartic Double Fourfolds, & Depth-$2$ Radical Termination (`[26B-1..26B-2]`):**
   - **Universal Euler Smoothness Identity for All-$d$ Cubics ($p = 2, 3, 5$; $d = 4, 5$):** On $F = X_0 F_2(\mathbf{Z}) + F_3(\mathbf{Z}) = 0$, $P = [-F_3(\mathbf{W}) : F_2(\mathbf{W})\mathbf{W}]$ satisfies $F(P) = 0$ AND $\mathbf{W}\cdot\nabla_{\mathbf{Z}} F(P) = F_2(\mathbf{W})^2 F_3(\mathbf{W}) \neq 0$ in **every** characteristic $p \ge 2$ (verified even when $\nabla F_2 \equiv \mathbf{0}$ in char $2$ AND $\nabla F_3 \equiv \mathbf{0}$ in char $3$!).
   - **$d = 4$ Quartic Double Fourfolds & `TRAP 26-3B(ii)`:** Verified $\mathrm{mult}_{\overline{Q}} = 3$ ($p = 2, 3, 5$; $\partial_{X_0} F(P) = F_3(\mathbf{W})^4 \neq 0$); odd-$p$ ($p = 3$) double fourfold BOTH off-branch (`Delta(1,0,1,1,0) == t^2 -> mod t^{20}`) AND along a smooth branch point `W_0 = (1,0,0,0,0) in B_6^{sm}` (`P_0 = [1:1:0:0:0:0]`, `F == 0`, `dF/dZ_2 = t`, confirming `TRAP 26-3B(ii)`!); char-$2$ double fourfold ($F_3 \equiv 0$ purely inseparable smooth point vs. $F_3 \not\equiv 0$ bounded-pole lift & Swan pole `v_H = (-2, -1) not in wp(H)`).
   - **Depth-$2$ $s = 0$ Iterated Radical Degree-Division Termination (`TRAP 26-4`):** Verified literally on a char-$2$ $d = 4$ hypersurface: $\deg_{\mathbf{X}'}: 4 \to 2 \to 1$ ($\le \lfloor \log_2 4 \rfloor = 2$ steps), $w(M_*): 8 \to 4 \to 0$ (smooth unit minor!), `dim = 4` preserved with $s = 0$ at both steps (`F^{(0)} == H_1^{(1)} == H_{1,0}^{(2)} == H_{1,1}^{(2)} == 0 mod s^{16}`).
4. **Doubly-Nonlinear Coupled Singular Class-II $n = 3$ $\Phi$-Gluing (`[26B-3]`):** All 4 regimes (`DN-1` coupled $Y_1 Y_2$ + DC-AS locked at $w_c(\Phi_2) = 8$, `DN-2` 2D Adjugate-Hensel collapse from $\gamma = 5 > 2 \cdot 2$ to literal zero `mod s^{16}`, `DN-3` off-diagonal surprise where symmetric `(1, 1)` has literal zero `(0, 0, s^2)` while asymmetric `(1, 0)` locks $A_1 + A_2 = W^2 + W + 1$ at $s^4 \implies \max w_c(\Phi_2) = 8$, and `DN-4` $\deg_X = 4$ + $G = Y_1 Y_2 + s^2 + s^3 c_\infty X^2$ attaining $w_c(\Phi_2) = 8$ at `(0, s^2, 1)`) exhibit zero non-extremality witnesses.

---

## §1. Probe `[26A-1..26A-3]` — Pivot A Final Wild-Corner Sweep (Tools A1–A3)

Source: [`probe_26a_perron_tschirnhausen_class1.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26a_perron_tschirnhausen_class1.py) (`probe_26a_output.txt`, L1–42).

### 1.1 Tool A1 — Zariski–Perron Monomial Toric Blowup Reduction (`Zariski 1940`, `TRAP 26-1`)

| Case | Cut Type & Starting Relation / Profile | Steps | Final $|I'|$ | Final $\mathbf{a}'$, $\mathbf{b}'$ & Invariants Verified |
|---|---|---:|---:|---|
| **`Cut4-simple`** | Cut 4 ($\mathbb{Q}(\sqrt{2})$): $\gamma_1 + \gamma_2 = \gamma_3$, $\mathbf{a}=(2,2,2)$ | `2` | `2` | $\mathbf{a}'=[4,4], \mathbf{b}'=[7,5]$, $\gamma_1'/\gamma_2' \notin \mathbb{Q}$ (**STOP!**) |
| **`Cut4-deep`** | Cut 4 ($\mathbb{Q}(\sqrt{2})$): $3\gamma_1 + 3\gamma_2 = 2\gamma_3$, $\mathbf{a}=(2,2,2)$ | `5` | `2` | $\mathbf{a}'=[10,10], \mathbf{b}'=[16,12]$, $\gamma_1'/\gamma_2' \notin \mathbb{Q}$ (**STOP!**) |
| **`Cut4-rat2`** | Cut 4 rational $|I|=2$ ratio $5/3$ | `4` | `1` | $\mathbf{a}'=[16], \mathbf{b}'=[18]$, $\gamma' = 1/16$ |
| **`Cut3-(2std,1inf)`** | Cut 3 ($\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Q}$): $(2\text{ std}, 1\text{ inf})$ | `6` | `2` | **`[MIGRATED I_std->I_inf!]`**, $\mathbf{a}'=[10,10]$, $a_{\mathrm{inf}}=10>0$, $b_1/a_1=\frac{21}{10}>\frac{11}{10}=b_2/a_2 \implies U_{\mathrm{pos}}=\emptyset$ |
| **`Cut3-(1std,2inf)`** | Cut 3 ($\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Q}$): $(1\text{ std}, 2\text{ inf})$ | `3` | `2` | $\mathbf{a}'=[2,10]$, $a_{\mathrm{inf}}=10>0$, $b_1/a_1=2>\frac{7}{10}=b_2/a_2 \implies U_{\mathrm{pos}}=\emptyset$ |
| **`Cut3-r1==r2-mig`** | Cut 3 `TRAP 26-1(1B)`: $r_1=r_2=\frac{1}{4}, d_1=1 \neq d_2=-2$ | `4` | `2` | **`[MIGRATED I_std->I_inf!]`**, $\mathbf{a}'=[4,8]$, $a_{\mathrm{inf}}=8>0$, $b_1/a_1=2>\frac{5}{4}=b_2/a_2 \implies U_{\mathrm{pos}}=\emptyset$ |
| **`Active-z3`** | $(1 + t z_1 + t z_3) z_1^2 z_2^2 = s$ | `1` | `2` | Blowup $z_3 = z_1(1 + z_3')$, $z_3'=0 \implies$ **LITERAL EXACT ZERO** |

### 1.2 Tools A2 & A3 — Mod-$p^\nu$ Coset Rigidity, $P_{\mathrm{pow}}$-Absorption, & Simultaneous $W$-Peeling (`TRAP 26-2`)

| Case | Equation & Test Configuration | Exact Outcome | Original Verification |
|---|---|---|---:|
| **`A2-1a`** | $(1 + t z_1) z_1^2 z_2^4 = s$ ($\mathbf{m}=(1,2), \mathbf{d}^*=(1,0)$) | Mod-$2$ coset forces $t \in K_0^2 \implies$ **DEAD IN $H^*$** | `15/15` probes locked at $w_c = 5/4$ |
| **`A2-1b`** | $(1 + t z_2^2 + t z_2^3 + t z_2^4) z_1^2 z_2^2 = s$ at $\gamma_2^* = d_2\epsilon^*$ | Leading $t(z_2^*)^2$ has odd $v_t \implies$ **DEAD IN $H^*$** | `5/5` twists odd $v_t = 1 + 2k$ |
| **`A2-1c`** | Tie-face $R(\lambda) = t\lambda^2 + t^3\lambda + t^3\lambda^{-2}$ | Tie breaks in $H^*$ to odd-$v_t$ extreme $k = \pm 2 \implies$ **DEAD IN $H^*$** | Both signs $\pm\epsilon^*$ odd $v_t$ |
| **`A2-1d`** *(TRAP 26-2A)* | $(1 + t^2 z_1^2) z_1^4 z_2^4 = s$ ($\nu=1 < e=2, t^2 \notin K_0^4$) | $z_1 = t s^{1/8}, z_2 = t^{-1} s^{1/8}(1 + t s^{1/16})^{-1}$ (**proves exact $p^\nu$, NOT $p^e$!**) | `ORIGINAL === s mod s^{12}` |
| **`A2-2`** | $(1 + t^2 z_1^2 + t z_1 z_2 + t^4 z_2^2) z_1^2 z_2^4 = s$ ($M_{\max}=2, M_{\min}=-4$ both even!) | 2-var simultaneous $P_{\mathrm{pow}}$-absorption: $1+v_2=(1+W)^3$, $d/dW \equiv 1$ | `ORIGINAL === s mod s^6, t^{36}` |
| **`A3-r1`** *(TRAP 26-2B)* | $(1 + t^2 z_1) z_1^2 z_2^4 = s$ ($r = 1$, $\mathbf{m} + 2(0,-1)$) | (i) Fixed $z_2 = t s^{1/8}$ hits `MU-1b` lock $W^2+W+1=0$ at $s^{3/2}$ (`3071/2048 -> 3/2`, **ZERO sol!**); (ii) Simultaneous rescue $z_1 = t^{-2}s^{1/4}, z_2 = t s^{1/8}(1+s^{1/16})^{-1}$ | `ORIGINAL === s mod s^{12}` |
| **`A3-r2`** | $(1 + t^4 z_1 + t^2 z_1 z_2^2) z_1^2 z_2^8 = s$ ($r = 2$, $\mathbf{m} + 4(0,-1)$) | Simultaneous peel $z_2 = t s^{1/16}, z_1 = t^{-4}s^{1/4}(1+s^{1/8})^{-1}$ | `ORIGINAL === s mod s^{12}` |
| **`A3-Zm`** | Pure $\mathbb{Z}\tilde{\mathbf{m}}$ ($Z = z_1 z_2^2$) | $(1+t^2 Z+t^4 Z^2)Z^2 = s$ **DEAD** at $v_H = (\frac{7}{4}, 3)$ (odd $v_t$); $(1+t^2 Z^2+t^4 Z^4)Z^2 = s$ exact sqrt contraction | `ORIGINAL === s mod s^8` |
| **`A3-z3`** | $(1 + t z_1 + t z_3 + t^2 z_1 z_2) z_1^2 z_2^4 = s$ | Blowup $z_3 = z_1(1 + z_3')$, $z_3'=0$ + simultaneous peel | `ORIGINAL === s mod s^{12}` |

---

## §2. Probe `[26A-4]` — Class-I $n = 3$ SNC Base-Monomialization on Wave-24 `f_couple`

Source: [`probe_26a_perron_tschirnhausen_class1.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26a_perron_tschirnhausen_class1.py) §`26A-4` (`probe_26a_output.txt`, L44–53).  
On Wave 24's coupled benchmark $f_{\mathrm{couple}}(T, V, Y) = Y^2 + s^{10} Y + t(V + s T)^2 + s^2 V T + s^{20}$ (where `@moonshot-bee` must also account for all three base transcendence profiles in `TRAP 26-5(5A)`):
- **`[f_couple-orig]`:** ONE rigid $K_0[s]$-base shift $V_1 = V + s T$ + ONE $Y$-peel $Y = s^{3/2} T + Y_1$ exposes $\partial_{V_1} = s^2 T$, firing univariate Hensel at $T = 1, Y_1 = 0$ (**Grothendieck & Dieudonné 1967, EGA IV$_4$, Thm. 18.5.11**) to a **literal exact zero in $\mathcal{O}_{H, v}^3$** with $w_c(T, V, Y) = (0, 1, 3/2)$ (`ORIGINAL === 0 mod s^{28}`)!
- **`[f_couple-AS]`:** Even the AS-threshold variant $Y^2 + s^{10} Y + t(V + s T)^2 + s^6 V T + s^{12}$ (whose $T = 0$ fiber is AS-locked at $s^{20}$) still escapes at $T = 1$ via $t W_0^2 + W_0 + 1 = 0$ ($W_0 = \sum_{m \ge 0} t^{2^m - 1} \in K_0$) to a **literal exact zero `mod s^{24}`**!
- **`[f_couple-lock]`:** Our hardened benchmark $Y^2 + s^{10} Y + t(V + s T)^2 + s^{14} t V T + s^{20}(1 + t T^2)$ is **100% provably zero-free on ALL of $\mathcal{O}_{H, w_c}^3$** (writing $V_1 = V + s T$, odd $v_t$ forces $w_c(V_1 + s^{15/2} T) \ge 10 \implies w_c(s^{14} t T V_1) \ge 43/2 > 20$, reducing mod $s^{>20}$ to $\bar y^2 + \bar y + 1 + t(\bar v^2 + \bar T^2)$ with $[t^0] = 1 \neq 0$ ALWAYS; verified at $w_c = 20$ on all 4 probes `(0,0,0)`, `(1, s+s^{15/2}, 0)`, `(s^{5/2}, s^{7/2}, s^{10})`, and coarse `(t^{-1}, t^{-1}(s+s^{15/2}), 0)`).

---

## §3. Probe `[26B-1..26B-2]` — Pivot C: All-$d$ Cubics, $d = 4$ Quartic Double Fourfolds, & Depth-$2$ Radical Termination

Source: [`probe_26b_d4_quartics_class2_dn.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26b_d4_quartics_class2_dn.py) §`26B-1..2` (`probe_26b_output.txt`, L1–23).  
In Pivot C over $K_2 \models T_{\mathrm{ext}}$, any smooth $K_0$-point of a geometrically integral projective model $\overline{V}$ propagates to Zariski-dense $\mathbb{F}_p(t)^h$-points via **Pop (2010)** + **Greenberg (1966, Thm. 1)** (with 3-fold resolution via **Cossart & Piltant 2019, Thm. 1.1** + **EGA IV$_4$, Prop. 17.15.1**, strictly respecting `TRAP 26-3B`'s 4-fold vs. 3-fold boundary!).

| Target | $(d, p)$ & Geometry | Exact Construction & Smoothness Verification | Original Verification |
|---|:---:|---|---:|
| **`C-4-p2`** | $(4, 2)$ cubic, $\mathrm{mult}_{\overline{Q}}=2$ ($\nabla F_2 \equiv \mathbf{0}$!) | $P = [-F_3(\mathbf{W}) : F_2(\mathbf{W})\mathbf{W}]$; Euler $\mathbf{W}\cdot\nabla_{\mathbf{Z}} F(P) = F_2(\mathbf{W})^2 F_3(\mathbf{W}) \neq 0$ | `F(P)==0, nabla F!=0` (exact $\mathbb{F}_2[t]$) |
| **`C-4-p3`** | $(4, 3)$ cubic, $\mathrm{mult}_{\overline{Q}}=2$ ($\nabla F_3 \equiv \mathbf{0}$!) | Same $P$; Euler $\mathbf{W}\cdot\nabla_{\mathbf{Z}} F(P) = F_2(\mathbf{W})^2 F_3(\mathbf{W}) \neq 0$ | `F(P)==0, nabla F!=0` (exact $\mathbb{F}_3[t]$) |
| **`C-5-p5`** | $(5, 5)$ cubic, $\mathrm{mult}_{\overline{Q}}=2$ | Same $P$; Euler $\mathbf{W}\cdot\nabla_{\mathbf{Z}} F(P) = F_2(\mathbf{W})^2 F_3(\mathbf{W}) \neq 0$ | `F(P)==0, nabla F!=0` (exact $\mathbb{F}_5[t]$) |
| **`C-4-cone-p3`** | $(4, 3)$ cubic, $\mathrm{mult}_{\overline{Q}}=3$ cone | Smooth base $d=3$ cubic lift $P = [0:1:0:0:1:1]$ | `F==0, dF/dX_4 = 2` (exact $\mathbb{F}_3[t]$) |
| **`Q-m3`** | $(4, p)$ quartic, $\mathrm{mult}_{\overline{Q}}=3$ ($p = 2, 3, 5$) | $P = [-F_4(\mathbf{W}) : F_3(\mathbf{W})\mathbf{W}]$ gives $\partial_{X_0} F(P) = F_3(\mathbf{W})^4 \neq 0$ | `F(P)==0, dF/dX_0 != 0` (all $p \in \{2,3,5\}$) |
| **`Q-m2-p3(i)`** | $(4, 3)$ double fourfold, off-branch | $\Delta(1,0,1,1,0) = t^2 \in (K_0^\times)^2 \implies$ smooth $\mathbb{F}_3((t))$-point | `F==0, dF/dX_0 != 0 mod t^{20}` |
| **`Q-m2-p3(ii)`** *(TRAP 26-3B(ii))* | $(4, 3)$ double fourfold, smooth branch $B_6^{\mathrm{sm}}$ | $\mathbf{W}_0=(1,0,0,0,0) \in B_6^{\mathrm{sm}}(\mathbb{F}_3(t))$ ($\partial_{Z_2}\Delta=-t$, $F_3 F_4 \neq 0$) $\implies P_0 = [1:1:0:0:0:0]$ | `F(P_0)==0, dF/dZ_2 = t` (exact $\mathbb{F}_3[t]$) |
| **`Q-m2-p2(i)`** | $(4, 2)$ double fourfold, $F_3 \equiv 0$ | Purely inseparable $F_4\tau^2 + F_2 = 0 \implies P = [1+t:0:0:1:1:0]$ | `F(P)==0, dF/dZ_3 = (1+t)^2` |
| **`Q-m2-p2(ii)`** | $(4, 2)$ double fourfold, $F_3 \not\equiv 0$ | Bounded-pole AS lift `mod t^{20}` vs. Swan pole along $\{F_3=0\}$ in $H$: $v_H(F_4 F_2 / F_3^2) = (-2, -1) \notin \wp(H)$ | Verified both regimes |
| **`Rad-2step`** *(TRAP 26-4)* | $(4, 2)$ depth-$2$ $s=0$ radical descent | $F^{(0)} = Y^2 + (X_1^2 + t X_2^2 + X_3^2)^2 Z + t(X_2^2 + t X_3^2 + t^3)^2 = 0$: $\deg_{\mathbf{X}'}: 4 \to 2 \to 1$ ($\le \lfloor\log_2 4\rfloor = 2$ steps!), $w(M_*): 8 \to 4 \to 0$ (smooth!), $\dim = 4$ preserved ($s = 0$) | `F^{(0)} == H_1^{(1)} == H_{1,0}^{(2)} == H_{1,1}^{(2)} == 0 mod s^{16}` |

---

## §4. Probe `[26B-3]` — Doubly-Nonlinear Coupled Singular Class-II $n = 3$ $\Phi$-Gluing Lab

Source: [`probe_26b_d4_quartics_class2_dn.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_26b_d4_quartics_class2_dn.py) §`26B-3` (`probe_26b_output.txt`, L25–33).  
Testing `Thm. M25.5(3)`'s sole surviving Class-II $n = 3$ $\Phi$-gluing arena with $\Phi_2(A_1, A_2) = A_1^2 + A_1 A_2 + A_2^2$ and lacunary $c_\infty = \sum_{k=1}^6 s^{1 - 2^{-k}}$ ($c_{\mathrm{tr}, 0} = 1 + c_\infty$):

| Case | Doubly-Nonlinear Coupled Class-II System $(A_1, A_2)$ | Jacobian Minors & Exact Outcome | Original Verification |
|---|---|---|---|
| **`DN-1`** | $A_1 = Y_1^2 + s^2 Y_1 + s^4(1 + t c_{\mathrm{tr},0}^2 X^2 + s Y_1 Y_2)$, $A_2 = Y_2^2 + s^2 Y_2 + s^4(1 + t c_{\mathrm{tr},0}^2 Y_1^2 + s X Y_2)$ | $w_c(\Delta_{Y_1,Y_2}) = 4 \ge \gamma/2$; provably zero-free on ALL $\mathcal{O}_{H, w_c}^3$, global max $w_c(\Phi_2) = 8$ attained at $(0, 0, 0)$ | `7/7` probes ($t^{-3}\dots t^3$) locked at $8$ |
| **`DN-2`** | $A_1 = Y_1^2 + s Y_1 + s^4(c_\infty Y_2^2 + s t X^2 + s)$, $A_2 = Y_2^2 + s Y_2 + s^4(c_\infty Y_1^2 + s X Y_1 + s)$ | At $(1, 0, 0)$: $\gamma = 5 > 2 \cdot w_c(\Delta_{Y_1,Y_2}) = 4 \implies$ 2D Adjugate-Hensel (**EGA IV$_4$, Thm. 18.5.17**) fires | **LITERAL ZERO** `A_1 = A_2 = 0 mod s^{16}` |
| **`DN-3`** *(SURPRISE!)* | Off-diagonal $\Delta_{X,Y_1} = \Delta_{X,Y_2} \equiv 0$, $w_c(\Delta_{Y_1,Y_2}) = 4$: $A_1 = Y_1^2 + s^2 Y_2 + s^4(1 + t c_{\mathrm{tr},0}^2 X^2 + s c_\infty Y_1 Y_2)$, $A_2 = Y_2^2 + s^2 Y_1 + s^4(\delta + t c_{\mathrm{tr},0}^2 X^2 + s c_\infty Y_1 Y_2)$ | Symmetric $\delta = 1$ has unexpected **LITERAL EXACT ZERO at $(0, 0, s^2)$**! Asymmetric $\delta = 0$ locks $A_1 + A_2 = (Y_1 + Y_2)^2 + s^2(Y_1 + Y_2) + s^4$ ($W^2 + W + 1 = 0$) at $s^4 \implies \max w_c(\Phi_2) = 8$ | `15/15` asymmetric probes $\le 8$ |
| **`DN-4`** | $\deg_X = 4$: $A_1 = Y_1^2 + s^2 Y_1 + s^4(1 + t c_{\mathrm{tr},0}^2 X^4 + s t X^3)$, $G = Y_1 Y_2 + s^2 + s^3 c_\infty X^2$ | $[t^0](1 + t \bar X^4) = 1 \neq 0 \implies$ 100% zero-free on ALL $\mathcal{O}_{H, w_c}^3$; max $w_c(\Phi_2) = 8$ attained literally at $(0, s^2, 1)$ | `5/5` probes $G = 0, w_c(\Phi_2) = 8$ |

---

## §5. Verified Reference Ledger (Strict 1-to-1 Body Correspondence with Audit 26A §26A.1)

| Citation Key | Verified Full Bibliographic Record (`search_web`-Confirmed via Audit 26A §26A.1) |
|---|---|
| **Anscombe & Kuhlmann (2016)** | S. Anscombe & F.-V. Kuhlmann, *"Notes on extremal and tame valued fields"*, *J. Symbolic Logic* **81**(2) (2016), 400–416 (`arXiv:1407.3759`, DOI `10.1017/jsl.2015.62`). |
| **Azğın, Kuhlmann & Pop (2012)** | S. Azğın, F.-V. Kuhlmann & F. Pop, *"Characterization of extremal valued fields"*, *Proc. Amer. Math. Soc.* **140**(5) (2012), 1535–1547 (`arXiv:1005.5523`). |
| **Cossart & Piltant (2019)** | V. Cossart & O. Piltant, *"Resolution of Singularities of Arithmetical Threefolds"*, *J. Algebra* **529** (2019), 268–535 (`arXiv:1412.0868`), Thm. 1.1. |
| **Greenberg (1966)** | M. J. Greenberg, *"Rational points in henselian discrete valuation rings"*, *Publ. Math. IHÉS* **31** (1966), 59–64, Thm. 1. |
| **Grothendieck & Dieudonné (EGA IV$_4$, 1967)** | A. Grothendieck & J. Dieudonné, *Éléments de géométrie algébrique IV (Quatrième partie)*, *Publ. Math. IHÉS* **32** (1967), 5–361, Prop. 17.15.1, Thm. 18.5.11, Thm. 18.5.17. |
| **Pop (2010)** | F. Pop, *"Henselian implies large"*, *Ann. of Math.* (2) **172**(3) (2010), 2183–2195. |
| **Zariski (1940)** | O. Zariski, *"Local Uniformization on Algebraic Varieties"*, *Ann. of Math.* (2) **41**(4) (1940), 852–896. |
