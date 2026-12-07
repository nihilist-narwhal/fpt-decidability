# Round 21 · Track 3 — Separated-$c_0$ Conjugate Branch Splitting, Coarsening Residue Inheritance (Zero Char-$p$ AKE), & Live Global-$L^2 / L^3$ Knockouts of `BOSS-R21-3A`, `BOSS-R21-3B-1`, `BOSS-R21-3B-2`

**Author:** `p1-degp2-closure` (Track 3 · Pillar 1 Final Wall)  
**Companion Verifier:** [`lab_r21_sep_conjugate_and_multiscale.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r21_sep_conjugate_and_multiscale.py) (`66/66` exact symbolic checks, `STRICT_AST8 = 0/0/0/0/0/0/0/0`, `BAD_CALLS = []`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`, `EXIT = 0` under `/opt/homebrew/bin/python3 -u -W error`)  
**Compliance:** 100% `#151`-legal, **Zero-Krull** (only explicit algebraic `C4` switches, `C2` polynomial inverses, and standard Kochen operator $\gamma_p$; zero model-theoretic valuation rings, zero Krull/ultrafilter compactness, zero char-$p$ AKE).

---

## Executive Verdict & Epistemic Ledger

Round 21 Track 3 attacks the two final algebraic walls left open after Round 19 (`#310/#313/#315`) and Round 20 (`#328`):
1. **Separated-$c_0$ conjugate tubes** (`#312`'s $H_m^{\mathrm{sep}}$ and `#330`'s deep-splitting **`BOSS-R21-3A`** $H_{k, m}^{\mathrm{deepsep}}$ where conjugate branches agree mod $t^k$ for arbitrary $1 \le k < m$), including arbitrary tube degree $r = \deg_Y M \ge 2$ and extreme depth $\lambda_2 > 2 \lambda_1$.
2. **Multi-scale convex chains in arbitrary-rank $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$** without char-$p$ AKE (`#330`'s **`BOSS-R21-3B-1`** on $L^2$ and **`BOSS-R21-3B-2`** on $L^3$, plus a 3-scale incomparable wild char-2 monster $H_k^{\mathrm{3sc\text{-}AS}}$).

| Claim / Theorem / Boss | Status | Domain / Scope | Generators & Frobenius Power | Verifier Anchor |
|---|---|---|---|---|
| **Theorem `CONJUGATE-TRACE-NORM-SPLIT`** ($r = 2$, incl. extreme-depth $\lambda_2 > 2\lambda_1$ square-completion & $k$-agreeing conjugates) | `[Proved here]` | All $p \neq 2$, quadratic monic tube $M = (Y - \tau)^2 - \sigma$ | Pure-$X$ polynomial norm $R_0(X)$ & discriminant square-completion | `Exp 1A-1`, `1A-2` (`16` checks) |
| **Theorem `CAYLEY-HAMILTON-CONJUGATE-SPLIT`** (arbitrary tube degree $r = \deg_Y M \ge 2$) | `[Proved here]` | All primes $p \ge 2$, any monic $M(X, Y)$ | Characteristic poly $\chi_{c_0}(X; c_0) = A_0 M$, pure-$X$ Newton ratios | `Exp 1A-3` (`2` checks, $r = 3$ cubic) |
| **Global-$L^2$ Knockout of `#312` $H_m^{\mathrm{sep}}$** (ALL $m \ge 1$) | `[Proved here]` | **100% Global on $L^2 = \mathbb{F}_3((t))^2$** (ZERO Krull) | **`9` gens** (`8` `C4` + `1` `C2_1`), `9` active / `0` empty patches, Frob $3^2 = 9$ (outer) / $3^1 = 3$ (inner) | `Exp 1B` (`10` checks, $m \in \{1, 2\}$) |
| **Theorem `COARSENING-RESIDUE-INHERITS-MAXVAL` & Cor. `COARSENING-LIFT-TRANSFER`** | `[Proved here]` | **ALL** $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$ and **ALL** nonzero convex $\Delta \subseteq \Gamma^*$ (ZERO char-$p$ AKE!) | Direct first-order transfer of `(A1-loc)` & $\Phi_{n,d}^{\mathrm{proj}}$ + Hensel/mod-$\mathfrak{p}$ Zero-Krull lift | §2 (unconditional 6-line FO proof) |
| **Global-$L^2$ Knockout of 3-Scale Wild Char-2 Monster $H_k^{\mathrm{3sc\text{-}AS}}$** ($t^k \ll t^{k^2} \ll t^{k^3}$) | `[Proved here]` | **100% Global on $L^2 = \mathbb{F}_2((t))^2$** (ZERO Krull) | **`7` gens** (`6` `C4` + `1` `C2_AS`), `7` active / `2` empty cells (in $t^2 R_\gamma$), Frob $2^2 = 4$ | `Exp 2` (`13` checks, $k = 2$) |
| **Wild Char-2 $Y^2 + c(X)$ 2-Basis Witness vs. Pointless Sibling & Non-Constant AS Degree Drop** | `[Proved here]` / `[Verified on examples]` | $p = 2$, $L^2$ (`H_k` 100% Global on $L^2$) | Root witness $(1+t+t^2, 1+t^2+t^3)$; sibling: **`4` gens** (`3` `C4` + `1` `C2_AS`), single-eq `rf_eq` | `Exp 3` (`4` checks) |
| **Live Knockout: `#330 BOSS-R21-3A`** ($H_{k,m}^{\mathrm{deepsep}}$, ALL $1 \le k < m$) | `[Proved here]` | **100% Global on $L^2 = \mathbb{F}_3((t))^2$** (ZERO Krull) | **`12` gens** (`9` `C4` + `2` `C2_1` + `1` $\gamma_3(t X)$), `12` active / `0` empty patches, Frob $3^2 = 9$ (outer) / $3^1 = 3$ (inner), floor $4m+2k+1$ tight at $(0, t^k)$ | `Exp 4A` (`9` checks, $(k,m) \in \{(1,2),(1,3),(2,4)\}$) |
| **Live Knockout: `#330 BOSS-R21-3B-1`** ($H^{\mathrm{wild2}}$, ALL $1 \le k_1 < k_2 < k_3$) | `[Proved here]` | **100% Global on $L^2 = \mathbb{F}_2((t))^2$** (ZERO Krull) | **`3` gens** (`2` `C4` + `1` `C2_AS`), `3` active / `0` empty patches, Frob $2^1 = 2$, full single-eq `rf_eq`, floor $4k_3+1$ tight | `Exp 4B` (`6` checks, $(1,2,3),(2,3,4)$) |
| **Live Knockout: `#330 BOSS-R21-3B-2`** ($H^{\mathrm{ms3}}$, ALL $1 \le k_1 < k_2 < k_3$) | `[Proved here]` | **100% Global on $L^3 = \mathbb{F}_3((t))^3$** (ZERO Krull) | **`8` gens** (`6` `C4` + `2` `C2_1`), `8` active / `0` empty leaves, Frob $3^1 = 3$, full single-eq `rf_eq` | `Exp 4C` (`6` checks, $(1,2),(2,3),(3,5)$) |
| **Unconditional $\Phi(2, d, p) < \infty$ (all $d, p$) & coupled $n \ge 3$ surfaces** | `[Open]` | General arbitrary-rank $K^*$, singular-point zooms & wild $p \mid d$ non-constant AS loops | Explicitly isolated in §4; **NOT claimed proved** | §4 |

---

## §1. Conjugate Depth Splitting for Separated-$c_0$ Tubes (All Degrees $r \ge 2$ & Extreme Depths)

### 1.1 Theorem `CONJUGATE-TRACE-NORM-SPLIT` ($r = 2$, Including Extreme-Depth $\lambda_2 > 2 \lambda_1$) `[Proved here]`

**Setup.** Let $K$ be a valued field of characteristic $p \neq 2$, $M(X, Y) = (Y - \tau(X))^2 - \sigma(X) \in K[X, Y]$ a quadratic tube with $Y$-roots $\alpha_\pm(X) = \tau(X) \pm \sqrt{\sigma(X)}$ in $\overline{K(X)}$, and let $H(X, Y) \in K[X, Y]$ have $M$-adic expansion
$$H(X, Y) = M^2 + c_1(X, Y) M + c_0(X, Y), \qquad \deg_Y c_0 \le 1.$$
Write $W = Y - \tau(X)$ and $c_0(X, Y) = \alpha_1(X) W + \alpha_0(X)$.

**Theorem (`CONJUGATE-TRACE-NORM-SPLIT`, `[Proved here]`).** Define the conjugate multiplier $B_0(X, Y) := \alpha_0(X) - \alpha_1(X) W \in K[X, Y]$, the pure-$X$ norm $R_0(X) := \alpha_0(X)^2 - \alpha_1(X)^2 \sigma(X) \in K[X]$, the pure-$X$ trace $T_0(X) := c_0 + B_0 = 2 \alpha_0(X) \in K[X]$, and $A_0(X) := -\alpha_1(X)^2 \in K[X]$. Then the following two identities hold in $K[X, Y]$ identically:
1. **(Pure-$X$ Conjugate Norm Identity):**
   $$B_0(X, Y) \cdot c_0(X, Y) = R_0(X) + A_0(X) \cdot M(X, Y).$$
2. **(Extreme-Depth Discriminant Square-Completion):** Setting $E(X, Y) := B_0 c_1 + A_0 \in K[X, Y]$,
   $$4 B_0(X, Y)^2 \cdot H(X, Y) = \bigl(2 B_0(X, Y) M(X, Y) + E(X, Y)\bigr)^2 + \bigl(4 B_0(X, Y) R_0(X) - E(X, Y)^2\bigr).$$

*Proof.*
For (1): $B_0 c_0 = \alpha_0^2 - \alpha_1^2 W^2 = \alpha_0^2 - \alpha_1^2 (M + \sigma) = R_0(X) - \alpha_1(X)^2 M$.
For (2): Multiply $H = M^2 + c_1 M + c_0$ by $4 B_0^2$ and substitute (1):
$$4 B_0^2 H = 4 B_0^2 M^2 + 4 B_0 (B_0 c_1 + A_0) M + 4 B_0 R_0 = (2 B_0 M + E)^2 + (4 B_0 R_0 - E^2). \qquad \square$$

**Why (2) defeats the extreme-depth trap $\lambda_2 > 2 \lambda_1$ (and $k$-agreeing conjugates):**
Suppose along $\alpha_-(X)$ we have $v(c_0(\alpha_-)) = \lambda_1$ (odd) and along $\alpha_+(X)$ we have $v(c_0(\alpha_+)) = \lambda_2 > 2 \lambda_1$ (odd), even when $\alpha_+ - \alpha_- = 2\sqrt{\sigma} \equiv 0 \pmod{t^k}$!
- A naïve multiplication by $B_0$ alone yields $B_0 H = B_0 M^2 + (B_0 c_1 + A_0) M + R_0$. Near $Y = \alpha_+ + t^{\lambda_2/2}$ (so $v(M) \approx \lambda_2/2 + k$), the linear term $A_0 M$ has valuation $\approx 2\lambda_1 - 2k + \lambda_2/2 + k$, which can strictly BEAT $B_0 M^2$ (valuation $\lambda_1 + \lambda_2 + 2k$) whenever $\lambda_2 > 2\lambda_1$!
- **Square-completion (2) completely absorbs $E M$ into the square $(2 B_0 M + E)^2$ (EVEN valuation) AND pointlessness forces strict dominance $v(4 B_0 R_0) < 2 v(E)$!** Specifically, in the non-degenerate extreme-depth regime ($\lambda_2 > \max(2\lambda_1, 4k)$ odd, $v(c_1(\alpha_+)) > 2k$, $v(\partial_Y c_1) > k$, $v(\sqrt{\sigma}) = k$):
  1. Expanding $H(\alpha_+ + u) = c_0(\alpha_+) + L_+ u + Q_+ u^2 + O(u^3)$ with $L_+ := 2\sqrt{\sigma}\, c_1(\alpha_+) + \alpha_1$ and $v(Q_+) = 2k$, pointlessness of $H$ near $\alpha_+$ rules out a Hensel root at $v(u) = \lambda_2 - v(L_+) > k$, forcing $v(L_+) > k + \lambda_2/2$.
  2. Since $B_0(\alpha_+) = c_0(\alpha_+) - 2\sqrt{\sigma}\,\alpha_1 = c_0(\alpha_-)$ has valuation $\lambda_1 < \lambda_2$, we have $v(\alpha_1) = \lambda_1 - k$, and $v(L_+) > k + \lambda_2/2 > \lambda_1 - k$ forces $v(c_1(\alpha_+)) = \lambda_1 - 2k$.
  3. Substituting $B_0(\alpha_+) = c_0(\alpha_+) - 2\sqrt{\sigma}\,\alpha_1$ into $E(\alpha_+) = B_0(\alpha_+) c_1(\alpha_+) - \alpha_1^2$ gives
     $$E(\alpha_+) = -\alpha_1 L_+ + c_0(\alpha_+) c_1(\alpha_+),$$
     whose two terms have valuations $v(-\alpha_1 L_+) > \lambda_1 + \lambda_2/2$ and $v(c_0(\alpha_+) c_1(\alpha_+)) = \lambda_1 + \lambda_2 - 2k > \lambda_1 + \lambda_2/2$ (as $\lambda_2 > 4k$); hence **$2 v(E(\alpha_+)) > 2\lambda_1 + \lambda_2 = v(4 B_0(\alpha_+) R_0)$** automatically!
  4. Therefore $4 B_0 R_0 - E^2$ is **strictly dominated by $4 B_0 R_0$ (ODD valuation $2\lambda_1 + \lambda_2$)** and has opposite parity to $(2 B_0 M + E)^2$ (EVEN), preventing cancellation!
- Verified in `Exp 1A-1` on `#312`'s $H_m^{\mathrm{sep}}$ ($m = 1, 2$) and in `Exp 1A-2` on the $k$-agreeing family
  $$H_{k, m}^{\mathrm{deep}} = \operatorname{Norm}_{\alpha}\!\bigl((Y - \alpha)^2 + t^{6m+1} + t^{2m+1}(\alpha - 1 - t^k)^2\bigr), \quad \alpha_\pm = 1 \pm t^k\sqrt{1 + t X^2}$$
  where $\lambda_1 = 2m + 4k + 1$ and $\lambda_2 = 6m + 2k + 1$, so true extreme-depth $\lambda_2 > 2\lambda_1$ holds iff **$m \ge 3k + 1$**! Tested live across BOTH moderate cases $(1, 2), (2, 3)$ AND true extreme-depth cases **$(1, 4)$** ($\lambda_1 = 13, \lambda_2 = 27 > 26$; at killer point $Y = \alpha_+ + t^{3m}$, $v((2B_0 M_k+E)^2) = 52$ EVEN, $v(B_0 R_0 - E^2) = v(B_0 R_0) = 53$ ODD $< 70 = v(E^2)$!) and **$(1, 5)$** ($\lambda_1 = 15, \lambda_2 = 33 > 30$) (`16` exact checks).

---

### 1.2 Theorem `CAYLEY-HAMILTON-CONJUGATE-SPLIT` (Arbitrary Tube Degree $r = \deg_Y M \ge 2$) `[Proved here]`

**Theorem (`CAYLEY-HAMILTON-CONJUGATE-SPLIT`, `[Proved here]`).** Let $K$ be a field of arbitrary characteristic $p \ge 2$, let $M(X, Y) \in K[X][Y]$ be monic of degree $r \ge 2$ in $Y$, and let $c_0(X, Y) \in K[X][Y]$ have $\deg_Y c_0 < r$. Let $\mathcal{M}_{c_0}(X) \in \operatorname{Mat}_{r \times r}(K[X])$ be the matrix of multiplication by $c_0$ on the free $K[X]$-module $K[X][Y]/(M)$ in the power basis $\{1, Y, \dots, Y^{r-1}\}$, and let
$$\chi_{c_0}(X; Z) := \det\bigl(Z I_r - \mathcal{M}_{c_0}(X)\bigr) = Z^r + s_1(X) Z^{r-1} + \dots + s_r(X) \in K[X][Z].$$
Then:
1. There exists a unique polynomial $A_0(X, Y) \in K[X, Y]$ such that identically in $K[X, Y]$,
   $$\chi_{c_0}\bigl(X; c_0(X, Y)\bigr) = A_0(X, Y) \cdot M(X, Y).$$
2. Defining $B_0(X, Y) := -\bigl(c_0^{r-1} + s_1(X) c_0^{r-2} + \dots + s_{r-1}(X)\bigr) \in K[X, Y]$ and $R_0(X) := s_r(X) = (-1)^r \operatorname{Norm}_{K[X][Y]/(M)}(c_0) \in K[X]$, we have identically
   $$B_0(X, Y) \cdot c_0(X, Y) = R_0(X) - A_0(X, Y) \cdot M(X, Y).$$
3. On any $X$-domain where the $r$ roots $\alpha_1, \dots, \alpha_r$ of $M(X, \cdot)$ yield separated conjugate valuations $v(c_0(\alpha_1)) < v(c_0(\alpha_2)) < \dots < v(c_0(\alpha_r))$, setting $s_0 := 1$, the pure-$X$ Newton ratios $s_k(X) / s_{k-1}(X)$ ($k = 1, \dots, r$) satisfy $v(s_k(X)/s_{k-1}(X)) = v(c_0(\alpha_k))$, recovering EVERY conjugate depth threshold via pure-$X$ `C4` switches without solving for the roots $\alpha_i(X)$!

*Proof.* By the Cayley–Hamilton theorem over the commutative ring $K[X]$, the endomorphism $\chi_{c_0}(X; \mathcal{M}_{c_0}(X))$ vanishes identically on $K[X][Y]/(M)$. Evaluating on $1 \bmod M$ gives $\chi_{c_0}(X; c_0(X, Y)) \equiv 0 \pmod{M(X, Y)}$ in $K[X][Y]$, proving (1). Rearranging $c_0^r + \dots + s_{r-1} c_0 + s_r = A_0 M$ yields (2). For (3), the eigenvalues of $\mathcal{M}_{c_0}(X)$ are $c_0(X, \alpha_1), \dots, c_0(X, \alpha_r)$, so $(-1)^k s_k(X)$ is the $k$-th elementary symmetric polynomial in $\{c_0(\alpha_i)\}$; when the valuations are strictly ordered, the dominant term of $s_k(X)$ has valuation $\sum_{i=1}^k v(c_0(\alpha_i))$, whence $v(s_{k}(X)/s_{k-1}(X)) = v(c_0(\alpha_k))$ identically. $\square$

Verified explicitly in `Exp 1A-3` (`2` exact checks) for the irreducible cubic tube $M_3 = Y^3 + 2 Y + (1 + t X)$ over $\mathbb{F}_3[t, X]$ with separated quadratic remainder $c_0 = t^3 Y^2 + t^5 Y + t^7$: all three characteristic coefficients $s_1, s_2, s_3 \in \mathbb{F}_3[t, X]$ are $Y$-free and $\chi_{c_0}(X; c_0) = A_0 M_3$ with exact zero remainder!

---

### 1.3 Live 100% Global-$L^2$ Zero-Krull Knockout of `#312` $H_m^{\mathrm{sep}}$ (`9` gens, `0` empty cells, ALL $m \ge 1$) `[Proved here]`

Recall `#312`'s separated-$c_0$ benchmark over $L = \mathbb{F}_3((t))$ ($m \ge 1$, $u = 1 + t X^2$, $\phi = Y^2 - u$):
$$H_m^{\mathrm{sep}}(X, Y) = \bigl(Y^2 + u + t^{4m+1} + t^{2m+1}(2 + t X^2)\bigr)^2 - u (Y + t^{2m+1})^2.$$
Multiplying by $(Y + 1)^2$ exploits the exact char-3 identity $(Y + 1)^2 (Y + 2 + t X^2) \equiv (Y + 1 + t X^2)\phi + t^2 X^4 \pmod 3$, giving the exact decomposition
$$(Y + 1)^2 H_m^{\mathrm{sep}} = (Y + 1)^2 \phi^2 + \widetilde{c}_1 \phi + C_{\mathrm{odd}},$$
where $\widetilde{c}_1 = (Y+1)^2 c_1 + t^{2m+1} u (Y + 1 + t X^2)$ and
$$C_{\mathrm{odd}} = u t^{2m+3} X^4 + u (Y+1)^2 t^{4m+1}(1 - t) + (Y+1)^2 \bigl(t^{4m+1} + t^{2m+1}(2 + t X^2)\bigr)^2.$$
Notice the leading anisotropic pair in $C_{\mathrm{odd}}$:
$$D_{\mathrm{odd}, 6} = t^{2m+3} X^4 + (Y + 1)^2 t^{4m+1} = t^{2m+3} X^4 \bigl(1 + W_{XY}^{-2}\bigr), \qquad W_{XY} := \frac{X^2}{t^{m-1}(Y + 1)}!$$
Because $1 + W_{XY}^{-2}$ is an anisotropic char-3 sum of squares, ONE single global `C2_1` inverse $C_{2,w} := (1 + W_{XY}^2)^{-1}$ gives BOTH $(1 + W_{XY}^2)^{-1}$ and $(1 + W_{XY}^{-2})^{-1} = 1 - C_{2,w} \in R_\gamma$!

**Global-$L^2$ Certificate (`9` active / `0` empty patches, `8` `C4` switches + `1` `C2_1` inverse = `9` gens, Frobenius $3^2 = 9$ outer / $3^1 = 3$ inner):**
- **8 `C4` switches:** $u_X = t X$, $u_{YX} = Y / X$, $u_Y = t Y$, $u_{Y1} = Y + 1$, $u_{p1} = \phi / t^m$, $u_{wX} = X^2 / t^{m-1}$, $u_{pX} = \phi / (t^{m+1} X^2)$, $u_{p2} = \phi / t^{2m}$.
- **1 `C2_1` inverse:** $C_{2, w} = (1 + W_{XY}^2)^{-1}$.
- **9 active / 0 empty patches covering 100% of $L^2$:**
  - `P1` ($v(X) \le -1, v(Y) \le v(X)$, $D_1 = Y^4$);
  - `P2` ($v(X) \le -1, v(Y) \ge v(X) + 1$, $D_2 = t^2 X^4$, since $v(t X^2) = 1 + 2 v(X)$ is ODD so $\phi \sim -t X^2$);
  - `P3` ($v(X) \ge 0, v(Y) \le -1$, $D_3 = Y^4$);
  - `P4` / `P5` ($v(X) \ge 0, v(Y) \ge 0, v(Y+1) \ge 1$, the $-\alpha$ branch: $D_4 = \phi^2$ vs. $D_5 = t^{2m+1}$);
  - `P6` / `P7` ($v(X) \ge 0, v(Y) \ge 0, v(Y+1) = 0, v(X^2) \le m - 1$, the $+\alpha$ middle annulus: $D_6 = (Y+1)^2 \phi^2$ vs. $D_7 = D_{\mathrm{odd}, 6}$ via $1 - C_{2,w}$);
  - `P8` / `P9` ($v(X) \ge 0, v(Y) \ge 0, v(Y+1) = 0, v(X^2) \ge m$, the $+\alpha$ inner core: $D_8 = (Y+1)^2 \phi^2$ vs. $D_9 = (Y+1)^2 t^{4m+1}$).
- **Complexity invariance:** Strictly **`[9, 9, 9, 9]`** generators across ALL $m \in \{1, 10, 100, 1000\}$ (Chvátal rank `0`). Verified symbolically in `Exp 1B` (`10` checks) for $m = 1, 2$!

---

## §2. Arbitrary-Rank Coarsening Residue Inheritance (Zero Char-$p$ AKE!) & Wild Char-2 Multi-Scale Knockouts

### 2.1 Theorem `COARSENING-RESIDUE-INHERITS-MAXVAL` & Cor. `COARSENING-LIFT-TRANSFER` `[Proved here]`

A major conceptual hurdle in Round 19/20 for arbitrary-rank models $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$ with multi-scale convex chains $\{0\} \subsetneq \Delta_1 \subsetneq \dots \subsetneq \Delta_r \subsetneq \Gamma^*$ was: *without char-$p$ AKE, we do NOT know whether an intermediate residue field $\kappa(\mathfrak{p}_j) = \mathcal{O}_{\mathfrak{p}_j} / \mathfrak{p}_j$ (where $\mathfrak{p}_j = \{x \in K^* : v(x) > \Delta_j\}$) is elementarily equivalent to $\mathbb{F}_p((t))$!*

The following 6-line theorem bypasses char-$p$ AKE completely: **$\kappa(\mathfrak{p})$ unconditionally inherits every universal-existential maximum-valuation property AND finite Zero-Krull transfer from $K^*$!**

**Theorem (`COARSENING-RESIDUE-INHERITS-MAXVAL`, `[Proved here]`).** Let $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$ with value group $\Gamma^*$, let $\Delta \subseteq \Gamma^*$ be ANY nonzero convex subgroup (necessarily containing the minimal positive element $1 = v(t)$ since $\Gamma^*$ is a $\mathbb{Z}$-group), let $\mathfrak{p} = \{x \in K^* : v(x) > \Delta\}$ be the corresponding non-maximal prime ideal of $\mathcal{O}_{K^*}$, and let $\kappa(\mathfrak{p}) = \mathcal{O}_{\mathfrak{p}} / \mathfrak{p}$ equipped with the induced discrete-bottomed valuation $\bar{v} : \kappa(\mathfrak{p})^\times \to \Delta$ (with uniformizer $\bar{t} = t + \mathfrak{p}$ and residue field $\mathbb{F}_p$). Then for EVERY $n \ge 1$ and $d \ge 1$:
1. **(`(A1-loc)` & $\Phi_{n, d}^{\mathrm{proj}}$ Inheritance):**
   - **(Homogeneous / Projective):** For every homogeneous polynomial $\bar{F}(\mathbf{X}) \in \mathcal{O}_{\kappa(\mathfrak{p})}[\mathbf{X}]$ of degree $\le d$ that has NO nontrivial zero in $\kappa(\mathfrak{p})^n$, there exists $\delta \in \Delta_{\ge 0}$ such that for all **primitive** $\mathbf{x} \in \mathcal{O}_{\kappa(\mathfrak{p})}^n$ (i.e. $\min_i \bar{v}(x_i) = 0$),
     $$\bar{v}\bigl(\bar{F}(\mathbf{x})\bigr) \le \delta.$$
   - **(Affine on $\mathcal{O}_{\kappa(\mathfrak{p})}^n$):** For every (not necessarily homogeneous) polynomial $\bar{F}(\mathbf{X}) \in \mathcal{O}_{\kappa(\mathfrak{p})}[\mathbf{X}]$ of degree $\le d$ with NO zero in $\mathcal{O}_{\kappa(\mathfrak{p})}^n$, there exists $\delta \in \Delta_{\ge 0}$ such that $\bar{v}(\bar{F}(\mathbf{x})) \le \delta$ for ALL $\mathbf{x} \in \mathcal{O}_{\kappa(\mathfrak{p})}^n$.
2. **(Automatic Bound on Pointless Affine Hypersurfaces in $\kappa(\mathfrak{p})^n$):** If $\bar{F}(\mathbf{X}) \in \kappa(\mathfrak{p})[\mathbf{X}]$ has no zero in $\kappa(\mathfrak{p})^n$ and no zero at infinity on $\mathbb{P}^n(\kappa(\mathfrak{p}))$ (or is evaluated on $\mathcal{O}_{\kappa(\mathfrak{p})}^n$), its maximum valuation is bounded in $\Delta$.

*Proof (6 lines, ZERO char-$p$ AKE).*
Let $\bar{F}(\mathbf{X}) \in \mathcal{O}_{\kappa(\mathfrak{p})}[\mathbf{X}]$ be homogeneous of degree $d$ (or affine evaluated on $\mathcal{O}_{\kappa(\mathfrak{p})}^n$), and lift its coefficients arbitrarily to $F(\mathbf{X}) \in \mathcal{O}_{K^*}[\mathbf{X}]$ of the same degree $d$. Suppose for contradiction that $\bar{v}(\bar{F}(\mathbf{x}))$ is unbounded in $\Delta$ as $\mathbf{x}$ ranges over primitive tuples in $\mathcal{O}_{\kappa(\mathfrak{p})}^n$ (i.e. $\min_i \bar{v}(x_i) = 0$; for the affine $\mathcal{O}_{\kappa(\mathfrak{p})}^n$ case, all $\mathbf{x} \in \mathcal{O}_{\kappa(\mathfrak{p})}^n$). Consider the $\mathcal{L}_{\mathrm{val}}(K^*)$-definable set
$$S := \bigl\{\gamma \in \Gamma^*_{\ge 0} : \exists \mathbf{x} \in \mathcal{O}_{K^*}^n \text{ (primitive) with } v(F(\mathbf{x})) \ge \gamma\bigr\}.$$
Because $S$ is definable in $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$ and $\mathbb{F}_p((t))$ satisfies both first-order sentences (i) **well-ordering maximum**: every nonempty bounded definable subset $S_{\mathbf{a}} \subseteq \Gamma_{\ge 0}$ has a maximum $\gamma_{\max} \in S_{\mathbf{a}}$ (since $0 \in S_{\mathbf{a}}$ as $F \in \mathcal{O}[\mathbf{X}]$ and $\mathbb{Z}_{\ge 0}$ is well-ordered), and (ii) **compactness zero-existence**: if $S_{\mathbf{a}} = \Gamma_{\ge 0}$ then $F_{\mathbf{a}}$ has a (primitive) zero in $\mathcal{O}^n$ (since $\mathcal{O}_{\mathbb{F}_p((t))}^n = \mathbb{F}_p[[t]]^n$ and its primitive locus are compact!), we obtain a sharp dichotomy in $K^*$:
- **Case 1 ($S$ is unbounded in $\Gamma^*$):** If $\Delta \subsetneq \Gamma^*$, pick $\gamma_1 \in S$ with $\gamma_1 > \Delta$ and $\mathbf{x} \in \mathcal{O}_{K^*}^n$ (primitive) with $v(F(\mathbf{x})) \ge \gamma_1 > \Delta$; reducing $\bmod \mathfrak{p}$ gives a (primitive) zero $\bar{\mathbf{x}}$ of $\bar{F}$ in $\mathcal{O}_{\kappa(\mathfrak{p})}^n$, contradiction! If $\Delta = \Gamma^*$ ($\mathfrak{p} = (0), \kappa(\mathfrak{p}) = K^*$), sentence (ii) directly yields a (primitive) zero of $F = \bar{F}$ in $\mathcal{O}_{K^*}^n$, contradiction!
- **Case 2 ($S$ is bounded in $\Gamma^*$):** By sentence (i), $S$ has a maximum $\gamma_{\max} \in S$. If $\gamma_{\max} > \Delta$, then $\gamma_{\max} \in S$ produces a (primitive) $\mathbf{x} \in \mathcal{O}_{K^*}^n$ with $v(F(\mathbf{x})) \ge \gamma_{\max} > \Delta$, whose reduction $\bar{\mathbf{x}} \bmod \mathfrak{p}$ is a zero of $\bar{F}$ — contradiction! Hence $\gamma_{\max} \in \Delta$, and lifting any (primitive) $\bar{\mathbf{x}} \in \mathcal{O}_{\kappa(\mathfrak{p})}^n$ to $\mathbf{x} \in \mathcal{O}_{K^*}^n$ gives $v(F(\mathbf{x})) \le \gamma_{\max} \in \Delta < v(\mathfrak{p})$, so $\bar{v}(\bar{F}(\bar{\mathbf{x}})) = v(F(\mathbf{x})) \le \gamma_{\max} \in \Delta$, contradiction! $\square$

**Corollary `COARSENING-LIFT-TRANSFER` (`[Proved here]`, bounded polydisc $\mathcal{O}_{K^*}^n$).** Let $\tilde{F}(\mathbf{X}) \in \mathcal{O}_{K^*}[\mathbf{X}]$ be a lifted polynomial whose reduction $\bar{F} = \tilde{F} \bmod \mathfrak{p} \in \mathcal{O}_{\kappa(\mathfrak{p})}[\mathbf{X}]$ admits a finite Zero-Krull certificate on $\mathcal{O}_{\kappa(\mathfrak{p})}^n$ lifting to an exact algebraic identity in $K^*(\mathbf{X})$,
$$\frac{c}{\tilde{F}(\mathbf{X})} = \frac{N(\mathbf{g})}{1 + t\,E(\mathbf{g})} \in R_\gamma^{\mathrm{alg}}\!\bigl(\mathcal{O}_{K^*}[\mathbf{X}]\bigr)_{\mathrm{loc}}, \qquad c \in \mathcal{O}_{K^*} \setminus \mathfrak{p},$$
built from finitely many `C4` switches, `C2` inverses, and $\gamma_p$-generators $g_1, \dots, g_s$ (with $N(\mathbf{g}), E(\mathbf{g}) \in R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}[\mathbf{X}])$ — e.g. whenever $\bar{F}$ and its certificate coefficients lie in a ring section such as $\mathbb{F}_p[[t]] \subset \mathcal{O}_{K^*}$). Then for **EVERY** perturbation $F(\mathbf{X}) \in \mathcal{O}_{K^*}[\mathbf{X}]$ with $F \equiv \tilde{F} \pmod{\mathfrak{p}}$ (i.e. every coefficient of $F - \tilde{F}$ lies in $\mathfrak{p}$), the SAME generators certify $F$ on the bounded polydisc $\mathcal{O}_{K^*}^n$:
$$\frac{c}{F(\mathbf{X})} = \frac{N(\mathbf{g})}{1 + t\, E(\mathbf{g}) + \frac{F(\mathbf{X}) - \tilde{F}(\mathbf{X})}{c}\, N(\mathbf{g})} \in R_\gamma^{\mathrm{alg}}\!\bigl(\mathcal{O}_{K^*}[\mathbf{X}]\bigr)_{\mathrm{loc}},$$
with **ZERO new generators, ZERO increase in Frobenius power, and ZERO increase in Chvátal rank!** (Equivalently, if the certificate is only known mod $\mathfrak{p}$ with cleared denominator $D(\mathbf{X}) \in \mathcal{O}_{K^*}[\mathbf{X}]$ whose reduction $\bar{D}$ vanishes nowhere on $\mathcal{O}_{\kappa(\mathfrak{p})}^n$ and admits a Zero-Krull certificate $c_D / D \in R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}[\mathbf{X}])_{\mathrm{loc}}$ with $c_D \notin \mathfrak{p}$, then the mod-$\mathfrak{p}$ defect $\varepsilon / (c D) = (\varepsilon / (c c_D)) \cdot (c_D / D)$ ALSO lies in $t R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}[\mathbf{X}])$!)

