# Track 1: Immediate Artin–Schreier Defect, Perfect-Hull Audit, and `Q1`/`Q2` on $M = \overline{M_0} \cap E_1$

> **Dependency update.** Arguments below invoking arbitrary-arity purely transcendental immediate transfer from Popescu require a replacement input. The supplied v9 statement and the obstruction in its one-generator proof are audited separately. [Source check and scope](POPESCU_V9_SOURCE_CHECK.md)

*Deliverable archived 9 Dec 2026. Labels: ✅ proved here (or verified at source) · 🟡 sketch / published citation · ❌ disproved · ❓ open. Exact zero-float checks in [`scripts/test_immediate_defect_audit.py`](scripts/test_immediate_defect_audit.py) (all 4 suites pass).*

---

## Executive Summary & Critical Correction

1. **Critical refutation of a standing premise ❌:** For any nonstandard model $K_1^* \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ (even $\aleph_1$-saturated), its algebraic perfect hull $(K_1^*)^{\mathrm{perf}} = \bigcup_{n \in \mathbb{N}} (K_1^*)^{1/p^n}$ is **NOT** a model of Mariana Vicaría's $T_{\mathrm{mc}}$ (refuted by the $\forall\exists$ sentence $\sigma_{\mathrm{peel}}$), and its $\mathbb{Z}$-coarsening $((K_1^*)^{\mathrm{perf}}, w)$ is **NOT** tame (explicit immediate Artin–Schreier defect-$p$ extension $Y^p - Y = s^{-1}$). Hence `theorem_1_1_main` cannot be applied directly to $(K_1^*)^{\mathrm{perf}} \subseteq (E^*)^{\mathrm{perf}}$.
2. **Task 1 ($r=1$ pure `(A1)+(A2)`, no `(A5)`, $\operatorname{cof}(\Lambda) \ge \aleph_1$):**
   - Cut equality $\Lambda_h = (p\Lambda_Z)^\downarrow = (\delta_{k_*} + k_* \Lambda_X)^\downarrow$ and the 5-line $p \nmid k_*$ integral Hensel kill hold unconditionally from `(A1)+(A2)` ✅.
   - For $k_* = p\ell$ with $p \nmid \delta_{p\ell}$, the **$\lambda_{r_0}$-Contraction Theorem** kills the entire strictly interior regime in all degrees $d$ ✅, forcing at least one boundary up to a convex subgroup $C \supseteq \mathbb{Z}$ (either AS-linear $\Lambda_Z = (-\infty, \beta - C)$ or a Hasse-crossing boundary $\Lambda_X = (-\infty, \lambda_{\mathrm{cross}} - C')$).
   - **Exact wall for pure `(A1)+(A2)` ❓:** Boundary 1 with non-additive higher terms admits an explicit infinite Cartier-peeling tower ($Z^2 - \pi Z = \pi(u^2 + u^3) + c_0$, converging to the supersingular elliptic reduction $Y^2 + Y = V^3 + V^2 + \bar c$). Pure `(A1)+(A2)` lacks the moduli/degeneration control supplied by `(A5)` (closing all $r=1$ curves from `(A1)+(A2)` alone would already settle the curve case of `[Kuh25, Open Problem 13]`).
3. **Task 2 (All dimensions $r \ge 1$):**
   - $\Lambda_h = (p\Lambda_Z)^\downarrow$ holds in **all** $r \ge 1$ ✅.
   - The 5-line $p \nmid k_*$ kill lifts to all $r \ge 1$ via 1-coordinate Hasse dominance in $L = K_1^*(X_{\neq i}^*)^h$ + Popescu 2025 🟡, subject to two genuinely higher-dimensional obstructions ($p \mid k_*^{(i)}$ for all $i$, or algebraic-type pc-behavior over non-defectless $L$).
   - **Dependent Defect Theorem (all $r \ge 1$) ✅:** Because $[E^* : (E^*)^p] = p$ with $p$-basis $\{t\}$, passing to the $\lambda$-closure $F_\lambda := K_1^*\langle X_1^*, \dots, X_r^* \rangle_\lambda \subseteq E^*$ satisfies $E^* \cap ((F_\lambda^h)^{\mathrm{perf}})^h = F_\lambda^h$, eliminating **all** dependent defect in one stroke (trading it for algebraic relations among finitely many $\lambda$-coordinates). Independent defect at $r \ge 2$ remains ❓ open.
4. **Task 3 (`Q1`/`Q2` on $M = \overline{M_0} \cap E_1$):**
   - `(Q2) \implies (Q1)` unconditionally ✅ (2-line proof).
   - Unramified and standard-conductor ($m \in \mathbb{Z}_{>0}$) AS extensions of $M$ are **ruled out** ✅; the exact sharp criterion for `(Q1)` failure is $D(b^*, M) < -m/p$ (strictly sharper than $D(r^*, M) \le 0$) ✅.
   - **Partial-$M$ counterexample ✅:** Dropping the full value-group condition $vM = vE_1$ breaks BOTH `(Q1)` and `(Q2)` even for $\lambda$-closed, relatively algebraically closed $M_{\mathrm{part}} = \overline{K_1(s^{\mathbb{Q}})} \cap E_1$. For full $M$ ($vM = vE_1$), `(Q1)` and `(Q2)` remain ❓ open.

---

## 1. The $r = 1$ Pure `(A1)+(A2)` Calibration Test (at $\operatorname{cof}(\Lambda) \ge \aleph_1$)

### 1.1 Exact cut geometry in a $\mathbb{Z}$-group ✅
Let $(E^*, K_1^*)$ be an $\aleph_1$-saturated immediate pair of models of `(A1)+(A2)` ($\Gamma := vK_1^* = vE^*$ a $\mathbb{Z}$-group with least positive element $v(t) = 1$, $K_1^* v = E^* v = \mathbb{F}_p$). For any $z^* \in E^* \setminus K_1^*$, set $\Lambda_z := D(z^*, K_1^*) = \{v(z^* - c) : c \in K_1^*\}$.
- **No maximum & $\mathbb{Z}$-invariance ✅:** If $\lambda = v(z^* - c) \in \Lambda_z$ and $v(d) = \lambda$, pick $r \in \mathbb{F}_p^\times$ matching $\overline{(z^* - c)/d}$; then $v(z^* - c - rd) \ge \lambda + 1$. Thus $\Lambda_z$ has no maximum and $\mathbb{Z} \subseteq H_{\Lambda_z} := \{\gamma \in \Gamma : \gamma + \Lambda_z = \Lambda_z\}$. In particular, $\Lambda_z$ **never** has a supremum in $\Gamma$; "$\sup \Lambda = \beta$" means $\sup(\Lambda/\mathbb{Z}) = \beta/\mathbb{Z}$ in the divisible coarsened group $\Gamma_w = \Gamma / \mathbb{Z}$, i.e., $\Lambda = (-\infty, \beta - \mathbb{Z})$.
- **Uncountable cofinality ✅:** By $\aleph_1$-saturation of $K_1^*$, any countable nested chain of balls $B(a_n, \gamma_n)$ in $K_1^*$ intersects in $K_1^*$, forcing $\operatorname{cof}(\Lambda_z) \ge \aleph_1$.

### 1.2 Cut equality and the 5-line $p \nmid k_*$ Hensel kill ✅
Consider $V : Z^p - \pi^{p-1} Z = h(X)$ ($h \in K_1^*[X]$, $\deg h = d$, $v(\pi) = \beta > 0$) with $(X^*, Z^*) \in \mathcal{O}_{E^*}^2$ and suppose $V(\mathcal{O}_{K_1^*}) = \emptyset$. Write $\wp_\pi(b) := b^p - \pi^{p-1} b$.
1. **Positive-cut bound ✅:** By `FACE_B_AS_DISSOLUTION.md` Thm 1 (which preserves integrality when $(X^*, Z^*) \in \mathcal{O}_{E^*}^2$), $\Lambda_Z \subseteq (-\infty, \beta - \mathbb{Z})$ and $\Lambda_h \subseteq (-\infty, p\beta - \mathbb{Z})$, so $\beta > \mathbb{Z}$. For all $b \in K_1^*$, $p v(Z^* - b) < (p-1)\beta + v(Z^* - b)$, whence $v(h(X^*) - \wp_\pi(b)) = p v(Z^* - b)$.
2. **Cut equality $\Lambda_h = (p\Lambda_Z)^\downarrow$ ✅ (all $r \ge 1$!):** Clearly $(p\Lambda_Z)^\downarrow \subseteq \Lambda_h$. Conversely, let $c \in K_1^*$ with $v(h(X^*) - c) = \gamma$. By `(A2)` (`[AK16, Thm 3.4]`), $\wp_\pi(K_1^*)$ has OAP; pick $b_0 \in K_1^*$ maximizing $v(c - \wp_\pi(b))$ and set $r := c - \wp_\pi(b_0)$. If $\gamma > p v(Z^* - b_0)$, then $v(r) = p v(Z^* - b_0) \in p\Gamma$ with $v(r) < p\beta$. Picking $d \in K_1^*$ with $v(d) = v(Z^* - b_0) < \beta$ and $a \in \mathbb{F}_p^\times$ with $v(r - (ad)^p) > v(r)$ gives $v(r - \wp_\pi(ad)) > v(r)$ (as $(p-1)\beta + v(d) > p v(d)$), contradicting maximality of $b_0$. Hence $\gamma \le p v(Z^* - b_0) \in p\Lambda_Z$. *(Note: this proof never uses $r = 1$.)*
3. **Kaplansky dominance ✅:** Since $K_1^*$ is algebraically maximal (`(A1)`), $X^*$ is a pc-limit of transcendental type; setting $\delta_k := v(\Delta_k h(X^*))$, beyond the $\le \binom{d}{2}$ crossing points in $\Lambda_X$ a unique $k_* \in \{1, \dots, d\}$ minimizes $\delta_k + k\lambda$ for all $\lambda > \lambda_0$ in $\Lambda_X$, giving $v(h(X^*) - h(a)) = \delta_{k_*} + k_* v(X^* - a)$ and $\Lambda_h = (\delta_{k_*} + k_* \Lambda_X)^\downarrow$ (any $c \in K_1^*$ with $v(h(X^*) - c) > \delta_{k_*} + k_* \Lambda_X$ would make $h(X) - c$ witness algebraic type).
4. **5-line $p \nmid k_*$ Hensel kill ✅:** If $p \nmid k_*$, pick $a \in \mathcal{O}_{K_1^*}$ with $\lambda = v(X^* - a) > \lambda_0$, $\rho \in K_1^*$ with $v(\rho) = \lambda$, and $b \in \mathcal{O}_{K_1^*}$ with $p v(Z^* - b) > \delta_{k_*} + k_* \lambda$ (using $\Lambda_h = (p\Lambda_Z)^\downarrow$). Then
   $$\widetilde{F}(U) := \frac{h(a + \rho U) - \wp_\pi(b)}{\Delta_{k_*} h(a)\, \rho^{k_*}} \in \mathcal{O}_{K_1^*}[U]$$
   reduces modulo $\mathfrak{m}_{K_1^*}$ to $U^{k_*} + \bar\alpha_0 \in \mathbb{F}_p[U]$ with root $\overline{(X^* - a)/\rho} \in \mathbb{F}_p^\times$, which is **simple** since $p \nmid k_*$. Hensel's Lemma in $K_1^*$ lifts it to $U_0 \in \mathcal{O}_{K_1^*}^\times$, yielding an exact integral solution $(a + \rho U_0, b) \in \mathcal{O}_{K_1^*}^2$.

### 1.3 Surviving core $k_* = p\ell$: what `(A1)+(A2)` proves and where it stops
**Lemma 1.1 (Boundary dichotomy for $\Lambda_Z$) ✅:** For $\Delta := \beta - \Lambda_Z \subseteq \Gamma_{>0}$,
$$\big(\exists \mu \in \Lambda_Z,\; (p-1)\beta + \mu > p\Lambda_Z\big) \;\iff\; C := \{\gamma \in \Gamma : |\gamma| < \Delta\} \text{ is NOT a convex subgroup of } \Gamma.$$
*Proof.* $(p-1)\beta + (\beta - \delta) > p(\beta - \delta') \iff p\delta' > \delta$. Thus failure for all $\delta \in \Delta$ means $\forall \delta \in \Delta\,\exists \delta' \in \Delta\,(p\delta' \le \delta)$, which (since $\mathbb{Z} \subseteq C$ always) holds iff $C$ is closed under multiplication by $p$, iff $C$ is a convex subgroup (equivalently $\Lambda_Z = (-\infty, \beta - C)$). ∎

**Theorem 1.2 ($\lambda_{r_0}$-Contraction for $k_* = p\ell$, $p \nmid \delta_{p\ell}$, all $\ell \ge 1$) ✅:**
Suppose $k_* = p\ell$ and $\delta_{p\ell} \equiv r_0 \pmod p$ with $1 \le r_0 \le p-1$. Write $\Lambda_h = (\delta_{p\ell} + p\ell \Lambda_X)^\downarrow$. Call $(X^*, Z^*)$ *strictly interior* if:
- (i) $\Lambda_Z$ is not of the form $(-\infty, \beta - C)$ for any convex subgroup $C \supseteq \mathbb{Z}$ (so $\exists b \in K_1^*$ with $v(Z^* - b) = \mu$ and $(p-1)\beta + \mu > \Lambda_h$), AND
- (ii) $\exists \lambda \in \Lambda_X$ ($\lambda > \lambda_0$) such that for all $k \neq p\ell$, $\delta_k + k\lambda > \Lambda_h$ (i.e., $\Lambda_X$ is bounded away from every Hasse-crossing point $\lambda_{\mathrm{cross}}$).

*Then no strictly interior counterexample exists.*
*Proof.* Pick $b \in K_1^*$ as in (i) and $a \in K_1^*$ with $v(X^* - a) = \lambda$ as in (ii). Subtracting $\wp_\pi(b)$ from $(Z^*)^p - \pi^{p-1} Z^* = h(X^*)$ and taking the $t^{r_0}$-component $\lambda_{r_0}$ in the $p$-basis $\{1, t, \dots, t^{p-1}\}$ of $E^*$ kills $(Z^* - b)^p$ (which lies in $(E^*)^p$):
$$t^{r_0}\lambda_{r_0}\big(h(X^*) - h(a)\big)^p + t^{r_0}\lambda_{r_0}\big(h(a) - \wp_\pi(b)\big)^p = t^{r_0}\lambda_{r_0}\big(-\pi^{p-1}(Z^* - b)\big)^p.$$
The RHS has valuation $\ge (p-1)\beta + \mu > \Lambda_h$. On the LHS, every $k \neq p\ell$ term of $h(X^*) - h(a) = \sum_{k=1}^d \Delta_k h(a)(X^* - a)^k$ has valuation $\delta_k + k\lambda > \Lambda_h$, so its $t^{r_0}$-component also has valuation $> \Lambda_h$. Since $(X^* - a)^{p\ell} = ((X^* - a)^\ell)^p \in (E^*)^p$, the $k = p\ell$ term contributes $t^{r_0}\big(\lambda_{r_0}(\Delta_{p\ell} h(a)) (X^* - a)^\ell\big)^p$. Setting $c_0 := \lambda_{r_0}(\Delta_{p\ell} h(a)) \in K_1^*$ (with $r_0 + p v(c_0) = \delta_{p\ell}$) and $e_0 := \lambda_{r_0}(h(a) - \wp_\pi(b)) \in K_1^*$, we obtain
$$r_0 + p\, v\big(c_0 (X^* - a)^\ell + e_0\big) > \Lambda_h = (\delta_{p\ell} + p\ell \Lambda_X)^\downarrow \;\implies\; v\big((X^* - a)^\ell + c_0^{-1} e_0\big) > \ell \Lambda_X.$$
Since $q(X) := (X - a)^\ell + c_0^{-1} e_0 \in K_1^*[X]$ has $D(q(X^*), K_1^*) = (\ell \Lambda_X)^\downarrow$, this forces $(a_\nu)$ to be of algebraic type, contradicting algebraic maximality of $K_1^*$ (`(A1)`). ∎

**Additive subcase ✅:** For additive $h(X) = \sum_{i=0}^d c_i X^{p^i} + c_{-1}$, at most $d$ invertible Cartier steps $Y \mapsto Y - \lambda_0(c_i) X^{p^{i-1}}$ put $Y^p - Y = c_0 X + \sum_{i=1}^d \widetilde{c}_i X^{p^i} + r$ into Cartier normal form with $\lambda_0(\widetilde{c}_i) = 0$ ($p \nmid v(\widetilde{c}_i)$). For $h(X) = t X^p + c_0$, `(A2)` OAP closes **all** cases unconditionally (including Boundary 1) by parity of $v(Y^p - Y) \equiv 0$ vs $v(t U^p) \equiv 1 \pmod p$. For $W^2 - W = t U^2 + t U + 1$ (verified obstructed over $\mathbb{F}_2((t))$ by dual $g = 1/(t(1+t))$, Script Test 1), the same parity argument forbids solutions in any immediate $E^*/K_1^*$.

**Exact obstruction where pure `(A1)+(A2)` gets stuck ❓:**
At **Boundary 1** ($\Lambda_Z = (-\infty, \beta - C)$) with $p \mid \delta_{p\ell}$ and non-additive higher terms (note by Lucas's Theorem $\binom{n}{p\ell} \equiv \binom{\lfloor n/p\rfloor}{\ell} \pmod p$, Script Test 4, non-$p$-th powers like $X^3$ contribute to $\Delta_2$), consider the genus-1 curve in char 2:
$$V : \quad Z^2 - \pi Z = \pi(u^2 + u^3) + c_0 \qquad \big(\pi \in \textstyle\bigcap_{n \ge 1} (K_1^*)^{2^n},\; v(\pi) = \beta > \mathbb{Z}\big).$$
Alternating Cartier peels $Z \mapsto Z + \pi^{h_n} v$ and linear-term shifts $v \mapsto v + \pi^{d_n}$ generates an **infinite peeling tower** (verified exactly in Script Test 2):
$$h_n = \frac{4^{n+1} - 1}{6 \cdot 4^n} \longrightarrow \frac{2}{3}, \qquad d_n = \frac{4^{n+1} - 1}{3 \cdot 4^{n+1}} \longrightarrow \frac{1}{3}, \qquad v(c_2^{(n)}) = (1 + d_n)\beta \longrightarrow \frac{4}{3}\beta,$$
with constant term $c_0$ preserved identically; at the limit scale $u = \pi^{1/3} V$, $Z = \pi Y$, this degenerates to the supersingular elliptic curve $Y^2 + Y = V^3 + V^2 + \bar c$ over $\mathbb{F}_2$ (which has **0 affine $\mathbb{F}_2$-points** for $\bar c = 1$, only a projective point at $\infty$). Pure `(A1)+(A2)` provides OAP for additive polynomials and extremality of polynomial value sets, **not** moduli/geometric control of nonstandard-length peeling limits of genus $g \ge 1$ curves (the exact role of `(A5)` in `T3`). Closing all $r = 1$ curves from pure `(A1)+(A2)` alone remains ❓ open (the curve case of `[Kuh25, Open Problem 13]`).

---

## 2. Lifting to All Dimensions $r \ge 1$ & Audit of the Perfect-Hull Premise

### 2.1 Refutation of $(K_1^*)^{\mathrm{perf}} \models T_{\mathrm{mc}}$ and tameness of $((K_1^*)^{\mathrm{perf}}, w)$ ❌
**Theorem 2.1 (Refutation ✅):** Let $K_1^*$ be **any** nonstandard model of `(A1)` (in particular, any nonstandard $\aleph_1$-saturated $K_1^* \models \mathrm{Th}(\mathbb{F}_p((t)), t)$), let $F := (K_1^*)^{\mathrm{perf}} = \bigcup_{n \in \mathbb{N}} (K_1^*)^{1/p^n}$, and let $w$ be its $\mathbb{Z}[1/p]$-coarsening (with $\Gamma_w = \Gamma / \mathbb{Z}$ divisible and $Fw = F_0 = \mathbb{F}_p((t))^{\mathrm{perf}}$). Then:
1. **$F \not\equiv F_0$, hence $F \not\models T_{\mathrm{mc}}$ ❌:** The $\forall\exists$ $\mathcal{L}_{\mathrm{val}}(t)$-sentence
   $$\sigma_{\mathrm{peel}} :\equiv \forall x\,\exists y\;\big(v(x - (y^p - y)) \ge -v(t)\big)$$
   holds in $F_0$ (for every term $c t^{-m/p^N}$, pick $k$ with $m/p^{N+k} \le 1$ and peel via $y = c\sum_{j=1}^k t^{-m/p^{N+j}}$, Script Test 3), hence is a theorem of Mariana's $T_{\mathrm{mc}}$ by `theorem_1_1_main`. Yet $\sigma_{\mathrm{peel}}$ **fails** in $F$: pick $s \in K_1^*$ with $v(s) > \mathbb{Z}$ and $p \nmid v(s)$ (e.g. $s = t u^p$ with $v(u) > \mathbb{Z}$). If $y \in (K_1^*)^{1/p^n}$ satisfied $v(s^{-1} - (y^p - y)) \ge -1$, setting $z := y^{p^n} \in K_1^*$ and $c := \sum_{j=0}^{n-1} s^{-p^j} \in K_1^*$ (so $c^p - c = s^{-p^n} - s^{-1}$, Script Test 3) gives $b := z - c \in K_1^*$ with
   $$v\big(s^{-1} - (b^p - b)\big) = v\big(s^{-p^n} - (z^p - z)\big) \ge -p^n > -v(s),$$
   forcing $v(b^p - b) = -v(s) < 0$, impossible since $v(b^p - b) < 0 \implies v(b^p - b) = p v(b) \in p\Gamma$.
2. **$(F, w)$ is NOT algebraically maximal, hence NOT tame ❌:** With the same $s$, the sequence $y_k := \sum_{j=1}^k s^{-1/p^j} \in F$ is pseudo-Cauchy for $w$ with $w(y_{k+1} - y_k) = -w(s)/p^{k+1}$ strictly increasing and $w(y_k^p - y_k - s^{-1}) = -w(s)/p^k$ strictly increasing (algebraic type for $Y^p - Y - s^{-1}$). If $a \in (K_1^*)^{1/p^n}$ were a pseudo-limit of $(y_k)$, then taking $k = n + 1$ gives $w(a^p - a - s^{-1}) \ge -w(s)/p^{n+1}$, so raising to $p^n$ and setting $b = a^{p^n} - \sum_{j=0}^{n-1} s^{-p^j} \in K_1^*$ gives $w(s^{-1} - (b^p - b)) \ge -w(s)/p > -w(s)$, hence $v(s^{-1} - \wp(b)) > -v(s)$, same contradiction! Thus $F(y)/F$ ($y^p - y = s^{-1}$) is an **immediate Artin–Schreier defect-$p$ extension for $w$**. ∎

*Diagnosis:* Jahnke–Kartas Lemma 4.1.1 (`PerfectoidCoarsening.lean`) requires $v(t)$ to be cofinal (or nonstandard $p^N$-th roots in an ultrapower $F_0^{\mathcal{U}} \supsetneq (K_1^*)^{\mathrm{perf}}$). Thus Mariana's `theorem_1_1_main` applies to models $F_1^* \preceq F_2^*$ of $T_{\mathrm{mc}}$, **not** to $(K_1^*)^{\mathrm{perf}} \subseteq (E^*)^{\mathrm{perf}}$. (Note: $K_1^* w = E^* w = \mathbb{F}_p((t))$ and divisibility of $\Gamma_w$ remain ✅ true.)

### 2.2 Lifting the $p \nmid k_*$ Hensel kill to all $r \ge 1$ ✅ / ❓
Let $Z^p - \pi^{p-1} Z = h(X_1, \dots, X_r)$ over $(E^*, K_1^*)$ with $X^* = (X_1^*, \dots, X_r^*)$ algebraically independent over $K_1^*$.
- **Cut equality $\Lambda_h = (p\Lambda_Z)^\downarrow$ ✅** lifts verbatim from §1.2(2) to all $r \ge 1$.
- **1-Coordinate Hasse-Dominance Hensel Kill (all $r \ge 1$) ✅ (modulo Popescu 2025 🟡):** Fix $i \in \{1, \dots, r\}$ and set $L := K_1^*(X_{\neq i}^*)^h$. If there exist $a_i \in L$ (with $u_i := X_i^* - a_i$, $v(u_i) = \lambda_i$), $b \in L$, and an index $k_* \ge 1$ with **$p \nmid k_*$** such that:
  1. $v(\Delta_{k_*}^{(i)} h(X_{\neq i}^*, a_i)) + k_* \lambda_i < v(\Delta_k^{(i)} h(X_{\neq i}^*, a_i)) + k \lambda_i$ for all $k \neq k_*$, AND
  2. $v(h(X^*) - \wp_\pi(b)) > v(\Delta_{k_*}^{(i)} h(X_{\neq i}^*, a_i)) + k_* \lambda_i$,
  then rescaling $U = (X_i - a_i)/\rho$ ($v(\rho) = \lambda_i$) produces $\widetilde{F}(U) \in \mathcal{O}_L[U]$ reducing to $U^{k_*} + \bar\alpha_0$ with simple root $\overline{u_i/\rho} \in \mathbb{F}_p^\times$. Hensel's Lemma **inside $L$** yields $X_i^{\mathrm{new}} \in L$ with $(X_{\neq i}^*, X_i^{\mathrm{new}}, b) \in V(L)$, and Popescu 2025 ($K_1^* \preceq_\exists L$, `arXiv:2206.00472` 🟡) transfers to $V(K_1^*) \neq \emptyset$.
- **Two genuine $r \ge 2$ obstructions ❓:** Unlike $r = 1$, $L = K_1^*(X_{\neq i}^*)^h$ is **not** algebraically maximal (transcendence defect in $X_{\neq i}^*$ creates algebraic-type pc-sequences over $L$). Thus automatic Kaplansky dominance can fail in $r \ge 2$ if either (a) $p \mid k_*^{(i)}$ for every $i = 1, \dots, r$, OR (b) $X_i^*$ is shadowed by an immediate algebraic defect element over $L$, OR $D(h(X^*), L)$ strictly exceeds $\{v(h(X^*) - h(X_{\neq i}^*, a_i)) : a_i \in L\}$.

### 2.3 Dependent vs. Independent Defect Split in all dimensions $r \ge 1$ ✅ / ❓
Let $F := K_1^*(X_1^*, \dots, X_r^*) \subseteq E^*$ and let $F^h(y^*)/F^h$ be an immediate Artin–Schreier defect-$p$ extension inside $E^*$. Kuhlmann's split into *dependent* ($y^* \in ((F^h)^{\mathrm{perf}})^h$) vs *independent* ($y^* \notin ((F^h)^{\mathrm{perf}})^h$) is intrinsic and does not rely on §2.1.

**Theorem 2.2 (Elimination of Dependent Defect via $\lambda$-Closure, all $r \ge 1$) ✅:**
Let $F_\lambda := K_1^*\langle X_1^*, \dots, X_r^* \rangle_\lambda \subseteq E^*$ be the smallest $\lambda$-closed subfield of $E^*$ containing $F$. Then:
$$E^* \cap \big((F_\lambda^h)^{\mathrm{perf}}\big)^h \;=\; F_\lambda^h.$$
*Proof.* Since $F_\lambda$ has $p$-basis $\{t\}$ and $F_\lambda^h / F_\lambda$ is separable algebraic, $F_\lambda^h$ also has $p$-basis $\{t\}$. Hence $(F_\lambda^h)^{1/p^n} = F_\lambda^h(t^{1/p^n})$, which is finite of degree $p^n$ over the henselian field $F_\lambda^h$, hence already henselian: $((F_\lambda^h)^{1/p^n})^h = F_\lambda^h(t^{1/p^n})$. If $y^* \in E^* \cap F_\lambda^h(t^{1/p^n})$, write $y^* = \sum_{j=0}^{p^n - 1} c_j t^{j/p^n}$ with $c_j \in F_\lambda^h \subseteq E^*$. Because $v(t^{j/p^n}) = j/p^n$ ($0 \le j < p^n$) are pairwise distinct modulo $\Gamma_{E^*}$, $\{1, t^{1/p^n}, \dots, t^{(p^n-1)/p^n}\}$ is linearly independent over $E^*$, forcing $c_j = 0$ for $j \ge 1$ and $y^* = c_0 \in F_\lambda^h$. ∎

- **Consequence for Dependent Defect ✅:** Every dependent defect root $y^* \in E^*$ over $F^h$ lies in $F_\lambda^h$, hence already in $F_m^h$ for a finite $\lambda$-prolongation $F_m = K_1^*(\{\lambda_{\underline i}(X_j^*) : |\underline i| \le m\})$. If $F_m / K_1^*$ is purely transcendental, Popescu 2025 kills $V$ immediately; otherwise the dependent defect has been converted into an algebraic relation among $\lambda$-coordinates (reducing to **independent** defect in $F_\lambda$).
- **Independent Defect ($y^* \notin ((F_\lambda^h)^{\mathrm{perf}})^h$) ❓:** By $\aleph_1$-saturation, $\operatorname{cof}(D(y^*, K_1^*)) \ge \aleph_1$ and $H_\Lambda \supseteq \mathbb{Z}$ (either $H_\Lambda = \mathbb{Z}$ with uncountable cofinality, or $H_\Lambda / \mathbb{Z}$ is a nontrivial divisible convex subgroup of $\Gamma_w$). Because Theorem 2.1 refutes $(K_1^*)^{\mathrm{perf}} \preceq (E^*)^{\mathrm{perf}}$ via $T_{\mathrm{mc}}$, closing independent defect at $r \ge 2$ remains ❓ open (matching the Face B / nonstandard Cartier-peeling wall).

---

## 3. Audit of `(Q1)` and `(Q2)` on $M = \overline{M_0} \cap E_1$ (`EXTREMALITY_IMMEDIATE_TEST.md` §3b)

Recall: $K_1 \subseteq E_1$ is cofinal with $E_1 \models \text{(A1)+(A2)}$ (residue of $\aleph_1$-saturated $E^*$ at $\Delta = \operatorname{conv}(vK_1)$), $M_0 = K_1(\{\bar u_{i,k}\})$ realizes a $\mathbb{Q}$-basis of $vE_1/vK_1$ via $\lambda$-towers, and $M = \overline{M_0} \cap E_1$ is $\lambda$-closed, henselian, relatively algebraically closed in $E_1$, with $vM = vE_1$, $Mv = \mathbb{F}_p$, and $K_1 \preceq_\exists M$.

### 3.1 Logical relation and sharp criterion for `(Q1)` ✅
1. **`(Q2) \implies (Q1)` unconditionally ✅:** If $M$ is extremal and $f(Y) \in M[Y]$ defines an immediate algebraic extension $M(\alpha)/M$ via an algebraic-type pc-sequence $(a_\nu)$ without limit in $M$, rescaling to $\mathcal{O}_M$ yields $v(f(\mathcal{O}_M))$ with no maximum, contradicting extremality. (In particular, any counterexample to `(Q1)` also refutes `(Q2)`.)
2. **Elimination of unramified & standard-conductor cases + sharp criterion ✅:**
   Let $M(\alpha)/M$ be a degree-$p$ Artin–Schreier extension ($\alpha^p - \alpha = a \in M$, $\alpha \notin M$, hence $\alpha \notin E_1$). Since $E_1$ is defectless, $v(\alpha - E_1)$ attains a maximum at some $b^* \in E_1$; set $r^* := a - \wp(b^*) \in E_1$.
   - **Unramified $E_1(\alpha)/E_1$ ($v(r^*) = 0$) is impossible ✅:** Pick $c \in \mathbb{F}_p \subset M$ with $r^* - c \in \mathfrak{m}_{E_1} \subseteq \wp(E_1)$; then $a - c \in \wp(E_1) \cap M = \wp(M)$, say $a - c = \wp(b_0)$ ($b_0 \in M$), making $M(\alpha)/M$ unramified, not immediate.
   - **Standard-conductor ramified $E_1(\alpha)/E_1$ ($v(r^*) = -m$, $m \in \mathbb{Z}_{>0}$, $p \nmid m$) is impossible ✅:** Truncating the finite Laurent tail gives $q \in \mathbb{F}_p[t^{-1}] \subset M$ with $r^* - q \in \mathfrak{m}_{E_1} \subseteq \wp(E_1)$, so $a - q \in \wp(E_1) \cap M = \wp(M)$, yielding $b_0 \in M$ with $v(a - \wp(b_0)) = -m \notin p\Gamma_M$, making $M(\alpha)/M$ ramified, not immediate.
   - **Sharp Criterion ✅:** $M(\alpha)/M$ is an **immediate** Artin–Schreier defect-$p$ extension **if and only if** $v(r^*) = -m$ with $m \in \Gamma_M \setminus \mathbb{Z}$, $p \nmid m$, AND
     $$D(b^*, M) \;<\; -\frac{m}{p}.$$
     *(Proof: for any $b \in M$, $a - \wp(b) = r^* + \wp(b^* - b)$. If $v(b^* - b) > -m/p$, then $v(a - \wp(b)) = -m \notin p\Gamma_M$, so $e(M(\alpha)/M) = p$; if $v(b^* - b) < -m/p$ for all $b \in M$, then $v(\alpha - b) = v(b^* - b) \in \Gamma_M$ has no maximum since $E_1/M$ is immediate, so $M(\alpha)/M$ is immediate.)* This sharpens the earlier diagnostic $D(r^*, M) \le 0$.

### 3.2 Explicit Counterexample when $vM \subsetneq vE_1$ ✅, and Exact Open Status for Full $M$ ❓
**Proposition 3.1 (Failure of `(Q1)` & `(Q2)` without full value group $vM = vE_1$) ✅:**
Let $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ be countable nonstandard and $E^* \succ K_1$ $\aleph_1$-saturated, $E_1 = E^* w_\Delta$. The countable type
$$p(x) := \{n < v(x) < \beta : n \in \mathbb{N},\, \beta \in (\Gamma_{K_1} \setminus \mathbb{Z})_{>0}\} \cup \{\exists y\,(x = y^{n!}) : n \ge 1\} \cup \{\forall b\,(v(x^{-1} - \wp(b)) < -n) : n \ge 1\}$$
is finitely satisfiable in $K_1$ via $x = t^{q \cdot N!}$ with prime $q > \max(N, p)$ (verified in Script Test 3). Let $s \in E_1$ realize $p(x)$ ($\gamma := v(s)$), and set $M_{\mathrm{part}} := \overline{K_1(s^{\mathbb{Q}})} \cap E_1$. Then $M_{\mathrm{part}}$ is $\lambda$-closed, henselian, relatively algebraically closed in $E_1$, with $K_1 \preceq_\exists M_{\mathrm{part}}$, YET $M_{\mathrm{part}}$ **fails both `(Q1)` and `(Q2)`** at $f(Y) = Y^p - Y - s^{-1}$:
- Every $a \in M_{\mathrm{part}}$ lies in a finite extension $L / K_1(s^{1/N})^h$, whose value group $\Gamma_L \subseteq \Gamma_{K_1} + \frac{1}{D}\mathbb{Z}\gamma$ has **empty intersection** with $(-\gamma/D, -\mathbb{Z})$ (since $\mathbb{Z} < \gamma < (\Gamma_{K_1}\setminus\mathbb{Z})_{>0}$).
- Since $v(s^{-1} - \wp(E_1)) < -\mathbb{Z}$, we get $\{v(s^{-1} - \wp(a)) : a \in M_{\mathrm{part}}\} = \{-\gamma/p^k : k \ge 1\}^\downarrow$, which has **no maximum** (failing `(Q2)`), and $(y_k = \sum_{j=1}^k s^{-1/p^j})$ defines an immediate Artin–Schreier defect-$p$ extension of $M_{\mathrm{part}}$ (failing `(Q1)`). ∎

**Status of `(Q1)` and `(Q2)` for full $M = \overline{M_0} \cap E_1$ (with $vM = vE_1$) ❓:**
In $E_1$, extremality forces $b_s \in E_1$ maximizing $v(s^{-1} - \wp(b))$ to produce a new conductor value $m = \delta_s = -v(r_s)$ with $\mathbb{Z} < \delta_s < \gamma/p^k$ ($\forall k$), which **must** belong to $vE_1 = vM$! Thus Proposition 3.1's value-group gap vanishes when $vM = vE_1$. Proving or refuting `(Q1)` for full $M$ reduces precisely to whether the $\mathbb{Q}$-basis generators $\{\bar u_{i,k}\}$ of $M_0$ can be chosen (or inevitably fail) to force $D(b^*, M) < -m/p$, i.e., $r^* - M \cap \wp(E_1) = \emptyset$ above valuation $-m$. Notably, Proposition 3.1 proves that **any** positive proof of `(Q1)`/`(Q2)` for $M$ must genuinely use the full equality $vM = vE_1$ (not merely $\lambda$-closure + relative algebraic closure + zero transcendence defect).
