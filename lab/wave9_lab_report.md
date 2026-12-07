# Wave 9 Computational Falsification Lab Report (`py-lab-w4`)

**Execution Rule:** Every script executed cleanly with exit code `0` and zero warnings under `/opt/homebrew/bin/python3 -W error`. Zero floats — 100% exact `int`, $\mathbb{F}_p$, `fractions.Fraction`, `Q23` ($\mathbb{Q}(\sqrt{2}, \sqrt{3})$), `HahnElem`, and `Hahn23Elem` arithmetic.

**Artifacts & Reproducible Logs:**
- [probe_9a_wild_surfaces.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_9a_wild_surfaces.py) $\to$ [probe_9a_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_9a_output.txt)
- [probe_9b_c2_cubics.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_9b_c2_cubics.py) $\to$ [probe_9b_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_9b_output.txt)

---

## Summary Table of Wave-9 Verdicts

| Probe | Target / Hypothesis | Exact Computational Verdict | Structural Consequence |
| :--- | :--- | :--- | :--- |
| **`[9A-1]`** | Naive Jacobian-Margin Truncation into $H_N$ on $a_{\sqrt{2}}$ ($M = 2$, $2M = 4$) | **KILLED** ($w_c(a_{\sqrt{2}} - a_{\mathrm{trunc}, K}) = q_{K+1} < \sqrt{2} \ll 4$ for $K = 1\dots 5$) | Confirms `#92`/`#93` `Lemma 9A.1`: Obstruction 8A-I survives $H_N$-truncation unless $2 w_c(X Z) > 4 - \sqrt{2}$. |
| **`[9A-2]`** | $S_{\mathrm{wild}}^{(2)}: X^2 + t Y^2 + (t + s_0 X^2) Z^2 + s^2(X Y + Z + a_0) = 0$ | **COMPLETELY COLLAPSED** ($\forall (s_0, a_0) \in H^2$) | $(0, a_0, a_0)$ is an exact smooth $H$-point ($\nabla F = (s^2 a_0, 0, s^2) \neq 0$); wild blow-up slides 6/6 Pell convergents for $X \neq 0$. |
| **`[9A-3]`** | $S_{\mathrm{wild}, 2}^{(2)}: X^2 + t Y^2 + t(1+X^2) Z^2 + s(Z^4+Z^2+a_0) + s^2(X Y + Z) = 0$ | **COMPLETELY COLLAPSED** (0D quintic sublocus + `#98` smooth $H$-curve $\forall a_0 \in H$) | Exact identity $F(s^{1/2}U(Z), Z + s^{1/2}V(Z), Z) \equiv s^2 G(Z)$ gives sufficient smooth $H$-points ($\Leftarrow$) across all integral $a_0$ & all 4 tested regimes (+ 6/6 Pell sliding); full unconditional $H$-rationality $\forall a_0 \in H$ verified via `#98` `Prop. WS-2.1(2)`'s smooth $H$-curve at $Z = s^{-2}$. |
| **`[9A-4]`** | Char-2 surjectivity vs. Char-3 wild replacement $S_{\mathrm{wild, hard}}^{(3)}$ | **VERIFIED** ($\lambda_2 \equiv 1 \neq 0$ on $Z^3 + t^2$) | Char-2 $U^2 + t V^2$ is surjective on $H$; char-3 $S_{\mathrm{wild, hard}}^{(3)}$ blocks all $s$-integral blow-ups, forcing negative $w_c$ where $a_{\sqrt{2}} X^3 Z^3$ fires. |
| **`[9B-1]`** | `Theorem 9B.1` (`#92`/`#93`) + `#94` $\Phi_F$ polarization ($p = 2, 3$) | **VERIFIED END-TO-END** (3 $\mathbb{Q}$-cosets, $r_7 - r_9 = +1/3$) | 6/6 rational face $\mathbf{q} \in P \cap \mathbb{Q}^{10}$ match $\bar F_{\mathbf{r}}$; $D(u)$ splits mixed vertex ($\det_{\mathrm{Vand}} \neq 0$); $b'_9 = b_9 - t s^{+1/3} b_7$ eliminates $Z_9$ & enlarges $\widetilde{U}$ (wrong sign $s^{-1/3}$ explodes to $\mu = -2/3$); `#94` $\Phi_F$ holds literally in $p = 2, 3$. |
| **`[9B-1b]`** | Smooth $10$-var cubics with $a_{\sqrt{2}}$ & fractional weights ($p = 2, 3$) | **VERIFIED** (exact $H^{10}$ zeros mod $s^8$) | Exact $s^{-1/6}$ rescaling + Bourbaki–Hensel–Newton lift ($w_c(X_0 - 1) = 2/3$ for $p = 2, 3$). |
| **`[9B-2]`** | Singular & $\mathrm{SL}_{10}$-unstable $10$-var cubics ($p = 2, 3$) | **ALL 4 CLASSES VERIFIED** + `#94` char-3 $w_c$-orthogonality | Secant line $\mathbb{P}^1(H)$ ($p=3$), forced linear factor ($p=2$), deg-3 purely inseparable $L_1 \neq 0$ & $L_k = 0$ with maximal 7-var anisotropic $C_7$, and 1-PS $\mathbb{P}^3(H)$. |
| **`[9B-3a–c]`** | $C_2(4)$ ($17$-var quartics, $p = 2$): $G_{16}$ base & wild cascades | **16/16 SHARP BASE** + wild cascades defeated | $N_4$ verified $15/15$ nonzero on $\mathbb{F}_2^4 \setminus \{0\}$; $F_{\mathrm{sq}, 17}$ solved via $\sum s^{k/4}$; $F_{\mathrm{wild}, 17}$ with $a_{\sqrt{2}}$ solved on block $b = 1$ via $\mathrm{Tr}(\alpha^3) = 1$. |
| **`[9B-3d]`** | **Zorn-Maximal-Hull Stall Counterexample** for $C_2(4)$ ($d = 4, p = 2$) | **PROVED & VERIFIED** on $F_{\mathrm{Zorn\text{-}stall}} = Q_{17}^2 + s G_{16} + s^2 X_{17}^4$ | $\Lambda_0 = \mathcal{O}_H^{17}$ is **already strictly Zorn-maximal** in $\mathcal{M}_{\mathrm{hull}}(H)$ and $\mathcal{M}_{\mathrm{hull}}(H_{\mathbb{R}})$ with $V(\bar F_{\mathbf{0}}) = \{0\}$ and $\nabla \bar F_{\mathbf{0}} \equiv 0$, stalling `Theorem 9B.1`/`#94` dead — yet exact $H$-zero exists and non-hull $\mathrm{SL}_{17}$ scaling $(-1/4, +1/4, +1/4, -1/4)$ creates a smooth $K_0$-zero! |