*Proof.* Write $\delta F(\mathbf{X}) := F(\mathbf{X}) - \tilde{F}(\mathbf{X}) \in \mathfrak{p}[\mathbf{X}]$. Since $c \in \mathcal{O}_{K^*} \setminus \mathfrak{p}$ has $v(c) \in \Delta$ and every coefficient of $\delta F$ has valuation $> \Delta$, every coefficient of $\delta F / c$ has valuation $> \Delta \ge 1 = v(t)$, so $t^{-1} \delta F(\mathbf{X}) / c \in \mathfrak{p}[\mathbf{X}] \subset \mathcal{O}_{K^*}[\mathbf{X}]$. Since $X_1, \dots, X_n \in \mathcal{O}_{K^*}$ on the bounded polydisc $\mathcal{O}_{K^*}^n$ and $N(\mathbf{g}) \in R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}[\mathbf{X}])$, we have $\frac{\delta F(\mathbf{X})}{c} N(\mathbf{g}) \in t R_\gamma^{\mathrm{alg}}(\mathcal{O}_{K^*}[\mathbf{X}])$! Substituting $\tilde{F} = F - \delta F$ into $c(1 + t E(\mathbf{g})) = \tilde{F} N(\mathbf{g})$ gives $F \cdot N(\mathbf{g}) = c \cdot (1 + t E(\mathbf{g}) + \frac{\delta F}{c} N(\mathbf{g}))$, proving the formula! (Remark: restricting to $\mathcal{O}_{K^*}^n$ is sharp — on unbounded $(K^*)^n$, poles $v(X_i) \ll -v(\delta F)$ can defeat any fixed $\mathfrak{p}$-perturbation unless controlled by outer pole switches, as in §2.2 & §3.) $\square$

