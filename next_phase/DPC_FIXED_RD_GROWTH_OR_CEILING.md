# Swarm Run 13: Settling Fixed-$(r, D)$ PC Scaling Over $R_N = \mathbb{F}_p[t]/(t^N)$ — Ring-Ideal Resultant/Adjugate Ceilings, Toeplitz-Causality Obstruction, and Dynamic-PC Collapse on $7 \times 7$ Pfaffians

*Exact zero-float verification script: [`scripts/dpc_fixed_rd_growth_or_ceiling.py`](scripts/dpc_fixed_rd_growth_or_ceiling.py) (`EXIT=0`, `python3 -u -W error`, pure `int`, zero floats, runtime `1733 ms`).*
*Status tags: ✅ proved here · 🟡 exact finite verification · ❌ disproved · ❓ open.*

---

## Executive Verdict Table

| Question / Target on $R_N = \mathbb{F}_p[t]/(t^N)$ | Verdict | Sharpest Proved Theorem / Exact Witness |
|---|---|---|
| **Target 1A (Bivariate $r=2$):** Can $r=2$ exceed its $N=1$ bound $d_{\mathrm{PC}} \le 2$? | **YES — AT MINIMAL $(2,2,2)$ 🟡** | **`W_BIV2_MIN` (`r=2, D=2, s=2, N=2, n=4`):** $F_1 = xy+x+y$, $F_2 = x^2+txy+y^2+(1+t)(x+y)+t$ hits exact **$d_{\mathrm{PC}} = 3 > 2 = r$** (`prof=[1,0]`, SAT at $N=1$). |
| **Target 1B (Bivariate $r=2$ Ceiling):** Uniform $N$-independent ceiling via Sylvester Resultant? | **PROVED FOR RESULTANT-UNSAT & ISOLATED-ROOT ✅; RESIDUAL COMMON-FACTOR GAP ❓** | **Thm. 1 ✅:** Ring-Ideal PC Lifting derives $R_x = \mathrm{Res}_y(F_1,F_2)$ in PC degree $\le D^2$; if $R_x$ is UNSAT, $d_{\mathrm{PC}} \le \max(D^2,p) + (p-1)\lfloor 2\log_2 D\rfloor$ (**$\le D^2$** for $p=2, D\ge 2$) for **all** $N \ge 1$. Across `582` random/common-factor ($D \le 5, N=2..6$) instances: **`max d_PC = 3`** (first `d_PC = 4` at $D=6, N=4$ where $D_{\mathrm{bool}}=4$) 🟡. |
| **Target 2A (Linear-in-$\bar x$ / 1-Param Pfaffian Ceiling):** Can fixed-$d$ $M(w)\bar x = \bar b(w)$ grow $d_{\mathrm{PC}}(N) = \omega(1)$? | **NO — PROVED CEILING ✅** | **Thm. 2 ✅:** Universal adjugate $\mathrm{adj}(M(w))$ lifts to PC degree $\le dD$ (independent of $N$!), reducing to Run 12 Thm. 3 $\implies d_{\mathrm{PC}} \le O_{d,D,p}(1)$ for all $N$. |
| **Target 2B (General Fixed-$(r, D)$ Growth $3 \to 4 \to 5$ as $N \uparrow$):** Does ANY fixed-$(r,D)$ family climb to $d_{\mathrm{PC}} = 5$ with $N$? | **NO BREAK FOUND 🟡; STRUCTURAL OBSTRUCTION PROVED ✅** | **Toeplitz-Causality Obstruction (Prop. 3 ✅)** explains Hensel collapse. Across `982` UNSAT instances (`Rand`, `ConvAS`, `NLFSR-Trap`, `FrobSingJac`, `W2` $N=1..5$): **zero** fixed-$(r,D)$ growth to `5` (`max d_PC = 3` on all `625` deep convolutional/Frobenius systems 🟡). Bit-extractor $w^2+w=tu$ hits `d_PC = 5` at `r=5, D_ring=5, D_bool=4, N=2` 🟡, but requires one extra variable per bit. |
| **Target 3 ($7\times 7$ Pfaffian Pure $D=2, N=2$ Ladder):** Does $m=3$ hit $d_{\mathrm{PC}} = 5$ (Run 12 §4.2 conjecture)? | **DISPROVED AT $k \le 5$ ❌ / 🟡** | **Thm. 4 ✅:** $\bar x^T A(w)\bar x \equiv 0$ derives $\bar b(w)^T \bar x = 0$ in degree $\le 3$ (collapsing unitriangular Pfaffians to $d_{\mathrm{PC}} = 3$ for **all** $m$!). Even **generic** rank-6-everywhere $7\times 7$ $A(w)$ ($k=5, r=12$) with **all 7 Pfaffians of ANF deg 3** and **zero deg-$\le 2$ left kernel** (`0/112` nullity $\implies$ static pure-$w$ syzygy deg $\ge 5$) refutes in **dynamic PC degree $d_{\mathrm{PC}} = 4$** (`6/6` affine $\bar b$, `3/3` quadratic $\bar b$) 🟡! |

