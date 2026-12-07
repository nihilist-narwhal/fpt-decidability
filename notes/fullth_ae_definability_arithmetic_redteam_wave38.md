# Wave 38 Strike `38-C` — Full $\mathrm{Th}(\mathbb{F}_p((t)), t)$ Undecidability Red-Team I: Undecidability Triggers, Koenigsmann $\forall_1$ Local-Norm Collapse (`TRAP 38-4`), Artin–Schreier Annihilators $W(x)$, and Additive-Polynomial `OAP` Extrema

**Author:** `@c2-specialist` (Wave 38 Option-B Red-Team I)  
**Target Blueprint:** [`notes/coordinator_wave38_plan.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/coordinator_wave38_plan.md) §3 (`L60–68`) & [`audits/auditor_wave38.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave38.md) §38A (`A38A-4`)  
**Paired Hostile Cross-Audit Partner:** `@moonshot-bee` (Strike `38-D`)  
**Exact Zero-Float Verifier:** [`notes/verify_fullth_ae_definability_arithmetic_redteam_wave38.py`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_fullth_ae_definability_arithmetic_redteam_wave38.py) (`6/6 [PASS 38C-1..38C-6]`, `exit 0`, `0` stderr, `AST6: 0/0/0/0/0/0`, `IMPORTS: 0`, `UNUSED: []`, `DEAD_LOCALS: {}`)  
**Policy:** Zero Lean, zero floats (`divmod()` only), strict 1-to-1 `search_web`-verified citations, ruthless zero-coverup honesty.

---

## 0. Executive Summary & Zero-Coverup Verdict

We attack the undecidability direction for full first-order $\mathrm{Th}(K_0, t)$, where $K_0 := \mathbb{F}_p((t))$ ($p \ge 2$ prime), $v_t : K_0^\times \twoheadrightarrow \mathbb{Z}$, $\mathcal{O}_{K_0} = \mathbb{F}_p[[t]]$, $\mathfrak{m}_{K_0} = t\mathbb{F}_p[[t]]$, and $\wp(z) := z^p - z$. Every claim is proved from first principles and certified symbolically across $p \in \{2, 3, 5\}$:

1. **`Theorem 38C.1(a)` (Sharp Undecidability Triggers vs. Büchi–Semënov Decidability Trap):**
   - **Unary squares** $S_{\mathrm{sq}} = \{n^2 : n \ge 0\} \subset \Gamma_{K_0} = \mathbb{Z}$ immediately interpret $(\mathbb{N}, +, \cdot)$ via a self-contained 2-line consecutive-square-gap formula (**Putnam 1957**; **Tarski, Mostowski & Robinson 1953**).
   - **Büchi–Semënov Trap (`A38A-4`):** Unary powers $\{p^n\}$ and even full Büchi arithmetic $(\mathbb{N}, +, <, V_p)$ ($V_p(n) = p^{v_p(n)}$) remain **DECIDABLE** (**Semënov 1979/1980, 1983/1984**); never claim $\{p^n\}$ alone yields undecidability!
   - **Binary $p$-divisibility $\mid_p$ ($a \mid_p b :\iff \exists s \ge 0,\; b = p^s a$):** We give a completely self-contained **5-equation existential reduction** (4-line power-of-$p$ scaling $M_p(x, q) = x q$ plus a 4-equation binomial mod-$h^2$ identity `(E1)–(E4)`) defining full multiplication $z = x y$ in $(\mathbb{N}, +, <, \mid_p)$ for ALL $p \ge 2$ (cf. **Pheidas 1991**; **Videla 1994**). Because $t^{-a} - t^{-b} \in \wp(K_0) \iff a/b \in p^{\mathbb{Z}}$ for $a, b \in \mathbb{Z}_{\ge 1}$, defining the unary pure-power cross-section $\mathcal{P}_t = \{t^{-a} : a \ge 1\}$ in $(K_0, t)$ would instantly interpret $\mid_p$ and prove undecidability of $\mathrm{Th}(K_0, t)$ (**Pheidas 1987**).

2. **`Theorem 38C.1(b)` (`TRAP 38-4` — Koenigsmann $\forall_1$ Local-Norm & Open-Subgroup Collapse Theorem):**
   - Strictly beyond Wave 23's $\exists$-only topological openness no-go, we evaluate **infinite parametric $\forall_1$ intersections and Boolean combinations of local norm groups** (**Koenigsmann 2016**; **Serre 1979, Chs. XIII–XIV**; **Schmid 1936**).
   - Every bounded-degree norm-group intersection $\bigcap_{i \in I} N_{L_i/K_0}(L_i^\times)$ contains $(K_0^\times)^m$ ($m = B!$), forcing its valuation image into a subgroup $d \mathbb{Z} \subseteq \mathbb{Z}$ (Presburger).
   - For the infinite family of wild degree-$p$ Artin–Schreier extensions $L_y = K_0(\wp^{-1}(y))$, using **Schmid's** explicit norm-residue symbol $[y, x) = \operatorname{Res}_{t=0}(y\,dx/x) \in \mathbb{F}_p$, we compute exact non-open and open norm intersections:
     $$N(K_0) = (K_0^\times)^p, \qquad N(a \mathcal{O}_{K_0}) = (K_0^\times)^p \cdot \bigl(1 + t^{1 - v_t(a)} \mathcal{O}_{K_0}\bigr) \quad (v_t(a) \le 0).$$
   - **`Lemma 38C.1` (Exact Hyperplane-Union Quantifier Elimination):** Every $\forall y \in K_0$ (resp. $\forall y \in t^{-M}\mathcal{O}_{K_0}$) finite Boolean combination of Artin–Schreier norm memberships $f_i(\mathbf{x}) \in N_{L_y/K_0}(L_y^\times)$ ($1 \le i \le r$) **eliminates $\forall y$ identically** into a finite Boolean combination of **pure $\exists_1$** $p$-th power conditions $\prod_{i=1}^r f_i(\mathbf{x})^{a_i} \in (K_0^\times)^p$ (resp. $(K_0^\times)^p (1 + t^{M+1}\mathcal{O}_{K_0})$), with sharp covering threshold $r \le p$ vs. $r = p + 1$! This pinpoints *why* **Koenigsmann (2016)** succeeds in global $\mathbb{Q}$ (infinitely many places + Hilbert reciprocity) yet collapses back to the $\exists_1$ fragment (**Anscombe & Fehm 2016**; **Anscombe, Dittmann & Fehm 2023**) in single-place local $K_0 = \mathbb{F}_p((t))$.

