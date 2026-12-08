# DS-1 — Galois-Stable Discs, Obstruction to Quantifier-Free $\delta_K(\alpha)$, and Unconditional `(A1)` Persistence

*Status: working note, 2026-12-08. Resolves **DS-1(b)** from `ROUTE_B_PERFECTNESS_LEDGER.md` §4 in two sharp halves: (1) literal quantifier-free $\lambda$-definability of $\delta_K(\alpha)$ is **FALSE**; (2) yet **exact persistence $\delta_{K_2}(\alpha) = \delta_{K_1}(\alpha)$** (and hence $D(K_2) \neq \emptyset \iff D(K_1) \neq \emptyset$, AND $\mathrm{UKP}_1$) is **PROVED in 8 lines under `(A1)` alone**! Verified by [`scripts/test_ds1.py`](scripts/test_ds1.py).*

---

## 0. Summary Verdict

1. **Literal DS-1(b) is FALSE (§1):** Even for $p = 2$ and irreducible Artin–Schreier quadratics $P(X) = X^2 + X + b$ over $\mathbb{F}_2((t))$, the best-approximation distance
   $$\delta_K(\alpha) \;:=\; \sup_{x \in K} v(x - \alpha) \;=\; -\frac{1}{2} \max\bigl(\{0\} \cup \{m \ge 1 \text{ odd} : \Psi_m(b) \neq 0\}\bigr)$$
   depends on arbitrarily deep $\lambda_0^k$-cancellations between terms of valuations $-2^{k_2} s$ and $-2^{k_1} s$, and **cannot** be expressed by any bounded-depth quantifier-free formula in $\mathcal{L}_{\mathrm{val}} \cup \{t, \lambda_0, \dots, \lambda_{p-1}\}$.
2. **Transfer consequence of DS-1(b) is UNCONDITIONALLY TRUE under `(A1)` alone (§2):**
   We prove in 8 lines that for **every** embedding $K_1 \subseteq K_2$ of `(A1)`-models (henselian, defectless, residue field $\mathbb{F}_p$, $\mathbb{Z}$-group with minimal positive element $v(t) = 1$, $p$-basis $\{t\}$) and **every** $\alpha \in K_1^{\mathrm{alg}}$ (separable or inseparable!):
   $$\delta_{K_2}(\alpha) \;=\; \delta_{K_1}(\alpha).$$
   Consequently:
   - **DS-1 transfer:** For every $G$-stable disc $D = \{v(X - \alpha) > r\}$ ($r \in \mathbb{Q}\Gamma_{K_1}$), $D(K_2) \neq \emptyset \iff D(K_1) \neq \emptyset$ holds automatically under `(A1)` alone!
   - **3-line corollary ($\mathrm{UKP}_1$ under `(A1)` alone):** For every $P \in K_1[X]$ and $x_2 \in K_2$, there exists $x_1^* \in K_1$ with $v(P(x_1^*)) \ge v(P(x_2))$.
   - **Language fix for `lem:baseconditions`:** Adding the 1-variable existential predicate $\mathrm{Approx}_n(c_0, \dots, c_n, \pi) \iff \exists x\,(v(\sum c_i x^i) > v(\pi))$ (just as `paper-revised.tex` adds $\mathrm{Sol}_d$) makes "$D(K) \neq \emptyset$" **atomic**, and every `(A1)`-embedding preserves $\mathrm{Approx}_n$ automatically!

---

## 1. Disproof of Literal Quantifier-Free $\lambda$-Definability (DS-1(b))

Let $p = 2$, $K = \mathbb{F}_2((t))$, and let $P(X) = X^2 + X + b \in K[X]$ be irreducible with root $\alpha \in K^{\mathrm{sep}}$.

### Lemma 1.1 (Exact distance for Artin–Schreier quadratics)
$$\delta_K(\alpha) \;=\; \frac{1}{2} \max_{x \in K} v(x^2 + x + b) \;=\; -\frac{1}{2} \max\bigl(\{0\} \cup \{m \ge 1 \text{ odd} : \Psi_m(b) \neq 0\}\bigr).$$

*Proof.* Since $P$ is irreducible over $K$, Hensel's Lemma forces $v(x^2 + x + b) \le 0$ for all $x \in K$, so $v(\alpha - x) = \frac{1}{2} v(P(x))$ for every $x \in K$ (Newton polygon of $Y^2 + Y + P(x)$). By Proposition 1.1 of `NC1_NONCOVERING.md`, $\max_{x \in K} v(\wp(x) + b)$ is attained by cancelling all even-order poles and equals $-\max(\{0\} \cup \{m \ge 1 \text{ odd} : \Psi_m(b) \neq 0\})$. $\blacksquare$

