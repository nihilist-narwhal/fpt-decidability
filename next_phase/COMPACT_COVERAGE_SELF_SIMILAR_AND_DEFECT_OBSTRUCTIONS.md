# Closed Compact Coverage Sentences: Self-Similar, Fiber-Diversity, and Defect-Model Obstructions

Fix a prime $p \ge 2$, $K = \mathbb{F}_p((t))$ with $t$ named, $O = \mathbb{F}_p[[t]]$, and $R_N = O/(t^N)$. Given an arbitrary finite list of polynomials $F$ over $\mathbb{F}_p[t]$, we study whether one can compute an integer $B(F) \ge 1$ such that
$$\bigl[\forall x \in O^m\;\exists y \in O^n\quad F(x, y) = 0\bigr] \quad\Longleftrightarrow\quad \bigl[\forall x \in R_{B(F)}^m\;\exists y \in R_{B(F)}^n\quad F(x, y) = 0\bigr],$$
equivalently whether there is a complete, effectively enumerable certificate of truth for the closed coverage sentence $\sigma_F : \forall x \in O^m \, \exists y \in O^n \, F(x, y) = 0$.

*Exact zero-float verification script:* [`scripts/compact_coverage_obstructions_checks.py`](scripts/compact_coverage_obstructions_checks.py) (`python3 -u -W error`, pure `int`, `EXIT=0`).

## Summary

We construct a single explicit true closed compact coverage sentence $\sigma_{F_q}$ on $O^2$ and analyze both the strongest geometric coverage mechanisms and the strongest axiomatic proof-search mechanisms:

1. **Theorem 1 (All-in-one geometric/slice/moment obstruction for a single closed sentence):** For any $q = p^e \ge p$, the single compact equation
   $$F_q(a, b; Y) := \prod_{r \in \mathbb{F}_p} \Big( \sum_{i=0}^{q-1} t^i Y_i^q - (ta)^{q-1} Y_0 - b + r (ta)^q \Big) = 0$$
   is **100% surjective** on $(a, b) \in O^2$, yet simultaneously defeats:
   - the unconditional verified Hensel + $p$-basis unpacking ball enumerator ([COMPUTING_THE_VOLUME_OF_POLYNOMIAL_IMAGES.md](COMPUTING_THE_VOLUME_OF_POLYNOMIAL_IMAGES.md)): not a single point on the entire line $\{0\} \times O$ lies in any verified ball of any unpacking depth;
   - finite algebraic slices / dimension decrease after any finite Cartier unpacking ([SELF_SIMILAR_SMOOTH_MULTISECTION_OBSTRUCTION.md](SELF_SIMILAR_SMOOTH_MULTISECTION_OBSTRUCTION.md)): no finite list of algebraic selections of relative dimension $\le q - 2$ covers any neighborhood of any point on $\{0\} \times O$, forcing witness transcendence degree $\ge q - 1$ over $D(a, b)$ in elementary extensions;
   - the Hankel moment rank test ([SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md](SENTENCE_TRANSFER_AND_TRUNCATION_SPECTRA.md)): for $F_2$, the number of distinct positive fiber sizes over $R_N$ is $\ge \lfloor(N-1)/4\rfloor + 1 = \Omega(N)$.
2. **Theorem 2 (Incompleteness of `(A1)` + $\mathrm{Th}_\exists(K, t)$ for closed coverage):** Under standing RoS, the explicit henselian defect subfield $L := K(s^{\mathbb{Q}})^h \subset H = K((s^{\mathbb{Q}}))$ satisfies `(A1)` and $\mathrm{Th}_\exists(K, t)$ (with all $K$-parameters), yet **falsifies the true closed coverage sentence $\sigma_{F_p}$**.
3. **Theorem 3 (Archimedean completeness and first unsupported inference of `(A1) + (A2)`):** Adding the first-order extremality scheme `(A2)` forces every true compact coverage sentence $\sigma_F$ to hold in every model with Archimedean value group $\Gamma_L = \mathbb{Z}$. Its exact first unsupported inference is **nonstandard value groups** such as $H = K((s^{\mathbb{Q}})) \models \mathrm{(A1)} + \mathrm{(A2)} + \mathrm{Th}_\exists(K, t)$ (under RoS), where $\max_{y \in O_H^n} v(E(x, y))$ can halt at a finite nonstandard $\gamma > \mathbb{N}$.

---

## 1. Theorem 1: Compact Surjective Self-Similar Polynomial $F_q$

