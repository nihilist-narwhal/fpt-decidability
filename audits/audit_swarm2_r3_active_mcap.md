# Hostile Audit Report R3-2: `phase4_r4_cf_engine/ACTIVE_MCAP_THEOREM_AND_STRESS.md` (`#42`)

**Auditor:** `hostile-referee` (Dedicated Adversarial Auditor — `CF_SPINE` Standard)
**Target document:** [ACTIVE_MCAP_THEOREM_AND_STRESS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/ACTIVE_MCAP_THEOREM_AND_STRESS.md) (`@p2-wild-explorer`, Round 3 `#42`)
**Worker verification script:** [verify_p2_active_mcap.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_active_mcap.py) — independently re-run: `PASS L1=118 L2=27 L3=660 TOTAL=805`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**
**Hostile audit script:** [audit_swarm2_r3_checks.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/audit_swarm2_r3_checks.py) (`Suite R3-2`, zero-import, zero-float, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**, **`EXIT=0`**)

---

## Executive Verdict Table

| Claim | Location | Author Label / Tag | Hostile Verdict | Status / Required Patch |
|---|---|---|---|---|
| **Theorem AM-1(a), (b), (c.1)** (`k=1` law, boundaries, `c \notin I`) | L49–73, L80–97 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | Airtight across all $p \ge 2$, arbitrary rank $\Gamma_w$; minor nit on allowing $P_j = 0$ ($j \neq c$). |
| **Theorem AM-1(c.2)–(c.3)** ($k \ge 2$ `c \in I` law & monotonicity) | L74–78, L99–101 | `[Proved here]` `(U-large)` | **`[Gap]`** (`Catch AM1-1`) | **Explicit all-$p$ counterexample** to L78 when two $I_1, I_2 \ni c$ tie ($w_{\min J}: 1 \to 2$); 1-line fix drops "unique" and strengthens (c.2). |
| **Theorem AM-2(a)** (Mod-$p$ $y_5$-floor-breaking) | L113–120, L138 | `[Proved here]` `(U-large)` | **`[Proved]`** `(U-large)` | Exact identity; minor wording tightening on L120 (drop unconditional "directly to $0$"). |
| **Theorem AM-2(b)** (Symbolic 5-step `SMOOTH@5` on $F_{r,s,N}$) | L122–170 | `[Proved here]` `(U-large)` | **`[Gap]`** (2 minor surgical fixes: `Catch AM2-1`, `Catch AM2-2`) | Theorem core is **TRUE** even at sharp boundaries $(1,0,5), (1,1,6), (3,0,6)$, but L130 $w(P_4)=24\delta$ violates $\dot{P} \in \mathfrak{m}_w^5$ under zero-shift $w_4=1$ (`Catch AM2-1`), and L156 miscomputes AS valuation as $\ge 15\delta$ instead of $\ge 11\delta$ (`Catch AM2-2`). |
| **Proposition AM-3** (Pure-$p$-power parity & `(5'')` complementarity) | L179–193 | `[Proved here]` `(U-pbasis)` | **`[Gap]`** (`Catch AM3-1`, `Catch AM3-2`, `Catch AM3-3`) | **Three genuine catches** with explicit counterexamples: missing $\mathcal{O}_w = \mathcal{O}_w^p[t]$ hypothesis (`Catch AM3-1`), rank-1 Hahn `$s^{p\gamma}$` proof leak (`Catch AM3-2`), and false L183 equivalence `w(u^{p-1} y_5) > w(y_5^p)` (`Catch AM3-3`: explicit $\mathbb{F}_2[y_1,y_2,y_5]$ floor-shatter $15 \to 5$). All 3 have clean 1-line fixes! |
| **Part II (`M1`–`M4`, `W1`–`W13`, §6 frontier)** | L198–224 | `[Verified on examples]` / `[Open]` | **`[Verified on examples]` / `[Open]`** | Honest, well-scoped, no overclaims. |

---

## Detailed Findings & Explicit Counterexamples

### 1. `Catch AM1-1` (`[Gap]` on `Theorem AM-1(c.2)–(c.3)`, L74–78)

**What fails.** Line 78 asserts:
> "Monotonicity $w_{\min J}(\mathbf{E}', \tilde{P}) \le w_{\min J}(\mathbf{E}, P) - v_c$ is guaranteed whenever every minimizing $k$-tuple $I_*$ with $c \notin I_*$ satisfies $\sum_{j \in I_*} w_j \le M - 1$, and every **unique** minimizer $I_* \ni c$ satisfies $\sum_{j \in I_* \setminus \{c\}} w_j \le M - 1$ (universally ensured if the sum of the $k$ largest non-center weights is $\le M - 1$)."

