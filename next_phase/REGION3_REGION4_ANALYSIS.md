# Region 3 & Region 4 Analysis — Pillar 1 at Dimension 2

*Status: working analysis, 2026-12-08, **corrected the same day** (see [`SELF_AUDIT_2026-12-08.md`](SELF_AUDIT_2026-12-08.md)). It follows up the four-region decomposition in `DIM2_FRONTIER_EXPLORATION.md`. It probes **Region 3** (value-group jump) and **Region 4** (bad reduction over the divisible-value-group coarsening $\mathcal{O}_{w_0}(K_1)$), including a direct check of `res-semistable-reduction-2026-12-08.pdf`.*

> [!WARNING]
> **Corrections (2026-12-08).**
> 1. Prop 1.1 originally cited Kuhlmann's theorem wrongly. It also used the false step "every algebraic extension of a defectless field is defectless", which holds only for *finite* extensions. Defectlessness of $A$ itself is now an open hypothesis **AM-1**.
> 2. Example 1.3 is only a **candidate** counterexample to PU-1.
> 3. Prop 1.2 is a **sketch**, conditional on AM-1 + PU-1 + `T3`.

---

## 0. Executive Summary

- **Region 3 (value-group jump, $\gamma_* = v(u_2) \in \Gamma_{K_2} \setminus \mathbb{Q}\Gamma_{K_1}$):**
  1. **Defectlessness, proved part.** $K_1(u_2)/K_1$ is an **Abhyankar** extension ($\operatorname{trdeg} = 1 = \operatorname{rr}(\Gamma_{K_1(u_2)}/\Gamma_{K_1})$) of the defectless field $K_1$. So by **Kuhlmann's Generalized Stability Theorem** (F.-V. Kuhlmann, *Elimination of ramification I: the generalized stability theorem*, Trans. AMS 362 (2010) 5697–5727), $K_1(u_2)^h$ and every **finite** extension of it are defectless. Whether $A = K_1(u_2)^{\mathrm{alg}} \cap K_2$ (possibly infinite over $K_1(u_2)^h$) is defectless/algebraically maximal is **open (AM-1)**.
  2. **Conditional closure of Region 3 Case A (smooth reduction $q \in \mathcal{C}_s$), sketch.** Assume AM-1, and that $\Gamma_A$ is pure in $\Gamma_{K_2}$ (`PU-1`). Then the proof of `DS-1` Thm 2.1 gives an algebraic witness $x_A \in A \cap D_q$, and $(p_A, x_A)$ lies on a 1-dimensional curve over $K_1$. **Theorem S1 + `T3`** ($\mathcal{H}_1^{\mathrm{plain,cof}}$) would then give a $K_1$-point, which lifts via Hensel. The guard/moduli transfer step is not written out in detail.
  3. **Candidate PU-1 failure.** Take $u_2 = z_2^p + t w_2^p \in K_2$ with $v(z_2) = \gamma_0 \notin \mathbb{Q}\Gamma_{K_1}$, $v(w_2) > \gamma_0$, and $z_2, w_2$ algebraically independent over $K_1$. Then $z_2 \notin A$. **But** $\gamma_0$ could still lie in $\Gamma_A$ via *other* algebraic elements (e.g. roots in $K_2$ of $Y^p - sY - u_2$). So this is not yet a counterexample: one needs an explicit $K_2$ in which no element of $A$ has value $\gamma_0$.