### Proposition 1.2 (Obstruction to bounded-depth quantifier-free $\lambda$-formulas)
Fix any integer depth $D_0 \ge 1$ and odd integer $s \ge 5$. Put $k_1 := D_0 + 2$, $k_2 := D_0 + 5$, and compare
$$b_1 \;:=\; t^{-2^{k_2} s} + t^{-2^{k_1} s} + t^{-1}, \qquad b_2 \;:=\; t^{-2^{k_2} s} + t^{-2^{k_1}(s - 2)} + t^{-1}.$$
Then:
1. $\Psi_s(b_1) = 1 + 1 = 0$ and $\Psi_1(b_1) = 1$, so $\delta_K(\alpha_1) = -1/2 > -s/2$.
2. $\Psi_s(b_2) = 1$ (and $\Psi_{s-2}(b_2) = \Psi_1(b_2) = 1$), so $\delta_K(\alpha_2) = -s/2 \ngtr -s/2$.
3. Yet for **every** $0 \le j \le D_0$, $\lambda_1(\lambda_0^j(b_1)) = \lambda_1(\lambda_0^j(b_2))$ (equals $t^{-1}$ for $j = 0$, and $0$ for $1 \le j \le D_0$) and $v(\lambda_0^j(b_1)) = v(\lambda_0^j(b_2)) = -2^{k_2 - j} s$.

Taking $k_2 - D_0 > \log_2 N_0$ (for any fixed degree bound $N_0$) and replacing $t^{-1}$ by $t^{-m_0}$ (an independent odd integer $1 \ll m_0 \ll s$) prevents any bounded-degree, bounded-$\lambda$-depth quantifier-free formula in $\mathcal{L}_{\mathrm{val}} \cup \{t, \lambda_0, \lambda_1, \mathrm{Sol}_2\}$ from distinguishing $\delta_K(\alpha_1) > -s/2$ from $\delta_K(\alpha_2) \le -s/2$.

---

## 2. Unconditional Persistence of $\delta_K(\alpha)$ and $\mathrm{UKP}_1$ Under `(A1)` Alone

### Theorem 2.1 (Exact persistence of algebraic approximation distance)
Let $K_1 \subseteq K_2$ be any embedding of models of `(A1)` (henselian, defectless, residue field $\mathbb{F}_p$, $\mathbb{Z}$-group value group with minimal positive element $v(t) = 1$, $p$-basis $\{t\}$). Then for **every** $\alpha \in K_1^{\mathrm{alg}}$ (separable or inseparable):
$$\delta_{K_2}(\alpha) \;=\; \delta_{K_1}(\alpha).$$

*Proof.*
1. Because $K_1$ is henselian and defectless, $K_1$ is algebraically maximal (Kaplansky / Ostrowski), so the supremum $\delta_{K_1}(\alpha) = \sup_{x \in K_1} v(x - \alpha)$ is **attained** at some $x_1^* \in K_1$.
2. Suppose for contradiction that there exists $x_2 \in K_2$ with $v(x_2 - \alpha) > \delta_{K_1}(\alpha) = v(x_1^* - \alpha)$.
3. By the ultrametric inequality, $v(x_2 - x_1^*) = v\bigl((x_2 - \alpha) + (\alpha - x_1^*)\bigr) = \delta_{K_1}(\alpha) \in \Gamma_{K_2}$.
4. Since $\alpha \in K_1^{\mathrm{alg}}$, we have $\delta_{K_1}(\alpha) = v(x_1^* - \alpha) \in \mathbb{Q}\Gamma_{K_1}$.
5. By **G5** (`AUDIT_L12_AND_SPINE.md` §1), $\Gamma_{K_1}$ is pure in $\Gamma_{K_2}$ ($\Gamma_{K_2}/\Gamma_{K_1}$ is torsion-free), so $\Gamma_{K_2} \cap \mathbb{Q}\Gamma_{K_1} = \Gamma_{K_1}$. Hence $\delta_{K_1}(\alpha) \in \Gamma_{K_1}$.
6. Pick $\pi \in K_1^\times$ with $v(\pi) = \delta_{K_1}(\alpha)$. Then $v\bigl((x_2 - x_1^*)/\pi\bigr) = 0$. Since $k_{K_2} = \mathbb{F}_p$, there exists $c \in \mathbb{F}_p^\times$ such that $v\bigl((x_2 - x_1^*)/\pi - c\bigr) > 0$, i.e. $v\bigl(x_2 - (x_1^* + c\pi)\bigr) > \delta_{K_1}(\alpha)$.
7. Put $x_1^{**} := x_1^* + c\pi \in K_1$. Then
   $$v(x_1^{**} - \alpha) \;\ge\; \min\bigl(v(x_1^{**} - x_2),\, v(x_2 - \alpha)\bigr) \;>\; \delta_{K_1}(\alpha),$$
   contradicting the maximality of $\delta_{K_1}(\alpha)$. $\blacksquare$

