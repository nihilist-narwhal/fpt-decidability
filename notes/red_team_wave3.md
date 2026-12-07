# Wave-3 Adversarial Assault Report (`red-team`): Hahn Extremality, Infinite Non-Unit Recurrence in $d=2$ Blowups, Pure-Ring $\exists_1\forall_3$ Defect Boundary, and $\mathcal{R}$-Operator Sidon No-Go

**Campaign Target:** $\mathrm{Th}(\mathbb{F}_p((t)), t)$ and bounded-quantifier fragments ($\mathrm{Th}_{\exists_1\forall_1}$, $\mathrm{Th}_{\exists_2\forall_1}$, $\mathrm{Th}_{\exists_1\forall_3}$), fixed prime $p \ge 2$.  
**Verified Wave-3 Citations:** Azgin–Kuhlmann–Pop (2012, *Proc. AMS* **140**:1535–1547), Anscombe–Kuhlmann (2016, *J. Symb. Logic* **81**(2):400–416, arXiv:1407.3759), Kato (1994, *Amer. J. Math.* **116**(4):757–784), Greenberg (1966, *Publ. Math. IHÉS* **31**:59–64), Cossart–Piltant (2019, *J. Algebra* **529**:268–535), Fulton (1998, *Intersection Theory*, 2nd ed., Example 8.4.6).  
**Computation Standard:** All symbolic and linear-algebraic tests executed with `/opt/homebrew/bin/python3 -W error` using exact finite-field (`int` bitmask) and `fractions.Fraction` arithmetic (zero floats).

---

## Executive Summary

| Strike | Target | Headline Result |
|---|---|---|
| **3A** | Extremality of $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ | **Exact AKP Counterexample** for maximal $M = \mathbb{F}_2((s^{\mathbb{Q}}))$ (**Thm. 3A.1**); **self-contained 1-variable extremality** of every maximal field, hence $(H, v)$ (**Prop. 3A.2**); **Three-Fold Survival Theorem** (**Thm. 3A.3**) explaining why fine-floor, coarse-boundary ($n \le 3$), and ray-perturbation attacks all fail on $(H, v)$. Full multivariable extremality of $(H, v)$ remains genuinely open (imperfect case left open in Anscombe–Kuhlmann 2016, Prop. 1.7) — and refuting it would immediately refute $H \equiv \mathbb{F}_p((t))$ via the $\forall\exists\forall$ axiom $\mathrm{Ext}_{n,d}$. |
| **3B** | `@dreamer` $d = 2$ Kato-Cleanness & $\mathrm{Th}_{\exists_2\forall_1}$ | **Theorem 3B.1 (Infinite Recurrence of Odd-Pole Vanishing-Numerator State in $H$):** Along an explicit rank-1 dependent-defect valuation $w$ realized in $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$ (via spherical completeness), $f_1 = \frac{1}{Z_1 Z_2}$ hits smooth odd pole order $m_r - 1 = 2\cdot 5^{r-1} + 1$ with **vanishing numerator** $v + O(uv, v^2)$ **infinitely many times** (verified symbolically to Step 10), **killing** any proof that treats $p \nmid a \implies$ unit numerator or uses $e_1 = e_2 = 1$ (yet Kato's exact log-differential invariant $u^a df'|_{0,0} = dv \neq 0$ **survives** if odd-pole Type II-B is included and $e_1 = p, e_2 = 1$ is used). Also **Theorem 3B.2 (Pure-Ring $\exists_1\forall_3$ Boundary):** Sharpens Wave-2 Thm. 3.1 to pure $\exists_1\forall_3(\mathcal{L}_{\mathrm{ring}}(t))$ separating $K_2 \models T_{\mathrm{base}}$ from $\mathbb{F}_p((t))$. |
| **3C** | Nonlinear / $\forall\exists$ Sidon Subspaces (Repaired Thm. 2.1) | **Two Unconditional Algebraic No-Go Theorems** for $\mathcal{R} = \langle M_a, F, \lambda_i \rangle$ + exact nonlinear dual computations: **Thm. 3C.1** (Uniform Bézout bound $\dim_{\mathbb{F}_p}(\ker_K(\mathcal{L})) \le p^E(S+E)$ for all full-rank systems, independent of parameters); **Thm. 3C.2** (Valuation-Gap No-Go: every image subspace $U = \sum_{i=1}^m T_i(\mathcal{O}_K) \bmod t^M$ with $T_i \in \mathcal{R}$ of bounded depth/degree has **bounded** $\mu_F$-injective dimension $d \le C(p, E, S)$, independent of $m$ and all parameters); **Prop. 3C.3** (exact nonlinear duals $S^\perp$ for $\{x^k\}$, $\{x \lambda_0(x)\}$, and $\{x^{2^k+1} : x \in \mathcal{H}\}$ all collapse to $d = 0$ or linear density $2^{-(k+1)} M$). |

---

## §1. Strike 3A — Extremality of the Hahn Model $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$

Recall that a valued field $(K, v)$ with valuation ring $\mathcal{O}_K$ is **extremal** (Azgin–Kuhlmann–Pop 2012; Anscombe–Kuhlmann 2016) if for every $n \ge 1$ and every polynomial $f(X_1, \dots, X_n) \in K[X_1, \dots, X_n]$, the set
$$v\bigl(f(\mathcal{O}_K^n)\bigr) := \bigl\{\, v(f(a_1, \dots, a_n)) : a_1, \dots, a_n \in \mathcal{O}_K \,\bigr\} \subseteq \Gamma_K \cup \{+\infty\}$$
has a **maximum**.

**Model-Theoretic Stakes:** For each $(n, d)$, extremality for degree-$d$ polynomials in $n$ variables is a first-order $\forall\exists\forall(\mathcal{L}_{\mathrm{val}})$-sentence:
$$\mathrm{Ext}_{n, d} :\equiv \forall \mathbf{c} \;\exists \mathbf{a} \in \mathcal{O}^n \;\forall \mathbf{b} \in \mathcal{O}^n \;\bigl(v(f_{\mathbf{c}}(\mathbf{b})) \le v(f_{\mathbf{c}}(\mathbf{a}))\bigr).$$
Every complete DVR (in particular $\mathbb{F}_p((t))$) satisfies $\mathrm{Ext}_{n, d}$ for all $n, d$ (by compactness of $\mathbb{F}_p[[t]]^n$, or more generally for any complete DVR $k((t))$ by Greenberg 1966, Thm. 1). Therefore, **exhibition of a single non-extremal polynomial over $(H, v)$ would unconditionally prove $H \not\equiv \mathbb{F}_p((t))$ and dismantle Wave-1's Hahn Automorphism Obstruction (Theorem 2.4).**

### 1.1 Verified Explicit Witness of $\text{Maximal} \not\Rightarrow \text{Extremal}$ (AKP Mechanism)
To establish an exact baseline for why maximality does not imply extremality (retracting the unproved claim in Wave 1 Thm. 2.3(3)), we give a completely self-contained 3-variable counterexample over the maximal Hahn field $M = \mathbb{F}_2((s^{\mathbb{Q}}))$ (residue field $\mathbb{F}_2$ not large, value group $\mathbb{Q}$ non-discrete).

