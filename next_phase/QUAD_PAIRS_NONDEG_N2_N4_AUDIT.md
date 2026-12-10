# Swarm Run 25: Non-Degenerate $N = 2$ & Deep $N = 4$ Quadratic Pairs ($s = 2, D = 2$) Over $R_N$

*Zero-float script: [`scripts/quad_pairs_nondeg_n2_n4_audit.py`](scripts/quad_pairs_nondeg_n2_n4_audit.py) (`238` lines, `EXIT=0`, `python3 -u -W error`, pure `int`).*
*Status tags: ✅ proved here · 🟡 exact finite verification · ❌ disproved · ❓ open.*

---

## Executive Verdict Table

| Target Question | Verdict | Sharpest Result |
|---|---|---|
| **1. Single-obstruction $N=2$ ceiling over $\mathbb{F}_2[t]/(t^2)$ (all $r \ge 1$)** | **PROVED ✅** | **Thm. 1 ✅:** Whenever $V_0 \subseteq L_i \cap \{F_{i,1} = 1\}$ (covering all $|V_0| = 1$ `all_m2` lifts), $d_{\mathrm{PC}} \le 6 < 8$ (independent of $r$; $\partial_j G_0 = 0$ derived at deg $\le 4$). |
| **2. Can a transverse-free pair hit ALL 3 strata $S_1, S_2, S_3$?** | **DISPROVED ❌** | **Thm. 2 ✅ (No-3-Way-Split):** For **every** $r \ge 1$, every transverse-free quadratic pair over $\mathbb{F}_2^r$ satisfies $V_0 \subseteq L_i \cup L_j$ for some pair $\{i, j\} \subset \{1, 2, 3\}$ (never all 3!). |
| **3. Does Split-$L_1/L_2$ $N=2$ break $d_{\mathrm{PC}} = 3$?** | **NO (`0/46`) 🟡** | Across `46` genuine 2-way split nondeg $N=2$ pairs ($r \in \{3,4,5,6\}$, incl. `all_m2` at $r=5$): **`46/46` have exact `d_PC = 3`** (and `g1_j * g2_k = 0` derives at deg $\le 3$!). |
| **4. Deep $N=4$ UNSAT lifts of $r=4$ `all_m2` ($n=16$)** | **DICHOTOMY ✅ / `0/6` 🟡** | **Prop. 3C ✅:** Deep $N=4$ lifts exist iff $G_0^{\mathrm{quad}}(w) = 0$ (Run 23's witness has $G_0^{\mathrm{quad}}(w) = 1$, blocking ALL $N=4$ lifts!). For $G_0^{\mathrm{quad}}(w) = 0$: **`6/6` verified deep $N=4$ lifts hit exact `d_PC = 3`** 🟡. |
| **5. $\mathbb{F}_3, r = 3, N = 2$ `all_qrank >= 2` ($n = 6$)** | **BOUNDED $\le 4$ 🟡** | **`15/15`** deep UNSAT lifts satisfy exact $d_{\mathrm{PC}} \in \{3, 4\}$ (`3` at `3`, `12` at `4` $= p+1$; `0` exceed `4`). |

---

## 1. Part 1 — Exact Anatomy of $N = 2$ Quadratic Pairs Over $\mathbb{F}_2[t]/(t^2)$ (All $r \ge 1$)

Write $F_i(x^{(0)} + t x^{(1)}) \equiv E_{i,0}(x^{(0)}) + t E_{i,1}(x^{(0)}, x^{(1)}) \pmod{t^2}$, where $E_{i,0} = F_{i,0}(x^{(0)})$ and
$$E_{i,1} = \sum_{j=1}^r g^{(i)}_j(x^{(0)})\, x_j^{(1)} + h_i(x^{(0)}), \qquad g^{(i)}_j := \partial_{x_j} F_{i,0} \in \mathbb{F}_2[x^{(0)}]_{\le 1}, \quad h_i := F_{i,1} \in \mathbb{F}_2[x^{(0)}]_{\le 2}.$$
Set $V_0 := \{F_{1,0} = F_{2,0} = 0\} \subseteq \mathbb{F}_2^r$ and $L_1 := \{\nabla F_{1,0} = 0\}$, $L_2 := \{\nabla F_{2,0} = 0\}$, $L_3 := \{\nabla(F_{1,0} + F_{2,0}) = 0\}$. Over $\mathbb{F}_2$, UNSAT mod $t^2$ is equivalent to
$$V_0 \;\subseteq\; (L_1 \cap \{h_1 = 1\}) \cup (L_2 \cap \{h_2 = 1\}) \cup (L_3 \cap \{h_1 + h_2 = 1\}).$$
Note that Run 23 Thm. 1A applied directly to the $4$ bit-slice quadratics $(E_{1,0}, E_{2,0}, E_{1,1}, E_{2,1})$ already yields a universal $r$-independent ceiling $d_{\mathrm{PC}} \le 4 \cdot 2 \cdot 1 = 8$ at fixed $N = 2$ (and $4 N$ at general $N$). We now prove sharper structural theorems explaining the empirical `d_PC = 3` collapse.

**Lemma 1 (Linear-Product Elimination Over $V_0$ ✅).**
Let $F_{1,0}, F_{2,0} \in \mathbb{F}_2[x_1, \dots, x_r]_{\le 2}$ and $\ell_1, \dots, \ell_k \in \mathbb{F}_2[x_1, \dots, x_r]_{\le 1}$ satisfy $\ell_1 \cdots \ell_k = 0$ identically on $V_0$. Then PC derives $\ell_1 \cdots \ell_k = 0$ from $\{F_{1,0}, F_{2,0}\}$ and Boolean axioms at **peak degree $\le k + 3$** (independent of $r$).

*Proof.* Let $S := \{\ell_1 = \dots = \ell_k = 1\} \subseteq \mathbb{F}_2^r$. If $S = \emptyset$, $\ell_1 \cdots \ell_k \equiv 0 \pmod{x_i^2 - x_i}$ at degree $\le k$. Otherwise $S$ has codimension $m \le k$; under $\mathrm{AGL}_r(\mathbb{F}_2)$ (which preserves exact PC degree over $\mathbb{F}_2$ via $(Ax+b)_i^2 - (Ax+b)_i = \sum_j A_{ij}(x_j^2 - x_j)$), choose independent generators $y_1, \dots, y_m \in \{\ell_1, \dots, \ell_k\}$ so $S = \{y_1 = \dots = y_m = 1\}$. Write $F_{i,0} = \tilde{F}_i(y_{m+1}, \dots, y_r) + \sum_{a=1}^m (y_a + 1) Q_{i,a}(y)$ ($\deg Q_{i,a} \le 1$). Since $(\tilde{F}_1, \tilde{F}_2)$ is UNSAT on $\mathbb{F}_2^{r-m}$, Run 23 Thm. 1B yields a PC refutation $\Pi$ of $(\tilde{F}_1, \tilde{F}_2)$ of degree $\le 3$. Multiplying every line of $\Pi$ by $M := y_1 \cdots y_m$ derives $M = 0$ at peak degree $\le m + 3$: indeed $M \tilde{F}_i = M F_{i,0} + \sum_{a=1}^m (y_a^2 - y_a)(\prod_{b \neq a} y_b) Q_{i,a}$ has degree $\le m + 2$, and every rule of $\Pi$ adds at most $m$ to degree. Multiplying $M = 0$ sequentially by the remaining $k - m$ forms $\ell_j$ yields $\ell_1 \cdots \ell_k = 0$ at degree $\le \max(m+3, k) \le k + 3$. ∎

**Theorem 1 (Single-Obstruction $N = 2$ Collapse Ceiling ✅).**
Let $(F_1, F_2)$ be an UNSAT quadratic pair over $\mathbb{F}_2[t]/(t^2)$ in $r \ge 1$ variables. If $V_0 \subseteq L_i \cap \{h_i = 1\}$ for a single $i \in \{1, 2, 3\}$ (in particular whenever $|V_0| = 1$, covering all `40/40` $r = 4$ and `25/25` $r = 5$ `all_m2` lifts in Run 23), then
$$d_{\mathrm{PC}}(F_1, F_2) \;\le\; 6 \;<\; 8 \qquad (\text{independent of } r).$$

*Proof.* By an invertible $\mathbb{F}_2$-linear change of equations, WLOG $i = 1$, so $g^{(1)}_j = 0$ and $h_1 = 1$ on $V_0$. By Lemma 1 ($k = 1$), PC derives $g^{(1)}_j(x^{(0)}) = 0$ for every $j \in [r]$ at peak degree $\le 4$. Multiplying each $g^{(1)}_j = 0$ by $x_j^{(1)}$ (deg $\le 2$) and subtracting from $E_{1,1} = \sum_j g^{(1)}_j x_j^{(1)} + h_1 = 0$ derives $h_1(x^{(0)}) = 0$ at peak degree $\le 4$. Finally, $(F_{1,0}, F_{2,0}, h_1)$ is a $3$-equation UNSAT quadratic system over $\mathbb{F}_2^r$, refuting at degree $\le 3 \cdot 2 \cdot 1 = 6$ by Run 23 Thm. 1A. ∎

**Theorem 2 (Universal No-3-Way-Split Theorem ✅).**
For **every** $r \ge 1$ and **every** transverse-free quadratic pair $(F_{1,0}, F_{2,0}) \in \mathbb{F}_2[x_1, \dots, x_r]_{\le 2}^2$ ($V_0 \subseteq L_1 \cup L_2 \cup L_3$), at least one of the three exclusive strata $S_1 := V_0 \cap (L_1 \setminus (L_2 \cup L_3))$, $S_2 := V_0 \cap (L_2 \setminus (L_1 \cup L_3))$, $S_3 := V_0 \cap (L_3 \setminus (L_1 \cup L_2))$ is **empty**. Equivalently, $V_0 \subseteq L_i \cup L_j$ for some pair $\{i, j\} \subset \{1, 2, 3\}$.

*Proof.* Suppose for contradiction $P_1 \in S_1$, $P_2 \in S_2$, $P_3 \in S_3$. Translate so $P_1 = 0$, and set $u := P_2 \neq 0$, $v := P_3 \neq 0$ ($u \neq v$). Let $B_1, B_2$ be the alternating polar forms of $F_{1,0}, F_{2,0}$ over $\mathbb{F}_2$ ($x^T B_i x = 0$). Since $0 \in L_1$ and $u \in L_2$, we have $\nabla F_{1,0}(x) = B_1 x$ and $\nabla F_{2,0}(x) = B_2(x + u)$. Then $P_3 \in L_3$ gives $B_1 v = B_2(v + u)$. Pairing with $v$ gives $0 = v^T B_1 v = v^T B_2 v + v^T B_2 u = B_2(u, v)$; pairing with $u$ gives $B_1(u, v) = u^T B_2 v + u^T B_2 u = 0$. Since $F_{i,0}(0) = F_{i,0}(u) = F_{i,0}(v) = 0$ and $B_i(u, v) = 0$, the point $P_4 := u + v$ satisfies $F_{i,0}(u+v) = 0$ ($i = 1, 2$), so $P_4 \in V_0 \subseteq L_1 \cup L_2 \cup L_3$. By $S_3$-symmetry of the pencil $\{F_{1,0}, F_{2,0}, F_{1,0} + F_{2,0}\}$, WLOG $P_4 \in L_1$, whence $B_1(u + v) = 0$ and $w := B_1 u = B_1 v = B_2(u + v) \neq 0$ (as $v \notin L_1$). Pick $z \in \mathbb{F}_2^r$ with $z \cdot w = 1$. Since $B_2(u, z) + B_2(v, z) = w \cdot z = 1$, exactly one of $B_2(u, z), B_2(v, z)$ is $1$ (WLOG $B_2(u, z) = 1, B_2(v, z) = 0$). Because $F_{1,0}, F_{2,0}$ vanish on $\operatorname{span}\{u, v\}$, for all $a, b \in \mathbb{F}_2$:
$$F_{1,0}(a u + b v + z) = F_{1,0}(z) + a + b, \qquad F_{2,0}(a u + b v + z) = F_{2,0}(z) + a.$$
Setting $a^* = F_{2,0}(z)$ and $b^* = F_{1,0}(z) + F_{2,0}(z)$ gives $P_5 := a^* u + b^* v + z \in V_0$. Finally, using $B_i(u, u) = B_i(v, v) = B_i(u, v) = 0$, the Jacobian of $(F_{1,0}, F_{2,0})$ at $P_5$ evaluated on $(u, v)$ is
$$\begin{pmatrix} \nabla F_{1,0}(P_5)\cdot u & \nabla F_{1,0}(P_5)\cdot v \\ \nabla F_{2,0}(P_5)\cdot u & \nabla F_{2,0}(P_5)\cdot v \end{pmatrix} = \begin{pmatrix} B_1(z, u) & B_1(z, v) \\ B_2(z, u) & B_2(z, v) \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix},$$
which has rank $2$, contradicting $V_0 \subseteq L_1 \cup L_2 \cup L_3$. ∎