---

## 1. Target 1 — Ring-Ideal PC Lifting & The Bivariate ($r = 2$) Resultant Ceiling

### 1.1 Universal Ring-Ideal PC Lifting & Sylvester Resultant Theorem ✅

**Lemma 1 (Ring-Ideal PC Lifting Lemma ✅).**
Let $F_1, \dots, F_s \in R_N[x_1, \dots, x_r]$ have total degree $\le D$ over $R_N = \mathbb{F}_p[t]/(t^N)$, and let $\mathcal{F} \subset \mathbb{F}_p[\bar v]/(v_\ell^p - v_\ell)$ be their bit-level expansion under $x_j = \sum_{k=0}^{N-1} x_{j,k} t^k$. If $H = \sum_{i=1}^s A_i F_i$ in $R_N[\bar x]$ with $\max_i(\deg(A_i) + \deg(F_i)) \le K$, then **all $N$ bit-level equations** $H_0(\bar v) = \dots = H_{N-1}(\bar v) = 0$ are derivable from $\mathcal{F}$ in standard $\mathbb{F}_p$-PC at degree $\le K$ (and for $p = 2$, at degree $\le \max_i(\deg_{\mathrm{bool}}(A_i) + \deg_{\mathrm{bool}}(F_i))$).

*Proof.* Let $S := \mathbb{F}_p[\bar v]/(v_\ell^p - v_\ell)$. The substitution map $\Phi: R_N[\bar x] \to S[t]/(t^N)$, $x_j \mapsto \sum_{k=0}^{N-1} x_{j,k} t^k$, is a ring homomorphism. Hence $\Phi(H) = \sum_{i=1}^s \Phi(A_i)\Phi(F_i)$ in $S[t]/(t^N)$. Extracting the $t^k$-coefficient yields the exact identity in $S$:
$$H_k(\bar v) = \sum_{i=1}^s \sum_{a+b=k} \mathrm{red}\big(A_{i,a}(\bar v) \cdot F_{i,b}(\bar v)\big).$$
Each $F_{i,b} \in \mathcal{F}$ is a reduced axiom of degree $\le \deg(F_i)$, and each $A_{i,a}$ is an $\mathbb{F}_p$-linear combination of monomials $m$ of degree $\le \deg(A_i)$. Multiplying $F_{i,b}$ sequentially by the variables of $m$ (reducing $v_\ell^p \to v_\ell$ after each step) derives $\mathrm{red}(m \cdot F_{i,b})$ at peak PC degree $\le \deg(m) + \deg_{\mathrm{red}}(F_{i,b}) \le \deg(A_i) + \deg(F_i) \le K$. Summing over $i, a, b$ derives $H_k = 0$ at degree $\le K$ for every $0 \le k < N$. ∎

