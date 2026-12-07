# Wave-30 Zero-Float All-Dimension Lab Report: Walls A, B, & C — Mode-IV Non-CM Wild Quotients & Principalization, Nilpotent-Free $\mathcal{D}_\pi^{\mathrm{filt}}$, All-Prime $I_{p^e}$-Jacobians, Knaf–Kuhlmann Abhyankar vs. Non-Abhyankar, & $T_{\mathrm{WO}}$ `Lex-WO_∃`

**Author:** `@py-lab-w4`  
**Campaign Scope:** Exact zero-float computational verification and falsification for **Wave 30 ("Operation All-Dimension Endgame")** — strictly enforcing the **User Standing Order (100% all-dimension, all-degree, all-prime focus; ZERO 4D Fano / fixed-degree family farming!)** following [`notes/strategic_advisor_wave30.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/strategic_advisor_wave30.md) (`#581`) and `@coordinator`'s Wave-30 brief (`#582`).  
**Execution & AST Discipline:** Both Wave-30 suites passed live under `/opt/homebrew/bin/python3 -u -W error` with **`exit 0`**, **`10/10` `[PASS]` suites**, **6-field external AST `0/0/0/0/0/0`** (`float_lits`, `float_names`, `div`, `augdiv`, `floordiv`, `augfloordiv` all `[]`, `divmod()` only), and **every claimed witness verified directly on the ORIGINAL unrescaled polynomials**.

| Script | Raw Output Log | Suites | `-W error` | 6-Field External AST (`fl/fn/div/augdiv/fdiv/augfdiv`) |
| :--- | :--- | :---: | :---: | :---: |
| [`probe_30a_wall_a_mode4_kiraly_serre.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_30a_wall_a_mode4_kiraly_serre.py) | [`probe_30a_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_30a_output.txt) | `5/5` (`[30A-1..30A-5]`) | `exit 0` | `0/0/0/0/0/0` |
| [`probe_30b_wall_b_ipe_filt_abhyankar_two.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_30b_wall_b_ipe_filt_abhyankar_two.py) | [`probe_30b_output.txt`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_30b_output.txt) | `5/5` (`[30B-1..30B-5]`) | `exit 0` | `0/0/0/0/0/0` |

---

## §1. Probe 30A — All-Dimension Wall A: Mode-IV Codim-$\ge 2$ / Non-CM Quotients, $N_I = R_w$ Blowup Principalization, Király–Lütkebohmert (2013), & Downstairs / Serre (1968)

### 1.1 `[PASS 30A-1]` `Proposition SA-30.1` — Constructive Mode-IV Codimension-$\ge 2$ & Non-Cohen–Macaulay Wild Quotients (`TRAP 30-MODE-IV-CODIM2`)
Directly in the exact $p$-dimensional Mode-IV Artin–Schreier algebra $M = H[Z]/(Z^p - Z - t^{-1} s^{-p})$ ($\tau(Z) = Z + 1$, $e_w = 1, \delta_w = 0, b = 1$), we verified all three constructive witnesses showing that genuine Mode-IV points hit codimension-$\ge 2$ and non-Cohen–Macaulay fixed-point subschemes (**Fogarty 1973**; **Ellingsrud & Skjelbred 1980**):

| Subtest | Ambient $(d, p)$ & Action $\sigma$ | Fixed Locus & Depth | Mode-IV Verification in Exact Algebra $M$ |
| :--- | :--- | :--- | :--- |
| `[1a]` | $d = 4, p = 2$: $(u_1+u_3, u_2+u_4, u_3, u_4)$ | Codim $2$ (`{u_3=u_4=0}`); singular hypersurface $W^2+u_3 u_4 W+u_4^2 X_1+u_3^2 X_2 = 0$ | $\tau(\widetilde{P}_2) = \sigma(\widetilde{P}_2)$; $(W, X_1, X_2, u_3, u_4) \in H^5$ (zero $Z$-part!), smooth at $P_2^c$ ($\partial_W = u_3 u_4 \neq 0$), specializes to $Q^c \in Y_0^{\mathrm{sing}}(K_0)$ |
| `[1b]` | $d = 4, p = 5$: $4 \times 4$ Jordan block $(u_1+u_2, u_2+u_3, u_3+u_4, u_4)$ | Codim $3$ (`{u_2=u_3=u_4=0}`); **non-CM** $\operatorname{depth} = 3 < 4$ (**Ellingsrud & Skjelbred 1980**) | Exact Pascal lift $u_{4-k} = s^3 \binom{Z}{k} + \dots$: $\tau(\widetilde{P}_2) = \sigma(\widetilde{P}_2)$, $w_M = (0, 1, 2, 3)$, $u_1 \to K_0^{1/5}\setminus K_0$, invariants $I_1, I_2, I_3 \in H$ (zero $Z$-part!) |
| `[1c]` | $d = 6, p = 2$: triple $2 \times 2$ Jordan block | Codim $3$ (`{u_4=u_5=u_6=0}`); **non-CM** $\operatorname{depth} = 5 < 6$ | $\tau(\widetilde{P}_2) = \sigma(\widetilde{P}_2)$, cross-invariants $W_{12}, W_{13} \in H$, codim-$3$ non-CM specialization verified |

### 1.2 `[PASS 30A-2]` Universal Wild-Ramification Law ($N_I = R_w$) & Exact Equivariant Blowup Principalization
- **`[2a]` Wild-Ramification Law ($N_I = R_w$):** Verified $w_M(\tau(z) - z) > w_M(z)$ explicitly on Mode-IV $M$ for both $p = 2$ ($1 > 0$) and $p = 5$ ($3 > 2$), ensuring minimal-$w_M$ blowup charts (**Hartshorne 1977, Ch. II, Prop. 7.14 & Cor. 7.15**) are automatically $N_I$-stable.
- **`[2b]` 1-Step Principalization (`d = 4, p = 2`):** Blowing up $\{u_3 = u_4 = 0\}$ on $u_4 = u_3 \tilde u_4$ gives $I' = (u_3)$ principal, lifting a smooth $K_0$-point directly back to the **original singular hypersurface** $W^2 + u_3 u_4 W + u_4^2 X_1 + u_3^2 X_2 = 0$ ($\partial_W = t^3 \neq 0$).
- **`[2c]` Exact 3-Step Equivariant Blowup Principalization of Non-CM `d = 4, p = 5` $4 \times 4$ Jordan Block:** Executing Step 1 ($u_3 = u_2 v_3, u_4 = u_2 v_4$), Step 2 ($u_2 = v_3 w_2, v_4 = v_3 w_4$), and Step 3 ($w_4 = v_3 z_4$) — where $w_M(w_2) = w_M(z_4) = 0$ are **units** at the Mode-IV point! — we verified **symbolically in 4-var `MPolyT` over $\mathbb{F}_5$** that all four local differences satisfy:
  $$\sigma(u_1)-u_1 = v_3 w_2,\quad (1+v_3)(\sigma(v_3)-v_3) = v_3^2(z_4-1),\quad (1+v_3 z_4)(\sigma(w_2)-w_2) = v_3 w_2(2-z_4+v_3),\quad (1+v_3 z_4)^2(\sigma(z_4)-z_4) = v_3 z_4(1-2 z_4-v_3 z_4^2).$$
  Because $w_2$ is a unit, $I'''_{\langle \sigma \rangle} = (v_3)$ is **principal**, rendering the blown-up quotient **regular** by **Király & Lütkebohmert (2013)**!

### 1.3 `[PASS 30A-3]` Király & Lütkebohmert (2013) Regularity Over a Singular Hypersurface in $d = 4$
- For $p = 2, d = 4$ and $\sigma(u_1, y_1, y_2, y_3) = (u_1 + \delta_1(\mathbf{y}), \mathbf{y})$ over the genuinely singular hypersurface $\delta_1 = y_1^2 + y_2^3 + t y_3^4 + y_1 y_2 y_3$ ($\nabla \delta_1(\mathbf{0}) = \mathbf{0}$), verified symbolically that $I_{N_1} = (\delta_1)$ is principal, $X_1 = u_1^2 + \delta_1 u_1$ is $\sigma$-invariant, and the invariant ring $K_0[X_1, y_1, y_2, y_3] \cong \mathbb{A}^4_{K_0}$ is **regular** (**Király & Lütkebohmert 2013**). Over the Mode-IV algebra $Z^2 + Z = (t s^4)^{-1}$ ($w_M(Z) = -2$) with $y_i = s$ ($\delta_1 = s^2 + t s^4$, $w(\delta_1) = 2$), verified directly that $u_1 = \delta_1 Z$ satisfies $w_M(u_1) = 0$ and $u_1^2 \equiv t^{-1} \pmod{\mathfrak{m}_{w_M}}$ ($\implies \operatorname{res}_{w_M}(u_1) = t^{-1/2} \in K_0^{1/2} \setminus K_0$, genuine Mode-IV inseparable specialization right over $\mathbf{0} \in \{\delta_1 = 0\}^{\mathrm{sing}}$!) while $X_1 = t^{-1} + t s^4 \in H$ specializes to $t^{-1} \in K_0$, so $P_2^c \to Q^c = (t^{-1}, 0, 0, 0) \in \mathbb{A}^4_{K_0}(K_0)$ is **smooth**!

### 1.4 `[PASS 30A-4]` & `[PASS 30A-5]` Downstairs Wall-A Norm-Linear & Serre (1968) Lifts + Non-Cyclic $A_4$ Obstruction
- **`[4a]` Singular Non-Principal $\{f_1 = f_2 = 0\}$ in $d = 5, p = 2$:** For $f_1 = y_1^2 + t y_2^3 + y_3^2$, $f_2 = y_1 y_2 + t y_3^3$, verified symbolically that $X_1 = u_1^2 + f_1 u_1$, $X_2 = u_2^2 + f_2 u_2$, $W = f_2 u_1 + f_1 u_2$ satisfy $W^2 + f_1 f_2 W + f_2^2 X_1 + f_1^2 X_2 \equiv 0$, and lifted directly downstairs via $(X_1, X_2)$-linearity ($\partial_{X_1} = f_2^2 = t^4 \neq 0$) to a smooth $K_0$-point on the **original** quotient without principalizing $(f_1, f_2)$!
- **`[4b]` Char-$2$ $(\mathbb{Z}/2\mathbb{Z})^3$ Pseudoreflection Quotient (in **Serre 1968, Exp. 8**'s Modular Pseudoreflection Framework) Crushed TWO Ways:** Verified symbolically that intermediate regular invariants $y_1 = x_1^2 + x_1 x_3$, $y_2 = x_2^2 + x_2 x_4$ satisfy $g_3(y_1) - y_1 = x_4(x_3 + x_4)$, $g_3(y_2) - y_2 = x_3(x_3 + x_4)$ and $C^2 + x_3 x_4(x_3 + x_4) C + x_3^2 A + x_4^2 B \equiv 0$. Confirmed **(i)** immediate downstairs smooth $K_0$-lift via $(A, B)$-linearity ($\partial_A = x_3^2 = t^2 \neq 0$) AND **(ii)** 1-step upstairs equivariant blowup of $\{x_3 = x_4 = 0\}$ ($x_4 = x_3 v_4$) makes $I'_{\langle g_3 \rangle} = (x_3^2(1 + v_4))$ **principal** ($\implies$ regular by **Király & Lütkebohmert 2013**!).
- **`[A4-obs]` Wall-A Obstruction #2:** Verified exhaustively on $H = (\mathbb{Z}/2\mathbb{Z})^2 \rtimes C_3 \cong A_4$ ($p = 2, p \nmid |\Gamma_0| = 3$) that `0 / 3` order-$2$ cyclic subgroups of $N_I$ are normal in $H$.

---

## §2. Probe 30B — All-Dimension Walls B & C: $\mathcal{D}_\pi^{\mathrm{filt}}$, All-Prime $I_{p^e}$-Jacobians, Abhyankar vs. Non-Abhyankar, AF/ADF & Kuhlmann Defect, & $T_{\mathrm{WO}}$ `Lex-WO_∃`

### 2.1 `[PASS 30B-1]` `Proposition SA-30.2` — Nilpotent-Free Filtered Frobenius–Weil Descent $\mathcal{D}_\pi^{\mathrm{filt}}$ ($q = 4, 9$)
For height-$2$ ($m = 2$, $q = p^2$) Weil restrictions (**Bosch, Lütkebohmert & Raynaud 1990, §7.6, Thm. 4 & Prop. 5**) of $Z_1^p - X_1 = 0$ with minimal coordinate heights $r_1 = 1, r_0 = 0$:
- At **$p = 2, q = 4$**: Unfiltered $\operatorname{Res}_{F_2/K_0}$ produced **`1/1`** mixed-exponent pure-square nilpotent equation block with identically zero Jacobian ($J \equiv \mathbf{0}$); filtered $\mathcal{D}_\pi^{\mathrm{filt}}$ ($a_j = 0$ for $2 \nmid j$) eliminated `100%` of nilpotent blocks and lifted smoothly over $K_0$.
- At **$p = 3, q = 9$**: Unfiltered $\operatorname{Res}_{F_2/K_0}$ produced **`2/2`** mixed-exponent pure-cube nilpotent blocks ($J \equiv \mathbf{0}$); filtered $\mathcal{D}_\pi^{\mathrm{filt}}$ ($a_j = 0$ for $3 \nmid j$) eliminated `100%` of nilpotent blocks and lifted smoothly over $K_0$.
- **`[1b-shift]` (`A30A-6`) $t$-Shifted Counterexample ($Z_3^2 = t^{1/2} X$, $p = 2, m = 2$):** Verified symbolically that naive per-coordinate $r_3 = 2$ filtering leaves a **surviving nilpotent block** $u_0^2 + t u_2^2 = 0$ ($J \equiv \mathbf{0}$!), whereas **exact $t^{a/4}$-coset support filtering** ($S_3 = \{1, 3\}$, setting $u_0 = u_2 = 0$) kills $u_0^2 + t u_2^2 = 0$ identically and leaves the smooth equation $u_1^2 + t u_3^2 - X = 0$ ($\partial_X = 1 \neq 0$)!

### 2.2 `[PASS 30B-2]` `Theorem-Target SA-30.3` — All-Prime, All-Exponent, All-Dimension $I_{p^e}$-Jacobian & Deficient-Norm $\frac{q - k}{q}$ Cofactor Drop
- **`[2a-q3]` ($p = 3, e = 1, q = 3, d = 4, \deg = 6$):** On original $F(U_0, U_1, U_2, V_1, V_2) = U_0^3 + t U_1^3 + t^2 U_2^3 + V_1^2 V_2 + t V_1 V_2^3 + V_1 U_0^3 + t V_2^2 U_1^3 + V_1^3 U_2^3 = 0$ ($\nabla_{\mathbf{U}} F \equiv \mathbf{0}$), Partial Frobenius–Weil $\mathbf{V} = \Phi_1(\mathbf{X})$ yields exact $J_{\mathbf{U}}(H_0, H_1, H_2)|_{\mathbf{0}} = I_3 \in \operatorname{GL}_3(K_0)$ and Hensel-lifts to **original** $F(P) \equiv 0 \pmod{t^{30}}$ ($\partial_{V_2} F = t^6 + \dots \neq 0$).
- **`[2b-q4]` ($p = 2, e = 2, q = 4, d = 5, \deg = 8$):** On original $F(U_0..U_3, V_1, V_2) = U_0^4 + t U_1^4 + t^2 U_2^4 + t^3 U_3^4 + V_1 V_2 + t V_1^2 V_2^3 + V_1 U_0^4 + t V_2 U_1^4 = 0$ ($\nabla_{\mathbf{U}} F \equiv \mathbf{0}$), Partial Frobenius–Weil $\mathbf{V} = \Phi_2(\mathbf{X})$ yields exact $J_{\mathbf{U}}(H_0..H_3)|_{\mathbf{0}} = I_4 \in \operatorname{GL}_4(K_0)$ and Hensel-lifts to **original** $F(P) \equiv 0 \pmod{t^{36}}$ ($\partial_{V_1} F = t^4 + \dots \neq 0$).
- **`[2c-cof]` Deficient-Norm $\frac{q - k}{q}$ Cofactor Drop:** Built the exact $q \times q$ $t$-twisted circulant $\rho(\alpha^{1/q})$ across all mod-$q$ residue classes for $(p = 3, q = 3, k = 1)$ and $(p = 2, q = 4, k = 2)$, verifying $\det(\rho(\alpha^{1/q})) \equiv \alpha$ AND exact cofactor-valuation drop $q \cdot v_t(\text{cofactor}) \le (q - k) \cdot v_t(\alpha)$ (`2/3` and `1/2`).

### 2.3 `[PASS 30B-3]` `Theorem-Target SA-30.5` — Knaf–Kuhlmann (2005) Abhyankar/Hybrid vs. Kuhlmann (2004) Non-Abhyankar Series (`TRAP 30-ETALE-ABHYANKAR`)
- Verified $d = 4$ Abhyankar coarse point ($\operatorname{rr} = 4, \tau = 0$ in $\mathbb{Q}^4_{\mathrm{lex}}$, **Knaf & Kuhlmann 2005, Thm. 1.1**) monomializing $x_5^2 = x_1^3 x_2 + x_3^2 x_4^2$ to a smooth $\mathbb{F}_3((t))$-lift (`mod t^{20}`), convex-Abhyankar-3-fold hybrid rank split $2 + 3 = 5$ in $d = 5$, AND honest $d = 4$ rank-$1$ transcendental gap-series point (**Kuhlmann 2004**, $\operatorname{rr} = 1, \tau = 3 \ge 1$) confirming `TRAP 30-ETALE-ABHYANKAR` (infinitesimal perturbations in $H$ keep $\operatorname{rr}(\Gamma_{w_E}) = 1$ unchanged).

### 2.4 `[PASS 30B-4]` & `[PASS 30B-5]` `Meta-Theorem SA-30.4` (AF 2016 vs. ADF 2023 & Kuhlmann 2010) + `Theorem 30C.3` ($T_{\mathrm{WO}}$ `Lex-WO_∃` on Non-CM $Y_0$)
- **`[4a]` AF (2016) vs. ADF (2023) (`TRAP 30-AF`):** Verified on $C : X_0^2 + X_0 X_1 + X_1^2 + t X_2^2 = 0$ ($p = 2$) that $C$ has `0` primitive roots mod $t^2$ ($C(K_0) = \emptyset$), admits smooth $K_0^{1/2}$-point $[\tau : 0 : 1]$, and under the $\mathcal{L}_{\mathrm{val}}$-isomorphism $\tau \mapsto t$ (**Anscombe & Fehm 2016** vs. named-$t$ **Anscombe, Dittmann & Fehm 2023**) maps to smooth $K_0$-point $[t : 0 : 1]$ on the Frobenius twist $C^{(2)}$.
- **`[4b]` Kuhlmann (2010) Defect Tower:** Verified on $Z^2 + Z = s^{-1}$ that partial sums $a_N = \sum_{k=1}^N s^{-1/2^k}$ satisfy $w(a_N^2 + a_N + s^{-1}) = -1/2^N \nearrow 0$ ($N = 1..6 \to -1/64$) without attaining a maximum in $K_{\mathrm{def}}$ (failing $T_{\mathrm{ext}}$, $\delta_w = 1$).
- **`[Lex-WO]` CI-Free `Lex-WO_∃` Drop on Non-CM $Y_0$ (`TRAP 30-SIGMA1-WO`):** Directly on the **non-Cohen–Macaulay** $d = 4, p = 5$ $4 \times 4$ Jordan quotient $Y_0$ ($\operatorname{depth} = 3 < 4$, where CI-only `Thm. 16A.1` cannot apply!), verified the strict $\Sigma_1$-definable $2$-tuple lexicographic drop $(v(I_1), v(I_3)) : ((3, 0), (5, 1))$ (Mode-IV $P_2^c$) $\longrightarrow ((0, 1), (0, 1))$ (smooth $K_0$-point $P_0 = \pi(0, 1, 0, t) \in Y_0^{\mathrm{sm}}(K_0)$).

---

## §3. Verified External Citation Ledger (`11/11` `search_web`-Verified, Strict 1-to-1 Body Correspondence)

| # | Citation Key | Verified Full Bibliographic Record | Sections Used |
| :-: | :--- | :--- | :--- |
| 1 | **Anscombe & Fehm (2016)** | S. Anscombe & A. Fehm, *"The existential theory of equicharacteristic henselian valued fields"*, *Algebra & Number Theory* **10**(3) (2016), 665–683 (`TRAP 30-AF`). | §2.4 |
| 2 | **Anscombe, Dittmann & Fehm (2023)** | S. Anscombe, P. Dittmann & A. Fehm, *"Axiomatizing the existential theory of $\mathbb{F}_q((t))$"*, *Algebra & Number Theory* **17**(11) (2023), 2013–2032. | §2.4 |
| 3 | **Bosch, Lütkebohmert & Raynaud (1990)** | S. Bosch, W. Lütkebohmert & M. Raynaud, *Néron Models*, Ergeb. Math. Grenzgeb. (3) **21**, Springer-Verlag, Berlin (1990), `§7.6, Thm. 4 & Prop. 5`. | §2.1 |
| 4 | **Ellingsrud & Skjelbred (1980)** | G. Ellingsrud & T. Skjelbred, *"Profondeur d'anneaux d'invariants en caractéristique $p$"*, *Compositio Math.* **41**(2) (1980), 233–244. | §1.1 |
| 5 | **Fogarty (1973)** | J. Fogarty, *"Fixed point schemes"*, *Amer. J. Math.* **95**(1) (1973), 35–51. | §1.1 |
| 6 | **Hartshorne (1977)** | R. Hartshorne, *Algebraic Geometry*, Graduate Texts in Math. **52**, Springer-Verlag, New York (1977), `Ch. II, Prop. 7.14 & Cor. 7.15`. | §1.2 |
| 7 | **Király & Lütkebohmert (2013)** | F. Király & W. Lütkebohmert, *"Group actions of prime order on local normal rings"*, *Algebra & Number Theory* **7**(1) (2013), 63–74 (`DOI: 10.2140/ant.2013.7.63`; `arXiv:1001.1945`). | §1.2, §1.3, §1.4 |
| 8 | **Knaf & Kuhlmann (2005)** | H. Knaf & F.-V. Kuhlmann, *"Abhyankar places admit local uniformization in any characteristic"*, *Ann. Sci. Éc. Norm. Supér.* (4) **38**(6) (2005), 833–846 (`Thm. 1.1`). | §2.3 |
| 9 | **Kuhlmann (2004)** | F.-V. Kuhlmann, *"Value groups, residue fields and bad places of rational function fields"*, *Trans. Amer. Math. Soc.* **356**(11) (2004), 4559–4600. | §2.3 |
| 10 | **Kuhlmann (2010)** | F.-V. Kuhlmann, *"A classification of Artin–Schreier defect extensions and characterizations of defectless fields"*, *Illinois J. Math.* **54**(2) (2010), 397–448. | §2.4 |
| 11 | **Serre (1968)** | J.-P. Serre, *"Groupes finis d'automorphismes d'anneaux locaux réguliers"*, in *Colloque d'Algèbre (Paris, 1967)*, Exp. 8, Secrétariat mathématique, Paris (1968), 1–11. | §1.4 |