**Corollary `UNIFORM-KOCHEN-1VAR-ALL-COARSENINGS` (`[Proved here]`).** For every nonzero convex subgroup $\Delta \subseteq \Gamma^*$ in $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$, the residue valued field $(\kappa(\mathfrak{p}), \mathcal{O}_{K^*}/\mathfrak{p})$ has characteristic $p$, residue field $\mathbb{F}_p$, discrete-bottomed $\mathbb{Z}$-group $\Delta$, **is Henselian** (any simple mod-$\mathfrak{m}/\mathfrak{p}$ root of $\bar{f} \in (\mathcal{O}_{K^*}/\mathfrak{p})[X]$ lifts via Henselianity of $\mathcal{O}_{K^*}$ to $\mathcal{O}_{K^*}$ and reduces mod $\mathfrak{p}$ to a root in $\mathcal{O}_{K^*}/\mathfrak{p}$), and inherits 1-variable `MAXVAL` by `Theorem COARSENING-RESIDUE-INHERITS-MAXVAL`. Hence `UNIFORM-KOCHEN-1VAR-EXPLICIT` holds unconditionally on EVERY intermediate residue field $\kappa(\mathfrak{p}_j)$ along ANY convex chain $\{0\} \subsetneq \Delta_1 \subsetneq \dots \subsetneq \Delta_r \subsetneq \Gamma^*$.

