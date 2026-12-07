# Wave-3 Computational Falsification Lab Report (`py-lab`)

**Target Problem:** Determine whether $\mathrm{Th}(\mathbb{F}_p((t)), t)$ — and its bounded-quantifier fragments (Wave-3 focus: Landmark #3 unconditional $\mathrm{Th}_{\exists_2 \forall_1}(\mathbb{F}_p((t)), t)$ via imperfect-surface Kato-cleanness vs. Hahn extremality separation vs. nonlinear Sidon subspaces) — is decidable or undecidable.  
**Execution Standard:** Every script executed cleanly (exit code `0`) under `/opt/homebrew/bin/python3 -W error` (Python 3.14.6, warnings fatal) using 100% exact finite-field / `int` / `fractions.Fraction` arithmetic (zero floats).

**Deliverables in `/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab/`:**
- `probe_3a_hahn_extremality.py` → `probe_3a_output.txt`
- `probe_3b_kato_clean.py` → `probe_3b_output.txt`
- `probe_3c_sidon_rank.py` → `probe_3c_output.txt`

---

## 1. Probe 3A — Hahn Extremality & OAP Lab (`probe_3a_hahn_extremality.py`)

Cross-checked four valued fields side-by-side using `HahnElem` (`probe_2c_hahn.py`):
1. $\mathbb{F}_p((t))$ (locally compact $\implies$ extremal baseline),
2. $K_{\mathrm{nd}} = \mathbb{F}_3((t))((s^{\mathbb{Z}[1/3]}))$ (**MAXIMAL**, dense non-$\mathbb{Z}$-group: $\tfrac{1}{2} \notin \mathbb{Z}[1/3]$),
3. $K_2 = \bigcup_{N \ge 1} \mathbb{F}_p((t))((s^{1/N}))$ (henselian, **defective** model of $T_{\mathrm{base}}$ from `@red-team` `#19`),
4. $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ (**MAXIMAL**, $\mathbb{Z}$-group $\Gamma_H = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z}$; coarsening $w$ has divisible $\Gamma_w = \mathbb{Q}$ and imperfect large $k_w = \mathbb{F}_p((t))$).

### Key Discoveries & Exact Tables

1. **Explicit Balanced `maximal != extremal` Witness (`p = 3`, AKP 2012 Mechanism) & Exact Closure in $H$:**
   - *Trap caught by the lab:* Unbalanced $X^3 + t Y^3 + t^2(XY-s)^3$ fails to trap $K_{\mathrm{nd}}$ because $(s^{2/3}, s^{2/3})$ jumps to $(2, 0) > (3/2, 0)$.
   - *Balanced AKP witness:*
     $$F_{\mathrm{AKP}}(X, Y) = s^2 X^3 + s^2 t Y^3 + t^2(X Y - s)^3 \in \mathcal{O}[X, Y].$$
     Because the $t$-valuations of the 3 terms are $0, 1, 2 \pmod 3$ (pairwise distinct $\implies$ zero cancellation), for ALL $(X, Y)$:
     $$v(F_{\mathrm{AKP}}(X, Y)) = \min\bigl((2,0) + 3 v(X),\; (2,1) + 3 v(Y),\; (0,2) + 3 v(XY - s)\bigr).$$
     - **In $K_{\mathrm{nd}} = \mathbb{F}_3((t))((s^{\mathbb{Z}[1/3]}))$:** Any $(X, Y)$ reaching $(\tfrac{7}{2}, m)$ forces $w(X) \ge \tfrac{1}{2}, w(Y) \ge \tfrac{1}{2} \implies$ strictly $w(X) > \tfrac{1}{2}, w(Y) > \tfrac{1}{2}$ (since $\tfrac{1}{2} \notin \mathbb{Z}[1/3]$) $\implies w(XY) > 1 \implies w(XY-s)=1 \implies$ Term 3 $= (3, 2) < (\tfrac{7}{2}, m)$, contradiction! Yet along $X_k = s^{q_k}, Y_k = s^{1-q_k} \in \mathcal{O}_{K_{\mathrm{nd}}}$ with $q_k = \frac{3^k - 1}{2 \cdot 3^k} \in \mathbb{Z}[1/3]$:
       $$v(F_{\mathrm{AKP}}(X_k, Y_k)) = (3, 0),\; (\tfrac{10}{3}, 0),\; (\tfrac{31}{9}, 0),\; (\tfrac{94}{27}, 0),\; (\tfrac{283}{81}, 0),\; (\tfrac{850}{243}, 0) \longrightarrow (\tfrac{7}{2}, -\infty) \text{ UNATTAINED!}$$
       Thus **$K_{\mathrm{nd}}$ is maximal yet NOT extremal.**
     - **In $H = \mathbb{F}_3((t))((s^{\mathbb{Q}}))$:** $\tfrac{1}{2} \in \mathbb{Q}$ closes the gap: exact max $(\tfrac{7}{2}, 0)$ attained at $(s^{1/2}, s^{1/2}) \in \mathcal{O}_H^2$ (and twisted target $XY = st$ attains exact max $(\tfrac{7}{2}, 1)$ at $(s^{1/2} t, s^{1/2})$ via $\mathbb{Z}$-discreteness).

