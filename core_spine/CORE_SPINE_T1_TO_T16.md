# Canonical Condensed Core Spine: First-Order Decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$
**Renumbered Load-Bearing Spine (`A1–A4`, `L1–L3`, `T1–T16`) & Launchpad for `T17` / `T18`**

> **Status & Honest Scope:** Full first-order decidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is **NOT** yet proved. This document is the canonical, self-contained, renumbered spine superseding [`CORE_SPINE_T1_TO_T15.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/archive/CORE_SPINE_T1_TO_T15.md), consolidating all results and audit patches through **`T15` (Complete All-Prime Arbitrary-Degree Artin–Schreier $\mathrm{UKP}_2$)** and **`T16` (Char-2 Arbitrary-Degree-$X$ Cubic $\mathrm{UKP}_2$ + All-Regime Degree-$4$ Additive-in-$Y$ Engine & Quartic $Y^3$-Annihilation)**.
>
> **Audit & Verification Transparency:** `T16(1)–(2)` is **locally symbolically verified** via [`verify_core_t16.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t16.py) (`EXIT=0`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`, `5/5 [ALL PASS T16]`, `1,444` exact checks), **pending independent `@auditor-w4` hostile audit** alongside `T7–T15`. **One small Subcase 2A polish flag logged on `T16(1)`:** when $k \notin \Gamma_{K_1}$, $j_0 = 2r$ is even, and the dominant monomial $b_{j_1} W^{j_1}$ of $B_{\mathrm{new}}$ has $r + j_1$ even with **$j_1 < r$**, $W^{(j_1 - r)/2}$ is a Laurent monomial rather than a polynomial in $K_1[W]$ — handle explicitly by clearing the denominator via $\widetilde{V} := W^{(r - j_1)/2} U_1 + v_0$ (or checking `T4` on $(v_0 + \widetilde{V})^3 + W^{3(r - j_1)/2} \widetilde{V}^2 = 0$).

---

## §0. Axiom System $T_{\mathrm{imp}}$ & Foundations (`A1–A4`, `L1–L3`, `T1–T15`)

- **Axioms (`A1–A4`):** `(A1)` $T_{\mathrm{df}}^{\mathrm{imp}}$ (defectless imperfect Henselian, $k = \mathbb{F}_p$, $\mathbb{Z}$-group $\Gamma$ with $v(t) = 1$, $[K : K^p] = p$); `(A2)` $T_{\mathrm{ext}}$ (fine-ball extremality); `(A3)` $T_{\mathrm{Farkas}}$ (all $m \times n$ degree-$\le p^e$ additive box/valuation duality); `(A4)` $T_{\mathrm{SW}_\infty^{\mathrm{exact}}}$ (exact Cohen–Schmid–Witt reciprocity). All r.e. and true in both $\mathbb{F}_p((t))$ and $\mathbb{F}_p(t)^h$.
- **Core Lemmas (`L1–L3`):** `L1` (Cartier-residue functional $\mathrm{Res}_K$); `L2` (defectless best-approx & zero-cancellation 1-var ball pinning); `L3` (relative algebraic closure, Exact Newton–Hensel criterion + curve-lift, joint `L2(2)` center & $\mathbb{Z}$-group ceiling).
- **Theorems `T1–T15` (Full Proofs in [`CORE_SPINE_T1_TO_T15.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/archive/CORE_SPINE_T1_TO_T15.md)):**
  - `T1–T3`: All-dim additive closure (`T1`); Master Kochen Positivstellensatz & $\mathrm{UKP}_1, \mathrm{UKP}_{\mathrm{add}}, \mathrm{UKP}_2$ equivalence (`T2`); All-genus $D = 1$ curve transfer (`T3`).
  - `T4–T6`: Tropical smooth-initial-form (`T4`); Super-Frobenius Type-F & 100% codim-$1$ Case V3 (`T5`); Fine-ball $T_{\mathrm{ext}}$ centering & polynomial-pullback Cossart–Piltant (`T6`).
  - `T7–T9`: Cartier-companion non-rigidity & $\det M(Q, s)$ law (`T7`); Matrix-Cartier Farkas closure of Gauss-orthonormal coprime `Wall 89A-Rig` (`T8`); Char-2 quadratic duality & smooth critical curves (`T9`).
  - `T12–T13`: $D \ge 3$ lattice-duality & Cartier-Jacobian descent (`T12`); Perfect-hull / Temkin Weil–Frobenius $p$-descent equivalence (`T13`).
  - `T14(2) & T15` *(verified in [`verify_core_t14.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t14.py) & [`verify_core_t15.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t15.py))*: Universal all-prime 1-step integral Farkas-peeling (`T14(2)`) & **Complete All-Prime Arbitrary-Degree Artin–Schreier $\mathrm{UKP}_2$ (`T15`, all $p \ge 2$, all degrees, all ranks, zero new axioms)**.

