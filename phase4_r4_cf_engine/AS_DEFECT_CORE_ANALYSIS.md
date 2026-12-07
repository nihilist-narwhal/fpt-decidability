# Pillar 2: Paper-First Analysis of the Artin–Schreier Defect Core of $\mathrm{T2}^\exists$ for $(\mathrm{R4})$ in Dimension 4

**Date:** 5 December 2026.  
**Verification script:** [`../notes/test_as_defect_core.py`](../notes/test_as_defect_core.py) (`python3 -B -I -W error`, exact `Fraction` + $\mathbb{F}_p(t)$ arithmetic, **PASS 16 FAIL 0**).  
**Conventions:** Strictly follows [`CF_SPINE_R4_DIM4.md`](CF_SPINE_R4_DIM4.md). Nothing divides by $p$; derivatives are Hasse–Schmidt; $p = 2$ is checked separately everywhere. Every claim carries a single verification label (`[Proved here]`, `[Verified on examples]`, `[Cited]`, `[Gap]`, `[False]`, `[Overclaim]`, `[Open]`) and an explicit **base-field uniformity** tag:
- **(U-large):** Uses ONLY largeness of the base field $E_0$ (with $\mathrm{res}|_{E_0} = \mathrm{id}$ onto $K_2 w = E_0$, which automatically gives separability and relative algebraic closure of $E_0 \subseteq K_2$), valid for **every** residue field $E = K_2 w$ in `BQ-w` and ADF `(R4)`.
- **(U-pbasis):** Additionally uses $[E_0 : E_0^p] = p$ with $p$-basis $\{t\}$ (valid for every $E = K_2 w$ in `BQ-w` under `(A1)`).
- **(C-complete):** Relies on completeness of $\mathbb{F}_p((t))$. *(None of the new results below require `(C-complete)`.)*

---

## 0. Executive Verdict

1. **Dissection of `S2_build_AS_point.py` / `LAB_T2_S2_AS_point.txt` (§1): 100% artifact, NOT a genuine AS-defect mechanism.** `[Proved here]` `[Verified on examples]`
   - The `SMOOTH` exit at blowup 6 with centre pattern $(\tfrac12, \tfrac12, \varepsilon, \varepsilon, \tfrac12, \varepsilon)$ ($\varepsilon = \tfrac{1}{16}$ for `as_short`, $\tfrac{1}{32}$ for `as_long`) is caused by **four independent defects** in S2's construction:
     1. **$F_0 = y_5^2 + y_1 y_5 + y_2 y_3 + y_4^2 + y_1 y_2$ is linear in $y_1$ (and in $y_3$)**, so $V(F_0)$ is rational (birational to $\mathbb{A}^4$). Exactly 6 pair moves isolate $\partial_{y_1} F_6 = 1 + y_5'' \in \mathcal{O}_w^\times$ and eliminate $y_1$ ($k = 0, N = 4$), **completely blind to $y_5$ beyond its second term $s^{1/2 + \varepsilon}$** (tested identically with a 2-term polynomial $y_5 = s^{1/2} + s^{1/2 + 1/7}$!).
     2. **Non-generic point:** $y_1, y_2, y_3, y_4 \in \mathbb{F}_2[s^{1/2^m}]$ ($m=4$ or $10$), so $\operatorname{trdeg}_{K_1} K_1(P) = 1 \le 3$ (not 4).
     3. **Zero defect and discrete value group $\Gamma_P \cong \mathbb{Z}$, NOT $\mathbb{Z}[\tfrac12]$:** $[K_1(P) : K_1(s)] \le 2^{m+1}$, so $\Gamma_P \subseteq \tfrac{1}{2^{m+1}}\mathbb{Z}$ is discrete, $(K_1(s), w)$ is defectless, and $e(K_1(P)/M) = 2, f = 1, d = 1$. The script's diagnostic `Gamma_P contains 1/2^k` confuses **ambient Hahn-series support denominators** with the **value group** $w(K_1(P)^\times)$.
     4. **Tame-cusp bypass warning (§5.1):** Even after removing all linear variables, any AS hypersurface $y_5^p - g^{p-1} y_5 - H = 0$ whose leading monomial in $H$ has an exponent $b$ coprime to $p$ (e.g. $y_2^3$ at $p=2$ or $y_2^2 y_3^2 y_4^2$ at $p=3$) is a tame $(p, b)$ cusp that `R_min` resolves in $O(p + b)$ blowups via projection switching — even when $F/M$ carries a provable dependent AS defect!

2. **Structural prohibition of pure AS defect over an Abhyankar base (§2):** `[Proved here, given Cited KK05 Generalized Stability]` **(U-large)**
   - Every algebraic defect extension $F = M(\vartheta)$ inside a generic 4-fold $(F, \nu)$ MUST sit atop a **4-dimensional non-Abhyankar base** $M$ ($\operatorname{rr}\Gamma_M \le 3$). Even over an Abhyankar 3-fold $M_3$, one must first take a non-Abhyankar trdeg-1 extension $M_4 = M_3(y_4)$ before any algebraic AS defect can occur.
   - We construct **explicit, provable** generic independent and **dependent** AS-defect 4-folds for all $p \ge 2$ (including $p = 2, 3$), proving $\operatorname{dist}(\vartheta, M^h) \le -1 < 0$ for $x_2 = y^p$, $y = \sum_{k \ge 1} s^{1 - 1/p^{k!}}$, $\vartheta^p - \vartheta = x_2 / x_1^{2p}$ (using Kedlaya 2006 `[Cited]` for $w(y - \alpha) < 1$ over $E_0(s)^{\mathrm{alg}}$).

