# Region 3 & Region 4 Analysis — Pillar 1 at Dimension 2

*Status: working analysis, 2026-12-08. Follows up the four-region decomposition in `DIM2_FRONTIER_EXPLORATION.md` by probing **Region 3** (value-group jump) and **Region 4** (bad reduction over the divisible-value-group coarsening $\mathcal{O}_{w_0}(K_1)$, including a direct check of `res-semistable-reduction-2026-12-08.pdf`).*

---

## 0. Executive Summary

- **Region 3 (value-group jump, $\gamma_* = v(u_2) \in \Gamma_{K_2} \setminus \mathbb{Q}\Gamma_{K_1}$):**
  1. **Defectlessness of $A$ is AUTOMATIC (proved):** Because $K_1(u_2)/K_1$ is an **Abhyankar** extension ($\operatorname{trdeg} = 1 = \operatorname{rk}_{\mathbb{Q}}(\Gamma_{K_1(u_2)}/\Gamma_{K_1})$) of the defectless field $K_1$, **Kuhlmann's Generalized Stability Theorem (2010, Thm. 1.1)** implies that $K_1(u_2)$ and hence $A = K_1(u_2)^{\mathrm{alg}} \cap K_2$ are **henselian and defectless** (algebraically maximal).
  2. **Conditional closure of Region 3 (Case A, smooth reduction $q \in \mathcal{C}_s$):** Whenever $\Gamma_A$ is $p$-pure in $\Gamma_{K_2}$ (i.e., `PU-1` holds for $A \subseteq K_2$), `DS-1` Theorem 2.1 yields an algebraic witness $x_A \in A \cap D_q$. Then $(p_A, x_A)$ lies on a **1-dimensional curve** $\Gamma_A / K_1$, and **Theorem S1 + `T3`** ($\mathcal{H}_1^{\mathrm{plain,cof}}$) transfers $(p_A, x_A)$ directly to a $K_1$-point $(p_K, x_K)$ with $x_K \in D_q(K_1)$, lifting via Hensel to $\widetilde{Y}(K_1) \neq \emptyset$!
  3. **Exact remaining micro-obstruction in Region 3 (`PU-1` $p$-torsion):** We exhibit an explicit example where $\Gamma_{K_2}/\Gamma_A$ **does** have $p$-torsion: $u_2 = z_2^p + t w_2^p \in K_2$ with $v(z_2) = \gamma_*/p$, $v(w_2) > \gamma_*/p$, and $z_2, w_2$ algebraically independent over $K_1$ (C7(b)). Thus `PU-1` is genuinely false in general for $A = K_1(u_2)^{\mathrm{alg}} \cap K_2$, and Region 3 needs either a `PU-1` workaround (matching $v(u_1) \in p\Gamma_{K_1}$ via RS-1) or a direct base-change argument.

- **Region 4 (bad reduction over the coarsening ring $\mathcal{O}_{w_0}(K_1)$):**
  1. **Divisibility & zero ramification (proved):** For any proper convex subgroup $\Delta_0 \subsetneq \Gamma_{K_1}$ containing $v(t) = 1$, the quotient $\Gamma_{K_1}/\Delta_0$ is **divisible**, and $(K_1, w_0)$ is **henselian and defectless**. Therefore, for **every** finite extension $D/K_1$,
     $$e_{w_0}(D/K_1) \;=\; 1 \qquad\text{and}\qquad [D : K_1] \;=\; f_{w_0}(D/K_1) \;=\; [k_{w_0}(D) : F_0].$$
  2. **Check of `res-semistable-reduction-2026-12-08.pdf` (read directly):**
     - **Theorem A** (Semistable modification over a DVR) requires a **DVR** base $\mathcal{O}$ (rank 1, discrete value group $\mathbb{Z}$), NOT the non-noetherian divisible-value-group ring $\mathcal{O}_{w_0}(K_1)$.
     - Even over a DVR in equal characteristic $p > 0$, Theorem A explicitly requires a finite extension $D/F$ that **may be inseparable** (specifically $t^{1/p^e}$), which produces a point in $\widetilde{Y}(K_1(t^{1/p^e}))$, not $\widetilde{Y}(K_1)$.
  3. **Exact irreducible core of Region 4:** Even though $e_{w_0}(D/K_1) = 1$ for every finite extension $D/K_1$, a *separable* extension $D/K_1$ (e.g. $y^p - \pi y = t$ with $w_0(\pi) > 0$) can still have **purely inseparable residue extension** $F_0(t^{1/p})/F_0$. Thus bad reduction over $\mathcal{O}_{w_0}(K_1)$ cannot be resolved over $K_1$ by known semistable reduction theorems without either inseparable base change or a new char-$p$ relative uniformization theorem.

---

## 1. Region 3: Abhyankar Defectlessness, Conditional Closure, and the `PU-1` Obstruction