*Corollary 2A (2-Way Split Elimination & Universal Identity ✅):* WLOG $V_0 \subseteq L_1 \cup L_2$. Then every cross-product $g^{(1)}_j g^{(2)}_k$ vanishes on $V_0$ and derives at degree $\le 5$ (Lemma 1, $k=2$; empirically $\le 3$ on all tested pairs 🟡!). Moreover, $(1 + E_{1,1})(1 + E_{2,1}) \equiv C_0 + \sum_j C_j x_j^{(1)} + \sum_{j<k} M_{jk} x_j^{(1)} x_k^{(1)} \pmod{(x_j^{(1)})^2 - x_j^{(1)}}$ has $C_0 = (1+h_1)(1+h_2)$, $C_j = (1+h_2) g^{(1)}_j + (1+h_1) g^{(2)}_j + g^{(1)}_j g^{(2)}_j$, and $M_{jk} = g^{(1)}_j g^{(2)}_k + g^{(1)}_k g^{(2)}_j$ all vanishing identically on $V_0$.

---

## 2. Part 2 — Deep $N = 4$ `all_m2` Dichotomy (✅) & Exact Finite Audits (🟡)

**Proposition 3C (Exact $N = 4$ Lift Dichotomy for $r = 4$ `all_m2` Over $\mathbb{F}_2$ ✅).**
Let $(H_0, G_0)$ be an $r = 4$ `all_m2` pair with $V_0 = \{P_0\}$, $\nabla G_0(P_0) = 0$, $\nabla H_0(P_0) = g_H \neq 0$, and $w := B_{G_0}^{-1} g_H$. Define the quadratic invariant $G_0^{\mathrm{quad}}(w) := s_{G_0} \cdot w + Q_{G_0}(w) \in \mathbb{F}_2$ (where $s_{G_0}$ is the $x_j^2$-coefficient vector of $G_0$).
1. If $G_0^{\mathrm{quad}}(w) = 1$, then **zero** deep $N = 4$ UNSAT lifts exist (every mod-$t^3$ system lifts to $t^4$).
2. If $G_0^{\mathrm{quad}}(w) = 0$, then deep $N = 4$ UNSAT lifts (SAT mod $t^3$, UNSAT mod $t^4$) **do exist**.

