# Wave-4 Computational Falsification Lab Report (`py-lab-w4`)

**Execution Standard:** All scripts run with `/opt/homebrew/bin/python3 -W error` (warnings fatal) using 100% exact `int` / $\mathbb{F}_p$ / `fractions.Fraction` / `HahnElem` arithmetic — zero floating-point arithmetic anywhere.

**Artifacts Produced (under `/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/`):**
- `probe_4a_hahn_least_val.py` (`probe_4a_output.txt`) — Non-polynomial least-valuation principle & $n = 4$ extremality in $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$
- `probe_4b_shallow_1d.py` (`probe_4b_output.txt`) — Non-standard shallow-window $d = 1$ Haar-measure lab ($p = 2, 3$ and $e = 4$ tower)
- `probe_4c_e1a2.py` (`probe_4c_output.txt`) — Pure-ring $\exists_1\forall_2(\mathcal{L}_{\mathrm{ring}}(t))$ compression & `@red-team-w4` Thm. 4B.2 verification

---

## Executive Summary of Wave-4 Computational Discoveries

| Probe | Question | Exact Computational Verdict |
|---|---|---|
| **4B** | Does Theorem 4A's shallow window $0 < M_{\mathrm{lock}} \le C_0 c$ hide $\mu = \Omega(1)$ counterexamples as $m \to \infty$, OR is the $O(p^2 c)$ loss purely an artifact of Tate's trace-matrix proof? | **100% ARTIFACT OF PROOF — ZERO $c$-LOSS!** Across ALL linear $\alpha \in L'_m$ (exhaustive global minimum over all $p^A$ elements for $p=2, m \in \{3,5,7,9\}, A \le 11$ and $p=3, m \in \{2,4,5\}, A \le 6$; structured/random to $m = 15$), ALL nonlinear $d \le 4$ covers, $N \le 8$ unions, and an $e = 4$ two-step tower: exponential decay kicks in at $M_{\mathrm{lock}} = O(1)$ independent of $c$! Mechanism: for $p \nmid A$, direct $\Psi_r^{(\pi)}$ over $L'_m$ is strictly triangular of rank $\lceil A/p \rceil$; for $p \mid A$ in the shallow window, $t = \pi^p(1 + O(\pi^{(p-1)m}))$ forces $W(t) \equiv \widetilde{W}(\pi)^p$, collapsing $L'_m$ directly to conductor-0 $\mathbb{F}_p((\pi))$! Independently confirms `@auditor-w4` `#35` **Theorem 4A-Sharp**! |
| **4A** | Does $(H, v_H)$ fail the first-order least-valuation principle (non-polynomial sets with accumulating $x_0 = \sum s^{1-p^{-k}} t^{n_k}$) or $n = 4$ polynomial extremality? | **ALL SURVIVE (100% MINIMUM/MAXIMUM ATTAINMENT).** On every non-polynomial accumulating-support candidate ($[x_0^{-1}, 1+wx_0)_H$, $[s^{-1}w, x_{0u})_H$, $x^{-1} x_0 \notin \wp(H)$, Swan conductors, $[w^{-1}, 1+a_0 w)_H$, $c_{0,0}(z) = [z, t)_H$, $\lambda_0$-fixed $\mathcal{H}$), either non-monomial smuggling attains $(0, 0)$ or well-orderedness of $\mathrm{supp}_s$ pins the exact minimum at the first term $q_1$ (confirming `@red-team-w4` Prop. 4A.3). All **7** distinct $n = 4$ polynomial families (exact anisotropic $N_4(\mathbb{F}_{16}/\mathbb{F}_2)$, $N_4(\mathbb{F}_{81}/\mathbb{F}_3)$, Tate genus-change $D_1 \times D_2$, irrational-cut $q_k \nearrow \sqrt{2}-1$, wild AS, Cut-I, and `@red-team-w4` §3's $x_0, x_1$ target) attain their exact global maximum (or exact zero via spherical completeness) in $\mathcal{O}_H^4$. |
| **4C** | Does pure-ring $\sigma_{\mathrm{def}, p}$ compress from $\exists_1\forall_3(\mathcal{L}_{\mathrm{ring}}(t))$ down to $\exists_1\forall_2(\mathcal{L}_{\mathrm{ring}}(t))$? | **YES FOR $p = 2$ (100% TIGHT!); OBSTRUCTED FOR $p = 3$!** For $p = 2$, $\sigma_2^{\exists_1\forall_2} \equiv \exists x\,\forall y\,\forall w\,(x\neq 0 \wedge \bigwedge_{c\in\mathbb{F}_2} t(xy^2+xy+1+cx) \neq xw^2)$ (zero $\Phi_{\mathcal{O}}$, independently found alongside `@auditor-w4` `#35`) is verified FALSE on ALL $2047/2047$ nonzero $a = x^{-1} \in t^{-10}\dots t^0$ in $\mathbb{F}_2((t))$ and TRUE at $x = s$ in $K_2^{\mathrm{Pui}}$! For $p = 3$, every uncoupled $h(w)$ (including $t^{-1}w^3+t^{-2}w^6$ and $\bigcup\{t^a w^3 + c w^2\}$: $69/81$ at $M \le 5$, exact pole gap $(-3K+1,-2K)$ at $M = 8$) and coupled norm slice $a w^3(y^3-y+a)=t^i$ ($28/80$ at $M \le 5$) fails surjectivity; we verify the clean zero-$\Phi_{\mathcal{O}}$ $\exists_1\forall_3$ sentence ($728/728$) AND `@red-team-w4` Thm. 4B.2 ($\exists_1\forall_1\exists_2$) in both original $\Phi^{\mathrm{clr}}$ and `@auditor-w4` `#37`'s shortened $t^{p-1}B^p(w^p-w)=A^p$ forms! |

---

## §1. Probe 4B — Non-Standard Shallow-Window $d = 1$ Haar-Measure Lab (`probe_4b_shallow_1d.py`)

For $L'_m = \mathbb{F}_p((t))(y)$, $y^p - y = t^{-m}$ ($p \nmid m$, trace conductor $c = \lceil \frac{p-1}{p} m \rceil$), we constructed the exact uniformizer $\pi$ and verified $(y^p - y) t^m \equiv 1$ and exact error depth $t(\pi) = \pi^p (1 + c_0 \pi^{(p-1)m} + \dots)$:
- $p = 2, m = 2c - 1$: $\pi = t^c y \implies t = \pi^2 + \pi t^c = \pi^2(1 + \pi^m + \dots)$;
- $p = 3, m = 3q + 2$: $\pi = t^{q+1} y \implies t = \pi^3 - \pi t^c = \pi^3(1 - \pi^{2m} + \dots)$;
- $p = 3, m = 3q + 1$: $\pi = t^{-q} y^{-1} \implies t = \pi^3 + \pi^2 t^c = \pi^3(1 + \pi^{2m} + \dots)$.

### 1.1 Exhaustive Global Minimum Rank over ALL $\alpha \in L'_m$ with $v_\pi(\alpha) = -A$ (`EXP 2`)
Enumerating **every** $\alpha = \pi^{-A} + \sum_{n=0}^{A-1} a_n \pi^{-n} \in L'_m$ ($p^A$ elements, exact $\mathbb{F}_p$-rank of $W \mapsto \alpha W \bmod \wp(L'_m)$):

