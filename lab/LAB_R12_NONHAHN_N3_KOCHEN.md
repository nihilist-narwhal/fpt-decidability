# Round 12 YOLO Lab — Pillar 1 Track 5: 2D Coupled Non-Hahn Extensions, $n = 3$ Defect Cuts, & Zero-Krull $O(1)$ Kochen Collapses

**Worker:** `p1-varprec-repair` (Pillar 1 Track 5)  
**Date:** 2026-12-06  
**Harness:** [lab_r12_nonhahn_n3_kochen.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/lab_r12_nonhahn_n3_kochen.py) (`93/93` exact checks PASS, `/opt/homebrew/bin/python3 -u -W error` `EXIT=0`, `ZERO_FLOAT_AST: floats=0 float_calls=0 truedivs=0`, `UNUSED_DEFS = []`, `DEAD_LOCALS = {}`)  
**Upstream Foundations:** [MAXIMAL_A1_HULL_TILTING_AND_SURFACE_WALLS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase2_ukp3/MAXIMAL_A1_HULL_TILTING_AND_SURFACE_WALLS.md) (`Theorem K-Hull`, `Theorem KOCH-EQ`, `Theorem ALL-R-BAND-MIRROR`, `Theorem ITERATED-TOWER-MIRROR`, `Theorem 2D-TANGENT-WALL`), plus live Round-12 synergy with `@p1-ukp3-ukpn-scaling` (`#180`, `Theorem CHAN-TREE` & `W30-Bilin` Kochen collapses).

> **Epistemic Status Convention (Round 12 Lab):** Every claim below carries an explicit lab epistemic tag — `[Observed in lab]`, `[Falsified in lab]`, `[Conjecture]`, or `[Open]`. Resolution citations respect `#151`: Cossart–Jannsen–Saito (2009) embedded resolution is invoked **only** for $\dim \le 2$, and Cossart–Piltant (2008/2009/2019) **only** for non-embedded resolution in $\dim \le 3$.

---

## Executive Verdict

Can a **2-variable coupled non-Hahn immediate extension** (escaping Round 11's 1-variable `ALL-R-BAND-MIRROR` and `ITERATED-TOWER-MIRROR` collapses, and escaping `#133`'s `NESTED-A1-EMPTY` ramification trap) break existential transfer $K^* \preceq_\exists \widetilde{L}$ on a rigid $K^*$-empty **`W30-Fractal`** or **`2D-TANGENT-WALL`** surface?