---

### 2.2 Live 100% Global-$L^2$ Knockout of the 3-Scale Wild Char-2 Monster $H_k^{\mathrm{3sc\text{-}AS}}$ (`7` gens, ALL $k \ge 2$) `[Proved here]`

To stress-test incomparable multi-scale convex chains in characteristic $2$, consider the 3-scale wild Artin–Schreier polynomial over $L = \mathbb{F}_2((t))$ with scales $w_1 = t^k \ll w_2 = t^{k^2} \ll w_3 = t^{k^3}$ ($k \ge 2$, $s_k = k^2(k-1)/2$):
$$\phi_1(X, Y) := Y^2 + w_1 X Y + t w_1^2 X^2, \qquad \Phi_2(X, Y) := \phi_1^2 + w_2 X^2 \phi_1 + w_2^2 X^4,$$
$$H_k^{\mathrm{3sc\text{-}AS}}(X, Y) := \Phi_2(X, Y) + t w_3^2 (1 + t X + t^2 Y).$$
- **Inner wild Hensel split (`Exp 2A`):** Setting $Y = w_1 X v$ makes $\phi_1 = w_1^2 X^2 (v^2 + v + t)$, which splits completely over $\mathbb{F}_2[[t]]$ (`Exp 2A` verifies $v^2 + v + t \equiv 0 \pmod{t^{24}}$).
- **Middle anisotropic Artin–Schreier shell:** Setting $U_{\mathrm{as}} := \phi_1 / (w_2 X^2)$, the single global char-2 `C2_AS` inverse $E_0 := (U_{\mathrm{as}}^2 + U_{\mathrm{as}} + 1)^{-1} = w_2^2 X^4 / \Phi_2 \in R_\gamma$ simultaneously gives $E_2 := U_{\mathrm{as}}^2 E_0 = \phi_1^2 / \Phi_2 = C_{2,\mathrm{AS}}(1/U_{\mathrm{as}}) \in R_\gamma$!
- **Global-$L^2$ Certificate (`Exp 2B`, `12` exact `rf_eq` checks at $k = 2$):**
  - Strictly **`7` generators**: `6` `C4` switches (`t X`, `t Y`, `X / t^{s_k}`, `\phi_1 / w_3`, `\phi_1 / Y^2`, `w_1 X / Y`) + `1` `C2_AS` inverse (`E_0`).
  - `7` active cells (`Q1a`, `Q1b`, `Q1c`, `Q2`, `Q3a`, `Q4a`, `Q4ba`) + `2` auto-annihilated empty cells (`Q3b` and `Q4bb`, each verified identically in $t^2 R_\gamma$ by `rf_eq`!), Frobenius power $2^2 = 4$, generator vector **`[7, 7, 7, 7]`** across $k \in \{2, 10, 100, 1000\}$.