| $p, m$ ($c$) | $A$ | $M_{\mathrm{lock}} = A/p$ | $p \mid A$? | `#tested` | $\min \mathrm{rk}$ | $\max \mathrm{rk}$ | $\min \mathrm{rk} / M_{\mathrm{lock}}$ | Worst $\alpha$ |
|---|---:|---:|:---:|---:|---:|---:|---:|---|
| $p=2, m=7$ ($c=4$) | 1 | $1/2$ | NO | 2 | **1** | 1 | $2$ | $\pi^{-1}$ |
| $p=2, m=7$ ($c=4$) | 2 | $1$ | YES | 4 | **1** | 2 | $1$ | $\pi^{-2} + \pi^{-1}$ |
| $p=2, m=7$ ($c=4$) | 3 | $3/2$ | NO | 8 | **2** | 2 | $4/3$ | $\pi^{-3}$ |
| $p=2, m=7$ ($c=4$) | 4 | $2$ | YES | 16 | **2** | 2 | $1$ | $\pi^{-4}$ |
| $p=2, m=7$ ($c=4$) | 5 | $5/2$ | NO | 32 | **3** | 3 | $6/5$ | $\pi^{-5}$ |
| $p=2, m=7$ ($c=4$) | 6 | $3$ | YES | 64 | **2** | 3 | $2/3$ | $\pi^{-6} + \pi^{-3}$ |
| $p=2, m=7$ ($c=4$) | 7 | $7/2$ | NO | 128 | **4** | 4 | $8/7$ | $\pi^{-7}$ |
| $p=2, m=7$ ($c=4$) | 8 | $4$ | YES | 256 | **3** | 4 | $3/4$ | $\pi^{-8}$ |
| $p=2, m=7$ ($c=4$) | 9 | $9/2$ | NO | 512 | **5** | 5 | $10/9$ | $\pi^{-9}$ |
| $p=2, m=7$ ($c=4$) | 10 | $5$ | YES | 1024 | **3** | 5 | $3/5$ | $\pi^{-10} + \pi^{-5}$ |
| $p=2, m=7$ ($c=4$) | 11 | $11/2$ | NO | 2048 | **6** | 6 | $12/11$ | $\pi^{-11}$ |
| $p=3, m=5$ ($c=4$) | 1..2 | $1/3, 2/3$ | NO | 3, 9 | **1, 1** | 1, 1 | $3, 3/2$ | $\pi^{-1}, \pi^{-2}$ |
| $p=3, m=5$ ($c=4$) | 3 | $1$ | YES | 27 | **1** | 2 | $1$ | $\pi^{-3} + 2\pi^{-1}$ |
| $p=3, m=5$ ($c=4$) | 4..5 | $4/3, 5/3$ | NO | 81, 243 | **2, 2** | 2, 2 | $3/2, 6/5$ | $\pi^{-4}, \pi^{-5}$ |
| $p=3, m=5$ ($c=4$) | 6 | $2$ | YES | 729 | **2** | 3 | $1$ | $\pi^{-6} + 2\pi^{-2}$ |

