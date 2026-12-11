# Existential UNSAT Certificates for Simultaneous Quadratic Congruences and Precision-Budget No-Go Theorems

Fix a prime $p \ge 2$, $K = \mathbb{F}_p((t))$ with $t$ named, and $O = \mathbb{F}_p[[t]]$. Given a finite family of integral polynomials $Q_1(W; c), \dots, Q_m(W; c)$ of degree at most $2$ in a shared witness tuple $W \in O^d$ and a free precision $s \in tO \setminus \{0\}$, we study whether an existential field formula $E_Q(c, s, a)$ using an auxiliary precision scale $a \to 0$ can certify insolubility of $Q_i(W; c) \equiv 0 \pmod{sO}$.

*Exact zero-float verification script:* [`scripts/quadratic_congruence_certificates_checks.py`](scripts/quadratic_congruence_certificates_checks.py) (`python3 -u -W error`, pure `int`, `EXIT=0`).

## Summary of results

| Result | Scope | Status & Key Mechanism |
|---|---|---|
| **Theorem 1** (Cartier–Residue Duality) | All $p \ge 2$, all $m, d \ge 1, k \ge 0$: simultaneous additive/Frobenius systems $\sum_{\ell=0}^k A_\ell(c) W^{(p^\ell)} + b(c) \equiv 0 \pmod{sO}$ (including **all** char-$2$ diagonal + linear quadratic systems) | Proved unconditionally (direct $\Psi_1(c, s)$, no $a$, no RoS); verified `240/240` |
| **Theorem 2** (SNF + Linear-Form Square-Class QE) | All odd $p \ge 3$, all $m \ge 1, d_1, d_2 \ge 0$: simultaneous diagonal + linear-block systems $A(c) W^{(2)} + B(c) V + \gamma(c) \equiv 0 \pmod{sO}$ (and all $\mathrm{AGL}_d(O)$-orbits) | Proved unconditionally (direct $\Psi_2(c, s)$, no $a$, no RoS); verified `95/95` |
| **Proposition 3** (Ultrametric 2-Ball Helly) | All $p \ge 2$, $d = 1$, all $m \ge 1$: arbitrary simultaneous univariate quadratic congruences | Proved unconditionally (direct $\Psi_3(c, s)$); verified `360/360` |
| **Theorem 4** (Precision-Budget $a \to 0$ No-Go) | All $p \ge 2$, under standing RoS via the Fiberwise Closure Theorem in [FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md) | No existential $a \to 0$ formula can check any non-affine digitwise or uniform $s$-adic blockwise gate (closing truncated Hadamard in [MQSAT_MC_COMPLEXITY_BARRIER.md](MQSAT_MC_COMPLEXITY_BARRIER.md)), nor extract polynomial truncations $\mathbb{F}_p[t]_{< v(s)} + aO$ or pure powers $t^{v(s)} + aO$ |
| **Proposition 5** (Self-Similar Deep Stress Test) | All odd $p \ge 3$, all $k \ge 1$: $Q_1 = x^2 - \eta y^2 - t^{k+1} z$, $Q_2 = z^2 - \eta w^2 + \eta^2 t^{2k} \pmod{t^{2k+2}}$ | UNSAT mod $t^{2k+2}$, SAT mod $t^{2k+1}$, all nonzero $O$-pencil members exact-SAT in $O^4$, self-similar on $(t^L O)^4$ ($0 \le L < k$), exact $\mathbb{F}_{p^2}[[t]]$-root; verified exhaustively across all `5,832` primitive pencils at $p = 3, k = 1$ |

**Sharpness of the boundary:** For odd $p$, allowing the *same* variable $W_j$ to appear both linearly ($W_j$) and quadratically ($W_j^2$) across equations is universal for all quadratic congruence systems via $2 W_j W_k = (W_j + W_k)^2 - W_j^2 - W_k^2$ with linear wire $W_{jk} - W_j - W_k \equiv 0 \pmod{sO}$. For $p = 2$, Theorem 1 handles all diagonal + linear terms $A W^{(2)} + B W + b$, and adding cross-terms $W_j W_k$ is universal.