3. **Three sharp new results on Kuhlmann defect invariants, Exit 1 vs Exit 2, and subclasses (§3–§4):**
   - **Hard Fiber-Jacobian Floor for Dependent AS Defect (Theorem 3.2):** `[Proved here]` **(U-large)** For **every** integral AS presentation $F_{\rm eq}(y_5) = y_5^p - u^{p-1} y_5 - v = 0$ ($u, v \in M$, $y_5 \in \mathfrak{m}_w$) of an AS-defect extension $F = M(\vartheta)$:
     $$w(\partial_{y_5} F_{\rm eq}) \;=\; (p - 1)\, w(u) \;>\; -(p - 1)\, \operatorname{dist}(\vartheta, M^h).$$
     Hence for **dependent** AS defect ($\operatorname{dist}(\vartheta, M^h) = \delta < 0$), $w(\partial_{y_5} F_{\rm eq})$ is **hard-floored strictly above $(p-1)|\delta| > 0$** over the same base $M$: neither Exit 1 nor Exit 2 via $\partial_{y_5}$ can ever shrink $w(\partial_{y_5})$ past $(p-1)|\delta|$ without **projection switching**. For **independent** AS defect ($\operatorname{dist} = 0^-$), the field-level floor vanishes, but shrinking the **model** Jacobian $w_{\min J_k}$ encounters denominator penalties $w(q_u), w(q_v)$ from clearing poles of $u, A \in M$.
   - **Exit 1 $\iff$ Local Uniformization of $\nu$ (Proposition 3.1):** `[Proved here]` **(U-large)** Reaching Exit 1 via $\mathcal{O}_\exists$ at a generic $P$ is **literally equivalent** to local uniformization of $\nu$ over $E_0$, and implies $F \subseteq (M', \nu|_{M'})^h$ for the 4 non-pivot coordinates (completely erasing algebraic defect via projection switching, while still requiring LU of the transcendental 4-fold $M'$).
   - **Single-Coordinate Algebraic-Approximation Slicing (Theorem 4.1 — strictly stronger than `BQ-Abh-Perturb` in dim 4):** `[Proved here]` **(U-large)** On any hypersurface $F(y_1, \dots, y_5) = 0$ with $P = (b_1, \dots, b_5) \in V_0(K_2) \cap \mathcal{O}_w^5$ ($V_0 = V \setminus \{D = 0\}$) and $\mu := w_{\min J}(P) = w(\partial_{y_5} F(P)) < \infty$: if **EVEN ONE** base coordinate $b_j$ ($j \in \{1, 2, 3, 4\}$) satisfies
     $$\delta_j^{\rm alg}(P) \;:=\; \operatorname{dist}\bigl(b_j,\; E_0(b_{\{1,2,3,4\}\setminus\{j\}})^{\mathrm{alg}} \cap K_2\bigr) \;>\; \max\bigl(\mu,\; w(D(P))\bigr),$$
     then **1-variable Hensel `S1+` + Bridge B(ii) (Cossart–Piltant in dim $\le 3$) yields $W(E_0) \neq \emptyset$ UNCONDITIONALLY — with ZERO denominator penalty on $w(h(P))$ and REGARDLESS of arbitrary independent or dependent AS defect in $b_5$ and arbitrary Kaplansky low-breadth defect in the other three base coordinates!**
     - In particular, **every** AS-defect 4-fold over an Abhyankar 3-fold $M_3$ whose 4th coordinate $b_4$ lies in $\widehat{M_3^{\mathrm{alg}}} \cap K_2$ (formal power series, Poonen/Kedlaya series, Cauchy limits) is **unconditionally closed** in dim 4 over **every** large base field $E_0$.

4. **Two concrete refutations (§4.3 & §5.2):**
   - **Kaplansky gap-law limitation at $m = 2$ (Proposition 4.3):** `[Proved here]` `[Verified on examples]` In `G_defect_graphing.md` Lemma 4.4, although $D = \delta - 2 w_{\min J}$ increases by $v_c$ per skeleton-centred point blowup at multiplicity $m = 2$ (which covers **every** quadratic / $p = 2$ AS singularity!), the sharper `E2+` gap $D_1 = \delta - w_{\min J}$ satisfies $D_1' \ge D_1 + (m - 2) v_c = D_1$ (**zero guaranteed gain**). If $J_0 \ge \delta_0$ and $m = 2$ throughout, then $\delta_n$ hits $0$ before $J_n$ does, so $D_n = \delta_n - 2 J_n = (\delta_0 - J_0) - J_n < 0$ can **never** trigger Exit 2 before Exit 1 (even without Zeno!).
   - **`p = 3` GM pair-move freeze witness `F_w3` (§5.2):** `[Verified on examples]` On $F_{\rm w3} = y_5^3 - y_1^2 y_2^2 y_5 - (y_1^2 y_2^2 y_3^2 + y_1^2 y_3^2 y_4^2 + y_2^2 y_3^2 y_4^2)$ in char $3$ (every variable degree $\ge 2$, no linear terms), `LAB_T2_S2`'s GM pair-move rule freezes $w_{\min J} = 1$ across steps 7–12 while cycling $(y_4, y_5)$ at $v_c = 4/81$ (blocked from factoring $y_4, y_5$ by the monomial $2 y_1^2$), whereas `R_min` exits `SMOOTH@2`.

5. **Distilled atomic core remaining `[Open]` (§6):**
   After Theorem 4.1, `BQ-Abh-Perturb`, and `BQ-Abh-Coarsening`, any surviving generic 4-fold witness over a large field $E_0$ must simultaneously satisfy:
   - $\operatorname{trdeg}_{E_0} F = 4$, rank 1, $\Gamma_P$ dense with $\operatorname{rr}(\Gamma_P) \le 3$;
   - **ALL FOUR** base coordinates have low base-3 algebraic breadth: $\delta_j^{\rm alg}(P) \le \max(w_{\min J}(P), w(D(P)))$ for all $j \in \{1, 2, 3, 4\}$ (so in $\operatorname{rr} = 1$, three mutually low-breadth Kaplansky series);
   - Wild singularity blocking tame $(p, b)$-cusp projection switching, with $w_{\min J}(P)$ above the base breadth ceiling.

---

## 1. Complete Post-Mortem of `S2_build_AS_point.py` and `LAB_T2_S2_AS_point.txt`

In [`S2_build_AS_point.py`](/Users/neoleo/Downloads/MVLean/MVLean/Research/CFLab/scripts/T2/S2_build_AS_point.py) and [`LAB_T2_S2_AS_defect.py`](/Users/neoleo/Downloads/MVLean/MVLean/Research/CFLab/scripts/T2/LAB_T2_S2_AS_defect.py) (`build_as`), the $p = 2$ hypersurface is
$$F_0(y_1, y_2, y_3, y_4, y_5) \;=\; y_5^2 + y_1 y_5 + y_2 y_3 + y_4^2 + y_1 y_2 \;=\; y_1(y_5 + y_2) + y_5^2 + y_2 y_3 + y_4^2.$$
In [`LAB_T2_S2_AS_point.txt`](/Users/neoleo/Downloads/MVLean/MVLean/Research/CFLab/results/LAB_T2_S2_AS_point.txt), all six runs (`as_short_K6/10/14` and `as_long_K6/10/14`) exited `SMOOTH` at blowup 6 with $k = 0, N = 4$ (eliminating $y_1$), with centre sequences `['1/2', '1/2', '1/16', '1/16', '1/2', '1/16']` (`as_short`) and `['1/2', '1/2', '1/32', '1/32', '1/2', '1/32']` (`as_long`).

### Proposition 1.1 (Exact Mechanism of S2's 6-Blowup Exit) `[Proved here]` `[Verified on examples]` **(U-large)**
Let $E_0$ be any field of characteristic $2$, and let $P = (b_1, b_2, b_3, b_4, b_5) \in \mathcal{O}_w^5$ be **any** point on $F_0 = 0$ satisfying:
$$v(y_1) = 1,\quad v(y_2) = v(y_3) = \tfrac12,\quad v(y_4) = \tfrac34,\quad \overline{y_5/y_2} = \overline{y_3/y_2} = 1,$$
with $\varepsilon := w(y_5/y_2 - 1) \in (0, \tfrac14)$ and $w(y_3/y_2 - 1) = 2\varepsilon$. Then the six pair moves (interleaved with Op 1 translations by $1$ after moves 1, 2, 4)
$$T(y_2 \to y_5),\quad T(y_2 \to y_3),\quad T(y_5' \to y_3'),\quad T(y_3'' \to y_5'),\quad T(y_2 \to y_4),\quad T(y_3'' \to y_4')$$
transform $F_0$ through the exact polynomials:
1. After $y_5 = y_2(1 + y_5')$ ($v_c = \tfrac12$, $v(y_5') = \varepsilon$):
   $$F_1 = y_4^2 + y_2 y_3 + y_2^2 + y_2^2 y_5'^2 + y_1 y_2 y_5'.$$
2. After $y_3 = y_2(1 + y_3')$ ($v_c = \tfrac12$, $v(y_3') = 2\varepsilon$):
   $$F_2 = y_4^2 + y_2^2 y_5'^2 + y_2^2 y_3' + y_1 y_2 y_5'.$$
   Since $y_2^2 y_5'^2$ and $y_2^2 y_3'$ have equal value $1 + 2\varepsilon < \tfrac32 = v(y_4^2)$, $\overline{y_3'/y_5'^2} = 1$.
3. After $y_3' = y_5' y_3''$ ($v_c = \varepsilon$, $v(y_3'') = \varepsilon$, $\overline{y_3''/y_5'} = 1$):
   $$F_3 = y_4^2 + y_2^2 y_5'^2 + y_2^2 y_3'' y_5' + y_1 y_2 y_5'.$$
4. After $y_5' = y_3''(1 + y_5'')$ ($v_c = \varepsilon$):
   $$F_4 = y_4^2 + y_2^2 y_3''^2 (y_5'' + y_5''^2) + y_1 y_2 y_3'' (1 + y_5'').$$
   Matching $v(y_4^2) = \tfrac32$ against $v(y_2^2 y_3''^2 y_5'') = 1 + 2\varepsilon + v(y_5'')$ (since $v(y_1 y_2 y_3'') = \tfrac32 + \varepsilon > \tfrac32$) forces $v(y_5'') = \tfrac12 - 2\varepsilon > 0$.
5. After $y_4 = y_2 y_4'$ ($v_c = \tfrac12$, legal since $\tfrac34 \ge \tfrac12$; divides out $y_2$, leaving $v(y_4') = \tfrac14$):
   $$F_5 = y_2 y_4'^2 + y_2 y_3''^2(y_5'' + y_5''^2) + y_1 y_3''(1 + y_5'').$$
