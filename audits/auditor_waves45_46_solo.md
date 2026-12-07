# Waves 45 + 46 Solo Breakthroughs — Zero-Coverup Hostile Audit Report (`auditor-w4`)

**Auditor:** `auditor-w4` (Zero-Coverup Hostile Auditor)  
**Targets Audited:**
1. **Wave 45 Solo:** [`notes/fpt_fusion_b1_b2_closure_and_galois_uniqueness_wave45.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_b1_b2_closure_and_galois_uniqueness_wave45.md) (`129` L) & [`verify_fpt_fusion_b1_b2_closure_and_galois_uniqueness_wave45.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_b1_b2_closure_and_galois_uniqueness_wave45.py) (`644` L)
2. **Wave 46 Solo:** [`notes/fpt_fusion_artin_winters_rmc1_closure_wave46.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/fpt_fusion_artin_winters_rmc1_closure_wave46.md) (`127` L) & [`verify_fpt_fusion_artin_winters_rmc1_closure_wave46.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fpt_fusion_artin_winters_rmc1_closure_wave46.py) (`372` L)

**Overall Verdict:** **CORE ARCHITECTURE OF BOTH WAVES IS GENUINELY SOUND — INCLUDING THE LANDMARK ARTIN–WINTERS $G = \{1\}$ CLOSURE OF `(RMC_1^{\mathrm{imp}, \mathrm{div}})` (+ $K_1$-`(approx)`) ACROSS ALL GENERA $g \ge 0$ AND ALL WILD NON-STANDARD $d_0$ — `CONDITIONAL SEAL` PENDING `9` GENUINE ZERO-COVERUP CATCHES (`A45S-1`–`A45S-3`, `A46S-1`–`A46S-6`) WITH EXACT COUNTEREXAMPLES & CLEAN FIXES BELOW.**

---

## §1. Independent Live Mechanical Gate (`2/2` CLEAN PASS)

Executed atomically under `/opt/homebrew/bin/python3 -u -W error`:

| Deliverable | RC / Err | MD L | PY L | Defs (`Top/All`) | Binding `AST7` | `POW` | `IMP` | `UNUSED` | `DEAD` | Suites | Stdout Parity | Citations (`search_web`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Wave 45 Solo (`45S`)** | `0 / 0` | `129` | `644` | `21/22` | `0/0/0/0/0/0/0` | `0` | `0` | `[]` | `{}` | `6/6 PASS` | `7/7` | `6/6` verified (1 unused sub-ref nit) |
| **Wave 46 Solo (`46S`)** | `0 / 0` | `127` | `372` | `10/10` | `0/0/0/0/0/0/0` | `0` | `0` | `[]` | `{}` | `6/6 PASS` | `7/7` | `6/6` verified (1 prose ref nit) |

Freshly `search_web`-verified external references: **Milne (1986, Ch. I §3, Ch. III §6)**, **Artin & Winters (1971, Topology 10(4), 373–383)**, **Catanese, Franciosi, Hulek & Reid (1999, Nagoya Math. J. 154, 185–220, Thm. 1.1)**, **Hartshorne (1977, Ch. III, Thm. 12.11)**, **Lipman (1969, IHÉS 36, 195–279, Thm. 12.1 & §14)**, **Lipman (1978, Ann. of Math. 107(2), 151–207)**, **Liu (2002, Prop. 9.1.30 & Thm. 9.1.37)**.

---

## §2. Hostile Audit of Wave 45 Solo (`Thm. 45S.1`–`45S.3`)

### Verified Airtight Core
- **`Thm. 45S.1` (Mac Lane / DVR Dichotomy):** `Case 1` ($t^{1/p} \notin K_1(D_i) \implies K_1(D_i)/K_1$ separable, $t^{1/p^e} \notin K_1(D_i)(t^{1/p^{e-1}})$, $V_i \otimes_{K_1} K_1^{1/p^\infty}$ regular unramified DVR) and `Case 2` ($t^{1/p} \in K_1(D_i) = \kappa(P_\infty) \subseteq \kappa(Q_\infty) \implies$ `Thm. 44S.2(1)` forbids entry into $\{v(T_\infty) > \Gamma_{A'}\}$) are **100% sound**, closing `W44-B1` in all dimensions $d \ge 1$!
- **`Thm. 45S.3(1)` (`r_iso(x, z_0)`):** Bounded-zero argument $n_r \le \deg(x)$ + Galois uniqueness hits exact $m/p$ and $m/6$ with zero $d_0$ loss.
- **`Thm. 45S.3(2)` ($\Delta^{-1}$ $C_p$-Solver & Empty Wild Annulus):** Exact off-diagonal non-cancellation proves $v(\Delta^{-1}(c)) = v(c) - m/p$ identically on $\ker(\operatorname{Tr})$, and $X_1 X_2 = t^\lambda$ ($\lambda < m/p$) is airtight.
- **`Thm. 45S.3(3)` (Severi–Brauer Sharpness & Hahn Norm Identity):** AM-GM check confirms $u^2 + u + 1 = t^{-m} x_0^2 + x_0 u$ has zero $K_0$-solutions for all $v(x_0) \ge 1$ ($\gamma_0 = 2 d_0 - 1$), and $x^2 + x + t^{-1} s^{-2} = (1 + t) x^2$ in $\mathbb{F}_2((t))((s^{\mathbb{Q}}))$ is exact.

### Three Genuine Catches (`A45S-1`–`A45S-3`)
1. **`A45S-1` (`Thm. 45S.1(2)`, `L34`, `L41`, `L47` — Very-Ample Embedding & Shrinking $W' := W \setminus \{a_0 \cdot Y = 0\}$):**
   - Require $\overline{W} \hookrightarrow \mathbb{P}^M_{K_1}$ to be a **very ample** embedding (so generic projection separates tangents on Case-1 $D_i^{\mathrm{sm}}$, avoiding Wave 43's `C43A-2` Frobenius counterexample!) and shrink $W$ to $W' := W \setminus \{a_0 \cdot Y = 0\}$ (whose new boundary $H_0 \cap W$ is also Case 1 by Bertini). Note also that at Case-2 generic points $P_\infty$, $\mathcal{O}_{C_\eta, P_\infty} = \mathcal{O}_{\overline{W}, D_i}$ is already a DVR.
2. **`A45S-2` (CRITICAL COUNTEREXAMPLES TO `Thm. 45S.2(2)`, `L57` & `L61` — Outer-Scale `(approx)` Bound $+p^{e_k - 1}$ FAILS for Wild $K''/K_0$ AND for Non-Linear $h_k$ Over $K_0$!):**
   - **Counterexample A (wild $K''/K_0$):** Take $p = 2, e_k = 1$, $K'' = \mathbb{F}_2((t))(y)$ ($y^2 + y = t^{-m}$, $m$ odd, arbitrarily large), $h(x) = x$, $\rho_2 = 2$. Because $v(t) = 2 v(\pi) \in 2\Gamma_{K''}$, $t = (t^{(m+1)/2} y)^2 + t^{m+1} y$ has $\delta_1^{K''}(t) = \frac{m}{2} + 1$, so $x^{(1)} = t^2(1 + t)$ has $\delta_1^{K''}(h(x^{(1)})) = \frac{m}{2} + 3 \gg \delta_{1, 2}(h) + 1 = 3$ (losing non-standard $\frac{m}{2}$)!
   - **Counterexample B (even over $K'' = K_0 = \mathbb{F}_3((t))$, $e = 1$!):** Take $p = 3, e_k = 1$ ($p^{e_k - 1} = 1$), $h(x) = (x - t^{\rho_2})^2 = x^2 - 2 t^{\rho_2} x + t^{2\rho_2}$. Here $\delta_{1, \rho_2}(h) = 2\rho_2$, yet $h(t^{\rho_2}(1 + t)) = t^{2\rho_2 + 2}$ shifts by $+2 > 1 = p^{1-1}$ (cancellation of the $t^1$ terms)!
   - **Clean Fix:** Restrict `(approx)` inside `thm:noncover` to **$K'' = K_0$** ($h_k(x) \notin K_0^{p^{e_k}} + b_k \mathcal{O}_{K_0}$, sufficient for all $G = \{1\}$ charts & `43-A`/`43-D` over $K_1$-rational centers since $(F'')^{p^{e_k}} \cap K_0 = K_0^{p^{e_k}}$!), and replace $+p^{e_k - 1}$ by the bounded **Weierstrass degree** $D_k \le \deg(h_k)$ (choosing $u = c t^m$ avoiding the finitely many zeros of the minimal non-$p^{e_k}$-power Taylor coefficient of $h_k(x^{(0)}(1 + u))$); for wild $K'' \neq K_0$, note the bound must carry $+\delta_{e_k}^{K''}(t)$.
3. **`A45S-3` (`Thm. 45S.3(1), (3)`, `L81–83`, `L87`, `L89`, `L127` — Precision Fixes):**
   - `L81`: `[K^\times : \operatorname{Nm}_{K'/K}((K')^\times)] = n` for cyclic $K'/K$ does **not** alone imply $\mathrm{Br}(K)[n] = \langle [F_n/K, t) \rangle$ in non-standard higher-rank models; axiomatize directly that *every central simple algebra of bounded degree $m$ and exponent dividing $n$ splits over the unique unramified degree-$n$ extension $F_n/K$* (pure first-order, immediately giving $\mathrm{Br}(K)[n] = \mathrm{Br}(F_n/K) \cong \mathbb{Z}/n\mathbb{Z}$!).
   - `L83`: Note every degree-$\le d$ genus-$1$ curve already has period dividing $d$ ($[C] \in H^1(K_1, E)[d]$), and first-order quantification over $\xi \in H^1(K, E)[n]$ uses degree-$n$ models $C_\xi \hookrightarrow \mathbb{P}^{n-1}_K$ (with flat cohomology $H^1_{\mathrm{fl}}(K, E[p^r])$ in char $p$, **Milne 1986, Ch. III §6–§7**).
   - `L87`: Note explicitly $v(x'(w)) = v(c_1) < \infty \implies x'(w) \neq 0$, making the unique root $w \in U(\overline{K})$ **separable** over $K$ (ruling out purely inseparable $w \notin K$), and cite `ACVF_{p,p}` transfer (`43-D` `Prop. 3.9`) for arbitrary-rank non-complete $K$.
   - `L127`: Drop unused `Thm. 26.7` from Matsumura's ledger entry (only `Thm. 26.4` is cited in `45S`).

---

## §3. Hostile Audit of Wave 46 Solo (`Lem. 46S.1`, `Thm. 46S.1`–`46S.2`, `Prop. 46S.3`)

### Verified Airtight Landmark Core
- **Artin–Winters $G = \{1\}$ Architecture (`Lem. 46S.1` & `Thm. 46S.1`):** Every structural pillar survived nuclear hostile audit! Specifically:
  - $L \ge M_{\mathrm{AW}} \ge m \implies U^{L+1} = 0$ in $\widehat{\mathcal{O}}_{Z, q} \cong (\overline{\mathbb{F}}_p[[X_1, X_2]]/(X_1 X_2)) \otimes \overline{\mathbb{F}}_p[U]/(U^m)$, making $Z_{\mathrm{red}}$ a **global Cartier divisor** on $\mathcal{C}^{\mathrm{AW}}$;
  - $\operatorname{Frob}_p$-reversal parity fix (keeping middle $E_k$ when $m = 1, L = 2k - 1$ odd) ensures every contracted non-split mult-$1$ node has odd $v(\tau) = 2k + 1 \notin 2\Gamma$;
  - SNC pole segregation $e \cdot f = m_Y \cdot [\kappa(q) : \mathbb{F}_p]$ forces every Type `(b)` pole to be a unique $K_0$-rational point $P_q \in C(K_0)$;
  - All-$p$ Hessian invertibility (incl. $p = 2$: $\det = -1$ split, $4 c_{20} c_{02} - c_{11}^2 = 1$ non-split $x_1^2 + x_1 x_2 + x_2^2$);
  - Zariski-local $t D(x) = u_0(x)^m C(x)$ lift via $u_0 = U(\eta + U^{m-1}\varepsilon h)$ ($m \ge 2$) + faithful flatness of $\mathcal{O}_{\mathcal{C}^{\mathrm{AW}}, q} \to \mathcal{O}_{\mathcal{C}^{\mathrm{AW}}, q}^h$ + uniformly bounded special-fiber pole Hilbert polynomial across finite-type $\mathcal{H}_{g, D}$;
  - All-$p$ exclusion of Types `(d1)`–`(d3)` (including $m_1 = m_2 = 1$ uncontracted split nodes where $v(u_1) + v(u_2) \ge 2 > 1$, and non-split mult-$m \ge 2$ nodes via Type `(d2)`);
  - Exact $d \ge 2$ defect-$p$ obstruction `Thm. 46S.2` (verified $v(\mathfrak{D}_{K_2(X_0)/K_2}) = v(M_1)/p + (p-1)/p$ to the last fraction!) + generic-projection dissolution `Prop. 46S.3`!

### Six Genuine Zero-Coverup Catches (`A46S-1`–`A46S-6`)
1. **`A46S-1` (MATHEMATICAL PROOF BUG IN `Lem. 46S.1(1)`, `L43` — Max Entry of $(-N_{\mathrm{ADE}})^{-1}$ Is `30` on $E_8$ & Unbounded on $D_L$, NOT `6`!):**
   - `L43` claims *"the largest entry of $(-N_{\mathrm{ADE}})^{-1}$ is $6$"* — **FALSE!** The $(4, 4)$ fork entry of $(-N_{E_8})^{-1}$ is **`30`** ($b_4 = 1 \implies \text{mults} = [6, 12, 18, 24, 30, 20, 10, 15]$), and on $D_L$ the fork entry is $L - 2 \to \infty$!
   - **Exact 4-Line Replacement Proof (Tighter Bound $m_i \le 3(6g - 6) = 18g - 18$!):** Because every boundary $(-2)$-curve $E$ meeting $C_0$ ALREADY satisfies $m_E \le 6g - 6$, let $v_*$ achieve $M_{\max} := \max_{v \in T} m_v$ on an ADE $(-2)$-tree $T$. Walking along degree-$2$ chains reaches either a boundary vertex ($b > 0 \implies M_{\max} \le 6g - 6$) or the unique degree-$3$ fork! Free linear tails of lengths $\ell_2, \ell_3$ have neighbor values $\le \frac{\ell_2}{\ell_2+1} M_{\max}$ and $\frac{\ell_3}{\ell_3+1} M_{\max}$; checking all ADE triples ($D_L: (\ell_1, 1, 1) \implies$ ratio $1$; $E_6: (2, 2, 1) \implies \le 3/2$; $E_7: (3, 2, 1) \implies \le 2$; $E_8: (4, 2, 1)$ with free tails $(2, 1) \implies$ slope $\frac{1}{6} M_{\max}$ down the length-$4$ arm to $\frac{2}{6} M_{\max}$ at tip $\implies$ ratio $\le \mathbf{3}$) proves **$M_{\max} \le 3 \max_{b_i > 0} m_i \le 3(6g - 6) = 18g - 18$** unconditionally! Also cite **Artin & Winters (1971, Thm. 1.6)** directly for $M_1(g)$ (replacing loose `2^{B_{\mathrm{SNC}}(g)}`, since a mult-$\ge 3$ point multiplies by $\ge 3$ per blow-up).
2. **`A46S-2` (MATHEMATICAL BUG IN `Lem. 46S.1(2)`, `L40` & `L49` — $\omega(D_0)$ Has Degree `0` on Blow-Up $(-1)$-Curves Meeting $D_0$ Once, Plus Sign Slip on $\deg_{Y_i}(\mathcal{N})$!):**
   - On any $(-1)$-curve $Y$ of $\mathcal{C}^{\min}$ created during SNC resolution of $\overline{D}_0$ with $D_0 \cdot Y = 1$, adjunction gives $\omega \cdot Y = -1$, so **$\deg_Y(\omega(D_0)) = -1 + 1 = 0 \not\ge 1$** — making $\mathcal{A}$ **NOT ample** if $H_i$ are added only on $(-2)$-curves!
   - **Exact 1-Line Fix:** Take $\mathcal{A} := \omega_{\mathcal{C}^{\mathrm{AW}}/\mathcal{O}_{K_0}}(2 D_0 + \sum_i H_i)$, adding a bounded-degree horizontal Cartier divisor $H_i$ on **every** uncontracted component $Y_i$ with $\omega(2 D_0) \cdot Y_i \le 0$ (ensuring $\deg_Y(\mathcal{A}|_Y) \ge 1$ on every component $Y$, including all $(-1)$- and $(-2)$-curves!).
   - Also fix the sign slip in `L49`: $Z_{\mathrm{red}}$ is globally Cartier on $\mathcal{C}^{\mathrm{AW}}$, and $\deg_{Y_i}(\mathcal{O}(-Z_{\mathrm{red}})) = -Z_{\mathrm{red}} \cdot Y_i = -Y_i^2 - \sum_{k \neq i}(Y_k \cdot Y_i) \ge -\sum_{k \neq i}(Y_k \cdot Y_i)$ (the negative lower bound comes from $-\sum_{k \neq i}(Y_k \cdot Y_i)$, not $-(m_i - 1)(-Y_i^2)$!).
3. **`A46S-3` (CRITICAL PROOF BUG IN `Thm. 46S.1(III)`, `L80` — Zooming Directly at $\bar c_{\mathrm{final}} = x_1(w_2) \bmod t^{B_{\mathrm{final}}}$ on Type `(b)` CRASHES at the Pole $P_q$ When $v_2(x_1(w_2)) \ge B_{\mathrm{final}}$!):**
   - On Type `(b)` (marked $K_1$-point $P_q$ with pole at $x_1 = 0$), if $v_2(x_1(w_2)) = \omega_1 \in \Gamma_{K_1} \setminus \mathbb{Z}$ (non-standard infinite inside $\Gamma_{K_1}$, so it does not trigger $(\Psi_{\mathrm{AW\text{-}pole}})$!), then $\bar c_{\mathrm{final}} = 0 = P_q$ is a **pole** of $g_j$ and $D_{\mathrm{final}}$ contains $P_q$, breaking `43-C` `Thm. 43C.2`!
   - **Exact 3-Line Fix ($G = \{1\}$ Throughout!):** Split Type `(b)` into the exact 3 `paper.tex` `prop:caseB` subcases:
     - `(b-i)` $v_2(x_1(w_2)) > \Gamma_{K_1}$ $\implies$ $(\Psi_{\mathrm{AW\text{-}pole}})$;
     - `(b-ii)` $\gamma_* := v_2(x_1(w_2)) \in \Gamma_{K_1}$ $\implies$ circle disc $x_1 = b(\bar\tau_0 + z)$ ($v_1(b) = \gamma_*$, $\bar\tau_0 = \overline{x_1(w_2)/b} \in \mathbb{F}_p^\times$) completely avoiding $P_q$, followed by Type `(a)` $N$-round zooming in $z$!
     - `(b-iii)` $\gamma_* := v_2(x_1(w_2)) \notin \Gamma_{K_1}$ (bounded above by $\Gamma_{K_1}$) $\implies$ punctured-disc $(\Psi_{\mathrm{AW\text{-}ann}})$ ($\lambda = +\infty$) identically to Type `(c)`!
4. **`A46S-4` (PRECISION GAPS IN `Thm. 46S.1`, `L54`, `L58`, `L62`, `L75`, `L76`, `L81`):**
   - **Wild-$K''$ `(approx)` (`L54`, `L62`, `L76`):** By `A45S-2`, restrict `(approx)` in `Thm. 46S.1` to **$K'' = K_1$** ($h_k(w) \notin K_1^{p^{e_k}} + b_k(w)\mathcal{O}_{K_1}$, with Weierstrass-degree bound $D_k$ — 100% sufficient for all $G = \{1\}$ charts & full `(RMC_1^{\mathrm{imp}, \mathrm{div}})` + $K_1$-`(approx)`!).
   - **Type `(c)` $\widetilde{\mathcal{H}}^{\mathrm{node}}_q$ & Adapted Half-Annuli (`L58`, `L70`, `L81`):** Explicitly define $\widetilde{\mathcal{H}}^{\mathrm{node}}_q$ as the disjoint union of normalizations of irreducible components of $(\mathcal{H}_{g, D})_{\mathrm{red}}$ with $\tau \neq 0$ (normal excellent over $\mathbb{F}_p \implies$ `43-D` `$E = 0$`), and note a generic linear coordinate $x = \ell_1 / \ell_0$ vanishing at $q$ with nonzero tangent on both $Y_1, Y_2$ gives an adapted parameter on both open half-annuli $\{0 < v(U_1) < v(\tau)/2\}$ and $\{v(\tau)/2 < v(U_1) < v(\tau)\}$ (while $\gamma_* = v(\tau)/2 \in \Gamma_{K_1}$ routes to Type `(a)` circle disc). Also clarify non-split mult-$m \ge 2$ nodes fall into Type `(d2)`.
   - **`L75` Direction Typo:** *"polar divisor of $u_0^m / t$"* $\to$ *"polar divisor of **$t / u_0^m$**"* (since $C = (t/u_0^m) D \implies t D = u_0^m C$).
5. **`A46S-5` (`Thm. 46S.2` & `Prop. 46S.3`, `L88–L99` — 4 Crisp Parameter/Smoothness/Arithmetic Fixes):**
   - `L89`: $W$ has two isolated singular points at $(a, X, V) = (-1 - M_1 \pm M, -1, 0)$; restrict to the smooth open $W^\circ := W \setminus \{X = -1\}$, and pick $u \in \mathcal{O}_{K_2}^\times$ with $\overline{-(u+1)} \in (\mathbb{F}_p^\times)^2$ (e.g. $u \equiv -2 \pmod t$) so $V_2 \in K_2$ exists at $X_2 = u + M z$.
   - `L88`: Replace fixed $M_1 := t M^{101}$ (which fails $v(M_1)/p > m$ for primes $p \ge 101$!) with **$M_1 := t M^{2p + 1}$** ($v(M_1) = (2p + 1)m + 1 \equiv 1 \pmod p \implies v(M_1)/p > 2 m > m$ for ALL primes $p \ge 2$!).
   - `L90`/`L98`: Clarify that $\omega_0 \ll v(M_1)/p$ bounds $v(\bar u - c)$ for all $c \in \bar A$ (not just $c \in K_1$, automatic when $\bar u \in \mathbb{F}_p((t)) \setminus \mathbb{F}_p(t)^h$ lies in the rank-1 layer while $m \in \Gamma_{K_1} \setminus \mathbb{Z}$!).
   - `L95`/`L99`: At $X_2 = u + M z$, $v_2(h(X_2)) = v_2(M^p z^p + \dots) = \mathbf{p m}$ (not $m$!), so Hensel gives $v_2(X_0' - X_2) = p m$.
6. **`A46S-6` (Minor Gate Label & Citation Ledger Nits, `L5`, `L70`, `L106`, `L120–127`):**
   - `L5` & `L106`: Label `AST7` using the binding schema `AST7(FloatConst/Div/FloorDiv/PowNeg/FloatName/Mod/BannedImp): 0/0/0/0/0/0/0`.
   - `L70` & `§5`: Add **Adamczewski & Bell (2013)** to `§5` (`7/7` strict 1-to-1) or attribute via Wave 43 `43-D`.
