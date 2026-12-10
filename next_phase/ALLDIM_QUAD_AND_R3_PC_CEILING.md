# Swarm Run 22: All-Dimension Quadratic Hypersurface PC Ceiling ($s = 1$, All $r \ge 1, p \ge 2, N \ge 1$) & $r = 3$ Surface Frontier Over $R_N = \mathbb{F}_p[t]/(t^N)$

*Zero-float verification script: [`scripts/alldim_quad_and_r3_pc_ceiling.py`](scripts/alldim_quad_and_r3_pc_ceiling.py) (`236` lines, `EXIT=0`, `python3 -u -W error`, pure `int`, zero floats).*
*Status tags: ✅ proved here · 🟡 exact finite verification · ❌ disproved · ❓ open.*

---

## Executive Verdict Table

| Target Problem Over $R_N = \mathbb{F}_p[t]/(t^N)$ | Verdict | Sharpest Proved Theorem / Exact Finite Audit |
|---|---|---|
| **1. Single Quadratic Hypersurfaces ($D=2, s=1$, ALL $r \ge 1$, ALL $p \ge 2$, ALL $N \ge 1$)** | **100% PROVED UNCONDITIONALLY ✅** | **Thm. 1 ✅:** Every UNSAT quadratic $F(x_1,\dots,x_r) \equiv 0 \pmod{t^N}$ obeys **$d_{\mathrm{PC}}(F) \le p + 1 \le 2p - 1$** (sharp: $d_{\mathrm{PC}} = 3$ at $p=2$, $4$ at $p=3$) $\implies \mathrm{DTIME}((rN)^{O(p)}) \subseteq \mathrm{P}$ for fixed $p$ even with **both $r, N$ unbounded**. Verified on `74` $\mathrm{AGL}_r$-mixed UNSAT quadratics ($r \in \{3,4,5\}, p \in \{2,3\}$) 🟡. |
| **2. Single Cubic Surfaces ($r=3, s=1, D=3$, $p \in \{2, 3\}$)** | **$2p-1$ CEILING BREAKS AT $p=2$ ❌; GENERAL CEILING OPEN ❓** | **Prop. 2 ✅:** Anisotropic norm $N_3(x,y,z) + t \equiv 0 \pmod{t^2}$ over $\mathbb{F}_2$ has **exact $d_{\mathrm{PC}} = 4 > 3 = 2p - 1$** ($d_{\mathrm{PC}} = 5 = 2p-1$ over $\mathbb{F}_3$). Exhaustive $2^{20}$ $\mathbb{F}_2$ cubic scan (`10,629` all-singular; `84` non-planar multi-root subsets: `56` $|V_0|=4$ + `28` triangular prisms $|V_0|=6$); `72` $N=3$ UNSAT lifts hit `max d_PC = 4` (`3` deep) 🟡. |
| **3. Pairs of Quadratic Surfaces ($r=3, s=2, D=2$, $p = 2$)** | **NO BREAKTHROUGH PAST $d_{\mathrm{PC}} = 3$ THROUGH $N = 4$ 🟡; GENERAL CEILING OPEN ❓** | Across `570` UNSAT pairs (`6` adversarial/random families, $N \in \{2,3,4\}$, $n \in \{6,9,12\}$, including `249` deep lifts with `31` at $N \ge 3$): **`max d_PC = 3` (`0/570` exceed `3`)** 🟡. Contrast with $s = 3$ zero-dim complete intersections ($\mathcal{S}_{\mathrm{cyc},3}$). |

---

## 1. Part 1 — Dimension-Free Quadratic Hypersurface PC Ceiling ($s = 1$, All $r, p, N$) ✅

**Theorem 1 (Sharp All-Dimension Quadratic PC Ceiling ✅).**
Let $r \ge 1$, $p \ge 2$ be any prime, $N \ge 1$, and $F(x_1, \dots, x_r) \in R_N[x_1, \dots, x_r]_{\le 2}$ be any quadratic such that $F \equiv 0 \pmod{t^N}$ is UNSAT over $R_N = \mathbb{F}_p[t]/(t^N)$. Then its Polynomial Calculus refutation degree over $S = \mathbb{F}_p[\bar v]/(v_\ell^p - v_\ell)$ satisfies the **dimension-free, sharp** bound
$$d_{\mathrm{PC}}(F) \;\le\; p + 1 \;\le\; 2p - 1 \qquad (\text{hence } d_{\mathrm{PC}}(F) \le 3 \text{ at } p = 2).$$
Consequently, deciding solvability of a single quadratic equation over $\mathbb{F}_p[t]/(t^N)$ lies in $\mathrm{DTIME}\big((rN)^{O(p)}\big) \subseteq \mathrm{P}$ for fixed $p$, even when **both** $r$ and $N$ are part of the input.