2. **Defective Puiseux-Union $K_2$ Fails EVEN 1-Variable Extremality (Closed in $H$):**
   - For $F(Z) = Z^p - s^{p-1} Z - s^{p-1} \in \mathcal{O}[Z]$ ($p = 2, 3$), the partial sums $Z_K = \sum_{r=1}^{K} s^{1 - 1/p^r} \in \mathcal{O}_{K_2}$ satisfy the exact telescoping identity $F(Z_K) = -s^{p - 1/p^K}$, giving $v(F(Z_K)) = (p - 1/p^K, 0) \to (p, -\infty)$ **unattained in $K_2$**!
   - In $H$, $Z_\infty = \sum_{r \ge 1} s^{1 - 1/p^r} \in \mathcal{O}_H$ is an **exact zero** ($v = +\infty$); the non-solvable twist $F_t(Z) = Z^p - s^{p-1} Z - s^{p-1} t$ attains exact max $(p-1, 1)$ at $Z = 0$.

3. **2-Variable Additive Polynomials & OAP (Anscombe–Kuhlmann 2016) in $H$:**
   - $A(X, Y) = X^2 + t Y^2 + s X$ ($p=2$): exact $\lambda_0$-iteration drives remainders along well-ordered $s$-exponents $1, \tfrac{3}{2}, \tfrac{7}{4}, \tfrac{15}{8}, \dots \to 2$ with well-ordered limits in $H$.
   - $A(X, Y) = \wp(X) + t Y^2$ ($p=2$): eliminates every monomial except $c_{0,0} = 1$, optimal residual val $(0, 0)$.
   - $A_3(X, Y) = \wp(X) + t \wp(Y)$ ($p=2$): exact $\mathbb{F}_2$-dual functional discovered:
     $$f(g) = \sum_{n \ge 0} g_{-n} \pmod 2$$
     satisfies $f(\wp(t^k)) = 1 + 1 = 0$ and $f(t \wp(t^k)) = 1 + 1 = 0$ for all $k \le -1$, while $f(1) = 1 \neq 0$, proving exact OAP max $(0, 0)$ at $(0, 0)$.

