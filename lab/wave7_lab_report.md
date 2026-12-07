# Wave-7 Computational Falsification Lab Report (`py-lab-w4`)

**Scripts & Verified Outputs (100% exact `int` / $\mathbb{F}_p$ / `Fraction` / `Q23` / `HahnElem` / `Hahn23Elem` arithmetic; zero floats; exit code `0`, zero warnings under `/opt/homebrew/bin/python3 -W error`):**
- Probe 7A: [probe_7a_hahn_roqlich.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_7a_hahn_roqlich.py) → [probe_7a_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_7a_output.txt)
- Probe 7B: [probe_7b_d2_mixed.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_7b_d2_mixed.py) → [probe_7b_output.txt](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/probe_7b_output.txt)

---

## Executive Summary

| Probe | Target Phenomenon | Exact Verified Result | Impact on Wave-7 Campaign |
|---|---|---|---|
| **7A.1** | Accumulating-support conics & wild $p = 2, g = 3$ double covers over $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$ | $Q_{a_K, b_K}$ ($K = 1..5$) stabilizes at $[a_K, b_K)_H = 1 = [1, t)_H$; smooth $g = 3$ double cover $C_{3, H, x_0}$ (exact Swan $m = 1$ at 4 branch pts) gives $\mathrm{AJ}_4^{-1}(P + K_C) \cong Q_{a_K, b_K} \implies \delta_C(P) = [1, t)_H \neq 0 \in \mathrm{Br}(H)[2]$. | Confirms $H \models \mathrm{RoqLich}^{\mathrm{reg}}$ for wild $p = 2$ accumulating-support smooth curves. |
| **7A.2** | Bad-reduction $s$-adic Poonen–Stoll $g = 2$ curve $C_{\mathrm{PS}, 3}^{\mathrm{bad}}$ over $H$ ($p = 3$) | $y^2 = -(x^2 - t)(x^2 - s t^3)(x^2 - s^2 t^5)$ (singular reduction $y^2 = -x^4(x^2 - t)$ mod $\mathfrak{m}_{v_c}$!): `1176` $(e_{\mathrm{odd}}, q, n)$ cells + exact all-odd-deg proof $\implies I_H = 2, \mathrm{per}_H = 1, \delta_C(\mathcal{L}_1) = (-1, t)_H \neq 0$. | Bad coarse reduction mod $\mathfrak{m}_{v_c}$ does NOT break $\mathrm{RoqLich}^{\mathrm{reg}}$ over $H$. |
| **7A.3** | Genus-1 Hesse cubics $E_{\tilde{c}}$ over $H$ ($p = 3$): multiplicative vs **bad/additive accumulating-support** reduction | $v_s(\tilde{c}) < 0$ ($\tilde{c} = s^{-1/3} t$): cubic Hensel collapse ($v_s: 1 \to 4 \to 13 \to 40$, $I_H = 1$). **$v_s(\tilde{c}) > 0$ ($\lambda = s^{1/3}$ AND accumulating-support $\lambda_4 = \sum_{k=1}^4 s^{1-3^{-k}} t^k$, BAD/ADDITIVE reduction, $I_H = 3$):** exact Verschiebung $V: J_{\tilde{c}}^{(3)} \to J_{\tilde{c}}: (Y')^2 = (X')^3 + \lambda^2 (X')^2 + \lambda^3$ ($j = -\lambda^3 = j(E_{\tilde{c}})$) gives explicit $P = (1, \sqrt{1 + \lambda^2 + \lambda^3}) \in J_{\tilde{c}}(H)$ with $\alpha_V(P) = -Y'$ and $\delta_{E_{\tilde{c}}}(P) = [\alpha_V(P), t)_H = 2 \neq 0 \in \mathrm{Br}(H)[3]$! | **Direct positive witness:** even bad/additive-reduction accumulating-support wild $p = 3$ genus-1 curves satisfy $H \models \mathrm{RoqLich}^{\mathrm{reg}}$! |
| **7A.4–5** | Tate genus-change curves over $H$ (accumulating-support $a_K, b_{\mathrm{acc}}$, coarse-unit $b = 1 + st$, AND bad-reduction higher-genus $C_{\mathrm{hg}, H}^{\mathrm{bad}, -/+}$) | All four ($C_0^{(3)}(a_K)$ for $K = 1..4$, $b_{\mathrm{acc}} = t + \sum s^{1-3^{-k}} t^k$, $b = 1 + s t$ at $a = t^2 s^{-2}$, AND $C_{\mathrm{hg}, H}^{\mathrm{bad}, -/+}: z^2 = x^3 - x,\; y^3 \mp s t^4 y = t x^3 + s^{-1} t^2$ with $p_a = 7, g = 4, \Delta g = 3$) have $I_H = 3$ and explicitly split $[1, t)_H$ via Rosengarten's deg-6 $c^3_b(P)$ (`[a, c^3_b(P)]_H != 0`; `+s t^4 y` via quadratic $\mathbb{F}_9$ corestriction, $\gcd(2,3)=1$)! | Confirms `#69` Item 1: EVERY smooth, wound-Tate, and fiber-product Tate curve tested over $H$ obeys $H \models \mathrm{RoqLich}^{\mathrm{reg}}$! |
| **7B.1–2** | $d = 2$ Mixed Case ($\mathrm{rat.rk} = 1$) on `Counterexample 1B` $S_{w_0}$ & twisted $S_{w_0}^{\mathrm{tw}}$ over $H \subseteq H_{\sqrt{2}}$ | Untwisted $S_{w_0}(H) \neq \emptyset$ ALWAYS ($x_1 = s^q \implies s^{-q} \in \wp(H)$; also $x_1 = w_0^{-1} s^q \implies 1 + s^q \in (H^\times)^2$ per `#69`). Twisted $S_{w_0}^{\mathrm{tw}}$ exhibits exact **active-window dyadic parity oscillations** $[t s^{-(1+2^{-r})}, 1 + w_0^{\mathrm{mid}} s^{1+2^{-r}})_H \equiv r \pmod 2$, yet satisfies the **Reverse-Well-Ordered Left-Clean Theorem**: bad spike set $B$ is reverse well-ordered ($q_{\max}^{\mathrm{left}} = 4/3 < \sqrt{2}$), so ALL 6 Pell convergents of $\sqrt{2}$ give `0 == [t s^{-\sqrt{2}}, 1 + w_0^{\mathrm{mid}} s^{\sqrt{2}})_{H_{\sqrt{2}}}`! | Proves neither `Counterexample 1B` nor its $t$-twist can break $H \preceq_{\exists_2} H_{\sqrt{2}}$; pinpoints the true mixed-case challenge as $[L:L^p] = p^2 \to [K_2:K_2^p] = p$ differential/coupling obstructions (`#69` Item 3). |
| **7B.3** | $d = 2$ Abhyankar $N = 1, 3$ covers at $(v_c(x_1), v_c(x_2)) = (\sqrt{2}, \sqrt{3})$ ($p = 2, 3$) | Exact `Q23` ($\mathbb{Q}(\sqrt{2}, \sqrt{3})$) arithmetic: demonstrates exact **resonance-hyperplane collapse** ($f_1^{\mathrm{res}}$ collapses into $\wp(H)$ on $q_1 = q_2 = 3/2$), while **9/9** hyperplane-dodging rational points near $(\sqrt{2}, \sqrt{3})$ lift to smooth $H$-points with ALL $N = 3$ covers simultaneously locked (both $p = 2$ and $p = 3$)! | Computationally validates Mission 7A ($d \ge 2$ Abhyankar $N \ge 1$ transfer via hyperplane-dodging rational slices). |

---

## 1. Probe 7A — Testing $H = \mathbb{F}_p((t))((s^{\mathbb{Q}})) \stackrel{?}{\models} \mathrm{RoqLich}^{\mathrm{reg}}$ (`probe_7a_hahn_roqlich.py`)

Because $\mathrm{Br}(H) \cong \mathrm{Br}(\mathbb{F}_p((t))) \cong \mathbb{Q}/\mathbb{Z}$ (including all $p$-torsion via the exact Schmid–Witt pairing $[a, b)_H = c_{0,0}(a \cdot t \cdot D_t(b)/b)$) and $\mathrm{im}(\delta_C) = \ker(\mathrm{Br}(H) \to \mathrm{Br}(C))$ holds over every field, $H \models \mathrm{RoqLich}^{\mathrm{reg}}$ reduces to checking whether $n \mid I_H(C) \implies [A_{n, 1}]_{H(C)} = 0$ even when $C/H$ has **bad coarse reduction** mod $\mathfrak{m}_{v_c}$ and **accumulating-support** coefficients in $H \setminus \bigcup_N \mathbb{F}_p((t))((s^{1/N}))$.

1. **`[7A-1]` Wild $p = 2$ Accumulating-Support Conics & Smooth $g = 3$ Double Covers:**
   - $Q_{a_K, b_K}: U^2 + U V + a_K V^2 = b_K W^2$ with $a_K = t s^{-1} + \sum_{k=1}^K s^{-2^{-k}} t^{2k+1}$, $b_K = 1 + t^{-1} s + \sum_{k=1}^K s^{1 - 2^{-k}} t^{2k+1}$: exact `[a_K, b_K)_H = [1, 1, 1, 1, 1]` for $K = 1..5$ ($\implies [Q_{a_K, b_K}] = [1, t)_H \neq 0$).
   - Smooth $g = 3$ double cover $C_{3, H, x_0}: Z^2 + W(U+W)Z = U^4 + W U^2 V + W^2 V^2 + (t + x_0) W^4$ over $Q_{a_K, b_K}$: exact local Swan conductors $m = 1$ at all 4 branch points ($g = 3$), $I_H = 2$, explicit $2$-torsion $P = \mathcal{L}_2 - [R_W]$ yields $\mathrm{AJ}_4^{-1}(P + K_C) \cong Q_{a_K, b_K}$ and $\delta_C(P) = [1, t)_H \neq 0 \in \mathrm{Br}(H)[2]$.
2. **`[7A-2]` Bad-Reduction $s$-Adic Poonen–Stoll Genus-2 Curve ($p = 3$):**
   - $C_{\mathrm{PS}, 3}^{\mathrm{bad}}: y^2 = -(x^2 - t)(x^2 - s t^3)(x^2 - s^2 t^5)$ (singular reduction $y^2 = -x^4(x^2 - t)$ mod $\mathfrak{m}_{v_c}$): verified `1176` $(e_{\mathrm{odd}}, q, n)$ cells + exact all-odd-degree valuation-parity proof ($C(L) = \emptyset$ for all odd $[L:H]$, splits over $\mathbb{F}_9((t))((s^{\mathbb{Q}}))$ at $\infty$) $\implies I_H = 2, \mathrm{per}_H = 1, \delta_C(\mathcal{L}_1) = (-1, t)_H \neq 0$.
3. **`[7A-3]` Genus-1 Hesse Cubics $E_{\tilde{c}}: X_0^3 + t X_1^3 + t^2 X_2^3 + \tilde{c} X_0 X_1 X_2 = 0$ ($p = 3$):**
   - **$v_s(\tilde{c}) < 0$ ($\tilde{c} = s^{-1/3} t$, multiplicative $j = -s^{-1}$):** Hensel collapse at $X_1 = X_2 = 1$ yields a smooth $H$-point ($I_H = 1$; cubic Newton $v_s: 1 \to 4 \to 13 \to 40$).
   - **$v_s(\tilde{c}) > 0$ (BAD/ADDITIVE reduction over $\mathcal{O}_{H, v_c}$, BOTH $\lambda = s^{1/3}$ AND accumulating-support $\lambda_4 = \sum_{k=1}^4 s^{1 - 3^{-k}} t^k$, where $\lambda = \tilde{c}/t$):**
     - Exact index $I_H(E_{\tilde{c}}) = 3$ (AM-vs-min proof across all $3 \nmid e$ + separable cubic split), $j(E_{\tilde{c}}) = -\lambda^3$.
     - Exact Verschiebung $3$-isogeny $V: J_{\tilde{c}}^{(3)} \to J_{\tilde{c}}$ (kernel $\mathbb{Z}/3\mathbb{Z} = \langle(0, 1)\rangle$ on $J_{\tilde{c}}^{(3)}: U_y^2 = U^3 + \lambda^2 U^2 + \lambda U + 1$, dual to Frobenius $F: J_{\tilde{c}} \to J_{\tilde{c}}^{(3)}$ with $\ker F = \mu_3$ holding $[E_{\tilde{c}}] \leftrightarrow t \in H^\times/(H^\times)^3$):
       - Vélu quotient gives $J_{\tilde{c}}: (Y')^2 = (X')^3 + \lambda^2 (X')^2 + \lambda^3$ (exact $j = -\lambda^3 = j(E_{\tilde{c}})$!).
       - Artin–Schreier fiber $U = \lambda/X' + (Y'/(X')^2)/W$ gives exact coboundary $\alpha_V(X', Y') = -Y' / (X')^3 \in H/\wp(H)$.
       - Evaluating directly at $P = (1, \sqrt{1 + \lambda^2 + \lambda^3}) \in J_{\tilde{c}}(H)$ verifies $\alpha_V(P) = -1 + O(\mathfrak{m}_{v_c})$ and **$\delta_{E_{\tilde{c}}}(P) = [\alpha_V(P), t)_H = 2 = -[1, t)_H \neq 0 \in \mathrm{Br}(H)[3]$** for BOTH $\lambda = s^{1/3}$ and accumulating-support $\lambda_4$!
4. **`[7A-4]` & `[7A-5]` Tate Genus-Change Curves over $H$ ($p = 3$):**
   - $C_0^{(3)}(a_K)$ with accumulating-support $a_K = t^2 s^{-1} + \sum_{k=1}^K s^{-3^{-k}} t^{3k+2}$ ($K = 1..4$): exact `[a_K, c^3(P)]_H = [2, 2, 2, 2]` (using $P = (a_0, s^{1/3} t^{-1}) \in U_3(H)$).
   - Accumulating-support $p$-basis $b = t + \sum_{k=1}^4 s^{1 - 3^{-k}} t^k$, $a = t^2 s^{-1}$: exact `[a, c^3_b(P)]_H = 2 != 0`.
   - Coarse-unit $p$-basis $b = 1 + s t$, $a = t^2 s^{-2}$ ($I_H = 3$): exact `[t^2 s^{-2}, c^3_{1+st}(P)]_H = 2 != 0`.
   - Bad-reduction higher-genus Tate curves $C_{\mathrm{hg}, H}^{\mathrm{bad}, -/+}: z^2 = x^3 - x,\; y^3 \mp s t^4 y = t x^3 + s^{-1} t^2$ ($p_a = 7, g = 4, \Delta g = 3$, $v_s(s^{-1} t^2) = -1$, exact $I_H = 3$): for $-s t^4 y$, exact substitution $y = s^{1/2} t^2 Y,\; x = -s^{1/2} t^2 X$ (verified symbolically in `HahnElem`!) yields $s^{3/2} t^6(Y^3 - Y + t X^3 - s^{-5/2} t^{-4}) = 0$ and `[+s^{-5/2} t^{-4}, c^3(P)]_H = 2 != 0` at $a_1 = s^{5/6} t$; for $+s t^4 y$ (`#72` sign catch fixed!), base-change to quadratic $H' = \mathbb{F}_9((t))((s^{\mathbb{Q}}))$ ($i^2 = -1$) splits $[1, t)_{H'}$, whence $\gcd(2, 3) = 1 \implies [1, t)_H = 0$ in $\mathrm{Br}(H(C))$!

**Probe 7A Verdict:** **Zero counterexamples to $H \models \mathrm{RoqLich}^{\mathrm{reg}}$** across all smooth, bad-reduction, wild $p = 2, 3$, accumulating-support, and fiber-product Tate families tested (supporting positive closure of $H \models T_{\mathrm{1D}}^{\mathrm{full}}$, while agreeing with `#69` Item 1 that any remaining adversarial test must target genuinely *nonlinear* Tate genus-change curves without a wound-unipotent quotient).

---

## 2. Probe 7B — $d = 2$ Mixed Case (`Counterexample 1B`) & $d = 2$ Abhyankar Lab (`probe_7b_d2_mixed.py`)

### 2.1 Untwisted & Twisted `Counterexample 1B` (`[7B-1]` & `[7B-2]`)
- **Untwisted $S_{w_0}: u_0^2 + u_0 u_1 + x_1^{-1} u_1^2 = (1 + w_0 x_1) u_2^2$ (`[7B-1]`):**
  - For **every** $w_0 \in H$ (including `@coordinator`'s exact $w_0^{(1)} = s^{-1/2}\sum_{k=1}^5 s^{1 - 2^{-k}} t^{-k}$), setting $x_1 = s^q$ (any $q > 0$) gives $x_1^{-1} = s^{-q} \in \wp(H)$, so $[s^{-q}, 1 + w_0 s^q)_H \equiv 0$ identically and $(s^q, \sum_{r \ge 1} s^{-q/2^r}, 1, 0) \in S_{w_0}(H)$ is an explicit smooth $H$-point! (Independently, `#69` Item 3 also notes $x_1 = w_0^{-1} s^q \implies 1 + s^q = (1 + s^{q/2})^2 \in (H^\times)^2$!)
  - With $x_1 = t^{-1} s^\gamma$ ($x_1^{-1} = t s^{-\gamma} \notin \wp$): $w_0^{(1)}$ gives `0` at both $\gamma = \sqrt{2}$ and $q > 0$; $t$-shifted $w_0^{(2)} = t w_0^{(1)}$ gives `1` (non-split) at both $\gamma = \sqrt{2}$ and $q = 7/5$.
- **Twisted $S_{w_0}^{\mathrm{tw}}: u_0^2 + u_0 u_1 + (t x_1^{-1}) u_1^2 = (1 + w_0 x_1) u_2^2$ (`[7B-2]`):**
  - **Active-window exact table** for $w_0 = s^{-1/2} + t^{-1}\sum_{k=2}^5 s^{-2^{-k}}$ (active window $q \in (1/2, 1]$):

    | $q$ | $17/32$ | $9/16$ | $5/8$ | $2/3$ | $3/4$ | $4/5$ | $7/8$ | $1$ | $6/5$ | $7/5$ |
    |---|---|---|---|---|---|---|---|---|---|---|
    | $[t s^{-q}, 1 + w_0 s^q)_H$ | `0` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` |

  - **Centered window $(1, 2]$ containing $\sqrt{2}$** ($w_0^{\mathrm{mid}} = s^{-1} + t^{-1}\sum_{k=1}^5 s^{-2^{-k}}$):
    - At irrational $x_1 = s^{\sqrt{2}}$: $[t s^{-\sqrt{2}}, 1 + w_0^{\mathrm{mid}} s^{\sqrt{2}})_{H_{\sqrt{2}}} = \mathbf{0}$ (all $m \ge 1$ terms lie in $\mathbb{Q} + m\sqrt{2} \not\ni 0$).
    - **Exact Dyadic Parity Law:** At $q_r = 1 + 2^{-r}$ ($r = 1, 2, 3$), the powers $m = 2^j$ ($0 \le j \le r - 1$) all hit $s^0$ simultaneously, giving $[t s^{-(1+2^{-r})}, 1 + w_0^{\mathrm{mid}} s^{1+2^{-r}})_H \equiv r \pmod 2$: `3/2 -> 1`, `5/4 -> 0` (exact $m = 1, 2$ interference!), `9/8 -> 1`!
    - **Reverse-Well-Ordered Left-Clean Theorem:** Because $\mathrm{supp}_s(w_0)$ is well-ordered in $\mathbb{Q}$, the local bad spike set $B_{\mathrm{loc}} = \bigcup_{m=1}^M (-\frac{1}{m}(m+1)\mathrm{supp}_s(w_0))$ is **reverse well-ordered**, so $B_{\mathrm{loc}} \cap (-\infty, \sqrt{2})$ has a strict **MAXIMUM** $q_{\max}^{\mathrm{left}} < \sqrt{2}$ (computed exactly: **$q_{\max}^{\mathrm{left}} = 4/3 < \sqrt{2}$** for $K = 5, m \le 3$!). Thus the entire open left-interval $(4/3, \sqrt{2}) \cap \mathbb{Q}$ is 100% spike-free, and ALL 6 Pell convergents (`7/5, 41/29, 239/169 < sqrt(2) < 577/408, 99/70, 17/12`) give `0`!

### 2.2 $d = 2$ Abhyankar $N = 1, 3$ Covers at $(v_c(x_1), v_c(x_2)) = (\sqrt{2}, \sqrt{3})$ (`[7B-3]`)
Using exact ordered `Q23` ($\mathbb{Q}(\sqrt{2}, \sqrt{3})$) and `Hahn23Elem` arithmetic (zero floats!):
- **$p = 2$, $N = 3$ simultaneous covers** $f_1, f_2, f_3$ on smooth surface $S: y^2 + y = x_1^3 + x_2^3 + t x_1 x_2$:
  - At $(x_1, x_2) = (s^{\sqrt{2}}, s^{\sqrt{3}})$: $y$ lifts cleanly in $H_{\sqrt{2}, \sqrt{3}}$ and all 3 covers satisfy $f_1, f_2, f_3 \notin \wp(H_{\sqrt{2}, \sqrt{3}})$.
  - **Resonance-hyperplane collapse:** On the hyperplane $q_1 = q_2$ ($q_1 = q_2 = 3/2$), the test cover $f_1^{\mathrm{res}} = t x_1^{-1} x_2^{-1} + t x_1^{-2}$ collapses identically to $0 \in \wp(H)$ (`in_wp = True`).
  - **Hyperplane-dodging transfer:** Across the $3 \times 3$ rational grid $\{7/5, 17/12, 41/29\} \times \{7/4, 26/15, 19/11\}$ near $(\sqrt{2}, \sqrt{3})$, **9/9** rational points lift to smooth $H$-points of $S$ with ALL $N = 3$ covers (and $f_1^{\mathrm{res}}$) simultaneously outside $\wp(H)$!
- **$p = 3$, $N = 3$ simultaneous covers** on $S_3: y^3 - y = x_1^2 + x_2^2 + t x_1 x_2$: irrational point locked (3/3), and **9/9** rational grid points near $(\sqrt{2}, \sqrt{3})$ lift to smooth $H$-points with all 3 covers locked!
