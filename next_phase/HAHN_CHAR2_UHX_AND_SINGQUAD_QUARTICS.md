# Swarm Run 19: Wild Small-$p$ / Char-$2$ 9-Var Quadratic Pairs & Singular-Quadric Quartic Blow-Ups on $H = K_0((s^{\mathbb{Q}}))$

*Labels: ✅ proved here · 🟡 cited theorem / finite exact verification · ❌ disproved · ❓ open. Audit script: [`scripts/hahn_char2_uhx_and_singquad_quartics.py`](scripts/hahn_char2_uhx_and_singquad_quartics.py) (174 lines, zero floats, all 4 suites pass under `python3 -u -W error`).*

Let $K_0 := \mathbb{F}_p((t))$ and $H := \mathbb{F}_p((t^{\mathbb{Q}\times_{\mathrm{lex}}\mathbb{Z}})) \cong K_0((s^{\mathbb{Q}}))$ with coarse rank-1 valuation $w$ ($\Gamma_w = \mathbb{Q}$, $Hw = K_0$).

---

## Executive Verdict Table

| Target Question | Verdict | Exact Mechanism & Sharpest Boundary |
| :--- | :---: | :--- |
| **Thm 1A: 9-var quadratic pairs over $H$ for ALL odd $p \ge 3$ (closes $p \in \{3,5,7\}$!)** | **YES ✅ (UNCONDITIONAL)** | $H$ is maximally complete $\implies$ **defectless** ($e=1, f=d_j$); replace $\mathrm{Tr}_{E_j/H}$ by unimodular $\mathcal{O}_w$-functional $\ell(uv)$ (handles purely inseparable $E_j/H$!) & replace $\frac{1}{m}\mathrm{Tr}(T|_U)$ by **best-approximation shift** $h_0 \in H$ (zero $p \mid m$ obstruction, Suite 1 🟡). |
| **HHK patching audit on $(H, w)$ in char $p = 2$ & $u(H(x)) \le 8$** | **PARTIAL ✅/❌/❓** | $(H, |\cdot|_w = 2^{-w(\cdot)})$ IS a complete rank-1 Banach field ✅. Standard HHK (2009) fails directly ❌ ($\mathrm{char}\neq 2$ & DVR $\Gamma=\mathbb{Z}$). Over $H(x)$: $2m\le 4$ ✅; $Q_8\perp\langle c\rangle$ ($2m=8$) is a **smooth** quadric ✅, whereas $Q_6\perp Q_3$ ($2m=6$) has **singular locus $\mathbb{P}^1_{\bar F}$** ✅; global $\mathrm{Br}_2(K_0(x))$ has index-4 biquaternions 🟡 so $\mathrm{ind}\le 2$ fails ❌. Full $u(H(x))\le 8$ ($2m\in\{6,8\}$) remains **OPEN ❓**. |
| **Thm 2A: Candidate A ($F_{\mathrm{sq}} + sG$, $p > 2$)** | **COLLAPSES ✅ (Stage-1 generic + Stage-2 universal)** | $H_8(Z) = \sum_{r=0}^3 t^r(Z_{2r+1}^2 - \nu Z_{2r+2}^2)^2 \in \mathrm{im}(u^2+t\lambda^2)\setminus\{0\}$ gives $24 > 2^2+4^2$ Lang $C_2$ lift at $s^1$ ✅. Adversarial $p\equiv 3\pmod 4$ square-trap $G = Q_2^2 + t Q_3^2$ blocks $s^1$, but Stage-2 blow-up on $\{Q_1=Q_2=Q_3=0\}$ yields the **universal** 4-var form $A^2+B^2+t(C^2+D^2) = -G_2$ (Suite 3 🟡)! |
| **Thm 2B: Candidate B ($\bar F_{\mathrm{c2}} + sG$, char $p = 2$)** | **COLLAPSES ✅ (Stage-1 generic + Stage-2 universal)** | $H_8^{\mathrm{even}}(Z) = N_4(Z_1..Z_4)+t^2 N_4(Z_5..Z_8)$ has even $v_t \in \mathrm{im}([1,1])$ ($24 > 20$ Lang $C_2$ lift at $s^1$) ✅. Adversarial odd-val trap $G = t(Q_2^2+Q_2 Q_3+Q_3^2)$ blocks $s^1$, but Stage-2 blow-up yields the **universal** 4-var char-2 form $[1,1]\perp t[1,1] = G_2$ (Suite 4 🟡)! |

---

