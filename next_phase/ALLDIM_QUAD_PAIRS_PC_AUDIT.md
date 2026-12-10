# Swarm Run 23: All-Dimension Quadratic Pairs ($s = 2, D = 2$, All $r \ge 1$) Over $R_N = \mathbb{F}_p[t]/(t^N)$

*Zero-float script: [`scripts/alldim_quad_pairs_pc_audit.py`](scripts/alldim_quad_pairs_pc_audit.py) (`239` lines, `EXIT=0`, `python3 -u -W error`, pure `int`).*
*Status tags: ✅ proved here · 🟡 exact finite verification · ❌ disproved · ❓ open.*

---

## Executive Verdict Table

| Target Question | Verdict | Sharpest Result |
|---|---|---|
| **1. Dimension-free $N=1$ PC ceiling (all $r, s, D, p$)** | **PROVED ✅** | **Thm. 1A ✅:** $d_{\mathrm{PC}}(F_1,\dots,F_s) \le s D (p-1)$ (independent of $r$). |
| **2. Sharpness at $N=1, p=2, s=2, D=2$ (all $r \ge 1$)** | **BEATS $4 \to 3$ ✅** | **Thm. 1B ✅:** $d_{\mathrm{PC}}(F_1, F_2) \le 3 < 4$ for **all** $r \ge 1$ (sharp; Dickson zero-partition). `800/800` truly-quad UNSAT pairs at $r \in \{3,4\}$ hit exact `d_PC = 3` 🟡. |
| **3. Hereditarily pencil-degenerate pairs ($s=2, D=2$, all $r, p, N$)** | **PROVED ✅** | **Thm. 2 ✅:** $d_{\mathrm{PC}} \le \max(p+1,\, 4(p-1))$ (and **$\le 3$ at $p=2$**) via asymmetric $(N_1, N_2)$ Hensel reduction + Run 22 Thm. 1. |
| **4. Must transverse-free pencils ($V_0 \neq \emptyset$) be degenerate?** | **DISPROVED ❌** | **Thm. 3 ✅:** Non-degenerate truly-quadratic pencils exist for **all $r \ge 3$** (even full-rank `all_m2` over $\mathbb{F}_2$ for all $r \ge 4$, and `all_qrank>=2` over $\mathbb{F}_3$ for all $r \ge 3$). |
| **5. General $(r \ge 3, s=2, D=2)$ over $R_N$ ($N \ge 2$)** | **OPEN ❓ (`max=3` 🟡)** | Across `185` deep UNSAT lifts of truly-quad / `all_m2` pencils ($r \in \{3,4,5\}, N \in \{2,3\}$): **`185/185` have exact `d_PC = 3`** (`0` hit `4`) 🟡. Plus **Prop. 3B ✅**: `all_m2` at $r=4$ admits **zero** deep $N=3$ UNSAT lifts. |

---

## 1. Part 1 — Dimension-Free $N = 1$ Ceilings & Sharp Beat at $p = 2, s = 2, D = 2$ ✅

**Theorem 1A (Dimension-Free $N = 1$ PC Ceiling ✅).**
For every $r \ge 1$, prime $p \ge 2$, $s \ge 1$, $D \ge 1$, and UNSAT system $F_1, \dots, F_s \in \mathbb{F}_p[x_1, \dots, x_r]_{\le D}$ over $\mathbb{F}_p$,
$$d_{\mathrm{PC}}(F_1, \dots, F_s) \;\le\; s D (p - 1).$$

*Proof.* Since $(F_1, \dots, F_s)$ is UNSAT over $\mathbb{F}_p^r$, for every $x \in \mathbb{F}_p^r$ some $F_i(x) \neq 0$, whence $F_i(x)^{p-1} = 1$ and $P(x) := \prod_{i=1}^s (1 - F_i(x)^{p-1}) = 0$ identically on $\mathbb{F}_p^r$. Expand
$$1 - P(x) \;=\; \sum_{\emptyset \neq I \subseteq [s]} (-1)^{|I|+1} \prod_{i \in I} F_i(x)^{p-1}.$$
For each nonempty $I$, pick $i_0 \in I$ and set $Q_I := F_{i_0}^{p-2}\prod_{i \in I \setminus \{i_0\}} F_i^{p-1}$, which has degree $\le (|I|(p-1) - 1)D$. Writing $Q_I = \sum_\alpha c_\alpha x^\alpha$ and multiplying the axiom $F_{i_0}$ sequentially by one variable at a time produces each $x^\alpha F_{i_0}$ at peak degree $\le D + \deg(x^\alpha) \le |I|D(p-1) \le s D(p-1)$; summing gives $1 - P(x)$ at peak degree $\le s D(p-1)$. Finally, whenever $P(x)$ contains a monomial $x^\beta$ with $\beta_j \ge p$, subtracting $x^{\beta - p e_j}(x_j^p - x_j)$ (derived via sequential variable multiplications at degree $\deg(x^\beta) \le \deg(P) \le s D(p-1)$) strictly lowers degree. By uniqueness of reduced polynomials on $\mathbb{F}_p^r$, $P(x)$ reduces to $0$, deriving $1$ at peak PC degree $\le s D(p-1)$. ∎