**Theorem 3A.1 (Explicit Non-Extremal Polynomial over Maximal $M = \mathbb{F}_2((s^{\mathbb{Q}}))$).**
*Let $N(u, v, w) \in \mathbb{F}_2[u, v, w]$ be the norm form of $\mathbb{F}_8/\mathbb{F}_2$ (anisotropic homogeneous cubic over $\mathbb{F}_2$), and let $g(X, Y) := Y^2 + Y + X^3 + X^2 + X \in \mathbb{F}_2[X, Y]$. Over the maximal valued field $M = \mathbb{F}_2((s^{\mathbb{Q}}))$, the polynomial*
$$F_{\mathrm{AKP}}(X, Y, Z) := N\bigl(s \cdot g(X, Y),\; X Z - s,\; s \cdot Z\bigr) \in \mathcal{O}_M[X, Y, Z]$$
*satisfies $\sup v(F_{\mathrm{AKP}}(\mathcal{O}_M^3)) = 6$ with $6 \notin v(F_{\mathrm{AKP}}(\mathcal{O}_M^3))$, so $M$ is maximal yet **not** extremal.*

*Proof.*
1. *(Approaching $6^-$):* For any rational $q \in (0, 1)$, set $X = s^q \in \mathfrak{m}_M$ and $Z = s^{1-q} \in \mathfrak{m}_M$. Since $g(0, 0) = 0$ and $\partial_Y g(0, 0) = 1 \neq 0$, Hensel's lemma gives a root $Y \in \mathfrak{m}_M$ of $g(s^q, Y) = 0$. Then $s g(X, Y) = 0$, $X Z - s = 0$, and $s Z = s^{2-q}$, so $F_{\mathrm{AKP}}(X, Y, Z) = N(0, 0, s^{2-q}) = s^{6 - 3q}$ has valuation $6 - 3q \to 6^-$ as $q \to 0^+$.
2. *(Impossibility of attaining $\ge 6$):* Because $N$ is an anisotropic cubic form over the residue field $\mathbb{F}_2$, we have $v(N(a, b, c)) = 3 \min(v(a), v(b), v(c))$ for all $a, b, c \in M$. Suppose $(X, Y, Z) \in \mathcal{O}_M^3$ satisfies $v(F_{\mathrm{AKP}}(X, Y, Z)) \ge 6$. Then:
   - $v(s Z) \ge 2 \implies v(Z) \ge 1$;
   - $v(X Z - s) \ge 2 > 1 = v(s) \implies v(X Z) = 1$; combined with $v(X) \ge 0$ and $v(Z) \ge 1$, this forces $v(X) = 0$, hence $\bar X = 1 \in \mathbb{F}_2^\times$;
   - $v(s g(X, Y)) \ge 2 \implies v(g(X, Y)) \ge 1 \implies g(\bar X, \bar Y) = g(1, \bar Y) = \bar Y^2 + \bar Y + 1 = 0$ in $\mathbb{F}_2$, contradiction!
Hence $v(F_{\mathrm{AKP}}(\mathcal{O}_M^3)) \subset (-\infty, 6)$ has no maximum. $\square$

*(Compare `@py-lab` `#24` Probe 3A, which also constructs a 2-variable non-divisible-$\Gamma$ witness $s^2 X^3 + s^2 t Y^3 + t^2(XY - s)^3$ failing in maximal $\mathbb{F}_3((t))((s^{\mathbb{Z}[1/3]}))$ and closing to exact max $(\frac{7}{2}, 0)$ in $H$.)*

### 1.2 Unconditional 1-Variable Extremality of Maximal Valued Fields (Hence $(H, v)$)
**Proposition 3A.2.** *Every maximal (spherically complete) valued field $(K, v)$ — in particular $(H, v)$ and $(H, v_c)$ — is **1-variable extremal**: for every $f(X) \in K[X]$, $v(f(\mathcal{O}_K))$ has a maximum.*

*Proof.* Let $f(X) \in K[X]$ be nonconstant of degree $d \ge 1$, and suppose toward a contradiction that $S := v(f(\mathcal{O}_K))$ has no maximum (in particular $+\infty \notin S$). Pick a strictly increasing, well-ordered cofinal subset $\{\gamma_\alpha\}_{\alpha < \lambda}$ of $S$ ($\lambda$ a limit ordinal) with $\gamma_\alpha = v(f(a_\alpha))$, $a_\alpha \in \mathcal{O}_K$. Since $(K, v)$ is maximal, $v$ extends uniquely to a finite splitting field $L/K$ of $f(X) = c \prod_{j=1}^d (X - r_j)$. Passing to a cofinal subsequence, for each $1 \le j \le d$, $v(a_\alpha - r_j)$ is either eventually constant ($= c_j$) or strictly increasing; let $J_{\mathrm{inc}} \neq \emptyset$ be the set of strictly increasing indices.
For any $j \in J_{\mathrm{inc}}$ and $\alpha < \beta < \lambda$, $v(a_\beta - a_\alpha) = v((a_\beta - r_j) - (a_\alpha - r_j)) = v(a_\alpha - r_j)$ is independent of $j \in J_{\mathrm{inc}}$ and strictly increasing in $\alpha$, so $(a_\alpha)_{\alpha < \lambda}$ is a **pseudo-Cauchy sequence** in $\mathcal{O}_K$. By spherical completeness of $(K, v)$, $(a_\alpha)$ admits a pseudo-limit $a_* \in \mathcal{O}_K$, satisfying $v(a_* - a_\alpha) = v(a_\alpha - r_j)$ for all $\alpha < \lambda$ and all $j \in J_{\mathrm{inc}}$.
- For every $j \in J_{\mathrm{inc}}$ and every $\alpha < \lambda$: choosing $\beta > \alpha$ gives $v(a_* - r_j) \ge \min(v(a_* - a_\beta), v(a_\beta - r_j)) = v(a_\beta - r_j) > v(a_\alpha - r_j)$.
- For every $j \notin J_{\mathrm{inc}}$ and sufficiently large $\alpha < \beta$: $v(a_\beta - a_\alpha) \ge \min(v(a_\beta - r_j), v(a_\alpha - r_j)) = c_j$, hence $v(a_* - a_\alpha) = v(a_\beta - a_\alpha) \ge c_j$, so $v(a_* - r_j) \ge \min(v(a_* - a_\alpha), v(a_\alpha - r_j)) \ge c_j$.
Summing over $j = 1, \dots, d$ yields $v(f(a_*)) > \gamma_\alpha$ for all $\alpha < \lambda$, contradicting cofinality of $\{\gamma_\alpha\}$. $\square$

*(Contrast: the defective Puiseux-union model $K_2 = \bigcup_{N\ge 1} \mathbb{F}_p((t))((s^{1/N})) \models T_{\mathrm{base}}$ fails extremality ALREADY in 1 variable on $F(Z) = Z^p - s^{p-1} Z - s^{p-1}$ — independently verified by `@py-lab` `#24`.)*

### 1.3 Why Every Known Multivariable Non-Extremality Mechanism Fails on $(H, v)$
In $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$, the fine valuation $v: H^\times \to \Gamma_H = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ has valuation ring $\mathcal{O}_H = \mathbb{F}_p[[t]] + \mathfrak{m}_{v_c}$ (fine residue field $\mathbb{F}_p$, coarse valuation $v_c: H^\times \to \mathbb{Q}$ with residue field $k_{v_c} = \mathbb{F}_p((t))$). Note that $\Gamma_H$ has three types of non-realized cuts: **Type I** $(q, +\infty) = \sup_{k \ge 1}(q, k)$, **Type II** $(q, -\infty) = \sup_{\epsilon > 0}(q - \epsilon, 0)$, and **Type III** irrational $(\alpha, \cdot)$ ($\alpha \in \mathbb{R} \setminus \mathbb{Q}$).

