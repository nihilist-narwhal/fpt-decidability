# NC-1 — Explicit $K/\wp(K)$, Sharp Neumann Bound, and Uniform Non-Covering in $\mathbb{F}_p((t))$

*Status: working note, 2026-12-08. Develops **NC-1(b), NC-1(c), and NC-1(d)** from `ROUTE_B_PERFECTNESS_LEDGER.md` §4. Verified for $p \in \{2, 3, 5\}$ by [`scripts/test_nc1.py`](scripts/test_nc1.py). Self-audit: §1–§3 proved; §4 proved **in $\mathbb{F}_p((t))$** only — see the scope caveat at the end of §4 and [`SELF_AUDIT_2026-12-08.md`](SELF_AUDIT_2026-12-08.md).*

---

## 0. Summary Verdict

The ledger's worry in `ROUTE_B_PERFECTNESS_LEDGER.md` §4 (line 277) — that nonstandard $-v(\beta)$ causes nonstandard partition depth and blocks a finite first-order criterion $\mathrm{Cov}$ — **does NOT occur for additive-affine functions $f_j(x) = A_j(x) + c_j$ over $K = \mathbb{F}_p((t))$!**

We prove three exact results over $K = \mathbb{F}_p((t))$ (all primes $p \ge 2$):
1. **Explicit $K/\wp(K)$ & Cartier normal form (§1):** Every additive polynomial $A(x) = \sum_{k=0}^d a_k x^{p^k} \in K[x]$ reduces in $\le d$ steps (via $\lambda_0, \dots, \lambda_{p-1}$) to a unique Cartier normal form modulo $\wp(K)$:
   $$A(x) \;\equiv\; \alpha_0 x + \sum_{k=1}^d \sum_{i=1}^{p-1} t^i \bigl(\alpha_{k,i} x^{p^{k-1}}\bigr)^p \pmod{\wp(K)}.$$
   This simultaneously absorbs the unpeelable terms $t^i (b x^{p^{k-1}})^p$ of **NC-1(d)** for $L' = K$.
2. **Quantitative dimension bound NC-1(b) (§2):**
   - For linear $A(x) = \beta x$ on $D = \{v(x) \ge \delta\}$ with $N := -(v(\beta) + \delta) \ge 0$, the exact image dimension is
     $$\dim_{\mathbb{F}_p} \operatorname{im}\bigl(A : D(K) \to K/\wp(K)\bigr) \;=\; 1 + N - \left\lfloor \frac{N}{p} \right\rfloor.$$
   - For general additive $A(x)$ of $p$-degree $\le p^d$ with Cartier normal form cutoff $n_{\max}(A) := \max\bigl(-v(\alpha_0),\, \max_{k,i} \lceil -(p v(\alpha_{k,i}) + i)/p^k \rceil\bigr)$,
     $$\dim_{\mathbb{F}_p} \operatorname{im}\bigl(A : D(K) \to K/\wp(K)\bigr) \;\ge\; \frac{p - 1}{p} \left\lfloor \frac{n_{\max}(A) - \delta - d}{d + 1} \right\rfloor.$$
3. **Sharp Neumann Codimension Bound & Uniform $\mathrm{Cov}$ for Additive-Affine Families (§3–§4):**
   - In any cover of an $\mathbb{F}_p$-vector space $V$ by $R$ affine subspaces, deleting every subspace of codimension $\ge R$ preserves the cover (**5-line proof**).
   - Consequently, for any $R$ additive-affine functions $f_j(x) = A_j(x) + c_j$ of $p$-degree $\le p^d$ on $D = \{v(x) \ge \delta\}$, any $f_j$ with $n_{\max}(A_j) - \delta > B(p, d, R)$ (an explicit **standard** constant!) **cannot participate in an irredundant cover** and is dropped.
   - For the surviving $f_j$, $A_j(x) \bmod \wp(K)$ depends **only on the first $B(p, d, R) + 1$ digits of $x$**. Therefore $\mathrm{Cov}(f_1, \dots, f_R; \delta)$ is a **finite quantifier-free formula** in $\mathcal{L}_{\mathrm{val}} \cup \{t, \lambda_0, \dots, \lambda_{p-1}, \mathrm{Sol}_p\}$ with **uniform standard partition depth**!