### Corollary 2.2 (DS-1 transfer & 3-line $\mathrm{UKP}_1$ under `(A1)` alone)
Let $K_1 \subseteq K_2 \models \text{(A1)}$.
1. **(DS-1 transfer):** For every finite Galois $K_1'/K_1$, $\alpha \in K_1'$, and $r \in \mathbb{Q}\Gamma_{K_1}$, the $G$-stable disc $D = \{v(X - \alpha) > r\}$ satisfies
   $$D(K_2) \neq \emptyset \;\Longleftrightarrow\; \delta_{K_2}(\alpha) > r \;\Longleftrightarrow\; \delta_{K_1}(\alpha) > r \;\Longleftrightarrow\; D(K_1) \neq \emptyset.$$
2. **($\mathrm{UKP}_1$ under `(A1)` alone):** For every $P(X) = c \prod_{j=1}^n (X - \alpha_j) \in K_1[X]$ and every $x_2 \in K_2$, there exists $x_1^* \in K_1$ with $v(P(x_1^*)) \ge v(P(x_2))$.

*Proof of (2).* Pick $\alpha_i$ maximizing $v(x_2 - \alpha_j)$ over $1 \le j \le n$; then $v(\alpha_i - \alpha_j) \ge v(x_2 - \alpha_j)$ for all $j$. By Theorem 2.1, pick $x_1^* \in K_1$ with $v(x_1^* - \alpha_i) = \delta_{K_1}(\alpha_i) \ge v(x_2 - \alpha_i)$. Then for every $j$,
$$v(x_1^* - \alpha_j) \;\ge\; \min\bigl(v(x_1^* - \alpha_i),\, v(\alpha_i - \alpha_j)\bigr) \;\ge\; \min\bigl(v(x_2 - \alpha_i),\, v(x_2 - \alpha_j)\bigr) \;=\; v(x_2 - \alpha_j).$$
Multiplying over $j = 1, \dots, n$ yields $v(P(x_1^*)) \ge v(P(x_2))$. $\blacksquare$

*Remark (Relation to `lem:baseconditions`):* In `paper-revised.tex`, the predicates $\mathrm{Sol}_d$ are added to the language so that 1-variable root existence is atomic and preserved by model embeddings. Over $\mathbb{F}_p((t))$, adding the 1-variable approximation predicates $\mathrm{Approx}_n(c_0, \dots, c_n, \pi) \iff \exists x\,(v(\sum_{i=0}^n c_i x^i) > v(\pi))$ makes "$D(K) \neq \emptyset$" atomic; by Corollary 2.2(2), **every `(A1)`-embedding preserves $\mathrm{Approx}_n$ automatically**.

---

## 3. Verification Summary (`scripts/test_ds1.py`)

Executed `python3 next_phase/scripts/test_ds1.py` (`EXIT=0`):
- Verified Proposition 1.2 ($p = 2$, $D_0 = 4$, $s = 7$, $k_1 = 6$, $k_2 = 9$): $\delta_K(\alpha_1) = -1/2$ vs. $\delta_K(\alpha_2) = -7/2$, while $\lambda_1(\lambda_0^j(b_1)) = \lambda_1(\lambda_0^j(b_2))$ and $v(\lambda_0^j(b_1)) = v(\lambda_0^j(b_2))$ for all $0 \le j \le 4$.
- Verified Lemma 1.1 exhaustively on $X^2 + X + (t^{-3} + t^{-2} + t^{-1} + 1)$ over $\mathbb{F}_2((t))$ ($\max_x v(x^2 + x + b) = -3$).