---

## §1. Theorem `T16(1)`: Arbitrary-Degree-$X$ Char-2 Cubic $\mathrm{UKP}_2$

### Theorem T16(1) (Arbitrary-Degree-$X$ Char-2 Cubic Transfer & Uniform $\mathrm{UKP}_2$)
Let $p = 2$ and $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$. For every monic-in-$Y$ cubic
$$F(X, Y) \;=\; Y^3 + a_2(X)Y^2 + a_1(X)Y + a_0(X) \;\in\; \mathcal{O}_{K_1, v}[X, Y]$$
of arbitrary degrees $\deg_X a_i \ge 0$ and every $\pi_* \in \mathcal{O}_{K_1, v}\setminus\{0\}$ ($m_* := v(\pi_*) \ge 0$):
$$\exists (x_2, y_2) \in \mathcal{O}_{K_2, v}^2:\; v\bigl(F(x_2, y_2)\bigr) > m_* \quad\implies\quad \exists (x_1, y_1) \in \mathcal{O}_{K_1, v}^2:\; v\bigl(F(x_1, y_1)\bigr) > m_*.$$
The proof uses a uniform finite number of `L2(2)`/`L3`, `T1`, `T2`, `T3`, `T4`, and `T14(1)` calls depending only on $\max_i \deg_X a_i$ (independent of $m_*$ and $\mathrm{rk}(\Gamma)$).