**Theorem 1B (Sharp $\mathbb{F}_2$ Quadratic-Pair $N = 1$ Ceiling ✅).**
For **every** $r \ge 1$ and every UNSAT quadratic pair $(F_1, F_2) \in \mathbb{F}_2[x_1, \dots, x_r]_{\le 2}^2$ over $\mathbb{F}_2$,
$$d_{\mathrm{PC}}(F_1, F_2) \;\le\; 3 \;<\; 4 = s D (p - 1),$$
and $d_{\mathrm{PC}} = 3$ is sharp (attained e.g. by $F_1 = x_0 x_1 + x_2 x_3 + 1$, $F_2 = x_0 x_1 + x_2 x_3 + (x_0 + x_1)(x_2 + x_3)$).

*Proof.* Reducing $F_1, F_2$ mod $(x_j^2 - x_j)$ costs degree $\le 2$, leaving multilinear quadratics $\overline{F}_1, \overline{F}_2$ with disjoint zero sets $Z_1, Z_2 \subseteq \mathbb{F}_2^r$. Let $Z_3 := Z(\overline{F}_1 + \overline{F}_2) = \mathbb{F}_2^r \setminus (Z_1 \sqcup Z_2)$, so $|Z_1| + |Z_2| + |Z_3| = 2^r$. By Dickson's theorem over $\mathbb{F}_2$, any quadratic $G_i$ of symplectic rank $m_i \ge 0$ satisfies $|Z_i| = 2^{r-1} - \eta_i 2^{r - m_i - 1}$ with $\eta_i \in \{-1, 0, +1\}$. Substituting into $|Z_1| + |Z_2| + |Z_3| = 2^r$ yields
$$\eta_1 2^{-m_1} + \eta_2 2^{-m_2} + \eta_3 2^{-m_3} \;=\; 1.$$
Since $3 \cdot 2^{-2} = \tfrac{3}{4} < 1$, at least one $G \in \{F_1, F_2, F_1 + F_2\}$ has $\eta = 1$ and $m \in \{0, 1\}$.
- **$m = 0, \eta = 1$:** $|Z(G)| = 0 \implies \overline{G} \equiv 1$, refuting at degree $\le 2$.
- **$m = 1, \eta = 1$:** $|Z(G)| = 2^{r-2}$, so under $\mathrm{AGL}_r(\mathbb{F}_2)$ (which preserves $d_{\mathrm{PC}}$ over $\mathbb{F}_2$ via Frobenius), $\overline{G} = u_1 v_1 + 1$. PC derives $u_1 + 1 = u_1(u_1 v_1 + 1) - v_1(u_1^2 - u_1) - (u_1 v_1 + 1)$ and symmetrically $v_1 + 1 = 0$ at **peak degree $3$**. Eliminating $u_1 = v_1 = 1$ from a complementary generator $H$ (deg $\le 2$) produces a quadratic $h(w_1, \dots, w_{r-2})$ with $|Z(h)| = 0$, hence $\overline{h} \equiv 1$ by Dickson's theorem, deriving $1 = 0$ at deg $\le 2$. ∎

*Finite audit 🟡:* Exhaustive $\mathrm{AGL}_r(\mathbb{F}_2)$ scan confirms **`0`** `all_m2` UNSAT pairs at $r \in \{3, 4\}$, and `400/400` ($r=3$) + `400/400` ($r=4$) truly-quadratic UNSAT pairs all satisfy exact $d_{\mathrm{PC}} = 3$.

---

## 2. Part 2 — Pencil-Degenerate Reduction Theorem vs. Non-Degenerate Transverse-Free Pencils

For any UNSAT pair $(F_1 \bmod t^{N_1}, F_2 \bmod t^{N_2})$ ($1 \le N_1 \le N_2$), multivariate Hensel's Lemma forces every common root $P \in V_0 := \{F_{1,0} = F_{2,0} = 0\} \subseteq \mathbb{F}_p^r$ to have $\mathrm{rank}\, J_{(F_{1,0}, F_{2,0})}(P) \le 1$ (if $\mathrm{rank}\, J(P) = 2$, lift both equations to $t^{N_1}$, then lift $F_2$ alone to $t^{N_2}$ via $\nabla F_{2,0}(P) \neq 0$).