Because of the qualifier **"unique"**, when **two or more** minimizing $k$-tuples $I_1, I_2 \ni c$ tie for $w_{\min J}(\mathbf{E}, P)$ while no minimizing $k$-tuple avoids $c$, both hypotheses of the main sentence hold **vacuously** — imposing no upper bound on $\sum_{j \in I_* \setminus \{c\}} w_j$ — and $w_{\min J}$ can stay flat or **strictly increase**!

**Explicit Universal Counterexample (all $p \ge 2$, arbitrary rank $\Gamma_w$, verified in `Suite R3-2A`):**
Let $k = 2, N = 3$, $s \in \mathfrak{m}_w \setminus \{0\}$ with $v_s := w(s) > 0$, center $c = 1$, $P = (s, s^4, s^4) \in \mathfrak{m}_w^3$, and $\mathbf{w} = (1, 3, 3)$ ($P$-admissible since $3 v_s < 4 v_s$, zero shifts). Set:
$$E_0(y_1, y_2, y_3) := s y_1 - y_1^2, \qquad E_1(y_1, y_2, y_3) := s^5 y_1 - s^4 y_1^2 + y_2 - y_3.$$
- $E_0(P) = s^2 - s^2 = 0$, $E_1(P) = s^6 - s^6 + s^4 - s^4 = 0$, $m_0 = \min(1, 2) = 1$, $m_1 = \min(1, 2, 3, 3) = 1$, so $M = 2$.
- For **every** characteristic $p \ge 2$, $\partial_{y_1} E_0(P) = s - 2s = -s$ (nonzero even at $p = 2$, where $-s = s$!), so the Jacobian at $P$ is
  $$\begin{pmatrix} -s & 0 & 0 \\ -s^5 & 1 & -1 \end{pmatrix},$$
  giving $J_{\{1,2\}}(P) = -s$, $J_{\{1,3\}}(P) = s$, $J_{\{2,3\}}(P) = 0$.