- **Region 4 (bad reduction over the coarsening ring $\mathcal{O}_{w_0}(K_1)$):**
  1. **Divisibility & zero ramification (proved):** For any proper convex subgroup $\Delta_0 \subsetneq \Gamma_{K_1}$ containing $v(t) = 1$, the quotient $\Gamma_{K_1}/\Delta_0$ is **divisible**, and $(K_1, w_0)$ is **henselian and defectless**. Therefore, for **every** finite extension $D/K_1$,
     $$e_{w_0}(D/K_1) \;=\; 1 \qquad\text{and}\qquad [D : K_1] \;=\; f_{w_0}(D/K_1) \;=\; [k_{w_0}(D) : F_0].$$
  2. **Check of `res-semistable-reduction-2026-12-08.pdf` (read directly):**
     - **Theorem A** (Semistable modification over a DVR) requires a **DVR** base $\mathcal{O}$ (rank 1, discrete value group $\mathbb{Z}$), NOT the non-noetherian divisible-value-group ring $\mathcal{O}_{w_0}(K_1)$.
     - Even over a DVR in equal characteristic $p > 0$, Theorem A explicitly requires a finite extension $D/F$ that **may be inseparable** (specifically $t^{1/p^e}$), which produces a point in $\widetilde{Y}(K_1(t^{1/p^e}))$, not $\widetilde{Y}(K_1)$.
  3. **Exact irreducible core of Region 4:** Even though $e_{w_0}(D/K_1) = 1$ for every finite extension $D/K_1$, a *separable* extension $D/K_1$ (e.g. $y^p - \pi y = t$ with $w_0(\pi) > 0$) can still have **purely inseparable residue extension** $F_0(t^{1/p})/F_0$. Thus bad reduction over $\mathcal{O}_{w_0}(K_1)$ cannot be resolved over $K_1$ by known semistable reduction theorems without either inseparable base change or a new char-$p$ relative uniformization theorem.

---

## 1. Region 3: Abhyankar Defectlessness, Conditional Closure, and the `PU-1` Obstruction

### Proposition 1.1 (Defectlessness in Region 3, corrected)
Let $K_1 \subseteq K_2 \models \text{(A1)}$ and let $u_2 \in K_2$ satisfy $v(u_2) = \gamma_* \in \Gamma_{K_2} \setminus \mathbb{Q}\Gamma_{K_1}$. Let $A := K_1(u_2)^{\mathrm{alg}} \cap K_2$. Then:
1. $K_1(u_2)^h$ is defectless, and so is every **finite** extension $A_0 \subseteq A$ of $K_1(u_2)^h$. These fields are henselian with residue field $\mathbb{F}_p$.
2. $A$ is henselian with $k_A = \mathbb{F}_p$, and $\Gamma_{K_2}/\Gamma_A$ has no $\ell$-torsion for $\ell \neq p$.

*Proof.*
(1) $(K_1, v)$ is defectless by (A1). $K_1(u_2)/K_1$ has $\operatorname{trdeg} = 1 = \operatorname{rr}(\Gamma_{K_1(u_2)}/\Gamma_{K_1})$, so it has no transcendence defect. Kuhlmann's Generalized Stability Theorem (Trans. AMS 362 (2010) 5697–5727) then makes $K_1(u_2)$ defectless, and hence also $K_1(u_2)^h$. A finite extension of a henselian defectless field is defectless (multiplicativity of $e f$ in towers).
(2) $A$ is henselian because it is relatively algebraically closed in the henselian field $K_2$. For $\ell \neq p$: suppose $\ell\gamma = v(a)$ with $a \in A$ and $\gamma = v(b)$, $b \in K_2$. Write $b^\ell = a c (1 + m)$ with $c \in \mathbb{F}_p^\times$ and $v(m) > 0$. By Hensel, $1 + m = u^\ell$ for some $u \in K_2$. Then $(b/u)^\ell = ac \in A$, so $b/u \in A$, and $\gamma \in \Gamma_A$. $\blacksquare$

> [!CAUTION]
> The first version claimed $A$ itself is defectless, via "every algebraic extension of a defectless field is defectless". That step is **false** for infinite algebraic extensions, and $A$ may be infinite over $K_1(u_2)^h$. **AM-1 (open):** is $A$ algebraically maximal?