### Proposition 1.1 (Automatic defectlessness of $A$ in Region 3)
Let $K_1 \subseteq K_2 \models \text{(A1)}$ and let $u_2 \in K_2$ satisfy $v(u_2) = \gamma_* \in \Gamma_{K_2} \setminus \mathbb{Q}\Gamma_{K_1}$. Let $A := K_1(u_2)^{\mathrm{alg}} \cap K_2$. Then $(A, v)$ is **henselian and defectless** (hence algebraically maximal), with $k_A = \mathbb{F}_p$.

*Proof.* Since $K_1 \models \text{(A1)}$, $(K_1, v_1)$ is defectless. The extension $K_1(u_2)/K_1$ is finitely generated with $\operatorname{trdeg}(K_1(u_2)/K_1) = 1 = \operatorname{rk}_{\mathbb{Q}}(\Gamma_{K_1(u_2)}/\Gamma_{K_1}) + \operatorname{trdeg}(k_{K_1(u_2)}/k_{K_1})$, i.e. an **Abhyankar extension**. By Kuhlmann's Generalized Stability Theorem (Kuhlmann 2010, *Illinois J. Math.* 54, Thm. 1.1), $(K_1(u_2), v)$ is defectless. Every algebraic extension of a defectless valued field is defectless, so $A$ is defectless; $A$ is henselian because it is relatively algebraically closed in the henselian field $K_2$. $\blacksquare$

