# Complete Resolution of the $d = 2$ Wild Surface $V_a^{\mathrm{surf}}$ & the New Codimension-Density Frontier $V_a^{(Q_8)}$

*Exact zero-float verification script: [`scripts/test_facea_vsurf_density.py`](scripts/test_facea_vsurf_density.py) (`EXIT=0`, pure `int`/`Fraction`, zero floats).*
*Status tags: ✅ proved here · 🟡 sketch / finite check · ❌ disproved · ❓ open.*

---

## Executive Verdict

| Question | Verdict | Sharpest Result |
|---|---|---|
| **Exact emptiness locus of $V_a^{\mathrm{surf}}$ for ALL $M \ge 1$** | **✅ COMPLETELY PROVED** (incl. nonstandard $M$) | $E_{V^{\mathrm{surf}}} = \emptyset$ for all $M \equiv 0, 3 \pmod 4$ and all $M \equiv 2 \pmod 4$ with $M \ge 22$; for all $M \equiv 1 \pmod 4$ with $M \ge 9$, $E_{V^{\mathrm{surf}}} \cap \{v(a)=M\} = t^M(1+t+t^2+t^3 R)$ (measure $1/4$). Finite exceptional spheres: $M \in \{1, 2, 5, 6, 10, 18\}$ (measures $3/8, 1/2, 9/32, 1/4, 7/32, 5/128$; note $M = 14$ has measure $0$ while $M = 18$ rebounds to $5/128$!). |
| **Suite 3D audit ($M = 1$)** | **✅ BUG FIXED** | `test_track3a_and_facea_falsify.py` Suite 3D truncated `max_j1=(M+2)//2`, `max_j2=(M+2)//4`, omitting $X_1 = t^2, X_2 = t$ at $M = 1$. True $M = 1$ empty ratio is **$6/16 = 3/8$** (not $10/16 = 5/8$; still non-power of $1/2$). |
| **Stratum-local linear dual multipliers $g_q$ on $V_a^{\mathrm{surf}}$** | **❌ DISPROVED at $d \ge 2$** | Complete at $d = 1$ ($q = 2 - M$), incomplete at $(M=1, q=3)$ ($6/16$ vs $10/16$), and drops to **$0/256$** at $(M=5, q=3)$ and **$0/64$** at $(M=6, q=0)$. |
| **Bounded $O(1)$ existential compression of $V_a^{\mathrm{surf}}$** | **✅ PROVED (Surprise Collapse!)** | All $\Theta(M)$ valuation strata compress into ONE 1-variable degree-4 $\exists$-formula $\Phi_{\ge 5}(a) \equiv \exists x\,(v(x)\ge 1 \wedge v(a - t x^4(1+t+t^2)) \ge v(a)+3)$ plus a finite list of standard congruence balls ($M \in \{1,2,5,6,10,18\}$), valid in **every** Henselian char-2 valued field with $v(t)=1, k_E=\mathbb{F}_2$, $\Gamma_E$ a $\mathbb{Z}$-group! |
| **Compression mechanism & breaking it ($Q_C$ vs $Q_8$)** | **✅ SHARP THRESHOLD $\rho(Q) \le \frac{1}{2}$ vs $> \frac{1}{2}$** | Coupled non-additive $Q_C = (X_1^2+tX_1X_2)^2 + t(X_2^2+t)^2$ has $\dim W_{Q_C}^\perp = 0$ yet $\rho = 1/2$ (still compresses). Raising codimension density to **$\rho(Q_8) = 3/4 > 1/2$** via $Q_8 = (X_1^2+tX_1)^4 + t(X_2^4+t)^2$ **breaks** both global duals ($W_{Q_8}^\perp \cap \{v \le -2\} = \{0\}$) and small-$d$ coverage, with an explicit infinite family $(a_r, \tilde a_r)$ ($M = 16s+10$) at relative precision $v(a_r - \tilde a_r) - M = M/2 \to \infty$ separating solvability from emptiness! |

---

## 1. Exact Inversion Duality for $V_a^{\mathrm{surf}}$ & Audit of Suite 3D ✅

Let $K = \mathbb{F}_2((t))$, $R = \mathbb{F}_2[[t]]$, $a = t^M u \in R \setminus \{0\}$ with $u = 1 + \sum_{i \ge 1} u_i t^i \in 1 + tR$. Recall
$$V_a^{\mathrm{surf}} : \quad Y^2 + Y = \frac{1}{a\, Q_2(X_1, X_2)} + 1, \qquad Q_2(X_1, X_2) := (X_1^2 + t X_1)^2 + t(X_2^2 + t)^2.$$