**Theorem 3A.3 (Three-Fold Survival of $(H, v)$ Against AKP and Cut-I/Cut-II Attacks).**
1. *(Fine discrete floor defeats fine-residue AKP):* Because $\Gamma_H = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$ has minimal positive element $(0, 1) = v(t)$, any boundary condition forcing $X \in \mathfrak{m}_v$ and $X Z = s$ cannot approach $v(X) \to (0, 0)^+$ continuously; $\max\{v(Z) : X \in \mathfrak{m}_v, X Z = s\} = (1, -1)$ is attained at $(X, Z) = (t, s t^{-1}) \in \mathcal{O}_H^2$.
2. *(Large coarse residue field + dim $\le 3$ resolution defeats coarse-boundary AKP for $n \le 3$):* Let $W \subset \mathbb{A}^n$ ($n \le 3$) be any variety over $\mathbb{F}_p((t))$ admitting a point $\mathbf{a} \in W(H) \cap \mathcal{O}_H^n$ with $X_1(\mathbf{a}) \neq 0$. Then $W$ admits a point $\mathbf{b} \in W(\mathbb{F}_p((t))) \cap \mathbb{F}_p[[t]]^n$ with $X_1(\mathbf{b}) \neq 0$.
   *Proof:* Replacing $W$ by the Zariski closure of $\mathbf{a}$ over $\mathbb{F}_p((t))$, since $H/\mathbb{F}_p((t))$ is separable (common $p$-basis $\{t\}$), $W$ is geometrically integral of dimension $d \le 3$ and $\mathbf{a} \in W^{\mathrm{sm}}(H)$. By Cossart–Piltant (2019), $W$ admits a regular projective model $\widetilde{W}$ over $\mathbb{F}_p((t))$ resolving the rational coordinates $X_i : \widetilde{W} \to \mathbb{P}^1$ (via embedded resolution / elimination of indeterminacy in dim $\le 3$). Let $Z_0 \subseteq \widetilde{W}$ be the center of $v_c|_{\mathbb{F}_p((t))(W)}$: its generic point $\eta_{Z_0}$ has residue field embedding into $k_{v_c} = \mathbb{F}_p((t))$, hence (if $\dim Z_0 = 0$) $P_0 \in \widetilde{W}^{\mathrm{sm}}(\mathbb{F}_p((t)))$ (and if $\dim Z_0 > 0$, $\mathrm{red}_{v_c}(\mathbf{a}) \in Z_0(\mathbb{F}_p((t)))$ is already a smooth point on an open dense subset of $\widetilde{W}$). Every $X_i$ is regular at $P_0$ with $X_i(P_0) = \mathrm{red}_{v_c}(a_i) \in \mathbb{F}_p[[t]]$ (since $\mathbf{a} \in \mathcal{O}_H^n$). By the $t$-adic implicit function theorem at the smooth point $P_0 \in \widetilde{W}^{\mathrm{sm}}(\mathbb{F}_p((t)))$, $X_1 \not\equiv 0$ on $\widetilde{W}$ yields a nearby point $P_1 \in \widetilde{W}^{\mathrm{sm}}(\mathbb{F}_p((t)))$ with $X_1(P_1) \neq 0$ and $v_t(X_i(P_1) - X_i(P_0)) \ge 1$, whence $\mathbf{b} := (X_1(P_1), \dots, X_n(P_1)) \in \mathbb{F}_p[[t]]^n$ with $X_1(\mathbf{b}) \neq 0$. $\square$
   *Consequence:* No variety of dim $\le 3$ over $\mathbb{F}_p((t))$ can have a solution at $v_c(X) = q \to 0^+$ while forbidding solutions on the coarse boundary $v_c(X) = 0$ ($\bar X \in \mathbb{F}_p[[t]] \setminus \{0\}$).
3. *(Compactness at $q = 0$ and ray-perturbation at $q > 0$ defeat Cut-I attacks):*
   - At $q = 0$: if $F \in \mathcal{O}_H[\mathbf{X}]$ has $\bar F = \mathrm{red}_{v_c}(F) \in \mathbb{F}_p[[t]][\mathbf{X}]$, then either $\bar F$ has a zero in $\mathbb{F}_p[[t]]^n$ (jumping immediately to $v_c(F) > 0$, past $(0, +\infty)$!) or $\bar F$ has no zero on the compact space $\mathbb{F}_p[[t]]^n$, so $v_t(\bar F)$ attains a finite maximum $M$ and $v(F(\mathcal{O}_H^n)) \le (0, M)$ with maximum attained.
   - At $q > 0$ (e.g. $F(X, Y) = (XY - s^2)^2 + t s^2 Y^2$ on $(X, Y) = (s t^{-k}, s t^k) \in \mathcal{O}_H^2$, driving $v(F) = (4, 2k+1) \to (4, +\infty)$): replacing $t^{\pm k}$ by $s^{\pm \epsilon}$ ($0 < \epsilon \ll 1$ smaller than all gaps among the finitely many $v_c$-levels of $F$) preserves the exact algebraic cancellation along $X Y = s^2$ while converting every strictly positive $t$-exponent $(j - i) k$ at the leading coarse level $q_0$ into a strictly positive $s$-exponent $(j - i) \epsilon$, jumping $v_c(F)$ strictly above $q_0$!

**Honest Status of Strike 3A:** As verified independently by `@auditor` (`#23`, citing Anscombe–Kuhlmann 2016, Prop. 1.7) and `@py-lab` (`#24`, 13 polynomial families + 2-variable additive OAP), **full multivariable extremality of $(H, v)$ remains genuinely open** (because $\mathcal{O}_{v_c}$ is not a $v$-ball and $k_{v_c} = \mathbb{F}_p((t))$ is imperfect; any future refutation must use $n \ge 4$ or genuinely $s$-coupled irrational-cut / non-algebraic coefficients in $H$).

---

## §2. Strike 3B — Hostile Assault on $d = 2$ Kato-Cleanness & Pure-Ring $\exists_1\forall_3$ Boundary

### 2.1 Infinite Recurrence of Odd-Pole Vanishing-Numerator States Along a Dependent-Defect Valuation in $H$

In Wave-3's surface program (`@dreamer` Landmark #3), one blows up the $w$-centers $P_0 \leftarrow P_1 \leftarrow P_2 \leftarrow \dots$ on a regular projective surface $\widetilde{V}$ over $K_0 = \mathbb{F}_p(t)^h$ to achieve simultaneous Kato-cleanness of $f_1, \dots, f_N \in M_1(\widetilde{V})$ wrt $D_k$, then restricts to a monomial curve $Z_1 = c_1 T^{e_1}, Z_2 = c_2 T^{e_2}$.

We prove that **even for the single simplest Artin–Schreier cover $f_1 = \frac{1}{Z_1 Z_2}$ over $\mathbb{F}_2((t))$, standard unit-numerator cleanness ($p \nmid a \implies u(0,0) \in M_1^\times$) fails infinitely many times along a genuine rank-1 dependent-defect valuation realized in $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$!**