6. After $y_4' = y_3'' y_4''$ ($v_c = \varepsilon$, legal since $\tfrac14 > \varepsilon$; divides out $y_3''$, leaving $v(y_4'') = \tfrac14 - \varepsilon > 0$):
   $$F_6 = y_2 y_3'' (y_4''^2 + y_5'' + y_5''^2) + y_1 (1 + y_5'').$$

Here $\partial_{y_1} F_6 = 1 + y_5'' \in \mathcal{O}_w^\times$ is a **unit** ($w = 0$). Unit pruning `(3')` immediately eliminates $y_1$, giving $k = 0, N = 4$ (`SMOOTH`) with centre sequence $(\tfrac12, \tfrac12, \varepsilon, \varepsilon, \tfrac12, \varepsilon)$. $\blacksquare$

**Consequences (why S2 says nothing about Artin–Schreier defect):**
- **Exact match to `LAB_T2_S2_AS_point.txt`:** In `as_short`, $y_3 = s^{1/2} + s^{5/8} + \dots \implies 2\varepsilon = \tfrac18 \implies \varepsilon = \tfrac{1}{16}$ and $v(y_5'') = \tfrac12 - \tfrac18 = \tfrac38$. In `as_long`, $y_3 = s^{1/2} + s^{9/16} + \dots \implies 2\varepsilon = \tfrac{1}{16} \implies \varepsilon = \tfrac{1}{32}$ and $v(y_5'') = \tfrac12 - \tfrac{1}{16} = \tfrac{7}{16}$. Both match every logged value in `LAB_T2_S2_AS_point.txt` identically, and are completely independent of the AS depth $K = 6, 10, 14$.
- **Blindness to the AS root:** `test_as_defect_core.py` Test 1 replaces the AS series $y_5$ by a **2-term polynomial** $y_5 = s^{1/2} + s^{1/2 + \varepsilon}$ (solving linearly for $y_3$) with $\varepsilon \in \{\tfrac{1}{16}, \tfrac{1}{32}, \tfrac17\}$ — including **non-dyadic $\varepsilon = \tfrac17$** — and gets the **exact same `SMOOTH@6`** exit eliminating $y_1$.

### Proposition 1.2 (S2's Point is Non-Generic, Discrete, and Defectless) `[Proved here]` `[Verified on examples]` **(U-large)**
In both `as_short` and `as_long` of `S2_build_AS_point.py` / `LAB_T2_S2_AS_defect.py`:
1. **Non-generic ($\operatorname{trdeg} = 1$, not $4$):** $y_1 = s$, and $y_2, y_3, y_4$ are finite sums in $\mathbb{F}_2[s^{1/2^m}]$ ($m = 4$ for `as_short`, $m = 10$ for `as_long`), so $M := K_1(y_1, y_2, y_3, y_4) \subseteq K_1(s^{1/2^m})$. Since $y_5$ satisfies $F_0 = 0$ of degree $2$ over $M$, $[K_1(P) : K_1(s)] \le 2^{m+1}$ and $\operatorname{trdeg}_{K_1} K_1(P) = 1 \le 3$.
2. **Discrete value group $\Gamma_P \cong \mathbb{Z}$, NOT $\mathbb{Z}[\tfrac12]$:** Any finite extension of $(K_1(s), w)$ ($\Gamma = \mathbb{Z}$) has value group of finite index in $\tfrac{1}{[K_1(P):K_1(s)]}\mathbb{Z}$, hence $\Gamma_P \cong \mathbb{Z}$ (discrete). By `CF_SPINE` Part III Cor. 2.3, even standard point blowups terminate on any $\Gamma_P \cong \mathbb{Z}$ point.
3. **Zero defect ($d(K_1(P)/M) = 1, e = 2, f = 1$):** $(K_1(s), w)$ is an Abhyankar trdeg-1 function field over the trivially valued defectless field $K_1$, hence defectless (DVR of a function field over a field; also Generalized Stability). Thus its finite extension $M$ is defectless, forcing $d(K_1(P)/M) = 1$. In `as_short`, `test_as_defect_core.py` verifies directly that $z = y_5/y_1$ has first term outside $\tfrac{1}{16}\mathbb{Z}$ at $s^{-11/32}$ (denominator $32$), certifying $e(K_1(P)/M) = 2$.
4. **Diagnosis of S2's false claim `[False]`:** The claim in `S2_build_AS_point.py` line 90 (`Gamma_P contains 1/2^k for k <= ...`) confuses the denominators appearing in the Hahn-series support of $y_5 \in K_1((s^{\mathbb{Q}}))$ with the value group $w(K_1(P)^\times)$. Even the discrete ramified curve $z^2 - z = s^{-1}$ over $K_1(s)$ has Hahn root $z = \sum_{k=1}^\infty s^{-1/2^k}$ with unbounded denominators $2^k$, yet $w(K_1(s, z)^\times) = \tfrac12\mathbb{Z} \cong \mathbb{Z}$ and defect $1$. $\blacksquare$

---

## 2. Structural Architecture & Explicit Construction of Genuine Generic AS-Defect 4-Folds

Let $E_0$ be any large field of characteristic $p \ge 2$, $(K_2, w)/(E_0, \mathrm{triv})$ Henselian with $K_2 w = E_0$ ($\mathrm{res}|_{E_0} = \mathrm{id}$), $W/E_0$ a smooth geometrically integral 4-fold, $P \in W(K_2)$ generic ($\operatorname{trdeg}_{E_0} F = 4$, $F := E_0(P)$), $\nu := w|_F$, $\Gamma_P := \nu(F^\times)$.

### Theorem 2.1 (No Pure Algebraic Defect Over an Abhyankar Base) `[Proved here, given Cited]` **(U-large)**
Let $M \subset F$ be any subfield over $E_0$ with $[F : M] < \infty$. Then $\operatorname{trdeg}_{E_0} M = 4$ and $\operatorname{rr}(\Gamma_M) = \operatorname{rr}(\Gamma_P)$.
1. If $\operatorname{rr}(\Gamma_M) = 4$, then $(M, \nu|_M)$ is Abhyankar over the trivially valued defectless field $E_0$, hence $(M, \nu|_M)$ is **defectless** (`[Cited]`: Knaf–Kuhlmann 2005, Thm. 3.1 / Kuhlmann 2010, Generalized Stability — statement read via `G_defect_graphing.md` §1 and `P_toric_and_T2exists.md` §C.1; paper not opened here). Thus $d(F/M) = 1$.
2. Consequently, **every** genuine Artin–Schreier defect extension $F = M(\vartheta)$ ($[F : M] = p$, $e = f = 1$, $d = p$) of a 4-fold sits atop a **4-dimensional non-Abhyankar base** $M$ ($\operatorname{rr}(\Gamma_M) \le 3$).
3. In particular, over an **Abhyankar 3-fold** $M_3 = E_0(x_1, x_2, x_3)$ ($\operatorname{rr}(\Gamma_{M_3}) = 3$, defectless), any 4-fold $F$ with algebraic AS defect $[F : M_4] = p$ MUST first adjoin a **non-Abhyankar** 4th transcendental generator $y_4$ (so $M_4 = M_3(y_4)$ has $\Gamma_{M_4}/\Gamma_{M_3}$ torsion: either infinitely $p$-ramified or immediate transcendental over $M_3$) before taking $F = M_4(\vartheta)$. $\blacksquare$

### Proposition 2.2 (Explicit Provable Generic Independent and Dependent AS-Defect 4-Folds, All $p \ge 2$) `[Proved here, given Cited Kedlaya 2006]` **(U-large)**
Fix any prime $p \ge 2$ and any base field $E_0$ of characteristic $p$. Work inside the Hahn field $K_2 = E_0((s^{\Gamma}))$ with $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt{2} \oplus \mathbb{Z}\sqrt{3}$ (giving $\operatorname{rr} = 3$, over the Abhyankar 3-fold $M_3 = E_0(x_1, x_3, x_4)$ where $x_1 = s$, $x_3 = s^{\sqrt{2}}$, $x_4 = s^{\sqrt{3}}$). Let
$$y \;:=\; \sum_{k=1}^\infty s^{1 - 1/p^{k!}} \;\in\; \mathbb{F}_p((s^{\mathbb{Q}})) \;\subset\; K_2.$$
By `[Cited]` Kedlaya (2006, *Finite automata and algebraic extensions of function fields*, J. Algebra 298; not opened here), every algebraic series $\alpha \in E_0(s)^{\mathrm{alg}} \subset \overline{E_0}((s^{\mathbb{Q}}))$ has $p$-automatic support on $[0, 1)$, whereas $\{1 - 1/p^{k!}\}$ is not $p$-automatic; hence $w(y - \alpha) < 1$ for every $\alpha \in E_0(s)^{\mathrm{alg}}$ (so $y$ is a transcendental-type Kaplansky pseudo-limit of breadth $1$ over $E_0(s)^{\mathrm{alg}}$).