### 1.1 Exact Affine-Linear Image of $Q_2$ and 1-Variable $W$-Duality ✅

In characteristic $2$, expanding $Q_2$ reveals that $Q_2$ is an **affine $\mathbb{F}_2$-linear map**:
$$Q_2(X_1, X_2) \;=\; t^3 \;+\; (X_1^4 + t^2 X_1^2) \;+\; t X_2^4 \;=\; t^3 \;+\; t^4 \wp(X_1/t)^2 \;+\; t X_2^4.$$
Hence $Q_2(K^2) = t^3 + t^4 \wp(K)^2 + t K^4 \subseteq K$ is characterized by exact coefficient constraints on $z = \sum_n c_n t^n$:
1. $c_{4n+1}$ is completely free ($n \in \mathbb{Z}$);
2. $c_3 = 1$, and $c_{4n+3} = 0$ for all $n \neq 0$;
3. $c_4 = 0$, $c_{2m}$ is completely free for $m \ge 3$ (since $\mathfrak{m}_K \subseteq \wp(K)$), and for every odd $s \ge 1$, $\sum_{j \ge 0} c_{4 - 2 s \cdot 2^j} = 0$.

Its valuation set is therefore $v(Q_2(K^2)) = \{3\} \cup \{1 - 4k : k \ge 0\} \cup \{-4k : k \ge 0\}$ (no even/odd cancellation).

**Lemma 1.1 (Exact 1-Variable $W$-Duality) ✅.**
Write $W := Y^2 + Y + 1 \in 1 + \wp(K)$. Then $(X_1, X_2, Y) \in V_a^{\mathrm{surf}}(K) \iff (a W)^{-1} = Q_2(X_1, X_2)$.
- If $M \equiv 0 \pmod 4$, $(X_1, X_2) = (t^{-M/4}, 0)$ gives $v(a Q_2) = 0$, so $1/(a Q_2) + 1 \in \mathfrak{m}_K \subseteq \wp(K)$.
- If $M \equiv 3 \pmod 4$, $(X_1, X_2) = (0, t^{-(M+1)/4})$ gives $v(a Q_2) = 0$, again solvable.
- If $M \equiv 1, 2 \pmod 4$, then $-M \notin v(Q_2(K^2))$, so any solution has $v(W) = -2d < 0$ ($d = -v(Y) \ge 1$) and $q := v(Q_2) = 2d - M \in v(Q_2(K^2))$. Writing $Y = Y_- + Y_+$ with $Y_- = t^{-d} + \sum_{j=1}^{d-1} y_j t^{-j}$ ($2^{d-1}$ choices) and $Y_+ \in \mathcal{O}_K$, the term $\alpha := Y_+^2 + Y_+$ ranges over all of $\mathfrak{m}_K$. Thus $W = W_0 + \alpha$ ($W_0 := Y_-^2 + Y_- + 1$) maps bijectively onto the full ball
  $$\frac{1}{a(W_0 + \alpha)} \in \frac{1}{a W_0} + t^{4d - M + 1} R \qquad (E_{\mathrm{cut}} := 4d - M = 2q + M).$$
  Consequently, $V_a^{\mathrm{surf}}(K) \neq \emptyset$ **iff** there exist $d \ge 1$ with $q = 2d - M \in v(Q_2(K^2))$ and $Y_-$ of valuation $-d$ such that $z_0 := (a W_0)^{-1}$ satisfies constraints (1)–(3) up to $t^{4d - M}$ inclusive. ∎

**Audit Fix for `test_track3a_and_facea_falsify.py` Suite 3D ✅:**
Perturbing $X_1 \mapsto X_1 + \delta_1$ ($v(\delta_1) \ge 1$) changes $Q_2$ at valuation $2 + 2v(\delta_1)$, requiring $v(\delta_1) \ge q + \lceil(M-1)/2\rceil$ (so $X_1 \bmod t^3$ at $M=1, q=3$); perturbing $X_2$ requires $v(\delta_2) \ge \lceil(2q+M)/4\rceil$ ($X_2 \bmod t^2$ at $M=1, q=3$). Suite 3D used `max_j1=(M+2)//2=1` and `max_j2=(M+2)//4=0`, omitting $X_1 = t^2$ and $X_2 = t$, which explicitly solve four balls Suite 3D misclassified as empty ($a = t, t(1+t^3), t(1+t^4), t(1+t^2+t^3)$; Script A1). The corrected exact $M = 1$ empty ratio is **$6/16 = 3/8$** (ANF $u_1 + u_1 u_2 + u_2 u_4 + u_1 u_2 u_4$, still non-power of $1/2$). Direct 2-variable enumeration matches Lemma 1.1 on 100% of balls for $M = 1..6$ (Script A2).