*Proof.* Induct on $N \ge 1$. Every bit-level axiom $F_m$ ($0 \le m < N$) has raw degree $\le 2 \le p + 1$. Because $\mathrm{AGL}_r(\mathbb{F}_p)$ acts componentwise on $t$-slices and preserves $(v_\ell^p - v_\ell)$ via Frobenius $(a + b)^p = a^p + b^p$, affine changes of coordinates over $\mathbb{F}_p$ preserve $d_{\mathrm{PC}}$ **exactly** (Run 14 Lemma 1). By multivariate Hensel's Lemma, if $F_0 := F \bmod t$ had a smooth root $P \in \mathbb{F}_p^r$ ($\partial_{x_i} F_0(P) \neq 0$), fixing $x_j = P_j$ ($j \neq i$) lifts $P$ to a root mod $t^N$; thus every $\mathbb{F}_p$-root of $F_0$ is singular ($\nabla F_0(P) = 0$).

**Case 1: Odd prime $p \ge 3$.** Diagonalizing the quadratic part via $\mathrm{GL}_r(\mathbb{F}_p)$ and completing the square in nondegenerate coordinates via $\mathrm{AGL}_r(\mathbb{F}_p)$ puts $F_0$ in the form
$$F_0(u_1, \dots, u_r) = \sum_{i=1}^k a_i u_i^2 + \ell(u_{k+1}, \dots, u_r) + c \qquad (a_i \in \mathbb{F}_p^\times,\; 0 \le k \le r).$$
- **$\ell \equiv 0$:** If some $u_j$ ($j > k$) had coefficient $\lambda_j \neq 0$ in $\ell$, setting all other vars to $0$ and $u_j = -c/\lambda_j$ gives a smooth root ($\partial_{u_j} F_0 = \lambda_j \neq 0$).
- **$k \le 2$:** If $k \ge 3$ and $c = 0$, Chevalley–Warning on $\sum_{i=1}^3 a_i u_i^2 = 0$ yields a nonzero root $(u_1,u_2,u_3,0,\dots,0)$ with some $\partial_{u_i} F_0 = 2a_i u_i \neq 0$ (smooth). If $k \ge 2$ and $c \neq 0$, $\{a_1 u_1^2\}$ and $\{-c - a_2 u_2^2\}$ each have size $(p+1)/2$ in $\mathbb{F}_p$, so pigeonhole yields a solution to $a_1 u_1^2 + a_2 u_2^2 = -c$ with $(u_1, u_2) \neq (0,0)$, hence smooth.
- **$k = 0$:** Either $c \neq 0$ (refuted at deg $0$: $c^{-1} F_0 = 1$) or $c = 0$ ($F = t\hat F$ with identical axioms, induct on $N-1$).
- **$k = 1$:** $F_0 = a_1 u_{1,0}^2 + c$. If $-c/a_1 = \alpha^2 \neq 0$, $(\alpha, 0,\dots,0)$ is smooth. If $-c/a_1$ is a non-square, $\gamma := -c/a_1$ has $\gamma^{(p-1)/2} = -1$, so $u_{1,0}^{p-1} + 1 \in (F_0)$ at deg $p-1$; multiplying by $u_{1,0}$ and subtracting $u_{1,0}^p - u_{1,0}$ gives $2 u_{1,0} = 0 \implies u_{1,0} = 0$ at deg $p$, whence $c = 0$ (refuted at $d_{\mathrm{PC}} \le p$). If $c = 0$, $u_{1,0}^{p-2} F_0 - a_1(u_{1,0}^p - u_{1,0})$ derives $u_{1,0} = 0$ at deg $p$. Eliminating $u_{1,0}$ from $F_1, \dots, F_{N-1}$ uses multiples of deg $\le 2 \le p + 1$; setting $u_1 = t u'_1$ divides $F$ by $t$ cleanly (each $u_{j, N-1}$ for $j \ge 2$ has coefficient $\partial_{u_j} F_0 = 0$ in $F_{N-1}$, dropping out), giving an UNSAT quadratic $\hat F(u'_1, u_2, \dots, u_r) \equiv 0 \pmod{t^{N-1}}$. Induct on $N - 1$.
- **$k = 2$:** By the pigeonhole step above, $c = 0$, and $\gamma := -a_2/a_1$ is a non-square ($\gamma^{(p-1)/2} = -1$), else $(\sqrt{\gamma}, 1, 0, \dots, 0)$ is smooth. Write $u := u_{1,0}, v := u_{2,0}$ and $u^2 - \gamma v^2 = 0$:
  1. $P_1 := u^{p-1} + v^{p-1} = (u^2 - \gamma v^2)\sum_{j=0}^{(p-3)/2} u^{p-3-2j}\gamma^j v^{2j}$ (peak deg $p - 1$).
  2. $u P_1 - (u^p - u) = u + u v^{p-1} = 0$ (deg $p$).
  3. $v(u + u v^{p-1}) - u(v^p - v) = 2 u v = 0 \implies u v = 0$ (peak deg **$p + 1$**).
  4. $(u + u v^{p-1}) - v^{p-2}(u v) = u = 0$ (deg $p$); then $v^2 = \gamma^{-1}(u^2 - (u^2 - \gamma v^2)) = 0 \implies v = 0$ (deg $p$).
  Eliminating $u_{1,0}, u_{2,0}$ from $F_1,\dots,F_{N-1}$ (deg $\le 2$) and setting $u_1 = t u'_1, u_2 = t u'_2$ makes $t \mid F$ with $u_{j, N-1}$ ($j \ge 3$) dropping out ($\partial_{u_j} F_0 = 0$). Induct on $N - 1$.