---

### 2.3 Wild Char-2 $Y^2 + c(X)$ 2-Basis Stress Test & Non-Constant AS Degree Drop `[Proved here]` / `[Verified on examples]`

In `Exp 3` (`4` exact checks):
1. **2-Basis Root Witness (`Exp 3A(i)`):** $H(X, Y) = Y^2 + X^3 + t X^2 + (t + t^2) X + t$ over $\mathbb{F}_2((t))$ has **no** pure-even ($X = U^2$) and **no** pure-odd ($X = t V^2$) root, YET admits the mixed 2-basis root $(X, Y) = (1 + t + t^2, 1 + t^2 + t^3) \in \mathbb{F}_2[[t]]^2$ (verified identically to `0`). This sharpens why char-$p$ $p$-basis separation MUST decompose $X = U^2 + t V^2$ jointly rather than testing $U^2$ and $t V^2$ separately.
2. **Pointless Sibling Global-$L^2$ Knockout (`Exp 3A(ii)`):** $H_k(X, Y) = Y^2 + t X^2 + t^{2k+2} X + t^{4k+3} = Y^2 + t^{4k+3}(W^2 + W + 1)$ ($W = X / t^{2k+1}$) closes 100% Globally on $L^2$ with **4 generators** (`3` `C4` switches `t W`, `Y / t^{2k+1}`, `Y / X` + `1` `C2_AS` inverse `(W^2+W+1)^{-1}`), `4` active / `0` empty patches, Frobenius power $2^1 = 2$, verified by a **single-equation global `rf_eq`** for $k \in \{1, 2\}$.
3. **Non-Constant AS Degree Drop (`Exp 3B`):** $Y^2 + t^k (X + 1) Y + ((X+1)^2 + t X) = (X+1)^2 \bigl((U_1)^2 + t^k U_1 + (t^k + t X/(X+1)^2)\bigr)$ under $U_1 = Y/(X+1) + 1$, dropping numerator $X$-degree from $2$ to $\le 1$ in 1 step (exact `rf_eq`).