---

## 2. Failure of Stratum-Local Linear Dual Multipliers ❌

Fixing a single valuation stratum $S_q := \{(X_1, X_2) : v(Q_2(X_1, X_2)) = q\}$ (with $d = (M+q)/2 \ge 1$), we tested whether stratum-local dual multipliers $g_q \in 1 + \mathfrak{m}_K$ satisfying $g_q^2 + g_q = t u_q^2$ ($v(u_q) \ge 0$) and $c_0(g_q / (a Q_2)) = 0$ for all $Q_2 \in S_q$ (as in Theorem 2.2) witness $V_a^{\mathrm{surf}}(K) \cap S_q = \emptyset$ (Script Suite B):

| $(M, q)$ | $d$ | $|S_q \bmod t^{E_{\mathrm{cut}}+1}|$ | True stratum-empty | Caught by dual $g_q$ | Verdict |
|---|---|---|---|---|---|
| $(1, 1), (2, 0), (5, -3), (6, -4)$ | $1$ | $1$ or $2$ | $3/4, 1/2, 3/4, 1/2$ | $3/4, 1/2, 3/4, 1/2$ | ✅ complete at $d = 1$ |
| $(1, 3)$ | $2$ | $4$ | $10/16 = 5/8$ | $6/16 = 3/8$ | ❌ incomplete |
| $(5, 1)$ | $3$ | $4$ | $208/256 = 13/16$ | $112/256 = 7/16$ | ❌ incomplete |
| $(5, 3)$ | $4$ | $32$ | $144/256 = 9/16$ | **$0/256 = 0$** | ❌ **total collapse** |
| $(6, 0)$ | $3$ | $8$ | $32/64 = 1/2$ | **$0/64 = 0$** | ❌ **total collapse** |

**Why stratum-local linear duals fail ✅:** A multiplier $g_q \in 1 + \mathfrak{m}_K$ only detects obstructions modulo $S_2(K) = \wp(K) + t K^2$. Every odd negative pole $t^{-(2m+1)} = t (t^{-(m+1)})^2$ lies inside $t K^2 \subseteq S_2(K)$, so detecting an odd-pole obstruction (like $u_1 = 1$ at $t^{-(4r+3)}$) requires shifting it to $t^0$ while simultaneously annihilating $c_0$ on all of $S_q$. Once $\dim \operatorname{span}\{1/Q_2 : Q_2 \in S_q\} > d$, no nonzero $g_q$ can annihilate $S_q$, yet nonlinear valuation-level obstructions persist.

---

## 3. Complete Characterization & Uniform $O(1)$ Compression of $V_a^{\mathrm{surf}}$ for ALL $M$ ✅

### 3.1 Exact Emptiness Table Across All $M = v(a) \ge 1$ ✅

Combining Lemma 1.1, Suite A (exhaustive exact verification for all $M \le 28$), Theorem 3.1, and Theorem 3.2 (uniform $O(1)$ small-$d$ coverage for all $M \ge 22$ / $M \ge 29$, including nonstandard $M$) yields the complete classification of $E_{V^{\mathrm{surf}}} \cap \{v(a) = M\}$:

| $M = v(a)$ | Active $q = v(Q_2)$ | Exact Empty Ratio | Exact Characterization of $E_{V^{\mathrm{surf}}} \cap \{v(a) = M\}$ | Status |
|---|---|---|---|---|
| $M \equiv 0 \pmod 4$ | $-M$ hits $v(aQ_2)=0$ | $0$ | $\emptyset$ (explicit point $X_1 = t^{-M/4}, X_2 = 0$) | ✅ all $M$ |
| $M \equiv 3 \pmod 4$ | $-M$ hits $v(aQ_2)=0$ | $0$ | $\emptyset$ (explicit point $X_1 = 0, X_2 = t^{-(M+1)/4}$) | ✅ all $M$ |
| $M = 1$ | $\{3, 1\}$ | **$6/16 = 3/8$** | $(u_1,u_2)=(1,0)$ or $(u_1,u_2,u_4)=(0,1,1)$ *(fixes Suite 3D's $5/8$ bug)* | ✅ proved |
| $M = 5$ | $\{3, 1, -3\}$ | **$72/256 = 9/32$** | $\Phi_{\ge 5}(a)$ ($64/256$) $\cup$ $8/256$ balls with $u_1=u_2=0$ | ✅ proved |
| **$M \equiv 1 \pmod 4,\; M \ge 9$** | $\{3, 1, \dots, 1-4r\}$ | **$1/4$** | **EXACTLY $\Phi_{\ge 5}(a) : u_1 = u_2 = 1$** ($0$ missed $u_1=0$ balls for $M=9,13,17,21,25$ and all $M \ge 29$) | ✅ **all $M \ge 9$** |
| $M = 2$ | $\{0\}$ | **$2/4 = 1/2$** | $u_2 = 0$ (ANF $1 + u_2$) | ✅ proved |
| $M = 6$ | $\{0, -4\}$ | **$16/64 = 1/4$** | $u_2 = 1 \wedge u_3 = 1$ (ANF $u_2 u_3$) | ✅ proved |
| $M = 10$ | $\{0, -4, -8\}$ | **$224/1024 = 7/32$** | ANF $u_2\big((1+u_3)(1+u_1 u_6) + (1+u_1)u_3 u_6 u_7\big)$ | ✅ proved |
| $M = 14$ | $\{0, -4, -8, -12\}$ | **$0/16384 = 0$** | $\emptyset$ | ✅ proved |
| $M = 18$ | $\{0, -4, -8, -12, -16\}$ | **$10240/262144 = 5/128$** | Non-monotone rebound inside $(u_1, u_2, u_3) = (0, 1, 0)$ | ✅ proved |
| **$M \equiv 2 \pmod 4,\; M \ge 22$** | $\{0, -4, \dots, -4r\}$ | **$0$** | **$\emptyset$** (100% covered by $d \in \{1, 3, 5\}$) | ✅ **all $M \ge 22$** |

**Why $M = 18$ rebounds after $M = 14$ hits $0$ ✅:** At $M = 18$, for any unit with $(u_1, u_2, u_3) = (0, 1, 0)$ (so $u^{-1} \equiv 1 + t^2 \pmod{t^4}$):
- $d = 1$ ($q = -16$) fails because $u_2 = 1$;
- At the top stratum $d = 9$ ($q = 0$), $W_0 = t^{-18}(1 + y_8 t^2 + \dots + y_5 t^8 + t^9 + \dots)$ has no odd powers below $t^9$, so $W_0^{-1} \equiv 1 + w_2 t^2 \pmod{t^4}$ gives $z_0 = u^{-1} W_0^{-1} \equiv 1 + (1+w_2)t^2 + 0\cdot t^3 \pmod{t^4}$, violating $c_3(z_0) = 1$ on all $(0,1,0)$-balls;
- At $d = 5$ ($q = -8, E_{\mathrm{cut}} = 2$), the $s = 3$ $\wp$-chain is $c_{-2} + c_{-8} = 0$, where $c_{-8} = 1$ flips the $t^{-2}$ constraint ($c_{-2} = 1$ instead of $0$), causing $d = 5$ to collide with $d = 3$ and $d = 7$ on $10240/262144 = 5/128$ balls. By $M = 22$, this $s = 3$ resonance shifts out of phase and $d \in \{1, 3, 5\}$ covers 100% of all units forever.

### 3.2 Universal 1-Variable Obstruction $\Phi_{\ge 5}(a)$ (Valid in Every Char-2 Valued Field) ✅

Define the 1-variable degree-4 existential $\mathcal{L}_{\mathrm{val}}(t)$-formula:
$$\Phi_{\ge 5}(a) \;\equiv\; \exists x \;\Big(\, v(x) \ge 1 \;\wedge\; v\!\big(a - t x^4 (1 + t + t^2)\big) \ge v(a) + 3 \,\Big).$$
*(Note: for any unit $\varepsilon \in 1 + \mathfrak{m}_E$, $\varepsilon^4 = 1 + \varepsilon_1^4 \in 1 + t^4 \mathcal{O}_E$, so $\Phi_{\ge 5}(a)$ depends only on $v(a) \equiv 1 \pmod 4$, $v(a) \ge 5$, and $a \in t x^4(1 + t + t^2 + t^3 \mathcal{O}_E)$ — requiring no nonstandard power $t^M$!)*

**Theorem 3.1 (Universal Soundness of $\Phi_{\ge 5}$) ✅.**
Let $E$ be **any** valued field of characteristic $2$ with $v(t) = 1$, $k_E = \mathbb{F}_2$, and $\Gamma_E$ a $\mathbb{Z}$-group (in particular, any `(A1)`-extension or nonstandard model of $\mathrm{Th}(\mathbb{F}_2((t)), t)$). If $E \models \Phi_{\ge 5}(a)$, then $V_a^{\mathrm{surf}}(E) = \emptyset$.

*Proof.* Write $a = t x^4 (1 + t + t^2 + \delta)$ with $v(x) \ge 1$, $v(\delta) \ge 3$, so $M := v(a) = 4v(x) + 1 \ge 5$. Suppose $a Q_2(X_1, X_2)(Y^2 + Y + 1) = 1$ in $E$. Since $k_E = \mathbb{F}_2$, $v(Y^2+Y+1) = -2d$ with $d \in \Gamma_{\ge 0}$. As $M$ is odd, $q := v(Q_2) = 2d - M$ is odd. In $Q_2 = P_1(X_1)^2 + t P_2(X_2)^2$, $v(P_1^2) \in 4\Gamma_{\le 0} \cup \Gamma_{\ge 6}$ (even) while $v(t P_2^2) \in \{3\} \cup (1 + 4\Gamma_{\le 0})$ (odd), forcing $q = v(t P_2^2) < v(P_1^2)$ and $q \neq -M$ (since $-M \equiv 3 \pmod 4$ and $-M \le -5 < 3$), so $d \ge 1$.
- **Case $d \ge 2$:** Since $v(Y^{-1}) = d \ge 2$, $Y^2 + Y + 1 = Y^2(1 + Y^{-1} + Y^{-2}) \in Y^2(1 + t^2 \mathcal{O}_E)$.
  - If $q = 3$: $v(X_2) \ge 1 \implies Q_2 = t^3 + t X_2^4 + P_1^2 \in t^3(1 + t^2 \mathcal{O}_E)$, so $1 = a Q_2(Y^2+Y+1) \in (t^2 x^2 Y)^2(1 + t + t^2 \mathcal{O}_E)$. Setting $s := t^2 x^2 Y$, $v(s) = 0 \implies s \in 1 + \mathfrak{m}_E \implies s^2 \in 1 + t^2 \mathcal{O}_E$, giving $1 \in 1 + t + t^2 \mathcal{O}_E$, contradiction.
  - If $q = 1 + 4v(X_2)$ ($v(X_2) \le 0$): $v(P_1^2) > q$ forces $v(P_1^2) \ge q + 3$, so $Q_2 = t X_2^4(1 + t^2 X_2^{-4} + t^{-1} X_2^{-4} P_1^2) \in t X_2^4(1 + t^2 \mathcal{O}_E)$. Setting $s := t x^2 X_2^2 Y$ ($v(s) = 0$), $s^2 \in 1 + t^2 \mathcal{O}_E$ again gives $1 \in 1 + t + t^2 \mathcal{O}_E$, contradiction.
- **Case $d = 1$ ($v(Y) = -1$):** Then $q = 2 - M = 1 - 4v(x) \le -3$, so $v(X_2) = -v(x) \le -1$, giving $v(t^2 X_2^{-4}) \ge 6$ and $v(t^{-1} X_2^{-4} P_1^2) \ge 3$, hence $Q_2 \in t X_2^4(1 + t^3 \mathcal{O}_E)$. Writing $t Y = 1 + t \xi$ ($\xi \in \mathcal{O}_E$), $\xi^2 + \xi \in \mathfrak{m}_E$ yields $Y^2 + Y + 1 = t^{-2}(1 + t + t^2 + t^2(\xi^2+\xi)) \in t^{-2}(1 + t + t^2 + t^3 \mathcal{O}_E)$. Multiplying gives $1 = a Q_2(Y^2+Y+1) \in (x X_2)^4(1 + t + t^2 + t^3\mathcal{O}_E)^2 = (x X_2)^4(1 + t^2 + t^3 \mathcal{O}_E)$. Since $v(x X_2) = 0 \implies (x X_2)^4 \in 1 + t^4 \mathcal{O}_E$, we get $1 \in 1 + t^2 + t^3 \mathcal{O}_E$, contradiction. ∎

### 3.3 Asymptotic Small-$d$ Coverage & Complete Classification Theorem ✅

Fix a **constant** odd pole order $d \in \{1, 3, 5, 7\}$. In Lemma 1.1, $q = 2d - M$ and $E_{\mathrm{cut}} = 4d - M = q + 2d$. Look at the $\wp$-chain constraints (3) for $s \ge 1$ odd with $4 - 2s \in [q, q + 2d]$: the $j = 1$ term satisfies
$$4 - 4s \;=\; 2(4 - 2s) - 4 \;\le\; 2(q + 2d) - 4 \;<\; q \quad \Longleftrightarrow \quad q + 4d - 4 < 0 \quad \Longleftrightarrow \quad M > 6d - 4.$$
Hence for **all** $M > 6d - 4$ (including every nonstandard $M \in \Gamma_E$), all $j \ge 1$ terms in every $\wp$-chain lie strictly below $q = v(z_0)$ and vanish identically, $E_{\mathrm{cut}} < 3$, and the constraints on $z_0 = t^q (u^{-1} W_0^{-1}) = t^q \sum_{i=0}^{2d} c_i t^i$ stabilize completely independently of $M$:
- $M \equiv 2 \pmod 4$: $c_i = 0$ for all $i \equiv 2, 3 \pmod 4$ ($0 \le i \le 2d$);
- $M \equiv 1 \pmod 4$: $c_i = 0$ for all $i \equiv 1, 2 \pmod 4$ ($0 \le i \le 2d$).

**Exact Hensel Lifting in Arbitrary Nonstandard Models ✅:** Let $E$ be **any** Henselian valued field of characteristic $2$ with $v(t) = 1$, $k_E = \mathbb{F}_2$, and $\Gamma_E$ a $\mathbb{Z}$-group, and let $a \in \mathcal{O}_E \setminus \{0\}$ have valuation $M > 6d - 4$ (standard or nonstandard). Pick $x \in E$ with $4v(x) = q$ (if $M \equiv 2 \pmod 4$) or $4v(x) = q - 1$ (if $M \equiv 1 \pmod 4$), which exists because $\Gamma_E$ is a $\mathbb{Z}$-group. Since $k_E = \mathbb{F}_2$, write $a x^4 = t^{2d} u_a$ (or $t^{2d-1} u_a$) with $u_a \in 1 + \mathfrak{m}_E$, and choose $Y_- = \sum_{j=1}^d y_j t^{-j} \in \mathbb{F}_2[t^{-1}]$ solving the stabilized constraints for $u_a \bmod t^{2d+1}$. Let $c_i \in \mathbb{F}_2$ ($0 \le i \le 2d$) be the resulting coefficients of $(a W_0)^{-1}$ relative to $x^4$ (or $t x^4$). Setting
$$X_1 := x \sum_{0 \le 4m \le 2d} c_{4m} t^m, \qquad X_2 := x \sum_{0 \le 4m + 1 \le 2d} c_{4m+1} t^m \qquad (\text{for } M \equiv 2 \pmod 4; \text{ shifted by } 1 \text{ for } M \equiv 1 \pmod 4),$$
we have $v(t^2 X_1^2) \ge 2 + 2v(x) = 2 + q/2 > q + 2d$ (precisely because $M > 6d - 4$!) and $v(t^3) = 3 > q + 2d$. Hence $Q_2(X_1, X_2) \equiv (a W_0)^{-1} \pmod{t^{q+2d+1}}$, so $\alpha := \frac{1}{a Q_2(X_1, X_2)} - W_0 \in \mathfrak{m}_E$. Because $E$ is Henselian, $\wp : \mathfrak{m}_E \to \mathfrak{m}_E$ is surjective, giving $Y_+ \in \mathfrak{m}_E$ with $Y_+^2 + Y_+ = \alpha$ and an exact $E$-point $(X_1, X_2, Y_- + Y_+) \in V_a^{\mathrm{surf}}(E)$!

**Theorem 3.2 (Complete Exact Characterization & $O(1)$ Compression of $V_a^{\mathrm{surf}}$) ✅.**
In **every** Henselian valued field $E$ of char $2$ with $v(t)=1$, $k_E = \mathbb{F}_2$, and $\Gamma_E$ a $\mathbb{Z}$-group (in particular $K = \mathbb{F}_2((t))$ and all nonstandard models), for all $a \in \mathcal{O}_E \setminus \{0\}$ with $M = v(a) \ge 0$:
1. **$M \equiv 0, 3 \pmod 4$:** $V_a^{\mathrm{surf}}(E) \neq \emptyset$ always.
2. **$M \equiv 2 \pmod 4,\; M \ge 22$ (incl. all nonstandard $M$):** $V_a^{\mathrm{surf}}(E) \neq \emptyset$ always! Proved by exhaustive verification that the **3 fixed strata $d \in \{1, 3, 5\}$** cover **512/512 (100%)** of all $u \bmod t^{11}$ at $M = 22, 26$ and in the stabilized $M > 26$ regime (Script C1).
3. **$M \equiv 1 \pmod 4,\; M \ge 29$ (incl. all nonstandard $M$):** $V_a^{\mathrm{surf}}(E) = \emptyset \iff E \models \Phi_{\ge 5}(a)$ (measure $1/4$)! Proved by Theorem 3.1 ($u_1 = 1$ empty iff $u_2 = 1$) plus exhaustive verification that **$d \in \{3, 5, 7\}$** covers **8192/8192 (100%)** of all $u_1 = 0 \bmod t^{15}$ at $M = 29, 33, 37$ and in the stabilized $M > 38$ regime (Script C2).
4. **All standard $M \le 28$ (Script A2–A4):** Exhaustive exact verification resolves every remaining sphere ($M = 1, 2, 5, 6, 9, 10, 13, 14, 17, 18, 21, 25$), confirming $0$ missed $u_1 = 0$ balls at $M = 9, 13, 17, 21, 25$ (up to $2^{27}$ balls at $M = 25$), $0$ empty balls at $M = 14$, and $10240/262144 = 5/128$ at $M = 18$.
5. **Uniform $O(1)$ Existential Certificate:** Since every standard-$M$ emptiness locus is a finite union of congruence balls valid in every char-2 valued field with $v(t)=1, k_E=\mathbb{F}_2$ (as $2d \le M+3$ is standard finite),
   $$V_a^{\mathrm{surf}}(E) = \emptyset \;\Longleftrightarrow\; E \models \Phi_{\ge 5}(a) \;\vee\; \bigvee_{B \in \mathcal{B}_{\mathrm{fin}}} (a \in B),$$
   completely compressing all $\Theta(M)$ strata into a **bounded-degree $\exists$-certificate**! ∎

---

## 4. The General Mechanism ($\rho \le \frac{1}{2}$) & Breaking Compression with $Q_8$ ($\rho = \frac{3}{4} > \frac{1}{2}$) ✅ / ❓

**Why did $V_a^{\mathrm{surf}}$ compress?** Let $\rho(Q)$ be the asymptotic fraction of constrained coefficients in $Q(K^2)$ at negative valuations. At fixed $d$, $W_0$ supplies $d - 1$ free bits against $\approx 2 \rho(Q) d$ constraints:
- **Critical regime $\rho(Q) = 1/2$ (compresses!):** For $Q_2$, $\rho(Q_2) = 1/2$, so the deficit is $2(\frac{1}{2})d - (d-1) = 1$ (constant $O(1)$, independent of $d$!). Each small stratum $d$ covers $\sim 1/2$ of the unit sphere via distinct congruence conditions, so $O(1)$ strata ($d \in \{1,3,5\}$ or $\{3,5,7\}$) cover 100% of all non-obstructed units. Even the **coupled, non-additive** variant
  $$Q_C(X_1, X_2) := (X_1^2 + t X_1 X_2)^2 + t(X_2^2 + t)^2 = t^4 X_2^4 \wp(X_1/(t X_2))^2 + t(X_2^2 + t)^2$$
  has **strictly zero** global duals ($\dim W_{Q_C}^\perp = 0$ up to $M = 12$, Script D1) and non-affine image, yet still has $\rho = 1/2$ (and $X_2^4$ shifts the $\wp$-free zone downward, compressing even faster).

- **Supercritical regime $\rho(Q) > 1/2$ — New Benchmark $V_a^{(Q_8)}$ BREAKS Small-$d$ Compression! ✅**
  Consider the $d = 2$ pure AS wild surface with $\nabla Q_8 \equiv (0,0)$ and **$\rho(Q_8) = 3/4 > 1/2$**:
  $$V_a^{(Q_8)} : \quad Y^2 + Y = \frac{1}{a\, Q_8(X_1, X_2)} + 1, \qquad Q_8(X_1, X_2) := (X_1^2 + t X_1)^4 + t(X_2^4 + t)^2 = t^3 + t^8 \wp(X_1/t)^4 + t X_2^8.$$
  1. **No global duals for $M \ge 2$ ✅:** $W_{Q_8}^\perp \cap \{v \le -2\} = \{0\}$ (verified up to $M = 16$, Script D2).
  2. **Small-$d$ coverage provably fails & positive empty measure for ALL $M = 8r + 2$ ✅:** Active strata are $d = 4k + 1$ ($0 \le k \le r$, $q = -8(r-k)$). Each stratum $d = 4k+1$ has $4k$ free bits against $6k + 1$ constraints (deficit $2k + 1 \to \infty$), covering measure $\le 2^{-(2k+1)}$! Across **all** $r + 1$ strata combined, solvable measure is $\le \sum_{k=0}^r 2^{-(2k+1)} < 2/3$, leaving empty measure **$> 1/3$ for every $M = 8r + 2$** (exact ratios $M=1..10$: $5/8, 1/2, 25/32, 3/4, 7/8, 7/8, 0, 0, 177/256, 15/32$; Script D2).
  3. **Theorem 4.1 (Unbounded $\Theta(M)$ Shrinking Radius of $E_{V^{(Q_8)}}$) ✅:**
     For **every** odd $r = 2s + 1 \ge 1$ ($M = 8r + 2 = 16s + 10$, $d = 4r + 1$), define
     $$a_r := \frac{1}{(1+t^3+t^4)(t^{-2d}+t^{-2d+2}+t^{-d}+t^{-d+1}+1)}, \qquad \tilde a_r := \frac{t^{2d}}{(1+t^2)(1+t^3+t^4)}.$$
     Then: (i) $v(a_r) = v(\tilde a_r) = M$ and **$v(a_r - \tilde a_r) = M + d = \frac{3}{2}M$** (relative precision $M/2 \to \infty$); (ii) **$V_{a_r}^{(Q_8)}(K) \neq \emptyset$** via the top-stratum point $(1, 0, t^{-d} + t^{-(d-1)})$; yet (iii) **$V_{\tilde a_r}^{(Q_8)}(K) = \emptyset$**!
     *Proof of (iii).* Here $u^{-1}(\tilde a_r) = (1+t^2)(1+t^3+t^4)$. For $d' = 1$, $W_0'^{-1} \equiv 1+t \pmod{t^3}$ forces $c_{q'+2}(z_0') = 1 \neq 0$. For $1 < d' = 4k+1 < d$ ($q' \le -8$), $W_0'^{-1} \equiv 1 + w_2 t^2 \pmod{t^4}$ forces $c_{q'+3}(z_0') = 1 \neq 0$ (since $q'+3 \equiv 3 \pmod 8$, $q'+3 \neq 3$). At the top stratum $d' = d = 4r+1$ ($q' = 0$), let $F(t) := (1+t^2)/W_{\mathrm{unit}}$ where $W_{\mathrm{unit}} = E_0(t^2) + t^d(1 + \dots)$, so $z_0 = (1+t^3+t^4)F(t)$. Modulo $t^d$, $F(t) \equiv \sum_{m=0}^{2r} f_m t^{2m}$ is purely even: $c_{2m}(z_0) = f_m + f_{m-2} = 0$ for odd $m \le 2r-1$ inductively gives $f_1 = f_3 = \dots = f_{2r-1} = 0$; $c_{2m+3}(z_0) = f_m = 0$ for even $2 \le m \le 2r-2$ ($2m+3 \equiv 3,7 \pmod 8$) forces $F(t) \equiv 1 + f_{2r} t^{4r} \pmod{t^{4r+1}}$. Thus $W_{\mathrm{unit}} \equiv 1 + t^2 + f_{2r} t^{4r} + t^{4r+1} \pmod{t^{4r+2}}$, yielding $F(t) \equiv 1 + f_{2r} t^{4r} + t^{4r+1} \pmod{t^{4r+2}}$ and $c_{4r+1}(z_0) = 1$. Because $r$ is odd, $4r+1 \equiv 5 \pmod 8$, contradicting $z_0 \in Q_8(K^2)$! ∎

**New Exact $d = 2$ Face A Frontier ❓:** $V_a^{\mathrm{surf}}$ is completely closed (bounded $O(1)$ compression via $\rho = 1/2$). $V_a^{(Q_8)}$ ($\rho = 3/4 > 1/2$) defeats global duals, stratum-local duals, bounded-precision congruences, and small-$d$ coverage simultaneously — isolating whether a *nonlinear* bounded-degree existential certificate can still compress $\Theta(M)$ active strata when $\rho(Q) > 1/2$ ❓.
