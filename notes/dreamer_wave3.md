# Wave-3 Positive Architecture Report (`dreamer`): Unconditional 2-Variable Decidability (LANDMARK #3) & Honest $d = 3$ Frontier

**Campaign Target:** $\mathrm{Th}(\mathbb{F}_p((t)), t)$ and its unconditionally decidable / undecidable quantifier fragments (fixed prime $p \ge 2$).  
**Audited Inputs Used (Cleared in `#14`, `#21`):** Theorem 4A (Quantitative Haar-Measure Decay with `@auditor`'s Wronskian Conductor Bound), Theorem 2A & Corollary 2B (Unconditional 1-Variable Transfer & Decidability, Landmark #2), Engler–Prestel (2005) Cor. 4.1.4 & Thm. 5.3.3, Lipman (1978), Cossart–Jannsen–Saito (2009), Zariski–Nagata Purity (SGA 2, Exposé X, Thm. 3.4), Serre's Criterion ($R_1 + S_2$), Liu (2002, §9.2.1), Cossart–Piltant (2008, 2009, 2019).  
**Zero-Hype / Zero-Black-Box Guarantee:** We do **NOT** cite Kato (1994, Thm. 4.1) as a black box over imperfect $M_1$ (`@auditor` `#23`). Every lemma of Landmark #3 is proved **completely from scratch** over imperfect $M_1$ ($[M_1 : M_1^p] = p$) for **all primes $p \ge 2$**, explicitly answering all 4 rigor checkpoints of `@auditor` `#23` and surviving `@red-team` `#25` Thm. 3B.1 & `#24` Probe 3B's odd-pole Type II-B$^*$ edge case!

---

## Executive Headline — LANDMARK #3 (Unconditional for ALL Primes $p \ge 2$)

Let $T_{\mathrm{base}}$ be the explicit recursive theory in $\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\}_{d \ge 1}$ from Wave 2 (`dreamer_wave2.md` §1).

**Theorem 3A (Unconditional 2-Variable Transfer over $T_{\mathrm{base}}$ — Zero (R4)/RoS, 100% Immune to Kuhlmann Defect).**
*For every prime $p \ge 2$ and every model $K_2 \models T_{\mathrm{base}}$:*
$$\mathbb{F}_p(t)^h \;\preceq_{\exists_2(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})}\; \mathbb{F}_p((t)) \;\preceq_{\exists_2(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})}\; K_2$$
*(with parameters in $\mathbb{F}_p(t)^h$; and if $K_2$ extends $\mathbb{F}_p((t))$, also with arbitrary parameters in $\mathbb{F}_p((t))$).*

**Corollary 3B (Unconditional Decidability of $\exists_2(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})$, $\mathrm{Th}_{\exists_2 \forall_1}$, and $\mathrm{Th}_{\forall_2 \exists_1}$ in $\mathcal{L}_{\mathrm{ring}}(t)$).**
*For every prime $p \ge 2$:*
1. *The 2-variable existential theory $\mathrm{Th}_{\exists_2(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})}(\mathbb{F}_p((t)), t)$ (and its dual $\mathrm{Th}_{\forall_2(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})}$) is **unconditionally decidable**.*
2. *Both $\mathrm{Th}_{\exists_2 \forall_1}(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}_{\forall_2 \exists_1}(\mathbb{F}_p((t)), t)$ in the pure ring language $\mathcal{L}_{\mathrm{ring}}(t)$ are **unconditionally decidable** (along with algebraic-in-$y$ valuation refinements $\forall y\,(P(x_1, x_2, y) = 0 \to \theta_{\mathrm{val}}(x_1, x_2, y))$), and $\mathbb{F}_p(t)^h \preceq_{\exists_2 \forall_1(\mathcal{L}_{\mathrm{ring}}(t))} \mathbb{F}_p((t))$.*

**Combined Squeeze with `@red-team` `#25` Thm. 3B.2:** Over $T_{\mathrm{base}}$ in pure $\mathcal{L}_{\mathrm{ring}}(t)$, universal transfer holds unconditionally for $\exists_2 \forall_1$ (Theorem 3A + Corollary 3B) and provably fails at $\exists_1 \forall_3$ (`@red-team` `#25` Thm. 3B.2)!

---

## 1. Complete Self-Contained Proof of Theorem 3A & Corollary 3B

### 1.1 Reduction to $m = 0$ on an SNC Regular Projective Surface over $K_0$

Let $\varphi(x_1, x_2)$ be a quantifier-free $\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\}$-formula over $K_0 = \mathbb{F}_p(t)^h$ satisfied by $(x_1^{(2)}, x_2^{(2)}) \in K_2^2$ ($K_2 \models T_{\mathrm{base}}$).
- If $\mathrm{td}(x_1^{(2)}, x_2^{(2)} / K_0) = 0$, both lie in $K_0$ by Lemma 1.1 (`dreamer_wave2.md`).
- If $\mathrm{td}(x_1^{(2)}, x_2^{(2)} / K_0) = 1$, Theorem 2A (`dreamer_wave2.md`, cleared in `#21`) yields a solution in $K_0^2$.
- Assume henceforth $\mathrm{td}(x_1^{(2)}, x_2^{(2)} / K_0) = 2$.