**Five-Part Lab Answer:**
1. **YES — Genuine Level-2 2D Coupled Immediate Non-Hahn Extensions Exist (`Theorem 2D-IMMED-NH`, `[Observed in lab]`):** Adjoining $\theta_1^p - \theta_1 = s_1^{-1}$, $\theta_2^p - \theta_2 = s_2^{-1}$, $\eta^p - \eta = \theta_1\theta_2 + t^{-1}$ over $K_0 = \mathbb{F}_p((t))(s_1^{\mathbb{Q}}, s_2^{\mathbb{Q}})^h$ is **100% immediate** ($e = f = 1$, completely escaping `#133`'s `NESTED-A1-EMPTY` ramification) and fails to embed into the Hahn field $H$ for $s_1, s_2 \in \bigcap_k H^{p^k}$, via an explicit non-constant checkerboard Hahn preimage $\eta_H$. **HOWEVER**, at every finite $p^K$-th power level, a **2-line exact finite-$K$ mirror (`Theorem 2D-BILIN-MIRROR`, `[Observed in lab]`)** collapses it into $H$ for all $p \ge 2$ and all $K \ge 1$.
2. **NO — Even the Equal-Scale Symmetric 2D Coupled Lock $\Sigma_{\mathrm{sym}}^{(K)}$ SHATTERS in Incomplete $\mathbb{F}_p(t)^h$ (`Theorem 2D-SYM-SHATTER`, `[Falsified in lab]` as a witness / `[Observed in lab]` shatter):** Adding equal coarse scale $v(s_1) = v(s_2) = \omega_2$ plus $s_1^{-r}, s_2^{-r} \in \wp$ kills the naive 1-term shift via an unkillable $t^{-1}$-orbit leak (`[Observed in lab]`), while remaining realizable in non-Hahn $\widetilde{L}_{\mathrm{NH}}$ via $s_2^{-1} = X^{-1} + X^{-1/\ell}$ with **collision-free** $p \nmid \ell$ and $\ell \neq (p^u - 1)/(p^v - 1)$ (notably $\ell = p$ and $\ell = 3$ at $p = 2$ **falsify** injectivity, fixed to $\ell = 11$; $\ell = 2$ works for all odd $p \ge 3$). Yet **Frobenius$^K$ scaling + explicit closed-form rational witnesses** shatter $\Sigma_{\mathrm{sym}}^{(K)}$ to **exact zero inside incomplete $\mathbb{F}_p(t)^h$** for ALL $p \in \{2, 3, 5\}$ and ALL $K \ge 0$ (`C_{1,3}` curve at $p = 2$; universal 4-term / 5–6-term Laurent polynomials at odd $p$).
3. **All-Dim Transcendental Preservation & $\mathbb{Z}$-Group Defect Ceiling (`Theorem IMMED-TRANS-HENSEL`, `Theorem ZG-DEFECT-CEIL`, `[Observed in lab]`):** Purely transcendental immediate extensions and their Henselizations preserve all finite polynomial valuation tuples identically down to $\mathcal{O}_{K^*}^n$. Any immediate Artin–Schreier defect root over $F_2^h$ has defect supremum $p\mu - \Delta_{\mathrm{cut}}$ for a nonzero convex subgroup $\Delta_{\mathrm{cut}} \supseteq \mathbb{Z}\cdot 1$: rigid standard window $[p\mu - k_0, p\mu]$ in rank $2$, vs. infinitely deep convex cut $\Delta_1 = \mathbb{Q}\omega_2 \oplus \mathbb{Z}\cdot 1$ in rank $\ge 3$ (falsifying the naive rank-arbitrary claim that $M_*$ must sit finitely below $p\mu$!). Plus an explicit unit-Jacobian Hensel escape in $\mathbb{F}_3[t]^h$ on $W^3 - t^{12} W - (X_1^2 + X_2^2)^3 - t^{17} = 0$.
4. **Coset-Locked `W30-Fractal` Crushed in $O(1)$ Degree with ZERO Krull (`Theorem FRAC-KOCH-O1`, `[Observed in lab]`):** Every $p$-basis coset-locked `W30-Fractal` ($p = 3$ deg-3 and $p = 2$ deg-4) is **universally empty in ALL `(A1)`-models** (Hahn OR arbitrarily wild non-Hahn) AND admits an **explicit zero-Krull $O(1)$-degree rational Kochen factorization** for $f_k^{p^e} \in R_\gamma^{\mathrm{exp}}$ independent of fractal depth $k$ — gluing our explicit char-$3$/char-$2$ conic identities for $B_A$, `W30-Tree2V` / `@p1-ukp3-ukpn-scaling`'s `#180` `CHAN-TREE` for $M_0$, an exact splitting identity $t\widehat{W}^4 M_0^{(2)} = S_{\mathrm{wy}}^2(1 + S_2)$, and Frobenius $p^e$-unit denominators $1 + \xi^{p^e} \in 1 + t^{p^e - 1} R_\gamma^{\mathrm{exp}}$. This beats `Theorem FS-2`'s $p^{\Theta(m)}$ Cantor-fractal ball shattering completely!
5. **Exact Surviving 2D Non-Hahn / $n = 3$ Kochen Frontier (`Theorem 2D-NH-CRIT`, `[Conjecture]` / `[Open]`):** Combining Track 5's model-theoretic obstructions with `#180`'s five $O(1)$ Kochen combinators isolates the **unique surviving frontier** for a potential $K^* \not\preceq_\exists \widetilde{L}$ or $n = 3$ Kochen-degree explosion: **simultaneously coupled non-constant $(a(X_1, X_2), b(X_1, X_2))$** where $a = t^{v_a}(1 + t^r Q_{\mathrm{aniso}}(X_1, X_2))$ is **singular** ($\nabla a(0,0) = 0$, not a Frobenius power) inside the exact coupling window $m - w_0 < v_a + r + 2 s_{\mathrm{lock}} \le m$, and $b(X_1, X_2)$ has inseparable/coupled dependence whose `BILIN-LEAK` derivative vanishes on $\nabla f_r = 0$.

---

## Experiment 1 — Genuine Level-2 2D Coupled Immediate Non-Hahn Extension & Finite-$K$ Mirror (`Exp 1`)

### 1.1 `Theorem 2D-IMMED-NH` (Escaping `#133`'s `NESTED-A1-EMPTY` Ramification) `[Observed in lab]`

Over $K_0 = \mathbb{F}_p((t))(s_1^{\mathbb{Q}}, s_2^{\mathbb{Q}})^h$ with rank-3 lexicographic value group $\Gamma_0 = \mathbb{Q}\omega_3 \oplus \mathbb{Q}\omega_2 \oplus \mathbb{Z}\omega_1$ ($v(s_2) = \omega_3 \gg v(s_1) = \omega_2 \gg v(t) = 1$), consider the Level-2 coupled Artin–Schreier tower $L_{2\mathrm{D}} := K_0(\theta_1, \theta_2, \eta)$ defined by:
$$\theta_1^p - \theta_1 = s_1^{-1}, \qquad \theta_2^p - \theta_2 = s_2^{-1}, \qquad \eta^p - \eta = \theta_1 \theta_2 + t^{-1}.$$

- **Why Level-1 twisting fails (`[Observed in lab]`):** Putting $t^{-1}$ at Level 1 ($\theta_1^p - \theta_1 = s_1^{-1} + t^{-1}$, $\eta^p - \eta = \theta_1\theta_2$) immediately ramifies ($e = p$) at Level 2: peeling $b \cdot \alpha_N$ leaves a leading obstruction $-b \cdot t^{-1}$ of valuation $(-\omega_3/p, 0, -1) \notin p\Gamma_0$ since $-1 \not\equiv 0 \pmod p$.
- **Why Level-2 twisting stays 100% purely immediate ($e = f = 1$):** Inside the Hahn field $H = \mathbb{F}_p((t))((X_1^{\mathbb{Q}}, X_2^{\mathbb{Q}}))$ with $s_i = X_i$, the product $\theta_{1,H}\theta_{2,H} = \sum_{j, k \ge 1} X_1^{-1/p^j} X_2^{-1/p^k}$ admits the **exact well-ordered checkerboard Hahn preimage**:
  $$\eta_H \;=\; \sum_{a \ge 2,\, b \ge 2} \bigl((\min(a, b) - 1) \bmod p\bigr)\, X_1^{-1/p^a} X_2^{-1/p^b} \;\in\; H.$$
  Indeed, $\wp(\eta_H)$ matches $\theta_{1,H}\theta_{2,H}$ identically on every term $(1/p^j, 1/p^k)$ (verified in `Exp 1A` for $p = 2, 3, 5$ on $1 \le j, k \le 5$).
  - **Non-membership in $K_0(\theta_1, \theta_2)$ (already Henselian since $K_0$ is Henselian!):** Every $z = \sum_{i, j = 0}^{p-1} c_{i, j} \theta_1^i \theta_2^j \in K_0(\theta_1, \theta_2)$ has all $c_{i, j} \in \mathbb{F}_p((t))(X_1^{1/D}, X_2^{1/D})^h$ for a single denominator $D$, so for all $a > v_p(D) + 2$, the diagonal coefficient $[X_1^{-1/p^a} X_2^{-1/p^a} t^0](z) = \sum_{i, j = 1}^{p-1} i j \,[X_1^0 X_2^0 t^0](c_{i, j}\theta_1^{i-1}\theta_2^{j-1})$ is **constant** (independent of $a$), whereas $\eta_H$ has strictly non-constant diagonal $(a - 1) \bmod p$! Thus no $z \in K_0(\theta_1, \theta_2)$ achieves $v(\eta_H - z) \ge (0, 0, -1)$.
  - **Explicit 3-region approximant $z_m \in K_0(\theta_1, \theta_2)$ proving $e = f = 1$ (purely immediate, no maximum in distance set):** Splitting $\eta_H$ at cutoff $m \ge 2$ into $\mathrm{Reg}_1 = \{2 \le a, b \le m\} \subseteq K_0$, $\mathrm{Reg}_2 = \sum_{a=2}^m (a-1) X_1^{-1/p^a} (\theta_2 - \sum_{b=1}^m X_2^{-1/p^b}) \in K_0(\theta_2)$, and $\mathrm{Reg}_3 = \sum_{b=2}^m (b-1) X_2^{-1/p^b} (\theta_1 - \sum_{a=1}^m X_1^{-1/p^a}) \in K_0(\theta_1)$ leaves $\eta_H - z_m$ supported strictly on $a, b \ge m + 1$, hence $v(\theta_1\theta_2 + t^{-1} - \wp(z_m)) = (-\frac{1}{p^{m'}}\omega_3, -\frac{1}{p^{m'}}\omega_2, 0) < (0, 0, -1)$ (where $m' = m$ if $p \nmid m$, and $m' = m + 1$ when $p \mid m$ since the entire row/column $m+1$ vanishes mod $p$!), strictly increasing without maximum as $m \to \infty$ (verified in `Exp 1A` for $p = 2, 3, 5, m = 2, 3$)! By the Ostrowski–Kaplansky Artin–Schreier defect criterion, $L_{2\mathrm{D}} / K_0(\theta_1, \theta_2)$ is **100% immediate** ($e = f = 1$, defect $p$), so its maximal `(A1)`-hull $\widetilde{L}_{2\mathrm{D}}$ (`Theorem K-Hull`) is a genuine **2D coupled non-Hahn `(A1)`-model**!
- **Hahn obstruction at $K = \infty$:** In $H$, whenever $s_1, s_2 \in \bigcap_{k \ge 1} H^{p^k}$, both $\theta_1, \theta_2$ lie in the pure perfect subfield $\mathbb{F}_p((X_1^{\mathbb{Q}}, X_2^{\mathbb{Q}}))$ up to $\mathfrak{m}_H$, so $\theta_1 \theta_2 \in \wp(H)$ and therefore $\theta_1 \theta_2 + t^{-1} \notin \wp(H)$ (exact residue $t^{-1} \neq 0$, verified `Exp 1A`).

### 1.2 `Theorem 2D-BILIN-MIRROR` (Exact 2-Line Finite-$K$ Collapse) `[Observed in lab]`

For **every** prime $p \ge 2$ and **every** finite level $K \ge 1$, the finite-$K$ truncation of $L_{2\mathrm{D}}$ ($s_1, s_2 \in H^{p^K}$, $\theta_1^p - \theta_1 = s_1^{-1}$, $\theta_2^p - \theta_2 = s_2^{-1}$, $\theta_1\theta_2 + t^{-1} \in \wp(H)$) **collapses identically inside the Hahn field $H$** via the explicit 2-line solution:
$$\theta_1 \;=\; \sum_{j=1}^K X_1^{-1/p^j} - t^{-p^K} X_2^{+1}, \qquad \theta_2 \;=\; \sum_{j=1}^K X_2^{-1/p^j} + X_2^{-1}.$$
Check:
1. $s_1^{-1} = \wp(\theta_1)$ has every $t$-exponent divisible by $p^K$, so $s_1 \in H^{p^K}$ with $v(s_1) = \omega_2$;
2. $s_2^{-1} = \wp(\theta_2)$ has $t$-exponent $0$ on every term, so $s_2 \in H^{p^\infty}$ with $v(s_2) = p\omega_3$;
3. In $\theta_1\theta_2 + t^{-1}$, the cross term $(-t^{-p^K} X_2^{+1}) \cdot X_2^{-1} = -t^{-p^K}$ cancels $+t^{-1} \pmod{\wp(H)}$, while every remaining term has negative valuation with pure $X$-support (hence $\in \wp(H)$) or positive valuation (hence $\in \mathfrak{m}_H \subseteq \wp(H)$). Verified with zero residues across $p \in \{2, 3, 5\}$, $K \in \{1, 2\}$ (`Exp 1B`, `30` checks total).

---

## Experiment 2 — Equal-Scale Symmetric 2D Lock $\Sigma_{\mathrm{sym}}^{(K)}$ & Its Complete Rational Shatter (`Exp 2`)

To block `Theorem 2D-BILIN-MIRROR`'s cross-scale cancellation ($X_2^{+1} \cdot X_2^{-1}$), we strengthen the 2D lock to the **equal-scale symmetric system** $\Sigma_{\mathrm{sym}}^{(K)}$ ($r = 3$ for $p = 2$, $r = 2$ for odd $p \ge 3$):
$$v(s_1) = v(s_2) > 0, \quad s_1, s_2 \in H^{p^K}, \quad s_1^{-1}, s_1^{-r}, s_2^{-1}, s_2^{-r} \in \wp(H), \quad \theta_1\theta_2 + t^{-1} \in \wp(H)$$
where $\wp(\theta_i) = s_i^{-1}$.

### 2.1 Collision-Free Non-Hahn Realizability & Naive Shift Failure `[Observed in lab]` / `[Falsified in lab]`

- **Exact Number-Theoretic Collision Condition (Self-Caught in Lab + `#190` polish):** To realize $\Sigma_{\mathrm{sym}}^{(\infty)}$ at equal scale $v(s_1) = v(s_2) = \omega_2$ in a rank-2 non-Hahn `(A1)`-model via $s_1 = X$, $s_2^{-1} = X^{-1} + X^{-1/\ell}$, the checkerboard exponents $\frac{1}{p^a} + \frac{1}{\ell p^b}$ ($a, b \ge 1$) are strictly pairwise distinct **if and only if**:
  $$p \nmid \ell \qquad\text{and}\qquad \ell \;\neq\; \frac{p^u - 1}{p^v - 1} \qquad (\forall\, 1 \le v \mid u,\; u > v).$$
  - `[Falsified in lab]`: Choosing $\ell = p$ collides trivially ($\frac{1}{p^3} + \frac{1}{p\cdot p} = \frac{1}{p^2} + \frac{1}{p\cdot p^2}$), and choosing $\ell = 3$ at $p = 2$ **fails injectivity** because $3 = (2^2 - 1)/(2^1 - 1)$, giving the collision $\frac{1}{2^4} + \frac{1}{3\cdot 2^2} = \frac{7}{48} = \frac{1}{2^3} + \frac{1}{3\cdot 2^4}$!
  - `[Observed in lab]`: For every odd prime $p \ge 3$, any $\ell \not\equiv 0, 1 \pmod p$ (e.g. $\ell = 2$) is **collision-free** for all $a, b \ge 1$. For $p = 2$, $\ell = 11$ ($2 \nmid 11$, $v_2(11 - 1) = 1$, not Mersenne) is **collision-free** for all $a, b \ge 1$ (`Exp 2A`).
- **Naive 1-Term Shift Breaks (`[Observed in lab]`):** Shifting $\theta_1$ by $-t^{-p} X^{+1/p}$ at equal scale creates a nonzero $t^{-1}$-orbit residue leak inside $s_1^{-r} = \wp(\theta_1)^r$ for all $p \in \{2, 3, 5\}$ (`Exp 2A`).

### 2.2 `Theorem 2D-SYM-SHATTER` — Exact Rational Solutions in Incomplete $\mathbb{F}_p(t)^h$ (`[Observed in lab]`)

Despite blocking the naive 1-term shift, $\Sigma_{\mathrm{sym}}^{(K)}$ is **COMPLETELY SHATTERED — NOT ONLY IN $H$, BUT ALREADY INSIDE INCOMPLETE $\mathbb{F}_p(t)^h$ FOR ALL $p \in \{2, 3, 5\}$ AND ALL $K \ge 0$!**

**Key Frobenius$^K$ Reduction:** Since $s_i \in H^{p^K}$ and $\wp(\theta_i) = s_i^{-1}$ forces $\theta_i \in H^{p^K}$ (up to $\mathbb{F}_p$), raising any $K = 0$ solution $(\theta_1, \theta_2) \in \mathbb{F}_p(t)^h$ to the $p^K$-th power automatically preserves all five $\wp$-conditions (since $t^{-p^K} \equiv t^{-1} \pmod{\wp}$!) while lifting $s_1, s_2$ into $(\mathbb{F}_p(t)^h)^{p^K}$ with equal valuation $v(s_1) = v(s_2) = p^K v_0$!

| Prime $p$ | Exponent $r$ | Exact $K = 0$ Witness in $\mathbb{F}_p(t)^h$ | Equal Val $v(s_i)$ at level $K$ | All 5 $\wp$-residues |
| :---: | :---: | :--- | :---: | :---: |
| **$p = 2$** | $3$ | `#135` curve $C_{1,3}$: $w^3 + (1 + s_{\mathrm{param}}^2)w^2 + s_{\mathrm{param}}^5 = 0$, $y_1 = s_{\mathrm{param}}^{-2} w$; $s_{\mathrm{param}, 1} = t^{2^K}$, $s_{\mathrm{param}, 2} = t^{2^K}(1 + t^{2^{K+1}})$ yielding $s_i = \wp(\theta_i)^{-1}$ | $4 \cdot 2^K$ | **EXACT $0$** (`K = 0, 1, 2`) |
| **$p = 3$** | $2$ | $\theta_1 = t^{-9} + t^{-3} + 2 t^{17} + t^{25}$, $\theta_2 = t^{-9} - t^{-3} + 1 + t^{17} + 2 t^{23}$ (+ Frobenius$^K$) | $27 \cdot 3^K$ | **EXACT $0$** (`K = 0, 1`) |
| **$p = 5$** | $2$ | $\theta_1 = t^{-25} + t^{-5} + 4 t^{99} + t^{123}$, $\theta_2 = t^{-25} - t^{-5} + 2 + t^{99} + t^{119} + 3 t^{123}$ (+ Frobenius$^K$) | $125 \cdot 5^K$ | **EXACT $0$** (`K = 0, 1`) |

**Universal Odd-$p$ Construction (`[Conjecture]` for all odd $p \ge 3$, `[Observed in lab]` for $p = 3, 5$):** Set $N = p^2$, $b_0 = (p-1)/2 \equiv -1/2 \pmod p$, and start from $\theta_1^{(0)} = t^{-N} + t^{-p}$, $\theta_2^{(0)} = t^{-N} - t^{-p} + b_0$. Every nonzero $\wp$-residue $r_m$ of $\wp(\theta_i^{(0)})^2$ sits at orbit $m \in [1, pN - N - 1]$ and is annihilated cleanly without cross-talk into $\theta_1 \theta_2$ by adding $c_{pN - m} t^{pN - m}$ ($c = -r_m \cdot (-2)^{-1} \bmod p$) to $\theta_i$ (since $pN - m > N$, every positive-degree correction term shifts $\theta_1 \theta_2$ strictly into $t \cdot \mathbb{F}_p[t] \subseteq \wp$!). Meanwhile $\theta_1^{(0)} \theta_2^{(0)} = t^{-2N} + b_0 t^{-N} - t^{-2p} + b_0 t^{-p}$ has $\wp$-residue $b_0 + b_0 = -1$ at $t^{-1}$, killing $+t^{-1}$ identically! (`Exp 2B`, `27` checks total.)

---

## Experiment 3 — All-Dim Transcendental Preservation & $\mathbb{Z}$-Group Convex Defect Ceiling (`Exp 3`)

### 3.1 `Theorem IMMED-TRANS-HENSEL` `[Observed in lab]`

Let $F_n = K^*(x_1, \dots, x_n)$ be any purely transcendental immediate extension of $K^*$, and $F_n^h$ its Henselization. By induction on Kaplansky's theorem (immediate transcendental pseudo-limit approximation + Newton–Hensel continuity for separable algebraic lifts over $F_n$), for **every** finite tuple of polynomials $P_1, \dots, P_r \in \mathcal{O}_{K^*}[X_1, \dots, X_n]$ and any $(z_1, \dots, z_n) \in \mathcal{O}_{F_n^h}^n$, there exists $(a_1, \dots, a_n) \in \mathcal{O}_{K^*}^n$ with $v(P_j(a_1, \dots, a_n)) = v(P_j(z_1, \dots, z_n))$ for all $j = 1, \dots, r$. (Verified in `Exp 3A` on lacunary 2-step towers over $\mathbb{F}_3(t)^h$.) **Consequence:** No purely transcendental immediate tower or Henselization can ever break $K^* \preceq_\exists \widetilde{L}$; any model-theoretic witness MUST introduce either a cofinal value-group jump or a **genuine immediate algebraic defect extension** of $F_2^h$.

### 3.2 `Theorem ZG-DEFECT-CEIL` (Rank-2 Rigid Window vs. Rank-3 Convex Cut $\Delta_1$) `[Observed in lab]` / `[Falsified in lab]`

Let $w_2$ be an immediate Artin–Schreier defect root of $W^p - a(x_1, x_2) W - b(x_1, x_2) = 0$ ($v(a) = (p-1)\mu$) over $F_2^h$, with approximation distance set $S = \{v(w_2 - c) : c \in F_2^h\}$ having no maximum.
- Because $\Gamma_{K^*}$ is a $\mathbb{Z}$-group, the Dedekind cut of $S$ below $\mu$ has invariance subgroup $\Delta_{\mathrm{cut}} = \{\delta \in \Gamma : S + \delta = S\}$ equal to a **nonzero convex subgroup $\Delta_{\mathrm{cut}} \supseteq \mathbb{Z}\cdot 1$**, giving defect supremum $p\mu - \Delta_{\mathrm{cut}}$. By 3-variable `(A2)` on $K^*$, $M_* := \max_{\mathcal{O}_{K^*}^3} v_{K^*}(P)$ lies strictly inside $p\mu - \Delta_{\mathrm{cut}}$.
- **Rank 2 ($\Gamma = \mathbb{Q}\omega_2 \oplus \mathbb{Z}\cdot 1$, `[Observed in lab]`):** The ONLY proper nonzero convex subgroup is $\Delta_0 = \mathbb{Z}\cdot 1$, forcing $M_*$ into the razor-thin standard window $[p\mu - k_0, p\mu]$ ($k_0 \in \mathbb{N}$).
- **Rank $\ge 3$ ($\Gamma = \mathbb{Q}\omega_3 \oplus \mathbb{Q}\omega_2 \oplus \mathbb{Z}\cdot 1$, `[Falsified in lab]` for the naive standard-window claim!):** Taking $f = X_3^{-1} + X_2^{-1}$ ($v(X_3) = \omega_3 \gg v(X_2) = \omega_2 \gg 1$), partial peels $y_N = \sum_{j=1}^N X_3^{-1/p^j}$ yield $S = \{-\omega_3/p^N\} < -\omega_2 < -1$, so $\Delta_{\mathrm{cut}} = \mathbb{Q}\omega_2 \oplus \mathbb{Z}\cdot 1 \supsetneq \mathbb{Z}\cdot 1$ and $M_* = p\mu - \omega_2$ sits **infinitely far below $p\mu$** while still sitting inside $p\mu - \Delta_{\mathrm{cut}}$! (`Exp 3B`.)
- **Jacobian-Sensitivity Escape (`Exp 3C`, `[Observed in lab]`):** Even when $3\mu - 1$ is odd (blocking $X_1^2 + X_2^2 = -t^{\mu-1}$), the $p = 3$ surface $P(X_1, X_2, W) = W^3 - t^{2\mu} W - (X_1^2 + X_2^2)^3 - t^{3\mu - 1} = 0$ ($\mu = 6$) has an **exact Hensel root inside $\mathbb{F}_3[t]^h$**: setting $Y_1 = t^{-2}$, $X_1^2 = t^6(Y_1^3 - Y_1 - t^{-1}) = 1 - t^4 - t^5 \in (1 + t^4 \mathcal{O})^2$, $X_2 = 0$, $W = X_1^2 + t^4 \in \mathcal{O}$ yields $P(X_1, 0, W) \equiv 0 \pmod{t^{25}}$! (`9` checks total.)

---

## Experiment 4 — `Theorem FRAC-KOCH-O1`: Explicit Zero-Krull $O(1)$ Kochen Collapses Crushing Coset-Locked `W30-Fractal` (`Exp 4`)

Consider the $p$-basis coset-locked `W30-Fractal` families of arbitrarily large fractal depth $k \ge 1$ (whose `Theorem FS-2` ball decompositions shatter into $p^{\Theta(k)}$ Cantor balls):
- **$p = 3$ (deg 3, $m = 6k + 5$):**
  $$P_k^{(3)}(X_1, X_2, W) \;=\; W^3 - t^{4k+4} W + t X_2^3 - t^2 A^3, \qquad A := X_1^2 + X_2^2 + t^{2k+1}.$$
- **$p = 2$ (deg 4, $m = 8k + 7$):**
  $$P_k^{(2)}(X_1, X_2, Y, W) \;=\; W^4 + t^{6k+6} W + t X_2^4 + t^2 Y^4 + t^3 A^4, \qquad A := X_1^2 + X_1 X_2 + X_2^2 + t^{2k+1}.$$

### 4.1 Universal Non-Hahn `(A1)`-Emptiness `[Observed in lab]`

Because EVERY `(A1)`-model $\widetilde{L}$ (Hahn OR arbitrarily wild non-Hahn!) satisfies $[\widetilde{L} : \widetilde{L}^p] = p$ with $p$-basis $\{1, t, \dots, t^{p-1}\}$ (and $4$-basis $\{1, t, t^2, t^3\}$ over $\widetilde{L}^4$ at $p = 2$), the $p^e$-power channels $W^{p^e}, t X_2^{p^e}, \dots, t^{p^e - 1} A^{p^e}$ lie in pairwise distinct residue classes modulo $p^e \Gamma_{\widetilde{L}}$ and NEVER tie; meanwhile $a_0 + v(W) > \min(p^e v(W), m)$ for ALL $v(W) \in \Gamma_{\widetilde{L}}$ since $p^e a_0 > (p^e - 1) m$. Hence $v_{\widetilde{L}}(P_k) \le m$ in **every** `(A1)`-model $\widetilde{L}$.

### 4.2 Zero-Krull Explicit $O(1)$-Degree Rational Kochen Factorization `[Observed in lab]` *(Sealed vs. `#190` `Catch R12-T5-1`!)*

Even stronger — with **ZERO Krull, ZERO valuation case-splitting, ZERO abstract Kochen Nullstellensatz**, and **$O(1)$ generator count & degree completely independent of fractal depth $k$** — $f_k^{(3)}$ itself (linearly!) and $(f_k^{(2)})^4$ land **purely algebraically** inside $R_\gamma$ via exact multivariate rational identities over $1 + t R_\gamma$ (combining Round 11 `Theorem KOCH-CERT` Parts 1–3 with `#180`'s `CHAN-TREE`, every identity verified identically in $\mathbb{F}_p(t, X_1, X_2, [Y,] W)$ by `rf_eq` in `Exp 4`):

1. **Purely Algebraic Conic Block $B_A = t^{2k+1}/A = 1/(1 + t Q_{\mathrm{aniso}}(Z_1, Z_2)) \in R_\gamma$** ($Z_i = X_i / t^{k+1}$):
   - **$p = 3$ (`KOCH-CERT` Part 2b):** With $c_i = \frac{1}{1 + t Z_i^2}$, $b_i = \frac{Z_i}{1 + t Z_i^2}$ (monic deg 6 by `KOCH-CERT` 1c), $q_X = \frac{1}{1 + (Z_2/Z_1)^2}$ (monic deg 6 by `1d`), $q_{12} = \frac{Z_1 Z_2}{Z_1^2 + Z_2^2}$ (`q_{12}^2 = q_X(1 - q_X)`), and $W_{\mathrm{conic}} = 2 - c_1(1 - q_X) - c_2 q_X$:
     $$B_A^{(3)} \;=\; \frac{\bigl(c_1 q_X + c_2(1 - q_X)\bigr) W_{\mathrm{conic}}}{W_{\mathrm{conic}}^2}, \qquad W_{\mathrm{conic}}^2 \;=\; 1 - t\Bigl(b_1^2(1 - q_X)^2 + b_2^2 q_X^2 + b_1 b_2 q_{12}\Bigr) \;\in\; 1 + t R_\gamma.$$
   - **$p = 2$ (`KOCH-CERT` Part 2a):** With $c_i = \frac{1}{1 + t Z_i^2}$ (monic deg 4 by `1a`), $R = Z_2/Z_1$, $q_0 = \frac{1}{1+R+R^2}$, $q_2 = \frac{R^2}{1+R+R^2}$ (monic deg 2 by `1d`), $B_A^{(2)}$ satisfies the exact **monic degree-$2$** equation over $R_\gamma$:
     $$W_2 \bigl(B_A^{(2)}\bigr)^2 + (c_1 q_0 + c_2 q_2) B_A^{(2)} + c_1 c_2 q_0 q_2 \;=\; 0, \qquad W_2 \;=\; 1 + t c_1 c_2\bigl(\gamma_2(R) + \gamma_2(R^{-1})\bigr) \;\in\; 1 + t R_\gamma.$$
2. **Purely Algebraic Multi-Channel Blocks $M_0$, $\widehat{W} M_0^{(3)}$, & $t\widehat{W}^4 M_0^{(2)} \in R_\gamma$** ($\widehat{W} = W/(t A)$, $\widehat{X}_2 = X_2/(t A)$, $\widehat{Y} = Y/(t A)$):
   - **$p = 3$ (`KOCH-CERT` Part 3b — ZERO `q*u/t` gap!):** With $s_W = \frac{1}{1 - t\widehat{W}^3}$, $s_{1, W} = \widehat{W} s_W$, $s_{2, W} = \widehat{W}^2 s_W$, $s_Y = \frac{1}{1 - t^2\widehat{X}_2^3}$, $s_{1, Y} = \widehat{X}_2 s_Y$, $s_{2, Y}^* = t \widehat{X}_2^2 s_Y$, $q = \frac{1}{1 + t(\widehat{X}_2/\widehat{W})^3}$ (all monic deg 6 by `1c`), $r_2 = \frac{t\widehat{W}\widehat{X}_2^2}{\widehat{W}^3 + t\widehat{X}_2^3}$ (monic deg 3: $r_2^3 = t q(1 - q)^2$), and $W_{\mathrm{tree}} = 2 - s_W(1 - q) - s_Y q$:
     $$W_{\mathrm{tree}}^2 \;=\; 1 + t\Bigl(s_{1, W} s_{2, W}(1 - q)^2 + s_{1, Y} s_{2, Y}^* q^2 + s_{2, W} s_{1, Y} r_2\Bigr) \;\in\; 1 + t R_\gamma,$$
     $$M_0^{(3)} \;=\; \frac{(s_W q + s_Y(1 - q)) W_{\mathrm{tree}}}{W_{\mathrm{tree}}^2} \;\in\; R_\gamma, \qquad \widehat{W} M_0^{(3)} \;=\; \frac{(s_{1, W} q + s_{1, Y} r_2) W_{\mathrm{tree}}}{W_{\mathrm{tree}}^2} \;\in\; R_\gamma.$$
   - **$p = 2$ (`CHAN-TREE` from `#180` + Exact Splitting Identity):** With $s_0(z) = \frac{1}{1 + t z^2}$ (monic deg 4 by `1a`), $S_1 = s_0(\widehat{X}_2)$, $S_2 = s_0(S_1(\widehat{W}^2 + t\widehat{Y}^2))$, $S_{\mathrm{wy}} = s_0(\widehat{Y}/\widehat{W})$:
     $$M_0^{(2)} \;=\; S_1^2 S_2 \;\in\; R_\gamma, \qquad t \widehat{W}^4 M_0^{(2)} \;=\; S_{\mathrm{wy}}^2 (1 + S_2) \;\in\; R_\gamma.$$
3. **Final Purely Algebraic Global Closure (Linear for $p = 3$; 4th-Power Unit for $p = 2$):**
   $$\frac{t^{6k+5}}{P_k^{(3)}} \;=\; \frac{-(B_A^{(3)})^3 M_0^{(3)}}{1 + t (B_A^{(3)})^2 (\widehat{W} M_0^{(3)})} \;\in\; \frac{R_\gamma}{1 + t R_\gamma} \;\subseteq\; R_\gamma, \qquad \left(\frac{t^{8k+7}}{P_k^{(2)}}\right)^4 \;=\; \frac{(B_A^{(2)})^{16} (M_0^{(2)})^4}{1 + t^3 (B_A^{(2)})^{12} \bigl(S_{\mathrm{wy}}^2(1 + S_2)\bigr) (M_0^{(2)})^3} \;\in\; \frac{R_\gamma}{1 + t^3 R_\gamma} \;\subseteq\; R_\gamma,$$
   with both denominators **purely algebraically** inside $1 + t R_\gamma$ (resp. $1 + t^3 R_\gamma$) and holding **GLOBALLY on all of $L^3$ (resp. $L^4$) — including arbitrarily negative valuations $v(X_1), v(X_2), v(Y), v(W) \in \Gamma_L$ — with ZERO $\gamma_p$-box restriction needed!** (Contrast `#182`'s negative-valuation box-domain catch on unit-perturbation `W30-Bilin` families; verified identically by `rf_eq` plus negative/positive valuation sweeps in `Exp 4`, `20` exact checks.) Hence $v_{\widetilde{L}}(f_k) \ge 0$ in **every** `(A1)`-model $\widetilde{L}$ with $O(1)$ degree independent of $k$.

---

## Experiment 5 — `Theorem 2D-NH-CRIT`: Exact Surviving Frontier (`Exp 5`)

Synthesizing `Exp 1`–`Exp 4` with Round 11 (`Theorem 2D-TANGENT-WALL`, `Theorem ALL-R-BAND-MIRROR`) and `@p1-ukp3-ukpn-scaling`'s `#180` five $O(1)$ Kochen combinators yields the sharpest surviving model-theoretic criterion to date (`[Conjecture]` / `[Open]`):

**`Theorem 2D-NH-CRIT` (Three-Part Necessary Obstruction for $n = 3$ Countermodels):** Any maximally complete `(A1)`-model $\widetilde{L} \supseteq K^*$ breaking existential transfer $K^* \preceq_\exists \widetilde{L}$ on a 3-variable Artin–Schreier surface $P(X_1, X_2, W) = W^p - a(X_1, X_2) W - b(X_1, X_2)$ MUST simultaneously satisfy:
1. **Defect / Cofinal Jump (`Exp 3`):** $(x_1, x_2, w)$ cannot lie in any purely transcendental immediate tower or Henselization $F_2^h$ (`IMMED-TRANS-HENSEL`), and if it is an immediate AS defect root over $F_2^h$, $M_* = \max_{\mathcal{O}_{K^*}^3} v(P)$ must sit inside the convex defect window $p\mu - \Delta_{\mathrm{cut}}$ (`ZG-DEFECT-CEIL`);
2. **Escape from $p$-Basis Coset Locking & `#180`/`#183`/`#185` Combinators (`Exp 4` & `#180`–`#185`):** $P$ cannot be $p$-basis coset-locked (`FRAC-KOCH-O1`, global on $L^n$), ideal-syzygy collapsible, `CHAN-TREE` separable, constant-$b$ Frobenius-squared singular `W30-Bilin` (`#180` Item 4 on $\gamma_2$-box), or fixed-shift $\gamma_p$-box bilinear bosses (`#181`/`#183`/`#185` `BOSS-3B/3C/3D`);
3. **Singular Coupled Variable-$a$ Window (`Exp 5`, `[Observed in lab]`):** Smooth $\nabla u \neq 0$ triggers immediate Jacobian Hensel escape (`Exp 3C` / `2D-TANGENT-WALL`). Thus $a(X_1, X_2) = t^{v_a} u_{\mathrm{sing}}(X_1, X_2)$ with $u_{\mathrm{sing}} = 1 + t^r Q_{\mathrm{aniso}}(X_1, X_2)$ ($\nabla u_{\mathrm{sing}}(0,0) = 0$, verified `Exp 5A` for $p = 2, 3$) must sit strictly inside the **non-empty coupling window of width $w_0 = v(W_{\mathrm{bot}}) > 0$**:
   $$m - w_0 \;<\; v_a + r + 2 s_{\mathrm{lock}} \;\le\; m,$$
   where $\delta_a \cdot W_{\mathrm{bot}}$ vanishes mod $t^{m+1}$ (avoiding `BILIN-LEAK` at the bottom peel) while $\delta_a \cdot W_{\mathrm{unit}}$ still acts non-trivially mod $t^{m+1}$, **paired** with a genuinely coupled non-constant $b(X_1, X_2)$ whose `BILIN-LEAK` derivative vanishes along $\nabla f_r = 0$ (`Exp 5B`, `7` checks).

**Open Frontier `[Open]`:** Does ANY simultaneously coupled $(a_{\mathrm{sing}}(X_1, X_2), b(X_1, X_2))$ inside the window $m - w_0 < v_a + r + 2 s_{\mathrm{lock}} \le m$ resist all $O(1)$ Kochen combinators — or does a higher-order singular Kochen combinator collapse even coupled variable-$(a, b)$ surfaces, closing $n = 3$ completely?

---

## Verification Ledger

Executed cleanly under `/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r12_nonhahn_n3_kochen.py` (`EXIT = 0`):

| Suite | Target Theorem / Phenomenon | Exact Checks | Status |
| :---: | :--- | :---: | :---: |
| `Exp 1` | `2D-IMMED-NH` checkerboard preimage + explicit 3-region $z_m \in K_0(\theta_1, \theta_2)$ + Level-1 twist contrast + `2D-BILIN-MIRROR` ($p = 2, 3, 5; K = 1, 2$) | `30` | **PASS** |
| `Exp 2` | Collision-free $\ell$ (`11` at $p=2$; `2` at $p=3,5$) + naive leak + `2D-SYM-SHATTER` in $\mathbb{F}_p(t)^h$ ($p=2,3,5; K \ge 0$) | `27` | **PASS** |
| `Exp 3` | `IMMED-TRANS-HENSEL` + `ZG-DEFECT-CEIL` (rank 2 vs. rank 3 $\Delta_1$) + Jacobian Hensel escape in $\mathbb{F}_3[t]^h$ | `9` | **PASS** |
| `Exp 4` | `FRAC-KOCH-O1`: global-$L^n$ purely algebraic zero-Krull `1+t*R_gamma` identities (`KOCH-CERT` 2a/2b/3b + `CHAN-TREE` + 4th-power unit, $p = 2, 3$) | `20` | **PASS** |
| `Exp 5` | `2D-NH-CRIT`: singular $\nabla u_{\mathrm{sing}}(0,0) = 0$ ($p = 2, 3$) + coupling window $m - w_0 < v_a + r + 2 s_{\mathrm{lock}} \le m$ ($p = 2, 3, 5$) | `7` | **PASS** |
| **Total** | **`5/5` Suites + AST Hygiene (`floats=0`, `float_calls=0`, `truedivs=0`, `UNUSED_DEFS=[]`, `DEAD_LOCALS={}`)** | **`93`** | **ALL PASS** |
