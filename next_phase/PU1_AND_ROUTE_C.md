# Region 3 `PU-1` Perturbation Dichotomy & Route C Obstruction

*Status: working note, 2026-12-08, **rewritten the same day** after self-audit (see [`SELF_AUDIT_2026-12-08.md`](SELF_AUDIT_2026-12-08.md)). It probes two things:*
1. *the `PU-1` $p$-torsion gap in Region 3 from `REGION3_REGION4_ANALYSIS.md`;*
2. *Route C: whether $(\mathbb{F}_p((t)), t)$ can be defined in the decidable perfect hull $(F_0, t)$ of `paper-revised.tex`.*

> [!WARNING]
> **Correction.** The first version said Case 3.1 "closes Region 3 Case A unconditionally". **That was unjustified** and is withdrawn (§1, Remark 1.2). Putting $z_e$ into the small field does not remove all relevant $p$-power torsion. Also, every Region 3 closure now additionally needs **AM-1** (algebraic maximality of $A$; see `REGION3_REGION4_ANALYSIS.md` Prop 1.1). The Route C1 result (§2) stands; its proof has been rewritten cleanly.

---

## 0. Executive Summary

1. **Region 3 perturbation dichotomy (§1) — partial, mostly negative information.**
   - Let $B(u_2, \gamma_2)$ be the IFT smoothness ball: every $u$ in it has $C_u(K_2) \neq \emptyset$. Let $e := \lfloor \log_p [A':A] \rfloor$, which is bounded in terms of the genus.
   - Comparing $\epsilon := v(u_2 - \lambda_{0,e}(u_2)^{p^e})$ with $\gamma_2$ gives two cases:
     - **Case 3.1 ($\epsilon > \gamma_2$):** we may perturb to $u_2' = z_e^{p^e}$. This puts $z_e$ into the small field, which removes *one* source of $p$-torsion. **It does not close the case in general** (Remark 1.2).
     - **Case 3.2 ($\gamma_* < \epsilon \le \gamma_2$):** the smoothness ball misses $K_2^{p^e}$ entirely, so the perturbation trick is unavailable.
2. **Route C1 — "$\mathbb{F}_p((t))$ is definable in $(F_0, t)$" — DISPROVED (§2, proved).**
   - Using the near-QE remark of `paper-revised.tex` (l. 996), every definable subset of $F_0$ that is not contained in $E^{\mathrm{alg}}$, for a countable $E$, has nonempty interior.
   - $\mathbb{F}_p((t))$ is uncountable with empty interior in $F_0$, so it is not definable in $(F_0, t)$, even with parameters.

---

## 1. Region 3: `PU-1` Perturbation Dichotomy

**Setup.** As in `REGION3_REGION4_ANALYSIS.md` §1:
- $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (cofinal);
- $\tilde{\pi}: \widetilde{Y} \to \mathbb{P}^1_{K_1}$ is smooth projective;
- $y_2 \in C_{u_2}(K_2)$ lies over $u_2$, with $v(u_2) = \gamma_* \in \Gamma_{K_2} \setminus \mathbb{Q}\Gamma_{K_1}$;
- $\gamma_2$ is the IFT smoothness radius at $y_2$, so $C_u(K_2) \neq \emptyset$ for all $u \in B(u_2, \gamma_2) := \{u : v(u - u_2) > \gamma_2\}$.

**What `DS-1` needs.** Let $n := [A':A]$ be the degree of the field of definition of the stable model and of the relevant residue disc centre $\alpha$, and put $e := \lfloor \log_p n \rfloor$. The proof of `DS-1` Thm 2.1, run for $A \subseteq K_2$, uses:
- (AM-1) $A$ algebraically maximal;
- (PU-1$_e$) for the specific value $\delta = \delta_A(\alpha)$: if $p^k \delta \in \Gamma_A$ with $k \le e$ and $\delta \in \Gamma_{K_2}$, then $\delta \in \Gamma_A$;
- equal residue fields, which holds automatically.

### Lemma 1.1 ($p^e$-th power distance, proved)
Write the $p^e$-basis expansion $u_2 = z_e^{p^e} + \sum_{r=1}^{p^e-1} t^r \lambda_{r,e}(u_2)^{p^e}$ in $K_2$, with $z_e := \lambda_{0,e}(u_2)$, and put $\epsilon := v(u_2 - z_e^{p^e})$. Then $v(z^{p^e} - u_2) \le \epsilon$ for every $z \in K_2$.

*Proof.* We have $u_2 - z^{p^e} = (z_e - z)^{p^e} + \sum_{r \ge 1} t^r \lambda_{r,e}^{p^e}$. The valuations $r + p^e v(\cdot)$ for $0 \le r < p^e$ are pairwise distinct: in a $\mathbb{Z}$-group with least positive element $1$, $r - r' \in p^e\Gamma$ forces $p^e \mid r - r'$. So the valuation of the sum is the minimum of the valuations of its terms, which is $\le \epsilon$. $\blacksquare$

### Dichotomy
1. **Case 3.1 ($\epsilon > \gamma_2$).**
   - $u_2' := z_e^{p^e} \in B(u_2, \gamma_2)$, so $C_{u_2'}(K_2) \neq \emptyset$. Since $v(u_2') = \gamma_*$, Region 3 persists.
   - Then $A_{\mathrm{new}} := K_1(u_2')^{\mathrm{alg}} \cap K_2$ contains $z_e$, so $v(u_2')/p^e \in \Gamma_{A_{\mathrm{new}}}$.
2. **Case 3.2 ($\gamma_* < \epsilon \le \gamma_2$).**
   - By Lemma 1.1, $B(u_2, \gamma_2) \cap K_2^{p^e} = \emptyset$.
   - Similarly, perturbing to $\{Y^p - sY : s \in K_1^\times\}$ fails whenever $\epsilon - \gamma_0 \notin \Gamma_{K_1}$.
   - So the perturbation trick is unavailable: the point $y_2$ "sees" the non-$p^e$-th-power tail of $u_2$.

### Remark 1.2 (Why Case 3.1 does NOT close — correction)
The first version argued "$z_e \in A_{\mathrm{new}}$, hence $\Gamma_{K_2}/\Gamma_{A_{\mathrm{new}}}$ has no $p^k$-torsion for $k \le e$". **This is a non-sequitur.**
- $z_e \in A_{\mathrm{new}}$ only puts the single value $v(z_e) = \gamma_*/p^e$ into $\Gamma_{A_{\mathrm{new}}}$.
- If $\gamma_*$ is more highly $p$-divisible in $\Gamma_{K_2}$, then $\gamma_*/p^{e+k}$, and other values $\delta$ with $p^k\delta \in \Gamma_{A_{\mathrm{new}}}$, may lie in $\Gamma_{K_2} \setminus \Gamma_{A_{\mathrm{new}}}$. One could iterate, perturbing to $\lambda_{0,e+k}(u_2)^{p^{e+k}}$, but the ball condition $\epsilon_{e+k} > \gamma_2$ gets harder as $k$ grows.

**Honest status:**
- Case 3.1 closes, given AM-1, when the specific $\delta_{A_{\mathrm{new}}}(\alpha)$ is already in $\Gamma_{A_{\mathrm{new}}}$. For example, this holds if $\Gamma_{A_{\mathrm{new}}} = \Gamma_{K_1} \oplus \mathbb{Z}\gamma_*/p^e$ and $\gamma_*/p^e$ is not $p$-divisible modulo $\Gamma_{K_1}$ in $\Gamma_{K_2}$.
- Otherwise Case 3.1 is **open**.

---

## 2. Route C: Non-Definability of $\mathbb{F}_p((t))$ in $(F_0, t)$

**Setup.** Let $F_0 := \mathbb{F}_p((t))^{1/p^\infty}$ and $K := \mathbb{F}_p((t)) \subset F_0$, with completion $\hat F$.

**Facts used from `paper-revised.tex`:**
- (i) `lem:fields`: $F_0$ is relatively algebraically closed in $\hat F$.
- (ii) Closing remark (l. 996) with l. 101: every $\mathcal{L}_{\mathrm{val}}$-formula is equivalent modulo $\mathrm{Th}(F_0, t)$ to an existential formula in which $\mathrm{Sol}_d$ atoms may occur negatively.
- Here $\mathrm{Sol}_d(a_0, \dots, a_d) \iff \exists y\, \sum a_i y^i = 0$ (l. 77–79).

### Lemma 2.0 (Openness of $\neg\mathrm{Sol}$ for monic polynomials)
The set of $(c_0, \dots, c_{k-1}) \in F_0^k$ such that $Z^k + c_{k-1}Z^{k-1} + \dots + c_0$ has no root in $F_0$ is open in $F_0^k$.

*Proof.*
1. Let $q$ have no root in $F_0$. By (i), $q$ has no root in $\hat F$.
2. Suppose monic $q_n \to q$ coefficientwise, and $q_n(z_n) = 0$ with $z_n \in F_0$.
3. The $z_n$ are bounded, because the coefficients are bounded. Hence $q(z_n) = q(z_n) - q_n(z_n) \to 0$.
4. Write $q = \prod_i (Z - \alpha_i)$ over $\overline{\hat F}$. Then $\sum_i v(z_n - \alpha_i) \to \infty$. Passing to a subsequence, $v(z_n - \alpha_i) \to \infty$ for some fixed $i$.
5. So $(z_n)$ is Cauchy and converges to $\alpha_i$ in the complete field $\hat F$. This gives $\alpha_i \in \hat F$, a contradiction. $\blacksquare$

### Theorem 2.1 (Interior property of definable subsets of $(F_0, t)$)
Let $S \subseteq F_0$ be definable in $(F_0, t)$ with parameters $\bar a$. Let $E$ be the relative algebraic closure in $F_0$ of $\mathbb{F}_p(t, \bar a)$; it is countable and perfect. If $S \not\subseteq E$, then $S$ has nonempty interior in the valuation topology. In particular, every uncountable definable $S$ has nonempty interior.

*Proof.*

1. **Normal form.** By (ii) and DNF, $S$ is a finite union of sets
   $$\{x : \exists \bar y\ (\textstyle\bigwedge_m P_m(x,\bar y) = 0 \wedge \Phi(x, \bar y))\},$$
   where:
   - the $P_m$ have coefficients in $E$;
   - $\Phi$ is a conjunction of conditions $g \neq 0$, $\mathcal{O}(h)$, $\neg\mathcal{O}(h)$ and $\neg\mathrm{Sol}_d(f_0, \dots, f_d)$, all with coefficients in $E$.

   Positive $\mathrm{Sol}$ atoms are absorbed into $\exists \bar y$ and equations, after splitting off the case where all $f_i$ vanish. Each condition $g \neq 0$, $\mathcal{O}(h)$, $\neg\mathcal{O}(h)$ defines an open set; for $\mathcal{O}(h)$ and $\neg\mathcal{O}(h)$ this uses the locus where the denominators of $h$ are nonzero.

2. **Generic witness.** Pick $x_0 \in S \setminus E$ and a witness $P = (x_0, \bar y_0)$ in one disjunct. Let $W$ be the Zariski closure of $P$ over $E$. Then:
   - $P$ is the generic point of $W$;
   - $W$ is geometrically integral, since $E$ is perfect and relatively algebraically closed in $E(P) \subseteq F_0$;
   - $W$ is smooth at $P$;
   - $\pi_x : W \to \mathbb{A}^1$ is dominant, because $x_0 \notin E$ and $E$ is relatively algebraically closed in $F_0$, so $x_0$ is transcendental over $E$.

3. **Fixing the $\mathrm{Sol}$ atoms on $W$.** Take an atom $\neg\mathrm{Sol}_d(f_0, \dots, f_d)$ in $\Phi$, and let $k$ be the largest index with $f_k(P) \neq 0$; some $f_i(P) \neq 0$, since $\mathrm{Sol}_d$ fails at $P$. Since $P$ is generic in $W$ over $E$, $f_i(P) = 0$ forces $f_i \equiv 0$ on $W$. So on $W$ the atom is equivalent to $\neg\mathrm{Sol}_k(f_0, \dots, f_k)$, and on the open set $\{f_k \neq 0\}$ it is the monic condition of Lemma 2.0 for $f_i/f_k$. Hence $U := \{Q \in W(F_0) : \Phi(Q)\}$ is an open neighbourhood of $P$ in $W(F_0)$.

4. **Making the projection separable.**
   - Let $F_s$ be the separable closure of $E(x)$ in $E(W)$. There is $e$ with $E(W)^{p^e} \subseteq F_s$, so $E(W) \subseteq F_s^{1/p^e}$.
   - $F_s^{1/p^e}$ is finite separable over $E(x)^{1/p^e} = E(x')$, where $x' := x^{1/p^e}$ (this uses that $E$ is perfect).
   - Let $W'$ be the Zariski closure over $E$ of $P' := (x_0^{1/p^e}, x_0, \bar y_0) \in F_0^{2+N}$; this uses that $F_0$ is perfect. Then $E(W') = E(W)(x') \subseteq F_s^{1/p^e}$ is separable over $E(x')$.
   - So $\pi_{x'} : W' \to \mathbb{A}^1$ is smooth at its generic point $P'$.

5. **IFT.** $F_0$ is henselian, so the implicit function theorem gives an open neighbourhood $N'$ of $x_0^{1/p^e}$ such that every $x' \in N'$ lifts to a point of $W'(F_0)$ near $P'$. The forgetful map $W' \to W$ is continuous, so shrinking $N'$ lets these lifts land in $U$.

6. **Undoing Frobenius.** Frobenius is a homeomorphism of the perfect valued field $F_0$, since $v(a^p) = p\,v(a)$. So $N := (N')^{p^e}$ is an open neighbourhood of $x_0$, and $N \subseteq S$. $\blacksquare$

### Corollary 2.2 (Route C1 is impossible)
$\mathbb{F}_p((t))$ is **not definable** in $(F_0, t)$, even with parameters.

*Proof.* $\mathbb{F}_p((t))$ is uncountable. It has empty interior in $F_0$: for $x \in \mathbb{F}_p((t))$ and $n \ge 1$, $x + t^{n + 1/p} \notin \mathbb{F}_p((t))$. $\blacksquare$

*Remarks on Route C2/C3.*
- **C3** (the pair $(F_0, K, t)$): adding a predicate for $K$ destroys Theorem 2.1. Decidability of the pair is at least as hard as decidability of $(K, t)$.
- **C2** (interpreting $K$ on a quotient $F_0^n/E$): formally open. Theorem 2.1 constrains it: the domain of any interpretation is a definable set, and every definable subset of $F_0$ outside $E$ has interior. But this alone does not rule C2 out.