1. **Construction A (Genuine Independent AS Defect, $\operatorname{trdeg} = 4$, $\operatorname{rr} = 3$):**
   Set $x_2 := y$ and $M_4 := E_0(x_1, x_2, x_3, x_4) = M_3(y)$. Then $\Gamma_{M_4} = \Gamma$ contains $\mathbb{Z}[1/p]$ (via $f_1 = y^p - x_1^{p-1} y - x_1^{p-1}$ giving $w(f_1) = p - 1/p^2$, and inductively $f_k$ giving $1/p^{k! - \dots} \to 0$). Let $\vartheta := \sum_{k=1}^\infty s^{-1/p^k}$ solve $\vartheta^p - \vartheta = 1/x_1$.
   - *Proof that $d(M_4(\vartheta)/M_4) = p$:* Since $\mathbb{Z}[1/p] \subset \Gamma_{M_4}$ is $p$-divisible and $M_4(\vartheta) \subset K_2$ has residue field $E_0$, we have $e = f = 1$. Suppose for contradiction $\vartheta \in M_4^h$. Since $\operatorname{rank} = 1$, $M_4$ is dense in $M_4^h$, so there exists $c = A/B \in M_4$ with $w(\vartheta - c) > 0$. Taking the unique $(i_0, j_0)$-homogeneous piece of $B$ in $(x_3, x_4)$ minimizing valuation (unique by $\mathbb{Q}$-independence of $1, \sqrt{2}, \sqrt{3}$) yields $c_0 = P(x_2)/Q(x_2) \in E_0(x_1, x_2)$ with $w(\vartheta - c_0) > 0$. Applying Kaplansky's Lemma 4 over $L := E_0(x_1)^{\mathrm{alg}}$ to $R(Y) := P(Y) - \vartheta Q(Y)$ and $Q(Y)$ yields $w(\vartheta - P(a_k)/Q(a_k)) > 0$ for a finite prefix $a_k = \sum_{j=1}^k s^{1 - 1/p^{j!}} \in E_0(s^{1/p^{k!}})$. Then Hensel's Lemma places $\vartheta$ in $E_0((s^{1/p^{k!}}))$, impossible because $s^{-1} = u^{-p^{k!}} \equiv u^{-1} \pmod{\wp(E_0((u)))}$ ($u = s^{1/p^{k!}}$) has pole order $1$ prime to $p$. Hence $\vartheta \notin M_4^h$ and $d(M_4(\vartheta)/M_4) = p$.

2. **Construction B (Genuine Dependent AS Defect with $\operatorname{dist}(\vartheta, M_4^h) \le -1 < 0$, All $p \ge 2$):**
   Set $x_2 := y^p = \sum_{k=1}^\infty s^{p - 1/p^{k! - 1}}$, $M_4 := E_0(x_1, x_2, x_3, x_4)$, and $\eta := y / x_1^2 = \sum_{k=1}^\infty s^{-1 - 1/p^{k!}}$, so $\eta^p = x_2 / x_1^{2p} \in M_4$. Let $\vartheta \in K_2$ solve
   $$\vartheta^p - \vartheta \;=\; \frac{x_2}{x_1^{2p}} \;=\; \eta^p.$$
   - *Value group:* $x_2 - x_1^{p-1} = s^{p - 1/p} + s^{p - 1/p^5} + \dots$ gives $1/p \in \Gamma_{M_4}$; $(x_2 - x_1^{p-1})^p - x_1^{p^2 - 1} = s^{p^2 - 1/p^4} + \dots$ gives $1/p^4$; iterating yields $\mathbb{Z}[1/p] \subseteq \Gamma_{M_4}$ (verified for $p = 2, 3$ in `test_as_defect_core.py` Test 2). Thus $e = f = 1$.
   - *Distance bound $\operatorname{dist}(y, M_4^h) \le 1^-$:* By the same $(x_3, x_4)$-grading projection, it suffices to bound $w(y - P(x_1, y^p)/Q(x_1, y^p))$ for $P, Q \in E_0[x_1, X]$, $Q \neq 0$. The polynomial $f(Y) := Q(x_1, Y^p) Y - P(x_1, Y^p) \in E_0(x_1)[Y]$ is **nonzero** (the two summands have $Y$-degrees $\equiv 1$ vs $\equiv 0 \pmod p$). By Kaplansky's Lemma 4 over $E_0(x_1)^{\mathrm{alg}}$, for large $k$ we have $w(f(y)) = w(f(a_k))$ and $w(Q(x_1, y^p)) = w(Q(x_1, a_k^p))$, hence $w(y - P(x_1, y^p)/Q(x_1, y^p)) = w(a_k - \beta_k)$ where $\beta_k := P(x_1, a_k^p)/Q(x_1, a_k^p) \in E_0(s^{1/p^{k! - 1}})$. Because $a_k$'s last term $s^{1 - 1/p^{k!}}$ does not lie in $\tfrac{1}{p^{k! - 1}}\mathbb{Z} = w(E_0(s^{1/p^{k! - 1}})^\times)$, $\beta_k$ cannot cancel it, forcing $w(a_k - \beta_k) \le 1 - 1/p^{k!} < 1$. By rank-1 density of $M_4$ in $M_4^h$, $\operatorname{dist}(y, M_4^h) \le 1^-$, so $\operatorname{dist}(\eta, M_4^h) = \operatorname{dist}(y, M_4^h) - 2 \le -1^- < 0$.
   - *Dependent AS defect:* $(\vartheta - \eta)^p - (\vartheta - \eta) = \eta$, and $w(\eta) = -1 - 1/p$, so
     $$w(\vartheta - \eta) \;=\; \frac{w(\eta)}{p} \;=\; -\frac{p + 1}{p^2} \;>\; -1 \;\ge\; \operatorname{dist}(\eta, M_4^h) \qquad (\forall p \ge 2:\; -\tfrac34 > -1 \text{ at } p=2,\; -\tfrac49 > -1 \text{ at } p=3).$$
     Therefore, for every $c \in M_4^h$, $w(\vartheta - c) = w((\vartheta - \eta) + (\eta - c)) = w(\eta - c)$, proving $\operatorname{dist}(\vartheta, M_4^h) = \operatorname{dist}(\eta, M_4^h) \le -1 < 0$. By Kuhlmann's classification (`[Cited]`: Kuhlmann 2010, Prop. 4.2, statement read in `G_defect_graphing.md` §4.2), $M_4(\vartheta)/M_4$ is a **dependent** AS-defect extension of degree $p$ with ramification jump $\inf \Sigma_{F/M_4} = -\operatorname{dist}(\vartheta, M_4^h) \ge 1$. $\blacksquare$

---

## 3. Behavior of Kuhlmann's Defect Invariants Under $\mathcal{O}_\exists$ and Exit 1

By `P_toric_and_T2exists.md` Lemma B.1 and `G_defect_graphing.md` Prop. 1.2, every operation in $\mathcal{O}_\exists$ (Ops 1–6, `(3')`, `(G)`, `(S)`) preserves the valued field $(F, \nu) = (E_0(P), w|_{E_0(P)})$. Hence for any **fixed** subfield $M \subset F$ with $[F : M] = p$ an AS-defect extension:
- The defect $d(F/M) = p$, Kuhlmann distance $\operatorname{dist}(\vartheta, M^h)$, dependent/independent type, and ramification jump $\inf \Sigma_{F/M} = -\operatorname{dist}(\vartheta, M^h)$ are **strict invariants** of any $\mathcal{O}_\exists$-run.
- What CAN change under $\mathcal{O}_\exists$ are: (i) the coordinate value group $\Gamma_y(S)$ (monotone without Op 4, `G` Lemma 2.2), (ii) the MacLane–Vaquié key-polynomial truncation $\mu_i = V_{\rm mon}$ (`G` §3.1), (iii) the choice of transcendence basis / projection $M \mapsto M' \subset F$, and (iv) the model Jacobian $w_{\min J_k}(S)$.

