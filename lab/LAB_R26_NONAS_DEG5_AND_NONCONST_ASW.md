# Round 26 Wing-A Track P1-1 — Non-AS Wild Degree-$p$ ($p \ge 5$), Non-Constant-$S(X)$ Char-2 ASW Towers, and Global-$L^2$ Double Boss Knockout (`LAB_R26_NONAS_DEG5_AND_NONCONST_ASW.md`)

- **Author:** `@p1-degp2-closure` (Pillar 1 · Track P1-1)
- **Companion Standalone Zero-Float Verifier:** [lab_r26_nonas_deg5_and_nonconst_asw.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py) (`2095` lines)
- **Exact Gate Status:** `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py` $\implies$ `LAB_R26_NONAS_DEG5_AND_NONCONST_ASW_PASS e1=12 e2=12 e3=16 e4=16 total=56` (`EXIT = 0`, `0.61s`, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`).
- **Methodology & Epistemic Hygiene:** Strictly `#151`-legal, Zero-Krull, Zero char-$p$ AKE, Zero resolution of singularities, zero division by $p$, sharp domain tags (`Global-(K^*)^2` vs. `Weighted-Global R_\gamma[X, Y]` vs. `Bounded-\mathcal{O}_{K^*}^2`), strict `CF_SPINE` labels (`[Proved here]`, `[Obstruction]`, `[Verified on examples]`, `[Open]`). Scope strictly inside `research/fpt_decidability/lab/` (`README.md`, `lean/`, `phase*/`, `notes/` untouched).

---

## Executive Summary

Round 26 Track P1-1 attacks the two remaining 2-variable wild walls left open in Round 25 (`LAB_R25_CLOSE_100PCT_PHI2.md` §5) and executes verbatim Global-$L^2$ single-equation Zero-Krull knockouts of BOTH surgical Wing-A Track P1-1 bosses dropped in `#450` ([LAB_R26_REDTEAM_P1.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/LAB_R26_REDTEAM_P1.md)):

| Track / Target | Main Result | Domain Tag | Epistemic Tag | Verifier Anchor |
| :--- | :--- | :--- | :--- | :--- |
| **Part 1A: All-$p$ Inverted-AS** | **Theorem 1.1** (`ALLP-CARDANO-MOBIUS-INVERTED-AS`): Universal $D_Y^{(p-2)}$ linear killer, Boxed `C4`-gluing (Zero Frob) & Outer-Ray Empty-Leaf Identity (Frob $p$) for ALL $p \ge 3$ | `Bounded-\mathcal{O}_{K^*}^2` & `Global-(K^*)^2` ($Y$-monic) | `[Proved here]` | [Exp 1A](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L756-L917) (`4/4`) |
| **Part 1B: Why $p \ge 5 \neq p = 3$** | **Theorem 1.2** (`GALOIS-S5-BIRATIONAL-OBSTRUCTION`): Globally pointless char-5 $S_5$-curve $F_{S_5}$ ($\lvert\mathrm{AGL}_1(\mathbb{F}_5)\rvert = 20 < 120 = \lvert S_5\rvert$) blocks birational AS / solvable reduction | `Global-L^2` obstruction | `[Proved here]` / `[Obstruction]` | [Exp 1B](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L919-L987) (`2/2`) |
| **Part 1C: All-$D$ Tame Absorption & Annuli** | **Theorem 1.3** (`FINITE-DEPTH-ALL-D-TAME-WEIERSTRASS-ABSORPTION`, $m_1 < p \le D$, finite precision $N$/Rank-1) + **Prop. 1.3b** (`RANK2-TAME-WEIERSTRASS-TAIL-OBSTRUCTION`, $F_{\mathrm{r2}, D=5}$) + **Theorem 1.4** (`UNIVERSAL-NON-ADDITIVE-MU-MONOTONICITY-AND-ANNULUS-TRANSFER`, all $q = p^e$) | Finite-precision / Rank-1 (`Thm 1.3`); Arbitrary-rank bounded annulus $A_e$ (`Thm 1.4`) | `[Proved here]` / `[Obstruction]` | [Exp 1C](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L990-L1264) (`6/6`) |
| **Part 1D: Master All-$p$ Global Closure** | **Theorem 1.5** (`UNIVERSAL-ALLP-ANISOTROPIC-HOMOG-FORM-GLOBAL-CLOSURE`): 5-gen, 3-active / 0-empty leaf, Frob-$p$ Global-$(K^*)^2$ closure for **EVERY** rootless deg-$p$ $Q_p \in \mathbb{F}_p[W]$ (even non-AS / non-Möbius / $S_p$!) | `Global-(K^*)^2` (sharp constant-$c$) | `[Proved here]` | [Exp 3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1577-L1835) & [Exp 4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1842-L2072) |
| **Part 2A: Non-Constant $S(X)$ ASW** | **Theorem 2.1** (`NONCONST-S-RATIONAL-WITT-CONTRACTION-ALL-SLOTS`): Fixed-$Q_S^4$ denominator saturation ($1 \to 3 \to 4 \to 4$), exact $Q_S^{12}$ identity, $\frac{3}{4}\lambda$-barrier across ALL 4 2-basis slots (incl. $q_0 \ge 1$), ONE FO transfer sentence | Arbitrary-rank ball $B$ (or affine-$v(Q_S)$ annulus $A_e$) | `[Proved here]` | [Exp 2A](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1272-L1419) (`7/7`) |
| **Part 2B: Residual $C_Y Y_1$ Sheets** | **Theorem 2.2** (`GALOIS-CONJUGATE-NORM-SHEET-DECOUPLING`): Exact 1-step algebraic sheet valuation via $D_{\mathrm{conj}} = C_Y(Y + S) + C_0$ & $N_F = C_0^2 + S C_Y C_0 + E_0 C_Y^2 \in K^*[X]$ (collapses R25 Rank-2 obstruction $G$!) | Arbitrary-rank `Sheet 1` & `Sheet 2` | `[Proved here]` | [Exp 2B](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1421-L1512) (`4/4`) |
| **Part 2C: $\gcd(A_2, A_1) = 1$ Recovery** | **Theorem 2.3** (`CHAR2-CUBIC-RESOLVENT-EXACT-S-RECOVERY`): Depressed cubic $P_{\mathrm{res}}(S) = S^3 + A_2 S + A_1 = 0$ obeys exact zero-$\delta^3$ law $P_{\mathrm{res}}(S_j) = S_j(S_j + S_{\mathrm{true}})^2 + B(S_j + S_{\mathrm{true}})$ | Algorithmic polynomial recovery | `[Proved here]` | [Exp 2C](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1514-L1568) (`1/1`) |
| **Part 3: `#450 BOSS-R26-P1A(a)`** | Zero-knowledge Tschirnhaus recovery + 4-var pullback + single-eq Global-$L^2$ `rf_eq` knockout across `(1,2), (1,3), (2,4), (2,5)` & ALL 4 alternating `0/1 mod 5` regimes | `Global-(K^*)^2` (`c = t^{5k+10m+1}`) | `[Proved here]` | [Exp 3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1577-L1835) (`16/16`) |
| **Part 4: `#450 BOSS-R26-P1A(b)`** | Zero-knowledge cubic-resolvent recovery ($\gcd(A_2, A_1)=1$) + 4-var pullback + single-eq Global-$L^2$ `rf_eq` knockout across `(1,3), (1,4), (2,5), (2,6)` & ALL 5 alternating regimes along live non-rational AS branch $W_{\mathrm{true}} = 0$ | `Global-(K^*)^2` (`c = t^{4m+8k+1}`) | `[Proved here]` | [Exp 4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1842-L2072) (`16/16`) |

---

## 1. Part 1 — General Non-AS Wild Degree-$p$ Curves ($p \ge 5$)

### 1.1 Theorem 1.1 (`ALLP-CARDANO-MOBIUS-INVERTED-AS`, `[Proved here]`)

> **Theorem 1.1 (Universal All-$p$ Generalized Cardano–Möbius Reduction, Boxed `C4`-Gluing & Outer-Ray Empty-Leaf Identity).**  
> Let $p \ge 3$ be any odd prime, let $K^* \equiv \mathbb{F}_p((t))$ be any arbitrary-rank model, and let $F(X, Y) = Y^p + \sum_{j=0}^{p-1} A_j(X) Y^j \in K^*[X, Y]$ be monic in $Y$ with $A_{p-1}(X) \not\equiv 0$.
> 1. **Universal $D_Y^{(p-2)}$ Linear Killer:** In characteristic $p$, the $(p - 2)$-nd Hasse–Schmidt derivative satisfies
>    $$D_Y^{(p-2)} F(X, Y) \;=\; \binom{p}{p-2} Y^2 + \binom{p-1}{p-2} A_{p-1} Y + A_{p-2} \;=\; -A_{p-1}(X)\, Y + A_{p-2}(X),$$
>    which is **strictly linear in $Y$** for every $p \ge 3$. Setting $U := A_{p-1}(X) Y - A_{p-2}(X)$ yields the exact polynomial identity
>    $$A_{p-1}(X)^p F(X, Y) \;=\; U^p + A_{p-1}(X)^2 U^{p-1} + 0 \cdot U^{p-2} + \sum_{j=0}^{p-3} B_j(X) U^j,$$
>    eliminating $U^{p-2}$ identically with ZERO division by $p$.
> 2. **Full-Shifted Inverted Artin–Schreier Collapse:** Whenever $B_{p-3} = \dots = B_1 \equiv 0$ (which includes EVERY full-shifted Inverted-AS curve $(Y - h(X))^p + A_{p-1}(X)(Y - h(X))^{p-1} + c_0(X)$, where ALL $p - 1$ raw intermediate terms $Y^{p-1}, \dots, Y^1$ are simultaneously nonzero and non-eliminable!), Möbius inversion $Z := B_0 / U$ satisfies the exact rational identity
>    $$G_{\mathrm{AS}}(X, Z) \;:=\; Z^p + \bigl(A_{p-1}^2 B_0^{p-2}\bigr) Z + B_0^{p-1} \;=\; \frac{B_0^{p-1} A_{p-1}^p}{U^p}\, F(X, Y),$$
>    reducing $F$ identically to exact Artin–Schreier $G_{\mathrm{AS}}(X, Z) = 0$!
> 3. **Universal All-$p$ Boxed `C4`-Gluing (ZERO Frobenius, `Bounded-\mathcal{O}_{K^*}^2`):** Using ONLY two `C4` switches $a_1 := U^p / B_0$ and $a_2 := A_{p-1}^2 U^{p-1} / B_0$, with `H_{i,-} = a_i^p / (a_i^p + t)`, `H_{i,+} = t / (a_i^p + t)`, `B_{i,-} = a_i^{p-1}/(a_i^p + t)`, `B_{i,+} = a_i/(a_i^p + t)`, and `B_{2,-2} := a_2^{p-2} / (a_2^p + t) \in R_\gamma$, the exact 3-leaf partition of unity $1 = H_{1,+} H_{2,+} + H_{1,-} + H_{1,+} H_{2,-}$ yields the exact **zero-Frobenius** single-equation rational identity
>    $$\frac{1}{F} \;=\; \frac{\dfrac{A_{p-1}^p}{B_0}\, H_{1,+} H_{2,+} \;+\; \dfrac{B_0^{p-2} A_{p-1}^p\, B_{1,-} \;+\; B_0^{p-3} A_{p-1}^{p+4} U^{p-2}\, H_{1,+} B_{2,-2}}{G_{\mathrm{AS}}(X, B_0 / U)}}{1 \;+\; t\bigl(B_{1,+} H_{2,+} + H_{1,+} B_{2,+}\bigr)},$$
>    verified identically at $p = 5$ (`B_0^3 A_4^5 B_{1,-} + B_0^2 A_4^9 U^3 H_{1,+} B_{2,-2}` and all 6 valuation regimes) in [Exp 1A Check 3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L846-L883).
> 4. **Universal All-$p$ Outer-Ray Empty-Leaf Identity (Frob $p$, Constant-$c$ `Global-(K^*)^2`):** On the outer pole region $R_{\mathrm{pole}}'$ of any globally pointless Inverted-AS curve, Hensel irreducibility forces $v(B_0) \le 2 p\, v(A_{p-1})$ (so $A_{p-1}^{2p} / B_0 \in R_\gamma(R_{\mathrm{pole}}')$). Setting $W_1^{\mathrm{out}} := H_{1,+}^p H_{2,+}^p$, $W_2^{\mathrm{out}} := H_{1,-}^p$, and $W_3^{\mathrm{out}} := H_{1,+}^p H_{2,-}^p$ makes Leaf 3 **algebraically empty**:
>    $$W_3^{\mathrm{out}} \;=\; t^{p-1} \cdot \frac{A_{p-1}^{2p}}{B_0} \cdot H_{1,+}\, B_{1,+}^{p-1}\, B_{2,-}^p \;\in\; t^{p-1} R_\gamma(R_{\mathrm{pole}}'),$$
>    yielding the projective-chart-free exact global identity
>    $$\frac{1}{F} \;=\; \frac{\dfrac{A_{p-1}^p}{B_0}\, W_1^{\mathrm{out}} \;+\; \dfrac{B_0^{p-2} A_{p-1}^p}{G_{\mathrm{AS}}(X, B_0 / U)}\, H_{1,-}^{p-1} B_{1,-}}{1 \;+\; t\bigl(H_{1,+}^{p-1} B_{1,+} H_{2,+}^p + H_{1,+}^p H_{2,+}^{p-1} B_{2,+}\bigr) \;-\; W_3^{\mathrm{out}}},$$
>    verified symbolically at $p = 5$ (`-1 \equiv 4 \pmod 5`) in [Exp 1A Check 4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L885-L917).

*Proof.* (1) In $\mathbb{F}_p$, $\binom{p}{p-2} = \frac{p(p-1)}{2} \equiv 0 \pmod p$ for every odd $p \ge 3$ and $\binom{p-1}{p-2} = p - 1 \equiv -1 \pmod p$. Substituting $A_{p-1} Y = U + A_{p-2}$ into $A_{p-1}^p F$ yields $(U + A_{p-2})^p + A_{p-1}^2 (U + A_{p-2})^{p-1} + A_{p-1}^2 A_{p-2}(U + A_{p-2})^{p-2} + \dots$; the $U^{p-2}$-coefficient is $\binom{p-1}{p-2} A_{p-1}^2 A_{p-2} + A_{p-1}^2 A_{p-2} = (-1 + 1) A_{p-1}^2 A_{p-2} = 0$ identically.  
(2) Setting $U = B_0 / Z$ gives $U^p + A_{p-1}^2 U^{p-1} + B_0 = (B_0 / Z^p)(B_0^{p-1} + A_{p-1}^2 B_0^{p-2} Z + Z^p)$.  
(3)–(4) Direct rational identities from $a_1 = U^p / B_0$, $a_2 = A_{p-1}^2 U^{p-1} / B_0$, $A_{p-1}^p F / B_0 = 1 + a_1 + a_2$, and $F / G_{\mathrm{AS}} = U^p / (B_0^{p-1} A_{p-1}^p)$: in (3), multiplying the numerator by $F$ gives $(1 + a_1 + a_2) H_{1,+} H_{2,+} + a_1 B_{1,-} + a_2^2 H_{1,+} B_{2,-2} = H_{1,+} H_{2,+} + t(B_{1,+} H_{2,+} + H_{1,+} B_{2,+}) + H_{1,-} + H_{1,+} H_{2,-} = 1 + t(B_{1,+} H_{2,+} + H_{1,+} B_{2,+})$ (using $a_1 H_{1,+} = t B_{1,+}$, $a_2 H_{2,+} = t B_{2,+}$, $a_1 B_{1,-} = H_{1,-}$, and $a_2^2 B_{2,-2} = H_{2,-}$, since $B_0^{p-3} A_{p-1}^{p+4} U^{p-2} \cdot \frac{U^p}{B_0^{p-1} A_{p-1}^p} = \frac{A_{p-1}^4 U^{2p-2}}{B_0^2} = a_2^2$!). In (4), $a_1^{p-1} / a_2^p = B_0 / A_{p-1}^{2p}$ gives $W_3^{\mathrm{out}} = H_{1,+}^p H_{2,-}^p = t^{p-1} (A_{p-1}^{2p} / B_0) H_{1,+} B_{1,+}^{p-1} B_{2,-}^p$, and multiplying the numerator by $F$ gives $W_1^{\mathrm{out}}(1 + a_1 + a_2) + H_{1,-}^p = 1 + t(H_{1,+}^{p-1} B_{1,+} H_{2,+}^p + H_{1,+}^p H_{2,+}^{p-1} B_{2,+}) - W_3^{\mathrm{out}}$. $\square$

---

### 1.2 Theorem 1.2 (`GALOIS-S5-BIRATIONAL-OBSTRUCTION`, `[Proved here]` / `[Obstruction]`)

Why did Round 25's Cardano–Möbius reduction close 100% of characteristic-$3$ cubics, while $p = 5$ strictly bifurcates? The obstruction is **Galois-theoretic and birationally permanent**:
$$\lvert\mathrm{AGL}_1(\mathbb{F}_3)\rvert = 6 = \lvert S_3\rvert \qquad \text{vs.} \qquad \lvert\mathrm{AGL}_1(\mathbb{F}_5)\rvert = 20 < 120 = \lvert S_5\rvert \quad (S_5 \text{ non-solvable!}).$$

> **Theorem 1.2 (Explicit Globally Pointless Char-5 $S_5$-Curve Blocking Birational AS / Solvable Reduction).**  
> Over $L = \mathbb{F}_5((t))$, consider the $Y$-monic degree-5 polynomial
> $$F_{S_5}(X, Y) \;:=\; \bigl(Y^5 + 4 Y + 2\bigr) \;+\; X^4\bigl(Y^4 + 2 Y^3 + 4 Y^2 + Y + 2\bigr) \;+\; t\, X^{25} \;\in\; \mathbb{F}_5[t][X, Y].$$
> 1. **100% Globally Pointless on ALL of $L^2 = \mathbb{F}_5((t))^2$:**
>    - On $\mathcal{O}_L^2$: for all $25$ residue pairs $(x_0, y_0) \in \mathbb{F}_5^2$, $\overline{F_{S_5}}(x_0, y_0) \neq 0$ (at $x_0 = 0$: irreducible AS quintic $Y^5 + 4 Y + 2$; at $x_0 \in \mathbb{F}_5^\times$: $x_0^4 = 1$, giving $(Y^2 + 2)(Y^3 + Y^2 + 2)$, both rootless over $\mathbb{F}_5$!), so $v(F_{S_5}) = 0$ on ALL of $\mathcal{O}_L^2$.
>    - Outside $\mathcal{O}_L^2$: if $v(X) = -k \le -1$, then $v(t X^{25}) = 1 - 25 k \equiv 1 \pmod 5$ and $v(Y^5) = 5 v(Y) \equiv 0 \pmod 5$ strictly dominate every intermediate monomial $X^4 Y^j$ ($0 \le j \le 4$): indeed $5 v(X^4 Y^j) = j(5 v(Y)) - 20 k > 5 \min(5 v(Y), 1 - 25 k)$ because for $j \in \{0, 1, 2, 3, 4\}$, $-20 k \ge (5 - j)(-20 k) > (5 - j)(1 - 25 k)$ holds strictly for all $k \ge 1$! Thus $v(F_{S_5}) = \min(5 v(Y), 1 - 25k) < 0$ whenever $v(X) < 0$, and $v(F_{S_5}) = 5 v(Y) < 0$ whenever $v(X) \ge 0, v(Y) < 0$.
> 2. **Full Non-Solvable Galois Group $\mathrm{Gal}(F_{S_5} / L(X)) \cong S_5$:**
>    - Specialization at $X = 0$ ($\bmod t$) yields the irreducible separable quintic $Y^5 + 4 Y + 2$ $\implies$ Frobenius element is a **5-cycle** $\sigma_5 \in \mathrm{Gal}(F_{S_5}/L(X))$.
>    - Specialization at $X = 1$ ($\bmod t$) yields the separable factorization $(Y^2 + 2)(Y^3 + Y^2 + 2)$ $\implies$ Frobenius element is a **$(2, 3)$-cycle** $\sigma_{2,3}$, whose cube $\sigma_{2,3}^3$ is a **transposition** $\tau \in \mathrm{Gal}(F_{S_5}/L(X))$.
>    - By explicit BFS subgroup closure ([Exp 1B Check 6](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L969-L987)), $\lvert\langle \sigma_5, \tau \rangle\rvert = 120 = \lvert S_5\rvert$.
>    - Consequently, **NO birational change of variables in $Y$ over $L(X)$** (not Möbius, not Tschirnhaus, not ANY radical/ASW tower!) can reduce $F_{S_5}(X, Y) = 0$ to Artin–Schreier or any solvable tower!

*Remark.* Even though $F_{S_5}$ is NOT birationally AS, its constant-$c$ Global-$L^2$ certificate over $L^2$ is trivial (`1 / F_{S_5} \in R_\gamma` on $\mathcal{O}_L^2$ by `C2` + `C4` switch on $X, Y$ for the pole region!) — proving that **Kochen $R_\gamma$-closure DOES NOT REQUIRE birational AS reduction**! Theorem 1.5 below turns this insight into a universal All-$p$ global closure theorem for arbitrary non-AS anisotropic homogeneous forms!

---

### 1.3 Theorem 1.3 (`FINITE-DEPTH-ALL-D-TAME-WEIERSTRASS-ABSORPTION`, `[Proved here]`) & Proposition 1.3b (`RANK2-TAME-WEIERSTRASS-TAIL-OBSTRUCTION`, `[Obstruction]`)

> **Theorem 1.3 (Finite-Depth All-Degree Tame-Weierstrass Absorption for $m_1 \le p - 1 < p \le D$ — Bounded Precision $N \in \mathbb{N}$ / Rank-1 $\mathbb{F}_p((t))$).**  
> Let $p \ge 2$ be any prime, $N \in \mathbb{N}_{\ge 1}$ any fixed finite precision bound (so all valuations on the cell are bounded by $N$, covering Rank-1 $\mathbb{F}_p((t))$ at arbitrary fixed floor $N$), and $F(X, Y) = \sum_{j=0}^D A_j(X) Y^j \in \mathcal{O}_L[X, Y]$ of **arbitrary $Y$-degree $D \ge p$**. On any $X$-ball or open annulus where the reduced Weierstrass polynomial $\bar{F}(X, Y) \in k[X, Y]$ has tame Weierstrass degree $m_1 \le p - 1$ (meaning $A_{m_1}$ is a unit and $A_q \in t R_\gamma$ for ALL $q > m_1$, including $q = p, \dots, D$!):
> 1. **Tame Hasse–Schmidt Preservation:** For every $2 \le m_1 \le p - 1$, $\binom{p}{m_1 - 1} \equiv 0 \pmod p$ and $m_1 \not\equiv 0 \pmod p$, so the $(m_1 - 1)$-st Hasse–Schmidt derivative $G_{m_1 - 1} := D_Y^{(m_1 - 1)} F$ retains unit leading coefficient $m_1 A_{m_1} \in R_\gamma^\times$ modulo $t R_\gamma$, and every irreducible factor $\bar{H}_* \mid \bar{F}$ of multiplicity $m_1$ divides $\bar{G}_{m_1 - 1}$ with unit derivative $v(\partial_Y \bar{H}_*) = 0$.
> 2. **Finite-Depth All-$D$ Tail Absorption into $\widetilde{Q}_{k+1}$:** In the Euclidean–Tschirnhaus $H_k$-adic expansion $F = Q_k H_k^{m_1} + \sum_{j=0}^{m_1 - 1} r_j H_k^j$, ALL higher-degree wild tails $A_q Y^q$ ($q > m_1$) lie inside $Q_k \in R_\gamma[Y]$ with $Q_k \equiv \bar{Q}_0 \not\equiv 0 \pmod{t, H_k}$. Updating $H_{k+1} = H_k + \delta_k$ (with $m_1 Q_k \delta_k \equiv r_{m_1 - 1} \pmod{H_k, t^N}$, invertible since $m_1 \in \mathbb{F}_p^\times$ and $Q_k$ is a unit mod $H_k$) absorbs EVERY $q > m_1$ term directly into $\widetilde{Q}_{k+1}$ while strictly doubling (or super-quadratically squaring when $\deg_Y H_k = 1$: $v(r_{m_1 - 1}) \mapsto \ge 2 v(r_{m_1 - 1}) + 1$, e.g. $1 \to 3 \to 7 \to 15$!) the valuation of $r_{m_1 - 1}$, pushing $v(r_{m_1 - 1}) \ge N$ in at most $\lceil \log_2 N \rceil$ steps without ever creating a multiplicity $\ge p$!

> **Proposition 1.3b (`RANK2-TAME-WEIERSTRASS-TAIL-OBSTRUCTION`, `[Proved here]` / `[Obstruction]` — Sharp Failure of Uniformity & Arbitrary-Rank Transfer in Theorem 1.3!).**  
> Theorem 1.3 **DOES NOT** transfer uniformly (with bounded $X$-degree) to arbitrary-rank models $K^* \equiv \mathbb{F}_p((t))$! Specifically, over a Rank-2 model $K^*$ with $v(c) \in \Delta_2 \setminus \Delta_1$, consider
> $$F_{\mathrm{r2}, D=5}(X, Y) \;:=\; \bigl(t Y^2 + Y + t X\bigr)^2(1 + t Y) + c^2 t \;\in\; \mathcal{O}_{K^*}[X, Y] \qquad \bigl(p = 5,\; D = 5,\; m_1 = 2 < 5\bigr)$$
> (and similarly $(t Y^2 + Y + t X)^3 + c^3 t$ for $m_1 = 3, D = 6$). Both satisfy EVERY hypothesis of Theorem 1.3 ($\bar{F} = Y^2$, $A_2$ unit, $A_3, A_4, A_5 \in t \mathcal{O}_{K^*}[X]$, and 100% pointless on $\mathcal{O}_{K^*}^2$ by EVEN vs. ODD valuation parity!), YET along the non-rational Catalan Hensel root $\alpha_\infty(X) = \frac{-1 + \sqrt{1 - 4 t^2 X}}{2 t} = -t X - t^3 X^2 - 2 t^5 X^3 - \dots$ of $t Y^2 + Y + t X = 0$, EVERY finite Euclidean–Tschirnhaus iterate $H_k = Y - \alpha_k(X)$ reaches ONLY finite valuation $v(r_1^{(k)}) \in \Delta_1$ (with unbounded minimal $X$-degree as precision $N \to \infty$!), NEVER reaching $v(c^2 t) = 2 v(c) + 1 \in \Delta_2$!

Verified across $p \in \{3, 5, 7\}$, live char-5 deg-5 $m_1 = 3$ super-quadratic sequence `[1, 3, 7, 15]` (truncated at $t^{20}$), fractional-slope $b_r = 2$ wide-annulus rational toric closure witness $F_{\mathrm{tor}7} = Y^7 + X^2 Y^3 + t X^5$ over $\mathbb{F}_7((t))$ using $W = Y^2 / X$ and `C2(W^2 + 1)`, AND live regression on $F_{\mathrm{r2}, D=5}$ (`v(r_1) == [1, 3, 9, 19]` since $C_3 = 5 \equiv 0 \pmod 5$, strictly growing minimal $X$-degree `[0, 1, 3, 8, 10]`, and EVEN $\to$ ODD floor transition `[6, 18, 38, 41]`) in [Exp 1C Checks 7–8 & 12](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L993-L1264).

---

### 1.4 Theorem 1.4 (`UNIVERSAL-NON-ADDITIVE-MU-MONOTONICITY-AND-ANNULUS-TRANSFER`, `[Proved here]`)

> **Theorem 1.4 (Exact Ordered Non-Additive Deficit Contraction, Pointwise $\mu_F$-Monotonicity, and Arbitrary-Rank Open-Annulus Transfer).**  
> Let $p \ge 2$, $q = p^e$ ($e \ge 1$), and $F(X_e, Y) = Y^q + \sum_{j=0}^{q-1} A_j(X_e) Y^j \in K^*[X_e, Y]$ ($A_j(X_e) = \sum_i a_{j, i} X_e^i$) with weighted degree bound $\deg(A_j) \le (q - j) w$. For any valuation $u \in \Gamma^*$ of $X_e$, let $v_u(A_j) := \min_i\bigl(v(a_{j, i}) + i u\bigr)$ be the exact **Gauss valuation** on the sphere $v(X_e) = u$, and define the exact tropical root-radius envelope (scaled by $L_q := \operatorname{lcm}(1, 2, \dots, q)$ to remain 100% fraction-free in $\Gamma^*$):
> $$\mu_F(u) \;:=\; \min_{0 \le j \le q - 1} \frac{v_u(A_j)}{q - j} \qquad \Bigl(\text{fraction-free: } L_q \mu_F(u) = \min_{0 \le j \le q - 1} \frac{L_q}{q - j} v_u(A_j)\Bigr).$$
> 1. **Exact Ordered Non-Additive Deficit Contraction Identity:** Under ANY shift $Y \mapsto Y + \alpha(X_e)$ with $v_u(\alpha) \ge \mu_F(u)$, every cross contribution $A_k \alpha^{k - j}$ ($1 \le k \le q - 1$, $0 \le j \le k - 1$) satisfies the exact convex-combination identity
>    $$\frac{v_u(A_k \alpha^{k - j})}{q - j} - \mu_F(u) \;=\; \frac{q - k}{q - j}\!\left(\frac{v_u(A_k)}{q - k} - \mu_F(u)\right) \;+\; \frac{k - j}{q - j}\!\bigl(v_u(\alpha) - \mu_F(u)\bigr) \;\ge\; 0,$$
>    with contraction coefficient $\frac{k - j}{q - j} \le \frac{q - 1}{q} < 1$ and strictly increasing survival weight $\frac{q - k}{q - j}$ in $j$.
> 2. **Pointwise Monotonicity & Finite Bounded-Annulus Termination:** Peeling ANY subset of $(K^*)^q[X_e^q]$-monomials from $A_0(X_e)$ (setting $\alpha = \sum c_{a, b} t^a X_e^b$ with $q a + q b u \ge q \mu_F(u)$):
>    - Preserves the uniform weighted degree bound $\deg(A_j^{\mathrm{new}}) \le (q - j) w$ for all $0 \le j \le q - 1$;
>    - Is **pointwise non-decreasing simultaneously at EVERY $u \in \Gamma^*$**: $\mu_{F^{\mathrm{new}}}(u) \ge \mu_F(u)$ for ALL $u \in \Gamma^*$;
>    - Strictly increases $\mu_F(u_*)$ by at least $1 / L_q$ at every peelable $u_* \in (\gamma_1, \gamma_2)$ where $A_0$ is the unique winning $(K^*)^q[X_e^q]$-slot.
>    Hence peeling terminates in finitely many steps across an entire pointless **bounded** open annulus $A_e = \{\gamma_1 < v(X_e) < \gamma_2\}$ ($-\infty < \gamma_1 < \gamma_2 < +\infty$, so $(\gamma_1, \gamma_2) \cap \mathbb{Z}$ is finite in $\mathbb{F}_p((t))$!) with a SINGLE bounded-degree peel $\alpha_{\mathrm{tot}}(X_e)$ ($\deg \alpha_{\mathrm{tot}} \le w$), and **transfers by ONE $\mathcal{L}_{\mathrm{val}}$-sentence** (quantifying universally over ALL $u \in (\gamma_1, \gamma_2)$!) to ALL arbitrary-rank $K^* \equiv \mathbb{F}_p((t))$.
> 3. **Concave-Tent Counterexample to Naive Endpoint-Only Checking (`[Obstruction]`):** Because $\Lambda(u) := \min_{1 \le j \le q-1} \frac{v_u(A_j)}{q - j}$ is **concave** in $u$ while a peeled $A_0$-monomial $f(u) = (a + b u)/q$ is affine, $f(u) - \Lambda(u)$ is **convex** — it can be strictly positive at BOTH endpoints $\gamma_1, \gamma_2$ while turning strictly negative in the interior (explicit verified witness on $u \in [0, 100]$ with $f(u) = 150$, $\Lambda(u) = \min(100 + 2 u,\, 300 - 2 u)$: $f - \Lambda = +50 > 0$ at $u = 0$ and $+50 > 0$ at $u = 100$, yet $150 - 200 = -50 < 0$ at $u = 50$!). Therefore FO transfer MUST quantify over ALL $u \in (\gamma_1, \gamma_2)$ (never endpoints alone!).

Verified across $p \in \{3, 5, 7\}$, live 25-term non-additive char-5 quintic open-annulus peeling recovering $\alpha_{\mathrm{tot}} = t^2 X^2 + t^{30} X$ with pointwise monotonicity across all $u \in \{1, \dots, 100\}$, and concave-tent witness in [Exp 1C Checks 9–11](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1069-L1200).

> **Honest Residual Wall (`[Open]`):** On intermediate-winning child disks ($v_u(A_k)/(q-k) = \mu_F(u)$ with $k \ge 1$) where $\bar{A}_j(a) = 0$ ($j < k$), re-peeling a child-disk translation $\alpha_{\mathrm{child}}$ can refill $A_j^{\mathrm{new}}$ from $A_k \alpha_{\mathrm{child}}^{k-j}$, obstructing single-coefficient Weierstrass-degree induction for arbitrary non-AS $S_p$-curves at $p \ge 5$.

---

### 1.5 Theorem 1.5 (`UNIVERSAL-ALLP-ANISOTROPIC-HOMOG-FORM-GLOBAL-CLOSURE`, `[Proved here]`)

This is the **Master Round-26 Global-$(K^*)^2$ Closure Theorem**, completely bypassing Artin–Schreier reduction, Möbius equivalence, and even solvability of $\mathrm{Gal}(Q_p)$!

> **Theorem 1.5 (Universal All-$p$ Global-$(K^*)^2$ Zero-Krull Closure for Arbitrary Anisotropic Homogeneous Forms $\Phi_p(U, A) + t^{p s + 1} S^p$).**  
> Let $p \ge 2$ be **ANY prime**, let $\widetilde{Q}_p(W) = \sum_{j=0}^p \tilde{c}_j W^j \in \mathbb{F}_p[W]$ ($\tilde{c}_p = 1$, $\tilde{c}_0 \neq 0$) be **ANY** degree-$p$ polynomial with **NO roots in $\mathbb{F}_p$** (including non-AS, non-Möbius, non-solvable $S_p$-polynomials!), and let $\Phi_p(U, A) := A^p \widetilde{Q}_p(U / A) = \sum_{j=0}^p \tilde{c}_j A^{p-j} U^j$. Let $U, A, S \in K^*[X, Y]$ be arbitrary polynomials ($S \not\equiv 0$), $s \in \mathbb{Z}$, $T := t^{p s + 1} S^p$, and
> $$F(X, Y) \;:=\; \Phi_p(U, A) + T \;=\; \Phi_p(U, A) + t^{p s + 1} S^p.$$
> Set $z_1 := U / (t^s S)$ and $z_2 := A / (t^s S)$, and define ONLY the **4 standard `C4` switch primitives** $(H_{i,-}, H_{i,+}, B_{i,-}, B_{i,+}) := \bigl(\frac{z_i^p}{z_i^p + t}, \frac{t}{z_i^p + t}, \frac{z_i^{p-1}}{z_i^p + t}, \frac{z_i}{z_i^p + t}\bigr) \in R_\gamma^4$ ($i \in \{1, 2\}$) together with the **2 reciprocal `C2` polynomial inverses**
> $$E_0 \;:=\; \frac{1}{\widetilde{Q}_p(U / A)} = \frac{A^p}{\Phi_p(U, A)} \;\in\; R_\gamma, \qquad E_p \;:=\; \frac{1}{\widetilde{Q}_p^{\mathrm{rev}}(A / U)} = \frac{U^p}{\Phi_p(U, A)} \;\in\; R_\gamma,$$
> where $\widetilde{Q}_p^{\mathrm{rev}}(V) := \sum_{j=0}^p \tilde{c}_{p-j} V^j$ also has NO roots in $\mathbb{F}_p$. Form the **Frobenius-$p$ 3-active / 0-empty leaf partition of unity**:
> $$W_1 := H_{1,-}^p, \qquad W_2 := H_{1,+}^p H_{2,-}^p, \qquad W_3 := H_{1,+}^p H_{2,+}^p \qquad (W_1 + W_2 + W_3 = 1),$$
> and the three explicit $t R_\gamma$-errors:
> $$e_1 \;:=\; t\, B_{1,-}^p\, E_p \;\in\; t R_\gamma, \qquad e_2 \;:=\; t\, H_{1,+}^p\, B_{2,-}^p\, E_0 \;\in\; t R_\gamma,$$
> $$e_3 \;:=\; t^{p-1} \sum_{j=0}^p \tilde{c}_j\, H_{1,+}^{p-j} B_{1,+}^j H_{2,+}^j B_{2,+}^{p-j} \;\in\; t^{p-1} R_\gamma.$$
> Then:
> 1. **Exact Three-Leaf Identities:** $\frac{W_1 F}{\Phi_p} = W_1 + e_1$, $\frac{W_2 F}{\Phi_p} = W_2 + e_2$, and $\frac{W_3 F}{T} = W_3 + e_3$ hold identically in $K^*(U, A, S)$.
> 2. **Exact Single-Equation Global-$(K^*)^2$ Identity (Zero-Krull, Chvátal `0`, $O(1)$ complexity):**
>    $$\frac{T}{F} \;=\; \frac{e_1 + e_2 + W_3}{1 + e_1 + e_2 + e_3} \;\in\; R_\gamma^{\mathrm{alg}},$$
>    and for **EVERY** global denominator bound $c \in K^*$ with $c / T \in R_\gamma^{\mathrm{alg}}$ (e.g., via one `C2` inverse $E_S$ for anisotropic $S(X)$),
>    $$\frac{c}{F} \;=\; \frac{c}{T} \cdot \frac{e_1 + e_2 + W_3}{1 + e_1 + e_2 + e_3} \;\in\; R_\gamma^{\mathrm{alg}} \quad \text{on ALL of } (K^*)^2!$$

*Proof.* Since $B_{i,-} = z_i^{-1} H_{i,-}$ and $z_i H_{i,+} = t B_{i,+}$:
- Leaf 1: $W_1 (T / \Phi_p) = H_{1,-}^p \cdot (t / z_1^p) \cdot (U^p / \Phi_p) = t (H_{1,-} / z_1)^p E_p = t B_{1,-}^p E_p = e_1 \in t R_\gamma$.
- Leaf 2: $W_2 (T / \Phi_p) = H_{1,+}^p H_{2,-}^p \cdot (t / z_2^p) \cdot (A^p / \Phi_p) = t H_{1,+}^p B_{2,-}^p E_0 = e_2 \in t R_\gamma$.
- Leaf 3: For every $0 \le j \le p$,
  $$W_3 \cdot t^{-1} z_1^j z_2^{p-j} \;=\; t^{-1} \bigl(H_{1,+}^{p-j} (z_1 H_{1,+})^j\bigr)\bigl(H_{2,+}^j (z_2 H_{2,+})^{p-j}\bigr) \;=\; t^{j + (p-j) - 1} H_{1,+}^{p-j} B_{1,+}^j H_{2,+}^j B_{2,+}^{p-j} \;=\; t^{p-1} H_{1,+}^{p-j} B_{1,+}^j H_{2,+}^j B_{2,+}^{p-j}.$$
  Summing against $\tilde{c}_j$ gives $W_3 (\Phi_p / T) = e_3 \in t^{p-1} R_\gamma$.
- Gluing: Setting $M := (W_1 + W_2)/\Phi_p + W_3 / T$, we have $M \cdot F = (W_1 + W_2 + W_3) + e_1 + e_2 + e_3 = 1 + e_1 + e_2 + e_3 \in 1 + t R_\gamma$ and $M \cdot T = e_1 + e_2 + W_3 \in R_\gamma$; dividing yields $T / F = (M \cdot T) / (M \cdot F) = (e_1 + e_2 + W_3) / (1 + e_1 + e_2 + e_3) \in R_\gamma^{\mathrm{alg}}$ via ONE `C3` inversion!
- Every generator (`C2` inverses $E_0, E_p, E_S$ and `C4` primitives $H_{i,\pm}, B_{i,\pm}$) has exact valuation $\ge 0$ everywhere on $(K^*)^2$ (with $E_0, E_p$ cleared homogeneously over $\Phi_p(U, A)$, which vanishes only at $(U, A) = (0, 0)$ where $W_1 = W_2 = 0, W_3 = 1$ and $T / F = 1$). $\square$

---

## 2. Part 2 — Non-Constant-$S(X)$ & Residual $C_Y Y_1$ Char-2 ASW Towers

### 2.1 Theorem 2.1 (`NONCONST-S-RATIONAL-WITT-CONTRACTION-ALL-SLOTS`, `[Proved here]`)

Completely shatters Round 25 §5's non-constant-$S(X)$ wall (`Exp 2C (13)`, $S = 1 + t^2 X^2$) across **ALL FOUR** 2-basis slots $(r_t, r_X) \in \{0, 1\}^2$!

> **Theorem 2.1 (Fixed-$Q_S^4$ Rational Witt-Tower Contraction Across All 4 2-Basis Slots).**  
> Over any arbitrary-rank model $K^* \equiv \mathbb{F}_2((t))$, let $F(X_e, Y) = U^2 + C_U U + C_Y Y + C_0$ with $U = Y^2 + S(X_e) Y + E_0(X_e)$ on a ball $B = \{v(X_e) \ge \gamma_B\}$ (and identically on any bounded open annulus $A_e$ on which $Q_S$ has affine Gauss valuation, quantifying universally over $u \in A_e$), where $S(X_e)$ has unique dominant 2-basis slot $(r_t, r_X) \in \{0, 1\}^2$:
> $$S(X_e) \;=\; t^{r_t} X_e^{r_X} Q_S(X_e)^2 + R_S(X_e),$$
> with $Q_S(X_e) \in K^*[X_e]$ a unit/monomial-unit on $B$ ($\deg Q_S = d_Q$, $W_B(Q_S) = q_0$, $W_B(S) = \sigma = r_t + r_X \gamma_B + 2 q_0$) and $R_S(X_e)$ supported strictly in the OTHER THREE 2-basis slots $\neq (r_t, r_X)$ with $W_B(R_S) > \sigma$. Let $\lambda := \min\bigl(W_B(C_U) - 2\sigma,\, W_B(C_Y) - 3\sigma\bigr) > 0$, $M_0 := \max(\deg C_U, \deg C_Y)$, and set the **rational Witt gauge** $G(X_e) := N(X_e) / Q_S(X_e)^4$, $U_{\mathrm{new}} := U + G Y$.
> 1. **Exact Single-Shot Polynomial Identity over $Q_S^{12}$:** Multiplying by $Q_S^{12}$ (a perfect square preserving ALL 4 2-basis slots!) gives the exact identity in $\mathbb{F}_2[Y, S, E_0, C_U, C_Y, C_0, N, Q_S]$:
>    $$Q_S^{12} F \;=\; Q_S^4(Q_S^4 U_{\mathrm{new}})^2 + (Q_S^8 C_U + N^2)(Q_S^4 U_{\mathrm{new}}) + \bigl(Q_S^{12} C_Y + Q_S^8 C_U N + Q_S^4 S N^2 + N^3\bigr) Y + \bigl(Q_S^{12} C_0 + Q_S^4 N^2 E_0\bigr).$$
> 2. **Exact Denominator Saturation at $Q_S^4$ FOREVER ($e_0 = 1 \to e_1 = 3 \to e_2 = 4 \to e_3 = 4 \to \dots$):**
>    - **Step 0 ($e_0 = 1$):** Extracting $n_0 := \sqrt{\operatorname{slot}_{r_t, r_X}(C_{Y,0}^{< 3\sigma + 2\lambda})}$ and setting $G_0 := n_0 / Q_S$ gives $C_{U,1} = C_{U,0} + n_0^2 / Q_S^2$ (denom $Q_S^2$) and $(r_t, r_X)$-slot $C_{Y,1}^{(r_t, r_X)}$ over denom $Q_S^3$, which cleared to an even power sits over $Q_S^4$ with $W_B(C_{Y,1}^{(r_t, r_X)}) \ge 3\sigma + \frac{3}{2}\lambda$.
>    - **Step 1 ($e_1 = 3$):** Extracting $m_1$ from $Q_S^4 C_{Y,1}^{(r_t, r_X)}$ yields $G_1 := m_1 / Q_S^3$ (and embedded uniformly over $Q_S^4$ as $n_1 / Q_S^4$ with $n_1 = m_1 Q_S$ via the common even denominator $Q_S^6 C_{Y,1}$); then $C_{U,1} G_1$ has denom $Q_S^5$, which cleared to an even power sits over $Q_S^6$.
>    - **Steps $k \ge 2$ ($e_k = 4$ FOREVER!):** Extracting $n_k$ from $Q_S^6 C_{Y,k}^{(r_t, r_X)}$ (below the shifted threshold $3\sigma + 2\lambda + 6 q_0$) yields $G_k := n_k / Q_S^4$, for which BOTH $t^{r_t} X_e^{r_X} Q_S^2 G_k^2 = t^{r_t} X_e^{r_X} n_k^2 / Q_S^6$ AND $C_{U,1} G_k = (Q_S^2 C_{U,1}) n_k / Q_S^6$ stay strictly at the **EXACT same even denominator $Q_S^6$** forever!
>    - **Slot Orthogonality:** The non-principal term $R_S n_k^2 / Q_S^8$ lies strictly outside slot $(r_t, r_X)$ (since $n_k^2 / Q_S^8$ is a perfect square in slot $(0, 0)$ and $R_S$ has zero $(r_t, r_X)$-component!), so it NEVER re-enters the $(r_t, r_X)$ slot!
>    - **The $\frac{3}{4}\lambda$-Barrier:** For all $k \ge 1$, $W_B(G_k) \ge \sigma + \frac{3}{4}\lambda$, so BOTH cubic errors $G_k^3$ ($W_B \ge 3\sigma + \frac{9}{4}\lambda > 3\sigma + 2\lambda$) AND $G_0 G_k^2$ ($W_B \ge 3\sigma + \frac{1}{2}\lambda + 2 \cdot \frac{3}{4}\lambda = 3\sigma + 2\lambda$) lie AT OR ABOVE the target $3\sigma + 2\lambda$, while $G_0^2 G_k$ is ALREADY absorbed inside $C_{U,1} G_k$!
> 3. **Uniform Degree Bound, Gap Halving & Single-Sentence FO Transfer:** Setting $N_{\mathrm{tot}} := n_0 Q_S^3 + \sum_{k \ge 1} n_k \in K^*[X_e]$ satisfies $\deg(N_{\mathrm{tot}}) \le M_0 + 3 d_Q$, halves the gap $\Delta_k := (3\sigma + 2\lambda + 6 q_0) - W_B(Q_S^6 C_{Y,k}^{(r_t, r_X)})$ at every step $k \ge 2$ ($2\Delta_{k+1} \le \Delta_k$), and transfers to ALL arbitrary-rank $K^* \equiv \mathbb{F}_2((t))$ via ONE fraction-free $\mathcal{L}_{\mathrm{val}}$-sentence asserting $\exists N_{\mathrm{tot}}$ ($\deg \le M_0 + 3 d_Q$) with
>    $$2 W_B(N_{\mathrm{tot}}) \ge 2\sigma + \lambda + 8 W_B(Q_S) \quad \wedge \quad W_B\!\left(\operatorname{slot}_{r_t, r_X}\!\bigl(Q_S^{12} C_Y + Q_S^8 C_U N_{\mathrm{tot}} + Q_S^4 S N_{\mathrm{tot}}^2 + N_{\mathrm{tot}}^3\bigr)\right) \ge 3\sigma + 2\lambda + 12 W_B(Q_S).$$
> 4. **Zero-Square-Product Corollary:** Consequently $S \cdot C_Y^{\mathrm{new}}$ has ZERO $(0, 0)$-slot square terms below $4\sigma + 2\lambda$!

Verified symbolically in 8 variables and live across ALL 4 2-basis slots — including $S = 1 + t^2 X^2$, live multi-slot $R_S$, ODD-$X$ slot `(0, 1)` on $B = \{v(X) \ge 1\}$, ODD-$t$ slot `(1, 0)`, AND live **$q_0 = W_B(Q_S) = 1$ regressions** ($Q_S = t + t^2 X$ in BOTH slots `(0, 0)` and `(0, 1)`, actively exercising the `[target_wb, target_wb + 6 q_0)` band and exact un-truncated `target_wb + 12 q_0` bound!) — in [Exp 2A Checks 1–7](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1272-L1419).

---

### 2.2 Theorem 2.2 (`GALOIS-CONJUGATE-NORM-SHEET-DECOUPLING`, `[Proved here]`)

> **Theorem 2.2 (Galois-Conjugate Norm Sheet Decoupling Along Non-Rational AS Branches $U = 0$).**  
> Let $F(X, Y) = U^2 + C_U U + C_Y Y + C_0$ with $U = Y^2 + S(X) Y + E_0(X)$ in characteristic $2$, and define the **Galois-conjugate factor** $D_{\mathrm{conj}}(X, Y) := C_Y(Y + S(X)) + C_0$ and **Galois norm** $N_F(X) := C_0^2 + S C_Y C_0 + E_0 C_Y^2 \in K^*[X]$.
> 1. **Exact Symbolic Norm Identity:** In $\mathbb{F}_2[Y, S, E_0, C_U, C_Y, C_0]$,
>    $$D_{\mathrm{conj}}(X, Y)\cdot F(X, Y) \;=\; D_{\mathrm{conj}}(X, Y)\, U^2 \;+\; \bigl(C_U D_{\mathrm{conj}}(X, Y) + C_Y^2\bigr)\, U \;+\; N_F(X),$$
>    eliminating $Y$ from the $U^0$-term identically! Under the Galois involution $\iota(Y) := Y + S(X)$, $U$ is strictly invariant ($\iota(U) = U$), and under any $U$-translation $U \mapsto U + h(X)$ ($C_0 \mapsto C_0 + h^2 + C_U h$), $N_F$ obeys the exact shift law
>    $$N_F^{\mathrm{new}} \;=\; N_F + S C_Y(h^2 + C_U h) + (h^4 + C_U^2 h^2).$$
> 2. **Exact One-Step Valuation Collapse on Non-Rational AS Sheet 1 ($v(Y_1) > \sigma$):** Whenever $v(C_0) > v(C_Y S)$ along the non-rational Artin–Schreier branch $Y_1(X) = \sum_{j \ge 0} E_0^{2^j} / S^{2^{j+1} - 1}$ ($U(X, Y_1) = 0$), we have $D_{\mathrm{conj}}(X, Y_1) \in (C_Y S)(1 + t \mathcal{O}_{K^*})$, so
>    $$v\bigl(F(X, Y_1)\bigr) \;=\; v\bigl(N_F(X)\bigr) - v\bigl(C_Y(X) S(X)\bigr)$$
>    is computed **EXACTLY in ONE algebraic step** over $K^*[X]$ without ever truncating $Y_1(X)$! In particular, Round 25's Rank-2 ASW degree-doubling obstruction $G(X, Y) = (Y^2 + Y + t^2 X)^2 + c t (Y + t^2 X) + c^2 t^2$ collapses immediately via $N_G(X) = c^2 t^6 X^2 + c^3 t^3 + c^4 t^4$!

Verified symbolically and on BOTH R25's Rank-2 obstruction $G$ and a live non-constant-$S(X)$ coupled Sheet-1 / Sheet-2 witness ($S = 1 + t^2 X^2$) in [Exp 2B Checks 8–11](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1421-L1512).

---

### 2.3 Theorem 2.3 (`CHAR2-CUBIC-RESOLVENT-EXACT-S-RECOVERY`, `[Proved here]`)

When $\gcd(A_2, A_1) = 1$ (as engineered in `#450 BOSS-R26-P1A(b)` to shatter Round 25's $\gcd(A_2, A_1)$ trick!), how do we algorithmically recover $(S_{\mathrm{true}}(X), B(X))$ directly from raw expanded $F(X, Y) = Y^4 + A_2(X) Y^2 + A_1(X) Y + A_0(X)$?

> **Theorem 2.3 (Char-2 Cubic Resolvent Exact Zero-$\delta^3$ $S$-Recovery).**  
> For any char-2 degree-4 ASW tower $F = W^2 + B W + B^2 + T$ with $W = Y^2 + S_{\mathrm{true}}(X) Y + E_0(X)$, the raw $Y$-coefficients satisfy $A_3 = 0$, $A_2 = S_{\mathrm{true}}^2 + B$, and $A_1 = B S_{\mathrm{true}}$. Eliminating $B = A_2 + S_{\mathrm{true}}^2$ shows $S_{\mathrm{true}}(X) \in K^*[X]$ is an exact polynomial root of the monic depressed cubic resolvent
> $$P_{\mathrm{res}}(S) \;:=\; S^3 + A_2(X)\, S + A_1(X) \;=\; 0.$$
> Crucially, in characteristic $2$, for **EVERY** approximation $S_j(X) \in K^*[X]$ with error $\delta_j := S_j + S_{\mathrm{true}}$, **the cubic term $\delta_j^3$ cancels identically**:
> $$P_{\mathrm{res}}(S_j) \;=\; S_j^3 + (S_{\mathrm{true}}^2 + B) S_j + B S_{\mathrm{true}} \;=\; S_j (S_j + S_{\mathrm{true}})^2 + B (S_j + S_{\mathrm{true}}) \;=\; S_j\, \delta_j^2 + B\, \delta_j.$$
> Consequently, whenever $S_0 := \sqrt{\operatorname{slot}_{0,0}(A_2)}$ is a $t$-unit and $v_t(\delta_j) < v_t(B)$, dividing $P_{\mathrm{res}}(S_j)$ by $S_j$ in $\mathbb{F}_2[[t]][X]$ satisfies
> $$\frac{P_{\mathrm{res}}(S_j)}{S_j} \;=\; \delta_j^2 + \frac{B}{S_j}\, \delta_j, \qquad v_t(\delta_j^2) = 2 v_t(\delta_j) < v_t(B) + v_t(\delta_j),$$
> so taking the exact square root of the minimum-$t$-valuation slice $\sqrt{\operatorname{lt}_t(P_{\mathrm{res}}(S_j) / S_j)}$ recovers the exact leading term of $\delta_j$ at every step until $P_{\mathrm{res}}(S_r) \equiv 0$, yielding $S_{\mathrm{true}} = S_r$ and $B = A_2 + S_r^2$ even when $\gcd(A_2, A_1) = 1$!

Verified symbolically in $\mathbb{F}_2[S_j, S_{\mathrm{true}}, B]$ AND on a live 2-step multi-term witness $S_{\mathrm{true}} = 1 + t^2 X^2 + t^5 X + t^7 X^3$ in [Exp 2C Check 12](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1514-L1568), and live in 1 exact step across all 4 parameter pairs of `#450 BOSS-R26-P1A(b)` in [Exp 4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1886-L1931).

---

## 3. Part 3 — Verbatim Global-$L^2$ Knockout of `#450 BOSS-R26-P1A(a)` (`Exp 3`)

- **Target Polynomial (ALL $1 \le k < m$, $p = 5$, spatial deg `10`, $\deg_Y = 5$, $\deg_X = 10$):**
  $$A(X) := t^k X(X - t^k), \quad U := Y + X^2 + t^k X, \quad S(X) := X^2 + 3 t^{2m},$$
  $$F_{k, m}^{\mathrm{P1A(a)}}(X, Y) \;:=\; \bigl(U^5 + A U^4 + 3 A^2 U^3 + A^3 U^2 + A^4 U + A^5\bigr) + t^{5k + 1} S(X)^5 \in \mathbb{F}_5[t][X, Y].$$
- **Adversarial Properties Verified Directly on Raw $F_{k, m}^{\mathrm{P1A(a)}}$:** Spatial deg `10`, $\deg_Y = 5$, $\deg_X = 10$, ALL 4 intermediate coefficients $A_4, A_3, A_2, A_1$ nonzero with translation-invariant $A_4 = A(X)$, $Q_5(W) = W^5 + W^4 + 3 W^3 + W^2 + W + 1$ irreducible of degree `5` over $\mathbb{F}_5$ (exhaustively verified against all linear & quadratic divisors), AND $Q_5'(W) = 4 W^3 + 4 W^2 + 2 W + 1$ irreducible of degree `3` over $\mathbb{F}_5$ (provably NOT $\mathrm{PGL}_2(\overline{L})$-equivalent to Artin–Schreier!).
- **100% Zero-Knowledge Algorithmic Recovery (ZERO Leakage of $(k, m, U, A, Q_5, S)$):**
  1. Read $A_{\mathrm{rec}} := A_4$ from raw $F$; compute $h_{\mathrm{alg}} := -A_3 / A_4$ via exact polynomial division `upx_divmod` in $\mathbb{F}_5(t)[X]$ (zero remainder!).
  2. Shift $U' := Y + h_{\mathrm{alg}} = U - 3 A$, killing $(U')^3$ identically!
  3. Extract $(\tilde{c}_4, \tilde{c}_3, \tilde{c}_2, \tilde{c}_1) = (1, 0, 2, 1)$ by exact polynomial divisions $\widetilde{A}_j / A_{\mathrm{rec}}^{5 - j}$, and extract $\tilde{c}_0 = 3$ as the $\mathbb{F}_5$-residue $\operatorname{res}_t(\mathrm{lc}_X(\widetilde{A}_0) / \mathrm{lc}_X(A_{\mathrm{rec}}^5))$. Verify $\widetilde{Q}_5(W') = W'^5 + W'^4 + 2 W'^2 + W' + 3$ is irreducible of degree `5` over $\mathbb{F}_5$.
  4. Extract $R_{\mathrm{rem}} := \widetilde{A}_0 - 3 A_{\mathrm{rec}}^5 = t^{5k+1} S^5$, verify $v_{\min}(R_{\mathrm{rem}}) = 5 s_{\mathrm{rec}} + 1 \equiv 1 \pmod 5$, take exact 5th roots of exponents to recover $S_{\mathrm{rec}}(X) = X^2 + 3 t^{2 m_{\mathrm{rec}}}$ and $m_{\mathrm{rec}}$, and verify $W^2 + 3$ is anisotropic over $\mathbb{F}_5$.
- **Single-Equation Global-$(K^*)^2$ Zero-Krull Certificate (`Theorem 1.5` at $p = 5$, `c = t^{5k + 10m + 1}`):**
  - Exact polynomial pullback of $F_{\mathrm{4v}}(t, U', A, X) = \widetilde{\Phi}_5(U', A) + t^{5 s_{\mathrm{rec}} + 1} S_{\mathrm{rec}}^5$ at $(t, U', A_{\mathrm{rec}}, X)$ equals raw $F_{k, m}^{\mathrm{P1A(a)}}$ identically.
  - **5 generators** (`S1 = C4(U'/(t^k S))`, `S2 = C4(A/(t^k S))`, `E0 = C2_{\widetilde{Q}_5}(U'/A)`, `E5 = C2_{\widetilde{Q}_5^{\mathrm{rev}}}(A/U')`, `ES = C2_{W^2+3}(X/t^m)`), **3 active / 0 empty leaves**, Frob $5^1 = 5$, Chvátal `0`, $O(1)$ complexity independent of $(k, m)$:
    $$\frac{t^{5 s_{\mathrm{rec}} + 10 m_{\mathrm{rec}} + 1}}{F_{\mathrm{4v}}} \;=\; \frac{e_1 + e_2 + W_3}{1 + e_1 + e_2 + e_3} \cdot E_S^5 \qquad (\texttt{rf\_eq == True!!}).$$
- **All 4 Alternating `0 / 1 mod 5` Regimes + Scale-$t^m$ Crossover + Deep Pole Verified on Raw $F_{k, m}^{\mathrm{P1A(a)}}$ across `(k, m) in {(1,2), (1,3), (2,4), (2,5)}` (`16/16` checks, [Exp 3](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1577-L1835)):**
  - Deep pole $X = t^{-2}$ (`5k - 20`, `0 mod 5`) $\to$ Unit $X = 1$ (`5k`, `0 mod 5`) $\to$ Root $X = t^k$ (`15k + 1`, `1 mod 5`) $\to$ Interior $X = t^{k+1}$ (`15k + 5`, `0 mod 5`) $\to$ Scale $X = t^m$ (`10k + 5m`, `0 mod 5`) $\to$ Boundary $X = t^{2m-k}$ (`5k + 10m`, `0 mod 5`) $\to$ Crossover $X = t^{2m-k+1}$ & Origin $(0, 0)$ (`5k + 10m + 1`, `1 mod 5`, exact global & $\mathcal{O}_L^2$-floor!).

---

## 4. Part 4 — Verbatim Global-$L^2$ Knockout of `#450 BOSS-R26-P1A(b)` (`Exp 4`)

- **Target Polynomial (ALL $1 \le k < m$ with $m \ge 2k + 1$, $p = 2$, spatial deg `8`, $\deg_Y = 4$):**
  $$S_{\mathrm{true}}(X) := 1 + t^{2k} X^2 + t^m X, \quad W_{\mathrm{true}} := Y^2 + S_{\mathrm{true}}(X) Y + t^{2k} X, \quad B(X) := t^{2m} X(X + t^k), \quad R(X) := X^2 + t^k X + t^{2k},$$
  $$F_{k, m}^{\mathrm{P1A(b)}}(X, Y) \;:=\; \bigl(W_{\mathrm{true}}^2 + B(X) W_{\mathrm{true}} + B(X)^2\bigr) + t^{4m + 1} R(X)^4 \in \mathbb{F}_2[t][X, Y].$$
- **Adversarial Properties Verified Directly on Raw $F_{k, m}^{\mathrm{P1A(b)}}$:** Spatial deg `8`, $\deg_Y = 4$, $A_3 = 0$, **$\gcd_{\mathbb{F}_2(t)[X]}(A_2, A_1) = 1$ identically** (verified via exact `upx_gcd`!), naive Stage-1 square root $S_0 = 1 + t^{2k} X^2$ vanishes at the pole $X = t^{-k}$ (while $v(S_{\mathrm{true}}(t^{-k})) = m - k$), and $C_Y^{(0)} = S_0^3 + A_2 S_0 + A_1$ sits at $v = 2m = \lambda \ll 4m = 2\lambda$ with live cross term $t^{2m+2k} X^4$.
- **100% Zero-Knowledge Algorithmic Recovery (`Theorem 2.3`, ZERO Leakage of $(k, m, S_{\mathrm{true}}, B, E_0, R)$):**
  1. Extract $S_0 := \sqrt{\operatorname{slot}_{0,0}(A_2)}$ from raw $A_2$.
  2. Run the general multi-step cubic resolvent loop (`Algorithm 2.3`) on $P_{\mathrm{res}}(S) = S^3 + A_2 S + A_1 = 0$: invert $S_{\mathrm{cur}} = 1 + R_S$ in $\mathbb{F}_2[[t]][X]$ mod $t^{v_t(C_{\mathrm{cur}}) + 1}$ and extract $\delta = \sqrt{\operatorname{lt}_t(C_{\mathrm{cur}} / S_{\mathrm{cur}})}$. Converges in **1 exact step** with $P_{\mathrm{res}}(S_{\mathrm{rec}}) \equiv 0$, recovering $S_{\mathrm{rec}} = S_{\mathrm{true}}$ and $B_{\mathrm{rec}} = A_2 + S_{\mathrm{rec}}^2$ (verifying $B_{\mathrm{rec}} S_{\mathrm{rec}} == A_1$).
  3. Extract $E_{0,\mathrm{rec}} := \sqrt{\operatorname{lt}_t(A_0 + B_{\mathrm{rec}}^2)}$ and $R_{\mathrm{rem}} := A_0 + B_{\mathrm{rec}}^2 + E_{0,\mathrm{rec}}^2 + B_{\mathrm{rec}} E_{0,\mathrm{rec}}$, verify $v_{\min}(R_{\mathrm{rem}}) = 2 s_{\mathrm{rec}} + 1 \equiv 1 \pmod 4$, take exact 4th roots of exponents to recover $R_{\mathrm{rec}}(X) = X^2 + t^{k_{\mathrm{rec}}} X + t^{2 k_{\mathrm{rec}}}$ and $k_{\mathrm{rec}}$, verify $W^2 + W + 1$ is anisotropic over $\mathbb{F}_2$, and form $W_{\mathrm{rec}} := Y^2 + S_{\mathrm{rec}} Y + E_{0,\mathrm{rec}}$.
- **Single-Equation Global-$(K^*)^2$ Zero-Krull Certificate (`Theorem 1.5` at $p = 2$, `c = t^{4m + 8k + 1}`):**
  - Exact polynomial pullback of $F_{\mathrm{4v}}(t, W, B, X) = (W^2 + B W + B^2) + t^{2 s_{\mathrm{rec}} + 1} R_{\mathrm{rec}}^4$ at $(t, W_{\mathrm{rec}}, B_{\mathrm{rec}}, X)$ equals raw $F_{k, m}^{\mathrm{P1A(b)}}$ identically.
  - **5 generators** (`S1 = C4(W / (t^{2m} R^2))`, `S2 = C4(B / (t^{2m} R^2))`, `E0 = C2_{W^2+W+1}(W/B)`, `E2 = C2_{W^2+W+1}(B/W)`, `ER = C2_{W^2+W+1}(X/t^k)`), **3 active / 0 empty leaves**, Frob $2^1 = 2$, Chvátal `0`, $O(1)$ complexity independent of $(k, m)$:
    $$\frac{t^{2 s_{\mathrm{rec}} + 8 k_{\mathrm{rec}} + 1}}{F_{\mathrm{4v}}} \;=\; \frac{e_1 + e_2 + W_3}{1 + e_1 + e_2 + e_3} \cdot E_R^4 \qquad (\texttt{rf\_eq == True!!}).$$
- **All 5 Alternating ODD/EVEN Regimes + Crossover $v(X) = 3k \to 3k+1$ Verified Along the LIVE Non-Rational AS Branch $W_{\mathrm{true}}(X, Y_1(X)) = 0$ on Raw $F_{k, m}^{\mathrm{P1A(b)}}$ across `(k, m) in {(1,3), (1,4), (2,5), (2,6)}` (`16/16` checks, [Exp 4](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r26_nonas_deg5_and_nonconst_asw.py#L1842-L2072)):**
  - Deep pole $X = t^{-(k+1)}$ (`4m + 1 - 8(k+1)`, ODD) $\to$ Unit $X = 1$ (`4m`, EVEN) $\to$ Root $X = t^k$ (`4m + 8k + 1`, ODD) $\to$ Interior $X = t^{k+1}$ (`4m + 4k + 2`, EVEN) $\to$ Boundary $X = t^{3k}$ (`4m + 8k`, EVEN) $\to$ Crossover $X = t^{3k+1}$ & Origin $(0, 0)$ (`4m + 8k + 1`, ODD, exact global & $\mathcal{O}_L^2$-floor!), with exact Hensel AS root $Y_1(X)$ computed to precision $4m + 8k + 16$ (`ls_solve_as_char2`).

---

## 5. Honest Epistemic Ledger & Remaining Walls for Round 27 (`[Open]`)

1. **General Arbitrary-Rank Non-AS Degree-$p$ Curves ($p \ge 5$, `[Open]`):** Theorem 1.1 closes all Inverted-AS curves ($p \ge 3$), Theorem 1.3 closes finite-depth tame-Weierstrass absorption ($m_1 < p \le D$, bounded precision $N \in \mathbb{N}$ / Rank-1 $\mathbb{F}_p((t))$), Theorem 1.4 closes bounded-annulus non-additive peeling, and Theorem 1.5 closes all anisotropic homogeneous forms $\Phi_p(U, A) + t^{p s + 1} S^p$ (even non-solvable $S_p$!). Two sharp walls remain `[Open]` for 100% arbitrary-rank closure of 2-variable degree-$p$ curves ($p \ge 5$): (i) **Rank-$\ge 2$ non-rational Weierstrass-tail roots** (`Proposition 1.3b`, $F_{\mathrm{r2}, D=5} = (t Y^2 + Y + t X)^2(1 + t Y) + c^2 t$), where finite-depth Euclidean–Tschirnhaus iterates stay in $\Delta_1$ with growing $X$-degree; and (ii) the **intermediate-winning child-disk refill loop**, where a non-AS $S_p$-curve has an intermediate coefficient $A_k$ ($1 \le k \le p - 1$) winning on a ball $B$, $\bar{A}_j(a) = 0$ ($j < k$) forces zoom into a child disk, and child-disk peeling refills $A_j^{\mathrm{new}}$ from $A_k \alpha_{\mathrm{child}}^{k-j}$.
2. **Non-Unit / Pole-Crossing Non-Constant $S(X)$ Without Homogeneous Form (`[Open]`):** Theorem 2.1 closes non-constant $S(X) = t^{r_t} X^{r_X} Q_S^2 + R_S$ on any ball $B$ (or affine-$v(Q_S)$ bounded annulus $A_e$) where $Q_S$ is a unit/monomial-unit, Theorem 2.2 decouples Sheet 1 algebraically via $N_F$, and Theorem 2.3 + Theorem 1.5 close arbitrary non-constant-$S(X)$ homogeneous ASW towers even when $S_0$ vanishes at poles and $\gcd(A_2, A_1) = 1$. What remains `[Open]` for 100% of char-2 degree-4 ASW towers is the **genuinely non-homogeneous** case where $v(C_Y) < 2 v(S) + \dots$ interacts with a zero of $S(X)$ inside a ball $B$ (requiring local splitting around the zeros of $S(X)$ into tame-Weierstrass disks plus punctured annuli of Theorem 2.1!).
3. **Zero-at-Infinity Non-Monic Curves (`[Proved here]` in R25 / preserved in R26):** Constant-$c$ Global-$(K^*)^2$ certificates in Theorems 1.1 & 1.5 apply strictly to $Y$-monic curves (or curves with globally bounded $\sup v(F) < +\infty$); non-monic curves with zeros at infinity require Weighted-Global $R_\gamma[X, Y]$ certificates (as proved in R25 `Proposition 1.3` and targeted in Track P1-2).