---

## 1. Theorem 1: Cartier–Residue Duality for Simultaneous Additive/Frobenius Congruences

**Theorem 1.** Fix any prime $p \ge 2$ and integers $m, d \ge 1$, $k \ge 0$. Let $A_0(c), \dots, A_k(c) \in M_{m \times d}(O)$ and $b(c) \in O^m$ depend on free parameters $c$, and let $s \in tO \setminus \{0\}$. Then the simultaneous congruence system
$$\sum_{\ell=0}^k A_\ell(c) \, W^{(p^\ell)} + b(c) \equiv 0 \pmod{sO}, \qquad W = (W_1, \dots, W_d)^T \in O^d,$$
has **no solution** $W \in O^d$ if and only if there exist $\Lambda \in O^m$, $y, z_0, \dots, z_{p-2} \in K$, and $w \in O$ such that:
1. For every $j = 1, \dots, d$,
   $$\sum_{\ell=0}^k L_{p-1}^{(\ell)}\!\left(\frac{(\Lambda^T A_\ell(c))_j}{s}\right) \in O,$$
   where $L_{p-1}^{(\ell)}$ is the $\ell$-fold iterate of the Cartier operator $L_{p-1}$ ($f = \sum_{r=0}^{p-1} t^r L_r(f)^p$).
2. $\displaystyle \frac{\Lambda^T b(c)}{s} = \frac{1}{t} + (t^{p-1} y^p - y) + \sum_{r=0}^{p-2} t^r z_r^p + w.$

This gives an explicit, unconditional direct existential formula $\Psi_1(c, s)$ in $(K, t)$.