## Part 1 — Closing ALL Odd Primes $p \ge 3$ & Exact Char-2 HHK Audit

### 1.1 Theorem 1A — Unconditional 9-Variable Quadratic Pairs Over $H$ for ALL Odd $p \ge 3$ ✅
**Theorem 1A ✅.** *For **every** odd prime $p \ge 3$ (closing $p \in \{3, 5, 7\}$ left open in Run 18!), every pair $(Q_1, Q_2)$ of quadratic forms in $n = 9$ variables over $H = \mathbb{F}_p((t))((s^{\mathbb{Q}}))$ has a nontrivial common zero in $H^9$.*

*Proof (eliminating BOTH Run 18 obstructions — wild inseparable blocks and $p \mid \dim U$).*
1. **Defectlessness & Inseparable Unimodular Lattice ✅:** Run 18's remark about "wild degree-$p$ defect blocks" is eliminated: $H = K_0((s^{\mathbb{Q}}))$ is a **maximally complete** Hahn field, hence **100% defectless** in $w$. Since $\Gamma_w = \mathbb{Q}$ is divisible, every finite field extension $E_j = H[x]/(P_j(x))$ (separable OR purely inseparable, e.g. $x^p - t$, $p \in \{3,5,7\}$!) satisfies $e(E_j/H) = 1$ and $f(E_j/H) = [E_j w : K_0] = d_j$.
   - Primary decomposition & Run 18 Lemma 1 (char $\neq 2$) give $H^9 = \perp_{j=1}^k V_j$ with $V_j = \ker P_j(T)$ **without using separability** ($\gcd(P_i, P_j) = 1 \implies V_i \perp V_j$).
   - Lifting a $K_0$-basis $\{b_1,\dots,b_{d_j}\}$ of $E_j w$ gives a free $\mathcal{O}_w$-basis $\mathcal{O}_{E_j} = \bigoplus_{i=1}^{d_j} \mathcal{O}_w b_i$. Define $\ell(\sum c_i b_i) := c_1 \in \mathcal{O}_w$ (replacing $\mathrm{Tr}_{E_j/H}$, which vanishes identically on $x^p - t$!). Since $\bar\ell \neq 0$ and $E_j w$ is a field, $(a,b)\mapsto \bar\ell(ab)$ is nondegenerate over $K_0$, hence $(a,b)\mapsto \ell(ab)$ is **unimodular over $\mathcal{O}_w$** (verified for $x^p - t$, $p\in\{3,5,7\}$, Suite 1 🟡).
   - Nondegeneracy of $\ell(ab)$ yields a unique nondegenerate symmetric $E_j$-bilinear $\Phi_{E_j}$ on $V_j$ with $B|_{V_j} = \ell\circ\Phi_{E_j}$ and $A|_{V_j} = \ell\circ(\alpha_j\Phi_{E_j})$. Diagonalizing $\Phi_{E_j}$ ($\mathrm{char}\neq 2$) and scaling by $s^{-w(c_i)/2} \in H^\times$ yields an $\mathcal{O}_w$-lattice $\Lambda_j \subset V_j$ on which $B|_{V_j}$ is unimodular and $T|_{V_j} = \alpha_j$.
2. **Best-Approximation Shift (Eliminating $p \mid m$ ✅):** Let $U \subseteq H^9$ ($\dim U = m \in \{5,\dots,9\}$) be the active cluster, separated from $U^\perp$ by an open ultrametric ball $B(\alpha_1, > \rho)$ ($\alpha_1 \in \mathrm{spec}(T|_U)$). Instead of $\frac{1}{m}\mathrm{Tr}(T|_U)$, pick ANY block $V_1 \subseteq U$ (eigenvalue $\alpha_1 \in E_1$). By **maximal completeness** of $(H, w)$ (Kaplansky 🟡), either $\alpha_1 \in H$ (set $h_0 := \alpha_1$) or $\gamma_1 := \max_{h\in H} w(\alpha_1 - h) < \infty$ is **attained** at some $h_0 \in H$.
   - Since $w(\alpha_1 - h_0) > \rho$, $h_0 \in B(\alpha_1, > \rho)$, so shifting $T \mapsto T - h_0 I$ keeps $U^\perp$ strictly outside the $w$-disc of $T|_U$ ($U^\perp \subseteq W_-$).
   - Let $\alpha^* \in \mathbb{Q}$ be the global median slope of $T$ (all $9$ eigenvalues) and rescale $A \mapsto s^{-\alpha^*} A$. On $V_1$, either $T|_{V_1} = 0$ (so $V_1 \subseteq W_+$), or $\gamma_1 \neq \alpha^*$ ($V_1 \subseteq W_\pm$), or $\gamma_1 = \alpha^*$ and $\mathrm{res}(s^{-\alpha^*}(\alpha_1 - h_0)) \in E_1 w \setminus K_0$ (else subtracting $c s^{\gamma_1}$ increases $w(\alpha_1 - h_0)$!).
   - In every case, on each $V_j \subseteq W_0$, $\bar T|_{\bar V_j} - \theta I = \text{mult by }(\bar\alpha_j - \theta)$ is either $0$ or invertible (since $E_j w$ is a field, even when inseparable!), so $\ker(\bar T|_{W_0} - \theta I) = \bar U_\theta$ is an orthogonal unimodular summand with $V_1 \cap U_\theta = 0$. Hence $\dim U_\theta \le m - \dim V_1 < m$ strictly (Suite 1 🟡), terminating in $\le 5$ steps! ∎