**Theorem 2 (Hereditarily Pencil-Degenerate Quadratic Pairs Over $R_N$ ✅).**
Let $(F_1 \bmod t^{N_1}, F_2 \bmod t^{N_2})$ ($1 \le N_1 \le N_2$) be an UNSAT quadratic pair over $\mathbb{F}_p[t]/(t^{N_2})$. Suppose that at every reduction step with $V_0 \neq \emptyset$, the pencil $\mathcal{P} = \operatorname{span}_{\mathbb{F}_p}\{F_{1,0}, F_{2,0}\}$ contains a nonzero **smooth-root-free** quadratic $G_0 = \lambda_1 F_{1,0} + \lambda_2 F_{2,0}$. Then
$$d_{\mathrm{PC}}(F_1, F_2) \;\le\; \max\big(p + 1,\; 4(p - 1)\big) \qquad (\text{and } d_{\mathrm{PC}}(F_1, F_2) \le 3 \text{ at } p = 2).$$

*Proof.* Induct on $N_1 + N_2$. If $N_1 = 0$, Run 22 Thm. 1 gives $d_{\mathrm{PC}}(F_2) \le p + 1$. If $V_0 = \emptyset$, Thm. 1A gives $d_{\mathrm{PC}} \le 4(p-1)$ (and Thm. 1B gives $\le 3$ at $p=2$). Otherwise, by Run 22 Thm. 1, $G_0$ is $\mathrm{AGL}_r(\mathbb{F}_p)$-equivalent to either an UNSAT mod-$t$ quadratic (refuted at deg $\le p$), $0$, $u_1^2$ ($k=1$), or an anisotropic binary conic in $(u_1, u_2)$ ($k=2$). Replace $F_1$ by $G := \lambda_1 F_1 + \lambda_2 F_2 \bmod t^{N_1}$ if $\lambda_1 \neq 0$ (else keep $G := F_2 \bmod t^{N_2}$). PC derives $u_{1,0} = \dots = u_{k,0} = 0$ at degree $\le p + 1$ (Run 22 Thm. 1) and eliminates $u_{1,0}, \dots, u_{k,0}$ from all remaining axioms at degree $\le 2$. Setting $u_i = t u'_i$ ($1 \le i \le k$) preserves quadratic degree in both equations and divides $G = t \hat G$ cleanly (since $\partial_{u_j} G_0 = 0$ for $j > k$, the top slices $u_{j, N_G - 1}$ drop out of $\hat G$), strictly lowering $N_1 + N_2$ by $1$. Induct. ∎

*Remark (Linear-in-pencil ✅):* If $\mathcal{P}$ contains a linear form $G_0 = u_1$, PC derives $u_{1,0} = 0$ at deg $1$ and eliminates it (deg $\le 2$); if $H_0|_{u_1=0}$ is then smooth-root-free (as in $F_{1,0}=x_1, F_{2,0}=x_2^2 + x_1 x_3$), PC immediately derives $x_{2,0} = 0$ at deg $\le p+1$ and drops depth.

**Theorem 3 (Existence of Non-Degenerate Truly-Quadratic & Full-Rank Transverse-Free Pencils ✅).**
Pencil degeneracy **fails ❌** for general transverse-root-free pairs ($V_0 \neq \emptyset$) in **every** dimension $r \ge 3$:
1. **Linear-in-pencil (all $r \ge 3$, all $p \ge 2$):** $F_{1,0} = x_1$, $F_{2,0} = x_2^2 + x_1 x_3$. Every projective member $\lambda F_{1,0} + F_{2,0} = x_2^2 + x_1(x_3 + \lambda)$ has smooth root $(0,0,1-\lambda,0,\dots)$ ($\partial_{x_1} = 1$), yet on $V_0 = \{x_1 = x_2 = 0\}$, $\nabla F_{2,0} = x_3 \nabla F_{1,0}$ ($\mathrm{rank}\, J = 1$).
2. **Truly-quadratic over $\mathbb{F}_2$ (all $r \ge 3$):** $F_{1,0} = x_0 x_1$, $F_{2,0} = 1 + x_1^2 + x_2^2 + x_0 x_1 + x_0 x_2$. All 3 nonzero pencil members have symplectic rank $m = 1$ and smooth roots, yet $\mathrm{rank}\, J \le 1$ on $V_0$ (embedding into $\mathbb{F}_2^r$ preserves all ranks, smooth roots, and $\mathrm{rank}\, J \le 1$).
3. **Full-rank-4 (`all_m2`) over $\mathbb{F}_2$ (all $r \ge 4$):** $F_{1,0} = 1 + x_0 x_1 + x_2 x_3$, $F_{2,0} = x_1 + x_2 + x_3 + x_0^2 + x_3^2 + x_0 x_1 + x_0 x_3 + x_1 x_2$. All 3 nonzero pencil members have symplectic rank $m = 2$ and smooth roots; at $r = 4$, $|V_0| = 1$ with $\mathrm{rank}\, J \le 1$.
4. **$\mathbb{F}_3$ (all $r \ge 3$):** Random sampling (`8,000` pairs at $r = 3$) finds `91` non-degenerate transverse-free pairs, **`80`** with all 4 projective pencil members smooth and quadratic rank $\ge 2$ 🟡 (embedding into all $r \ge 3$ ✅).