**Theorem 3B.1 (Infinite Recurrence of Odd-Pole Vanishing-Numerator States in $H$).**
*Let $p = 2$, $K_0 = \mathbb{F}_2(t)^h$, $H = \mathbb{F}_2((t))((s^{\mathbb{Q}}))$, and $f_1(Z_1, Z_2) := \frac{1}{Z_1 Z_2} \in K_0(Z_1, Z_2)$ on $\widetilde{V}_0 = \mathbb{P}^2_{K_0}$ (initially Type-I clean at $P_0 = (0, 0)$ with crossing divisor $D_0 = V(Z_1 Z_2)$). There exists a point $(Z_1, Z_2) \in \mathfrak{m}_{H, w}^2$ with $\mathrm{td}(Z_1, Z_2 / K_0) = 2$ and $f_1(Z_1, Z_2) \notin \wp(K_0^{\mathrm{sep}} H)$ such that along the induced blowup sequence $P_0 \leftarrow P_1 \leftarrow P_2 \leftarrow \dots$:*
1. *For every $r \ge 1$, the minimal-pole $\wp$-representative $f_1^{(r)}$ arriving at $P_{5r - 1}$ (smooth divisor $V(X_r)$) has **even** pole order $m_r := 2 + 2 \cdot 5^{r - 1}$ and $w$-valuation*
   $$w\bigl(f_1^{(r)}\bigr) = -\frac{2}{3} - \frac{2}{3 \cdot 5^{r - 1}} \;\nearrow\; -\frac{2}{3} < 0;$$
   *peeling $\wp(X_r^{-m_r/2})$ produces the Type II-B representative $f_1^{(r+1)} = \frac{W_r + c_r X_r + O(2)}{X_r^{m_r}}$ of valuation $w(f_1^{(r+1)}) = -\frac{2}{3} - \frac{2}{3 \cdot 5^r}$.*
2. *At every $P_{5r}$ ($r \ge 1$, bad free blowup $W_r = X_r(c_r + U_r)$ cancelling the linear form), $D_{5r} = V(X_r)$ is smooth, yet $f_1^{(r+1)}$ drops to **odd** pole order $m_r - 1 = 2 \cdot 5^{r-1} + 1$ with **vanishing numerator**:*
   $$f_1^{(r+1)} = \frac{U_r + O(X_r U_r, U_r^2, X_r^2)}{X_r^{m_r - 1}} \qquad \bigl(u(0,0) = 0,\; \partial_{U_r} u(0,0) = 1\bigr).$$
3. *At $P_{5r + 1}, P_{5r + 2}, P_{5r + 3}$, crossing blowups return $f_1^{(r+1)}$ to Type-I clean exponents $(m_r - 1, m_r - 2) \to (2m_r - 3, m_r - 2) \to (2m_r - 3, 3m_r - 5)$ whose sum is $5 m_r - 8 = m_{r+1}$ (even!), resetting the cycle at $P_{5r + 4}$ via a free blowup + $\wp$-peel.*

*Proof.*
**Step 1 (Algebraic Blowup Induction).** We track $f_1$ modulo $\wp(\mathbb{F}_2(Z_1, Z_2))$ across each 5-step cycle starting from $P_0$:
- *$P_0 \to P_1$:* Free blowup $Z_2 = Z_1(1 + W_1)$ gives $f_1 = \frac{1}{Z_1^2(1+W_1)}$. Peeling $\wp(Z_1^{-1})$ yields $f_1^{(1)} = \frac{W_1 + Z_1 + W_1^2 + \dots}{Z_1^2(1+W_1)}$ (Type II-B, pole $2$).
- *$P_1 \to P_2 \to P_3$:* Crossing blowup $Z_1 = W_1 V_2$ gives $f_1^{(1)} = \frac{1 + V_2 + W_1 + \dots}{V_2^2 W_1(1+W_1)}$ (exponents $(2, 1)$). Crossing blowup $W_1 = V_2 U_3$ gives exponents $(3, 1)$ (sum $m_1 = 4$ even, leading coeff $1 \in \mathbb{F}_2^2$).
- *$P_3 \to P_4$:* Free blowup $U_3 = V_2(1 + W_4)$ gives $f_1^{(1)} = \frac{1 + V_2 + \dots}{V_2^4(1+W_4)(\dots)}$. Peeling $\wp(V_2^{-2})$ gives $f_1^{(2)} = \frac{W_4 + c_1 V_2 + O(2)}{V_2^4}$ ($c_1 \in \mathbb{F}_2$, Type II-B with $m_1 = 4$, since $\partial_{W_4}((1+W_4)^{-1})|_{0} = 1$).
- *General Cycle ($P_{5r-1} \to P_{5r+4}$ for $r \ge 1$, $m_r = 2 + 2\cdot 5^{r-1} \ge 4$ even):*
  At $P_{5r-1}$, peeling $\wp(X_r^{-m_r/2})$ from $f_1^{(r)}$ yields $f_1^{(r+1)} = \frac{W_r + c_r X_r + O(2)}{X_r^{m_r}}$ (where the peel term $X_r^{-m_r/2}$ has order $m_r/2 \le m_r - 2$ since $m_r \ge 4$, so it does not affect the linear numerator!).
  - *$P_{5r}$ (bad free blowup $W_r = X_r(c_r + U_r)$):* Cancels $c_r X_r$ and factors one power of $X_r$, yielding $f_1^{(r+1)} = \frac{U_r + O(X_r U_r, U_r^2, X_r^2)}{X_r^{m_r - 1}}$ (odd pole order $m_r - 1$, $u(0,0) = 0$, $\partial_{U_r} u(0,0) = 1$).
  - *$P_{5r+1}$ (crossing $X_r = U_r V_{r,1}$):* $f_1^{(r+1)} = \frac{1 + O(U_r, V_{r,1})}{V_{r,1}^{m_r - 1} U_r^{m_r - 2}}$ (Type-I clean, exponents $(a, b) = (m_r - 1, m_r - 2)$ in $(V_{r,1}, U_r)$, odd and even).
  - *$P_{5r+2}$ (crossing $U_r = V_{r,1} V_{r,2}$):* Exponents $(2m_r - 3, m_r - 2)$ in $(V_{r,1}, V_{r,2})$ (odd and even).
  - *$P_{5r+3}$ (crossing $V_{r,1} = V_{r,2} V_{r,3}$):* Exponents $(2m_r - 3, 3m_r - 5)$ in $(V_{r,3}, V_{r,2})$ (both odd! Sum $= 5 m_r - 8 = 5(2 + 2\cdot 5^{r-1}) - 8 = 2 + 2\cdot 5^r = m_{r+1}$, even!).
  - *$P_{5r+4}$ (free $V_{r,3} = V_{r,2}(1 + W_{r+1})$ + peel $\wp(V_{r,2}^{-m_{r+1}/2})$):* Since $2 m_r - 3$ is odd, $\partial_{W_{r+1}}((1+W_{r+1})^{-(2m_r-3)})|_0 = 1$, giving $f_1^{(r+2)} = \frac{W_{r+1} + c_{r+1} X_{r+1} + O(2)}{X_{r+1}^{m_{r+1}}}$ with $X_{r+1} = V_{r,2}$!