### Proposition 3.1 (Exit 1 $\iff$ Local Uniformization of $\nu$, and Defect Erasure via Projection Switching) `[Proved here]` **(U-large)**
For a Valid state $\mathcal{S}_0$ with generic $P \in W(K_2)$ ($F = E_0(P)$, $\nu = w|_F$):
1. **Exit 1 $\iff$ LU:** Some finite $\mathcal{O}_\exists$-chain from $\mathcal{S}_0$ reaches **Exit 1** if and only if $\nu$ admits **local uniformization over $E_0$** (there exists a regular $E_0$-model $V$ of $F$ dominating $E_0[y_1, \dots, y_N]$ at the $E_0$-rational centre $x$ of $\nu$).
   *Proof:* ($\Rightarrow$) Exit 1 yields a $k' \times k'$ unit minor at $\bar P' \in \widetilde W'(E_0)$, making $\mathcal{O}_{\widetilde W', \bar P'}$ regular of dimension 4 and dominating $E_0[y]$. ($\Leftarrow$) Identical to `P_toric_and_T2exists.md` Theorem C.2 steps 2–4 (which used only regularity of $\mathcal{O}_{V, x}$, never the Abhyankar hypothesis).
2. **Projection switching erases algebraic defect:** Whenever Exit 1 is reached, let $u_1, u_2, u_3, u_4 \in \mathfrak{m}_w$ be the four non-pivot coordinates (after Op 1 so $\bar P' = 0$), and put $M' := E_0(u_1, u_2, u_3, u_4)$. Then $\mathcal{O}_{\widetilde W', \bar P'}$ is local étale over $R' := E_0[u_1, \dots, u_4]_{(u_1, \dots, u_4)}$ with matching residue field $E_0$. Since the valuation Henselisation $\mathcal{O}_{(M', \nu|_{M'})^h}$ is Henselian and dominates $R'$, every element of $\mathcal{O}_{\widetilde W', \bar P'}$ lifts uniquely into $(M', \nu|_{M'})^h$, giving
   $$F \;=\; \operatorname{Frac}(\mathcal{O}_{\widetilde W', \bar P'}) \;\subseteq\; (M', \nu|_{M'})^h \qquad\Longrightarrow\qquad d(F/M') \;=\; 1 \;\;(\text{in fact } [F^h : (M')^h] = 1).$$
3. **Converse gap:** Conversely, having a transcendence basis $M' = E_0(u_1, \dots, u_4)$ with $F \subseteq (M')^h$ eliminates the algebraic defect, **but does not alone yield Exit 1**: the étale equations for $y_i$ over $M'$ have coefficients in the valuation ring $\mathcal{O}_{\nu|_{M'}}$, and placing them inside a regular local ring still requires **local uniformization of the purely transcendental non-Abhyankar 4-fold $(M', \nu|_{M'})$** (open in dim 4). $\blacksquare$

### Theorem 3.2 (Hard Fiber-Jacobian Floor for Dependent AS Defect) `[Proved here]` **(U-large)**
Let $F = M(\vartheta)$ be an immediate Artin–Schreier defect extension of degree $p$ ($\vartheta^p - \vartheta = a \in M$, $\delta := \operatorname{dist}(\vartheta, M^h) \le 0^-$). Let
$$F_{\rm eq}(y_5) \;=\; y_5^p - u^{p-1} y_5 - v \;=\; 0 \qquad (u, v \in M,\; u \neq 0)$$
be **any** integral AS presentation of $F/M$ with $y_5 \in F$ satisfying $w(y_5) > 0$. Then for **all** $p \ge 2$ (including $p = 2$):
$$w\bigl(\partial_{y_5} F_{\rm eq}\bigr) \;=\; (p - 1)\, w(u) \;>\; -(p - 1)\, \operatorname{dist}(\vartheta, M^h) \;=\; (p - 1)\, |\delta|.$$

*Proof.* Set $\tilde\vartheta := y_5 / u \in F$. Dividing $F_{\rm eq}(y_5) = 0$ by $u^p$ gives $\tilde\vartheta^p - \tilde\vartheta = v / u^p \in M$. Since $F = M(\tilde\vartheta) = M(\vartheta)$ is the same cyclic Artin–Schreier extension of degree $p$, Artin–Schreier theory gives $\tilde\vartheta = c_0 \vartheta + A$ for some $c_0 \in \mathbb{F}_p^\times$ and $A \in M$. Because $w(y_5) = w(u) + w(\tilde\vartheta) > 0$, we have
$$w(u) \;>\; -w(\tilde\vartheta) \;=\; -w(\vartheta + c_0^{-1} A) \;\ge\; -\operatorname{dist}(\vartheta, M^h).$$
Since $\partial_{y_5} F_{\rm eq} = -u^{p-1}$ (for all $p \ge 2$; at $p = 2$, $\partial_{y_5}(y_5^2 + u y_5 + v) = u$), multiplying by $p - 1 \ge 1$ gives $w(\partial_{y_5} F_{\rm eq}) = (p - 1) w(u) > -(p - 1)\operatorname{dist}(\vartheta, M^h)$. $\blacksquare$

**Sharp contrast between dependent and independent AS defect:**

| AS-defect type | $\operatorname{dist}(\vartheta, M^h)$ | Ramification jump $\inf \Sigma_{F/M}$ | Field-level floor on $w(\partial_{y_5} F_{\rm eq})$ | Consequence for $\mathcal{O}_\exists$ |
|---|---|---|---|---|
| **Dependent** (e.g. Prop. 2.2(2)) | $\delta < 0$ (not idempotent) | $-\delta > 0$ | **Hard floor:** $> (p-1)|\delta| > 0$ | Fiber partial $\partial_{y_5} F_{\rm eq}$ can **never** hit Exit 1, nor drop below $(p-1)|\delta|$ for Exit 2, over the same base $M$. **Projection switching** (or high base breadth, Thm. 4.1) is mandatory. |
| **Independent** (e.g. Prop. 2.2(1)) | $0^-$ (idempotent: $\delta = p\delta$) | $0^+$ | **$0^+$** (no field-level floor) | Setting $z = u(\vartheta - A)$ with $w(u) = \varepsilon \ll 1$, $w(\vartheta - A) > -\varepsilon$ yields $z^p - u^{p-1} z = u^p h_A \in \mathfrak{m}_w$ with $w(\partial_z) = (p-1)\varepsilon \to 0^+$. **Catch:** realizing $u, u^p h_A \in M$ via `(G)` + pair moves inserts denominator factors $q_u, q_h$ into the $k \times k$ minor (so shrinking the **model** $w_{\min J_k}$ still requires resolving the poles of $u, u^p h_A$ on $M$!). |

---

## 4. Exit 2 & Hensel-Ball Perturbation vs Exit 1: Unconditional Closure of a Broad Subclass

Exit 1 (LU of the given defect place $\nu$) is open in dim 4. **Exit 2** (slicing to a smooth 3-fold and invoking Cossart–Piltant / Bridge B(ii)) and **`BQ-Abh-Perturb`** (perturbing to a nearby Abhyankar 4-fold point) are **strictly weaker**, because they **abandon the defect place $\nu$** inside a Hensel ball!

We now prove a clean theorem that **strictly extends `BQ-Abh-Perturb` in dimension 4** and **eliminates the denominator penalty** that naive `(G)` + `Lemma S1` incurs on rational approximations $q/h$.