*Proof.* At layer $t^1$, $H_1$ restricts $x^{(1)}$ to the 3D hyperplane $H_1 = \{g_H \cdot x^{(1)} = c_1\}$. At layer $t^2$, $G_2(x^{(1)}) = c_2 + (\nabla G_1(P_0) + s_{G_0}) \cdot x^{(1)} + Q_{G_0}(x^{(1)})$ has kernel shift $w$ along $H_1$ ($g_H \cdot w = w^T B_{G_0} w = 0$), while layer $t^3$'s $x^{(2)}$-linear term in $G_3$ is $(B_{G_0} x^{(1)} + \nabla G_1(P_0)) \cdot x^{(2)}$. A mod-$t^3$ root $(P_0, x^{(1)}, x^{(2)})$ can fail to lift to $t^4$ only when $B_{G_0} x^{(1)} + \nabla G_1(P_0) \in \{0, g_H\}$, i.e., $x^{(1)} \in K := \{x^*, x^* + w\}$ ($x^* = B_{G_0}^{-1} \nabla G_1(P_0)$). If $x^* \notin H_1$, $K \cap H_1 = \emptyset$ and every root lifts. If $x^* \in H_1$, then for every $x \in H_1$:
$$G_2(x + w) - G_2(x) = (\nabla G_1(P_0) + s_{G_0}) \cdot w + Q_{G_0}(w) + g_H \cdot x = (x^* \cdot g_H + c_1) + G_0^{\mathrm{quad}}(w) = G_0^{\mathrm{quad}}(w).$$
When $G_0^{\mathrm{quad}}(w) = 1$, $G_2|_{H_1}$ is balanced ($4$ roots on $H_1$), at most $1$ of which lies in $K$, so $\ge 3$ roots always lift to $t^4$. When $G_0^{\mathrm{quad}}(w) = 0$, $G_2|_{H_1}$ is constant on $\{x, x+w\}$ cosets and attains a unique minimum-multiplicity value on $K = \{x^*, x^*+w\}$ ($2$ roots), both simultaneously killable by $(G_3(P_0), \nabla G_2(P_0))$ at $t^4$. ∎