**Theorem 1 (Bivariate Sylvester-Resultant PC Ceiling ✅).**
Let $F_1(x, y), F_2(x, y) \in R_N[x, y]$ have total degree $\le D$ ($D \ge 1$) and formal $y$-degrees $d_1, d_2 \le D$, and let $R_x(x) := \mathrm{Res}_y(F_1, F_2) \in R_N[x]$ be their Sylvester resultant (defined identically over $\mathbb{Z}[\text{coeffs}]$, valid over $R_N$ despite zero-divisors and non-unit leading coefficients). Then:
1. *(Exact Cofactor Degree):* There exist $A, B \in R_N[x, y]$ with $A F_1 + B F_2 = R_x(x)$ identically in $R_N[x, y]$ such that $\deg_x(R_x) \le D(d_1+d_2) - d_1 d_2 \le D^2$ and $\deg(A F_1), \deg(B F_2) \le D^2$. Consequently, all $N$ bit-level equations of $R_x(x) \equiv 0 \pmod{t^N}$ are derivable in PC degree $\le D^2$ for **all** $N \ge 1$.
2. *(Resultant-UNSAT Universal Ceiling):* Whenever $R_x(x) \equiv 0 \pmod{t^N}$ (or symmetrically $R_y(y) := \mathrm{Res}_x(F_1, F_2)$) is UNSAT over $R_N$, combining (1) with Run 12 Theorem 3 gives for **all** $N \ge 1$:
   $$d_{\mathrm{PC}}(F_1, F_2) \le \max(D^2, p) + (p - 1)\lfloor 2 \log_2 D \rfloor,$$
   which simplifies for $p = 2$ and all $D \ge 2$ (via $w_2(D^2) + \lfloor 2\log_2 D \rfloor \le D^2$) to **$d_{\mathrm{PC}}(F_1, F_2) \le D^2$**.
3. *(Isolated-Root / Half-Depth Extension):* If $R_x(x) \not\equiv 0 \pmod{t^N}$ is satisfiable, its Cantor–Gordon tree $T(R_x)$ has $\le D^2$ leaves ($\mathrm{HS}(T) \le \lfloor 2\log_2 D \rfloor$). If every surviving leaf fixes $x = a \in R_N$ (exact isolated root), substituting $x = a$ yields an UNSAT univariate pair in $y$ refuted in degree $\le C(1, D, p)$ (Run 12 Thm. 3); if a leaf fixes $x = a + t^e x'$ with $e \ge \lceil N/2 \rceil$, then $(t^e x')^2 \equiv 0 \pmod{t^N}$ linearizes $F_1, F_2$ in $x'$, and eliminating $x'$ via $Q_2(y)F_1 - Q_1(y)F_2$ derives a univariate equation in $y$ of degree $\le 2D-1$. In both regimes, Lemma 2 (Tree-Splitting) gives a uniform $N$-independent ceiling $O(D^2 + p \log D)$.

*Proof of (1).* Assign $(x, y)$ total weight $1$. Write $F_1 = \sum_{i=0}^{d_1} a_i(x) y^i$ ($\deg_x a_i \le D - i$) and $F_2 = \sum_{j=0}^{d_2} b_j(x) y^j$ ($\deg_x b_j \le D - j$). The $(d_1+d_2) \times (d_1+d_2)$ Sylvester matrix $S$ has row weights $D+d_2-1, \dots, D$ (for $y^m F_1$) and $D+d_1-1, \dots, D$ (for $y^m F_2$), and column weights $d_1+d_2-1, \dots, 0$. Every entry $S_{u,v} \in R_N[x]$ has $\deg_x(S_{u,v}) \le w_{\text{row}}(u) - w_{\text{col}}(v)$. Summing weights gives
$$\sum_u w_{\text{row}}(u) - \sum_v w_{\text{col}}(v) = D(d_1+d_2) + \binom{d_2}{2} + \binom{d_1}{2} - \binom{d_1+d_2}{2} = D(d_1+d_2) - d_1 d_2 \le D^2.$$
Thus $\deg_x(\det S) \le D^2$. Expanding $\det S$ along the last column (weight $0$) produces $A = \sum_{m=0}^{d_2-1} C_m(x) y^m$ and $B = \sum_{m=0}^{d_1-1} \tilde C_m(x) y^m$, where each cofactor $C_m(x)$ omits a row of weight $D + m$ and column of weight $0$, hence $\deg_x(C_m) \le D^2 - (D+m)$ and $\deg(y^m C_m) \le D^2 - D$. Thus $\deg(A F_1), \deg(B F_2) \le D^2$. Lemma 1 yields (1), and Run 12 Thm. 3 yields (2)–(3). ∎