### Theorem 4.1 (Single-Coordinate Algebraic-Approximation Slicing in Dimension 4) `[Proved here]` **(U-large)**
Let $E_0$ be **any** large field of characteristic $p \ge 2$ (no completeness, no $p$-basis needed). Let $(K_2, w)/(E_0, \mathrm{triv})$ be Henselian with $K_2 w = E_0$ ($\mathrm{res}|_{E_0} = \mathrm{id}$). Let $W/E_0$ be a smooth geometrically integral 4-fold, birational to an irreducible hypersurface $V = \{F(y_1, y_2, y_3, y_4, y_5) = 0\} \subset \mathbb{A}^5_{E_0}$ via $V_0 = V \setminus \{D = 0\} \cong W_0 \subseteq W$ ($D \in E_0[y_1, \dots, y_5]$). Let $P = (b_1, b_2, b_3, b_4, b_5) \in V_0(K_2) \cap \mathcal{O}_w^5$ be a smooth point, and relabel so that $y_5$ attains $\mu := w_{\min J}(P) = w(\partial_{y_5} F(P)) < \infty$.

For each base coordinate $j \in \{1, 2, 3, 4\}$, define its **base-3 algebraic distance inside $K_2$**:
$$\delta_j^{\rm alg}(P) \;:=\; \operatorname{dist}\Bigl(b_j,\; E_0\bigl(b_{\{1,2,3,4\}\setminus\{j\}}\bigr)^{\mathrm{alg}} \cap K_2\Bigr).$$
1. **(S1+ sharp threshold):** If **at least one** $j \in \{1, 2, 3, 4\}$ satisfies
   $$\delta_j^{\rm alg}(P) \;>\; \max\bigl(\mu,\; w(D(P))\bigr),$$
   then **$W(E_0) \neq \emptyset$ unconditionally**.
2. **(Non-minimizer variant):** More generally, for ANY $k_* \in \{1, \dots, 5\}$ with $\mu_{k_*} := w(\partial_{y_{k_*}} F(P)) < \infty$ and ANY $j \neq k_*$, if $\delta_j^{\rm alg}(P) > \max(2\mu_{k_*},\; w(D(P)) + \mu_{k_*})$, then **$W(E_0) \neq \emptyset$ unconditionally**.

*Proof.* For (1), pick $j \in \{1, 2, 3, 4\}$ (say $j = 4$) and $\xi \in E_0(b_1, b_2, b_3)^{\mathrm{alg}} \cap K_2$ with $\gamma := w(b_4 - \xi) > \max(\mu, w(D(P)))$. Since $b_4 \in \mathcal{O}_w$ and $\gamma > 0$, we have $\xi \in \mathcal{O}_w$. Set $P_1 := (b_1, b_2, b_3, \xi, b_5) \in \mathcal{O}_w^5$. Expanding $F(P_1)$ via Hasse–Schmidt derivatives in $y_4$ around $P$ (valid for all $p \ge 2$ without dividing by $p$):
$$F(P_1) \;=\; \sum_{r \ge 1} \bigl(H_r^{(y_4)} F\bigr)(P)\, (\xi - b_4)^r.$$
Since $F \in E_0[\mathbf{y}] \subset \mathcal{O}_w[\mathbf{y}]$ and $P \in \mathcal{O}_w^5$, every $(H_r^{(y_4)} F)(P) \in \mathcal{O}_w$. For $r = 1$, $w(\partial_{y_4} F(P) \cdot (\xi - b_4)) \ge \mu + \gamma > 2\mu$ (because $\mu = w_{\min J}(P) \le w(\partial_{y_4} F(P))$). For $r \ge 2$, $w((H_r^{(y_4)} F)(P)(\xi - b_4)^r) \ge 2\gamma > 2\mu$. Hence $w(F(P_1)) > 2\mu$. Similarly, $w(\partial_{y_5} F(P_1) - \partial_{y_5} F(P)) \ge \gamma > \mu$, so $w(\partial_{y_5} F(P_1)) = \mu$.

By 1-variable Hensel's Lemma in $(K_2, w)$ (exact same step as `CF_SPINE` Part II Theorem S1+), there exists a unique $b_5' \in \mathcal{O}_w$ with $F(b_1, b_2, b_3, \xi, b_5') = 0$, $w(\partial_{y_5} F(P')) = \mu < \infty$, and
$$w(b_5' - b_5) \;=\; w(F(P_1)) - \mu \;\ge\; \min(\mu + \gamma,\; 2\gamma) - \mu \;=\; \gamma \;>\; w(D(P)),$$
where $P' := (b_1, b_2, b_3, \xi, b_5') \in V(\mathcal{O}_w)$. Because $D \in \mathcal{O}_w[\mathbf{y}]$ and every coordinate of $P' - P$ has value $\ge \gamma > w(D(P))$, we get $w(D(P') - D(P)) \ge \gamma > w(D(P))$, hence $D(P') \neq 0$ and $P' \in V_0(K_2) \cong W_0(K_2)$.

Finally, $\xi \in E_0(b_1, b_2, b_3)^{\mathrm{alg}}$ and $b_5'$ is algebraic over $E_0(b_1, b_2, b_3, \xi)$ (since $\partial_{y_5} F(P') \neq 0$), so
$$\operatorname{trdeg}_{E_0} E_0(P') \;=\; \operatorname{trdeg}_{E_0} E_0(b_1, b_2, b_3) \;\le\; 3.$$
Applying Bridge B(ii) (`CF_SPINE` Part II §1: Cossart–Piltant resolution of singularities in $\dim \le 3$ over the arbitrary field $E_0$, plus largeness of $E_0$) to the constructible set $W_0$ and point $P' \in W_0(K_2)$ yields $W_0(E_0) \neq \emptyset$, hence $W(E_0) \neq \emptyset$. Part (2) is identical with standard 1-variable Hensel ($w(F(P_1)) \ge \gamma > 2\mu_{k_*}$ and $w(b_{k_*}' - b_{k_*}) \ge \gamma - \mu_{k_*} > w(D(P))$). $\blacksquare$

### Corollary 4.2 (Concrete Subclasses Closed Unconditionally by Theorem 4.1) `[Proved here]` **(U-large)**
In dimension 4, over **every** large field $E_0$ (uniform for `BQ-w` over all $E = K_2 w$), $W(E_0) \neq \emptyset$ holds unconditionally — **with ZERO bound on $w_{\min J}(P)$, ZERO denominator penalty, and ARBITRARY independent or dependent AS defect in $y_5$** — in each of the following cases:
1. **Abhyankar 3-fold + completion/Poonen 4th coordinate + arbitrary AS defect:** $M_3 = E_0(b_1, b_2, b_3)$ is any 3-fold (Abhyankar OR non-Abhyankar!), $b_4 \in \widehat{M_3^{\mathrm{alg}}} \cap K_2$ (so $\delta_4^{\rm alg}(P) = \infty$; includes all formal power series in $E_0[[b_1]]$, all Poonen/Kedlaya algebraic Hahn series, and all Cauchy limits over $M_3^{\mathrm{alg}}$), and $b_5$ is an arbitrary AS-defect root of $F(b_1, \dots, b_5) = 0$ with $\partial_{y_5} F(P) \neq 0$.
2. **Mixed Kaplansky + 1 high-breadth coordinate (strictly beyond `BQ-Abh-Perturb`):** Even when $b_2, b_3$ are low-breadth Kaplansky series ($\delta = 1 \ll \mu$, blocking `BQ-Abh-Perturb`) and $b_5$ has AS defect, a single high-breadth coordinate $b_4$ ($\delta_4^{\rm alg}(P) > \max(\mu, w(D(P)))$) closes the 4-fold (verified in `test_as_defect_core.py` Test 5).
3. **Why direct Hensel beats `(G)` + `Lemma S1`:** If $\xi = q/h \in E_0(b_1, b_2, b_3)$ is a rational approximation with $w(h(P))$ huge, graphing $f = h y_4 - q$ inside `Lemma S1` requires $w(b_4 - q/h) > w(h(P)) + 2\mu$ (paying a denominator penalty $w(h(P))$). Theorem 4.1 substitutes $\xi = q/h \in \mathcal{O}_w$ directly into $y_4$ and invokes Bridge B(ii), paying **zero** penalty for $w(h(P))$.
4. **Sharpening for weakly coupled coordinates:** Even if $w(b_4) \le \mu$, whenever $w(F(b_1, b_2, b_3, \xi, b_5)) > 2\mu_5$ and $w(\partial_{y_5} F(b_1, b_2, b_3, \xi, b_5)) = \mu_5$ (e.g. $F = y_5^p - g(y_1, y_2, y_3)^{p-1} y_5 - H_0(y_1, y_2, y_3) - y_4 H_1$ with $w(b_4 H_1(P)) > 2(p-1) w(g(P))$), the exact same 1-variable Hensel lift yields $W(E_0) \neq \emptyset$. $\blacksquare$