*Proof.*
1. **Residue duality on $(O/sO)^m$.** The $\mathbb{F}_p$-bilinear pairing $\langle \Lambda, Y \rangle := \mathrm{Res}_{t=0}(\frac{\Lambda^T Y}{s}\, dt)$ (the $t^{-1}$-coefficient in $K$) vanishes when $Y \in sO^m$ or $\Lambda \in sO^m$ and is nondegenerate on $(O/sO)^m \times (O/sO)^m$: if $v(Y_i) < v(s)$, taking $\Lambda_i = s/(t Y_i) \in O$ and $\Lambda_j = 0$ ($j \neq i$) yields $\langle \Lambda, Y \rangle = 1$. Since $T(W) := \sum_{\ell=0}^k A_\ell W^{(p^\ell)} \bmod sO$ is $\mathbb{F}_p$-linear on $(O/sO)^d$, finite-dimensional linear duality (Farkas's lemma) implies $-b \notin T(O^d) + sO^m$ iff there exists $\Lambda \in O^m$ with $\langle \Lambda, T(W) \rangle = 0$ for all $W \in O^d$ and $\langle \Lambda, b \rangle = 1$.
2. **Exact Cartier adjoint.** For $f \in K$ and $W \in O$, expanding $f W^p = \sum_{r=0}^{p-1} t^r (L_r(f) W)^p$ gives $\mathrm{Res}_{t=0}(f W^p\, dt) = (\mathrm{Res}_{t=0}(L_{p-1}(f) W\, dt))^p = \mathrm{Res}_{t=0}(L_{p-1}(f) W\, dt)$ over $\mathbb{F}_p$. Inducting on $\ell$ gives
   $$\langle \Lambda, T(W) \rangle = \sum_{j=1}^d \mathrm{Res}_{t=0}\!\left(\left[\sum_{\ell=0}^k L_{p-1}^{(\ell)}\!\left(\frac{(\Lambda^T A_\ell)_j}{s}\right)\right] W_j\, dt\right).$$
   For $h_j \in K$, $\mathrm{Res}_{t=0}(h_j W_j\, dt) = 0$ for all $W_j \in O$ iff $h_j \in O$ (if $v(h_j) = -r < 0$, pick $W_j = t^{r-1} \in O$). This is condition (1).
3. **Existential characterization of $\mathrm{Res}_{t=0}(x\, dt) = 1$.** Condition (2) forces $\mathrm{Res}_{t=0}(x\, dt) = 1$ since $\mathrm{Res}(t^{-1}\, dt) = 1$, $\mathrm{Res}((t^{p-1} y^p - y)\, dt) = y_{-1}^p - y_{-1} = 0$, $\mathrm{Res}(t^r z_r^p\, dt) = 0$ for $0 \le r \le p-2$, and $\mathrm{Res}(w\, dt) = 0$ for $w \in O$. Conversely, if $\mathrm{Res}_{t=0}(x\, dt) = 1$, set $x^{(0)} := x - t^{-1}$ and $x^{(n+1)} := L_{p-1}(x^{(n)})$. Whenever $v(x^{(n)}) \le -2$, $v(x^{(n+1)}) = \lceil (v(x^{(n)}) - (p-1))/p \rceil > v(x^{(n)})$, so after finitely many steps $N$, $v(x^{(N)}) \ge -1$; since $\mathrm{Res}(x^{(N)}\, dt) = 0$, we have $w := x^{(N)} \in O$. Telescoping $x^{(n)} - x^{(n+1)} = \sum_{r=0}^{p-2} t^r L_r(x^{(n)})^p + (t^{p-1}(x^{(n+1)})^p - x^{(n+1)})$ from $n = 0$ to $N-1$ gives (2) with $y = \sum_{n=1}^N x^{(n)}$ and $z_r = \sum_{n=0}^{N-1} L_r(x^{(n)})$. $\square$

*(Remark: For any char-$2$ quadratic system, existentially guessing $(U, h) \in \mathrm{GL}_d(O) \times O^d$ to change variables $W = U X + h$ and relaxing off-diagonal cross-terms $X_j X_k$ ($j < k$) to free variables $V_{jk} \in O$ produces a sound $\mathrm{AGL}_d(O)$-invariant existential UNSAT certificate.)*

---

## 2. Theorem 2: SNF + Linear-Form Square-Class QE (Odd $p$)

**Theorem 2.** Fix any odd prime $p \ge 3$ and integers $m \ge 1$, $d_1, d_2 \ge 0$. Consider the simultaneous congruence system
$$A(c) W^{(2)} + B(c) V + \gamma(c) \equiv 0 \pmod{sO}, \qquad W \in O^{d_1},\; V \in O^{d_2},$$
with $A(c) \in M_{m \times d_1}(O)$, $B(c) \in M_{m \times d_2}(O)$, $\gamma(c) \in O^m$, and $s \in tO \setminus \{0\}$. Then **UNSAT** has an explicit, effective, unconditional direct existential formula $\Psi_2(c, s)$ in $(K, t)$. More generally, the same holds for any quadratic system simultaneously transformable to this form by an affine unimodular change of variables $W = U X + h$ ($(U, h) \in \mathrm{GL}_d(O) \times O^d$), including all single odd-$p$ quadratic congruences $m = 1$ in arbitrary dimension.

*Proof.*
1. **Smith Normal Form over the DVR $O$.** Rewrite the congruence as $C (Z, V, U)^T = -\gamma$ over $O$, where $C := [A \mid B \mid s I_m] \in M_{m \times (d_1 + d_2 + m)}(O)$ and $Z_j = W_j^2 \in \square_O := \{x^2 : x \in O\}$. Since $O$ is a DVR, there exist $P \in \mathrm{GL}_m(O)$ and $Q \in \mathrm{GL}_{d_1 + d_2 + m}(O)$ with $P C Q = [\mathrm{diag}(\pi_1, \dots, \pi_m) \mid 0]$ ($\pi_i \neq 0$). Set $w := -P\gamma \in O^m$. If $v(\pi_i) > v(w_i)$ for some $i$, the system is already linearly UNSAT. Otherwise set $y_i := w_i / \pi_i \in O$; the exact integral solution set is parametrized by free $X \in O^{d_1+d_2}$ via $(Z, V, U)^T = Q(y_1, \dots, y_m, X_1, \dots, X_{d_1+d_2})^T$. Reading the first $d_1$ rows gives affine-linear forms $\ell_1(X), \dots, \ell_{d_1}(X)$ over $O$ such that
   $$\mathrm{Sol}(c, s) \;\Longleftrightarrow\; \exists X \in O^{d_1 + d_2} \bigwedge_{j=1}^{d_1} \ell_j(X) \in \square_O.$$
   This equivalence holds for every valid SNF $(P, Q, \pi)$, so $\Psi_2$ existentially guesses one valid SNF and applies Step 2.

2. **Quantifier elimination for linear forms with valuations and square classes over $K$.** Let $\mathcal{L}_{\mathrm{lin}}$ be the language of Boolean combinations of $L_i(X) = 0$, $v(L_i(X)) \le v(L_j(X))$, $v(L_i(X)) < v(L_j(X))$, and $L_i(X) \in \varepsilon (K^\times)^2$ ($\varepsilon \in \{1, \eta, t, \eta t\}$, $\eta \in \mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$) on affine-linear forms $L_i(X)$ in $X = (X_1, \dots, X_k)$ over $K$. Note $X_r \in O$ is $v(1) \le v(X_r)$ and $\ell_j(X) \in \square_O$ is $\ell_j(X) = 0 \lor (v(1) \le v(\ell_j(X)) \land \ell_j(X) \in (K^\times)^2)$.

   To eliminate $X_k$ from a conjunction $\Phi(X', X_k)$ ($X' = (X_1, \dots, X_{k-1})$), split finitely on $a_i = 0$ vs $a_i \neq 0$ for each $X_k$-coefficient $a_i$ (independent of $X'$). If any equality $L_i = 0$ has $a_i \neq 0$, solve $X_k = r_i(X')$ and substitute. Otherwise write each $X_k$-dependent form as $L_i = a_i(X_k - r_i(X'))$, with $r_i(X')$ affine-linear in $X'$.
   - *Case 1:* $X_k = r_u(X')$ for some root $r_u$. Substitute directly.
   - *Case 2:* $X_k \neq r_u(X')$ for all $u$. Pick $u_0$ maximizing $v(X_k - r_u(X'))$, set $y := X_k - r_{u_0}(X') \in K^\times$, and write $d_u(X') := r_{u_0}(X') - r_u(X')$. Partition roots into `lt` ($v(d_u) < v(y)$), `eq` ($v(d_u) = v(y)$), and `gt` ($v(d_u) > v(y)$). Maximality of $u_0$ prevents leading-term cancellation in $y + d_u$ for $u \in \mathrm{eq}$.
     - *Subcase 2a ($\mathrm{eq} \neq \emptyset$):* Pick $j_1 \in \mathrm{eq}$ and write $y = d_{j_1}(X') u_0'$ ($u_0' \in O^\times$, residue $\bar{u} \in \mathbb{F}_p^\times$). For each $j \in \mathrm{eq}$, pick $\bar{c}_j \in \mathbb{F}_p^\times$ ($\bar{c}_{j_1} = 1$) with $v(d_j - \bar{c}_j d_{j_1}) > v(d_{j_1})$ and require $\bar{u} + \bar{c}_j \not\equiv 0 \pmod p$. Since $1 + tO \subseteq (K^\times)^2$ for odd $p$, all valuations and square classes reduce purely to affine-linear forms in $X'$.
     - *Subcase 2b ($\mathrm{eq} = \emptyset$):* Square-class conditions on `gt`-forms either conflict or determine a single square class $\varepsilon_y (K^\times)^2$ (fixing parity $b \in \{0, 1\}$ for $v(y)$). Valuation inequalities between `gt`-forms and $X'$-determined forms yield lower bounds $v(L(X')) \le v(y)$ (or $<$) and upper bounds $v(y) \le v(U(X'))$ (or $<$). By Helly's property on intervals in $\mathbb{Z}$, a finite intersection of integer intervals contains an integer of parity $b$ iff each lower/upper pair $(L, U)$ with strictness gap $g \in \{0, 1, 2\}$ satisfies either $v(t^{g+1} L) \le v(U)$ or ($v(t^g L) = v(U)$ with matching parity on $v(L)$, expressed via square classes on $L$).

   Repeating for $X_k, \dots, X_1$ yields an effective quantifier-free $\mathcal{L}_{\mathrm{lin}}$-formula in $(c, s, P, Q, \pi)$, whose negation is unconditionally existentially definable in $(K, t)$. $\square$

---

## 3. Proposition 3: Univariate Multi-Quadratic Congruences ($d = 1$, All $p \ge 2$)

**Proposition 3.** For every prime $p \ge 2$ (including $p = 2$) and every $m \ge 1$, simultaneous UNSAT of $a_i(c) W^2 + b_i(c) W + c_i(c) \equiv 0 \pmod{sO}$ ($i = 1, \dots, m$, $W \in O$) has an unconditional direct existential formula in $(K, t)$.

*Proof.* If $S_i := \{W \in O : Q_i(W) \equiv 0 \pmod{sO}\}$ is nonempty, fix $r_i \in S_i$ and set $\delta_i := 2 a_i r_i + b_i$ ($b_i$ at $p = 2$). For $h \in O$, $Q_i(r_i + h) \equiv h(\delta_i + a_i h) \pmod{sO}$.
- If $v(\delta_i) < v(a_i)$ or $v(s) \le 2 v(\delta_i) - v(a_i)$, then $S_i = r_i + t^{\rho_i} O$ is a single closed ball ($\rho_i = \max(0, v(s) - v(\delta_i))$ when $v(\delta_i) < v(a_i)$, else $\rho_i = \max(0, \lceil (v(s) - v(a_i))/2 \rceil)$).
- Otherwise $r_i' := r_i - \delta_i/a_i \in O$ and $S_i = (r_i + \frac{s}{\delta_i} O) \sqcup (r_i' + \frac{s}{\delta_i} O)$ is exactly two disjoint closed balls.

By ultrametric Helly's property for closed balls in $O$, $\bigcap_{i=1}^m S_i = \emptyset$ iff either some $S_i = \emptyset$ (existential by Theorem 1 at $p = 2$ or Theorem 2 at odd $p$) or every choice $\sigma \in \{1, 2\}^m$ of one ball per equation contains a disjoint pair. $\square$

---

## 4. Theorem 4: Precision-Budget $a \to 0$ No-Go Theorems for Series-Encoded Proof Checkers

**Theorem 4.** Assume the project's standing resolution hypothesis (so the Fiberwise Closure Theorem of [FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md](FIELD_AND_TRUNCATION_TWO_BLOCK_EQUIVALENCE.md) holds in $K = \mathbb{F}_p((t))$). Fix any prime $p \ge 2$.

1. **(Dichotomy for digitwise and $s$-adic blockwise gates.)** Let $g : \mathbb{F}_p^r \to \mathbb{F}_p$ act digitwise on $O^r$: $(g(X^{(1)}, \dots, X^{(r)}))_n := g(x^{(1)}_n, \dots, x^{(r)}_n)$. There exists an existential formula $\Phi_g(X^{(1)}, \dots, X^{(r)}, Z, a)$ holding for arbitrarily small nonzero $a$ when $Z = g(X^{(1)}, \dots, X^{(r)})$ and failing for all sufficiently small nonzero $a$ otherwise **if and only if $g$ is affine $\mathbb{F}_p$-linear**. In particular:
   - Uniform truncated bitwise Hadamard product $Z \equiv X \odot Y \pmod{aO}$ is **not** existentially definable in $(K, t)$ (closing the open question in [MQSAT_MC_COMPLEXITY_BARRIER.md](MQSAT_MC_COMPLEXITY_BARRIER.md)).
   - Uniform $s$-adic blockwise nonlinear verification on $Y = \sum_{j \ge 0} y_j s^j$ ($z_j \equiv x_j y_j \pmod{sO}$ or $z_j \equiv Q(y_j) \pmod{sO}$ for any non-affine $Q$) is impossible at precision $a \to 0$, as specializing $s = t$ produces a non-affine digitwise gate.
2. **(No-go for polynomial truncation and pure-power extraction.)** There is no existential formula $\Phi(s, a, y)$ holding for arbitrarily small $a \neq 0$ when $y \in \mathbb{F}_p[t]_{< v(s)}$ (resp. $y = t^{v(s)}$) and failing for all sufficiently small $a \neq 0$ otherwise.

*Proof.*
- **(1):** If $g$ is affine, $Z = \frac{c_0}{1-t} + \sum_{i=1}^r c_i X^{(i)}$ is linear. Conversely, if $\Phi_g$ exists for non-affine $g$, the Fiberwise Closure Theorem gives an exact existential definition of $Z = g(X^{(1)}, \dots, X^{(r)})$. Fixing all but one or two coordinates to constant series $u_k / (1 - t) \in O$ and taking a nonzero second difference yields an existentially definable binary digitwise map $h : O^2 \to O$ with $h(0, Y) = h(X, 0) = 0$ and $h(1, 1) = \lambda \in \mathbb{F}_p^\times$. Setting $A := \sum_{n=0}^\infty t^{p^n} \in tO$ (unique root of $A^p - A + t = 0$ in $tO$) gives an infinite existentially definable subset $S := \{h(A, Y) : Y \in O\} \subseteq V_p := \{\sum_{n=0}^\infty c_n t^{p^n} : c_n \in \mathbb{F}_p\}$. By the unconditional Analytic Arc Lemma ([MQSAT_MC_COMPLEXITY_BARRIER.md](MQSAT_MC_COMPLEXITY_BARRIER.md)), $S$ contains $f(t^M O)$ for a nonconstant $f(u) = \sum_{j \ge 0} \alpha_j u^j \in K[[u]]$. Taking minimal $j = p^e q \ge 1$ ($p \nmid q$) with $\alpha_j \neq 0$, both $f(t^N) - f(0) = \alpha_j t^{jN} + O(t^{(j+1)N})$ and $f(t^N(1+t)) - f(t^N) = q \alpha_j t^{jN + p^e} + O(t^{jN + p^e + 1})$ lie in $S - S \subseteq V_p$, forcing both $p^{r_N}$ and $p^{r_N} + p^e$ to be powers of $p$ for all $N \ge M$, impossible once $p^{r_N} > p^e$.
- **(2):** Fiberwise Closure plus projecting $s \in tO \setminus \{0\}$ would existentially define the countably infinite sets $\mathbb{F}_p[t]$ or $\{t^M : M \ge 1\}$, violating the Analytic Arc Lemma (every infinite existentially definable subset of $K$ has cardinality $2^{\aleph_0}$). $\square$

---

## 5. Proposition 5: Self-Similar Deep Stress-Test Family ($d = 4, m = 2$, All Odd $p$)

Fix an odd prime $p \ge 3$, a non-square $\eta \in \mathbb{F}_p^\times$, and any $k \ge 1$. Consider at precision $s = t^{2k+2}$:
$$Q_1(x, y, z, w) := x^2 - \eta y^2 - t^{k+1} z \equiv 0 \pmod{t^{2k+2}}, \qquad Q_2(x, y, z, w) := z^2 - \eta w^2 + \eta^2 t^{2k} \equiv 0 \pmod{t^{2k+2}}.$$

**Proposition 5.** For every odd prime $p \ge 3$ and every $k \ge 1$:
1. **UNSAT mod $t^{2k+2}$:** Anisotropy of $z^2 - \eta w^2$ over $\mathbb{F}_p$ forces $t^k \mid z, w$ from $Q_2 \equiv 0 \pmod{t^{2k}}$; writing $(z, w) = (t^k \tilde{z}, t^k \tilde{w})$, parity of $v(x^2 - \eta y^2)$ in $Q_1 \equiv 0 \pmod{t^{2k+2}}$ forces $t \mid \tilde{z}$, leaving $\tilde{w}^2 \equiv \eta \pmod t$, impossible.
2. **SAT mod $t^{2k+1}$:** Lifting a smooth $\mathbb{F}_p^2$-root of $\tilde{z}^2 - \eta \tilde{w}^2 = -\eta^2$ to $(\tilde{z}_*, \tilde{w}_*) \in O^2$ gives $(0, 0, t^k \tilde{z}_*, t^k \tilde{w}_*)$, solving $Q_2 = 0$ exactly and $Q_1 \equiv 0 \pmod{t^{2k+1}}$.
3. **Every nonzero $O$-pencil member $\lambda_1 Q_1 + \lambda_2 Q_2$ has an exact solution in $O^4$:** Scale $\min(v(\lambda_1), v(\lambda_2)) = 0$.
   - $\lambda_2 = 0$: $(0, 0, 0, 0)$.
   - $v(\lambda_2) = 0$: $x = y = 0$, $(z, w) = (t^k \tilde{z}, t^k \tilde{w})$ lifts the smooth $\mathbb{F}_p^2$-root of $\lambda_2(\tilde{z}^2 - \eta \tilde{w}^2 + \eta^2) = 0$ by Hensel.
   - $v(\lambda_2) \ge 2$: $x = y = w = 0$, $z = t^k \tilde{z}$ lifts the simple root $\tilde{z} \equiv 0 \pmod t$ of $-\lambda_1 \tilde{z} + (\lambda_2/t)(\tilde{z}^2 + \eta^2) = 0$ by Hensel.
   - $v(\lambda_2) = 1$ ($\lambda_2 = t u$, $u \in O^\times$): completing the square in $\tilde{z}$ gives $(x^2 - \eta y^2) + t^{2k+1} u ((\tilde{z} - \frac{\lambda_1}{2u})^2 - \eta \tilde{w}^2 - r) = 0$ with $r = \frac{\lambda_1^2}{4u^2} - \eta^2$. For $v(r) = 0$ or even $v(r) \ge 2$, take $x = y = 0$ and solve the binary norm in $(\tilde{z}, \tilde{w})$; for odd $v(r) \ge 1$, take $\tilde{z} = \frac{\lambda_1}{2u}, \tilde{w} = 0$, making $t^{2k+1} u r$ have even valuation $\ge 2k+2$, absorbed exactly by $x^2 - \eta y^2$.
4. **Exact self-similarity on $(t^L O)^4$ ($0 \le L < k$):** Setting $W = t^L \widetilde{W}$ and dividing by $t^{2L}$ reproduces the same family with $k \mapsto k - L \ge 1$, defeating every fixed-depth residue split $W \bmod t^L$ followed by pencil/single-quadratic tests.
5. **Exact root over $\mathbb{F}_{p^2}[[t]]$:** $(0, 0, 0, t^k \sqrt{\eta})$ solves $Q_1 = Q_2 = 0$, ruling out all polynomial Nullstellensatz certificates $\sum P_i Q_i \equiv c_0 \not\equiv 0 \pmod{t^{2k+2}}$ of any degree.
6. **Sharp boundary of Theorem 2:** Its quadratic parts are simultaneously diagonal ($A_1 = \mathrm{diag}(1, -\eta, 0, 0)$, $A_2 = \mathrm{diag}(0, 0, 1, -\eta)$), departing from Theorem 2 only via the single linear coupling $-t^{k+1} z$ in $Q_1$ ($b_1 \notin \mathrm{Im}(A_1)$ and $b_1 \notin \ker(A_2)$, an $\mathrm{AGL}_4(O)$-invariant obstruction).
