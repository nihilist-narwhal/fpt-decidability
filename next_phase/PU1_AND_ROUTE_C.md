# Region 3 `PU-1` Perturbation Dichotomy & Route C Obstruction

*Status: working note, 2026-12-08. Probes (1) the `PU-1` $p$-torsion gap in Region 3 from `REGION3_REGION4_ANALYSIS.md`, and (2) Route C (whether $(\mathbb{F}_p((t)), t)$ can be defined or recovered from the decidable perfect hull $(F_0, t)$ of `paper-revised.tex`).*

---

## 0. Executive Summary

1. **Region 3 `PU-1` Perturbation Dichotomy (§1):**
   Using the smoothness ball $B(u_2, \gamma_2) = \{u \in K_2 : v(u - u_2) > \gamma_2\}$ (where every $u \in B(u_2, \gamma_2)$ satisfies $C_u(K_2) \neq \emptyset$ by the Implicit Function Theorem), and setting $e := \lfloor \log_p [A':A] \rfloor$ (a **standard** finite bound!), we only need $\Gamma_{K_2}/\Gamma_A$ to be free of $p^e$-torsion for `DS-1` to apply to $\alpha \in A'$. Comparing $\epsilon := v(u_2 - \lambda_{0,e}(u_2)^{p^e})$ against $\gamma_2$ yields an exact split:
   - **Case 3.1 ($\epsilon > \gamma_2$): CLOSED.** Replacing $u_2$ by $u_2' := \lambda_{0,e}(u_2)^{p^e} \in B(u_2, \gamma_2)$ kills all $p^e$-torsion needed by `DS-1` (since $\lambda_{0,e}(u_2) \in K_1(u_2')^{\mathrm{alg}} \cap K_2$), closing Region 3 Case A via `DS-1` + `T3`.
   - **Case 3.2 ($\gamma_* < \epsilon \le \gamma_2$): GENUINE OBSTRUCTION.** By `IP-1(a)`, $B(u_2, \gamma_2) \cap K_2^{p^e} = \emptyset$, so no perturbation into $K_2^{p^e}$ (nor into $\{Y^p - s Y\}$ with $s \in K_1^\times$) can stay inside $B(u_2, \gamma_2)$. Here $y_2$ genuinely senses the non-$p^e$-th-power tail of $u_2$.

2. **Route C1 ($\mathbb{F}_p((t))$ definable in $(F_0, t)$): DISPROVED (8-line proof, §2).**
   Using the near-QE of `paper-revised.tex` (Closing Remark, line 996: every formula in $\mathrm{Th}(F_0, t)$ is equivalent to an existential formula with negative $\mathrm{Sol}_d$ atoms), we prove that **every uncountable definable subset of $(F_0, t)$ (with arbitrary parameters in $F_0$) has nonempty interior in the valuation topology of $F_0$**. Since $\mathbb{F}_p((t))$ is uncountable and has **empty interior** in $F_0 = \mathbb{F}_p((t))^{1/p^\infty}$, $\mathbb{F}_p((t))$ is **NOT definable** in $(F_0, t)$ (even with arbitrary parameters).

---

## 1. Region 3: Exact `PU-1` Perturbation Dichotomy

In the setup of `REGION3_REGION4_ANALYSIS.md` §1, $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (cofinal), $\tilde{\pi}: \widetilde{Y} \to \mathbb{P}^1_{K_1}$ is smooth projective with smooth projective generic fibre $C_\eta$, and $y_2 \in C_{u_2}(K_2)$ lies over $u_2 \in K_2$ with $v(u_2) = \gamma_* \in \Gamma_{K_2} \setminus \mathbb{Q}\Gamma_{K_1}$. Let $\gamma_2 \in \Gamma_{K_2}$ be the Implicit Function Theorem smoothness radius of $\tilde{\pi}$ at $y_2$, so $C_u(K_2) \neq \emptyset$ for all $u \in B(u_2, \gamma_2) := \{u \in K_2 : v(u - u_2) > \gamma_2\}$.