### Proposition 4.3 (Refutation of the $m = 2$ Kaplansky Gap-Law Exit Mechanism) `[Proved here]` `[Verified on examples]` **(U-large)**
In [`G_defect_graphing.md`](/Users/neoleo/Downloads/MVLean/MVLean/Research/CFLab/reference/G_defect_graphing.md) Lemma 4.4, under skeleton-centred `R_min + W_pt` point blowups ($c \neq x$), the breadth drops by $\delta' = \delta - v_c$ and the Jacobian drops by $J' \le J - (m - 1) v_c$. While $D := \delta - 2 J$ increases by $(2m - 3) v_c \ge v_c$ for $m \ge 2$:
- Look at the sharper `E2+` gap $D_1 := \delta - J$:
  $$D_1' \;=\; \delta' - J' \;\ge\; (\delta - v_c) - (J - (m - 1) v_c) \;=\; D_1 + (m - 2) v_c.$$
- **At $m = 2$ (every quadratic / $p = 2$ AS singularity with $c \neq x$):** $m - 2 = 0$, so $D_1$ has **zero guaranteed increase** ($D_1' = D_1$ whenever $J' = J - v_c$). Because legality of blowing up $x$ requires $\delta_n \ge w(x^{(n)}) > 0$, we must have $\sum_{i=1}^n v_{c_i} < \delta_0$. Hence if $J_0 \ge \delta_0$ and $m_i = 2$ throughout with $J_i = J_{i-1} - v_{c_i}$, then for **every** $n$:
  $$\delta_n - J_n \;=\; \delta_0 - J_0 \;\le\; 0 \qquad \Longrightarrow \qquad D_n \;=\; \delta_n - 2 J_n \;=\; (\delta_0 - J_0) - J_n \;<\; 0.$$
  Thus, **even without a Zeno cascade**, skeleton-centred $m = 2$ blowups with $J' = J - v_c$ can **never** cross $D_n > 0$ (nor $D_{1,n} > 0$) before Exit 1 ($J_n = 0$) is reached! Only $m \ge 3$ (e.g. $p \ge 3$ multiplicity-$p$ singularities) or $x$-centred blowups ($c = x$, leaving $\delta' = \delta$) strictly raise $D_1 = \delta - J$. (Verified in `test_as_defect_core.py` Test 4.) $\blacksquare$

---

## 5. Adversarial Experiments at $p = 2$ and $p = 3$: Two Structural Discoveries

### 5.1 Tame $(p, b)$-Cusp Bypass of AS Defect `[Proved here]` `[Verified on examples]` **(U-large)**
In `test_as_defect_core.py` and auxiliary runs, we tested three nonlinear AS-defect hypersurfaces with **no linear variable** and initial $w_{\min J} \gg 1$ (Kaplansky breadth):
- `ADV2` ($p = 2$): $y_5^2 + y_1^3 y_5 + y_1^5 + y_1^2(y_2^3 + y_3^3 + y_4^3) = 0$ ($w_{\min J} = 3$).
- `DEP2` ($p = 2$, provable dependent AS defect with hard fiber floor $> 1$): $y_5^2 + y_1^4 y_5 + y_1^2 y_2^3 + y_1^3(y_3^3 + y_4^3) = 0$ ($w_{\min J} = 4$).
- `ADV3` ($p = 3$): $y_5^3 - y_1^4 y_5 - y_1^5 - y_1^2(y_2^4 + y_3^4 + y_4^4) = 0$ ($w_{\min J} = 11/3$).

**Finding:** All three exited `SMOOTH` (Exit 1!) in 5–7 blowups — **not** by resolving the AS defect along $y_5$, but because the leading term of $H$ was a **tame $(p, b)$-cusp** ($y_2^3$ at $p = 2$, $y_2^4$ at $p = 3$, with $\gcd(p, b) = 1$)! Resolving $y_5^p + y_2^b$ via toric blowups produces a linear term $y_2'^{pb} y_5''$ with **unit** derivative $1 + \dots$ (projection switching from $y_5$ to $y_2$, which is **tame** because $\gcd(p, b) = 1$!).
- **Characteristic-$2$ structural observation (`[Proved here]`, **(U-pbasis)**):** In $F = y_5^p - g^{p-1} y_5 - H$, after Op 5 (Pass 1) peels the $(\alpha = 0, s = 0)$ Cartier block $C_{0,0}^p$, the Slot Lemma (`CF_SPINE` Part IV Lemma 5.1) forces the leading term of $H(P)$ to come from some $\alpha \neq 0$ coset (or cross-coset cancellation $\Delta_{\rm canc}(H) > 0$). At $p = 2$, any single non-square monomial $y^\beta$ has $\beta_j = 2 q_j + 1$ for some $j$, so extracting the square part turns $y^\beta$ into a **square-free** (hence **linear in $y_j$**) monomial! Therefore, a genuinely wild $p = 2$ AS singularity that resists immediate cusp/linearization bypass MUST exhibit **multi-term / cross-coset cancellation** ($\Delta_{\rm canc}(H) > 0$) or **Zeno-scale centre decay**, whereas at $p = 3$ a single monomial $y_1^2 y_2^2 y_3^2$ already has all exponents $\equiv 2 \pmod 3$ (no linear variable!).

### 5.2 Concrete $p = 3$ Adversarial Witness Where `LAB_T2_S2`'s GM Rule Freezes $w_{\min J} = 1$ `[Verified on examples]`
Consider in char $p = 3$ the hypersurface (degree $\ge 2$ in every variable, no linear terms, all base exponents $\equiv 2 \pmod 3$):
$$F_{\rm w3} \;=\; y_5^3 - y_1^2 y_2^2 y_5 - \bigl(y_1^2 y_2^2 y_3^2 + y_1^2 y_3^2 y_4^2 + y_2^2 y_3^2 y_4^2\bigr) \;=\; 0,$$
at the point $y_1 = s$, $y_2 = s^{2/3} + s^{8/9} + s^{26/27}$, $y_3 = s^{5/9} + s^{23/27}$, $y_4 = s^{7/9} + s^{25/27}$, $y_5 = y_1 y_2 \sum_{k=1}^6 h^{1/3^k}$ ($w(h) = -1 < 0$, initial $w_{\min J} = 29/9$).
- **Under `LAB_T2_S2`'s GM pair-move rule:** (`test_as_defect_core.py` Test 3)
  - Steps 0–6 reduce $w_{\min J}$ from $29/9$ to $1$ (`[29/9, 10/3, 25/9, 20/9, 20/9, 20/9, 11/9, 1]`).
  - From step 7 onward, the equation has lowest-value monomials $y_2^4 y_3^2 (y_5^3 + y_4 + \dots)$ together with the uncoupled term **$2 y_1^2$** at valuation $2$ (giving $\partial_{y_1} F = y_1$ of valuation $1$).
  - Because $2 y_1^2$ has degree $0$ in $y_4, y_5$, **no pair move between $y_4$ and $y_5$ can factor out $y_4$ or $y_5$**, so $w_{\min J}$ **freezes identically at $1$** across steps 7–12 while GM picks the smallest-$|d|_1$ relation (`[0,0,0,-1,3]`, then `[0,0,0,-3,1]`) and cycles $(y_4, y_5)$ at centre value $v_c = 4/81$ until $y_5$ loses precision at step 13!
- **Under `R_min` (floor/point blowups):** Exits `SMOOTH@2` in 2 blowups (resolving the tame $(3, 2)$-cusp in $y_3$!).
- **Lesson:** Pure smallest-$|d|_1$ GM pair moves (`LAB_T2_S2_AS_defect.py`) can get trapped in a 2-variable sub-plane cancellation at frozen $w_{\min J} > 0$, even on a hypersurface that `R_min` uniformizes in 2 steps! Conversely, `R_min` can Zeno-stall on dense/irrational values (`P_toric_and_T2exists.md`) where GM exits. This confirms why $\mathrm{T2}^\exists$ needs **both** global blowups and toric/graphing moves — and why a scale-free invariant cannot be just $w_{\min J}$ under GM alone.

---

