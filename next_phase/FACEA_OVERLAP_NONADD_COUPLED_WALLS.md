# Hostile Falsifier Audit (Swarm Run 6): Breaking Exact $Y$-Elimination, Half-Depth Anchor Localization & Fredholm Duality

*Exact zero-float verification script: [`scripts/test_facea_overlap_nonadd_coupled.py`](scripts/test_facea_overlap_nonadd_coupled.py) (`EXIT=0`, runtime `6s`, pure `int`/`Fraction`, zero floats).*
*Status tags: ✅ proved here · 🟡 finite exact verification · ❌ disproved / collapsed · ❓ open.*

---

## Executive Verdict

Swarm Runs 4–5 collapsed every tested single-anchor / zero-overlap additive $d=2$ wall ($B_{\mathrm{top}}^{(Q_8)}$, $V_a^{(A_8)}|_{M=1}$, $V_a^{(B_8^{\mathrm{hom}})} \cap K^2$) via three engines: **(E1) Exact $Y$-Elimination**, **(E2) Half-Depth Cartier Anchor Localization** ($v(y-\tilde y_0) \ge (d+1)/2$), and **(E3) Zero-Gap Rescaled Fredholm Duality** ($g \in U^\perp$). Attacking their two sharpest structural vulnerabilities produces **three genuine, verified engine breakages** alongside **two honest collapses**:

| Attack / Target Surface | (E1) Exact $Y$-Elim. | (E2) Half-Depth Anchor | (E3) Fredholm Dual | Verdict & Sharpest Result |
|---|---|---|---|---|
| **1A: $V_a^{(A_8)}|_{M=3}$** (even $d=4k+2$) | **✅ SURVIVES** | **❌ OVERLAPS** | **❌ SINGLE-STRATUM BREAKS** | Exact $Y$-elim still works for even $d$ (`0/144` mism). **Proved infinite non-open tower** $u_m^{-1}=1+t^{16m+4}\to 1$ ✅ + unbounded simultaneous overlap on $\{v(C_0)=m+1\}$ 🟡. |
| **1B: $V_a^{(A_8)}|_{M=5}$** (odd $d=4k+3$) | **✅ SURVIVES** | **❌ OVERLAPS** | **❌ SINGLE-STRATUM BREAKS** | Exact $Y$-elim works (`0/128` mism). **Proved infinite non-open tower** $u_k^{-1}=(1+t^4)(1+t^{4k+5})\to 1+t^4$ ✅; ALL $k\le m$ simultaneously active (`new=[32,24,12,22]` at $m=3$) 🟡. |
| **2A: $V_a^{(M_8)}|_{M=1}$** (non-additive $x_2^8+t^3x_1^4+t^4x_1^2x_2^4$) | **✅ SURVIVES** | **❌ BROKEN (const depth $4$ & $k+2$)** | **❌ 100% FOOLED (`32/32`)** | **Triple break on an anisotropic $d=2$ surface:** $|S_{19}|/|\mathrm{span}|=7/16$; **32/32 empty $k=2$ balls fooled** by $\mathrm{span}(S_{19})\cdot W_9$; **constant-depth-4** two-branch anchor failure ($v(L_1-L_2)=4 \ll 2k+1$) ✅/🟡! |
| **2B-i: $V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$** (2-stage cubic-coupled AS) | **❌ BROKEN** | **❌ BROKEN (prec $16k+2$)** | **❌ BROKEN (cubic/quad poles)** | **Quadruple break (hardest surviving specimen):** Eq 2 ($Y_2^2+Y_2=t^3 Y_1^3+1$) kills `120/128` of $A_8$-solvable Shell-1 balls; flipping bit $17=16k+1$ (above $2d+1=11$) flips solvability ✅/🟡! |
| **2B-ii: $V_a^{(D_4^{\mathrm{cub}})}$** ($Y^4+Y^3+Y+1=\frac{1}{a M}$) | ❌ N/A | — | — | **❌ HONEST COLLAPSE:** $256/256$ of limit locus collapses at $d=7$ ($M=3$, both $A_8$ & $B_8$); $u^{-1}=1$ collapses at $d=8$ ($M=7$ on $B_8$) 🟡. |

---

## 1. Attack 1: Unbounded Multi-Stratum Overlap & Even-$d$ Strata on $V_a^{(A_8)}|_{M=3, 5}$

Write $u^{-1} = A_0^2 + t A_1^2$ and $A_1/A_0 = C_0^2 + t C_1^2$ ($A_0 \in \mathcal{O}_E^\times$; $A_1, C_0, C_1 \in \mathcal{O}_E$). Let $X := x_1/x_2^2 \in \mathcal{O}_E$, $W := x_2^{-1} \in \mathcal{O}_E^\times$, and define the rational Cartier pair
$$P(W,X) \;:=\; W^4\frac{A_0 + t^2 A_1 X^2}{1 + t^3 X^4}, \qquad Q(W,X) \;:=\; W^4\frac{A_1 + t A_0 X^2}{1 + t^3 X^4} \;=\; W^4 A_0\frac{C_0^2 + t(C_1 + X)^2}{1 + t^3 X^4}.$$

