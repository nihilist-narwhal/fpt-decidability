# Audit A2: Elementary Ultrapower Pairs $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$ and Independent Artin–Schreier Defect

*Labels: ✅ proved here (or verified at source) · 🟡 cited · ❌ disproved / obstructed · ❓ open. Exact zero-float checks in [`scripts/test_ultrapower_pair_audit.py`](scripts/test_ultrapower_pair_audit.py) (all 3 suites pass).*

**Bottom Line ❌:** Although $F_1^* \cap K_2^* = K_1^*$ holds unconditionally ✅ and the $t$-coarsening $(F_1^*, w)$ is genuinely tame (defectless) for every model $F_1^* \models T_{\mathrm{mc}}$ ✅, passing to pairs $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$ of models of $T_{\mathrm{pair}} := \mathrm{Th}_{\mathcal{L}_{\mathrm{pair}}}(F_0, K_0)$ unlocks **NO** genuine descent leverage from $V(F_1^*) \neq \emptyset$ to $V(K_1^*) \neq \emptyset$ for independent Artin–Schreier defect in $r \ge 1$ ❌. Two sharp obstructions lock this route into a complete Catch-22 ✅.

---

## 1. Question 1: Unconditional Intersection Stability $F_1^* \cap K_2^* = K_1^*$ ✅

Let $(F_0, K_0) := (\mathbb{F}_p((t))^{\mathrm{perf}},\, \mathbb{F}_p((t)))$ in $\mathcal{L}_{\mathrm{pair}} = \mathcal{L}_{\mathrm{val}}(t) \cup \{P\}$ ($P$ naming $K_0$), $T_{\mathrm{pair}} := \mathrm{Th}_{\mathcal{L}_{\mathrm{pair}}}(F_0, K_0)$, and $T_{K_0} := \mathrm{Th}_{\mathcal{L}_{\mathrm{val}}(t)}(K_0)$.

For an **$\mathcal{L}_{\mathrm{pair}}$-substructure embedding** $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$, the identity $F_1^* \cap K_2^* = K_1^*$ holds tautologically by definition of substructure ($P^{F_1^*} = P^{F_2^*} \cap F_1^*$). Remarkably, despite the presence of nonstandard $p^N$-th roots $t^{1/p^N} \in F_1^* \setminus (K_1^*)^{\mathrm{perf}}$ (which are transcendental over $K_1^*$), the identity holds **even for weak pair-homomorphisms** (without assuming $P$ is reflected):

**Theorem 1.1 (Unconditional Intersection Stability ✅).**
*Let $(F_1^*, K_1^*) \models T_{\mathrm{pair}}$, let $F_1^* \hookrightarrow F_2^*$ be any $\mathcal{L}_{\mathrm{val}}(t)$-embedding, and let $K_1^* \subseteq K_2^* \subseteq F_2^*$ be any subfield in which $v(t)$ is the least positive element of $\Gamma_{K_2^*}$ (in particular, any $K_2^* \models T_{K_0}$ or any weak pair-homomorphism $(F_1^*, K_1^*) \to (F_2^*, K_2^*)$ of models of $T_{\mathrm{pair}}$). Then:*
1. $\Gamma_{F_1^*} \cap \Gamma_{K_2^*} = \Gamma_{K_1^*}$;
2. $F_1^* \cap K_2^* = K_1^*$;
3. *Every $x \in F_1^* \setminus K_1^*$ admits an optimal approximation $c \in K_1^*$ attaining $\max\{v(x - b) : b \in K_1^*\} = v(x - c) \in \Gamma_{F_1^*} \setminus \Gamma_{K_1^*}$, and $(K_1^*)^{\mathrm{sep}} \cap F_1^* = K_1^*$.*

