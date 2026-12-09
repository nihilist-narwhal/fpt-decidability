# Face B Test: Artin–Schreier Hypersurfaces in Immediate Extensions — Positive-Cut & Smooth-Pole Dissolution in All Dimensions (9 Dec 2026)

*Attacking Face B from [T3_AUDIT_AND_D2_FRONTIER.md](T3_AUDIT_AND_D2_FRONTIER.md): testing $V : y^p - y = P(x_1, \dots, x_r)/Q(x_1, \dots, x_r)$ over an immediate extension $E/K_1$ of henselian defectless valued fields of char $p$ with residue field $\mathbb{F}_p$.*

Labels: ✅ proved here · 🟡 published citation hypothesis to double-check · ❓ open.

---

## 1. Setup

Let $K_1 \subseteq E$ be an **immediate** extension ($vE = vK_1$, $Ev = K_1 v = \mathbb{F}_p$) of henselian defectless valued fields of characteristic $p > 0$.
Let $P, Q \in \mathcal{O}_{K_1}[x_1, \dots, x_r]$ and consider the Artin–Schreier hypersurface:
$$V : \quad y^p - y = g(x_1, \dots, x_r) := \frac{P(x_1, \dots, x_r)}{Q(x_1, \dots, x_r)}.$$
Suppose $(x^*, y^*) \in V(E)$ with $x^* = (x_1^*, \dots, x_r^*) \in \mathcal{O}_E^r$ algebraically independent over $K_1$ and $Q(x^*) \neq 0$.

*External input used:* For any purely transcendental immediate extension $K_1(u_1^*, \dots, u_r^*)/K_1$, $K_1 \preceq_\exists K_1(u^*)^h$ (Popescu, *Manuscripta Math.* 2025, `arXiv:2206.00472`, Thm. 4 / `arXiv:2507.06743`, Cor. 15 🟡).

---

## 2. Theorem 1 (Positive-Cut Collapse, all $r \ge 1$) ✅

**Theorem 1.** *If there exists $c_0 \in K_1$ such that $v(g(x^*) - c_0) > 0$, then $V(K_1) \neq \emptyset$.*