Put $P_q(Y) := \sum_{i=0}^{q-1} t^i Y_i^q$ for $q = p^e \ge p$, and define
$$F_q(a, b; Y) := \prod_{r \in \mathbb{F}_p} \Big( P_q(Y) - (ta)^{q-1} Y_0 - b + r (ta)^q \Big) = 0, \qquad (a, b) \in O^2,\; Y \in O^q.$$

**Theorem 1.**
1. **Truth:** $O \models \forall (a, b) \in O^2 \, \exists Y \in O^q \, F_q(a, b; Y) = 0$.
2. **Uncovered codimension-$1$ line for verified Hensel+unpacking balls:** Every point $(a, b)$ with $a \neq 0$ lies in an ordinary smooth Hensel ball, yet **no point** $(0, b_0) \in \{0\} \times O$ lies in any verified Hensel+unpacking ball of any depth $e' \ge 0$.
3. **No finite-slice dimension reduction on any neighborhood of $\{0\} \times O$:** After any finite Cartier unpacking depth $e'$ of $(a, b)$ (even allowing rational operations and bounded algebraic choices between digits), no finite collection of algebraic selections of relative dimension $\le q - 2$ covers any open neighborhood of any point $(0, b_0) \in \{0\} \times O$. By compactness ([SMOOTH_COVERAGE_AND_MULTISECTIONS.md](SMOOTH_COVERAGE_AND_MULTISECTIONS.md)), in some elementary extension $M \equiv (K, t)$ there is $(a, b) \in O_M^2$ such that every witness $Y \in O_M^q$ of $F_q(a, b; Y) = 0$ has transcendence degree $\ge q - 1$ over $D(a, b)$.
4. **Unbounded fiber-size diversity:** For $p = q = 2$ and every $N \ge 5$, the fiber size $k_N(a, b) = \#\{Y \in R_N^2 : F_2(a, b; Y) = 0\}$ attains $2^{N + 2v + 1}$ for every $1 \le v < N/4$, giving at least $\lfloor (N-1)/4 \rfloor + 1 = \Omega(N)$ distinct positive fiber sizes over $R_N$.