**Case 2: Characteristic $p = 2$.** Symplectic reduction of the alternating polar form $B_{F_0}$ over $\mathbb{F}_2$ ($\mathrm{GL}_r(\mathbb{F}_2)$) followed by shifting $u_i \mapsto u_i + \mu_i, v_i \mapsto v_i + \lambda_i$ ($\mathrm{AGL}_r(\mathbb{F}_2)$, which kills linear terms in $u_i, v_i$ since $(u+\mu)^2 = u^2 + \mu^2$) yields
$$F_0 = \sum_{i=1}^m (u_i v_i + \alpha_i u_i^2 + \beta_i v_i^2) + \sum_{j=1}^q (\gamma_j w_j^2 + \delta_j w_j) + c' \qquad (2m + q = r),$$
with $\partial_{u_i} F_0 = v_i$, $\partial_{v_i} F_0 = u_i$, and $\partial_{w_j} F_0 = \delta_j$.
- **$m \ge 1 \implies \delta_j = 0\ \forall j$:** Fixing all other vars to $0$, $g(u_1, v_1) = u_1 v_1 + \alpha_1 u_1^2 + \beta_1 v_1^2 + c'$ satisfies $\sum_{\mathbb{F}_2^2} g = 1$, so $g$ always has a root; any $\delta_j = 1$ makes that root smooth.
- **$m \ge 2$ impossible:** Set $u_i=v_i=0$ ($i \ge 3$) and $w_j=0$; any root with $(u_1,v_1,u_2,v_2) \neq 0$ is smooth. On $\mathbb{F}_2^2 \setminus \{0\}$, $q_i(u,v) = uv + \alpha_i u^2 + \beta_i v^2$ always hits $1$, and hits $0$ iff $(\alpha_i,\beta_i) \neq (1,1)$. If $c'=1$, pick $q_1=1$ with $(u_2,v_2)=(0,0)$. If $c'=0$ and some $q_i$ hits $0$, set the other pair to $0$; if both have $(\alpha_i,\beta_i)=(1,1)$, take $(1,0,1,0)$ ($1+1=0$, smooth).
- **$m = 1$:** As above, $c' = 0$ and $(\alpha_1, \beta_1) = (1,1)$ (else smooth root at $w = 0$). Moreover **$\gamma_j = 0\ \forall j$**, else setting $w_j = 1$ (other $w_k = 0$) and $(u_1, v_1) = (1, 0)$ gives $F_0 = 1 + 1 = 0$ with $\partial_{v_1} F_0 = 1$ (smooth!). Thus $F_0 = u_{1,0}^2 + u_{1,0} v_{1,0} + v_{1,0}^2$. PC derives $u_{1,0} + u_{1,0} v_{1,0} + v_{1,0} = 0$ (deg $2$), multiplies by $u_{1,0}$ and reduces via $u_{1,0}^2 - u_{1,0}$ and $v_{1,0}(u_{1,0}^2 - u_{1,0})$ to get $u_{1,0} = 0$ (and symmetrically $v_{1,0} = 0$) at peak deg **$3 = p + 1$**. Eliminating $u_{1,0}, v_{1,0}$ (deg $\le 2$) and setting $u_1 = t u'_1, v_1 = t v'_1$ divides $F$ by $t$ with $w_{j, N-1}$ dropping out ($\partial_{w_j} F_0 = 0$). Induct on $N - 1$.
- **$m = 0$:** $F_0 = \sum_{j=1}^r (\gamma_j w_j^2 + \delta_j w_j) + c'$.
  - If some $\gamma_j + \delta_j = 1$, $F_0$ takes both values $0, 1$ on $\mathbb{F}_2^r$, so smooth-freeness forces $\delta_k = 0\ \forall k$. Thus $F_0 = (\sum \gamma_j w_j + c')^2$; map $\sum \gamma_j w_j + c' \mapsto w_1$ via $\mathrm{AGL}_r(\mathbb{F}_2)$, derive $w_{1,0} = F_0 - (w_{1,0}^2 - w_{1,0}) = 0$ at deg $2$, substitute $w_1 = t w'_1$, divide by $t$, and induct on $N - 1$.
  - If $\gamma_j = \delta_j\ \forall j$, then $F_0 = \sum \delta_j (w_j^2 + w_j) + c'$. If $c' = 1$, subtracting $\sum \delta_j (w_j^2 - w_j)$ refutes at deg $\le 2$. If $c' = 0$, $(0,\dots,0)$ is a root with $\partial_{w_j} F_0 = \delta_j$, forcing $\delta_j = \gamma_j = 0\ \forall j$, so $F_0 \equiv 0$, $F = t\hat F$, and induct on $N - 1$. ∎

*Sharpness & Finite Audit 🟡:* $u^2 + uv + v^2 + t \equiv 0 \pmod{t^2}$ ($p=2$) has exact $d_{\mathrm{PC}} = 3 = p+1$, and $u^2 + v^2 + t \equiv 0 \pmod{t^2}$ ($p=3$) has exact $d_{\mathrm{PC}} = 4 = p+1$. Across `74` random $\mathrm{AGL}_r(\mathbb{F}_p)$-mixed UNSAT quadratics ($p=2$: $r \in \{3,4,5\}, N \in \{2,3\}$; $p=3$: $r \in \{3,4\}, N=2$): `max d_PC = 3` ($p=2$) and `4` ($p=3$), zero violations.

---

## 2. Part 2 — Cubic Surfaces ($r = 3, s = 1, D = 3$) Over $\mathbb{F}_2[t]/(t^N)$ & $\mathbb{F}_3[t]/(t^N)$

**Proposition 2 (Run 20's $2p - 1$ Cubic Ceiling Breaks at $r = 3, p = 2$ ✅).**
Let $N_3(x,y,z) := \mathrm{Norm}_{\mathbb{F}_8/\mathbb{F}_2}(x + y\alpha + z\alpha^2) = x^3 + y^3 + z^3 + x y^2 + x z^2 + y z^2 + x y z$ ($\alpha^3 + \alpha + 1 = 0$), whose unique $\mathbb{F}_2$-root is $(0,0,0)$. Then $N_3(x,y,z) + t \equiv 0 \pmod{t^2}$ over $\mathbb{F}_2[t]/(t^2)$ (and $N_3 + t^2$ mod $t^3$) has **exact $d_{\mathrm{PC}} = 4 > 3 = 2p - 1$** (verified 🟡; algebraically, $N_3 \equiv 1 + (1+x_0)(1+y_0)(1+z_0) \pmod{v^2-v}$ has degree $3$ and isolating $x_0 = x_0 N_3$ requires degree $r + 1 = 4$). Over $\mathbb{F}_3[t]/(t^2)$, the anisotropic cubic norm $N_3^{(3)}(x,y,z) = x^3 + y^3 + z^3 + 2x^2 z + x z^2 + 2x y^2 + 2y z^2$ ($\alpha^3 - \alpha - 1 = 0$) plus $t$ achieves **exact $d_{\mathrm{PC}} = 5 = 2p - 1$** 🟡.

**Exact Exhaustive Classification of All $2^{20} = 1,048,576$ Cubic Surfaces $F_0(x,y,z)$ Over $\mathbb{F}_2$ 🟡:**
Solving the exact linear all-singularity system over all $2^8 = 256$ root subsets $V_0 \subseteq \mathbb{F}_2^3$ yields **exact `10,629` all-singular cubic surfaces** with root-count spectrum:
$$\{|V_0|:\text{count}\} \;=\; \{0: 4096,\; 1: 4096,\; 2: 1792,\; 3: 448,\; 4: 168,\; 5: 0,\; 6: 28,\; 7: 0,\; 8: 1\}.$$
- **No 3-plane all-singular non-prism triangle:** Each plane in $\mathbb{F}_2^3$ has $4$ points while $2$ other planes cover $\le 3 < 4$ points unless the 3 planes share a common direction; indeed the `28` cubics at $|V_0| = 6$ are **exact** the $7 \times 4 = 28$ $\mathrm{AGL}_3(\mathbb{F}_2)$-conjugates of the triangular prism $xy(x+y+1)$ (complement of the $\binom{8}{2} = 28$ lines).
- **Non-planar multi-root subsets ($2 \le |V_0| \le 7$):** Exactly **`84`** subsets (`56` non-planar 4-point subsets = all $\binom{8}{4} - 14$ non-coplanar quadruples, each admitting a **unique** all-singular cubic, plus the `28` prisms at $|V_0|=6$; the `14` planes each admit `8` all-singular cubics, $14 \cdot 8 + 56 = 168$).
- **Lifts audit ($N = 3$, `72` UNSAT lifts across $|V_0| \in \{1,2,3,4,6\}$):** `max d_PC = 4` (attained at $|V_0|=1$ and $|V_0|=3$), with `3` deep $N=3$ UNSAT lifts found (`1` at $|V_0|=2$, `2` at $|V_0|=4$, all at $d_{\mathrm{PC}} \le 3$). Whether $d_{\mathrm{PC}} \le O(p)$ holds for all $r = 3, s = 1, D = 3$ cubic surfaces remains **open ❓**.

---

## 3. Part 3 — Pairs of Quadratic Surfaces ($r = 3, s = 2, D = 2$) Over $\mathbb{F}_2[t]/(t^N)$ 🟡

With $(r=2, D=2, \text{all } s)$ (Run 21 Thm. 1 ✅) and $(s=1, D=2, \text{all } r)$ (Thm. 1 ✅) both closed, the **first open quadratic cell** is $(r = 3, s = 2, D = 2)$. Across `6` families (`aniso_conic_pair`, `double_plane_zd`, `singular_pencil`, `zd_chain_3var`, `cyc3_2eq_proj`, `random_pair`) at $N \in \{2, 3, 4\}$ ($n \in \{6, 9, 12\}$ boolean variables):

| $N$ ($n$) | Total UNSAT Pairs | Deep UNSAT (SAT mod $t^{N-1}$) | Exact $d_{\mathrm{PC}}$ Distribution (`0 / 1 / 2 / 3`) | Pairs with $d_{\mathrm{PC}} \ge 4$ |
|---|---:|---:|---|---:|
| $N = 2$ ($6$) | `240` | `218` | `{0: 32, 2: 164, 3: 44}` | **`0 / 240`** |
| $N = 3$ ($9$) | `210` | `12` | `{0: 14, 1: 1, 2: 149, 3: 46}` | **`0 / 210`** |
| $N = 4$ ($12$) | `120` | `19` | `{0: 12, 2: 84, 3: 24}` | **`0 / 120`** |
| **Total** | **`570`** | **`249` (`31` at $N \ge 3$)** | **`max d_PC = 3` across all `6` families** | **`0 / 570`** |

**Structural contrast with Run 10's $\mathcal{S}_{\mathrm{cyc}, 3}$ ($r=3, s=3, D=2$):** At $s = 3$ ($r - s = 0$), cyclic zero-divisor chains lock all $3$ variables into isolated mod-$t$ points; at $s = 2$ ($r - s = 1$), generic pairs define $1$-dimensional curves, forcing UNSAT pairs to kill rank-$2$ Jacobians at every $\mathbb{F}_2$-common root. Empirically **`max d_PC = 3` never budges through $N = 4$** (`0/570` exceed `3`), suggesting a potential constant PC ceiling for $(r=3, s=2, D=2)$ — **still open ❓** (and next priority target via pencil classification + zero-divisor elimination).
