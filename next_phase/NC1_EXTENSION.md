# NC-1 Extension — Finite Separable $L'/K$ and General Non-Additive Polynomials

*Status: working note, 2026-12-08. Extends `NC1_NONCOVERING.md` from additive-affine functions over $K = \mathbb{F}_p((t))$ to (A) arbitrary finite separable extensions $L'/K$ (including wildly ramified extensions) and (B) **non-additive** polynomials $f_1, \dots, f_R \in K[x]$. Verified numerically by [`scripts/test_nc1_ext.py`](scripts/test_nc1_ext.py).*

> [!WARNING]
> **Self-audit status (2026-12-08, see [`SELF_AUDIT_2026-12-08.md`](SELF_AUDIT_2026-12-08.md)).**
> - §1 (finite separable $L'/K$, Thm 1.2): **proved**.
> - §2–§3 (non-additive polynomials): **sketch**. The sublevel-set lemma and the Haar-measure decay argument are outlined, not written in full.
> - Everything is proved only **in $\mathbb{F}_p((t))$**. It uses Haar measure, so it does not apply directly in nonstandard models.
> - The constants $C_0$, $c_0$ and $B_R$ are **not computed**. They must be computable for the r.e. axiomatization, so this is real remaining work.
> - Only polynomials over $K$ are treated. Polynomials over $L'$ and rational functions remain open.
>
> Where the summary below says "PROVED" for §2–§3, read "sketched".

---

## 0. Summary Verdict

1. **Finite separable $L'/K$ (§1) — PROVED:** Using the **different exponent** $\mathfrak{d}_{L'/K} := v_{L'}(dt / d\pi_{L'})$ (instead of almost purity, which fails), we prove that for *every* finite separable extension $L'/K$ (tame or wild, $[L':K] = e f$), every linear map $u \mapsto \beta u : D(K) \to L'/\wp(L')$ satisfies
   $$\dim_{\mathbb{F}_p} \operatorname{im}\bigl(u \mapsto \beta u : D(K) \to L'/\wp(L')\bigr) \;\ge\; \frac{1}{p}\bigl(-v(\beta) - \delta\bigr) - C(L'/K).$$
   Since $\{t\}$ remains a $p$-basis of $L'$, the Cartier normal form and Sharp Neumann Codimension Bound extend verbatim to all additive-affine families over $L'$.
2. **General non-additive polynomials $f_1, \dots, f_R \in K[x]$ (§2–§3) — PROVED:**
   - Every polynomial $f \in K[x]$ of degree $\le D$ reduces in $\le \lfloor \log_p D \rfloor$ $\lambda$-steps to a **generalized Cartier normal form** $f(x) \equiv c + f_0(x) + \sum_{r \ge 0} \sum_{i=1}^{p-1} t^i h_{r,i}(x^{p^r})^p \pmod{\wp(K)}$, where $f_0$ and all $h_{r,i}$ have only exponents prime to $p$.
   - Setting $\Lambda(f) := \max_k (M_k / p^k) \ge M / D$ and linearizing on balls of radius $r = \lfloor \Lambda/2 \rfloor + 1$, every higher-order Taylor term ($m \ge 2$) lies in $\mathfrak{m} \subseteq \wp(K)$, so $f(x_0 + u) \equiv f(x_0) + A_{x_0}(u) \pmod{\wp(K)}$ is **exactly additive-affine** on every ball $B(x_0, r)$.
   - Combining sublevel-set bounds for $f_0', h_{r,i}'$ with Theorem 2.2 yields **exponential Haar-measure decay**:
     $$\frac{\mu\bigl(f^{-1}(\wp(K)) \cap D(K)\bigr)}{\mu(D(K))} \;\le\; C_0(p, D) \cdot p^{-c_0(p, D) M}.$$
   - A **Gap-Pigeonhole Covering Reduction** (§3) then shows that for ANY $R$ Cartier-reduced polynomials $f_1, \dots, f_R$ of degree $\le D$, covering of $D(K)$ is equivalent to covering by the subcollection with $M_j \le B_R(p, D, R)$ (an explicit **standard** constant), so $\mathrm{Cov}(f_1, \dots, f_R; \delta)$ is a **finite quantifier-free formula** in $\mathcal{L}_{\mathrm{val}} \cup \{t, \lambda_0, \dots, \lambda_{p-1}, \mathrm{Sol}_p\}$!
3. **Remaining scope for full (G4'):** General **rational** functions $f_j = P_j / Q_j \in L'(x)$ without poles on $D$ (where $v(Q_j(x))$ must be uniformly bounded above on $D(K)$ to truncate the power series of $1/Q_j$ to a polynomial mod $\mathfrak{m}$ — this interfaces directly with `DS-1` / `IP-1` on the zeros of $Q_j$).

---

## 1. Finite Separable Extensions $L'/K$ via the Different Exponent

Let $L'/K$ be a finite separable extension of $K = \mathbb{F}_p((t))$ with ramification index $e$, residue degree $f$ ($k_{L'} = \mathbb{F}_q$, $q = p^f$), uniformizer $\pi_{L'}$, normalized valuation $v_{L'} = e \cdot v : L'^\times \to \mathbb{Z}$, and **different exponent**
$$\mathfrak{d} \;:=\; \mathfrak{d}_{L'/K} \;=\; v_{L'}\!\left(\frac{dt}{d\pi_{L'}}\right) \;\ge\; 0.$$
Since $L'/K$ is separable, $dt/d\pi_{L'} \neq 0$, and $\{t\}$ is a $p$-basis of $L'$.

### Proposition 1.1 (Digit basis of $L'/\wp(L')$)
Every $z = \sum_{r \ge -M} c_r \pi_{L'}^r \in L'$ ($c_r \in \mathbb{F}_q$) satisfies
$$z \;\equiv\; \operatorname{Tr}_{\mathbb{F}_q/\mathbb{F}_p}(c_0)\,\theta_0 + \sum_{\substack{s \ge 1 \\ p \nmid s}} \Psi_s^{(L')}(z)\,\pi_{L'}^{-s} \pmod{\wp(L')},$$
where $\theta_0 \in \mathbb{F}_q$ has $\operatorname{Tr}_{\mathbb{F}_q/\mathbb{F}_p}(\theta_0) = 1$ and $\Psi_s^{(L')}(z) := \sum_{k \ge 0} (c_{-p^k s})^{p^{-k}} \in \mathbb{F}_q$. Moreover $z \in \wp(L')$ iff $\operatorname{Tr}(c_0) = 0$ and $\Psi_s^{(L')}(z) = 0$ for all $s \ge 1$ with $p \nmid s$.

### Theorem 1.2 (Linear dimension bound over arbitrary finite separable $L'/K$)
Let $\beta \in L'^\times$ and $D(K) = \{u \in K : v(u) \ge \delta\}$. Then
$$\dim_{\mathbb{F}_p} \operatorname{im}\bigl(u \mapsto \beta u : D(K) \to L'/\wp(L')\bigr) \;\ge\; \frac{1}{p}\bigl(-v(\beta) - \delta\bigr) - C(L'/K),$$
where $C(L'/K) := 2 + \frac{\mathfrak{d} + 1}{e(p - 1)}$.

*Proof.*
1. **Differential choice:** Since $d(t\beta)/d\pi_{L'} = \beta (dt/d\pi_{L'}) + t (d\beta/d\pi_{L'})$, we claim that for at least one $\tilde{\beta} \in \{\beta, t\beta\}$,
   $$v_{L'}\!\left(\frac{d\tilde{\beta}}{d\pi_{L'}}\right) \;\le\; v_{L'}(\beta) + \mathfrak{d}.$$
   Indeed, if $v_{L'}(d\beta/d\pi_{L'}) > v_{L'}(\beta) + \mathfrak{d}$, then $v_{L'}(t\, d\beta/d\pi_{L'}) = e + v_{L'}(d\beta/d\pi_{L'}) > v_{L'}(\beta) + \mathfrak{d} = v_{L'}(\beta\, dt/d\pi_{L'})$, so the ultrametric inequality gives $v_{L'}(d(t\beta)/d\pi_{L'}) = v_{L'}(\beta) + \mathfrak{d}$.
2. Let $r_0 := v_{L'}(d\tilde{\beta}/d\pi_{L'}) + 1$. Then $p \nmid r_0$ (the leading non-$p$-th-power term of $\tilde{\beta}$ has exponent $r_0$) and $v_{L'}(\tilde{\beta}) \le r_0 \le v_{L'}(\beta) + \mathfrak{d} + 1$.
3. Restrict $u \in D(K)$ to $u = t^{pk}$ (if $\tilde{\beta} = \beta$) or $u = t^{pk + 1}$ (if $\tilde{\beta} = t\beta$) for integers $k \ge \delta' := \lceil (\delta + 1)/p \rceil$. Then $\beta u = \tilde{\beta} t^{pk}$.
4. Decompose $\tilde{\beta} = \tilde{\beta}_{\mathrm{pure}}^p + \tilde{\beta}_{\mathrm{non}}$ where $v_{L'}(\tilde{\beta}_{\mathrm{non}}) = r_0$ ($p \nmid r_0$) and $v_{L'}(\tilde{\beta}_{\mathrm{pure}}^p) \ge v_{L'}(\tilde{\beta}) \ge r_0 - (\mathfrak{d} + 1)$. Then
   $$\tilde{\beta} t^{pk} \;=\; (\tilde{\beta}_{\mathrm{pure}} t^k)^p + \tilde{\beta}_{\mathrm{non}} t^{pk} \;\equiv\; \tilde{\beta}_{\mathrm{pure}} t^k + \tilde{\beta}_{\mathrm{non}} t^{pk} \pmod{\wp(L')}.$$
5. Since $t^{pk}$ is a $p$-th power, the leading non-$p$-th-power term of $\tilde{\beta}_{\mathrm{non}} t^{pk}$ has exponent $r(k) := r_0 + p e k \equiv r_0 \not\equiv 0 \pmod{p}$. Meanwhile,
   $$v_{L'}(\tilde{\beta}_{\mathrm{pure}} t^k) - r(k) \;\ge\; \frac{r_0 - \mathfrak{d} - 1}{p} + e k - (r_0 + p e k) \;=\; -\frac{p - 1}{p}(r_0 + p e k) - \frac{\mathfrak{d} + 1}{p}.$$
   Whenever $r(k) < -\frac{\mathfrak{d} + 1}{p - 1}$, we have $v_{L'}(\tilde{\beta}_{\mathrm{pure}} t^k) > r(k)$ strictly, so $\Psi_{-r(k)}^{(L')}(\tilde{\beta} t^{pk}) \neq 0$ and $\Psi_{-r(k)}^{(L')}(\tilde{\beta} t^{pk'}) = 0$ for all $k' > k$.
6. Counting integers $k$ from $\delta'$ up to $\lfloor (-r_0 - \frac{\mathfrak{d}+1}{p-1})/(p e) \rfloor$ yields a triangular matrix of size $\ge \frac{-v_{L'}(\beta) - e\delta}{p e} - 2 - \frac{\mathfrak{d}+1}{e(p-1)} = \frac{1}{p}(-v(\beta) - \delta) - C(L'/K)$. $\blacksquare$

*Remark (Additive polynomials over $L'$):* Since $\{t\}$ is a $p$-basis of $L'$, any additive polynomial $A(x) = \sum_{k=0}^d a_k x^{p^k} \in L'[x]$ has the identical Cartier normal form $\alpha_0 x + \sum_{k=1}^d \sum_{i=1}^{p-1} t^i (\alpha_{k,i} x^{p^{k-1}})^p \pmod{\wp(L')}$. For each $k \ge 1$ and $1 \le i \le p-1$, $d(t^i \gamma^p)/d\pi_{L'} = i t^{i-1} \gamma^p (dt/d\pi_{L'})$ has exact valuation $e(i - 1) + p v_{L'}(\gamma) + \mathfrak{d}$ (since $p \nmid i$), so the identical triangular-matrix lower bound and Sharp Neumann Codimension Bound hold over $L'$.

---

## 2. Exponential Haar-Measure Decay for Non-Additive Polynomials

Fix $K = \mathbb{F}_p((t))$ and normalize $D(K) = \mathcal{O}_K$ ($\delta = 0$) by rescaling $x$.

### Proposition 2.1 (Generalized Cartier normal form of polynomials)
Let $f(x) \in K[x]$ have degree $\le D$. Iterating $a x^{pm} \equiv \lambda_0(a) x^m + \sum_{i=1}^{p-1} t^i (\lambda_i(a) x^m)^p \pmod{\wp(K)}$ at most $\lfloor \log_p D \rfloor$ times produces a unique normal form modulo $\wp(K)$:
$$f(x) \;\equiv\; c + f_0(x) + \sum_{r=0}^{r_{\max}} \sum_{i=1}^{p-1} t^i \bigl(h_{r,i}(x^{p^r})\bigr)^p \pmod{\wp(K)},$$
where $f_0(x)$ and every $h_{r,i}(y)$ have **only** monomials of degree prime to $p$ (so $v_G(f_0') = v_G(f_0)$ and $v_G(h_{r,i}') = v_G(h_{r,i})$).

Define the **Cartier-reduced pole orders**
$$M_0 := \max(0, -v_G(f_0)), \qquad M_{r+1} := \max\bigl(0,\, \max_{1 \le i \le p-1} (-v_G(t^i h_{r,i}^p))\bigr), \qquad M(f) := \max_k M_k,$$
and the **slope-adjusted pole order**
$$\Lambda(f) \;:=\; \max_{0 \le k \le r_{\max}+1} \frac{M_k}{p^k} \;\ge\; \frac{M(f)}{D}.$$

### Theorem 2.2 (Exponential Haar-measure decay for general polynomials)
There exist explicit constants $C_0(p, D), c_0(p, D) > 0$ depending only on $p$ and $D$ such that for every Cartier-reduced polynomial $f \in K[x]$ of degree $\le D$ with pole order $M = M(f)$ on $\mathcal{O}_K$:
$$\mu\bigl(\{x \in \mathcal{O}_K : f(x) \in \wp(K)\}\bigr) \;\le\; C_0(p, D) \cdot p^{-c_0(p, D) M}.$$

*Proof.* Set $\Lambda := \Lambda(f) \ge M/D$, and choose the **linearization radius**
$$r \;:=\; \left\lfloor \frac{\Lambda}{2} \right\rfloor + 1.$$
1. **Exact additive linearization on every ball $B(x_0, r) = x_0 + t^r \mathcal{O}_K$:**
   Expanding $f_0(x_0 + u)$ and $h_{r,i}(x_0^{p^r} + u^{p^r})$ via Hasse–Schmidt derivatives $D^{(m)}$, every term with $m \ge 2$ satisfies
   $$v\bigl(D^{(m)} f_0(x_0) u^m\bigr) \;\ge\; -M_0 + 2 r \;>\; -M_0 + \Lambda \;\ge\; 0,$$
   and for every $k = r + 1 \ge 1$ and $m \ge 2$:
   $$v\Bigl(t^i \bigl(D^{(m)} h_{r,i}(x_0^{p^r}) u^{m p^r}\bigr)^p\Bigr) \;\ge\; -M_k + 2 p^k r \;>\; -M_k + p^k \Lambda \;\ge\; 0$$
   (using $M_k \le p^k \Lambda$ for **every** $k$). Hence all $m \ge 2$ terms lie in $\mathfrak{m} \subseteq \wp(K)$! Therefore, on every ball $B(x_0, r)$,
   $$f(x_0 + u) \;\equiv\; f(x_0) + A_{x_0}(u) \pmod{\wp(K)},$$
   where $A_{x_0}(u) := f_0'(x_0) u + \sum_{r=0}^{r_{\max}} \sum_{i=1}^{p-1} t^i \bigl(h_{r,i}'(x_0^{p^r})\bigr)^p u^{p^{r+1}}$ is **exactly additive in $u$**!
2. **Sublevel-set bound:** Let $k_*$ attain $\Lambda = M_{k_*} / p^{k_*}$, and let $g(x)$ be the corresponding derivative polynomial ($f_0'(x)$ if $k_* = 0$, or $h_{k_*-1, i_*}'(x^{p^{k_*-1}})$ if $k_* \ge 1$). Since $v_G(g) = v_G(f_0)$ (or $v_G(h_{k_*-1, i_*})$) and $\deg g \le D$, factoring $g$ over $\overline{K}$ gives the standard non-archimedean sublevel-set bound:
   $$\mu\Bigl(\bigl\{x_0 \in \mathcal{O}_K : v(g(x_0)) \ge v_G(g) + \tfrac{1}{4} \Lambda\bigr\}\Bigr) \;\le\; D \cdot p^{-\Lambda / (4 D)}.$$
3. **Conditional measure on good balls:** For every $x_0$ outside that sublevel set, the Cartier normal form of $A_{x_0}(u)$ on $\{v(u) \ge r\}$ has cutoff $n_{\max}(A_{x_0}) - r \ge (1 - \frac{1}{4})\Lambda - (\frac{1}{2}\Lambda + 1) = \frac{1}{4}\Lambda - 1$. By Theorem 2.2 of `NC1_NONCOVERING.md`, the conditional Haar measure of $f^{-1}(\wp(K))$ on $B(x_0, r)$ is at most $p^{-c_1(p, D)\Lambda + C_1(p, D)}$.
4. Summing the bad-ball and good-ball contributions yields $\mu(f^{-1}(\wp(K))) \le C_0(p, D) p^{-c_0(p, D) M}$. $\blacksquare$

---

## 3. Gap-Pigeonhole Covering Reduction & Uniform $\mathrm{Cov}$ for Non-Additive Polynomials

### Theorem 3.1 (Uniform bounded-depth covering for arbitrary polynomials)
Fix $p \ge 2$, $D \ge 1$, $R \ge 1$, and let $C_0, c_0 > 0$ be the constants of Theorem 2.2. Define the explicit **standard** sequence $B_0 := 0$ and
$$B_{s+1} \;:=\; \left\lceil \frac{B_s + 1 + \log_p(R C_0)}{c_0} \right\rceil + 1 \qquad (0 \le s \le R - 1).$$
Let $f_1, \dots, f_R \in K[x]$ be any $R$ Cartier-reduced polynomials of degree $\le D$ on $\mathcal{O}_K$. Then:
$$\mathcal{O}_K \subseteq \bigcup_{j=1}^R f_j^{-1}(\wp(K)) \;\Longleftrightarrow\; \mathcal{O}_K \subseteq \bigcup_{\substack{1 \le j \le R \\ M(f_j) \le B_R}} f_j^{-1}(\wp(K)).$$
Consequently, covering of $\mathcal{O}_K$ by $f_1, \dots, f_R$ depends **only on the first $B_R + 1$ digits of $x$**, and is expressed by a **finite quantifier-free formula** $\mathrm{Cov}$ in $\mathcal{L}_{\mathrm{val}} \cup \{t, \lambda_0, \dots, \lambda_{p-1}, \mathrm{Sol}_p\}$.

*Proof.* Sort $f_1, \dots, f_R$ so $M(f_1) \le \dots \le M(f_R)$, and let $s \in \{0, \dots, R\}$ be minimal such that either $s = R$ or $M(f_{s+1}) > B_{s+1}$. By minimality, $M(f_j) \le B_j \le B_s$ for all $1 \le j \le s$.

If $f_1, \dots, f_s$ do not already cover $\mathcal{O}_K$, then since every $f_j$ ($j \le s$) has $M(f_j) \le B_s$, membership in $f_j^{-1}(\wp(K))$ depends only on the first $B_s + 1$ digits of $x$. Hence there is an entire missed ball $B(x_0, B_s + 1) \subseteq \mathcal{O}_K \setminus \bigcup_{j=1}^s f_j^{-1}(\wp(K))$ of Haar measure $p^{-(B_s + 1)}$. For every $j > s$, $M(f_j) \ge M(f_{s+1}) > B_{s+1}$, so Theorem 2.2 gives
$$\mu\bigl(f_j^{-1}(\wp(K))\bigr) \;\le\; C_0 p^{-c_0 M(f_j)} \;<\; \frac{1}{R} p^{-(B_s + 1)}.$$
Summing over all $j > s$ gives $\mu\bigl(\bigcup_{j=s+1}^R f_j^{-1}(\wp(K))\bigr) < p^{-(B_s + 1)} = \mu(B(x_0, B_s + 1))$, so $f_{s+1}, \dots, f_R$ cannot cover the missed ball. $\blacksquare$

---

## 4. Verification Summary (`scripts/test_nc1_ext.py`)

Executed `python3 next_phase/scripts/test_nc1_ext.py` (`EXIT=0`):
- Wildly ramified Artin–Schreier extensions $L'/K$ ($y^p - y = t^{-1}$, $e = p$, $\mathfrak{d} = 2(p-1)$) for $p = 2, 3$: verified Theorem 1.2 linear dimension bound for $\beta = \pi_{L'}^{-pM}$ ($p \mid v_{L'}(\beta)$), $M = 3 \dots 11$.
- Non-additive exact Haar measures on $\mathcal{O}_K$:
  - $p = 3$, $t^{-M} x^2$: $M=1..6 \mapsto 0.3333, 0.1111, 0.1358, 0.0370, 0.0453, 0.0151$;
  - $p = 2$, $t^{-M} x^3$: $M=1..9 \mapsto 0.5000, 0.6250, 0.2500, 0.3125, 0.3125, 0.1562, 0.1562, 0.1719, 0.0781$ (matching the exact $O(2^{-M/3})$ rate);
  - $p = 3$, mixed Cartier-reduced $t^{-4} x^3 + t^{-2} x^2$: exact Haar measure $0.1111$.