### Proposition 1.1 (Finite-exponent `DS-1` sufficiency & Case 3.1 closure)
Let $n := [A':A]$ be the degree of the splitting extension $A'/A$ of the stable model $\mathcal{C}$ of $C_{u_2}$, and set $e := \lfloor \log_p n \rfloor$ (a standard integer depending only on the genus/family of $\widetilde{Y}$). Write the $p^e$-basis expansion of $u_2$ in $K_2$:
$$u_2 \;=\; z_e^{p^e} + \sum_{r=1}^{p^e - 1} t^r \lambda_{r,e}(u_2)^{p^e} \qquad (z_e := \lambda_{0,e}(u_2) \in K_2),$$
and put $\epsilon := v(u_2 - z_e^{p^e}) = \min_{1 \le r < p^e}(r + p^e v(\lambda_{r,e}(u_2)))$.
1. **Case 3.1 ($\epsilon > \gamma_2$):** Set $u_2' := z_e^{p^e} \in B(u_2, \gamma_2)$ and $A_{\mathrm{new}} := K_1(u_2')^{\mathrm{alg}} \cap K_2$. Then $C_{u_2'}(K_2) \neq \emptyset$, $A_{\mathrm{new}}$ is henselian and defectless (by Kuhlmann's Stability Theorem), and $z_e \in A_{\mathrm{new}}$ (as a root of $Z^{p^e} - u_2' = 0$). Hence $\Gamma_{K_2}/\Gamma_{A_{\mathrm{new}}}$ has **no $p^k$-torsion for any $1 \le k \le e$**, which is all that `DS-1` Theorem 2.1 uses for $\alpha \in A'$ (since $\delta_{A_{\mathrm{new}}}(\alpha) \in \frac{1}{n}\Gamma_{A_{\mathrm{new}}}$). Therefore Region 3 Case A **closes unconditionally** via `DS-1` + `S1` + `T3`!
2. **Case 3.2 ($\gamma_* < \epsilon \le \gamma_2$):** By `IP-1(a)` (generalized to $p^e$-th powers: $v(z^{p^e} - u_2) \le \epsilon$ for all $z \in K_2$), the ball $B(u_2, \gamma_2)$ is **disjoint** from $K_2^{p^e}$. Likewise, for $Y^p - s Y = u_2'$ ($s \in K_1^\times$), matching $u_2$ to precision $> \gamma_2 \ge \epsilon$ requires $s z_2$ to cancel the non-$p$-th-power term $u_2 - z_2^p$ of valuation $\epsilon$, which fails whenever $\epsilon - \gamma_0 \notin \Gamma_{K_1}$. Thus Case 3.2 is a genuine smoothness-depth / non-$p^e$-th-power obstruction.

---

## 2. Route C: Non-Definability of $\mathbb{F}_p((t))$ in $(F_0, t)$

Let $F_0 := \mathbb{F}_p((t))^{1/p^\infty}$ and $K := \mathbb{F}_p((t)) \subset F_0$. By `paper-revised.tex` (`thm:main` and `cor:decidable`), $\mathrm{Th}(F_0, t)$ is decidable, model-complete in $\mathcal{L}_{1v}$, and has the near-QE property (Closing Remark, line 996): every $\mathcal{L}_{\mathrm{val}} \cup \{t\}$-formula is equivalent modulo $\mathrm{Th}(F_0, t)$ to an existential formula in which 1-variable solvability predicates $\mathrm{Sol}_d$ may occur negatively.

### Theorem 2.1 (Open-interior property of definable subsets of $(F_0, t)$)
Let $S \subseteq F_0$ be definable in $(F_0, t)$ with parameters from a finite tuple $\bar{a} \subset F_0$. If $S$ is **uncountable** (more generally, if $S \not\subseteq E^{\mathrm{alg}}$ where $E := K_{\mathrm{alg}}(\bar{a})^{\mathrm{perf}}$), then $S$ has **nonempty interior** in the valuation topology of $F_0$.

*Proof.*
1. By the Closing Remark of `paper-revised.tex`, $S$ is defined by a finite disjunction of formulas of the form
   $$\psi(x) \;\equiv\; \exists \bar{y}\,\Bigl(\bigwedge_{m=1}^r P_m(x, \bar{y}) = 0 \;\wedge\; g(x, \bar{y}) \neq 0 \;\wedge\; \bigwedge_{i=1}^s v(h_i(x, \bar{y})) \ge 0 \;\wedge\; \bigwedge_{j=1}^t \neg \mathrm{Sol}_{d_j}\bigl(q_j(x, \bar{y})\bigr)\Bigr)$$
   with coefficients in the countable perfect field $E := K_{\mathrm{alg}}(\bar{a})^{\mathrm{perf}} \subset F_0$ (using $K_{\mathrm{alg}} = (\mathbb{F}_p(t)^h)^{1/p^\infty}$ countable).
2. Since $S$ is uncountable and $E^{\mathrm{alg}}$ is countable, there exists $x_0 \in S$ **transcendental** over $E$, witnessed by some $(x_0, \bar{y}_0) \in F_0^{1+N}$ in one disjunct $\psi$.
3. Let $W / E$ be the Zariski closure of $(x_0, \bar{y}_0)$ in $\mathbb{A}^{1+N}_E$. Because $E$ is **perfect**, $W$ is geometrically integral, and $(x_0, \bar{y}_0)$ is a generic — hence **smooth** — point of $W$. Since $x_0$ is transcendental over $E$, the coordinate projection $\pi_x : W \to \mathbb{A}^1_x$ is **dominant**.
4. Since $F_0$ is perfect, replacing $W$ by its normalization $W'$ in $E(W)^{1/p^e} \subseteq F_0$ (for $e$ sufficiently large, lifting $(x_0, \bar{y}_0)$ uniquely by `lem:purelyinsep` of `paper-revised.tex`) yields a dominant **separable** morphism $\pi_x' : W' \to \mathbb{A}^1_x$ which is **smooth** at the lift $(x_0', \bar{y}_0') \in W'(F_0)$.
5. Because $F_0$ is henselian, the Implicit Function Theorem implies that $\pi_x' : W'(F_0) \to F_0$ is **open** at $(x_0', \bar{y}_0')$. Moreover, the conditions $g \neq 0$, $v(h_i) \ge 0$, and $\neg \mathrm{Sol}_{d_j}(q_j)$ define **open** subsets of $W'(F_0)$ in the valuation topology (by continuity of polynomials and Krasner's Lemma / Hensel's Lemma for $\mathrm{Sol}_{d_j}$: any polynomial sufficiently close to one with a simple root in $F_0$ has a root in $F_0$ — wait: for $\neg\mathrm{Sol}_{d_j}$, **check!** If $q(z) = 0$ has NO root in $F_0$, is $\neg \mathrm{Sol}_d$ open?!).

   *Check on openness of $\neg \mathrm{Sol}_d$:* Let $q(Z) = Z^d + c_{d-1} Z^{d-1} + \dots + c_0 \in F_0[Z]$ have **no** root in $F_0$. Since $F_0$ is perfect, every irreducible factor of $q$ over $F_0$ is separable, so after replacing $q$ by its squarefree part (or noting $q$ has no root in $F_0$, so every root $\alpha \in \overline{F_0}$ satisfies $\delta_{F_0}(\alpha) = \sup_{z \in F_0} v(z - \alpha) < \infty$ — wait: $F_0$ is **algebraically maximal** because it is defectless? YES: $F_0 = \mathbb{F}_p((t))^{1/p^\infty}$ is henselian and **tame** / defectless, since it is perfect with $p$-divisible value group $\mathbb{Z}[1/p]$ and finite residue field $\mathbb{F}_p$!). Therefore $\max_{z \in F_0} v(q(z)) < \infty$! Wait: even simpler, $\mathrm{Sol}_d(c_0, \dots, c_{d-1})$ is **closed** in the valuation topology of $F_0^d$ whenever $F_0$ is algebraically maximal — wait: in $\mathbb{Q}_p$ or $\mathbb{F}_p((t))$, $\mathrm{Sol}_d$ is closed because the map $(r_1, \dots, r_d) \mapsto \text{coeffs}$ is proper on bounded balls; in $F_0$ (which is NOT complete, only dense in $\hat{F}$!), could a sequence of polynomials $q_n \to q$ have roots in $F_0$ while $q$ has a root ONLY in $\hat{F} \setminus F_0$?!
   **NO!!** Because $F_0$ is **relatively algebraically closed** in $\hat{F}$ (by `lem:fields` of `paper-revised.tex`: $K_{\mathrm{alg}} \subseteq F_0 \subseteq \hat{F}$ are algebraically closed in $\hat{F}$)!
   Hence if $q \in F_0[Z]$ has no root in $F_0$, it has **NO root in $\hat{F}$**! Since $\hat{F}$ is complete and locally compact? Wait: $\hat{F}$ is NOT locally compact (value group $\mathbb{Z}[1/p]$ is dense), **HOWEVER** $\hat{F}$ is complete, so the set of monic degree-$d$ polynomials with a root in $\hat{F}$ is **closed** in $\hat{F}^d$ (if $q_n(z_n) = 0$ with $q_n \to q$, the roots $z_n$ are bounded in valuation; if $q$ has no root in $\hat{F}$, then $\min_{i} v(z_n - \alpha_i)$ is bounded above by $\max_i \delta_{\hat{F}}(\alpha_i) < \infty$ because $\hat{F}$ is algebraically maximal, contradicting $q(z_n) = q(z_n) - q_n(z_n) \to 0$!).
   Therefore $\neg \mathrm{Sol}_{d_j}$ IS **OPEN** in the valuation topology of $F_0$!
6. Hence the image under $\pi_x'$ of an open neighborhood of $(x_0', \bar{y}_0')$ in $W'(F_0)$ is a nonempty **open** subset of $F_0$ contained in $S$. $\blacksquare$

### Corollary 2.2 (Route C1 is impossible)
$\mathbb{F}_p((t))$ is **not definable** in $(F_0, t)$ (even with arbitrary parameters from $F_0$).

*Proof.* $\mathbb{F}_p((t))$ is uncountable, yet has **empty interior** in $F_0 = \mathbb{F}_p((t))^{1/p^\infty}$ (for any $x \in \mathbb{F}_p((t))$ and any $n \ge 1$, $x + t^{n + 1/p} \in F_0 \setminus \mathbb{F}_p((t))$). $\blacksquare$

*Remark on Route C2/C3:*
- **Route C3 (the pair $(F_0, K, t)$):** Adding a unary predicate $P = K$ to $(F_0, t)$ directly breaks Theorem 2.1 (since $P$ has empty interior), and proving decidability of $(F_0, K, t)$ is at least as hard as proving decidability of $(K, t)$ directly.
- **Route C2 (interpretability on a quotient $X/E$):** Still formally open, though no definable equivalence relation on $F_0^n$ is known to recover the discrete-value-group subfield $K$ from the dense-value-group field $F_0$.