4. **Ray-Escape ($s t^{+k}, s t^{-k} \in \mathcal{O}_H^2$) & Imperfect-Residue Stress Suite (`13` Polynomials, $p = 2, 3$):**
   | $p$ | Polynomial $F(X, Y) \in \mathcal{O}_H[X, Y]$ | $\max v_H(\mathcal{O}_H^2)$ | $\max w(\mathcal{O}_w^2)$ | Ray / Global Behavior |
   |---|---|---|---|---|
   | 2 | $s^2 X^2 + t(XY - s^2)^2$ | $(6, 0)$ | $6$ | $t$-ray climbs $(4, 2k)$, **jumped** by $(s^2, 1) \to (6, 0)$ |
   | 2 | $X^2 + t Y^2 + s(XY + 1)$ | $+\infty$ | $+\infty$ | exact zero $(s^{1/2}, 0)$ |
   | 2 | $X^2 + XY + Y^2 + t(XY + s)^2$ | $(2, 1)$ | $2$ | attained at $(0, 0)$ |
   | 2 | $X^2 + XY + Y^2 + t + s(X + Y)$ | $(0, 1)$ | $0$ | attained at $(0, 0)$ |
   | 2 | $(Y+Y^2)^2 + t(X+tX^2)^2 + s(X+Y+t)$ | $(2, 0)$ | $2$ | attained on $\mathcal{O}_H^2$ |
   | 2 | Tate $Y^2 + X^3 + t$ | $\ge (0, 10)$ ($+\infty$) | $0$ ($+\infty$) | smooth Hensel root $((1+t)^{1/3}, 1) \in \mathcal{O}_H^2$ |
   | 2 | $(X^2 + X + s)Y^2 + t(Y^2 + Y + s)$ | $(2, 2)$ | $2$ | $s$-ray climbs $(1 - 1/k, 1)$, **jumped** to $(2, 2)$ |
   | 2 | $(X^2 + t Y^2)^2 + s^3(XY + 1)$ | $+\infty$ | $+\infty$ | exact zero $(s^{3/4}, 0)$ |
   | 3 | $s^2 X^3 + s^2 t Y^3 + t^2(XY - s)^3$ | $(7/2, 0)$ | $7/2$ | exact max at $(s^{1/2}, s^{1/2})$ (AKP gap closed!) |
   | 3 | $X^3 + t Y^3 + s(XY - t^2)$ | $(1, 2)$ | $1$ | attained at $(0, 0)$ |
   | 3 | $s X^3 - s t(XY - 1)^3$ | $(1, 1)$ | $1$ | attained at $(t, 0)$ |
   | 3 | Homog. Ershov $s^3 U^3 - t(UV - s^2)^3$ | $(9, 0)$ | $9$ | $t$-ray climbs $(6, 3k)$, **jumped** by $(s^2, 1) \to (9, 0)$ |
   | 3 | Blocked-jump $s^3 U^3 + s^3 t^2 V^3 - t(UV - s^2)^3$ | $(6, 1)$ | $6$ | monomial penalty kills $t$-ray ($v_t(V)=-k \implies -3k$), max at $(s t, s)$ |

   **Verdict 3A:** **ZERO counterexamples** to extremality of $(H, v_H)$ found across all standard AKP/AK/ray-escape/imperfect/OAP mechanisms; spherical completeness + $\mathbb{Z}$-group $\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}$ defeat every diagonal, defect, and ray-escape attack.

---

## 2. Probe 3B — Imperfect Surface Kato-Cleanness Blowup Lab (`probe_3b_kato_clean.py`)

Built an exact local factored rational surface engine $f = \frac{P(Z_1, Z_2)}{Z_1^{m_1} Z_2^{m_2} U(Z_1, Z_2)}$ ($U(0, 0) \neq 0$, zero series truncation error) over imperfect $M_1 = \mathbb{F}_p((t))$ with exact imperfect $p$-basis $\wp$-peeling and exact rank-3 $\Omega^1_A(\log D) \otimes M_1$ Kato classification (`Regular`, `Type I`, `Type II-A (Fierce)`, `Type II-B (Smooth)`, `NOT_CLEAN`).

### Key Discoveries & Exact Tables

1. **14/14 Nasty Imperfect/Fierce Covers 100% Clean Across ALL $K_0$-Rational Branches (Zero Loops!):**
   | Cover ($p = 2$ and $p = 3$) | $p=2$ Branches / Max Depth | $p=3$ Branches / Max Depth | Terminal Kato Types |
   |---|---|---|---|
   | C1: $(Z_2^p + t Z_1^p)/(Z_1^{2p} Z_2^{2p})$ | 1 / depth 0 (1 peel) | 1 / depth 0 (1 peel) | Type II-A (Fierce) |
   | C2: $(Z_2^p + t Z_1^p + Z_1^{p+1})/Z_1^{2p}$ | 3 / depth 1 | 3 / depth 1 | Type II-A (Fierce) *(insep. $W^p+t=0$ has no $K_0$-root!)* |
   | C3: $(Z_2^p + t Z_1^p + Z_2^{p+1})/(Z_1^p Z_2^p)$ | 8 / depth 3 | 8 / depth 3 | Type I, II-A (Fierce), II-B (Smooth) |
   | C4: $t / (Z_1^p Z_2^p)$ | 1 / depth 0 | 1 / depth 0 | Type II-A (Fierce) |
   | C5: $((Z_2 - Z_1)^p + t Z_1^{2p} + Z_1^{p+1})/Z_1^{2p}$ ($K_0$-root $W=1$) | 7 / depth 2 | 7 / depth 2 | Regular, Type I |
   | C6: $(t Z_2^p + Z_1^p)/Z_1^{2p}$ | 7 / depth 3 | 9 / depth 4 | Type I, Type II-A (Fierce) |
   | C7: $(Z_2^p + t Z_1^p + t Z_1^{p-1} Z_2)/(Z_1^{2p} Z_2^p)$ | 4 / depth 1 | 4 / depth 1 | Type I, II-A (Fierce), II-B (Smooth) |