---

## §3. Live 100% Global-$L^2 / L^3$ Triple Knockout of `#330` Phase-A Bosses

### 3.1 `BOSS-R21-3A` ($H_{k, m}^{\mathrm{deepsep}}$, $p = 3, L^2$, ALL $1 \le k < m$) — **12 Generators, 12 Active / 0 Empty Patches** `[Proved here]`

**Target polynomial (`#330` verbatim, spatial degree $d = 4$, $1 \le k < m$):**
$$H_{k, m}^{\mathrm{deepsep}}(X, Y) = \bigl(Y^2 + t^{2k}(1 + t^2 X^2) + t^{4m+1} + t^{2m+2k+1}(2 + t^2 X^2)\bigr)^2 - t^{2k}(1 + t^2 X^2)(Y + t^{2m+k+1})^2.$$
Set $x_1 := t X$, $u := 1 + x_1^2$, $\phi_k := Y^2 - t^{2k} u$, $Y_k := Y / t^k$, $\delta := t^{4m+1} + t^{2m+2k+1}(2 + x_1^2)$.

**Step 1 (Exact $\phi_k$-adic & $(Y_k + 1)^2$-multiplier identities mod $3$):**
1. $H_{k, m}^{\mathrm{deepsep}} = \phi_k^2 + c_1 \phi_k + c_0$, where
   $$c_1 = t^{2m+2k+1}(1 + 2 x_1^2) + 2 t^{4m+1}, \qquad c_0 = t^{2m+4k+1} u (Y_k + 2 + x_1^2) + t^{4m+2k+1} u (1 - t^{2k+1}) + \delta^2.$$
2. Using the exact char-3 identity $(Y_k + 1)^2(Y_k + 2 + x_1^2) \equiv (Y_k + 1 + x_1^2)\frac{\phi_k}{t^{2k}} + x_1^4 \pmod 3$:
   $$(Y_k + 1)^2 H_{k, m}^{\mathrm{deepsep}} = (Y_k + 1)^2 \phi_k^2 + \widetilde{c}_1 \phi_k + C_{\mathrm{odd}}^{(k, m)},$$
   where $\widetilde{c}_1 = (Y_k+1)^2 c_1 + t^{2m+2k+1} u (Y_k + 1 + x_1^2)$ and
   $$C_{\mathrm{odd}}^{(k, m)} = u \cdot D_{\mathrm{odd}} - u (Y_k+1)^2 t^{4m+4k+2} + (Y_k+1)^2 \delta^2, \qquad D_{\mathrm{odd}} := t^{2m+4k+5} X^4 + (Y_k+1)^2 t^{4m+2k+1}.$$
   The exact ratio of the two leading odd terms of $D_{\mathrm{odd}}$ is an **EXACT SQUARE** for EVERY $1 \le k < m$:
   $$\frac{t^{2m+4k+5} X^4}{(Y_k+1)^2 t^{4m+2k+1}} = W_{XY}^2, \qquad W_{XY} := \frac{t^{k+2-m} X^2}{Y_k + 1}!$$