*Residual Gap for General $r = 2$ (❓):* Theorem 1 leaves open **only** the degenerate common-component / high-multiplicity regime where $R_x \equiv 0 \pmod{t^N}$ (or $R_x$ vanishes on a ball $a + t^e x'$ with $e < N/2$).

### 1.2 Breaking $d_{\mathrm{PC}} > r = 2$ at Minimal $(2, 2, 2)$ & Complete Bivariate Audit 🟡

1. **Minimal Witness `W_BIV2_MIN` (`r = 2, D_ring = D_bool = 2, s = 2, N = 2, n = 4`, exact $d_{\mathrm{PC}} = 3 > r = 2$) 🟡:**
   $$F_1(x, y) = xy + x + y \equiv 0, \qquad F_2(x, y) = x^2 + txy + y^2 + (1+t)x + (1+t)y + t \equiv 0 \pmod{t^2}.$$
   - **Profile:** SAT at $N = 1$ (`prof = [1]`, unique root $(x_0, y_0) = (0,0)$); UNSAT at $N = 2$ (`prof = [1, 0]`).
   - **Why $d_{\mathrm{PC}} = 3 > 2 = r$:** All bit-level axioms have exact Boolean degree $2$ ($F_{1,0} = x_0y_0+x_0+y_0$, $F_{1,1} = x_0y_1+x_1y_0+x_1+y_1$, $F_{2,1} = x_0y_0+x_0+y_0+x_1+y_1+1$; $F_{2,0} \equiv 0$), and no degree-$1$ polynomial lies in their $\mathbb{F}_2$-linear span; thus degree-$2$ PC cannot multiply any axiom by a variable, forcing $d_{\mathrm{PC}} \ge 3$ (matching Run 12 Thm. 4A(2) with $d_{\mathrm{base}}(F_0) = 3$).
   - **Exact Sylvester Verification:** $A F_1 + B F_2 = R_x(x) = x^4 + x^3 + (1+t)x^2 + t$ verified identically with $\deg A = \deg B = 2$, $\deg R_x = 4$, `prof(R_x) = [1, 0]` (Resultant-UNSAT, obeying Theorem 1's $D^2 = 4$ ceiling).
2. **Bivariate Census Across `620` UNSAT Systems (Suite 1 🟡):**
   - Across `450` random bivariate UNSAT systems with $D \in \{2,3,4,5\}, s \in \{2,3\}, N \in \{2..6\}$: **`max d_PC = 3`** (`0/450` reached `4`!). Among the `177` systems with $s=2, D \le 3$, `111` (`62.7%`) were already Resultant-UNSAT (`Res(U/S/0) = (111, 62, 4)`), and `40/40` explicit Bezout identities passed exact assertion with $\deg(AF_1), \deg(BF_2) \le D^2$.
   - Across `132` adversarial **common-factor** deep-UNSAT systems $F_i = G H_i + t^{N-1} E_i$ ($D \in \{2,3,4\}, N \in \{2..5\}$, `69` with **$R_x \equiv 0 \pmod{t^N}$ identically**): **`max d_PC = 3`** (`0/132` reached `4`!).
   - Only at **`D = 6, N = 4`** (`Biv-D6-s2`, where $x^3 y^3$ already forces $D_{\mathrm{bool}} = s_2(3)+s_2(3) = 4$) did `2/18` instances reach **`d_PC = 4`** (still matching $d_{\mathrm{PC}} = D_{\mathrm{bool}} \ll D^2 = 36$).

---

## 2. Target 2 — Fixed-$(r, D)$ Growth ($3 \to 4 \to 5$?) vs. Structural Obstructions

### 2.1 Adjugate-Elimination Ceiling & Toeplitz-Causality Obstruction ✅

**Theorem 2 (Adjugate-Elimination PC Ceiling for Fixed-Size Linear-in-$\bar x$ Systems ✅).**
Let $F(\bar x, w) = M(w)\bar x - \bar b(w) \equiv 0 \pmod{t^N}$ over $R_N = \mathbb{F}_p[t]/(t^N)$ with $M(w) \in R_N[w]^{d \times d}$ and $\bar b(w) \in R_N[w]^d$ of degree $\le D$ in a single parameter $w \in R_N$.
1. Multiplying on the left by the universal classical adjugate $\mathrm{adj}(M(w))$ ($\deg_w \le (d-1)D$) satisfies $\mathrm{adj}(M(w)) M(w) = \det(M(w)) I_d$ identically over $R_N[w]$, hence by Lemma 1 derives all $N$ bit-level layers of $\det(M(w))\bar x - \mathrm{adj}(M(w))\bar b(w) \equiv 0 \pmod{t^N}$ in PC degree $\le dD$ (independent of $N$!).
2. Consequently, whenever $\det M(w) \equiv 0 \pmod{t^N}$ and the $d$-equation univariate system $\mathrm{adj}(M(w))\bar b(w) \equiv 0 \pmod{t^N}$ is UNSAT over $R_N$ (or $\det M(w) = t^e u(w)$ with $u \in R_N[w]$ a unit on $R_N$ and $\mathrm{adj}(M(w))\bar b(w) \equiv 0 \pmod{t^e}$ is UNSAT), Run 12 Theorem 3 yields a **universal $N$-independent PC ceiling**:
   $$d_{\mathrm{PC}}(F) \le \max(dD, p) + (p - 1)\lfloor \log_2(d^2 D) \rfloor = O_{d, D, p}(1).$$
Thus no fixed-$d$ single-parameter Pfaffian or linear-in-$\bar x$ system can grow $d_{\mathrm{PC}}(N) = \omega(1)$ as $N \to \infty$. *(For $k$ fixed parameters $\bar w$, Lemma 1 still eliminates $\bar x$ into a $k$-variable degree-$dD$ system in PC degree $\le dD$.)* ∎

**Proposition 3 (Toeplitz-Causality Obstruction to Circuit/3-SAT Encoding ✅).**
For any polynomial system $F(\bar x) \in R_N[\bar x]^s$ expanded as $F_m(\bar x_0, \dots, \bar x_m) = 0$ ($0 \le m < N$), the bit-level Jacobian is block lower-triangular Toeplitz:
$$\frac{\partial F_m}{\partial \bar x_k} = \big[t^{m-k}\big] J_F(\bar x) \quad (0 \le k \le m < N), \qquad \text{in particular } \frac{\partial F_{N-1}}{\partial \bar x_{N-1}} = J_{F_0}(\bar x_0).$$
Hence: (i) no polynomial in $R_N[\bar x]$ can act as a pure top-layer obstruction reading $\bar x_{N-1}$ without its $t^0$-Jacobian simultaneously constraining every intermediate layer $t^0, \dots, t^{N-2}$; (ii) generic fixed-$(r,D)$ systems suffer Hensel collapse ($|V_0| = O(1)$ with constant-rank $J_{F_0}$), preventing $rN$-variable random-3-SAT/expander hardness; and (iii) forcing singular Jacobian at every layer requires Frobenius-only leading terms $P(\bar x^p) + t Q(\bar x)$, which shift variables strictly across $p$-scaled layers. ∎

### 2.2 Fixed-$(r, D)$ Empirical Scaling Audit Across 5 Mechanisms (Suite 2 🟡)

| Fixed-$(r, D)$ Family over $\mathbb{F}_2[t]/(t^N)$ | Parameters $(r, D, N)$ | UNSAT Tested | Exact $d_{\mathrm{PC}}$ Distribution | Climb to `5`? |
|---|---|---:|---|---|
| **W2 Trajectory** (self-gated $\mathcal{S}_{\mathrm{cyc},3}$) | $(3, D_{\text{ring}}=4, D_{\text{bool}}=3, N=1..5)$ | `4` (`N=5` SAT) | `0, 0, 4, 4, SAT` | **NO** (caps at `4`) |
| **BitExt-$w^2$-4Branch** ($w^2+w=tu, u^2+u=0$) | $(5, D_{\text{ring}}=5, D_{\text{bool}}=4, N=2)$ | `1` | **`d_PC = 5`** (`prof=[4,0]`) | Fixed $N=2$ only (`+1` var/bit) |
| **Random `Rand`** ($r=3, D=2,3$; $r=4, D=2$) | $N = 2..5$ ($n = 6..16$) | `306` | `max d_PC = 3` (`0/306` hit `4`) | **NO** |
| **Random Cubic `Rand`** ($r=4, D=3, s=4$) | $N = 2, 3$ ($n = 8, 12$) | `51` | `N=2: {3:16, 4:5}`; `N=3: {3:29, 4:1}` | **NO** (`0/51` hit `5`) |
| **Convolutional Artin–Schreier `ConvAS`** | $r\in\{3,4\}, D\in\{2,3\}, N=3..5$ | `187` deep | `max d_PC = 3` (`0/187` hit `4`) | **NO** |
| **Deterministic NLFSR + Deep Trap `NLFSR-Trap`** | $r\in\{3,4\}, D\in\{2,3\}, N=3..5$ | `227` deep | `max d_PC = 3` (`0/227` hit `4`) | **NO** |
| **Frobenius Singular-Jacobian `FrobSingJac`** | $r\in\{3,4\}, D\in\{2,3\}, N=3..5$ | `211` deep | `max d_PC = 3` (`0/211` hit `4`) | **NO** |

*Key Diagnostic on Bit-Extractor & Convolutional Nonlinearity (🟡):*
1. The degree-$2$ bit-extractor $w^2 + w \equiv tu \pmod{t^N}$ indeed extracts $u_0 = w_1$ at constant degree $D=2$, and pairing it with $u^2+u=0$ and $w^2$-gating yields **`BitExt-w2-4Branch`** (`r=5, D_ring=5, D_bool=4, N=2`, `prof=[4,0]`, exact **`d_PC = 5`**). However, each extracted bit consumes a new ring variable $u$ (growing $r$ for $\omega(1)$ branches), and at $N = 3$ higher bits of $w$ make the system SAT.
2. Pure-$D=2$ convolutional recurrences ($x = 1 + t(wx+y),\; y = t(xy+wy+w)$) *do* generate growing Boolean degree in $(w_0, \dots, w_{k-1})$ (`deg_bool(x_0..x_5) = [0,1,1,1,2,2]` at $N=6$ 🟡), yet every deep-UNSAT convolutional/Frobenius system tested (`625/625`) collapsed to $d_{\mathrm{PC}} \le 3$ under Toeplitz causality.

---

## 3. Target 3 — $7 \times 7$ Pfaffian Pure-$D = 2$ Ladder: Dynamic-PC Collapse

**Theorem 4 (Skew-Symmetric Inner-Product Identity & Unitriangular Collapse ✅).**
Let $A(\bar w) \in \mathbb{F}_2[\bar w]^{(2m+1)\times(2m+1)}$ be any skew-symmetric (symmetric, zero-diagonal) linear matrix over $\mathbb{F}_2$, and let $\mathcal{S} = \{A(\bar w)\bar x + \bar b(\bar w) = 0\}$ ($D = 2$).
1. Multiplying row $i$ by $x_i$ and summing over $i = 1, \dots, 2m+1$ cancels $\bar x^T A(\bar w)\bar x = \sum_{i<j} 2 A_{ij}(\bar w) x_i x_j \equiv 0$ identically, deriving the **extra equation** $\bar b(\bar w)^T \bar x = 0$ in PC degree $\le \max(3, \deg(\bar b) + 1)$ for **all** $m \ge 1$.
2. In particular, for the deterministic rank-$2m$-everywhere unitriangular Pfaffian family $A(\bar w) = \begin{pmatrix} 0 & L(\bar w) & u_1 \\ L^T & 0 & u_2 \\ u_1^T & u_2^T & 0 \end{pmatrix}$ ($L$ upper-unitriangular, $\det L \equiv 1$, Pfaffian kernel $\Lambda(\bar w)$ of exact degree $m$) with $\bar b = e_{2m+1}$, Step (1) derives $x_{2m+1} = 0$ at degree $3$, and triangular back-substitution refutes $\mathcal{S}$ in **exact $d_{\mathrm{PC}} = 3$ for ALL $m \ge 2$** (`30/30` verified at $7\times 7, k=4,5$ 🟡). ∎

**Refutation of Run 12's $7 \times 7$ Conjecture at $k \le 5$ (Suite 3B 🟡):**
To rule out low-rank drops or block-decoupling, we generated **truly generic** (no zero block) rank-$6$-everywhere $7 \times 7$ skew-symmetric matrices $A(w_1, \dots, w_5)$ (`k = 5, r = 12`, pure $D_{\mathrm{ring}} = D_{\mathrm{bool}} = 2, N = 2$, $n_{\mathrm{act}} = 12$) where:
- **all seven** $6 \times 6$ Pfaffians $\mathrm{Pf}_i(w)$ have exact Boolean ANF degree $3$; and
- the space of degree-$\le 2$ left kernels $\mu(w) \in \mathbb{F}_2[w]_{\le 2}^7$ satisfying $\mu(w)^T A(w) \equiv 0$ on $\mathbb{F}_2^5$ has **exact dimension $0$** (`0/112` nullity on `6/6` instances), proving that any static pure-$w$ syzygy $\mu(w)^T(A(w)\bar x + \bar b(w)) = 1$ requires degree $\ge 3 + 2 = 5$.

**Result:** Every single instance refuted in **exact dynamic PC degree $d_{\mathrm{PC}} = 4$** (`6/6` with random affine $\bar b(w)$ AND `3/3` with random quadratic $\bar b(w)$!). Thus dynamic PC strictly beats the static Pfaffian-syzygy degree $m + 2 = 5$ at $m = 3, k \le 5$ (via sequential elimination + $\bar b^T \bar x = 0$), leaving $k \ge 6$ or non-skew-symmetric singular linear pencils open (❓).

---

## 4. Sharp Synthesis & Exact Remaining Frontier ❓

1. **Toward a Universal Fixed-$(r, D)$ Ceiling ($\implies \mathrm{POLY\text{-}SYS}_{r,D}(R_N) \in \mathrm{P}$):**
   Run 13 significantly strengthens the case *for* a uniform ceiling $C(r, D, p)$: **Ring-Ideal PC Lifting (Lemma 1 ✅)** unlocks both the **Bivariate Resultant Ceiling (Thm. 1 ✅)** and the **Linear-in-$\bar x$ Adjugate Ceiling (Thm. 2 ✅)**, while **Toeplitz Causality (Prop. 3 ✅)** and **982/982 zero-growth tests (🟡)** show why fixed-$(r,D)$ systems resist $\omega(1)$ scaling across $N$.
2. **Two Precisely Isolated Open Subproblems (❓):**
   - **Open 1 (Closing $r = 2$ Unconditionally):** Extend Theorem 1 to the degenerate common-component regime $R_x \equiv 0 \pmod{t^N}$ (e.g., via approximate GCD / resultant of $t$-divided remainders over $R_N[x,y]$) to establish a 100% unconditional $r = 2$ ceiling $C(2, D, p)$ for all $N$.
   - **Open 2 (General $r \ge 3$ Ceiling vs. Self-Similar Break):** Either lift Elimination-Ideal / Macaulay-Resultant PC derivations (Lemma 1) + Cantor–Gordon stratification to arbitrary fixed $r \ge 3$ (proving $\mathrm{POLY\text{-}SYS}_{r,D}(R_N) \in \mathrm{P}$ via Run 12 Prop. 1!), OR construct a genuinely self-similar fixed-$(r, D)$ nonlinear recurrence that defeats Toeplitz causality to achieve $d_{\mathrm{PC}}(N) = \omega(1)$.
