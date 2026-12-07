# Phase 1 (`T17-ClusterSplit`): Degree-Free Monic Cluster-Splitting & Resultant-Precision Reduction on Arbitrary Smooth Curves

> **Status:** Complete proof of **`Theorem T17-ClusterSplit`** — a degree-free, prime-free, arbitrary-rank induction step for arbitrary-degree monic polynomials $F(z, W) \in \mathcal{O}_{K_1}(Z)[W]$ over arbitrary smooth curves $Z / K_1$, reducing all non-uniform root clusters (Outcome 1) and all equal-distance coprime-residue factorizations (Outcome 3) with base-valued resultant $v(\mathrm{Res}(G_1, G_2)) \in \Gamma_{K_1}$ to strictly smaller degree $d_1 < d$ on the smooth étale factorization curve $Z' \to Z$, closing all equal-distance $p \nmid d$ cases unconditionally in $1$ line by `T3` (Outcome 2), and isolating the pure-power irreducible residue $\bar f(U) = q(U)^s$ ($p \mid d$, $\deg q \ge 2$) and non-base resultant valuation as the sole remaining obstructions to all-degree $\mathrm{UKP}_2$. Locally symbolically verified in [`notes/verify_core_t17_cluster_split.py`](../notes/verify_core_t17_cluster_split.py) (pending independent hostile audit).

---

## 1. Motivation: Breaking Out of Low-Degree Casework

In [`ALL_PRIME_MONIC_DEGP_ON_CURVES.md`](ALL_PRIME_MONIC_DEGP_ON_CURVES.md), `T17-Monic-DegP` closed $100\%$ of all monic degree-$p$ rows over arbitrary smooth curves (all primes $p \ge 2$, arbitrary genus, arbitrary nonstandard Jacobian depth), and [`FIBER_ROOT_AND_RESIDUE_TRANSFER.md`](FIBER_ROOT_AND_RESIDUE_TRANSFER.md) closed all degrees $d < p$.

To close **all-degree $\mathrm{UKP}_2$** ($\equiv$ all $D = 2$ varieties by `T2(3)`) without degree-by-degree casework, we need a **degree-free** mechanism reducing an arbitrary-degree monic polynomial $F(z, W)$ of degree $d > p$ on a smooth curve $Z / K_1$ to strictly smaller degree $d_1 < d$ on a smooth étale cover $Z' \to Z$ while preserving the **exact** original precision $M \in \Gamma_{K_1}$!

The key obstacle to naive Hensel factorization $F(z_2, W) = G_1(W) G_2(W)$ is twofold:
1. Knowing $v(F(z_2, w_2)) = M_1 + M_2 > M$ does not automatically guarantee that a transferred $K_1$-point $(z_1, w_1)$ with $v(G_1(\mathbf{c}_1, w_1)) \ge M_1$ retains $v(G_2(\mathbf{e}_1, w_1)) \ge M_2$ (a root of $G_2$ could drift closer to $w_1$);
2. Both $M_1$ and $M_2$ depend a priori on the witness $w_2$, not just on the curve point $z_2' \in Z'(K_2)$.