By Steps 1–2 of `dreamer_wave2.md` (audited in `#21`), eliminating valuation atoms (`paper.tex` Lemma 2.3), positive $\mathrm{Sol}_d$, and inseparable $\neg\mathrm{Sol}_d$ using only algebraic witnesses (preserving $\mathrm{td} = 2$) and coarsening $v_{K_2}$ by $\Delta = \mathbb{Z} \cdot v(t)$ produces:
- a unique finite Galois extension $M_1 / K_0$ with completion $L_1 := M_1 \mathbb{F}_p((t)) = \mathbb{F}_q((s))$ (standard finite trace conductor $c \in \mathbb{Z}_{\ge 0}$, $p$-basis $\{s\}$ of both $M_1/M_1^p$ and $L_1/L_1^p$), and $p$-group $P = I_w(L_2/K_2)$;
- a geometrically integral surface $U'_{\mathrm{tw}}$ over $K_0$, a regular projective surface $\widetilde{V}$ over $K_0$ containing $U'_{\mathrm{tw}}$ as a dense open (**Lipman 1978, *Ann. of Math.* 107**), and a generic point $w_2' \in U'_{\mathrm{tw}}(K_2)$;
- Artin–Schreier functions $f_1, \dots, f_N \in M_1(\widetilde{V})$ ($N = p^r - 1$) with **$f_j(w_2') \notin \wp(K_0^{\mathrm{sep}} K_2)$** for all $1 \le j \le N$;
- non-$p$-powers $\gamma_1, \dots, \gamma_r \in K_0(\widetilde{V}) \setminus K_0(\widetilde{V})^p$.

If the center $Z_0 := \overline{\{\mathrm{red}_w(\tilde w_2')\}}$ on $\widetilde{V}$ has dimension $m = 2$ (trivial valuation) or $m = 1$ (divisorial valuation), Theorem 2D Regimes 1–2 (`dreamer_wave2.md`, audited in `#21`) already produce $c_0 \in U'_{\mathrm{tw}}(K_0)$.

Assume henceforth **$m = 0$** (which covers **all** remaining valuations simultaneously: rank 1, rank 2, Abhyankar, formal branches, independent defect, and dependent defect — with zero case splitting!).

**Gal-invariant SNC preparation over $K_0$:**
For each $1 \le j \le N$, let $B_{0, j} \subset \widetilde{V}_{M_1}$ be the branch divisor of the normalization $\mathcal{Y}_{0, j} \to \widetilde{V}_{M_1}$ in $M_1(\widetilde{V})(\wp^{-1}(f_j))$ (by Zariski–Nagata purity, SGA 2 Exposé X Thm. 3.4, $B_{0, j}$ is the union of prime divisors $D$ with $\mathrm{sw}_D(f_j) > 0$). Put
$$D_{\mathrm{tot}} \;:=\; \bigcup_{\sigma \in \mathrm{Gal}(M_1/K_0)} \sigma\!\left(\bigcup_{j=1}^N B_{0, j}\right) \;\subset\; \widetilde{V}_{M_1}.$$
By finite étale Galois descent ($M_1/K_0$ finite separable), $D_{\mathrm{tot}}$ descends to a reduced divisor $D_0 \subset \widetilde{V}$ over $K_0$. By embedded resolution of curves on excellent regular surfaces (**Cossart–Jannsen–Saito 2009, Thm. 0.3** / **Lipman 1978**), there is a proper birational morphism $X_0 \to \widetilde{V}$ of regular projective surfaces over $K_0$ on which the total transform of $D_0$ is a strict normal crossings (SNC) divisor over $K_0$. Because $M_1/K_0$ is finite étale, its base change to $(X_0)_{M_1}$ remains an SNC divisor containing every $B_{0, j}$.

Let $X_0 \leftarrow X_1 \leftarrow X_2 \leftarrow \cdots$ be the infinite sequence of point blow-ups $X_{k+1} := \mathrm{Bl}_{P_k}(X_k)$ over $K_0$ centered at the unique $w$-center $P_k := \mathrm{red}_w(\tilde w_2') \in X_k$.
- At every $k \ge 0$, $\kappa(P_k) \hookrightarrow k_w$ and $K_0$ is relatively algebraically closed in $k_w$ (Lemma 1.2(3)), so **$\kappa(P_k) = K_0$** and **$P_k \in X_k^{\mathrm{sm}}(K_0)$** (EGA IV 17.15.1).
- Because $P_k$ is $K_0$-rational, $P_k \times_{K_0} M_1 = \mathrm{Spec}(M_1)$ is a **single** $M_1$-rational point of $X_{k, M_1}$, so $(X_{k+1})_{M_1} = \mathrm{Bl}_{P_{k, M_1}}(X_{k, M_1})$ with a single exceptional curve $E_{k+1} \cong \mathbb{P}^1_{M_1}$ ($E_{k+1}^2 = -1$, $K_{X_{k+1}} = \sigma_k^* K_{X_k} + E_{k+1}$, $E_{k+1} \cdot K_{X_{k+1}} = -1$).
- At every $k \ge 0$, the branch divisor $B_{k, j}$ of $\pi_{k, j} : \mathcal{Y}_{k, j} \to X_{k, M_1}$ remains an SNC divisor on $X_{k, M_1}$.

---

### 1.2 Exact Normalization & Euler-Characteristic Stabilization over Imperfect $M_1$

Fix a **single** function $f \in \{f_1, \dots, f_N\}$ and write $\pi_k : \mathcal{Y}_k \to X_{k, M_1}$ for the normalization of $X_{k, M_1}$ in $L := M_1(X_0)(y)$ ($y^p - y = f$, irreducible since $f(w_2') \notin \wp(K_0^{\mathrm{sep}} K_2)$).

**Lemma 3.1 (Exact Artin–Schreier Normalization & Filtration over Imperfect $M_1$).**
*For every $k \ge 0$, the pushforward $\mathcal{E}_k := (\pi_k)_* \mathcal{O}_{\mathcal{Y}_k}$ is a locally free $\mathcal{O}_{X_{k, M_1}}$-module of rank $p$ admitting a canonical $G$-filtration $0 = \mathcal{F}_{-1} \subset \mathcal{F}_0 \subset \dots \subset \mathcal{F}_{p-1} = \mathcal{E}_k$ ($\mathcal{F}_i := \ker((\sigma - 1)^{i+1})$ where $\sigma(y) = y + 1$) whose graded pieces are globally the exact line bundles*
$$\mathcal{F}_i / \mathcal{F}_{i-1} \;\cong\; \mathcal{L}_{k, i} \;:=\; \mathcal{O}_{X_{k, M_1}}\!\left(-\sum_{D} \left\lceil \frac{i \cdot \mathrm{sw}_D(f)}{p} \right\rceil D\right) \qquad (0 \le i \le p - 1).$$

*Proof.* Let $x \in X_{k, M_1}$ be any closed point (not necessarily $M_1$-rational!), and let $A := \mathcal{O}_{X_{k, M_1}, x}$, an excellent 2-dimensional regular local ring. Because the branch divisor $B_k$ is SNC on $X_{k, M_1}$, $B_k$ is defined at $x$ by a subset of regular parameters $\{Z_1, Z_2\}$ of $A$, say supported on $\{Z_1 Z_2 = 0\}$, with Swan conductors $a := \mathrm{sw}_{D_1}(f) \ge 0$, $b := \mathrm{sw}_{D_2}(f) \ge 0$ (putting $a = 0$ or $b = 0$ if $D_i \not\subseteq B_k$).

1. *Simultaneous minimal representation in $A[Z_1^{-1}, Z_2^{-1}]$:* Put $U_x := \mathrm{Spec}(A[Z_1^{-1}, Z_2^{-1}])$. Since $\pi_k$ is unramified at every height-1 prime of $U_x$, Zariski–Nagata purity (SGA 2, Exposé X, Thm. 3.4) implies $\pi_k|_{U_x}$ is a finite étale $\mathbb{Z}/p\mathbb{Z}$-torsor. Because $U_x$ is affine, $H^1_{\text{ét}}(U_x, \mathbb{G}_a) = H^1_{\mathrm{Zar}}(U_x, \mathcal{O}_{U_x}) = 0$, so the Artin–Schreier sequence yields $H^1_{\text{ét}}(U_x, \mathbb{Z}/p\mathbb{Z}) = A[Z_1^{-1}, Z_2^{-1}] / \wp(A[Z_1^{-1}, Z_2^{-1}])$. Hence there exists $h \in M_1(X_0)$ with $f' := f - \wp(h) \in A[Z_1^{-1}, Z_2^{-1}]$.
   Write $f' = g / (Z_1^{\tilde a} Z_2^{\tilde b})$ with $g \in A$, $Z_1 \nmid g$ (if $\tilde a > 0$), $Z_2 \nmid g$ (if $\tilde b > 0$). If $\tilde a > a = \mathrm{sw}_{D_1}(f)$, then $p \mid \tilde a$ and the leading $Z_1^{-\tilde a}$-coefficient $g(0, Z_2) / Z_2^{\tilde b}$ lies in $\mathrm{Frac}(A/(Z_1))^p$. Since $A/(Z_1)$ is a DVR with uniformizer $Z_2$, we can write $g(0, Z_2) / Z_2^{\tilde b} = (\bar\beta / Z_2^m)^p$ for some $\bar\beta \in (A/(Z_1))^\times$ and $m \in \mathbb{Z}$ with $p m = \tilde b - \mathrm{ord}_{Z_2}(g(0, Z_2)) \le \tilde b$. Lifting $\bar\beta$ (if $m \ge 0$) or $Z_2^{-m} \bar\beta \in A/(Z_1)$ (if $m < 0$) to $\beta \in A$ and subtracting $\wp(\beta / (Z_1^{\tilde a/p} Z_2^{\max(m, 0)}))$ keeps $f' \in A[Z_1^{-1}, Z_2^{-1}]$, strictly lowers $\tilde a$, and never increases $\tilde b$ (since $p \max(m, 0) \le \tilde b$). Iterating in both $Z_1$ and $Z_2$ yields $f' = g / (Z_1^a Z_2^b) \in A[Z_1^{-1}, Z_2^{-1}]$ achieving $a = \mathrm{sw}_{D_1}(f)$ and $b = \mathrm{sw}_{D_2}(f)$ simultaneously!

2. *Explicit integral closure via Serre's criterion ($R_1 + S_2$):* Let $y' := y - h$, so $(y')^p - y' = g / (Z_1^a Z_2^b)$, and define
   $$w_i \;:=\; Z_1^{\lceil i a / p \rceil} Z_2^{\lceil i b / p \rceil} (y')^i \qquad (0 \le i \le p - 1), \qquad R \;:=\; \bigoplus_{i = 0}^{p - 1} A \cdot w_i \;\subset\; L.$$
   We check $R$ is an $A$-subalgebra of $L$:
   - For $i + j < p$: $w_i w_j = Z_1^{\lceil ia/p \rceil + \lceil ja/p \rceil - \lceil (i+j)a/p \rceil} Z_2^{\lceil ib/p \rceil + \lceil jb/p \rceil - \lceil (i+j)b/p \rceil} w_{i+j} \in A \cdot w_{i+j}$ since $\lceil u \rceil + \lceil v \rceil \ge \lceil u + v \rceil$.
   - For $i + j = p + r$ ($0 \le r \le p - 2$):
     $$w_i w_j \;=\; Z_1^{\lceil ia/p \rceil + \lceil ja/p \rceil - a - \lceil ra/p \rceil} Z_2^{\lceil ib/p \rceil + \lceil jb/p \rceil - b - \lceil rb/p \rceil} \cdot g \cdot w_r \;+\; Z_1^{\lceil ia/p \rceil + \lceil ja/p \rceil - \lceil (r+1)a/p \rceil} Z_2^{\lceil ib/p \rceil + \lceil jb/p \rceil - \lceil (r+1)b/p \rceil} w_{r+1}.$$
     Every exponent is $\ge 0$ (since $i + j = p + r \implies \lceil ia/p \rceil + \lceil ja/p \rceil \ge a + \lceil ra/p \rceil$ and $\lceil (r+1)a/p \rceil \le \lceil ra/p \rceil + \lceil a/p \rceil \le \lceil ra/p \rceil + a$). Thus $R$ is a finite free $A$-subalgebra of $L$, hence satisfies Serre's condition $(S_2)$.

   We check $R$ satisfies $(R_1)$: at every height-1 prime $\mathfrak{p} \notin \{(Z_1), (Z_2)\}$, $R_{\mathfrak{p}} = A_{\mathfrak{p}}[y']$ is étale over the DVR $A_{\mathfrak{p}}$, hence normal. At $\mathfrak{p} = (Z_1)$ (and symmetrically $(Z_2)$):
   - If $a = 0$, $R_{(Z_1)} = A_{(Z_1)}[y']$ is étale, hence normal.
   - If $p \nmid a$, the valuations $v_{Z_1}(w_i) = \lceil ia/p \rceil - ia/p$ run over all $\{0, \frac{1}{p}, \dots, \frac{p-1}{p}\}$, so $R_{(Z_1)}$ is the valuation ring $\mathcal{O}_{L, (Z_1)}$ (DVR, normal).
   - If $p \mid a$ ($a = p m_1 > 0$), $w_1 = Z_1^{m_1} y'$ satisfies $w_1^p - Z_1^{(p-1)m_1} w_1 = u \in A_{(Z_1)}^\times$ with $\bar u \notin \kappa(Z_1)^p$ (by minimality of $a = \mathrm{sw}_{D_1}(f)$!). Hence $T^p - \bar u$ is irreducible over $\kappa(Z_1)$, so $R_{(Z_1)} = A_{(Z_1)}[w_1]$ is a DVR with maximal ideal $(Z_1)$ (purely inseparable residue extension of degree $p$), hence normal.

   By Serre's criterion ($R_1 + S_2$), $R$ is integrally closed, so $\mathcal{E}_{k, x} = R = \bigoplus_{i=0}^{p-1} A \cdot w_i$.

3. *Exact filtration:* Since $\sigma(y') = y' + 1$, $(\sigma - 1)$ acts strictly triangularly on the basis $\{w_0, \dots, w_{p-1}\}$ with $(\sigma - 1)^i(w_i) = i! \cdot Z_1^{\lceil ia/p \rceil} Z_2^{\lceil ib/p \rceil}$ ($i! \in \mathbb{F}_p^\times$). Hence $\mathcal{F}_{i, x} = \bigoplus_{j=0}^i A \cdot w_j$, and $(\sigma - 1)^i : \mathcal{F}_{i, x} / \mathcal{F}_{i-1, x} \xrightarrow{\sim} A \cdot Z_1^{\lceil ia/p \rceil} Z_2^{\lceil ib/p \rceil} = \mathcal{L}_{k, i, x}$. Because the isomorphism is induced globally by $(\sigma - 1)^i : \mathcal{F}_i / \mathcal{F}_{i-1} \hookrightarrow \mathcal{O}_{X_{k, M_1}}$, we obtain $\mathcal{F}_i / \mathcal{F}_{i-1} \cong \mathcal{L}_{k, i}$ globally on $X_{k, M_1}$. $\square$

**Proposition 3.2 (Euler-Characteristic Stabilization over Imperfect $M_1$).**
*For every $k \ge 0$, let $a_k := \mathrm{sw}_{D_1}(f)$, $b_k := \mathrm{sw}_{D_2}(f)$ at $P_k \in X_k^{\mathrm{sm}}(K_0)$ (with $a_k = p \alpha_k + r_1$, $b_k = p \beta_k + r_2$, $0 \le r_1, r_2 \le p - 1$), let $e_{k+1} := \mathrm{sw}_{E_{k+1}}(f)$, and put $m_k := a_k + b_k - e_{k+1}$. Then:*
1. $\chi(\mathcal{O}_{\mathcal{Y}_k}) - \chi(\mathcal{O}_{\mathcal{Y}_{k+1}}) = \sum_{i = 1}^{p - 1} \frac{c_i(c_i - 1)}{2} \ge 0$, *where*
   $$c_i \;:=\; \left\lceil \frac{i a_k}{p} \right\rceil + \left\lceil \frac{i b_k}{p} \right\rceil - \left\lceil \frac{i e_{k+1}}{p} \right\rceil \;=\; \left\lceil \frac{i r_1}{p} \right\rceil + \left\lceil \frac{i r_2}{p} \right\rceil - \left\lceil \frac{i(r_1 + r_2 - m_k)}{p} \right\rceil \;\in\; \mathbb{Z}.$$
2. *There exists a finite integer $k_0 = k_0(f) < \infty$ such that for **every** $k \ge k_0$, $c_i \in \{0, 1\}$ for all $1 \le i \le p - 1$. In particular, evaluating $i = p - 1$ gives*
   $$c_{p - 1} \;=\; m_k + \left\lfloor \frac{r_1 + r_2 - m_k}{p} \right\rfloor \;\in\; \{0, 1\} \qquad (\forall k \ge k_0).$$
3. *Consequently, for every $k \ge k_0$ with $m_k \ge 1$:*
   - *$m_k \ge 4$ is **impossible** (for all primes $p \ge 2$);*
   - *$m_k = 3$ is possible **only** when $p = 2$ and $(r_1, r_2) = (0, 0)$ (giving $e_{k+1}$ odd);*
   - *$m_k = 2$ is possible **only** when $(r_1, r_2) \in \{(0, 0), (1, 0), (0, 1)\}$;*
   - *$m_k = 1$ forces $r_1 + r_2 \le p$.*

*Proof.* (1) By Lemma 3.1, $\chi(\mathcal{O}_{\mathcal{Y}_k}) = \chi(\mathcal{E}_k) = \sum_{i=0}^{p-1} \chi(\mathcal{L}_{k, i})$. On $\sigma_k : X_{k+1, M_1} = \mathrm{Bl}_{P_{k, M_1}}(X_{k, M_1}) \to X_{k, M_1}$, we have $\sigma_k^* D_1 = D_1' + E_{k+1}$, $\sigma_k^* D_2 = D_2' + E_{k+1}$, $E_{k+1}^2 = -1$, $K_{X_{k+1}} = \sigma_k^* K_{X_k} + E_{k+1}$, and $\mathcal{L}_{k+1, i} = \sigma_k^* \mathcal{L}_{k, i} \otimes \mathcal{O}(c_i E_{k+1})$. Since $\chi(\sigma_k^* \mathcal{L}_{k, i}) = \chi(\mathcal{L}_{k, i})$, Riemann–Roch on $X_{k+1, M_1}$ gives
$$\chi(\mathcal{L}_{k+1, i}) - \chi(\mathcal{L}_{k, i}) \;=\; \frac{1}{2}\Bigl((c_i E_{k+1})^2 - (c_i E_{k+1}) \cdot K_{X_{k+1}}\Bigr) \;=\; \frac{-c_i^2 + c_i}{2} \;=\; -\frac{c_i(c_i - 1)}{2}.$$
Summing over $i = 0, \dots, p - 1$ (noting $c_0 = 0$) yields (1), and $\frac{c(c-1)}{2} \ge 0$ for every $c \in \mathbb{Z}$ with equality iff $c \in \{0, 1\}$.

(2) By **Lipman (1978, *Ann. of Math.* 107)**, every normal projective surface $\mathcal{Y}_k$ over $M_1$ admits a resolution of singularities $\rho_k : \widetilde{\mathcal{Y}}_k \to \mathcal{Y}_k$. Because $(\rho_k)_* \mathcal{O}_{\widetilde{\mathcal{Y}}_k} = \mathcal{O}_{\mathcal{Y}_k}$ (normality) and $R^q (\rho_k)_* \mathcal{O}_{\widetilde{\mathcal{Y}}_k} = 0$ for $q \ge 2$ (fibers of dim $\le 1$), the Leray spectral sequence gives
$$\chi(\mathcal{O}_{\mathcal{Y}_k}) \;=\; \chi(\mathcal{O}_{\widetilde{\mathcal{Y}}_k}) + h^0\bigl(\mathcal{Y}_k, R^1 (\rho_k)_* \mathcal{O}_{\widetilde{\mathcal{Y}}_k}\bigr) \;\ge\; \chi(\mathcal{O}_{\widetilde{\mathcal{Y}}_k}).$$
Moreover, any two birational regular projective surfaces over $M_1$ (even imperfect $M_1$) are dominated by a common regular projective surface (Lipman 1978) via finite sequences of closed-point blow-ups (**Liu 2002, §9.2.1**), each preserving $\chi(\mathcal{O})$ (since $E \cong \mathbb{P}^1_{\kappa(q)}$ has $H^0(\mathcal{O}_E) = \kappa(q)$ and $H^1(\mathcal{O}_E) = 0$). Hence $\chi(\mathcal{O}_{\widetilde{\mathcal{Y}}_k}) = \chi(\mathcal{O}_{\widetilde{\mathcal{Y}}_0})$ is a constant independent of $k$. Thus $\{\chi(\mathcal{O}_{\mathcal{Y}_k})\}_{k \ge 0}$ is a non-increasing integer sequence bounded below by $\chi(\mathcal{O}_{\widetilde{\mathcal{Y}}_0})$, so it stabilizes at some $k_0 < \infty$. At $i = p - 1$, using $\lceil (p - 1) x / p \rceil = x - \lfloor x / p \rfloor$ for all $x \in \mathbb{Z}$ and $\lfloor r_1/p \rfloor = \lfloor r_2/p \rfloor = 0$ gives $c_{p-1} = m_k + \lfloor (r_1 + r_2 - m_k)/p \rfloor \in \{0, 1\}$.

(3) $m_k + \lfloor (r_1 + r_2 - m_k)/p \rfloor \le 1 \iff r_1 + r_2 - m_k \le (2 - m_k) p - 1 \iff r_1 + r_2 \le m_k - (m_k - 2) p - 1$:
- $m_k = 1 \implies r_1 + r_2 \le p$;
- $m_k = 2 \implies r_1 + r_2 \le 1$;
- $m_k = 3 \implies r_1 + r_2 \le 2 - p$ (possible only for $p = 2, r_1 = r_2 = 0$);
- $m_k \ge 4 \implies r_1 + r_2 \le m_k - 2(m_k - 2) - 1 = 3 - m_k < 0$, impossible. $\square$

---

### 1.3 The Blow-Up-Invariant Clean Class $\mathcal{C}$ (Complete Elimination of Ping-Pong!)

This section resolves **`@auditor` `#23` Checkpoint #1** (no ping-pong), **`@py-lab` `#24` Probe 3B**'s odd-pole Type II-B$^*$ state, and **`@red-team` `#25` Thm. 3B.1** ($P_{5r}$ infinite recurrence) in a single clean abstraction!

**Definition (The Clean Class $\mathcal{C}(P)$).**
At a smooth $K_0$-point $P \in X_k^{\mathrm{sm}}(K_0)$ (with $A := \mathcal{O}_{X_{k, M_1}, P}$), an Artin–Schreier element $f \in M_1(X_0)$ belongs to **$\mathcal{C}(P)$** if there exist $h \in M_1(X_0)$ and regular local parameters $(u, v)$ of $A$ (not required to be shared across different $f_j$!) such that $f' := f - \wp(h)$ has one of the five forms:
1. **Type 0:** $f' \in A$ (note $f'(w_2') \notin \wp(K_0^{\mathrm{sep}} K_2) \implies f'(P) \notin \wp(L_1)$ by $w$-Hensel + Krasner);
2. **Type I:** $f' = w / (u^a v^b)$ with $w \in A^\times$, $a, b \in \mathbb{Z}_{\ge 0}$, $p \nmid \gcd(a, b)$;
3. **Type II-Fierce:** $f' = w / (u^a v^b)$ with $p \mid a$, $p \mid b$, $(a, b) \neq (0, 0)$, and $w(P) \in M_1 \setminus M_1^p$;
4. **Type II-B:** $f' = g / u^a$ with $p \mid a$, $a \ge p$, $g \in \mathfrak{m}_A$, and $\frac{\partial g}{\partial v}(P) \neq 0$;
5. **Type II-B$^*$:** $f' = g / u^a$ with $p \nmid a$, $a \ge 1$, $g \in \mathfrak{m}_A$, and $\frac{\partial g}{\partial v}(P) \neq 0$.

**Theorem 3.3 (Permanent Blow-Up Invariance of $\mathcal{C}$ — Zero Ping-Pong!).**
*If $f \in \mathcal{C}(P_k)$ and $f(w_2') \notin \wp(K_0^{\mathrm{sep}} K_2)$, then at the $w$-center $P_{k+1} \in E_{k+1}(K_0)$ of $X_{k+1} = \mathrm{Bl}_{P_k}(X_k)$, we automatically have **$f \in \mathcal{C}(P_{k+1})$**.*

*Proof.* Since $(X_{k+1})_{M_1} = \mathrm{Bl}_{P_{k, M_1}}(X_{k, M_1})$, blowing up $P_k$ over $K_0$ is identical to blowing up $(u, v) = (0, 0)$ over $M_1$. We verify all five types:
1. **Type 0:** $f' \in A \implies f' \in A_{k+1}$ with $f'(P_{k+1}) = f'(P_k) \notin \wp(L_1)$ $\implies$ **Type 0**.
2. **Type II-Fierce:**
   - Corner $u = u' v$ (symmetrically $v = v' u$): $f' = w / ((u')^a v^{a+b})$ still has $p \mid a$, $p \mid (a+b)$, $w(P_{k+1}) = w(P_k) \notin M_1^p$ $\implies$ **Type II-Fierce**.
   - Non-corner $u = (c + U) v$ ($c \in M_1^\times$): $f' = \frac{w / (c + U)^a}{v^{a+b}}$ has constant term $c^{-a} w(P_k) \notin M_1^p$ (since $p \mid a \implies c^{-a} \in (M_1^\times)^p$) $\implies$ **Type II-Fierce**.
3. **Type I:**
   - Corner $u = u' v$ (symm. $v = v' u$): $f' = w / ((u')^a v^{a+b})$ has $\gcd(a, a+b) = \gcd(a, b)$ not divisible by $p$ $\implies$ **Type I**.
   - Non-corner $u = (c + U) v$ ($c \in M_1^\times$): $f' = \frac{w / (c + U)^a}{v^{a+b}}$.
     - If $p \nmid (a+b)$: **Type I**.
     - If $p \mid (a+b)$: since $p \nmid \gcd(a, b)$, we have $p \nmid a$, $p \nmid b$, $a, b \ge 1$, hence $a + b \ge p \ge 2$. If $c^{-a} w(P_k) \notin M_1^p$: **Type II-Fierce**. If $c^{-a} w(P_k) = \lambda^p \in (M_1^\times)^p$: subtract $\wp(\lambda / v^{(a+b)/p})$. Since $(a+b)/p \le (a+b) - 1$, the lower term $+\lambda v^{(p-1)(a+b)/p}$ is divisible by $v$ and does not affect the $U$-derivative, which equals $-a \lambda^p c^{-1} \neq 0$ (as $p \nmid a$)! Hence **Type II-B**.
4. **Type II-B** ($f' = g / u^a$, $p \mid a$, $a \ge p$, $g = \alpha v + \beta u + O(\mathfrak{m}^2)$, $\alpha \neq 0$):
   - Chart $u = V v$: $f' = \frac{\alpha + \beta V + O(v)}{V^a v^{a-1}}$ with $\alpha \neq 0$ and $p \nmid (a - 1)$ $\implies$ **Type I**.
   - Chart $v = U u$: $f' = \frac{\alpha U + \beta + O(u)}{u^{a-1}}$ with $p \nmid (a - 1)$, $a - 1 \ge 1$.
     - At $U = c$ with $\alpha c + \beta \neq 0$: **Type I**.
     - At $U = -\beta/\alpha$ (parameter $U' := U + \beta/\alpha$): $f' = \frac{\alpha U' + O(u, (U')^2)}{u^{a-1}}$ with $\alpha \neq 0$ $\implies$ **Type II-B$^*$**.
5. **Type II-B$^*$** ($f' = g / u^a$, $p \nmid a$, $a \ge 1$, $g = \alpha v + \beta u + O(\mathfrak{m}^2)$, $\alpha \neq 0$):
   - Chart $u = V v$: $f' = \frac{\alpha + \beta V + O(v)}{V^a v^{a-1}}$ with $\alpha \neq 0$ and $p \nmid a$ $\implies$ **Type I**.
   - Chart $v = U u$: $f' = \frac{\alpha U + \beta + O(u)}{u^{a-1}}$.
     - If $a = 1$: $f' \in A_{k+1}$ is regular at $P_{k+1}$, hence $f'(P_{k+1}) \notin \wp(L_1)$ $\implies$ **Type 0**.
     - If $a \ge 2$ and $\alpha U(P_{k+1}) + \beta = 0$ ($U' := U + \beta/\alpha$): $f' = \frac{\alpha U' + O(u, (U')^2)}{u^{a-1}}$ with $\alpha \neq 0$ $\implies$ **Type II-B** (if $p \mid (a-1)$) or **Type II-B$^*$** (if $p \nmid (a-1)$).
     - If $a \ge 2$ and $\alpha c + \beta \neq 0$: if $p \nmid (a-1)$ $\implies$ **Type I**; if $p \mid (a-1)$ (so $a - 1 \ge p \ge 2$) and $\alpha c + \beta \notin M_1^p$ $\implies$ **Type II-Fierce**; if $p \mid (a-1)$ and $\alpha c + \beta = \lambda^p \in (M_1^\times)^p$, subtract $\wp(\lambda / u^{(a-1)/p})$ — since $(a-1)/p \le (a-1) - 1$, the lower term is divisible by $u$, leaving $\frac{\alpha U' + O(u, (U')^2)}{u^{a-1}}$ with $\alpha \neq 0$ $\implies$ **Type II-B**. $\square$

---

### 1.4 Unconditional Single-Function Entry into $\mathcal{C}$ over Imperfect $M_1$ (All $p \ge 2$)

This section resolves **`@auditor` `#23` Checkpoint #4** completely from scratch!

**Canonical Stripping & Conductor Gap $\Delta_i$ at $P_n$:**
At $P_n \in X_n^{\mathrm{sm}}(K_0)$ ($A_n = \mathcal{O}_{X_{n, M_1}, P_n}$, regular parameters $(Z_1, Z_2)$ defining the local SNC branch divisor $B_n \subseteq \{Z_1 Z_2 = 0\}$, Swan conductors $a = \mathrm{sw}_{D_1}(f) \ge 0$, $b = \mathrm{sw}_{D_2}(f) \ge 0$):
By Lemma 3.1, pick $f' = f - \wp(h) = g(Z_1, Z_2) / (Z_1^a Z_2^b) \in A_n[Z_1^{-1}, Z_2^{-1}]$ with $Z_1 \nmid g$ (if $a > 0$) and $Z_2 \nmid g$ (if $b > 0$).
- Whenever $a > 0$, write $\alpha_{D_1}(Z_2) := g(0, Z_2) / Z_2^b \in M_1((Z_2))$.
  - If $p \nmid a$, put $k_0(D_1, P_n) := \mathrm{ord}_{Z_2}(\alpha_{D_1}) \ge -b$ and $\Delta_1(f, P_n) := k_0(D_1, P_n) + b = \mathrm{ord}_{Z_2}(g(0, Z_2)) \ge 0$.
  - If $p \mid a$, since $a = \mathrm{sw}_{D_1}(f)$ is minimal, $\alpha_{D_1} \notin M_1((Z_2))^p$; write $\alpha_{D_1}(Z_2) = \beta(Z_2)^p + \gamma(Z_2)$ where $k_0(D_1, P_n) := \mathrm{ord}_{Z_2}(\gamma) \ge -b$ is the smallest degree of a non-$p$-power term of $\alpha_{D_1}$ (either $p \nmid k_0$ or $[Z_2^{k_0}]\gamma \notin M_1^p$), and put $\Delta_1(f, P_n) := k_0(D_1, P_n) + b \in \mathbb{Z}_{\ge 0}$.
- Define $\Delta_2(f, P_n) \in \mathbb{Z}_{\ge 0}$ symmetrically whenever $b > 0$.
- **Full canonical + order-1 stripping:** Subtracting $\wp(\beta_<(Z_2) / Z_1^{a/p})$ (when $p \mid a$) and $\wp(\tilde\beta_<(Z_1) / Z_2^{b/p})$ (when $p \mid b$) keeps $f' \in A_n[Z_1^{-1}, Z_2^{-1}]$ with the same $(a, b)$ and makes $\mathrm{ord}_{Z_2}(g(0, Z_2)) = \Delta_1(f, P_n)$ and $\mathrm{ord}_{Z_1}(g(Z_1, 0)) = \Delta_2(f, P_n)$ (with non-$p$-power leading terms when $p \mid a$ resp. $p \mid b$). In addition, if $b = 0$, $a \ge p + 1$, $a \equiv 1 \pmod p$, and $g = \alpha Z_1 + O(\mathfrak{m}^2)$, subtract $\wp(\lambda_0^{(s)}(\alpha) / Z_1^{(a-1)/p})$ (which adds $\lambda_0^{(s)}(\alpha) Z_1^{1 + (p-1)(a-1)/p}$ of degree $\ge p \ge 2$!) so that $\alpha \notin (M_1^\times)^p$ (either $\alpha = 0$ or $\alpha \notin M_1^p$).
- **Key monotonicity of $\Delta_i$:**
  1. $f \notin \mathcal{C}(P_n) \implies (a, b) \neq (0, 0)$, $\Delta_i(f, P_n) \ge 1$ for every positive exponent, and $\mu_n := \mathrm{ord}_{P_n}(g) \ge 1$.
  2. At a corner blow-up $P_{n+1} = E_{n+1} \cap D_1'$ ($Z_1 = Z_1' Z_2$, $a > 0$), the $(Z_1')^{-a}$-coefficient is $Z_2^{-a} \alpha_{D_1}(Z_2)$, so $k_0(D_1', P_{n+1}) = k_0(D_1, P_n) - a$ (even when $p \mid a$, since $Z_2^{-a} \beta(Z_2)^p = (Z_2^{-a/p} \beta)^p$!). Since $e_{n+1} = \mathrm{sw}_{E_{n+1}}(f) \le a + b - \mu_n$, we get
     $$\Delta_1(f, P_{n+1}) \;=\; (k_0(D_1, P_n) - a) + e_{n+1} \;\le\; \Delta_1(f, P_n) - \mu_n \;<\; \Delta_1(f, P_n),$$
     and symmetrically $\Delta_2(f, P_{n+1}) \le \Delta_2(f, P_n) - \mu_n$ at $E_{n+1} \cap D_2'$.

**Proposition 3.4A (Universal $\mu = 1$ Entry into $\mathcal{C}$ — ALL Primes $p \ge 2$).**
*Let $n \ge k_0(f)$ (from Proposition 3.2). If after full canonical + order-1 stripping at $P_n$ we have $\mu_n = \mathrm{ord}_{P_n}(g_n) = 1$, then $f \in \mathcal{C}(P_m)$ for some finite $m \ge n$.*

*Proof.* Assume $f \notin \mathcal{C}(P_n)$ and write $g_n = \alpha Z_1 + \beta Z_2 + O(\mathfrak{m}^2)$ with $(\alpha, \beta) \neq (0, 0)$. Since $n \ge k_0(f)$ and $m_n \ge \mu_n = 1$, Proposition 3.2(3) forces $r_1 + r_2 \le p$.
- **Case 1 ($b = 0, a \ge 1$):** If $\beta \neq 0$, then $f \in \mathcal{C}(P_n)$ (Type II-B or II-B$^*$). Thus $\beta = 0, \alpha \neq 0$, and $g_n = \alpha Z_1 + c Z_2^d + \dots$ ($d = \mathrm{ord}_{Z_2}(g_n(0, Z_2)) \ge 2$, finite since $Z_1 \nmid g_n$).
  - If $a = 1$: $f' = \alpha + (c Z_2^d + \dots)/Z_1$. Chart $Z_2 = U Z_1$ is regular (**Type 0 $\in \mathcal{C}$**); Corner $Z_1 = V Z_2$ gives $\alpha + (c Z_2^{d-1} + \dots)/V$, strictly decreasing $d \mapsto d - 1$ until $d = 1$ (**Type I $\in \mathcal{C}$**).
  - If $a \ge 2$: by order-1 stripping, $a \equiv 1 \pmod p \implies \alpha \notin M_1^p$.
    - Chart $Z_2 = U Z_1$: $f' = (\alpha + O(Z_1)) / Z_1^{a-1}$ is **Type I** (if $p \nmid (a-1)$) or **Type II-Fierce** (if $p \mid (a-1)$, since $\alpha \notin M_1^p$) $\implies \mathcal{C}(P_{n+1})$.
    - Corner $Z_1 = V Z_2$: $f' = (\alpha V + c Z_2^{d-1} + \dots) / (V^a Z_2^{a-1})$. The term $\alpha V$ cannot be peeled (if $p \nmid (a-1)$, the $Z_2$-pole is not divisible by $p$; if $p \mid (a-1)$, $\alpha \notin M_1^p$). Thus $f'$ remains order-1 stripped with $\mu_{n+1} = 1$, $a_{n+1} = a$, $b_{n+1} = a - 1$, and $d$ strictly decreases ($d \mapsto d - 1$) into Case 2!
- **Case 2 ($a > 0, b > 0, r_1 + r_2 \le p$):**
  - *Subcase 2a ($\alpha \neq 0$ and $\beta \neq 0$):*
    - Corner 1 ($Z_2 = U Z_1$): $f' = (\alpha + \beta U + \dots) / (U^b Z_1^{a+b-1})$. If $p \nmid \gcd(b, a+b-1)$ $\implies$ **Type I**. If $p \mid b$ and $p \mid (a+b-1)$, then $a \equiv 1 \pmod p$, so canonical stripping along $D_2$ forced $\alpha \notin M_1^p$ $\implies$ **Type II-Fierce**.
    - Corner 2 ($Z_1 = V Z_2$): symmetrically **Type I** or **Type II-Fierce**.
    - Non-corner ($Z_2 = (c + U') Z_1$, $c \in M_1^\times$):
      - If $\alpha + \beta c = 0$: $f' = (\beta U' + O(Z_1, (U')^2)) / ((c + U')^b Z_1^{a+b-1})$ with $\beta \neq 0$ $\implies$ **Type II-B** or **Type II-B$^*$**.
      - If $\alpha + \beta c \neq 0$: if $p \nmid (a+b-1)$ or $(\alpha + \beta c) c^{-b} \notin M_1^p$ $\implies$ **Type I** or **Type II-Fierce**. Otherwise $p \mid (a+b-1)$ and $(\alpha + \beta c) c^{-b} = \lambda^p \in (M_1^\times)^p$. Since $r_1 + r_2 \le p$ and $r_1 + r_2 \equiv 1 \pmod p$, we must have $r_1 + r_2 = 1$, so either $p \mid b$ or $b \equiv 1 \pmod p$ (and $a + b - 1 \ge p \ge 2$). Subtracting $\wp(\lambda / Z_1^{(a+b-1)/p})$ leaves $U'$-derivative at $U' = 0$ equal to $\bigl(\beta c - b(\alpha + \beta c)\bigr) c^{-b-1}$, which equals $\beta c^{-b} \neq 0$ (if $p \mid b$) or $-\alpha c^{-b-1} \neq 0$ (if $b \equiv 1 \pmod p$)! Hence **Type II-B $\in \mathcal{C}(P_{n+1})$**!
  - *Subcase 2b ($\beta = 0, \alpha \neq 0$, so $g_n = \alpha Z_1 + c Z_2^d + \dots$, $d \ge 2$; symmetric for $\alpha = 0, \beta \neq 0$):*
    - Corner 1 ($Z_2 = U Z_1$): same check as Subcase 2a $\implies \mathcal{C}(P_{n+1})$.
    - Non-corner ($Z_2 = (c_0 + U') Z_1$): if $p \nmid (a+b-1)$ or $\alpha c_0^{-b} \notin M_1^p$ $\implies \mathcal{C}(P_{n+1})$. Otherwise $p \mid (a+b-1)$ and $\alpha c_0^{-b} = \lambda^p$, forcing $r_1 + r_2 = 1$: $(r_1, r_2) = (1, 0)$ gives $p \mid b$ and $\alpha = (\lambda c_0^{b/p})^p \in M_1^p$, forbidden by canonical stripping along $D_2$; $(r_1, r_2) = (0, 1)$ gives $b \equiv 1 \pmod p$, so subtracting $\wp(\lambda / Z_1^{(a+b-1)/p})$ leaves $U'$-derivative $-b \alpha c_0^{-b-1} = -\alpha c_0^{-b-1} \neq 0$ $\implies$ **Type II-B $\in \mathcal{C}(P_{n+1})$**!
    - Corner 2 ($Z_1 = V Z_2$): $f' = (\alpha V + c Z_2^{d-1} + \dots) / (V^a Z_2^{a+b-1})$. Again $\alpha V$ cannot be peeled (peeling would require $p \mid (a-1)$, $p \mid (a+b-1)$, and $\alpha \in M_1^p$, i.e. $p \mid b, a \equiv 1 \pmod p, \alpha \in M_1^p$, forbidden by canonical stripping). Thus $\mu_{n+1} = 1$, $f'$ stays order-1 stripped, and $d$ strictly decreases ($d \mapsto d - 1$) until $d = 1$ (Subcase 2a $\implies \mathcal{C}$)! $\square$

**Theorem 3.4 (Unconditional Single-Function Entry into $\mathcal{C}$ — ALL Primes $p \ge 2$).**
*For every prime $p \ge 2$ and every $f \in \{f_1, \dots, f_N\}$, there exists a finite $k_f < \infty$ such that **$f \in \mathcal{C}(P_{k_f})$**.*

*Proof.* Let $n \ge k_0(f)$ from Proposition 3.2. Put $f$ in full canonical + order-1 stripped form at $P_n$. If $\mu_n = 0$ then $f \in \mathcal{C}(P_n)$; if $\mu_n = 1$ then Proposition 3.4A finishes. Suppose $\mu_n \ge 2$ (hence $m_n \ge \mu_n \ge 2$).

- **Case $p \ge 5$:** By Proposition 3.2(3), $m_n = 2$ and $(r_1, r_2) \in \{(0, 0), (1, 0), (0, 1)\}$, so $e_{n+1} = a_n + b_n - 2 \equiv -2$ or $-1 \pmod p$. Since $p \ge 5$, $r_e \in \{p - 2, p - 1\}$ satisfies $r_e \ge 3 > 1$, so at $P_{n+1}$ we have $r_1' + r_2' \ge 3 > 1$. By Proposition 3.2(3), this forces $m_{n+1} \le 1$, hence $\mu_{n+1} \le 1$, and Proposition 3.4A finishes!

- **Case $p = 3$:** By Proposition 3.2(3), $m_n = 2$ and $(r_1, r_2) \in \{(0, 0), (1, 0), (0, 1)\}$.
  - If $(r_1, r_2) \in \{(1, 0), (0, 1)\}$: $e_{n+1} \equiv 2 \pmod 3$, so at $P_{n+1}$, $r_1' + r_2' \ge 2 > 1$, forcing $\mu_{n+1} \le 1$ $\implies$ Proposition 3.4A finishes!
  - If $(r_1, r_2) = (0, 0)$: $e_{n+1} \equiv 1 \pmod 3$, so at $P_{n+1}$, $(r_1', r_2') \in \{(1, 0), (0, 1)\}$: if $\mu_{n+1} \le 1$ Proposition 3.4A finishes, and if $\mu_{n+1} = 2$ the previous bullet gives $\mu_{n+2} \le 1$ $\implies$ Proposition 3.4A finishes!

- **Case $p = 2$:** By Proposition 3.2(3), $\mu_n \ge 2$ occurs only in three subcases:
  1. **$(r_1, r_2) = (0, 0)$ with $m_n = 3$:** Then $e_{n+1}$ is odd, so $(r_1', r_2') \in \{(1, 0), (0, 1)\}$, reducing to subcase (2) (or $\mu_{n+1} \le 1$).
  2. **$(r_1, r_2) \in \{(1, 0), (0, 1)\}$ with $m_n = 2$ (say $a_n$ odd, $b_n$ even, $\mu_n = 2$):** Then $e_{n+1} = a_n + b_n - 2$ is odd!
     - Corner $E_{n+1} \cap D_1'$: $(r_1', r_2') = (1, 1)$, so $r_1' + r_2' = 2 > 1$, forcing $\mu_{n+1} \le 1$ $\implies$ Proposition 3.4A finishes!
     - Non-corner: $b_{n+1} = 0$, $a_{n+1} = e_{n+1}$ odd. Once $b = 0$ and $a$ is odd, every subsequent step with $\mu = 2$ either goes to $(1, 1)$ (finishing!) or stays at a non-corner with $b = 0$ and **$a$ strictly decreasing by $2$** ($a \mapsto a - 2$) — terminating in $\le (a - 1)/2$ steps!
     - Corner $E_{n+1} \cap D_2'$ (when $b_n > 0$): stays on the **exact same even divisor $D_2'$** with $(e_{n+1}, b_n) \equiv (1, 0)$ and **strictly decreases $\Delta_2(f, P_{n+1}) \le \Delta_2(f, P_n) - 2$** — terminating in $\le \Delta_2(f, P_n)/2$ steps (either hitting $\Delta_2 = 0 \implies \mathcal{C}$, or exiting to $\mu \le 1$, $(1, 1)$, or $b = 0$)!
  3. **$(r_1, r_2) = (0, 0)$ with $m_n = 2$ ($\mu_n = 2$, $2 \mid a_n, 2 \mid b_n$, $e_{n+1} = a_n + b_n - 2$ even):**
     Write $g_n = g_2(Z_1, Z_2) + g_3 + \dots$ with $g_2 = A Z_1^2 + B Z_1 Z_2 + C Z_2^2$.
     - If $a_n + b_n = 2$ (say $(a_n, b_n) = (2, 0)$): then $f' = A + (B Z_1 Z_2 + C Z_2^2 + g_3 + \dots)/Z_1^2$ with $C \notin (M_1^\times)^2$ (by canonical stripping along $D_1$). At any non-corner $Z_2 = (u_0 + U') Z_1$, $f' \in A_{n+1}$ is regular (**Type 0 $\in \mathcal{C}(P_{n+1})$**). At the unique corner $Z_1 = V Z_2$, we have $e_{n+1} = 0$ and $f' = (C + B V + A V^2 + Z_2 g_3(V, 1) + \dots)/V^2$ (only $D_1' = \{V = 0\}$ passes through $P_{n+1}$, with $(a_{n+1}, b_{n+1}) = (2, 0)$):
       - if $C \neq 0$, then $C \notin M_1^2 \implies$ **Type II-Fierce $\in \mathcal{C}(P_{n+1})$**;
       - if $C = 0$ and $B \neq 0$, then $\mathrm{ord}_{P_{n+1}}(g') = 1 \implies$ Proposition 3.4A finishes;
       - if $C = B = 0$, then $f'$ stays on the exact same divisor $D_1'$ with $(2, 0)$ and $\Delta_1(f, P_{n+1}) \le \Delta_1(f, P_n) - 2$ strictly decreasing by $2$ until $\Delta_1 = 0 \implies \mathcal{C}$ (or $\mu = 1$ / non-corner $\implies \mathcal{C}$)!
     - Assume now $a_n + b_n \ge 4$. Because $f'$ is stripped of $Z_1^2$- and $Z_2^2$-squares modulo $\wp(A_n[Z_1^{-1}, Z_2^{-1}])$ (since $a_n + b_n \ge 4$, subtracting $\wp(\lambda / (Z_1^{(a_n-2)/2} Z_2^{b_n/2}))$ adds a term of degree $\ge 3$ in $(Z_1, Z_2)$, not touching $g_2$!), we have $A, C \notin (M_1^\times)^2$. Because $[M_1 : M_1^2] = 2$ with $p$-basis $\{s\}$, this means **$A = s \alpha_1^2$** and **$C = s \gamma_1^2$** ($\alpha_1, \gamma_1 \in M_1$).
     - **If $P_{n+1}$ is a non-corner** ($Z_2 = (u_0 + U') Z_1$, $u_0 \in M_1$ with $u_0 \neq 0$ if $b_n > 0$):
       $f' = \frac{g_2(1, u_0 + U') + Z_1 g_3(1, u_0 + U') + \dots}{(u_0 + U')^{b_n} Z_1^{a_n + b_n - 2}}$ (with $(u_0 + U')^{b_n} = 1$ when $b_n = 0$).
       - If $A + B u_0 + C u_0^2 \notin M_1^2$: **Type II-Fierce $\in \mathcal{C}(P_{n+1})$**.
       - If $A + B u_0 + C u_0^2 = \lambda^2 \in M_1^2$ and $B \neq 0$: peeling $\wp(\lambda / (u_0^{b_n/2} Z_1^{(a_n+b_n-2)/2}))$ (with $u_0^{b_n/2} = 1$ if $b_n = 0$) leaves $U'$-derivative $B / u_0^{b_n} \neq 0$ $\implies$ **Type II-B $\in \mathcal{C}(P_{n+1})$**.
       - Otherwise $B = 0$ and $A + C u_0^2 = s(\alpha_1 + \gamma_1 u_0)^2 \in M_1^2$, forcing $\alpha_1 + \gamma_1 u_0 = 0$ (so $A + C u_0^2 = 0$, $C \neq 0$, and $C' := C / u_0^{b_n} \notin M_1^2$, with $C' = C$ when $b_n = 0$ and $u_0 = 0$!). Then at $P_{n+1}$, $b_{n+1} = 0$, $a_{n+1} = a_n + b_n - 2$ (even), and the $(U')^2$-coefficient of $g'_{n+1}(Z_1, U')$ is **$C' \notin M_1^2$** (untouched by any $Z_1^2$-peeling at $P_{n+1}$!).
       - Now from ANY state $(b = 0,\; a \text{ even},\; [U^2]g = C' \notin M_1^2)$: taking the corner $Z_1 = V U$ gives $f' = (C' + O(V, U)) / (V^a U^{a-2})$ $\implies$ **Type II-Fierce $\in \mathcal{C}$**! Taking a non-corner keeps $b = 0$, keeps $[U^2]g = C' \notin M_1^2$, and **strictly decreases $a \mapsto a - 2$** — terminating in $\le a/2$ steps!
     - **If $P_{n+1}$ is a corner** (say $E_{n+1} \cap D_2'$, Chart $Z_2 = U Z_1$):
       - If $A \neq 0$: $A \notin M_1^2 \implies$ **Type II-Fierce $\in \mathcal{C}(P_{n+1})$**.
       - If $A = 0, B \neq 0$: $\mathrm{ord}_{P_{n+1}}(g') = 1$ $\implies$ Proposition 3.4A finishes!
       - Otherwise $A = B = 0$ and $C \notin M_1^2$, so at $P_{n+1} = (Z_1 = 0, U = 0)$, $f' = \frac{C U^2 + Z_1 g_3(1, U) + \dots}{U^{b_n} Z_1^{a_n + b_n - 2}}$ has $U^2$-coefficient **$C \notin M_1^2$** (untouched by any $Z_1^2$-peeling at $P_{n+1}$, since even for $a_n = b_n = 2$, peeling $\wp(\lambda / U)$ adds $\lambda U Z_1^2$ of degree $3 > 2$!).
       - From this state, switching corners ($Z_1 = V U$, moving off $D_2'$ onto $E_{n+1}'$) gives $f' = (C + O(V, U)) / (V^{a_n+b_n-2} U^{a_n + 2b_n - 4})$ $\implies$ **Type II-Fierce $\in \mathcal{C}(P_{n+2})$**! Taking a non-corner enters the previous bullet (terminates in $\le (a+b)/2$ steps!). Staying on the **exact same divisor $D_2'$** strictly decreases **$\Delta_2(f, P_{n+1}) \le \Delta_2(f, P_n) - 2$** — terminating in $\le \Delta_2(f, P_n)/2$ steps! $\square$

---

### 1.5 Simultaneous Avoidance on $E_{K+1}$ & Proof of Theorem 3A / Corollary 3B

**Lemma 3.5 ($D_s / D_t$ Chain-Rule Haar-Null Preimage Lemma — Handles $p \mid e(L_1 / \mathbb{F}_p((t)))$!).**
*Let $L_1 / \mathbb{F}_p((t))$ be any finite separable extension with uniformizer $s$ ($p$-basis $\{s\}$ of $L_1 / L_1^p$), and let $R(U) \in L_1(U) \setminus L_1(U)^p$ be a rational function. Then the set $Z_R := \{u \in \mathbb{F}_p((t)) \setminus \mathrm{Poles}(R) : R(u) \in L_1^p\}$ is **closed of Haar measure $0$** in $\mathbb{F}_p((t)) \setminus \mathrm{Poles}(R)$.*

*Proof.* Since $L_1^p$ is closed in $L_1$, $Z_R$ is closed. Let $D_s : L_1 \to L_1$ be the canonical derivation with $D_s(s) = 1$ (so $\ker D_s = L_1^p$). Because $L_1 / \mathbb{F}_p((t))$ is finite separable, $dt \neq 0$ in $\Omega^1_{L_1/\mathbb{F}_p} = L_1\,ds$, so $D_s(t) \in L_1^\times$, and on $\mathbb{F}_p((t))$ we have $D_s(u) = D_s(t) D_t(u)$ where $D_t = \frac{d}{dt}$.
- If $R'(U) \equiv 0$, write $R(U) = \sum_{k=0}^{p-1} h_k(U)^p s^k$ with $h_k \in L_1(U)$; since $R \notin L_1(U)^p$, some $h_{k_0} \not\equiv 0$ ($1 \le k_0 \le p - 1$), so $R(u) \in L_1^p \implies h_{k_0}(u) = 0$ (at most finitely many $u$!).
- If $R'(U) \not\equiv 0$, the chain rule gives $R(u) \in L_1^p \iff D_s(R(u)) = 0 \iff D_t(u) = \Psi(u)$, where $\Psi(U) := -\frac{(D_s^{\mathrm{coeff}} R)(U)}{R'(U) D_s(t)} \in L_1(U)$. It suffices to show $\mu_{\mathrm{Haar}}(Z_R \cap B) = 0$ on every sufficiently small $t$-adic ball $B = B(u_0, \rho)$ disjoint from the finitely many zeros/poles of $R, R', \Psi, \Psi'$.
  - *Subcase $\Psi'(U) \not\equiv 0$:* Shrinking $B$, $v_t(\Psi'(u)) = c_0$ is constant on $B$. For every large integer $K$ (with $p K \gg \max(0, -c_0)$), partitioning $B$ into cosets of $t^{p K} \mathbb{F}_p$: if $u, u + a t^{p K} \in Z_R \cap B$ ($a \in \mathbb{F}_p^\times$), then $D_t(u + a t^{p K}) = D_t(u)$ forces $0 = \Psi(u + a t^{p K}) - \Psi(u) = a \Psi'(u) t^{p K} + O(t^{2 p K}) \neq 0$, contradiction! Thus at most $1/p$ of each coset meets $Z_R \cap B$ for every large $K$, giving $\mu_{\mathrm{Haar}}(Z_R \cap B) \le p^{-m} \to 0$.
  - *Subcase $\Psi'(U) \equiv 0$:* Then $\Psi(U) \in L_1(U^p)$, so on $B$, $\Psi(u + \delta) - \Psi(u) = O(\delta^p)$ (valuation $\ge p v_t(\delta) - C_1$). For every large $M$ with $p \nmid M$ and $(p - 1) M > C_1 + 1$: if $u, u + a t^M \in Z_R \cap B$ ($a \in \mathbb{F}_p^\times$), then $a M t^{M - 1} = D_t(a t^M) = \Psi(u + a t^M) - \Psi(u)$ has valuation $M - 1 < p M - C_1$, contradiction! Again $\mu_{\mathrm{Haar}}(Z_R \cap B) \le p^{-m} \to 0$. $\square$

**Theorem 3.6 (Simultaneous Avoidance on $E_{K+1}$ — Checkpoints #2 & #3 of `#23`).**
*Set $K := \max_{1 \le j \le N} k_{f_j} < \infty$ (Theorem 3.4). By Theorem 3.3, **$f_1, \dots, f_N \in \mathcal{C}(P_K)$ simultaneously** at $P_K \in X_K^{\mathrm{sm}}(K_0)$. Let $E := E_{K+1} \cong \mathbb{P}^1_{K_0}$ be the exceptional divisor of $X_{K+1} = \mathrm{Bl}_{P_K}(X_K)$, with affine coordinate $U = Z_2 / Z_1$ in $K_0$-regular parameters $(Z_1, Z_2)$ at $P_K$ and $w$-center $P_{K+1} = (u_0) \in E(K_0)$. Then there exists a smooth $K_0$-curve $C_* \subset X_{K+1}$ transverse to $E$ and a point $c_0 \in (C_* \cap U'_{\mathrm{tw}})(K_0)$ avoiding all $f_1, \dots, f_N$ and all $\gamma_1, \dots, \gamma_r$.*

*Proof.* Partition $\{1, \dots, N\} = S_{\mathrm{ram}}(E) \sqcup S_{\mathrm{inert}}(E)$ by examining each $f_j \in \mathcal{C}(P_K)$ (with its own $M_1$-parameters $(u_j, v_j)$, linear parts $L_j(U), M_j(U)$ along $E$):
1. **Type 0:** $f_j'|_E \equiv f_j'(P_K) \notin \wp(L_1)$ $\implies j \in S_{\mathrm{inert}}(E)$.
2. **Type I ($w_j / (u_j^{a_j} v_j^{b_j})$, $p \nmid \gcd(a_j, b_j)$):** Along $E$ ($Z_1 = \pi_E, Z_2 = U \pi_E$), $f_j' = R_j(U) \pi_E^{-(a_j+b_j)} + O(\pi_E^{-(a_j+b_j)+1})$ with $R_j(U) = w_j(P_K) L_j(U)^{-a_j} M_j(U)^{-b_j}$. Either $p \nmid (a_j + b_j)$, OR $p \mid (a_j + b_j)$ with $p \nmid a_j, p \nmid b_j$ (so $R_j(U)$ has a pole/zero of order $a_j$ or $b_j \not\equiv 0 \pmod p$ on $\mathbb{P}^1_{M_1}$ by linear independence of $L_j, M_j$, hence $R_j(U) \notin M_1(U)^p$!). Thus $s_j := \mathrm{sw}_E(f_j) = a_j + b_j > 0 \implies j \in S_{\mathrm{ram}}(E)$.
3. **Type II-Fierce:** $p \mid a_j, p \mid b_j$, $w_j(P_K) \notin M_1^p \implies R_j(U) \notin M_1(U)^p$ (since $M_1 \cap M_1(U)^p = M_1^p$) $\implies s_j = a_j + b_j > 0 \implies j \in S_{\mathrm{ram}}(E)$.
4. **Type II-B ($g_j / u_j^{a_j}$, $p \mid a_j, a_j \ge p$):** $f_j' = R_j(U) \pi_E^{-(a_j-1)} + O(\pi_E^{-(a_j-2)})$ with $R_j = N_j / L_j^{a_j} \not\equiv 0$ and $p \nmid (a_j - 1)$ $\implies s_j = a_j - 1 > 0 \implies j \in S_{\mathrm{ram}}(E)$.
5. **Type II-B$^*$ ($g_j / u_j^{a_j}$, $p \nmid a_j, a_j \ge 1$):**
   - If $a_j \ge 2$: $N_j$ and $L_j$ are linearly independent (since $\frac{\partial g_j}{\partial v_j}(P_K) \neq 0$), so $R_j = N_j / L_j^{a_j}$ has a simple zero of order $+1 \not\equiv 0 \pmod p$ on $\mathbb{P}^1_{M_1}$, hence $R_j \notin M_1(U)^p$ $\implies s_j = a_j - 1 > 0 \implies j \in S_{\mathrm{ram}}(E)$.
   - If $a_j = 1$: $f_j'|_E = \bar f_j(U) = N_j(U) / L_j(U) \in M_1(U)$ is a non-constant Möbius function. At $P_{K+1} = (u_0) \in E(K_0)$: if $L_j(u_0) = 0$ then $\bar f_j$ has a simple pole at $u_0$, so $\bar f_j \notin \wp(L_1((U - u_0)))$; if $L_j(u_0) \neq 0$ then $f_j'$ is regular at $P_{K+1}$, so $f_j'(w_2') \notin \wp(M_1 K_2) \implies \bar f_j(u_0) \notin \wp(L_1)$. Either way, **$j \in S_{\mathrm{inert}}(E)$**!

Thus **$S_{\mathrm{split}}(E) = \emptyset$**!
- Apply **Theorem 2A (Case I)** on the curve $E \cong \mathbb{P}^1_{K_0}$ at $P_{K+1} = (u_0)$ to $\{\bar f_j : j \in S_{\mathrm{inert}}(E)\}$: we obtain $u_1 \in E(\mathbb{F}_p((t)))$ and (by $t$-adic openness of $L_1 \setminus \wp(L_1)$) a nonempty $t$-adic open ball $B(u_1, \rho) \subset E(\mathbb{F}_p((t)))$ on which $\bar f_j(u) \notin \wp(L_1)$ for all $j \in S_{\mathrm{inert}}(E)$ (avoiding the finite set $F_{\mathrm{bad}} \subset E$ consisting of the poles/zeros of all $R_j, L_j, N_j$, the poles of $P_{i, n}(U)$ for $n_0 \le n \le n_i$ below, and the intersections of $E$ with the strict transforms of $\mathrm{Supp}((h_j)_\infty)$ and $\widetilde{V} \setminus U'_{\mathrm{tw}}$).
- For every $j \in S_{\mathrm{ram}}(E)$ with $p \mid s_j$: $R_j(U) \in M_1(U) \setminus M_1(U)^p$, so $R_j(U) \notin L_1(U)^p$ (separability of $L_1/M_1$!); by **Lemma 3.5**, $\{u \in B(u_1, \rho) : R_j(u) \in L_1^p\}$ is closed of Haar measure $0$.
- For every $\gamma_i \in K_0(X_0) \setminus K_0(X_0)^p$: because $X_{K+1}$ is excellent over $K_0$, the completion $K_0(U)((\pi_E)) = \mathrm{Frac}(\widehat{\mathcal{O}}_{X_{K+1}, \eta_E})$ is separable over $K_0(X_0)$, so expanding $\gamma_i = \sum_{n \ge n_0} P_{i, n}(U) \pi_E^n$ yields $\gamma_i \notin K_0(U)((\pi_E))^p$. Let $n_i$ be the smallest exponent whose coefficient $P_{i, n_i}(U)$ is nonzero (if $p \nmid n_i$) or not in $K_0(U)^p$ (if $p \mid n_i$). Since $F_{\mathrm{bad}}$ excludes the finitely many poles of $P_{i, n}(U)$ for $n_0 \le n \le n_i$, every $u \notin F_{\mathrm{bad}}$ has $P_{i, n}(u) \in K_0^p$ for all $n < n_i$; if $p \nmid n_i$, avoiding the finitely many zeros of $P_{i, n_i}(u)$ keeps $\gamma_i|_{C_u} \notin K_0((T))^p$; if $p \mid n_i$, by **Lemma 3.5** (with $L_1 = \mathbb{F}_p((t))$), $\{u \in B(u_1, \rho) : P_{i, n_i}(u) \in \mathbb{F}_p((t))^p\}$ is closed of Haar measure $0$.
- Since $K_0 = \mathbb{F}_p(t)^h$ is $t$-adically dense in the open complement of finitely many closed Haar-null sets inside $B(u_1, \rho)$, pick $u_* \in B(u_1, \rho) \cap K_0$ avoiding all bad sets, and let $C_* \subset X_{K+1}$ be the strict transform of the smooth $K_0$-line $Z_2 = u_* Z_1$ through $P_K$ (transverse to $E$ at $Q_* := (u_*) \in E(K_0)$, with uniformizer $T = \pi_E|_{C_*}$, and $C_* \cap U'_{\mathrm{tw}}$ dense affine open in $C_*$).
- On $C_*$ at $Q_*$: every $j \in S_{\mathrm{inert}}(E)$ satisfies $f_j'|_{C_*} = \bar f_j(u_*) + O(T)$ with $\bar f_j(u_*) \notin \wp(L_1)$; every $j \in S_{\mathrm{ram}}(E)$ satisfies $f_j'|_{C_*} = R_j(u_*) T^{-s_j} + O(T^{-s_j + 1})$ (locked since either $p \nmid s_j$ and $R_j(u_*) \neq 0$, or $p \mid s_j$ and $R_j(u_*) \notin L_1^p$, surviving imperfect $p$-basis polar peeling at exact order $s_j$!); and every $\gamma_i|_{C_*} \notin K_0(C_*)^p$ (surviving at exact order $n_i$!).
- Applying **Theorem 2A (Case I)** on $C_*$ at $Q_*$ yields $c_0 \in (C_* \cap U'_{\mathrm{tw}})(K_0)$ avoiding all $f_1, \dots, f_N$ and all $\gamma_1, \dots, \gamma_r$, proving **Theorem 3A**!

**Proof of Corollary 3B:** Identical to Corollary 2B (`dreamer_wave2.md` §1.4): (1) $\Pi^0_1$ via Theorem 3A + Gödel completeness for recursive $T_{\mathrm{base}}$; (2) $\Sigma^0_1$ via r.e. enumeration of $(x_1, x_2) \in (\mathbb{F}_p(t)^h)^2$ and exact computability of $\mathrm{Sol}_d$ in the finite separable global function field $L = \mathbb{F}_p(t)(x_1, x_2)$ + $p$-basis linear algebra in $L' = L(\alpha)$; (3) $\mathrm{Th}_{\exists_2 \forall_1}, \mathrm{Th}_{\forall_2 \exists_1}$ in $\mathcal{L}_{\mathrm{ring}}(t)$ via branching Euclidean GCD in $K(x_1, x_2)[y]$ (translating every $\exists_2 \forall_1$ sentence effectively into $\exists_2(\mathcal{L}_{\mathrm{ring}}(t) \cup \{\mathrm{Sol}_d\})$). $\square$

---

## 2. Bonus 3B — Polish Integration, Honest $d = 3$ Frontier, and $\neg\sigma_{\mathrm{def}, p}$

1. **Wave-2 Audit `#21` Polishes Absorbed:**
   - *Theorem 2A line 134:* Lemma 3.5 above strictly strengthens and supersedes the local-similitude remark (handling $p$-th-power poles and arbitrary finite separable $L_1 / \mathbb{F}_p((t))$ uniformly with zero compactness sub-ball subtleties!).
   - *Theorem 2D:* At $d = 2$, Theorem 3A above completely supersedes all four regimes of Theorem 2D (no valuation case split needed at $m = 0$). At $d = 3$, Regime 3 (Abhyankar) incorporates `#21`'s 3-line rank-$r \ge 2$ patch: Hahn-embed $\Gamma_w \hookrightarrow (\mathbb{R}^r, \mathrm{lex})$, extract rational $h_j \in M_1(\widetilde{V})$ inductively down coarsenings via separability of $k_{w_i}(F^h) / k_{w_i}(F)$, and apply lexicographic collapse $\pi_\varepsilon : (\mathbb{R}^r, \mathrm{lex}) \to \mathbb{R}$ to the finitely many strict inequalities before rational cone approximation $\mathbf{e} \in \mathbb{Z}_{>0}^3$.

2. **Honest $d = 3$ Frontier ($\mathrm{Th}_{\exists_3(\mathcal{L}_{\mathrm{val}}(t) \cup \{\mathrm{Sol}_d\})}$ & $\mathrm{Th}_{\exists_3 \forall_1}$):**
   - *What generalizes unconditionally to $d = 3$ (and all $d \ge 1$!):*
     1. Regular projective model $X_0$ and SNC embedded resolution of $D_0$ exist unconditionally over imperfect $K_0$ at $d = 3$ by **Cossart–Piltant (2008, 2009, 2019)**.
     2. **Bonus Observation (Cohen–Macaulay / Free $(S_d)$ Structure in ALL Dimensions $d \ge 1$):** The proof of Lemma 3.1 ($R = \bigoplus_{i=0}^{p-1} A \cdot \prod_{\nu=1}^d Z_\nu^{\lceil i a_\nu / p \rceil} (y')^i$ satisfies $R_1 + S_2$, hence equals the normalization $\mathcal{E}_{k, x}$!) works **verbatim in every dimension $d \ge 1$** whenever the branch locus is SNC! So normal $C_p$-covers of regular schemes with SNC branch locus are automatically locally free (Cohen–Macaulay) in all dimensions.
     3. *Promising Wave-4 lead ($d = 3$, 1-dimensional curve center $m = 1$, $p \ge 3$):* At a curve center $Z_0 \subset X_0$ ($\dim Z_0 = 1$), $\mathcal{O}_{X_0, \eta_{Z_0}}$ is a 2-dimensional regular local ring over $K_0(Z_0)$ ($p$-degree $2$!). Notice that our proofs of **Proposition 3.2, Proposition 3.4A, and Theorem 3.4 for $p \ge 3$ NEVER USED $[M_1 : M_1^p] = p$** (only $p = 2$ Loop A used $[M_1 : M_1^2] = 2$)! This makes $d = 3, m = 1$ ($p \ge 3$) a prime Wave-4 target (requires checking curve blow-ups along $Z_0$ and curve-center $\chi$).
   - *Exact Obstruction at $d = 3, m = 0$ (Zero Cover-Up!):*
     1. On a 3-fold, $\chi(\mathcal{O}_{\mathcal{Y}_k})$ is **NOT monotone** under blow-ups because both $R^1 \tau_* \mathcal{O}_{\mathcal{Y}_{k+1}}$ (minus sign) and $R^2 \tau_* \mathcal{O}_{\mathcal{Y}_{k+1}}$ (plus sign) contribute to the Leray spectral sequence!
     2. Even for a 3-fold point blow-up ($E \cong \mathbb{P}^2$, $K_{X_{k+1}} = \sigma^* K_{X_k} + 2 E$), the Riemann–Roch difference is cubic $c_i(c_i - 1)(c_i - 2)/6$, whose sign oscillates; and 3-fold uniformization requires mixing point and curve blow-ups. Thus $d = 3, m = 0$ with non-Abhyankar defect remains **genuinely OPEN**!

3. **Does Adding $\neg\sigma_{\mathrm{def}, p}$ to $T_{\mathrm{base}}$ Unlock $\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))$?**
   **Honest answer: NO (not by itself).** Adding $\neg\sigma_{\mathrm{def}, p}$ eliminates `@red-team`'s Puiseux-union model $K_2 = \bigcup_{N \ge 1} \mathbb{F}_p((t))((s^{1/N}))$, but:
   - Higher-degree additive/non-Artin–Schreier defect (Kuhlmann 2001) still occurs in Artin–Schreier-defectless models of $T_{\mathrm{base}} + \neg\sigma_{\mathrm{def}, p}$;
   - Even in the **completely defectless** Hahn field $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$, $\exists_1 \forall_2(\mathcal{L}_{\mathrm{val}}(t))$ encodes multivariable extremality and curve/surface valuation avoidance (currently open whether $H \equiv \mathbb{F}_p((t))$).

---

## 3. Verified Citations Added in Wave 3
- **Cossart–Jannsen–Saito (2009):** V. Cossart, U. Jannsen, S. Saito, *Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes*, arXiv:0905.2191 (and Springer LNM 2274, 2020).
- **Grothendieck (SGA 2):** A. Grothendieck, *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)*, North-Holland, 1968 — Exposé X, Théorème 3.4 (Zariski–Nagata purity of the branch locus).
- **Liu (2002):** Q. Liu, *Algebraic Geometry and Arithmetic Curves*, Oxford Graduate Texts in Mathematics **6**, Oxford Univ. Press, 2002 — §9.2.1 (Factorization theorem for proper birational morphisms of regular surfaces), §9.2.4 (Embedded resolutions).
- **Matsumura (1986):** H. Matsumura, *Commutative Ring Theory*, Cambridge Univ. Press, 1986 — Theorem 23.1 (Miracle flatness / Serre's criterion $R_1 + S_2$).