---

## Section 1 — Probe 9A: Wild-Multiplicity Surfaces & Jacobian-Margin Lab (`probe_9a_wild_surfaces.py`)

### 1.1 `[9A-1]` Lethal Catch on Naive Jacobian-Margin Truncation (Confirms `#92`/`#93` `Lemma 9A.1`)
On $S_{\mathrm{wild}}^{(2)}$ with $s_0 = t + a_{\sqrt{2}}$, $a_{\sqrt{2}} = \sum_{k=1}^\infty t^k s^{q_k}$ ($q_k \nearrow \sqrt{2}$ along left Pell convergents $1, 7/5, 41/29, 239/169, 1393/985, 8119/5741$), the Jacobian margin is $M = w_c(\nabla F) = 2$. By Bourbaki–Hensel–Newton (**Bourbaki, *Commutative Algebra* Ch. III §4.5 Cor. 2**; note Elkik 1973 assumes Noetherian Henselian pairs), lifting from a truncation $F_{\mathrm{trunc}}$ requires $w_c(F - F_{\mathrm{trunc}}) > 2 M = 4$.

However, for **every** finite prefix truncation $a_{\mathrm{trunc}, K} \in H_N = K_0((s^{1/N}))$, exact `HahnElem` subtraction gives:
$$w_c(a_{\sqrt{2}} - a_{\mathrm{trunc}, K}) = q_{K+1} \in \Big\{\tfrac{7}{5},\; \tfrac{41}{29},\; \tfrac{239}{169},\; \tfrac{1393}{985},\; \tfrac{8119}{5741}\Big\} < \sqrt{2} \ll 4 = 2M.$$
Truncating past $w_c > 2M + 1 = 5$ leaves **all infinitely many** terms of $a_{\sqrt{2}}$ untouched (never landing in any Noetherian $H_N$), and finite $H_N$-truncation only clears $2M = 4$ when the multiplying monomial satisfies $2 w_c(X Z) > 4 - \sqrt{2}$, i.e., $w_c(X Z) > 2 - \sqrt{2}/2 \approx 1.293$.