*Proof.* Consider the three first-order $\mathcal{L}_{\mathrm{pair}}$-sentences:
$$\theta_{\mathrm{floor}} :\equiv \forall y \neq 0\,\exists d \in P^\times\,\big(v(d) \le v(y) < v(dt)\big),$$
$$\theta_{\mathrm{split}} :\equiv \forall x\,\Big(P(x) \;\vee\; \exists c \in P\,\forall d \in P^\times\,\big(v(x - c) \neq v(d)\big)\Big),$$
$$\theta_{\mathrm{disc}} :\equiv \forall u \in P\,\big(v(u) > 0 \to v(u) \ge v(t)\big).$$
All three hold in $(F_0, K_0)$ (checked in Script Suite 1):
- For $\theta_{\mathrm{floor}}$: given $y \in F_0^\times$, set $d = t^{\lfloor v(y) \rfloor} \in K_0^\times$.
- For $\theta_{\mathrm{split}}$: any $x \in F_0 \setminus K_0$ lies in $\mathbb{F}_p((t^{1/p^n}))$ for some $n \ge 1$. Its integer-exponent Laurent subsum $c := x_{\mathrm{int}} = \sum_{p^n m \ge k_0} a_{p^n m} t^m$ belongs to $K_0 = \mathbb{F}_p((t))$, and $x - c \neq 0$ has purely fractional exponents, hence $v(x - c) \in \mathbb{Z}[1/p] \setminus \mathbb{Z} = \Gamma_{F_0} \setminus \Gamma_{K_0}$.
- $\theta_{\mathrm{disc}}$ holds in $K_0$ (and by hypothesis in $K_2^*$).

Hence $(F_1^*, K_1^*) \models \theta_{\mathrm{floor}} \wedge \theta_{\mathrm{split}}$.
1. If $\gamma \in \Gamma_{F_1^*} \cap \Gamma_{K_2^*}$, $\theta_{\mathrm{floor}}$ gives $\delta \in \Gamma_{K_1^*} \subseteq \Gamma_{K_2^*}$ with $0 \le \gamma - \delta < v(t)$; by $\theta_{\mathrm{disc}}$ in $K_2^*$, $\gamma - \delta = 0$, so $\gamma = \delta \in \Gamma_{K_1^*}$.
2. If $x \in (F_1^* \cap K_2^*) \setminus K_1^*$, $\theta_{\mathrm{split}}$ yields $c \in K_1^*$ with $y := x - c \neq 0$ and $v(y) \notin \Gamma_{K_1^*}$. Since $y \in F_1^* \cap K_2^*$, we get $v(y) \in \Gamma_{F_1^*} \cap \Gamma_{K_2^*} = \Gamma_{K_1^*}$, contradiction.
3. For $x \in F_1^* \setminus K_1^*$, picking $c \in K_1^*$ with $\alpha := v(x - c) \notin \Gamma_{K_1^*}$ gives $v(x - b) = \min(\alpha, v(c - b)) \le \alpha$ for all $b \in K_1^*$ (as $v(c - b) \in \Gamma_{K_1^*} \cup \{\infty\}$). In particular, no $x \in F_1^* \setminus K_1^*$ can be a pseudo-limit of a pc-sequence in $K_1^*$ with $\mathbb{Z}$-invariant cut. Finally, $(K_0)^{\mathrm{sep}} \cap F_0 = K_0$ is a first-order schema (for each degree $d$, every separable $f \in P[X]$ with a root in $F_0$ has that root in $P$), hence transfers to $(K_1^*)^{\mathrm{sep}} \cap F_1^* = K_1^*$. ∎

**Sharp contrast ❌:** Dropping $(F_1^*, K_1^*) \models T_{\mathrm{pair}}$ breaks $F_1^* \cap K_2^* = K_1^*$ immediately: taking $K_1^* \subsetneq K_2^* \subseteq F_1^* = F_2^* \models T_{\mathrm{mc}}$ gives $F_1^* \cap K_2^* = K_2^* \supsetneq K_1^*$ (here $(F_1^*, K_1^*)$ violates $\theta_{\mathrm{split}}$ at any immediate $z^* \in K_2^* \setminus K_1^*$). Note also that $F_1^* \supsetneq (K_1^*)^{\mathrm{perf}}$ has infinite transcendence degree over $K_1^*$: in $(F_0, K_0)^{\mathcal{U}}$, $x = (t^{1/p^n})/\mathcal{U}$ has $0 < d v(x) < v(t)$ for all $d \in \mathbb{N}$, so all terms $c_i x^i$ ($c_i \in K_1^*$) have pairwise distinct valuations, forcing $x$ to be transcendental over $K_1^*$ ✅.

---

## 2. Question 2A: $(F_1^*, w)$ Is Unconditionally Tame (Defectless) ✅