### Proposition 1.2 (Conditional closure of Region 3 Case A — SKETCH, conditional on AM-1 + PU-1 + `T3`)
Work in the setup of `DIM2_FRONTIER_EXPLORATION.md` §2:
- $\tilde{\pi} : \widetilde{Y} \to \mathbb{P}^1_{K_1}$ is smooth projective, and $p_A = c_0 + u_2$ is in Region 3;
- $y_2 \in C_{p_A}(K_2)$ reduces to a smooth point $q \in \mathcal{C}_s(k_{A'})$ of the stable model $\mathcal{C}$ of $C_{p_A}$ over $\mathcal{O}_{A'}$.

Suppose (AM-1) $A$ is algebraically maximal and (PU-1) $\Gamma_{K_2}/\Gamma_A$ is $p$-torsion-free. Then $\widetilde{Y}(K_1) \neq \emptyset$ should follow from `T3` ($\mathcal{H}_1^{\mathrm{plain,cof}}$).

*Proof sketch.*
1. The proof of `DS-1` Thm 2.1 needs exactly three things: algebraic maximality of the small field, purity of its value group, and equal residue fields. Under AM-1 + PU-1 + Prop 1.1(2) it runs verbatim for $A \subseteq K_2$. So for an algebraic centre $\alpha$ of the $H$-stable residue disc $D_q$, $\delta_A(\alpha) = \delta_{K_2}(\alpha) > r$, which gives $x_A \in A \cap D_q$.
2. $x_A \in A$ means $\operatorname{trdeg}(K_1(p_A, x_A)/K_1) = 1$. So $(p_A, x_A)$ is a $K_2$-point of a 1-dimensional curve $\Gamma_A / K_1$ (take the smooth locus of the Zariski closure and use Lemma S1.1).
3. "Same moduli reduction" and "$x \in D_q$" must be expressed as finitely many valuation guards on $\Gamma_A$ that are uniform in $p$. **This step is not written out.** It needs the stable-model data to vary algebraically over an open subset of the moduli, which is plausible but unproved here.
4. Theorem S1 + `T3` then give a $K_1$-point satisfying the guards, and Hensel lifts it to $C_{p_K}(K_1)$. $\square$ (sketch)

### Example 1.3 (CANDIDATE failure of `PU-1` — not yet a counterexample)
Let $z_2, w_2 \in K_2$ be algebraically independent over $K_1$ with $v(z_2) = \gamma_0 \notin \mathbb{Q}\Gamma_{K_1}$ and $v(w_2) > \gamma_0$, and set
$$u_2 \;:=\; z_2^p + t w_2^p \;\in\; K_2.$$
Then $v(u_2) = p\gamma_0 \in \Gamma_A$. Also $z_2 \notin A$: if $z_2$ were algebraic over $K_1(u_2)$, then $w_2^p = (u_2 - z_2^p)/t$ would be too, contradicting $\operatorname{trdeg} = 2$. **However**, $\gamma_0 \notin \Gamma_A$ does **not** follow. Some *other* element of $A$ might have value $\gamma_0$, for instance a root in $K_2$ of $Y^p - sY - u_2$ for suitable $s \in K_1(u_2)$, or of $Y^p - u_2 c$ for $c$ with $v(c) = 0$. Turning this into a genuine counterexample needs an explicit $K_2 \models$ (A1) (e.g. a controlled henselian closure of $K_1(z_2, w_2)$ inside a saturated model) in which no element algebraic over $K_1(u_2)$ has value $\gamma_0$.

*Note (heuristic, not a proof):* In the concrete curve families examined by hand (tame conics, Artin–Schreier curves $Y^3 - a_0 Y = u + t X^3$), choosing a pure monomial $u_1 = \pi_{\gamma_1} \in K_1$ with $\gamma_1 \in p\Gamma_{K_1} \cap (\alpha, \beta)$ via **RS-1** supplies the $p$-th root $\pi_{\gamma_1/p} \in K_1$ directly and still closes Region 3. Turning this into a general proof for Region 3 (handling Cases B and C as well as `PU-1`) is a concrete, well-posed sub-problem.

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