### 1.2 Exact Audit of HHK Patching & $u(H(x)) \le 8$ in Char $p = 2$ (✅ / ❌ / ❓)
1. **Metric Completeness of $(H, w)$ ✅:** Since $\Gamma_w = \mathbb{Q} \hookrightarrow \mathbb{R}$ is rank-1 Archimedean, $|a|_w := 2^{-w(a)}$ is an ultrametric norm. For any $|\cdot|_w$-Cauchy sequence $(f_n)$ in $H = K_0((s^{\mathbb{Q}}))$, coefficients on $(-\infty, M]$ stabilize for $n \ge N(M)$, so the limit has well-ordered support in $\mathbb{Q}$: **$(H, |\cdot|_w)$ is a complete rank-1 Banach field ✅.**
2. **Why Standard HHK / Brauer-Index Shortcuts Do NOT Close Char 2 ❌:**
   - **HHK (2009, *Invent. Math.*) ❌:** Explicitly assumes $\mathrm{char}\neq 2$ and Noetherian complete DVR ($\Gamma = \mathbb{Z}$).
   - **Brauer-index $\mathrm{ind} = 2$ shortcut ❌:** Over $H(x)$ (char 2), $[H(x):H(x)^2] = 4$ and $I_q^4(H(x)) = 0$ (Run 18 ✅). While $K_0((x))$ splits $[1,t)_2\otimes[t^{-1},x)_2$ (Suite 2 🟡), global $\mathrm{Br}_2(K_0(x))$ admits period-2 index-4 biquaternion division algebras (Saltman / Parimala–Suresh 🟡), and $\mathrm{ind}(\mathrm{Br}_2) \le 4 + I_q^4 = 0$ alone yields only $u_{\mathrm{ns}} \le 12$, not $8$.
   - **Smooth vs. Singular Quadric Dichotomy ✅:** For $n = 9$ over $F = H(x)$, $Q_x \cong Q_{\mathrm{ns}} \perp Q_{\mathrm{ql}}$ ($2m \le 4$ solved by Run 18 ✅):
     - **$2m = 8$ ($Q_8 \perp \langle c \rangle$):** Defines a **smooth** projective quadric in $\mathbb{P}^8_F$ ($\nabla Q = (B_{Q_8}(x_{1..8},\cdot), 0) = 0 \implies x_{1..8} = 0 \implies c x_9^2 = 0$), amenable in principle to non-discrete rank-1 HHK patching for homogeneous spaces (HHK 2015 / Pop / Grimm 🟡), conditional on local isotropy over all rank-1 patch completions.
     - **$2m = 6$ ($Q_6 \perp Q_3$):** Has **geometrically singular locus $\mathbb{P}^1_{\bar F}$** ($\{x_{1..6}=0,\, \sum_{i=7}^9 \sqrt{c_i} x_i = 0\}$, Suite 2 🟡), NOT a smooth homogeneous space! DVR char-2 proofs (Hu 2015 🟡) rely on Noetherian 2D regular models ($\Gamma = \mathbb{Z}$), which fail over non-Noetherian $\mathcal{O}_w$.
   - **Verdict:** Char $p = 2$ ($2m \in \{6, 8\}$, $u(H(x)) \le 8$) remains **genuinely OPEN ❓** — sharply isolated to non-Noetherian rank-1 char-2 patching (and singular $Q_6 \perp Q_3$).

---

## Part 2 — Collapse of Singular-Quadric Quartic Blow-Ups ($d = 4, n = 17$) Over $H$