*Proof.*
- **(1)** At $a = 0$, $Y_i = \lambda_i^{(e)}(b) \in O$ solves the $r = 0$ factor $P_q(Y) = b$. At $a \neq 0$, put $\alpha := ta \in tO \setminus \{0\}$ and $r_0 := \mathrm{ct}(\alpha^{-q} b) \in \mathbb{F}_p$. Setting $Y_i = \alpha Z_i$, the $r_0$-th factor becomes $\sum_{i=0}^{q-1} t^i Z_i^q - Z_0 = \beta := \alpha^{-q} b - r_0$ with $\mathrm{ct}(\beta) = 0$. Write $\beta = \sum_{m \ge -M} \beta_m t^m$ ($\beta_0 = 0$) and $Z_0 = \sum c_r t^r$. Solve $c_r - c_{qr} = \beta_{qr}$ by setting $c_r = 0$ for $r < -M$, solving in increasing order for $-M \le r < 0$, setting $c_0 = 0$, and propagating from $c_r = 0$ ($q \nmid r$, $r > 0$) along chains $r, qr, q^2 r, \dots$. For $1 \le j < q$, set the $t^r$-coefficient of $Z_j$ to $\beta_{qr+j} + c_{qr+j}$. This yields $Z \in K^q$. Finally, $Y = \alpha Z$ is automatically integral: if $m := \min_i v(Y_i) < 0$, the nonzero terms of $P_q(Y)$ have distinct valuations mod $q$, so $v(P_q(Y)) \le qm + q - 1 \le m < m + (q-1) \le v(\alpha^{q-1} Y_0)$ since $v(\alpha) \ge 1$, contradicting $b - r_0 \alpha^q \in O$.
- **(2)–(3)** Write $\alpha = ta \in tO$. For any $b_0 = P_q(D) \in O$ ($D \in O^q$), the target isomorphism $b = P_q(D) - \alpha^{q-1} D_0 + \tilde{b}$ and shift $Y = D + \widetilde{Y}$ preserves every factor of $F_q$ and sends $(0, 0) \mapsto (0, b_0)$, reducing to neighborhoods $t^L O \times t^L O$ of $(0, 0)$. Under $\alpha = A^q$, $b = B^q$ ($A, B \in t^L O$) and the invertible affine map $Y_0 = B + A^{q-1} Z_0$, $Y_i = A^{q-1} Z_i$ ($1 \le i < q$), every factor obeys the exact self-similarity identity
  $$P_q(Y) - \alpha^{q-1} Y_0 - b + r \alpha^q \;=\; A^{q(q-1)} \Big( P_q(Z) - A^{q-1} Z_0 - B + r A^q \Big).$$
  Iterating $k$ times with $q^k \ge p^{e'}$ exceeds any Cartier unpacking depth $e'$ inside $t^L O \times t^L O$. For any $c \in (t^L O)^q$, take $A_n = t^{L+n}$ ($n \ge 1$) and $B_n = P_q(c) - A_n^{q-1} c_0 \in t^L O$. Since $\mathrm{ct}(A_n^{-q} B_n) = 0$, every $r \in \mathbb{F}_p \setminus \{0\}$ gives $\mathrm{ct}(A_n^{-q}(B_n - r A_n^q)) = -r \neq 0$, hence no solution; every witness $Z_n \in O^q$ solves the $r = 0$ factor and converges to $c$ as $n \to \infty$ by compactness of $O^q$ and injectivity of $P_q$. Because the curves $B = P_q(c) - A^{q-1} c_0$ are distinct and $(t^L O)^q$ is Zariski dense in $\mathbb{A}^q$, any finite collection of algebraic selections of relative dimension $\le d$ has Zariski closure of dimension $\le 2 + d$, meeting $A = 0$ in dimension $\le 1 + d \ge q$, forcing $d \ge q - 1$. Verified Hensel+unpacking balls are étale slices ($d = 0 < q - 1$), so none can contain any $(0, b_0)$.
- **(4)** Fix $p = q = 2$, $N \ge 5$, and $a \in R_N$ with $v(\alpha) = v(ta) = v$ satisfying $1 \le v < N/4$ (so $N - 2v > 2v$). Setting $u := L_a(Y) - b \in R_N$, $u(u + \alpha^2) \equiv 0 \pmod{t^N}$ iff $u \in t^{N-2v} R_N$ or $u \in \alpha^2 + t^{N-2v} R_N$ (two disjoint cosets of size $2^{2v}$). Since $N - 2v > 2v$, $\mathrm{ct}(\alpha^{-2} u)$ is identically $0$ on the first coset and $1$ on the second. Because $\mathrm{Im}(L_a) = \{w \in R_N : \mathrm{ct}(\alpha^{-2} w) = 0\}$ has index $2$ in $R_N$ and kernel size $2^{N+1}$, exactly one coset lies in $\mathrm{Im}(L_a) - b$, giving $k_N(a, b) = 2^{2v} \cdot 2^{N+1} = 2^{N + 2v + 1}$. $\square$

---

## 2. Theorem 2: Incompleteness of `(A1)` + $\mathrm{Th}_\exists(K, t)$ for Closed Coverage

Let `(A1)` denote the first-order theory of Henselian valued fields of characteristic $p$, residue field $\mathbb{F}_p$, $\mathbb{Z}$-group value group with least positive element $v(t) = 1$, and $p$-basis $\{t\}$.

**Theorem 2.** Under standing RoS, there exists a model $L \models \mathrm{(A1)} + \mathrm{Th}_\exists(K, t)$ (agreeing with $K$ on all existential sentences with parameters from $K$) that **falsifies the true compact coverage sentence $\sigma_{F_p}$** of Theorem 1.

*Proof.* Inside $H := \mathbb{F}_p((t^{\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}})) \cong K((s^{\mathbb{Q}}))$ ($t = t^{(0,1)}$, $s = t^{(1,0)}$), put $L_0 := K(s^{\mathbb{Q}}) = \bigcup_{N \ge 1} K(s^{1/N})$ and let $L := L_0^h = \bigcup_{N \ge 1} K(s^{1/N})^h \subset H$ be its henselization for the fine valuation $v$.
1. $L$ is Henselian with residue field $\mathbb{F}_p$, value group $\Gamma_L = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$, and $p$-basis $\{t\}$ (since $s^q = (s^{q/p})^p \in L_0^p$ and $L/L_0$ is separable algebraic). Since $K \subset L \subset H$ and $K \prec_\exists H$ under RoS ([HAHN_VS_FPT_PURE_LVAL_AUDIT.md](HAHN_VS_FPT_PURE_LVAL_AUDIT.md)), $L$ agrees with $K$ on all existential sentences over $K$.
2. The defect series $\theta := \sum_{k=1}^\infty s^{-1/p^k} \in H$ satisfies $\theta^p - \theta = s^{-1} \in L_0 \subset L$, yet $\theta \notin L$ because every element of $K(s^{1/N})^h$ has support in $\frac{1}{N}\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Z}$. Set $a := t^{-1} s \in O_L$ ($\alpha = ta = s$) and $b := s^{p-1} \in O_L$. If $Y \in O_L^p$ solved the $r$-th factor of $F_p(a, b; Y) = 0$ in $L$, setting $Z_i := Y_i / s \in L$ would yield
   $$(Z_0 - \theta)^p - (Z_0 - \theta) + r = (Z_0^p - Z_0) - s^{-1} + r = -\sum_{i=1}^{p-1} t^i Z_i^p.$$
   Choosing $N$ with $Z_0 \in K(s^{1/N})^h$ and $p^k > N$, the term $-s^{-1/p^k}$ survives in $Z_0 - \theta$, so $v(Z_0 - \theta) \le (-1/p^k, 0) < (0, 0)$. The LHS therefore has valuation $p \cdot v(Z_0 - \theta)$ (whose $\mathbb{Z}$-coordinate is $0 \pmod p$), whereas every nonzero summand on the RHS has $\mathbb{Z}$-coordinate $i \not\equiv 0 \pmod p$, contradiction. $\square$

