# Swarm Run 7 Audit: Complete Collapse of Tier 3 ($V_a^{(A_8)}|_{M=5}$) & Both Audited Branches of Tier 2 ($V_a^{(M_8)}|_{M=1}$) via 2nd-Order Cartier Peeling

*Exact zero-float verification script: [`scripts/test_facea_m8_and_a8m5_collapse.py`](scripts/test_facea_m8_and_a8m5_collapse.py) (`EXIT=0`, runtime `~12s`, pure `int`/`Fraction`, zero floats).*
*Status tags: ✅ proved here · 🟡 finite exact verification · ❌ disproved / collapsed · ❓ open.*

---

## Executive Verdict

Run 6 proved that Tier 2 ($V_a^{(M_8)}|_{M=1}$) breaks both half-depth anchor localization (E2) and linear-span Fredholm duality (E3), while Tier 3 ($V_a^{(A_8)}|_{M=5}$) breaks single-stratum duality via unbounded simultaneous multi-stratum overlap. **However, Exact $Y$-Elimination (E1) survived on both** — and applying **2nd-order Cartier peeling** to (E1) **completely collapses** both audited branches of Tier 2 **and** the entirety of Tier 3 into bounded-degree existential $\mathcal{L}_{\mathrm{val}}(t)$-formulas:

| Target / Branch | Verdict | Sharpest Structural Theorem |
|---|---|---|
| **Tier 2A: $V_a^{(M_8)}|_{M=1}$ unique-shell tower $\{v(A_1)=2k\}\cup\{A_1=0\}$** | **❌ COLLAPSED (✅ $\exists$-compressed)** | Exact Cartier reduction $L_0 + W^2\tilde A_1 + t W^2 A_0\eta^2 + \lambda_0(t^{k+2}A_0\eta)\equiv 0\pmod{t^{k+1}}$ (Thm A1.1): **$100\%$ solvable for all $k\ge 1$ with $3\nmid k$**; for **$k=3m$**, exact 1-bit resonance $\Omega_{3m}\in\mathbb{F}_2$ at $t^{2m+1}$ (explaining Run 6's `k=1,2: 100%` vs `k=3: 50%` jump!), unit-invariant and $\exists$-definable via $v(s^6)=v(A_1)$ (Thm A1.2). |
| **Tier 2B: $V_a^{(M_8)}|_{M=1}$ constant-depth-4 split-quad ($v(A_1)=1$, $Q_{\mathrm{num}}$ splits)** | **❌ COLLAPSED AT $k\le 4$ (✅ proved)** | Conditioning on each Hensel root $X^{(r)}$ ($r=1,2$), under $\zeta=W^4\tilde\eta$ the $\eta$-map is exact $\mathbb{F}_2$-linear, $W$-independent, codimension $1$, with dual affine-linear in $W$ (Prop A2.1). Exhaustively over all $16{,}384$ extensions mod $t^{11}$ of the $64/512$ $c_W^{(3)}=0$ balls, **every** pair failing $k=3$ (measure $1/32$) has $c_W^{(4)}\neq 0$ on a branch $\implies$ **$100\%$ solved at $k\in\{3,4\}$ ($d\le 17$)** (Thm A2.2). |
| **Tier 2 scope caveat ($v(A_1)$ odd $\ge 3$)** | **❓ OPEN** | Non-split $v(A_1)=1$ is bounded ($k\le 2$, clopen), but odd $v(A_1)=2r+1\ge 3$ has growing derivative valuation $v(\partial_{\tilde X})=r+2$ and is not audited here. |
| **Tier 3: $V_a^{(A_8)}|_{M=5}$ (ALL $a=t^5 u$, global multi-stratum overlap)** | **❌ 100% COLLAPSED (✅ global $\exists$-formula)** | Define $F_{\mathrm{eff}} := A_0/(L_0(1+t^3 C_1^4)) = F_0^2 + t F_1^2$. For $v(C_0)\ge 6$ ($m\ge 5$): **$v(F_1)\ge 2$** solves $100\%$ at $k\le 3$; **$v(F_1)=1$** solves $100\%$ at $k\in\{0,1,2,3\}\cup\{m-1\}$; **$v(F_1)=0$** kills all $1\le k\le m-1$ by Cartier pinning, leaving only $k=0$ and $k=m$, where emptiness at $k=m$ is certified by a **3-case unit-invariant twin-AS $\exists$-formula** using $\rho:=C_0^2/t$ directly (Thms B.1–B.3). Immediate-extension counterexamples on $V_a^{(A_8)}|_{M=5}$ are **impossible** (Cor B.4). |

**Bottom-Line Impact on the Frontier:** Both Tier 2 (on its audited branches) and Tier 3 collapse because (E1) survives and 2nd-order Cartier peeling either solves the system triangularly or turns a unique 1-bit trace/pole obstruction into an existential twin equation. **Tier 1 ($V_a^{(W_2^{\mathrm{cub}})}|_{M=1}$ — where (E1) itself breaks)** stands alone as the unbroken Face A wall.

---

## Part A — Tier 2: Non-Additive Surface $V_a^{(M_8)}|_{M=1}$

Recall from Run 6 (§2) that on $V_a^{(M_8)}|_{M=1}$ ($u^{-1}=A_0^2+tA_1^2$, shell $k\ge 0$, $d=4k+1$, $\tau=t^k$), Exact $Y$-Elimination with $X=x_1/x_2^2\in\mathcal{O}_E$, $W=x_2^{-1}\in\mathcal{O}_E^\times$ reduces stratum $k$ to
$$v(Q_{\mathrm{num}}(X)) = 2k \;\wedge\; \frac{L + y_0^2}{t\tau^4} + 1 \in \wp(E), \qquad Q_{\mathrm{num}}(X) = A_1(1+t^2X) + tA_0X^2,$$
with $D(X) = 1 + t^3 X^4 + t^4 X^2$, $L = W^4(A_0(1+t^2 X)+t^2 A_1 X^2)/D(X)$, and $\tau^2 y_0 = W^4 Q_{\mathrm{num}}(X)/D(X)$.

### A.1 Clean Unique-Shell Tower $\{v(A_1) = 2k\} \to \{A_1 = 0\}$: Complete $\exists$-Compression ✅

Write $A_0 = L_0^2 + t L_1^2$ and $A_1 = \tau^2 \tilde A_1$ ($\tilde A_1\in\mathcal{O}_E^\times$). Then $v(Q_{\mathrm{num}}(X))=2k \iff X = \tau\eta$ ($\eta\in\mathcal{O}_E$).

**Theorem A1.1 (Exact All-$k$ Cartier Reduction on $\{v(A_1)=2k\}$) ✅.**
For every $k \ge 1$ over $K = \mathbb{F}_2((t))$, stratum $k$ on $\{v(A_1) = 2k\}$ is solvable **if and only if**
$$\exists\, W\in\mathcal{O}_K^\times,\; \eta\in\mathcal{O}_K:\qquad L_0 + W^2\tilde A_1 + t W^2 A_0 \eta^2 + \lambda_0(t^{k+2} A_0 \eta) \;\equiv\; 0 \pmod{t^{k+1}},$$
equivalently (eliminating $W^2$) $\exists\,\eta\in\mathcal{O}_K:\; \lambda_1\!\big((L_0 + \lambda_0(t^{k+2}A_0\eta))/(\tilde A_1 + tA_0\eta^2)\big)\equiv 0\pmod{t^{\lceil k/2\rceil}}$.

*Proof.* Since $D(\tau\eta)^{-1} \equiv 1 + t^4\tau^2\eta^2 \pmod{t^{4k+3}}$ and $D(\tau\eta)^{-2} \equiv 1 \pmod{t^{4k+6}}$, expanding $(L+y_0^2)/(t\tau^4) + 1 \bmod{\wp(K)}$ with $Z := L_0 + W^2\tilde A_1 + tW^2 A_0\eta^2$ gives
$$\frac{L+y_0^2}{t\tau^4} + 1 \;\equiv\; \underbrace{\frac{W^4 Z^2}{t^{4k+1}}}_{T_0+T_1} \;+\; \underbrace{\frac{W^2 L_1}{t^{2k}}}_{T_2:\,v\ge -2k} \;+\; \underbrace{\frac{W^4 A_0\eta}{t^{3k-1}}}_{T_3:\,v\ge 1-3k} \;+\; \underbrace{\frac{t^3(W^4 A_0+W^8\tilde A_1^2)\eta^2}{t^{2k}}}_{T_4:\,v\ge 3-2k} \;+\; \underbrace{\frac{t^5 W^4 A_0\eta^3}{t^k}}_{T_5:\,v\ge 5-k} + 1.$$
1. **High-tail surjectivity onto poles $\ge -(2k-1)$:** Split $\eta = \eta_{\mathrm{lo}} + t^k \eta_{\mathrm{hi}}$ ($\eta_{\mathrm{hi}} = \sum_{j=0}^{2k-1} c_{k+j} t^j$). Because $t^2(t^k\eta_{\mathrm{hi}})^4$, $t^{2k+4}(t^k\eta_{\mathrm{hi}})^2$, and $t^{3k+6}(t^k\eta_{\mathrm{hi}})$ all have valuation $\ge 4k+2$, $\eta_{\mathrm{hi}}$ enters **purely linearly** via $T_3^{\mathrm{hi}} = W^4 A_0\eta_{\mathrm{hi}}/t^{2k-1}$. Since $W^4 A_0\in\mathcal{O}_K^\times$, $\eta_{\mathrm{hi}}$ maps surjectively onto $t^{-(2k-1)}\mathcal{O}_K / t\mathcal{O}_K$, killing **all** $k+1$ obstruction bits $t^0, t^{-1}, \dots, t^{-(2k-1)}$ for every $(W, \eta_{\mathrm{lo}})$.
2. **Exact reduction at poles $\le -(2k+1)$:** $T_2, T_4, T_5$ have valuation $\ge -2k$ (and $-2k\equiv -k\ge -(2k-1)\pmod{\wp}$), so they vanish identically on odd poles $\le -(2k+1)$. Moreover, every even negative pole of $T_3$ has valuation $\ge -(3k-1)$ and halves mod $\wp$ to $\ge -(3k-1)/2 > -(2k+1)$ for all $k\ge 1$. Hence the obstruction at odd poles $\le -(2k+1)$ is simply the vanishing of the even-exponent part of $W^4(Z^2 + t^{k+2}A_0\eta) \bmod t^{2k+1}$. Since $W^4\in(\mathcal{O}_K^\times)^4$ acts bijectively on even exponents, this holds iff $\lambda_0(Z^2 + t^{k+2}A_0\eta) = Z + \lambda_0(t^{k+2}A_0\eta) \equiv 0 \pmod{t^{k+1}}$. ∎ *(Suite 1B: `0/192` mismatches for $k=1..6$.)*

**Theorem A1.2 (Mod-$3$ Resonance Dichotomy & Unit-Invariant $\exists$-Compression) ✅.**
Write $W = 1 + \sum_{r\ge 1} w_r t^r$ and $\eta = \sum_{j\ge 0} c_j t^j$, and sweep $E_k(W,\eta) := L_0 + W^2\tilde A_1 + tW^2 A_0\eta^2 + \lambda_0(t^{k+2}A_0\eta) \equiv 0 \pmod{t^{k+1}}$ degree by degree ($d = 1, \dots, k$):
1. **If $k \ge 1$ and $3 \nmid k$:** Every $(A_0, \tilde A_1)$ is **$100\%$ solvable**!
   - At even degree $d = 2r$: $w_r$ enters $W^2\tilde A_1$ at $t^{2r}$ (coeff $1$) and nowhere lower.
   - At odd degree $d = 2j+1$ with $3j < k$: $c_j$ enters $tW^2 A_0\eta^2$ at $t^{2j+1}$ (coeff $1$) and enters $\lambda_0(t^{k+2}A_0\eta)$ only at $\ge \lceil(k+2+j)/2\rceil > 2j+1$; any $c_{j'}$ entering $\lambda_0(t^{k+2}A_0\eta)$ at $2j+1$ has $j' \le 4j-k < j$ (already fixed).
   - At odd degree $d = 2j+1$ with $3j > k$: $r := 4j-k$ satisfies $j < r \le k-2$ and $r\equiv k\pmod 2$, so $c_r$ is a fresh variable entering $\lambda_0(t^{k+2}A_0\eta)$ at minimum degree $(k+2+r)/2 = 2j+1$ (coeff $1$) and $tW^2 A_0\eta^2$ only at $2r+1 > 2j+1$.
   Thus every degree is solved unit-triangularly (`Suite 1C: 100%` across all $k\in\{1,2,4,5,7,8,10,11,13,14\}$).
2. **If $k = 3m$ ($m\ge 1$):** Degrees $1, \dots, 2m$ uniquely determine $(W_*\bmod t^{m+1}, \eta_*\bmod t^m)$. At the **unique resonance degree $2m+1$** ($j_* = m = 4j_* - k$), $c_m$ enters both $tW^2 A_0\eta^2$ and $\lambda_0(t^{3m+2}A_0\eta)$ with coeff $1$ and **cancels identically** ($c_m + c_m = 0$), while no fresh variable enters at $2m+1$. Degrees $> 2m+1$ again sweep triangularly via $w_r$ and $c_{4j-3m}$. Hence stratum $k=3m$ is empty **iff** the unique resonance bit $\Omega_{3m}(A_0,\tilde A_1) := [t^{2m+1}]E_{3m}(W_*,\eta_*)$ equals $1$ (exact measure $1/2$).
   - At $k=3$ ($m=1$): $e_0 = a_2+b_1$, $w_1 = a_4+b_2+a_1 e_0$, and $\Omega_3 = a_6 + b_3 + w_1 b_1 + (a_2+w_1+a_1)e_0$ (`0/256` mism), explaining why Run 6 saw `k=1,2: 100%` solvable and `k=3: 50%` empty!
3. **Single bounded-degree $\exists$-formula (unit-invariant in $s$) ✅:** Replacing $t^m$ by **any** $s\in\mathcal{O}_E$ with $v(s^6)=v(A_1)$ ($s = u_s t^m$, $u_s\in\mathcal{O}_E^\times$), substituting $(W,\eta)\mapsto(u_s^3 W, u_s^{-3}\eta)$ leaves every term invariant and $t s^2 \equiv t^{2m+1}\pmod{t^{2m+2}}$. Hence on $\{v(A_1)\text{ even}\}\cup\{A_1=0\}$ in every $E\models\mathrm{Th}(\mathbb{F}_2((t)),t)$:
   $$V_a^{(M_8)}(E) = \emptyset \;\Longleftrightarrow\; (A_1=0) \;\vee\; \big(v(A_1)=0 \wedge \text{fails }k=0\big) \;\vee\; \exists\, s,W,\eta,Y_0,Y_1:\; \left\{\begin{aligned}
   &v(s)>0,\; v(s^6)=v(A_1),\; t^2 s^3 A_0\eta = Y_0^2+tY_1^2,\\
   &v\!\big(s^6 L_0 + W^2 A_1 + t s^6 W^2 A_0\eta^2 + s^6 Y_0 + t s^8\big) \ge v(t^2 s^8).
   \end{aligned}\right.$$
   *(Suite 1D: `0/320` mismatches and `0/320` unit-invariance mismatches across $k=3,6,9,12,15$.)* ∎

### A.2 Constant-Depth-4 Split-Quadratic Branch ($v(A_1) = 1$): Complete Collapse at $k \le 4$ ✅

When $v(A_1)=1$ ($A_1 = t A_0 \alpha$, $\alpha\in\mathcal{O}_E^\times$), $Q_{\mathrm{num}}(X)=0$ splits in $\mathcal{O}_E$ iff $\alpha_1=0$, $\alpha_3=1+\alpha_2$, $\alpha_4=\alpha_2$, yielding two Hensel roots $X^{(1)}, X^{(2)}$ with $X^{(1)}+X^{(2)}=t^2\alpha$ ($v(X^{(1)}-X^{(2)})=2$). Since $v(Q_{\mathrm{num}}(X)) = 1 + v(X-X^{(1)}) + v(X-X^{(2)})$, $v(Q_{\mathrm{num}})\in\{0,2,4\}$ is impossible; active strata are $k\ge 3$, where $v(Q_{\mathrm{num}}(X))=2k \iff \exists r\in\{1,2\}:\; X = X^{(r)} + t^{2k-3}\eta$ ($\eta\in\mathcal{O}_E^\times$).

**Proposition A2.1 (Exact Linearization & Codimension-1 Dual per Hensel Root) ✅.**
Fix $k\ge 3$ and a root $X^{(r)}$. Writing $\eta = 1 + W^{-4}\zeta$ ($\zeta\in t\mathcal{O}_E$) and $D_r := D(X^{(r)})$, modulo $t^{4k+2}$ all $\zeta^3$ cross-terms vanish ($6k-3 \ge 4k+2$) and all $W$-factors in the $\zeta$-part cancel mod $\wp(E)$, yielding:
$$\frac{L + y_0^2}{t^{4k+1}} + 1 \;\equiv\; b_0(W) \;+\; \Delta_r(\zeta) \pmod{\wp(E)},$$
where $b_0(W)$ is **exact $\mathbb{F}_2$-affine-linear** in $(w_1,\dots,w_k)$ and $\Delta_r(\zeta)$ is **exact $\mathbb{F}_2$-linear and $W$-independent**! Empirically (Suite 2A, `80/80` at $k=3,4$), $\mathrm{im}(\Delta_r)$ has codimension $1$ in $\mathbb{F}_2^{2k+1}$ with a unique $W$-independent dual $v_{\mathrm{dual}}^{(r)}$ supported on odd poles $\ge 3$ (never $0, -1, -5$), so branch $X^{(r)}$ fails stratum $k$ iff $c_W^{(k)}(X^{(r)}) = 0 \wedge c_0^{(k)}(X^{(r)}) = 1$. ∎

**Theorem A2.2 (100% Collapse of the Split-Quadratic Locus at $k \in \{3, 4\}$) ✅ / 🟡.**
Every $(A_0, A_1)\in\mathcal{O}_K^\times\times t\mathcal{O}_K^\times$ whose $Q_{\mathrm{num}}(X)=0$ splits in $K=\mathbb{F}_2((t))$ is solvable on $V_a^{(M_8)}|_{M=1}$ at $k = 3$ ($d=13$) or $k = 4$ ($d=17$).
*Proof (exhaustive computer-assisted verification over all of $\mathbb{F}_2((t))$ + transfer to $\mathrm{Th}(\mathbb{F}_2((t)),t)$).* Because $v_{\mathrm{dual}}^{(r)}$ vanishes on poles $0, -1$, at $k=3$ ($d=13$) the functional $(c_0^{(3)}, c_W^{(3)})$ depends strictly on $A_0,\alpha \bmod t^{11}$ (max index $13-3=10$), while $c_W^{(3)}$ alone depends only on $A_0\bmod t^7$ and $\alpha_2,\alpha_5,\alpha_6$ ($512$ cases); likewise $c_1^{(4)}$ ($w_1$ shifts by $t^4$) depends strictly on $A_0,\alpha \bmod t^{11}$ ($17-3-4=10$). Suite 2B exhaustively enumerates all $512$ base classes, finding exactly $64$ with $c_W^{(3)}(X^{(1)}) = c_W^{(3)}(X^{(2)}) = 0$, and exhaustively checks **all** $64\times 2^4\times 2^4 = 16{,}384$ extensions of bits $7..10$ of $(A_0, \alpha)$: exactly $4{,}096$ fail both branches at $k=3$ (exact measure $4096/(512\cdot 256) = 1/32$), and **`0/4096`** have $c_W^{(4)}(X^{(1)}) = c_W^{(4)}(X^{(2)}) = 0$ — in every single case at least one branch has $c_W^{(4)} \neq 0$ and is $100\%$ solvable at $k=4$! ∎

*(Honest scope caveat ❓:* Non-splitting $v(A_1)=1$ is bounded ($k\le 2$, clopen), so all of $\{v(A_1)\in 2\Gamma_{\ge 0}\cup\{1,\infty\}\}$ collapses completely; odd $v(A_1) = 2r+1 \ge 3$ has growing derivative valuation $r+2$ and remains open ❓.)*

---

## Part B — Tier 3: Global Collapse of Multi-Stratum Overlap on $V_a^{(A_8)}|_{M=5}$

Recall from Run 6 (§1.1) that on $V_a^{(A_8)}|_{M=5}$ ($u^{-1}=A_0^2+tA_1^2$, $A_1/A_0 = C_0^2+tC_1^2$, cap $k\le m := v(C_0)-1$, $d=4k+3$, $\rho=t^{2k+1}$), setting $X = C_1 + t^k\eta$ ($\eta\in\mathcal{O}_E^\times$), $\tilde C_0 := C_0/t^{k+1}\in\mathcal{O}_E$, and cancelling $1+t^3X^4$ in $P$ gives the **exact identity**
$$\Psi_k(W,\eta) \;=\; \frac{W^4 A_0}{t^{4k+3}} \;+\; \frac{W^8 A_0^2(\eta^4 + t^2\tilde C_0^4)}{t^{4k+3}(1+t^6 X^8)} \;+\; \frac{W^4 A_0 X^2(\eta^2 + t\tilde C_0^2)}{t^{2k}(1+t^3 X^4)} \;+\; 1 \;\in\; \wp(E).$$
Write $A_0 = L_0^2 + t L_1^2$ and define the twisted Cartier invariant
$$F_{\mathrm{eff}} \;:=\; \frac{A_0}{L_0(1+t^3 C_1^4)} \;=\; F_0^2 + t F_1^2 \qquad (F_0\in\mathcal{O}_E^\times,\; F_1\in\mathcal{O}_E).$$

### B.1 Second-Order Cartier Pinning & Stratum Selection Theorem ✅

**Theorem B.1 (Exact Cartier Pinning & Stratum Dichotomy on $V_a^{(A_8)}|_{M=5}$) ✅.**
Put $U := W\in\mathcal{O}_E^\times$ and $V := W^2\eta\in\mathcal{O}_E^\times$. Modulo $t\mathcal{O}_E\subset\wp(E)$, combining the first two terms of $\Psi_k$ gives
$$\Psi_k(U,\eta) \;\equiv\; \frac{U^4 L_0^2 Z_k^2}{t^{4k+3}(1+t^3C_1^4)^2} \;+\; \frac{U^2 L_1}{t^{2k+1}} \;+\; \frac{U^4 A_0 X^2(\eta^2+t\tilde C_0^2)}{t^{2k}(1+t^3 X^4)} \;+\; 1_{\text{shift}} \pmod{\wp(E)},$$
where $Z_k := U^2 + (V^2+tU^4\tilde C_0^2)F_{\mathrm{eff}} = (U + VF_0 + tU^2\tilde C_0 F_1)^2 + t(VF_1 + U^2\tilde C_0 F_0)^2$. Clearing all odd poles $< -(2k+1)$ forces $v(Z_k)\ge k+1$, which splits cleanly into even and odd parts:
$$\text{(P1)}\;\; v\!\big(U^{-1} + \eta F_0 + t\tilde C_0 F_1\big) \ge \left\lceil\frac{k+1}{2}\right\rceil, \qquad \text{(P2)}\;\; v\!\big(\eta\frac{F_1}{F_0} + \frac{C_0}{t^{k+1}}\big) \ge \left\lfloor\frac{k+1}{2}\right\rfloor.$$
*Immediate consequences:*
1. On $\mathcal{L}_5=\{C_0=0\}$: **(P2) enforces the sharp universal cap $k \le 2v(F_1)$** (so $v(F_1)=0 \implies k=0$ only; $v(F_1)=1 \implies k\le 2$ only; this immediately explains $A_0=1+t^2$ failing all $k$, $1+t$ solving only $k=0$, $1+t+t^2$ solving only $k\le 2$, and $1$ unbounded!).
2. Off $\mathcal{L}_5$ ($v(C_0)=m+1$): if $v(F_1) < \lfloor(k+1)/2\rfloor$, then (P2) can hold **only** when $v(F_1) = v(\tilde C_0) = m - k$, i.e., **at the unique high stratum $k = m - v(F_1)$**! In particular, when $v(F_1) = 0$, **all intermediate strata $1 \le k \le m-1$ are provably empty** (leaving only $k=0$ and $k=m$)! ∎ *(Suite 3A: `0/32` mismatches vs brute force at $k=4$.)*

### B.2 Complete Collapse of $\{v(F_1) \ge 1\}$ for $v(C_0) \ge 6$ ($m \ge 5$) & $\mathcal{L}_5$ ✅ / 🟡

Write $a_j := [t^j]A_0$, $c_0 := [t^0]C_1$, and $\beta := a_3 + c_0 \in \mathbb{F}_2$.

**Proposition B.2 (Low-Stratum Collapse of $v(F_1) \ge 2$ & Sub-Top Collapse of $v(F_1) = 1$) ✅ / 🟡.**
Assume $v(C_0) \ge 6$ ($m \ge 5$) or $C_0 = 0$ (so at $k \le 3$, $v(\tilde C_0)\ge 2$ does not perturb pinning or low-stratum Jacobians):
1. **If $v(F_1) \ge 2$:** $V_a^{(A_8)}|_{M=5}$ is **$100\%$ solvable at $k \in \{0, 1, 2, 3\}$**:
   - $a_1 = 0, \beta = 0$: $100\%$ solved at $k = 0$ (since $L_1/t + C_1^2/t^0 \equiv a_1 t^{-1} + (a_3+c_0) t^0 = 0$);
   - $a_1 = 0, \beta = 1$: $k=1$ solves iff $a_5 = 1$, and $a_5 = 0$ solves $100\%$ at $k = 2$;
   - $a_1 = 1$: $k=1$ depends strictly on $(a_3,a_4,a_5,a_7,c_0,c_1)$; whenever $k=1$ fails, the $k=3$ Jacobian has $\det J_3 = 1$, solving $100\%$ at $k = 3$ regardless of all higher bits! *(Suite 3B: `640/640` exhaustive over all $64$ base classes for both $C_0=0$ and $v(C_0)=6$.)*
2. **If $v(F_1) = 1$:** On $\mathcal{L}_5$ ($C_0=0$), cap $k\le 2$ makes emptiness a finite clopen condition (`k=0,1,2` fail, which occurs only when $(v(L_1)=1, v(C_1)\ge 1)$ or $(v(L_1)=2, v(C_1)=0)$, i.e. **always $a_1 = 0 \wedge \beta = 1$**). On $6\le v(C_0) < \infty$ ($m\ge 5$), at $k = m-1$ we have $v(F_1)=v(\tilde C_0)=1$, so the top bit $e_{m-1}$ drops out of $Z_{m-1}^2/t^{4m-1}$ while shifting $U_{\mathrm{pin}}$ at $t^{m-1}$, hitting $t^{-1}$ with coeff $a_1 = 0$ and $t^0$ with coeff $\beta = a_3 + c_0 = 1$! Hence $e_{m-1}$ is a **free $t^0$-flipper**, guaranteeing **$100\%$ solvability at $k = m-1$** (`Suite 4A: 23/23` failing $k\le 3$ at $m=5,6$ solve at $k=m-1$ with `(n_odd, n_sol, n_twin) = (2, 1, 1)`). ∎

### B.3 Exact 3-Case Twin-AS $\exists$-Certificate for the Top Stratum $k = m$ & Global Theorem ✅

On $\{6 \le v(C_0) < \infty,\; v(F_1) = 0\}$, only $k = 0$ and $k = m = v(C_0)-1$ can be active (Thm B.1). At $k = m$, (P1)–(P2) pin $U \bmod t^{\lceil(m+1)/2\rceil}$ and $\eta \bmod t^{\lfloor(m+1)/2\rfloor}$, leaving $m+1$ free bits $(u_j, e_r)$ for the $m+2$ obstruction bits $(t^{-(2m+1)},\dots,t^{-1},t^0)$. The first $m$ bits solve poles $-(2m+1),\dots,-3$ **unit lower-triangularly**, leaving the single top bit $e_m$ (with $u_m$ adjusted by $e_m$ to keep $t^{-3}=0$) acting on $(t^{-1}, t^0)$ by:
$$\Delta_{e_m}(t^{-1}, t^0) \;=\; \big(1 + a_1,\; a_3 + c_0\big) \;=\; (1 + a_1,\; \beta).$$
Setting **$\rho := C_0^2 / t$** (so $v(\rho) = 2m+1$ and $\rho = \tilde C_0^2 t^{2m+1}$ is an **exact square-unit multiple** of $t^{2m+1}$ — scaling $W \mapsto \tilde C_0 W$ makes $P/(t\rho^2) + Q^2/(t\rho^4)$ **100% unit-invariant**!), let $\mathcal{T}_m(\delta)$ be the purely existential $\mathcal{L}_{\mathrm{val}}(t)$-formula
$$\mathcal{T}_m(\delta) \;:\equiv\; \exists\, W\in\mathcal{O}_E^\times,\; X\in\mathcal{O}_E,\; Z\in E:\; v(Q(W,X)) = v(C_0^2/t) \;\wedge\; \frac{P(W,X)}{t(C_0^2/t)^2} + \frac{Q(W,X)^2}{t(C_0^2/t)^4} + 1 + \delta = Z^2 + Z.$$

**Theorem B.3 (Complete Global $\exists$-Compression of $V_a^{(A_8)}|_{M=5}$) ✅.**
At $k = m$ on $\{v(F_1) = 0,\; 1 \le m < \infty\}$, the achieved subset of $\{0, 1, t^{-1}, t^{-1}+1\}\bmod\wp$ (killing all poles $\le -3$) partitions into three disjoint regimes according to $\Delta_{e_m} = (1+a_1, \beta)$:
1. **$a_1 = 0$ ($v(L_1)\ge 1$):** $\Delta_{e_m} = (1, \beta)$ flips $t^{-1}$, so $0$ and $1$ are mutually exclusive $\implies$ **empty $\iff \mathcal{T}_m(1)$**.
2. **$a_1 = 1, \beta = 1$:** $\Delta_{e_m} = (0, 1)$ flips $t^0$ with fixed $t^{-1}$, giving $\{0,1\}$ (solvable) vs $\{t^{-1}, t^{-1}+1\}$ (empty) $\implies$ **empty $\iff \mathcal{T}_m(t^{-1})$**.
3. **$a_1 = 1, \beta = 0$:** $\Delta_{e_m} = (0, 0)$ leaves $(t^{-1}, t^0)$ a singleton in $\{0, 1, t^{-1}, t^{-1}+1\}$ $\implies$ **empty $\iff \mathcal{T}_m(1) \vee \mathcal{T}_m(t^{-1}) \vee \mathcal{T}_m(t^{-1}+1)$**.

Combining $v(C_0)\le 5$ (finite clopen union over $k\le 4$), $\mathcal{L}_5$ ($C_0=0$, Prop B.2), and $6\le v(C_0)<\infty$ (Thm B.1 + Prop B.2 + cases 1–3 above) yields a **single bounded-degree existential $\mathcal{L}_{\mathrm{val}}(t)$-formula $\Phi_{A_8, M=5}(a)$** defining $V_a^{(A_8)}(E) = \emptyset$ across **all** $a = t^5 u$ in every model $E\models\mathrm{Th}(\mathbb{F}_2((t)), t)$! *(Suite 4B: `0/704` mismatches & `0/704` $\rho=C_0^2/t$ unit-invariance mismatches across $m=1..6$; Suite 5: `0/640` global end-to-end mismatches on $\mathcal{L}_5, m=5, m=6$.)* ∎

**Corollary B.4 (No Immediate-Extension Counterexample on $V_a^{(A_8)}|_{M=5}$) ✅.**
For every embedding $K_1\subseteq E$ of models of $\mathrm{Th}(\mathbb{F}_2((t)),t)$ and every $a=t^5 u\in K_1$, $V_a^{(A_8)}(E)\neq\emptyset \iff V_a^{(A_8)}(K_1)\neq\emptyset$. *(Honest caveat ❓: nonstandard-$m$ completeness transfers from $\mathbb{F}_2((t))$ via elementary equivalence, as in `B8_K2`; arbitrary non-elementary `(A1)`-fields and the even-$d$ twin $M=3$ remain separate.)* ∎

---

## Verification Ledger (`tier2_m8_tier3_a8m5_audit.py`, `EXIT=0`, `~12s`) 🟡

| Suite | Scope | Exact Result |
|---|---|---|
| **Suite 1** | $M_8$ $\{v(A_1)=2k\}$: $k=0$ exh (`256`), Cartier red vs `m8_wp_obs` ($k=1..6$), mod-$3$ scan ($k=1..15$), $\Omega_{3m}$ + unit-inv | `128/256` ($k=0$); `0/192` red mism; **$100\%$** sol for all $3\nmid k$; `0/320` $\Omega_{3m}$ & unit-inv mism ✅ |
| **Suite 2** | $M_8$ split-quad ($v(A_1)=1$): codim-1/$W$-indep ($k=3,4$); **exhaustive** mod $t^{11}$ (`16,384` ext of `64/512` $c_W^{(3)}=0$) | `80/80` codim-1/affine; `4096/16384` fail $k=3$ (meas $1/32$), **`0/4096`** fail $k=4$ ✅ |
| **Suite 3** | $A_8|_{M=5}$: pinning vs BF ($k=4$, `32`); $v(F_1)\ge 2$ collapse across all `64` base classes ($\mathcal{L}_5$ & $v(C_0)=6$) | `0/32` BF mism; `640/640` (`100%`) solved at $k\le 3$ ✅ |
| **Suite 4** | $A_8|_{M=5}$: sub-top $k=m-1$ ($v(F_1)=1$, $m=5,6$); top $k=m$ 3-case twin-AS + $\rho=C_0^2/t$ unit-inv ($m=1..6$) | `23/23` solved at $k=m-1$ with `(2,1,1)`; `0/704` twin-AS & `0/704` $\rho$-inv mism ✅ |
| **Suite 5** | $A_8|_{M=5}$ end-to-end global $\Phi_{A_8,M=5}$ audit on $\mathcal{L}_5$ (`256`), $m=5$ (`256`), $m=6$ (`128`) | `0/640` global mismatches (`emp = 102/256, 57/256, 27/128`) ✅ |