### 1.2 `[9A-2]` Complete Collapse of $S_{\mathrm{wild}}^{(2)}$
For $S_{\mathrm{wild}}^{(2)}: X^2 + t Y^2 + (t + s_0 X^2) Z^2 + s^2(X Y + Z + a_0) = 0$:
1. **Unconditional Exact Smooth $H$-Point:** Setting $(X, Y, Z) = (0, a_0, a_0)$ gives $t a_0^2 + t a_0^2 + s^2(a_0 + a_0) = 0$ with $\nabla F(0, a_0, a_0) = (s^2 a_0, 0, s^2) \neq 0$ for **every** $(s_0, a_0) \in H^2$ (verified exact `0` across accumulating-support $a_{\sqrt{2}}$, unit+accumulating $1 + t + a_{\sqrt{2}}$, and negative-$v_s$ $s^{-3} t^{-1} + s^{-1} t$).
2. **Non-Zero-$X$ Wild Blow-Up & Irrational Sliding:** Substituting $X = s U, Y = Z + s V$ divides out $s^2$ cleanly, yielding $\partial_Z \widetilde{F} = 1 + s U \in \mathcal{O}_{H, w_c}^\times$. We constructed a genuine non-zero-$X$ irrational-cut point in $S_{\mathrm{wild}}^{(2)}(H_{\sqrt{2}})$ ($U = s^{\sqrt{2}}$, $w_c(X) = 1 + \sqrt{2}$, verified mod $s^8$) and slid **6/6** Pell convergents ($7/5, 41/29, 239/169, 577/408, 99/70, 17/12$) to exact smooth $H$-points.