### Proposition 1.2 (Conditional closure of Region 3 Case A under `PU-1`)
In the setup of `DIM2_FRONTIER_EXPLORATION.md` §2 (smooth projective $\tilde{\pi} : \widetilde{Y} \to \mathbb{P}^1_{K_1}$, $p_A = c_0 + u_2$ in Region 3, $y_2 \in C_{p_A}(K_2)$ reducing to a smooth point $q \in \mathcal{C}_s(k_{A'})$ of the stable model $\mathcal{C}$ of $C_{p_A}$ over $\mathcal{O}_{A'}$):
If $\Gamma_{K_2}/\Gamma_A$ is **$p$-torsion-free** (hence torsion-free, since the $\ell \neq p$ part is always torsion-free by Hensel + $k_{K_2} = k_A = \mathbb{F}_p$), then $\widetilde{Y}(K_1) \neq \emptyset$ follows from `T3` ($\mathcal{H}_1^{\mathrm{plain,cof}}$).

*Proof.*
1. By Proposition 1.1 and torsion-freeness of $\Gamma_{K_2}/\Gamma_A$, `DS-1` Theorem 2.1 applies verbatim to $A \subseteq K_2$: for any algebraic centre $\alpha \in A'$ of the $H$-stable residue disc $D_q$, $\delta_A(\alpha) = \delta_{K_2}(\alpha) > r$, so there exists $x_A \in A \cap D_q$.
2. Because $x_A \in A = K_1(p_A)^{\mathrm{alg}} \cap K_2$, $\operatorname{trdeg}(K_1(p_A, x_A)/K_1) = 1$, so $(p_A, x_A)$ is a $K_2$-point of a **1-dimensional** smooth geometrically integral curve $\Gamma_A / K_1$ (after taking the smooth locus of the Zariski closure of $(p_A, x_A)$ and applying Lemma S1.1).
3. The conditions that $p \in \mathbb{P}^1$ specializes to the same moduli reduction $\bar{m}$ and that $x \in D_q$ (i.e. $v(x - \alpha(p)) > r(p)$, expressed via elementary symmetric functions of $H$-conjugates as in `lem:baseconditions`) are a finite system of **positive rational valuation guards** on $\Gamma_A$ satisfied by $(p_A, x_A) \in \Gamma_A(K_2)$.
4. By **Theorem S1** + **`T3`** ($\mathcal{H}_1^{\mathrm{plain,cof}}$), there exists a $K_1$-point $(p_K, x_K) \in \Gamma_A(K_1)$ satisfying the same guards. At $p_K$, $x_K \in D_q(K_1)$ is a $K_1$-rational point in the residue disc of the smooth point $q \in \mathcal{C}_s$, which lifts via Hensel's Lemma to an exact $K_1$-point of $C_{p_K} \subset \widetilde{Y}$. $\blacksquare$

### Example 1.3 (Counterexample to general `PU-1` for $A = K_1(u_2)^{\mathrm{alg}} \cap K_2$)
Let $z_2, w_2 \in K_2$ be algebraically independent over $K_1$ with $v(z_2) = \gamma_0 \notin \mathbb{Q}\Gamma_{K_1}$ and $v(w_2) > \gamma_0$, and set
$$u_2 \;:=\; z_2^p + t w_2^p \;\in\; K_2.$$
Then $v(u_2) = p\gamma_0 \notin \mathbb{Q}\Gamma_{K_1}$ (since $t w_2^p$ has valuation $1 + p v(w_2) > p\gamma_0$), and $u_2 \notin K_2^p$ (since $\lambda_1(u_2) = w_2 \neq 0$). Because $z_2, w_2$ are algebraically independent over $K_1$, $z_2$ is transcendental over $K_1(u_2)$, so $z_2 \notin A = K_1(u_2)^{\mathrm{alg}} \cap K_2$, and $\gamma_0 = v(z_2) \in \Gamma_{K_2} \setminus \Gamma_A$ while $p\gamma_0 = v(u_2) \in \Gamma_A$. Thus $\Gamma_{K_2}/\Gamma_A$ has nontrivial $p$-torsion!

*Note:* In all concrete curve families tested (tame conics, Artin–Schreier curves $Y^3 - a_0 Y = u + t X^3$), choosing a pure monomial $u_1 = \pi_{\gamma_1} \in K_1$ with $\gamma_1 \in p\Gamma_{K_1} \cap (\alpha, \beta)$ via **RS-1** supplies the $p$-th root $\pi_{\gamma_1/p} \in K_1$ directly and still closes Region 3. Turning this into a general proof for Region 3 (handling Cases B and C as well as `PU-1`) is a concrete, well-posed sub-problem.

---

## 2. Region 4: Divisible-Value-Group Coarsening & Semistable Reduction Check

### Proposition 2.1 (Divisibility and $e_{w_0} = 1$ for the Region 4 coarsening)
Let $K_1 \models \text{(A1)}$, let $\Delta_0 \subsetneq \Gamma_{K_1}$ be any proper convex subgroup containing $1 = v_1(t)$, and let $w_0$ be the coarsening of $v_1$ with value group $\Gamma_{K_1}/\Delta_0$ and residue field $F_0 = k_{w_0}(K_1)$. Then:
1. $\Gamma_{K_1}/\Delta_0$ is **divisible**.
2. $(K_1, w_0)$ is **henselian and defectless**.
3. For **every** finite extension $D/K_1$, $e_{w_0}(D/K_1) = 1$ and $[D : K_1] = [k_{w_0}(D) : F_0]$.

*Proof.*
(1) For any $\gamma \in \Gamma_{K_1}$ and $n \ge 1$, the $\mathbb{Z}$-group axiom gives $\gamma = n\delta + r \cdot 1$ with $\delta \in \Gamma_{K_1}$ and $0 \le r < n$. Since $r \cdot 1 \in \Delta_0$, $\gamma + \Delta_0 = n(\delta + \Delta_0)$ in $\Gamma_{K_1}/\Delta_0$.
(2) A valuation $v_1 = w_0 \circ \bar{v}_1$ is henselian (resp. defectless) iff both $w_0$ and $\bar{v}_1$ are henselian (resp. defectless).
(3) Since $\Gamma_{K_1}/\Delta_0$ is divisible, $e_{w_0}(D/K_1) = 1$; by defectlessness, $[D:K_1] = e_{w_0} f_{w_0} = [k_{w_0}(D):F_0]$. $\blacksquare$

### Remark 2.2 (Why `res-semistable-reduction-2026-12-08.pdf` does not close Region 4)
Direct inspection of `res-semistable-reduction-2026-12-08.pdf` (pp. 2–3, Theorem A and §1.1–1.2) shows two independent obstructions:
1. **Non-noetherian base:** Theorem A is proved over a **DVR** $\mathcal{O}$ (value group $\mathbb{Z}$), whereas $\mathcal{O}_{w_0}(K_1)$ is a non-noetherian valuation ring with divisible value group $\Gamma_{K_1}/\Delta_0$. (Even Temkin 2017, Thm. 2.5.2, requires a height-one valuation ring and yields an *alteration* after finite extension.)
2. **Inseparable base change / inseparable residue extensions:** In equal characteristic $p > 0$, Theorem A explicitly allows $D/F$ to be **inseparable** ($t^{1/p^e}$). Even if one restricts to *separable* extensions $D/K_1$, Proposition 2.1(3) does **not** force $k_{w_0}(D)/F_0$ to be separable: for any $\pi \in \mathfrak{m}_{w_0}(K_1) \setminus \{0\}$, the separable polynomial $Y^p - \pi Y - t \in K_1[Y]$ reduces mod $\mathfrak{m}_{w_0}$ to $Y^p - t$, generating the purely inseparable residue extension $F_0(t^{1/p})/F_0$!

### Structural Takeaway
Region 4 is now isolated with surgical precision: it is **bad reduction of a smooth projective surface over the non-noetherian, defectless, divisible-value-group valuation ring $\mathcal{O}_{w_0}(K_1)$** whose residue field $F_0 \models \text{(A1)–(A4)}$ is imperfect of $p$-degree $1$ (with $p$-basis $\{t\}$). Any attack on Region 4 — and hence on Pillar 1 / $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — must confront **inseparable residue degeneration** over $\mathcal{O}_{w_0}(K_1)$ without adjoining $t^{1/p^e}$.
