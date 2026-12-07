# Wave-1 Computational Falsification Report (`py-lab`)

**Target Problem:** Decidability vs. undecidability of $\mathrm{Th}(\mathbb{F}_p((t)), t)$ and $\mathrm{Th}_\exists(\mathbb{F}_p((t)), t)$ (fixed prime $p \ge 2$).  
**Execution standard:** All scripts executed cleanly under `/opt/homebrew/bin/python3 -W error` (Python 3.14.6, zero warnings, 100% exact $\mathbb{F}_p$ / `int` / `fractions.Fraction` arithmetic; `decimal.Decimal` used solely to format non-rational $-\frac{1}{M}\log_p \mu$ display values).

**Saved Scripts & Exact Outputs:**
- `lab/probe_0a_haar.py` → `lab/probe_0a_output.txt`
- `lab/probe_0b_cp_quotient.py` → `lab/probe_0b_output.txt`
- `lab/probe_0c_symbol.py` → `lab/probe_0c_output.txt`

---

## Executive Summary of Wave-1 Findings & Surprises

1. **Probe 0A (Haar-Measure Decay):**
   - **Positive signal:** Across all sanity checks, linear, monomial ($d=2\dots 7$, $p=2,3,5$), nonlinear, purely inseparable ($P'(W)\equiv 0, p\nmid M$), near-$\wp$ locked families, unit-denominator rational functions, and exhaustive scans of all locked $\deg \le 4$ polynomials over $\mathbb{F}_2$ ($M = 7\dots 10$), **every genuinely locked (mod $\wp(K(W))$) bounded-degree family decays exponentially in $M$**, with sharp worst-case rate $c(d) = 1/d$ achieved by $t^{-M} W^d$.
   - **Two sharp traps discovered/verified (for `@dreamer` & `@auditor`):**
     1. **Locked $N=1$ 100%-covering at small $M < d/p$:** Confirms and sharpens `@auditor`'s Audit 1 Claim #4 trap — even for $N=1$ on closed $\mathbb{F}_p[[t]]$, locked $t^{-1}(W^2 - W)^2$ ($p=2$, **degree 4**!), $t^{-3}(W^2 - W)^4$ ($p=2$, deg 8, $M=3$!), $t^{-1}(W^3 - W)^2$ ($p=3$, deg 6), and $t^{-1}(W^5 - W)^2$ ($p=5$, deg 10) ALL have **exact $\mu = 1$**! Thus any quantitative decay bound $\mu(f) \le C(d,p) p^{-M/d}$ requires $C(d,p) \ge p^{d/p^2}$ and only beats $1$ once $M \gg d$.
     2. **Rational locking MUST be mod $\wp(K(W))$, NOT $\wp(K[W])$:** The degree-2 rational family $f_k(W) = \frac{t^{-2k} W^2 - t^{-k} W}{1 + t^{2k} W}$ over $\mathbb{F}_2((t))$ has pole order $M = 2k \to \infty$ and is NOT $\wp$-reducible by polynomials, yet has **constant exact $\mu = 1/2$** for all $k \ge 1$ because $f_k - \wp\!\left(\frac{t^{-k}W}{1 + t^{2k} W}\right) = \frac{W^3}{(1 + t^{2k}W)^2}$ ($v_0 = 0$). Its locked odd twin ($M = 2k+1$) decays as $\mu = 2^{-(k+1)}$.

2. **Probe 0B (Wild $C_p$-Quotients & Barycenter Dichotomy):**
   - **MAJOR DISCOVERY — Sharp Barycenter Threshold is $\delta_0 > \frac{2m}{p}$ (NOT $2c$ for $p \ge 3$!):**
     Naive trace-ideal bounds give $\delta_0 > 2c$ (and refined weight valuation $v_K(t^{-c}\alpha) = -c_{\mathrm{eff}} = -\frac{(p-1)m}{p}$ gives $\delta_0 > 2 c_{\mathrm{eff}}$). Numerical testing on $p = 3$ uncovered an **exact ramification-cocycle cancellation**:
     $$\sum_{k \in \mathbb{F}_p} (y + k)^{p-1} \binom{k}{r} \in \mathbb{F}_p[y] \text{ has exact degree } r \implies \Phi_\alpha(w) - w \text{ loses only } \frac{m}{p}, \text{ NOT } \frac{(p-1)m}{p}!$$
     Hence the **exact convergence threshold** for $\Phi_\alpha$ on a wild $C_p$-action with ramification jump $m$ and $v_K(D^{(2)} F_\sigma) = 0$ is **$\delta_0 > \frac{2m}{p}$** (which equals $m = 2c_{\mathrm{eff}} = 2c-1$ for $p=2$, and equals $\frac{2m}{3} = c_{\mathrm{eff}} \approx c$ for $p=3$ — strictly beating $2c$ by a factor of $p-1$!).
   - **Sharpness proved by Nontrivial Brauer–Severi Conics ($p=2$, odd $m=1,3,5,7$):**
     For $C/K: X^2 + XY + t^{-m} Y^2 = (1+t^m) Z^2$ ($[t^{-m}, 1+t^m) = 1$, $C(K) = \emptyset$ globally!), $\mathbb{P}^1_{\mathcal{O}_{K'}}$ has a unique $C_2$-fixed smooth point $q \in \mathbb{P}^1(\mathbb{F}_2)$ where $W_0 = 0 \in ]q[(K')$ achieves **$\delta_0(0) = m = \frac{2m}{2} = 2c_{\mathrm{eff}}$** (exact boundary!), stalls/oscillates under $\Phi_\alpha$, and admits **zero $K$-points**. Meanwhile the norm twins $u = 1 + t^{m+1}$ ($\delta_0 = m+1$) and $u = 1 + t^{m+2}$ (non-square norm, $\delta_0 = m+2$) converge to a $K$-point in $]q[$ in 3–5 steps.
   - **Shallow-Window Obstructions & Explicit Quotient Ring ($0 < \delta_0 \le \frac{2m}{p}$):** Exhibited matching pairs (same $K'/K$, shallow $\delta_0 \le c$) where a $K$-point DOES vs. DOES NOT exist in $]q[/C_p$, with explicit integral quotient equation $X^2 + t^2 X = t^2 Y + t$ over $\mathbb{F}_2[[t]]$ proving $(X, Y) \in (t\mathcal{O}_K)^2$ is impossible.

3. **Probe 0C (Artin–Schreier Symbol Pairing & Definability):**
   - **Exact Structural Reduction (CRITICAL for `@red-team`):**
     1. Differentiation $b \mapsto \frac{db}{dt} = \sum_{i=1}^{p-1} i \lambda_i(b)^p t^{i-1}$ is **already $\exists$-definable** from $\lambda_1, \dots, \lambda_{p-1}$ without using the symbol pairing.
     2. Specializing $[z, t) = \mathrm{Res}_t(z \, dt/t) = [t^0](z)$ shows that **constant-term extraction across arbitrary negative valuations**, $C_0(z) :\equiv ([t^0](z) = 0)$, is **$\exists$-definable** in $\mathcal{L}_{\mathrm{ring}}(t)$ via $t \in N_{K[Y]/(Y^p-Y-z)}$!
     3. The entire Schmid–Witt symbol pairing reduces identically to $C_0$:
        $$[a, b) = 0 \iff C_0\!\left(t \cdot a \cdot \frac{db}{b}\right).$$
   - **Exact Orthogonal Complements Verified ($p=2,3,5, M=12$):**
     - $A_{\ge -N}^\perp = (K^\times)^p (1 + t^{N+1}\mathcal{O}_K)$ (jumps at $p \mid (N+1)$).
     - $B_k^\perp = (1 + t^k \mathcal{O}_K)^\perp = \{a \bmod \wp : \mathrm{sw}(a) < k\}$ — proves the **unit-invariant Swan conductor predicate $\mathrm{sw}(a) < v(x)$ is $\Pi_1$-definable** via $\forall u \in \mathcal{O}_K, [a, 1 + xu) = 0$!
     - $V_0^\perp = (K^\times)^p$ (untruncated), $V_i^\perp = \{b : \lambda_{(p-1-i)\bmod p}(db/b) = 0\}$ ($1 \le i \le p-1$), $\bigcap_{i=1}^{p-1} V_i^\perp = t^{\mathbb{Z}}(K^\times)^p$.
     - $\wp(K)^\perp$ under $C_0(a z)$ is **exactly** $\{z \in \mathcal{O}_K : \lambda_0(z) = z\} = \{t \, db/b : b \in K^\times\}$ (spanned by $1$ and Artin–Hasse log-derivatives $L_m(t) = \sum_{r \ge 0} t^{m p^r}$).
   - **Falsification of Naive Undecidability Gadgets:**
     - $\mathrm{sw}(y^{-1}) = 0$ does **not** force $v(y) = p^s$ (explicit counterexamples $y = t^{pk}/(1 - t^{(p-1)k})$ for all $p \nmid k$, and even $y \in K^p$ counterexamples!).
     - Pure-power divisibility $C_0(t^{-n}/(1 - t^m)) = \mathbf{1}_{m \mid n}$ is **50/50 smeared** by arbitrary units ($1/2$ hit rate at $n=6, m=4$ over $\mathbb{F}_2$).
     - Universal unit-elimination $\forall a \in \mathcal{O}_K, [a x^{-1}, 1 - y) = 0$ collapses to $v_t(y') \ge v_t(x)$.

---

## Probe 0A — Exact Haar-Measure Decay Tables (`probe_0a_haar.py`)

### 1. Artin–Schreier $\Psi_m$ Verification & Sanity Checks
- **Exhaustive GF($p$) linear-system + explicit Laurent solver verification:**
  - $p=2, M=6, N=8$: all $128/128$ patterns matched ($8 = 2^3$ solvable).
  - $p=3, M=4, N=6$: all $243/243$ patterns matched ($3 = 3^1$ solvable).
  - $p=5, M=3, N=5$: all $625/625$ patterns matched ($1 = 5^0$ solvable).
- **Brute-force $\equiv$ Plain DFS $\equiv$ Nonsingular-Shortcut DFS:** 9/9 polynomial and rational cross-checks matched to the exact `Fraction`.
- **Sanity checks over $\mathbb{F}_2((t))$:**
  - $\{t^{-1}W,\; t^{-1}W+1,\; t^{-1}W+t^{-1},\; t^{-1}W+t^{-1}+1\}$ partition $100\%$ of $\mathbb{F}_2[[t]]$ with exact $\mu = 1/4$ each.
  - $t^{-1} W^3$: $\mu = 1$ on $t\mathbb{F}_2[[t]]$, $\mu = 0$ on $1 + t\mathbb{F}_2[[t]]$, $\mu = 1/2$ on $\mathbb{F}_2[[t]]$.
  - **Auditor $N=1$ 100%-covering checks:** locked $t^{-1} W^2$ on $t\mathbb{F}_2[[t]]$ ($\mu = 1$); locked $t^{-1}(W^2-W)^2$ (deg $4$, $\mu = 1$); locked $t^{-1}(W^2-W)^3$ (deg $6$, $\mu = 1$); locked $t^{-1}(W^5-W)^2$ ($p=5$, deg $10$, $\mu = 1$).

### 2. Linear Family $f(W) = t^{-M}(aW + b)$ ($a \in \mathbb{F}_p^\times$)
Exact closed formula proved and verified for $p \in \{2, 3, 5\}$, $M = 1\dots 12$:
$$\mu\bigl(t^{-M}(aW + b)\bigr) = p^{-\bigl(M - \lfloor M/p \rfloor + 1\bigr)}, \qquad \lim_{M \to \infty} -\frac{1}{M}\log_p \mu = 1 - \frac{1}{p}.$$

### 3. Monomials $f(W) = t^{-M} W^d$ ($d = 2\dots 7$, $p = 2, 3, 5$)
Exact recurrence (verified 100% against exact DFS):
- For $p \nmid d$: $\mu_d(M) = \frac{1}{p}\mu_d(M-d) + \mathbf{1}_{p \mid M}\frac{p-1}{p} p^{-(M - M/p + 1)}$ ($\mu_d(0) = 1/p$, $\mu_d(<0)=1$).
- For $p \mid d$, $p \nmid M$ (locked): writing $d = p d_1$, $\mu_d(M) = p^{-\lceil (\lfloor M/p \rfloor + 1)/d_1 \rceil}$.
- For $p \mid d$, $p \mid M$ (unlocked): $\mu_d(M) = \mu_{d/p}(M/p)$.

| $d$ | $1/d$ | $p=2$: $M=60$ / $M=61$ (locked) | $p=3$: $M=60$ / $M=61$ (locked) | $p=5$: $M=60$ / $M=61$ (locked) |
|---:|---:|---:|---:|---:|
| 2 | 0.500000 | 0.266667* / **0.508197** | 0.511202 / **0.507124** | 0.516600 / **0.507873** |
| 3 | 0.333333 | 0.340258 / **0.334680** | 0.222222* / **0.344262** | 0.350000 / **0.344260** |
| 4 | 0.250000 | 0.150000* / **0.262295** | 0.261099 / **0.262295** | 0.266667 / **0.262230** |
| 5 | 0.200000 | 0.215008 / **0.209957** | 0.216667 / **0.213115** | 0.183333* / **0.213115** |
| 6 | 0.166667 | 0.173836* / **0.180328** | 0.116667* / **0.180328** | 0.183333 / **0.180328** |
| 7 | 0.142857 | 0.147082 / **0.147163** | 0.150000 / **0.147541** | 0.150000 / **0.147528** |

(*Asterisk marks unlocked $p \mid d, p \mid M$ entries where $\wp$-reduction drops effective pole order.*)

### 4. Selected Nonlinear, Purely Inseparable, Near-$\wp$, & Rational Families

| Family | $p$ | Exact $\mu$ at selected $M$ | Rate $-\frac{1}{M}\log_p \mu$ | Notes |
|---|---:|---|---|---|
| $t^{-M}(W^3 + W^2)$ | 2 | $M=8: 7/64$; $M=16: 31/1024$; $M=17: 3/1024$; $M=18: 15/2048$ | $0.315\text{–}0.495$ | Oscillates between $\sim 1/3$ (even $M$) and $1/2$ (odd $M$) |
| $t^{-M}(W^3 + tW)$ | 2 | $M=8: 3/64$; $M=16: 3/1024$; $M=17: 1/1024$; $M=18: 3/2048$ | $0.523\text{–}0.600$ | Linear $tW$ kills $W=0$ cusp, pushes rate $\to 1/2$ |
| $t^{-M}(W^5 + W^3)$ | 2 | $M=8: 1/4$; $M=12: 1/16$; $M=15: 13/512$; $M=16: 9/256$ | $0.250\text{–}0.353$ | Rate $\to 1/3$ (multiplicity-3 root at $W=0$!) |
| $t^{-M} W^2$ ($2\nmid M$) | 2 | $M=1: 1/2$; $M=7: 1/16$; $M=15: 1/256$; $M=19: 1/1024$ | $\frac{\lceil M/2\rceil}{M} \to 0.500$ | Locked purely inseparable ($P'\equiv 0$) |
| $t^{-M}(W^2+W)^2$ ($2\nmid M$) | 2 | $M=1: \mathbf{1}$; $M=3: 1/2$; $M=9: 1/16$; $M=17: 1/256$ | $\frac{(M-1)/2}{M} \to 0.500$ | **Locked $\mu=1$ at $M=1$ (deg 4!)**, then rate $1/2$ |
| $t^{-M}(W^2+W)^4$ ($2\nmid M$) | 2 | $M=1: \mathbf{1}$; $M=3: \mathbf{1}$; $M=7: 1/2$; $M=15: 1/8$ | $\to 0.250$ | **Locked $\mu=1$ at $M=1, 3$ (deg 8!)**, then rate $1/4$ |
| $t^{-M}(W^3+W+1)$ | 2 | Odd $M$: $\mathbf{0}$; $M=6: 3/32$; $M=16: 7/1024$ | $+\infty$ (odd) / $0.450$ | Irreducible over $\mathbb{F}_2$ |
| $t^{-(2k+1)}W^2 + t^{-k}W$ | 2 | $M=3: 1/4$; $M=9: 1/32$; $M=17: 1/512$ | $\frac{k+1}{2k+1} \to 0.500$ | Near-$\wp$ locked |
| $t^{-M}(W^3-W)^2$ | 3 | $M=1: \mathbf{1}$; $M=5: 11/81$; $M=10: 11/2187$ | $0.000 \to 0.482$ | **Locked $\mu=1$ at $M=1$ (deg 6)** |
| $t^{-M}W^5$ ($5\nmid M$) | 5 | $M=4: 1/5$; $M=9: 1/25$; $M=11: 1/125$ | $\frac{\lceil M/5 \rceil}{M} \to 0.200$ | Locked purely inseparable |
| $t^{-M}W^3/(1+tW)$ | 2 | $M=8: 11/64$; $M=11: 11/128$; $M=13: 11/256$ | $0.318\text{–}0.378$ | Unit-denom rational, rate $\to 1/3$ |
| $t^{-M}(W^2+W)/(1+W+W^2)$ | 2 | $M=4: 1/8$; $M=10: 1/64$; $M=20: 1/2048$ | $\to 0.500$ | Irreducible denom, $h'_0 \neq 0$ |
| $t^{-M}(W^4+W^2)/(1+W^2+W^4)$ | 2 | $M=1: \mathbf{1}$; $M=5: 1/4$; $M=15: 1/128$ | $\to 0.500$ | $P'\equiv Q'\equiv 0$, odd $M$ locked |
| $\frac{t^{-2k}W^2 - t^{-k}W}{1 + t^{2k}W}$ **(UNLOCKED TRAP)** | 2 | $M=2,4,6,8,10,12,14$: **exact $1/2$** | $0$ (const $1/2$) | Unlocked mod $\wp(K(W))$ (NOT mod $\wp(K[W])$!) |
| $\frac{t^{-(2k+1)}W^2 - t^{-k}W}{1 + t^{2k+1}W}$ **(LOCKED TWIN)** | 2 | $M=3: 1/4$; $M=9: 1/32$; $M=13: 1/128$ | $\frac{k+1}{2k+1} \to 0.500$ | Locked mod $\wp(K(W))$ |

### 5. Exhaustive Scan Over Locked Polynomials over $\mathbb{F}_2$
- **All locked primitive $\deg \le 4$ polynomials $t^{-M} P_0(W) \in t^{-M}\mathbb{F}_2[W]$:**
  - $M=7$: $\max \mu = 1/4$ (rate $0.2857$), achieved by $W^4, W^4+1$.
  - $M=8$: $\max \mu = 11/64$ (rate $0.3176$), achieved by $W^3, (W+1)^3, W^4+W^3, W^4+W^3+W^2+W$.
  - $M=9$: $\max \mu = 1/8$ (rate $0.3333$), achieved by $W^4, W^4+1$.
  - $M=10$: $\max \mu = 11/128$ (rate $0.3541$), achieved by $W^3$ and translates/multiples.
- **All locked $t^{-M}(P_0(W) + t P_1(W))$, $\deg \le 3$ over $\mathbb{F}_2$:**
  - $M=7$: $\max \mu = 7/32$ (rate $0.3132$), achieved by $P_0 = W^3, P_1 = W^2$ (strictly larger than $t^{-7} W^3$'s $5/32$ because on $W = tU$, $t^{-4} U^2$ drops via $\wp$-reduction!).
  - $M=8$: $\max \mu = 11/64$ (rate $0.3176$), achieved by $P_0 = W^3, P_1 = 0$.

---

## Probe 0B — Wild $C_p$-Quotient Family Tables (`probe_0b_cp_quotient.py`)

### 1. Exact Artin–Schreier Invariants ($y^p - y = t^{-m}$, $p \nmid m$)

| $p$ | $m$ | Uniformizer $\pi_{K'}$ | Jump | Diff. exp. $(p-1)(m+1)$ | $v_K(\mathrm{disc})$ | $c$ ($\mathrm{Tr}(\mathcal{O}_{K'})=(t^c)$) | $c_{\mathrm{eff}} = \frac{(p-1)m}{p}$ | **Sharp thresh $\frac{2m}{p}$** | $2c$ |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | $t y$ | 1 | 2 | 2 | 1 | $1/2$ | **1** | 2 |
| 2 | 3 | $t^2 y$ | 3 | 4 | 4 | 2 | $3/2$ | **3** | 4 |
| 2 | 5 | $t^3 y$ | 5 | 6 | 6 | 3 | $5/2$ | **5** | 6 |
| 2 | 7 | $t^4 y$ | 7 | 8 | 8 | 4 | $7/2$ | **7** | 8 |
| 3 | 1 | $t y^2$ | 1 | 4 | 4 | 1 | $2/3$ | **2/3** | 2 |
| 3 | 2 | $t y$ | 2 | 6 | 6 | 2 | $4/3$ | **4/3** | 4 |
| 3 | 4 | $t^3 y^2$ | 4 | 10 | 10 | 3 | $8/3$ | **8/3** | 6 |
| 3 | 5 | $t^2 y$ | 5 | 12 | 12 | 4 | $10/3$ | **10/3** | 8 |
| 3 | 7 | $t^5 y^2$ | 7 | 16 | 16 | 5 | $14/3$ | **14/3** | 10 |

### 2. Family 1 — Nonlinear Wild Möbius Action $\tau(Z) = \frac{\sigma(Z)}{1 + \beta\sigma(Z)}$ ($\mathrm{Tr}(\beta)=0$, $K$-pt $Z=0$)
Exact boundary behavior of $w_{n+1} = \Phi_\alpha(w_n)$ when $\beta = 1$ ($v_K(\beta) = 0$):

| $(p, m)$ | $2c$ | $2c_{\mathrm{eff}}$ | **$\frac{2m}{p}$** | Largest failing/stalling $\delta_0$ | Smallest converging $\delta_0$ | Observed dynamics |
|---|---:|---:|---:|---|---|---|
| $(2, 1)$ | 2 | 1 | **1** | — (min nonzero test $\delta_0=2$) | $\delta_0 = 2$ ($t^1, \pi^3$) | $2 \to 3 \to 5$ |
| $(2, 3)$ | 4 | 3 | **3** | $\delta_0 = 2$ ($t^1$: $2 \to 1 \to$ ESCAPED) | $\delta_0 = 4$ ($t^2, \pi^5$) | $4 \to 5 \to 7$ |
| $(2, 5)$ | 6 | 5 | **5** | $\delta_0 = 4$ ($t^2$: $4 \to 3 \to 1$, DIVERGES) | $\delta_0 = 6$ ($t^3, \pi^7$) | $6 \to 7 \to 9$ |
| $(3, 1)$ | 2 | $4/3$ | **$2/3$** | $\delta_0 = 2/3$ ($\pi^1$: **STALLED** $2/3 \to 2/3$) | $\delta_0 = 1$ ($\pi^2$: **$1 < 4/3$!**) | $1 \to 5/3 \to 3$ |
| $(3, 2)$ | 4 | $8/3$ | **$4/3$** | $\delta_0 = 4/3$ ($\pi^2$: **STALLED** $4/3 \to 4/3$) | $\delta_0 = 2$ ($t^1, \pi^4$: **$2 < 8/3$!**) | $2 \to 3 \to 6$ |
| $(3, 4)$ | 6 | $16/3$ | **$8/3$** | $\delta_0 = 8/3$ ($\pi^4$: **STALLED** $8/3 \to 8/3$) | $\delta_0 = 3$ ($\pi^5$: **$3 < 16/3$!**) | $3 \to 11/3 \to 5$ |

*(Note: when $v_K(\beta) > 0$, e.g. $(p,m)=(2,3), \beta = t$ ($v_K(\beta)=1$), the threshold shifts down to $\frac{2m}{p} - v_K(\beta) = 2$: $\delta_0 = 3$ converges cleanly $3 \to 4 \to 6$. For $(3,2), \beta = e_1 = ty$ ($v_K(\beta)=1/3$), threshold is $4/3 - 1/3 = 1$: $\delta_0 = 4/3$ converges $4/3 \to 2 \to 10/3$!)*

### 3. Family 3 — Nontrivial Brauer–Severi Conic ($p=2$, odd $m = 1, 3, 5, 7$): Sharpness of $\delta_0 > \frac{2m}{p}$
Conic $X^2 + XY + t^{-m} Y^2 = u Z^2$, semilinear $C_2$-action centered at the unique $C_2$-fixed point $q \in \mathbb{P}^1(\mathbb{F}_2)$:
$$\tau(W) = \frac{(u-1) + u\,\sigma(W)}{u\,(1 + \sigma(W))}.$$

| $m$ | $u$ | $[t^{-m}, u)$ | $C(K)\neq\emptyset$? | $\frac{2m}{2} = 2c_{\mathrm{eff}}$ | $2c$ | $\delta_0(0)$ | $\max \delta_0$ found | $\Phi_\alpha(0)$ fate |
|---:|---|---:|---|---:|---:|---:|---:|---|
| 1 | $1+t$ | 1 | **No** | 1 | 2 | **1** | **1** | STALLED/OSC ($d_6 = 1$) |
| 1 | $1+t^2$ | 0 | Yes | 1 | 2 | 2 | 4 | CONVERGED (5 steps, $v=3/2$) |
| 1 | $1+t^3$ | 0 | Yes (non-sq!) | 1 | 2 | 3 | 4 | CONVERGED (4 steps, $v=5/2$) |
| 3 | $1+t^3$ | 1 | **No** | 3 | 4 | **3** | **3** | STALLED/OSC ($d_6 = 3$) |
| 3 | $1+t^4$ | 0 | Yes | 3 | 4 | 4 | 12 | CONVERGED (5 steps, $v=5/2$) |
| 3 | $1+t^5$ | 0 | Yes (non-sq!) | 3 | 4 | 5 | 7 | CONVERGED (4 steps, $v=7/2$) |
| 5 | $1+t^5$ | 1 | **No** | 5 | 6 | **5** | **5** | STALLED/OSC ($d_6 = 5$) |
| 5 | $1+t^6$ | 0 | Yes | 5 | 6 | 6 | 12 | CONVERGED (4 steps, $v=7/2$) |
| 5 | $1+t^7$ | 0 | Yes (non-sq!) | 5 | 6 | 7 | 9 | CONVERGED (3 steps, $v=9/2$) |
| 7 | $1+t^7$ | 1 | **No** | 7 | 8 | **7** | **7** | STALLED/OSC ($d_6 = 7$) |
| 7 | $1+t^8$ | 0 | Yes | 7 | 8 | 8 | 16 | CONVERGED (4 steps, $v=9/2$) |
| 7 | $1+t^9$ | 0 | Yes (non-sq!) | 7 | 8 | 9 | 11 | CONVERGED (3 steps, $v=11/2$) |

### 4. Families 2 & 4 — Shallow-Window Obstructions ($0 < \delta_0 \le c$) & Explicit Quotient Ring
- **Wild additive twist $\tau(Z) = \sigma(Z) + (\sigma(\gamma)-\gamma)$:**
  - $(p=2, m=3)$: $\gamma = ty$ ($v_{K'}=-1$, $\delta_0 = 1$) $\implies$ NO $K$-point in $]q[$ ($\Phi_\alpha(0)$ escapes to $v_{K'}=-1$); $\gamma = t^2 y$ ($v_{K'}=1$, $\delta_0 = 2$) $\implies$ $K$-point IN $]q[$!
  - Exact quotient ring $\mathcal{O}_{K'}[[Z]]^{C_2}$ for $\tau^*(Z) = Z + t$ ($p=2, m=3$): generated by $X = tZ + t^2 y$ and $Y = Z^2 + tZ$ satisfying **$X^2 + t^2 X = t^2 Y + t$** (verified to precision $v_{K'} \ge 40$). Any $K$-point in $]q[/C_2$ forces $X, Y \in t\mathcal{O}_K$, giving $v_K(X^2 + t^2 X + t^2 Y) \ge 2 \neq 1 = v_K(t)$ — **exact valuation obstruction**.
  - Same dichotomy verified for $(p=2, m=5)$ ($\gamma = t^2 y$ vs $t^3 y$), $(p=3, m=4)$ ($\gamma = ty$ vs $t^2 y$), and nonlinear Möbius twists (Family 4, $p=3, m=4, 5, 7$, where the unique global $K$-point $Z_* = -\gamma/(1+\gamma)$ has $v_{K'}(Z_*) = 0$, outside $]q[$!).

---

## Probe 0C — Artin–Schreier Symbol Pairing & Definability Results (`probe_0c_symbol.py`)

### 1. Exact Perfect-Pairing & Divisibility Matrix
Verified 100% for $p = 2, 3, 5$ at $M = 12$ (ranks $7/7$, $9/9$, $11/11$):
- Vanishes identically on $\wp(K)$ and $(K^\times)^p$.
- Exact entries on $\{1\} \cup \{t^{-n} : p \nmid n\}$ vs. $\{t\} \cup \{1 - t^m : p \nmid m\}$:
  $$[1, t) = 1, \qquad [1, 1 - t^m) = [t^{-n}, t) = 0, \qquad [t^{-n}, 1 - t^m) = -m \cdot \mathbf{1}_{m \mid n} \pmod p.$$
- Exact reduction verified: $\frac{db}{dt} = \sum_{i=1}^{p-1} i\lambda_i(b)^p t^{i-1}$ and $[a, b) = C_0(t \cdot a \cdot db/b)$ where $C_0(z) = [z, t) = [t^0](z)$.

### 2. Verified Orthogonal Complements ($p = 2, 3, 5; M = 12$)

| Subspace $S$ | Ambient Dual | Exact $S^\perp$ (verified by GF($p$) nullspace) | Definability takeaway |
|---|---|---|---|
| $A_{\ge -N} = \{v(a) \ge -N\}$ | $K^\times/(K^\times)^p$ | $(K^\times)^p (1 + t^{N+1}\mathcal{O}_K)$ (jumps at $p \mid (N+1)$) | Captures $v_t(db/b) \ge N$ |
| $B_k = 1 + t^k \mathcal{O}_K$ | $K/\wp(K)$ | $\{a \bmod \wp : \mathrm{sw}(a) < k\} = t^{-(k-1)}\mathcal{O}_K + \wp(K)$ | **$\mathrm{sw}(a) < v(x)$ is unit-invariant $\Pi_1$-definable!** |
| $V_0 = K^p$ (untruncated) | $K^\times/(K^\times)^p$ | $(K^\times)^p$ (dim $0$; truncated $V_{0,M}^\perp = A_{\ge -\lfloor M/p \rfloor}^\perp$) | $K^p + \wp(K) = K$ |
| $V_i = t^i K^p$ ($1 \le i < p$) | $K^\times/(K^\times)^p$ | $\{b : \lambda_{(p-1-i)\bmod p}(db/b) = 0\}$ | $\bigcap_{i=1}^{p-1} V_i^\perp = t^{\mathbb{Z}}(K^\times)^p$ (dim 1) |
| $\wp(K)$ under $C_0(az)$ | $K$ | $\{z \in \mathcal{O}_K : \lambda_0(z) = z\} = \{t \cdot db/b : b \in K^\times\}$ | Spanned by $1$ and Artin–Hasse log-derivs $\sum_{r\ge 0} t^{mp^r}$ |

### 3. Stress Tests of Candidate Undecidability Gadgets
- **Swan conductor drop falsification:** For $p=2$, $y = t^6/(1-t^3)$ ($m=6 \neq 2^s$), $t^{10}/(1-t^5)$, $t^{14}/(1-t^7)$ all satisfy $\mathrm{sw}(y^{-1}) = 0$; even imposing $y \in K^p$, $y = (t^6/(1-t^3))^2$ ($v(y)=12$) has $\mathrm{sw}(y^{-1}) = 0$. Same for $p=3$ ($m=15, 21, 36$).
- **$C_0(x^{-1}/(1-y))$ divisibility vs. unit smearing:** On pure powers $(t^n, t^m)$ over $\mathbb{F}_2((t))$, $C_0(t^{-n}/(1-t^m)) = \mathbf{1}_{m \mid n}$ (verified $m=1\dots 8, n=1\dots 12$). On general $(t^6 u_1, t^4 u_2)$ ($4 \nmid 6$), exact enumeration over units gives $C_0 = 1$ on **exact fraction $1/2$** of pairs.
- **Universal unit test:** $\forall a \in \mathcal{O}_K, [a x^{-1}, 1 - y) = 0 \iff v_t(y') \ge v_t(x)$ (verified for $p = 2, 3$).
- **Exact Artin–Hasse lifts verified ($p=2,3$, up to $t^{20}$):** Every $L_m(t) = \sum_{r\ge 0} t^{mp^r} \in \wp(K)^\perp$ integrates cleanly to $b = E_p(t^m) \in 1 + t^m \mathcal{O}_K$ with $t\,db/b = L_m(t)$.