### 1.1 Exact $Y$-Elimination SURVIVES Even $d = 4k+2$ ($M=3$) and Odd $d = 4k+3$ ($M=5$) ✅

**Theorem 1.1 (Exact $Y$-Elimination & Universal Cap for $M=3, 5$) ✅.**
*In every `(A1)`-valued field $E$ and every $k \in \Gamma_{E,\ge 0}$:*
1. **Even-$d$ stratum ($M=3$, $d=4k+2$, $\tau = t^{2k+1}$, $\pi = \tau^2$):** Writing $y = y_0^2 + t y_1^2$, the even-$\pi$ Artin–Schreier polynomial splits as $y^2 + \tau^2 y + \tau^4 = \tilde P^2 + t \tilde Q^2$ with $\tilde P := y_0^2 + \tau y_0 + \tau^2 + t y_1^2$ and $\tilde Q := \tau y_1$. Splitting $(\tilde P^2 + t\tilde Q^2)(x_2^8 + t^3 x_1^4) = A_0^2 + t A_1^2$ in $\{1,t\}$ is **still** a $2\times 2$ linear system with $\tilde P = P$, $\tilde Q = Q$. Thus stratum $d = 4k+2$ is solvable **if and only if**
   $$\exists\, W\in\mathcal{O}_E^\times,\; X\in\mathcal{O}_E:\quad v(Q) \ge 2k+1 \;\wedge\; \frac{P}{\tau^2} + \frac{t Q^2}{\tau^4} + 1 \in \wp(E).$$
   Since $v(Q) \ge 2k+1 \iff (v(C_0) \ge k+1 \wedge v(X - C_1) \ge k)$ (even $C_0^2$ and odd $t(C_1+X)^2$ cannot cancel!), **$k \le v(C_0) - 1$** is a universal stratum cap.
2. **Odd-$d$ stratum ($M=5$, $d=4k+3$, $\rho = t^{2k+1}$, $\pi = t\rho^2$):** With $L = y + t\rho y_1 + t\rho^2$, splitting yields $L = P$ and $\rho y_0 = Q$. Thus stratum $d = 4k+3$ is solvable **if and only if**
   $$\exists\, W\in\mathcal{O}_E^\times,\; X\in\mathcal{O}_E:\quad v(Q) = 2k+1 \;\wedge\; \frac{P}{t\rho^2} + \frac{Q^2}{t\rho^4} + 1 \in \wp(E),$$
   where $v(Q) = 2k+1 \iff (v(C_0) \ge k+1 \wedge v(X - C_1) = k)$, giving the **same** universal cap **$k \le v(C_0) - 1$**. ∎

*Proof of Theorem 1.1.*
(1) For $M=3$ ($d=4k+2$, $\tau=t^{2k+1}$, $\pi=\tau^2$), write $y = y_0^2 + t y_1^2$. Since $\tau^2$ is even,
$$y^2 + \tau^2 y + \tau^4 \;=\; \big(y_0^4 + \tau^2 y_0^2 + \tau^4 + t^2 y_1^4\big) + t(\tau y_1)^2 \;=\; \tilde P^2 + t \tilde Q^2$$
with $\tilde P := y_0^2 + \tau y_0 + \tau^2 + t y_1^2$ and $\tilde Q := \tau y_1$. Splitting $(\tilde P^2 + t\tilde Q^2)(x_2^8 + t^3 x_1^4) = A_0^2 + t A_1^2$ in $\{1, t\}$ and taking exact square roots gives $\tilde P x_2^4 + t^2 \tilde Q x_1^2 = A_0$ and $t\tilde P x_1^2 + \tilde Q x_2^4 = A_1$. Its determinant is $D = x_2^8 + t^3 x_1^4 \in \mathcal{O}_E^\times$, giving $\tilde P = P(W,X)$ and $\tilde Q = Q(W,X)$ uniquely. Recovering $y_1 = \tilde Q/\tau \in \mathcal{O}_E$ requires $v(Q) \ge 2k+1$, and recovering $y_0 = \tau Z$ from $\tilde P + t(\tilde Q/\tau)^2 = y_0^2 + \tau y_0 + \tau^2$ gives $Z^2 + Z + 1 = P/\tau^2 + t Q^2/\tau^4$. Conversely, if $P/\tau^2 + t Q^2/\tau^4 + 1 \in \wp(E)$, then $v(Q) \ge 2k+1$ is automatic (if $v(Q) \le 2k$, $t Q^2/\tau^4$ has odd pole $2v(Q) - 8k - 3 \le -4k - 3 < -(4k+2) = v(P/\tau^2)$, uncanceled mod $\wp(E)$) and $v(Z) = -(2k+1) \implies y_0 \in \mathcal{O}_E^\times$ is automatic.
(2) For $M=5$ ($d=4k+3$, $\rho = t^{2k+1}$, $\pi = t\rho^2$), set $L := y + t\rho y_1 + t\rho^2$; then $y^2 + \pi y + \pi^2 = L^2 + t(\rho y_0)^2$, so the identical $2\times 2$ system gives $L = P(W,X)$ and $\rho y_0 = Q(W,X)$. Since $y_0 \in \mathcal{O}_E^\times \iff v(Q) = 2k+1$ and $L + y_0^2 = t(y_1^2 + \rho y_1 + \rho^2) = t\rho^2(Z^2+Z+1)$ ($Z := y_1/\rho$), the exact condition is $v(Q) = 2k+1 \wedge P/(t\rho^2) + Q^2/(t\rho^4) + 1 \in \wp(E)$. Finally, $Q = W^4 A_0(C_0^2 + t(C_1+X)^2)/(1+t^3 X^4)$ has $v(C_0^2) = 2v(C_0)$ even and $v(t(C_1+X)^2) = 2v(C_1+X)+1$ odd, so $v(Q) \ge 2k+1 \iff (v(C_0) \ge k+1 \wedge v(X-C_1) \ge k)$ and $v(Q) = 2k+1 \iff (v(C_0) \ge k+1 \wedge v(X-C_1) = k)$. ∎