Let $F_1^* \models T_{\mathrm{mc}} = \mathrm{Th}_{\mathcal{L}_{\mathrm{val}}(t)}(F_0)$ (no saturation required) and let $w$ be its $t$-adic coarsening $\mathcal{O}_w := \mathcal{O}_v[t^{-1}]$, corresponding to the convex subgroup $C_0 := \operatorname{conv}_{\Gamma_{F_1^*}}(\mathbb{Z} v(t))$.

**Theorem 2.1 (Tameness of $(F_1^*, w)$ ✅).** *For every model $F_1^* \models T_{\mathrm{mc}}$, the coarsened valued field $(F_1^*, w)$ is **tame** — hence henselian, defectless, with perfect residue field $F_1^* w$ and divisible value group $\Gamma_w = \Gamma_{F_1^*} / C_0$.*

*Proof.*
1. **Henselian, perfect residue, divisible $\Gamma_w$:** $(F_1^*, v)$ is henselian and perfect, so its coarsening $(F_1^*, w)$ is henselian with perfect residue field $F_1^* w$. For every integer $q \ge 1$, the sentence $\forall x \neq 0\,\exists y \neq 0\,(0 \le v(x) - q v(y) < q v(t))$ holds in $(F_0, v)$ (write $b = qc + r$ with $0 \le r < q$, so $0 \le b/p^k - q(c/p^k) < q$), hence in $F_1^*$; modding out $C_0$ shows $\Gamma_w$ is divisible.
2. **Degree-$d$ peeling schema $\sigma_{\mathrm{peel}, d}$:** For each $d \ge 1$, over any henselian $(F, v)$ the unique valuation $v_L$ on a degree-$d$ extension $L = F[T]/(P(T))$ satisfies $v_L(z) = \frac{1}{d} v(N_{L/F}(z))$, so
   $$\sigma_{\mathrm{peel}, d} :\equiv \forall \text{ monic irred. } P \text{ of deg } d,\; \forall x \in F[T]/(P)\,\exists y \in F[T]/(P)\;\Big(v\big(N_{L/F}(x - (y^p - y))\big) \ge -d\,v(t)\Big)$$
   is a first-order $\mathcal{L}_{\mathrm{val}}(t)$-sentence. It holds in $F_0$ (verified in Script Suite 2): every degree-$d$ extension $L/F_0$ is perfect with rank-1 value group $\Gamma_L \subseteq \frac{1}{d}\mathbb{Z}[1/p] \subset \mathbb{R}$, so choosing $k \in \mathbb{N}$ with $v_L(x)/p^k \ge -1$ and setting $y := \sum_{j=1}^k x^{1/p^j} \in L$ gives $x - (y^p - y) = x^{1/p^k}$ with $v_L(x^{1/p^k}) = v_L(x)/p^k \ge -1$. Thus $F_1^* \models \sigma_{\mathrm{peel}, d}$ for all $d \ge 1$.
3. **Trivial ramification group (tameness & defectlessness):** Since $F_1^*$ is perfect, every finite extension embeds in a finite Galois extension $N/F_1^*$. Let $R \le \operatorname{Gal}(N/F_1^*)$ be the ramification group of the unique extension of $w$ to $N$, and set $L_0 := N^R$ ($[L_0 : F_1^*] = d$). Suppose $R \neq \{1\}$. Since $R$ is a nontrivial finite $p$-group, $N/L_0$ contains a cyclic Artin–Schreier subextension $L_1 = L_0(\alpha)$ ($\alpha^p - \alpha = a \in L_0$, $[L_1 : L_0] = p$). Because $L_1/L_0$ lies in the wild ramification subextension $N/N^R$, its residue extension is purely inseparable and its ramification index is a $p$-power; since $L_0 w_{L_0}$ is perfect and $\Gamma_{w_{L_0}}$ is divisible, $L_1/L_0$ must be **immediate for $w$** ($e = f = 1$). On the other hand, the unique henselian extension of $w$ to $L_0$ has valuation ring $\mathcal{O}_{w_{L_0}} = \mathcal{O}_{v_{L_0}}[t^{-1}]$, so $F_1^* \models \sigma_{\mathrm{peel}, d}$ gives $y \in L_0$ with $r := a - (y^p - y) \in \mathcal{O}_{w_{L_0}}$. Replacing $\alpha$ by $\alpha - y$, Hensel's lemma in $(L_0, w_{L_0})$ forbids $\bar r \in \wp(L_0 w_{L_0})$ (else $\alpha - y \in L_0$), forcing $[L_1 w_{L_1} : L_0 w_{L_0}] = p$, contradicting $f = 1$. Hence $R = \{1\}$ for every finite Galois $N/F_1^*$: $(F_1^*, w)$ is **tame** (and defectless). ∎