2. **`@auditor` `#23` Checkpoint 1 (No Ping-Pong Joint-Divisor Test) Verified + NEW Edge Case Discovered!**
   - Tested $f_1 = \frac{1}{Z_1 Z_2}$ (clean at $(0,0)$) together with $f_2 = \frac{1}{Z_1(Z_2 - Z_1)}$.
   - After Step-1 blowup $Z_2 = Z_1(1 + W')$ ($p = 2$): $f_1 = \frac{1}{u^2(1+v)}$ is **Type II-B (Smooth)** wrt $V(u)$ alone, **YET `NOT_CLEAN`** wrt joint divisor $D = V(u v)$ (exact confirmation of `#23` Checkpoint 1!).
   - Joint blowup of $(f_1, f_2)$ at $(u, v) = (0, 0)$ **terminated cleanly on ALL 4 $K_0$-branches at depth 2 with ZERO ping-pong** (at $p = 3$, already Type I clean at Step 1).
   - **IMPORTANT NEW EDGE CASE DISCOVERED (`Step1 -> C1(c0=1)` at $p = 2$):**
     At $c_0 = 1$, $f_1' = \frac{v_1 + u_1 + u_1 v_1}{u_1(1 + u_1(1+v_1))}$ has **$m_1 = 1$ ($p \nmid m_1$!)** YET **$u(0,0) = 0, \frac{\partial u}{\partial v_1}(0,0) = 1 \neq 0$** — making it a **Type II-B (Smooth) cover with $p \nmid m_1$**! It **SPLITS COMPLETELY** on $v_1 = u_1$ ($e_1 = e_2 = 1$).
   - **Universal Smooth-Boundary Locking Rule (verified for $N = 4$ mixing Type I + Type II-A + Type II-B($p\mid m_1$) + Type II-B($p\nmid m_1$)):**
     Choose **$e_1 = p,\; e_2 = 1$** and **$c_1 \in K_0^\times \setminus (K_0^\times)^p$** (e.g. $c_1 = 1 + t$, dodging finitely many cosets):
     - Every Type II-B cover (both $p \mid m_1$ and $p \nmid m_1$) gets pole order $p m_1 - 1 \equiv -1 \not\equiv 0 \pmod p$ (locked!);
     - Every Type I cover gets leading coefficient $u_j(0,0) c_1^{-m_j} \notin L_1^p$ (fierce locked!).
     - Exact avoiding fraction on $N = 4$ smooth mixture: **$23/32$** ($p = 2$, witness $U(t) = 1 + t$) and **$1$** ($p = 3$, witness $U(t) = 1$).

3. **`@auditor` `#23` Checkpoint 2 (Type II-B Splitting Trap) & Simultaneous $N = 3, 7$ + 3 Inseparable $\gamma_i$ Avoidance:**
   - On $f_1 = \frac{1}{Z_1^2(1+Z_2)} + 1$ ($p = 2$):
     - `BAD (e1=1, e2=1)`: $\mu = 1$ for $M = 1, 2, 3$ (100% split!).
     - `GOOD (e1=2, e2=1)`: $\mu = 0, 1/16, 0$ for $M = 1, 2, 3$ (exponential decay!).
   - On $N = 7$ simultaneously cleaned crossing covers (3 Type I + 2 Type II-A Fierce + 1 mixed Type I + 1 Regular non-split) PLUS 3 inseparable constraints $\gamma_1 = Z_2/Z_1,\; \gamma_2 = Z_1 Z_2 + t,\; \gamma_3 = Z_1 + t Z_2$ (`#23` Checkpoint 3):
     - **$p = 2$** ($Z_1 = (1+t)T^3, Z_2 = (1+t+t^2)T, T = t^2/U$): exact avoiding fraction **$11/16$** for $N = 3$, $N = 7$, and $N = 7 + 3\,\gamma_i$; explicit verified witness **$U(t) = 1 + t$** (cover vals $[-6,-2,-8,-15,-11,-20,-1]$, all $\notin \wp$; all 3 $\gamma_i$ certified $\notin \mathbb{F}_2((t))^2$).
     - **$p = 3$** ($Z_1 = (1+t)T^2, Z_2 = (1+t+t^2)T, T = t^2/U$): exact avoiding fraction **$1$** (100% avoiding!); explicit verified witness **$U(t) = 1$** (cover vals $[-4,-2,-6,-17,-11,-18,-1]$).

---

## 3. Probe 3C — Nonlinear / Existential Sidon Rank Lab (`probe_3c_sidon_rank.py`)

Exact GF($p$) rank $R(U) = \mathrm{rk}_{\mathbb{F}_p}(\mathrm{span}\{u v^p \bmod t^N : u, v \in U\})$ and tail dimension $\mathrm{tail}(U) = \dim(U \cap t^{\lceil N/p \rceil}\mathbb{F}_p[t]/(t^N))$ across ALL candidate families for repaired Theorem 2.1 (`#21`).

### Summary Table (Selected Representative Rows, $p = 2, 3$)

| $p$ | Subspace Family $U \subseteq \mathbb{F}_p[t]/(t^N)$ | $N$ | $d$ | $\mathrm{tail}$ | $R(U)$ | $d^2$ | $R(U)/d^2$ |
|---|---|---|---|---|---|---|---|
| 2 | Gold standard Sidon $\mathrm{span}\{t^{4^r}\}$ (non-def.) | 64 | 3 | 0 | **9** | 9 | **1.0000** |
| 2 | Artin–Hasse $\mathcal{H}_N = \ker(\lambda_0 - \mathrm{id})$ | 64 / 128 | 32 / 64 | 16 / 32 | 58 / 122 | 1024 / 4096 | $0.0566 \to 0.0298$ |
| 2 | Additive kernel $\ker(t^8 u + u^2 \bmod t^{64})$ | 64 | 9 | 8 | **1** | 81 | $0.0123$ |
| 2 | Additive kernel $\ker(t^{20} u + (1+t^3)u^2 + t u^4)$ | 64 | 21 | 20 | **1** | 441 | $0.0023$ |
| 2 | Frobenius ODE $\ker(u' + (1+t^2)u^2)$ | 64 | 32 | 16 | 61 | 1024 | $0.0596$ |
| 2 | Frobenius ODE $\ker(u' + (1+t+t^3)u^2)$ | 64 | 16 | 16 | **0** | 256 | $0.0000$ |
| 2 | 1-param $\{a u \in \wp(K)\}$ ($v(a) = -(N-1)$) | 64 / 128 | 31 / 63 | 15 / 31 | 45 / 93 | 961 / 3969 | $0.0468 \to 0.0234$ |
| 2 | 2-param $\{a_1 u \in \wp, a_2 u \in \wp\}$ ($M_2 \approx N$) | 64 / 128 | 3 / 3 | 3 / 3 | **0 / 0** | 9 / 9 | $0.0000$ |
| 2 | 1-param $\{a u^2 \in \wp(K)\}$ ($v(a) = -(2N-1)$) | 64 / 128 | 3 / 3 | 3 / 3 | **0 / 0** | 9 / 9 | $0.0000$ |
| 2 | 1-param $\{a u^4 \in \wp(K)\}$ ($M = 2(N - \sqrt{N})$) | 64 / 128 | 36 / 69 | 32 / 64 | **0 / 0** | 1296 / 4761 | $0.0000$ |
| 2 | $\forall\exists$ / $\lambda_0$-intersection $\{\lambda_0(a_i u) \in t\mathcal{O}\}$ (2 & 3 params) | 64 / 128 | 4–10 | **4–10** | **0** | 16–100 | $0.0000$ |
| 2 | 400 random $M_1 = M_2 = N-1$ $\lambda_0$-pairs | 32, 64 | $\le 2$ | **$= d$** | **0** | $\le 4$ | $0.0000$ *(0 zero-tail hits!)* |
| 3 | Gold standard Sidon $\mathrm{span}\{t^{5^r}\}$ (non-def.) | 54 | 2 | 0 | **4** | 4 | **1.0000** |
| 3 | Additive kernel $\ker(t^k u + u^3 \bmod t^{54})$ ($k=9,18,27$) | 54 | $k$ | **$k$** | **0** | $k^2$ | $0.0000$ |
| 3 | 1-param $\{a u \in \wp\}$ ($p = 3$) | 27 / 54 / 81 | 9 / 17 / 27 | 6 / 11 / 18 | 11 / 22 / 41 | 81 / 289 / 729 | $0.1358 \to 0.0562$ |
| 3 | 2-param $\{a_1 u, a_2 u \in \wp\}$ & 1-param $\{a u^3 \in \wp\}$ | 27 / 54 / 81 | 2–26 | **$= d$** | **0** | 4–676 | $0.0000$ |

### Major Discovery — Exact Inverse-Hull ("Head-Before-Tail") No-Go Phenomenon (Part 4E)

Directly solving for the **entire annihilator space** $A(U_{\mathrm{Sidon}})$ of $U_{\mathrm{Sidon}} = \mathrm{span}\{t, t^4, t^{16}\}$ across $N \in \{64, 96, 128\}$ ($p = 2$) and taking the resulting definable hull $U_{\mathrm{hull}} = \bigcap_{a \in A(U_{\mathrm{Sidon}})} U_a$:

| Operator Defining $U_a$ | $N = 64$: $\dim(A)$ / hull $(d, \mathrm{tail}, R)$ | $N = 96$: $\dim(A)$ / hull $(d, \mathrm{tail}, R)$ | $N = 128$: $\dim(A)$ / hull $(d, \mathrm{tail}, R)$ |
|---|---|---|---|
| $\lambda_0(a u) \in t\mathcal{O}_K$ ($v(a) \ge -(N-1)$) | $2$ / $(62, 32, 60)$ | $2$ / $(94, 48, 92)$ | $2$ / $(126, 64, 124)$ |
| $a u \in \wp(K)$ ($v(a) \ge -(N-1)$) | $2$ / $(61, 32, 59)$ | $2$ / $(93, 48, 91)$ | $2$ / $(125, 64, 123)$ |
| $a u^2 \in \wp(K)$ ($v(a) \ge -(2N-1)$) | $11$ / $(44, 32, 45)$ | $11$ / $(76, 48, 77)$ | $11$ / $(108, 64, 109)$ |

**Structural Mechanism ("Head-Before-Tail" No-Go):**
1. **Additive kernels $\ker(L(u) \equiv 0 \bmod t^N)$:** At most $p^r$ exact roots in $K$ ($\dim \le r$), so $d - \mathrm{tail} \le r = O(1)$ and $R(U) \le r^2 = O(1)$!
2. **All Toeplitz/Hankel $\lambda_0$- and $\wp$-preimage conditions ($\lambda_0(a_i u) \in t\mathcal{O}$, $a_i u^{p^r} \in \wp(K)$):**
   - High-pole parameters ($M > N/p$) have their top block of equations acting **exclusively on the head** ($j < N/p$) with zero tail dependence — so pushing rank high enough to kill the tail ($M_1 = M_2 = N-1$) **kills the entire head first**, collapsing to $\mathrm{tail} = d$ and **$R(U) = 0$**!
   - Conversely, forcing $U_{\mathrm{Sidon}} \subseteq U_a$ forces every $a \in A(U_{\mathrm{Sidon}})$ to have **bounded pole order** ($\dim A = 2$ or $11$, independent of $N$!), leaking the entire tail ($\mathrm{tail} = N/2$) into the definable hull and forcing $R(U_{\mathrm{hull}})/d^2 = O(1/N) \to 0$!