### Exact Zero-Float Audit Table 🟡 (`quad_pairs_nondeg_n2_n4_audit.py`, `EXIT=0`)

| Family / Regime | Exact Verified Count | Exact $d_{\mathrm{PC}}$ Distribution | Auxiliary Exact Finding |
|---|---|---|---|
| **$\mathbb{F}_2[t]/(t^2)$ Split-$L_1/L_2$ ($r=3, m \ge 1$)** | `15/15` genuine 2-way split | **`15/15` at `d_PC = 3`** (`0` $\ge 4$) | `max_deg(g1_j * g2_k) = 3`; `0` 3-way (Thm. 2) |
| **$\mathbb{F}_2[t]/(t^2)$ Split-$L_1/L_2$ ($r=4, m \ge 1$)** | `15/15` genuine 2-way split | **`15/15` at `d_PC = 3`** (`0` $\ge 4$) | `max_deg(g1_j * g2_k) = 3`; `0` 3-way (Thm. 2) |
| **$\mathbb{F}_2[t]/(t^2)$ Split-$L_1/L_2$ ($r=5$, `all_m2`)** | `12/12` genuine 2-way split | **`12/12` at `d_PC = 3`** (`0` $\ge 4$) | `max_deg(g1_j * g2_k) = 3`; `0` 3-way (Thm. 2) |
| **$\mathbb{F}_2[t]/(t^2)$ Split-$L_1/L_2$ ($r=6, m \ge 2$)** | `4/4` genuine 2-way split | **`4/4` at `d_PC = 3`** (`0` $\ge 4$) | `max_deg(g1_j * g2_k) = 3`; `0` 3-way (Thm. 2) |
| **$\mathbb{F}_2[t]/(t^4)$ Deep $N=4$ `all_m2` ($r=4, n=16$)** | `6/6` SAT mod $t^3$, UNSAT mod $t^4$ | **`6/6` at `d_PC = 3`** (`0` $\ge 4$) | Run 23 witness has $G_0^{\mathrm{quad}}(w) = 1$ (Prop. 3C); $x_i^{(0)}=P_{0,i}$ derives at deg `3`! |
| **$\mathbb{F}_3[t]/(t^2)$ `all_qrank >= 2` ($r=3, n=6$)** | `15/15` deep UNSAT lifts | **`3` at `d_PC = 3`, `12` at `d_PC = 4`** | **`15/15` obey `d_PC <= 4 = p + 1`** (`0` exceed `4`) |