*Proof.*
1. Since $g(x^*) = (y^*)^p - y^* \in \wp(E)$ and $g(x^*) - c_0 \in \mathfrak{m}_E \subseteq \wp(E)$ (Hensel's Lemma in $E$), we have $c_0 \in \wp(E) \cap K_1 = \wp(K_1)$ (as $K_1$ is relatively algebraically closed in $E$).
2. The existential $\mathcal{L}_{\mathrm{val}}(K_1)$-formula $\exists x \in \mathcal{O}^r\ (Q(x) \neq 0 \wedge v(P(x) - c_0 Q(x)) > v(Q(x)))$ holds in $K_1(x^*)^h$ (witnessed by $x^*$), hence in $K_1$ by $K_1 \preceq_\exists K_1(x^*)^h$.
3. Picking such $a \in \mathcal{O}_{K_1}^r$, we get $g(a) - c_0 \in \mathfrak{m}_{K_1} \subseteq \wp(K_1)$, so $g(a) \in c_0 + \wp(K_1) = \wp(K_1)$, yielding $y \in K_1$ with $y^p - y = g(a)$. ∎

**Corollary 1.1 ✅.** Any counterexample $(x^*, y^*) \in V(E)$ to $V(K_1) \neq \emptyset$ must satisfy:
- $v(g(x^*) - K_1) \le 0$ and $v(y^* - K_1) \le 0$ (in particular $v(y^*) = -\beta < 0$ and $v(Q(x^*)) = \gamma > 0$, since $v(Q(x^*)) = 0 \implies g(x^*) \in \mathcal{O}_E \implies v(g(x^*) - c_0) > 0$ for some $c_0 \in \mathbb{F}_p \subset K_1$);
- $K_1(x^*, y^*)^h / K_1(x^*)^h$ is a genuine **Artin–Schreier defect-$p$** extension (if $y^* \in K_1(x^*)^h$, then $K_1 \preceq_\exists K_1(x^*)^h$ gives $V(K_1) \neq \emptyset$ directly).

---

## 3. Theorem 2 (Smooth-Pole Dissolution, all $r \ge 1$) ✅

**Theorem 2.** *In the setting of §1 with $v(y^*) = -\beta < 0$ and $v(Q(x^*)) = \gamma > 0$: if for some $i \in \{1, \dots, r\}$,*
$$\frac{\partial Q}{\partial x_i}(x^*) \in \mathcal{O}_E^\times$$
*(i.e., the specialization $\bar{x}^* \in \mathbb{F}_p^r$ is a **smooth** point of the special-fibre polar hypersurface $\bar{Q} = 0$ over $\mathbb{F}_p$), then $K_1(x^*, y^*)^h = K_1(u^*)^h$ for a shifted transcendence basis $u^*$, dissolving the Artin–Schreier defect completely and yielding $V(K_1) \neq \emptyset$.*

*Proof.*
1. Write $\delta := v(P(x^*)) \ge 0$, so $\delta - \gamma = v(g(x^*)) = v((y^*)^p - y^*) = -p\beta < 0$. Since $vE = vK_1$, pick $\pi, \rho \in K_1^\times$ with $v(\pi) = \beta > 0$ and $v(\rho) = \gamma > 0$.
2. Set $z^* := \pi y^* \in \mathcal{O}_E^\times$, and define the shifted coordinates $u^* \in \mathcal{O}_E^r$ by
   $$u_i^* := x_i^* + \rho z^*, \qquad u_j^* := x_j^* \quad (j \neq i).$$
3. Consider the polynomial in $Z$ over $K_1(u^*)$:
   $$G(Z) := \frac{Q(u^* - \rho Z e_i)}{\rho}\,(Z^p - \pi^{p-1} Z) - \frac{\pi^p}{\rho}\,P(u^* - \rho Z e_i).$$
4. **Integrality $G(Z) \in \mathcal{O}_{K_1(u^*)}[Z]$:** Using Hasse derivatives $\Delta_k^{(Q)}, \Delta_k^{(P)} \in \mathcal{O}_{K_1}[x]$ (valid in all char $p > 0$):
   - $\frac{Q(u^* - \rho Z e_i)}{\rho} = \frac{Q(u^*)}{\rho} + \sum_{k \ge 1} (-1)^k \rho^{k-1} \Delta_k^{(Q)}(u^*) Z^k$. All $k \ge 1$ coefficients lie in $\mathcal{O}_{K_1(u^*)}$. For $k = 0$, $Q(u^*) = Q(x^*) + \sum_{k \ge 1} \rho^k (z^*)^k \Delta_k^{(Q)}(x^*)$ has valuation $\ge \gamma = v(\rho)$, so $Q(u^*)/\rho \in \mathcal{O}_{K_1(u^*)}$.
   - $\frac{\pi^p}{\rho} P(u^* - \rho Z e_i) = \frac{\pi^p}{\rho} P(u^*) + \sum_{k \ge 1} (-1)^k \pi^p \rho^{k-1} \Delta_k^{(P)}(u^*) Z^k$. For $k \ge 1$, $v(\pi^p \rho^{k-1}) = p\beta + (k-1)\gamma > 0$. For $k = 0$, $v(\frac{\pi^p}{\rho} P(x^*)) = p\beta - \gamma + \delta = 0$, and for $k \ge 1$ the shift terms $\frac{\pi^p}{\rho} \rho^k (z^*)^k \Delta_k^{(P)}(x^*)$ have valuation $\ge p\beta + (k-1)\gamma > 0$. Hence $\frac{\pi^p}{\rho} P(u^*) \in \mathcal{O}_{K_1(u^*)}^\times$.
5. **Simple Hensel root at $z^*$:** Clearly $G(z^*) = \frac{\pi^p}{\rho}\big(Q(x^*)((y^*)^p - y^*) - P(x^*)\big) = 0$. Differentiating with respect to $Z$ at $z^*$:
   $$G'(z^*) = -Q_{x_i}(x^*)\big((z^*)^p - \pi^{p-1} z^*\big) - \frac{Q(x^*)}{\rho}\,\pi^{p-1} + \pi^p P_{x_i}(x^*).$$
   The second term has valuation $(p-1)\beta > 0$ and the third has valuation $\ge p\beta > 0$. Since $z^* \in \mathcal{O}_E^\times$ and $Q_{x_i}(x^*) \in \mathcal{O}_E^\times$, we get $G'(z^*) \in \mathcal{O}_E^\times$.
6. **Conclusion:** Since $Ev = \mathbb{F}_p = K_1(u^*)v$, the residue $\bar{z}^* \in \mathbb{F}_p$ is a simple root of $\bar{G}(Z)$ over $K_1(u^*)v$. By Hensel's Lemma, $z^* \in K_1(u^*)^h$, so $K_1(x^*, y^*)^h = K_1(u^*)^h$. Because $z^*$ is algebraic over $K_1(u^*)$ and $\mathrm{trdeg}(K_1(x^*, y^*)/K_1) = r$, $u_1^*, \dots, u_r^*$ are algebraically independent over $K_1$. By $K_1 \preceq_\exists K_1(u^*)^h$, $V(K_1) \neq \emptyset$. ∎

*(Note: Neither Theorem 1 nor Theorem 2 even uses `(A2)` extremality or `(A5)`!)*

---

## 4. The exact surviving obstruction: singular / wild polar hypersurfaces ❓

The **only** Artin–Schreier hypersurface case that escapes Theorems 1 and 2 is when
$$\nabla \bar{Q}(\bar{x}^*) = 0 \quad \text{in } \mathbb{F}_p^r,$$
i.e., $x^*$ specializes to a **singular point** of the special-fibre polar hypersurface $\bar{Q} = 0$ — in particular:
- **Inseparable / multiplicity-$p$ polar hypersurface:** e.g. $Q(x_1, x_2) = x_1^p + t x_2^p + \dots$ (where $\nabla \bar{Q} \equiv 0$ identically!), or
- **Genuine singular point of $\bar{Q} = 0$:** e.g. $Q(x_1, x_2) = x_1^2 + x_2^3$ at $(0, 0)$ (where $v(Q_{x_1}(x^*)), v(Q_{x_2}(x^*)) > 0$).

**Convergence of Face A and Face B:**
- Smooth polar hypersurfaces are now closed in **all dimensions $r \ge 1$** (Theorem 2).
- The surviving Face B obstruction ($\nabla \bar{Q}(\bar{x}^*) = 0$ in nonstandard rank $\ge 2$) is the **exact valuation-theoretic twin** of the Face A obstruction (`W47-A`: wild/non-toroidal singular strata of the special fibre).
- **Next concrete test on this surviving case:** test $Q(x_1, x_2) = x_1^p + t x_2^p$ (purely inseparable polar curve, $\nabla \bar{Q} \equiv 0$) in $y^p - y = P(x_1, x_2)/(x_1^p + t x_2^p)$: apply 1 step of $\lambda$-descent on $x_1, x_2$ (or Cartier peeling on $y$) to see whether $\nabla \bar{Q}$ becomes a unit after $\lambda$-descent, or whether a wild tower can keep $\nabla \bar{Q} \equiv 0$ at every level.