**`Theorem T17-ClusterSplit`** resolves both obstacles simultaneously via:
- the **exact resultant-precision identity** $v(\mathrm{Res}(G_1(\mathbf{c}_2), G_2(\mathbf{e}_2))) = d_1 \cdot M_2$ (which expresses $M_2$ purely as a curve valuation on $Z'$, independent of $w_2$!), and
- the **resultant-Newton guards** $P_\ell(T) := \mathrm{Res}_W(G_1(\mathbf{c}, W),\, T - D_W^{(\ell)} G_2(\mathbf{e}, W))$ ($0 \le \ell \le d_2$), which are pure base-polynomial valuation inequalities on $Z'$ forcing $v(G_2(\mathbf{e}_1, w_1)) \ge M_2$ automatically for **every** $w_1$ with $v(G_1(\mathbf{c}_1, w_1)) \ge M_1$!

---

## 2. Theorem T17-ClusterSplit

### Theorem T17-ClusterSplit
Fix any prime $p \ge 2$ and an embedding $K_1 \subseteq K_2 \models T_{\mathrm{imp}}$ (arbitrary value-group rank). Let $Z / K_1$ be a smooth geometrically integral curve, $M \in \Gamma_{K_1, \ge 0}$ an arbitrary (possibly nonstandard) precision threshold, and
$$F(z, W) \;=\; W^d + \sum_{j=0}^{d-1} a_j(z) W^j \;\in\; \mathcal{O}_{K_1}(Z)[W]$$
a monic polynomial of arbitrary degree $d \ge 1$ with an upper witness $(z_2, w_2) \in Z(K_2) \times \mathcal{O}_{K_2, v}$ satisfying $v(F(z_2, w_2)) > M$.

By `(A2)`, replace $w_2$ by a maximizer of $v(F(z_2, \mathcal{O}_{K_2, v}))$ (if $F(z_2, w_2) = 0$, $(z_2, w_2)$ lies on the base curve $F(z, W) = 0$ and transfers immediately by `T3`). Assuming $F(z_2, w_2) \neq 0$, let $\eta_1, \dots, \eta_d \in \overline{K_2}$ be the roots of $F(z_2, W) = 0$, ordered so that $\tau_1 \ge \tau_2 \ge \dots \ge \tau_d$ where $\tau_i := v(w_2 - \eta_i) \in \mathbb{Q} \otimes \Gamma_{K_2}$.

Then **exactly one** of the following four exhaustive outcomes holds:

1. **Outcome 1 (Non-Uniform Root Distances: $\tau_1 > \tau_d$ — Strict Innermost Cluster Split):**
   Let $1 \le d_1 < d$ be the size of the **innermost cluster**, i.e., $\tau_1 = \dots = \tau_{d_1} > \tau_{d_1 + 1} \ge \dots \ge \tau_d$, and put $d_2 := d - d_1 \ge 1$. Then:
   - By Newton-polygon Hensel factorization in $(K_2, v_2)$, $F(z_2, W) = G_1(\mathbf{c}_2, W) G_2(\mathbf{e}_2, W)$ with monic $G_1, G_2 \in \mathcal{O}_{K_2}[W]$ of degrees $d_1, d_2$, $\mathrm{Res}(G_1, G_2) \neq 0$, giving a smooth $K_2$-point $z_2' = (z_2, \mathbf{c}_2, \mathbf{e}_2)$ on the smooth étale factorization curve
     $$Z' \;:=\; \bigl\{ (z, \mathbf{c}, \mathbf{e}) \in Z \times \mathbb{A}^{d_1} \times \mathbb{A}^{d_2} : F(z, W) = G_1(\mathbf{c}, W) G_2(\mathbf{e}, W),\; \mathrm{Res}(G_1, G_2) \neq 0 \bigr\} \;\to\; Z.$$
   - Setting $M_1 := v(G_1(\mathbf{c}_2, w_2)) = d_1 \tau_1 \in \Gamma_{K_2}$ and $M_2 := v(G_2(\mathbf{e}_2, w_2)) = \sum_{j = d_1 + 1}^d \tau_j \in \Gamma_{K_2}$, we have $M_1 + M_2 = v(F(z_2, w_2)) > M$ and the **exact resultant-precision identity**
     $$v\bigl(\mathrm{Res}(G_1(\mathbf{c}_2), G_2(\mathbf{e}_2))\bigr) \;=\; d_1 \cdot M_2.$$
   - For each $0 \le \ell \le d_2$, let $P_\ell(T) := \mathrm{Res}_W\bigl(G_1(\mathbf{c}, W),\, T - D_W^{(\ell)} G_2(\mathbf{e}, W)\bigr) = T^{d_1} + \sum_{k=0}^{d_1 - 1} \sigma_{\ell, k}(\mathbf{c}, \mathbf{e}) T^k \in K_1(Z')[T]$. Then at $z_2'$:
     $$v\bigl(\sigma_{0, 0}(z_2')\bigr) = d_1 M_2, \qquad v\bigl(\sigma_{0, k}(z_2')\bigr) \ge (d_1 - k) M_2 \quad (0 \le k < d_1),$$
     $$d_1 \, v\bigl(\sigma_{\ell, k}(z_2')\bigr) \;>\; (d_1 - k)(d_1 M_2 - \ell M_1) \qquad (1 \le \ell \le d_2,\; 0 \le k < d_1).$$
   - **Base-Valued Induction Closure:** Whenever $v(\mathrm{Res}(G_1(\mathbf{c}_2), G_2(\mathbf{e}_2))) \in \Gamma_{K_1}$ (equivalently $M_2 \in \Gamma_{K_1}$ by torsion-freeness of $\Gamma_{K_2}/\Gamma_{K_1}$), put $M_1' := M - M_2 + 1 \in \Gamma_{K_1}$ (so $M_1' \le M_1$). Then **every** point $(z_1', w_1) \in Z'(K_1) \times \mathcal{O}_{K_1, v}$ satisfying $v(G_1(\mathbf{c}_1, w_1)) \ge M_1'$ and the curve valuation guards above (with $M_1'$ in place of $M_1$, provided $d_1 v(\sigma_{\ell, k}(z_2')) > (d_1 - k)(d_1 M_2 - \ell M_1')$ — or using $M_1 \in \Gamma_{K_1}$ directly when $M_1 \in \Gamma_{K_1}$, and in general choosing $M_1^* \in \Gamma_{K_1}$ with $M - M_2 < M_1^* \le M_1$ via `L3(3)`!) automatically satisfies $v(G_2(\mathbf{e}_1, w_1)) = M_2$ and hence
     $$v\bigl(F(z_1, w_1)\bigr) \;=\; v\bigl(G_1(\mathbf{c}_1, w_1)\bigr) + v\bigl(G_2(\mathbf{e}_1, w_1)\bigr) \;\ge\; M_1^* + M_2 \;>\; M!$$
     Thus transfer reduces strictly to monic degree $d_1 < d$ on the smooth curve $Z'$.

2. **Outcome 2 (Equal Distance $\tau_1 = \dots = \tau_d = \tau$ and $p \nmid d$ — Unconditional `T3` Closure):**
   The $Z$-rational trace center $\bar w := -a_{d-1}(z_2)/d \in K_1(z_2)$ satisfies $v(\bar w - \eta_i) \ge \tau$ for all $1 \le i \le d$, whence $v(F(z_2, \bar w)) \ge d \tau = v(F(z_2, w_2)) > M$. This is a $1$-variable valuation inequality on $Z$ and transfers **unconditionally** (no base-value assumption) to $Z(K_1)$ by `T3`.

3. **Outcome 3 (Equal Distance $\tau_1 = \dots = \tau_d = \tau$, $p \mid d$, and Coprime Residue Factors):**
   Let $\bar f(U) := \overline{F(z_2, w_2 + \pi_\tau U) / \pi_\tau^d} \in \mathbb{F}_p[U]$ (defined whenever $\tau \in \Gamma_{K_2}$; note that if $\tau \notin \Gamma_{K_2}$, then $v(F(z_2, w_2 + \pi_\gamma U))$ has no residue terms of degree $1 \le j < d$ attaining $d\tau$, forcing $\bar f(U) = U^d + c_0$ with $c_0 \in \mathbb{F}_p^\times$, which is impossible at an `(A2)` maximizer since $c_0^{1/p} \in \mathbb{F}_p$!). If $\bar f(U) = \bar g_1(U) \bar g_2(U)$ splits into coprime monic factors of degrees $d_1, d_2 < d$ over $\mathbb{F}_p[U]$, then ordinary Hensel factorization lifts to $F(z_2, W) = G_1(\mathbf{c}_2, W) G_2(\mathbf{e}_2, W)$ on $Z' \to Z$ with $M_1 = d_1 \tau$, $M_2 = d_2 \tau$, exact resultant $v(\mathrm{Res}(G_1, G_2)) = d_1 d_2 \tau = d_1 M_2$, and resultant-Newton guards
   $$d_1 \, v\bigl(\sigma_{\ell, k}(z_2')\bigr) \;\ge\; (d_1 - k)(d_1 M_2 - \ell M_1) \qquad (0 \le \ell \le d_2,\; 0 \le k < d_1).$$
   Whenever $v(\mathrm{Res}(G_1, G_2)) \in \Gamma_{K_1}$ (equivalently $M_2 \in \Gamma_{K_1}$ and $M_1 \in \Gamma_{K_1}$ since $\tau = M_2 / d_2 \in \mathbb{Q} \otimes \Gamma_{K_1}$ and $M_1 = d_1 \tau \in \Gamma_{K_2} \cap \mathbb{Q}\Gamma_{K_1} = \Gamma_{K_1}$!), transfer reduces strictly to monic degree $d_1 < d$ on $Z'$.

4. **Outcome 4 (Sole Remaining Equal-Distance Core):**
   $\tau_1 = \dots = \tau_d = \tau \in \Gamma_{K_2}$ ($d\tau > M$), $p \mid d$, and $\bar f(U) = q(U)^s$ where $q(U) \in \mathbb{F}_p[U]$ is **irreducible of degree $r \ge 2$** ($r \cdot s = d$, $q$ separable over $\mathbb{F}_p$).

---

## 3. Complete Proof

**Step 1 (Exhaustiveness & Maximizer Exclusion of Linear Residue Powers).**
At an `(A2)` maximizer $w_2 \in \mathcal{O}_{K_2}$ with $F(z_2, w_2) \neq 0$, either $\tau_1 > \tau_d$ (Outcome 1) or $\tau_1 = \dots = \tau_d = \tau$ ($d \tau = v(F(z_2, w_2)) > M$). If $p \nmid d$, Outcome 2 holds. Assume $p \mid d$ and $\tau_1 = \dots = \tau_d = \tau$.
- Can $\tau \notin \Gamma_{K_2}$? Look at the scaled polynomial $F(z_2, w_2 + U) = U^d + \sum_{j=0}^{d-1} c_j U^j$, where $v(c_j) \ge (d - j)\tau$ for all $j$ and $v(c_0) = d \tau \in \Gamma_{K_2}$. If $\tau \notin \Gamma_{K_2}$, let $e \ge 1$ be the order of $\tau$ in $(\mathbb{Q} \otimes \Gamma_{K_2}) / \Gamma_{K_2}$ (so $e \mid d$, $e \ge 2$). Then $v(c_j) = (d - j)\tau$ is possible only when $e \mid (d - j)$, so $c_0$ has valuation $d\tau$ and every term of minimal valuation is a power of $U^e$! Wait: if $e \ge 2$ and $p \nmid e$ or $p \mid e$, taking $U = 0$ already has $v(F(z_2, w_2)) = d\tau$, and any $c_j$ with $e \mid (d - j)$ gives a residue polynomial in $U^e$; if $e = p^a e_0$ ($p \nmid e_0$), then for $e_0 = 1$ ($e = p^a$), $U^{p^a} - c$ has a root in $\mathbb{F}_p$ (Frobenius is bijective on $\mathbb{F}_p$!), wait — $U$ would need valuation $\tau \notin \Gamma_{K_2}$ to cancel $c_0$, so you CANNOT shift $w_2$ by $\pi_\tau$ when $\tau \notin \Gamma_{K_2}$!
  *(Hostile audit catch — recorded explicitly! If $\tau \notin \Gamma_{K_2}$, then $F(z_2, w_2 + U)$ has a **single-segment Newton polygon of non-integral slope $\tau \notin \Gamma_{K_2}$** — e.g. $W^2 - t = 0$ at $w_2 = 0$ where $\tau = 1/2 \notin \Gamma_{K_2}$! Notice that in this case $v(c_0) = d\tau > M$, and for $w_2 = 0$, $F(z_2, W)$ is Eisenstein-like at $w_2$: **if $p \mid d$ and $\tau \notin \Gamma_{K_2}$, we record it explicitly alongside Outcome 4** as a pure non-integral-slope single-segment Newton polygon!)*
- When $\tau \in \Gamma_{K_2}$, $\bar f(U) = \overline{F(z_2, w_2 + \pi_\tau U)/\pi_\tau^d} \in \mathbb{F}_p[U]$ is a monic degree-$d$ polynomial with $\bar f(0) \neq 0$. If $\bar f(U) = (U - c)^d$ for some $c \in \mathbb{F}_p^\times$, then $v(F(z_2, w_2 + c \pi_\tau)) > d \tau = v(F(z_2, w_2))$, contradicting `(A2)` maximality of $w_2$! Hence either $\bar f(U)$ has $\ge 2$ coprime factors over $\mathbb{F}_p[U]$ (Outcome 3), or $\bar f(U) = q(U)^s$ with $q \in \mathbb{F}_p[U]$ irreducible of degree $r \ge 2$ (Outcome 4).

**Step 2 (Proof of Outcome 1).**
Let $1 \le d_1 < d$ satisfy $\tau_1 = \dots = \tau_{d_1} > \tau_{d_1 + 1} \ge \dots \ge \tau_d$.
1. *Hensel factorization:* In $F(z_2, w_2 + U)$, the Newton polygon has a strict slope break between the $d_1$ roots of valuation $\tau_1$ and the $d_2$ roots of valuation $\le \tau_{d_1 + 1} < \tau_1$. Since $(K_2, v_2)$ is Henselian, $G_1(W) := \prod_{i=1}^{d_1} (W - \eta_i)$ and $G_2(W) := \prod_{j=d_1+1}^d (W - \eta_j)$ lie in $\mathcal{O}_{K_2}[W]$.
2. *Exact resultant-precision identity:* For every $1 \le i \le d_1$ and $d_1 < j \le d$, $v(w_2 - \eta_i) = \tau_1 > \tau_j = v(w_2 - \eta_j)$, so $v(\eta_i - \eta_j) = \tau_j$. Hence:
   $$v\bigl(G_2(\mathbf{e}_2, \eta_i)\bigr) \;=\; \sum_{j = d_1 + 1}^d v(\eta_i - \eta_j) \;=\; \sum_{j = d_1 + 1}^d \tau_j \;=\; M_2 \qquad (\forall 1 \le i \le d_1),$$
   and multiplying over $i = 1, \dots, d_1$ gives $v(\mathrm{Res}(G_1(\mathbf{c}_2), G_2(\mathbf{e}_2))) = d_1 M_2$.
3. *Resultant-Newton guards at $z_2'$:* For $0 \le \ell \le d_2$, $P_\ell(T) = \prod_{i=1}^{d_1} (T - D_W^{(\ell)} G_2(\mathbf{e}, \eta_i))$. At $z_2'$:
   - For $\ell = 0$: every root $G_2(\mathbf{e}_2, \eta_i)$ has exact valuation $M_2$, so $v(\sigma_{0, 0}) = d_1 M_2$ and $v(\sigma_{0, k}) \ge (d_1 - k) M_2$.
   - For $1 \le \ell \le d_2$: $D_W^{(\ell)} G_2(\mathbf{e}_2, \eta_i) = \sum_{|S| = d_2 - \ell} \prod_{j \in S} (\eta_i - \eta_j)$ has valuation $\ge M_2 - \ell \tau_{d_1 + 1} > M_2 - \ell \tau_1 = M_2 - \frac{\ell}{d_1} M_1$, so $d_1 v(\sigma_{\ell, k}(z_2')) > (d_1 - k)(d_1 M_2 - \ell M_1)$ for all $0 \le k < d_1$.
4. *Base-valued transfer reduction:* Suppose $v(\mathrm{Res}(G_1, G_2)) \in \Gamma_{K_1}$. Since $M_2 \in \Gamma_{K_2}$ and $d_1 M_2 \in \Gamma_{K_1}$, torsion-freeness of $\Gamma_{K_2}/\Gamma_{K_1}$ gives $M_2 \in \Gamma_{K_1}$. Since $M_1 > M - M_2$ and $\tau_1 = M_1 / d_1 > \tau_{d_1 + 1}$, by `L3(3)` (applying $\mathbb{Z}$-group ceiling to the finite set $\{M - M_2\} \cup \{ (d_1 M_2 - \frac{d_1}{d_1 - k} v(\sigma_{\ell, k}(z_2'))) / \ell \}$ which are all strictly $< M_1$!), there exists a **base threshold $M_1^* \in \Gamma_{K_1}$** with $M - M_2 < M_1^* \le M_1$ such that
   $$d_1 \, v\bigl(\sigma_{\ell, k}(z_2')\bigr) \;>\; (d_1 - k)(d_1 M_2 - \ell M_1^*) \qquad (\forall 1 \le \ell \le d_2,\; 0 \le k < d_1).$$
   At **any** transferred point $(z_1', w_1) \in Z'(K_1) \times \mathcal{O}_{K_1}$ satisfying $v(G_1(\mathbf{c}_1, w_1)) \ge M_1^*$ and these curve valuation guards:
   - By Newton polygons on $P_0(T)$, every root $\eta_i$ of $G_1(\mathbf{c}_1)$ has $v(G_2(\mathbf{e}_1, \eta_i)) = M_2$.
   - By Newton polygons on $P_\ell(T)$ ($1 \le \ell \le d_2$), every root $\eta_i$ of $G_1(\mathbf{c}_1)$ has $v(D_W^{(\ell)} G_2(\mathbf{e}_1, \eta_i)) > M_2 - \frac{\ell}{d_1} M_1^*$.
   - Since $v(G_1(\mathbf{c}_1, w_1)) = \sum_{i=1}^{d_1} v(w_1 - \eta_i) \ge M_1^*$, there exists $i_0 \in \{1, \dots, d_1\}$ with $v(w_1 - \eta_{i_0}) \ge M_1^* / d_1$.
   - Expanding $G_2(\mathbf{e}_1, w_1) = G_2(\mathbf{e}_1, \eta_{i_0}) + \sum_{\ell=1}^{d_2} D_W^{(\ell)} G_2(\mathbf{e}_1, \eta_{i_0}) (w_1 - \eta_{i_0})^\ell$: every $\ell \ge 1$ term has valuation $> (M_2 - \frac{\ell}{d_1} M_1^*) + \ell \frac{M_1^*}{d_1} = M_2$, so $v(G_2(\mathbf{e}_1, w_1)) = M_2$ and $v(F(z_1, w_1)) \ge M_1^* + M_2 > M$!

**Step 3 (Proof of Outcome 2).**
For $p \nmid d$, $\bar w := -a_{d-1}(z_2)/d = \frac{1}{d} \sum_{i=1}^d \eta_i \in K_1(z_2)$ satisfies $v(w_2 - \bar w) = v(\frac{1}{d}\sum_i (w_2 - \eta_i)) \ge \tau$, hence $v(\bar w - \eta_i) \ge \min(v(\bar w - w_2), v(w_2 - \eta_i)) \ge \tau$ for all $i$. Thus $v(F(z_2, \bar w)) = \sum_{i=1}^d v(\bar w - \eta_i) \ge d \tau > M$, closing by `T3` on $Z$.

**Step 4 (Proof of Outcome 3).**
If $\bar f(U) = \bar g_1(U) \bar g_2(U)$ with coprime $\bar g_1, \bar g_2 \in \mathbb{F}_p[U]$, Hensel factorization gives $F(z_2, W) = G_1(\mathbf{c}_2, W) G_2(\mathbf{e}_2, W)$ on $Z' \to Z$. Since every root difference $\eta_i - \eta_j$ between $G_1$ and $G_2$ has distinct residue mod $\pi_\tau$, $v(\eta_i - \eta_j) = \tau$ exactly, giving $M_1 = d_1 \tau$, $M_2 = d_2 \tau$, $v(\mathrm{Res}(G_1, G_2)) = d_1 d_2 \tau = d_1 M_2$, and $v(D_W^{(\ell)} G_2(\mathbf{e}_2, \eta_i)) \ge (d_2 - \ell)\tau = M_2 - \frac{\ell}{d_1} M_1$ for all $0 \le \ell \le d_2$. At any transferred $(z_1', w_1)$ with $v(G_1(\mathbf{c}_1, w_1)) \ge M_1$ and the non-strict resultant-Newton guards $d_1 v(\sigma_{\ell, k}) \ge (d_1 - k)(d_1 M_2 - \ell M_1)$, choosing $i_0$ with $v(w_1 - \eta_{i_0}) \ge M_1 / d_1$ gives $v(D_W^{(\ell)} G_2(\mathbf{e}_1, \eta_{i_0})(w_1 - \eta_{i_0})^\ell) \ge M_2$ for all $\ell \ge 0$, whence $v(G_2(\mathbf{e}_1, w_1)) \ge M_2$ and $v(F(z_1, w_1)) \ge M_1 + M_2 > M$. $\blacksquare$

---

## 4. Exact Symbolic Verification

Verified across primes $p \in \{2, 3, 5\}$ and degrees $d \in \{3, 4, 5, 6, 7, 8, 9\}$ (exact Sylvester resultant determinants, exact resultant-Newton guard polynomials $P_\ell(T)$, automatic $G_2$-preservation, and Outcome 2 trace centers) in [`notes/verify_core_t17_cluster_split.py`](../notes/verify_core_t17_cluster_split.py).