---

## 3. Honest Final Verdict & Sharp Remaining Open Question

- **Proved unconditionally ✅:** (i) Single-obstruction $N = 2$ pairs over $\mathbb{F}_2[t]/(t^2)$ satisfy $d_{\mathrm{PC}} \le 6$ for all $r \ge 1$ (**Thm. 1**, beating $8$); (ii) **No-3-Way-Split Theorem (Thm. 2)**: no transverse-free quadratic pair over $\mathbb{F}_2^r$ ever hits all three exclusive strata $S_1, S_2, S_3$ ($V_0 \subseteq L_i \cup L_j$ always!); (iii) **Exact $N = 4$ Lift Dichotomy (Prop. 3C)** for $r = 4$ `all_m2` via $G_0^{\mathrm{quad}}(w) \in \mathbb{F}_2$.
- **Why `0 / 237` (Run 23 `185` + Run 25 `46` Split-$L_1/L_2$ + `6` Deep $N = 4$ `all_m2`) broke `d_PC = 3` 🟡:**
  1. All $|V_0| = 1$ $r = 4$ `all_m2` lifts (even at $N = 4, n = 16$!) collapse because $\{H_0, G_0\}$ already derives all four linear equations $x_i^{(0)} = P_{0,i}$ at **exact degree `3`**, eliminating $x^{(0)}$ completely and leaving a rank-$1$ quadratic $u_1 v_1 + 1 = 0$ on $H_1$ at layer $t^2$ (refuted at degree `3` by Run 23 Thm. 1B).
  2. Even genuine 2-way Split-$L_1/L_2$ pairs across $r \in \{3, 4, 5, 6\}$ (`46/46`) derive every cross-product $g^{(1)}_j g^{(2)}_k = 0$ at degree `3` and refute at exact `d_PC = 3`.
- **Sharp open frontier ❓:** Proving (or refuting at large $r \ge 7$ or $N \ge 5$) whether **every** UNSAT quadratic pair $(F_1, F_2)$ over $\mathbb{F}_2[t]/(t^N)$ satisfies $d_{\mathrm{PC}} \le 3$ (or $d_{\mathrm{PC}} \le O(1)$ independent of **both** $r$ and $N$), and whether $d_{\mathrm{PC}} \le p + 1$ holds for non-degenerate pairs over $\mathbb{F}_p[t]/(t^N)$.