*Exact verification (Suites 1–2) 🟡:* `0/16` ($d=2$) and `0/128` ($d=6$) mismatches for $M=3$; `0/64` ($d=3$) and `0/64` ($d=7$) mismatches for $M=5$. Reproduces Run 5's exact overlaps: $|S_2|=1024, |S_6|=384, |S_2\cap S_6|=256$ (mod $t^{13}$); $|S_3|=2048, |S_7|=896, |S_3\cap S_7|=128$ (mod $t^{15}$). **Verdict:** Even $d$ does **not** break (E1).

### 1.2 Proved Infinite Non-Open Towers & Unbounded Multi-Stratum Overlap ✅ / 🟡

Unlike $M=2$ (which collapsed at $d \le 17$) and $B_8^{\mathrm{hom}}\cap K^2$ (where $\{c_3=0\}$ collapsed at $d=9$ and $\{c_3=1\}$ had zero overlap), **both** $M=3$ and $M=5$ sustain genuine infinite non-open overlapping towers:

**Theorem 1.2 (Analytic Infinite Non-Open Towers on $\mathcal{L}_3$ and $\mathcal{L}_5$) ✅.**
1. **$M = 3$ ($\mathcal{L}_3 = \{C_0 = 0\}$):** For $u_\infty^{-1} = 1$ ($A_0=1, A_1=0$), at every $k \in \Gamma_{E,\ge 0}$ and $X = t^k\delta$, $P/\tau^2 + t(Q/\tau)^2/\tau^2 + 1 \equiv (W^4 + t W^8 \delta^4)/t^{4k+2} + 1 \pmod{t\mathcal{O}_E}$ has $t^0$-coefficient **identically $1$** (since $W^4/t^{4k+2}$ hits only $2\pmod 4$ exponents, which reduce mod $\wp$ to odd poles, and $t W^8\delta^4/t^{4k+2}$ hits only odd exponents). Hence **$a_\infty = t^3$ is universally empty across all $k \in \Gamma_{E,\ge 0}$** in every `(A1)`-field $E$. Meanwhile, for every $m \ge 0$, $u_m^{-1} := 1 + t^{16m+4} = (1 + t^{8m+2})^2 \to 1$ has $A_0 \equiv 1 \pmod{t^{4k'+3}}$ for all $k' < 2m$ (empty at all $k' < 2m$), yet at $k = 2m$ ($d = 8m+2$), setting $W = 1, \delta = t^m$ gives $(1 + t^{8m+2} + t^{4m+1})/t^{8m+2} + 1 = \wp(t^{-(4m+1)}) \in \wp(E)$ (solvable!).
2. **$M = 5$ ($\mathcal{L}_5 = \{C_0 = 0\}$):** For $u_\infty^{-1} = 1 + t^4$ ($A_0 = 1+t^2, A_1=0$), at every $k \in \Gamma_{E,\ge 0}$, $t^2 W^4/t^{4k+3}$ produces the odd pole $t^{-(4k+1)}$ (exponent $\equiv 3\pmod 4$), whereas $W^4/t^{4k+3}$ and $y_0^2/t^{4k+3}$ have odd poles exclusively in $1\pmod 4$; hence **$a_\infty = t^5/(1+t^4)$ is universally empty across all $k \in \Gamma_{E,\ge 0}$** in every `(A1)`-field $E$. Meanwhile, $u_k^{-1} := (1+t^4)(1+t^{4k+5})$ ($C_0 = t^{k+1} \to 0$, $C_1 = 0$) fails all $k' > k$ (cap) and all $k' < k$ ($t^{-(4k'+1)}$ uncanceled), yet at $k' = k$ ($d = 4k+3$) the $C_0^2 = t^{2k+2}$ term contributes $t^2/t^{4k+3} = t^{-(4k+1)}$ to $y_0^2/t^{4k+3}$, canceling the obstruction cleanly! ∎

*Exact verification (Suites 1, 2, 5A) 🟡:*
- **Limit towers verified:** $M=3$: $u_m^{-1}$ hits `[True]`, `[F,F,True]`, `[F,F,F,F,True]` ($m=0,1,2$); $u_\infty^{-1}=1$ gives `[F]*5`. $M=5$: $u_k^{-1}$ hits `[True]`, `[F,True]`, `[F,F,True]`, `[F,F,F,True]`, `[F,F,F,F,True]` ($k=0..4$); $u_\infty^{-1}=1+t^4$ gives `[F]*5`.
- **On $\mathcal{L}_3$ & $\mathcal{L}_5$ ($1024$ points each):** $M=3$: `new_at[0..3] = [512, 128, 96, 28]` (`260` still empty; even $c_2=0, c_6=1$ has `80` empty at $k\le 3$, of which `18` solve at $k=4$). $M=5$: `new_at[0..3] = [256, 192, 96, 64]` (`416` still empty).
- **Unbounded simultaneous multi-stratum activity off $\mathcal{L}_M$ ($128$ balls per shell $\{v(C_0)=m+1\}$, cap $k \le m$):**
  - **$M=3$:** $m=1$: `new=[64,16]`, `ov=32`; $m=2$: `new=[64,16,2]`, `ov=40`; $m=3$: `new=[64,16,12,1]`, `ov=73`, `empty=35/128`.
  - **$M=5$:** $m=1$: `new=[32,24]`, `ov=4`; $m=2$: `new=[32,24,24]`, `ov=6`; $m=3$: `new=[32,24,12,22]`, `ov=13`, `empty=38/128`!

**Why Single-Stratum Dual Certificates Break ❌:** For $a \in E \models \mathrm{Th}(\mathbb{F}_2((t)),t)$ with nonstandard $v(C_0) = M_{\mathrm{cap}}+1 \in \Gamma_E \setminus \mathbb{Z}$, **all** $M_{\mathrm{cap}}+1$ strata $k \in \{0,\dots,M_{\mathrm{cap}}\}$ are simultaneously active and overlapping, each covering a substantial new slice (especially on $M=5$: ~10–25% fresh solutions per stratum). Run 5's single-stratum Fredholm dual (`Thm 2` of `A8_M1`) **cannot** certify emptiness across unboundedly many active strata simultaneously; whether a *global* multi-stratum $\exists$-compression exists for $V_a^{(A_8)}|_{M=3,5}$ remains **open ❓**.

---

## 2. Attack 2A: Non-Additive Surface $V_a^{(M_8)}$ Breaks (E2) & (E3) Simultaneously

Consider the weighted-homogeneous **anisotropic** $d=2$ surface ($v(M_8(X_1,X_2)) = \min(4v_1, 8v_2+1)$ identically ✅):
$$V_a^{(M_8)} : \quad Y^2 + Y \;=\; \frac{1}{a\,(X_1^4 + t X_2^8 + t^3 X_1^2 X_2^4)} + 1 \qquad (M = 1,\; d = 4k+1).$$
At every shell $k \ge 0$ ($X_2 = \tau x_2$, $X_1 = t\tau^2 x_1$, $\tau = t^k$), $M_8$ normalizes to $Q_{\mathrm{unit}}(x_1, x_2) = x_2^8 + t^3 x_1^4 + t^4 x_1^2 x_2^4$.

*Anisotropy Proof ✅:* Compare valuations of the three terms of $M_8(X_1, X_2)$: $v(X_1^4) = 4v_1$ (even), $v(t X_2^8) = 8v_2 + 1$ (odd), and $v(t^3 X_1^2 X_2^4) = 2v_1 + 4v_2 + 3$ (odd). The two odd valuations tie only if $8v_2 + 1 = 2v_1 + 4v_2 + 3 \iff v_1 = 2v_2 - 1$, in which case the even term satisfies $v(X_1^4) = 8v_2 - 4 < 8v_2 + 1$ and dominates uniquely! Hence $v(M_8(X_1, X_2)) = \min(4v_1, 8v_2+1)$ in **every** valued field with $v(t)=1$, so $M=1$ has the **exact same** active strata $d = 4k+1$ ($k \ge 0$) as $V_a^{(A_8)}|_{M=1}$.

*Exact $Y$-Elimination on $V_a^{(M_8)}$ ✅:* Because $x_2^8 + t^4 x_1^2 x_2^4 = (x_2^4 + t^2 x_1 x_2^2)^2$ is still purely even, splitting $(L^2 + t(\tau^2 y_0)^2)((x_2^4 + t^2 x_1 x_2^2)^2 + t(t x_1^2)^2) = A_0^2 + t A_1^2$ in $\{1, t\}$ and setting $X = x_1/x_2^2$, $W = x_2^{-1}$ yields the exact $2\times 2$ solution:
$$L \;=\; W^4\frac{A_0(1+t^2 X) + t^2 A_1 X^2}{1 + t^3 X^4 + t^4 X^2}, \qquad \tau^2 y_0 \;=\; W^4\frac{A_1(1+t^2 X) + t A_0 X^2}{1 + t^3 X^4 + t^4 X^2},$$
reducing stratum $k$ to $v(Q_{\mathrm{num}}(X)) = 2k \;\wedge\; (L + y_0^2)/(t\tau^4) + 1 \in \wp(E)$ where $Q_{\mathrm{num}}(X) := A_1(1 + t^2 X) + t A_0 X^2$ (verified `0/128` mismatches at $k=1$, Suite 3).

1. **Exact Non-Additivity of $S_N := Q_{\mathrm{unit}}(\mathcal{O}_K \times \mathcal{O}_K^\times) \bmod t^N$ (Suite 3A) ✅ / 🟡:**
   $S_N$ stays additive through $N=11$ ($k=1, d=5$: $|S_{11}| = 16 = 2^4$), then turns **strictly non-additive** at $N=13$ ($48/64 = 3/4$), dropping to **$224/512 = 7/16$** at $N=17$ and **$448/1024 = 7/16$** at $N=19$ ($k=2, d=9$).
2. **100% Falsification of Linear-Span Fredholm Duality (E3) at $k=2, d=9$ (Suite 3C) ✅ / ❌:**
   At $k=2$ ($N=19$), **`32/32` (`100%`)** of tested empty shell-$k=2$ balls (witness: $A_0 = 11, A_1 = 246$) satisfy $u^{-1} \in \mathrm{span}_{\mathbb{F}_2}(S_{19}) \cdot W_9$! Therefore **NO linear Fredholm dual** $g \in S_{19}^\perp$ can separate ANY of these 32 empty balls from $S_{19} \cdot W_9$, even allowing arbitrary nonlinear $W_9$. Run 5's Fredholm dual engine (E3) is **provably dead** on $V_a^{(M_8)}$.
3. **Catastrophic Constant-Depth-4 & Depth-$(k+2)$ Failure of Half-Depth Anchor Localization (E2) ✅ / ❌:**
   The cross term $t^2 A_1 X$ in $Q_{\mathrm{num}}(X)$ converts $A_8$'s purely inseparable root equation $t X^2 = A_1/A_0$ into a **separable quadratic Artin–Schreier equation** $X^2 + t^2\alpha X + \alpha \equiv 0 \pmod{t^{2k-1}}$ ($\alpha = A_1/(t A_0)$):
   - **Branch A ($v(A_1) = 1$, split quadratic): CONSTANT-DEPTH-4 FAILURE ✅:** Whenever $X^2 + t^2\alpha X + \alpha$ splits, its two roots satisfy $X^{(1)} + X^{(2)} = t^2\alpha \implies v(X^{(1)} - X^{(2)}) = 2$ (**independent of $k$!**), shifting $L$ by $t^2 A_0(X^{(1)}-X^{(2)}) = t^4 A_0\alpha$, so **$v(y^{(1)} - y^{(2)}) = 4 \ll 2k+1$ for ALL $k \ge 2$**! Verified (Suite 3B): `16/64` ($k=2$, $2k+1=5$) and `52/64` ($k=3$, $2k+1=7$) solvable balls have $\ge 2$ distinct anchors with `min v(L1 - L2) = 4`! (On the exact locus $Q_{\mathrm{num}}(X^*)=0$, `61/64` solve at $k=3$, `3/64` stay empty at $k \le 3$.)
   - **Branch B ($v(A_1) = 2k \to \infty$): CLEAN UNIQUE-SHELL INFINITE TOWER WITH DEPTH-$(k+2)$ FAILURE ✅:** Here $\{A_1 = 0\}$ is **universally empty** for all $k \in \Gamma_{E,\ge 0}$ ($Q_{\mathrm{num}} = t A_0 X^2$ has odd valuation), while $v(A_1) = 2k$ has **unique** active shell $k$ (`lower-shell ov = 0`), with free $X = t^k\eta$ entering $L$ at valuation **$k+2 \ll 2k+1$**! Verified (Suite 5B) at $k=3$ ($d=13, 2k+1=7$): `sol=17/32, emp=15/32`, **`17/17` (`100%`)** of solvable balls have **2 distinct half-depth anchors mod $t^7$** (`min v(L1 - L2) = 6 < 7`), agreeing only mod $t^5 = t^{k+2}$! Thus the quadratic Taylor remainder $v(\rho) = 2v(\wp_\pi(z)) \sim 4k+8 \ll 8k+2 = 2d$ **cannot** clear the Hensel threshold!

   *(Honest caveat on Branch B at $k=1,2$ 🟡:* Suite 5B found `32/32` solvable at $v(A_1)=2,4$ before non-trivial emptiness (`15/32`) and anchor splitting (`17/17`) ignite simultaneously at $k=3, v(A_1)=6$, where $k+2=5 < 7=2k+1$ first drops below half-depth!)*

---

## 3. Attack 2B: Coupled 2-Stage Witt / Cubic-Feedback Surfaces & Degree-4 Wild Surfaces

### 3.1 Honest Collapse Report: $V_a^{(D_4^{\mathrm{cub}})}$ ($Y^4 + Y^3 + Y + 1 = \frac{1}{a M}$) Collapses ❌
Testing the non-additive degree-4 wild surface $Y^4 + Y^3 + Y + 1 = \frac{1}{a M(X_1,X_2)}$ (Hensel threshold $2d+1$ from $v(\partial_y F) = d$):
- **$M = 3$ ($d = 2k+1$) on $A_8$ ($X_1^4+tX_2^8$) and $B_8$ ($X_1^8+tX_2^8$):** `256/256` (`100%`) of the limit locus ($R^4 + t^3 R^4$ resp. $R^4 + t^7 R^4$) **collapses at $d = 7$ ($k = 3$)** (Suites 4B), because $t^7 y^3$ directly matches the $t^3 x_1^4$ / $t^7 x_1^8$ slot!
- **$M = 7$ (even $d = 2k+2$) on $B_8$:** $u^{-1} = 1$ **collapses at $d = 8$** (Suite 5D), where $t^8 y^3$ hits $t^8 x_2^8$.
- *Honest verdict:* $V_a^{(D_4^{\mathrm{cub}})}$ fails as a long-tower falsifier (collapses at $d \le 8$).

### 3.2 Hardest Surviving Specimen: Coupled 2-Stage Cubic-Feedback Surface $V_a^{(W_2^{\mathrm{cub}})}$ ✅ / 🟡

On the genuine $\mathbb{Z}/4\mathbb{Z}$ Artin–Schreier–Witt surface $V_a^{(W_2)}$ ($Y_1^2+Y_1 = \frac{1}{a(X_1^4+tX_2^8)}+1$, $Y_2^2+Y_2 = \frac{Y_1}{a(X_1^4+tX_2^8)}+1$) at $M=3, d=4k+2$ ($\tau=t^{2k+1}$, pole $\tau^6=t^{12k+6}$), Suite 4A confirms non-trivial cutting at $k=0$ ($|S_2^{(W_2)}| = 16/256 = 1/16$ vs $1/4$ for $A_8$). To isolate pure nonlinear 2-stage coupling **without** stratum overlap, take its clean $M=1$ twin:
$$V_a^{(W_2^{\mathrm{cub}})} : \quad \begin{cases} Y_1^2 + Y_1 \;=\; \dfrac{1}{a(X_1^4 + t X_2^8)} + 1, \\[7pt] Y_2^2 + Y_2 \;=\; t^3 Y_1^3 + 1 \end{cases} \qquad (M = 1,\; d = 4k+1,\; \text{unique shell } k = v(B_1)+1).$$
In normalized coordinates ($Y_1 = \pi^{-1} y_1$, $v(\pi)=4k+1$), Eq 2 reads **$y_1^3/t^{12k} + 1 \in \wp(E)$** (depends on $y_1 \bmod t^{12k+1}$; by Hensel in $y_1$ with $v(\partial_{y_1} F_1) = 4k+1$, simultaneous solvability is exact at precision **$N_k = (12k+1) + (4k+1) = 16k + 2 = 4d - 2$** ✅).

**Why $V_a^{(W_2^{\mathrm{cub}})}$ Breaks ALL THREE Run-5 Engines Simultaneously ✅ / 🟡:**
1. **Unique shell & non-open tower preserved ✅:** Inherits $V_a^{(A_8)}|_{M=1}$'s unique shell $k = v(B_1)+1$ and universally empty accumulation locus $\mathcal{L}_1 = \{B_1 = 0\}$. Exact solutions exist at every tested shell $k = 0, 1, 2$ (Suite 4A: `8/128` of $A_8$-solvable Shell-1 balls survive Eq 2, `120/128` are killed; Suite 5C constructs an exact Shell-2 witness via Hensel cube root $y_1 = (1 + t^{12} + t^{24})^{1/3}$ verified mod $t^{34}$).
2. **Exact $Y$-Elimination (E1) FAILS ❌:** Eq 2 couples cubically to the **specific root** $y_1 \bmod t^{12k+1}$ of Eq 1, not merely its existence; $Y_1$ cannot be eliminated into a single $\wp(E)$-condition on $(x_1, x_2)$.
3. **Precision Explosion ($16k+2$ vs $8k+3$) Kills Half-Depth Linearization (E2) ✅ / 🟡:** Suite 5C takes an exact Shell-1 ($d=5$) solution of $V_a^{(W_2^{\mathrm{cub}})}$ (where $A_8$'s Hensel threshold is $2d+1 = 11$) and flips single bits $j \in \{11, \dots, 17\}$ of $u^{-1}$:
   - **ALL 7 flips** keep $V_a^{(A_8)}$ solvable (`True`),
   - **Flips at $j = 12, 14$, and $17 = 16k + 1$** turn $V_a^{(W_2^{\mathrm{cub}})}$ from **SOLVABLE to EMPTY (`False`)**!
   Hence Run 5's Taylor remainder ($v(\rho) \ge 8k+4$) falls **$8k - 2$ valuations short** of the true precision threshold **$16k + 2$**!
4. **Linear Fredholm Duality (E3) FAILS ❌:** Writing $y_1 = y_1^* + t^{4k+2} h$ (where $h$ ranges over the nonlinear Hensel lift of $(x_1, x_2)$ above $t^{8k+2}$), Eq 2 expands as
   $$\frac{y_1^3}{t^{12k}} \;=\; \frac{(y_1^*)^3}{t^{12k}} \;+\; \underbrace{\frac{(y_1^*)^2 h}{t^{8k-2}}}_{\text{linear in }h} \;+\; \underbrace{\frac{y_1^* h^2}{t^{4k-4}}}_{\text{QUADRATIC pole }-(4k-4)<0\,(k\ge 2)} \;+\; t^6 h^3,$$
   producing unboundedly deep **quadratic** negative poles in $h$ for all $k \ge 2$, destroying linear duality over $R/t^{16k+2}R$.

### 3.3 Nonstandard Immediate-Extension $(K_1 \subseteq E)$ Cut Equations & $\gamma_{\max}$ on $V_a^{(W_2^{\mathrm{cub}})}$ ✅ / ❓

Let $K_1 \subseteq E$ be an immediate extension of models of $\mathrm{Th}(\mathbb{F}_2((t)), t)$, and fix $a = t u \in K_1$ in a **nonstandard shell** $k = v(B_1) + 1 \in \Gamma_{K_1} \setminus \mathbb{Z}$ ($d = 4k+1$) such that $V_a^{(A_8)}(K_1) \neq \emptyset$ (unique Cartier bit satisfied) while $V_a^{(W_2^{\mathrm{cub}})}(K_1) = \emptyset$:
- **Exact precision & $\gamma_{\max}$:** By Suite 5C's bit-$17$ flip at $k=1$, **$\gamma_{\max}(V_a^{(W_2^{\mathrm{cub}})}) = 16k + 1 = 4d - 3$** (exact Hensel threshold $16k + 2 = 4d - 2$) 🟡/❓ (proved $N_k \le 16k+2$ ✅; sharpness $16k+1$ verified at $k=1$ 🟡).
- **Coupled nonstandard cut equations for a witness $(x_1^*, x_2^*, y_1^*, y_2^*) \in E^4$:**
  $$\text{(Cut 1)} \;\; v\!\left(\frac{u^{-1}}{y_1^{*2} + \pi y_1^* + \pi^2} - (x_2^{*8} + t^3 x_1^{*4})\right) \ge 16k + 2, \qquad \text{(Cut 2)} \;\; \frac{y_1^{*3}}{t^{12k}} + 1 \in \wp(E).$$
  Any pc-limit candidate $y_1^* \in \mathcal{O}_E^\times \setminus K_1$ must agree with $A_8$'s unique triangular solution mod $t^{4k+1}$ (so $y_1^* = y_1^{\mathrm{tri}} + t^{4k+2} h^*$ with $h^* \in \mathcal{O}_E$), and its nonstandard tail $h^* \bmod t^{8k-1}$ must **simultaneously** satisfy the linear $U$-cut (Cut 1) across $(8k+2, 16k+2]$ and the **quadratic-pole** Artin–Schreier cut (Cut 2) across $-(12k-1), \dots, -1, 0$.
- **Honest open status ❓:** Because (E1), (E2), and (E3) **all** fail on $V_a^{(W_2^{\mathrm{cub}})}$ (and (E2)+(E3) fail on $V_a^{(M_8)}$; single-stratum (E3) fails on $V_a^{(A_8)}|_{M=3,5}$), **Run 5's machinery cannot rule out** an immediate-extension counterexample on any of these three surviving walls — nor have we yet constructed an actual $K_1 \subseteq E$ counterexample (that requires proving $V_a(K_1)=\emptyset$ while realizing Cuts 1–2 in an immediate extension $E$, which remains **open ❓**).

---

## 4. Exact Zero-Float Verification Ledger (`breaker_overlap_and_coupled_audit.py`, `EXIT=0`) 🟡

| Suite | Target & Exact Test Scope | Key Quantitative Result |
|---|---|---|
| **Suite 1** | $V_a^{(A_8)}|_{M=3}$: Exact $Y$-elim vs direct (`16`+$`128`$), overlaps mod $t^{13}$, $\mathcal{L}_3$ (`1024` pts), analytic tower $u_m^{-1}=1+t^{16m+4}$, off-$\mathcal{L}_3$ $v(C_0)=1..4$ | `0/144` mism; $|S_2\cap S_6|=256$; $u_m^{-1}$ first hits $k=2m$ ($m=0,1,2$); $u_\infty^{-1}=1$ empty `k=0..4`; `new=[64,16,12,1]`, `ov=73` at $v(C_0)=4$ ✅ |
| **Suite 2 + 5A** | $V_a^{(A_8)}|_{M=5}$: Exact $Y$-elim vs direct (`64`+$`64`$), overlaps mod $t^{15}$, $\mathcal{L}_5$ (`1024` pts), analytic tower $u_k^{-1}=(1+t^4)(1+t^{4k+5})$, off-$\mathcal{L}_5$ $v(C_0)=1..4$ | `0/128` mism; $|S_3\cap S_7|=128$; $u_k^{-1}$ first hits $k$ ($k=0..4$); $1+t^4$ empty `k=0..4`; `new=[32,24,12,22]`, `ov=13`, `emp=38/128` at $v(C_0)=4$ ✅ |
| **Suite 3 + 5B** | $V_a^{(M_8)}|_{M=1}$: $|S_N|$ vs $|\mathrm{span}|$ ($N=9..19$), Exact $Y$-elim (`128`), anchor spread ($k=2,3$), linear-span dual ($k=2$), $\{v(A_1)=2k\}$ tower | $|S_{19}|/|\mathrm{span}|=448/1024=7/16$; **32/32 empty $k=2$ balls fooled**; `min v(L1-L2)=4` ($k=2,3$, $52/64$ split); `{v(A1)=6}`: `17/17` split at depth $6<7$ ✅ |
| **Suite 4 + 5C** | $V_a^{(W_2)}|_{M=3,k=0}$ + $V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$ (Shell 1: `256` balls, bit-flip $j=11..17$; Shell 2 exact witness mod $t^{34}$) | $|S_2^{(W_2)}|=1/16$; Shell 1: `120/128` $A_8$-sol balls killed; bits `12,14,17` flip `W2_cub` (`A8` stays `True`); Shell-2 exact lift verified ✅ |
| **Suite 4B + 5D** | $V_a^{(D_4^{\mathrm{cub}})}$ on $A_8, B_8$ ($M=3$: `1024` mod $t^{11}$ + `256` limit pts; $M=7$ on $B_8$) | **Honest collapse:** `256/256` limit pts solved at $d=7$ ($M=3$); $u^{-1}=1$ solved at $d=8$ ($M=7$) ❌ |

---

## 5. Sharpest Surviving Frontier for Swarm Run 7 ✅ / ❓

Three genuinely distinct structural walls survive Run 5's entire toolkit, ranked from sharpest to cleanest:

1. **Tier 1 (Total 3-Engine Break): Coupled 2-Stage Cubic-Feedback Surface $V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$**
   - Breaks **(E1)** Exact $Y$-Elimination, **(E2)** Half-Depth Linearization (precision jumps $8k+3 \to 16k+2$), and **(E3)** Linear Fredholm Duality (quadratic negative poles $-(4k-4)$ in $h$), while keeping **unique shell** $k = v(B_1)+1$ and universally empty $\mathcal{L}_1$.
   - *Next diagnostic ❓:* Test whether $V_a^{(W_2^{\mathrm{cub}})}$ admits a **nonlinear** $\exists$-compression (via Cartier peeling of $y_1^3$ up to $t^{12k+1}$) OR admits a genuine nonstandard immediate-extension counterexample $K_1 \subseteq E$ realizing Cuts 1–2.
2. **Tier 2 (Non-Additive 1-Stage $d=2$ Break): $V_a^{(M_8)}|_{M=1}$ ($M_8 = X_1^4 + t X_2^8 + t^3 X_1^2 X_2^4$)**
   - Still a **single** Artin–Schreier equation over a weighted-homogeneous anisotropic $d=2$ base, yet **100% breaks (E3)** (`32/32` empty $k=2$ balls fooled by $\mathrm{span}_{\mathbb{F}_2}(S_{19})$) and **breaks (E2)** at constant depth $4$ ($v(A_1)=1$) and depth $k+2$ ($v(A_1)=2k$).
   - *Next diagnostic ❓:* Because (E1) still yields an exact nonlinear $\wp(E)$-problem in $(W, X)$, test whether 2nd-order Cartier peeling on $(W, X)$ (like `B8_K2`) compresses $V_a^{(M_8)}$ or hits a non-triangular obstruction on $\{v(A_1)=2k\}$ ($k \ge 3$).
3. **Tier 3 (Unbounded Multi-Stratum Overlap Break): $V_a^{(A_8)}|_{M=5}$ (and $M=3$)**
   - Additive base $U = R^8 + t^3 R^4$ and (E1) both survive (even for even $d = 4k+2$!), yet **all** $M_{\mathrm{cap}}+1$ overlapping strata $k \in \{0,\dots,v(C_0)-1\}$ are simultaneously active with proved infinite non-open towers on $\mathcal{L}_3, \mathcal{L}_5$.
   - *Next diagnostic ❓:* Test whether an existential formula can certify simultaneous emptiness across all $0 \le k \le v(C_0)-1$ without quantifying over $k$ (the core Face A multi-stratum barrier!).