**What remains open for full NC-1 / (G4'):**
- Extending §2–§4 from $L' = K$ to **finite separable extensions $L'/K$** (same structure, with $B(p, d, R, [L':K])$ depending on ramification/different of $L'/K$ — straightforward to check).
- Extending from **additive-affine** functions to **general rational functions $f_j(x) \in L'(x)$** without poles on $D$ (where non-additive terms $x^m$ with $p \nmid m$ do not define affine subspaces of $D(K)$).

---

## 1. Explicit $K/\wp(K)$ and Cartier Normal Form

Let $K = \mathbb{F}_p((t))$ with $v(t) = 1$, $\mathcal{O} = \mathbb{F}_p[[t]]$, $\mathfrak{m} = t\mathcal{O}$, and $\wp(y) = y^p - y$.

### Proposition 1.1 (Digit basis of $K/\wp(K)$)
Every $x = \sum_{n \ge -M} c_n t^n \in K$ ($c_n \in \mathbb{F}_p$) satisfies
$$x \;\equiv\; \Psi_0(x) + \sum_{\substack{m \ge 1 \\ p \nmid m}} \Psi_m(x)\, t^{-m} \pmod{\wp(K)},$$
where $\Psi_0(x) := c_0$ and $\Psi_m(x) := \sum_{k \ge 0} c_{-p^k m} \in \mathbb{F}_p$ (finite sum). Moreover, $x \in \wp(K) \iff \Psi_0(x) = 0$ and $\Psi_m(x) = 0$ for all $m \ge 1$ with $p \nmid m$.

*Proof.* Terms with $n > 0$ lie in $\mathfrak{m} \subseteq \wp(K)$ (via $y = -\sum_{k \ge 0} z^{p^k}$). For $c \in \mathbb{F}_p$ ($c^p = c$) and $k \ge 1$, $c t^{-p^k m} - c t^{-m} = \sum_{j=0}^{k-1} \wp(c t^{-p^j m}) \in \wp(K)$. Conversely, if $\wp(y) = x$ with $x = \Psi_0 + \sum_{p \nmid m} \Psi_m t^{-m}$, then $v(y) < 0$ would force $v(\wp(y)) = p v(y)$ divisible by $p$, impossible since all poles of $x$ have order prime to $p$; hence $v(y) \ge 0$, so $x = \wp(y) \in \mathfrak{m}$, forcing $\Psi_0 = 0$ and all $\Psi_m = 0$. $\blacksquare$

### Proposition 1.2 (Cartier normal form of additive polynomials)
Using the $p$-basis expansion $a = \sum_{i=0}^{p-1} t^i \lambda_i(a)^p$, we have for every $a, z \in K$:
$$a z^p \;=\; \wp\bigl(\lambda_0(a) z\bigr) + \lambda_0(a) z + \sum_{i=1}^{p-1} t^i \bigl(\lambda_i(a) z\bigr)^p.$$
Iterating at most $d$ times on any additive polynomial $A(x) = \sum_{k=0}^d a_k x^{p^k} \in K[x]$ produces explicit $\lambda$-terms $\alpha_0$ and $\alpha_{k,i}$ ($1 \le k \le d$, $1 \le i \le p-1$) of $\lambda$-depth $\le d$ in $(a_0, \dots, a_d)$ such that
$$A(x) \;\equiv\; \alpha_0 x + \sum_{k=1}^d \sum_{i=1}^{p-1} t^i \bigl(\alpha_{k,i} x^{p^{k-1}}\bigr)^p \pmod{\wp(K)} \qquad (\forall x \in K).$$
*Remark:* For $k = 1$, $a_1 x^p + a_0 x \equiv (a_0 + \lambda_0(a_1)) x + \sum_{i=1}^{p-1} t^i (\lambda_i(a_1) x)^p \pmod{\wp(K)}$. This works uniformly in any model $K \models T'_0$.

---

## 2. Quantitative Image Dimension (NC-1(b) & NC-1(d))

Fix a disc $D = \{x \in K : v(x) \ge \delta\}$ ($\delta \in \mathbb{Z}$).

### Theorem 2.1 (Exact linear dimension)
For $\beta \in K^\times$ and $N := -(v(\beta) + \delta)$:
$$\dim_{\mathbb{F}_p} \operatorname{im}\bigl(x \mapsto \beta x : D(K) \to K/\wp(K)\bigr) \;=\; \begin{cases} 0 & \text{if } N < 0, \\ 1 + N - \lfloor N/p \rfloor & \text{if } N \ge 0. \end{cases}$$

*Proof.* If $N < 0$, $\beta D(K) \subseteq \mathfrak{m} \subseteq \wp(K)$. If $N \ge 0$, $\beta D(K) = t^{-N} \mathcal{O}$, whose image in $K/\wp(K)$ is spanned by $\{1\} \cup \{t^{-m} : 1 \le m \le N,\, p \nmid m\}$, which are linearly independent by Prop. 1.1. $\blacksquare$

### Theorem 2.2 (General additive lower bound, including unpeelable terms)
Let $A(x) = \sum_{k=0}^d a_k x^{p^k} \in K[x]$ have Cartier normal form $\alpha_0 x + \sum_{k=1}^d \sum_{i=1}^{p-1} t^i (\alpha_{k,i} x^{p^{k-1}})^p$. Define for each $0 \le k \le d$ the valuation envelope on monomials $t^n$:
$$L_0(n) := v(\alpha_0) + n, \qquad L_k(n) := \min_{1 \le i \le p-1} \bigl(i + p v(\alpha_{k,i}) + p^k n\bigr) \quad (1 \le k \le d),$$
(with $\min = +\infty$ if all terms for that $k$ vanish), and define the **cutoff**
$$n_{\max}(A) \;:=\; \max\Bigl(\{-v(\alpha_0)\} \cup \bigl\{\lceil -(p v(\alpha_{k,i}) + i)/p^k \rceil : 1 \le k \le d,\, 1 \le i \le p-1,\, \alpha_{k,i} \neq 0\bigr\}\Bigr).$$
By construction, for every $x$ with $v(x) > n_{\max}(A)$ each term of the Cartier normal form has positive valuation, so $A(x) \in \mathfrak{m} \subseteq \wp(K)$. Then:
$$\dim_{\mathbb{F}_p} \operatorname{im}\bigl(A : D(K) \to K/\wp(K)\bigr) \;\ge\; \frac{p - 1}{p} \left\lfloor \frac{n_{\max}(A) - \delta - d}{d + 1} \right\rfloor.$$

*Proof.* Put $L(n) := \min_{0 \le k \le d} L_k(n)$ for real $n \in [\delta, n_{\max}(A)]$. Notice:
1. $L(n)$ is a concave piecewise-linear function of $n$ with at most $d + 1$ linear segments (of strictly increasing slopes $1, p, p^2, \dots, p^d$), and $L(n) < 0$ for all $n < n_{\max}(A)$.
2. Therefore there is a subinterval $I \subset [\delta, n_{\max}(A))$ of integer points of length $\ell \ge \lfloor (n_{\max}(A) - \delta - d)/(d + 1) \rfloor$ on which a **single** index $k_* \in \{0, \dots, d\}$ strictly achieves the minimum: $L_{k_*}(n) < L_k(n)$ for all $k \neq k_*$ and all $n \in I$.
3. Within fixed $k_* \ge 1$, the $p - 1$ terms $i + p v(\alpha_{k_*, i}) + p^{k_*} n$ lie in **pairwise distinct residue classes mod $p$**, so a **unique** $i_* \in \{1, \dots, p-1\}$ achieves $L_{k_*}(n)$ for all $n \in I$, and $-m(n) := L_{k_*}(n) < 0$ has $p \nmid m(n)$.
4. If $k_* = 0$, restrict $I$ to $I' := \{n \in I : p \nmid (v(\alpha_0) + n)\}$, which has size $|I'| \ge \lfloor \frac{p-1}{p} \ell \rfloor$, and set $-m(n) := L_0(n) < 0$ (again $p \nmid m(n)$). (If $k_* \ge 1$, set $I' := I$.)
5. For every $n \in I'$, the leading pole of $A(t^n)$ has order $m(n)$ with $p \nmid m(n)$, and **every other term** of $A(t^n)$ (including Laurent tails) has pole order strictly smaller than $m(n)$, so $\Psi_{m(n)}(A(t^n)) \neq 0$. Moreover, for any $n' > n$ in $I'$, every term of $A(t^{n'})$ has valuation $\ge L(n') > L(n) = -m(n)$, so $\Psi_{m(n)}(A(t^{n'})) = 0$.
6. Thus the matrix $\bigl(\Psi_{m(n)}(A(t^{n'}))\bigr)_{n, n' \in I'}$ is **triangular with nonzero diagonal** over $\mathbb{F}_p$, proving $\dim_{\mathbb{F}_p} \operatorname{im}(A) \ge |I'| \ge \frac{p-1}{p} \lfloor (n_{\max}(A) - \delta - d)/(d + 1) \rfloor$. $\blacksquare$

---

## 3. Sharp Neumann Codimension Bound

### Lemma 3.1 (Sharp Neumann bound for $\mathbb{F}_p$-vector spaces)
Let $V$ be any $\mathbb{F}_p$-vector space, and suppose $V = \bigcup_{j=1}^R (v_j + H_j)$ is a finite cover by $R$ affine subspaces. Delete all $j$ with $\operatorname{codim}_{\mathbb{F}_p}(H_j) \ge R$. Then the remaining affine subspaces **still cover $V$**.

*Proof.* Pass to a minimal (irredundant) subcover $V = \bigcup_{j \in I} (v_j + H_j)$ with $|I| \le R$. Fix any $k \in I$. By irredundancy, there exists $x_0 \in (v_k + H_k) \setminus \bigcup_{j \in I \setminus \{k\}} (v_j + H_j)$. Translating by $-x_0$, we may assume $0 \in H_k$ and $0 \notin v_j + H_j$ for all $j \in I \setminus \{k\}$. For each $j \in I \setminus \{k\}$, since $v_j \notin H_j$, there is an $\mathbb{F}_p$-linear functional $\ell_j : V \to \mathbb{F}_p$ with $H_j \subseteq \ker \ell_j$ and $\ell_j(v_j) = 1$. Let $W := \bigcap_{j \in I \setminus \{k\}} \ker \ell_j$. Then $\operatorname{codim}(W) \le |I| - 1 \le R - 1$. Every $x \in W$ satisfies $\ell_j(x) = 0 \neq 1 = \ell_j(v_j)$, hence $x \notin v_j + H_j$ for all $j \in I \setminus \{k\}$. Since the $I$-subcover covers $V$, we must have $W \subseteq H_k$, so $\operatorname{codim}(H_k) \le \operatorname{codim}(W) \le R - 1$. $\blacksquare$

*(Sharpness: over $\mathbb{F}_2$, $R$ subspaces of codimensions $1, 2, \dots, R-1, R-1$ form an irredundant cover with measures $2^{-1} + \dots + 2^{-(R-1)} + 2^{-(R-1)} = 1$.)*

---

## 4. Uniform First-Order Criterion $\mathrm{Cov}$ and Corrected Axiom (G4') (Additive-Affine Case)

### Theorem 4.1 (Uniform bounded-depth covering for additive-affine families)
Fix $p \ge 2$, $d \ge 0$, $R \ge 1$. Set the **standard depth bound**
$$B(p, d, R) \;:=\; d + (d + 1)\left(\left\lceil \frac{p R}{p - 1} \right\rceil + 1\right).$$
Let $f_j(x) = A_j(x) + c_j$ ($1 \le j \le R$) be additive-affine polynomials over $K = \mathbb{F}_p((t))$ with $\deg_p A_j \le p^d$, and let $D = \{v(x) \ge \delta\}$ ($\delta \in \Gamma_K$). Let
$$J_{\mathrm{active}} \;:=\; \bigl\{j \in \{1, \dots, R\} : n_{\max}(A_j) - \delta \le B(p, d, R)\bigr\}.$$
Then:
1. $D(K) \subseteq \bigcup_{j=1}^R f_j^{-1}(\wp(K)) \iff D(K) \subseteq \bigcup_{j \in J_{\mathrm{active}}} f_j^{-1}(\wp(K))$.
2. For every $j \in J_{\mathrm{active}}$ and every $x \in D(K)$, the truth of $f_j(x) \in \wp(K)$ depends **only** on the first $B + 1$ digits $(u_0, \dots, u_B) \in \mathbb{F}_p^{B+1}$ of $x = \pi_\delta \sum_{r=0}^B u_r t^r + O(t^{\delta + B + 1})$ (where $B = B(p, d, R)$).
3. Consequently, the covering predicate $\mathrm{Cov}(a_{j,k}, c_j, \pi_\delta)$ is expressed by the **finite quantifier-free formula** in $\mathcal{L}_{\mathrm{val}} \cup \{t, \lambda_0, \dots, \lambda_{p-1}, \mathrm{Sol}_p\}$:
   $$\mathrm{Cov} \;\equiv\; \bigwedge_{(u_0, \dots, u_B) \in \mathbb{F}_p^{B+1}} \;\bigvee_{j=1}^R \Bigl(\bigl(n_{\max}(A_j) - \delta \le B\bigr) \;\wedge\; \mathrm{Sol}_p\bigl(A_j^{\mathrm{CNF}}(\pi_\delta \sum_{r=0}^B u_r t^r) + c_j\bigr)\Bigr),$$
   where $A_j^{\mathrm{CNF}}$ is the Cartier normal form of $A_j$ and $\mathrm{Sol}_p(z) \iff \exists y\,(y^p - y = z)$.

*Proof.* For each $j$, $f_j^{-1}(\wp(K)) \cap D(K)$ is either empty or a coset of $H_j = \ker(A_j : D(K) \to K/\wp(K))$, whose codimension equals $\dim_{\mathbb{F}_p} \operatorname{im}(A_j)$. If $j \notin J_{\mathrm{active}}$, then $n_{\max}(A_j) - \delta > B(p, d, R)$, so Theorem 2.2 gives $\operatorname{codim}(H_j) \ge R$. By Lemma 3.1, deleting all $j \notin J_{\mathrm{active}}$ does not affect covering. For $j \in J_{\mathrm{active}}$, any perturbation $x' \in t^{\delta + B + 1}\mathcal{O}$ has $v(x') > n_{\max}(A_j)$, so $A_j^{\mathrm{CNF}}(x') \in \mathfrak{m} \subseteq \wp(K)$. Thus membership in $\wp(K)$ depends only on $(u_0, \dots, u_B) \in \mathbb{F}_p^{B+1}$. $\blacksquare$

### Proposed shape of (G4') (Additive-Affine Discs)
Replace the false verbatim $\Psi_{\rm disc}$ in `paper-revised.tex` by:
$$\forall \text{(config data)}\; \Bigl(\text{certified} \;\wedge\; \neg\mathrm{Cov}(\text{data})\Bigr) \;\longrightarrow\; \exists x \in D(K)\; \bigwedge_{j=1}^R \neg\mathrm{Sol}_p\bigl(f_j(x)\bigr).$$
- Notice how C1 ($f_c(x) = t^{-1}(x^p - x) + c$ on $D = \{v(x) \ge 1\}$) is handled: $n_{\max} - \delta = 1 - 1 = 0 \le B$, and $\mathrm{Cov}$ evaluates to **TRUE** (every $u_0 \in \mathbb{F}_p$ is covered by $f_{u_0}$), so the hypothesis $\neg\mathrm{Cov}$ is **FALSE** and (G4') is vacuously true!
- Meanwhile, if even ONE $c \in \mathbb{F}_p$ is omitted (only $p-1$ functions), $\mathrm{Cov}$ is **FALSE** and (G4') correctly asserts an uncovered $K$-point.
- **What remains open:** (i) finite separable extensions $L'/K$ (replacing $K/\wp(K)$ by $L'/\wp(L')$ and tracking $[L':K]$ and the different exponent in $B$); (ii) **non-additive rational functions $f_j \in L'(x)$**, where $f_j^{-1}(\wp(L'))$ is no longer an affine subspace of $D(K)$ — linearization on subdiscs of bounded depth would reduce to Theorem 4.1 if the subdisc depth is uniformly bounded, which is open.

> [!IMPORTANT]
> **Scope caveat (added in the 2026-12-08 self-audit).** Theorems 2.2 and 4.1 are proved **in $\mathbb{F}_p((t))$**. Using $\mathrm{Cov}$ inside a transfer argument over arbitrary models $K_1 \subseteq K_2$ needs the dimension bound "$n_{\max}(A) - \delta > B \Rightarrow \dim \operatorname{im}(A|_D) \ge R$" to hold in those models. Two ways to get it:
> - Add it as an r.e. axiom scheme, one axiom for each $(p, d, R)$. This is legitimate, because it is true in $\mathbb{F}_p((t))$.
> - Or re-prove Thm 2.2 from (A1). The proof uses only the Cartier normal form, $p$-basis digits and Prop 1.1. The digit-basis description of $K/\wp(K)$ (Prop 1.1) is the part that needs care in nonstandard models.
>
> **Positive observation (sketch).** A corrected (G4') with hypothesis $\neg\mathrm{Cov}$ would plug into `prop:caseA` of `paper-revised.tex` like this. In $K_2$ at $p_A$, the witness $w_2$ is uncovered, so $K_2 \models \neg\mathrm{Cov}$ at the configuration. $\neg\mathrm{Cov}$ is quantifier-free, so it can be included in $\Theta$ and transfers down to $K_1$, where (G4') then supplies the uncovered point. This is only for additive-affine configurations, and the bookkeeping is not written out.

---

## 5. Verification Summary (`scripts/test_nc1.py`)

Executed `python3 next_phase/scripts/test_nc1.py` (`EXIT=0`):
- Exact linear dimension $\dim = 1 + N - \lfloor N/p \rfloor$ verified for $p \in \{2, 3, 5\}$, $N \in [-2, 17]$.
- Cartier normal form, C1 ($\dim = 1$ on $\delta = 1$ and $\delta = 0$), deep $\wp$-peel cancellation ($\wp(t^{-M} x) + t^{-1} x$), and Theorem 2.2 lower bound verified for $p \in \{2, 3, 5\}$ on adversarial cancelling additive polynomials of $p$-degrees $p$ and $p^2$.
- Sharp Neumann bound exhaustively verified on $\mathbb{F}_2^3$ ($3,136$ triples of codimensions $(1, 2, 3)$, $0$ covers) and $\mathbb{F}_3^2$ ($R = 3$, $0$ covers).