**Structural diagnosis ✅:** Notice that $(K_1^*, w)$ is **already** henselian, defectless (by transitivity of defectlessness from defectless $(K_1^*, v)$), and has divisible value group $\Gamma_{K_1^*}/\mathbb{Z}$. It fails tameness **solely** because its residue field $K_1^* w = \mathbb{F}_p((t))$ is imperfect. Passing from $(K_1^*, w)$ to $(F_1^*, w)$ restores tameness exclusively by replacing $K_1^* w = \mathbb{F}_p((t))$ with a perfect residue field $F_1^* w \supseteq \widehat{F_0}$ (containing nonstandard $t^{1/p^N} \bmod \mathfrak{m}_w$) — which destroys the $p$-basis $\{t\}$.

---

## 3. Question 2B & 2C: $T_{\mathrm{pair}}$ vs. $T_{K_0}$ and the Descent Obstruction Catch-22

**Theory comparison ✅:** Relativization $\varphi \mapsto \varphi^P$ gives a 1-reduction $T_{K_0} \le_1 T_{\mathrm{pair}}$ ($K_0 \models \varphi \iff (F_0, K_0) \models \varphi^P$), so decidability of $T_{\mathrm{pair}}$ is at least as hard as decidability of $T_{K_0}$ (`PU1_AND_ROUTE_C.md` §2 Remark C3). Conversely, $K_0$ is **not definable** in $(F_0, t)$, even with parameters (`PU1_AND_ROUTE_C.md` Cor 2.2), and every uncountable definable subset of $(F_0, t)$ has nonempty interior (`PU1_AND_ROUTE_C.md` Thm 2.1). Consequently, Mariana's `theorem_1_1_main` yields $F_1^* \preceq_{\mathcal{L}_{\mathrm{val}}(t)} F_2^*$ unconditionally, **not** $(F_1^*, K_1^*) \preceq_{\mathcal{L}_{\mathrm{pair}}} (F_2^*, K_2^*)$.

**Why $F_1^* \preceq F_2^*$ gives NO descent leverage for independent Artin–Schreier defect ❌:**
Two sharp obstructions form an airtight **Catch-22** ✅:

### Obstruction I (Perfect-Field Collapse + Non-Definability of $K_0$ ✅)
Even **given** a pair $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*) \models T_{\mathrm{pair}}$ (so $F_1^* \preceq F_2^*$, $F_1^* \cap K_2^* = K_1^*$, and $(F_i^*, w)$ are tame), $V(F_1^*) \neq \emptyset$ carries **no descent** to $V(K_1^*) \neq \emptyset$ for smooth Artin–Schreier curves and hypersurfaces:
1. **Explicit smooth counterexamples (all primes $p$, all conductors $\beta = v(\pi) \ge 1$, verified in Script Suite 3):**
   - *Genus 0 (arbitrary $\beta = v(\pi) \ge 1$, including nonstandard $\beta > \mathbb{Z}$):* The smooth geometrically integral Artin–Schreier curve
     $$V_\pi : \quad Z^p - \pi^{p-1} Z = t X^p + \pi^p$$
     has an **integral** $F_1^*$-point $(X, Z) = (-\pi t^{-1/p},\, 0) \in \mathcal{O}_{F_1^*}^2$ (as $v(X) = \beta - 1/p > 0$), yet $V_\pi(K_1^*) = \emptyset$ (dividing by $\pi^p$ gives $W^p - W = t U^p + 1$, blocked at $v(U) \ge 0$ by $1 \notin \wp(\mathbb{F}_p)$ and at $v(U) < 0$ by $v(t U^p + 1) \equiv 1 \not\equiv 0 \equiv v(W^p - W) \pmod p$).
   - *Genus 1 (char $p = 2$, supersingular elliptic):* $V_{\mathrm{hg}} : W^2 + W = t(U + t^2 U^3)^2 + 1$ has $V_{\mathrm{hg}}(K_1^*) = \emptyset$ (via $Y = U + t^2 U^3 \in K_1^*$), while Hensel's lemma solves $t V^3 + V + 1 = 0$ in $\mathcal{O}_{F_1^*}^\times$ to produce $(t^{-1/2} V_0, 0) \in V_{\mathrm{hg}}(F_1^*)$.
