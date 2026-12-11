# Quadratic Collapse and Critical-Point Parity Jumps After Characteristic-Two Singular Contacts

> **Subsequent review.** The parity theorem and the three worked families check out. The review proves finite omission certificates for every three-variable F3 branch under one-variable extremality and gives exact images for the displayed quartic repetition, including its origin branch. It also clarifies the scope of the F1 classification. [Proofs and independent checks](CHAR2_SINGULAR_CONTACT_REVIEW.md)

## Summary

This note answers what constrains the evolution of an all-singular residue fiber in characteristic two for a single integral equation with separated top Frobenius powers, an arbitrary multiaffine correction, and lower additive powers on occupied axes:
$$
P(X) = \sum_{i=1}^n A_i X_i^{q_i} + \sum_{i=1}^n \sum_{1 \le r < e_i} B_{i,r} X_i^{2^r} + M(X) \in \mathcal{O}_K[X_1,\dots,X_n].
$$
Even though an all-singular zero fiber $Z \subseteq \mathbb{F}_2^n$ can realize any independent vertex set of a Boolean cube ([MULTIAFFINE_FROBENIUS_CONTACT.md](MULTIAFFINE_FROBENIUS_CONTACT.md)), the **very next valuation step** is severely constrained:

1. **Universal one-step quadratic collapse & combinatorial Dickson–Arf trichotomy (Theorem 1).** At every singular branch $u \in Z$, $P(u + tV) - P(u) \in t^2 \mathcal{O}_K[V]$, and the normalized depth-2 reduction $\bar P_u(V) := \overline{t^{-2}(P(u+tV)-P(u))}$ collapses to **total degree at most two**, regardless of $n$, $\deg(M)$, or $q_i$. Its alternating polar matrix $(q_{ij}(u))$ is read directly from the geometry of $Z$: on the constrained coordinates $S = \{i : a_i = 1\}$, $q_{ij}(u) = \mathbf{1}_{u + e_i + e_j \notin Z}$, and all cross-terms involving free coordinates $F = \{1,\dots,n\}\setminus S$ vanish identically. Every branch falls into one of four exact Dickson–Arf fates: immediate smooth lifting (**F1** / **F1'**), binary anisotropic norm (**F3**), or purely singular radical (**F2**, impossible unless all $\binom{|S|}{2}$ distance-$2$ neighbors of $u_S$ lie in $Z_S$).
2. **Exact critical-point parity jump across arbitrary nonstandard gaps (Theorem 2).** On every Fate (**F3**) branch $\bar P_u(W) = c_0 + W_1^2 + W_1 W_2 + W_2^2$, the $2\times 2$ gradient system $\partial_{W_1} P_u = \partial_{W_2} P_u = 0$ has unit Jacobian determinant $\det\binom{0\ 1}{1\ 0}=1 \pmod{\mathfrak{m}_K}$ and specifies a unique exact critical point $(W_1^*(W_{\mathrm{free}}), W_2^*(W_{\mathrm{free}})) \in \mathfrak{m}_K^2$ by Hensel—jumping straight to the endpoint of any arbitrarily long or **nonstandard** singular run without iterating through the gap. This strictly reduces dimension $n \to n - 2$ to the exact parity condition $r_u - \Phi_u(W_{\mathrm{free}}) \in \{0\} \cup \{v \in 2\Gamma_{>0}\}$, closes all $2$-variable anisotropic contacts with a single finite existential certificate across all coefficient valuations (Corollary 2A), and collapses $n\ge 3$ branches to full surjectivity at depth $3$ whenever the cubic critical residue $h_u(W_{\mathrm{free}})$ has smooth $0$- and $1$-preimages (Corollary 2B).
3. **Multi-branch all-valuation tests (Theorem 3).** We resolve three multi-branch families with competing singular branches and differing next normalized equations across all (including nonstandard) coefficient valuations, and isolate the first two concrete open boundaries: non-additive critical-value parity equations when $h_u \equiv 0$ (starting with $P_{3,B}$), and Fate (**F2**) when all $\binom{|S|}{2}$ distance-$2$ neighbors belong to $Z_S$ (including homogeneous degree-$4$ repetition $Q_{\deg 4}$).

No resolution of singularities is used anywhere in this note.

---

## Setup and Hypotheses

Let $K$ be a henselian valued field of characteristic $2$ with residue field $\mathbb{F}_2$, value group $\Gamma_K$ a $\mathbb{Z}$-group, and uniformizer $t$ normalized by $v(t) = 1$ (the least positive element of $\Gamma_K$). For lower-field completeness in Theorem 3.2 we assume $K$ is extremal on $\mathcal{O}_K$ (1-variable integral boxes). For soundness of existential omission certificates, an upper field $E \supseteq K$ only needs characteristic $2$, residue field $\mathbb{F}_2$, and a $\mathbb{Z}$-group $\Gamma_E \supseteq \Gamma_K$ with the same uniformizer $t$ (so $v(t)=1$ remains minimal positive in $\Gamma_E$, and $\Gamma_K/2^m\Gamma_K \xrightarrow{\sim} \Gamma_E/2^m\Gamma_E$ for every $m \ge 1$).

Let $P \in \mathcal{O}_K[X_1,\dots,X_n]$ have the form above, where $q_i = 2^{e_i} \ge 2$ ($e_i \ge 1$), $M(X)$ is multiaffine (degree $\le 1$ in each $X_i$), and the leading progressions $v(A_i) + q_i \mathbb{Z}$ are pairwise disjoint. Assume the integral contact at depth $0$ is all-singular: the residue zero set $Z = \{u \in \mathbb{F}_2^n : \bar P(u) = 0\}$ is nonempty and $\nabla \bar P(u) = 0$ for every $u \in Z$. Writing $c_{i,r}$ for the total coefficient of $X_i^{2^r}$ in $P$ ($r \ge 1$) and $a_i := \sum_{r \ge 1} \bar c_{i,r} \in \mathbb{F}_2$, partition $\{1,\dots,n\} = S \sqcup F$ with $S = \{i : a_i = 1\}$ and $F = \{i : a_i = 0\}$. By the Boolean fiber criterion of `MULTIAFFINE_FROBENIUS_CONTACT.md`, $Z = Z_S \times \mathbb{F}_2^F$ where $Z_S \subseteq \mathbb{F}_2^S$ is an independent vertex set of the Boolean cube $Q_{|S|}$.

---

## Theorem 1: Universal One-Step Quadratic Collapse and Combinatorial Dickson–Arf Trichotomy

For every $u \in Z$ and every $V \in \mathcal{O}_K^n$:

1. **(Depth-$1$ rigidity)** $P(u + tV) - P(u) \in t^2 \mathcal{O}_K[V]$. Consequently, every integral point $x \in \mathcal{O}_E^n$ with $\bar x = u$ satisfies $v(P(x) - P(u)) \ge 2$ (using $v(\mathfrak{m}_E) \ge 1 = v(t)$). In particular, if $c \in \mathfrak{m}_K$ satisfies $v(c - P(u)) = 1$ for every $u \in Z$, then $P(X) = c$ has no solution in $\mathcal{O}_E^n$.
2. **(Quadratic collapse at depth $2$)** The normalized polynomial $P_u(V) := t^{-2}(P(u + tV) - P(u)) \in \mathcal{O}_K[V_1,\dots,V_n]$ has reduction of total degree at most $2$:
   $$
   \bar P_u(V) = \sum_{i=1}^n \bar c_{i,1} V_i^2 + \sum_{\substack{1 \le i < j \le n \\ i,j \in S}} q_{ij}(u) V_i V_j + \sum_{i=1}^n \ell_i(u) V_i \in \mathbb{F}_2[V_1,\dots,V_n],
   $$
   where $\ell_i(u) := \overline{t^{-1} \partial_i M(u)}$ and $q_{ij}(u) := \overline{\partial_i \partial_j M(u)}$ satisfies the **exact polar-graph identity**:
   $$
   q_{ij}(u) = \begin{cases} \mathbf{1}_{u + e_i + e_j \notin Z} & \text{if } i, j \in S,\ i \ne j, \\ 0 & \text{if } i \in F \text{ or } j \in F. \end{cases}
   $$
   Thus the alternating polar bilinear form $B_u(V,W) = \sum_{i<j} q_{ij}(u)(V_i W_j + V_j W_i)$ has matrix equal to the $\mathbb{F}_2$-adjacency matrix $A(G_u)$ of the graph $G_u$ on $S$ whose edges are pairs $\{i,j\}$ with $u_S + e_i + e_j \notin Z_S$ (extended by zeros on $F$). Its rank is even, say $2r(u)$, with radical $R_u = \ker_{\mathbb{F}_2}(A(G_u))$ of dimension $n - 2r(u)$ (containing $\mathbb{F}_2^F$).
3. **(Exact Dickson–Arf fate classification)** Write $Q_u(V) = \sum_i \bar c_{i,1} V_i^2 + \sum_{i<j} q_{ij}(u) V_i V_j$ and $L_u(V) = \sum_i \ell_i(u) V_i$. Every branch $u \in Z$ falls into exactly one of the following mutually exclusive fates:
   - **(F1) Smooth-surjective** ($P_u(\mathcal{O}_K^n) = \mathcal{O}_K$, so $u + t\mathcal{O}_K^n$ covers the entire ball $P(u) + t^2\mathcal{O}_K$ in one Hensel step): occurs iff any of the following hold:
     - $r(u) \ge 2$;
     - $r(u) = 1$ and either $(Q_u|_{R_u}, L_u|_{R_u}) \ne (0,0)$, or for any edge $\{i,j\} \in E(G_u)$ we have $\bar c_{i,1} \bar c_{j,1} = 0$ (hyperbolic);
     - $r(u) = 0$, $L_u \ne 0$, and $Q_u \ne L_u$ as linear forms on $\mathbb{F}_2^n$.
   - **(F1') Smooth constant** ($P_u(\mathcal{O}_K^n) = c_0 + \mathfrak{m}_K$ for $c_0 = 0$; covers $P(u) + t^3\mathcal{O}_K$ by one Hensel step and omits $P(u) + t^2\mathcal{O}_K^\times$ by residue check): occurs iff $r(u) = 0$ and $Q_u = L_u \ne 0$ (so $\bar P_u(V) = \sum_{j \in J}(V_j^2 + V_j)$ with $J \ne \varnothing$).
   - **(F3) Binary anisotropic norm**: occurs iff $r(u) = 1$, $Q_u|_{R_u} = L_u|_{R_u} = 0$, and $\bar c_{i,1} = \bar c_{j,1} = 1$ for an edge $\{i,j\} \in E(G_u)$. An explicit $\mathrm{AGL}_n(\mathbb{F}_2)$ change $W = A_u V + b_u$ puts $\bar P_u(W) = c_0 + W_1^2 + W_1 W_2 + W_2^2$ ($c_0 \in \mathbb{F}_2$). Every target $r_u$ with $\bar r_u = c_0 + 1$ lifts smoothly in one Hensel step; every target with $\bar r_u = c_0$ forces $(W_1, W_2) \in \mathfrak{m}_K^2$ with $n-2$ free coordinates $W_{\mathrm{free}} = (W_3,\dots,W_n) \in \mathcal{O}_K^{n-2}$.
   - **(F2) Purely singular radical**: occurs iff $r(u) = 0$ and $L_u = 0$. Either **(F2a)** $Q_u \ne 0$, so $\bar P_u(V) = (\sum_i \bar c_{i,1} V_i)^2$ reduces the constrained set to a single linear direction ($|S| \to 1$), or **(F2b)** $Q_u = 0$, so $\bar P_u \equiv 0$ (higher-order contact).
4. **(Combinatorial obstruction to F2)** We have $r(u) = 0$ if and only if $E(G_u) = \varnothing$, i.e., **all $\binom{|S|}{2}$ distance-$2$ neighbors $\{u_S + e_i + e_j : \{i,j\} \subset S\}$ belong to $Z_S$**. In particular, whenever $|S| \ge 2$ and $|Z_S| \le \binom{|S|}{2}$, Fate **(F2)** is impossible on every branch $u \in Z$.

### Proof

For (1) and (2): each additive power satisfies $(u_i + tV_i)^{2^r} - u_i^{2^r} = t^{2^r} V_i^{2^r} \in t^2 \mathcal{O}_K[V]$, contributing $\bar c_{i,1} V_i^2$ mod $t^3$ when $r=1$ and $0$ when $r \ge 2$. Since $M$ is multiaffine,
$$
M(u + tV) - M(u) = t \sum_{i=1}^n \partial_i M(u) V_i + t^2 \sum_{1 \le i < j \le n} \partial_i \partial_j M(u) V_i V_j + t^3(\dots).
$$
Singularity of $u$ gives $\overline{\partial_i M(u)} = \partial_i \bar P(u) = 0$ for all $i$, so $\partial_i M(u) \in \mathfrak{m}_K$. Dividing by $t^2$ yields both (1) and the quadratic formula in (2).

For the polar-graph identity: if $k \in F$, then $\partial_i \bar M(u_S, U_F)$ is a multiaffine polynomial in $U_F$ vanishing at every $u_F \in \mathbb{F}_2^F$ (since every point of $\{u_S\} \times \mathbb{F}_2^F$ is a singular zero of $\bar P$), so it is the zero polynomial in $U_F$; hence $\partial_k \partial_i \bar M(u) = 0$ for all $i \ne k$. For $i, j \in S$ ($i \ne j$), letting $f : \mathbb{F}_2^n \to \mathbb{F}_2$ be the residue function of $\bar P$, the additive powers contribute $a_i + a_j = 1 + 1 = 0$ to $f(u + e_i + e_j) - f(u)$, while the exact second finite difference of multiaffine $\bar M$ is $\partial_i \bar M(u) + \partial_j \bar M(u) + \partial_i \partial_j \bar M(u) = q_{ij}(u)$. Since $f(u) = 0$, we obtain $q_{ij}(u) = f(u + e_i + e_j) = \mathbf{1}_{u + e_i + e_j \notin Z}$.

For (3): put $Q_u$ into Dickson–Arf normal form over $\mathbb{F}_2$ via $\mathrm{GL}_n(\mathbb{F}_2)$: a non-radical part of rank $2r$ plus $\sum_{j=2r+1}^n \delta_j Y_j^2$ on $R_u$. Shifting each symplectic pair $(Y_{2m-1}, Y_{2m})$ by $(\alpha_{2m}, \alpha_{2m-1})$ eliminates all non-radical linear terms $\alpha_{2m-1} Y_{2m-1} + \alpha_{2m} Y_{2m}$ up to an additive constant $c_0 \in \mathbb{F}_2$, leaving
$$
\bar P_u(W) = c_0 + Q_{\mathrm{nr}}(W_1,\dots,W_{2r}) + \sum_{j=2r+1}^n (\delta_j W_j^2 + \beta_j W_j).
$$
Note that $Q_u|_{R_u}$ and $L_u|_{R_u}$ are linear forms on $R_u$, with coordinates $\delta_j$ and $\beta_j$.
- If $r \ge 2$, Arf's isomorphism $(W_1^2+W_1W_2+W_2^2)+(W_3^2+W_3W_4+W_4^2) \cong W_1W_2 + W_3W_4$ guarantees a hyperbolic pair $W_3 W_4$; setting all other coordinates to $0$, $(W_3,W_4) = (1,0)$ and $(1,1)$ supply smooth preimages of both $c_0$ and $c_0+1$ ($\partial_{W_4} = 1$).
- If $r = 1$, pick any edge $\{i,j\} \in E(G_u)$; then $(e_i, e_j)$ is a symplectic pair spanning a complement to $R_u$, with $\operatorname{Arf}(Q_{\mathrm{nr}}) = Q_u(e_i) Q_u(e_j) = \bar c_{i,1}\bar c_{j,1}$. If hyperbolic ($Q_{\mathrm{nr}} = W_1 W_2$), $(1,0)$ and $(1,1)$ lift both targets smoothly. If Arf $1$ ($Q_{\mathrm{nr}} = W_1^2 + W_1 W_2 + W_2^2$) and some radical coordinate has $\delta_j = 1$ or $\beta_j = 1$, then $(W_1, W_2, W_j) = (1,0,0)$ and $(1,0,1)$ (if $\delta_j + \beta_j = 1$, giving smooth $c_0+1$ and $c_0$ via $\partial_{W_2}=1$), or $(0,0,0)$ and $(1,0,0)$ (if $\delta_j = \beta_j = 1$, where $\partial_{W_j} = 1$ everywhere), lift both targets smoothly. When all $\delta_j = \beta_j = 0$, we are in (**F3**): $(1,0)$ gives smooth $c_0+1$ ($\partial_{W_2}=1$), while $\bar P_u = c_0$ holds precisely on the singular radical coset $W_1 = W_2 = 0$.
- If $r = 0$, $\partial_{W_j} \bar P_u = \beta_j$ is constant. If some $\beta_j = 1$, every point of $\mathbb{F}_2^n$ is smooth; $\bar P_u$ takes both values iff $\delta \ne \beta$ (**F1**), and is constant equal to $0$ iff $\delta = \beta$ (**F1'**). If all $\beta_j = 0$, we obtain (**F2a**) when $\delta \ne 0$ and (**F2b**) when $\delta = 0$.

Part (4) is immediate from $q_{ij}(u) = \mathbf{1}_{u + e_i + e_j \notin Z}$. $\square$

**Immediate resolution of Benchmark 1.** For $F = x^4 + ty^4 + t^2 z^4 + t^3 w^4 + xy + y^2$, $S = \{x,y\}$, $F_{\mathrm{free}} = \{z,w\}$, and $Z_S = \{(0,0)\}$. At every $u \in Z$, $G_u$ is the single edge $\{x,y\}$ with $\bar c_{x,1} = 0$, so $\bar c_{x,1}\bar c_{y,1} = 0$ immediately puts every branch in Fate (**F1**), covering $t^2\mathcal{O}_K$ in one step while depth-$1$ rigidity omits $t\mathcal{O}_K^\times$.

**Sharpness of (F2b): degree-$4$ repetition.** Take $Q_{\deg 4}(x_1,x_2,x_3,x_4) = \sum_{i=1}^4 t^i x_i^8 + \sum_{i=1}^4 x_i^4 + x_1 x_2 x_3 x_4$. Here $S = \{1,2,3,4\}$, all $\bar c_{i,1} = 0$, and $Z = \{0\} \cup \{\text{all } 6 \text{ weight-}2\text{ vertices}\}$ has $|Z| = 7 = \binom{4}{2} + 1$. At $u = 0$, all $6$ distance-$2$ neighbors belong to $Z$, so $G_0$ is empty and $0$ falls in (**F2b**): $Q_{\deg 4}(tX) = t^4(\sum x_i^4 + x_1 x_2 x_3 x_4 + t^4 \sum t^i x_i^8)$ repeats homogeneous degree $4$. Meanwhile, each of the $6$ weight-$2$ branches misses its unique antipodal distance-$2$ neighbor $(1,1,1,1) \notin Z$, so $G_u$ has one edge $\{k,l\}$ with $\bar c_{k,1} = 0$ and collapses immediately to Fate (**F1**) ($V_k V_l$) at depth $2$.

---

## Theorem 2: Exact Critical-Point Parity Jump Across Nonstandard Gaps

Let $G(W_1, W_2; W_{\mathrm{free}}) \in \mathcal{O}_K[W_1,\dots,W_n]$ ($n \ge 2$) satisfy
$$
G(W_1, W_2; W_{\mathrm{free}}) \equiv c_0 + W_1^2 + W_1 W_2 + W_2^2 \pmod{\mathfrak{m}_K},
$$
with arbitrary degree and arbitrary (possibly nonstandard) coefficient valuations in $\mathcal{O}_K$.

1. **(Nonstandard jump endpoint without iteration)** For every $W_{\mathrm{free}} \in \mathcal{O}_K^{n-2}$, the $2\times 2$ critical-point system
   $$
   \partial_{W_1} G(W_1, W_2; W_{\mathrm{free}}) = 0, \qquad \partial_{W_2} G(W_1, W_2; W_{\mathrm{free}}) = 0
   $$
   has a **unique** solution $(W_1^*(W_{\mathrm{free}}), W_2^*(W_{\mathrm{free}})) \in \mathfrak{m}_K^2$.
2. **(Exact parity characterization & strict $n \to n - 2$ descent)** Set $\Phi(W_{\mathrm{free}}) := G(W_1^*(W_{\mathrm{free}}), W_2^*(W_{\mathrm{free}}); W_{\mathrm{free}}) \in c_0 + \mathfrak{m}_K$. For every fixed $W_{\mathrm{free}} \in \mathcal{O}_K^{n-2}$,
   $$
   G(\mathfrak{m}_K^2; W_{\mathrm{free}}) = \Phi(W_{\mathrm{free}}) + \big(\{0\} \cup \{\rho \in \mathfrak{m}_K : v(\rho) \in 2\Gamma_{K,>0}\}\big).
   $$
   Equivalently, solvability of $G(W_1, W_2; W_{\mathrm{free}}) = r$ on $\mathfrak{m}_K^2 \times \mathcal{O}_K^{n-2}$ is equivalent to the $(n-2)$-variable parity condition
   $$
   \exists W_{\mathrm{free}} \in \mathcal{O}_K^{n-2}:\quad r - \Phi(W_{\mathrm{free}}) \in \{0\} \cup \{v \in 2\Gamma_{K,>0}\}.
   $$
3. **(Unconditional upper soundness)** For every upper field $E \supseteq K$ (not necessarily henselian), passing to its henselization $E^h$ (which preserves $\Gamma_E$ and $\mathbb{F}_2$), every $(W_1, W_2; W_{\mathrm{free}}) \in \mathfrak{m}_E^2 \times \mathcal{O}_E^{n-2}$ satisfies
   $$
   G(W_1, W_2; W_{\mathrm{free}}) - \Phi_{E^h}(W_{\mathrm{free}}) \in \{0\} \cup \{\rho \in \mathfrak{m}_{E^h} : v(\rho) \in 2\Gamma_{E,>0}\}.
   $$

### Proof

Modulo $\mathfrak{m}_K$, $\partial_{W_1} G \equiv W_2$ and $\partial_{W_2} G \equiv W_1$, so $(0,0)$ is a residue solution with Jacobian $\binom{0\ 1}{1\ 0} \in \mathrm{GL}_2(\mathbb{F}_2)$. Multivariable Hensel in $K$ (and in $E^h$) yields the unique solution $(W_1^*, W_2^*) \in \mathfrak{m}_K^2$ (resp. $\mathfrak{m}_{E^h}^2$), proving (1).

Recentering at $(W_1^*, W_2^*)$ for a fixed $W_{\mathrm{free}}$, set $\tilde G(\delta_1, \delta_2) := G(W_1^* + \delta_1, W_2^* + \delta_2; W_{\mathrm{free}}) - \Phi(W_{\mathrm{free}})$. By criticality, $\tilde G$ has zero constant and zero linear terms:
$$
\tilde G(\delta_1, \delta_2) = (a_{20} \delta_1^2 + a_{11} \delta_1 \delta_2 + a_{02} \delta_2^2) + \sum_{i+j \ge 3} a_{ij} \delta_1^i \delta_2^j,
$$
where $a_{20} \equiv a_{11} \equiv a_{02} \equiv 1 \pmod{\mathfrak{m}}$ (since $W_1^*, W_2^* \in \mathfrak{m}$) and all $a_{ij} \in \mathcal{O}$. For any nonzero $(\delta_1, \delta_2) \in \mathfrak{m}^2$, put $d := \min(v(\delta_1), v(\delta_2)) > 0$, choose $\pi \in \{\delta_1, \delta_2\}$ of value $d$, and write $\delta_i = \pi u_i$ with $(\bar u_1, \bar u_2) \in \mathbb{F}_2^2 \setminus \{(0,0)\}$. Then $a_{20} u_1^2 + a_{11} u_1 u_2 + a_{02} u_2^2 \equiv u_1^2 + u_1 u_2 + u_2^2 = 1 \pmod{\mathfrak{m}}$, so the quadratic part has exact value $2d$, while every degree-$\ge 3$ term has value $\ge 3d > 2d$. Hence $v(\tilde G(\delta_1, \delta_2)) = 2d \in 2\Gamma_{>0}$. This gives $\subseteq$ in (2) and all of (3).

Conversely, in $K$, $\tilde G(0,0) = 0$; and for any $\rho \in \mathfrak{m}_K$ with $v(\rho) = 2d \in 2\Gamma_{K,>0}$, pick $s \in \mathfrak{m}_K$ with $v(s) = d$. Dividing $\tilde G(s U_1, s U_2) = \rho$ by $s^2$ yields $U_1^2 + U_1 U_2 + U_2^2 \equiv \overline{s^{-2}\rho} = 1 \pmod{\mathfrak{m}_K}$ (all higher terms carry a factor $s \in \mathfrak{m}_K$). At $(U_1, U_2) = (1, 0)$ the $U_2$-derivative is $1 \ne 0$; Hensel in $U_2$ yields an exact solution in $\mathfrak{m}_K^2$, proving $\supseteq$ in (2). $\square$

### Corollary 2A (Complete $n = 2$ All-Valuation Closure)

When $n = 2$, $W_{\mathrm{free}}$ is empty. For any $G \in \mathcal{O}_K[W_1, W_2]$ with $\bar G = c_0 + W_1^2 + W_1 W_2 + W_2^2$ and any $r \in c_0 + \mathfrak{m}_K$, omission of $r$ from $G(\mathfrak{m}_K^2)$ has the single purely existential certificate
$$
\exists W_1^*, W_2^* \in \mathfrak{m}_K:\quad \partial_{W_1} G(W_1^*, W_2^*) = 0 \;\land\; \partial_{W_2} G(W_1^*, W_2^*) = 0 \;\land\; v\big(r - G(W_1^*, W_2^*)\big) \in 2\Gamma_{K,\ge 0} + 1,
$$
which is exhaustive over $K$ and unconditionally sound in every upper field $E \supseteq K$ (even without henselianity of $E$, since $(W_1^*, W_2^*) \in \mathfrak{m}_K^2$ is already witnessed downstairs and oddness in $\Gamma_K$ persists in $\Gamma_E$). This closes Benchmark 2 ($tx^4 + t^2 y^4 + x^2 + xy + y^2$) together with arbitrary nonstandard linear, cubic, and higher-degree perturbations at once.

### Corollary 2B (Depth-$3$ Smooth Critical-Value Collapse for $n \ge 3$)

Write $G(W_1, W_2; W_{\mathrm{free}}) = c_0 + W_1^2 + W_1 W_2 + W_2^2 + t H_3(W_1, W_2; W_{\mathrm{free}}) + O(t^2)$ and set $h(W_{\mathrm{free}}) := \overline{H_3(0, 0; W_{\mathrm{free}})} \in \mathbb{F}_2[W_3,\dots,W_n]$. Then $\Phi(W_{\mathrm{free}}) \equiv c_0 + t H_3(0, 0; W_{\mathrm{free}}) \pmod{t^2}$. If $h$ has a smooth $1$-preimage (resp. smooth $0$-preimage) $w \in \mathbb{F}_2^{n-2}$ with $\partial_{W_k} h(w) = 1$, then every target $r$ with $v(r - c_0) = 1$ (resp. $v(r - c_0) \ge 2$) is attained in $\mathfrak{m}_K^2 \times \mathcal{O}_K^{n-2}$. Indeed, setting $W_1 = t \tilde W_1$, $W_2 = t \tilde W_2$ and freezing $W_j = w_j$ ($j \ne k$), the $3$-equation polynomial system
$$
t^{-1} \partial_{W_1} G = 0,\qquad t^{-1} \partial_{W_2} G = 0,\qquad t^{-1}(G - r) = 0
$$
reduces mod $\mathfrak{m}_K$ to $\tilde W_2 + \partial_{W_1} H_3(0,0;w) = 0$, $\tilde W_1 + \partial_{W_2} H_3(0,0;w) = 0$, $h(\dots,W_k,\dots) - \overline{t^{-1}(r - c_0)} = 0$, whose Jacobian with respect to $(\tilde W_1, \tilde W_2, W_k)$ has determinant $\partial_{W_k} h(w) = 1 \in \mathbb{F}_2^\times$, lifting directly by Hensel. Thus if $h$ has both a smooth $0$-preimage and a smooth $1$-preimage, the entire Fate (**F3**) branch is **surjective onto $\mathcal{O}_K$ at depth $3$**, uniformly in all higher-power coefficients $A_i \in \mathfrak{m}_K$.

---

## Theorem 3: Three Multi-Branch All-Valuation Tests

Each example below has an all-singular depth-$0$ fiber with at least two competing branches whose next normalized equations differ, and is resolved across all integral valuations (including nonstandard gaps) accounting for every branch. In all three examples, every unit $c \in \mathcal{O}_K^\times$ lifts smoothly at depth $0$, so only $c \in \mathfrak{m}_K$ enters the singular fiber $Z$.

### 3.1 Three competing branches with mixed fates F3 / F1 / F1 ($n = 3$)

Take $q_0 = 2^{e_0} \ge 4$, separated $q_1, q_2 \ge 4$, and arbitrary $A_1, A_2 \in \mathfrak{m}_K$:
$$
Q(x, y, z) = x^{q_0} + A_1 y^{q_1} + A_2 z^{q_2} + y^2 + z^2 + yz + xyz.
$$
The all-singular fiber is $Z = \{u^{(0)}=(0,0,0),\ u^{(1)}=(1,1,0),\ u^{(2)}=(1,0,1)\}$, with $S = \{x,y,z\}$.
- **Branch $u^{(0)} = (0,0,0)$ (Fate F3):** $Q(0,0,0) = 0$, $G_{u^{(0)}}$ is the single edge $\{y,z\}$ with $\bar c_{y,1} = \bar c_{z,1} = 1$, $\bar c_{x,1} = 0$, so $\bar Q_{u^{(0)}} = Y^2 + YZ + Z^2$. Since $\partial_Y Q_{u^{(0)}} = Z(1 + tX)$ and $\partial_Z Q_{u^{(0)}} = Y(1 + tX)$, the exact critical point is $(Y^*, Z^*) = (0,0)$ for all $X \in \mathcal{O}_K$, with $\Phi_0(X) = t^{q_0 - 2} X^{q_0}$. Since $v(\Phi_0(X)) = (q_0 - 2) + q_0 v(X)$ is always even and $\ge q_0 - 2$, Theorem 2 gives exact image $t^2 \mathcal{O}_K \setminus \{c : v(c) \in \{3, 5, \dots, q_0 - 1\}\}$ (for any odd $v(r_0) > q_0 - 2$, setting $X = 1$ makes $v(r_0 - t^{q_0 - 2}) = q_0 - 2$ even).
- **Branches $u^{(1)} = (1,1,0)$ and $u^{(2)} = (1,0,1)$ (Fate F1):** $G_{u^{(1)}}$ is the edge $\{x,z\}$ and $G_{u^{(2)}}$ is $\{x,y\}$; since $\bar c_{x,1} = 0$, both are hyperbolic (**F1**): $\bar Q_{u^{(1)}} = Y^2 + Z^2 + XZ$ and $\bar Q_{u^{(2)}} = Y^2 + Z^2 + XY$. Their exact images are the full balls $A_1 + t^2 \mathcal{O}_K$ and $A_2 + t^2 \mathcal{O}_K$.

Taking the union across all three competing branches gives the exact integral image of $Q$ for all $(A_1, A_2) \in \mathfrak{m}_K^2$:
- if $v(A_1), v(A_2) \ge 2$: $\mathcal{O}_K \setminus t \mathcal{O}_K^\times$ (the **F1** branches mask **F3**'s omissions);
- if exactly one of $v(A_1), v(A_2)$ equals $1$: $\mathcal{O}_K$ (one **F1** covers $t\mathcal{O}_K^\times$, the other covers $t^2\mathcal{O}_K$);
- if $v(A_1) = v(A_2) = 1$: $\mathcal{O}_K \setminus \{c : v(c) \in \{3, 5, \dots, q_0 - 1\}\}$ (both **F1** branches move into $t\mathcal{O}_K^\times$, exposing the **F3** omissions).

### 3.2 Two competing F3 branches with arbitrary heterogeneous nonstandard gaps ($n = 3$)

Let $q_i = 2^{e_i} \ge 4$ and $A_i \in \mathfrak{m}_K$ ($i = 0,1,2$) have pairwise disjoint progressions $a_i + q_i \mathbb{Z}$ ($a_i = v(A_i) \ge 1$, arbitrarily large and possibly nonstandard):
$$
P_3(x, y, z) = A_0 x^{q_0} + A_1 y^{q_1} + A_2 z^{q_2} + x^2 + y^2 + z^2 + xy + xz + yz.
$$
The all-singular fiber is $Z = \{u^{(0)} = (0,0,0),\ u^{(1)} = (1,1,1)\}$, with $P_3(u^{(0)}) = 0$ and $P_3(u^{(1)}) = \alpha := A_0 + A_1 + A_2$. On both branches $G_u$ is $K_3$, giving polar rank $2$ and Fate (**F3**) in coordinates $W_1 = X + Z$, $W_2 = Y + Z$, $W_3 = Z$. Because all higher terms are $2^{e_i}$-powers with zero derivative, the exact critical point on both branches is $(W_1^*, W_2^*) = (0,0)$, with additive critical-value map
$$
\Phi(W_3) = \sum_{i=0}^2 t^{q_i - 2} A_i W_3^{q_i}, \qquad m_i := v(t^{q_i - 2} A_i) = a_i + q_i - 2.
$$
Because the shifted progressions $m_i + q_i \mathbb{Z} = (a_i - 2) + q_i \mathbb{Z}$ remain pairwise disjoint, $v(\Phi(h)) = \min_{i=0,1,2}(m_i + q_i v(h))$ for every $h \in \mathcal{O}_E$ in every upper field $E \supseteq K$.

**Finite existential certificate theorem.** A target $c \in \mathfrak{m}_K$ is omitted from $P_3(\mathcal{O}_K^3)$ if and only if on **each** branch $u \in \{u^{(0)}, u^{(1)}\}$, either $v(c - P_3(u)) = 1$, or $v(c - P_3(u)) \ge 3$ and for $r_u := t^{-2}(c - P_3(u))$ there exists $W_3^* \in \mathcal{O}_K$ such that $\rho_u := r_u - \Phi(W_3^*) \ne 0$ satisfies:
1. $\delta := v(\rho_u) \in 2\Gamma_{K,\ge 0} + 1$ (odd);
2. ($\Phi$-maximality) for each $i \in \{0,1,2\}$, either $\delta < m_i$, or $\delta \not\equiv m_i \pmod{q_i}$, or letting $k_i = (\delta - m_i)/q_i \ge 0$, some $j \ne i$ satisfies $m_j + q_j k_i < \delta$;
3. (no even-value override) for each $j \in \{0,1,2\}$ with $a_j$ even, the $\mathbb{Z}$-group system of linear inequalities
   $$
   k \ge 0,\qquad m_j + q_j k < \delta,\qquad m_j + q_j k < m_l + q_l k \quad (l \ne j)
   $$
   has no solution $k \in \Gamma_K$ (equivalently, its explicit closed interval $[L_j, U_j]$ in $\Gamma_K$, computed via division with remainder by fixed positive integers $|q_j - q_l|$ and $q_j$, satisfies $L_j > U_j$).

*Proof.* By Theorem 2, $c \in P_3(u + t\mathcal{O}_K^3)$ iff $v(c - P_3(u)) = 2$ or $r_u \in \Phi(\mathcal{O}_K) + (\{0\} \cup \{v \in 2\Gamma_{K,>0}\})$. Over extremal $K$, pick $W_3^* \in \mathcal{O}_K$ maximizing $v(r_u - \Phi(W_3))$; if $\rho_u = 0$ or $\delta$ is even, $c$ is attained. Otherwise maximality implies (2) (if $\delta = m_i + q_i k_i$ were strictly minimal at $k_i \ge 0$, adding $h$ of value $k_i$ would strictly beat $\delta$). If some $k \in \Gamma_{K,\ge 0}$ satisfies the system in (3) for an even-$a_j$ index $j$, then taking $h \in \mathcal{O}_K$ of value $k$ gives $v(\Phi(h)) = m_j + q_j k < \delta$ even, hence $v(\rho_u - \Phi(h)) = m_j + q_j k \in 2\Gamma_{K,>0}$, so $c$ is attained. Conversely, if (1)–(3) hold for $W_3^* \in \mathcal{O}_K$, they hold identically in every upper field $E \supseteq K$: for any $h \in \mathcal{O}_E$, $v(\Phi(h)) \ne \delta$ by (2) (since $m_i + q_i k = \delta$ forces $k \in \Gamma_K$), so $v(\rho_u - \Phi(h)) = \min(\delta, v(\Phi(h)))$, which cannot be even by (1) and (3) (since emptiness of $[L_j, U_j]$ is quantifier-free in $\Gamma_K$ and persists in $\Gamma_E$). Hence Theorem 2(3) proves $c \notin P_3(\mathcal{O}_E^3)$. $\square$

### 3.3 Three competing branches of polar ranks $2, 2, 4$ and depth-$3$ collapse ($n = 4$)

For uniform squares ($\bar c_{i,1} = 1$ for all $i$), $n = 4$ is the smallest dimension where singular branches of one independent set have different polar ranks:
$$
P_4(x_0, x_1, x_2, x_3) = \sum_{i=0}^3 A_i x_i^{q_i} + \sum_{i=0}^3 x_i^2 + x_0 x_1 + x_0 x_2 + x_1 x_2 + x_0 x_3 + x_1 x_3 + x_0 x_1 x_2 + x_0 x_1 x_2 x_3,
$$
with $q_i \ge 4$ and arbitrary $A_i \in \mathfrak{m}_K$. Its all-singular fiber is $Z = \{u^{(0)}=(0,0,0,0),\ u^{(1)}=(0,0,1,1),\ u^{(2)}=(1,1,0,1)\}$.
- **Branch $u^{(2)} = (1,1,0,1)$ (polar rank $4$, Fate F1):** has no distance-$2$ neighbor in $Z$, so $G_{u^{(2)}} = K_4$ has full polar rank $4$. By Theorem 1, it hits the entire ball $(A_0 + A_1 + A_3) + t^2\mathcal{O}_K$ at depth $2$.
- **Branches $u^{(0)} = (0,0,0,0)$ and $u^{(1)} = (0,0,1,1)$ (polar rank $2$, Fate F3):** $G_{u^{(0)}}$ and $G_{u^{(1)}}$ both miss only $\{2,3\}$, giving polar rank $2$ and Fate (**F3**) in coordinates $W_0 = V_0 + V_2 + V_3$, $W_1 = V_1 + V_2 + V_3$, $W_2 = V_2$, $W_3 = V_3$. However, their depth-$3$ multiaffine terms differ ($t V_0 V_1 V_2$ vs $t V_0 V_1 V_3$), yielding distinct cubic critical-value reductions:
  $$
  h_0(W_2, W_3) = W_2(W_2 + W_3)^2, \qquad h_1(W_2, W_3) = W_3(W_2 + W_3)^2
  $$
  (in fact, for $A_i = 0$ the exact critical value on $u^{(0)}$ is $\Phi_0(W_2,W_3) = \frac{S}{1+S}(W_2+W_3)^2$ with $S = t W_2(1 + t W_3)$). Both $h_0$ and $h_1$ have smooth $0$- and $1$-preimages (e.g. $(0,1)$ and $(1,0)$ for $h_0$, where $\partial_{W_2} h_0 = (W_2 + W_3)^2 = 1$). By Corollary 2B, **both** Fate (**F3**) branches collapse to full surjectivity at depth $3$, hitting $t^2\mathcal{O}_K$ and $(A_2 + A_3) + t^2\mathcal{O}_K$ respectively—uniformly across all $A_i \in \mathfrak{m}_K$. Thus $P_4(\mathcal{O}_K^4) = \mathcal{O}_K$ if $v(A_2 + A_3) = 1$ or $v(A_0 + A_1 + A_3) = 1$, and $\mathcal{O}_K \setminus t\mathcal{O}_K^\times$ otherwise.

---

## First Cases Still Open

Theorems 1–3 reduce every all-singular contact to two sharply localized boundaries:

1. **Fate (F3) with $n \ge 3$, $h_u \equiv 0$, and non-additive critical-value function $\Phi_u(W_{\mathrm{free}})$.** The smallest concrete open case is
   $$
   P_{3,B}(x, y, z) = A_0 x^4 + A_1 y^4 + A_2 z^4 + x^2 + y^2 + z^2 + xy + xz + yz + B xyz \qquad (v(B) = b \ge 2 \text{ possibly nonstandard}).
   $$
   Theorem 2 still jumps across the arbitrarily long singular run of length $\sim b/2$ on both branches $u^{(0)} = (0,0,0)$ and $u^{(1)} = (1,1,1)$ without iterating, and separates their next equations cleanly: on $u^{(1)}$ the linear perturbation $t^{-1} B(W_1 + W_2 + W_3)$ gives $\Phi_1(W_3) = t^{-1} B W_3 + \dots$, while on $u^{(0)}$ the critical point is $W_1^* = W_2^* = \frac{t B W_3^2}{1 + t B W_3}$ and the reduced $1$-variable problem is
   $$
   \exists W_3 \in \mathcal{O}_K:\quad r_0 - \left(\frac{t B W_3^3}{1 + t B W_3} + t^2(A_0 + A_1)\!\left(\frac{W_3}{1 + t B W_3}\right)^4 + t^2 A_2 W_3^4\right) \in \{0\} \cup \{v \in 2\Gamma_{>0}\}.
   $$
   Settling this requires a uniform finite-certificate criterion for the parity problem of a **non-additive** $1$-variable rational/algebraic function $\Phi_0(W_3)$ across nonstandard gaps between $b$ and $a_i$.

2. **Fate (F2), when $Z_S$ contains all $\binom{|S|}{2}$ distance-$2$ neighbors of $u_S$.**
   - In **(F2a)** (pure additive square, e.g. $x^2 + y^2 + B xy + A_0 x^4 + A_1 y^4$ with $v(B) \ge 1$ nonstandard, where $|S| = 2$ and $Z = \{(0,0),(1,1)\}$), the constrained dimension strictly drops to $|S| = 1$ ($W = X + Y$), but $(W = 0)$ can repeat across a nonstandard gap until $B$ or $A_i$ enters.
   - In **(F2b)** (all unit squares vanish and $|Z_S| \ge \binom{|S|}{2} + 1$, e.g. $Q_{\deg 4}$ above), the quadratic part vanishes identically and a higher-degree homogeneous form ($x_1^4 + x_2^4 + x_3^4 + x_4^4 + x_1 x_2 x_3 x_4$) repeats at the origin; deciding it across nonstandard gaps requires a degree-$4$ analogue of Theorem 2.

---

## Reproducible Verification

[Independent Python verification script](../lab/check_char2_singular_contact.py) (zero external dependencies) runs seven suites:
- Exhaustive verification of Theorem 1's Dickson–Arf classification on all $16{,}932$ quadratic polynomials over $\mathbb{F}_2$ for $n = 1, 2, 3, 4$;
- Exhaustive verification of the polar-graph identity $q_{ij}(u) = \mathbf{1}_{u+e_i+e_j \notin Z}$ and the $|Z_S| \le \binom{|S|}{2}$ obstruction across all $852$ singular branches for $n = 2, 3, 4$ (including $F \ne \varnothing$);
- Deep-precision checks (mod $t^{16}$) of Theorem 2 and Corollary 2A with linear shifts up to $v(c_i) = 13$, mixed cubics, and quartics;
- Full finite-quotient checks of Tests 3.1, 3.2 (including heterogeneous $q = (4,8,8)$ and a deep slope-crossing test mod $t^{18}$), 3.3 (including the exact $\Phi_0$ identity and all $128/128$ Corollary 2B lifts mod $t^8$), $Q_{\deg 4}$, and $P_{3,B}$.