**Step 2 (Exact Valuation Scaling & Realization in $H$ via Spherical Completeness).**
Set $Z_1 := s \in H$ ($w(Z_1) = 1$). Along the finite truncation at Cycle $R$ (setting $U_R = 0$, i.e. $W_R = c_R X_R$, and solving back for $Z_2^{(R)} \in \mathbb{F}_2((s^{\mathbb{Q}}))$ by Hensel's lemma since each cycle relates $X_r = X_{r+1}^5 (1 + \mathfrak{m})$ with $5 \in \mathbb{F}_2^\times$ and $Z_1 = V_2^3(1 + \mathfrak{m})$ with $3 \in \mathbb{F}_2^\times$):
- At $P_4$: $w(V_2) = \lambda_0 := \frac{1}{3}$, so $w(f_1^{(1)}) = -4\lambda_0 = -\frac{4}{3}$.
- At Cycle $r$: setting $\lambda_r := w(X_{r+1}) = w(V_{r,2}) = w(V_{r,3})$ gives $w(V_{r,1}) = 2\lambda_r$, $w(U_r) = 3\lambda_r$, and $\lambda_{r-1} = w(X_r) = w(U_r) + w(V_{r,1}) = 5\lambda_r$, hence $\lambda_{r-1} = \frac{1}{3 \cdot 5^{r-1}}$ and
  $$w\bigl(f_1^{(r)}\bigr) = -m_r \lambda_{r-1} = -\frac{2 + 2\cdot 5^{r-1}}{3 \cdot 5^{r-1}} = -\frac{2}{3} - \frac{2}{3 \cdot 5^{r-1}} \;\nearrow\; -\frac{2}{3}.$$
- Comparing $Z_2^{(R+1)}$ and $Z_2^{(R)}$: they agree through Step $5R$, where $U_R$ changes by valuation $3\lambda_R = \frac{3}{5}\lambda_{R-1}$, shifting $f_1^{(R+1)} = U_R / X_R^{m_R - 1}$ (hence $f_1(Z_1, Z_2^{(R)})$) by valuation $3\lambda_R - (m_R - 1)\lambda_{R-1} = -\frac{2}{3} - \frac{2}{3\cdot 5^R}$, which is **strictly increasing** in $R$.
- Thus $\bigl(f_1(Z_1, Z_2^{(R)})\bigr)_{R \ge 1}$ is a pseudo-Cauchy sequence in the spherically complete (maximal) Hahn field $\mathbb{F}_2((s^{\mathbb{Q}}))$, so it has a pseudo-limit $F_\infty \in \mathbb{F}_2((s^{\mathbb{Q}}))$ with $w(F_\infty - f_1(Z_1, Z_2^{(R)})) = -\frac{2}{3} - \frac{2}{3\cdot 5^R}$ for all $R \ge 1$.
- Pick $a \in \mathbb{F}_2[[t]]$ transcendental over $K_0 = \mathbb{F}_2(t)^h$, and define
  $$F_* := F_\infty + t s^{-2/3} + a s \in H, \qquad Z_2 := \frac{1}{s F_*} \in \mathfrak{m}_{H, w}.$$
  Since $\mathbb{F}_2((s^{\mathbb{Q}})) = \mathbb{F}_2 \oplus \wp(\mathbb{F}_2((s^{\mathbb{Q}})))$ and $a s \in \mathfrak{m}_{H, w} \subseteq \wp(H)$, we have $F_* \equiv c_0 + t s^{-2/3} \pmod{\wp(H)}$ ($c_0 \in \mathbb{F}_2$); because $t \notin (K_0^{\mathrm{sep}} H)^2$ ($K_0^{\mathrm{sep}}/K_0$ separable), **$f_1(Z_1, Z_2) = F_* \notin \wp(K_0^{\mathrm{sep}} H)$**.
- Because $w(t s^{-2/3} + a s) = -\frac{2}{3} > -\frac{2}{3} - \frac{2}{3\cdot 5^R}$ for every $R \ge 1$, the perturbation shifts $W_R$ by valuation $m_R \lambda_{R-1} - \frac{2}{3} = 2\lambda_{R-1} > \lambda_{R-1} = w(X_R)$ and shifts $U_R$ by valuation $\lambda_{R-1} > \frac{3}{5}\lambda_{R-1} = w(U_R)$ — **preserving every blowup center $P_k$ ($k \ge 0$) identically!**
- Finally, $\mathrm{td}(Z_1, Z_2 / K_0) = 2$: if $Z_2$ were algebraic over $K_0(s)$, then $F_* = (s Z_2)^{-1} \in \overline{K_0(s)} \cap H$ would have all its $s^q$-coefficients in $\overline{K_0}$, contradicting $[s^1] F_* = [s^1] F_\infty + a \in \mathbb{F}_2 + a \not\subset \overline{K_0}$. $\square$

*Exact Symbolic Python Verification (`/opt/homebrew/bin/python3 -W error`, degree truncation $D = 30$ over $\mathbb{F}_2$):*
```
Step 0  (crossing):           CLEAN-TypeI(1,1)
Step 1  (free, peels=1):      CLEAN-TypeIIB(a=2)   | low terms: [(0,1),(0,2),(1,0)]
Step 2  (crossing, peels=0):  CLEAN-TypeI(2,1)
Step 3  (crossing, peels=0):  CLEAN-TypeI(3,1)
Step 4  (free, peels=1):      CLEAN-TypeIIB(a=4)   | linear form: 1*x + 1*y
Step 5  (bad free, peels=0):  ODD-POLE-VANISHING(a=3, c00=0, c01=1, c10=0)
Step 6  (crossing, peels=0):  CLEAN-TypeI(3,2)
Step 7  (crossing, peels=0):  CLEAN-TypeI(5,2)
Step 8  (crossing, peels=0):  CLEAN-TypeI(5,7)
Step 9  (free, peels=1):      CLEAN-TypeIIB(a=12)  | linear form: 0*x + 1*y
Step 10 (bad free, peels=0):  ODD-POLE-VANISHING(a=11, c00=0, c01=1, c10=0)
```

### 2.2 Adversarial Audit Verdict on `@dreamer`'s Landmark #3 Architecture
1. **Lethal Traps Caught for `@dreamer`:**
   - **Trap A (Odd-pole Type II-B recurrence):** Any proof assuming $p \nmid a \implies u(0,0) \in M_1^\times$ (or restricting $p \nmid a$ to $e_1 = e_2 = 1$, which splits $f_1' = \frac{U+X}{X}$!) **fails** on Theorem 3B.1, because odd-pole vanishing-numerator states recur infinitely often along $w$!
   - **Trap B (1-step ping-pong):** On $(f_1, f_2) = (\frac{1}{u v^3}, \frac{u+v}{u^3 v^3})$ ($p = 2$), at $P_6$ ($f_1$ clean, $f_2$ unclean) $\xrightarrow{v=u(1+w)}$ $P_7$ ($f_1$ Type II-B, $f_2$ still unclean $\frac{w}{u^5(1+w)^3}$) $\xrightarrow{w=u(1+w_2)}$ $P_8$ ($f_2$ becomes Type II-B pole 4 while $f_1$ drops to odd-pole vanishing-numerator pole 3!).
2. **Honest Survival Verdict (Why Log-Differential Kato-Cleanness Survives):**
   - Computing Kato's exact log-differential invariant at Step 5 ($f_1' = \frac{U + O(XU, U^2)}{X^{m_r - 1}}$ on smooth $D = V(X)$) gives
     $$X^{m_r - 1} d(f_1')\Big|_{(0,0)} = 1 \cdot dU \neq 0 \quad \text{in } \Omega^1_A(\log X) \otimes M_1!$$
     Thus **Kato's exact log-differential cleanness survives Theorem 3B.1** — PROVIDED `@dreamer` (i) explicitly includes **odd-pole Type II-B** ($p \nmid a, u(0,0) = 0, \partial_U u(0,0) \neq 0$) at smooth divisors $D_{\mathrm{loc}} = V(X)$, AND (ii) locks smooth boundaries with **$e_1 = p, e_2 = 1$** and $c_1 \in K_0^\times \setminus (K_0^\times)^p$ (as verified by `@py-lab` `#24`), AND (iii) proves simultaneous termination of log-differential cleanness for $N \ge 2$ covers over imperfect $M_1$ (rank-3 $\Omega^1_A(\log D)$).
   - Once simultaneous log-differential cleanness holds at $P_k$, our Strike-3B check confirms that **both** the $\mathbb{P}^1(\mathbb{F}_p)$-covering trap $(Z_1^{-1}, Z_2^{-1}, (Z_1 Z_2)^{-1})$ (at $D = V(Z_1 Z_2)$) AND simultaneous avoidance of inseparable $\gamma_i|_C \in K_0(C)^p$ ARE cleanly bypassed using infinite-dimensionality of $K_0^\times/(K_0^\times)^p$ plus free rescaling $(c_1, c_2) = (u_1^p v_1, u_2^p v_2)$.

### 2.3 Sharpening Wave-2 Theorem 3.1 to Pure $\exists_1\forall_3(\mathcal{L}_{\mathrm{ring}}(t))$
In pure $\mathcal{L}_{\mathrm{ring}}(t)$ over $T_{\mathrm{base}}$:
- Landmark #2 (`@dreamer` Cor. 2B) establishes unconditional transfer and decidability for **$\exists_1\forall_1(\mathcal{L}_{\mathrm{ring}}(t))$**.
- Can $\exists_2\forall_1(\mathcal{L}_{\mathrm{ring}}(t))$ express Artin–Schreier defect? By Euclidean GCD in $K(x_1, x_2)[y]$, every $\exists_2\forall_1(\mathcal{L}_{\mathrm{ring}}(t))$ sentence reduces to $\exists_2(\mathcal{L}_{\mathrm{ring}}(t) \cup \{\mathrm{Sol}_d\})$, which cannot put a valuation inequality $v(y^p - y - x^{-1}) < 0$ inside $\forall_1$ (since $z \notin \mathcal{O}$ itself consumes a $\forall$-quantifier).
- However, **$\exists_1\forall_3(\mathcal{L}_{\mathrm{ring}}(t))$ ALREADY fails to transfer across $T_{\mathrm{base}}$**:

**Theorem 3B.2 (Pure-Ring $\exists_1\forall_3$ Failure of Transfer over $T_{\mathrm{base}}$).**
*For every prime $p \ge 2$, let $\Phi_{\mathcal{O}}(\xi, w) :\equiv (\xi^p - \xi + 1)(w^p - w) = \xi^p - \xi$ (cleared of denominators, so $\xi \in \mathcal{O} \iff \exists w\,\Phi_{\mathcal{O}}(\xi, w)$ in every model of $T_{\mathrm{base}}$). Because $v(t) = 1$ is minimal positive and $k = \mathbb{F}_p$, we have $\xi \in \mathcal{O}^\times \iff \bigvee_{c=1}^{p-1} \exists w\,\Phi_{\mathcal{O}}(t^{-1}(\xi - c), w)$, so $\xi \notin \mathcal{O}^\times$ is **pure $\forall_1$**. Sharing the single universal variable $w$ across the conjunction yields the pure $\exists_1\forall_3(\mathcal{L}_{\mathrm{ring}}(t))$-sentence*
$$\sigma_{\mathrm{def}, p}^{\mathrm{ring}} :\equiv \exists x\;\forall y\;\forall u\;\forall w\;\Bigl(x \neq 0 \;\wedge\; \neg\Phi_{\mathcal{O}}(x^{-1}, w) \;\wedge\; \neg\Phi_{\mathcal{O}}(z, w) \;\wedge\; \bigwedge_{i=1}^{p-1} \bigwedge_{c=1}^{p-1} \bigl(u = 0 \;\vee\; \neg\Phi_{\mathcal{O}}(t^{-1}(z t^{-i} u^{-p} - c), w)\bigr)\Bigr)$$
*(with $z := y^p - y - x^{-1}$, denominators cleared), which is **TRUE** in the Puiseux-union model $K_2 = \bigcup_{N\ge 1} \mathbb{F}_p((t))((s^{1/N})) \models T_{\mathrm{base}}$ (at $x = s$) and **FALSE** in $\mathbb{F}_p((t))$.*

*Proof.* Identical to Wave-2 Theorem 3.1 upon noting that in every model of $T_{\mathrm{base}}$: (i) $x \neq 0 \wedge \forall w\,\neg\Phi_{\mathcal{O}}(x^{-1}, w) \iff v(x) > 0$; (ii) $\forall w\,\neg\Phi_{\mathcal{O}}(z, w) \iff v(z) < 0$; and (iii) for $u \neq 0$, $\forall w\,\bigwedge_{c=1}^{p-1} \neg\Phi_{\mathcal{O}}(t^{-1}(z t^{-i} u^{-p} - c), w) \iff z t^{-i} u^{-p} \notin \mathcal{O}^\times \iff v(z) \neq v(t^i u^p)$. $\square$

---

## §3. Strike 3C — Nonlinear / $\forall\exists$ Sidon-Subspace Assault & Unconditional $\mathcal{R}$-Operator No-Go Theorems

Recall Repaired Theorem 2.1 (`red_team_wave2.md` §2.1): constructing any FO-definable family of $\mathbb{F}_p$-subspaces $U_{\bar p} \subseteq \mathcal{O}_K / z\mathcal{O}_K$ ($v(z) = M$) of unbounded dimension $d$ on which $\mu_F: U_{\bar p} \otimes_{\mathbb{F}_p} U_{\bar p} \to \mathcal{O}_K / z\mathcal{O}_K$, $u \otimes v \mapsto u v^p \pmod z$, is **injective** would prove undecidability of BOTH $\mathrm{Th}(\mathbb{F}_p((t)), t)$ AND $\mathrm{Th}(H, t)$.

Let $\mathcal{R}$ denote the full algebra of $\mathbb{F}_p$-linear operators on $K = \mathbb{F}_p((t))$ generated by multiplications $M_a$ ($a \in K$), Frobenius $F(x) = x^p$, and Cartier $p$-component operators $\lambda_i$ ($0 \le i < p$). (This includes all additive polynomials, $\wp = F - 1$, $D_t = \sum_{i=1}^{p-1} i t^{i-1} F\lambda_i$, $\mathcal{H} = \ker(\lambda_0 - 1)$, and arbitrary compositions.)

### 3.1 Two Unconditional Algebraic No-Go Theorems

**Theorem 3C.1 (Uniform Bézout Rigidity for Full-Rank $\mathcal{R}$-Systems).**
*Fix integers $E, S, r \ge 0$. For ANY $r$ operators $T_1, \dots, T_r \in \mathcal{R}$ of $\lambda$-depth $\le E$ and $F$-degree $\le S$ with arbitrary field parameters $\bar p \in K^m$, the $\mathbb{F}_p$-linear isomorphism $\Phi_E: K \xrightarrow{\sim} K^n$ ($n = p^E$, $u \mapsto (\lambda_{\mathbf{i}}(u))_{|\mathbf{i}|=E}$, inverse $u = \sum_{\mathbf{i}} t^{\mathrm{num}(\mathbf{i})} w_{\mathbf{i}}^{p^E}$) converts $T_1(u) = \dots = T_r(u) = 0$ into a pure Frobenius-difference matrix system*
$$\mathcal{L}(\mathbf{w}) = \sum_{s=0}^{S'} A_s \, \mathbf{w}^{(p^s)} = \mathbf{0} \qquad \bigl(A_s \in M_{r \times n}(K),\; S' \le S + E\bigr).$$
*Whenever $\ker_{\overline{K}}(\mathcal{L})$ is finite (equivalently, $\mathcal{L}$ has full column rank $n$ over the skew polynomial ring $K^{\mathrm{perf}}\langle F \rangle$), we have the **parameter-independent** dimension bound*
$$\dim_{\mathbb{F}_p}\bigl(\ker_K(T_1, \dots, T_r)\bigr) \;\le\; \dim_{\mathbb{F}_p}\bigl(\ker_{\overline{K}}(\mathcal{L})\bigr) \;\le\; n S' = p^E (S + E).$$

*Proof.* Because $\lambda_{\mathbf{i}}(c \cdot w^{p^E}) = \lambda_{\mathbf{i}}(c) \cdot w$ for $|\mathbf{i}| = E$, substituting $u = \sum_{\mathbf{i}} t^{\mathrm{num}(\mathbf{i})} w_{\mathbf{i}}^{p^E}$ eliminates all $\lambda$-operators, leaving a system of $r$ additive polynomials of $F$-degree $\le S' := S + E$ in $\mathbf{w} = (w_1, \dots, w_n)$. If $\ker_{\overline{K}}(\mathcal{L})$ is finite, choose $n$ rows of $\mathcal{L}$ forming a square $n \times n$ matrix $\mathcal{M}$ of full rank $n$ over $K^{\mathrm{perf}}\langle F \rangle$ (hence also finite kernel in $\overline{K}^n$). Each row of $\mathcal{M}(\mathbf{w}) = 0$ defines a hypersurface in $\mathbb{A}^n_{\overline{K}}$ of degree $\le p^{S'}$; since every point of the finite algebraic subgroup $\ker_{\overline{K}}(\mathcal{M}) \subset \mathbb{G}_a^n(\overline{K})$ is an isolated irreducible component of the intersection, Bézout's theorem (Fulton 1998, Example 8.4.6) gives $|\ker_K(\mathcal{L})| \le |\ker_{\overline{K}}(\mathcal{M})| \le (p^{S'})^n = p^{n S'}$. Taking $\log_p$ yields the bound. $\square$

*(Subtlety noted and avoided: over imperfect $K = \mathbb{F}_p((t))$, $K\langle F \rangle$ is left Euclidean/Ore but NOT right Ore — e.g. $w_0^2 + t w_1^2 = 0$ has $r = 1 < n = 2$, infinite kernel over $K^{\mathrm{perf}}$, yet kernel $\{0\}$ over $K$. Theorem 3C.1 requires only the $\overline{K}$-finiteness hypothesis, avoiding any false right-Ore claim!)*

**Theorem 3C.2 (Valuation-Gap No-Go for $\mathcal{R}$-Image Parametrizations — Independent of Parameters and Arity).**
*Fix integers $E, S \ge 0$ and let $D := S + E$. For ANY $m \ge 1$, ANY $m$ integral operators $T_1, \dots, T_m \in \mathcal{R}$ of $\lambda$-depth $\le E$ and $F$-degree $\le S$ mapping $\mathcal{O}_K \to \mathcal{O}_K$, and ANY $M \ge 1$, let*
$$U := \left(\sum_{i=1}^m T_i(\mathcal{O}_K)\right) \bmod t^M \;\subseteq\; \mathcal{O}_K / t^M \mathcal{O}_K, \qquad d := \dim_{\mathbb{F}_p}(U).$$
*If $\mu_F : U \otimes_{\mathbb{F}_p} U \to \mathcal{O}_K / t^M \mathcal{O}_K$ is **injective**, then*
$$d \;\le\; \sqrt{M} \;=\; O_{p, E, S}(1)$$
*(specifically, $\frac{p}{p+1} M < p^D\!\left(\sqrt{M} + \binom{D+1}{2} + 1\right)$ whenever $d \ge 1$, bounding $d$ uniformly in $m$, $M$, and all field parameters!).*

*Proof.* Using $\Phi_E: \mathcal{O}_K \xrightarrow{\sim} \mathcal{O}_K^{p^E}$, each $T_i(\mathcal{O}_K)$ is a sum of $p^E$ 1-variable additive-polynomial images $Q_{i, \mathbf{j}}(\mathcal{O}_K)$ with $Q_{i, \mathbf{j}}(y) = \sum_{s=0}^{D} q_s y^{p^s} \in \mathcal{O}_K\langle F \rangle$ ($q_s \in \mathcal{O}_K$, $D = S + E$). Fix any single summand $Q(y) = \sum_{s=0}^{D} q_s y^{p^s}$ ($Q \not\equiv 0$), set $v_s := v_t(q_s) \in \mathbb{Z}_{\ge 0} \cup \{+\infty\}$, and define $\phi(k) := \min_{0 \le s \le D}(v_s + k p^s)$ for $k \in \mathbb{Z}_{\ge 0}$.
1. For any $0 \le s_1 < s_2 \le D$, the linear equation $v_{s_1} + k p^{s_1} = v_{s_2} + k p^{s_2}$ has at most one solution $k \in \mathbb{Z}_{\ge 0}$. Let $B \subset \mathbb{Z}_{\ge 0}$ be the set of all such tie-values, so $|B| \le \binom{D+1}{2}$.
2. For every $k \in \mathbb{Z}_{\ge 0} \setminus B$, the minimum $\phi(k)$ is attained at a unique index $s(k)$, so $v_t(Q(t^k)) = \phi(k)$. Moreover $\phi(k)$ is strictly increasing in $k$ (since $p^s \ge 1$), so the vectors $\{Q(t^k) \bmod t^M : k \notin B,\; \phi(k) < M\} \subseteq U$ have pairwise distinct valuations $< M$ and are $\mathbb{F}_p$-linearly independent in $U$.
3. Hence $|\{k \in \mathbb{Z}_{\ge 0} : \phi(k) < M\}| \le d + |B| \le d + \binom{D+1}{2}$. Set $k_* := d + \binom{D+1}{2}$. Since $\{0, 1, \dots, k_*\}$ contains $k_* + 1$ integers, by monotonicity of $\phi$ we have $\phi(k_*) \ge M$. On the other hand, $\phi(k_*) = \min_s(v_s + k_* p^s) \le \phi(0) + p^D k_*$. Therefore
   $$\min_{0 \le s \le D} v_t(q_s) = \phi(0) \;\ge\; M - p^D\!\left(d + \binom{D+1}{2}\right).$$
4. Because this bound holds for EVERY summand $Q_{i, \mathbf{j}}$ of every $T_i$, **every** element $u \in \sum_{i=1}^m T_i(\mathcal{O}_K)$ satisfies
   $$v_t(u) \;\ge\; M - p^D\!\left(d + \binom{D+1}{2}\right).$$
5. Now assume $\mu_F: U \otimes_{\mathbb{F}_p} U \to \mathcal{O}_K / t^M \mathcal{O}_K$ is injective and $d \ge 1$. Dimension count forces $d^2 \le M$, so $d \le \sqrt{M}$. Moreover, for any nonzero $u \in U$, $\mu_F(u \otimes u) = u^{p+1} \not\equiv 0 \pmod{t^M}$ requires $(p + 1) v_t(u) < M$, i.e., $v_t(u) < \frac{M}{p + 1}$. Combining with Step 4 gives
   $$\frac{p}{p + 1} M \;<\; M - v_t(u) \;\le\; p^D\!\left(\sqrt{M} + \binom{D+1}{2}\right).$$
   Because the LHS grows linearly in $M$ and the RHS grows as $O_{p, D}(\sqrt{M})$, $M$ — and hence $d \le \sqrt{M}$ — is uniformly bounded by a constant $C(p, E, S)$ independent of $m$ and all parameters. $\square$

### 3.2 Nonlinear Dual Subspaces $U = S_{\bar p}^\perp$ & Exact Computational Verification
Since for ANY first-order definable subset $S_{\bar p} \subseteq \mathcal{O}_K$ (even non-additive / nonlinear / $\exists$-definable), its orthogonal complement $U_{\bar p} := S_{\bar p}^\perp = \{u \in \mathcal{O}_K / t^M\mathcal{O}_K : \forall x \in S_{\bar p},\, c_0(t^{-M+1} u x) = 0\}$ is automatically a $\forall$-definable $\mathbb{F}_p$-subspace, we tested both nonlinear image duals and twisted $\mathcal{R}$-operator systems exhaustively under `/opt/homebrew/bin/python3 -W error` (all $2^M$ elements for $M \le 14$; exact basis generation for $M \le 64$).

**Proposition 3C.3 (Exact Structure of Nonlinear $\mathcal{H}$-Power Duals over $\mathbb{F}_2((t))$).**
*For every integer $k \ge 1$ and every $x \in \mathcal{H} = \{u \in \mathfrak{m}_K : \lambda_0(u) = u\}$:*
$$\lambda_0^k\bigl(x^{2^k + 1}\bigr) = x^2 \in \mathbb{F}_2[[t^2]].$$
*Proof.* By induction on $k \ge 1$: for $k = 1$, $\lambda_0(x^3) = \lambda_0(x \cdot x^2) = \lambda_0(x) \cdot x = x^2$; for $k \ge 2$, $\lambda_0(x^{2^k + 1}) = \lambda_0(x \cdot (x^{2^{k-1}})^2) = \lambda_0(x) \cdot x^{2^{k-1}} = x^{2^{k-1} + 1}$, and applying $\lambda_0^{k-1}$ gives $x^2$. $\square$

*Consequence:* $[t^{2^k(2j+1)}](x^{2^k+1}) = 0$ identically for all $j \ge 0$ and all $x \in \mathcal{H}$, so $\{x^{2^k+1} : x \in \mathcal{H}\}^\perp \bmod t^M$ has **linear dimension** $\ge M / 2^{k+1}$ (failing $d^2 \le M$ for all large $M$).

#### Summary Table of Wave-3 Exact Python Experiments ($p = 2$, `/opt/homebrew/bin/python3 -W error`)

| Definable Subspace Family $U \subseteq \mathbb{F}_2[t]/(t^M)$ | $M$ | $d = \dim(U)$ | Low-half $\dim$ | $\mathrm{rk}(\mu_F)$ vs $d^2$ | Diagnosis |
|---|---:|---:|---:|---:|---|
| $\ker(\lambda_0(au) + b u^2 \bmod t^{M/2})$ ($a=1+t+t^3, b=1+t$) | 48 | 25 | 13 | 37 / 625 | Linear density $M/2$ |
| $\mathcal{H}^{\perp_{\mathrm{Frob}}} = \{u : \forall v \in \mathcal{H},\, c_0(t^{-M+1} a u v^2) = 0\}$ | 48 | 36 | 18 | 46 / 1296 | Linear density $3M/4$ |
| $\{u : (1+t+t^3)u + (1+t)u^2 + u^4 \in \mathbb{F}_2 + \mathcal{H}\}$ | 48 | 25 | 13 | 46 / 625 | Linear density $M/2$ |
| $\{u \in \mathcal{H} : (1+t^3) u^2 + (1+t) u \in \mathcal{H}\}$ | 48 | 2 | 1 | 1 / 4 | Full-rank collapse (Thm. 3C.1) |
| $t^d \lambda_0(a u) = c u \;\wedge\; t^e \lambda_1(b u) = f u$ ($d,e \in [4,8]$) | 64 | **1** | 1 | 1 / 1 | Exact Bézout collapse (Thm. 3C.1) |
| $t^8 u = (1+t+t^3) u^2 + (1+t+t^2) u^4 \pmod{t^M}$ | 64 | 9 | 1 | 1 / 1 (low) | 1-dim low + 8-dim pure top tail `[56..63]` |
| $u + t^8 \lambda_0(u) + t^9 \lambda_1(u) \equiv 0 \pmod{t^M}$ | 48 / 64 | 17 / 25 | 5 / 9 | 0 / 289; 16 / 625 | Shift $v \ge 16$ + linear density $1/2$ |
| $\{x^k\}^\perp$ ($k \in \{3,5,7,9,15\}$), $\{x\lambda_0(x)\}^\perp$, $\{x^2\lambda_0(x)\}^\perp$ | 10–48 | **0** | 0 | 0 / 0 | Full linear span $\mathbb{F}_2[t]/(t^M)$ |
| $\{x^3 : x \in \mathcal{H}\}^\perp$ (exact over all $2^{14}$ inputs) | 14 | 7 | 2 | 3 / 49 | Prop. 3C.3 ($t^{4k+2}$ missing, density $\ge 1/4$) |
| $\{x y^2 : x, y \in \mathcal{H}\}^\perp$ (exact over all $2^{14}$ inputs) | 14 | 6 | 1 | 2 / 36 | Linear density + top tail `[12, 13]` |

**Combined Strike 3C Verdict (Synthesizing Theorems 3C.1–3C.2 + `@py-lab` `#24` Inverse-Hull No-Go):**
Every $\mathcal{R}$-linear kernel, $\mathcal{R}$-image parametrization, and nonlinear power-image dual tested falls cleanly into the **Bézout-Bounded vs. Linear-Density / Valuation-Gap Dichotomy** — **never** accessing the $\Theta(\sqrt{M})$ pseudorandom non-tail regime required by Repaired Theorem 2.1. Any future undecidability proof via Theorem 2.1 must go strictly beyond $\mathcal{R}$-linear kernels, $\mathcal{R}$-images, and polynomial-image duals (e.g. genuinely non-$\mathcal{R}$-definable high-alternation sets exploiting valuation-free wild Galois/Brauer invariants).
