# Hostile Referee & Falsification Audit of Claims 1–4 and Track 3

*Exact zero-float verification script: [`scripts/test_hostile_audit_dec09.py`](scripts/test_hostile_audit_dec09.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*

---

## Executive Summary Table

| Target | Verdict | Sharpest Catch / Finding |
|---|---|---|
| **Claim 1 (Theorem A)** | **PASS for $L \ge 0$ over $K \models \text{(A1)}$; FAILS for $L < 0$ & wild $L'/K$; DOES NOT give nonstandard $\mathrm{Cov}$ without (G4')** | (1) Fails for $L < 0$ ($f(x)=tx, L=-1$). (2) Breaks catastrophically over wildly ramified $L'/K$ ($p \mid e$). (3) Still does NOT prove $\mathrm{Cov} \leftrightarrow \text{covering}$ in nonstandard models without an r.e. axiom scheme (G4') with **explicit computable** $C_0, c_0, B_R$ (still missing from `NC1_EXTENSION.md` §2–3). Also minor missing outer $\lfloor \cdot \rfloor$ in `NC1_NONCOVERING.md` Thm 2.2. |
| **Claim 2 (Theorem B)** | **PASS for Laurent $R(X)$ (all $p \ge 2$, arbitrary rank); FAILS for inseparable rational $R(X)$; IRRELEVANT to genuine Artin–Schreier Face B** | (1) Works ONLY because $+tU^2$ (or $+\sum_{i=1}^{p-1} t^i U_i^p$) crushes infinite-dim $K/\wp(K)$ to **codim 1** ($S_p = \{z : c_0 = 0\}$), and requires $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$ (not just `(A1)`). (2) **Breaks on inseparable rational $R(X) = t^{-(2^k-1)}/(X^2+t)$:** $R' \equiv 0$ identically, and mod-$S$ peeling takes $k = \log_2(M+1)$ steps (**nonstandard depth** in nonstandard models!). |
| **Claim 3 ($\mathfrak{d}_{L'/K}$-independent bound)** | **LINEAR $\beta u$ SURVIVES ($p=2$ proved; $p=3$ & deg-4 wild towers pass); ADDITIVE $A(x) \in L'[x]$ REFUTED (NUCLEAR COUNTEREXAMPLE!)** | (1) **Refutes `NC1_EXTENSION.md` §1 Remark (line 61) & Claim 3(c):** For $p=2$, $y^2+y=t^{-m}$ ($m=4s+3$), $A(x) = t^{2s+1} y x^2$ has Cartier CNF cutoff $n_{\max}(A^{\mathrm{CNF}}) = s+1 = \frac{\mathfrak{d}_{L'/K}}{4} \to \infty$, yet **EXACT $\dim_{\mathbb{F}_2}\operatorname{im}(A|_{\mathcal{O}_K}) = 1$**! (2) For linear $\beta u$ ($p=2$), exact reduction to degree-2 $F(u) = au + t^{-m} b^2 u^2$ over $K$ actually **proves** $\dim \ge \frac{1}{4}(-v_K(\beta)) - 2$ independent of $m$. |
| **Claim 4 ($\aleph_1$-pair + pure `(A1)+(A2)` $p \nmid k_*$ kill)** | **5-LINE PROOF AS WRITTEN HAS 4 LETHAL BUGS; RESULT ITSELF IS TRUE (AND TRIVIALIZED BY KAPLANSKY $p \nmid k_* \Rightarrow k_* = 1$ + LOCALIZED `(A2)` OR THM 2')** | (1) $p \nmid k_*$ **forces $k_* = 1$** unconditionally by Kaplansky's Hasse-derivative identity ($\Delta_1 h$). (2) If $k_* \ge 2$ with $p \nmid k_*$ existed, $u_0 + u_{k_*} W^{k_*} = 0$ has **NO root in $\mathbb{F}_p$** (e.g. $p=3, k_*=2$: $1+W^2=0$). (3) $\Lambda, \Lambda_X \notin \Gamma_{K_1^*}$ (in a $\mathbb{Z}$-group, immediate cuts NEVER have suprema!). (4) Global `(A2)` maximizer $a_0$ need NOT satisfy $v(\Delta_k h(a_0)) = \delta_k$, and $W^* = (X^* - a_0)/\pi_\lambda$ has **negative valuation** at $\lambda \ge D(X^*, K_1^*)$. Fix: localize `(A2)` to $B(a_{\nu_1}, \gamma_{\nu_1})$ for $k_* = 1$ (linear shift, no Hensel, no $\aleph_1$-pair needed). |
| **Track 3 (Falsifiability)** | **OPEN ON BOTH FRONTS; EXACT FAULT LINES ISOLATED** | (1) Pure `(A1)+(A2)` fails to kill $k_* = p^e$ even at $r = 1$ when $\gamma_{\max}^{\mathrm{loc}} - \delta_p \not\equiv 0 \pmod p$ ($\mathbb{Z}$-group mod-$p$ obstruction). (2) Model completeness in $\mathcal{L}_{\mathrm{val}}(t)$ faces nonstandard-depth Cartier-peeling chains on wild AS surfaces ($\nabla \bar{h}_k = 0$), matching our $t^{-(2^k-1)}/(X^2+t)$ depth blowup. |

---

## 1. Hostile Audit of Claim 1 (Theorem A — $\lambda$-free NC-1 cutoff)

**Claim.** For $f(x) = \sum_{m=0}^D c_m x^m$ over $(K, v) \models \text{(A1)}$, grouping by $p$-free $m$ gives $A_m(Y) = \sum_{k=0}^{d_m} c_{p^k m} Y^{p^k}$, and
$$\Lambda(f) \le L \;\Longleftrightarrow\; \forall\, p \nmid m,\quad v\!\left(\sum_{k=0}^{d_m} c_{p^k m}^{p^{d_m - k}}\right) \ge -p^{d_m} L.$$

### What Survives ✅
- For **$L \ge 0$**, **all primes $p \ge 2$** (including odd $p \ge 3$ — in char $p$, $(a+b)^p = a^p+b^p$ and $w^p = \wp(w)+w$ have **plus** signs, so there is no sign flip), and **arbitrary rank $\ge 2$ models of `(A1)`**, the equivalence is an **exact algebraic identity**: expanding $c_{p^{d_m} m} = \lambda_0^p + \sum_{i=1}^{p-1} t^i \lambda_i^p$ places the $p$ summands in pairwise distinct cosets $0, 1, \dots, p-1 \pmod{p\Gamma}$ (guaranteed by the $\mathbb{Z}$-group axiom with $v(t) = 1$), so no valuation cancellation occurs across Cartier peeling levels.
- Confirmed across 648 exact tests ($p \in \{2, 3, 5\}$, $d_m \le 2$, deep $\wp$-peels, odd-$p$ signs, fractional $L \in \frac{1}{p^2}\mathbb{Z}_{\ge 0}$) in `redteam_falsifier.py`.
- Note on constant term $m = 0$: excluded by $p \nmid m$, matching `NC1_EXTENSION.md` §2 (where $c_0$ is separated out and checked via $\mathrm{Sol}_p$).

### Concrete Catches ❌ / 🟡
1. **Edge case $L < 0$ FAILS (`[CATCH 1a]`):** Because $\Lambda(f) = \max_k(M_k/p^k) \ge 0$ (via $M_k = \max(0, \dots)$), $\Lambda(f) \le L$ is **identically false** for $L < 0$, whereas the RHS holds whenever all $v(\sum c_{p^k m}^{p^{d_m-k}}) \ge -p^{d_m} L > 0$ (e.g. $f(x) = tx$, $L = -1$: LHS is `False`, RHS is `True`). **Fix:** restrict explicitly to $L \ge 0$ (or drop $\max(0,\cdot)$ in $\Lambda$).
2. **Does NOT make $\mathrm{Cov}(f_1, \dots, f_R)$ valid in nonstandard models $K_1 \models \text{(A1)}$:**
   - Theorem A only eliminates $\lambda$-symbols from the **predicate** $\Lambda(f_j) \le L$ (and in `(A1)`, $\Lambda(f_j) \le L$ DOES imply membership $f_j(x) \in \wp(K_1)$ depends only on the first $L+1$ digits of $x$, so $\mathrm{Cov} \Rightarrow \text{covering}$ holds in all `(A1)` models).
   - The **converse** ($\neg\mathrm{Cov} \Rightarrow \exists x \in \mathcal{O}\ \bigwedge_j \neg\mathrm{Sol}_p(f_j(x))$) is proved in `NC1_EXTENSION.md` §2–3 ONLY via **Haar measure on $\mathbb{F}_p((t))$**! It does **NOT** follow from `(A1)` (nor from Theorem A) in nonstandard models; it MUST be added as an r.e. axiom scheme `(G4')`.
3. **Hidden gaps in `NC1_EXTENSION.md` §2–3 blocking an r.e. `(G4')`:**
   - **Missing explicit constants:** $C_0(p,D), c_0(p,D), B_R(p,D,R)$ are still uncomputed. Without an explicit primitive-recursive formula for $B_R$, `(G4')` is not yet r.e.
   - **Missing outer floor in `NC1_NONCOVERING.md` Thm 2.2 (line 67):** The proof yields $|I'| \ge \lfloor \frac{p-1}{p} \ell \rfloor$, NOT $\frac{p-1}{p} \ell$ (e.g. $p=2, \ell=3$: $|I'| = 1 < 1.5$). Must be fixed when computing $C_0, c_0$.
   - **Scope gap:** `NC1_EXTENSION.md` §2–3 covers ONLY polynomials over $K$, NOT over wildly ramified $L'/K$ (where Cartier CNF fails — see Claim 3!) and NOT rational functions $P/Q$ (what `paper-revised.tex` actually needs).

---

## 2. Hostile Audit of Claim 2 (Theorem B — 10-line collapse of $y^2 - y + tU^2 = R(X)$)

**Claim.** Over immediate $E/K_1$ ($K_1 \models \mathrm{Th}(\mathbb{F}_2((t)), t)$, $E \models \text{(A1)}$), $V: y^2 - y + tU^2 = R(X)$ ($R$ Laurent polynomial of spread $\le d$) satisfies $V(E) \neq \emptyset \Rightarrow V(K_1) \neq \emptyset$.

### What Survives ✅
- **Completely valid for Laurent polynomials $R(X)$ in ALL primes $p \ge 2$** (with $S_p := \wp(K) + \sum_{i=1}^{p-1} t^i K^p$, equation $y^p - y + \sum_{i=1}^{p-1} t^i U_i^p = R(X)$) and **arbitrary rank**!
- **Why it works (the real reason):** Over $\mathbb{F}_p((t))$, every pole $t^{-n}$ ($n \ge 1$) peels via $\wp$ to $t^{-m}$ ($p \nmid m$) which lies in $t^i K^p$ ($i \equiv -m \pmod p$), and $\mathfrak{m} \subseteq \wp(K)$, so **$S_p = \{z : \operatorname{coeff}(t^0) = 0\}$ has codimension 1** (verified explicitly for $p \in \{2,3,5\}, n \le 30$). Since $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, the first-order sentence $\forall z\,\exists c \in \mathbb{F}_p\,(z - c \in S_p)$ transfers to $K_1$, and $S_p(E) \cap K_1 = S_p(K_1)$ holds for any $E \models \text{(A1)}$ (valuations of $\wp(y)$ and $t^i U_i^p$ lie in distinct cosets mod $p\Gamma_E$, so $c \in \mathbb{F}_p^\times$ never lies in $S_p(E)$).
- **Lagrange bound & remainder in arbitrary rank:** Valid. The $D+1$ points in $1 + t\mathbb{F}_p[t]$ have standard Vandermonde valuation $C'(D) \in \mathbb{Z}_{\ge 0}$, valid in every rank $\ge 2$ model. For $M \le 2C'(D)+1$ (standard), approximating $X^* \in \mathcal{O}_E^\times$ mod $t^{M+1}$ in $K_1$ gives $R(X^*) - R(x_1) \in \mathfrak{m}_E \subseteq S_p(E)$, hence $R(x_1) \in S_p(K_1)$. For $M > 2C'(D)+1$, evaluating at $x_0 + a\pi_k$ ($a \in \mathbb{F}_p$) sweeps all $p$ cosets of $S_p(K_1)$ (actually giving $V(K_1) \neq \emptyset$ unconditionally!).
- **Sharpness verified (`[PASS/SHARP 2b]`):** At the boundary $M = 2k$ ($R(X) = t^{-2} X^3 + (t^{-2}+t^{-1})X$, $x_0=1, k=1$), $R(1+t) - R(1) = t \in \mathfrak{m}$: the $j=2$ Hasse term cancels the $j=1$ term identically! Thus $M > 2C'(D)$ (i.e. $M \ge 2C'(D)+1$) is sharp.

### Concrete Catches ❌
1. **BREAKS on inseparable rational functions $R(X) = P(X)/Q(X)$ (`[CATCH 2a]`):**
   Take $p = 2$, $Q(X) = X^2 + t$, and
   $$R(X) \;=\; \frac{t^{-(2^k - 1)}}{X^2 + t}.$$
   - First, **$R'(X) \equiv 0$ identically**, so Lagrange interpolation on $R'(X)$ collapses completely.
   - Second, attempting to generalize the mod-$S$ reduction via $P/Q = (PQ)/Q^2$ yields the exact identity:
     $$\frac{t^{-(2^k - 1)}}{X^2 + t} \;=\; \left(\frac{t^{-(2^{k-1}-1)}}{X^2+t}\right)^2 + t\left(\frac{t^{-2^{k-1}} X}{X^2+t}\right)^2 \;\equiv\; \frac{t^{-(2^{k-1} - 1)}}{X^2 + t} \pmod{S_2}!$$
     This drops the pole order $M = 2^k - 1$ by half while keeping $R' \equiv 0$ at every step, requiring **$k = \log_2(M+1)$ steps** before exposing the nonzero derivative $X/(X^2+t)$! In a nonstandard model with nonstandard $M$, this requires **nonstandard-length Cartier peeling** — the exact same obstruction as Face B!
   - Also for general rational $P(X)/Q(X)$ with poles away from $0$, rescaling $X^*$ to $\mathcal{O}_E^\times$ does not turn $R$ into a Laurent polynomial, and $Q$ can have zeros arbitrarily close to the standard Lagrange nodes.
2. **Requires $K_1 \models \mathrm{Th}(\mathbb{F}_p((t)), t)$, NOT just `(A1)`:** Over a bare `(A1)` model, $S_p(K_1)$ need not have index $p$ (nonstandard $p$-divisible poles $\gamma \in \bigcap_n p^n \Gamma_{K_1}$ cannot be peeled in finitely many steps).
3. **Strategic warning — Theorem B is a decoy for Face B:** Adding $+t U^2$ (resp. $+\sum_{i=1}^{p-1} t^i U_i^p$) trivializes the infinite-dimensional quotient $K/\wp(K)$ down to $\mathbb{F}_p$. For genuine Artin–Schreier equations $y^p - y = R(X)$, perturbing $R(x_0 + a\pi_k) - R(x_0) \in a u + \mathfrak{m}$ only moves **1 coordinate ($\Psi_0$)** out of infinitely many $\Psi_m$.

---

## 3. Hostile Audit of Claim 3 ($\mathfrak{d}_{L'/K}$-independent bound for wild $L'/K$)

**Claim.** For $L' = K(y)$ ($y^2 + y = t^{-m}$, $m$ odd huge), $\dim_{\mathbb{F}_2}\operatorname{im}(u \mapsto \beta u : \mathcal{O}_K \to L'/\wp(L'))$ has a lower bound depending ONLY on $-v_K(\beta)$, independent of $\mathfrak{d}_{L'/K} = m + 1$.

### 3(c) NUCLEAR COUNTEREXAMPLE: Additive $A(x) \in L'[x]$ & `NC1_EXTENSION.md` §1 Remark (line 61) REFUTED! ❌
Take $p = 2$, $m = 4s + 3$ ($s \ge 1$ arbitrarily large), $L' = K(y)$ with $y^2 + y = t^{-m}$ ($\mathfrak{d}_{L'/K} = m + 1 = 4s + 4$), and
$$A(x) \;:=\; t^{2s+1} y \, x^2 \;\in\; L'[x].$$
1. **Exact image dimension is CONSTANT $= 1$:** Since $v_{L'}(t) = 2$ and $v_{L'}(y) = -(4s+3)$, $v_{L'}(t^{2s+1} y) = -1$. For every $x = c_0 + t u \in \mathcal{O}_K$, $v_{L'}(t^{2s+1} y t^2 u^2) \ge 3 > 0$, so $A(x) \equiv c_0 t^{2s+1} y \pmod{\mathfrak{m}_{L'}}$, hence
   $$\dim_{\mathbb{F}_2} \operatorname{im}\bigl(A : \mathcal{O}_K \to L'/\wp(L')\bigr) \;=\; 1 \qquad (\forall\, s \ge 1).$$
2. **Cartier Normal Form cutoff blows up linearly with $\mathfrak{d}_{L'/K}$:** Using $y = y^2 + t^{-(4s+3)}$,
   $$t^{2s+1} y \;=\; (t^{-(s+1)})^2 + t \cdot (t^s y)^2 \;\Longrightarrow\; A^{\mathrm{CNF}}(x) \;=\; t^{-(s+1)} x + t \cdot (t^s y \, x)^2.$$
   Both terms of $A^{\mathrm{CNF}}$ have cutoff $n_{\max}(A^{\mathrm{CNF}}) = s + 1 = \frac{m+1}{4} = \frac{\mathfrak{d}_{L'/K}}{4} \to \infty$!
3. **Why it dies (root cause):** Over ANY wildly ramified extension $L'/K$ ($p \mid e(L'/K)$), $v_{L'}(t) = e \equiv 0 \pmod p$, so the $\{t\}$-$p$-basis terms $t^i \lambda_i(a)^p$ **do NOT lie in distinct cosets mod $p\Gamma_{L'}$** and suffer catastrophic valuation cancellation of depth $\Theta(\mathfrak{d}_{L'/K})$. This **refutes `NC1_EXTENSION.md` line 61** ("the identical triangular-matrix lower bound and Sharp Neumann Codimension Bound hold over $L'$").
   *(Note: Theorem A's $\lambda$-free quantity $-v_K(a_0^2 + a_1) = -v_K(t^{2s+1} y) = 1/2$ does NOT blow up on this example, suggesting any wild-$L'$ NC-1 must abandon $\{t\}$-Cartier CNF and work directly with $\lambda$-free quantities or $\pi_{L'}$-expansions.)*

### 3(a) & 3(b) Linear $u \mapsto \beta u$: SURVIVES (and PROVED for $p = 2$!) ✅
- **Proof for $p = 2$, $L' = K(y)$, $y^2 + y = t^{-m}$ (independent of $m$):**
  Write $\beta = a + b y$, $N := \lceil -v_K(\beta) \rceil$.
  - If $m \le 4N$: use trace $\overline{\operatorname{Tr}}(\beta u) = b u$ (when $-v_K(b) \ge N/4$) or $\ker(K/\wp \to L'/\wp) = \mathbb{F}_2[t^{-m}]$ (when $-v_K(a) = N$ and $-v_K(b) < N/4$); or directly check $v_K(b) > 0$.
  - If $m > 4N$: then $v_K(b) \ge m/2 - N > m/4 > 0$, so $b u \in \mathfrak{m}_K \subseteq \wp(K)$ for all $u \in \mathcal{O}_K$, and $d = \sum_{j \ge 0} (b u)^{2^j}$ satisfies $v_K(b^4 u^4 t^{-m}) \ge m - 4N > 0$! Hence $\beta u \in \wp(L') \iff F(u) := a u + t^{-m} b^2 u^2 \in \wp(K) + \mathbb{F}_2 \cdot t^{-m}$. Since $m$ is odd, $F(u) = a u + t(t^{-(m+1)/2} b u)^2$ is ALREADY in Cartier normal form over $K$ with cutoff $n_{\max}(F) = N$! Applying `NC1_NONCOVERING.md` Thm 2.2 over $K$ ($d = 1$) gives $\dim_{\mathbb{F}_2} \operatorname{im}(\beta \cdot) \ge \lfloor \frac{1}{2} \lfloor \frac{N-1}{2} \rfloor \rfloor - 1$, **completely independent of $m = \mathfrak{d}_{L'/K} - 1$**!
- **Computational stress tests (`redteam_falsifier.py`):**
  - $p = 2$ ($m \le 45$): worst $\dim/(-v_K(\beta)) = 1/2$.
  - $p = 3$ ($y^3 - y = t^{-m}$, $m \le 20$): worst $\dim/(-v_K(\beta)) = 7/10$.
  - Degree-$4$ wild towers ($p = 2$, $y^2+y=t^{-m}$ with $z^2+z=y$ and Witt $W_2$ $z^2+z=t^{-m} y$, $m \le 41$): worst $\dim/(-v_K(\beta)) = 22/41$. (Even $C_2 \times C_2$ cancellation $\beta = t^{r_1}(y_1 + t y_2)$ shifts the cutoff cleanly from $u^2$ to $u^4$ with exact cutoff $N = -v_K(\beta)$.)

---

## 4. Hostile Audit of Claim 4 ($\aleph_1$-saturated pair + $r = 1$ pure `(A1)+(A2)` $p \nmid k_*$ kill)

### 4A. $\aleph_1$-saturated pair $(E^*, K_1^*) \succeq_{\mathcal{L}_P} (E, K_1)$
- **No logical circularity:** Expanding by $P$ for $K_1$ and passing to an $\aleph_1$-saturated pair $(E^*, K_1^*) \succeq_{\mathcal{L}_P} (E, K_1)$ preserves immediateness ($vE^* = vK_1^*$, $E^* v = K_1^* v = \mathbb{F}_p$), cofinality ($\forall x \neq 0\,\exists y \in P^\times\,(v(y) \ge v(x))$), and transfers existential $\mathcal{L}_{\mathrm{val}}(K_1)$-sentences from $K_1^*$ back down to $K_1$ via $K_1 \preceq K_1^*$. It composes cleanly with Robinson's test, Kuhlmann 2016, T3, and Popescu.
- **Two subtle traps to avoid:**
  1. **No suprema in $\Gamma_{K_1^*}$:** In an immediate extension $E^*/K_1^*$ of $\mathbb{Z}$-group fields, $D(X^*, K_1^*) := \{v(X^* - a) : a \in K_1^*\}$ is closed under $\gamma \mapsto \gamma + 1$, so it NEVER has a maximum and NEVER has a supremum in $\Gamma_{K_1^*}$! $\aleph_1$-saturation only forces $\operatorname{cf}(D(X^*, K_1^*)) \ge \aleph_1$ (uncountable cofinality) — it does **not** supply an element $\Lambda_X \in \Gamma_{K_1^*}$.
  2. **Coarsening breaks $\aleph_1$-saturation:** If $(E^*, K_1^*)$ is later coarsened by $\Delta = \operatorname{conv}(\Gamma_{K_1^*})$ to $E_1 = E^* w$ (as in `EXTREMALITY_IMMEDIATE_TEST.md` §3b), $E_1$ does not automatically inherit $\aleph_1$-saturation from $E^*$.

### 4B. Line-by-line Audit of the 5-Line Pure `(A1)+(A2)` Kill of $p \nmid k_*$ for $Z^p - \pi^{p-1} Z = h(X)$

**Four genuine bugs in the 5-line proof as written:**
1. **Check (i) — Kaplansky cancellation & boundary:** Along the transcendental-type pc-sequence $(a_\nu)$ for $X^*$, $v(h(X^*) - h(a_\nu)) = \delta_{k_*} + k_* v(X^* - a_\nu)$ DOES hold strictly without cancellation for $\nu \ge \nu_1$. **HOWEVER**, by the exact Hasse-derivative identity
   $$\Delta_1 h(X + Y) - \Delta_1 h(X) \;=\; \sum_{j=2}^d j \, \Delta_j h(X) \, Y^{j-1}$$
   (verified in `redteam_falsifier.py` `[PROVED 4a]`), if $k_* \ge 2$ with $p \nmid k_*$ strictly minimized $\delta_k + k\gamma_\nu$, then $v(\Delta_1 h(a_{\nu+1}) - \Delta_1 h(a_\nu)) = \delta_{k_*} + (k_* - 1)\gamma_\nu < \delta_1$, contradicting eventual constancy of $v(\Delta_1 h(a_\nu)) = \delta_1$! Thus **$p \nmid k_*$ AUTOMATICALLY FORCES $k_* = 1$** (classical Kaplansky: $k_*$ is always a power of $p$).
2. **Check (ii) — $p\Lambda = \delta_{k_*} + k_* \Lambda_X$:**
   - **Ill-typed as elements of $\Gamma_{K_1^*}$:** Neither $\Lambda$ nor $\Lambda_X$ exists as an element of the $\mathbb{Z}$-group $\Gamma_{K_1^*}$.
   - **Valid ONLY as an equality of initial segments (cuts):** $p D(Z^*, K_1^*) = D(h(X^*), K_1^*) = \delta_{k_*} + k_* D(X^*, K_1^*)$ DOES hold as cuts (using transcendental type for $\delta_{k_*} + k_* D_X = D_{h(X^*)}$ and 1-variable OAP for $Z^p - \pi^{p-1} Z$ from `(A1)` for $p D_Z = D_{h(X^*)}$).
   - **Gap vs. `(A2)` maximum $\gamma_{\max}$:** In rank $\ge 2$, the `(A2)` maximum $\gamma_{\max}$ satisfies $\gamma_{\max} > D(h(X^*), K_1^*) + \mathbb{Z}$ (strictly above the cut by a **nonstandard infinite gap**!), NOT $\gamma_{\max} = \sup D(h(X^*), K_1^*)$.
3. **Check (iii) — Hensel lift of $u_0 + u_{k_*} W^{k_*} = 0$ has THREE independent failures as written:**
   - **No root in $\mathbb{F}_p$ if $k_* \ge 2$ (`[CATCH 4b]`):** Even with $p \nmid k_*$, $u_0 + u_{k_*} W^{k_*} = 0$ fails to have a root in $\mathbb{F}_p$ whenever $\gcd(k_*, p-1) > 1$ (e.g. $p=3, k_*=2$: $1 + W^2 = 0$ has NO root in $\mathbb{F}_3$!). The step is rescued ONLY because Bug 1 forces $k_* = 1$ (linear!).
   - **Global maximizer $a_0$ need NOT satisfy $v(\Delta_k h(a_0)) = \delta_k$:** A global `(A2)` maximizer $(a_0, z_0)$ on $\mathcal{O}_{K_1^*}^2$ can sit far outside the pc-ball of $X^*$ (even at a critical point $h'(a_0) = 0$!).
   - **$W^* = (X^* - a_0)/\pi_\lambda$ FAILS to lie in $\mathcal{O}_{E^*}^\times$:** At $\lambda \ge D(X^*, K_1^*)$ (in particular at $\lambda = \gamma_{\max} - \delta_1$), $v(X^* - a_0) < \lambda$ strictly for EVERY $a_0 \in K_1^*$, so $v(W^*) < 0$ ($W^* \notin \mathcal{O}_{E^*}$!). Conversely, at $\lambda = v(X^* - a_0) \in D(X^*, K_1^*)$, $W^* \in \mathcal{O}_{E^*}^\times$ holds, but the shift stays strictly below $\gamma_{\max}$ and never yields a contradiction.
4. **Clean repaired 4-line proof (no $\aleph_1$-saturation, no Hensel, pure `(A1)+(A2)`):**
   Since $p \nmid k_* \implies k_* = 1$, fix $a_* := a_{\nu_1}$ with $v(\pi_*) = \gamma_{\nu_1}$ and apply `(A2)` to the **localized** polynomial $G(U, Z) := Z^p - \pi^{p-1} Z - h(a_* + \pi_* U)$ on $\mathcal{O}_{K_1}^2$, attaining finite max $\gamma_{\max}^{\mathrm{loc}}$ at $(U_0, Z_0)$, $a_0 := a_* + \pi_* U_0 \in B(a_*, \gamma_{\nu_1})$. By $k_* = 1$, EVERY $a_0 \in B(a_*, \gamma_{\nu_1})$ satisfies $v(\Delta_1 h(a_0)) = \delta_1$, and $\lambda := \gamma_{\max}^{\mathrm{loc}} - \delta_1 > \gamma_{\nu_1}$ strictly forces $v(\Delta_j h(a_0)) + j\lambda > \gamma_{\max}^{\mathrm{loc}}$ for all $j \ge 2$. Then $a_0 \mapsto a_0 + \pi_\lambda (u_0/u_1)$ (linear!) beats $\gamma_{\max}^{\mathrm{loc}}$, contradiction. *(Note: `FACE_B_AS_DISSOLUTION.md` Thm 2' already kills $k_* = 1$ using only `(A1)` + Popescu, without `(A2)` at all!)*

---

## 5. Deep Falsifiability Check (Track 3)

### 5.1 What the Literature Actually Says
- **Kuhlmann 2001 (JSL 66) & Kuhlmann 2025 (`arXiv:2512.06386`, Thm 11 / Prop 12):** Henselian defectless + $\mathbb{Z}$-group + residue $\mathbb{F}_p$ (`(A1)` without $p$-degree 1 or `(A2)`) is **insufficient** for immediate existential closedness and incomplete for $\mathrm{Th}(\mathbb{F}_p((t)), t)$; the obstruction is failure of OAP for multivariable additive polynomials (i.e. failure of `(A2)`).
- **Anscombe–Kuhlmann 2016 (JSL 81, `arXiv:1407.3759`):** Extremal + finite $p$-degree $\implies$ OAP for all multivariable additive polynomials (Thm 3.4); residue valuations inherit extremality (Lem 4.1). **Left open:** whether coarsenings of extremal fields are extremal ([Kuh25, OP 12]), whether every maximal $\mathbb{Z}$-group valued field is extremal in rank $\ge 2$ ([AK16, §1]), whether `(A1)+(A2)` is complete for $\mathrm{Th}(\mathbb{F}_p((t)), t)$ ([Kuh25, OP 10]), and whether every extremal field is existentially closed in its maximal immediate extensions ([Kuh25, OP 13]).
- **Anscombe–Dittmann–Fehm 2023 (ANT 17):** Axiomatizes $\mathrm{Th}_\exists(\mathbb{F}_q((t)), t)$ via `(R4)` **without** `(A2)`, showing extremality is invisible to the existential theory and only enters at $\forall\exists$ / model completeness.

### 5.2 Sharpest Plausible Counterexample Candidates
1. **Against pure `(A1) + (A2)` $\implies$ immediate $\exists$-closedness (even at $r = 1$!):**
   Look at what breaks in our repaired localized-`(A2)` proof when **$k_* = p$** (which Kaplansky allows!):
   - For $k_* = p$, the localized perturbation $a_0 \mapsto a_0 + \pi_\lambda W$ requires $p\lambda + \delta_p = \gamma_{\max}^{\mathrm{loc}}$, i.e., **$\gamma_{\max}^{\mathrm{loc}} - \delta_p \in p\Gamma_{K_1}$**!
   - In a $\mathbb{Z}$-group, if $\gamma_{\max}^{\mathrm{loc}} - \delta_p \not\equiv 0 \pmod p$, **NO shift $a_0 + \pi_\lambda W$ can ever hit $\gamma_{\max}^{\mathrm{loc}}$**! (This is why `T3` needed `(A5)` Artin–Winters curves rather than `(A2)` alone.)
   - **Concrete falsification test:** Construct a rank-2 extremal `(A1)`-model $K_1$ (if one exists $\not\equiv \mathbb{F}_p((t))$) or check whether `(A2)` forces $\gamma_{\max}^{\mathrm{loc}} \equiv \delta_p \pmod p$ via the $Z^p$ term; if $v(z_0^p - \pi^{p-1} z_0 - h(a_0)) = \gamma_{\max}^{\mathrm{loc}}$ has $\gamma_{\max}^{\mathrm{loc}} \not\equiv 0 \pmod p$ (say $\gamma_{\max}^{\mathrm{loc}} \equiv 1 \pmod p$, coming from a $t h_1(X)$ term after nonstandard Cartier peeling!), pure `(A1)+(A2)` is blocked by mod-$p$ valuation parity!
2. **Against model completeness of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ in $\mathcal{L}_{\mathrm{val}}(t)$:**
   - By Chang–Keisler, model completeness in $\mathcal{L}_{\mathrm{val}}(t)$ $\iff$ $\mathrm{Th}(\mathbb{F}_p((t)), t)$ is $\forall\exists$-axiomatizable $\iff$ every algebraic family $V_a$ of $d$-folds ($d \ge 2$) admits a **uniformly bounded-degree existential obstruction certificate** for $V_a(\mathbb{F}_p((t))) = \emptyset$.
   - Note that adding $\lambda_i$ or $\mathrm{Sol}_d$ does **NOT** help bypass model completeness in $\mathcal{L}_{\mathrm{val}}(t)$: $\lambda_i$ is $\exists$- and $\forall$-definable over `(A1)`, and $\neg\mathrm{Sol}_d$ is preserved under all `(A1)`-embeddings by G5 (relative algebraic closure), hence already $\exists$-definable modulo `(A1)`!
   - **Sharpest falsification target:** A 1-parameter family of wild Artin–Schreier surfaces $V_a : y^p - y = P_a(x_1, x_2)/Q_a(x_1, x_2)$ with a **nonstandard-length Cartier-peeling chain** ($\Theta(\log_p v(a))$ steps, generalizing our Catch 2a $t^{-(2^k-1)}/(X^2+t)$) where every peeled residual keeps $\nabla \bar{h}_k = 0$ and the emptiness set $\{a : V_a(\mathbb{F}_p((t))) = \emptyset\}$ is **not** definable by any existential $\mathcal{L}_{\mathrm{val}}(t)$-formula (equivalent to showing a rank-2 nonstandard embedding $K_1 \subseteq K_2$ of models of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ with $V_a(K_2) \neq \emptyset$ and $V_a(K_1) = \emptyset$).