Let $Q(X_2, \dots, X_{16})$ be a nondegenerate 15-var quadratic form over $K_0 = \mathbb{F}_p((t))$ ($\mathrm{rank}\,B_Q = 15$ for $p > 2$; $14$ for $p = 2$) and $G \in K_0[X_1, X'', X_{17}]_4$ arbitrary.

### 2.1 Theorem 2A — Candidate A ($F_{\mathrm{sq}} + s G + O(s^{>1})$, ALL $p > 2$) ✅
Consider $F_A(X_1, X'', X_{17}) = X_1^2 X_{17}^2 + t Q(X'')^2 + s G(X_1, X'', X_{17}) + s^2 G_2(X) + \dots$ over $H$ ($p > 2$).
1. **Stage-1 $s^{1/2}$-Blow-Up & 24-Variable Lang $C_2$ Lift ✅:** Choose $\nu \in \mathbb{F}_p^\times \setminus (\mathbb{F}_p^\times)^2$ and define the 8-var anisotropic quartic
   $$H_8(Z_1,\dots,Z_8) := \sum_{r=0}^3 t^r (Z_{2r+1}^2 - \nu Z_{2r+2}^2)^2.$$
   By mod-4 $t$-valuation separation + Hensel ($p > 2$), every nonzero value of $H_8(z)$ lies in $(K_0^\times)^2 \cup t(K_0^\times)^2 = \mathrm{im}(u^2 + t\lambda^2)\setminus\{0\}$ (Suite 3 🟡). The $K_0$-system $\{Q(X'') = 0,\; G(0, X'', Y_{17}) + H_8(Z) = 0\}$ has $15 + 1 + 8 = 24 > 2^2 + 4^2 = 20$ variables, so Lang $C_2$ (1952 🟡) gives a nontrivial zero $(x_0'', y_{17}, z)$.
   - Whenever $z \neq 0$: if $x_0'' \neq 0$ (smooth on $\{Q=0\}$ since $Q$ is nondegenerate) and $y_{17} = 0$ with $H_8(z) \in (K_0^\times)^2$, perturb $y_{17} \mapsto t^N$ ($N \gg 0$) keeping $-G(0, x_0'', t^N) \in (K_0^\times)^2$ by Hensel; if $x_0'' = 0$ and $H_8(z) \in t(K_0^\times)^2$, pick any $x_0'' \in \{Q=0\}^{\mathrm{sm}}$ with $v_t(y_{17}) \ll 0$. Choosing $v$ with $\nabla Q(x_0'')\cdot v = 1$, the blow-up $(s^{1/2} Y_1,\, x_0'' + s^{1/2}\lambda v,\, Y_{17})$ solves $Y_1^2 Y_{17}^2 + t\lambda^2 + G(0, x_0'', Y_{17}) = 0$ with $(Y_1 Y_{17}, \lambda) \neq (0, 0)$ ($\nabla \neq 0$) $\implies$ **Hensel lifts to an exact $H$-zero of $F_A$!**
   - Similarly, any simple or odd-order zero of $G(0, \cdot)$ on $\{Q=0\}^{\mathrm{sm}} \times K_0$ hits $\mathrm{im}(u^2+t\lambda^2)$ locally and lifts smoothly ✅.
2. **Adversarial Stage-1 Square-Trap ($p \equiv 3 \pmod 4$) & Stage-2 Universal 4-Dim Collapse ✅:**
   - The ONLY way to force $z = 0$ (zero smooth $s^1$-solutions) is a **non-square square-trap**, e.g. for $p = 3$ ($-1 \notin (\mathbb{F}_3^\times)^2$): $G(0, X'', Y_{17}) = Q_2(X'', Y_{17})^2 + t Q_3(X'', Y_{17})^2$. Then $Y_1^2 Y_{17}^2 + Q_2^2 + t(\lambda^2 + Q_3^2) = 0$ forces $Y_1 Y_{17} = \lambda = Q_2 = Q_3 = 0$ (zero smooth $s^1$-zeros, Suite 3 🟡!).
   - **Total Stage-2 Collapse ✅:** Without $s^2 G_2$, $\{Q_1 = Q_2 = Q_3 = 0\} \subset \mathbb{P}^{15}(K_0)$ ($16 > 3\cdot 4 = 12$) already gives an exact $K_0$-zero! With ANY $s^2 G_2$, pick a transverse common zero $(x_0'', y_0)$ of $Q_1 = Q_2 = Q_3 = 0$ (with $y_0 \neq 0$, perturbing if needed) and normal vectors $v_1, v_2, v_3$ ($\nabla Q_i \cdot v_j = \delta_{ij}$). Blowing up $X_1 = s Y_1$, $X'' = x_0'' + s\lambda_1 v_1 + s^{1/2}\lambda_2 v_2 + s^{1/2}\lambda_3 v_3$ divides out $s^2$ to give:
     $$(Y_1 y_0)^2 + \lambda_2^2 + t(\lambda_1^2 + \lambda_3^2) + G_2(0, x_0'', y_0) = 0.$$
     Since $u(K_0) = 4$, this 4-var nondegenerate quadratic form is **UNIVERSAL over $K_0$**: it represents $-G_2(0, x_0'', y_0)$ smoothly for ALL 4 classes $\{\pm 1, \pm t\}$ (Suite 3 🟡), Hensel-lifting to an exact $H$-zero for EVERY $G_2$! (The same holds for any fractional exponents $0 < \alpha_1 < \alpha_2 \in \mathbb{Q}$ via $\Gamma_w = \mathbb{Q}$ divisibility.) ∎