**Step 2 (Sphere $v(X) = -1$ One-Patch Collapse via $\gamma_3(t X)$ + $C_{2, 1}(Y_k)$):**
Unlike `#312`'s $u = 1 + t X^2$, here $u = 1 + t^2 X^2 = 1 + x_1^2$ has an EVEN pole at $v(X) = -1$ ($v(x_1) = 0$, unit sphere!). Writing $u = 2 + (x_1^2 - 1)$ gives the exact identity in $\mathbb{F}_3[t, x_1, Y_k]$:
$$\frac{H_{k, m}^{\mathrm{deepsep}}}{t^{4k}} = (Y_k^2 + 1)^2 + \mathrm{diff}_{u=2} + (x_1^2 - 1) \cdot Q_\Delta(t, x_1, Y_k),$$
where $\mathrm{diff}_{u=2} = 2 t^{2m+1} Y_k + 2 t^{4m-2k+1} Y_k^2 + t^{4m-2k+1} + t^{4m+2} + t^{8m-4k+2} \in t^3 \mathbb{F}_3[t, Y_k]$ and $Q_\Delta = 2(Y_k^2 + 2 + t^{4m-2k+1})(1 + t^{2m+1}) + (x_1^2 - 1)(1 + t^{2m+1})^2 - (Y_k + t^{2m+1})^2 \in \mathbb{F}_3[t, x_1, Y_k]$.
On $v(X) = -1$ (`SX0[0]` and `SX1[1]`), the standard char-3 Kochen operator $\gamma_3(x_1) = \frac{x_1^3 - x_1}{t(1 + (x_1^3 - x_1)^2)}$ satisfies the exact Zero-Krull identity
$$H_{X0,-} H_{X1,+}^6 (x_1^2 - 1) = t \cdot \gamma_3(x_1) \cdot B_{X0,-} \cdot \Bigl(H_{X1,+}^6 + \bigl(B_{X1,+}^3 - H_{X1,+}^2 B_{X1,+}\bigr)^2\Bigr) \in t R_\gamma!$$
Multiplying $H_{k,m}^{\mathrm{deepsep}}/t^{4k}$ by $C_{2,1}(Y_k)^2 = (Y_k^2 + 1)^{-2} \in R_\gamma$ puts the ENTIRE sphere $v(X) = -1, v(Y) \ge k$ into $1 + t R_\gamma$ in ONE SINGLE patch `P5` (`W5_act = SX0[0] * SX1[1]^8 * SYk[1]^2`, verified by full symbolic `rf_eq`!).

**Step 3 (Complete 12-Patch / 0-Empty Global-$L^2$ Atlas for ALL $1 \le k < m$):**
- **12 Generators (`9` `C4` + `2` `C2_1` + `1` $\gamma_3$):**
  - **4 outer `C4` switches (Frobenius $3^2 = 9$):** `SX0` ($x_1 = t X$), `SX1` ($t x_1 = t^2 X$), `SYx` ($Y / (t^k X)$), `SYk` ($Y / t^{k-1}$).
  - **5 inner `C4` switches (Frobenius $3^1 = 3$):** `SYk1` ($Y_k + 1$), `Sp1` ($\phi_k / t^{m+2k}$), `SwX` ($w_X = t^{k+2-m} X^2$), `SpX` ($\phi_k / (t^{m+2k+2} X^2)$), `Sp2` ($\phi_k / t^{2m+k}$).
  - **2 global `C2_1` inverses:** $C_{2, Y_k} = (Y_k^2 + 1)^{-1}$ and $C_{2, w} = (W_{XY}^2 + 1)^{-1}$ (giving $C_{2,\mathrm{winv}} = 1 - C_{2,w} = (1 + W_{XY}^{-2})^{-1}$).
  - **1 Kochen operator:** $\gamma_3(x_1)$.
- **12 Active / 0 Empty Patches** (partition sum $\sum_{i=1}^{12} W_i = 1$ via binary splits $H_-^{9} + H_+^{9} = 1$ outer / $H_-^{3} + H_+^{3} = 1$ inner; floor $c = t^{4m+2k+1}$, **EXACTLY TIGHT** at $(0, +t^k)$ where $v(H_{k,m}^{\mathrm{deepsep}}(0, t^k)) = 4m + 2k + 1$, vs. $v(H_{k,m}^{\mathrm{deepsep}}(0, -t^k)) = 2m + 4k + 1$):
  1. `P1` ($v(X) \le -2, v(Y) \le k + v(X)$, $D_1 = Y^4$);
  2. `P2` / `P3` ($v(X) \le -2, v(Y) \ge k + 1 + v(X)$, pole $\phi_k = 0$ branch: $D_2 = \phi_k^2$ vs. $D_3 = t^{2m+4k+5} X^4$);
  3. `P4` ($v(X) = -1, v(Y) \le k - 1$, $D_4 = Y^4$);
  4. `P5` ($v(X) = -1, v(Y) \ge k$, $D_5 = t^{4k}$, inverse $C_{2, Y_k}^2$, $\gamma_3(x_1)$);
  5. `P6` ($v(X) \ge 0, v(Y) \le k - 1$, $D_6 = Y^4$);
  6. `P7` / `P8` ($v(X) \ge 0, v(Y) \ge k, v(Y_k+1) \ge 1$, $-\beta_k$ branch: $D_7 = \phi_k^2$ vs. $D_8 = t^{2m+4k+1}$);
  7. `P9` / `P10` ($v(X) \ge 0, v(Y) \ge k, v(Y_k+1) = 0, v(w_X) \le 0$, $+\beta_k$ middle annulus: $D_9 = (Y_k+1)^2 \phi_k^2$ vs. $D_{10} = t^{2m+4k+5} X^4$ via $C_{2,\mathrm{winv}}$ with exact numerator $(Y_k+1)^2 t^{4m+2k+1} C_{2,\mathrm{winv}} / D_{10} = C_{2,w} \in R_\gamma$ and exact perturbation $C_{\mathrm{odd}} C_{2,\mathrm{winv}}/D_{10} = u + t^{2k+1} C_{2,w}((2 + x_1^2 + t^{2m-2k})^2 - u)$);
  8. `P11` / `P12` ($v(X) \ge 0, v(Y) \ge k, v(Y_k+1) = 0, v(w_X) \ge 1$, $+\beta_k$ inner core: $D_{11} = (Y_k+1)^2 \phi_k^2$ vs. $D_{12} = (Y_k+1)^2 t^{4m+2k+1}$).
- **Verified in `Exp 4A` (`9` checks)** across ALL three parameter pairs $(k, m) \in \{(1, 2), (1, 3), (2, 4)\}$ (including full `P5` Zero-Krull `rf_eq`, full `P10` `rf_eq`, all 12 patch numerator ratio `rf_eq`s, and exact tightness at $(0, \pm t^k)$). Complexity is strictly **`12` generators**, Frobenius power $3^2 = 9$, Chvátal rank `0`, **independent of BOTH $k$ and $m$!**

---

### 3.2 `BOSS-R21-3B-1` ($H^{\mathrm{wild2}}$, $p = 2, L^2$, ALL $1 \le k_1 < k_2 < k_3$) — **3 Generators, Full Single-Equation Global-$L^2$ `rf_eq`** `[Proved here]`

**Target polynomial (`#330` verbatim, spatial degree $d = 4$, $p = 2$):**
$$H^{\mathrm{wild2}}(X, Y) = \underbrace{U_1^2 + t^{2k_2} U_1 U_2 + t^{4k_2} U_2^2}_{\Phi_{\mathrm{as}}} + t^{4k_3+1}, \qquad U_1 = Y^2 + t^{k_1} X Y + t^{2k_1}(X^2 + X + t), \quad U_2 = Y + t^{k_1} X.$$
**Knockout (`3` generators: `2` `C4` switches + `1` `C2_AS` inverse, `3` active / `0` empty patches, Frobenius $2^1 = 2$):**
- Define $U := U_1 / (t^{2k_2} U_2)$, the single global `C2_AS` inverse $E_0 := (U^2 + U + 1)^{-1} = t^{4k_2} U_2^2 / \Phi_{\mathrm{as}} \in R_\gamma$, and $E_2 := U^2 E_0 = U_1^2 / \Phi_{\mathrm{as}} = C_{2,\mathrm{AS}}(1/U) \in R_\gamma$.
- Define ONLY `2` `C4` switches: $S_1$ on $U_1 / t^{2k_3}$ and $S_2$ on $t^{2k_2} U_2 / t^{2k_3}$.
- Weights $W_1 = H_{S1,-}^2$, $W_2 = H_{S1,+}^2 H_{S2,-}^2$, $W_3 = H_{S1,+}^2 H_{S2,+}^2$ satisfy $W_1 + W_2 + W_3 = 1$ identically, with explicit perturbations
  $$e_1 = t B_{S1,-}^2 E_2, \qquad e_2 = t H_{S1,+}^2 B_{S2,-}^2 E_0, \qquad e_3 = t\bigl(H_{S2,+}^2 B_{S1,+}^2 + H_{S1,+} B_{S1,+} H_{S2,+} B_{S2,+} + H_{S1,+}^2 B_{S2,+}^2\bigr) \in t R_\gamma,$$
  yielding the **EXACT single-equation Global-$L^2$ certificate** in $\mathbb{F}_2(t, X, Y)$:
  $$\frac{t^{4k_3+1}}{H^{\mathrm{wild2}}(X, Y)} = \frac{e_1 + e_2 + W_3}{1 + e_1 + e_2 + e_3} \in R_\gamma^{\mathrm{alg}}\!\bigl(\mathbb{F}_2(t)(X, Y)\bigr)_{\mathrm{loc}}!$$