3. **`Theorem 38C.2` (Zero-Coverup Verdict on $\forall\exists$ Artin–Schreier Annihilators $W(x)$ & Additive-Polynomial `OAP` Extrema):**
   - **No fake breakthrough — two sharp Presburger-Collapse Theorems proved instead!**
   - **`Theorem 38C.2(a)` (Complete 5-Case Classification of $W(x) \subseteq W(y)$):** For $W(x) := \{c \in \mathcal{O}_{K_0} : c x \in \wp(K_0)\}$, we prove exact $\operatorname{codim}_{\mathbb{F}_p}(\mathcal{O}_{K_0}/W(x)) = 1 + a - \lfloor a/p \rfloor$ for $v_t(x) = -a \le 0$ (`0` for $v_t(x) > 0$) and classify $W(x) \subseteq W(y)$ completely for ALL $x, y \in K_0$ via leading-pivot triangularity $\operatorname{Piv}(a) = \{a\} \cup \{a - m : 1 \le m \le a,\, p \nmid m\}$: for $v_t(x) < v_t(y) \le 0$ it collapses to the pure mod-$p$ Presburger inequality $-v_t(y) < (-v_t(x) \bmod p)$, and for $v_t(x) = v_t(y) \le 0$ to scalar ball-proximity $\exists \lambda \in \mathbb{F}_p^\times,\; v_t(y - \lambda x) > -(-v_t(x) \bmod p)$. Similarly, existentializing $x - y \in \wp(K_0)$ over $v_t(x) = -a, v_t(y) = -b$ ($a, b \ge 1$) washes $a/b \in p^{\mathbb{Z}}$ completely down to $a = b \vee (a > b \wedge p \mid a) \vee (b > a \wedge p \mid b)$.
   - **`Theorem 38C.2(b)` (Sharp Presburger-Collapse Theorem for $1$-Variable Additive `OAP` Extrema & $2$-Variable Twisted Artin–Schreier Forms):** For ANY `OAP` $\mathbb{F}_p$-subspace $V \subseteq K_0$ (**van den Dries & Kuhlmann 2002**), $\mathcal{E}(V) := \{\max_{v \in V} v_t(b - v) : b \in K_0 \setminus V\} = \mathbb{Z} \setminus v_t(V \setminus \{0\})$. For EVERY $1$-variable additive polynomial $A(X) = \sum_{i=0}^{k} a_i X^{p^i} \in K_0[X]$ (both separable $i_0 = 0$ and inseparable $i_0 \ge 1$, using the sharp Newton cutoff $N_- = \nu_A(M_-)$ and a 3-line Quotient-Valuation Lemma bounding positive-tail escapes by $|F_+| \le D$), $\mathcal{E}(A)$ is a **Presburger periodic-tail set** (congruences mod $p^k$ below $N_-$, empty or mod $p^{i_0}$ minus $\le D$ points above $N_+$). Moreover, for EVERY $2$-variable twisted Artin–Schreier form $\wp(X) + a \wp(Y)$ ($a \in K_0$), an exact Frobenius-basis elimination $(X, Y) \mapsto (X' - c Y, Y)$ separates three complete regimes ($a \in \mathbb{F}_p$, surjective $a \in K_0^p \setminus \mathbb{F}_p$, and $a = c^p + r \notin K_0^p$ with $p \nmid v_t(r)$) and proves **100% Presburger periodic-tail collapse** in all three (and **finite codimension** for EVERY $a \notin \mathbb{F}_2$ at $p = 2$!).
   - **Exact Nonlinear Threshold Located:** Every purely $\mathbb{F}_p$-linear / local-norm / additive-`OAP` $\forall_1$ and $\forall\exists$ predicate collapses to Presburger congruence classes (**Marker 2002, §3.1**) plus $\exists_1$ $p$-th powers. Crossing into undecidability strictly requires **breaking $\mathbb{F}_p$-linearity in the quantified variables** — either by defining a rigid non-linear cross-section $\mathcal{P}_t$ or by pairing multiplicative nonlinearity / Witt-$W_2$ carries with quantifier alternation on finite quotients $R_a = \mathcal{O}_{K_0}/a\mathcal{O}_{K_0}$ (**Trakhtenbrot 1950**; Strike `38-D`).

---

## 1. `Theorem 38C.1(a)` — Exact Undecidability Triggers vs. the Büchi–Semënov Decidability Trap

Throughout, the valuation group $\Gamma_{K_0} = (\mathbb{Z}, +, <, 0, 1)$ is parameter-free interpretable in $(K_0, t)$ as $K_0^\times / \mathcal{O}_{K_0}^\times$ with $1 = v_t(t)$ and valuation ring $\mathcal{O}_{K_0} = \{x \in K_0 : \exists u \in K_0\,(1 + t x^\ell = u^\ell)\}$ for any prime $\ell \neq p$ (by Hensel's Lemma for $v_t(x) \ge 0$, while $v_t(1 + t x^\ell) = 1 + \ell v_t(x) \equiv 1 \not\equiv 0 \pmod \ell$ for $v_t(x) < 0$).

### Theorem 38C.1(a) (Sharp Arithmetical Undecidability Boundary in $\Gamma_{K_0} = \mathbb{Z}$)
Let $p \ge 2$ be prime and let $K_0 = \mathbb{F}_p((t))$.
1. **(Unary Squares Trigger — Putnam 1957; Tarski, Mostowski & Robinson 1953):** If the unary set $S_{\mathrm{sq}} := \{n^2 : n \in \mathbb{Z}_{\ge 0}\} \subseteq \mathbb{Z}$ is definable in $(K_0, t)$ (i.e., $\{v_t(x) : K_0 \models \varphi(x)\} = S_{\mathrm{sq}}$), then $(\mathbb{N}, +, \cdot)$ is interpretable in $(K_0, t)$ and hence $\mathrm{Th}(K_0, t)$ is **undecidable**.
2. **(Büchi–Semënov Decidability Trap — Semënov 1979/1980, 1983/1984):** In contrast, defining the unary power-of-$p$ set $P_p := \{p^n : n \in \mathbb{Z}_{\ge 0}\}$ — or even the unary function $V_p(n) := p^{v_p(n)}$ giving full Büchi arithmetic $(\mathbb{N}, +, <, V_p)$ — does **not** yield undecidability, because $\mathrm{Th}(\mathbb{N}, +, <, V_p)$ and $\mathrm{Th}(\mathbb{N}, +, <, P_p)$ are **decidable**.
3. **(Binary $p$-Divisibility Trigger — Self-Contained 5-Equation Existential Reduction; cf. Pheidas 1991, Videla 1994):** Let $a \mid_p b :\iff \exists s \in \mathbb{Z}_{\ge 0},\; b = p^s a$ on $\mathbb{Z}_{\ge 1}$. Full multiplication $z = x \cdot y$ on $\mathbb{Z}_{\ge 1}$ is **existentially definable** in $(\mathbb{N}, +, <, \mid_p)$ via a 4-line $p$-scaling relation $M_p(x, q) = x q$ and four linear equations `(E1)–(E4)`. Consequently, both $\mathrm{Th}_\exists(\mathbb{N}, +, <, \mid_p)$ and $\mathrm{Th}(\mathbb{N}, +, <, \mid_p)$ are **undecidable**. In particular, if the unary pure-power set $\mathcal{P}_t := \{t^{-a} : a \in \mathbb{Z}_{\ge 1}\}$ is first-order definable in $(K_0, t)$, then $a \mid_p b \iff a \le b \wedge (t^{-a} - t^{-b} \in \wp(K_0))$ defines $\mid_p$ on $\mathbb{Z}_{\ge 1}$ and implies undecidability of $\mathrm{Th}(K_0, t)$ (cf. **Pheidas 1987**).

#### Proof
**(1) Unary squares $\implies$ $(\mathbb{N}, +, \cdot)$.** For all $x, y \in \mathbb{Z}_{\ge 0}$, we claim:
$$y = x^2 \;\Longleftrightarrow\; S_{\mathrm{sq}}(y) \;\wedge\; S_{\mathrm{sq}}(y + 2x + 1) \;\wedge\; \forall z\,\bigl(y < z < y + 2x + 1 \to \neg S_{\mathrm{sq}}(z)\bigr).$$
Indeed, if $y = n^2$ ($n \in \mathbb{Z}_{\ge 0}$), then the smallest element of $S_{\mathrm{sq}}$ strictly exceeding $n^2$ is $(n + 1)^2 = n^2 + 2n + 1$. Hence the stated conjunction holds if and only if $y + 2x + 1 = y + 2n + 1$, i.e. $x = n$ and $y = x^2$ (note this includes $x = 0, y = 0$ since $0, 1 \in S_{\mathrm{sq}}$ have no integer strictly between them, while $n^2 + 1 \notin S_{\mathrm{sq}}$ for every $n \ge 1$). Multiplication on $\mathbb{Z}_{\ge 0}$ is then defined by $z = a \cdot b \iff 2z + a^2 + b^2 = (a + b)^2$, interpreting $(\mathbb{N}, +, \cdot)$, whose first-order theory is undecidable (**Tarski, Mostowski & Robinson 1953**; **Putnam 1957**).

**(2) Büchi–Semënov trap.** Directly by **Semënov (1979/1980, 1983/1984)**, the full first-order theories of $(\mathbb{N}, +, <, \{p^n\})$ and $(\mathbb{N}, +, <, V_p)$ are decidable (in contrast to binary $\mid_p$ below, because finite automata reading $(x, y)$ in parallel cannot execute an unbounded base-$p$ shift $s$).

**(3) Self-contained 5-equation existential definition of multiplication in $(\mathbb{N}, +, <, \mid_p)$.**
*Step 3.1 (Power-of-$p$ scaling $M_p(x, q) = x q$).* Note $1 \mid_p q \iff q = p^s$ for some $s \ge 0$. For $x, q, u \in \mathbb{Z}_{\ge 1}$, we claim:
$$u = x q \;\wedge\; 1 \mid_p q \;\Longleftrightarrow\; 1 \mid_p q \;\wedge\; (p x + 1) \mid_p (p u + q) \;\wedge\; (p x + p + 1) \mid_p (p u + (p + 1) q).$$
The forward implication is immediate with the common exponent $s$ ($q = p^s$). Conversely, suppose $q = p^s$, $p u + q = (p x + 1) p^k$, and $p u + (p + 1) q = (p x + p + 1) p^r$ ($s, k, r \ge 0$). Subtracting yields
$$p^{s+1} = p q = (p x + p + 1) p^r - (p x + 1) p^k.$$
- If $k < r$: dividing by $p^k$ gives $p^{s+1-k} = (p x + p + 1) p^{r-k} - (p x + 1) \equiv -1 \pmod p$. Thus $s + 1 - k = 0$, giving $1 = (p x + p + 1) p^{r-k} - (p x + 1) \ge 2(p x + p + 1) - (p x + 1) = p x + 2p + 1 > 1$, contradiction.
- If $r < k$: dividing by $p^r$ gives $p^{s+1-r} = (p x + p + 1) - (p x + 1) p^{k-r}$. Since $k - r \ge 1$, $x \ge 1$, and $p \ge 2$, we have $(p x + 1) p^{k-r} \ge p^2 x + p$, so $(p x + p + 1) - (p x + 1) p^{k-r} \le 1 - p(p - 1) x \le -1 < 0 < p^{s+1-r}$, contradiction.
- Therefore $r = k$, whence $p^{s+1} = p \cdot p^k \implies k = s$, and $p u + p^s = (p x + 1) p^s \implies u = x p^s = x q$. Extending by $M_p(0, q) = 0$ defines the binary scaling graph $M_p(x, q) = x q$ existentially for all $x \in \mathbb{N}$ and $q \in \{p^s\}$.

*Step 3.2 (Five-equation binomial mod-$h^2$ reduction for $z = x \cdot y$).* For $x, y, z \in \mathbb{Z}_{\ge 1}$, we claim **$z = x \cdot y$** holds if and only if there exist $q, Q, R, W_1, V_1, W_x, V_x \in \mathbb{N}$ satisfying:
- **(E0)** $1 \mid_p q$, $x < q$, $y < q$, $Q = M_p(q, q)$, $z + 1 < Q$, $1 \mid_p R$, $R > 1$;
- **(E1)** $M_p(W_1, Q) + 1 = W_1 + R$;
- **(E2)** $M_p(V_1, Q) + W_1 = V_1 + 1 + M_p(y, R)$;
- **(E3)** $M_p(W_x, Q) + x = W_x + M_p(x, R)$;
- **(E4)** $M_p(V_x, Q) + W_x = V_x + x + M_p(z, R)$.

*Completeness ($\Rightarrow$):* If $z = x y$, pick $s \ge 1$ with $q = p^s > \max(x, y)$. Then $Q = q^2 = p^{2s} \ge 4$ and $z = x y \le (q - 1)^2 = Q - 2q + 1 < Q - 1$, so $z + 1 < Q$. Put $m := y + 1 \ge 2$, $R := Q^m = p^{2 s m}$ (so $1 \mid_p R$ and $R > 1$), $W_1 := \sum_{k=0}^{y} Q^k$, $V_1 := \sum_{k=0}^{y} k Q^k$, $W_x := x W_1$, and $V_x := x V_1$. Direct telescoping confirms `(E1)`–`(E4)`:
$$(Q - 1) W_1 = Q^{y+1} - 1 = R - 1, \qquad (Q - 1) V_1 = y Q^{y+1} - \sum_{k=1}^{y} Q^k = y R - (W_1 - 1),$$
and multiplying both identities by $x$ yields `(E3)` and `(E4)` with $z = x y$.

*Soundness ($\Leftarrow$):* Suppose `(E0)–(E4)` hold. Write $q = p^s \ge 2$, $Q = q^2 = p^{2s} \ge 4$, $h := Q - 1 \ge 3$, and $R = p^e > 1$.
- From `(E1)`, $h W_1 = p^e - 1$. Writing $e = 2 s m + r$ with $0 \le r < 2 s$ gives $p^e - 1 \equiv p^r - 1 \pmod{p^{2s} - 1}$. Since $0 \le p^r - 1 < h$, divisibility forces $r = 0$, hence $R = Q^m$ ($m \ge 1$) and $W_1 = (Q^m - 1)/h$.
- Multiplying `(E2)` by $h$ yields $h^2 V_1 = y h Q^m - (Q^m - 1) + h = (y h - 1) Q^m + (1 + h)$. By the binomial theorem, $Q^m = (1 + h)^m \equiv 1 + m h \pmod{h^2}$, so
  $$0 \equiv h^2 V_1 \equiv (y h - 1)(1 + m h) + 1 + h \equiv (y - m + 1) h \pmod{h^2} \;\Longrightarrow\; m - 1 \equiv y \pmod{h}.$$
- From `(E3)`, $h W_x = x(Q^m - 1) = x h W_1 \implies W_x = x W_1$.
- Multiplying `(E4)` by $h$ and reducing modulo $h^2$ yields
  $$0 \equiv h^2 V_x = (z h - x) Q^m + x(1 + h) \equiv \bigl(z - x(m - 1)\bigr) h \pmod{h^2} \;\Longrightarrow\; z \equiv x(m - 1) \equiv x y \pmod{h}.$$
- Finally, `(E0)` gives $1 \le x, y \le q - 1 \implies 1 \le x y \le (q - 1)^2 < h$, and $1 \le z < h$. Two integers in $[1, h - 1]$ congruent modulo $h$ are equal: $z = x y$.

Thus `(E0)–(E4)` existentially define multiplication in $(\mathbb{N}, +, <, \mid_p)$, proving undecidability of both $\mathrm{Th}_\exists(\mathbb{N}, +, <, \mid_p)$ and $\mathrm{Th}(\mathbb{N}, +, <, \mid_p)$ (**Tarski, Mostowski & Robinson 1953**; cf. **Pheidas 1991**; **Videla 1994**). The final pure-power bridge follows immediately from `Theorem 38C.2(a)` below ($t^{-a} - t^{-b} \in \wp(K_0) \iff a/b \in p^{\mathbb{Z}}$ for $a, b \ge 1$, cf. **Pheidas 1987**). $\blacksquare$

---

## 2. `Theorem 38C.1(b)` (`TRAP 38-4`) — Koenigsmann $\forall_1$ Local-Norm & Open-Subgroup Collapse Theorem

In **Koenigsmann (2016)**, $\mathbb{Z}$ is $\forall_1$-defined in $\mathbb{Q}$ via parametric intersections of finite Boolean combinations of local-global norm groups (quaternion algebras / Hilbert symbols). Wave 23 previously established an $\exists$-only topological openness no-go for smooth definable subsets of $K_0 = \mathbb{F}_p((t))$. We now go **strictly beyond $\exists$-only openness** to analyze **$\forall_1$ intersections and finite Boolean combinations of local norm groups** in $K_0 = \mathbb{F}_p((t))$ — including genuinely **non-open** closed subgroups such as $(K_0^\times)^p$.

### Proposition 38C.1 (Schmid Local Artin–Schreier Norm-Residue Pairing — Schmid 1936; Serre 1979, Ch. XIV, §§5–6)
For each $y \in K_0$, let $L_y := K_0(\alpha)$ ($\alpha^p - \alpha = y$) denote the corresponding Artin–Schreier extension (trivial if $y \in \wp(K_0)$, cyclic of degree $p$ otherwise). For every $x \in K_0^\times$, let $\frac{dx}{x} := \frac{x'(t)}{x(t)}\,dt \in K_0\,dt$ be the formal logarithmic derivative and $\operatorname{Res}_{t=0}(\sum c_n t^n\,dt) := c_{-1} \in \mathbb{F}_p$. Then the **Schmid local symbol**
$$[y, x) \;:=\; \operatorname{Res}_{t=0}\!\left(y\,\frac{dx}{x}\right) \in \mathbb{F}_p$$
is bi-additive/multiplicative, descends to a **nondegenerate** bilinear pairing $(K_0 / \wp(K_0)) \times (K_0^\times / (K_0^\times)^p) \to \mathbb{F}_p$ (lower-triangular on the dual bases $\{1\} \cup \{t^{-k} : k \ge 1,\, p \nmid k\}$ and $\{t\} \cup \{1 - t^m : m \ge 1,\, p \nmid m\}$ with $[1, t) = 1$, $[1, 1 - t^m) = [t^{-k}, t) = 0$, and $[t^{-k}, 1 - t^m) = -m \pmod p$ if $m \mid k$ and $0$ otherwise), and characterizes Artin–Schreier norms identically:
$$x \in N_{L_y/K_0}(L_y^\times) \;\Longleftrightarrow\; [y, x) = 0.$$

*(Certified symbolically in `[PASS 38C-2]` across $p \in \{2, 3, 5\}$, $750$ exact Laurent-series checks.)*

### Lemma 38C.1 (Exact Hyperplane-Union Quantifier Elimination over $\mathbb{F}_p$)
Let $V$ be any $\mathbb{F}_p$-vector space, let $\lambda_1, \dots, \lambda_r \in V^\vee$ be linear functionals, and let $\Psi(b_1, \dots, b_r)$ be any propositional Boolean formula in $r$ atomic truth variables. Define the $\mathbb{F}_p$-linear dependence subspace
$$L(\lambda_1, \dots, \lambda_r) \;:=\; \Bigl\{\mathbf{a} = (a_1, \dots, a_r) \in \mathbb{F}_p^r \;:\; \sum_{i=1}^{r} a_i \lambda_i = 0 \in V^\vee\Bigr\} \;\le\; \mathbb{F}_p^r.$$
Then the universally quantified condition $\forall y \in V,\; \Psi\bigl(\lambda_1(y) = 0,\; \dots,\; \lambda_r(y) = 0\bigr)$ holds **if and only if**
$$\forall \mathbf{u} = (u_1, \dots, u_r) \in L(\lambda_1, \dots, \lambda_r)^\perp,\quad \Psi\bigl(u_1 = 0,\; \dots,\; u_r = 0\bigr).$$
In particular, the truth value of $\forall y \in V,\; \Psi(\lambda_1(y) = 0, \dots, \lambda_r(y) = 0)$ is a **finite Boolean combination** of the atomic linear-dependence statements $\sum_{i=1}^{r} a_i \lambda_i = 0$ ($\mathbf{a} \in \mathbb{F}_p^r$). For pure disjunction $\Psi = \bigvee_{i=1}^{r} (\lambda_i(y) = 0)$:
- If $r \le p$, then $\forall y \in V\,\bigl(\bigvee_{i=1}^r \lambda_i(y) = 0\bigr) \iff \bigvee_{i=1}^r (\lambda_i = 0)$ (no proper hyperplane covering of $V$ of size $\le p$ exists);
- At the sharp threshold $r = p + 1$, proper coverings occur precisely when $\lambda_1, \dots, \lambda_{p+1}$ span a $2$-dimensional subspace of $V^\vee$ hitting all $p + 1$ projective points of $\mathbb{P}^1(\mathbb{F}_p)$.

#### Proof
Consider the evaluation map $\Lambda : V \to \mathbb{F}_p^r$, $\Lambda(y) := (\lambda_1(y), \dots, \lambda_r(y))$. By finite-dimensional duality on $\mathbb{F}_p^r$, a linear functional $\mathbf{a} \in (\mathbb{F}_p^r)^\vee$ vanishes on $\operatorname{Im}(\Lambda)$ if and only if $\sum_{i=1}^r a_i \lambda_i = 0$ on $V$, i.e., $\mathbf{a} \in L(\lambda_1, \dots, \lambda_r)$. Therefore $\operatorname{Im}(\Lambda) = L(\lambda_1, \dots, \lambda_r)^\perp$ identically, proving the first equivalence. Since $\mathbb{F}_p^r$ has only finitely many subspaces $L$, the property $\forall \mathbf{u} \in L^\perp\,\Psi(u_1 = 0, \dots, u_r = 0)$ is a finite Boolean combination of membership predicates $\mathbf{a} \in L(\lambda_1, \dots, \lambda_r)$. For the disjunction bound: let $d := \dim_{\mathbb{F}_p}\operatorname{Im}(\Lambda)$ and $H_i := \operatorname{Im}(\Lambda) \cap \{u_i = 0\}$. If $\lambda_i \neq 0$ for all $i \le r$, each $H_i$ is a hyperplane of size $p^{d-1}$ in $\operatorname{Im}(\Lambda) \cong \mathbb{F}_p^d$. If $d = 1$, all $\lambda_i$ are nonzero scalar multiples of one functional, so $|\bigcup_{i=1}^r H_i| = 1 < p = |\operatorname{Im}(\Lambda)|$. If $d \ge 2$ and $r \le p$, counting $0 \in \bigcap_{i=1}^r H_i$ gives
$$\Bigl|\bigcup_{i=1}^{r} H_i\Bigr| \;\le\; 1 + r\bigl(p^{d-1} - 1\bigr) \;<\; p^d = |\operatorname{Im}(\Lambda)|.$$
Now suppose $r = p + 1$. If $d \ge 3$, choose three $\mathbb{F}_p$-linearly independent functionals among $\lambda_1, \dots, \lambda_{p+1}$ (relabeling them $\lambda_1, \lambda_2, \lambda_3$); then $|H_1| = p^{d-1}$, $|H_i \setminus H_1| \le p^{d-1} - p^{d-2}$ for each $i \in \{2, 4, \dots, p+1\}$, and $|H_3 \setminus (H_1 \cup H_2)| = p^{d-1} - 2 p^{d-2} + p^{d-3}$, yielding
$$\Bigl|\bigcup_{i=1}^{p+1} H_i\Bigr| \;\le\; p^{d-1} + (p - 1)\bigl(p^{d-1} - p^{d-2}\bigr) + \bigl(p^{d-1} - 2 p^{d-2} + p^{d-3}\bigr) \;=\; p^d - p^{d-3}(p - 1) \;<\; p^d.$$
Thus a proper covering at $r = p + 1$ occurs **if and only if** $d = 2$ and the $p + 1$ hyperplanes $H_1, \dots, H_{p+1}$ are the $p + 1$ distinct $1$-dimensional lines of $\mathbb{F}_p^2$, i.e., $[\lambda_1], \dots, [\lambda_{p+1}]$ exhaust $\mathbb{P}^1(\mathbb{F}_p)$. $\blacksquare$

### Theorem 38C.1(b) (`TRAP 38-4` — Sharp $\forall_1$-Local-Norm & Open-Subgroup Collapse Theorem)
Let $K_0 = \mathbb{F}_p((t))$ ($p \ge 2$).
1. **(Open-Subgroup & Bounded-Degree Norm-Intersection Presburger Collapse):** By Local Class Field Theory (**Serre 1979, Ch. XIV, §6, Existence Theorem**), for every finite separable extension $L/K_0$, $N_{L/K_0}(L^\times) = N_{L^{\mathrm{ab}}/K_0}((L^{\mathrm{ab}})^\times)$ is an open finite-index subgroup of $K_0^\times$ (containing $1 + t^N \mathcal{O}_{K_0}$ for some $N \ge 1$). For **any** family $\{L_i / K_0\}_{i \in I}$ (finite or infinite, definable or not!) of finite extensions of bounded degree $[L_i : K_0] \le B$ — including all tame Kummer extensions of degree $\ell \neq p$ (at most $\ell^2$ distinct norm groups via **Serre 1979, Ch. XIV, §3**) and all cyclic Artin–Schreier–Witt $C_{p^n}$ extensions of fixed length $n$ — the intersection $\bigcap_{i \in I} N_{L_i/K_0}(L_i^\times)$ is a subgroup of $K_0^\times$ containing $(K_0^\times)^m$ ($m = B!$ or $m = p^n$). Hence its valuation image $v_t\bigl(\bigcap_{i \in I} N_{L_i/K_0}(L_i^\times)\bigr)$ is a subgroup $d \mathbb{Z} \subseteq \mathbb{Z}$ ($d \mid m$), **Presburger-definable** (**Marker 2002, §3.1**).
2. **(Exact Artin–Schreier Norm Intersections — Strictly Beyond Wave 23 Openness):** For $D \subseteq K_0$, put $N(D) := \bigcap_{y \in D} N_{L_y/K_0}(L_y^\times)$. Then:
   - $N(\mathfrak{m}_{K_0}) = K_0^\times$;
   - For every $a \in K_0^\times$ with $v_t(a) = -M \le 0$ ($M \in \mathbb{Z}_{\ge 0}$):
     $$N(a \mathcal{O}_{K_0}) \;=\; \Bigl\{x \in K_0^\times : v_t\!\left(\frac{dx}{x}\right) \ge M\Bigr\} \;=\; (K_0^\times)^p \cdot \bigl(1 + t^{M+1} \mathcal{O}_{K_0}\bigr);$$
   - For $D = K_0$ (**non-open closed subgroup**, strictly escaping Wave 23's openness barrier!):
     $$N(K_0) \;=\; \Bigl\{x \in K_0^\times : \frac{dx}{x} = 0\Bigr\} \;=\; (K_0^\times)^p, \qquad v_t(N(K_0)) = p \mathbb{Z}.$$
3. **(Full Koenigsmann $\forall_1$ Artin–Schreier Elimination to $\exists_1$ $p$-th Powers):** Let $f_1(\mathbf{x}), \dots, f_r(\mathbf{x}) \in K_0(\mathbf{x})^\times$ be any rational functions and $\Psi(b_1, \dots, b_r)$ any propositional Boolean formula.
   - The $\forall_1$ formula $\forall y \in K_0,\; \Psi\bigl(f_1(\mathbf{x}) \in N_{L_y/K_0}(L_y^\times),\; \dots,\; f_r(\mathbf{x}) \in N_{L_y/K_0}(L_y^\times)\bigr)$ is **identically equivalent** on $K_0$ to a finite Boolean combination of **pure $\exists_1$ $p$-th power conditions**
     $$\prod_{i=1}^{r} f_i(\mathbf{x})^{a_i} \in (K_0^\times)^p \qquad (\mathbf{a} \in \mathbb{F}_p^r).$$
   - Likewise, for any ball $t^{-M}\mathcal{O}_{K_0}$ ($M \ge 0$), $\forall y \in t^{-M}\mathcal{O}_{K_0},\; \Psi(f_1 \in N_{L_y}, \dots, f_r \in N_{L_y})$ is **identically equivalent** to a finite Boolean combination of $\exists_1$ ball-congruence $p$-th power conditions $\prod_{i=1}^{r} f_i(\mathbf{x})^{a_i} \in (K_0^\times)^p \cdot (1 + t^{M+1}\mathcal{O}_{K_0})$.
   - In particular, Koenigsmann's classic $2$-disjunction $\forall y \in K_0\,(x \in N_{L_y} \vee x + 1 \in N_{L_y})$ collapses for ALL $p \ge 2$ to $x \in (K_0^\times)^p \vee x + 1 \in (K_0^\times)^p \iff x \in (K_0^\times)^p \setminus \{-1\}$ (since $x + 1 = u^p \iff x = (u - 1)^p$ in char $p$!).

#### Proof
**(1)** For each $i \in I$, $N_{L_i/K_0}(K_0^\times) = (K_0^\times)^{[L_i:K_0]} \supseteq (K_0^\times)^m$ where $m = B!$ (or $m = p^n$ for cyclic $C_{p^n}$ extensions). Hence $U := \bigcap_{i \in I} N_{L_i/K_0}(L_i^\times)$ is a subgroup containing $(K_0^\times)^m$, so $v_t(U) \le \mathbb{Z}$ contains $m \mathbb{Z}$ and thus equals $d \mathbb{Z}$ for some $d \mid m$.

**(2)** By `Proposition 38C.1`, $x \in N(D) \iff \forall y \in D,\; \operatorname{Res}_{t=0}(y\,dx/x) = 0$.
- For $D = \mathfrak{m}_{K_0}$, $\mathfrak{m}_{K_0} \subset \wp(K_0)$ gives $N(\mathfrak{m}_{K_0}) = K_0^\times$.
- For $D = a \mathcal{O}_{K_0} = t^{-M}\mathcal{O}_{K_0}$ ($M \ge 0$), $\operatorname{Res}_{t=0}(t^{-j} \frac{dx}{x}) = 0$ for all $j \le M$ holds iff $\frac{dx}{x} \in t^M \mathcal{O}_{K_0}\,dt$, i.e., $v_t(x'/x) \ge M$. Writing $x = c t^v u$ ($c \in \mathbb{F}_p^\times, u = \sum_{n \ge 0} u_n t^n \in 1 + t \mathcal{O}_{K_0}$), we have $x'/x = v t^{-1} + u'/u$, so $v_t(x'/x) \ge M \ge 0$ holds iff $p \mid v$ and $v_t(u') \ge M$, i.e., $u_n = 0$ for every $1 \le n \le M$ with $p \nmid n$. Equivalently, $u \equiv \bigl(\sum_{j=0}^{\lfloor M/p \rfloor} u_{p j} t^j\bigr)^p \pmod{t^{M+1}}$, i.e., $x \in (K_0^\times)^p \cdot (1 + t^{M+1}\mathcal{O}_{K_0})$.
- Intersecting over all $M \ge 0$ (i.e. $D = K_0$) gives $x'/x = 0 \iff x \in (K_0^\times)^p$.

**(3)** Apply `Lemma 38C.1` to $V = K_0$ (resp. $V = t^{-M}\mathcal{O}_{K_0}$) and $\lambda_i(y) := [y, f_i(\mathbf{x})) = \operatorname{Res}_{t=0}(y\,df_i/f_i)$. By bilinearity of $[\cdot, \cdot)$, for any $\mathbf{a} \in \mathbb{F}_p^r$,
$$\sum_{i=1}^{r} a_i \lambda_i(y) \;=\; \Bigl[y,\; \prod_{i=1}^{r} f_i(\mathbf{x})^{a_i}\Bigr).$$
By Part (2), $\sum_{i=1}^r a_i \lambda_i = 0$ on $K_0$ (resp. on $t^{-M}\mathcal{O}_{K_0}$) holds **if and only if** $\prod_{i=1}^r f_i(\mathbf{x})^{a_i} \in (K_0^\times)^p$ (resp. $(K_0^\times)^p (1 + t^{M+1}\mathcal{O}_{K_0})$), which is $\exists_1$-definable via $\exists u \in K_0^\times\,(\prod f_i^{a_i} = u^p)$ (resp. $\exists u \in K_0^\times\,(v_t(u^{-p} \prod f_i^{a_i} - 1) \ge M + 1)$). Finally, for $r = 2 \le p$, `Lemma 38C.1` collapses $\forall y \in K_0\,(x \in N_{L_y} \vee x + 1 \in N_{L_y})$ to $x \in (K_0^\times)^p \vee x + 1 \in (K_0^\times)^p$, and in char $p$, $(u - 1)^p = u^p - 1$. $\blacksquare$

> **Structural Contrast with Koenigsmann (2016):** In $\mathbb{Q}$, **Koenigsmann (2016)** exploits local-global Hilbert reciprocity across **infinitely many distinct places** to force simultaneous $q$-adic integrality from a $\forall_1$ norm intersection. In the **single-place** local field $K_0 = \mathbb{F}_p((t))$, there is no second place to play off against $v_t$: Schmid duality turns the entire $\forall y$ quantifier into an $\mathbb{F}_p$-linear dependence test on $\{df_i/f_i\}$, sending Koenigsmann-style $\forall_1$ norm formulas right back into the $\exists_1$ fragment (**Anscombe & Fehm 2016**; **Anscombe, Dittmann & Fehm 2023**)!

---

## 3. `Theorem 38C.2` — Beyond Open Subgroups: $\forall\exists$ Artin–Schreier Annihilators $W(x)$ and Additive-Polynomial `OAP` Valuation Extrema

Having closed Koenigsmann's $\forall_1$ local-norm mechanism (`TRAP 38-4`), we now test the two genuinely characteristic-$p$ $\forall\exists$ mechanisms targeting non-open structure in $K_0 = \mathbb{F}_p((t))$: *(a)* Artin–Schreier annihilator spaces $W(x) := \{c \in \mathcal{O}_{K_0} : c x \in \wp(K_0)\}$, and *(b)* additive-polynomial `OAP` valuation maxima $\mu_A(b) := \max_{x \in K_0} v_t(b - A(x))$ (**van den Dries & Kuhlmann 2002**; **Kuhlmann 2001**).

### 3.1 `Theorem 38C.2(a)` — Exact $\wp(K_0)$ Orbit Criterion, Codimension of $W(x)$, and Complete 5-Case Classification of $W(x) \subseteq W(y)$

Define the $\mathbb{F}_p$-linear orbit functionals on $K_0 = \mathbb{F}_p((t))$ (every $u = \sum_{n \ge -N} u_n t^n$ has finite negative support):
$$\Lambda_0(u) := u_0, \qquad \Lambda_m(u) := \sum_{k=0}^{\infty} u_{-m p^k} \in \mathbb{F}_p \qquad (m \in S_p := \{m \in \mathbb{Z}_{\ge 1} : p \nmid m\}).$$

#### Theorem 38C.2(a) (Complete Structure of $W(x)$ and Presburger Collapse of $W(x) \subseteq W(y)$)
Let $p \ge 2$ be prime and $K_0 = \mathbb{F}_p((t))$.
1. **(Exact $\wp(K_0)$ Orbit Criterion & Pure-Power $p$-Ratio — Guardrail `A38A-4`):**
   $$u \in \wp(K_0) \;\Longleftrightarrow\; \Lambda_0(u) = 0 \;\wedge\; \forall m \in S_p,\; \Lambda_m(u) = 0.$$
   In particular, for **all $a, b \in \mathbb{Z}_{\ge 1}$** (exact positive domain; fails for $a, b \le -1$ where both lie in $\mathfrak{m}_{K_0} \subset \wp(K_0)$):
   $$t^{-a} - t^{-b} \in \wp(K_0) \;\Longleftrightarrow\; \frac{a}{b} \in p^{\mathbb{Z}}.$$
2. **(Exact Codimension of $W(x)$ — Guardrail `A38A-4`):** Let $W(x) := \{c \in \mathcal{O}_{K_0} : c x \in \wp(K_0)\}$. Then $W(x) = \mathcal{O}_{K_0}$ ($\operatorname{codim}_{\mathbb{F}_p} = 0$) when $v_t(x) > 0$, while for every $x \in K_0$ with $v_t(x) = -a \le 0$ ($a \in \mathbb{Z}_{\ge 0}$), $t^{a+1}\mathcal{O}_{K_0} \subseteq W(x)$ and
   $$\operatorname{codim}_{\mathbb{F}_p}\!\bigl(\mathcal{O}_{K_0} / W(x)\bigr) \;=\; 1 + a - \Bigl\lfloor \frac{a}{p} \Bigr\rfloor.$$
3. **(Complete 5-Case Classification of the $\forall\exists$ Inclusion $W(x) \subseteq W(y)$):** Let $r_x := (-v_t(x)) \bmod p \in \{0, 1, \dots, p - 1\}$ when $v_t(x) \le 0$. For ALL $x, y \in K_0$, the $\forall\exists$ relation $W(x) \subseteq W(y)$ (i.e. $\forall c \in \mathcal{O}_{K_0}\,(c x \in \wp(K_0) \to c y \in \wp(K_0))$) satisfies the exact equivalence:
   $$W(x) \subseteq W(y) \;\Longleftrightarrow\; \begin{cases} \text{true} & \text{if } v_t(y) > 0 \text{ (incl. } y = 0\text{)}, \\ \text{false} & \text{if } v_t(x) > 0 \ge v_t(y), \\ -v_t(y) < r_x & \text{if } v_t(x) < v_t(y) \le 0, \\ \exists \lambda \in \mathbb{F}_p^\times,\; v_t(y - \lambda x) > -r_x & \text{if } v_t(x) = v_t(y) \le 0, \\ \text{false} & \text{if } v_t(y) < v_t(x) \le 0. \end{cases}$$
   In particular, the induced valuation relation $\{(v_t(x), v_t(y)) : W(x) \subseteq W(y)\}$ is **100% Presburger-definable** (purely periodic mod $p$), and **$W(x) \subseteq W(y)$ NEVER detects $a / b \in p^{\mathbb{Z}}$**.
4. **(Existential Washing of $x - y \in \wp(K_0)$):** For all $a, b \in \mathbb{Z}_{\ge 1}$,
   $$\exists x, y \in K_0\,\bigl(v_t(x) = -a \;\wedge\; v_t(y) = -b \;\wedge\; x - y \in \wp(K_0)\bigr) \;\Longleftrightarrow\; (a = b) \;\vee\; (a > b \wedge p \mid a) \;\vee\; (b > a \wedge p \mid b),$$
   which is likewise **100% Presburger-definable**.

#### Proof
**(1)** Every $u_+ \in \mathfrak{m}_{K_0}$ lies in $\wp(K_0)$ via $z_+ := -\sum_{k=0}^\infty u_+^{p^k} \in \mathfrak{m}_{K_0}$. For $z = \sum_{n \ge -N} z_n t^n$, $(z^p - z)_0 = z_0^p - z_0 = 0$ (since $-p m = 0 \iff m = 0$), and on each $p$-orbit $\{m p^k : k \ge 0\}$ ($m \in S_p$), $(z^p - z)_{-m} = -z_{-m}$ while $(z^p - z)_{-m p^k} = z_{-m p^{k-1}} - z_{-m p^k}$ ($k \ge 1$, using $z_j^p = z_j$ in $\mathbb{F}_p$), telescoping to $\Lambda_m(z^p - z) = 0$. Conversely, if $\Lambda_0(u) = \Lambda_m(u) = 0$ for all $m \in S_p$, setting $z_{-m p^k} := -\sum_{j=0}^{k} u_{-m p^j}$ has finite negative support and satisfies $z^p - z = u - u_+$, hence $u \in \wp(K_0)$. For $a, b \ge 1$, writing $a = m_1 p^{k_1}, b = m_2 p^{k_2}$ ($m_1, m_2 \in S_p$), $\Lambda_m(t^{-a} - t^{-b})$ vanishes for all $m$ iff $m_1 = m_2$, i.e., $a / b \in p^{\mathbb{Z}}$.

**(2)** If $v_t(x) > 0$, then $c x \in \mathfrak{m}_{K_0} \subset \wp(K_0)$ for all $c \in \mathcal{O}_{K_0}$. If $v_t(x) = -a \le 0$, clearly $t^{a+1}\mathcal{O}_{K_0} \subseteq W(x)$, and multiplication by $x$ induces an $\mathbb{F}_p$-linear isomorphism $\mu_x : \mathcal{O}_{K_0}/t^{a+1}\mathcal{O}_{K_0} \xrightarrow{\sim} t^{-a}\mathcal{O}_{K_0}/t\mathcal{O}_{K_0}$. On the target space, $\Lambda_0$ and $\{\Lambda_m : 1 \le m \le a,\, m \in S_p\}$ have pairwise disjoint nonempty coordinate supports $\{0\}$ and $\{-m p^k \ge -a : k \ge 0\}$, while $\Lambda_m \equiv 0$ for $m > a$. Hence they form a basis of the annihilator, of cardinality $1 + |\{1 \le m \le a : p \nmid m\}| = 1 + a - \lfloor a/p \rfloor$.

**(3)** Cases $v_t(y) > 0$ and $v_t(x) > 0 \ge v_t(y)$ are immediate from $W(z) = \mathcal{O}_{K_0} \iff v_t(z) > 0$. Now suppose $v_t(x) = -a \le 0$ and $v_t(y) = -b \le 0$. On $V_N := \mathcal{O}_{K_0} / t^{N+1}\mathcal{O}_{K_0}$ ($N := \max(a, b)$), $W(x) \subseteq W(y) \iff W(y)^\perp \subseteq W(x)^\perp$, where $W(x)^\perp$ is spanned by $\lambda_{x, 0}(c) := \Lambda_0(c x) = \sum_{j=0}^{a} c_j x_{-j}$ and $\lambda_{x, m}(c) := \Lambda_m(c x) = \sum_{j=0}^{a - m} c_j \sum_{m p^k \le a - j} x_{-m p^k - j}$ ($1 \le m \le a,\, p \nmid m$).
- **Key Leading-Pivot Observation:** Ordering coordinates by $c_0, c_1, \dots, c_N$, the highest index $j$ with nonzero coefficient in $\lambda_{x, 0}$ is $j = a$ (coefficient $x_{-a} \neq 0$), and in $\lambda_{x, m}$ is $j = a - m$ (arising solely from $k = 0$, coefficient $x_{-a} \neq 0$). Since all these highest indices are pairwise distinct, the set of leading (rightmost) pivots of nonzero elements of $W(x)^\perp$ is **exact and independent of the lower coefficients of $x$**:
  $$\operatorname{Piv}(x) \;=\; \operatorname{Piv}(a) \;:=\; \{a\} \;\cup\; \bigl\{a - m \;:\; 1 \le m \le a,\; p \nmid m\bigr\} \;=\; \{0, \dots, a\} \setminus \{a - k p : k \ge 1,\; a - k p \ge 0\}.$$
- **Subcase $b > a$:** $b \in \operatorname{Piv}(y) \setminus \operatorname{Piv}(x)$ (since $\max \operatorname{Piv}(x) = a < b$), so $W(y)^\perp \not\subseteq W(x)^\perp$ (`false`).
- **Subcase $b < a$:** Necessary condition: $\operatorname{Piv}(b) \subseteq \operatorname{Piv}(a)$. Thus $b \in \operatorname{Piv}(a) \implies b \not\equiv a \pmod p$ (since $b < a$), AND every $j \in [0, b - 1]$ with $j \equiv a \pmod p$ would lie outside $\operatorname{Piv}(a)$ yet satisfy $b - j \equiv b - a \not\equiv 0 \pmod p$, placing $j \in \operatorname{Piv}(b) \setminus \operatorname{Piv}(a)$! The smallest nonnegative integer congruent to $a \pmod p$ is $r_x = a \bmod p$. Hence no $j \in [0, b]$ can equal $r_x$, forcing **$b < r_x$**.
  Conversely, suppose $0 \le b < r_x$ (write $a = q p + r_x$, $0 \le j < r_x \le p - 1$). For every $j \in \{0, \dots, r_x - 1\}$, set $m_j := a - j = q p + (r_x - j)$. Then $p \nmid m_j$ AND $p m_j \ge q p^2 + p > q p + (p - 1) \ge a$, so ONLY $k = 0$ contributes to $\lambda_{x, m_j}$:
  $$\lambda_{x, m_j}(c) \;=\; \sum_{i=0}^{j} c_i x_{-m_j - i} \;=\; x_{-a} c_j + (\text{terms in } c_0, \dots, c_{j-1}).$$
  By triangularity on $j = 0, 1, \dots, r_x - 1$, $W(x)^\perp$ contains EVERY coordinate functional $e_0^*, \dots, e_{r_x - 1}^*$, proving **$W(x) \subseteq t^{r_x} \mathcal{O}_{K_0}$**! Since $b + 1 \le r_x$, we immediately obtain $W(x) \subseteq t^{r_x}\mathcal{O}_{K_0} \subseteq t^{b+1}\mathcal{O}_{K_0} \subseteq W(y)$.
- **Subcase $b = a$:** Since $\operatorname{codim} W(x) = \operatorname{codim} W(y)$, $W(x) \subseteq W(y) \iff W(x) = W(y)$. Put $\lambda := y_{-a} x_{-a}^{-1} \in \mathbb{F}_p^\times$ and $u := y - \lambda x$, so $v_t(u) > -a = v_t(x)$. By $\mathbb{F}_p$-linearity of $\wp(K_0)$, $W(x) = W(y) \iff W(x) \subseteq W(u)$. Applying the already-proved Cases ($v_t(u) > 0$ and $-a < v_t(u) \le 0$) to $W(x) \subseteq W(u)$ yields the exact equivalence $v_t(u) > -r_x$!

**(4)** If $a = b$, take $x = y = t^{-a}$. If $a > b$ and $p \mid a$ ($a = p k$), put $x := t^{-a} - t^{-k} + t^{-b}$ and $y := t^{-b}$ (since $a > \max(k, b)$, $v_t(x) = -a$, $v_t(y) = -b$, and $x - y = t^{-p k} - t^{-k} \in \wp(K_0)$); symmetrically if $b > a$ and $p \mid b$. Conversely, if $a > b$ and $p \nmid a$, then for ANY $x, y$ with $v_t(x) = -a, v_t(y) = -b$, every index in the $p$-orbit of $a$ is $\ge a > b$, so $\Lambda_a(x - y) = x_{-a} \neq 0$ and $x - y \notin \wp(K_0)$. $\blacksquare$

---

### 3.2 `Theorem 38C.2(b)` — Sharp Presburger-Collapse Theorem for Additive-Polynomial `OAP` Valuation Extrema ($1$-Variable All Degrees & $2$-Variable Twisted Artin–Schreier)

By **van den Dries & Kuhlmann (2002)**, the image $V = A(K_0)$ of every additive polynomial $A(X) \in K_0[X]$ has the Optimal Approximation Property (`OAP`): for every $b \in K_0 \setminus V$, $\mu_V(b) := \max_{v \in V} v_t(b - v) \in \mathbb{Z}$ exists. We characterize the exact **valuation-extrema spectrum** $\mathcal{E}(V) := \{\mu_V(b) : b \in K_0 \setminus V\} \subseteq \mathbb{Z}$.

#### Lemma 38C.2 (Exact `OAP` Spectrum Duality & Ultrametric Quotient-Valuation Bound)
1. For **any** $\mathbb{F}_p$-linear subspace $V \subseteq K_0$ with the `OAP`:
   $$\mathcal{E}(V) \;=\; \mathbb{Z} \;\setminus\; v_t(V \setminus \{0\}).$$
2. For **any** two $\mathbb{F}_p$-subspaces $W_1, W_2 \subseteq K_0$ with $\dim_{\mathbb{F}_p}(W_2) \le D < \infty$, the set $v_t((W_1 + W_2) \setminus \{0\}) \setminus v_t(W_1 \setminus \{0\})$ has cardinality **at most $D$**.

#### Proof
**(1)** If $n = \mu_V(b) = v_t(b - v_0)$ lay in $v_t(V \setminus \{0\})$, choosing $v_1 \in V$ with $v_t(v_1) = n$ and $\lambda \in \mathbb{F}_p^\times$ matching leading coefficients gives $v_t(b - (v_0 + \lambda v_1)) > n$, contradicting maximality. Conversely, if $n \notin v_t(V \setminus \{0\})$, then for every $v \in V$, $v_t(v) \neq n = v_t(t^n)$, so $v_t(t^n - v) = \min(n, v_t(v)) \le n$ with equality at $v = 0$; hence $\mu_V(t^n) = n \in \mathcal{E}(V)$.

**(2)** Suppose $v_1 < v_2 < \dots < v_r$ are distinct integers in $v_t((W_1 + W_2) \setminus \{0\}) \setminus v_t(W_1 \setminus \{0\})$, realized by $z_j \in W_1 + W_2$ with $v_t(z_j) = v_j$. If $\sum_{j=1}^r c_j z_j \in W_1$ with not all $c_j \in \mathbb{F}_p$ zero, let $j_0 := \min\{j : c_j \neq 0\}$; by the ultrametric strict triangle inequality, $v_t(\sum c_j z_j) = v_{j_0} \notin v_t(W_1 \setminus \{0\})$, contradiction! Thus $z_1 + W_1, \dots, z_r + W_1$ are $\mathbb{F}_p$-linearly independent in $(W_1 + W_2)/W_1$, forcing $r \le \dim_{\mathbb{F}_p}((W_1 + W_2)/W_1) \le \dim_{\mathbb{F}_p}(W_2) \le D$. $\blacksquare$

#### Theorem 38C.2(b) (Presburger-Collapse Theorem for $1$-Variable Additive & $2$-Variable Twisted Artin–Schreier `OAP` Extrema)
Let $p \ge 2$ be prime and $K_0 = \mathbb{F}_p((t))$.
1. **($1$-Variable Additive Polynomials — All Degrees $p^k$, Separable $i_0 = 0$ and Inseparable $i_0 \ge 1$):** Let $A(X) = \sum_{i=0}^{k} a_i X^{p^i} \in K_0[X]$ ($a_k \neq 0$, $i_0 := \min\{i : a_i \neq 0\}$). If $i_0 = k$, then $\mathcal{E}(A) = \mathbb{Z} \setminus (v_t(a_k) + p^k \mathbb{Z})$. If $i_0 < k$, define the exact Newton-polygon cutoffs
   $$M_- := \min_{\substack{i < k \\ a_i \neq 0}} \Bigl\lceil \frac{v_t(a_i) - v_t(a_k)}{p^k - p^i} \Bigr\rceil, \qquad M_+ := \max_{\substack{i > i_0 \\ a_i \neq 0}} \Bigl\lfloor \frac{v_t(a_{i_0}) - v_t(a_i)}{p^i - p^{i_0}} \Bigr\rfloor,$$
   $$N_- := \min_{\substack{0 \le i \le k \\ a_i \neq 0}} \bigl(v_t(a_i) + p^i M_-\bigr), \qquad N_+ := v_t(a_{i_0}) + p^{i_0}(M_+ + 1) - 1, \qquad D := \max(0,\, M_+ - M_- + 1).$$
   Then the `OAP` valuation-extrema spectrum $\mathcal{E}(A) = \mathbb{Z} \setminus v_t(A(K_0) \setminus \{0\})$ decomposes into a **Presburger periodic-tail set**:
   $$\mathcal{E}(A) \;=\; \underbrace{\bigl\{n < N_- : n \not\equiv v_t(a_k) \pmod{p^k}\bigr\}}_{\text{exact periodic negative tail}} \;\sqcup\; \underbrace{F_{\mathrm{mid}}}_{\subseteq [N_-, N_+]} \;\sqcup\; \underbrace{\Bigl(\bigl\{n > N_+ : n \not\equiv v_t(a_{i_0}) \pmod{p^{i_0}}\bigr\} \setminus F_+\Bigr)}_{\text{exact periodic positive tail minus finite } F_+,\; |F_+| \le D},$$
   where in the **separable case $i_0 = 0$**, the positive tail $\{n > N_+\} \cap \mathcal{E}(A)$ is **identically empty** ($t^{N_+ + 1}\mathcal{O}_{K_0} \subseteq A(K_0)$), while in the **inseparable case $i_0 \ge 1$**, $F_+$ can be genuinely nonempty (e.g., $A(X) = (1 + t^p + t^{p+1}) X^{p^2} - X^p$ has $N_+ = p - 1$ yet $v_t(A(1 + t)) = p + 1 \in F_+$!) but always satisfies $|F_+| \le D$. Moreover, the Newton cutoffs $M_\pm, N_\pm$ are piecewise-linear rational functions of $(v_t(a_i))$ with fixed denominators $(p^i - p^j)$, and $|\mathcal{E}(A) \cap [N_-, N_+]|$ is bounded linearly in $(N_+ - N_-)$ up to the kernel defect $\dim_{\mathbb{F}_p} \ker(A) \le k$.
   - *Explicit Closed-Form Instances for $A_a(X) = X^p - a X$ ($v_t(a) = (p - 1) r + s,\; 0 \le s \le p - 2$):*
     - If $s = 0$ and $\operatorname{lc}(a) = 1$: $\mathcal{E}(A_a) = \{p r\} \cup \{p r - m : m \ge 1,\; p \nmid m\}$;
     - If $s = 0$ and $\operatorname{lc}(a) \neq 1$ ($p \ge 3$): $\mathcal{E}(A_a) = \{p r - m : m \ge 1,\; p \nmid m\}$ (zero break-point obstruction);
     - If $1 \le s \le p - 2$ ($p \ge 3$): $\mathcal{E}(A_a) = \{n \le p r + s : p \nmid n\}$.
2. **($2$-Variable Twisted Artin–Schreier Images $V_a := \wp(K_0) + a\,\wp(K_0)$ — Complete 3-Regime Collapse):** For **every** $a \in K_0$, $V_a$ satisfies `OAP` and falls into one of three exhaustive regimes, all with **Presburger periodic-tail `OAP` spectra**:
   - **Regime I ($a \in \mathbb{F}_p$):** $V_a = \wp(K_0)$, $\mathcal{E}(V_a) = \{0\} \cup \{-m : m \ge 1,\; p \nmid m\}$.
   - **Regime II ($a \in K_0^p \setminus \mathbb{F}_p$):** Writing $a = c^p$ ($c \in K_0 \setminus \mathbb{F}_p$, so $c - c^p \neq 0$), for every $u \in K_0$ the explicit solution $Y := u/(c - c^p)$, $X := -c Y$ satisfies $\wp(X) + a\,\wp(Y) = u$. Hence **$V_a = K_0$ (surjective, $\mathcal{E}(V_a) = \emptyset$)**!
   - **Regime III ($a \notin K_0^p$):** Expand $a$ in the $p$-basis $K_0 = K_0^p \oplus \bigoplus_{j=1}^{p-1} t^j K_0^p$ as $a = c^p + r$ where $r = \sum_{j=1}^{p-1} r_j^p t^j \neq 0$, so $v_t(r) = \min_{1 \le j \le p-1} v_t(r_j^p t^j)$ automatically satisfies **$p \nmid v_t(r)$**! Under the invertible $\mathbb{F}_p$-linear change of variables $(X, Y) \mapsto (X' - c Y,\, Y)$,
     $$\wp(X' - c Y) + (c^p + r)\,\wp(Y) \;=\; \wp(X') + B(Y), \qquad B(Y) := r Y^p + (c - c^p - r) Y.$$
     Hence $V_a = \wp(K_0) + B(K_0)$. Define the exact negative-tail cutoff
     $$N_-(a) \;:=\; \begin{cases} 0 & \text{if } c - c^p - r = 0 \text{ (i.e., } a = c = \lambda + \sum_{k=0}^\infty r^{p^k},\; r \in \mathfrak{m}_{K_0},\; B(Y) = r Y^p\text{)}, \\ \min\bigl(0,\; \nu_B(M_-(B))\bigr) & \text{if } c - c^p - r \neq 0. \end{cases}$$
     Because $\wp(X')$ has negative-tail leading valuations $\equiv 0 \pmod p$ while $B(Y)$ has negative-tail leading valuations $\equiv v_t(r) \not\equiv 0 \pmod p$ (disjoint mod $p$, zero leading-term cancellation!), and $\mathfrak{m}_{K_0} \subseteq \wp(K_0) \subseteq V_a$,
     $$\mathcal{E}(V_a) \cap (-\infty,\, N_-(a) - 1] \;=\; \bigl\{n < N_-(a) : n \not\equiv 0 \pmod p \;\wedge\; n \not\equiv v_t(r) \pmod p\bigr\}, \qquad \mathcal{E}(V_a) \cap \mathbb{Z}_{\ge 1} \;=\; \emptyset.$$
     In particular, when **$p = 2$**, $\{n : n \not\equiv 0, 1 \pmod 2\} = \emptyset$, so **for EVERY $a \in K_0 \setminus \mathbb{F}_2$, $\wp(K_0) + a\,\wp(K_0)$ has FINITE CODIMENSION in $K_0$** (explicitly: $\mathcal{E}(V_t) = \{0\}$ with codimension-$1$ annihilating functional $\Phi(u) = \sum_{n \ge 0} u_{-n}$, and $\mathcal{E}(V_{t^2 + t^3}) = \{-1\}$!).

#### Proof
**(1)** Decompose $K_0 = U_< \oplus U_{\mathrm{mid}} \oplus U_>$, where $U_< := \bigoplus_{m < M_-} \mathbb{F}_p t^m$, $U_{\mathrm{mid}} := \bigoplus_{m = M_-}^{M_+} \mathbb{F}_p t^m$ ($\dim_{\mathbb{F}_p} U_{\mathrm{mid}} = D$), and $U_> := t^{M_+ + 1}\mathcal{O}_{K_0}$.
- *Negative tail ($U_<$):* By definition of $M_-$, for every $m < M_-$ and every $i < k$ with $a_i \neq 0$, $(p^k - p^i) m < v_t(a_i) - v_t(a_k)$, so $v_t(a_k) + p^k m < v_t(a_i) + p^i m$. Thus every nonzero $x_< \in U_<$ satisfies $v_t(A(x_<)) = v_t(a_k) + p^k v_t(x_<) \equiv v_t(a_k) \pmod{p^k}$. Moreover, at $m = M_- - 1$, $v_t(a_k) + p^k(M_- - 1) < v_t(a_i) + p^i(M_- - 1) < v_t(a_i) + p^i M_-$ for all $i < k$, and clearly $< v_t(a_k) + p^k M_-$, hence $v_t(A(x_<)) < \min_i (v_t(a_i) + p^i M_-) = N_-$. Conversely, every $x_{\ge} \in U_{\mathrm{mid}} \oplus U_>$ satisfies $v_t(x_{\ge}) \ge M_-$, so $v_t(A(x_{\ge})) \ge \min_i (v_t(a_i) + p^i M_-) = N_-$. By the ultrametric strict triangle inequality, no cancellation can occur between $A(U_<)$ and $A(U_{\mathrm{mid}} \oplus U_>)$, so $v_t(A(K_0) \setminus \{0\}) \cap (-\infty, N_- - 1] = \{n < N_- : n \equiv v_t(a_k) \pmod{p^k}\}$ identically!
- *Positive tail ($U_>$):* By definition of $M_+$, for every $m > M_+$ and every $i > i_0$ with $a_i \neq 0$, $v_t(a_{i_0}) + p^{i_0} m < v_t(a_i) + p^i m$. Thus $W_1 := A(U_>)$ consists of elements of valuation $> N_+ = v_t(a_{i_0}) + p^{i_0}(M_+ + 1) - 1$ with leading term $a_{i_0} x^{p^{i_0}}$, so $v_t(W_1 \setminus \{0\}) = \{n > N_+ : n \equiv v_t(a_{i_0}) \pmod{p^{i_0}}\}$ (when $i_0 = 0$, Banach contraction gives $W_1 = t^{N_+ + 1}\mathcal{O}_{K_0}$ directly!).
- *Critical window ($U_{\mathrm{mid}}$) & positive-tail escape bound:* Put $W_2 := A(U_{\mathrm{mid}})$ ($\dim_{\mathbb{F}_p} W_2 \le D$). Applying `Lemma 38C.2(2)` to $W_1 + W_2 = A(U_{\mathrm{mid}} \oplus U_>)$ shows that $v_t((W_1 + W_2) \setminus \{0\}) \setminus v_t(W_1 \setminus \{0\})$ contains at most $D$ integers; intersecting with $(N_+, \infty)$ yields $|F_+| \le D$. Applying `Lemma 38C.2(1)` finishes Part (1).
- *Explicit $A_a(X) = X^p - a X$:* When $s = 0$, substituting $X = t^r w Z$ (where $a = c t^{(p-1)r} w^{p-1}$ via Hensel's Lemma since $p \nmid (p - 1)$) gives $A_a(t^r w Z) = t^{p r} w^p(Z^p - c Z)$: for $c = 1$ this reduces to $t^{p r} w^p \wp(K_0)$, while for $c \in \mathbb{F}_p^\times \setminus \{1\}$, $Z^p - c Z$ is bijective on $\mathcal{O}_{K_0}$ and has twisted negative-orbit functionals $\Lambda_m^{(c)}(u) = \sum_{k=0}^\infty c^k u_{-m p^k}$ ($m \in S_p$), eliminating $p r$ from $\mathcal{E}(A_a)$. When $1 \le s \le p - 2$, $p m \neq v_t(a) + m$ has no integer solution, so $M_- = r + 1$, $M_+ = r$, $D = 0$, $N_- = v_t(a) + r + 1 = p r + s + 1$, and $N_+ = p r + s$, giving $\mathcal{E}(A_a) = \{n \le p r + s : p \nmid n\}$.

**(2)** Regime I ($a \in \mathbb{F}_p$) is immediate since $\wp(K_0)$ is an $\mathbb{F}_p$-subspace. In Regime II ($a = c^p$, $c \in K_0 \setminus \mathbb{F}_p$), $(-c Y)^p = -c^p Y^p$ in **every** characteristic $p \ge 2$ (for $p = 2$, $-1 = 1$; for odd $p$, $(-1)^p = -1$), so
$$\wp(-c Y) + c^p \wp(Y) = (-c^p Y^p + c Y) + (c^p Y^p - c^p Y) = (c - c^p) Y = u.$$
In Regime III ($a = c^p + r$, $p \nmid v_t(r)$), the exact same cancellation gives $\wp(X' - c Y) + (c^p + r)\wp(Y) = \wp(X') + B(Y)$ with $B(Y) = r Y^p + (c - c^p - r) Y$. If $c - c^p - r = 0$ (which occurs iff $r \in \mathfrak{m}_{K_0}$ and $a = c = \lambda + \sum_{k=0}^\infty r^{p^k}$ for some $\lambda \in \mathbb{F}_p$, since any $r$ with $v_t(r) = -m < 0$, $p \nmid m$, has $\Lambda_m(r) = r_{-m} \neq 0 \implies r \notin \wp(K_0)$), then $B(Y) = r Y^p$ is a pure monomial hitting every valuation $\equiv v_t(r) \pmod p$ across all of $\mathbb{Z}$, so below $N_-(a) = 0$ the leading valuations of $\wp(X')$ ($\equiv 0 \pmod p$) and $B(Y)$ ($\equiv v_t(r) \pmod p$) are disjoint mod $p$ with zero leading-term cancellation. If $c - c^p - r \neq 0$, then for $v_t(X') < 0$ we have $v_t(\wp(X')) = p v_t(X') \equiv 0 \pmod p$, while for $v_t(Y) < M_-(B)$ we have $v_t(B(Y)) = v_t(r) + p v_t(Y) \equiv v_t(r) \not\equiv 0 \pmod p$ (and $< \nu_B(M_-(B))$), so again no leading-term cancellation occurs below $N_-(a) = \min(0, \nu_B(M_-(B)))$. In both subcases, $\mathfrak{m}_{K_0} = \wp(\mathfrak{m}_{K_0}) \subseteq \wp(K_0) \subseteq V_a$ hits every valuation $n \ge 1$. Moreover, because $V_a$ contains the open ideal $\mathfrak{m}_{K_0} = t\mathcal{O}_{K_0}$, for every $b \in K_0 \setminus V_a$ the value set $\{v_t(b - v) : v \in V_a\} \subseteq (-\infty, 0] \cap \mathbb{Z}$ is bounded above in discrete $\mathbb{Z}$ and hence automatically attains a maximum (`OAP`). Applying `Lemma 38C.2(1)` yields the claimed spectrum. For $p = 2, a = t$, $\Phi(u) := \sum_{n \ge 0} u_{-n} \in \mathbb{F}_2$ vanishes identically on both $\wp(K_0)$ and $t \wp(K_0)$ (since $f(2k) = f(k)$ and $f(2k - 1) = f(k - 1)$ force $f(n) \equiv f(0)$ for all $n \ge 0$) with $\Phi(1) = 1$, proving $\operatorname{codim}_{\mathbb{F}_2}(K_0 / V_t) = 1$ and $\mathcal{E}(V_t) = \{0\}$. $\blacksquare$

---

## 4. Exact Zero-Float Symbolic Certification Ledger (`6/6 [PASS 38C-1..38C-6]`)

Command executed:
```bash
/opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/verify_fullth_ae_definability_arithmetic_redteam_wave38.py
```

Verbatim stdout (`exit 0`, `0` stderr):
```text
[PASS 38C-1] Undecidability triggers: sq_gap=16276, mul_sq=256, Mp_scaling=76374, E1_E4_mul=294
[PASS 38C-2] Schmid Artin-Schreier pairing & lower-triangular duality: checks=750
[PASS 38C-3] Thm 38C.1(b) / TRAP 38-4 Koenigsmann A_1 collapse: ball=180, koen2=15, cover_p+1=283
[PASS 38C-4] Thm 38C.2(a) W(x) codim & full classification: codim=78, ratio=2700, inc=495, wash=675
[PASS 38C-5] Thm 38C.2(b) 1-variable additive OAP extrema (i0=0 & i0>=1): cases=16
[PASS 38C-6] Thm 38C.2(b) 2-variable wp(K_0) + a*wp(K_0) all 3 regimes: checks=149
[ALL PASS 38C] 6/6 Wave-38 Strike 38-C suites verified with zero floats.
```

External AST6 & Code-Hygiene Verification:
```text
PY_LINES: 985 DEFS: 36 AST6: 0/0/0/0/0/0 IMPORTS: 0 UNUSED: [] DEAD_LOCALS: {}
```

| Suite | Certified Mathematical Content ($p \in \{2, 3, 5\}$) | Checks | Result |
| :---: | :--- | :---: | :---: |
| `38C-1` | `Thm. 38C.1(a)`: 2-line $\{n^2\}$ squaring (`[0,25]x[0,625]`), multiplication, 4-line $M_p(x, q)$ scaling, & 5-eq `(E1)–(E4)` binomial mod-$h^2$ multiplication (incl. shifted $m = y + 1 + h$ soundness) | `93,200` | `[PASS 38C-1]` |
| `38C-2` | `Prop. 38C.1`: Schmid pairing `[wp(z), x) = 0`, `[y, u^p) = 0`, `[y, \pm y) = 0`, bilinearity, & exact lower-triangular nondegenerate matrix $[t^{-k}, 1 - t^m)$ for $1 \le k, m \le 21$, $p \nmid k, m$ | `750` | `[PASS 38C-2]` |
| `38C-3` | `Thm. 38C.1(b)` / `TRAP 38-4`: ball intersection $N(t^{-M}\mathcal{O}) = (K_0^\times)^p (1 + t^{M+1}\mathcal{O})$, Koenigsmann 2-disjunction counterexample witnesses, & sharp $r = p + 1$ hyperplane covering vs. rank-$3$ escape (`Lemma 38C.1`) | `478` | `[PASS 38C-3]` |
| `38C-4` | `Thm. 38C.2(a)`: exact $\operatorname{codim} W(x) = 1 + a - \lfloor a/p \rfloor$ (`a=0..12`), pure-power $t^{-a} - t^{-b} \in \wp \iff a/b \in p^{\mathbb{Z}}$ (`[1,30]^2`), complete 5-case $W(x) \subseteq W(y)$ classification (`[0,9]^2` + perturbations), & existential washing (`[1,15]^2`) | `3,948` | `[PASS 38C-4]` |
| `38C-5` | `Thm. 38C.2(b)`: exact zero-left-truncation RREF `OAP` spectra for $\wp$, $X^p - a X$ (all 3 cases), deg-$p^2$ separable $X^{p^2} + t^{-2} X^p + t^{-1} X$, & inseparable $(1 + t^p + t^{p+1}) X^{p^2} - X^p$ ($i_0 = 1$, explicit $p + 1 \in F_+$ escape witness) | `16` | `[PASS 38C-5]` |
| `38C-6` | `Thm. 38C.2(b)`: 2-variable $\wp(K_0) + a\,\wp(K_0)$ across Regimes II ($a \in K_0^p \setminus \mathbb{F}_p$ explicit surjectivity) & III ($a = t$, $a = t^p + t^{p+d}$, degenerate monomial $a = \sum_{k \ge 0} t^{p^k}$, incl. $p = 2$ exact codim-$1$ $\Phi$ and $\mathcal{E}(V_{t^2+t^3}) = \{-1\}$) | `149` | `[PASS 38C-6]` |

---

## 5. Honest Zero-Coverup Frontier Synthesis: Where Nonlinearity Must Enter

Our three collapse theorems (`Thm. 38C.1(b)` + `Thm. 38C.2(a)` + `Thm. 38C.2(b)`) draw a razor-sharp structural boundary around what $\forall_1$ and $\forall\exists$ arithmetic/additive formulas **cannot** do in $K_0 = \mathbb{F}_p((t))$:

| Mechanism Tested | Quantifier Complexity | Open in $K_0$? | Exact Verdict |
| :--- | :---: | :---: | :--- |
| Koenigsmann $\forall y \in K_0$ Artin–Schreier norm Boolean combinations (`Thm. 38C.1(b)`) | $\forall_1$ in $N_{L_y}$ ($\forall\exists$) | **NO** ($N(K_0) = (K_0^\times)^p$ closed, non-open) | **Eliminates identically** to $\exists_1$ $p$-th powers $\prod f_i^{a_i} \in (K_0^\times)^p$ (`Lemma 38C.1`) |
| Bounded-degree / Kummer / Witt $C_{p^n}$ infinite norm intersections (`Thm. 38C.1(b)`) | $\forall_1$ | Open or closed $\supseteq (K_0^\times)^m$ | Valuation image collapses to subgroup $d\mathbb{Z}$ (**Presburger**) |
| Artin–Schreier annihilator inclusion $W(x) \subseteq W(y)$ (`Thm. 38C.2(a)`) | $\forall\exists$ | Open in $c$, rigid in $(x, y)$ | **Exact 5-case collapse** to $-v_t(y) < (-v_t(x) \bmod p)$ + scalar ball proximity (**Presburger**) |
| Existential $\wp$-difference $x - y \in \wp(K_0)$ on $(v_t(x), v_t(y)) = (-a, -b)$ (`Thm. 38C.2(a)`) | $\exists_1$ | Open | Washes $a/b \in p^{\mathbb{Z}}$ down to $a = b \vee p \mid \max(a, b)$ (**Presburger**) |
| $1$-variable additive `OAP` extrema $\mu_A(b)$ (all deg $p^k$, $i_0 = 0$ & $i_0 \ge 1$) (`Thm. 38C.2(b)`) | $\forall\exists$ ($\mathrm{Bool}(\exists_1)$) | **NO** (sharp valuation ceiling) | **Exact periodic-tail collapse** mod $p^k$ / mod $p^{i_0}$ outside $[N_-, N_+]$ (**Presburger**) |
| $2$-variable twisted $\wp(X) + a\wp(Y)$ `OAP` extrema (all $a \in K_0$) (`Thm. 38C.2(b)`) | $\forall\exists$ | Open ($\supseteq \mathfrak{m}_{K_0}$) | **Exact 3-regime collapse** ($\wp$, surjective $K_0$, or mod-$p$ periodic tail; finite codim for all $a \notin \mathbb{F}_2$ at $p = 2$) |
| **SURVIVING FRONTIER I:** Defining rigid pure-power cross-section $\mathcal{P}_t = \{t^{-a}\}$ (`Thm. 38C.1(a)`) | $\ge \forall\exists$ nonlinear | **NO** (discrete) | Immediately triggers $a \mid_p b$ via $t^{-a} - t^{-b} \in \wp(K_0) \implies$ **UNDECIDABLE** |
| **SURVIVING FRONTIER II:** Multiplicative bilinear / Witt-$W_2$ finite-graph coding on $R_a = \mathcal{O}_{K_0}/a\mathcal{O}_{K_0}$ (`Strike 38-D`) | $\forall\exists\forall$ bilinear/nonlinear | Quotient $R_a$ | Target for **Trakhtenbrot (1950)** finite-graph interpretability vs. bilinear-rank obstruction (`@moonshot-bee`) |

**Takeaway:** Every purely $\mathbb{F}_p$-linear, additive-`OAP`, or local-norm-duality formula in $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is structurally periodic mod $p^k$ on $\Gamma = \mathbb{Z}$ and **cannot** break out of Presburger arithmetic + $\exists_1$ $p$-th powers. Any genuine undecidability proof for $\mathrm{Th}(\mathbb{F}_p((t)), t)$ must therefore inject **multiplicative nonlinearity coupled with quantifier alternation** — either to rigidify a valuation cross-section like $\mathcal{P}_t$ or to beat the bilinear-rank constraint on finite rings $R_a = \mathcal{O}_{K_0}/a\mathcal{O}_{K_0}$. Conversely, these exact collapse theorems clarify why the **decidability** side (`Strikes 38-A / 38-B`) sees zero arithmetical obstruction from local norms, $W(x)$-inclusions, or $1$-/$2$-variable additive `OAP` extrema!

---

## 6. Strict 1-to-1 `search_web`-Verified Citation Ledger (`16/16` VERIFIED)

Every reference below is cited in the text above and verified via `search_web` (cross-checked against [`audits/auditor_wave38.md`](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/audits/auditor_wave38.md) §38A):

| # | Key | Verified Full Bibliographic Record | Verification |
| :-: | :--- | :--- | :---: |
| 1 | **Anscombe & Fehm (2016)** | S. Anscombe & A. Fehm, *"The existential theory of equicharacteristic henselian valued fields"*, *Algebra & Number Theory* **10**(3) (2016), 665–683. | **VERIFIED** (`search_web`) |
| 2 | **Anscombe, Dittmann & Fehm (2023)** | S. Anscombe, P. Dittmann & A. Fehm, *"Axiomatizing the existential theory of $\mathbb{F}_q((t))$"*, *Algebra & Number Theory* **17**(11) (2023), 2013–2032. | **VERIFIED** (`search_web`) |
| 3 | **Koenigsmann (2016)** | J. Koenigsmann, *"Defining $\mathbb{Z}$ in $\mathbb{Q}$"*, *Ann. of Math.* (2) **183**(1) (2016), 73–93. | **VERIFIED** (`search_web`) |
| 4 | **Kuhlmann (2001)** | F.-V. Kuhlmann, *"Elementary properties of power series fields over finite fields"*, *J. Symbolic Logic* **66**(2) (2001), 771–791. | **VERIFIED** (`search_web`) |
| 5 | **Marker (2002, §3.1)** | D. Marker, *Model Theory: An Introduction*, Grad. Texts in Math. **217**, Springer-Verlag, New York (2002), `§3.1`. | **VERIFIED** (`search_web`) |
| 6 | **Pheidas (1987)** | T. Pheidas, *"An undecidability result for power series rings of positive characteristic. II"*, *Proc. Amer. Math. Soc.* **100**(3) (1987), 526–530. | **VERIFIED** (`search_web`) |
| 7 | **Pheidas (1991)** | T. Pheidas, *"Hilbert's tenth problem for fields of rational functions over finite fields"*, *Invent. Math.* **103**(1) (1991), 1–8. | **VERIFIED** (`search_web`) |
| 8 | **Putnam (1957)** | H. Putnam, *"Decidability and essential undecidability"*, *J. Symbolic Logic* **22**(1) (1957), 39–54. | **VERIFIED** (`search_web`) |
| 9 | **Schmid (1936)** | H. L. Schmid, *"Zyklische algebraische Funktionenkörper vom Grad $p^n$ über endlichem Konstantenkörper der Charakteristik $p$"*, *J. reine angew. Math.* **175** (1936), 108–123. | **VERIFIED** (`search_web`) |
| 10 | **Semënov (1979/1980)** | A. L. Semënov, *"On certain extensions of the arithmetic of addition of natural numbers"*, *Izv. Akad. Nauk SSSR Ser. Mat.* **43**(5) (1979), 1175–1195 (Engl. transl. *Math. USSR-Izv.* **15**(2) (1980), 401–418). | **VERIFIED** (`search_web`) |
| 11 | **Semënov (1983/1984)** | A. L. Semënov, *"Logical theories of one-place functions on the set of natural numbers"*, *Izv. Akad. Nauk SSSR Ser. Mat.* **47**(3) (1983), 623–658 (Engl. transl. *Math. USSR-Izv.* **22**(3) (1984), 587–618). | **VERIFIED** (`search_web`) |
| 12 | **Serre (1979, Chs. XIII–XIV)** | J.-P. Serre, *Local Fields*, Grad. Texts in Math. **67**, Springer-Verlag, New York (1979), `Ch. XIII` & `Ch. XIV, §§3, 5–6`. | **VERIFIED** (`search_web`) |
| 13 | **Tarski, Mostowski & Robinson (1953)** | A. Tarski, A. Mostowski & R. M. Robinson, *Undecidable Theories*, North-Holland, Amsterdam (1953), Parts I–II. | **VERIFIED** (`search_web`) |
| 14 | **Trakhtenbrot (1950)** | B. A. Trakhtenbrot, *"The impossibility of an algorithm for the decision problem on finite classes"* (Russian), *Dokl. Akad. Nauk SSSR* **70**(4) (1950), 569–572. | **VERIFIED** (`search_web`) |
| 15 | **van den Dries & Kuhlmann (2002)** | L. van den Dries & F.-V. Kuhlmann, *"Images of additive polynomials in $\mathbb{F}_q((t))$ have the optimal approximation property"*, *Canad. Math. Bull.* **45**(1) (2002), 71–79. | **VERIFIED** (`search_web`) |
| 16 | **Videla (1994)** | C. R. Videla, *"Hilbert's tenth problem for rational function fields in characteristic 2"*, *Proc. Amer. Math. Soc.* **120**(1) (1994), 249–253. | **VERIFIED** (`search_web`) |