### 1.3 `[9A-3]` 0D Quintic Sublocus & Unconditional Smooth $H$-Curve on $S_{\mathrm{wild}, 2}^{(2)}$
For $S_{\mathrm{wild}, 2}^{(2)}: X^2 + t Y^2 + t(1 + X^2) Z^2 + s(Z^4 + Z^2 + a_0) + s^2(X Y + Z) = 0$:
Because $[H : H^2] = 2$ ($H = H^2 \oplus t H^2$), decompose any $a_0 = \lambda_0^2 + t \lambda_1^2 \in H$ and set:
$$U(Z) = \lambda_0 + Z^2 + Z, \quad V(Z) = \lambda_1 + U(Z) Z, \quad X = s^{1/2} U(Z), \quad Y = Z + s^{1/2} V(Z).$$
Exact symbolic `HahnElem` evaluation verifies the **literal identity**:
$$F\big(s^{1/2} U(Z),\, Z + s^{1/2} V(Z),\, Z\big) \equiv s^2 \big(Z + s^{1/2} U(Z) Z + s U(Z) V(Z)\big) =: s^2 G(Z).$$
This cuts out the **0-dimensional** quintic sublocus $G(Z) = 0$ inside $S_{\mathrm{wild}, 2}^{(2)}$, supplying an unconditional **sufficient** ($\Leftarrow$) smooth $H$-point whenever $G$ has an $H$-root (in particular for **all** integral $a_0 \in \mathcal{O}_{H, w_c}$ by Hensel's Lemma, plus all 4 regimes below; note that general $H_{\mathbb{R}}$-points can also cancel an $s^1$-residual against $s^2(X Y + Z)$, so $G(Z) = 0$ alone is a sufficient slice rather than an equivalence). **Full unconditional $H$-rationality for EVERY $a_0 \in H$** (including arbitrary negative $w_c$ and accumulating support) is provided by `#98` `Prop. WS-2.1(2)`'s smooth $H$-rational curve at $Z = s^{-2}$ ($R = 1 + t s^{-4} + s^{-7} + s^{-3} + s a_0$, $X = t s^{-2} u + s^{-2} R u^{-1}$, $Y = u + s^{-2} X$, $\forall u \in H^\times$), which we likewise verified to vanish **identically** in exact `HahnElem` arithmetic across $a_{\sqrt{2}}$, $a_{\sqrt{2}} + t s^{-1}$, and $t^{-1} s^{-5} + a_{\sqrt{2}}$. We further verified on the $G(Z) = 0$ sublocus:
- **All 4 regimes of $a_0 \in H$:**
  - (i) Integral accumulating $a_0 = 1 + t + a_{\sqrt{2}}$: Hensel-lifted smooth $H$-point ($w_c(Z) = 1$, mod $s^6$).
  - (ii) Critical $w_c(a_0) = -1$: exact smooth point $(1, 1, 1)$ at $a_0 = s^{-1}(1+t)$, and Hensel-lifted smooth point ($w_c(Z - 1) = 1/4$, mod $s^5$) at perturbed $a_0 = s^{-1}(1+t) + t s^{-1/2}$.
  - (iii) Deeply negative $a_0 = s^{-4}(1+t)$: $\lambda_0 = \lambda_1 = s^{-2}$, $G'(1) \equiv s^{-3}$, Hensel-lifted smooth point ($w_c(Z - 1) = 3/2$, mod $s^4$).
  - (iv) Pure-$t$ negative $a_0 = t s^{-1}$: exact point $(0, 1, 0)$.
- **Irrational point & 6/6 Pell sliding:** Constructed a genuine irrational point in $S_{\mathrm{wild}, 2}^{(2)}(H_{\sqrt{2}})$ ($w_c(Z) = 1$, first irrational support exponent $2\sqrt{2}$, mod $s^8$) and slid **6/6** Pell convergents into exact smooth $H$-points.

### 1.4 `[9A-4]` Structural Char-2 Surjectivity vs. Char-3 Wild Replacement
Both char-2 wild surfaces collapse after 1 blow-up because $U^2 + t V^2$ is **surjective** on $H$ (and $K_0$). In char $3$, $U^3 + t V^3$ misses $t^2 H^3$ (codimension $1/3$):
- On $S_{\mathrm{wild}}^{(3)}$ with $Z^2 + t^2$, $Z = 1 + t^2$ still lands in $H^3 + t H^3$ since $Z^2 + t^2 = 1 + t^4 = 1^3 + t \cdot t^3$.
- Replacing $Z^2 + t^2$ by $Z^3 + t^2$ gives $S_{\mathrm{wild, hard}}^{(3)}: X^3 + t Y^3 + (t + s_0 X^3) Z^3 + s^3(X Y + Z^3 + t^2) = 0$, whose $s$-integral blow-up residue $(U + Z)^3 + t(V + U Z)^3 + t^2 \equiv 0$ satisfies $\lambda_2 \equiv 1 \neq 0$ identically in $K_0 = \mathbb{F}_3((t))$, blocking **all** $s$-integral blow-ups and forcing any solution into negative $w_c$ where $a_{\sqrt{2}} X^3 Z^3$ activates.

---

## Section 2 — Probe 9B: $C_2(3)$ (10-Var Cubics) & $C_2(4)$ (17-Var Quartics) Lab (`probe_9b_c2_cubics.py`)

### 2.1 `[9B-1]` End-to-End Verification of `Theorem 9B.1` (`#92`/`#93`) & `#94` $\Phi_F$ Polarization
For both $p = 2$ and $p = 3$, we constructed a smooth-perturbed 10-variable cubic $F \in H[X_0 \dots X_9]$ (including accumulating-support $a_{\sqrt{2}}$ cross-terms) evaluated at irrational log-radii $\mathbf{r} \in \mathbb{R}^{10}$ spanning **3 distinct $\mathbb{Q}$-cosets** with a **non-zero** intra-coset rational offset $r_7 - r_9 = +1/3$:
- $C_0 = \mathbb{Q}$: $r_0 = r_1 = r_2 = 0,\; r_3 = 1/3$,
- $C_1 = \sqrt{2} + \mathbb{Q}$: $r_4 = r_5 = \sqrt{2},\; r_6 = \sqrt{2} + 1/2$,
- $C_2 = -2\sqrt{2} + \mathbb{Q}$: $r_7 = -2\sqrt{2} + 1/3,\; r_8 = -2\sqrt{2} + 2/3,\; r_9 = -2\sqrt{2}$,
with leading form $\bar F_{\mathbf{r}} = (Y_0 + t Y_1)^3 + t Y_2^3 + (Y_4 + Y_5)^2 (Y_7 + t Y_9)$ (achieved via $(X_4 + X_5)^2 (s^{-1/3} X_7 + t X_9)$).

Exact `Q23`/`HahnElem` assertions verified all 5 pillars of `Theorem 9B.1` + `#94`:
1. **Rational Face Preservation:** Replacing $\sqrt{2}$ by **6/6** rational Pell convergents $q \in \mathrm{relint}(P) \cap \mathbb{Q}^{10}$ produces **literally identical** $\bar F_{\mathbf{q}} \equiv \bar F_{\mathbf{r}}$ ($\mu_{\min} = 0$).
2. **Diagonal Torus Invariance & Mixed-Vertex Splitting:** $D(u) = \mathrm{diag}(1,1,1,1,\; u,u,u,\; u^{-2},u^{-2},u^{-2})$ leaves $\bar F_{\mathbf{r}}$ identically invariant for $u \in \{1, t, t^2\} \subset K_0^\times$ with $\det_{\mathrm{Vand}}(1, t, t^{-2}) \neq 0$, splitting the 3-coset mixed cone vertex $v = v^{(0)} + v^{(1)} + v^{(2)}$ cleanly into single-coset vertices $v^{(j)} \in V(\bar F_{\mathbf{r}})$.
3. **Exact Single-Coset Sign Check (`#93`/`#94`) & Strict Ball Enlargement:** For $\widetilde{U} = \{\sum y_i b_i : w_c(y_i) \ge r_i\}$ (equivalently $\|b_i\|_{\widetilde{U}} = e^{+r_i}$), the update $b'_9 = b_9 - t s^{r_7 - r_9} b_7 = b_9 - t s^{+1/3} b_7 \in H^{10}$ eliminates $Z_9$ **identically** from $\bar F'_{\mathbf{r}}$ and strictly enlarges $\widetilde{U}$ via $r_9 \mapsto r_9 - 1/4$ while keeping $\mu_{\min} = 0$. By contrast, the reversed sign $s^{r_9 - r_7} = s^{-1/3}$ explodes to $\mu_{\min} = -2/3 < 0$!
4. **Universal Polarization Identity (`#94`):** Verified literally in $H[X_0 \dots X_9]$ for both $p = 2, 3$ (zero factors of $1/2$!):
   $$F(a x + b v) = a^3 F(x) + a^2 b\,\Phi_F(v)(x) + a b^2\,\Phi_F(x)(v) + b^3 F(v).$$
5. **Smooth Fractional-Weight Cubics with $a_{\sqrt{2}}$ (`[9B-1b]`):** $F = E_t(X_0..X_2) + s^{1/2} E_t(X_3..X_5) + s^{3/4} E_t(X_6..X_8) + s^{5/6} X_9^3 + a_{\sqrt{2}}(\text{cross-terms})$ rescaled via $s^{-1/6} \in H$ and lifted by exact Hensel–Newton to $H^{10}$-zeros mod $s^8$ ($w_c(X_0 - 1) = 2/3$ for both $p = 2, 3$).

### 2.2 `[9B-2]` Singular & $\mathrm{SL}_{10}$-Unstable 10-Variable Cubics (Mission C2-1 Part A Stress Tests)
All 4 singular/unstable geometry classes over $H$ (with $a_{\sqrt{2}}$ perturbations) were verified:
- **(a) Galois-conjugate singular pair $P_\pm = [\pm i : 1 : 0..0]$ ($p = 3$):** Verified $\nabla F(P_\pm) = 0$ in $H[i]$; secant line $\overline{P_+ P_-} = \mathbb{P}^1(H)$ meets $V$ with multiplicity $\ge 4 > 3$, hence $\mathbb{P}^1(H) \subset V(H)$ identically.
- **(b) Purely inseparable deg-2 singular point $P = [t^{1/2} : 1 : 0..0]$ ($p = 2$):** Forced factorization $(X_0^2 + t X_1^2)(a X_0 + b X_1)$ yields the exact $H$-point $[b : a : 0..0] \in V(H)$ for all $a, b \in H$ (including $a_{\sqrt{2}}$).
- **(c) Purely inseparable deg-3 singular point $P = [t^{2/3} : t^{1/3} : 1 : 0..0]$ ($p = 3$):** Exhaustively verified $\mathbb{F}_{27}/\mathbb{F}_3$ norm $N_3^{(0)}$ is nonzero on **26/26** nonzero $\mathbb{F}_3^3$-vectors. Both subcases $L_1 \neq 0$ (simple root in $X_3$ lifts mod $s^8$, $w_c(X_3 + t) = 7/5$) and $L_1 = L_2 = L_3 = 0$ with maximal 7-var anisotropic $C_7$ + $a_{\sqrt{2}}$ (smooth zero $(-1, 0, 0, 1, 0, U, 0..0)$ via $\partial_{X_5} N_3^{(0)}(1,0,0) = \mathrm{Tr}(\alpha^2) = 2 \neq 0$, lifted mod $s^8$, $w_c(U) = 1$) yield explicit $H^{10}$-zeros. Also verified `#94`'s char-3 $\ker(\Phi_F)$ $w_c$-orthogonality: $w_c(y_0^3 + t y_1^3 + t^2 y_2^3) = 3 \min(w_c(y_0), w_c(y_1), w_c(y_2))$!
- **(d) Strictly $\mathrm{SL}_{10}$-unstable 1-PS cubic ($w = (2,2,2,1,1,1,-1,-1,-3,-4)$):** Every cubic monomial in $X_6 \dots X_9$ has weight $\le -3 < 0$, forcing $\mathbb{P}^3(H) = \{X_0 = \dots = X_5 = 0\} \subset V(H)$.

### 2.3 `[9B-3]` $C_2(4)$ ($17$-Variable Quartics over $H$, $p = 2$) & Breakthrough Zorn-Maximal-Hull Stall Counterexample!
1. **`[9B-3a]` Sharp 16-Variable Anisotropic Base $G_{16}$:** Exhaustively verified $\mathbb{F}_{16}/\mathbb{F}_2$ norm $N_4(x) = 1$ on **15/15** nonzero vectors in $\mathbb{F}_2^4$, confirming $G_{16} = \sum_{b=0}^3 t^b N_4(X_{4b+1}..X_{4b+4})$ is strictly anisotropic over $H$ (sharp $n = 16$ lower bound!), and verified $\partial_{X_4} N_4(1,0,0,0) = \mathrm{Tr}_{\mathbb{F}_{16}/\mathbb{F}_2}(\alpha^3) = 1 \neq 0$.
2. **`[9B-3b]` Wild Pure-Square Cascade ($\nabla \bar F \equiv 0$):** On $F_{\mathrm{sq}, 17} = (\sum_{b=0}^3 Q_4 + X_{17}^2)^2 + s G_{16} + s^2 X_{17}^4$, 4-divisibility of $\mathbb{Q}$ gives the exact analytic $H$-zero $(1, 1, 0..0,\; \sum_{k \ge 0} s^{k/4})$ (verified mod $s^8$).
3. **`[9B-3c]` Non-Pure-Power Wild Cascade with $a_{\sqrt{2}}$ ($\nabla \bar F \equiv 0$):** On $F_{\mathrm{wild}, 17} = (\sum_{b=0}^3 Q_4 + X_{17}^2)^2 + s(G_{16} + a_{\sqrt{2}}(X_1^2 + X_5^2) X_{17}^2 + t X_{17}^4)$, block $b = 0$ is blocked by $W^4 + 1 + t \neq 0$ in $K_0$, yet block $b = 1$ ($X_5 = 1, X_8 = U, X_{17} = 1$) cancels $t + t = 0$ and lifts via $\partial_{X_8} N_4 = \mathrm{Tr}(\alpha^3) = 1$ to an exact $H^{17}$-zero mod $s^8$ ($w_c(U) = 1$).
4. **`[9B-3d]` BREAKTHROUGH OBSTRUCTION FOR $C_2(4)$ — Zorn-Maximal-Hull Stall Counterexample ($d = 4, p = 2$):**
   Consider the 17-variable quartic over $H$ (and $H_{\mathbb{R}}$) at $p = 2$:
   $$F_{\mathrm{Zorn\text{-}stall}}(X_1, \dots, X_{17}) := Q_{17}(X)^2 + s\,G_{16}(X_1, \dots, X_{16}) + s^2 X_{17}^4, \qquad Q_{17}(X) = \sum_{m=1}^8 X_{2m-1} X_{2m} + X_{17}^2.$$
   - **Proposition (Strict Zorn-Maximality of $\Lambda_0$):** $\Lambda_0 = \mathcal{O}_H^{17}$ is **already strictly Zorn-maximal** in $\mathcal{M}_{\mathrm{hull}}(H)$ (and $\mathcal{M}_{\mathrm{hull}}(H_{\mathbb{R}})$)! *Proof:* Any $v \in \widetilde{U} \setminus \Lambda_0$ can be scaled into $-\frac{1}{8} \le \min_i w_c(v_i) = -\gamma < 0$, keeping $w_c(s G_{16}(v+u)) \ge 1/2$ and $w_c(s^2 (v_{17}+u_{17})^4) \ge 3/2$ for all $u \in \Lambda_0$. Hence $F(v+u) \in \mathcal{O} \iff Q_{17}(v+u) \in \mathcal{O}$ for all $u \in \Lambda_0$. Testing $u = 0$ and $u = e_j$ ($j = 1\dots 16$, where $Q_{17}(e_j) = 0$) forces $v_1, \dots, v_{16} \in \mathcal{O}$, whence $v_{17}^2 \in \mathcal{O} \implies v \in \Lambda_0$, contradiction! (Verified computationally on isotropic boundary witness $v = s^{-1/8} e_1$: $w_c(F(v)) = +1/2$, yet $w_c(F(v + e_2)) = -1/4 < 0$!)
   - **Hull-Engine Stall:** At $\widetilde{U}_{\max} = \Lambda_0$, $\bar F_{\mathbf{0}} = Q_{17}^2$ has **$V(\bar F_{\mathbf{0}}) = \{0\}$** AND **$\nabla \bar F_{\mathbf{0}} \equiv 0$ identically** — so the Zorn-maximal inclusion-hull + cone-vertex engine of `Theorem 9B.1` / `#94` **stalls dead** at $d = 4, p = 2$!
   - **Non-Hull $\mathrm{SL}_{17}$ Rescue:** Yet $F_{\mathrm{Zorn\text{-}stall}}$ still has the exact analytic $H$-zero $(1, 0..0,\; \sum_{k \ge 0} s^{(2k+1)/4})$ (verified mod $s^8$), AND the determinant-preserving **non-hull $\mathrm{SL}_{17}$ move** $(r_1, r_2, r_3, r_4) = (-1/4, +1/4, +1/4, -1/4)$ keeps $Q_{17}$ invariant while promoting $s N_4(X_1..X_4)$ to $s^0$, creating a **smooth $K_0$-zero** ($\partial_U = 1$) lifted mod $s^8$ ($w_c(U) = 2$). Together with `#95` `Prop. 9B.3` (Artin–Schreier obstruction at $\Delta = 1$), this sharply separates $C_2(4)$ from the now-closed $C_2(3)$ engine!