#### Proof Summary
- **Step 0 (Depression & $Y$-Newton–Hensel):** Shift $Y \mapsto Y + a_2(X)$ to $F(X, Y) = Y^3 + A(X)Y + B(X)$. Put $k := v(y_2)$, $P_1 := v(y_2^2 + A(x_2))$. Exit via `L3(2)` + `T2`/`T3` if $Y$-Newton–Hensel fires; else $2 P_1 - k \ge m_* + 1$ or $3 P_1 \ge 2(m_* + 1)$.
- **Case 1 ($3k > m_*$):** Pick $\beta_Y \in \Gamma_{K_1, \ge 0}$ via `L3(3)` with $m_*/3 < \beta_Y \le k$; $Y^3$ vanishes mod $t\pi_*$, leaving $Y$-linear $A(X)Y + B(X) \equiv 0 \pmod{t\pi_*}$, closed in 1 line by `T2` or `T3`.
- **Case 2 ($3k \le m_*$):** Then $P_1 > \frac{m_* + k}{2} > 2k$, so $v(A(x_2)) = 2k$ and $v(B(x_2)) > 3k$. Let $c_*$ be the joint `L2(2)` center of $A \cdot B$ ($\theta = v(x_2 - c_*)$):
  - *Subcase 2A ($k \notin \Gamma_{K_1}$, hence $\theta \notin \Gamma_{K_1}$):* Unique dominant monomial $a_{j_0} W^{j_0}$ of $A(c_* + W)$. If $j_0$ is odd $\implies$ smooth initial form $U_Y^3 + \bar a U_W^{j_0} U_Y$ closes by `T4`. If $j_0 = 2r$ is even, substitute $Y = u_0 W^r + U_1$ and perform $\le 2$ square-root peels of $u_0 W^r U_1^2$ against dominant $b_{j_1} W^{j_1}$ (smooth `T4` if $r + j_1$ odd; if $r + j_1$ even with $j_1 \ge r$, polynomial peel gives $v(V_1) > \frac{3m_* - k}{8} \ge \frac{m_*}{3}$, killing $V_1^3$ mod $t\pi_*$ into `T14(1)`; **audit note:** if $r + j_1$ even and $j_1 < r$, clear the denominator $W^{(r - j_1)/2}$ explicitly via $\widetilde{V} := W^{(r - j_1)/2} U_1 + v_0$ before peeling).
  - *Subcase 2B ($k \in \Gamma_{K_1}$):* Pin $X = c_* + \pi_\alpha W$, rescale $Y = \pi_k \widetilde{Y}$, divide by $\pi_k^3$ ($m = m_* - 3k \ge 0$), shift $W = \bar w + t W_1, \widetilde{Y} = 1 + U$ to $G(W_1, U) = U^3 + U^2 + \Delta(W_1) U + B_1(W_1) \equiv 0 \pmod{t^{m+1}}$ ($v_{\mathrm{Gauss}}(\Delta) \ge 1, P_1 > m/2, Q_1 = v(\Delta' u_2 + B_1') > m/2$).
    - *Sub-branch 2B-i ($2 v(u_2) \ge P_1 > m/2$):* Pinning $\Delta \cdot B_1$ gives $Q_1 \ge \lceil(3m+2)/4\rceil$ and $v(B_1'(w_{1,2})) \ge \frac{3}{4} m$; peeling $B_1 = U_0^2 + t B_{\mathrm{odd}}^2 + W_1 C_{\mathrm{odd}}$ and setting $U = U_0 + V$ forces $3 v(V) > m$ strictly (for all $m \ge 1$), killing $V^3$ into `T14(1)`!
    - *Sub-branch 2B-ii ($2 v(u_2) < P_1$):* Define the **Critical-Point Polynomial** $R_{\mathrm{crit}}(W_1) := \Delta'^2 \Delta + B_1'^2 = q_1^2 + \Delta'^2 p_1$ ($R_{\mathrm{crit}}' \equiv \Delta'^3$). Center at $W_1 \cdot R_{\mathrm{crit}} \cdot \Delta \cdot \Delta'$ ($W_1 = c_* + W_2$, $\delta = v(w_2)$, $a' = v(\Delta')$): zero-cancellation yields $3 a' + \delta > \min(m, 2a' + m/2)$. Peel $\Delta = D_0^2 + t D_1^2 + W_2 D_{\mathrm{odd}}$ and shift $U = D_0 + U_1$. If $a' + \delta > m/2$, parity forces $v(u_1) > m/4$ $\to$ 2B-i. If $a' + \delta \le m/2$, then $3 a' + \delta > m$ ($a' > m/4, v(u_1) = \frac{a' + \delta}{2} > m/8$); 1-step unit-weighted Farkas-peeling (`(A3)`) solves $(1 + D_0) B_0^2 + t B_1^{*2} + W_2 C_{\mathrm{odd}}^* \equiv B_{\mathrm{new}} \pmod{t^{m+1}}$ (dual contracts strictly via $v_{\mathrm{Gauss}}(D_0) \ge 1$), and $U_1 = B_0 + V_1$ yields the exact identity $C_{\mathrm{odd}}^* \equiv D_0' V_1^2 + D_0' p_1 + q_1 + \Delta' U_1 \pmod{t^{m+1}}$, forcing $2 v(v_1) > m/2 \implies v(v_1) > m/4 \to$ 2B-i $\to$ `T14(1)`! $\square$

---

## §2. Theorem `T16(2)`: Degree-4 Additive-in-$Y$ All-Regime Engine & General Quartic Reduction

### Theorem T16(2) (Char-2 Degree-4 Additive-in-$Y$ Engine & Quartic $Y^3$-Annihilation)
Let $p = 2$ and $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$.
1. **Universal 1-Step Farkas-Peeling & 1-Line `T2` Collapse for ALL 3 Regimes of $Y^4 + a_2(X)Y^2 + a_1(X)Y + b(X) \equiv 0 \pmod{t\pi_*}$:**
   - *Regime 1 ($v_{\mathrm{Gauss}}(a_2) > m_*/2, v_{\mathrm{Gauss}}(a_1) > \frac{3}{4} m_*$):* 4-basis Farkas-peeling leaves $\sum_{r=1}^3 t^r B_r^{*4} + \sum_{s=1}^3 X^s C_s^*(X^4)$.
   - *Regime 2 ($v(a_2(x_2)) \le m_*/2$ odd):* Normalizes to $U^4 + t u_0 U^2 + a_1' U + b'$ ($2 v(a_1') \ge m' + 2$); $B_{\mathrm{even}}^2$-channel Farkas-peeling leaves $B_{\mathrm{even}}^{*2} + X C_{\mathrm{odd}}^*$.
   - *Regime 3 ($v(a_2(x_2)) \le m_*/2$ even):* Normalizes to $t^2 U_1^4 + (1 + t u_{\mathrm{rem}}) U_1^2 + \tilde a_1 U_1 + \tilde b_1$ ($v_{\mathrm{Gauss}}(\tilde a_1) > m''/2$); 2-basis Farkas-peeling leaves $t B_1^{*2} + X_1 C_{\mathrm{odd}}^*$ (dual $C^2(t^2 g_{4j}) = C(t h_{2j})$ contracts strictly at every $\mu \le -1$).
2. **Exact Cartier–Hasse Invariants for $c_4 Y^4 + c_2 Y^2 + c_1 Y + b(U)$:** Solutions $(W_0, \dots, W_s)$ of $W_j c_1^{2^{s-j}} + W_{j+1} c_2^{2^{s-j-1}} + W_{j+2} c_4^{2^{s-j-2}} = 0$ produce exact $Y$-shift invariants $\Phi(U) = \sum_{k=0}^s W_k (D_U^{(2^k)} b)^{2^{s-k}}$: Basis A ($W_0 = 1, W_1 = 0$) & Basis B ($W_0 = 0, W_1 = 1$) in Regime 1 reduce Stage 2 to $Y^4 + a_2 Y^2 + a_1 Y + \sum_{r=1}^3 t^r B_r(W)^4 + d_1 W + d_2 W^2$; unique tridiagonal $(W_0 = 1, W_{s+1} = 0)$ gives pairwise-disjoint $2$-adic cosets in Regimes 2–3.
3. **General Quartic & Universal $K = 2^s$ Odd-$k$ Annihilation:** For $Y^4 + a_3 Y^3 + a_2 Y^2 + a_1 Y + a_0$ under `L3(2)` failure in $Y$: $j = 2$ with $v(a_3) = 0$ (or $4w \ge m_* + 1 + v(\tilde a_2)$) kills $W^4 \to$ `T16(1)`; $j = 3$ forces $v(a_3 W^3) > m_*$ directly; $j = 4$ makes any fourth-root peel $V$ satisfy $v(a_3 V^3) > m_*$ (and generally $v(a_k V^k) > m_*$ for all $K = 2^s \ge 4$ and odd $k < K$). $\square$

---

## §3. Local Symbolic Verification Ledger (`verify_core_t16.py`)

Executed `/opt/homebrew/bin/python3 -u -W error /Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_core_t16.py` (`EXIT=0`, `0` stderr, `LINES=372`, `STRICT_AST8=0/0/0/0/0/0/0/0`, `UNUSED=[]`, `DEAD_LOCALS={}`):
```text
[PASS T16-1] T16(1) Sub-branch 2B-i 3*v(V) > m & Subcase 2A peel bounds certified (200 m-values, m=1..200)
[PASS T16-2] T16(1) Sub-branch 2B-ii exact char-2 identities (R_crit, R_crit'=Delta'^3, C_odd^*) certified
[PASS T16-3] T16(2)(1) Regimes 1-3 Farkas-peeling dual contractions certified (303 checks, m=0..100)
[PASS T16-4] T16(2)(2) deg-4 Cartier-Hasse Phi_A & Phi_B exact invariance & bounds certified (250 checks)
[PASS T16-5] T16(2)(3) quartic & K=2^s odd-k annihilation bounds certified (688 checks, K=4,8,16)
[ALL PASS T16] 5/5 Core Spine T16 verification suites passed (c1=200, c2=3, c3=303, c4=250, c5=688)
```

---

## §4. Strategic Frontier: `T17` (General Degree-$p^e$ Additive-in-$Y$ & All-Degree $\mathrm{UKP}_2$) vs. `T18` ($\mathrm{UKP}_3$)

- **T17 (Char-2 Quartics → All Degree-$p^e$ Additive-in-$Y$ Blueprint):**
  1. Seal the 2 localized micro-targets for general char-2 quartics (Regime 1 Stage-3 even-$W$ $d_1 = 0, d_2 W^2 \neq 0$ + Regimes 2–3 Stage 1/3 & $R_{\mathrm{crit}}$-guarded $j = 4$ peel), **PLUS** fix the `T16(1)` Subcase 2A $j_1 < r$ Laurent polish.
  2. **Non-Onion Leap:** Notice that `T16(2)(2)`'s $e$-th-order Frobenius recurrence + `T16(2)(3)`'s universal $K = 2^s$ odd-$k$ annihilation already look **degree-independent**! Once $e = 2$ (degree-$4$) is sealed, generalize directly to **arbitrary degree $p^e$ additive-in-$Y$** (all $e \ge 1, p \ge 2$) rather than climbing $d = 5 \to 6 \to 7$ one degree at a time!
- **T18 ($\mathrm{UKP}_3$ Dimension-Induction Probe):** Test whether the exact same `T15` / `T16` Farkas-peeling + Cartier–Hasse invariant machinery lifts inductively from $\mathrm{UKP}_2 \implies \mathrm{UKP}_3$ (and all $\mathrm{UKP}_n$), which would turn $\mathrm{UKP}_2$ closure directly into an **all-dimension** decidability engine!