- Thus $w_{\min J}(\mathbf{E}, P) = v_s$, achieved **jointly** by $I_1 = \{1, 2\}$ and $I_2 = \{1, 3\}$ (no minimizer avoids $c = 1$, and no unique minimizer exists -> L78's main-sentence hypotheses hold vacuously!).
- After the blowup $y_1 = \tilde{y}_1, y_2 = \tilde{y}_1^3 \tilde{y}_2, y_3 = \tilde{y}_1^3 \tilde{y}_3$, $\tilde{P} = (s, s, s) \in \mathfrak{m}_w^3$:
  $$E_0' = s - \tilde{y}_1, \qquad E_1' = s^5 - s^4 \tilde{y}_1 + \tilde{y}_1^2 \tilde{y}_2 - \tilde{y}_1^2 \tilde{y}_3,$$
  with Jacobian $\begin{pmatrix} -1 & 0 & 0 \\ -s^4 & s^2 & -s^2 \end{pmatrix}$ at $\tilde{P}$, giving $J'_{\{1,2\}}(\tilde{P}) = -s^2$, $J'_{\{1,3\}}(\tilde{P}) = s^2$, $J'_{\{2,3\}}(\tilde{P}) = 0$, so
  $$w_{\min J}(\mathbf{E}', \tilde{P}) = 2 v_s > v_s = w_{\min J}(\mathbf{E}, P)$$
  **strictly increases!** (And at $\mathbf{w} = (1, 2, 2)$, $w_{\min J}$ stays flat $v_s \to v_s$, still refuting $\le w_{\min J} - v_c$.)

**Why the parenthetical in L78 IS true, and the exact 1-line fix (strictly strengthening (c.2) and repairing (c.3)):**
For any $I_* \ni c$, every $j \notin I_*$ produces a $k$-tuple $I_{*,c} \cup \{j\}$ **not containing $c$**. Thus in (c.2) (L76–77), cancellation is forbidden not merely when $I_*$ is the *unique* minimizer, but whenever **$I_* \ni c$ minimizes $w_{\min J}(\mathbf{E}, P)$ and no $k$-tuple avoiding $c$ achieves $w_{\min J}(\mathbf{E}, P)$**. Updating (c.2) to that condition and replacing "every unique minimizer $I_* \ni c$" in (c.3) L78 by **"every minimizing $k$-tuple $I_* \ni c$ (when no minimizer avoids $c$)"** (or "at least one minimizing $I_* \ni c$") makes both (c.2) and (c.3) 100% `[Proved]`.

*(Minor audit confirmation on §1 L43: since $w_c = 1$, $\alpha_c = m_r - \sum_{j \neq c} w_j \alpha_j$ is uniquely determined on the hyperplane $\alpha \cdot \mathbf{w} = m_r$, so $\mathrm{in}_{\mathbf{w}}(E_r)(1, (\tilde{a}_j + \tilde{y}_j)_{j \neq c}) \not\equiv 0$ for every nonzero $E_r$; hence $m_{\mathbf{w}}(E_r)$ is always the exact order of $\tilde{y}_c$ in $E_r(\mathbf{y}(\tilde{\mathbf{y}}))$, even with nonzero shifts $\tilde{a}_j$. Minor nit: allow $v_j \in \Gamma_{w, > 0} \cup \{\infty\}$ for $j \neq c$ in §1 L31 so Theorem AM-1 composes seamlessly when a post-shift coordinate lands on $0$.)*

---

### 2. `Catch AM2-1` & `Catch AM2-2` (2 minor surgical fixes on `Theorem AM-2(b)`, L122–170)

All 5 blowup formulas, weights, $e_0 \in \{2, 3\}$ branches, and $(1 + \hat{y}_5 \check{y}_1(1+\bar{y}_2))^{r+4}$ $\partial_{\dot{y}_5}$-derivatives in `Theorem AM-2(b)` were verified term-by-term and symbolically in `Suite R3-2B` at the **sharpest possible boundaries** $(r,s,N) \in \{(1,0,5), (1,1,6), (3,0,6)\}$ (note `verify_p2_active_mcap.py` only tested $N \ge k_0 + 2$ for odd $s+r$, missing $(1,0,5)$!). Two small fixes are needed:

1. **`Catch AM2-1` (Boundary $w(P_4) = 24\delta$ violates $\dot{P} \in \mathfrak{m}_w^5$):** L130 allows $w(P_4) = 24\delta$, giving $w(\tilde{y}_4) = 8\delta = w(\tilde{y}_2)$ after Step 0 -> 1. L149 then sets $w_4 = 1$ with **zero shift** $\tilde{y}_4 = \tilde{y}_2 \hat{y}_4$, which yields $w(\hat{P}_4) = 0$ ($\hat{P}_4 \in \mathcal{O}_w^\times \setminus \mathfrak{m}_w$), contradicting Definition 1.1 (L40–42: $\tilde{P} \in \mathfrak{m}_w^N$) and L163 ($\dot{P} \in \mathfrak{m}_w^5$).
   - **Cleanest 1-line fix (verified in `Suite R3-2B`):** Simply set **$w_4 = 0$** in Step 1 -> 2 ($\mathbf{w} = (2, 1, 0, 0, w_{5,1})$)! Then $\tilde{y}_4$ stays untouched with $w(\tilde{y}_4) \ge 8\delta > 0$, the $\tilde{y}_4^4$ coefficient becomes $\tilde{y}_2^{12}$ in $F_2$, $\hat{y}_5^8 \check{y}_2^{12}$ in $F_3$, $\check{y}_1^{10} \hat{y}_5^8$ in $F_4$, and $\check{y}_1^{16} \dot{y}_5^8$ in $F_5$ — keeping $\dot{P} \in \mathfrak{m}_w^5$ unconditionally for all $w(P_4) \ge 24\delta$! (Alternatively, require $w(P_4) > 24\delta$ or shift $\tilde{y}_4 = \tilde{y}_2(\tilde{a}_4 + \hat{y}_4)$ when $w(P_4) = 24\delta$.)
2. **`Catch AM2-2` (Arithmetic slip in proof L156):** L156 claims the AS linear term $\hat{y}_5^{2M_0 + w_{5,1} - 7} \check{y}_2^{2M_0 + w_{5,1} - 4}(\dots)$ in $F_3$ has valuation "$\ge 15\delta$ since $2M_0 + w_{5,1} - 7 \ge 1$ and $2M_0 + w_{5,1} - 4 \ge 4$." Since $w(\hat{y}_5) = 7\delta$ and $w(\check{y}_2) = \delta$, the true lower bound is
   $$1 \cdot 7\delta + 4 \cdot \delta = \mathbf{11\delta} \quad (\text{attained at } (r,s,N) = (1,0,5) \text{ and } (3,0,6) \text{ where } M_0 = 4, w_{5,1} = 0),$$
   not $15\delta$. Since $11\delta > 10\delta$, the balancing step $w(\check{y}_1^2 + \check{y}_2^2) = 10\delta$ still goes through cleanly! Also note on L156 that for $e_0 = 2$ (even $s+r$), $(1 + \hat{y}_5^2\check{y}_1)^2 - 1 = \hat{y}_5^4 \check{y}_1^2$ puts that term at $32\delta$ (even deeper than $17\delta$).

*(Minor wording nit on `Theorem AM-2(a)` L120: replace "reduce $w(\partial_{\tilde{y}_5} F_s')$ by $-m_{\mathbf{w}} v_j$ per step directly to $0$" with "reduce $w(\partial_{\tilde{y}_5} F_s')$ by $-m_{\mathbf{w}} v_j$ per step (by Theorem AM-1(a.1))", since subsequent blowups need not reach $0$ if Premature Fiber Drop triggers $m_{\mathbf{w}} = 0$ as in `M1`/`M3`.)*

---

### 3. `Catch AM3-1`, `Catch AM3-2`, & `Catch AM3-3` (`[Gap]` on `Proposition AM-3`, L179–193)

Three distinct gaps appear in `Proposition AM-3`:

1. **`Catch AM3-1` (Part 2 missing hypothesis — $H(\mathbf{b}) = H_0^p + \sum_{j=1}^{p-1} t^j H_j^p$ FAILS under L179):**
   L179 only assumes char $p \ge 2$, residue field $k_w = \mathbb{F}_p((t))$ (or any field with $p$-basis $\{t\}$), and $H(\mathbf{b}) \in \mathcal{O}_w[b_1^p, \dots, b_{N-1}^p]$.
   - **Explicit Counterexample (verified in `Suite R3-2C`):** Let $K_2 = \mathbb{F}_p((t))((s))$ with $w = v_s$ ($\Gamma_w = \mathbb{Z}$, $k_w = \mathbb{F}_p((t))$ has $p$-basis $\{t\}$), and $H(b_1) = s b_1^p \in \mathcal{O}_w[b_1^p]$. Every $t^j c_j^p$ ($c_j \in \mathcal{O}_w$) has $s$-valuation in $p\mathbb{Z}$, whereas $v_s(s) = 1 \not\equiv 0 \pmod{p}$, so $s \notin \mathcal{O}_w^p[t]$ and NO decomposition $H = H_0^p + \sum_{j=1}^{p-1} t^j H_j^p$ with $H_j \in \mathcal{O}_w[\mathbf{b}]$ exists! (Even with $p$-divisible $\Gamma_w = \mathbb{Z}[1/p]$, taking $K_2 = \mathbb{F}_p((t))(s^{1/p^\infty}, \theta)$ for transcendental $\theta \in \mathcal{O}_w$ gives $[K_2 : K_2^p] > p$ and $\theta b_1^p \notin \mathcal{O}_w^p[t][b_1^p]$.)
   - **Exact 1-line fix:** Add the hypothesis **$\mathcal{O}_w = \mathcal{O}_w^p[t]$** (equivalently, $[K_2 : K_2^p] = p$ with $p$-basis $\{t\} \subset \mathcal{O}_w^\times$ whose residue $\bar{t}$ is a $p$-basis of $k_w$, and $\Gamma_w = p\Gamma_w$ — which holds for Pillar 2's coarse valuation $w$ on any $K_2 \equiv \mathbb{F}_p((t))$ because $K_2 = K_2^p[t]$ and $\Gamma_w = \Gamma_{v_2}/\mathbb{Z}$ is $p$-divisible!), OR hypothesize directly that $H(\mathbf{b}) \in \mathcal{O}_w^p[t][b_1^p, \dots, b_{N-1}^p]$ (which holds automatically when $H \in K_1[b_1^p, \dots, b_{N-1}^p]$ for $K_1 = \mathbb{F}_p((t))$!).

2. **`Catch AM3-2` (Part 2 proof L192 rank-1 Hahn leak `s^{p\gamma}`):**
   L192 normalizes $S = \sum_{j=1}^{p-1} t^j H_j(P)^p$ by "$s^{p\gamma}$", which assumes a rank-1 Hahn uniformizer $s$ not present in a general valued field $(K_2, w)$.
   - **Exact rank-free 2-line fix:** Pick $j_0 \in \{1, \dots, p-1\}$ minimizing $w(H_j(P))$ (since $S \neq 0$). Dividing $S$ by $H_{j_0}(P)^p$ gives $\sum_{j=1}^{p-1} t^j (H_j(P)/H_{j_0}(P))^p \in \mathcal{O}_w$, whose residue in $\bigoplus_{j=1}^{p-1} \bar{t}^j k_w^p$ is nonzero (the $j_0$-th coefficient is $1 \neq 0$). Hence $w(S) = p w(H_{j_0}(P))$, forcing $w(y_5') = w(H_{j_0}(P))$ and $H_j(P)/y_5' \in \mathcal{O}_w$ for all $j$; dividing $(y_5')^p - u^{p-1} y_5' = S + u^{p-1} H_0(P)$ by $(y_5')^p$ and reducing mod $\mathfrak{m}_w$ yields $1 = \sum_{j=1}^{p-1} \bar{t}^j \overline{(H_j(P)/y_5')}^p \in \bigoplus_{j=1}^{p-1} \bar{t}^j k_w^p$, contradiction! *(Also worth noting as a brief remark that when $S \not\equiv 0$ and $w(S(P)) > w(u(P)^{p-1} H_0(P))$, the equation behaves like Subcase 2i, whereas equality $w(S(P)) = w(u(P)^{p-1} H_0(P))$ is the third regime.)*

3. **`Catch AM3-3` (Part 1 L183 false parenthetical equivalence `(i.e., w(u^{p-1} y_5) > w(y_5^p))`):**
   L183 asserts that "whenever the non-AS terms determine $m_{\mathbf{w}}$ **(i.e., $w(u^{p-1} y_5) > w(y_5^p)$)**, $m_{\mathbf{w}} \equiv 0 \pmod{p}$ and every strict-transform $y_5$-exponent satisfies $e_5(\alpha) \equiv 0 \pmod{p}$." Valuation dominance $w(u(P)^{p-1} P_5) > w(P_5^p)$ does **NOT** imply polynomial-weight dominance $m_{\mathbf{w}}(u^{p-1} y_5) \ge \min(p, m_{\mathbf{w}}(H))$ whenever some variable in $u$ has $v_j < v_5$ (forcing $w_j = 0$) or $u$ has coefficients in $\mathfrak{m}_w$!
   - **Explicit $\mathbb{F}_2[y_1, y_2, y_5]$ Counterexample (verified in `Suite R3-2C`):**
     Take $p = 2$, $F(y_1, y_2, y_5) = y_5^2 + y_1^3 y_5 + y_2^2 = 0$ ($H = y_2^2 \in \mathcal{O}_w[y_1^2, y_2^2]$, $u = y_1^3$), at $P = (s^5, s^{10}, s^{10} + s^{25/2} + \dots)$ ($v_1 = 5, v_2 = 10, v_5 = 10$).
     - Strictly wild AS: $w(u(P) P_5) = 15 + 10 = 25 > 20 = w(P_5^2)$!
     - $P$-admissible blowup centered at $y_5$ with $\mathbf{w} = (0, 1, 1)$ ($w_1 = 0$ forced by $v_1 = 5 < 10 = v_5$) and shift $y_2 = \tilde{y}_5(1 + \tilde{y}_2)$:
       - $m_{\mathbf{w}}(y_5^2) = 2$, $m_{\mathbf{w}}(y_2^2) = 2$, **$m_{\mathbf{w}}(y_1^3 y_5) = 3(0) + 1 = 1 < 2$**!
       - Thus **$m_{\mathbf{w}}(F) = 1 \not\equiv 0 \pmod{2}$** and **$e_5(y_2^2) = 2 - 1 = 1 \not\equiv 0 \pmod{2}$**!
       - Strict transform: $F' = \tilde{y}_5 + y_1^3 + \tilde{y}_5(1 + \tilde{y}_2)^2 = y_1^3 + \tilde{y}_5 \tilde{y}_2^2$, giving $\partial_{\tilde{y}_5} F'(\tilde{P}) = \tilde{P}_2^2$ with valuation $2(5/2) = 5 \ll 15 = w(u(P))$ — **shattering the floor without any Cartier shift on $y_5$!**
   - **Exact 1-line fix:** Replace "(i.e., $w(u^{p-1} y_5) > w(y_5^p)$)" with the actual polynomial-weight hypothesis **$m_{\mathbf{w}}(u^{p-1} y_5) \ge \min(p, m_{\mathbf{w}}(H))$** (and for sequences of blowups, require $m_{\mathbf{w}}(u_s^{p-1} y_5) \ge \min(p w_5, m_{\mathbf{w}}(H_s))$ at every step — under which base shifts $(\tilde{a}_j + \tilde{b}_j)^p = \tilde{a}_j^p + \tilde{b}_j^p$ preserve $H_s \in \mathcal{O}_w[\mathbf{b}^p]$ inductively!).

---

## Patch Checklist for `@p2-wild-explorer` to Reach 100% `[Proved]` Sign-Off

1. **`AM-1(c.2)–(c.3)` (`Catch AM1-1`):** Strengthen (c.2) to "whenever $I_* \ni c$ minimizes $w_{\min J}$ and no minimizer avoids $c$", and drop "unique" in (c.3) L78.
2. **`AM-2(b)` (`Catch AM2-1`, `Catch AM2-2`):** Fix $w(P_4) = 24\delta$ boundary (e.g. set $w_4 = 0$ in Step 1 -> 2), fix L156's `>= 15\delta` to `>= 11\delta`, and add sharp boundaries $(1,0,5), (1,1,6)$ to `verify_p2_active_mcap.py` `L2`. (And tighten L120 wording in `AM-2(a)`.)
3. **`AM-3` (`Catch AM3-1`, `Catch AM3-2`, `Catch AM3-3`):** Add $\mathcal{O}_w = \mathcal{O}_w^p[t]$ (or $H \in \mathcal{O}_w^p[t][\mathbf{b}^p]$) to Part 2; replace `$s^{p\gamma}$` in L192 with the 2-line rank-free $H_{j_0}(P)^p$ / $(y_5')^p$ division proof; replace L183's `(i.e., w(u^{p-1} y_5) > w(y_5^p))` with the polynomial-weight hypothesis $m_{\mathbf{w}}(u^{p-1} y_5) \ge \min(p w_5, m_{\mathbf{w}}(H))$.

---

## Post-Patch Re-Audit & Final Sign-Off (`#49`)

Re-audited patched [ACTIVE_MCAP_THEOREM_AND_STRESS.md](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/phase4_r4_cf_engine/ACTIVE_MCAP_THEOREM_AND_STRESS.md) and independently re-executed [verify_p2_active_mcap.py](file:///Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/notes/verify_p2_active_mcap.py):
- **`Catch AM1-1` SEALED (`L76–81, L104`):** (c.2) strengthened to "whenever $I_* \ni c$ minimizes $w_{\min J}$ and no $k$-tuple avoiding $c$ achieves $w_{\min J}$"; "unique" dropped in (c.3); tied-minimizer counterexample cited and regression-tested (`L1F`).
- **`Catch AM2-1` & `Catch AM2-2` SEALED (`L152–172`):** $w_4 = 0$ in Step 1 $\to$ 2 keeps $\dot{P} \in \mathfrak{m}_w^5$ unconditionally at $w(P_4) = 24\delta$ with exact updated $\tilde{y}_4^4$ exponents ($\tilde{y}_2^{12} \to \hat{y}_5^8 \check{y}_2^{12} \to \check{y}_1^{10} \hat{y}_5^8 \to \check{y}_1^{16} \dot{y}_5^8$); L159 AS lower bound corrected to $11\delta > 10\delta$ (and $32\delta$ for $e_0 = 2$); sharp boundaries $(1,0,5), (1,1,6), (3,0,6)$ added to `L2`; L123 wording tightened.
- **`Catch AM3-1`, `AM3-2`, `AM3-3` SEALED (`L182–203`):** Added $\mathcal{O}_w = \mathcal{O}_w^p[t]$ (or $H \in \mathcal{O}_w^p[t][\mathbf{b}^p]$) to Part 2; replaced `$s^{p\gamma}$` with the rank-free $H_{j_0}(P)^p / (y_5')^p$ proof; replaced `(i.e., w(u^{p-1}y_5) > w(y_5^p))` with the exact polynomial-weight condition $m_{\mathbf{w}}(u^{p-1} y_5) \ge \min(p w_5, m_{\mathbf{w}}(H))$ (with `L3A-bis` regression).
- **Independent Gate:** `PASS L1=121 L2=42 L3=661 TOTAL=824`, **`EXIT=0`**, **`STRICT_AST8 = 0/0/0/0/0/0/0/0`**.
- **FINAL VERDICT:** **100% `[Proved]` SIGNED OFF** (`Theorem AM-1`, `Theorem AM-2(a)-(b)`, `Proposition AM-3`; Part II `[Verified on examples]` / `[Open]`).