## 6. Distilled Residual Core & Sharpest Next Move

Combining `P_toric_and_T2exists.md` (Theorem C.2: Abhyankar), `BQ_W_HIGH_DIM_ANALYSIS.md` (`BQ-Abh-Perturb` and `BQ-Abh-Coarsening`), and **Theorem 4.1** above, **every** remaining open generic 4-fold point over a large field $E_0$ lies in the **Simultaneous Low-Breadth Wild Core**:
1. $\operatorname{trdeg}_{E_0} F = 4$, $\nu$ rank 1, $\Gamma_P$ dense in $\mathbb{R}$ with $\operatorname{rr}(\Gamma_P) \in \{1, 2, 3\}$ (no Abhyankar coarsening);
2. **All four** base coordinates simultaneously satisfy $\delta_j^{\rm alg}(P) \le \max(w_{\min J}(P), w(D(P)))$ (in $\operatorname{rr} = 1$, three mutually low-breadth Kaplansky series; in $\operatorname{rr} = 3$, an Abhyankar 3-fold $M_3$ plus a low-breadth 4th coordinate $b_4$ with $\delta_4^{\rm alg}(P) \le \max(w_{\min J}(P), w(D(P)))$);
3. Singularity with $w_{\min J}(P) \ge \max_j \delta_j^{\rm alg}(P)$ that avoids tame $(p, b)$-cusp projection switching (for dependent AS defect, additionally subject to Theorem 3.2's hard fiber floor $w(\partial_{y_5} F_{\rm eq}) > (p-1)|\delta|$).

### Exact Sharpest Next Move
Do **NOT** pursue Exit 1 (which by Proposition 3.1 is literally equivalent to full dimension-4 characteristic-$p$ Local Uniformization, open for 70+ years) and do **NOT** rely on $m = 2$ skeleton-centred point blowups to raise $D_1 = \delta - w_{\min J}$ (refuted by Proposition 4.3). Instead, attack the **two sharpest concrete levers** that exploit Exit 2 / Bridge B(ii):
1. **Test whether $w_{\min J}(P)$ can be shrunk below $\max_j \delta_j^{\rm alg}(P)$ by projection switching / non-skeleton centres (without reaching $w_{\min J} = 0$!):**
   - Unlike Exit 1 (which requires $w_{\min J} \to 0$), Theorem 4.1 ONLY requires reaching **ONE** valid model (with controlled birational locus $D$) where $w_{\min J}(P) < \max_{j \neq k_*} \delta_j^{\rm alg}(P)$ — a **strictly positive target threshold**!
   - Specifically, test on a **rank-1, $\operatorname{rr} = 3$** witness (Abhyankar 3-fold $M_3 = E_0(x_1, x_2, x_3)$ + low-breadth Kaplansky $y_4$ of breadth $1$ + wild AS-defect $y_5$ of initial $w_{\min J} \gg 1$, both independent and dependent): can Knaf–Kuhlmann (2005) monomialization on the **Abhyankar 3-fold base $M_3$ alone** shrink $w_{\min J}(P)$ below the positive threshold $\delta_4^{\rm alg}(P) = 1$ (remembering to track the exceptional divisor bound $w(D(P))$ carefully!)?
2. **Audit the $\operatorname{rr} = 3$ vs $\operatorname{rr} = 1$ reduction (`San Saturnino` / `Temkin` / `Knaf–Kuhlmann 2026`):**
   - Check whether San Saturnino (arXiv:1412.7697, Thm. 6.5) genuinely closes the **defectless** ($\lambda(\nu) = 0$) rank-1 core over imperfect $E_0 = \mathbb{F}_p((t))$ with $E_0$-rational centre (`[Open]` in `G_defect_graphing.md` §5), which would rigorously isolate the remaining problem to **genuine defect ($\lambda(\nu) \ge 1$) with simultaneous low base breadth**.

---

## 7. Complete Verification Ledger

| # | Claim | Label | Base-Field Uniformity | Location / Script |
|---|---|---|---|---|
| 1 | S2's `SMOOTH@6` exit is caused by linearity of $F_0$ in $y_1$ and depends only on $\varepsilon = w(y_5/y_2 - 1) \in (0, \tfrac14)$ (blind to AS tail) | `[Proved here]` `[Verified on examples]` | **(U-large)** | Prop. 1.1; `test_as_defect_core.py` Test 1 |
| 2 | S2's `as_short`/`as_long` points have $\operatorname{trdeg} = 1$, discrete $\Gamma_P \cong \mathbb{Z}$, and defect $d = 1$ ($e = 2$) | `[Proved here]` `[Verified on examples]` | **(U-large)** | Prop. 1.2; Test 1 |
| 3 | S2's claim "`Gamma_P` contains $1/2^k$" (from Hahn-series support denominators) | `[False]` | — | Prop. 1.2(4) |
| 4 | No algebraic defect over an Abhyankar base; every AS-defect 4-fold sits over a non-Abhyankar 4-fold base $M$ ($\operatorname{rr}\Gamma_M \le 3$) | `[Proved here, given Cited]` (KK05 Thm. 3.1) | **(U-large)** | Thm. 2.1 |
| 5 | Explicit generic $\operatorname{trdeg}=4, \operatorname{rr}=3$ independent AND dependent ($\operatorname{dist} \le -1$) AS-defect 4-folds for all $p \ge 2$ | `[Proved here, given Cited]` (Kedlaya 2006) `[Verified on examples]` ($p=2,3$) | **(U-large)** | Prop. 2.2; Test 2 |
| 6 | Exit 1 via $\mathcal{O}_\exists$ at generic $P$ $\iff$ Local Uniformization of $\nu$ over $E_0$; implies $F \subseteq (M')^h$ (algebraic defect erased) | `[Proved here]` | **(U-large)** | Prop. 3.1 |
| 7 | Hard Fiber-Jacobian Floor: every integral AS model $y_5^p - u^{p-1} y_5 - v = 0$ ($y_5 \in \mathfrak{m}_w$) satisfies $w(\partial_{y_5}) = (p-1)w(u) > -(p-1)\operatorname{dist}(\vartheta, M^h)$ | `[Proved here]` | **(U-large)** | Thm. 3.2 |
| 8 | Dependent AS defect cannot lower $w(\partial_{y_5})$ below $(p-1)|\delta|$ over fixed base $M$; independent AS defect has field floor $0^+$ but model-Jacobian denominator penalty $w(q_u), w(q_h)$ | `[Proved here]` | **(U-large)** | §3 (after Thm. 3.2) |
| 9 | Single-Coordinate Algebraic-Approximation Slicing: $\exists j \in \{1..4\}$ with $\delta_j^{\rm alg}(P) > \max(\mu, w(D(P))) \implies W(E_0) \neq \emptyset$ (zero denominator penalty, arbitrary AS defect in $y_5$) | `[Proved here]` `[Verified on examples]` | **(U-large)** | Thm. 4.1, Cor. 4.2; Test 5 |
| 10 | At $m = 2$ (quadratic / $p = 2$ AS), skeleton-centred point blowups keep $D_1 = \delta - J$ frozen (when $J' = J - v_c$), so `G` Lemma 4.4's rising $D = \delta - 2J$ cannot reach $D > 0$ before Exit 1 | `[Proved here]` `[Verified on examples]` | **(U-large)** | Prop. 4.3; Test 4 |
| 11 | Leading monomial in $H$ with $\gcd(p, b) = 1$ gives tame $(p, b)$-cusp Exit 1 bypass even with dependent AS defect; at $p = 2$ every single non-square monomial linearizes after square extraction | `[Proved here]` `[Verified on examples]` | **(U-pbasis)** | §5.1 |
| 12 | `F_w3` ($p = 3$): `LAB_T2_S2`'s GM pair-move rule freezes $w_{\min J} = 1$ while cycling $(y_4, y_5)$ at $v_c = 4/81$, whereas `R_min` exits `SMOOTH@2` | `[Verified on examples]` | **(U-large)** | §5.2; Test 3 |
| 13 | $\mathrm{T2}^\exists$ on the Simultaneous Low-Breadth Wild Core ($\forall j, \delta_j^{\rm alg}(P) \le \max(\mu, w(D(P)))$, wild leading cone) | `[Open]` | — | §6 |