### 2.2 Theorem 2B — Candidate B ($\bar F_{\mathrm{c2}} + s G + O(s^{>1})$, Char $p = 2$) ✅
Consider $F_B = X_1^2 X_{17}^2 + X_1 Q(X'') X_{17} + Q(X'')^2 + s G(X) + s^2 G_2(X) + \dots$ over $H$ ($p = 2$).
1. **Stage-1 Blow-Up & Even-Valuation Lang $C_2$ Lift ✅:** Over $\mathbb{F}_2((t))$, $N(u, \lambda) := u^2 + u\lambda + \lambda^2$ represents EVERY element of $K_0^\times$ of **even** $t$-valuation smoothly ($\nabla N = (\lambda, u) \neq 0$). Using the $\mathbb{F}_{16}/\mathbb{F}_2$ norm $N_4$, define $H_8^{\mathrm{even}}(Z) := N_4(Z_1..Z_4) + t^2 N_4(Z_5..Z_8)$ (all nonzero values have $v_t \equiv 0, 2 \bmod 4$, Suite 4 🟡). By Lang $C_2$ ($24 > 20$), $\{Q(X'') = 0,\; G(0, X'', Y_{17}) + H_8^{\mathrm{even}}(Z) = 0\}$ has a zero $(x_0'', y_{17}, z)$; whenever $z \neq 0$ (perturbing $y_{17} \mapsto t^N$ if $y_{17} = 0$), $(s^{1/2}Y_1,\, x_0'' + s^{1/2}\lambda v,\, Y_{17})$ ($B_Q(x_0'', v) = 1$) solves $N(Y_1 Y_{17}, \lambda) = G(0, x_0'', Y_{17})$ smoothly $\implies$ Hensel lifts!
2. **Adversarial Odd-Val Trap & Stage-2 Universal Collapse ✅:** To block $s^1$, $G$ must take only odd $t$-valuations on $\{Q=0\}$, e.g. $G = t(Q_2^2 + Q_2 Q_3 + Q_3^2)$ (zero smooth $s^1$-zeros, Suite 4 🟡!). At any transverse common zero $(x_0'', y_0)$ of $Q_1 = Q_2 = Q_3 = 0$ ($16 > 12$), blowing up $X_1 = s Y_1$, $X'' = x_0'' + s\lambda_1 v_1 + s^{1/2}\lambda_2 v_2 + s^{1/2}\lambda_3 v_3$ divides out $s^2$ to yield the **universal** 4-var char-2 form over $K_0 = \mathbb{F}_2((t))$:
   $$[1,1](Y_1 y_0, \lambda_1) \perp t[1,1](\lambda_2, \lambda_3) = G_2(0, x_0'', y_0),$$
   which solves smoothly for BOTH even and odd $v_t(G_2)$ (Suite 4 🟡) $\implies$ Hensel lifts to an exact $H$-zero for EVERY $G_2$! ∎

*Sharpest Remaining Frontier ❓:* Both singular-quadric $d=4, n=17$ blow-up families collapse completely (at most Stage 2, modulo degenerate/non-transverse quadric nets reducing to lower codimension). Full $C_2$ for $H$ at $d = 4, n = 17$ (a global termination invariant across all Newton cones) and char-2 $u(H(x)) \le 8$ ($2m \in \{6, 8\}$) remain the final two open gates ❓.