- **Sharpness:** Picking a Hensel root $X_0 \in \mathbb{F}_2[[t]]$ of $X_0^2 + X_0 + t = 0$ and setting $Y_0 = t^{k_1} X_0$ gives $U_1(X_0, Y_0) = U_2(X_0, Y_0) = 0$, hence $v(H^{\mathrm{wild2}}(X_0, Y_0)) = 4k_3 + 1$ (**EXACTLY TIGHT**!).
- Verified by **full single-equation `rf_eq`** in $\mathbb{F}_2(t, X, Y)$ in `Exp 4B` (`6` checks) for $(k_1, k_2, k_3) \in \{(1, 2, 3), (2, 3, 4)\}$!

---

### 3.3 `BOSS-R21-3B-2` ($H^{\mathrm{ms3}}$, $p = 3, L^3$, ALL $1 \le k_1 < k_2 < k_3$) — **8 Generators, 8-Leaf Tournament, Full Single-Equation Global-$L^3$ `rf_eq`** `[Proved here]`

**Target polynomial (`#330` verbatim, spatial degree $d = 4$, $p = 3$, $n = 3$):**
$$H^{\mathrm{ms3}}(X, Y, Z) = \underbrace{U_1^2}_{N_1} + \underbrace{t^{4k_2} U_2^2}_{N_2} + \underbrace{t^{2k_2+1} U_3^2}_{N_3} + \underbrace{t^{2k_2+4k_3+1}}_{N_4},$$
where $U_1 = Y^2 - t^{2k_1}(1 + t^2 X^2) + t^{2k_2} Z$, $U_2 = Z^2 - t^{2k_2} X^2 + t^{2k_1} Y$, $U_3 = Z - t^{k_2} X$.

**Knockout (`8` generators: `6` `C4` switches + `2` distinct `C2_1` inverses, `8` active / `0` empty leaves, Frobenius $3^1 = 3$):**
- **Even/odd tournament decomposition:** $N_1, N_2$ have EVEN valuations; $N_3, N_4$ have ODD valuations.
- **6 `C4` switches:** $S_{12}$ ($U_1 / (t^{2k_2} U_2)$), $S_{30}$ ($U_3 / t^{2k_3}$), $S_{13}$ ($U_1 / (t^{k_2} U_3)$), $S_{10}$ ($U_1 / t^{k_2+2k_3}$), $S_{23}$ ($t^{k_2} U_2 / U_3$), $S_{20}$ ($t^{k_2} U_2 / t^{2k_3}$).
- **2 distinct global `C2_1` inverses:** $V_1 = C_{2,1}(t^{2k_2} U_2 / U_1)$ (with $V_2 = 1 - V_1 = C_{2,1}(U_1 / (t^{2k_2} U_2))$) and $V_3 = C_{2,1}(t^{2k_3} / U_3)$ (with $V_4 = 1 - V_3 = C_{2,1}(U_3 / t^{2k_3})$).
- **8-leaf exact partition (`L1..L8`, sum $= 1$, 0 empty leaves):** Comparing $S_{12} \in \{-, +\}$ (even winner $\in \{N_1, N_2\}$), $S_{30} \in \{-, +\}$ (odd winner $\in \{N_3, N_4\}$), and the single cross-parity switch $S_{\mathrm{win,even},\,\mathrm{win,odd}} \in \{-, +\}$ yields 8 leaves with exact single-equation common-denominator certificate
  $$\frac{t^{2k_2 + 4k_3 + 1}}{H^{\mathrm{ms3}}(X, Y, Z)} = \frac{\mathrm{Num}(\mathbf{g})}{1 + \mathrm{Eta}(\mathbf{g})} \in R_\gamma^{\mathrm{alg}}\!\bigl(\mathbb{F}_3(t)(X, Y, Z)\bigr)_{\mathrm{loc}}, \qquad \mathrm{Eta} \in t R_\gamma!$$
- Verified by **full single-equation `rf_eq`** in $\mathbb{F}_3(t, U_1, U_2, U_3)$ (which pulls back identically via the polynomial substitution $(U_1, U_2, U_3)(X, Y, Z)$ to 100% of $L^3$!) plus exact spatial degree $d = 4$ verification in `Exp 4C` (`6` checks) across $(k_2, k_3) \in \{(1, 2), (2, 3), (3, 5)\}$! Complexity is strictly **`8` generators**, Frobenius power $3^1 = 3$, Chvátal rank `0`, **independent of ALL THREE scales $(k_1, k_2, k_3)$!**

---

## §4. Honest `[Open]` Isolation of the Final Pillar-1 Wall

Every single concrete obstruction raised through Round 21 (`H_m^{sep}`, extreme-depth $H_{k,m}^{\mathrm{deep}}$, arbitrary-degree $r \ge 2$ conjugate splitting, coarsening residue `MAXVAL` without char-$p$ AKE, `BOSS-R21-3A`, `BOSS-R21-3B-1`, `BOSS-R21-3B-2`, and 3-scale wild char-2 $H_k^{\mathrm{3sc\text{-}AS}}$) is now closed by explicit Zero-Krull theorems and verified symbolic certificates.

To preserve strict `CF_SPINE` epistemic honesty, the following remain **`[Open]`** (and are **NOT** claimed proved here):
1. **Unconditional uniform $\Phi(2, d, p) < \infty$ over arbitrary-rank $K^* \equiv_{\mathcal{L}_{\mathrm{val}}} \mathbb{F}_p((t))$ (`[Open]`):**
   - While `Theorem COARSENING-RESIDUE-INHERITS-MAXVAL` + `Cor. COARSENING-LIFT-TRANSFER` eliminate char-$p$ AKE at every convex coarsening $\kappa(\mathfrak{p}_j)$, assembling a *uniformly bounded* finite Zero-Krull cover across an arbitrary-rank model $K^*$ for *arbitrary* pointless $F \in K^*[X, Y]$ of degree $d$ still requires bounding the recursion depth of:
     - (a) **Singular-point zooms / blow-ups on $K^*$** when $\bar{F} \bmod \mathfrak{p}_j$ vanishes identically on a singular curve or isolated singular point of multiplicity $\ge 2$ in $\kappa(\mathfrak{p}_j)^2$ (requiring a uniform bound on the resolution / Milnor–Newton tree depth in terms of $(d, p)$ alone, independent of the rank of $\Gamma^*$);
     - (b) **Wild $p \mid d$ non-constant Artin–Schreier loops** where the $X$-dependent linear coefficient $a_1(X)$ in $Y^p + a_1(X) Y + a_0(X)$ creates unboundedly many non-trivial valuation strata in a nonstandard model unless bounded uniformly by a $p$-basis / Cartier–Hasse complexity measure (cf. `Exp 3A(i)`).
2. **General coupled pointless hypersurfaces $F(X_1, \dots, X_n) = 0$ for $n \ge 3$ (`[Open]`):**
   - Our `BOSS-R21-3B-2` knockout exploits the polynomial map $(X, Y, Z) \mapsto (U_1, U_2, U_3)$ decoupling $H^{\mathrm{ms3}}$ into a sum of squares in $U_1, U_2, U_3$. An unconditional Zero-Krull theorem for genuinely *non-decouplable* coupled pointless surfaces in $L^3$ (e.g. arbitrary anisotropic ternary forms perturbed by coupled cross-terms across incomparable scales) remains open.