2. **Collapse of the independent defect barrier:** For any independent Artin–Schreier defect hypersurface $V : Z^p - \pi^{p-1} Z = h(X_1, \dots, X_r)$ ($v(\pi) = \beta > \mathbb{Z}$), $\sigma_{\mathrm{peel}}$ in $F_1^*$ peels $\pi^{-p} h(a)$ to valuation $\ge -1$ (i.e., $w \ge 0$) at **every** $a \in (K_1^*)^r$ using nonstandard $p^N$-th roots in $F_1^* \setminus K_1^*$, completely erasing the nonstandard cut $\Lambda_h \subseteq (-\infty, p\beta - \mathbb{Z})$ by leaving $K_1^*$.
3. **No definable trap and no ring projection:** By `PU1_AND_ROUTE_C.md` Thm 2.1 & Cor 2.2, no $\mathcal{L}_{\mathrm{val}}(t)$-formula transferred by $F_1^* \preceq F_2^*$ can confine a witness $Q \in V(F_1^*)$ to the empty-interior set $K_1^*$. Meanwhile, the $\mathbb{F}_p$-linear integer-part projection $x \mapsto x_{\mathrm{int}}$ from $(F_0, K_0)$ fails multiplicativity and Frobenius ($(t^{1/p})_{\mathrm{int}} = 0$ while $((t^{1/p})^p)_{\mathrm{int}} = t$), so projecting $Q \in V(F_1^*)$ to $K_1^*$ destroys the equation of $V$.

### Obstruction II (Amalgamation / Pair-Lift Catch-22 for Arbitrary $K_1 \subseteq K_2$ ✅)
To prove model-completeness ($K_1 \preceq_\exists K_2$) of $T_{K_0}$, one starts from an **arbitrary** (not-yet-elementary) embedding $K_1 \subseteq K_2$ of models of $T_{K_0}$.
- Taking ultrapowers $(F_0, K_0)^{\mathcal{U}}$ produces only pairs with $K_1^* \preceq K_2^*$ already elementary (circular).
- The only functorial hull on arbitrary embeddings $K_1 \subseteq K_2$ is $(K_1)^{\mathrm{perf}} \subseteq (K_2)^{\mathrm{perf}}$, which **fails** $T_{\mathrm{mc}}$ (`IMMEDIATE_DEFECT_AND_PERFECT_HULL_AUDIT.md` Thm 2.1 ❌).
- By compactness, lifting $K_1 \subseteq K_2$ to $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*) \models T_{\mathrm{pair}}$ (with $K_i \preceq K_i^*$) requires the consistency of $\Sigma_{\mathrm{amalg}}(K_1, K_2)$, which **forces** $K_1 \models \psi(\bar a) \iff K_2 \models \psi(\bar a)$ for every $\mathcal{L}_{\mathrm{val}}(t)$-formula $\varphi$ over $F$ whose trace on $K_0$ is $K_0$-definable by $\psi$ (since `theorem_1_1_main` forces $F_1^* \preceq F_2^*$).
- **Exact Catch-22 ✅:**
  - *Horn A (varieties where $V(F_1^*) \neq \emptyset \not\implies V(K_1^*) \neq \emptyset$, including Artin–Schreier curves/hypersurfaces):* even a free pair embedding $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$ yields only $V(F_1^*) \neq \emptyset$ and cannot descend to $V(K_1^*) \neq \emptyset$.
  - *Horn B (varieties where $V(F_1^*) \neq \emptyset \implies V(K_1^*) \neq \emptyset$, e.g., $C_0$ projective over $\mathbb{F}_p$ with $C_0(\mathbb{F}_p) = \emptyset$, Script Suite 3):* constructing $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$ from an arbitrary $K_1 \subseteq K_2$ already presupposes the exact transfer $V(K_2) \neq \emptyset \implies V(F_1^*) \neq \emptyset$ one seeks to prove.

**Conclusion ❌:** The elementary ultrapower pair $(F_1^*, K_1^*) \subseteq (F_2^*, K_2^*)$ is a dead end for descending independent Artin–Schreier defect; any genuine proof of $K_1 \preceq_\exists K_2$ must work intrinsically inside $K_1 \subseteq K_2$ (preserving the $p$-basis $\{t\}$ and Cartier/moduli obstructions rather than passing to $F_1^*$).