**Proposition 3B (No Deep $N = 3$ UNSAT Lifts for $r = 4$ `all_m2` Over $\mathbb{F}_2$ ✅).**
Every mod-$t^2$ root $(P, x^{(1)})$ of an `all_m2` pair over $\mathbb{F}_2[t]/(t^3)$ ($r = 4$) lifts to a mod-$t^3$ root. *Proof.* If $\mathrm{rank}\, J(P) = 1$, pick $G_0 \in \{F_{1,0}, F_{2,0}, F_{1,0}+F_{2,0}\}$ with $\nabla G_0(P) = 0$; at layer $t^2$, $G_2$ restricts the nondegenerate $4\times 4$ polar form $B_{G_0}$ to the 3D hyperplane $H_1 = \{\nabla F(P)\cdot x^{(1)} = c_1\}$, which always has symplectic rank $m' = 1$ and therefore always has a root on $H_1$ (while $x^{(2)}$ solves the other linear equation). If $\mathrm{rank}\, J(P) = 0$, layer $t^2$ gives an `all_m2` quadratic pair in $x^{(1)} \in \mathbb{F}_2^4$, which is always SAT by Thm. 1B. ∎

---

## 3. Exact Exhaustive Classification & Lift Audit 🟡 + Honest Verdict

| Domain / Family | Exact Exhaustive / Sample Count | Exact $d_{\mathrm{PC}}$ Audit (`max d_PC`) |
|---|---|---|
| **$\mathbb{F}_2$, $r = 3$** (`20` smooth $\mathrm{AGL}_3$ reps) | `1,292` nondeg TF (`832` truly-quad, `0` `all_m2`); `|V0|_q={1:580,2:184,3:56,4:12}` | `N=1`: `400/400` at `3`; `N=2`: `40/40` deep at `3`; `N=3`: `40/40` deep at `3` |
| **$\mathbb{F}_2$, $r = 4$** (`28` smooth $\mathrm{AGL}_4$ reps) | `12,864` nondeg TF (`9,882` truly-quad, **`456`** `all_m2`); `|V0|_q={1:5358..8:28}` | `N=1`: `400/400` at `3`; `N=2`: `40/40` truly-quad + `40/40` `all_m2` deep at `3` |
| **$\mathbb{F}_2$, $r = 5$** (emb. `all_m2` witness) | `25` deep $N=2$ lifts ($n = 10$ boolean vars) | **`25/25` deep at `d_PC = 3`** (`0` exceed `3`) |
| **$\mathbb{F}_3$, $r = 3$** (`8,000` random pairs) | `91` nondeg TF (**`80`** with all 4 pencil members `qrank >= 2` & smooth) | Witness found (`|V0|=1`); $\mathbb{F}_3$ $N \ge 2$ PC degree open ❓ |

### Honest Verdict on $(r, s = 2, D = 2)$ Over $R_N$
- **Closed unconditionally ✅:** (i) $N = 1$ for all $r, s, D, p$ ($d_{\mathrm{PC}} \le s D(p-1)$, sharpened to **$d_{\mathrm{PC}} \le 3$** for all $r \ge 1$ at $p=2, s=2, D=2$); (ii) hereditarily pencil-degenerate quadratic pairs over $R_N$ for all $r, p, N$ ($d_{\mathrm{PC}} \le \max(p+1, 4(p-1))$, and $\le 3$ at $p=2$).
- **Genuine structural obstruction identified ❌:** Naive single-member pencil degeneracy **fails** at $r \ge 3$ (even full-rank `all_m2` pencils exist for all $r \ge 4$ over $\mathbb{F}_2$, and `all_qrank>=2` for all $r \ge 3$ over $\mathbb{F}_3$).
- **Open frontier ❓:** Remarkably, **`0 / 185`** deep UNSAT lifts of truly-quadratic and `all_m2` pencils across $r \in \{3, 4, 5\}$ break $d_{\mathrm{PC}} = 3$ 🟡. Closing general $(r \ge 3, s=2, D=2)$ requires either a **multi-member pencil elimination lemma** at degree $O(p)$ (explaining why $N=2, 3$ lifts of `all_m2` and `truly_quad` still collapse at $d_{\mathrm{PC}} = 3$) or testing deep **$N \ge 4$** lifts of `all_m2` (the first depth allowed by Prop. 3B!).