---

## 3. Theorem 3: Archimedean Completeness and Nonstandard Wall for `(A1) + (A2)`

Let `(A2)` be the first-order extremality axiom scheme (every polynomial over $L$ attains $\max_{O_L^n} v(E)$).

**Theorem 3.**
1. **Archimedean completeness:** Every model $L \models \mathrm{(A1)} + \mathrm{(A2)}$ with Archimedean value group $\Gamma_L = \mathbb{Z}$ satisfies every compact coverage sentence $\sigma_F$ true in $O = \mathbb{F}_p[[t]]$.
2. **Exact first unsupported inference of proof search in $\mathcal{T}_2 := \mathrm{(A1)} + \mathrm{(A2)} + \mathrm{Th}_\exists(K, t)$:** First-order compactness forces $\mathcal{T}_2$ to admit nonstandard-value-group models such as the maximally complete Hahn field $H = K((s^{\mathbb{Q}})) \models \mathcal{T}_2$ (under RoS). In $H$, $\max_{y \in O_H^n} v(E(x, y))$ can halt at a finite nonstandard element $\gamma \in \Gamma_H$ with $\mathbb{N} < \gamma < \infty$. Hence completeness of $\mathcal{T}_2$ for closed coverage is equivalent to proving $\mathrm{Th}_{\forall\exists}(L, t) = \mathrm{Th}_{\forall\exists}(K, t)$ for all `(A1) + (A2)` models (already subsuming the open $C_2$ conjecture for all degrees $d$ over $H$, e.g. [HAHN_C2_QUARTICS_AND_QUADPAIRS.md](HAHN_C2_QUARTICS_AND_QUADPAIRS.md)).

*Proof of (1).* Encode $F = (F_1, \dots, F_r)$ into $E(x, y) := \sum_{i=0}^{r-1} t^i F_{i+1}(x, y)^{p^e}$ ($p^e \ge r$). For any $x \in O_L^m$ and every standard $N \in \mathbb{N}$, $O_L / t^N O_L \cong R_N \models \forall x \, \exists y \, F(x, y) = 0$, so $\sup_{y \in O_L^n} v(E(x, y)) \ge p^e N$. By `(A2)`, the supremum is attained at some $y_0 \in O_L^n$; since $\Gamma_L = \mathbb{Z}$ has no finite element above $\mathbb{N}$, $v(E(x, y_0)) = \infty$, hence $F(x, y_0) = 0$. $\square$

---

## 4. Strategic Consequence: Closed Sentence vs. Uniformity

- Asking only for the truth of a closed coverage sentence **genuinely bypasses uniformity** on smooth/unpacked-smooth compact morphisms (where compactness turns verified balls into a finite cover) and in principle via axiomatic completeness of a theory strictly weaker than model-completeness.
- However, **every geometric local-covering, finite-slice, leading-jet, and bounded-diversity mechanism** still fails on a single true closed compact sentence (Theorem 1 + [WILD_HOLES_WITH_FULL_LIMITING_ANGULAR_IMAGE.md](WILD_HOLES_WITH_FULL_LIMITING_ANGULAR_IMAGE.md)). Notably, the only known certificate proving $\sigma_{F_q}$ still goes through **uniform** Cartier–Residue duality on its branches.
- The cleanest genuinely closed-sentence route to $B(F)$ is therefore **model-theoretic**: establishing $\forall\exists$-transfer from $K = \mathbb{F}_p((t))$ to arbitrary `(A1) + (A2)` models (starting with $H = K((s^{\mathbb{Q}}))$), which would make first-order proof search in $\mathcal{T}_2$ a complete truth recognizer without requiring model-completeness or uniform complements.