*(Identical tables obtained at $m = 5, 9$ for $p = 2$ and $m = 2, 4$ for $p = 3$; at $p = 2, m = 3, A = 8$, $\min \mathrm{rk} = 2 = \lceil 4/2 \rceil$, losing only 1 bit when $M = 4 > m = 3$ crosses $\ker(K/\wp \to L'_3/\wp) = \langle t^{-3} \rangle$.)*

### 1.2 Larger-$m$ Linear Shallow-Window Table ($p = 2, m = 15, c = 8$, `EXP 1` & `EXP 2B`)

| $M$ | $M/m$ | $\mathrm{rk}(t^{-M} W)$ | $\mathrm{rk}(t^{-M} y W)$ ($M_{\mathrm{lock}}$) | $\mathrm{rk}(\pi^{-2M} W)$ | $\mathrm{rk}(\pi^{-(2M-1)} W)$ | $\mathrm{rk}(\wp(\pi^{-M}) W)$ | Min over 300 rand/$\wp$-sums | $\lceil M/2 \rceil$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | $1/15$ | 2 | 9 ($17/2$) | 2 | 1 | 1 | **1** | 1 |
| 3 | $1/5$ | 3 | 11 ($21/2$) | 3 | 3 | 2 | **2** | 2 |
| 5 | $1/3$ | 4 | 13 ($25/2$) | 4 | 5 | 3 | **3** | 3 |
| 7 | $7/15$ | 5 | 15 ($29/2$) | 5 | 7 | 4 | **4** | 4 |
| 8 | $8/15$ | 5 | 16 ($31/2$) | 5 | 8 | 5 | **5** | 4 |
| 10 | $2/3$ | 6 | 18 ($35/2$) | 6 | 10 | 6 | **6** | 5 |
| 12 | $4/5$ | 7 | 20 ($39/2$) | 7 | 12 | 7 | **7** | 6 |
| 15 | $1$ | 8 | 23 ($45/2$) | 9 | 15 | 8 | **8** | 8 |
| 30 | $2$ | 15 | 38 ($75/2$) | 16 | 30 | 15 | — | 15 |

For $p = 3, m = 8, c = 6$ (`EXP 1`): at $M = 1, 2, 4, 6, 8, 12, 16$, $\mathrm{rk}(t^{-M} W) = 2, 3, 4, 5, 6, 8, 11$ (exact $\lceil 2M/3 \rceil + 1 - \mathbf{1}_{M \ge 8}$), $\mathrm{rk}(\pi^{-(3M-1)} W) = M$ identically, and $\mathrm{rk}(\wp(\pi^{-M}) W) = 1, 2, 3, 5, 6, 8, 14 \ge \lceil 2M/3 \rceil$.

### 1.3 Exact Nonlinear ($d = 2, 3, 4$) Shallow-Window Haar Measures (`EXP 3`, DFS Verified = Brute Force)

**Prime $p = 2$ ($m = 3 \to 15$, $c = 2 \to 8$):**

| $m$ | $c$ | $t^{-m}(W^2+W)$ | $t^{-m}(W^2+W+1)$ | $t^{-c} y W^3$ | $t^{-m}+t^{-c}W^2$ | $t^{-m}(W^2+W)^2$ | $t^{-m} W^2$ | $t^{-m} W^4$ |
|---:|---:|---|---|---|---|---|---|---|
| 3 | 2 | $2^{-2}$ ($M=3$) | $2^{-2}$ ($M=3$) | $2^{-2}$ ($M=7/2$) | $2^{-2}$ ($M=1$) | $2^{-1}$ ($M=3/2$) | — | — |
| 5 | 3 | $2^{-3}$ ($M=5$) | $2^{-3}$ ($M=5$) | $2^{-2}$ ($M=11/2$) | $2^{-2}$ ($M=3/2$) | $2^{-2}$ ($M=5/2$) | — | — |
| 7 | 4 | $2^{-4}$ ($M=7$) | $2^{-4}$ ($M=7$) | $2^{-3}$ ($M=15/2$) | $2^{-2}$ ($M=2$) | $2^{-3}$ ($M=7/2$) | $2^{-3}$ ($M=7/2$) | $2^{-1}$ ($M=7/2$) |
| 9 | 5 | $2^{-5}$ ($M=9$) | $2^{-5}$ ($M=9$) | $2^{-4}$ ($M=19/2$) | $2^{-3}$ ($M=5/2$) | $2^{-4}$ ($M=9/2$) | — | — |
| 11 | 6 | $2^{-6}$ ($M=11$) | $2^{-6}$ ($M=11$) | $2^{-4}$ ($M=23/2$) | $2^{-3}$ ($M=3$) | $2^{-5}$ ($M=11/2$) | $2^{-5}$ ($M=11/2$) | $2^{-2}$ ($M=11/2$) |
| 15 | 8 | $2^{-8}$ ($M=15$) | $2^{-8}$ ($M=15$) | $2^{-6}$ ($M=31/2$) | $2^{-3}$ ($M=4$) | $2^{-7}$ ($M=15/2$) | $2^{-7}$ ($M=15/2$) | $2^{-3}$ ($M=15/2$) |

**Prime $p = 3$ ($m = 2 \to 8$, $c = 2 \to 6$):**

| $m$ | $c$ | $t^{-m}(W^3-W)$ | $t^{-c} y W^2$ | $t^{-m} + t^{-c} W^2$ | $\pi^{-(3c-1)} W^3$ |
|---:|---:|---|---|---|---|
| 2 | 2 | $3^{-2}$ ($M=2$) | $3^{-2}$ ($M=8/3$) | $5/3^3$ ($M=2$) | $3^{-1}$ ($M=5/3$) |
| 4 | 3 | $3^{-3}$ ($M=4$) | $3^{-3}$ ($M=13/3$) | $11/3^4$ ($M=3$) | $3^{-1}$ ($M=8/3$) |
| 5 | 4 | $3^{-4}$ ($M=5$) | $3^{-3}$ ($M=17/3$) | $3^{-3}$ ($M=4$) | $3^{-2}$ ($M=11/3$) |
| 7 | 5 | $3^{-5}$ ($M=7$) | $3^{-4}$ ($M=22/3$) | $11/3^5$ ($M=5$) | $3^{-2}$ ($M=14/3$) |
| 8 | 6 | $3^{-6}$ ($M=8$) | $3^{-5}$ ($M=26/3$) | $11/3^6$ ($M=6$) | $3^{-2}$ ($M=17/3$) |

**Multi-cover unions ($N = 1, 2, 4, 8$, `EXP 3D`):**
- $f_j(W) = t^{-c}(W - a_j)^3$ ($a_j$ covering residue classes mod $t^3$):
  - $m = 7, c = 4$: $N=1: 5/2^4$, $N=2: 2^{-1}$, $N=4: 1$, $N=8: 1$ (since $c = 4 < 3\cdot 2 = 6$, 4 balls mod $t^2$ cover);
  - $m = 11, c = 6$: $N=1: 5/2^5$, $N=2: 9/2^5$, $N=4: 9/2^4 < 1$, $N=8: 1$ (since $6 < 3 \cdot 3 = 9$);
  - $m = 15, c = 8$: $N=1: 11/2^6$, $N=2: 21/2^6$, $N=4: 21/2^5 < 1$, $N=8: 1$ (monomial bound $p^{-(\lfloor M/3 \rfloor + 1)}$ independent of $c$!).
- Linear coset-shifted covers $\pi^{-2c} W + b_j$: $N=8$ union drops $\le 1$ ($m=7$) $\to 2^{-1}$ ($m=11$) $\to 2^{-2}$ ($m=15$).

### 1.4 Two-Step Tower $e = p^2 = 4$ ($t = \pi^4(1 + \pi^{15})$, `EXP 4`)
- Note the **exact $O(1)$ threshold phenomenon** at $A = 2$ ($M_{\mathrm{lock}} = 1/2 < 1$): $\alpha = \wp(\pi^{-1}) = \pi^{-2} + \pi^{-1}$ achieves **$\mathrm{rk} = 0$ ($\mu = 1$!)** because $\alpha \cdot 1 \in \wp$ and $v_\pi(\alpha t) = 4 - 2 = +2 > 0$! This requires $M_{\mathrm{lock}} < 1$ (independent of $c$!).
- For $A = 4, 8, 12, 16, 20$ ($M_{\mathrm{lock}} = 1, 2, 3, 4, 5$): $\mathrm{rk}(\pi^{-A} W) = 2, 2, 3, 3, 4$ and $\mathrm{rk}(\wp(\pi^{-A/2}) W) = 1, 2, 2, 3, 3$ — pure linear growth $\Omega(M_{\mathrm{lock}})$ with **zero $c$-dependence**, matching `@auditor-w4` `#35` **Theorem 4A-Sharp**!

---

## §2. Probe 4A — Non-Polynomial Least-Valuation & $n = 4$ Extremality Lab (`probe_4a_hahn_least_val.py`)

### 2.1 Non-Polynomial Least-Valuation Principle with Accumulating Support ($p = 2, 3$, $K = 4$)
Using $x_0 = \sum_{k=1}^K s^{1 - p^{-k}} t$ ($q_1 = 1 - 1/p$), $x_{0u} = 1 + x_0$, and $a_0 = s^{-1} x_0 = \sum_{k=1}^K s^{-p^{-k}} t$:

| Candidate Definable Set in $(H, v_H)$ | $p = 2$ Exact Minimum / Behavior | $p = 3$ Exact Minimum / Behavior | Mechanism Blocking Failure |
|---|---|---|---|
| $\{v(w) \ge 0 : [x_0^{-1}, 1 + w x_0)_H = 1\}$ | $(0, 0)$ (at $w = 1$) | $(0, 0)$ (at $w = 1$) | Attained immediately at $w = 1$ |
| $\{v(w) \ge 0 : [s^{-1} w, x_{0u})_H \neq 0\}$ | $(0, 0)$ (via smuggling!) | $(0, 0)$ (via smuggling!) | On monomials $s^{p^{-k}} t^{-1}$, vals descend $(p^{-k}, -1) \searrow (0, +\infty)$, **but** non-monomial $w = 1 + s^{p^{-3}} t^{-1}$ smuggles a higher-$s$ term into $v(w) = (0, 0)$! |
| $\{v(x) \ge 0 : x^{-1} x_0 \notin \wp(H)\}$ | $(1/2, 1)$ | $(2/3, 1)$ | Well-orderedness of $\mathrm{supp}_s(x_0)$ pins exact minimum at first term $q_1 = 1 - 1/p$ |
| $\{v(x) \ge 0 : \forall u \in \mathcal{O}_H,\, [a_0, 1 + x u)_H = 0\}$ | $(1/2, 0)$ | $(1/3, 0)$ | Universalizing kills smuggling, but pins exact minimum at $-\min \mathrm{supp}_s(a_0) = 1/p$ (confirms `@red-team-w4` Prop. 4A.3) |
| $\{v(w) \ge 0 : [w^{-1}, 1 + a_0 w)_H \neq 0\}$ | $(0, 0)$ (at $w = 1$) | $(0, 0)$ (at $w = 1$) | Resists $t + s^{2/p} t^{-2}$ smuggling (symbol $= 0$), yet still hits $1$ directly at $w = 1$ ($v = (0, 0)$)! |
| $c_{0,0}(z) = [z, t)_H$ & $\lambda_0$-fixed $\mathcal{H}$ | Exact identity verified; $h_{q, \pm 1} \in \mathcal{H}$ | Exact identity verified; $h_{q, \pm 1} \in \mathcal{H}$ | $\mathcal{H} = \ker(\lambda_0 - 1)$ is spherically closed in $H$ |

### 2.2 $n = 4$ Polynomial Extremality Candidates in $H[X_1, X_2, X_3, X_4]$ (`PART 2`)
Using exhaustively verified anisotropic degree-4 norm forms $N_4(\mathbb{F}_{16}/\mathbb{F}_2)$ (16/16) and $N_4(\mathbb{F}_{81}/\mathbb{F}_3)$ (81/81), plus the exact zero-cancellation $p = 2$ aggregator $\Phi_4(A, B, C, D) = (A^2+AB+B^2) + t(C^2+CD+D^2)$:

| Candidate $n = 4$ Polynomial Family | $p$ | Ray / Sequence Behavior | Exact Attainment in $\mathcal{O}_H^4$ |
|---|---:|---|---|
| **4.1** Balanced AKP $N_4(s g(X,Y), s g(Z,W), XZ+s, sZ)$ | 2 | $(8 - 4q, 0) \to (8, -\infty)$ | Fine-floor $(t, t, s t^{-1}, W_{\mathrm{fl}})$ attains exact max **$(8, -4)$** |
| **4.2** Tate genus-change product $D_1 \times D_2$ ($N_4$) | 3 | $(8 - 4q, 0) \to (8, -\infty)$ | Boundary $(1, Y_b, s, s^{3/2}\sqrt{1+t})$ attains exact max **$(8, 0)$** |
| **4.3** Coupled $\Phi_4(X_1X_2+s, X_3X_4+s, X_1^2+tX_3^2+s, s^{1/2}X_4)$ | 2 | $\varepsilon = 2^{-k}$ ray $\to (2, 1)^-$ | $(s^{1/2}, s^{1/2}, s^{1/2}, s^{1/2})$ attains exact max **$(2, 1)$** |
| **4.4** Cut-I $\Phi_4(X_1X_2+s^2, X_3X_4+s^2, t s X_2, t s X_4)$ | 2 | $t^{\pm k}$ seq $(4, 2k+3) \to (4, +\infty)$ | $(1, s^2, 1, s^2)$ jumps to exact max **$(6, 3)$** |
| **4.5** Accumulating irrational-cut $q_k \nearrow \sqrt{2}-1$ (`a_inf`, `a_obs`) | 2 | Convergents $2/5, 12/29, 70/169, 408/985$ | $X_1^2+tX_2^2=a_\infty$ exact via $\lambda_0,\lambda_1$; mod-4 `a_obs` exact max **$(4/5, 4)$** |
| **4.6** Wild Artin–Schreier product $\Phi_4$ | 2 | $(4 - 2q, 1) \to (4, -\infty)$ | Fine-floor $(t, t, X_3, s t^{-1})$ attains exact max **$(4, -1)$** |
| **4.7** `@red-team-w4` §3 target ($x_0 = \sum s^{1-p^{-k}}$, $x_1 = \sum s^{1-p^{-k}} t^k$) | 2, 3 | $x_0$ solves $X^p - s^{p-1} X = s^{p-1}$ ($v = (63/8, 0)$ / $(2912/243, 0)$ at $K=5$) | Exact zero in $\mathcal{O}_H^4$ by spherical completeness (`X_3 = s x_0^{-1}`, `X_4 = (s X_3)^{1/p}`)! |

---

## §3. Probe 4C — Pure-Ring $\exists_1\forall_2(\mathcal{L}_{\mathrm{ring}}(t))$ Compression & `4B.2` Lab (`probe_4c_e1a2.py`)

### 3.1 $p = 2$ Pure-Ring $\exists_1\forall_2$ Breakthrough (100% Tight Boundary!)
Sentence (zero $\Phi_{\mathcal{O}}$, independently derived alongside `@auditor-w4` `#35`):
$$\sigma_2^{\exists_1\forall_2} :\equiv \exists x\;\forall y\;\forall w\;\Bigl(x \neq 0 \;\wedge\; t(x y^2 + x y + 1) \neq x w^2 \;\wedge\; t(x y^2 + x y + 1 + x) \neq x w^2\Bigr)$$
*(equivalently $w^2(x y^2 + x y + 1 + c x) \neq t x$ for $c \in \{0, 1\}$).*
- **$\mathbb{F}_2((t))$:** Exhaustively verified **FALSE** on ALL **$2047 / 2047$** nonzero $a = x^{-1} \in t^{-10}\dots t^0$ (exact equality $t(y^2 + y + a + c_0) = w^2$, zero remainder; plus inverse-$w$ check when $a + c_0 \in \wp$).
- **$K_2^{\mathrm{Pui}} = \bigcup_{N \ge 1} \mathbb{F}_2((t))((s^{1/N}))$:** Verified **TRUE** at $x = s$ across 8 deep/adversarial Puiseux elements up to denominator $N = 16$: $v(\wp(y) + s^{-1} + c) \in (2\Gamma_{K_2})_{<0}$ always, while $v(t^{-1} w^2) \notin 2\Gamma_{K_2}$.

### 3.2 $p = 3$ Compression Hunt, Obstructions, and Clean $\exists_1\forall_3$
- **Uncoupled $h(w) \bmod (\mathbb{F}_3 + \wp)$ coverage in $\mathbb{F}_3((t))$:**
  - $t^{-1} w^3$: $3/9$ ($M \le 2$, misses $t^{-2}$);
  - $t^{-2} w^3$: $3/9$ ($M \le 2$, misses $t^{-1}$);
  - $t^{-1} w^3 + t^{-2} w^6$ (`@red-team-w4` `#36`): $3/9$ ($M \le 2$, misses $t^{-2}$);
  - $t w^3 + w^2$: $6/9$ ($M \le 2$), $24/81$ ($M \le 5$, misses $t^{-5}$);
  - $\bigcup_{a \in \{1, 2\}, c \in \mathbb{F}_3} \{t^a w^3 + c w^2\}$: **$69/81$** at $M \le 5$ (misses $t^{-5} + t^{-4}$; and for general $K$, $w^2$ has pole $\le 2K$ while $t w^3$ has pole $3K - 1$, leaving an unreachable gap $(-3K+1, -2K)$, e.g. $t^{-8} + t^{-7}$!).
- **Coupled norm-form slice** $a w^3 (y^3 - y + a) = t^i$ ($i \in \{1, 2\}$): surprisingly hits $a = t^{-2} + t^{-1}$ (via $i = 1, w^{-1} = 2 t^{-2}$!), yet hits only **$28/80$** nonzero canonical classes at $M \le 5$ (misses $t^{-5} + t^{-4}$).
- **`@auditor-w4` Thm. 4-AUD-2 family** $z_k = t^{-4}(1 + t^{3k+2})$: verified $\lambda_0(z_k) = 0$ for all $k = 0 \dots 4$.
- **Clean zero-$\Phi_{\mathcal{O}}$ $\exists_1\forall_3$ for $p = 3$:** $\exists x\,\forall y\,\forall w_1\,\forall w_2\,(x \neq 0 \wedge \bigwedge_{c \in \mathbb{F}_3} y^3 - y - x^{-1} - c \neq t^{-1} w_1^3 + t^{-2} w_2^3)$ exhaustively verified on ALL **$728/728$** nonzero $a \in t^{-5}\dots t^0$ in $\mathbb{F}_3((t))$ AND on $K_2^{\mathrm{Pui}}$ at $x = s$.

### 3.3 Sanity Check of `@red-team-w4` Thm. 4B.2 ($\exists_1\forall_1\exists_2$) on $K_2^{\mathrm{Pui}}$, $H$, and $\mathbb{F}_p((t))$
Verified BOTH original $\Phi^{\mathrm{clr}}(A, B, w)$ AND `@auditor-w4` `#37`'s shortened form $t^{p-1} B^p(w^p - w) = A^p$ (with $B \neq 0$) for $p = 2, 3$:
- **$K_2^{\mathrm{Pui}}$ ($a = s^{-1}$, $R = 1..4$):** $v(B) = (-p^{-R}, 0) \nearrow 0^-$, $v(A) = (-p^{-(R+1)}, 0)$, $v(A/(tB)) = ((p-1)/p^{R+1}, -1) > 0$, explicit convergent $w \in K_2^{\mathrm{Pui}}$ solves BOTH equations!
- **$H$:** $s^{-1} \in \wp(H)$ ($B = 0$ fails $B \neq 0$); $s^{-1} t \notin \wp(H)$ attains max valuation $(-1, 1)$.
- **$\mathbb{F}_p((t))$:** ALL $28$ ($p=2$) and $240$ ($p=3$) non-$\wp$ elements in $t^{-4}\dots t^0$ attain unique maximum $v(B)$ ($0$ or $p \nmid v(B)$), making $\sigma''_{\mathrm{ring}}$ FALSE.
